"""群聊与附件学习采集（Wave 4 v1）。

范围由 LEARN_SCOPE 控制：
- off（默认）：不采集非定向群消息；p2p 用户主动发来的附件仍采集。
- all：采集所在群全部消息（需开放平台「获取群组中所有消息」权限，
  未授权时飞书不投递此类事件，开关相当于无害占位）。

白名单：LEARN_CHATS=oc_a,oc_b 时仅采集这些群；空 = 不限制。
附件：file/image/audio/media 消息 → tenant token 下载 → 文本抽取
（pdf/docx/xlsx/pptx/txt/md/csv/json），图片暂只记元数据不 OCR。
产出：learn-YYYY-MM-DD.jsonl（与 qa/fb 同卷，供 experience_drafter 扫描）。
"""

from __future__ import annotations

import datetime
import io
import json
import re
import sys
import threading
from pathlib import Path

import httpx

from .config import Settings

ATTACHMENT_TYPES = {"file", "image", "audio", "media"}

_LOG_DIR = Path(__file__).resolve().parent / "logs"
_log_lock = threading.Lock()
_TEXT_PREVIEW_CHARS = 2000
_EXTRACT_FILE_CHARS = 60_000


def _chat_whitelist(settings: Settings) -> set[str]:
    return {c.strip() for c in settings.learn_chats.split(",") if c.strip()}


def extract_text(message_type: str, content: str) -> str | None:
    """从飞书消息体提取纯文本（text/post）。与 bot 的问答链路共用。"""
    try:
        body = json.loads(content)
    except (json.JSONDecodeError, TypeError):
        return None
    if message_type == "text":
        return body.get("text", "").strip() or None
    if message_type == "post":
        parts: list[str] = []

        def walk(node):
            if isinstance(node, dict):
                if node.get("tag") == "text" and node.get("text"):
                    parts.append(node["text"])
                for v in node.values():
                    walk(v)
            elif isinstance(node, list):
                for v in node:
                    walk(v)

        walk(body.get("content", []))
        title = body.get("title")
        return ((title + "\n" if title else "") + "".join(parts)).strip() or None
    return None


def _append_learn_log(record: dict) -> None:
    try:
        _LOG_DIR.mkdir(parents=True, exist_ok=True)
        day = datetime.date.today().isoformat()
        with _log_lock, (_LOG_DIR / f"learn-{day}.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
    except Exception as exc:
        print(f"[learn log failed] {exc}", file=sys.stderr)


def _base_record(msg, sender) -> dict:
    sid = ""
    s = getattr(sender, "sender_id", None) if sender else None
    if s is not None:
        sid = getattr(s, "open_id", "") or getattr(s, "union_id", "") or ""
    return {
        "ts": datetime.datetime.now().isoformat(timespec="seconds"),
        "mid": getattr(msg, "message_id", "") or "",
        "chat_id": getattr(msg, "chat_id", "") or "",
        "chat_type": getattr(msg, "chat_type", "") or "",
        "sender": sid,
    }


def capture_message(settings: Settings, msg, sender=None) -> bool:
    """非问答路径的学习采集入口。返回是否已采集。

    - p2p：用户主动私聊 → 始终采集（附件另受 LEARN_ATTACHMENTS 控制）
    - 群聊非定向消息 → 仅 LEARN_SCOPE=all 且（白名单空或命中）时采集
    """
    p2p = getattr(msg, "chat_type", "") == "p2p"
    if not p2p:
        if settings.learn_scope != "all":
            return False
        wl = _chat_whitelist(settings)
        if wl and getattr(msg, "chat_id", "") not in wl:
            return False
    mt = getattr(msg, "message_type", "")
    if mt in ATTACHMENT_TYPES:
        if not settings.learn_attachments:
            return False
        return _capture_attachment(settings, msg, sender)
    text = extract_text(mt, getattr(msg, "content", "") or "")
    if not text:
        return False
    rec = _base_record(msg, sender)
    rec.update({"kind": "message", "text": text[:_TEXT_PREVIEW_CHARS]})
    _append_learn_log(rec)
    return True


def _tenant_token(settings: Settings) -> str | None:
    try:
        r = httpx.post(
            "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal",
            json={"app_id": settings.lark_app_id, "app_secret": settings.lark_app_secret},
            timeout=15,
        )
        return r.json().get("tenant_access_token")
    except Exception as exc:
        print(f"[learn token failed] {exc}", file=sys.stderr)
        return None


def _download_resource(settings: Settings, message_id: str, file_key: str, rtype: str) -> bytes | None:
    tok = _tenant_token(settings)
    if not tok:
        return None
    try:
        r = httpx.get(
            f"https://open.feishu.cn/open-apis/im/v1/messages/{message_id}/resources/{file_key}",
            params={"type": rtype},
            headers={"Authorization": f"Bearer {tok}"},
            timeout=60,
        )
        if r.status_code == 200:
            return r.content
        print(f"[learn download] {r.status_code} {r.text[:200]}", file=sys.stderr)
    except Exception as exc:
        print(f"[learn download failed] {exc}", file=sys.stderr)
    return None


def _file_key_and_name(message_type: str, content: str) -> tuple[str, str, str]:
    """返回 (file_key, file_name, 下载 type 参数)。"""
    try:
        body = json.loads(content or "{}")
    except json.JSONDecodeError:
        return "", "", "file"
    if message_type == "image":
        return body.get("image_key", ""), body.get("file_name", "") or "image", "image"
    name = body.get("file_name", "") or message_type
    return body.get("file_key", ""), name, "file"


def extract_file_text(name: str, data: bytes) -> tuple[str, str]:
    """按扩展名抽取文本。返回 (status, text)：ok|image-skip|unsupported|error:*"""
    ext = name.rsplit(".", 1)[-1].lower() if "." in name else ""
    try:
        if ext == "pdf":
            import pypdf

            reader = pypdf.PdfReader(io.BytesIO(data))
            return "ok", "\n".join((p.extract_text() or "") for p in reader.pages[:50])
        if ext == "docx":
            import docx

            d = docx.Document(io.BytesIO(data))
            return "ok", "\n".join(p.text for p in d.paragraphs if p.text)
        if ext == "xlsx":
            import openpyxl

            wb = openpyxl.load_workbook(io.BytesIO(data), read_only=True)
            parts = [
                " ".join(str(c) for c in row if c is not None)
                for ws in wb.worksheets
                for row in ws.iter_rows(values_only=True)
            ]
            return "ok", "\n".join(parts)
        if ext == "pptx":
            import pptx

            pr = pptx.Presentation(io.BytesIO(data))
            parts = [
                sh.text_frame.text
                for slide in pr.slides
                for sh in slide.shapes
                if sh.has_text_frame
            ]
            return "ok", "\n".join(parts)
        if ext in {"txt", "md", "csv", "json", "log", "yaml", "yml"}:
            return "ok", data.decode("utf-8", errors="replace")
        if ext in {"png", "jpg", "jpeg", "webp", "gif", "bmp"}:
            return "image-skip", ""
        return "unsupported", ""
    except Exception as exc:
        return f"error:{exc}", ""


def _capture_attachment(settings: Settings, msg, sender) -> bool:
    content = getattr(msg, "content", "") or ""
    mid = getattr(msg, "message_id", "") or ""
    mt = getattr(msg, "message_type", "")
    file_key, file_name, rtype = _file_key_and_name(mt, content)
    rec = _base_record(msg, sender)
    rec.update({"kind": "attachment", "file_name": file_name, "file_type": mt})

    if not file_key:
        rec["extract_status"] = "no-key"
        _append_learn_log(rec)
        return True
    if mt == "image":
        # v1 无 OCR：只记元数据不下载，图片学习待后续迭代
        rec["extract_status"] = "image-skip"
        _append_learn_log(rec)
        return True

    data = _download_resource(settings, mid, file_key, rtype)
    if data is None:
        rec["extract_status"] = "download-failed"
        _append_learn_log(rec)
        return True
    if len(data) > settings.learn_max_file_mb * 1024 * 1024:
        rec["extract_status"] = f"too-large:{len(data)}"
        _append_learn_log(rec)
        return True

    status, text = extract_file_text(file_name, data)
    rec["extract_status"] = status
    if text:
        rec["text_preview"] = text[:_TEXT_PREVIEW_CHARS]
        try:
            out_dir = _LOG_DIR / "learn_files"
            out_dir.mkdir(parents=True, exist_ok=True)
            safe = re.sub(r"[^\w一-鿿.-]+", "_", file_name)[:80] or "file"
            out_path = out_dir / f"{rec['ts'][:10]}_{rec['mid'][-8:]}_{safe}.txt"
            out_path.write_text(text[:_EXTRACT_FILE_CHARS], encoding="utf-8")
            rec["file_path"] = out_path.name
        except Exception as exc:
            print(f"[learn write failed] {exc}", file=sys.stderr)
    _append_learn_log(rec)
    return True

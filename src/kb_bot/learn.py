"""群聊、附件与云文档学习采集（Wave 4 v2）。

范围由 LEARN_SCOPE 控制：
- off（默认）：不采集非定向群消息；p2p 用户主动发来的附件仍采集。
- all：采集所在群全部消息（需开放平台「获取群组中所有消息」权限，
  未授权时飞书不投递此类事件，开关相当于无害占位）。

白名单：LEARN_CHATS=oc_a,oc_b 时仅采集这些群；空 = 不限制。
附件：file/image/audio/media 消息 → tenant token 下载 → 文本抽取
（pdf/docx/xlsx/pptx/html/txt/md/csv/json），图片暂只记元数据不 OCR。
云文档：消息中的 feishu.cn/larksuite.com 文档链接 → docx raw_content /
wiki 节点解析 → 纯文本（需 docx:document:readonly / wiki:wiki:readonly，
且文档链接权限需对机器人可读）；sheets/base/slides 等暂记 unsupported。
产出：learn-YYYY-MM-DD.jsonl（与 qa/fb 同卷，供 experience_drafter 扫描）。
"""

from __future__ import annotations

import datetime
import html.parser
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
        return capture_attachment(settings, msg, sender) is not None
    text = extract_text(mt, getattr(msg, "content", "") or "")
    if text:
        rec = _base_record(msg, sender)
        rec.update({"kind": "message", "text": text[:_TEXT_PREVIEW_CHARS]})
        _append_learn_log(rec)
    docs = capture_docs(settings, msg, sender)
    return bool(text or docs)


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


class _TextExtractor(html.parser.HTMLParser):
    """HTML → 纯文本：丢弃 script/style 内容，块级元素边界补换行。"""

    _SKIP = {"script", "style", "head", "noscript", "template"}
    _BLOCK = {"p", "div", "br", "li", "tr", "table", "section", "article",
              "h1", "h2", "h3", "h4", "h5", "h6", "blockquote", "pre", "hr"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._skip_depth = 0
        self.parts: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag in self._SKIP:
            self._skip_depth += 1
        elif tag in self._BLOCK:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in self._SKIP and self._skip_depth:
            self._skip_depth -= 1
        elif tag in self._BLOCK:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self._skip_depth:
            self.parts.append(data)


def strip_html(raw: str) -> str:
    p = _TextExtractor()
    try:
        p.feed(raw)
    except html.parser.HTMLParseError:
        return re.sub(r"<[^>]+>", " ", raw)
    return re.sub(r"\n{3,}", "\n\n", re.sub(r"[ \t]+", " ", "".join(p.parts))).strip()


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
        if ext in {"html", "htm"}:
            return "ok", strip_html(data.decode("utf-8", errors="replace"))
        if ext in {"txt", "md", "csv", "json", "log", "yaml", "yml"}:
            return "ok", data.decode("utf-8", errors="replace")
        if ext in {"png", "jpg", "jpeg", "webp", "gif", "bmp"}:
            return "image-skip", ""
        return "unsupported", ""
    except Exception as exc:
        return f"error:{exc}", ""


def capture_attachment(settings: Settings, msg, sender) -> dict | None:
    """附件采集：下载 → 抽取 → 写 learn 记录并返回该记录 dict。"""
    content = getattr(msg, "content", "") or ""
    mid = getattr(msg, "message_id", "") or ""
    mt = getattr(msg, "message_type", "")
    file_key, file_name, rtype = _file_key_and_name(mt, content)
    rec = _base_record(msg, sender)
    rec.update({"kind": "attachment", "file_name": file_name, "file_type": mt})

    if not file_key:
        rec["extract_status"] = "no-key"
        _append_learn_log(rec)
        return rec
    if mt == "image":
        # v1 无 OCR：只记元数据不下载，图片学习待后续迭代
        rec["extract_status"] = "image-skip"
        _append_learn_log(rec)
        return rec

    data = _download_resource(settings, mid, file_key, rtype)
    if data is None:
        rec["extract_status"] = "download-failed"
        _append_learn_log(rec)
        return rec
    if len(data) > settings.learn_max_file_mb * 1024 * 1024:
        rec["extract_status"] = f"too-large:{len(data)}"
        _append_learn_log(rec)
        return rec

    status, text = extract_file_text(file_name, data)
    _record_extract(rec, status, text, file_name)
    _append_learn_log(rec)
    return rec


def status_desc(status: str) -> str:
    """抽取状态 → 用户面中文描述（附件回执/学习意图回复共用）。"""
    if status == "ok":
        return "已抽取文本进入知识学习队列"
    if status == "image-skip":
        return "已记录（图片暂不做 OCR）"
    if status == "no-permission":
        return "无阅读权限，请把权限设为「组织内可阅读」或加我为协作者"
    if status == "rate-limited":
        return "接口限频，稍后重发即可"
    if status.startswith("too-large"):
        return "超出大小上限，暂不能抽取"
    if status.startswith("unsupported"):
        return "暂不支持该类型（支持 pdf/docx/xlsx/pptx/html/txt/md/csv/json 及 docx/wiki 云文档）"
    if status.startswith("api:") or status.startswith("error:"):
        return "抽取失败，可稍后重发"
    if status in {"no-key", "download-failed"}:
        return "下载失败，可重发试试"
    return status or "已记录"


def attachment_ack_text(rec: dict) -> str:
    name = rec.get("file_name") or "附件"
    return f"已收到《{name}》：{status_desc(rec.get('extract_status', ''))}。"


LEARN_GUIDE_TEXT = (
    "可以把材料直接发给我，我会抽取进入知识学习队列：\n"
    "· 文件附件：pdf / docx / xlsx / pptx / html / txt / md / csv / json（私聊或群里发均可）\n"
    "· 飞书云文档链接：docx / wiki（需我能阅读）\n"
    "另外群内日常聊天内容我也会持续沉淀为学习素材。"
)


def recent_captures(chat_id: str, kinds=("attachment", "doc"),
                    within_sec: int = 600, limit: int = 3) -> list[dict]:
    """今天 learn 日志中同 chat 最近的附件/文档采集记录（倒序，至多 limit 条）。"""
    path = _LOG_DIR / f"learn-{datetime.date.today().isoformat()}.jsonl"
    if not path.exists():
        return []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except Exception:
        return []
    now = datetime.datetime.now().timestamp()
    out = []
    for line in reversed(lines):
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        if rec.get("chat_id") != chat_id or rec.get("kind") not in kinds:
            continue
        try:
            ts = datetime.datetime.fromisoformat(rec.get("ts", "")).timestamp()
        except ValueError:
            continue
        if now - ts > within_sec:
            break
        out.append(rec)
        if len(out) >= limit:
            break
    return out


def _record_extract(rec: dict, status: str, text: str, label: str) -> None:
    """抽取结果写回 learn 记录；成功文本落 learn_files/ 供 drafter 引用。"""
    rec["extract_status"] = status
    if not text:
        return
    rec["text_preview"] = text[:_TEXT_PREVIEW_CHARS]
    try:
        out_dir = _LOG_DIR / "learn_files"
        out_dir.mkdir(parents=True, exist_ok=True)
        safe = re.sub(r"[^\w一-鿿.-]+", "_", label)[:80] or "file"
        out_path = out_dir / f"{rec['ts'][:10]}_{rec['mid'][-8:]}_{safe}.txt"
        out_path.write_text(text[:_EXTRACT_FILE_CHARS], encoding="utf-8")
        rec["file_path"] = out_path.name
    except Exception as exc:
        print(f"[learn write failed] {exc}", file=sys.stderr)


# ---------- 飞书云文档 ----------

_DOC_LINK_RE = re.compile(
    r"https?://[\w.-]*(?:feishu\.cn|larksuite\.com|larkoffice\.com)/"
    r"(docx|wiki|docs|file|sheets|base|slides|mindnotes|minutes)/([A-Za-z0-9]{10,})"
)

# 可直接抽纯文本的类型；其余记录但不抓内容
_DOC_FETCHABLE = {"docx", "wiki"}


def extract_doc_links(message_type: str, content: str) -> list[dict]:
    """从 text/post 消息体提取飞书云文档链接。

    返回 [{doc_type, token, url}]，按 URL 去重。text 消息扫正则；
    post 额外收集 <a href> 元素（飞书把粘贴的链接渲染成 a 标签）。
    """
    try:
        body = json.loads(content or "{}")
    except (json.JSONDecodeError, TypeError):
        return []
    haystacks: list[str] = []
    if message_type == "text":
        haystacks.append(str(body.get("text", "")))
    elif message_type == "post":
        def walk(node):
            if isinstance(node, dict):
                if node.get("tag") == "a" and node.get("href"):
                    haystacks.append(str(node["href"]))
                if node.get("tag") == "text" and node.get("text"):
                    haystacks.append(str(node["text"]))
                for v in node.values():
                    walk(v)
            elif isinstance(node, list):
                for v in node:
                    walk(v)
        walk(body.get("content", []))
    seen: set[str] = set()
    out: list[dict] = []
    for hay in haystacks:
        for m in _DOC_LINK_RE.finditer(hay):
            doc_type, token = m.group(1), m.group(2)
            url = m.group(0)
            if url in seen:
                continue
            seen.add(url)
            out.append({"doc_type": doc_type, "token": token, "url": url})
    return out


def _api_get(settings: Settings, path: str, params: dict | None = None) -> dict | None:
    tok = _tenant_token(settings)
    if not tok:
        return None
    try:
        r = httpx.get(
            f"https://open.feishu.cn/open-apis{path}",
            params=params or {},
            headers={"Authorization": f"Bearer {tok}"},
            timeout=30,
        )
        if r.status_code == 403:
            return {"_http": 403}
        return r.json()
    except Exception as exc:
        print(f"[learn doc api failed] {exc}", file=sys.stderr)
        return None


def _doc_api_status(resp: dict | None) -> str | None:
    """resp 异常时返回 status 字符串；正常返回 None。"""
    if resp is None:
        return "api-error"
    if resp.get("_http") == 403:
        return "no-permission"
    code = resp.get("code", 0)
    if code == 0:
        return None
    # 飞书云文档错误码映射（1770032 无权限 / 1770033 超限 / 99991400 限频）
    return {1770032: "no-permission", 1770033: "too-large", 99991400: "rate-limited"}.get(
        code, f"api:{code}"
    )


def _fetch_doc_text(settings: Settings, doc_type: str, token: str) -> dict:
    """返回 {status, text, title, resolved_type}。resolved_type 是 wiki 解析后的真实类型。"""
    if doc_type == "wiki":
        node = _api_get(settings, "/wiki/v2/spaces/get_node", {"token": token})
        st = _doc_api_status(node)
        if st:
            return {"status": st, "text": "", "title": "", "resolved_type": "wiki"}
        n = (node or {}).get("data", {}).get("node", {}) or {}
        obj_type, obj_token = n.get("obj_type", ""), n.get("obj_token", "")
        title = n.get("title", "") or ""
        if obj_type != "docx":
            return {"status": f"unsupported:wiki-{obj_type or 'unknown'}",
                    "text": "", "title": title, "resolved_type": obj_type}
        doc_type, token = "docx", obj_token
        resp = _api_get(settings, f"/docx/v1/documents/{token}/raw_content")
        st = _doc_api_status(resp)
        if st:
            return {"status": st, "text": "", "title": title, "resolved_type": "docx"}
        return {"status": "ok", "text": (resp or {}).get("data", {}).get("content", "") or "",
                "title": title, "resolved_type": "docx"}
    if doc_type == "docx":
        meta = _api_get(settings, f"/docx/v1/documents/{token}")
        title = ""
        if meta and not meta.get("_http") and meta.get("code", 1) == 0:
            title = (meta.get("data") or {}).get("document", {}).get("title", "") or ""
        resp = _api_get(settings, f"/docx/v1/documents/{token}/raw_content")
        st = _doc_api_status(resp)
        if st:
            return {"status": st, "text": "", "title": title, "resolved_type": "docx"}
        return {"status": "ok", "text": (resp or {}).get("data", {}).get("content", "") or "",
                "title": title, "resolved_type": "docx"}
    return {"status": f"unsupported:{doc_type}", "text": "", "title": "",
            "resolved_type": doc_type}


def capture_docs(settings: Settings, msg, sender) -> list[dict]:
    """抽取消息内全部云文档链接，逐条抓取并写 learn 记录。

    返回 [{doc_type, token, url, status, title}]——供调用方拼回执。
    受 LEARN_DOCS 控制。
    """
    links = extract_doc_links(getattr(msg, "message_type", ""), getattr(msg, "content", "") or "")
    if not links or not getattr(settings, "learn_docs", True):
        return []
    results = []
    for link in links:
        rec = _base_record(msg, sender)
        rec.update({"kind": "doc", "url": link["url"],
                    "doc_type": link["doc_type"], "doc_token": link["token"]})
        r = _fetch_doc_text(settings, link["doc_type"], link["token"])
        rec["title"] = r["title"]
        rec["resolved_type"] = r["resolved_type"]
        _record_extract(rec, r["status"], r["text"], r["title"] or link["token"])
        _append_learn_log(rec)
        results.append({
            "doc_type": link["doc_type"], "resolved_type": r["resolved_type"],
            "token": link["token"], "url": link["url"],
            "status": r["status"], "title": r["title"], "chars": len(r["text"]),
        })
    return results


_ACK_STATUS = {
    "ok": "已抽取 {chars} 字进入知识学习队列",
    "no-permission": "无阅读权限——请把文档链接权限设为「组织内可阅读」，或把机器人加为文档协作者",
    "rate-limited": "接口限频，稍后重发链接即可",
    "too-large": "文档超出抽取上限",
}


def format_doc_ack(results: list[dict]) -> str:
    """定向消息含文档链接时的回执文案。"""
    lines = []
    for r in results:
        label = f"《{r['title']}》" if r["title"] else f"{r['doc_type']}:{r['token'][:8]}…"
        dtype = r["resolved_type"] if r["resolved_type"] != r["doc_type"] else r["doc_type"]
        status = r["status"]
        if status.startswith("unsupported"):
            detail = f"暂不支持 {dtype} 类型（当前支持 docx / wiki）"
        elif status.startswith("api:"):
            detail = f"接口报错 {status}"
        else:
            detail = _ACK_STATUS.get(status, status).format(chars=r["chars"])
        lines.append(f"· {label}（{dtype}）→ {detail}")
    return "已识别云文档链接：\n" + "\n".join(lines) + "\n学完后可直接向我提问。"

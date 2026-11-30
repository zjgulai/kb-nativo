"""kb_bot 纯函数回归测试（无网络、无 lark 依赖）。

bot.py 本体因顶层 import lark_oapi 无法在测试环境导入；
其可测逻辑已抽至 textops.py，本文件覆盖：
- textops：指代判定、反馈分类收窄、术语映射、会话键、出处生成、澄清文案无内部路径
- learn：消息文本提取、附件键名解析、按扩展名抽取、采集范围门控
- llm：上下文组装与历史块
- experience_drafter：learn 日志聚合为伪问题桶
"""

from __future__ import annotations

import json
import time
from types import SimpleNamespace

import pytest

import experience_drafter as drafter
from kb_bot import learn, textops
from kb_bot.config import Settings
from kb_bot.llm import _history_block, build_user_msg


def _settings(**kw) -> Settings:
    base = dict(
        lark_app_id="cli_x",
        lark_app_secret="s",
        llm_base_url="https://x/v1",
        llm_api_key="k",
        llm_model="m",
        kb_root="/tmp/kb",
    )
    base.update(kw)
    return Settings(**base)


def _msg(**kw) -> SimpleNamespace:
    base = dict(message_id="m1", chat_id="oc_1", chat_type="group",
                message_type="text", content="", parent_id="")
    base.update(kw)
    return SimpleNamespace(**base)


def _sender(open_id="ou_1") -> SimpleNamespace:
    return SimpleNamespace(sender_id=SimpleNamespace(open_id=open_id, union_id=""))


# ---------- textops：反馈分类收窄（W1.3） ----------

class TestFeedbackClassify:
    @pytest.mark.parametrize("text", ["不对", "这个错了", "有误", "👎", "❌ 错误"])
    def test_down_beats_up(self, text):
        verdict, comment = textops.classify_feedback(text)
        assert verdict == "down"
        assert comment == text.strip()

    @pytest.mark.parametrize("text", ["👍", "有用", "正确", "✅ 好评"])
    def test_up(self, text):
        verdict, comment = textops.classify_feedback(text)
        assert verdict == "up"
        assert comment == ""

    def test_comment(self):
        verdict, comment = textops.classify_feedback("这个讲得还行")
        assert verdict == "comment"

    @pytest.mark.parametrize("text", [
        "上面说的第2点能展开吗",   # 指代 → 追问
        "继续",                    # 续写
        "这个问题再详细说说",      # 含「这个」
        "第3项是什么",             # 序号指代
    ])
    def test_ref_words_not_feedback(self, text):
        assert textops.is_feedback_reply(text) is False

    def test_long_comment_not_feedback(self):
        text = "我觉得这段回答里关于岗位契约的解释还可以再补充一些更具体的细节说明"
        assert len(text) > 30
        assert textops.is_feedback_reply(text) is False

    @pytest.mark.parametrize("text", ["不对", "👍", "错了", "还行", "好的谢谢"])
    def test_short_feedback_accepted(self, text):
        assert textops.is_feedback_reply(text) is True


# ---------- textops：指代与检索改写（W1.2） ----------

class TestContext:
    @pytest.mark.parametrize("q", ["上面说的", "它是什么", "第2项", "展开说说", "ab"])
    def test_needs_context(self, q):
        assert textops.needs_context(q) is True

    @pytest.mark.parametrize("q", ["八阶段协同协议是什么", "AGT-032 的职责"])
    def test_no_context_needed(self, q):
        assert textops.needs_context(q) is False

    def _hist(self):
        return [
            {"q": "Sage 的组织结构是什么", "a": "……", "ts": time.time()},
            {"q": "53 个席位怎么分工", "a": "……", "ts": time.time()},
        ]

    def test_effective_query_rewrites_anaphora(self):
        eq = textops.effective_query("上面第2个席位呢", self._hist())
        assert "53 个席位怎么分工" in eq
        assert eq.endswith("上面第2个席位呢")

    def test_effective_query_passthrough_normal(self):
        q = "八阶段协同协议是什么"
        assert textops.effective_query(q, self._hist()) == q

    def test_effective_query_no_history(self):
        assert textops.effective_query("上面说的", []) == "上面说的"

    def test_session_key_p2p(self):
        key = textops.session_key(_msg(chat_type="p2p"), _sender("ou_a"))
        assert key == ("p2p", "ou_a")

    def test_session_key_group(self):
        key = textops.session_key(_msg(chat_type="group", chat_id="oc_g"), _sender("ou_a"))
        assert key == ("oc_g", "ou_a")

    def test_session_key_no_sender(self):
        key = textops.session_key(_msg(chat_type="p2p"), None)
        assert key == ("p2p", "")

    @pytest.mark.parametrize("q", ["继续", "接着", "  继续  ", "continue", "继续。"])
    def test_continue_re(self, q):
        assert textops.CONTINUE_RE.match(q)

    @pytest.mark.parametrize("q", ["继续说吧", "请继续讲第三点", "继续下去"])
    def test_continue_re_rejects_suffix(self, q):
        assert textops.CONTINUE_RE.match(q) is None


# ---------- textops：术语映射与出处（W1.1/W2.5） ----------

class TestOutput:
    def test_term_map_dsh(self):
        assert textops.apply_term_map("DSH 是运行时") == "底座运行时 是运行时"

    def test_term_map_boundary(self):
        assert textops.apply_term_map("ADSHB 不含") == "ADSHB 不含"

    def test_term_map_noop(self):
        assert textops.apply_term_map("普通文本") == "普通文本"

    def test_sources_dedup_and_order(self):
        hits = [
            (SimpleNamespace(source="qa/A.md"), 9.0),
            (SimpleNamespace(source="qa/B.md"), 8.0),
            (SimpleNamespace(source="qa/A.md"), 7.0),
            (SimpleNamespace(source=""), 6.0),
        ]
        out = textops.sources_from_hits(hits)
        assert out == "来源：qa/A.md\n来源：qa/B.md"

    def test_sources_empty(self):
        assert textops.sources_from_hits([]) == ""

    def test_clarify_has_no_internal_paths(self):
        # 回归：用户面文案不得露出仓内路径/文件名
        for bad in ("qa/", "COVERAGE", ".md", "docs/", "kb-nativo", "DSH"):
            assert bad not in textops.CLARIFY_TEXT, bad


# ---------- learn：消息与附件（W4） ----------

class TestLearnExtract:
    def test_text_message(self):
        content = json.dumps({"text": "  八阶段是什么  "})
        assert learn.extract_text("text", content) == "八阶段是什么"

    def test_text_empty(self):
        assert learn.extract_text("text", json.dumps({"text": "  "})) is None

    def test_post_message(self):
        body = {
            "title": "标题",
            "content": [[
                {"tag": "text", "text": "第一段"},
                {"tag": "a", "text": "链接", "href": "x"},
                {"tag": "text", "text": "第二段"},
            ]],
        }
        out = learn.extract_text("post", json.dumps(body))
        assert out.startswith("标题")
        assert "第一段" in out and "第二段" in out

    def test_unknown_type(self):
        assert learn.extract_text("sticker", "{}") is None

    def test_bad_json(self):
        assert learn.extract_text("text", "not-json") is None

    def test_file_key_image(self):
        body = {"image_key": "img_1", "file_name": "pic.png"}
        assert learn._file_key_and_name("image", json.dumps(body)) == ("img_1", "pic.png", "image")

    def test_file_key_file(self):
        body = {"file_key": "fk_1", "file_name": "报告.pdf"}
        assert learn._file_key_and_name("file", json.dumps(body)) == ("fk_1", "报告.pdf", "file")

    def test_file_key_bad_json(self):
        assert learn._file_key_and_name("file", "{") == ("", "", "file")

    def test_extract_txt(self):
        status, text = learn.extract_file_text("note.txt", "你好世界".encode())
        assert status == "ok" and text == "你好世界"

    def test_extract_image_skip(self):
        status, _ = learn.extract_file_text("p.png", b"\x89PNG")
        assert status == "image-skip"

    def test_extract_unsupported(self):
        status, _ = learn.extract_file_text("a.exe", b"MZ")
        assert status == "unsupported"

    def test_extract_no_ext(self):
        status, _ = learn.extract_file_text("README", b"x")
        assert status == "unsupported"


class TestLearnGate:
    def _capture(self, settings, msg, sender=None):
        """截获日志写入，避免测试落盘。"""
        recs = []
        orig = learn._append_learn_log
        learn._append_learn_log = recs.append
        try:
            ok = learn.capture_message(settings, msg, sender)
        finally:
            learn._append_learn_log = orig
        return ok, recs

    def _text_msg(self, **kw):
        return _msg(content=json.dumps({"text": "群聊里讨论八阶段协同"}), **kw)

    def test_scope_off_skips_group(self):
        ok, recs = self._capture(_settings(learn_scope="off"), self._text_msg())
        assert ok is False and recs == []

    def test_scope_all_captures_group(self):
        ok, recs = self._capture(_settings(learn_scope="all"), self._text_msg(), _sender())
        assert ok is True and recs[0]["kind"] == "message"

    def test_whitelist_miss(self):
        s = _settings(learn_scope="all", learn_chats="oc_other")
        ok, _ = self._capture(s, self._text_msg())
        assert ok is False

    def test_whitelist_hit(self):
        s = _settings(learn_scope="all", learn_chats="oc_1,oc_2")
        ok, _ = self._capture(s, self._text_msg())
        assert ok is True

    def test_p2p_always_captured(self):
        ok, recs = self._capture(
            _settings(learn_scope="off"),
            self._text_msg(chat_type="p2p"),
        )
        assert ok is True and recs[0]["chat_type"] == "p2p"

    def test_attachment_disabled(self):
        msg = _msg(message_type="file", content=json.dumps({"file_key": "k", "file_name": "a.pdf"}))
        ok, _ = self._capture(_settings(learn_scope="all", learn_attachments=False), msg)
        assert ok is False

    def test_image_metadata_only(self):
        msg = _msg(
            message_type="image",
            content=json.dumps({"image_key": "ik", "file_name": "p.png"}),
        )
        ok, recs = self._capture(_settings(learn_scope="all"), msg)
        assert ok is True
        assert recs[0]["kind"] == "attachment"
        assert recs[0]["extract_status"] == "image-skip"

    def test_attachment_no_key(self):
        msg = _msg(message_type="file", content=json.dumps({"file_name": "a.pdf"}))
        ok, recs = self._capture(_settings(learn_scope="all"), msg)
        assert ok is True and recs[0]["extract_status"] == "no-key"


# ---------- llm：上下文组装 ----------

class TestLlmBuild:
    def _chunks(self):
        c = SimpleNamespace(source="qa/X.md", text="资料正文")
        return [(c, 8.5)]

    def test_user_msg_has_context_and_question(self):
        msg = build_user_msg("问题A", self._chunks())
        assert "qa/X.md" in msg and "资料正文" in msg and "问题A" in msg

    def test_history_block(self):
        hist = [{"q": "之前的问题", "a": "之前的回答"}]
        msg = build_user_msg("上面的细节", self._chunks(), history=hist)
        assert "近期对话" in msg and "之前的问题" in msg

    def test_history_block_empty(self):
        assert _history_block(None) == ""
        assert _history_block([]) == ""


# ---------- experience_drafter：learn 聚合（W4→EXP 接入） ----------

class TestDrafterLearn:
    def _learn_rec(self, **kw):
        base = {"ts": "2026-11-30T10:00:00", "mid": "m1", "chat_id": "oc_1",
                "chat_type": "group", "kind": "message", "text": "hi", "_log": "x"}
        base.update(kw)
        return base

    def test_attachment_ok_bucket(self):
        recs = [self._learn_rec(
            kind="attachment", file_name="方案.pdf", extract_status="ok",
            text_preview="正文预览", file_path="f.txt",
        )]
        buckets = drafter._aggregate_learn(recs)
        assert len(buckets) == 1
        b = next(iter(buckets.values()))
        assert "方案.pdf" in b["question"]
        assert b["signals"]["attachment-learn"] == "high"
        assert "正文预览" in b["answer_excerpt"]

    def test_attachment_failed_medium(self):
        recs = [self._learn_rec(
            kind="attachment", file_name="a.pdf", extract_status="download-failed",
        )]
        b = next(iter(drafter._aggregate_learn(recs).values()))
        assert b["signals"]["attachment-learn"] == "medium"

    def test_attachment_idempotent_by_name(self):
        recs = [
            self._learn_rec(kind="attachment", file_name="a.pdf", extract_status="ok", mid="m1"),
            self._learn_rec(kind="attachment", file_name="a.pdf", extract_status="ok", mid="m2"),
        ]
        buckets = drafter._aggregate_learn(recs)
        assert len(buckets) == 1
        assert len(next(iter(buckets.values()))["occurrences"]) == 2

    def test_chat_digest_threshold(self):
        recs = [self._learn_rec(mid=f"m{i}") for i in range(25)]
        buckets = drafter._aggregate_learn(recs)
        assert len(buckets) == 1
        b = next(iter(buckets.values()))
        assert b["signals"]["chat-digest"] == "low"
        assert "25 条" in b["question"]

    def test_chat_below_threshold_no_bucket(self):
        recs = [self._learn_rec(mid=f"m{i}") for i in range(19)]
        assert drafter._aggregate_learn(recs) == {}

    def test_doc_bucket(self):
        recs = [self._learn_rec(
            kind="doc", title="投放 SOP", doc_type="docx",
            extract_status="ok", text_preview="正文", file_path="d.txt",
        )]
        b = next(iter(drafter._aggregate_learn(recs).values()))
        assert "投放 SOP" in b["question"]
        assert b["signals"]["doc-learn"] == "high"

    def test_doc_no_permission_medium(self):
        recs = [self._learn_rec(
            kind="doc", title="", doc_token="tok1", doc_type="docx",
            extract_status="no-permission",
        )]
        b = next(iter(drafter._aggregate_learn(recs).values()))
        assert b["signals"]["doc-learn"] == "medium"


# ---------- learn：HTML 附件（W4 v2） ----------

class TestHtmlExtract:
    def test_strip_basic(self):
        out = learn.strip_html("<p>第一段</p><p>第二段</p>")
        assert "第一段" in out and "第二段" in out and "<" not in out

    def test_strip_script_style(self):
        out = learn.strip_html("<style>x{}</style><script>y()</script><p>正文</p>")
        assert "正文" in out and "x{}" not in out and "y()" not in out

    def test_strip_entities(self):
        assert "A&B" in learn.strip_html("<p>A&amp;B</p>")

    def test_extract_html_file(self):
        status, text = learn.extract_file_text(
            "page.html", "<html><body><h1>标题</h1><p>内容</p></body></html>".encode()
        )
        assert status == "ok" and "标题" in text and "内容" in text


# ---------- learn：飞书云文档（W4 v2） ----------

class TestDocLinks:
    DOCX = "https://xx.feishu.cn/docx/doxbcmEtbFrbbq10nPNu8gabcef"
    WIKI = "https://xx.feishu.cn/wiki/wikcnJLIzbAptN4cMQrQoewaLc"

    def test_text_docx(self):
        c = json.dumps({"text": f"看下这个 {self.DOCX}?from=xx"})
        links = learn.extract_doc_links("text", c)
        assert links == [{"doc_type": "docx", "token": "doxbcmEtbFrbbq10nPNu8gabcef",
                          "url": self.DOCX}]

    def test_text_wiki(self):
        c = json.dumps({"text": self.WIKI})
        assert learn.extract_doc_links("text", c)[0]["doc_type"] == "wiki"

    def test_post_a_href(self):
        body = {"content": [[{"tag": "a", "text": "文档", "href": self.DOCX}]]}
        links = learn.extract_doc_links("post", json.dumps(body))
        assert links[0]["doc_type"] == "docx"

    def test_post_text_url(self):
        body = {"content": [[{"tag": "text", "text": f"资料 {self.WIKI}"}]]}
        assert learn.extract_doc_links("post", json.dumps(body))[0]["doc_type"] == "wiki"

    def test_dedup(self):
        c = json.dumps({"text": f"{self.DOCX} {self.DOCX}"})
        assert len(learn.extract_doc_links("text", c)) == 1

    def test_non_feishu_ignored(self):
        c = json.dumps({"text": "https://example.com/docx/abc12345678"})
        assert learn.extract_doc_links("text", c) == []

    def test_unsupported_type_detected(self):
        c = json.dumps({"text": "https://xx.feishu.cn/sheets/shtcnABC12345678"})
        links = learn.extract_doc_links("text", c)
        assert links[0]["doc_type"] == "sheets"

    def test_no_link(self):
        assert learn.extract_doc_links("text", json.dumps({"text": "没有链接"})) == []
        assert learn.extract_doc_links("text", "bad-json") == []


class TestDocApiStatus:
    def test_ok(self):
        assert learn._doc_api_status({"code": 0, "data": {}}) is None

    def test_http_403(self):
        assert learn._doc_api_status({"_http": 403}) == "no-permission"

    def test_biz_codes(self):
        assert learn._doc_api_status({"code": 1770032}) == "no-permission"
        assert learn._doc_api_status({"code": 1770033}) == "too-large"
        assert learn._doc_api_status({"code": 99991400}) == "rate-limited"
        assert learn._doc_api_status({"code": 12345}) == "api:12345"

    def test_none_resp(self):
        assert learn._doc_api_status(None) == "api-error"


class TestDocAck:
    def test_ok_line(self):
        text = learn.format_doc_ack([
            {"doc_type": "docx", "resolved_type": "docx", "token": "t"*12,
             "url": "u", "status": "ok", "title": "SOP", "chars": 500},
        ])
        assert "《SOP》" in text and "500" in text

    def test_no_permission_hint(self):
        text = learn.format_doc_ack([
            {"doc_type": "wiki", "resolved_type": "docx", "token": "t"*12,
             "url": "u", "status": "no-permission", "title": "", "chars": 0},
        ])
        assert "组织内可阅读" in text or "协作者" in text

    def test_unsupported(self):
        text = learn.format_doc_ack([
            {"doc_type": "sheets", "resolved_type": "sheets", "token": "t"*12,
             "url": "u", "status": "unsupported:sheets", "title": "", "chars": 0},
        ])
        assert "暂不支持" in text


class TestCaptureDocs:
    def _capture(self, settings, msg, fetch_result):
        recs = []
        orig_log, orig_fetch = learn._append_learn_log, learn._fetch_doc_text
        learn._append_learn_log = recs.append
        learn._fetch_doc_text = lambda s, t, k: fetch_result
        try:
            results = learn.capture_docs(settings, msg, None)
        finally:
            learn._append_learn_log, learn._fetch_doc_text = orig_log, orig_fetch
        return results, recs

    def _doc_msg(self, **kw):
        c = json.dumps({"text": "https://xx.feishu.cn/docx/doxbcmEtbFrbbq10nPNu8gabcef"})
        return _msg(content=c, **kw)

    def test_learn_docs_off(self):
        ok, _ = self._capture(
            _settings(learn_docs=False), self._doc_msg(),
            {"status": "ok", "text": "x", "title": "t", "resolved_type": "docx"},
        )
        assert ok == []

    def test_no_links(self):
        ok, recs = self._capture(
            _settings(), _msg(content=json.dumps({"text": "无链接"})),
            {"status": "ok", "text": "x", "title": "t", "resolved_type": "docx"},
        )
        assert ok == [] and recs == []

    def test_docx_ok(self):
        results, recs = self._capture(
            _settings(), self._doc_msg(),
            {"status": "ok", "text": "正文内容", "title": "投放SOP", "resolved_type": "docx"},
        )
        assert results[0]["status"] == "ok" and results[0]["chars"] == 4
        rec = recs[0]
        assert rec["kind"] == "doc" and rec["title"] == "投放SOP"
        assert rec["extract_status"] == "ok" and "text_preview" in rec

    def test_no_permission_recorded(self):
        results, recs = self._capture(
            _settings(), self._doc_msg(),
            {"status": "no-permission", "text": "", "title": "", "resolved_type": "docx"},
        )
        assert results[0]["status"] == "no-permission"
        assert recs[0]["extract_status"] == "no-permission"

    def test_capture_message_with_link(self):
        """群消息含文档链接 → 消息与文档两条 learn 记录。"""
        recs = []
        orig_log, orig_fetch = learn._append_learn_log, learn._fetch_doc_text
        learn._append_learn_log = recs.append
        learn._fetch_doc_text = lambda s, t, k: {
            "status": "ok", "text": "正文", "title": "T", "resolved_type": "docx"}
        try:
            ok = learn.capture_message(_settings(learn_scope="all"), self._doc_msg())
        finally:
            learn._append_learn_log, learn._fetch_doc_text = orig_log, orig_fetch
        assert ok is True
        kinds = {r["kind"] for r in recs}
        assert kinds == {"message", "doc"}


# ---------- learn：学习意图与回执（W4 v3） ----------

class TestLearnRequest:
    @pytest.mark.parametrize("q", [
        "学习一下这本书", "学习一下这份文件", "学一下这个", "学习一下整个群的聊天记录",
        "帮我记住这个结论", "学习一下这份指南", "学习一下", "录入这份资料",
    ])
    def test_learn_intent(self, q):
        assert textops.is_learn_request(q) is True

    @pytest.mark.parametrize("q", [
        "学习 Native Agent 方法论", "这本书讲什么", "学习资料推荐什么书比较好",
        "八阶段协同协议是什么", "", "学 Python 的路线应该怎么规划比较好",
    ])
    def test_not_learn_intent(self, q):
        assert textops.is_learn_request(q) is False


class TestAckText:
    def test_ok(self):
        t = learn.attachment_ack_text({"file_name": "a.pdf", "extract_status": "ok"})
        assert "a.pdf" in t and "学习队列" in t

    def test_download_failed(self):
        t = learn.attachment_ack_text({"file_name": "a.pdf", "extract_status": "download-failed"})
        assert "下载失败" in t

    def test_unsupported(self):
        t = learn.attachment_ack_text({"file_name": "a.exe", "extract_status": "unsupported"})
        assert "暂不支持" in t

    def test_status_desc_no_permission(self):
        assert "组织内可阅读" in learn.status_desc("no-permission")


class TestRecentCaptures:
    def _write_log(self, tmp_path, recs):
        learn_dir = tmp_path
        day = learn.datetime.date.today().isoformat()
        (learn_dir / f"learn-{day}.jsonl").write_text(
            "\n".join(json.dumps(r) for r in recs), encoding="utf-8")

    def _rec(self, **kw):
        base = {"ts": learn.datetime.datetime.now().isoformat(timespec="seconds"),
                "mid": "m", "chat_id": "oc_1", "kind": "attachment",
                "file_name": "a.pdf", "extract_status": "ok"}
        base.update(kw)
        return base

    def test_recent_found(self, tmp_path):
        orig = learn._LOG_DIR
        learn._LOG_DIR = tmp_path
        try:
            self._write_log(tmp_path, [self._rec(), self._rec(kind="message", text="hi")])
            out = learn.recent_captures("oc_1")
        finally:
            learn._LOG_DIR = orig
        assert len(out) == 1 and out[0]["kind"] == "attachment"

    def test_other_chat_excluded(self, tmp_path):
        orig = learn._LOG_DIR
        learn._LOG_DIR = tmp_path
        try:
            self._write_log(tmp_path, [self._rec(chat_id="oc_other")])
            assert learn.recent_captures("oc_1") == []
        finally:
            learn._LOG_DIR = orig

    def test_no_log_file(self, tmp_path):
        orig = learn._LOG_DIR
        learn._LOG_DIR = tmp_path
        try:
            assert learn.recent_captures("oc_1") == []
        finally:
            learn._LOG_DIR = orig

    def test_old_entries_skipped(self, tmp_path):
        orig = learn._LOG_DIR
        learn._LOG_DIR = tmp_path
        try:
            old = (learn.datetime.datetime.now() - learn.datetime.timedelta(hours=2)
                   ).isoformat(timespec="seconds")
            self._write_log(tmp_path, [self._rec(ts=old)])
            assert learn.recent_captures("oc_1", within_sec=600) == []
        finally:
            learn._LOG_DIR = orig

"""纯文本/会话判定工具——无 lark/网络依赖，供 bot.py 与单元测试共用。

指代词、反馈分类、会话键、出处渲染、术语映射与用户面文案集中在此，
改动一处即同时影响应答链路与测试断言。
"""

from __future__ import annotations

import re

# 指代/续问词：命中则该轮视为追问而非反馈，且检索用历史改写
REF_RE = re.compile(
    r"上面|前[面文]|刚才|这个|这项|该[项条段层]|它|其[中他]|第\s*[0-9一二三四五六七八九十]+\s*[项条段步层点号]|继续|接着|展开|详细[说讲]|再说"
)
CONTINUE_RE = re.compile(r"^\s*(继续|接着|continue)\s*。?\s*$", re.I)

# 用户面文案——不得含内部路径/仓内文件名
CLARIFY_TEXT = (
    "知识库暂时没有找到相关资料。\n\n"
    "我能回答的范围：\n"
    "· AI Native 组织设计：岗位分身、场景、契约、协同协议\n"
    "· Native Agent 工程方法：0→1 搭建、评估纪律、失败图鉴\n"
    "· Sage 产品对照案例（方法论级）\n\n"
    "可以这样问：\n"
    "· 「AGT-032 和 AGT-035 怎么交接？」\n"
    "· 「八阶段协同协议是什么？」\n"
    "· 「SCN-011 广告投放场景里谁负责什么？」\n\n"
    "补充具体对象或关键词，我再帮你查。"
)

# 输出层术语映射：底座内部名 → 对外公共名（会议决定产品面不出现内部代号）
TERM_MAP = [
    (re.compile(r"\bDSH\b"), "底座运行时"),
]

DOWN_MARKS = ("不对", "错", "有误", "👎", "❌", "错误")
UP_MARKS = ("👍", "有用", "正确", "✅", "好评", "不错")

# 学习意图：用户说「学习一下这份文件/这本书」是投喂请求不是问题。
# 双通道判定——「动词+一下」口语结构；或祈使动词开头 + 指向词（这/群里/文件…），
# 「资料/书」等泛名词不算指向，避免误吞「学习资料推荐什么书」这类真问题。
LEARN_YIXIA_RE = re.compile(r"(学习|学|记|整理)(一下|下)")
_LEARN_VERB_RE = re.compile(r"^(?:请|帮我|麻烦|可以|你能|你可以|你)?\s*(学习|学|记住|录入|吸收|收录|归档|整理)")
LEARN_DEIXIS = (
    "这", "那份", "上面", "前面", "刚才", "刚", "群里", "群",
    "记录", "文件", "文档", "链接", "云文档", "pdf",
)


def is_learn_request(question: str) -> bool:
    q = question.strip()
    if not q or len(q) > 30:
        return False
    if LEARN_YIXIA_RE.search(q):
        return True
    return bool(_LEARN_VERB_RE.match(q) and any(d in q for d in LEARN_DEIXIS))


def classify_feedback(text: str) -> tuple[str, str]:
    """把回复文本判成 (verdict, comment)。down 优先于 up（"不对"含"对"）。"""
    t = text.strip()
    if any(m in t for m in DOWN_MARKS):
        return "down", t
    if any(m in t for m in UP_MARKS):
        return "up", ""
    return "comment", t


def is_feedback_reply(text: str) -> bool:
    """回复已答消息时是否按反馈处理：指代/续问词与超过 30 字的文本视为追问。"""
    t = text.strip()
    if REF_RE.search(t):
        return False
    verdict, _ = classify_feedback(t)
    if verdict == "comment" and len(t) > 30:
        return False
    return True


def apply_term_map(text: str) -> str:
    for pat, repl in TERM_MAP:
        text = pat.sub(repl, text)
    return text


def session_key(msg, sender) -> tuple[str, str]:
    """会话键：私聊按 sender，群聊按 (chat_id, sender)。msg/sender 均为鸭子类型。"""
    sid = ""
    s = getattr(sender, "sender_id", None)
    if s is not None:
        sid = getattr(s, "open_id", "") or getattr(s, "union_id", "") or ""
    if getattr(msg, "chat_type", "") == "p2p":
        return ("p2p", sid)
    return (getattr(msg, "chat_id", "") or "", sid)


def needs_context(question: str) -> bool:
    return bool(REF_RE.search(question)) or len(question.strip()) <= 6


def effective_query(question: str, history: list[dict]) -> str:
    """指代/极短问句 → 用近期问题拼接改写检索 query。"""
    if history and needs_context(question):
        prior = "；".join(t["q"] for t in history[-2:])
        return f"{prior}；{question}"
    return question


def sources_from_hits(hits: list) -> str:
    """出处由代码按命中 chunk 生成——不依赖模型在末尾写，截断也丢不了。"""
    seen: set[str] = set()
    out: list[str] = []
    for c, _s in hits:
        if c.source and c.source not in seen:
            seen.add(c.source)
            out.append(f"来源：{c.source}")
    return "\n".join(out)

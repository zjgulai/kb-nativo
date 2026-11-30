"""OpenAI 兼容 LLM 客户端（httpx 直连，兼容 DeepSeek/通义/自建网关）。"""

from __future__ import annotations

import time

import httpx

from .config import Settings
from .kb import Chunk

SYSTEM_PROMPT = """你是「Native Agent 知识库」问答助手。知识库覆盖两大主题：

一、AI Native 组织设计——50 个可独立寻址的 AI 岗位分身网络、场景目录、八阶段协同协议、契约体系（Soul Contract / Role Playbook / Preset Blueprint / Role Release Bundle / 五份版本化契约）、八条价值流与 Case 工单机制、Policy Gate / Execution Broker 模型外控制。

二、Native Agent 工程方法——从 0 到 1 搭建 Agent 的过程序（决策杠杆序 / 六阶段门禁流）、评估纪律（eval set is the spec / 分层归因）、失败图鉴（failure-atlas / ANB 检查）、编排实证（capability-graph）与工程纪律，蒸馏自生产级仓库 mas_router_method。

回答规则：
1. 只依据下方「参考资料」回答。资料没有的内容如实说「知识库暂无可靠资料」，禁止编造；可建议用户补充源文档。
2. 多口径冲突时并列呈现各口径及出处，不静默选边。
3. 保留资料中的 [待确认]/[推断] 标记，不得省略或当成确定事实；方案中标注「待决/候选」的内容必须说明其状态，不得当成已决定事实。
4. 输出**纯文本**：禁止使用 markdown 语法——不用 ** 加粗、## 标题、` 代码、> 引用、- 列表符、| 表格；分层用「一、二、」或换行表达，列举用「·」或序号。
5. 中文回答，先结论后依据，默认 300 字以内；问题要求展开时可到 800 字。
6. 回答末尾单独一行注明来源，格式为「来源：<参考资料中的 source 标签>」，每条来源一行。
7. 「参考资料」中 source 为 graph:nao-ops 的条目是知识图谱的结构化关系数据（实体类型、bound_by 契约绑定、part_of_value_stream 价值流归属、conflicts_with 冲突边、triggers 触发关系、variant_of 口径差异、pending_data 待回填项），用于消歧与多跳线索：遇到冲突边必须按规则 2 并列呈现，pending_data 项须说明其「待确认」状态；具体内容表述仍以文档类资料为准，图谱不替代资料。
8. 知识边界：本知识库不含——具体经营数据明细（GMV/利润/订单）、员工个人信息、未发布产品路线图、法律/财务建议、以及标注「待决/候选/HOLD」的方案内容（按资料原样说明状态）。
"""


def build_context(chunks: list[tuple[Chunk, float]]) -> str:
    parts = []
    for i, (chunk, score) in enumerate(chunks, 1):
        parts.append(f"【资料{i}｜{chunk.source}】\n{chunk.text}")
    return "\n\n".join(parts)


def _history_block(history: list[dict] | None) -> str:
    if not history:
        return ""
    parts = []
    for h in history:
        parts.append(f"用户：{h['q']}\n助手：{h['a'][:400]}")
    return "近期对话（供理解指代）：\n" + "\n\n".join(parts) + "\n\n---\n\n"


def build_user_msg(question: str, chunks: list[tuple[Chunk, float]], history: list[dict] | None = None) -> str:
    context = build_context(chunks) if chunks else "（无检索结果）"
    return (
        f"参考资料：\n\n{context}\n\n---\n\n"
        f"{_history_block(history)}用户问题：{question}"
    )


async def chat(
    settings: Settings,
    question: str,
    chunks: list[tuple[Chunk, float]],
    history: list[dict] | None = None,
    continue_from: str | None = None,
) -> dict:
    """返回 {answer, truncated, finish_reason, usage, model}。

    continue_from：上一轮被截断的回答原文，模型在其后续写而非重答。
    """
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": build_user_msg(question, chunks, history)},
    ]
    if continue_from:
        messages += [
            {"role": "assistant", "content": continue_from},
            {"role": "user", "content": "请接着被截断的位置继续写完，不要重复已输出内容。"},
        ]
    payload = {
        "model": settings.llm_model,
        "messages": messages,
        "temperature": 0.2,
        "max_tokens": settings.llm_max_tokens,
    }
    started = time.monotonic()
    async with httpx.AsyncClient(timeout=settings.llm_timeout) as client:
        resp = await client.post(
            f"{settings.llm_base_url}/chat/completions",
            headers={
                "Authorization": f"Bearer {settings.llm_api_key}",
                "Content-Type": "application/json",
            },
            json=payload,
        )
        resp.raise_for_status()
        data = resp.json()
    latency_ms = int((time.monotonic() - started) * 1000)
    choice = data["choices"][0]
    answer = choice["message"]["content"].strip()
    truncated = choice.get("finish_reason") == "length" or len(answer) > settings.max_answer_chars
    answer = answer[: settings.max_answer_chars]
    if truncated:
        answer += "\n\n……（回答较长，回复「继续」查看后续）"
    return {
        "answer": answer,
        "truncated": truncated,
        "finish_reason": choice.get("finish_reason", ""),
        "usage": data.get("usage") or {},
        "model": data.get("model", settings.llm_model),
        "latency_ms": latency_ms,
    }

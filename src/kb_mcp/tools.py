"""5 个 MCP tool 的业务实现（纯函数，显式收 kb_root/log_dir，可测）。

- kb_search  复用 kb_ops.web.service.search（BM25 + mtime 缓存）
- kb_read    严格路径白名单：cards/、qa/、根级 *.md；拒绝 experience/graph/raw
- kb_graph   复用 graph_query.GraphIndex（与 bot 实体注入同源）
- kb_health  复用 service.stats/health（audit 有 120s 缓存）
- kb_feedback append fb-*.jsonl（channel="mcp"），experience_drafter 消费
"""

from __future__ import annotations

import datetime
import json
from pathlib import Path

_MAX_LIMIT = 10
_SNIPPET_CHARS = 900
_READ_MAX_CHARS = 40_000
# BM25 噪声地板：实测有效命中 ≥20，乱码查询峰值 ~6；低于此按零命中处理，
# 避免 agent 把弱相关片段当证据引用（bot 侧 bigram 有 MIN_SCORE=6.0 同义）
_MIN_SCORE = 8.0
_GRAPH_MAX_ENTITIES = 3
_GRAPH_MAX_NEIGHBORS = 12
_VERDICTS = {"up", "down", "comment"}

_KB_CACHE: dict[Path, tuple[float, object, object]] = {}


class ToolContractError(ValueError):
    """工具契约级失败（入参非法/权限拒绝/对象不存在）。

    消息以稳定错误码开头（INVALID_ARGUMENT/FORBIDDEN/NOT_FOUND）——SDK 把
    工具异常转成 isError:true 结果，消息原文即客户端可见文本；域内正常结果
    （零命中、未解析实体）不抛错，仍是成功响应。
    """


def _service():
    from kb_ops.paths import ensure_src_path
    ensure_src_path()
    from kb_ops.web import service
    return service


def _kb_bundle(root: Path):
    """(KnowledgeBase, BM25Index)，按 KB 内容签名缓存（与 service.search 同策略）。"""
    service = _service()
    sig = service._kb_signature(root)
    ent = _KB_CACHE.get(root)
    if ent is None or ent[0] != sig:
        from kb_bot.kb import KnowledgeBase
        from kb_ops.retrieval import build_index
        kb = KnowledgeBase(root)
        ent = (sig, kb, build_index(kb))
        _KB_CACHE[root] = ent
    return ent[1], ent[2]


# ---------------- kb_search ----------------

def kb_search(kb_root: Path, query: str, kind: str | None = None,
              limit: int = 5) -> str:
    service = _service()
    root = Path(kb_root)
    top_k = max(1, min(int(limit), _MAX_LIMIT))
    fetch = top_k * 4 if kind else top_k
    hits = service.search(root, query, top_k=fetch)
    hits = [h for h in hits if float(h.get("score", 0)) >= _MIN_SCORE]
    if kind:
        hits = [h for h in hits if h.get("kind") == kind][:top_k]
    else:
        hits = hits[:top_k]
    if not hits:
        return (f"检索「{query}」零命中。知识库未覆盖该主题——"
                "可尝试 kb_graph 查实体关系，或用 kb_feedback 记录缺口。")
    lines = [f"## 检索结果（{len(hits)} 条命中）", ""]
    for i, h in enumerate(hits, 1):
        text = str(h.get("text", "")).strip()
        if len(text) > _SNIPPET_CHARS:
            text = text[:_SNIPPET_CHARS] + "…"
        lines += [
            f"**{i}. [{h.get('kind')}] `{h.get('source')}`** — score {h.get('score')}",
            "",
            text,
            "",
        ]
    lines += [
        "---",
        "提示：以上为片段。需要全文用 `kb_read` 传 `source` 路径；"
        "问实体关系用 `kb_graph`；确认答案质量请用 `kb_feedback`。",
    ]
    return "\n".join(lines)


# ---------------- kb_read ----------------

def kb_read(kb_root: Path, path: str) -> str:
    root = Path(kb_root).resolve()
    raw = (path or "").strip()
    if not raw or raw.startswith("/") or ".." in raw.split("/"):
        raise ToolContractError(
            "INVALID_ARGUMENT: 路径非法：只接受 KB 根目录下的相对路径"
            "（如 cards/org-design/xxx.md）。")
    target = (root / raw).resolve()
    try:
        rel = target.relative_to(root)
    except ValueError:
        raise ToolContractError("FORBIDDEN: 路径越界：只允许访问知识库目录内文件。")
    parts = rel.parts
    allowed = (
        target.suffix == ".md"
        and (
            (len(parts) == 2 and parts[0] in {"cards", "qa"})
            or (len(parts) >= 3 and parts[0] == "cards")
            or (len(parts) == 1)
        )
    )
    if not allowed:
        raise ToolContractError(
            f"FORBIDDEN: 不可读 `{raw}`：白名单仅 cards/、qa/ 与根级 *.md；"
            "experience/（未审草稿）、graph/、raw/（原始快照）不对外开放。")
    if not target.is_file():
        raise ToolContractError(f"NOT_FOUND: `{raw}` 不存在于知识库。")
    text = target.read_text(encoding="utf-8")
    if len(text) > _READ_MAX_CHARS:
        text = text[:_READ_MAX_CHARS] + "\n\n…（截断，文件更长请查 workbench）"
    return f"# {rel.as_posix()}\n\n{text}"


# ---------------- kb_graph ----------------

def kb_graph(kb_root: Path, query: str) -> str:
    _service()  # 副作用：ensure_src_path
    from graph_query import GraphIndex
    g = GraphIndex(Path(kb_root) / "graph")
    hits = g.resolve(query, limit=_GRAPH_MAX_ENTITIES)
    if not hits:
        return (f"图谱中未解析到与「{query}」相关的实体。"
                "图谱覆盖岗位/场景/流程/契约等结构化实体；"
                "一般概念问题请改用 kb_search。")
    lines = [f"## 图谱实体（{len(hits)} 个命中）", ""]
    edge_count = 0
    for h in hits:
        lines.append(f"### {h.label}")
        lines.append(f"`{h.node_id}`｜{h.node_type}｜score {h.score}（{h.via}）")
        nbrs = g.neighbors(h.node_id)
        if not nbrs:
            lines.append("- （无邻居边）")
            continue
        for nb in nbrs:
            if edge_count >= _GRAPH_MAX_NEIGHBORS * len(hits):
                break
            direction = "→" if nb["direction"] == "out" else "←"
            rel = str(nb["relation"]).removeprefix("nao:")
            other = g._node_label(nb["other"])
            extra = f"（{nb['note']}）" if nb.get("note") else ""
            lines.append(f"- {direction} {rel} → {other}{extra}")
            edge_count += 1
        lines.append("")
    lines += ["---", "提示：边语义见 graph/schema/relations.json；"
              "需要原文证据用 kb_search/kb_read 复核。"]
    return "\n".join(lines)


# ---------------- kb_health ----------------

def kb_health(kb_root: Path) -> str:
    service = _service()
    root = Path(kb_root)
    st = service.stats(root)
    kb, _index = _kb_bundle(root)
    kinds: dict[str, int] = {}
    for c in kb.chunks:
        kinds[c.kind] = kinds.get(c.kind, 0) + 1
    try:
        audit = service.health(root)
        audit_state = audit.get("audit", {}).get("ok", audit.get("audit", {}).get("status", "?"))
    except Exception as exc:  # health 失败不阻塞基础指标
        audit_state = f"unavailable({exc})"
    lines = [
        "## KB-Nativo 健康",
        "",
        f"- chunks：{len(kb.chunks)} {kinds}",
        f"- cards：{st['cards']}（{st['card_clusters']} 集群）｜qa：{st['qa_entries']} 条 / {st['qa_files']} 文件",
        f"- graph：{st['graph_nodes']} 节点 / {st['graph_edges']} 边 / {st['graph_communities']} 社区",
        f"- audit：{audit_state}",
        "",
        "覆盖边界见 COVERAGE.md（kb_read 读根级文档）；"
        "检索质量问题请用 kb_feedback 反馈。",
    ]
    return "\n".join(lines)


# ---------------- kb_feedback ----------------

def kb_feedback(kb_root: Path, log_dir: Path, query: str, verdict: str,
                comment: str = "", tool_used: str = "", consumer: str = "") -> str:
    q = (query or "").strip()
    v = (verdict or "").strip().lower()
    if not q:
        raise ToolContractError(
            "INVALID_ARGUMENT: query 不能为空——反馈必须指明它针对哪条问题/检索。")
    if v not in _VERDICTS:
        raise ToolContractError(
            f"INVALID_ARGUMENT: verdict 仅支持 {'/'.join(sorted(_VERDICTS))}。")
    log_dir = Path(log_dir)
    log_dir.mkdir(parents=True, exist_ok=True)
    day = datetime.date.today().isoformat()
    rec = {
        "ts": datetime.datetime.now().isoformat(timespec="seconds"),
        "channel": "mcp",
        "consumer": consumer or "unknown",
        "query": q[:500],
        "verdict": v,
        "comment": (comment or "")[:500],
        "tool_used": (tool_used or "")[:100],
    }
    path = log_dir / f"fb-{day}.jsonl"
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return json.dumps({"schema_version": "1.0", "status": "recorded",
                       "ok": True, "recorded": rec["ts"],
                       "file": path.name}, ensure_ascii=False)

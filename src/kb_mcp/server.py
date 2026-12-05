"""FastMCP 装配：5 个 tool + server instructions + streamable-http app。

streamable_http_path="/"：容器内 MCP 端点即根路径 /，nginx 把
/kb/mcp/ 映射到 127.0.0.1:8012/，客户端 URL 为
https://agent.sagegogo.com/kb/mcp/。鉴权在 ConsumerAuthMiddleware
（auth.py），本模块不感知 token。

transport_security：SDK 默认仅在回环 host 下启用保护——本服务 host 是
0.0.0.0，必须显式给：Host 白名单（公网域名 + 回环/容器名变体）+
Origin 空表（无浏览器用例，带 Origin 的请求一律 403）。
"""

from __future__ import annotations

import datetime
import json
import sys
import time
from pathlib import Path

from . import tools
from .auth import current_consumer


def _log_call(log_dir: Path, tool: str, started: float, status: str) -> None:
    """per-consumer 调用遥测：mcp-YYYY-MM-DD.jsonl，与 qa/fb 同卷喂飞轮。"""
    try:
        log_dir.mkdir(parents=True, exist_ok=True)
        rec = {
            "ts": datetime.datetime.now().isoformat(timespec="seconds"),
            "channel": "mcp",
            "consumer": current_consumer.get() or "unknown",
            "tool": tool,
            "latency_ms": int((time.monotonic() - started) * 1000),
            "status": status,
        }
        day = datetime.date.today().isoformat()
        with (log_dir / f"mcp-{day}.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    except Exception as exc:
        print(f"[mcp log failed] {exc}", file=sys.stderr)


def _timed(log_dir: Path, tool: str, fn, *args, **kwargs):
    """执行 fn 并记录遥测；异常时 status=error 后原样抛出。"""
    t0 = time.monotonic()
    status = "ok"
    try:
        return fn(*args, **kwargs)
    except Exception:
        status = "error"
        raise
    finally:
        _log_call(log_dir, tool, t0, status)

INSTRUCTIONS = """KB-Nativo 是 AI Native 组织知识库（50 Agent 网络 / 岗位契约 / 场景规格 /
实施路径）。使用约定：

1. 先 `kb_search` 检索（可按 kind=card|qa|glossary 过滤），拿到 source 路径；
2. 需要全文证据用 `kb_read`（白名单：cards/、qa/、根级 *.md）；
3. 问实体关系/岗位归属/流程位置用 `kb_graph`；
4. 库状态用 `kb_health`；
5. 每次给出有依据的回答后，调 `kb_feedback`（verdict=up/down/comment）
   反馈质量——这是知识库飞轮的唯一外部信号通道。

纪律：只依据本库内容作答并注明来源路径；库内无据时明确说不知道，
不要编造；冲突口径并列呈现。"""


# transport_security allowed_hosts：nginx 透传 $http_host = 公网域名；
# 回环/容器名覆盖 8012 宿主机调试与容器内 8000 直连。
_ALLOWED_HOSTS = [
    "agent.sagegogo.com",
    "agent.sagegogo.com:*",
    "127.0.0.1:*",
    "localhost:*",
    "[::1]:*",
    "kb-nativo-mcp:8000",
]


def build_server(kb_root: Path, log_dir: Path):
    """构建 FastMCP 实例（未包鉴权——鉴权是 ASGI 层职责）。"""
    from mcp.server.fastmcp import FastMCP
    from mcp.server.transport_security import TransportSecuritySettings

    mcp = FastMCP(
        "kb-nativo",
        instructions=INSTRUCTIONS,
        streamable_http_path="/",
        host="0.0.0.0",
        port=8000,
        stateless_http=False,
        json_response=False,
        transport_security=TransportSecuritySettings(
            enable_dns_rebinding_protection=True,
            allowed_hosts=_ALLOWED_HOSTS,
            allowed_origins=[],
        ),
    )

    @mcp.tool()
    def kb_search(query: str, kind: str | None = None, limit: int = 5) -> str:
        """在知识库中 BM25 检索，返回 top 片段（含来源路径与分数）。

        Args:
            query: 自然语言问题或关键词（中英文均可）
            kind: 可选过滤 card|qa|glossary
            limit: 返回条数，默认 5，上限 10
        """
        return _timed(log_dir, "kb_search", tools.kb_search, kb_root, query, kind=kind, limit=limit)

    @mcp.tool()
    def kb_read(path: str) -> str:
        """按路径读取知识库文件全文（markdown）。

        Args:
            path: KB 根目录相对路径，如 cards/org-design/four-plane-org.md、
                  qa/org-design.md、INDEX.md。仅 cards/、qa/、根级 *.md 可读。
        """
        return _timed(log_dir, "kb_read", tools.kb_read, kb_root, path)

    @mcp.tool()
    def kb_graph(query: str) -> str:
        """把问题解析成知识图谱实体，返回实体及一阶邻居关系。

        适合：岗位职责边界、场景归属、流程/价值流位置、契约依赖等
        结构化关系问题。一般文本问答请用 kb_search。

        Args:
            query: 含实体名的问题，如 "AGT-023 自航"、"FLOW-09 试点门禁"
        """
        return _timed(log_dir, "kb_graph", tools.kb_graph, kb_root, query)

    @mcp.tool()
    def kb_health() -> str:
        """知识库健康与规模：chunk/卡片/QA/图谱计数、audit 状态。"""
        return _timed(log_dir, "kb_health", tools.kb_health, kb_root)

    @mcp.tool()
    def kb_feedback(query: str, verdict: str, comment: str = "",
                    tool_used: str = "") -> str:
        """反馈一次知识库使用质量（写入飞轮日志，供人工复核晋升）。

        Args:
            query: 你提的问题或检索词（必填，指明反馈对象）
            verdict: up=答案有用正确 / down=错误或无帮助 / comment=需人工复核
            comment: 补充说明（down/comment 建议填写）
            tool_used: 主要用过的工具名，如 kb_search
        """
        return _timed(
            log_dir, "kb_feedback", tools.kb_feedback,
            kb_root, log_dir, query, verdict,
            comment=comment, tool_used=tool_used,
            consumer=current_consumer.get() or "unknown",
        )

    return mcp


def build_app(kb_root: Path, log_dir: Path, tokens: dict[str, str]):
    """完整 ASGI app：FastMCP streamable-http + Bearer 鉴权中间件。"""
    from .auth import ConsumerAuthMiddleware
    mcp = build_server(kb_root, log_dir)
    return ConsumerAuthMiddleware(mcp.streamable_http_app(), tokens)

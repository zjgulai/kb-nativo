"""kb_mcp 工具层测试：真实 KB 冒烟 + 边界用例。"""

import json
from pathlib import Path

import pytest

from kb_mcp import tools


# ---------- kb_search ----------

def test_search_hits_real_kb(kb_root):
    out = tools.kb_search(kb_root, "50个AI岗位", limit=5)
    assert "检索结果" in out
    assert "cards/" in out or "qa/" in out


def test_search_zero_hit(kb_root):
    out = tools.kb_search(kb_root, "量子引力统一场论", limit=3)
    assert "零命中" in out


def test_search_kind_filter(kb_root):
    out = tools.kb_search(kb_root, "试点门禁", kind="qa", limit=5)
    assert "[qa]" in out
    assert "[card]" not in out


# ---------- kb_read ----------

def test_read_card(kb_root):
    cards = sorted((kb_root / "cards").rglob("*.md"))
    assert cards, "fixture KB 应有卡片"
    rel = cards[0].relative_to(kb_root).as_posix()
    out = tools.kb_read(kb_root, rel)
    assert out.startswith("# cards/")
    assert "title:" in out or "##" in out


def test_read_root_doc(kb_root):
    out = tools.kb_read(kb_root, "INDEX.md")
    assert out.startswith("# INDEX.md")


@pytest.mark.parametrize("bad", [
    "../etc/passwd",
    "cards/../../kb_mcp/auth.py",
    "/etc/passwd",
])
def test_read_denied_invalid_argument(kb_root, bad):
    with pytest.raises(tools.ToolContractError, match="INVALID_ARGUMENT"):
        tools.kb_read(kb_root, bad)


@pytest.mark.parametrize("bad", [
    "experience/EXP-20261128-001.md",
    "graph/instances/s15-assets-rollout.nodes.json",
    "raw/n1-org-design.md",
    "src/kb_bot/bot.py",
    "cards",
])
def test_read_denied_forbidden(kb_root, bad):
    with pytest.raises(tools.ToolContractError, match="FORBIDDEN"):
        tools.kb_read(kb_root, bad)


@pytest.mark.parametrize("missing", [
    "nonexistent.md",
    "qa/definitely-missing.md",
    "cards/org-design/definitely-missing.md",
])
def test_read_not_found(kb_root, missing):
    with pytest.raises(tools.ToolContractError, match="NOT_FOUND"):
        tools.kb_read(kb_root, missing)


# ---------- kb_graph ----------

def test_graph_entity(kb_root):
    out = tools.kb_graph(kb_root, "AGT-023 自航")
    assert "图谱实体" in out
    assert "agt-023" in out.lower() or "自航" in out


def test_graph_no_hit(kb_root):
    out = tools.kb_graph(kb_root, "量子引力统一场论")
    assert "未解析" in out


# ---------- kb_health ----------

def test_health(kb_root):
    out = tools.kb_health(kb_root)
    assert "KB-Nativo 健康" in out
    assert "chunks" in out
    assert "graph" in out


# ---------- kb_feedback ----------

def test_feedback_writes_jsonl(kb_root, tmp_path):
    log_dir = tmp_path / "logs"
    out = tools.kb_feedback(
        kb_root, log_dir,
        query="测试问题", verdict="down",
        comment="答非所问", tool_used="kb_search", consumer="sage",
    )
    assert '"ok": true' in out
    files = list(log_dir.glob("fb-*.jsonl"))
    assert len(files) == 1
    rec = json.loads(files[0].read_text(encoding="utf-8").strip())
    assert rec["channel"] == "mcp"
    assert rec["consumer"] == "sage"
    assert rec["verdict"] == "down"
    assert rec["query"] == "测试问题"


@pytest.mark.parametrize("verdict", ["bad", "", "UPPER"])
def test_feedback_bad_verdict(kb_root, tmp_path, verdict):
    with pytest.raises(tools.ToolContractError, match="INVALID_ARGUMENT"):
        tools.kb_feedback(kb_root, tmp_path, "q", verdict)


def test_feedback_empty_query(kb_root, tmp_path):
    with pytest.raises(tools.ToolContractError, match="INVALID_ARGUMENT"):
        tools.kb_feedback(kb_root, tmp_path, "  ", "up")


# ---------- wire 层错误语义：CallToolResult.isError + 稳定错误码 ----------

def _call_tool(mcp, name, args):
    """走 lowlevel CallToolRequest handler，拿到真实 CallToolResult。"""
    import asyncio

    from mcp import types
    handler = mcp._mcp_server.request_handlers[types.CallToolRequest]
    req = types.CallToolRequest(
        method="tools/call",
        params=types.CallToolRequestParams(name=name, arguments=args),
    )
    return asyncio.run(handler(req)).root


def test_wire_denied_path_is_error(kb_root, tmp_path):
    from kb_mcp.server import build_server
    mcp = build_server(kb_root, tmp_path)
    res = _call_tool(mcp, "kb_read", {"path": "experience/EXP-20261128-001.md"})
    assert res.isError is True
    assert "FORBIDDEN" in res.content[0].text


def test_wire_zero_hit_not_error(kb_root, tmp_path):
    from kb_mcp.server import build_server
    mcp = build_server(kb_root, tmp_path)
    res = _call_tool(mcp, "kb_search", {"query": "量子引力统一场论"})
    assert res.isError is False
    assert "零命中" in res.content[0].text


def test_wire_feedback_bad_verdict_is_error(kb_root, tmp_path):
    from kb_mcp.server import build_server
    mcp = build_server(kb_root, tmp_path)
    res = _call_tool(mcp, "kb_feedback",
                     {"query": "q", "verdict": "bogus"})
    assert res.isError is True
    assert "INVALID_ARGUMENT" in res.content[0].text


# ---------- transport_security：Host/Origin 边界 ----------

def _mcp_init_body() -> dict:
    return {
        "jsonrpc": "2.0", "id": 1, "method": "initialize",
        "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                   "clientInfo": {"name": "t", "version": "0"}},
    }


def test_transport_security_rejects_foreign_host(kb_root, tmp_path):
    from starlette.testclient import TestClient

    from kb_mcp.server import build_app
    app = build_app(kb_root, tmp_path, {"tok-sage": "sage"})
    with TestClient(app, base_url="https://evil.example.com") as client:
        r = client.post("/", json=_mcp_init_body(),
                        headers={"Accept": "application/json, text/event-stream",
                                 "Authorization": "Bearer tok-sage"})
    assert r.status_code == 421


def test_transport_security_rejects_origin(kb_root, tmp_path):
    from starlette.testclient import TestClient

    from kb_mcp.server import build_app
    app = build_app(kb_root, tmp_path, {"tok-sage": "sage"})
    with TestClient(app, base_url="https://agent.sagegogo.com") as client:
        r = client.post("/", json=_mcp_init_body(),
                        headers={"Accept": "application/json, text/event-stream",
                                 "Authorization": "Bearer tok-sage",
                                 "Origin": "https://attacker.example.com"})
    assert r.status_code == 403


def test_transport_security_allows_public_host(kb_root, tmp_path):
    from starlette.testclient import TestClient

    from kb_mcp.server import build_app
    app = build_app(kb_root, tmp_path, {"tok-sage": "sage"})
    with TestClient(app, base_url="https://agent.sagegogo.com") as client:
        r = client.post("/", json=_mcp_init_body(),
                        headers={"Accept": "application/json, text/event-stream",
                                 "Authorization": "Bearer tok-sage"})
    assert r.status_code == 200

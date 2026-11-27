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
    "experience/EXP-20261128-001.md",
    "graph/instances/s15-assets-rollout.nodes.json",
    "raw/n1-org-design.md",
    "src/kb_bot/bot.py",
    "cards",
    "nonexistent.md",
])
def test_read_denied(kb_root, bad):
    out = tools.kb_read(kb_root, bad)
    assert "不可读" in out or "非法" in out or "越界" in out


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
    out = tools.kb_feedback(kb_root, tmp_path, "q", verdict)
    assert "仅支持" in out


def test_feedback_empty_query(kb_root, tmp_path):
    out = tools.kb_feedback(kb_root, tmp_path, "  ", "up")
    assert "不能为空" in out

"""kb.py 检索回归测试：加载统计/命中/排序/边界（nao 域种子语料）。"""

import pytest

from kb_bot.kb import KnowledgeBase, MIN_SCORE


@pytest.fixture(scope="module")
def kb(kb_root):
    return KnowledgeBase(kb_root)


def test_load_counts(kb):
    kinds = kb.stats
    assert "qa" in kinds and "card" in kinds and "glossary" in kinds
    # 种子语料：3 卡 + 1 qa 文件 + glossary + graph 术语，P1 扩量后阈值上调
    assert len(kb.chunks) > 10
    from collections import Counter
    counts = Counter(c.kind for c in kb.chunks)
    assert counts["qa"] > 0 and counts["card"] > 0 and counts["glossary"] > 0


def test_retrieve_case_agent_question(kb):
    hits = kb.retrieve("Case Agent 是什么", top_k=5)
    assert hits
    assert hits[0][1] >= MIN_SCORE
    assert hits[0][0].source  # 溯源标签非空


def test_retrieve_policy_gate(kb):
    hits = kb.retrieve("Policy Gate 怎么控制 AI 执行动作", top_k=5)
    assert hits
    assert any("org-design" in c.source or "overview" in c.source for c, _ in hits[:5])


def test_retrieve_gibberish_empty_or_low(kb):
    hits = kb.retrieve("xyzzy qqq zzz 完全无关", top_k=5)
    # 允许零命中或全部低于阈值分——但绝不能有高分误命中
    assert all(s < 15 for _, s in hits)


def test_chunk_kinds(kb):
    kinds = {c.kind for c in kb.chunks}
    assert {"qa", "card", "glossary"} <= kinds


def test_top_k_respected(kb):
    hits = kb.retrieve("Agent", top_k=3)
    assert len(hits) <= 3

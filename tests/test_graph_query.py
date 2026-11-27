"""graph_query 回归测试：实体链接/邻居/上下文注入。

机制测试用 tmp_path 合成图谱（不依赖语料规模）；真实图谱只做轻量加载断言。
"""

import json

import pytest

from graph_query import GraphIndex


def _write_shard(graph_dir, nodes, edges, terms=None):
    inst = graph_dir / "instances"
    inst.mkdir(parents=True, exist_ok=True)
    schema = graph_dir / "schema"
    schema.mkdir(parents=True, exist_ok=True)
    (inst / "t.nodes.json").write_text(json.dumps({"nodes": nodes}), encoding="utf-8")
    (inst / "t.edges.json").write_text(json.dumps({"edges": edges}), encoding="utf-8")
    if terms is not None:
        (schema / "terms.json").write_text(json.dumps({"terms": terms}), encoding="utf-8")


@pytest.fixture()
def synth_graph(tmp_path):
    gd = tmp_path / "graph"
    _write_shard(gd, [
        {"@id": "nao:metric:eq", "@type": "nao:Metric", "label": "EQ 事件质量分"},
        {"@id": "nao:symptom:eq-lt4", "@type": "nao:Symptom", "label": "EQ<4 异常"},
        {"@id": "nao:src:s1", "@type": "nao:SourceDoc", "label": "S1 源文档"},
        {"@id": "nao:agent:x", "@type": "nao:Agent", "label": "测试 Agent"},
    ], [
        {"@type": "nao:has_threshold", "source": "nao:metric:eq", "target": "nao:symptom:eq-lt4"},
        {"@type": "nao:sourced_from", "source": "nao:metric:eq", "target": "nao:src:s1"},
        {"@type": "nao:triggers", "source": "nao:symptom:eq-lt4", "target": "nao:agent:x"},
    ], terms=[
        {"id": "nao:term:eq", "zh": "EQ", "en": "Event Quality",
         "definition": "数据与归因匹配度质量分", "disambiguation": "多口径并存"},
    ])
    return GraphIndex(gd)


# ---------- 机制测试（合成图谱） ----------

def test_resolve_label_hit(synth_graph):
    hits = synth_graph.resolve("EQ 事件质量分是多少")
    assert hits
    assert any(h.node_id == "nao:metric:eq" for h in hits)


def test_resolve_term_alias(synth_graph):
    hits = synth_graph.resolve("EQ")
    assert hits
    assert any(h.via == "term" or h.node_id.startswith("nao:term") or h.node_id == "nao:metric:eq" for h in hits)


def test_resolve_no_match(synth_graph):
    assert synth_graph.resolve("xyzzy完全无关的字符串") == []


def test_neighbors_direction(synth_graph):
    nbrs = synth_graph.neighbors("nao:metric:eq")
    assert nbrs
    assert all(n["direction"] in {"in", "out"} for n in nbrs)
    assert all(n["relation"].startswith("nao:") for n in nbrs)


def test_neighbors_relation_filter(synth_graph):
    all_n = synth_graph.neighbors("nao:metric:eq")
    thr = synth_graph.neighbors("nao:metric:eq", relation="nao:has_threshold")
    assert thr
    assert all(n["relation"] == "nao:has_threshold" for n in thr)
    assert len(thr) <= len(all_n)


def test_context_for_injects(synth_graph):
    ctx = synth_graph.context_for("EQ<4 会触发什么")
    assert ctx
    assert ("triggers" in ctx) or ("触发" in ctx) or ("has_threshold" in ctx)


def test_context_for_empty_on_no_match(synth_graph):
    assert synth_graph.context_for("xyzzy完全无关的字符串") == ""


def test_stats(synth_graph):
    s = synth_graph.stats()
    assert "nodes" in s and "edges" in s and "terms" in s


# ---------- 真实图谱轻量断言 ----------

@pytest.fixture(scope="module")
def real_graph(graph_dir):
    return GraphIndex(graph_dir)


def test_real_graph_loads(real_graph):
    assert len(real_graph.nodes) >= 20
    assert len(real_graph.edges) >= 20
    assert len(real_graph.terms) >= 10


def test_real_graph_resolve_domain(real_graph):
    hits = real_graph.resolve("Policy Gate")
    assert hits, "Policy Gate 应命中 AgentComponent/术语节点"

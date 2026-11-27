---
title: 知识图谱层说明
doc_type: knowledge
module: nativo-agent-qa
topic: graph
status: stable
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# graph/ — 知识图谱层

结构：`schema/`（classes/relations/terms/rules）+ `instances/`（分片 nodes/edges）+ `tools/`（validate.py）+ `provenance/` + `dist/`（导出产物，不入库）。

## 命名空间

`nao:` 前缀（native-agent-org）。类/关系/术语 ID 均带此前缀。

## 分片约定

- `*.nodes.json` / `*.edges.json` 成对分片，文件名即 cluster 名
- 按语料集群分片：`org-design.*`、`agent-network.*`、`methodology.*` 起步，随蒸馏批次递增
- `@id` 跨分片唯一；`@type` 跨分片冲突时 validator 报错

## 工具

- `tools/validate.py` — schema/provenance/domain/range 校验（CI 门禁）
- `python -m kb_ops.graph_export` — 导出 graph.json + 自包含 graph.html（vis.js，Louvain 社区着色）
- `graph_query.GraphIndex` — 多消费者契约：resolve（实体链接）/ neighbors / context_for（LLM 注入）

## 消费方

- `kb_bot` — 实体链接增强：问题→图谱上下文注入 prompt
- workbench Graph 视图 — graph.json 可视化

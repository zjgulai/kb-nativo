---
title: KB 对话层查询路由规范
doc_type: knowledge
module: nativo-agent-qa
topic: query-routing
status: review
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# QUERY.md — 对话层查询路由规范

任何 agent/LLM 消费本知识库的**查询协议**。遵循即可对话式使用 KB。

## 1. 检索顺序（三级路由）

```
用户问题
  → L1 关键词/意图匹配 qa/*.md 条目标题（自包含答案，优先）
  → L2 未命中或需深读 → 按下表路由到 cards/ 主题卡片
  → L3 术语不懂 → glossary.md；源文档冲突 → CONFLICTS.md
```

**L1 优先原则**：`qa/` 条目答案自包含，命中即答，不必再读卡片。

## 2. 问题类型 → 资源路由表

| 问题类型 | 关键词信号 | 首选资源 | 备选 |
|----------|-----------|----------|------|
| 组织全景/50 岗位 | 50 Agent、岗位分身、数字分身、四平面、组织架构 | `qa/overview.md` + `cards/org-design/ai-native-org-overview.md` | DECISIONS D-020~D-026 |
| 场景/价值流/Case | SCN、场景、价值流、Case、工单、八阶段 | （P1 填充） | `cards/org-design/` |
| 契约体系 | Soul Contract、Role Playbook、Preset、Release Bundle、五份契约 | `cards/org-design/ai-native-org-overview.md` | terms.json |
| Agent 组队/交接 | Lead/Worker、ArtifactEnvelope、Policy Gate、Broker | （P1 填充） | terms.json |
| Agent 0→1 方法 | 怎么搭 Agent、from zero、P0-P8、六阶段、eval、失败 | `cards/methodology/native-agent-0to1-overview.md` | agent-field/playbook 卡 |
| 评估/验收 | eval、验收、测试、质量、失败模式 | `cards/methodology/native-agent-0to1-overview.md` | failure-atlas 卡（P1） |
| 术语解释 | 任意缩写/黑话 | `glossary.md` + `graph/schema/terms.json` | — |
| 知识边界 | 经营数据、个人信息、路线图、法律财务 | `qa/COVERAGE.md` | 如实答「暂无资料」 |

## 3. 图谱注入（bot 运行时）

bot 在 L1/L2 检索后追加 `graph:nao-ops` 上下文：实体链接→邻居遍历→`conflicts_with`/`pending_data`/`bound_by`/`part_of_value_stream` 关系行注入 prompt。规则：冲突边必须并列呈现；pending_data 须说明「待确认」状态；图谱不替代文档资料。

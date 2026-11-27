---
title: 对话层 Q&A 数据集说明
doc_type: knowledge
module: nativo-agent-qa
topic: qa-dataset
status: review
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# Q&A 数据集（对话层）

本目录是知识库的**对话消费层**：把 `cards/` 中的主题卡片蒸馏为自包含的原子 Q→A 对，供 LLM/Agent 直接检索引用。

## 与 cards/ 的关系

- `cards/`：主题长文，完整知识脉络，人读+深读用
- `qa/`：原子问答，答案不依赖卡片上下文即可独立成立，对话/RAG 用
- 每条 Q→A 标注 `source_card` 溯源；内容与卡片冲突时以卡片+CONFLICTS.md 为准

## 文件组织

按知识库集群分文件，与 `cards/` 一一对应：

| QA 文件 | 覆盖卡片集群 | 状态 |
|---------|--------------|------|
| `overview.md` | 全库入口（种子） | draft |
| `org-design.md` | org-design/ | P1 待建 |
| `agent-network.md` | agent-network/ | P1 待建 |
| `methodology.md` | methodology/ | P1 待建 |

## 条目格式

```markdown
### Qn. <自然语言问题>
**A**：<自包含答案，2-6 句>
> 溯源：`cards/<cluster>/<card>.md` §<章节>；冲突时见 `CONFLICTS.md` #<n>
```

## 冲突处理规则

多源口径不一致时：答案并列呈现各口径+出处，标注 `CONFLICTS.md` 编号；不静默选边。待决内容标注其状态。

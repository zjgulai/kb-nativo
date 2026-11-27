---
title: 知识库评审清单
doc_type: knowledge
module: nativo-agent-qa
topic: review
status: stable
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# REVIEW.md — 知识库评审清单

卡片/QA 批次入库前的人工评审项：

## 内容评审

- [ ] 每条事实可溯源到 SOURCES.md 登记的源（卡片内标注源 ID）
- [ ] 「待决/候选/HOLD」内容保留状态标记，未写成既定事实
- [ ] 多源冲突已在 CONFLICTS.md 登记，卡片并列呈现未静默选边
- [ ] 术语与 glossary.md / terms.json 一致；新术语已登记
- [ ] 覆盖边界：未超出 COVERAGE.md 声明范围；超出部分已更新 COVERAGE

## 结构评审

- [ ] 卡片 frontmatter 完整（title/doc_type/module/topic/status/dates）
- [ ] QA 条目答案自包含（不依赖卡片上下文），标注 source_card
- [ ] INDEX.md 已登记新卡片；SOURCES.md 已登记新源
- [ ] 图谱新边通过 `validate.py`（schema/provenance/domain/range 检查）

## 运行评审（bot 联调后）

- [ ] 验收问题集检索命中正确卡片/QA（≥8/10 抽查）
- [ ] bot 回答含来源标注；冲突问题并列呈现
- [ ] 边界问题如实答「暂无资料」不编造

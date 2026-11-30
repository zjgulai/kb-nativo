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

## 定稿标准（status: draft → stable）

卡片从草稿晋升为定稿必须同时满足（逐条可在卡内核实，不是感觉）：

1. **证据完整**：卡内每条事实性断言可溯源到 SOURCES.md 已登记源 ID；无来源的表述已删或已标 `[推断]`/`[待确认]`。
2. **边界标注**：「待决/候选/HOLD」内容保留状态标记；`pending_data` 项在卡面明示其待确认状态；生产授权类断言与实际授权状态一致（如 `production_authorized=false`）。
3. **冲突并列**：涉及多口径的断言已在 CONFLICTS.md 登记或卡内并列呈现，未静默选边。
4. **自包含可读**：脱离卡片上下游也能读懂——核心问题/系统解答/边界小节齐全，编号与图谱实体一致（AGT/SCN/FLOW/STG 引用有效）。
5. **用户面无内部泄露**：正文不出现仓内路径（qa/、cards/、docs/）作为内容本身；底座内部代号（如 DSH）已登记在输出层术语映射表（bot 渲染时自动转公共名），新写作优先用公共名。
6. **图谱同步**：卡内实体与 graph/instances 一致；新关系已过 `validate.py`。

## 定稿节奏：引用热度驱动

不追求全量定稿。用服务器 qa-*.jsonl 的 `hits.source` 统计引用热度，**每轮回流（deploy.sh pull）后重算 top-N，优先定稿用户真在问的内容**。

- top-N 口径：热度 ≥2 或排名前十，取孰严
- 当前快照（2026-11-30，16 条 qa 日志）：见下表；重算命令见 UPDATING.md
- 定稿动作：逐卡按上节 6 条核实 → frontmatter `status: stable` → validate.py PASS → commit → deploy
- 定稿不是冻结：后续源变化触发复审，状态退回 draft

### 2026-11-30 热度快照（供下一轮定稿排序）

| 热度 | 卡片 |
|---|---|
| 8 | cards/org-design/ai-native-org-overview.md |
| 4 | cards/org-design/roles/agt-032.md |
| 4 | cards/agent-network/eight-stage-protocol.md |
| 2 | cards/org-design/four-plane-org.md |
| 2 | cards/methodology/kb-overview.md |
| 2 | cards/org-design/scenarios/scn-011.md |
| 2 | cards/methodology/rollout-roadmap.md |
| 2 | cards/methodology/preset-pipeline.md |
| 2 | cards/methodology/implementation-gates.md |

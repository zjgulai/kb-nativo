---
title: 跨源矛盾登记
doc_type: knowledge
module: nativo-agent-qa
topic: conflicts
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# CONFLICTS.md — 跨源矛盾登记

登记不同源对同一事实/口径/规则的冲突。规则：

- 冲突不静默选边——卡片/QA 并列呈现各口径+出处，图谱用 `nao:conflicts_with` 边表达
- 裁决后更新本表 status 并在相关卡片标注裁决依据
- 编号 C1, C2, ... 递增

## 冲突总表

| # | 冲突点 | 口径 A（源） | 口径 B（源） | 性质 | 状态 |
|---|--------|-------------|-------------|------|------|
| — | （暂无登记） | | | | |

## 裁决记录

| # | 状态 | 裁决 |
|---|------|------|
| — | （暂无） | |

## 已知需关注的口径差异（非冲突，引用须带限定）

- 「P0–P8」在 agent-playbook（工程方法域）与 AI组织变革内部阶段编号是**两套不同坐标系**，同名不同物——引用必须带域限定（见 glossary `nao:term:p0-p8`）。
- 「50 Agent」指 50 个逻辑 AI 岗位分身（D-053），≠ AI 运行实例数、≠ 并发任务数——三者禁止互相替代。

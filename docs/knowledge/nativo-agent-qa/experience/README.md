---
title: 经验卡池（飞轮）说明
doc_type: knowledge
module: nativo-agent-qa
topic: experience
status: stable
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# experience/ — 经验卡池（飞轮）

问答日志驱动的知识迭代机制（fork 自 AD experience flywheel）。

## 飞轮流程

```
飞书问答 → qa-*.jsonl / fb-*.jsonl 日志（bot 持久化卷）
  → experience_drafter.py 8 信号分类 → 本目录 draft 草稿卡
  → 人审（workbench 或 set-status CLI）→ approved
  → 晋升：卡片修订 / QA 新条 / 图谱边 / CONFLICTS 裁决
  → git commit → deploy 重建 → bot/workbench 重载
```

## 8 种信号（drafter 分类）

弱命中、重复提问、高频负反馈、边界问题、冲突触发、术语缺口、新源暗示、覆盖盲区——详见 `src/experience_drafter.py`。

## 状态机

`draft → approved → promoted`（或 `rejected`）。草稿卡是**候选知识**，不直接进 cards/；晋升才入库。

## 已知限制（2026-11-28 首轮飞轮记录）

- 卡片「📝 补充」按钮只能发送 `verdict=comment` 信号，**无法携带文本**（飞书 card button 无输入框）。comment 事件的 `comment` 字段恒为空；其价值是标记「该答案需人工复核」，补充内容需由用户另行在会话中说明。若需结构化采集补充文本，需改为「点击后 bot 追问 + 关联下一条消息」的交互，暂未实现。
- `boundary-answer` 信号已实证有效：首轮即捕获场景卡索引行截断缺陷（EXP-20261128-002）。

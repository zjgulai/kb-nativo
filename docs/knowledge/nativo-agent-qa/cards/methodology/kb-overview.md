---
title: Native Agent 知识库 · 自身说明
doc_type: knowledge
module: nativo-agent-qa
topic: kb-overview
status: stable
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# Native Agent 知识库 · 自身说明

## 核心问题

这个知识库是什么？能回答什么？怎么持续变好？

## 系统解答

本库是公司 AI Native 组织变革的**飞书问答知识库**，fork 自已验证的广告知识库架构（kb_bot + kb_ops + graph_query + experience flywheel）。覆盖两大主题：

- **AI Native 组织设计**：50 个可独立寻址的 AI 岗位分身网络、场景目录、八阶段协同协议、契约体系（Soul Contract / Role Playbook / Preset Blueprint / Role Release Bundle / 五份契约）、13 条端到端价值流（9 业务经营流 + 4 能力供应流）与 Case 工单、Policy Gate / Execution Broker 模型外控制。来源：AI组织变革内部仓蒸馏。
- **Native Agent 工程方法**：从 0 到 1 搭建 Agent 的过程序、评估纪律、失败图鉴、编排实证与工程纪律。来源：Native-ai-organ 公开站 agent-field/playbook 蒸馏（源仓 mas_router_method）。

**使用方式**：飞书里 @bot 或私聊提问，bot 检索卡片+QA+图谱上下文，由 DeepSeek 生成带来源标注的 grounded 回答；卡片带 👍👎📝 反馈按钮。

**迭代机制**：问答日志 → experience_drafter 8 信号分类 → 草稿卡 → 人审 → 晋升入库 → 重建部署。覆盖边界见 `qa/COVERAGE.md`。

## 高频问答索引

- 「这个库能答什么」→ 本卡 + COVERAGE.md
- 「怎么给库加新知识」→ UPDATING.md
- 「bot 回答没有来源怎么办」→ 检查卡片溯源标注是否完整

---
title: Native Agent 从 0 到 1：工程方法论全景
doc_type: knowledge
module: nativo-agent-qa
topic: methodology-overview
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# Native Agent 从 0 到 1：工程方法论全景

## 核心问题

怎么把一个 Agent 想法变成可用产品？有哪些已验证的过程序和纪律？

## 系统解答

蒸馏自生产级仓库 mas_router_method（TikTok 品牌内容 Native Agent，已上线 Feishu bot + capability-graph 编排），经 agent-field F1-F6 / agent-playbook P0-P8 双轨整理。

**两条过程序**（同仓两条流程，面向不同人群）：

- **native-agent-dev**（工程师流）：clarify → spec → tickets → build → eval → release 六阶段门禁流。每阶段有明确进出判据；tracer bullet 先跑通最小闭环；**eval set is the spec**——没有 eval case 的 spec 是愿望。
- **ANB / Agent Native Builder**（非工程师产品流）：idea → runs → judgeable → shipable → observable → reusable 六阶段 + 五项检查。与工程师流共享运行时，面向不会写代码的产品构建者。

**决策杠杆序**（F1 from-zero 九步序）：先定 eval 与数据契约，再定工具 ports，再定 loop 与预算，最后才是 prompt——顺序被四个真实事故纠正过。

**评估纪律**（F2）：两级测试分工——`pnpm test` 验代码（步骤映射/预算算术/schema 校验/工具错误路径，禁调模型），eval 验判断（prompt/工具 schema/模型升级后跑，150 例数据集）。recipe-quality 门槛 + 分层归因（eval→data→tool→prompt 诊断顺序）+ 基线机制防回归。

**失败图鉴**（F3 failure-atlas）：六起真实事故 → 六类失败模式。核心教训：**机制可信 ≠ 产出可用**——linkdigest 全绿测试照样产出不可用样本；预算检查恒假死代码这种「测试全绿但路径没生效」是最危险的失败形态。

**编排实证**（F4 capability-graph）：consult 包 20 节点 / 15 路由 / grounded answer 契约 / 150 例评测（确定性 rubric 均分 0.99）。路由数文档曾写 17，实测 15——文档漂移本身就是要管理的失败模式。

**工程纪律**（F6）：单向依赖（apps→packages→shared）、seed 单一来源、tools 对 ports 不对 clients、失败即值（tool error 返回值不抛异常）、schema 是边界（Zod 在持久化层拦截）、SDK 反直觉配置三则（dontAsk/空 settingSources/loop 内 cost check）。ADR 十篇精选六篇。

## 高频问答索引

- 「Agent 怎么从想法到上线」→ 两条流程对照（工程师流 vs ANB）
- 「怎么知道 Agent 做得好不好」→ eval set is the spec + 两级测试 + 分层归因
- 「常见失败模式有哪些」→ failure-atlas 六类（机制可信≠产出可用）
- 「多 Agent 怎么编排」→ capability-graph 实证（20 节点/15 路由/grounded answer）
- 「方法论有产品级实证吗」→ 有两例：mas_router 发源地自证（本方法论蒸馏源仓，已上线 Feishu bot）+ Sage 独立验证场（0.2.2 内测，preset 物化机制已落地）

## 相关卡片

- [Sage × Playbook 0-1 标准对照案例](sage-agentic-os-case.md)
- [mas_router × Playbook 0-1 发源地自证案例](mas-router-case.md)
- [Role Playbook 十节契约解剖](role-playbook-anatomy.md)
- [Preset 注入流水线](preset-pipeline.md)

> 溯源：`raw/n5-agent-field.md`、`raw/n6-agent-playbook.md`（源仓 mas_router_method@962e064）；产品级实证 `raw/n14-sage-product.md`、`raw/n15-mas-router-product.md`

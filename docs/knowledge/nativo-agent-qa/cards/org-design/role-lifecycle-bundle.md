---
title: 契约体系与 Role Release Bundle 七状态生命周期
doc_type: knowledge
module: nativo-agent-qa
topic: org-design-lifecycle
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# 契约体系与 Role Release Bundle 生命周期

## 核心问题

每个 AI 岗位的「配置」由什么管理？版本怎么发布、隔离、回退？

## 系统解答

**五份版本化契约**（D-022，ADR-0004）——每个岗位必须同时引用，缺一不可：

| 契约 | 内容 | 候选维护责任 |
|------|------|-------------|
| Business Contract | 使命、人格、目标来源、KPI、产物、业务范围、冲突取舍 | AGT-001+流程主岗位提案 |
| Skill Contract | Skill 名称/描述/正文引用/Playbook/知识来源/schema/评估案例 | AGT-048 积知 |
| Runtime Contract | Model Profile、effort、上下文、缓存、超时、成本、SLO、并发、回退 | AGT-049 稳行 |
| Access Contract | 数据范围、可见 Tools、Action Intent 类别、Policy 引用、有效期、撤权 | AGT-050 门卫提案，Case Control/Policy Gate/Broker 执行 |
| Assurance Contract | Eval Suite、阈值、利益冲突、独立复核、发布门槛、观察窗口 | AGT-005 守衡提案 |

**无人能自发布**：岗位本人、AGT-048/049/050/005 都只能提 Change Proposal 或候选契约；确定性发布门禁决定发布/拒绝/回退。低风险变更可在已授权范围内自动发布；改目标、扩权限、降门槛、改独立性约束→保持草稿等公司级契约。

**Role Release Bundle**（D-023，ADR-0005）：五契约确定版本+Hash+来源+状态绑定为不可变发布单元。改任一契约=创建新 Bundle，不覆盖旧版、不热改运行中 Case。

**七状态生命周期**：Draft→Evaluated→Shadow→Limited→Production；Quarantined（隔离）与 Retired（退役）为异常/终态。Shadow=真实只读影子；Limited=低风险可逆有硬上限动作；Production=限定范围经营验收通过（≠全公司无限权限）。Case 在建单时固定 Bundle 引用，禁止静默跟随最新版；Bundle 进 Quarantined 停止新 Case，已运行 Case 在下一个工具/Intent 边界冻结。

**当前状态**：50 岗设计资产（Soul/Role Playbook/Preset Blueprint）已完成，Bundle 未实例化，全部 `production_authorized=false`；DSH 目标 schema 未核实，Blueprint 仅 `blueprint_only_not_importable`。

## 关键边界

- 隔离触发：Hash/来源不一致、契约过期撤回、评测退化、数据越界、工具跨范围、Policy 绕过、回执不明、重复动作风险、成本/SLO 超界、事故。Agent 不能自行解除隔离。
- Rollback 指向上一已知正常 Bundle，不是恢复旧会话；回退后从 Shadow 重新验证，不能直回 Production。

## 相关卡片

- [四平面组织与管理层](four-plane-org.md)
- [Case Agent 与 Lead/Worker 组队](../agent-network/case-lead-worker.md)

## 高频问答索引

- 「岗位配置怎么发布」→ 五契约→Bundle→确定性门禁，无人自发布
- 「Bundle什么状态算上线」→ Draft→Evaluated→Shadow→Limited→Production
- 「运行中的Case会跟新版本吗」→ 不会，固定启动时Bundle

> 溯源：`raw/n7-org-layer.md`、`raw/n4-role-presets.md`；原文 `docs/05-agents/AGENT-LIFECYCLE.md`、`AGENT-MANAGEMENT-GRAPH.md`、`docs/12-rollout/ROLE-PRESET-IMPLEMENTATION-TODO.md`

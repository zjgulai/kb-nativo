---
title: 岗位资产三件套与契约发布体系
doc_type: knowledge
module: nativo-agent-qa
topic: role-assets-contracts
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# 岗位资产三件套与契约发布体系

## 核心问题

每个 AI 岗位「长什么样」由哪些资产组成？五份契约和 Release Bundle 怎么管理？岗位怎么运行？

## 系统解答

每个岗位（AGT-001~050）由**四类设计资产 + 一组运行契约**组成：

**四类岗位资产（RP-G0 已全部设计完成）**：

| 资产 | 位置 | 内容 |
|------|------|------|
| 岗位规格 | `05-agents/roles/AGT-xxx.md` | 职责、人格、原则、技能、产物、基础边界 |
| Soul Contract | `05-agents/roles/souls/AGT-xxx.soul.md` | 人格与判断原则独立资产：我是谁/灵魂原则/我绝不做什么/协作姿态/停止信号；**不授予任何数据、工具、预算或账号权限** |
| Role Playbook | `06-playbooks/role-playbooks/AGT-xxx.md` | 十节契约（详见 [Playbook 解剖](../methodology/role-playbook-anatomy.md)） |
| Preset Blueprint | `10-platform/deepseek-harness/preset-blueprints/AGT-xxx.json` | `preset_id`、identity、modes、prompt_layers、skills、tools、access、assurance 映射 |

**五份版本化契约 + 不可变 Bundle**（ADR-0004/0005）：

Business（使命/人格/目标/KPI/产物/边界）· Skill（能力/Playbook/知识/Memory Policy）· Runtime（模型/上下文/缓存/成本/SLO/回退）· Access（数据/工具/Action Intent/策略范围）· Assurance（评测/独立性/发布与审计门槛）。

五引用绑定为 **Role Release Bundle**：`role_id` + 五个 `*_contract_ref`（版本固定）+ `bundle_hash` + `created_at` + `provenance`。改任一契约 → 生成新 Bundle，不覆盖旧版、不热改运行中 Case。

**两种/三种运行模式**（共用同一组五契约与 Bundle，模型只声明 Action Intent）：

| 模式 | 责任 | 交接 |
|------|------|------|
| `standalone_role_preset` | 本岗位对岗位产物负责 | 指定验收者收 ArtifactEnvelope |
| `bounded_role_worker` | Worker 对增量产物负责，Lead 对 Case 结果负责 | 只消费已验收 Stage Artifact |
| `lead_case_preset` | Lead 对 Case 整体结果负责 | Case Charter + 固定 Bundle |

**Preset Blueprint 结构要点**（AGT-023 实证）：`status: blueprint_only_not_importable`；`modes.standalone` 可 `can_emit_action_intent` 但 `can_execute_assets=false`；`modes.composition` 由外部 Case Control 编排、`peer_chat=false`、`re_delegation=false`；prompt 分五层（immutable_static→workspace_stable→role_stable→case_stable→turn_dynamic）；`access.default_decision: deny`；凭据永不对模型可见。

**岗位资产治理红线**：岗位只能提 Change Proposal；AGT-048/049/050/005 只有候选维护/检查/否决/恢复建议权；不允许 AI 自发布；`production_authorized=false` 为当前全量状态。

## 关键边界

- 资产设计完成 ≠ 已实例化运行 ≠ 已验证经营效果；DSH schema 未核实前不生成可导入配置。
- Soul/Playbook/Blueprint 描述人格与判断，不扩权——数据访问、预算、账号权限全部走 Access 契约与 Policy Gate。
- Bundle 不可变：运行中 Case 锁定创建时的 Bundle 版本，契约更新只影响新 Case。

## 相关卡片

- [契约与 Bundle 生命周期](role-lifecycle-bundle.md)
- [Role Playbook 十节解剖](../methodology/role-playbook-anatomy.md)
- [Preset 注入流水线](../methodology/preset-pipeline.md)
- [50 岗位卡索引](INDEX 内 roles/ 目录)

## 高频问答索引

- 「每个岗位有哪些资产」→ spec + Soul Contract + Role Playbook + Preset Blueprint 四件套，RP-G0 全部设计完成
- 「Soul Contract 是什么」→ 人格判断原则独立资产，不授予数据/工具/权限
- 「Role Release Bundle 是什么」→ 五契约版本化绑定的不可变发布单元，含 bundle_hash
- 「岗位能自己改契约吗」→ 不能，只能提 Change Proposal；048/049/050/005 有建议权无发布权
- 「standalone 和组队模式区别」→ 同一 Bundle 下独立对产物负责 vs Lead/Worker 受控组队，Worker 只吃已验收 Artifact

> 溯源：`raw/n11-contract-assets.md`；原文 `docs/05-agents/roles/`、`docs/06-playbooks/role-playbooks/`、`docs/10-platform/deepseek-harness/preset-blueprints/`、`docs/adr/0004`、`docs/adr/0005`、`docs/12-rollout/ROLE-PRESET-IMPLEMENTATION-TODO.md`、`docs/05-agents/AGENT-LIFECYCLE.md`

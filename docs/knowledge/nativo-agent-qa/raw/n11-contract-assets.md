---
title: 岗位资产与契约发布语料快照（三件套/Bundle/门禁）
doc_type: knowledge
module: nativo-agent-qa
topic: raw-snapshot
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# N11 · 岗位资产与契约发布语料（05-agents/06-playbooks/10-platform/adr）

来源：AI组织变革内部仓 `05-agents/roles/`（spec+souls）、`06-playbooks/role-playbooks/`、`10-platform/deepseek-harness/preset-blueprints/`、`adr/0004`、`adr/0005`、`12-rollout/ROLE-PRESET-IMPLEMENTATION-TODO.md`、`05-agents/AGENT-LIFECYCLE.md`。

## 每岗位资产清单（RP-G0 口径，全部设计完成）

| 资产 | 路径模式 | 内容 |
|------|----------|------|
| 岗位规格 | `05-agents/roles/AGT-xxx.md` | 职责、人格、原则、技能、产物、基础边界（39行/岗） |
| Soul Contract | `05-agents/roles/souls/AGT-xxx.soul.md` | 人格与判断原则独立资产：我是谁/灵魂原则/我绝不做什么/协作姿态/停止信号；不授予任何数据、工具、预算或账号权限 |
| Role Playbook | `06-playbooks/role-playbooks/AGT-xxx.md` | 10节契约：使命/人格灵魂/触发输入边界/六步执行/产物合同/协同方法/Skills工具记忆/评估晋级/DSH映射/验收清单 |
| Preset Blueprint | `10-platform/deepseek-harness/preset-blueprints/AGT-xxx.json` | preset_id、identity、modes、prompt_layers、skills、tools、access、assurance 映射 |

BP 完成定义（RP-G0）：三项数量均为 50、无悬空引用、唯一 preset_id；**不导入 DSH、不连接业务系统**。

## 两种/三种运行模式

| 模式 | 入口 | 责任 | 交接 |
|------|------|------|------|
| `standalone_role_preset` | 一份岗位任务合同 | 本岗位对岗位产物负责 | 指定验收者收 `ArtifactEnvelope` |
| `bounded_role_worker` | Case Control 派发的阶段任务 | Lead 对 Case 结果负责，Worker 对增量产物负责 | 只消费已验收 Stage Artifact，返回带来源产物 |
| `lead_case_preset` | 复杂 Case | Lead 对 Case 整体结果负责 | Case Charter + 固定 Bundle |

两种模式共用同一组五份契约与不可变 Release Bundle；模型只声明 Action Intent。

## Preset Blueprint 关键结构（AGT-023 实证）

- `preset_id`: `dsh.role.agt-023.v1`，`status: blueprint_only_not_importable`
- `modes.standalone`: entrypoint=role_task, completion_artifact=岗位产物包, can_emit_action_intent=true, can_execute_assets=false
- `modes.composition`: entrypoint=bounded_role_worker, orchestration_owner=external_case_control, peer_chat=false, re_delegation=false
- `prompt_layers` 五层：immutable_static（policy_baseline/tool_contracts/artifact_envelope_schema）→ workspace_stable（business_glossary/bundle_ref）→ role_stable（role_profile/playbook/skill_descriptors/assurance）→ case_stable（case_charter/artifact_index/access）→ turn_dynamic（latest_signal/tool_receipts/current_attempt）
- `tools.visible_classes`: fact_read, deterministic_validate, presentation, action_intent_request, receipt_query；concrete_tools=unknown_until_target_dsh_schema_verified；credentials=never_visible_to_model
- `access.default_decision`: deny

## Soul Contract 五段式

我是谁（岗位+使命+工作方式）→ 我的灵魂原则（可检验表现+冲突异议+HOLD条件+交付要素）→ 我绝不做什么（凭据/绕过门禁/扩权/伪造/自发布/隐式转授权）→ 我的协作姿态（独立对产物负责/组队按外部契约/带来源Hash交付）→ 我的停止信号（无策略/输入/范围/复核/回执→停止+自治异常+最小恢复问题）。

## Role Playbook 十节结构

1. 独立使命与完成定义（使命/独立任务入口/完成定义含HOLD或冻结/经营指标+成本指标）
2. 人格、灵魂与判断原则（工作风格/灵魂原则/冲突处理/不确定性表达/停止行为/反模式测试）
3. 触发、输入与边界（适用价值流/候选场景/Case Charter前置/最小输入合同/岗位专属边界/全局硬边界）
4. 独立执行 Playbook（六步：受理范围→事实质量→岗位判断→产物与Intent→保障交接→回执关闭）
5. Playbook 产物合同（主产物必备字段；Intent只声明不执行；成功须引外部回执）
6. 协同方法（独立模式/组队模式：Lead-Worker、ArtifactEnvelope交接格式、禁隐式会话与转授权）
7. Skills、工具与记忆（岗位Skills清单/共享Playbook分层/可见工具类别/记忆治理）
8. 评估与晋级（主指标+最小评估集12类/生命周期Draft→Evaluated→Shadow→Limited→Production→Quarantined/当前production_authorized=false）
9. DSH Preset 映射（preset_id/引用链/Prompt层/Tool层/Composition层/真实schema为unknown）
10. 验收清单（6项勾选项）

## Role Release Bundle 字段（AGENT-LIFECYCLE）

`role_id` + `business_contract_ref` + `skill_contract_ref` + `runtime_contract_ref` + `access_contract_ref` + `assurance_contract_ref` + `bundle_hash` + `created_at` + `provenance`。五引用必须存在、版本固定、相互兼容且未过期；改任一契约→新Bundle，不覆盖旧版、不热改运行中Case。

## RP-G0~G8 实施门禁（ROLE-PRESET-IMPLEMENTATION-TODO）

| 门 | 工作 | 不能提前做 |
|----|------|-----------|
| RP-G0 资产盘点 | 核对50岗三件套+共享PB引用 | 不导入DSH不连业务系统 |
| RP-G1 契约冻结 | 五契约冻结+Bundle manifest+hash | 不让模型自发布或继承最新 |
| RP-G2 独立回放 | 脱敏样例验证standalone入口/产物/停止 | 不执行资产动作 |
| RP-G3 组队回放 | Lead+Worker验证Envelope/冲突/返工 | 不启用隐式peer chat或权限转授 |
| RP-G4 DSH投影 | 核实目标版本schema生成可审阅投影 | 未核实schema不伪造导入JSON |
| RP-G5 沙箱 | 隔离环境最小只读工具+模拟Policy/Broker | 不使用生产凭据或真实店铺写权限 |
| RP-G6 Shadow | 单岗→受控组队并行对比 | 不把Shadow结果写成生产经营结果 |
| RP-G7 Limited | 已发布动作模板最小范围短TTL回退 | 不扩大市场/账号/商品/预算/动作类别 |
| RP-G8 Production | 逐岗逐场景逐渠道晋级 | 不因平台发布自动宣称经营成功 |

## 五份契约要点（ADR-0004，详见 role-lifecycle-bundle 卡）

Business（使命/人格/目标/KPI/产物/边界）· Skill（能力/Playbook/知识/Memory Policy）· Runtime（模型/上下文/缓存/成本/SLO/回退）· Access（数据/工具/Action Intent/策略范围）· Assurance（评测/独立性/发布与审计门槛）。岗位只能提 Change Proposal；AGT-048/049/050/005 只有候选维护/检查/否决/恢复建议权。

## 蒸馏去向

- 卡片：`cards/org-design/role-asset-triad.md`、`cards/methodology/role-playbook-anatomy.md`、`cards/methodology/preset-pipeline.md`
- 图谱：`graph/instances/s15-assets-rollout.*`

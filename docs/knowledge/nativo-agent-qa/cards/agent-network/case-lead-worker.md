---
title: Case Agent 与 Lead/Worker 受控组队
doc_type: knowledge
module: nativo-agent-qa
topic: agent-network-case-model
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# Case Agent 与 Lead/Worker 受控组队

## 核心问题

一张工单（Case）实际怎么跑？多个岗位会不会互相聊天？谁负责结果？

## 系统解答

**三条铁律**（D-020/D-053）：

1. **单 Case 单 Agent**：每张紧耦合场景工单只运行一个 Case Agent，绑定一个主岗位人格，按需加载 Skills——不采用 LLM 多 Agent 路由，不做岗位 Agent 互聊。
2. **受控组队**：复杂 Case 由模型外 Case Control 选择一个 Lead + 零个或多个 bounded Worker；Lead 持有 Case 结果责任，Worker 只对增量产物负责。
3. **产物门禁交接**：Worker 只消费已验收 Stage Artifact，返回带来源的 ArtifactEnvelope（含 case_id/stage_id/producer/artifact_type/schema_version/source_refs/hash/scope/acceptance_status/expires_at）；不能共享隐式会话、转授权限、自行加角色/Skill/工具。

**两种运行模式**：

| 模式 | 入口 | 结果责任 |
|------|------|---------|
| `standalone_role_preset` | 单岗位任务合同 | 本岗位对岗位产物负责 |
| `lead_case_preset` + `bounded_role_worker` | Case Control 派发的阶段任务 | Lead 对 Case 总结果，Worker 对增量产物 |

**Case Control（模型外）**职责：信号接收建单、定唯一主价值流+主场景+去重键、选 Lead、固定五契约 Bundle、装配 Skills/Tools、推进阶段状态、记自治异常账。AGT-002 枢衡提供场景制度/分诊/异常协调**能力**，但运行时路由由 Case Control 执行——AGT-002 不充当 LLM 自由路由器。

**装配清单**（运行前必须写入）：信号 Signal Envelope → Case Charter（范围/目标/约束/完成条件）→ Context Manifest（Lead/Worker 引用、Bundle 版本、Skill 描述、允许数据/工具清单）→ 资源预留/等待/冻结记录。

**能力复用 vs 身份**：50 岗是长期责任契约；既有 193 规划/46 首阶段 Agent 归并为技能/知识/工具/评估能力包，不并列为第二套组织。岗位类型、能力包、运行实例、并发任务分别计量——「50」不等于 50 个常驻模型实例。

## 关键边界

- Worker 返回缺口时给 `HOLD`+最小缺口说明，不自行补全；权限问题进 Frozen，状态不明先查权威回执。
- Lead 汇总 Decision Package 输出 Action Intent；模型不持有 Service Identity，资产动作走 Policy Gate→Execution Broker。
- 关联 Case（correlation_id）之间只读引用已验收产物，不共用资源预留。

## 相关卡片

- [八阶段协同协议](eight-stage-protocol.md)
- [自治异常与模型外控制](autonomy-exceptions.md)
- [契约与 Bundle 生命周期](../org-design/role-lifecycle-bundle.md)

## 高频问答索引

- 「岗位会互相聊天吗」→ 不会，单Case单Agent+Lead/Worker受控组队
- 「谁负责Case结果」→ Lead；Worker只交ArtifactEnvelope
- 「Worker能自己加权限吗」→ 不能，缺口返回HOLD

> 溯源：`raw/n7-org-layer.md`、`raw/n8-orchestration-playbook.md`；原文 `docs/07-orchestration/AUTONOMOUS-OPERATING-MODEL.md`、`docs/12-rollout/ROLE-PRESET-IMPLEMENTATION-TODO.md`、ADR-0012

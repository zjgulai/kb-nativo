---
title: PRD 与自治运营模型语料快照
doc_type: knowledge
module: nativo-agent-qa
topic: raw-snapshot
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# N13 · PRD 与自治运营模型语料（13-prd/PRD.md + 07-orchestration/AUTONOMOUS-OPERATING-MODEL.md）

## PRD v2.3 要点（13-prd/PRD.md）

产品定义：AI Native 组织数字分身系统——以经营场景组织 ~50 个可独立寻址 AI 岗位分身，统一八阶段协议驱动 Case，模型外控制层负责策略/幂等/回执/异常。

核心对象：Soul Contract、Role Playbook、Preset Blueprint、Role Release Bundle、Case、Context Manifest、Stage Artifact、ArtifactEnvelope、Action Intent、Policy Decision、Execution Attempt、Autonomy Exception、Service Identity、Data Contract、Acceptance、Evidence Pack。

功能需求主干：REQ-001~018 覆盖岗位资产管理、Bundle 版本化、Case 装配、八阶段产物门禁、Action Intent 提案、Policy Gate 判定、Execution Broker 派发、回执核验、自治异常、治理与审计、双层度量。

边界：方案公开发布≠批准生产动作；50 岗是设计资产非部署状态；GMV 为第一优先级但利润/现金流/约束分列；后置真人/HITL 非初始运行依赖。

## 自治运营模型 v2.3 要点（07-orchestration/AUTONOMOUS-OPERATING-MODEL.md）

运行原则：一张 Case 只选一条主价值流+一个主场景（D-025）；跨价值流信号拆 correlation_id、状态独立的多 Case 只引用已验收 Stage Artifact；模型只产 Action Intent，资产动作由模型外 Policy Gate+Execution Broker 控制；Emergency Guard 只在 FLOW-07 权威信号命中已发布互斥规则时启动。

Case 装配契约：Case Charter（目标/品牌市场账号商品/时间窗/唯一主价值流/主场景/去重键/完成条件）+ Context Manifest（lead_role_ref、worker_role_refs、role_release_bundle_ref 五契约版本+Hash+生命周期、Skill/产物 schema/保障规则、数据工具允许清单、运行冲突预留）。

组队三模式：`standalone_role_preset`（单岗对产物负责）/`lead_case_preset`（Lead 对 Case 整体负责）/`bounded_role_worker`（Worker 对增量产物负责）。Worker 不能自行增加角色/Skill/工具/范围/权限；需要新能力时返回缺口由 Case Control 重新装配。

FLOW-07 紧急保护双通道：正常通道 STG-01~08 顺序运行；紧急通道嵌在 STG-02 建单事务——Guard NO_MATCH 记录后正常建单；FREEZE 写 Pre-Case/Case Exception；PROTECT 经 Policy Gate，ALLOW 才本地事务提交 Case+STG-02+Guard Decision+Action Intent+Policy Decision+Outbox，Execution Broker 幂等派发+权威回执对账。紧急 Attempt 非 STG-07 产物；恢复/扩大/对外承诺/退款/召回仍走正常 STG-07。

八流程默认主岗位：FLOW-01 存量GMV→AGT-021；FLOW-02 新品验证→AGT-008；FLOW-03 供需履约→AGT-016；FLOW-04 新市场渠道→AGT-024；FLOW-05 客户旅程→AGT-034；FLOW-06 数据与工具→AGT-047；FLOW-07 重大事件→AGT-018；FLOW-08 经营复盘→AGT-001（管理层）。其他岗位可独立执行或经 ArtifactEnvelope 作 Worker 贡献阶段产物，不把 50 岗塞进同一上下文。

## 蒸馏去向

- 卡片：`cards/methodology/prd-overview.md`、`cards/agent-network/operating-model.md`
- 图谱：`graph/instances/s15-assets-rollout.*`

---
title: PRD v2.3 产品需求全景
doc_type: knowledge
module: nativo-agent-qa
topic: prd-overview
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# PRD v2.3 产品需求全景

## 核心问题

这个 AI 组织变革项目的 PRD 说了什么？产品边界、核心对象、功能需求怎么组织？

## 系统解答

**产品定义**：AI Native 组织数字分身系统——以经营场景组织约 50 个可独立寻址 AI 岗位分身，统一八阶段协议驱动 Case，模型外控制层负责策略/幂等/回执/异常。

**核心对象**（PRD 定义的领域模型）：Soul Contract、Role Playbook、Preset Blueprint、Role Release Bundle、Case、Context Manifest、Stage Artifact、ArtifactEnvelope、Action Intent、Policy Decision、Execution Attempt、Autonomy Exception、Service Identity、Data Contract、Acceptance、Evidence Pack。

**功能需求主干**（REQ-001~018+）：

- 岗位资产管理：Soul/Playbook/Blueprint 的版本化与 Bundle 绑定
- Case 装配：Case Charter + Context Manifest（Lead/Worker/Bundle 固定）
- 八阶段产物门禁：STG-01~08 顺序推进、产物验收、门禁放行
- 动作控制链：Action Intent 提案→Policy Gate 判定→Execution Broker 幂等派发→权威回执核验
- 治理与审计：Service Identity、Data Contract、Evidence Pack、Autonomy Exception
- 双层度量：L1 GMV 当期实测 + L2 品牌资产 proxy_only

**关键边界**（PRD 明确）：

- 方案公开发布（D-052 GitHub+Pages）≠ 批准生产动作；50 岗是设计资产非部署状态
- GMV 第一优先级，但利润/现金流/约束分列，不以单一指标替代
- 后置真人/HITL 是方向不是初始运行依赖
- 模型只产 Action Intent；资产动作由模型外 Policy Gate+Execution Broker 控制
- 一张 Case 只绑一条主价值流一个主场景（D-025）；跨价值流拆 correlation_id

## 关键边界

- PRD 是需求基线不是进度报告；实现状态以 STATUS.md 和门禁卡为准。
- REQ 编号对应具体可验收需求，PRD 本身不替代场景级规格（SCN-001~020）。
- v2.3 是当前版本；历史版本差异看 DECISIONS.md 决策记录。

## 相关卡片

- [自治运营模型](../agent-network/operating-model.md)
- [岗位资产三件套](../org-design/role-asset-triad.md)
- [实施门禁体系](implementation-gates.md)

## 高频问答索引

- 「PRD 说了什么」→ 50 岗数字分身+八阶段 Case 协议+模型外控制层的产品需求基线
- 「核心对象有哪些」→ Soul/Playbook/Blueprint/Bundle/Case/Manifest/Artifact/Intent/Policy/Attempt/Exception/Identity/Contract/Acceptance/Evidence
- 「REQ 是什么」→ PRD 功能需求编号（REQ-001~018+），每条对应可验收需求
- 「PRD 和 STATUS 区别」→ PRD 是需求定义，STATUS 是进度快照
- 「PRD 批准上线了吗」→ 没有，方案公开≠生产授权，全部 50 岗 production_authorized=false

> 溯源：`raw/n13-prd-operating-model.md`；原文 `docs/13-prd/PRD.md` v2.3

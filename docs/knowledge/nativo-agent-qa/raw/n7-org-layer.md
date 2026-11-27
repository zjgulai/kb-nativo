---
title: AI组织变革 · 组织/岗位/管理层/生命周期层蒸馏快照
doc_type: knowledge
module: nativo-agent-qa
topic: raw-n7
status: stable
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# raw/n7-org-layer.md — 组织与岗位层蒸馏快照（P1）

> 来源：`AI组织变革` 内部仓 docs/04-organization、docs/05-agents、docs/00-project/DECISIONS.md（D-020~D-083）。本文件为蒸馏摘要，非全文；权威原文以仓内文档为准。

## 四平面组织（D-021）

50 个 AI 岗位按责任性质分四平面：经营管理 5（AGT-001~005 中的 001-004+041）、业务运营 35、独立控制 5（AGT-005、042、043、044、050）、数据与 Agent 平台 5（AGT-045~049）。另有 8 个责任域作为第二正交视角（岗位专业能力归属），两视图不互替。四平面不表示行政上下级、不授予权限。

## 管理层 v2（D-062/D-065，取代 v1 的 1CEO+8CXO）

决策权平面与四平面正交：MGT-001 天時 CEO（全局组合）+ MGT-002 地利增长官（38 岗：AGT-001~004、006~039）+ MGT-003 人和治理官（12 岗：AGT-005、040~050）。v1 的 8-CXO 有 5 处双线归属，v2 全部消除。核心承重机制三条：①口径冻结权归 AGT-005+外部复核，治理官只有提案权；②涉治理官自身尺度争议走 L2b 真人所有者不经 CEO；③AGT-005 复核结论直达 CEO 与真人所有者、不向治理官汇报——必须由模型外机制保障，仅 Prompt 表达隔离时 MGT-003 不得进 Shadow。MDC/GOC 为第六类契约（管理域合同/全局约束合同）。

## 50 岗位名册要点（ROSTER）

每岗有独立 Soul Contract + Role Playbook + DSH Preset Blueprint + 五契约 + 不可变 Role Release Bundle。代表岗位：AGT-001 衡远（经营目标与资源统筹）、AGT-002 枢衡（场景分诊与异常协调，v2 起运行时路由由模型外 Case Control 替代）、AGT-021 北辰（Amazon 经营，FLOW-01 默认主人格）、AGT-023 自航（独立站，Shopify 首个试点主人格）、AGT-029 立言（品牌战略，FLOW-09 主人格）、AGT-047 接桥（数据产品与工具，FLOW-06/BVS-06 主人格）、AGT-050 门卫（信息安全与权限）。既有 193 规划/46 首阶段 Agent 资产归并为能力包，不并列为第二套组织。

## 契约与生命周期（D-022/D-023，ADR-0004/0005）

五份版本化契约：Business（AGT-001+流程主岗位提案）、Skill（AGT-048）、Runtime（AGT-049）、Access（AGT-050 提案，Policy Gate/Broker 执行）、Assurance（AGT-005 提案）。任何岗位/治理岗都无直接发布权，只能提 Change Proposal；确定性门禁决定发布/拒绝/回退。五契约绑定为不可变 Role Release Bundle（含 bundle_hash），七状态生命周期：Draft→Evaluated→Shadow→Limited→Production，Quarantined/Retired 为异常与终态；Case 固定启动时 Bundle，禁止静默跟随最新版。全部 50 岗 `production_authorized=false`。

## 部门映射（RESPONSIBILITY-MAP）

19 个现有部门/条线映射到 AI 岗位与受控外部执行边界（如全球营销服务中心→渠道 8 岗+FLOW-01/04/09；数字化中心→AGT-045~050+FLOW-06/08）。部门表只证明职责覆盖设计，不证明自动化已实现。

## 企业事实锚点（FACTS）

约 100 亿人民币规模（口径待核）、Amazon 65%/独立站 15%/其他约 20%、1013 家活跃店铺、2000+SKU、品类以 Momcozy 与可穿戴吸奶器为主、OEM 模式。F-039~F-049 记录 Shopify 试点链路：空白新店无上线产品（F-039）→绿地顺序（D-050）→治理底座方案（D-051）→现有 momcozy.com 即 Shopify 店铺、Amazon 有 Brand Registry+Business Reports+Brand Analytics、无品牌调研预算（走代理指标）、社媒允许主动触达、DME 渠道数据归产品线（F-041~F-049）。

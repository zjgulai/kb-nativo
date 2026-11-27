---
title: 组织设计域问答
doc_type: knowledge
module: nativo-agent-qa
topic: qa-org-design
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# 组织设计域问答

### Q1. 50 个 AI 岗位在组织上怎么分？
**A**：四平面按责任性质分——经营管理 5（AGT-001~004+041）、业务运营 35、独立控制 5（AGT-005/042/043/044/050）、数据与 Agent 平台 5（AGT-045~049）。另有 8 个责任域作第二视角（专业能力归属）。四平面不表示行政上下级、不授予权限。
> 溯源：`cards/org-design/four-plane-org.md`；术语 `nao:term:digital-clone`

### Q2. 管理层是什么结构？AI 之间有上级管理吗？
**A**：决策权平面 v2 = 1 个 CEO（MGT-001 天時）+ 2 个二级负责人（MGT-002 地利增长官管 38 岗、MGT-003 人和治理官管 12 岗）。管理层不进 Case 执行链、不与岗位会话、只读聚合视图，经 MDC/GOC 契约与配额生效。「50 岗无上级 Agent」（D-022）约束的是执行面，管理层是决策权平面而非 Agent 层级。
> 溯源：`cards/org-design/four-plane-org.md`；原文 `docs/04-organization/MANAGEMENT-LAYER.md`、D-062/D-065

### Q3. 每个岗位的配置怎么管理和发布？
**A**：五份版本化契约（Business/Skill/Runtime/Access/Assurance）绑定为不可变 Role Release Bundle，含 hash。任何岗位和治理岗都只能提 Change Proposal，无人能自发布；确定性门禁决定发布/拒绝/回退。七状态生命周期：Draft→Evaluated→Shadow→Limited→Production，外加 Quarantined/Retired。Case 固定启动时 Bundle，不静默跟随新版。目前 50 岗全部 `production_authorized=false`、Bundle 未实例化。
> 溯源：`cards/org-design/role-lifecycle-bundle.md`；术语 `nao:term:release-bundle`

### Q4. 这套组织覆盖哪些业务场景？
**A**：20 个候选场景 SCN-001~020，覆盖经营目标、市场需求、新品、产品开发、准入、采购、补货、物流、上架、定价、广告、品牌、独立站、订单异常、客服、对账、资金、账号健康、组织绩效、数据与 AI 运行。场景是待验证的问题分类，非已批准自动化；一项场景可兼容多条价值流，但每张 Case 只绑一个主场景+一条主流。
> 溯源：`cards/org-design/scenario-catalog.md`；术语 `nao:term:value-stream`

### Q5. 有多少条业务价值流？分别是谁负责？
**A**：9 条业务经营流+4 条能力供应流。FLOW-01 存量 GMV（Amazon AGT-021/Shopify AGT-023）、02 新品验证（AGT-008）、03 供需履约（AGT-016）、04 市场进入（AGT-024）、05 客户旅程（AGT-034）、06 数据与工具（AGT-047）、07 重大事件（AGT-018/账号 AGT-027）、08 经营复盘（AGT-001）、09 品牌资产经营（AGT-029，D-078 新增，品牌资产+GMV 双层 KPI）。CVS-01~04 分别产出 Role Bundle/Skill/连接器/Release。
> 溯源：`cards/org-design/value-streams-13.md`；`cards/org-design/scenario-catalog.md`

### Q6. 既有的 193 个 Agent 规划和 46 个首阶段 Agent 怎么处理？
**A**：不并列为第二套组织，归并为技能、知识、工具和评估能力包，映射到 50 个长期岗位（方法见能力资产整合设计）。50 岗是唯一长期责任身份；归并细节待 R04-Q4 确认。
> 溯源：`cards/org-design/ai-native-org-overview.md`；原文 `docs/05-agents/EXISTING-AGENT-CONSOLIDATION.md`、F-018

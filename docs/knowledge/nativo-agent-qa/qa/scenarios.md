---
title: 场景与价值流域问答
doc_type: knowledge
module: nativo-agent-qa
topic: qa-scenarios
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# 场景与价值流域问答

### Q1. 这套 AI 组织覆盖哪些业务场景？
**A**：20 个候选场景 SCN-001~020：经营目标资源分配、消费者洞察、产品机会立项、产品定义、出海准入/IP、采购供应商、库存补货、物流履约、上架本地化、定价促销、广告投放、内容传播、独立站体验、订单异常、客服服务、财务对账、资金管理、账号健康、组织绩效、数据与 AI 运行。全部为 v1 设计规格，候选映射待企业验证。
> 溯源：`cards/org-design/scenario-catalog.md`、`cards/org-design/scenarios/scn-*.md`；原文 `docs/03-scenarios/CATALOG.md`

### Q2. SCN-001 是什么场景？谁负责？
**A**：经营目标、预算与资源分配——整个 AI 组织的顶层调度器，把经营目标分解为预算包与资源约束。AI 结果负责人：FLOW-08 绑定时 AGT-001 衡远；FLOW-01/06 绑定时以该流负责人为准。红线：AI 只提分配建议与约束校验，不替经营层拍板预算。
> 溯源：`cards/org-design/scenarios/scn-001.md`

### Q3. SCN-011 广告投放场景怎么跑？
**A**：把广告预算转化为可解释、可归因、可回滚的投放决策，显式管理「品牌资产（品）」与「当期效果（效）」双层结果。兼容 FLOW-01/09：FLOW-09 绑定时 AGT-029 立言负责品牌沉淀口径，FLOW-01 绑定时以 BVS-01 负责人（AGT-023）为准，两层结果不得同一 Case 兼负（D-025 拆双 Case 用 correlation_id）。STG-05 产出「投放调整与实验包」。
> 溯源：`cards/org-design/scenarios/scn-011.md`；术语 `nao:term:value-stream`

### Q4. 场景和价值流是什么关系？
**A**：13 条价值流（9 业务经营流 BVS-01~09 + 4 能力供应流 CVS-01~04）是业务闭环的主干；20 个场景是问题分类。一张 Case 只绑一条主价值流+一个主场景；场景可兼容多条流，但跨流信号拆成共享 correlation_id、状态独立的 Case。9 条流岗位并集覆盖全部 50 岗。
> 溯源：`cards/org-design/value-streams-13.md`、`cards/org-design/scenario-catalog.md`

### Q5. 场景里的 AI 能直接执行动作吗？
**A**：不能。所有场景统一走八阶段协议，STG-07 动作只以 Action Intent 存在：Policy Gate 判定→Execution Broker 执行→回执核验。当前阶段无企业系统授权，多数动作记 `NoActionRecord`。冻结条件各场景不同（如 SCN-011：平台凭据缺失/预算上限未声明/归因口径冲突）。
> 溯源：`cards/agent-network/eight-stage-protocol.md`、`cards/agent-network/autonomy-exceptions.md`、`cards/org-design/scenarios/scn-011.md`

### Q6. 哪些场景涉及资金和财务？
**A**：SCN-016 对账结算（GMV→净回款→费用→净利桥接，AGT-040/041 域）、SCN-017 资金管理（付款计划/回款催收/融资/汇率对冲，FLOW-08 域）、SCN-001 预算资源分配（顶层调度）。财务合规面岗位：AGT-040~044。
> 溯源：`cards/org-design/scenarios/scn-016.md`、`scn-017.md`、`cards/org-design/roles/agt-040.md`~`agt-044.md`

### Q7. 这些场景现在能跑吗？进展到哪了？
**A**：不能跑——全部是 v1 设计规格，候选映射待企业验证；50 岗 Bundle 未实例化、无企业系统连接、无生产授权。推进路径：RP-G0~G8 门禁（资产盘点→契约冻结→回放→DSH 投影→沙箱→Shadow→Limited→Production）+ Shopify 试点先行（治理底座方案→授权后 SHOP-G2~G5→产品上线满 30 天→FLOW-01 Shadow）。
> 溯源：`cards/methodology/implementation-gates.md`、`cards/org-design/scenario-catalog.md`

### Q8. 一个场景能同时属于多条价值流吗？
**A**：场景可兼容多条流（如 SCN-011 兼容 FLOW-01/09），但**一张 Case 只绑一条主流+一个主场景**。跨流结果责任（如投放的品牌资产 vs 当期 GMV）必须拆成两个 Case 用 correlation_id 关联，不允许一个 Case 背两层结果责任。
> 溯源：`cards/org-design/value-streams-13.md`、`cards/org-design/scenarios/scn-011.md`；决策 D-025

### Q9. SCN-020 数据与 AI 运行场景管什么？
**A**：口径、数据质量和工具闭环——数据可不可信、知识新不新、系统通不通、AI 跑没跑好。STG-05 产出「基础设施行动包」（数据修复/知识更新/系统修复/岗位调整/安全加固建议）。主要参与 AGT-045~050 数据与 AI 运行面岗位。
> 溯源：`cards/org-design/scenarios/scn-020.md`、`cards/org-design/roles/agt-045.md`~`agt-050.md`

### Q10. 场景的验收看什么？
**A**：每场景统一「验收与经济性」框架：产物验收（Evidence Pack 来源齐全率、每条结论带可证伪条件与停止条件）、经营指标（场景特化 KPI）、双层 KPI 关系（品牌资产长周期 vs GMV 护栏，冲突触发 AGT-005 复核不得取平均）、经济性门槛（首周期验收前提）、必须回放清单（列出应被拦截的典型失败，如平台自归因当因果、预算动作超 Charter）。
> 溯源：`cards/org-design/scenarios/scn-*.md` 验收节；`cards/org-design/scenario-catalog.md`

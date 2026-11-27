---
title: 实施路径与试点域问答
doc_type: knowledge
module: nativo-agent-qa
topic: qa-rollout-implementation
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# 实施路径与试点域问答

### Q1. FLOW-09 路线图分几个阶段？现在到哪了？
**A**：P0 设计基线（✅完成：20场景v1+4 Skill契约+双层KPI+试点章程等）→ P1 诊断试点（🔄当前：Amazon vs DTC 覆盖缺口诊断）→ P2 影子运行（四场景产方案不执行）→ P3 受控动作（Action Intent 通道开放）→ P4 扩展（三波次铺开）。P1 卡在 G1 数据门 NOT READY。
> 溯源：`cards/methodology/rollout-roadmap.md`

### Q2. 试点第一个 Case 是什么？预期产出什么？
**A**：「Momcozy 美国站可穿戴吸奶品类 · Amazon vs DTC 覆盖缺口诊断」——主场景 SCN-002、主岗位 AGT-029 立言、主价值流 FLOW-09。预期产出 `coverage_audit_report`+`segmentation_hypothesis_pack`→`NoActionRecord`（只诊断不动手）。
> 溯源：`cards/methodology/rollout-roadmap.md`、`cards/methodology/pilot-gates.md`

### Q3. 试点门禁现在各道过没过？
**A**：G0 范围环境 PARTIAL（业务齐、AGT-029 Bundle 未固定）；G1 受控读取 NOT READY（关键路径，等真实数据样例+Scope 确认）；G2 影子闭环 BLOCKED by G1；G3 有限动作 N/A（诊断 Case 无外部动作）；G4 扩展 FUTURE。
> 溯源：`cards/methodology/pilot-gates.md`

### Q4. 试点缺什么数据？拿不到怎么办？
**A**：四硬缺口——Amazon 后台权限、品牌调研预算、社媒触达边界、DME 数据权属。未答按降级路径：代理指标标 `proxy_only`、置信度 `low`、覆盖矩阵标 `unknown`/`manual_snapshot`。不阻塞文档但阻塞对应证据等级。
> 溯源：`cards/methodology/pilot-gates.md`

### Q5. Shopify 店现在什么状态？未来怎么上线？
**A**：空白新店无产品（F-039/D-050），当前只做治理底座方案（D-051 不动店铺）。未来授权后：FLOW-04 建店（AGT-024）+FLOW-02 产品（AGT-008）+FLOW-06 数据（AGT-047）三 Case 并行，首批产品上线+30 完整销售日后 FLOW-01 存量 GMV Shadow（AGT-023）。
> 溯源：`cards/methodology/shopify-governance.md`

### Q6. Shopify 治理底座六个域是什么？
**A**：SG-01 主体与身份（SHOP_IDENTITY_CARD）、SG-02 商业基线（MARKET_POLICY_MATRIX）、SG-03 身份与访问（ACCESS_MATRIX，AGT-050 主责 AGT-044 复核）、SG-04 商品内容标准（CATALOG_GOVERNANCE_STANDARD）、SG-05 变更与发布（CHANGE_CONTROL_PLAYBOOK）、SG-06 数据审计连续性（EVIDENCE_PACK_SCHEMA）。各有 HOLD 码保护性暂停。
> 溯源：`cards/methodology/shopify-governance.md`

### Q7. 实施章程的五条工作线是什么？
**A**：场景自治（八阶段/Case 装配/门禁）、数据与度量（数据契约/KPI/证据包）、业务控制（Intent→Policy→Broker→回执）、Harness 资产（Soul/Playbook/Blueprint/Bundle/preset）、能力整合（193/46 能力归并为能力包）。
> 溯源：`cards/methodology/implementation-charter.md`

### Q8. PRD v2.3 的产品边界是什么？
**A**：50 岗可独立寻址数字分身+八阶段 Case 协议+模型外控制层。核心约束：方案公开≠生产授权、GMV 优先但利润/现金流/约束分列、一 Case 一主价值流一主场景、模型只产 Intent 不执行、后置 HITL 非初始依赖。
> 溯源：`cards/methodology/prd-overview.md`

### Q9. 自治运营模型里 Worker 能自己加工具或转授权吗？
**A**：不能。Worker 只消费已验收 Stage Artifact、返回带来源 ArtifactEnvelope；不能自行增加角色/Skill/工具/范围/权限，需要新能力时返回缺口由 Case Control 重新装配。禁隐式会话与递归转授权。
> 溯源：`cards/agent-network/operating-model.md`、`cards/agent-network/case-lead-worker.md`

### Q10. FLOW-07 紧急通道和正常通道什么区别？
**A**：正常通道 STG-01~08 顺序推进；紧急通道嵌在 STG-02 建单事务，仅在权威信号命中已发布互斥规则时启动——Guard 判定后经 Policy Gate，ALLOW 才原子提交 Case+Outbox，Broker 幂等派发。紧急 Attempt 不是 STG-07 产物，恢复/扩大动作仍走正常七阶段。
> 溯源：`cards/agent-network/operating-model.md`、`cards/agent-network/autonomy-exceptions.md`

---
title: 岗位资产与契约域问答
doc_type: knowledge
module: nativo-agent-qa
topic: qa-assets-contracts
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# 岗位资产与契约域问答

### Q1. 每个 AI 岗位由哪些资产组成？
**A**：四类设计资产——岗位规格（`roles/AGT-xxx.md`）、Soul Contract（人格判断原则）、Role Playbook（十节执行契约）、Preset Blueprint（DSH 装配蓝图）——加五份版本化契约（Business/Skill/Runtime/Access/Assurance）绑定的不可变 Role Release Bundle。50 岗全部设计完成（RP-G0）。
> 溯源：`cards/org-design/role-asset-triad.md`、`raw/n11-contract-assets.md`

### Q2. Soul Contract 和 Role Playbook 有什么区别？
**A**：Soul 管「我是谁」——人格、灵魂原则、停止信号，不授予任何权限；Playbook 管「我怎么做」——十节契约覆盖使命/触发/六步执行/产物/协同/Skills/评估/验收。两者与 Preset Blueprint 一起由 Bundle 版本绑定。
> 溯源：`cards/methodology/role-playbook-anatomy.md`、`cards/org-design/roles/agt-023.md`

### Q3. Role Release Bundle 是什么？改契约会影响正在跑的 Case 吗？
**A**：Bundle 是五份契约（版本固定）+bundle_hash+created_at+provenance 的不可变发布单元。改任一契约生成新 Bundle 不覆盖旧版；Case 固定启动时的 Bundle 版本，不热改运行中 Case。
> 溯源：`cards/org-design/role-asset-triad.md`、`cards/org-design/role-lifecycle-bundle.md`

### Q4. 岗位能自己发布新版本或改自己的权限吗？
**A**：不能。岗位只能提 Change Proposal；AGT-048/049/050/005 只有候选维护/检查/否决/恢复建议权，无发布权。权限由 Access 契约+Policy Gate 控制，模型只提 Action Intent。当前全部 50 岗 `production_authorized=false`。
> 溯源：`cards/org-design/role-asset-triad.md`、`cards/agent-network/autonomy-exceptions.md`

### Q5. standalone 和 Lead/Worker 组队模式有什么区别？
**A**：同一 Bundle 下两种入口。standalone 单岗对岗位产物负责、交 ArtifactEnvelope 给验收者；组队时 Lead 对 Case 整体负责、Worker 只对增量产物负责且只消费已验收 Stage Artifact。Worker 不能自行加角色/Skill/工具/范围/权限。
> 溯源：`cards/agent-network/case-lead-worker.md`、`cards/methodology/role-playbook-anatomy.md`

### Q6. Preset Blueprint 现在能直接导入 DSH 运行吗？
**A**：不能。Blueprint 状态是 `blueprint_only_not_importable`；目标 DSH 版本/schema 未核实（RP-M3/M4 未开始），未核实前不生成可导入 JSON。本地 `.agent-presets/` 输出只是中间产物非生产证据。
> 溯源：`cards/methodology/preset-pipeline.md`、`raw/n11-contract-assets.md`

### Q7. Role Playbook 的十节分别管什么？
**A**：①独立使命与完成定义 ②人格灵魂与判断原则 ③触发输入与边界 ④六步执行 Playbook ⑤产物合同 ⑥协同方法（Lead/Worker+Envelope）⑦Skills/工具/记忆 ⑧评估与晋级 ⑨DSH Preset 映射 ⑩验收清单。动作只声明 Intent 不直接执行。
> 溯源：`cards/methodology/role-playbook-anatomy.md`

### Q8. RP-G0~G8 门禁和 PILOT-G0~G4 什么关系？
**A**：两套正交门禁。RP-G0~G8 管「50 岗资产→preset→运行」的资产流水线（盘点→契约冻结→回放→DSH投影→沙箱→Shadow→Limited→Production）；PILOT-G0~G4 管「经营试点 Case」的推进（样本→受控读取→影子→有限动作→扩展）。另有 SHOP-G（店铺）与 ORG-G（组织变革）两套，四套互不冲突。
> 溯源：`cards/methodology/implementation-gates.md`、`cards/methodology/implementation-charter.md`

### Q9. 岗位的「人格」会扩大它的权限吗？
**A**：不会。人格描述只定义工作风格与判断原则，可检验化但不能扩大数据访问、业务权限或预算。权限完全由 Access 契约和动作策略决定；`access.default_decision: deny`，凭据永不对模型可见。
> 溯源：`cards/org-design/role-asset-triad.md`、`cards/org-design/roles/agt-001.md`

### Q10. preset 注入流水线走到哪一步了？
**A**：RP-M2 已完成——compiler+validator 落地、50 个派生 preset 重生成、L1–L12 共 5106 条断言通过。卡在 M3：目标 DSH 版本/schema 未核实，不能生成可导入投影。M5/M6 运行证据未开始。
> 溯源：`cards/methodology/preset-pipeline.md`

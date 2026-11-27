---
title: 岗位与角色域问答
doc_type: knowledge
module: nativo-agent-qa
topic: qa-roles
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# 岗位与角色域问答

### Q1. 50 个 AI 岗位都有哪些？怎么查某个岗位？
**A**：50 个可独立寻址的逻辑 AI 岗位分身（AGT-001~050），每个有分身名、职责、责任域、参与流程和业务场景。查岗位直接问编号或分身名（如「AGT-023」「自航」），知识库有逐岗位卡 `cards/org-design/roles/agt-*.md`；名册级总览见四平面组织卡。
> 溯源：`cards/org-design/roles/`、`cards/org-design/four-plane-org.md`；原文 `docs/05-agents/roles/`、`ROSTER.md`

### Q2. AGT-001 衡远是做什么的？
**A**：经营目标与资源统筹（经营管理面）。把 GMV 目标转为可执行的业务优先级和资源方案，标准产物为「目标与资源决策包」。FLOW-08 默认 AI 结果负责人。核心判断原则：**每个优先级都必须说明放弃了什么**。
> 溯源：`cards/org-design/roles/agt-001.md`

### Q3. AGT-023 自航负责什么？
**A**：独立站经营与转化（渠道经营面）。改善品牌独立站购买闭环，产物为「独立站经营与实验包」，参与 FLOW-01/04/05/06/09，场景 SCN-009/010/013。是 Shopify 首个试点主人格、FLOW-01 DTC 实例。判断原则：局部点击改善必须观察最终购买结果。
> 溯源：`cards/org-design/roles/agt-023.md`

### Q4. 哪些岗位管钱和财务？
**A**：财务与合规面 5 岗——AGT-040 清账（GMV 结算与会计对账）、AGT-041 守金（经营财务与资金）、AGT-042 合账（税务与跨境实体协作）、AGT-043 律衡（法务与知识产权）、AGT-044 安界（产品合规与隐私）。经营管理面另有 AGT-001 负责资源统筹。
> 溯源：`cards/org-design/roles/agt-040.md`~`agt-044.md`、`raw/n9-role-specs.md` 名册表

### Q5. 哪些岗位管数据和 AI 平台运行？
**A**：数据与 AI 运行面 5 岗——AGT-045 同尺（业务口径与主数据）、AGT-046 清源（数据工程与质量）、AGT-047 接桥（系统集成与业务工具）、AGT-048 积知（知识技能与 Playbook 治理）、AGT-049 稳行（Agent 平台与可靠运行）、AGT-050 门卫（信息安全与权限）。注：独立控制面另有 AGT-005 守衡做内控审计复核。
> 溯源：`cards/org-design/roles/agt-045.md`~`agt-050.md`、`cards/org-design/four-plane-org.md`

### Q6. 岗位的「人格」和「权限」是一回事吗？
**A**：不是，三分离定义。人格（Soul Contract）只描述工作风格与判断原则（如「每个优先级都必须说明放弃了什么」），可检验化但**不能扩大数据访问、业务权限或预算**；权限由 Access Contract 与动作策略决定，模型只提 Action Intent，资产动作走 Policy Gate+Broker。
> 溯源：`cards/org-design/role-lifecycle-bundle.md`、`cards/agent-network/autonomy-exceptions.md`；术语 `nao:term:soul-contract`/`nao:term:policy-gate`

### Q7. 岗位怎么发布上线？什么状态算生效？
**A**：五份版本化契约（Business/Skill/Runtime/Access/Assurance）绑定为不可变 Role Release Bundle；生命周期 Draft→Evaluated→Shadow→Limited→Production（另有 Quarantined/Retired）。无人能自发布，确定性门禁裁决。Case 固定启动时 Bundle 版本，不静默跟随新版。当前 50 岗全部未授权生产。
> 溯源：`cards/org-design/role-lifecycle-bundle.md`；术语 `nao:term:release-bundle`

### Q8. 岗位之间会互相聊天协作吗？
**A**：不会自由互聊。每张 Case 只运行一个 Case Agent 绑一个主岗位人格；复杂 Case 由模型外 Case Control 以 Lead/Worker 受控组队，Worker 只经已验收 ArtifactEnvelope 交接产物，Lead 持有结果责任。图谱中无岗位间运行通信边。
> 溯源：`cards/agent-network/case-lead-worker.md`、`cards/agent-network/eight-stage-protocol.md`

### Q9. 每个岗位的「核心判断原则」是什么？
**A**：每岗一条可检验原则，写进 Soul Contract 并作为行为验收的诱导测试（如 AGT-050 门卫：「岗位人格不能扩大权限」；AGT-023 自航：「局部点击改善必须观察最终购买结果」；AGT-001 衡远：「每个优先级都必须说明放弃了什么」）。逐岗见 `cards/org-design/roles/` 各卡「人格与判断」段。
> 溯源：`cards/org-design/roles/agt-*.md`；术语 `nao:term:soul-contract`

### Q10. 岗位能直接改价、发消息、下单吗？
**A**：不能。模型只提出 Action Intent；Policy Gate 判 ALLOW/HOLD/DENY/NO_ACTION，Execution Broker 持 Service Identity 执行并回执。提示词约束≠服务端权限。缺策略/回执不明/数据冲突时冻结受影响范围记自治异常账，不整单重跑。
> 溯源：`cards/agent-network/autonomy-exceptions.md`；术语 `nao:term:policy-gate`/`nao:term:execution-broker`

---
title: Agent 网络与运行机制问答
doc_type: knowledge
module: nativo-agent-qa
topic: qa-agent-network
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# Agent 网络与运行机制问答

### Q1. 一张工单（Case）实际怎么跑？岗位会互相聊天吗？
**A**：不会互聊。每张 Case 只运行一个 Case Agent 绑一个主岗位人格；复杂 Case 由模型外 Case Control 编排一个 Lead+若干 Worker，Worker 只经已验收 ArtifactEnvelope 交接增量产物，Lead 持有结果责任。Worker 不能共享隐式会话、转授权限或自行加角色。
> 溯源：`cards/agent-network/case-lead-worker.md`；术语 `nao:term:case-agent`/`nao:term:lead-worker`

### Q2. 八阶段协同协议是什么？
**A**：STG-01 信号接收→02 范围建单→03 上下文装配→04 证据诊断→05 方案产物→06 Assurance 门禁→07 受控动作（Intent→Policy Gate→Broker）→08 回执核验关闭。每阶段产物+Stage Acceptance Record 落 Ledger；无外部动作也走 STG-07 产生 NoActionRecord。图谱中无岗位间运行通信边。
> 溯源：`cards/agent-network/eight-stage-protocol.md`

### Q3. AI 能自己执行资产动作吗（改价/发消息/采购）？
**A**：不能直接执行。模型只提 Action Intent，Policy Gate 判 ALLOW/HOLD/DENY/NO_ACTION，Execution Broker 持 Service Identity 执行并回执。提示词约束≠服务端权限。无适用策略/回执不明/数据冲突时冻结受影响范围记自治异常账，不整单重跑。
> 溯源：`cards/agent-network/autonomy-exceptions.md`；术语 `nao:term:policy-gate`/`nao:term:execution-broker`

### Q4. FLOW-07 重大事件的 Emergency Guard 是什么？
**A**：质量/账号重大事件的模型外确定性保护通道。权威信号唯一命中已发布互斥规则且 Case 绑定成立时，Guard 在 STG-02 事务内提交固定最小可逆保护动作（如标记复核+暂停关联促销），模型不选参不扩围；TTL 只限首次派发。恢复/扩围/退款/召回/永久变更只走正常 STG-07。具体规则尚未发布。
> 溯源：`cards/agent-network/autonomy-exceptions.md`；术语 `nao:term:emergency-guard`

### Q5. 工具失败、回执丢失、数据缺失时系统怎么处理？
**A**：自治异常基线——无策略冻结对象记缺口；工具拒绝留证据重匹配不换身份绕过；回执不明先查外部状态按幂等键定重试/补偿/冻结；数据过期冲突标质量状态不用缺失值当零；复核否决返工/缩范围/冻结，发起者不能换会话绕过；外部主体未响应记等待隔离依赖范围。Case 状态分 Waiting/Rework/Frozen。
> 溯源：`cards/agent-network/autonomy-exceptions.md`

### Q6. 初始运行需要真人审批（HITL）吗？
**A**：不需要。初始运行不设真人负责人或 HITL 为常规节点；实物/资质/法定签署经受控外部执行主体取真实回执。未来真人组织是后置设计，须真实运行数据+明确动作范围+独立组织决定，不从 50 岗倒推裁员。
> 溯源：`cards/agent-network/autonomy-exceptions.md`；原文 `docs/07-orchestration/AUTONOMOUS-OPERATING-MODEL.md` 后置 HITL 节

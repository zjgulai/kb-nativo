---
title: 实施章程与五条工作线
doc_type: knowledge
module: nativo-agent-qa
topic: implementation-charter
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# 实施章程与五条工作线

## 核心问题

整个实施按什么章程推进？五条工作线各管什么？什么算「成功证据」？

## 系统解答

`IMPLEMENTATION-CHARTER.md` 是 12-rollout 的顶层实施依据，定义已确认方向、阶段门、工作线分工与成功判据。

**七条已确认方向**：50 逻辑岗位+8 责任域+8 流程组织；每 Case 一主价值流一主场景一主岗位；GMV 第一优先级（原始/取消退款/约束分列）；八阶段产物门禁+模型外 Case Control、无真人 HITL 常规节点；MCP/native tools/API/hooks 连接、工具 UI 可为入口；DSH 管执行、业务控制层管工单/策略/幂等/回执/异常；存量 GMV 与新品验证并行；FLOW-07 Emergency Guard 双通道。

**PILOT-G0~G4 阶段门**：G0 样本与环境→G1 受控读取→G2 影子闭环→G3 有限自主动作→G4 扩展决定；每阶段可停止回退，G3 不由文档自动触发。

**五条工作线**：

| 工作线 | 管什么 |
|--------|--------|
| 场景自治 | 八阶段协议、Case 装配、门禁推进、异常恢复 |
| 数据与度量 | 数据契约、口径、双层 KPI、证据包 |
| 业务控制 | Action Intent→Policy Gate→Execution Broker→回执链 |
| Harness 资产 | Soul/Playbook/Blueprint/Bundle/preset 注入 |
| 能力整合 | 193/46 能力盘点归并为能力包，不删既有能力 |

**成功证据**（每阶段验收要交的东西）：同口径基线、Case Charter、Context Manifest、八阶段产物、Acceptance、策略允许/拒绝记录、回执、GMV 与约束结果、自治异常/恢复记录、模型+工具+外部成本、Bundle 版本。观察窗口滚动 30 天；试点 GMV=`gross_sales`；连接身份=试点专用 Dev Dashboard App + client_credentials。

## 关键边界

- 章程是实施依据不是授权书——「已确认方向」指设计已定，生产动作仍需逐门授权。
- G3 有限动作不是自动到达的，需逐阶段证据+评审；文档存在≠门已过。
- 成功证据要求全链路可回放：没有回执和成本记录的「成功」不算数。

## 相关卡片

- [实施门禁体系总览](implementation-gates.md)
- [FLOW-09 路线图](rollout-roadmap.md)
- [自治运营模型](../agent-network/operating-model.md)

## 高频问答索引

- 「实施按什么章程走」→ IMPLEMENTATION-CHARTER：七条方向+PILOT-G0~G4+五工作线
- 「五条工作线是什么」→ 场景自治/数据度量/业务控制/Harness资产/能力整合
- 「什么算成功证据」→ 基线+Charter+Manifest+八阶段产物+Acceptance+回执+成本+Bundle版本全链路
- 「PILOT-G3 怎么触发」→ 不自动触发，需 G2 证据+评审+授权位翻转
- 「193/46 是什么」→ 能力盘点数，归并为能力包不删既有能力

> 溯源：`raw/n12-rollout-implementation.md`；原文 `docs/12-rollout/IMPLEMENTATION-CHARTER.md`

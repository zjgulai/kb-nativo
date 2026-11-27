---
title: 自治异常基线与模型外控制（Policy Gate / Execution Broker / Emergency Guard）
doc_type: knowledge
module: nativo-agent-qa
topic: agent-network-autonomy
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# 自治异常基线与模型外控制

## 核心问题

AI 岗位出错/缺数据/工具失败时怎么办？AI 能不能自己执行资产动作？紧急情况怎么处理？

## 系统解答

**模型外控制链**：模型只提出 Action Intent（工单+来源+目标+参数摘要+策略+幂等键）；Policy Gate 给出 ALLOW/HOLD/DENY/NO_ACTION；Execution Broker 持有 Service Identity 执行并写回执；业务系统-of-record 保存权威状态。**提示词约束不等于服务端权限**（D-020）。工具是 Agent 的手和脚，工具 UI 不是权威记录。

**自治异常基线**（候选，待 R04-Q3 确认）：

| 情况 | 推荐反应 | 禁止 |
|------|---------|------|
| 无适用动作策略 | 冻结受影响对象，记缺口，其余继续 | 用通用提示词补写权限 |
| 工具拒绝/跨范围 | 留拒绝证据，重匹配范围/工具 | 换身份/会话/参数绕过 |
| 回执不明 | 先查外部状态，按幂等键定重试/补偿/冻结 | 整单重跑 |
| 数据过期/冲突 | 标质量状态，切权威源或暂停决策 | 缺失值当零 |
| 独立复核否决 | 返工/缩范围/冻结 | 发起者换新工单绕过 |
| 外部主体未响应 | 记等待与时效，隔离依赖范围 | 标为完成 |

**Emergency Guard**（FLOW-07 专用，D-026）：权威信号唯一命中已发布互斥规则+Case 绑定成立时，模型外 Guard 在 STG-02 本地事务原子提交固定保护 Intent/Policy/Outbox；只许固定最小可逆暴露控制，TTL 只限首次派发不自动恢复。绑定前歧义只写 Pre-Case Exception 冻结信号范围；恢复/扩围/退款/召回/永久变更只走正常 STG-07。具体规则/阈值/模板/身份**尚未发布**。

**后置 HITL**：初始运行不设真人负责人或 HITL 为常规节点；实物/资质/法定签署经受控外部执行主体取真实回执。未来真人组织须真实运行数据+明确动作范围+合法要求+独立组织决定，不从 50 岗倒推裁员。

## 关键边界

- 冻结尽量限到受影响 Case/对象，不能换会话/换主岗位/重跑整单绕过。
- Agent 不能自行解除 Quarantined；回退须核对已发生外部动作与幂等键。
- 经济性用 GMV/约束/等待/异常/全成本/复用衡量，不用聊天量或 Agent 数量。

## 相关卡片

- [八阶段协同协议](eight-stage-protocol.md)
- [Case Agent 与 Lead/Worker](case-lead-worker.md)

## 高频问答索引

- 「AI能自己执行资产动作吗」→ 不能，Intent→Policy Gate→Broker
- 「回执丢了怎么办」→ 先查外部状态按幂等键，禁整单重跑
- 「Emergency Guard能做什么」→ 只许最小可逆暴露控制，禁恢复/扩围

> 溯源：`raw/n8-orchestration-playbook.md`、`raw/n1-project-decisions.md`；原文 `docs/07-orchestration/AUTONOMOUS-OPERATING-MODEL.md`、`docs/06-playbooks/PLAYBOOKS.md`、D-016/D-020/D-024/D-026

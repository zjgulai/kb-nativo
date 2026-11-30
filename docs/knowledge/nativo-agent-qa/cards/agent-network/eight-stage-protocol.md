---
title: 八阶段协同协议（STG-01~08 产物门禁流）
doc_type: knowledge
module: nativo-agent-qa
topic: agent-network-eight-stage
status: stable
created: 2026-11-28
updated: 2026-11-30
owner: self
source: human+ai
---

# 八阶段协同协议

## 核心问题

一张 Case 从信号到关闭经过哪些阶段？每阶段交付什么、谁把关？

## 系统解答

全部 9 条业务经营价值流（另含 4 条能力供应流）+20 个候选场景共用同一协议（D-024，ADR-0006）。相邻阶段可在同一次模型回合完成，但每阶段产物+Stage Acceptance Record 必须分别落 Case/Event Ledger。

| 阶段 | 主体 | 正式产物 | 最低接收条件 |
|------|------|---------|-------------|
| STG-01 信号接收 | Case Control、系统记录 | Signal Envelope | 触发 ID/来源/时间/去重键/数据分类可追踪 |
| STG-02 范围与建单 | Case Control、Ledger | Case Charter | 恰好一个主流+一个主场景，范围/目标/约束/完成条件明确 |
| STG-03 上下文装配 | Case Control、Skill Registry | Context Manifest | 单主岗位人格+固定 Bundle；Skill/Tool 不超五契约；不暴露凭据 |
| STG-04 证据与诊断 | Case Agent、只读工具 | Evidence Pack、Diagnosis Record | 来源/版本/新鲜度/冲突/缺口/推断/不确定性明确 |
| STG-05 方案产物 | Case Agent 按需加载 Skill | Decision Package | 符合流程产物 schema，含目标/约束/范围/预期/停止条件 |
| STG-06 Assurance 门禁 | 确定性 Assurance Gate（必要时只读 Evaluator Delegate） | Assurance Decision | 硬校验通过；Evaluator 不能扩权或批准资产动作 |
| STG-07 受控动作 | Case Agent、Policy Gate、Execution Broker | Action Intent、Policy Decision、Execution Attempt 或 NoActionRecord | 每 Intent 有策略结论；仅 ALLOW 产生执行尝试；模型无 Service Identity |
| STG-08 回执核验与关闭 | Case Agent、Case Control、Ledger | Verified Receipt、Case Closure | 外部状态/经营结果/约束/异常/成本核对完成；关闭后异步学习提取 |

**要点**：STG-06 的 Assurance Decision 是业务输入之一，Stage Acceptance Record 控制状态转换，两者都不是资产授权。无外部动作也走 STG-07 产生 NoActionRecord。图谱中无岗位间运行通信边。

**异常状态**：Waiting（输入缺失/依赖不可用）→同阶段重核继续；Rework Required（产物/Assurance 被拒）→回明确阶段产新版本；Frozen（回执不明/Bundle 隔离/资源争用）→查权威状态+恢复门禁。三者都是 Case 状态，与 Bundle 的 Quarantined 分开。

## 关键边界

- Emergency Guard 是 FLOW-07 在 STG-02 建单事务内的模型外保护电路，不是第九阶段；紧急 Attempt 不替代 STG-07。
- Policy Gate 结论：ALLOW / HOLD / DENY / NO_ACTION；模型只提 Intent。

## 相关卡片

- [Case Agent 与 Lead/Worker](case-lead-worker.md)
- [自治异常与模型外控制](autonomy-exceptions.md)
- [Emergency Guard 细节见自治异常卡 §Emergency Guard](autonomy-exceptions.md)

## 高频问答索引

- 「Case经过哪些阶段」→ STG-01~08 逐阶段产物与接收条件
- 「没有外部动作也走七阶段吗」→ 走，STG-07产生NoActionRecord
- 「阶段之间能跳吗」→ 每阶段须Acceptance Record，不静默跳过

> 溯源：`raw/n8-orchestration-playbook.md`；原文 `docs/07-orchestration/COLLABORATION-GRAPH.md`、ADR-0006/0007/0008

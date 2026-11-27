---
title: 自治运营模型（v2.3）
doc_type: knowledge
module: nativo-agent-qa
topic: operating-model
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# 自治运营模型（v2.3）

## 核心问题

这套 AI 组织怎么自主运行？Case 怎么装配、Lead/Worker 怎么协作、紧急情况怎么兜底？

## 系统解答

自治运营模型定义「50 岗位分身在无人值守下如何协同完成经营 Case」的运行机制。

**运行原则**：

- 一张 Case 只选一条主价值流+一个主场景（D-025）；跨价值流信号拆 `correlation_id`、状态独立的多 Case，只引用已验收 Stage Artifact
- 模型只产 Action Intent；资产动作由模型外 Policy Gate+Execution Broker 控制
- Emergency Guard 只在 FLOW-07 权威信号命中已发布互斥规则时启动
- 无真人 HITL 常规节点——自治异常走例外通道不是人工审批

**Case 装配契约**：Case Charter（目标/品牌市场账号商品/时间窗/唯一主价值流/主场景/去重键/完成条件）+ Context Manifest（lead_role_ref、worker_role_refs、role_release_bundle_ref 五契约版本+Hash+生命周期、Skill/产物 schema/保障规则、数据工具允许清单、运行冲突预留）。

**组队三模式**：

| 模式 | 适用 | 责任 | 交接 |
|------|------|------|------|
| `standalone_role_preset` | 单岗位诊断/分析/计划/复核/回执查询 | 该岗位对岗位产物负责 | 任务合同+ArtifactEnvelope |
| `lead_case_preset` | 需多专业角色的复杂 Case | Lead 对 Case 整体结果负责 | Case Charter+固定 Bundle |
| `bounded_role_worker` | Lead 指定的阶段增量任务 | Worker 对增量产物负责 | 已验收 Stage Artifact→ArtifactEnvelope |

Worker 不能自行增加角色/Skill/工具/范围/权限；需要新能力时返回缺口由 Case Control 重新装配。Case Control 运行前写入角色装配清单。

**FLOW-07 紧急保护双通道**：正常通道 STG-01~08 顺序运行；紧急通道嵌在 STG-02 建单事务——Guard `NO_MATCH` 记录后正常建单；`FREEZE` 写 Pre-Case/Case Exception；`PROTECT` 经 Policy Gate，`ALLOW` 才本地事务提交 Case+STG-02+Guard Decision+Action Intent+Policy Decision+Outbox，Execution Broker 幂等派发+权威回执对账。紧急 Attempt 非 STG-07 产物；恢复/扩大/对外承诺/退款/召回仍走正常 STG-07。

**八流程默认主岗位**：FLOW-01 存量GMV→AGT-021；FLOW-02 新品验证→AGT-008；FLOW-03 供需履约→AGT-016；FLOW-04 新市场渠道→AGT-024；FLOW-05 客户旅程→AGT-034；FLOW-06 数据与工具→AGT-047；FLOW-07 重大事件→AGT-018；FLOW-08 经营复盘→AGT-001（管理层）。其他岗位可独立执行或经 ArtifactEnvelope 作 Worker 贡献阶段产物——不把 50 岗塞进同一上下文。

## 关键边界

- 模型是运行机制设计，不是已部署系统；Case/Manifest/Artifact 是契约定义。
- 紧急通道只允许固定、最小、限制性且可逆的暴露控制；TTL 仅限制首次派发不自动恢复业务。
- 「自治异常」是受控例外通道，有记录有恢复路径，不是无人监管。

## 相关卡片

- [八阶段协同协议](eight-stage-protocol.md)
- [Case Lead/Worker 组队](case-lead-worker.md)
- [自治异常与模型外控制](autonomy-exceptions.md)
- [岗位资产三件套](../org-design/role-asset-triad.md)

## 高频问答索引

- 「Case 怎么组队」→ Lead/Worker 受控组队，Worker 只吃已验收 ArtifactEnvelope，禁隐式会话
- 「模型能直接执行动作吗」→ 不能，只产 Action Intent，Policy Gate+Broker 控制执行
- 「紧急情况怎么处理」→ FLOW-07 双通道：Guard 判定→Policy Gate→Outbox→Broker，恢复走正常 STG-07
- 「一个信号跨多条价值流怎么办」→ 拆 correlation_id 状态独立的多 Case
- 「八流程各是谁负责」→ AGT-021/008/016/024/034/047/018/001 分别主导 FLOW-01~08

> 溯源：`raw/n13-prd-operating-model.md`；原文 `docs/07-orchestration/AUTONOMOUS-OPERATING-MODEL.md` v2.3

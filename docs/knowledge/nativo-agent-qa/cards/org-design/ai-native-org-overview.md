---
title: AI Native 组织全景：50 岗位分身网络
doc_type: knowledge
module: nativo-agent-qa
topic: org-overview
status: stable
created: 2026-11-28
updated: 2026-11-30
owner: self
source: human+ai
---

# AI Native 组织全景：50 岗位分身网络

## 核心问题

公司 AI Native 组织变革方案的全貌是什么？50 个岗位分身怎么组织？

## 系统解答

**定位**：以经营和运营场景组织有限的 AI 数字分身，设计岗位人格与行为原则、技能和 Playbook、协同关系图谱、DeepSeek Harness 落地方式及最终 PRD。GMV 是第一优先级。

**50 岗位 = 逻辑 AI 岗位分身与责任契约**（D-020/D-053），不是 AI 运行实例数、不是并发任务数、不是传统部门复制。每个岗位有独立 **Soul Contract**（人格行为原则）、**Role Playbook**（操作手册）、**DSH Preset Blueprint**（DeepSeek Harness 预设），可独立处理边界清晰任务，也可由模型外 Case Control 以 **Lead/Worker** 受控组队。

**四平面组织视图**（D-021）：经营管理 5 + 业务运营 35 + 独立控制 5 + 数据与 Agent 平台 5 = 50。

**契约体系**（D-022/D-023）：每个岗位以 **Business / Skill / Runtime / Access / Assurance** 五份版本化契约管理，绑定为不可变 **Role Release Bundle**，七状态生命周期；不允许 AI 自发布。

**运行模型**（D-020/D-053）：每张紧耦合场景工单只运行一个 **Case Agent**、绑定一个主岗位人格、按需加载 Skills——**不采用 LLM 多 Agent 路由或岗位 Agent 互聊**。Worker 只通过已验收 **ArtifactEnvelope** 交接，Lead 持有 Case 结果责任。模型只提出 **Action Intent**，资产动作由模型外 **Policy Gate** 与 **Execution Broker** 控制。

**场景与价值流**（D-024/D-025）：20 个候选场景、9 条业务经营价值流（另含 4 条能力供应流 CVS-01~04，合计 13 条端到端流）统一使用**八阶段、产物驱动、门禁推进**的协同协议；每张 Case 只绑定一条主价值流和一个主场景，跨价值流信号拆 `correlation_id` 独立 Case。

**紧急护栏**（D-026）：FLOW-07 在已发布确定性规则命中且 Case 绑定唯一时，由模型外 **Emergency Guard** 经 Policy Gate、原子建单 Outbox、Execution Broker 执行固定最小保护动作；建单前歧义只记录 Pre-Case Exception，不得跳过八阶段。

**边界声明**：本方案是**方案设计**，不等于已批准裁员、生产动作或已验证经营承诺；框架确认与文档发布不自动批准业务系统写入。

## 高频问答索引

- 「50 个 Agent 是什么」→ 本卡 §系统解答第 2 段
- 「岗位怎么组队干活」→ Case Agent + Lead/Worker + ArtifactEnvelope
- 「AI 能自己发版/执行动作吗」→ 不行，Policy Gate + Broker 模型外控制
- 「有多少场景/价值流」→ 20 候选场景 + 9 业务经营流 + 4 能力供应流（详见 SCN/FLOW 目录卡，P1）

---
title: mas_router × Playbook 0-1 发源地自证案例
doc_type: knowledge
module: nativo-agent-qa
topic: mas-router-case
status: draft
created: 2026-11-28
updated: 2026-11-30
owner: self
source: human+ai
---

# mas_router × Playbook 0-1 发源地自证案例

> 案例版本：mas_router_method@962e064；调研 2026-11-28

## 核心问题

「mas_router 如何作为 Agent Playbook 0-1 方法论的发源地自证案例？」

## 系统解答

### 产品形态事实（版本戳 mas_router_method@962e064）

TikTok 品牌内容 Native Agent——agent 产出 Recipe（可克隆的爆款视频抽象，再皮肤化到单品牌）。双 surface：`apps/workbench`（Next.js 运营台，Feishu OAuth）与 `apps/bot-gateway`（Feishu bot 实际工作面，WebSocket 长连接/HTTP webhook 双模）。单向依赖：apps→`packages/core`→`packages/shared`；`packages/feishu`（签名验证/事件归一化）、`packages/consult`（capability-graph 20 节点/15 路由/grounded answer/BM25 检索）、`packages/evals`（150 例评测集，确定性 rubric 均分 0.99）。

### 方法论 ↔ 代码实证映射表

| 方法论坐标 | mas_router 代码实证 | 判定 |
|-----------|-------------------|------|
| F1 决策杠杆序（eval/数据契约→工具 ports→loop 预算→prompt） | `run-agent.ts` 单 loop 集中 budget enforcement/cancellation/cost accounting；tools 对 ports 不对 clients | 杠杆序在代码层成立 |
| F2 评估纪律（eval set is the spec / 两级测试 / 分层归因） | `pnpm test` 验代码（vitest，禁调模型）vs `pnpm eval` 验判断（150 例真实模型）；诊断顺序 eval→data→tool→prompt | 两级测试分工已工程化 |
| F3 failure-atlas（六事故→六类失败模式） | 真实失败记录蒸馏为方法论文档（linkdigest 全绿不可用样本、预算检查恒假死代码等） | 事故→模式转化完成 |
| F4 capability-graph（20 节点/15 路由/grounded answer） | `packages/consult`：能力图 20 节点/15 路由（文档曾写 17，实测 15）、grounded answer 契约、BM25 检索、150 例评测 rubric 0.99 | 编排实证在 consult 包落地 |
| F5 过程序（native-agent-dev 六阶段门禁） | `.claude/skills/` vendored 34 技能 + `/native-agent-dev` 路由 + `/anb` 非工程师流 | 流程以技能形式可调用 |
| F6 工程纪律（单向依赖/seed 单一/失败即值/schema 边界/SDK 三则） | `packages/shared` 唯一 schema 层；`tools/result.ts` ok/err 值契约；permissionMode dontAsk/空 settingSources/loop 内 cost check | 纪律逐条有代码锚点 |
| bot 双模交付 | `apps/bot-gateway`：WebSocket 长连接（默认无公网 URL）+ HTTP webhook `/events`；幂等、per-chat 队列、thread 会话持久化 | 交付面双模已上线 |

### 双向反向发现（观察→判定→建议）

**方法论在 mas_router 已自洽验证**：F1–F6 每条都有代码级实证锚点，eval→诊断→修复闭环跑通过真实模型评测；作为发源地，「方法论有效」这一命题的最强证据就是本仓本身。

**发源地的「缺口」主要是方法论后来才显式化的部分**：

1. **preset/Bundle 概念源仓未涉及**。判定：mas_router 的 agent 是单 runtime+工具集形态，无岗位级 preset 编译与五契约 Bundle 绑定——这部分方法论是 AI组织变革侧后补的。建议：无行动，属谱系分工而非缺陷。
2. **模型外 Policy Gate/Execution Broker 未物化**。判定：mas_router 工具执行走 SDK allow-list+dontAsk，权限模型比 Policy Gate/Broker 粗。建议：待裁决——是否将其失败模式回灌为「权限粒度不足」案例。【归属：KB 方法论】
3. **文档漂移已发生且被管理**（路由数 17→15 实测）。判定：与 KB「文档漂移是要管理的失败模式」一致。建议：案例卡与 overview 卡互引即可。

### 与 Sage 实证的谱系关系

Sage = 方法论独立验证场（同一套岗位语义的第二产品级实现，见 [Sage 对照案例](sage-agentic-os-case.md)）；mas_router = 方法论发源地自证（本库 N5/N6 蒸馏源仓）。两案例卡互参：方法论从 mas_router 蒸馏出，Sage 反向验证其岗位契约语义在异构产品中可映射。

## 关键边界

- mas_router 已上线 Feishu bot，为生产级证据；但本卡只覆盖方法论蒸馏面，不替代仓内 ADR/评测原文。
- 源仓位于 `/tmp/mas_router_method@962e064`（临时路径，可能被清理）；权威结论以公开站 agent-field/agent-playbook 蒸馏（N5/N6）为准。
- eval 实证依赖真实模型调用（`pnpm eval` 计费），不属 `pnpm test` 范围；150 例/rubric 0.99 为既有评测记录非本轮复跑。
- 「已上线」指 bot 功能可用，不等于方法论在所有 Agent 产品普适——Sage 案例显示同一语义在不同产品形态下映射深度不同。

## 相关卡片

- [Native Agent 0→1 方法论全景](native-agent-0to1-overview.md)
- [Sage × Playbook 0-1 标准对照案例](sage-agentic-os-case.md)
- [Preset 注入流水线](preset-pipeline.md)

## 高频问答索引（每条自包含，含版本标注「@962e064」）

- 「这套方法论哪来的」→ 蒸馏自 mas_router_method 生产仓（TikTok 品牌内容 Native Agent，已上线 Feishu bot），公开站 agent-field F1-F6 + agent-playbook P0-P8 整理；@962e064
- 「方法论在 mas_router 里验证过吗」→ 验证过：F1-F6 每条有代码锚点（单 loop/ports/schema 边界/SDK 三则），150 例 eval rubric 均分 0.99；@962e064
- 「mas_router 有岗位 preset 吗」→ 没有——单 runtime+工具集形态，preset/Bundle 概念是 AI组织变革侧后补的方法论；@962e064
- 「mas_router 怎么测 Agent 好不好」→ 两级测试：pnpm test 验代码（禁调模型）、pnpm eval 验判断（150 例真实模型）；诊断顺序 eval→data→tool→prompt；@962e064
- 「capability-graph 实际多少路由」→ 实测 15 路由（文档曾写 17，属已管理的文档漂移）；20 节点/grounded answer/BM25 检索；@962e064

> 溯源：`raw/n15-mas-router-product.md`；源仓 `mas_router_method@962e064`（`/tmp/mas_router_method`），公开站 N5/N6

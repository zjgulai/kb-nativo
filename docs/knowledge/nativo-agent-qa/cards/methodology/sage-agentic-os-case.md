---
title: Sage × Playbook 0-1 标准对照案例
doc_type: knowledge
module: nativo-agent-qa
topic: sage-agentic-os-case
status: draft
created: 2026-11-28
updated: 2026-11-30
owner: self
source: human+ai
---

# Sage × Playbook 0-1 标准对照案例

> 案例版本：Sage 0.2.2-rc.5(seed)/0.2.2 build 1（已装内测）；调研 2026-11-28

## 核心问题

「Sage 产品形态如何作为 Agent Playbook 0-1 的标准对照案例？」

## 系统解答

### 产品形态事实

**已实现（截至 0.2.2 可核实）**：Electron 三层桌面架构；Cordis Host（DSH 0.2.2-rc.5 运行时宿主进程）；53 个专家 preset（3MGT+50AGT）；Playbook 编排剧本（步骤+expertRef+DAG）；MCP 连接器；审批瀑布（approval waterfall）；Matter 状态机；收件分诊；记忆+进化提案；OIDC；状态矩阵回归（README 口径 206，tracked 实测 237 行）。

**文档声明/未实施（截至 0.2.2）**：billing-accounts（ADR-0542）；seat-runtime-registry（T0–T4，状态 draft_pending_owner_signoff）；settings 7 项 provider-not-wired。

### 术语消歧

- **Sage Playbook ≠ Role Playbook**：Sage Playbook 是用户编排的自动化剧本（步骤+expertRef+DAG 依赖调度）；Role Playbook 是本库岗位十节契约（使命/人格/触发/执行/产物/协同/Skills/评估/DSH 映射/验收）。同名不同物，映射时按「运行时编排」对「岗位契约」处理。
- **Sage preset 物化深度**：53 个 preset 目前只物化 `dsh-persona` 前缀；十节契约内容未编译进行——恰是 preset-pipeline 卡 RP-M3/M4 空白的镜像：schema 层已实证，契约注入层仍空白。

### 逐节映射表（十节契约 ↔ Sage 运行时）

| 契约节 | Sage 运行时对应物 | 等价性判定 |
|--------|------------------|-----------|
| §1 完成定义 | Matter 状态机 + turn/end 非空回复判定（ADR-0493 D12） | 运行时完成判定已实证；契约侧「完成定义含 HOLD/冻结」语义未见对应 |
| §2 人格 | `dsh-persona` prefix | 人格以 prompt 前缀物化，等价于 Soul/Playbook §2 的运行时落点 |
| §3 触发边界 | `[@preset:]` 推断 + live roster 校验（unknown 按名拒绝） | 触发推断+边界拒绝的运行时实现已实证 |
| §4-5 执行产物 | Playbook 步骤机 + artifact receipt | 注意：Sage Playbook 是编排剧本非岗位契约，产物语义不同构 |
| §6 协同 | DAG `dependsOn` 并行调度；无 LLM agent 互聊 | 印证 D-020：编排在模型外，Worker 不自由互聊 |
| §7 工具记忆 | MCP patch 行 + Seatbelt stdio + 本地记忆/进化提案 | 工具面经 patch 层声明+沙箱执行；记忆有本地层与进化提案机制 |
| §8 评估晋级 | `expert-runtime-state` 四态（runnable/catalog-only/preset-unavailable/unverified） | 与 KB 七状态生命周期粒度不同：运行健康投影≠生命周期管理 |
| §9 DSH 映射 | 整套已物化机制：`sage-expert-presets.patch.yml`（53 行 dsh-agent-preset 实例）/ `runtime-authorization.json`（owner 签认授权层）/ `cordis.local.patch.yml`（挂载+remint 代际）/ session-channel preset 推断 | KB 原标「蓝图级 unknown」的最大反差——DSH preset 真实形态已可考 |
| §10 验收 | route-authority-matrix 94 路径 + 状态矩阵回归（206→237 行） | 路由权威+状态矩阵级验收机制已实证 |

### 双向反向发现（观察→判定→建议）

**KB 缺口方向（Sage 给了契约没写的运行时机制）**：

1. **persona 组合机制 = `dsh-persona` prefix**。判定：§9 可补运行时参照。建议：playbook-anatomy §9 已回填指针，契约文本本身不改。
2. **Action Intent 执法 = approval waterfall + grant 账本 + lapsed 不转授权 fail-closed**。判定：Policy Gate+Broker 的 DSH 原生对应物已实证。建议：org-design 侧契约卡可引用此实证。
3. **Bundle 版本绑定 ↔ `cordis.local.patch.yml` remint 代际**。判定：版本/回滚工程机制存在但语义未必等价 Bundle 不可变绑定。建议：待裁决——需核 remint 是否带版本固定语义。【归属：双方（等价性判定）；remint 显式代际戳归 Sage owner】
4. **roster 校验 = §3 触发边界的运行时实现**。判定：等价物已实证。
5. **四态徽标 vs 七状态生命周期**。判定：粒度不同非等价。建议：待裁决——Sage 四态是运行健康投影，非生命周期管理。【归属：KB 方法论】

**Sage 缺口方向（方法论要求但 Sage 未物化）**：

1. **十节契约未编译进行**。判定：真缺口 = RP-M3/M4 镜像。建议：待裁决——Sage preset 扩展机制已支持，缺的是契约→preset 编译内容。【归属：Sage owner】
2. **ArtifactEnvelope 交接 ↔ artifact receipt 形态等价性**。判定：待核。建议：待裁决。【归属：双方】
3. **Policy Gate ↔ approval waterfall 等价但 grant 账本粒度 vs Access 契约五域**。判定：部分等价。建议：待裁决。【归属：双方（Policy Gate 等价性）；grant 账本粒度归 Sage owner】
4. **Bundle 不可变版本绑定 ↔ patch 层 remint 版本语义**。判定：待核。建议：待裁决。【归属：双方】

> 待裁决项归属经产品负责人确认（2026-11-30）；归属确认 ≠ 裁决完成，实质判定仍待各责任方执行。

### 与 mas_router 实证的谱系关系

mas_router = 方法论发源地自证（n5/n6 蒸馏源仓）；Sage = 方法论独立验证场（同一套岗位语义的第二产品级实现）。两案例卡互参，共同构成「方法论 × 产品实证」对照轴。

## 关键边界

- Sage 为活跃开发 internal 产品（0.2.2 未公开发布）；本案例不构成 Sage roadmap。
- seat-runtime-registry 仍 draft（draft_pending_owner_signoff），billing-accounts 等文档声明项不等于已上线；签认后是否补建 50 岗↔53 preset 映射边为待裁决项【归属：双方】。
- Sage preset 仅物化 `dsh-persona` 前缀 ≠ 十节契约已编译；schema 已核实不等于契约已注入。
- 「已实现/文档声明」分层以 0.2.2-rc.5(seed)/0.2.2 build 1 为准，版本升级后需复核。

## 相关卡片

- [Role Playbook 十节契约解剖](role-playbook-anatomy.md)
- [Preset 注入流水线](preset-pipeline.md)
- [Native Agent 0→1 方法论全景](native-agent-0to1-overview.md)
- [mas_router 发源地自证案例](mas-router-case.md)

## 高频问答索引（每条自包含，含版本标注「截至 0.2.2」）

- 「Sage 和 Role Playbook 什么关系」→ 同名不同物：Sage Playbook 是用户编排剧本（步骤+expertRef+DAG），Role Playbook 是岗位十节契约；Sage preset 只物化 dsh-persona 前缀（截至 0.2.2）
- 「DSH preset 真实形态什么样」→ sage-expert-presets.patch.yml 53 行 dsh-agent-preset 实例 + runtime-authorization.json owner 签认 + cordis.local.patch.yml remint 代际 + session-channel preset 推断；截至 0.2.2
- 「Sage 的动作审批怎么做」→ approval waterfall 逐次审批 + grant 账本 + lapsed 不转授权 fail-closed；截至 0.2.2
- 「Sage 有 50 个岗位分身吗」→ 53 个专家 preset（3MGT+50AGT）已物化，但只含 persona 前缀、十节契约未编译；截至 0.2.2
- 「Sage 哪些是已实现、哪些只是文档声明」→ 已实现含 Electron 三层/Cordis Host/Playbook 剧本/MCP/审批瀑布/Matter 状态机/状态矩阵回归（206→237 行）；声明未实施含 billing-accounts/seat-runtime-registry/settings 7 项 provider-not-wired；截至 0.2.2

> 溯源：`raw/n14-sage-product.md`；Sage 仓 `/Users/pray/project/Sage_hub/Sage`

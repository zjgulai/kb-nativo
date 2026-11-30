---
title: Preset 注入流水线（Magpie-Horch RP-M0~M7）
doc_type: knowledge
module: nativo-agent-qa
topic: preset-pipeline
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# Preset 注入流水线（Magpie-Horch RP-M0~M7）

## 核心问题

50 个岗位资产怎么变成可运行的 Agent preset？走哪条流水线？现在到哪一步？

## 系统解答

Preset 注入是把设计资产（Soul/Playbook/Blueprint/Bundle）编译为**目标运行时可审计、可重建、可挂载**的 preset 的流水线，分 RP-M0~M7 阶段：

**目标**：50 岗位编译为 50 个独立 preset（AGT-NNN 身份 + `agt-nnn` preset 身份），每个 preset 必须具备：

- 唯一角色+preset 身份绑定
- Soul 原则/停止信号/不可越权边界
- Playbook 步骤/产物/协同/验收清单
- BP 的运行模式/Prompt 层/Skills/工具/Access/Assurance 映射
- 可独立寻址、评估、回放、回滚的 Bundle 引用
- 只提 Action Intent，不执行资产动作

**RP-M0~M7 阶段**（注入计划）：M0 源材料冻结→M1 资产完整性核对→M2 preset compiler 注入规格+静态门禁→M3 目标 DSH loader/schema 核实→M4 投影生成→M5 隔离环境装配→M6 回放验证→M7 影子运行。**RP-M2 已完成**（compiler+validator 落地、50 个派生 preset 重生成、L1–L12 共 5106 条断言通过）；**M3/M4 未开始**（目标 DSH 版本/schema 未核实）。

**Magpie-Horch 边界**：只做研究/设计/TODO，不改 Magpie-Horch 工作树；不创建 Shopify App 不连企业系统；本地 `~/.dsh/.agent-presets/` 输出不算生产证据；50 岗仍是设计资产非部署状态。

**完成定义证据链**：源材料快照（版本+SHA-256）→ Preset 完整性（preset.yml+manifest.json+agent.cordis.yml 唯一绑定）→ 能力一致性（persona+Skills+工具面+Intent 边界+Assurance 与五契约一致）→ 连接一致性（单 Lead、Worker 只吃已验收 Artifact、无 LLM 路由无隐式 chat 无递归转授权）→ 运行证据（隔离环境静态→回放→影子→有限实操逐层记录）。

### Sage 实证参照（2026-11-28 案例）

M3 卡点「目标 DSH schema 未核实」已有产品级实证参照——Sage 仓（0.2.2-rc.5(seed)/0.2.2 build 1）落地了整套 preset 物化机制：`sage-expert-presets.patch.yml`（53 行 dsh-agent-preset 实例，3MGT+50AGT）/ `runtime-authorization.json`（owner 签认授权层）/ `cordis.local.patch.yml`（挂载+remint 代际）/ session-channel preset 推断 + live roster 校验（unknown 按名拒绝）。证据见 `raw/n14-sage-product.md` 与 [Sage 对照案例卡](sage-agentic-os-case.md)。

**注意**：Sage 侧 preset 仅物化 `dsh-persona` 前缀，十节契约内容未编译——**schema 已核实 ≠ 契约已注入**。M3 语义需细化为「schema 参照已获，契约编译内容待 RP-M4 投影」。

## 关键边界

- Blueprint 是 `blueprint_only_not_importable`——M3 核实目标 DSH schema 前不生成可导入 JSON。
- preset 编译成功 ≠ 岗位已运行；运行证据要等 M5/M6 隔离环境实测。
- 本地 `.agent-presets/` 输出是中间产物，不构成生产证据；生产证据需企业系统连接+Scope 确认。

## 相关卡片

- [岗位资产三件套](../org-design/role-asset-triad.md)
- [Role Playbook 解剖](role-playbook-anatomy.md)
- [实施门禁体系](implementation-gates.md)

## 高频问答索引

- 「preset 是怎么生成的」→ 设计资产经 RP-M0~M7 流水线编译，M2 compiler 已落地
- 「RP-M2 做了什么」→ preset compiler 注入规格+静态门禁，50 preset 重生成 5106 断言通过
- 「现在卡在哪」→ M3：目标 DSH 版本/schema 未核实，不能生成可导入投影
- 「本地 preset 文件算数吗」→ 不算，`~/.dsh/.agent-presets/` 只是中间产物非生产证据
- 「50 岗 preset 能直接用吗」→ 不能，设计资产≠部署状态，要等 M5/M6 运行证据
- 「DSH preset 真实形态有实证吗」→ 有，Sage 案例（0.2.2）：patch.yml 53 行 preset 实例+owner 签认授权+remint 代际+roster 校验；但仅物化 persona 前缀，十节契约未编译（见 Sage 对照案例卡）

> 溯源：`raw/n11-contract-assets.md`、`raw/n12-rollout-implementation.md`、`raw/n14-sage-product.md`；原文 `docs/12-rollout/MAGPIE-HORCH-ROLE-PRESET-INJECTION-PLAN.md`、`MAGPIE-RP-M2-COMPILER-INJECTION-SPEC.md`、`ROLE-PRESET-IMPLEMENTATION-TODO.md`

---
title: 术语表
doc_type: knowledge
module: nativo-agent-qa
topic: glossary
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# 术语表（glossary）

SKOS-lite 结构化版本见 `graph/schema/terms.json`（v0.1 种子 16 条）。本表为人读版，P1 随卡片扩充。

| 术语 | 英文 | 一句话定义 | 消歧 |
|------|------|-----------|------|
| 数字分身 | Digital Clone | 可独立寻址的 AI 岗位人格实例，绑定 Soul Contract/Role Playbook/Preset Blueprint | 50 个是逻辑岗位数，≠运行实例数 |
| Case Agent | Case Agent | 每张工单只运行一个 Case Agent，绑一个主岗位人格 | ≠ 多 Agent 路由互聊（D-020/D-053 禁） |
| Lead/Worker | Lead/Worker Teaming | 模型外 Case Control 编排的受控组队 | Worker 只经已验收 ArtifactEnvelope 交接 |
| ArtifactEnvelope | Artifact Envelope | Worker→Lead 的已验收阶段产物交接单元 | 八阶段协议核心数据结构 |
| Policy Gate | Policy Gate | 模型外控制：模型只提 Action Intent，资产动作由 Gate+Broker 执行 | ≠ 提示词约束 |
| Execution Broker | Execution Broker | Gate 批准后的原子执行代理 | — |
| Emergency Guard | Emergency Guard | FLOW-07 专用最小保护动作执行器 | 不得跳过八阶段（D-026） |
| Role Release Bundle | Release Bundle | 五份版本化契约绑定的不可变发布单元，七状态生命周期 | — |
| 八阶段协议 | Eight-Stage Protocol | 8 价值流+场景统一的产物驱动、门禁推进协议 | — |
| 价值流 | Value Stream | 8 条经营价值流；Case 只绑一条主流 | 跨流信号拆 correlation_id |
| Soul Contract | Soul Contract | 岗位人格行为原则契约，可检验化 | 人格≠权限，三分离定义 |
| P0–P8 | Playbook Nodes | agent-playbook 八节点过程序列 | ≠ 内部仓阶段编号 |
| eval set is the spec | — | 无 eval case 的 spec 是愿望 | 两级测试：test 验代码/eval 验判断 |
| ANB | Agent Native Builder | 非工程师构建者六阶段流程+五检查 | 与 native-agent-dev 并行的另一流程 |
| capability-graph | Capability Graph | mas_router 编排实证：20 节点/15 路由/150 例评测 | 路由数 17→15 有文档漂移 |
| failure-atlas | Failure Atlas | 六事故→六类失败模式图鉴 | 机制可信≠产出可用 |
| Role Playbook | Role Playbook | 每岗十节执行契约：使命/人格/触发/六步/产物/协同/Skills/评估/DSH映射/验收 | ≠共享 PB-001~009 手册 |
| Preset Blueprint | Preset Blueprint | DSH 装配蓝图：preset_id/modes/prompt_layers/skills/tools/access/assurance | status=blueprint_only_not_importable |
| Action Intent | Action Intent | 模型唯一可产出的动作声明；执行走 Policy Gate+Broker | 模型不直接执行资产动作 |
| Case Charter | Case Charter | Case 范围合同：目标/对象/时间窗/唯一主价值流/主场景/去重键/完成条件 | 一Case一主流一主场景（D-025） |
| Context Manifest | Context Manifest | Case 装配清单：lead/worker refs+Bundle固定+Skill/产物schema+数据工具允许清单 | Worker 不能自行扩权 |
| Service Identity | Service Identity | 试点专用连接身份（Dev Dashboard App+client_credentials） | ≠人账号 |
| Data Contract | Data Contract | 数据源字段/口径/质量/权限契约，逐源 Scope 确认 | 未确认按降级路径处理 |
| Evidence Pack | Evidence Pack | Case 证据包：来源/时间/去重键/验收记录 | 成功证据链核心 |
| NoActionRecord | NoActionRecord | 诊断型 Case 预期产出：只诊断不动手 | ≠失败，是设计形态 |
| proxy_only | proxy_only | 无一手数据时用代理指标并显式标注置信度 | L2 品牌指标常态 |
| correlation_id | correlation_id | 跨价值流信号拆分的关联键；各 Case 状态独立 | 不合并为一个 Case |
| HOLD | HOLD_* | 治理域保护性暂停码（如 HOLD_STORE_IDENTITY_AMBIGUOUS） | HOLD≠失败，是保护 |
| 双层 KPI | Dual-layer KPI | L1 当期 GMV 实测 + L2 品牌资产 proxy_only | 冲突时 AGT-005 复核不取平均 |

| 四平面 | Four-Plane Org | 经营管理5/业务运营35/独立控制5/平台5 的责任性质分法（D-021） | ≠行政层级、≠8责任域第二视角 |
| 管理层 v2 | Management Layer v2 | 1CEO(MGT-001)+2二级负责人(MGT-002增长官/MGT-003治理官) 的决策权平面 | 与四平面正交；不进Case执行链 |
| MDC/GOC | Management Contracts | 管理域合同/全局约束合同，第六类契约 | 治理官指标口径只有提案权 |
| Role Release Bundle | Release Bundle | 五契约绑定的不可变发布单元，七状态生命周期 | Case 固定启动时版本 |
| ArtifactEnvelope | Artifact Envelope | Worker→Lead 已验收阶段产物交接单元 | 禁隐式会话/权限转授 |
| Case Control | Case Control | 模型外建单/装配/推进/异常账主体 | AGT-002 只提供制度能力不做路由 |
| Assurance Gate | Assurance Gate | STG-06 确定性门禁+只读 Evaluator | Evaluator 不能批准资产动作 |
| BVS/CVS | Business/Capability Value Stream | 9条业务经营流+4条能力供应流（D-031/D-078） | BVS 岗位并集覆盖 50 岗 |
| 自治异常基线 | Autonomy Exception Baseline | 六类异常处置候选规则（待 R04-Q3） | 冻结限对象，禁整单重跑/换身份绕过 |
| Emergency Guard | Emergency Guard | FLOW-07 模型外确定性保护通道（D-026） | 只许最小可逆暴露控制，禁恢复/扩围 |
| 后置 HITL | Deferred HITL | 初始运行无人值守；真人介入后置设计 | 实物/资质经受控外部主体 |
| Cordis Host | Cordis Host | DSH 运行时宿主进程，Sage 桌面端承载 preset/patch/session 的运行时层 | ≠模型本身；Sage 0.2.2 内置 DSH 0.2.2-rc.5 |
| preset patch | preset patch | cordis `patch.yml` 插件配置行，声明式挂载 preset/工具/授权的运行时注入单元 | ≠Preset Blueprint 蓝图；Sage 实证 53 行实例 |
| approval waterfall | approval waterfall | tools/execute 逐次审批瀑布：每个动作意图逐级过审，lapsed 不转授权 fail-closed | Policy Gate+Broker 的 DSH 原生对应物（Sage 实证） |
| AgenticOS | AgenticOS | 桌面 Agent 操作系统形态：Electron 三层+Cordis Host+专家 preset 网络+Playbook 编排 | Sage 产品形态定位；internal 产品非公开发布 |

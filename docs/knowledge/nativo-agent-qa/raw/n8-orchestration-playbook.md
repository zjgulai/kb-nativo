---
title: AI组织变革 · 场景/协同/自治/Playbook/实施门层蒸馏快照
doc_type: knowledge
module: nativo-agent-qa
topic: raw-n8
status: stable
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# raw/n8-orchestration-playbook.md — 协同与方法层蒸馏快照（P1）

> 来源：`AI组织变革` 内部仓 docs/02-strategy、docs/03-scenarios、docs/06-playbooks、docs/07-orchestration、docs/12-rollout、docs/13-prd。蒸馏摘要，非全文。

## 八阶段协同协议（D-024，ADR-0006）

STG-01 信号接收（Signal Envelope）→ STG-02 范围确定与建单（Case Charter）→ STG-03 上下文装配（Context Manifest）→ STG-04 证据与诊断（Evidence Pack+Diagnosis）→ STG-05 方案产物（Decision Package）→ STG-06 Assurance 门禁（Assurance Decision）→ STG-07 受控动作（Action Intent→Policy Gate→Execution Broker）→ STG-08 回执核验与关闭（Verified Receipt+Case Closure）。相邻阶段可共用一次模型回合，但每阶段须有 Stage Acceptance Record 落 Case/Event Ledger；无外部动作的 Case 也走 STG-07 产生 NoActionRecord。图谱中不存在岗位间隐式通信边，交接只走已验收 ArtifactEnvelope。

## Case 绑定规则（D-025，ADR-0007）

一张 Case 只选一条主价值流+一个主场景+一个主岗位；case_dedupe_key+规则版本防重；跨流信号拆 correlation_id 共享但状态独立的关联 Case，只能只读引用已验收 Stage Artifact。FLOW-01/05/07 的自然语言分类条件尚未形成可执行互斥 selector，零/多匹配进 Waiting。

## Emergency Guard（D-026，ADR-0008，FLOW-07 专用）

双通道：正常八阶段 + 模型外确定性保护。权威信号唯一命中已发布互斥规则且 Case 绑定成立时，Guard 在 STG-02 本地事务原子提交 Case/Charter/Guard Decision/固定 Action Intent/Policy/Outbox；模型不选参不扩围。NO_MATCH 只记结论续正常流程；绑定前歧义只写 Pre-Case Exception 冻结信号范围，不建残缺 Case；事务结果不明先查账本。紧急动作只许固定最小可逆的暴露控制，TTL 只限首次派发不自动恢复；恢复/扩围/退款/召回/永久变更只走正常 STG-07。

## 自治异常基线（待 R04-Q3 确认的候选）

无适用策略→冻结受影响对象记缺口；工具拒绝/跨范围→留证据重匹配不换身份绕过；回执不明→先查外部状态按幂等键定重试/补偿/冻结，绝不整单重跑；数据过期冲突→标质量状态不用缺失值当零；独立复核否决→返工/缩范围/冻结，发起者不能换会话绕过；外部主体未响应→记等待与时效隔离依赖范围。Waiting/Rework/Frozen 是 Case 状态，Quarantined 是 Bundle 状态；冻结尽量限到受影响对象。

## 价值流 9+4（D-031/D-078，ADR-0011）

9 条业务经营流 BVS-01~09（FLOW-01~09 对应）：存量 GMV（AGT-023 Shopify 实例/AGT-021 Amazon）、新品证据工厂（AGT-008）、供需履约控制塔（AGT-016）、市场准入发布器（AGT-024）、客户旅程修复台（AGT-034）、数据产品工作台（AGT-047）、重大事件控制室（AGT-018）、经营复盘与能力组合台（AGT-001）、品牌资产经营舱（AGT-029，D-078 新增，品牌资产+GMV 双层 KPI）。4 条能力供应流 CVS-01~04：岗位产品编译器（AGT-004）、Skill 供应链（AGT-048）、企业连接器工厂（AGT-047）、Release 与可靠性控制塔（AGT-049）。BVS 岗位范围并集覆盖全部 50 岗；CVS 交付后新 Case 显式固定新 Bundle，旧 Case 不静默升级。

## 场景目录（CATALOG，20 候选待访谈验证）

SCN-001 经营目标预算资源、002 市场竞品需求、003 产品机会评估立项、004 产品定义开发质量、005 市场准入知识产权、006 供应商采购生产、007 需求预测补货库存、008 跨境运输仓储履约、009 商品内容本地化上架、010 定价促销利润、011 广告投放预算、012 品牌内容站外营销、013 独立站体验转化复购、014 订单交付渠道异常、015 客服退换货评价客诉、016 渠道结算对账财务、017 现金汇率资金、018 店铺账号健康规则、019 组织人员绩效、020 数据质量知识系统 AI 运行。候选兼容关系见协同图谱 56 项，19 场景多流待 selector。

## 九份 Playbook（PB-001~009）

每流一份业务 Playbook：触发/责任、输入、步骤、产物与验收、异常与恢复、必须回放清单。通用工单规则：工单含目标/范围/唯一 Lead/固定 Bundle/装配记录/输入版本/阶段产物/策略/Action Intent/验收；分析产物、策略允许动作、实际执行结果分别保存；每外部动作有幂等键与回执，回执不明先查实际效果。PB-007 含 Emergency Guard 全量回放清单（误报/零匹配/多匹配/改参/TTL 过期等）。

## 品牌增长方法论（BRAND-GROWTH-METHODOLOGY，FLOW-09 领域内核）

蒸馏自《弱品牌，强品牌》。要点：强品牌两大核心=以人为本+技术赋能；三赛场（共同意识/瞬间体验/整体生态）；赢法五认知（有意义差异化、价值感>价格、情感+行为忠诚、三位一体高覆盖、弱品牌细分突破）；品牌资产度量（渗透率=品类×品牌、品牌理想、双层 KPI：品牌资产长周期+GMV 护栏）。书中量化倍数仅方向判断不作考核承诺。

## 实施门与试点状态

三套门不冲突：SHOP-G0~G7（Shopify 绿地）、ORG-G0~G5（组织变革）、PILOT-G0~G4（经营试点）、RP-G0~G8（50 岗位预设投影）。当前状态：方案设计完成、D-052 已公开发布、50 岗资产设计完成但 Bundle 未实例化、DSH 目标 schema 未核实（blueprint_only_not_importable）、无任何生产授权。Shopify：F-039 空白新店→D-051 只做治理底座方案→未来授权后 SHOP-G2~G5→产品上线满 30 完整销售日→FLOW-01 Shadow（AGT-023，gross_sales 口径）。

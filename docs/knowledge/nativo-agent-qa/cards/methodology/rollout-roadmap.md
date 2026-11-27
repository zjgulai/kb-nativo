---
title: FLOW-09 品牌资产经营路线图（P0-P4）
doc_type: knowledge
module: nativo-agent-qa
topic: rollout-roadmap
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# FLOW-09 品牌资产经营路线图（P0-P4）

## 核心问题

品牌域（FLOW-09）从设计到生产的实施路线是什么？每阶段做什么、现在卡在哪？

## 系统解答

FLOW-09 是「品牌资产经营」价值流——把品牌认知、内容资产、用户数据沉淀为可复利的经营资产。路线图分**五层结构 + 五阶段推进**：

**五层结构**：语义底座层（本体/术语表/事理规则/权限语义）→ 治理层（八阶段+PILOT-G0~G4+授权位全 false）→ 度量层（双层 KPI）→ 能力层（4 份 SKL-BRAND 契约）→ 场景层（20 场景规格）→ 价值流层（FLOW-09 主岗位 AGT-029 立言）。

**五阶段**：

| 阶段 | 内容 | 状态 |
|------|------|------|
| **P0 设计基线** | FLOW-09 定义、20 场景 v1、4 Skill 契约、双层 KPI 字典、试点章程、核实清单 F-041~049、Manifest、门评审、数据契约、Service Identity；296md/95JSON 链接全过 | ✅ 已完成 |
| **P1 诊断试点** | 首个 Case「Momcozy 美国站可穿戴吸奶品类 · Amazon vs DTC 覆盖缺口诊断」；主场景 SCN-002，主岗位 AGT-029，预期产出 `coverage_audit_report` → `NoActionRecord`（只诊断不动手） | 🔄 当前，G0 PARTIAL / G1 NOT READY |
| **P2 影子运行** | 四场景 SCN-013/011/012/009 产出方案不执行；门禁=P1 G2 通过+各场景数据契约+Skill 契约实调验证 | ⏸ 等 P1 |
| **P3 受控动作** | Action Intent 通道开放（提议→Policy 判定→Broker 执行→回执）；首批 SCN-011 预算/SCN-013 实验/SCN-009 listing；门禁=P2 证据+G3 评审+授权位翻转 | ⏸ |
| **P4 扩展** | 诊断型→建议型→受控动作型三波次铺开剩余品牌域场景；门禁=G4 需 P3 真实经营证据 | ⏸ |

**场景波次总表**：诊断型第一波 SCN-002/003/005/013/016；建议型第二波 SCN-009/010/011/012/014/015/018；受控动作第三波 SCN-004/006/007/008；支撑层贯穿 SCN-001/017/019/020。

**双层 KPI 口径**：L1=GMV/订单/ROAS/退款率（实测周/月）；L2=认知/考虑度/SOV/渗透/复购/价格感知（全 `proxy_only`+`low confidence`，书中基准不得作考核）；护栏=L1 升 L2 恶化触发 AGT-005 复核不取平均；归因=SKL-BRAND-02 强制局限声明。

**试点锚点**：Case=美国站可穿戴吸奶品类 Amazon vs DTC 覆盖缺口诊断；AGT-029 立言 1 运行人格+12 Skill 贡献+7 独立保障=50 岗 MECE 装配；数据矩阵=Shopify DTC（CONFIRMED 可分析+可触达）/Amazon US（可分析强不可触达）/社媒（可触达 F-048）/DME 保险（可触达 F-049）/竞品工具 7 类+4 订阅；品类边界=吸奶器主品类，配件/内衣单独标注。

## 关键边界

- 路线图是设计基线，不是进度承诺；P1 卡在数据契约与 Bundle 固定，不是卡在模型能力。
- L2 品牌指标全部 proxy_only+low confidence——没有品牌调研预算时用代理指标替代并显式降级，不得把书中基准当 Momcozy 实测。
- 一张 Case 只绑一条主价值流一个主场景（D-025）；跨价值流信号拆 correlation_id 状态独立。

## 相关卡片

- [试点门禁现状](pilot-gates.md)
- [Shopify 治理底座](shopify-governance.md)
- [实施门禁体系总览](implementation-gates.md)
- [SCN-002 场景卡](../org-design/scenarios/scn-002.md)

## 高频问答索引

- 「FLOW-09 路线图有几步」→ P0 设计基线→P1 诊断试点→P2 影子运行→P3 受控动作→P4 扩展
- 「现在推进到哪」→ P0 完成，P1 进行中但 G1 数据门 NOT READY
- 「P1 试点做什么」→ Amazon vs DTC 覆盖缺口诊断，只产报告不动手（NoActionRecord）
- 「P2/P3 区别」→ P2 影子产方案不执行；P3 开 Action Intent 通道做受控动作
- 「双层 KPI 是什么」→ L1 当期 GMV 实测 + L2 品牌资产 proxy_only，冲突时 AGT-005 复核不取平均

> 溯源：`raw/n12-rollout-implementation.md`；原文 `docs/12-rollout/FLOW-09-ROLLOUT-ROADMAP.md`、`FLOW-09-BRAND-PILOT-CHARTER.md`、`IMPLEMENTATION-CHARTER.md`

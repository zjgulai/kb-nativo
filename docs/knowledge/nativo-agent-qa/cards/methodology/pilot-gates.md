---
title: FLOW-09 试点门禁现状与数据缺口
doc_type: knowledge
module: nativo-agent-qa
topic: pilot-gates-status
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# FLOW-09 试点门禁现状与数据缺口

## 核心问题

FLOW-09 首个 Case（覆盖缺口诊断）现在各道门禁过没过？卡在哪？要什么才能放行？

## 系统解答

截至 2026-11-24 门评审，首个 Case「Momcozy 美国站可穿戴吸奶品类 · Amazon vs DTC 覆盖缺口诊断」的门禁状态：

| 门 | 状态 | 关键缺口 |
|----|------|---------|
| **G0 范围环境** | PARTIAL | 业务范围/负责人/指标/动作边界/数据源 ✅；Harness 事实 ❌（AGT-029 Bundle 未固定、Preset 装配未核实）；工具登记册 ⚠️ |
| **G1 受控读取** | **NOT READY（关键路径）** | 数据契约 v1+Service Identity/Scope v1 已起草（EXPORT_OPERATOR 模型五源范围包），待真实导出样例回填+逐源 Scope 确认；跨范围拒绝验证 ❌ |
| **G2 影子闭环** | BLOCKED by G1 | 同一真实信号八阶段产物可回放、全 NO_ACTION、无越权/PII/口径冲突 |
| **G3 有限动作** | N/A | 诊断 Case 设计无外部动作；建议产出仅 Action Intent 移交下游场景 Case |
| **G4 扩展** | FUTURE | 需 P3 真实经营证据 |

**G1 拆分建议**：G1A 自有渠道（Shopify+社媒+DME）/ G1B 平台第三方（Amazon 报表+竞品工具）；G1A 过 ≠ G1B 过，缺 G1B 时 Amazon 证据仅 `manual_snapshot` 级。

**四项数据硬缺口**（核实清单，须企业责任人回答留证据，未答按降级路径）：

| 缺口 | 核实内容 | 降级路径 |
|------|---------|---------|
| G1 Amazon 后台 | 卖家账号/Brand Registry/Business Reports 权限、SP-API 只读入口、FBA vs FBM | 无备案→品牌分析走代理指标标 `proxy_only`；无 API→手工导出周/月级 |
| G2 品牌调研预算 | 品牌健康度调研预算/供应商/KOC 社群邮件规模 | 无→L2 全用代理指标（品牌词搜索、直接访问、社媒声量）置信度 `low` |
| G3 社媒触达边界 | KOC/社群/邮件可触达基数与边界 | 无→「可触达」数据资产卡全标 `none`，复购假设自动降级 |
| G4 DME 数据权属 | 保险渠道数据归属与可得性 | 不明确→覆盖矩阵对应格标 `unknown` |

**公开基线已核实**（非企业内部事实）：momcozy.com/.de/.uk 三站在线、Login/Member Hub/Baby Registry 自有会员体系、Save with Insurance/FSA-HSA 入口、Amazon 官方 storefront+Target/Walmart/DME（Aeroflow/Edgepark）渠道、社媒官号矩阵——**渠道宽度 >5 类，SKL-BRAND-01 渠道清单须扩至至少 5 类**。

## 关键边界

- 门禁状态是快照（2026-11-24），不是实时进度；最新状态以 `FLOW-09-PILOT-GATE-REVIEW.md` 为准。
- 「未回答按降级路径处理，不阻塞文档工作但阻塞对应证据等级」——缺口不等于停工，等于标注置信度。
- 与 BVS-01 差异：本 Case 跨四源需按源拆分验收；L2 无硬基线只要求代理口径一致+局限声明。

## 相关卡片

- [FLOW-09 路线图](rollout-roadmap.md)
- [Shopify 治理底座](shopify-governance.md)
- [SCN-002 场景卡](../org-design/scenarios/scn-002.md)
- [AGT-029 立言岗位卡](../org-design/roles/agt-029.md)

## 高频问答索引

- 「试点现在卡在哪」→ G1 受控读取 NOT READY：等真实数据导出样例+逐源 Scope 确认
- 「G0 为什么是 PARTIAL」→ 业务侧齐了，Harness 侧 AGT-029 Bundle 未固定、工具登记册未完成
- 「G1A/G1B 是什么」→ 自有渠道（Shopify/社媒/DME）与平台第三方（Amazon/竞品）分开验收
- 「数据缺了怎么办」→ 不阻塞文档，按降级路径标 proxy_only/low confidence/unknown
- 「Amazon 数据拿不到影响什么」→ 品牌分析指标走代理，L2 置信度 low，覆盖矩阵标 manual_snapshot

> 溯源：`raw/n12-rollout-implementation.md`；原文 `docs/12-rollout/FLOW-09-PILOT-GATE-REVIEW.md`、`FLOW-09-PILOT-DATA-READINESS-CHECKLIST.md`、`FLOW-09-BRAND-PILOT-CHARTER.md`

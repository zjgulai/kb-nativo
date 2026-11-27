---
title: 场景规格语料快照（20 候选场景）
doc_type: knowledge
module: nativo-agent-qa
topic: raw-snapshot
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# N10 · 20 候选场景规格语料（docs/03-scenarios/SCN-*.md）

来源：AI组织变革内部仓 `docs/03-scenarios/SCN-001.md ~ SCN-020.md`（20 份 v1 设计规格，候选映射待企业验证）。
统一八段结构：经营目的与范围 / 触发与输入 / 当前基线 / 责任与参与者 / 业务闭环 / 授权与例外 / 接管与恢复 / 验收与经济性。
共性红线：AI 只提建议与 Action Intent，资产动作由模型外 Policy Gate+Broker 控制；当前无企业系统授权，多数动作记 `NoActionRecord`。

## 全量场景目录

| 场景 | 名称 | 兼容价值流 | AI 结果负责人（绑定时） |
|------|------|-----------|------------------------|
| SCN-001 | 经营目标、预算与资源分配 | FLOW-01/FLOW-06/FLOW-08 | FLOW-08（经营复盘、资源和组织能力更新）绑定时为 AGT-001 衡远；FLOW-01/FLOW-06 绑定时以该流结果负责人为准 |
| SCN-002 | 市场、竞品与用户需求发现 | FLOW-01/FLOW-09 | AGT-029 立言（FLOW-09 绑定时）；AGT-002 提供编排制度 |
| SCN-003 | 产品机会评估与立项 | FLOW-02/FLOW-08 | FLOW-02（新品：需求证据到商业验证）绑定时为 AGT-008 拓新；FLOW-08（经营复盘与资源更新）绑定时为 AGT-001 |
| SCN-004 | 产品定义、开发与质量 | FLOW-02/FLOW-07 | FLOW-02（新品：需求证据到商业验证）绑定时为 AGT-008 拓新；FLOW-07（重大质量事件）绑定时为 AGT-018 质守 |
| SCN-005 | 产品及市场准入、知识产权 | FLOW-02/FLOW-04/FLOW-07 | FLOW-04（新市场、新渠道与合规上架）绑定时为 AGT-024 拓域；FLOW-02（新品）绑定时为 AGT-008 拓新；FLOW-07（重大事件）绑定时为 AGT-018 质守 |
| SCN-006 | 供应商、采购与生产协作 | FLOW-02/FLOW-03/FLOW-07 | FLOW-03（供需：补货、采购与交付）绑定时为 AGT-016 知量；FLOW-02（新品）绑定时为 AGT-008 拓新；FLOW-07（重大事件）绑定时为 AGT-018 质守 |
| SCN-007 | 需求预测、补货与库存调拨 | FLOW-01/FLOW-03 | FLOW-03（供需：补货、采购与交付）绑定时为 AGT-016 知量；FLOW-01（存量GMV）绑定时为 AGT-021 北辰 |
| SCN-008 | 跨境运输与仓储履约 | FLOW-03/FLOW-04 | FLOW-03（供需：补货、采购与交付）绑定时为 AGT-016 知量；FLOW-04（新市场、新渠道）绑定时为 AGT-024 拓域 |
| SCN-009 | 商品内容、本地化与上架 | FLOW-01/FLOW-04/FLOW-09 | FLOW-09 绑定时为 AGT-029 立言；FLOW-04（新市场与合规上架，BVS-04）绑定时为 AGT-024；FLOW-01（GMV）绑定时以该流结果负责人为准 |
| SCN-010 | 定价、促销与利润管理 | FLOW-01/FLOW-03/FLOW-09 | FLOW-01（GMV）绑定时以该流结果负责人为准（BVS-01 现为 AGT-023；Amazon 侧渠道经营另计）；FLOW-03（供需）绑定时为 AGT-016 知量 |
| SCN-011 | 广告投放与预算调整 | FLOW-01/FLOW-09 | FLOW-09 绑定时为 AGT-029 立言（品牌资产与投放联合经营口径）；FLOW-01（GMV）绑定时以该流结果负责人为准（BVS-01 现为 AGT-023） |
| SCN-012 | 品牌内容、站外营销与活动 | FLOW-05/FLOW-09 | FLOW-09 绑定时为 AGT-029 立言；FLOW-05（客户旅程）绑定时以该流结果负责人为准 |
| SCN-013 | 独立站体验、转化与复购 | FLOW-01/FLOW-05/FLOW-09 | FLOW-09 绑定时为 AGT-029 立言；FLOW-01（GMV）绑定时为 AGT-023 自航；FLOW-05（客户旅程）绑定时为 AGT-034 续缘——一张 Case 只绑定一条主价值流（D-025） |
| SCN-014 | 订单、交付与渠道异常 | FLOW-03/FLOW-04/FLOW-05/FLOW-07 | FLOW-03（供需：补货、采购与交付）绑定时为 AGT-016 知量；FLOW-04/FLOW-05/FLOW-07 绑定时以该流结果负责人为准（BVS-01 现为 AGT-023） |
| SCN-015 | 客服、退换货、评价与客诉 | FLOW-05/FLOW-07/FLOW-09 | FLOW-05（客户旅程）绑定时为 AGT-034 续缘；FLOW-07（重大质量/账号事件）绑定时为 AGT-018 质守 |
| SCN-016 | 渠道结算、对账与财务经营 | FLOW-01/FLOW-03/FLOW-05/FLOW-06/FLOW-08 | FLOW-01（存量GMV）绑定时为 AGT-021 北辰；FLOW-03/05/06/08 绑定时以该流结果负责人为准（FLOW-03 为 AGT-016、FLOW-05 为 AGT-034、FLOW-06 为 AGT-047、FLOW-08 为 AGT-001） |
| SCN-017 | 现金、汇率与资金安排 | FLOW-03/FLOW-08 | FLOW-08（经营复盘、资源和组织能力更新）绑定时为 AGT-001 衡远；FLOW-03（供需）绑定时为 AGT-016 知量 |
| SCN-018 | 店铺账号健康与渠道规则变化 | FLOW-01/FLOW-04/FLOW-07 | FLOW-07（质量和账号重大事件）绑定时为 AGT-018 质守；FLOW-01（GMV）/FLOW-04（市场合规）绑定时以该流结果负责人为准（BVS-01 现为 AGT-023） |
| SCN-019 | 组织、人员与绩效改进 | FLOW-08 | FLOW-08（经营复盘、资源和组织能力更新）绑定时为 AGT-001 衡远 |
| SCN-020 | 数据质量、知识、系统与 AI 运行 | FLOW-06/FLOW-08 | FLOW-06（需求到数据产品与业务工具）绑定时为 AGT-047 接桥；FLOW-08（经营复盘与资源更新）绑定时为 AGT-001 衡远 |

## 蒸馏去向

- 逐场景卡：`cards/org-design/scenarios/scn-001.md ~ scn-020.md`（20 张）
- 图谱：`graph/instances/s14-scenarios.*`（nao:Scenario 节点 + part_of_value_stream/involves 边）
- 目录级总览仍见 `cards/org-design/scenario-catalog.md`。

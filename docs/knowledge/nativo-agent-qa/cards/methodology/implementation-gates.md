---
title: 实施门禁体系与当前推进状态
doc_type: knowledge
module: nativo-agent-qa
topic: methodology-gates
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# 实施门禁体系与当前推进状态

## 核心问题

这套方案现在推进到哪一步？还有哪些门没过？什么状态算「上线」？

## 系统解答

**四套互不冲突的阶段门**：

| 门 | 范围 | 关键节点 |
|----|------|---------|
| SHOP-G0~G7 | Shopify 绿地路线 | G2~G5 实施、G6 只读访问门、G7 报表/SKU 证据 |
| ORG-G0~G5 | 组织变革 | 岗位资产→Bundle→运行验证→经营扩展 |
| PILOT-G0~G4 | 经营试点 | 样本环境→受控读取→影子闭环→有限动作→扩展决定 |
| RP-G0~G8 | 50 岗位预设投影 | 资产盘点→契约冻结→独立/组队回放→DSH 投影→沙箱→Shadow→Limited→Production |

**当前状态（截至 2026-11-28 快照）**：

- ✅ 设计完成：50 岗 Soul/Role Playbook/Preset Blueprint、五契约管理图、Bundle 生命周期、八阶段协议、13 价值流、20 场景目录、9 份业务 Playbook、PRD v2.3（38 项需求）
- ✅ 公开发布：D-052 GitHub+Pages 已部署（仅证明文档发布，不代表业务上线）
- ✅ Magpie-Horch RP-M2：compiler+validator 已落地，50 个派生 preset 重生成，L1–L12 共 5106 条断言通过（仍不代表目标 Host 验证）
- ⏸ 未开始：目标 DSH 版本/schema 核实（RP-M3/M4）、企业系统连接、独立/组队运行测试、经营效果验证
- ❌ 未授权：任何生产写入、对外发送、预算/采购/退款动作、人员调整；全部 50 岗 `production_authorized=false`

**Shopify 试点路径**：当前空白新店无上线产品（F-039）→ 现只做店铺治理底座方案（D-051）→ 未来另行授权后 SHOP-G2~G5 → 产品上线满连续 30 个完整销售日 → FLOW-01 存量 GMV Shadow（AGT-023 主人格，`gross_sales` 口径，专用 Dev Dashboard App + client_credentials + Level 1 订单数据政策 45 天保留）。Amazon US 保留为后续独立渠道 Case。

**「完成」定义**（RP TODO）：50 岗各有可读互不混淆的 Soul/Playbook/Blueprint/技能/产物/边界；任一岗位可独立启动产出停止回放验收；复杂 Case 可 Lead+Worker 受控组队；身份不扩权；DSH 证据齐全后才从 Blueprint 生成投影；Shadow/Limited/Production 各有证据链。

## 关键边界

- 文档/方案/页面存在 ≠ 岗位已运行 ≠ 经营效果已证明；状态词严格区分「设计已完成/待实例化/待验证/方案已公开/未授权」。
- 不虚构预算、期限、省人比例；岗位数不作为容量承诺。

## 相关卡片

- [契约与 Bundle 生命周期](../org-design/role-lifecycle-bundle.md)
- [Native Agent 0→1 方法论](native-agent-0to1-overview.md)

## 高频问答索引

- 「项目推进到哪了」→ 设计完成已公开，未实例化未授权
- 「什么算50岗完成」→ RP-G0~G8全门禁+Shadow/Limited/Production证据
- 「Shopify试点下一步」→ 现只做治理方案，授权后G2~G5再30天Shadow

> 溯源：`raw/n8-orchestration-playbook.md`、`raw/n4-role-presets.md`、`raw/n7-org-layer.md`；原文 `docs/12-rollout/ROLE-PRESET-IMPLEMENTATION-TODO.md`、`IMPLEMENTATION-CHARTER.md`、`SHOPIFY-GREENFIELD-ROADMAP.md`、STATUS.md

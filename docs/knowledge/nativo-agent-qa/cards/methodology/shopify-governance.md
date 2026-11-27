---
title: Shopify 店铺治理底座（SG-01~06）
doc_type: knowledge
module: nativo-agent-qa
topic: shopify-governance
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# Shopify 店铺治理底座（SG-01~06）

## 核心问题

Shopify 绿地店铺在 AI 组织接管前要先立什么治理底座？六个治理域各管什么？什么情况下必须 HOLD？

## 系统解答

目标 Shopify 是**无上线产品的空白新店**（F-039，D-050）。当前只交付治理底座**方案**（D-051）——不登录 Shopify、不实例化 Case、不执行任何店铺配置/商品/App/连接/测试订单/发布动作。

**双轨结构**：

- **当前轨**：完整方案审阅 + 店铺治理底座设计（SHOP-G1 交付物）
- **未来轨 A**（另行授权后）：FLOW-04 绿地建店（AGT-024）+ FLOW-02 产品准备（AGT-008）+ FLOW-06 数据工具（AGT-047）三 Case 共享 correlation_id、状态独立
- **未来轨 B**：首批产品上线+连续 30 完整销售日后 → FLOW-01 存量 GMV Shadow（AGT-023，`gross_sales` 口径）

**SHOP-G0~G7 门序**：G0 方案基线→G1 店铺治理方案→G2 商品主数据→G3 交易底座→G4 首批上市准备→G5 测试与受控发布→G6 数据基线与 Agent 连接→G7 存量 GMV Shadow 启用。SHOP-G6 才重启登录/Level1 证据；未取证=延期非失败。

**六治理域（SG-01~06）**：

| 域 | 管什么 | 关键产物 | HOLD 条件 |
|----|--------|---------|----------|
| SG-01 主体与身份 | ORG/SHOP/法律实体/品牌市场映射 | SHOP_IDENTITY_CARD | 缺→`HOLD_STORE_IDENTITY_AMBIGUOUS` |
| SG-02 商业基线 | Market/币种/时区/域名/结账政策 | MARKET_POLICY_MATRIX + COMMERCE_BASELINE | 市场/币种未定→HOLD |
| SG-03 身份与访问 | 管理员/Service Identity/紧急身份 | ACCESS_MATRIX + SERVICE_IDENTITY_REGISTER | AGT-050 主责、AGT-044 复核 |
| SG-04 商品与内容标准 | Product/Variant/SKU/媒体/合规字段 | CATALOG_GOVERNANCE_STANDARD | 主数据缺→HOLD |
| SG-05 变更与发布 | 变更生命周期 | CHANGE_CONTROL_PLAYBOOK + CHANGE_LEDGER_SCHEMA | 无回执→不发布 |
| SG-06 数据审计连续性 | 证据脱敏/保留/审计/恢复 | EVIDENCE_PACK_SCHEMA + RECOVERY_AND_AUDIT_PLAN | 脱敏缺→HOLD |

十项方案产物各有最小字段与 HOLD 码——治理底座先于一切店铺动作，HOLD 不是失败是保护性暂停。

## 关键边界

- D-051 硬边界：当前阶段不实例化 Case、不执行任何 Shopify 动作；文档交付≠店铺已建。
- 治理域产物是方案级 schema，不是已填的真实配置；真实值要等企业侧事实核实。
- AGT-050（信息安全与权限）主责 SG-03，AGT-044 复核——权限域不允许自审自批。

## 相关卡片

- [FLOW-09 路线图](rollout-roadmap.md)
- [试点门禁现状](pilot-gates.md)
- [实施门禁体系总览](implementation-gates.md)
- [AGT-024 新市场渠道](../org-design/roles/agt-024.md)

## 高频问答索引

- 「Shopify 店现在什么状态」→ 空白新店无产品，当前只做治理底座方案，不动店铺
- 「六个治理域是什么」→ 主体身份/商业基线/身份访问/商品标准/变更发布/数据审计
- 「什么情况会 HOLD」→ 身份歧义/市场未定/主数据缺/无回执/脱敏缺，各有对应 HOLD 码
- 「SHOP-G6 是什么」→ 数据基线与 Agent 连接门，之后才允许重启登录取证
- 「未来怎么上线」→ 授权后 FLOW-04 建店+FLOW-02 产品+FLOW-06 数据三 Case 并行，30 天后 FLOW-01 Shadow

> 溯源：`raw/n12-rollout-implementation.md`；原文 `docs/12-rollout/SHOPIFY-STORE-GOVERNANCE-FOUNDATION.md`、`SHOPIFY-GREENFIELD-ROADMAP.md`、`BVS-01-SHOPIFY-DTC-PILOT-CHARTER.md`

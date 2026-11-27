---
title: 13 条端到端价值流（9 业务经营流 + 4 能力供应流）
doc_type: knowledge
module: nativo-agent-qa
topic: org-design-value-streams
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# 13 条端到端价值流

## 核心问题

这套 AI 组织覆盖哪些业务闭环？每条流谁负责、交付什么？

## 系统解答

**MECE 结构（D-031/D-078）**：9 条业务经营流（BVS-01~09，对应 FLOW-01~09）+ 4 条能力供应流（CVS-01~04）。一张 Case 只选一条主业务流；业务 Case 发现能力缺口时建关联 CVS Case，CVS 交付后新 Case 显式固定新 Bundle。

**9 条业务经营流**：

| 流 | 名称 | 默认 AI 结果负责人 |
|----|------|-------------------|
| FLOW-01 | 存量 GMV 增长（投放/价格/库存联动） | AGT-021 Amazon；Shopify 实例 AGT-023 |
| FLOW-02 | 新品：需求证据到商业验证 | AGT-008 拓新 |
| FLOW-03 | 供需：补货、采购与交付 | AGT-016 知量 |
| FLOW-04 | 新市场、新渠道与合规上架 | AGT-024 拓域 |
| FLOW-05 | 客户旅程：服务、留存与复购 | AGT-034 续缘（单一客诉 AGT-037） |
| FLOW-06 | 需求到数据产品与业务工具 | AGT-047 接桥 |
| FLOW-07 | 质量和账号重大事件 | AGT-018 质守（账号事件 AGT-027） |
| FLOW-08 | 经营复盘、资源和组织能力更新 | AGT-001 衡远 |
| FLOW-09 | 品牌资产经营（D-078 新增） | AGT-029 立言 |

9 条流岗位范围并集覆盖全部 50 岗。「岗位范围」表示可贡献的责任契约，不表示同时启动多个 Agent。

**4 条能力供应流**：CVS-01 岗位产品编译器（AGT-004）→不可变 Role Bundle；CVS-02 Skill 供应链（AGT-048）→经任务结果评测的 Skill Binding；CVS-03 企业连接器工厂（AGT-047）→Connector Acceptance Pack；CVS-04 Release 与可靠性控制塔（AGT-049）→可重复安装回退的 Release。

**关键边界**：GMV 不突破预算/库存/价格/账号/合规护栏；生成内容/文档评审不能替代实物/质量/市场回执；页面预览不能替代平台可售回执；Emergency Guard 不能恢复/退款/召回/销毁/永久变更。

## 相关卡片

- [20 候选场景目录](scenario-catalog.md)
- [八阶段协同协议](../agent-network/eight-stage-protocol.md)

## 高频问答索引

- 「有几条价值流」→ 9业务经营流+4能力供应流
- 「FLOW-09是什么」→ 品牌资产经营（D-078新增，双层KPI）
- 「谁负责存量GMV/新品/数据工具」→ AGT-021/023、AGT-008、AGT-047

> 溯源：`raw/n8-orchestration-playbook.md`、`raw/n3-scenario-catalog.md`；原文 `docs/03-scenarios/END-TO-END-VALUE-STREAMS.md`、`FLOW-CATALOG.md`、D-031/D-078

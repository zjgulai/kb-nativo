---
title: 知识覆盖边界声明
doc_type: knowledge
module: nativo-agent-qa
topic: coverage
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# COVERAGE.md — 知识覆盖边界声明

本文件显式声明知识库**覆盖什么、不覆盖什么**。bot 对库外问题应如实答「知识库暂无可靠资料」。

## 已覆盖（P0 种子 → P1 扩展）

| 域 | 覆盖内容 | 来源 |
|----|----------|------|
| 组织设计 | 50 岗位分身网络、四平面组织、五份契约、Release Bundle、八阶段协议、价值流、Case 机制、Policy Gate/Broker | N1-N4（AI组织变革） |
| 场景 | SCN 场景目录、FLOW 价值流目录 | N3 |
| 工程方法 | from-zero 决策杠杆序、六阶段门禁流、P0-P8、eval 纪律、失败图鉴、capability-graph、工程纪律 | N5-N6（agent-field/playbook） |

## 未覆盖（库内没有，提问如实答暂无资料）

- 具体经营数据明细（GMV/利润/订单/库存数字）
- 员工个人信息、组织架构人事敏感信息
- 未发布产品路线图、未公开的战略细节
- 法律、财务、税务建议
- 标注「待决/候选/HOLD」的方案内容——库内只说明其状态，不当作已决定事实
- 具体业务系统操作手册（Shopify 后台、广告平台后台等）
- mas_router_method 一手仓库的实现细节（field 轨已蒸馏方法论，未蒸馏代码级细节）
- AI组织变革 docs/ 中未列入 P0 语料的过程稿、评审记录、访谈原文

## P1 计划扩展

- 20 个候选场景逐个建卡（SCN-001~019+）
- 50 岗位预设索引卡 + agent-network 集群拓扑卡
- agent-field/playbook 全节点卡（P0-P8 逐节点）
- failure-atlas 六失败模式逐卡

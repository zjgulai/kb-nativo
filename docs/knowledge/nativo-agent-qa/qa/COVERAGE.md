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

## P1 已扩展（2026-11-28）

已覆盖新增：四平面组织与管理层 v2、五契约+Bundle 七状态、13 条价值流（9 BVS+4 CVS）、20 候选场景目录、Case Agent/Lead-Worker/ArtifactEnvelope、八阶段协议全阶段、自治异常基线+Policy Gate/Broker/Emergency Guard、品牌增长方法论、四套实施门与当前状态。

## P2 已扩展（2026-11-28 第二批）

已覆盖新增：50 岗位逐卡（`cards/org-design/roles/agt-*.md`，职责/人格/技能/协作/权限/评估全字段）、20 场景逐卡（`cards/org-design/scenarios/scn-*.md`，目的/触发/责任/闭环/授权/验收全字段）、图谱扩至 70+ 节点含 Role↔ValueStream/Scenario 全映射边。

仍未覆盖（P3+ 候选）：

- agent-field F1-F6 / playbook P0-P8 逐节点卡（现有方法论全景级覆盖）
- failure-atlas 六失败模式逐卡
- VIS-G0~G6 视觉身份资产细节、BP 经济模型参数、Magpie-Horch RP-M3/M4 适配细节
- 场景/岗位的更深层原文细节（输入表、基线数据、事理规则全文——卡片为结构化蒸馏非全文）
- 50 岗 preset blueprint JSON 逐字段卡（现覆盖结构与模式，未逐岗展开）
- SKL-BRAND-01~04 四份 Skill 契约逐字段细节

## P4 已扩展（2026-11-28 第三批）

已覆盖新增：岗位资产三件套+五契约+Bundle 字段级结构、Role Playbook 十节解剖、RP-G0~G8 资产门禁、FLOW-09 路线图 P0-P4 与场景波次、试点门禁 G0-G4 现状与四数据硬缺口、Shopify SG-01~06 治理域与双轨、Magpie-Horch preset 注入 RP-M0~M7、PRD v2.3 全景、自治运营模型 v2.3（Case 装配/三模式/FLOW-07 双通道/八流程主岗位）、实施章程五工作线与成功证据。图谱扩至 174 节点/809 边（新增 s15 资产与实施分片）。

## P5 已扩展（2026-11-28 第四批）

已覆盖新增：方法论 × 2 产品级实证案例——`cards/methodology/sage-agentic-os-case.md`（Sage 0.2.2 对照案例：十节契约↔Sage 运行时逐节映射、已实现/文档声明分层、双向反向发现）与 `cards/methodology/mas-router-case.md`（mas_router@962e064 发源地自证：F1-F6↔代码实证映射）；DSH preset 真实形态实证（Sage patch.yml 53 行 preset 实例/owner 签认授权/remint 代际/roster 校验）已回填 `role-playbook-anatomy.md` §9 与 `preset-pipeline.md`。

仍未覆盖（P3+ 候选维持）：agent-field F1-F6 / playbook P0-P8 逐节点卡；50 岗 preset blueprint JSON 逐字段卡；十节契约→preset 编译内容（Sage 侧同样未物化，属双向缺口而非库内遗漏）；Sage billing-accounts/seat-runtime-registry 等文档声明项（截至 0.2.2 未实施，不当作已上线事实）。

## P6 已扩展（2026-11-30 第五批）

已覆盖新增：本地数据根 × 服务器 MCP 信任边界口径（qa/methodology.md Q9，以本部署为一手实证）；卡片定稿标准与引用热度驱动定稿机制（REVIEW.md）；价值流口径统一为「9 业务经营流 + 4 能力供应流」（修正 ai-native-org-overview/eight-stage-protocol/kb-overview 三卡，CONFLICTS.md 已登记）；群聊与附件学习采集信号接入飞轮（learn-*.jsonl → EXP 草稿，bot 侧 LEARN_SCOPE 门控）。

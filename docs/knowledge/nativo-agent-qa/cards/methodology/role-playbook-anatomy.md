---
title: Role Playbook 十节契约解剖
doc_type: knowledge
module: nativo-agent-qa
topic: role-playbook-structure
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# Role Playbook 十节契约解剖

## 核心问题

一份岗位 Playbook（`06-playbooks/role-playbooks/AGT-xxx.md`）内部怎么组织？每节管什么？

## 系统解答

每份 Role Playbook 是**十节固定契约**，把「这个岗位怎么干活」从人格到验收全部落成可检查条款：

| 节 | 内容 | 关键约束 |
|----|------|---------|
| 1 独立使命与完成定义 | 使命/独立任务入口/完成定义 | 完成定义含 HOLD 或冻结条件；经营指标+成本指标分列 |
| 2 人格、灵魂与判断原则 | 工作风格/灵魂原则/冲突处理/不确定性表达/停止行为/反模式测试 | 人格落到可检验行为，不是形容词 |
| 3 触发、输入与边界 | 适用价值流/候选场景/Case Charter 前置/最小输入合同/岗位边界/全局硬边界 | 输入不足→停止而非猜测 |
| 4 独立执行 Playbook | 六步：受理范围→事实质量→岗位判断→产物与 Intent→保障交接→回执关闭 | 动作只走 Intent，不直接执行 |
| 5 Playbook 产物合同 | 主产物必备字段；Intent 只声明不执行；成功须引外部回执 | 产物格式即验收格式 |
| 6 协同方法 | 独立模式/组队模式：Lead-Worker、ArtifactEnvelope 交接格式、禁隐式会话与转授权 | Worker 不可自行加角色/工具/范围/权限 |
| 7 Skills、工具与记忆 | 岗位 Skills 清单/共享 Playbook 分层/可见工具类别/记忆治理 | 凭据永不进模型上下文 |
| 8 评估与晋级 | 主指标+最小评估集（12 类）/生命周期 Draft→Evaluated→Shadow→Limited→Production→Quarantined | `production_authorized=false` 当前全量状态 |
| 9 DSH Preset 映射 | preset_id/引用链/Prompt 层/Tool 层/Composition 层 | 真实 schema 已获 DSH 实证参照（Sage 案例卡）；50 岗资产仍 blueprint_only，未核实前不生成可导入 JSON |
| 10 验收清单 | 6 项勾选项 | 逐项可核对 |

**设计意图**：Playbook 是岗位的「操作系统」——Soul 管「我是谁」、Playbook 管「我怎么做」、Blueprint 管「我在 DSH 里怎么被装配」。三者通过 Bundle 版本绑定，任何一节变更都触发新 Bundle。

## 关键边界

- Playbook 描述的是设计契约，不是运行日志；运行证据在 Case/Stage Artifact 层。
- 第 9 节 DSH 映射目前是蓝图级——schema 参照已核实（Sage 案例卡），契约→preset 编译未开始，未完成编译验证前不生成可导入 JSON。
- 十节结构对 50 岗一致，内容各异；共享步骤引用 `06-playbooks/` 顶层 PB-001~009 Playbook。

## 相关卡片

- [岗位资产三件套](../org-design/role-asset-triad.md)
- [Preset 注入流水线](preset-pipeline.md)
- [Case Lead/Worker 组队](../agent-network/case-lead-worker.md)

## 高频问答索引

- 「Role Playbook 有几节」→ 十节：使命/人格/触发边界/执行/产物/协同/Skills/评估/DSH映射/验收
- 「Playbook 和 Soul 区别」→ Soul 管人格判断原则，Playbook 管执行步骤产物协同验收
- 「Playbook 里能直接执行动作吗」→ 不能，第4/5节规定动作只声明 Action Intent，执行走 Policy Gate+Broker
- 「Worker 能加自己的工具吗」→ 不能，第6节禁止自行增加角色/Skill/工具/范围/权限
- 「Playbook 什么时候算完成」→ 第10节6项验收清单逐项核对 + Bundle 版本固定
- 「DSH preset 真实形态什么样」→ 见 [Sage 对照案例卡](sage-agentic-os-case.md)：patch.yml preset 实例+owner 签认+remint 代际+roster 校验（截至 0.2.2）；本库 50 岗仍 blueprint_only

> 溯源：`raw/n11-contract-assets.md`、`raw/n14-sage-product.md`；原文 `docs/06-playbooks/role-playbooks/AGT-023.md`（十节样例）、`docs/06-playbooks/PLAYBOOKS.md`（PB-001~009）

---
title: 方法论与实施状态问答
doc_type: knowledge
module: nativo-agent-qa
topic: qa-methodology
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# 方法论与实施状态问答

### Q1. 怎么搭一个 Native Agent 从 0 到 1？
**A**：两条已验证流程——工程师流 native-agent-dev 六阶段门禁（clarify→spec→tickets→build→eval→release）与非工程师流 ANB 六阶段（idea→runs→judgeable→shipable→observable→reusable）。关键纪律：eval set is the spec、先数据契约/工具 ports 再 loop 预算最后 prompt、pnpm test 验代码 eval 验判断。
> 溯源：`cards/methodology/native-agent-0to1-overview.md`、`qa/overview.md` Q6；术语 `nao:term:eval-spec`/`nao:term:anb`/`nao:term:p0-p8`

### Q2. 品牌团队应该用什么方法论做品牌资产经营？
**A**：FLOW-09 用《弱品牌，强品牌》方法论：以人为本+技术赋能、三赛场覆盖、赢法五认知（有意义差异化/价值感>价格/双忠诚/三位一体覆盖/细分突破）。KPI 双层——品牌资产指标长周期归因+GMV 护栏短周期核对；书中倍数仅方向判断不作考核承诺。
> 溯源：`cards/methodology/brand-growth.md`；原文 `docs/06-playbooks/BRAND-GROWTH-METHODOLOGY.md`

### Q3. 这个方案现在推进到哪一步？什么算上线？
**A**：设计已完成（50 岗资产+契约+协议+13 流+20 场景+PRD 38 需求）且已公开发布（D-052）；但 Bundle 未实例化、DSH 目标 schema 未核实、无企业系统连接、无生产授权（50 岗全部 production_authorized=false）。「完成」需 RP-G0~G8 全部门禁：资产盘点→契约冻结→回放→DSH 投影→沙箱→Shadow→Limited→Production 各有证据链。Shopify 路径：空白新店→治理底座方案→授权后 SHOP-G2~G5→产品上线满 30 天→FLOW-01 Shadow。
> 溯源：`cards/methodology/implementation-gates.md`；术语 `nao:term:release-bundle`

### Q4. Agent 测试全绿是不是就能用？
**A**：不一定。「机制可信≠产出可用」——全绿测试/合规链路不等于产出可用，须以真实产出验收。预算检查恒假死代码是「测试全绿但路径没生效」的典型失败形态（failure-atlas）。两级测试分工：pnpm test 验代码、eval 验判断。
> 溯源：`cards/methodology/native-agent-0to1-overview.md`；`qa/overview.md` Q7；术语 `nao:term:failure-atlas`

### Q5. 知识库怎么持续更新？问了答不上的问题怎么办？
**A**：飞轮机制——飞书问答日志+👍👎📝反馈落 JSONL，experience_drafter 按 8 种信号分类产草稿经验卡，人审后晋升为卡片修订/QA 新条/图谱边/CONFLICTS 裁决，再走摄入管道更新。库外问题 bot 会如实答「暂无可靠资料」，覆盖边界见 COVERAGE.md。
> 溯源：`cards/methodology/kb-overview.md`；`qa/COVERAGE.md`；`UPDATING.md`

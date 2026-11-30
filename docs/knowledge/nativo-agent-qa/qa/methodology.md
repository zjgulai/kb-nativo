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

### Q6. Sage 产品形态与 Playbook 0-1 是什么关系？
**A**：Sage（0.2.2-rc.5(seed)/0.2.2 build 1，已装内测）是 Playbook 0-1 方法论的**标准对照案例**：同名不同物——Sage Playbook 是用户编排剧本（步骤+expertRef+DAG），Role Playbook 是岗位十节契约；Sage 已物化 53 个专家 preset（3MGT+50AGT）但仅含 dsh-persona 前缀，十节契约未编译，恰是 preset-pipeline RP-M3/M4 空白的镜像。已实现含 Electron 三层/Cordis Host/MCP/审批瀑布/Matter 状态机；文档声明未实施含 billing-accounts/seat-runtime-registry/settings 7 项 provider-not-wired。
> 溯源：`cards/methodology/sage-agentic-os-case.md`；`raw/n14-sage-product.md`；术语 `nao:term:role-playbook`

### Q7. Playbook 0-1 方法论有哪些产品级实证？
**A**：两例互参——① mas_router_method@962e064 发源地自证：本方法论的蒸馏源仓（TikTok 品牌内容 Native Agent，已上线 Feishu bot），F1-F6 每条有代码锚点，150 例 eval rubric 均分 0.99；② Sage 独立验证场：同一套岗位语义在异构产品（Electron+Cordis Host）中的第二实现，preset patch/授权/roster 机制已落地。方法论从 mas_router 蒸馏出，经 Sage 反向验证岗位契约语义可映射。
> 溯源：`cards/methodology/mas-router-case.md`、`cards/methodology/sage-agentic-os-case.md`；`raw/n14-sage-product.md`、`raw/n15-mas-router-product.md`

### Q8. DSH preset 的真实形态是什么样？
**A**：截至 Sage 0.2.2 实证——`sage-expert-presets.patch.yml` 内 53 行 dsh-agent-preset 实例（3MGT+50AGT）+ `runtime-authorization.json` owner 签认授权层 + `cordis.local.patch.yml` 挂载与 remint 代际 + session-channel preset 推断 + live roster 校验（unknown 按名拒绝）；persona 以 `dsh-persona` prefix 物化。但注意：仅物化 persona 前缀，**十节契约内容未编译**；schema 已核实≠契约已注入，本库 50 岗资产仍 blueprint_only。
> 溯源：`cards/methodology/sage-agentic-os-case.md`、`cards/methodology/preset-pipeline.md`；`raw/n14-sage-product.md`；术语 `nao:term:preset-blueprint`

### Q9. 本地数据根 + Host 执行层 + 服务器 MCP 知识库的架构下，权限和审批应该放在哪一层？
**A**：放业务控制层——不在 Host 执行层，也不在 MCP 知识侧。方法论口径：模型只提 Action Intent，Policy Gate 判定、Execution Broker 执行、回执链留痕；Host（底座运行时）只管执行，不管授权。

本库自身部署即该架构的一手实证：飞书 bot 走 WS 长连接纯出站、无公网入端口；MCP 是只读知识面——5 个工具（kb_search/kb_read/kb_graph/kb_health/kb_feedback），Bearer token 按消费方签发（KB_MCP_TOKENS），知识本体不可经 MCP 写；kb_feedback 只落 fb-*.jsonl 日志卷。公网经 nginx 反代到 127.0.0.1:8012。

信任边界=只读投影：本地数据根（SQLite/文件/原始语料）不出本地域，MCP 只暴露已蒸馏知识；MCP 侧需要的控制只有 token 签发/吊销与按消费方的调用遥测。业务动作的授权（谁能改什么）仍由部署侧的 Policy Gate/Broker 持有，不因知识上云而下放。
> 溯源：`cards/methodology/implementation-charter.md`；部署实证 `deploy/compose.yml`、`src/kb_mcp/auth.py`（token→consumer 归因）

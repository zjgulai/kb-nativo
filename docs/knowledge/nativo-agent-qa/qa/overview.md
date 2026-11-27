---
title: 全库入口问答
doc_type: knowledge
module: nativo-agent-qa
topic: qa-overview
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# 全库入口问答（种子）

### Q1. 这个知识库能回答什么？
**A**：覆盖两大主题——AI Native 组织设计（50 岗位分身网络、场景/价值流/Case、契约体系、八阶段协议、Policy Gate 模型外控制）与 Native Agent 工程方法（0→1 过程序、评估纪律、失败图鉴、编排实证）。飞书 @bot 或私聊提问即可。
> 溯源：`cards/methodology/kb-overview.md`；边界见 `qa/COVERAGE.md`

### Q2. 50 个 AI 岗位分身是什么？
**A**：50 个可独立寻址的逻辑 AI 岗位人格实例（D-053），每个绑定独立 Soul Contract、Role Playbook、DSH Preset Blueprint。四平面：经营管理 5 + 业务运营 35 + 独立控制 5 + 数据与 Agent 平台 5。「50」是岗位逻辑数，≠ 运行实例数、≠ 并发任务数。
> 溯源：`cards/org-design/ai-native-org-overview.md`；术语 `nao:term:digital-clone`

### Q3. AI 岗位之间怎么协作？会自己互聊吗？
**A**：不会自由互聊。每张工单只运行一个 Case Agent 绑一个主岗位人格；需要组队时由模型外 Case Control 以 Lead/Worker 受控编排，Worker 只通过已验收 ArtifactEnvelope 交接，Lead 持有结果责任（D-020/D-053）。
> 溯源：`cards/org-design/ai-native-org-overview.md`；术语 `nao:term:lead-worker`/`nao:term:case-agent`

### Q4. AI 能自己执行资产动作（改价/发消息/建单）吗？
**A**：不能直接执行。模型只提出 Action Intent，资产动作由模型外 Policy Gate 与 Execution Broker 控制；提示词约束不等于服务端权限（D-020）。紧急场景 FLOW-07 由 Emergency Guard 在确定性规则命中时执行固定最小保护动作，不跳过八阶段（D-026）。
> 溯源：`cards/org-design/ai-native-org-overview.md`；术语 `nao:term:policy-gate`/`nao:term:execution-broker`

### Q5. 岗位的「灵魂」/人格是什么？
**A**：Soul Contract——岗位人格的行为原则契约，把判断标准与协作行为写成可检验的条款。人格≠权限：行为风格、业务职责、可执行权限分别定义，Soul 不扩大数据访问/业务权限/预算。
> 溯源：`cards/org-design/ai-native-org-overview.md`；术语 `nao:term:soul-contract`

### Q6. 怎么搭一个 Native Agent 从 0 到 1？
**A**：两条已验证流程——工程师流 native-agent-dev 六阶段门禁（clarify→spec→tickets→build→eval→release，eval set is the spec）与非工程师流 ANB 六阶段（idea→runs→judgeable→shipable→observable→reusable）。关键纪律：先 eval 与数据契约再工具 ports 再 loop 预算最后 prompt；pnpm test 验代码、eval 验判断。
> 溯源：`cards/methodology/native-agent-0to1-overview.md`；术语 `nao:term:eval-spec`/`nao:term:anb`/`nao:term:p0-p8`

### Q7. Agent 全绿测试是不是就能用？
**A**：不一定。核心教训「机制可信≠产出可用」：全绿测试/合规链路不等于产出可用，须以真实产出验收。linkdigest 全绿照样产出不可用样本；预算检查恒假死代码是「测试全绿但路径没生效」的典型失败形态（failure-atlas）。
> 溯源：`cards/methodology/native-agent-0to1-overview.md`；术语 `nao:term:failure-atlas`

### Q8. 知识库没有的东西会怎么回答？
**A**：如实答「知识库暂无可靠资料」，不编造。未覆盖：经营数据明细、个人信息、未发布路线图、法律财务建议、待决方案当既定事实、具体业务系统操作手册。详见 COVERAGE.md。
> 溯源：`qa/COVERAGE.md`；规则见 llm.py SYSTEM_PROMPT 边界条款

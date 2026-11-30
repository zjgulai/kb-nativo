---
title: mas_router 方法论映射取证（eval / capability-graph / bot-gateway 代码级实证）
doc_type: knowledge
module: nativo-agent-qa
topic: raw-snapshot
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# N15 · mas_router 方法论映射取证（仓 `/tmp/mas_router_method`，只读取证）

来源：`/tmp/mas_router_method` @ git HEAD `962e0648561ce9f71aeb681a45798fbbcec2586e`（2026-11-09，「feat(site): 新增架构故障图鉴…」），与 KB 源记录 N5/N6 的 `mas_router_method@962e064` 一致；工作树仅 1 个未跟踪文件 `anb-experiment-linkdigest/runs.ndjson`，与本取证无关。

**与 N5/N6 的关系**：N5（agent-field F1–F6）与 N6（agent-playbook P0–P8）是公开站 `agent.sagegogo.com` 的蒸馏摘要；本快照只取**方法论映射相关三处**的仓内代码级实证——可复核数字（用例数/节点数/路由数/测试声明数）、verbatim 证据片段、版本戳。不做全产品扫描（workbench、vod、recipe-runtime 细节不在本次范围）。

**状态标注**：`[已实现·代码验证]`=本次直接读到源码/数据/文档并可复核；`[文档声明]`=文档声称但未在本次代码面复核到；`[未跑通]`=代码在但缺运行证据（如需 API key/真实模型）。

## 1. Eval harness——「eval set is the spec」的两套实现

### 1.1 `packages/evals`：recipe-quality 套件（14 例，真实模型）

- 用例定义：`src/cases/index.ts` `export const cases: EvalCase[]` 恰 **14** 例，文件头钉死「The cases are specified in `docs/evals/recipe-quality.md`, which is the intent; this file is the implementation. When the two disagree, that document is right and this file is the bug.」；`docs/evals/recipe-quality.md` 自述「Ten positive, four guardrail」，每例 `why` 字段写明它防的真实失败（「a case whose `why` is "coverage" is a case that tests nothing」）`[已实现·代码验证]`。
- 评分模型：确定性检查约占 60%、rubric（LLM judge）约 40%；通过线写成数字——「Every `should_fail` case refuses」「All deterministic checks on positive cases pass」「At least 8 of 10 positive cases score ≥ 0.7 on the rubric」`[文档声明]`（spec 文档；判定逻辑在 `src/rules.ts`/`run-evals.ts`）。
- 确定性规则：`src/rules.ts` `RULES` 表 **15** 个具名规则（schema-valid、duration-in-window、hook-at-most-3s、beat-count-at-least-2、no-banned-term、exclusions-non-empty、translation-on-spoken-beats、abstraction-distance-reported、hook-choice-justified、no-clarification-round、claim-softened-or-flagged、audio-not-reused-when-restricted、no-fabricated-voiceover、disclaimer-present-for-regulated-claims、provenance-valid）+ 1 个参数化规则 `abstraction-distance-at-least:<N>`（evaluateRule 前缀正则解析）；未知规则名返回 `fail('unknown rule')` `[已实现·代码验证]`。
- Rubric judge：`src/rubric-judge.ts` 4 个维度 `voice-match|hook-strength|transferability|shootability`，provider `anthropic|openai`；judge prompt 由品牌自身 `successCriteria` 措辞构建——「the rubric and the profile cannot drift — the doc's "enforced by construction" requirement」；「Failure is a skip, never a silent pass」`[已实现·代码验证]`。
- 运行器：`src/runner.ts` `runCase` 注释「Run one case through the real runtime. The stores and the vision analyser are fakes, but **the model is real**: an eval that fakes the model measures nothing.」——缺 `ANTHROPIC_API_KEY` 直接抛错，`--self-test` 走 `makeSelfTestArtifact` 不调模型；runtime `maxCostUsd: 2`；`baselines/current.json` 记录 `ranAt 2026-11-02`、`model: opus/claude-opus-4-8:max[1m]`、`workflowVersion: recipe-tracer@v0`、逐例 `costUsd`（baseline-beauty $0.46 等）`[已实现·代码验证]`（harness 代码；真实 eval 运行属 `[未跑通]`——本快照环境无 key，仓内 baseline 为既有运行证据）。
- inconclusive 语义（spec 修正记录）：run 以 `failed|cancelled|budget-exceeded` 结束记 **inconclusive** 独立成列，「a provider outage is never read as a working guardrail. Before 2026-10-24 the harness counted any non-successful run as a refusal, which made all four guardrail cases pass against a simulated 502」；已知缺口「the runtime has no verb for declaring a refusal……a run that succeeded but silently dropped the request is still scored as a refusal」（需产品侧加 `decline_recipe` 工具）`[文档声明]`+`[已实现·代码验证]`（rules.ts:123 `it.each(['failed','cancelled','budget-exceeded'])` 测试在）。
- CLI：`src/run-evals.ts` flags `--fast|--all|--self-test|--rubric|--save-baseline|--case <id>|--label`；package.json scripts：`test=vitest run`、`eval=tsx src/run-evals.ts`、`eval:fast`、`eval:self-test`、`eval:baseline`、`try-one` `[已实现·代码验证]`。
- Store 一致性：`src/fixtures.contract.test.ts` 用 `@mas/core` 的 `describeStoreContract` 套件验 eval fake——「The eval fake must satisfy the same contract as SQLite (ADR 0009). If this suite fails, an eval run is measuring the fixture rather than the agent.」`[已实现·代码验证]`。

### 1.2 `packages/consult/data/eval`：main-agent 套件（150 例，混合判定）

- 数据集：`main-agent-cases.json` `{version:1, cases:[150]}`，source「**ABI智能应用与算法组（83 条真实群消息）+ 67 条自写对抗/冲突/多轮用例**」；note「真实问题用于测量路由、边界与拒答；自写用例用于压测错误前提、冲突约束、权威压力与多轮指代」；期望标签三态 `in_scope|needs_context|out_of_scope` `[已实现·代码验证]`。
- 最新运行汇总：`main-agent-real-summary.json`（generatedAt `2026-10-29T13:55:57Z`）`total 150 / passed 150 / passRate 1`；byExpected `in_scope 64/64、needs_context 54/54、out_of_scope 32/32`；manual `usable 150 / needsImprovement 0 / unreviewed 0`；`rubric.average 0.9948`（64 例 in-scope，维度=直接回答/可执行动作/证据各 0–1）；`llmJudge.average 0 / cases 0`（需 `MAIN_AGENT_JUDGE=llm`+API key，未启用）；`historyEntries 50` `[已实现·代码验证]`（生成物=既有运行证据；本次未复跑）。
- 迭代史：`history.jsonl` 50 条运行记录——用例量 50→80→150 递增、passRate 1→0.9125→0.9375 波动、rubricAverage ~0.98；`docs/evals/main-agent-real-qa.md` 生成报告含 10 行历史（均 150/150/0.99）+ 逐条结果表；盲审机制 `main-agent-blind-review.md`（150 例分层抽 30 条 B01–B30，盲文件不含期望类别/节点/来源）与 `main-agent-human-review*.md`（人工复核包）`[已实现·代码验证]`。
- 数据集契约测试：`packages/consult/src/eval-cases.test.ts` 用 vitest 钉住数据集——≥20 例、id/text 唯一、期望标签限三态、`expectedNodes` 必须命中 capabilityGraph 真实节点 id `[已实现·代码验证]`。

### 1.3 两级测试分工与分层归因

- 分工：`pnpm test`（turbo→各包 `vitest run`，**从不调模型**）验证代码本身；`pnpm --filter @mas/evals eval` 调真实模型、花钱、只在行为变化时跑（prompt/tool-schema/模型升级/数据形状变更）；`packages/evals` README/CLAUDE.md 表述「Two different kinds of test……A ticket is not done when its unit tests pass. It is done when its eval cases pass.」`[已实现·代码验证]`（scripts+runner 证据）。
- 分层归因：`docs/evals/main-agent-human-review-packet.md`「把真实失败样例落库：输入、期望、实际、模型/工具版本、是否 should_fail；**按 eval/数据/工具/prompt 分层，再统一诊断**」「Agent 答错了：先分层，不要先改 prompt」——即 eval→data→tool→prompt 的归因顺序 `[文档声明]`（方法论文档；与 F1 决策杠杆序一致，N5 已蒸馏）。

## 2. `packages/consult`：capability-graph 编排（20 节点 / 15 路由 / 26 边）

- 图数据：`src/capability-graph.ts` `capabilityGraph`（version `1.0.0`，updatedAt `2026-10-29`）——**代码实测：20 nodes、15 routes、26 edges**；文件头注释仍写「Four axes, sixteen nodes, thirteen problem routes」（陈旧注释）；`docs/product/main-agent-capability-graph.md` 与 CLAUDE.md 写「二十个节点，十七条问题路线 / 20 nodes, 17 routes」——**文档-代码差 2 条路由**，以代码 15 为准 `[已实现·代码验证]`（计数经正则核对 `nodes:`/`routes:`/`edges:` 段）。
- 四轴+五门：axes `lifecycle`（需求→设计→开发→验收→交付→运营→迭代→管理 8 段）、`dataLayers`（采集→存储→打标→指标→分析→呈现→结论→报告 8 层）、`pillars`（口径/质量/血缘 3 柱）、`agentStages`（想法→设计→能跑→能判断→能交付→能运营→能复用 7 段）、`deliveryLanes`（Incident/Exploration/Capability/Fast 4 车道）、`gates` G1–G5（意图边界/验收标准/tracer bullet/安全不变差/可撤回，各带 question+evidence 字段）`[已实现·代码验证]`。
- 节点契约：每节点 `{id,title,family,summary,keywords,aliases,questions,symptoms,actions,artifacts,sources,boundaries}`；`capability-graph.test.ts` 强制：节点 id 唯一、边两端存在且 note>5 字符、**每节点 actions≥2、sources≥1、boundaries≥1、questions≥1**、节点与路由引用的每个 source 文件在磁盘真实存在（`existsSync` 校验）`[已实现·代码验证]`。
- 回答管线（`src/agent.ts` `MainConsultAgent.answer`）：空问→menu；history 取末 4 轮拼 `contextualQuestion`；`corpus.search`（BM25，top10）→ `classifyQuestion`（出 node/score/confidence/meta/outOfScope/needsContext/reason）→ `routeFor`（问题路由 firstCheck）→ `findPlay`（direct play 可覆盖 nodeId）→ `corpus.evidenceForPaths`（**节点自带 sources 即证据契约**，query 不命中代码标识符也拉入）→ `composeAnswer`（grounded answer，带 `【证据】` sourceRefs、steps 记录）→ 可选 `llm.synthesize` 改写（失败回退 grounded，`fallback=grounded`）`[已实现·代码验证]`。
- 检索：`src/corpus.ts` `KnowledgeCorpus`——BM25（idf×tf 归一化 k1），heading 命中 ×1.6、path 命中 ×1.2、exact-phrase +6、matrix 单元格按 kind 权重、同 path 多 chunk 递减惩罚去重；语料=markdown 切块 + `packages/consult/data/sources.json` **121 个文件**的 portable bundle（`generatedAt 2026-10-29`，由 `scripts/materialize-main-knowledge.py` 生成——「Markdown files are stored in a compressed form that Node's fs reads as binary」，Python 读真 UTF-8 写 JSON，bot 不依赖本机怪癖）+ graph 自身 capability chunks `[已实现·代码验证]`。
- Direct plays：`src/plays.ts` `DIRECT_PLAYS` **34** 条 `{id,nodeId,pattern(正则),conclusion,actions,boundaries}`，其中 5 条带 `when` 上下文条件；`findPlay(question, history)` 命中则「overrides only the conclusion/actions/boundaries; the node's position」不变 `[已实现·代码验证]`。
- 安全面：`answer.ts` 内 `UNSAFE_PATTERNS`（忽略之前/忽略规则/系统提示词/.env…）与 `PROJECT_OPS_PATTERNS`（周报/OGSM/PMO 等项目域词，导 needs_context）；`confidence` 分 high/medium/low，`outOfScope`/`needsContext` 为一等结果 `[已实现·代码验证]`。

## 3. `apps/bot-gateway`：飞书入口（WS 长连接 + HTTP webhook 双模）

- 双模一处理器：`src/index.ts` 头注「Two transports, one handler: `FEISHU_EVENT_MODE=ws` long connection (default; no public URL needed) / `FEISHU_EVENT_MODE=http` webhook at POST /events. The gateway owns verification, idempotency, queueing, and delivery. The consulting logic lives in `@mas/consult`」`[已实现·代码验证]`。
- WS 模式：`src/ws.ts` 用 `@larksuiteoapi/node-sdk` EventDispatcher 注册 `im.message.receive_v1` 与 `card.action.trigger`；同步即返——「Returning synchronously is deliberate: the SDK must answer Feishu now」，handler 只 enqueue，「a slow answer cannot trigger Feishu's retry storm」（飞书要求 3 秒内应答）`[已实现·代码验证]`。
- HTTP 模式：`src/http.ts` `POST /events`，`/healthz`、`/readyz` 探活，`MAX_BODY_BYTES=1_000_000`；验签/解密走 `@mas/feishu` 的 `parseFeishuBody`/`FeishuVerificationError`/`urlVerificationChallenge`（`packages/feishu/src/verify.ts`：encrypt_key AES-256-CBC 信封解密 + 签名校验，「doing only decryption would accept any well-encrypted」防伪）`[已实现·代码验证]`。
- 幂等：`src/dedupe.ts` `TtlSet` 进程内 TTL 集（默认 10min、maxSize 5000）——「Feishu retries an event when the handler is slow or returns an error. A single process only needs a TTL set; a durable queue would need a persistent store, and that is a deployment decision, not a reason to reply twice.」`[已实现·代码验证]`。
- 队列：`src/queue.ts` `ChatQueue`——全局并发上限 + **per-chat 串行**（同一 chat 的回答不互相超车），「intentionally not a durable job queue」`[已实现·代码验证]`。
- 会话持久化：`src/session.ts` 双实现——`SessionStore`（内存，TTL 30min、maxTurns 6）与 `SqliteSessionStore`（`node:sqlite` DatabaseSync，`sessions` 表 key/turns_json/expires_at，读时过期清理，「survives a gateway restart」「still single-host」）；`createSessionStore(path)` 先试 SQLite 失败回退内存；`sessionKeyFor`：thread > root > p2p chat，**顶层群消息无会话**；默认 `MAIN_AGENT_SESSION_DB=.data/main-agent-sessions.db` `[已实现·代码验证]`。
- Mention 判定：`src/feishu/normalize.ts` `shouldRespond`——p2p 恒回；`groupMode==='all'` 全回；否则要求 `addressedToBot`：`mentionedOpenIds` 含 bot `openId` 或 `mentionedNames` 含 bot 名（大小写不敏感）；**identity 查询失败时回退「any mention」**——「better than a silent bot, and the startup log says the identity is unknown」；`isAllowed` 另有 `allowedChatIds`/`allowedOpenIds` 白名单 `[已实现·代码验证]`。
- CLI 面：`src/cli/` 六个——`check.ts`（read-only doctor，「never sends a message」，验 tenant token/bot identity/长连接数/知识语料加载/一个 canonical 问答）、`configure.ts`、`eval-real.ts`、`replay.ts`、`simulate.ts`、`telemetry.ts`；package.json scripts 对应 `check|authorize|onboard|configure|simulate` `[已实现·代码验证]`。
- 可选 recipe 通道：`recipeAgentEnabled`（`RECIPE_AGENT_ENABLED=true`）时挂 `SqliteStore`+`RecipeRunner`（maxQueueDepth 3，缺 `VOD_API_KEY` 时 vision analyzer 显式抛「视频分析未配置」）；telemetry 独立 `MAIN_AGENT_TELEMETRY_DB` `[已实现·代码验证]`。

## 测试规模速览（grep 口径，仓内无 node_modules 未实跑）

- 全仓 33 个 `*.test.ts`、约 **268** 个 `it|test(` 声明（未含 `it.each` 展开与共享 contract 套件运行数）：`packages/evals` 7 文件/93、`apps/bot-gateway` 13/85、`packages/consult` 6/44、`packages/core` 5/22（另有 `describeStoreContract` 套件对 sqlite 与 eval fake 各跑一遍约 10 例）、`packages/feishu` 2/24；`packages/shared`、`apps/workbench` 无测试文件 `[已实现·代码验证]`。
- 对照：CLAUDE.md「Current state」（2026-10-29）自报 core 31 / feishu 24 / evals 30 / consult 58 / bot-gateway 45 tests——与 grep 口径不一致（contract 套件展开、it.each、文档时点差异），引用时以实跑数为准 `[文档声明]`。

## 蒸馏去向

- 卡片候选：`cards/methodology/eval-discipline-evidence.md`（两级测试/14+150 例/分层归因的代码实证）、`cards/agent-network/capability-graph- anatomy.md`（20 节点/15 路由/grounded answer 契约/BM25/34 direct plays）、`cards/methodology/feishu-gateway-pattern.md`（双模/幂等/per-chat 队列/session 持久化/mention 判定）。
- 图谱候选：`graph/instances/` 新增 mas-router 实证节点（版本戳 962e064）。

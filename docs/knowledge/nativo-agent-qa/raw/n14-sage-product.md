---
title: Sage 产品快照（Electron AgenticOS 代码级取证）
doc_type: knowledge
module: nativo-agent-qa
topic: raw-snapshot
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# N14 · Sage 产品快照（产品仓 `/Users/pray/project/Sage_hub/Sage`，只读取证）

来源：Sage 产品仓 `apps/sage-shell/`（Electron 壳 + Cordis Host）、`assets/experts/`、`docs/adr/`、`packaging-sage/product.json`、`scripts/gates/`、`vendor/*.pin`。取证时仓 HEAD `48eeea1`（2026-11-30）；本快照调研口径日期 2026-11-28。

**分层标注约定**（每条事实后缀）：
- `[已实现·代码验证]`——本次在源码/生成物/门禁脚本中直接读到，可复核。
- `[文档声明·未实施]`——ADR/规格/票据已 accepted 但代码未落地，或运行期如实报不可用。
- `[draft·未签认]`——文件自标 draft/pending，未经 owner 签认，不产生运行时授权。

## 产品定位与版本戳

- 定位：`README.md` 首句「Sage 是面向跨境电商经营的桌面 AgenticOS」；产品壳 `apps/sage-shell/`（package.json `productName: "Sage"`，version `0.1.11`，description「Sage 自有 Electron 薄壳：用 npm 上的 harness 运行时启动 cordis host，脱离 dsh-desktop fork」）`[已实现·代码验证]`。
- 运行时基座：seed `apps/sage-shell/seed/package.json` 全部 `@deepseek-ai/dsh*` 精确钉 `0.2.2-rc.5`，`@deepseek-ai/cordis` `4.1.0`（ADR-0525「壳与 seed 全部 @deepseek-ai/dsh* 统一钉 0.2.2-rc.5」）`[已实现·代码验证]`。
- 已装内测版：`packaging-sage/product.json` `version 0.2.2 / build "1" / arm64 / distribution internal / trialBuild false`，签名 `developer-id`（Developer ID Application: Shenzhen Zhongmiao Zhimen Technology，hardenedRuntime true，appSandbox false，**notarized false**），Electron `43.3.0`；DMG `Sage-0.2.2-internal-arm64.dmg` `[已实现·代码验证]`。
- 参照系 pin：`vendor/dsh-desktop.pin` upstream `anywhere-labs/dsh-desktop` tag `v2.0.10`（sha `697e7d78`），harness-submodule `b830ec95` 标 `read-only-ref`（ADR-0008：运行时=seed npm 精确版本，参照检出不参与构建）；`vendor/sanbao-prototype.pin` upstream `zjgulai/sanbao_ui` sha `38d57f1f`（2026-10-28 收纳副本）`[已实现·代码验证]`。

## 三层架构与数据边界

- 三层：Electron **main**（`src/main/`，含 authority/matter/session/knowledge/inbox/extensions/settings 等域）→ **renderer**（`src/product/app/desktop/`）→ **Cordis Host 子进程**（`src/host/index.ts`：「Plain-Node child process: boots the profile and carries API plus SPA assets over framed pipes」，经 `SHELL_REQUEST_PIPE_FD`/`SHELL_RESPONSE_PIPE_FD` 帧管道 + `BRIDGE_ENDPOINTS`（protocol.ts:234-391，**51** 个 read/interactive/write/stream 端点如 `session/prompt`、`session/approve`、`mcp/tools`、`commands/execute`）与 main 通信）`[已实现·代码验证]`。
- renderer 取数唯一入口：`dsh-app://` 自定义 scheme → `protocol.handle(SCHEME)` → `isSageServicePath` 判定；`route-skeleton.ts:191` 注释钉死「every /.sage/* pathname is terminated by the main-owned app service (single owner)」（WT-02D.1）。renderer 侧 `fetch('/.sage/…')` 相对路径直取（如 `lifecycle-actions.ts` 的 `/.sage/knowledge/detail`、`/.sage/acceptance/decide`、`/.sage/extensions/mcp`）`[已实现·代码验证]`。
- 路由合同规模：`src/appservice/route-skeleton.ts` 恰有 **94 个** `const SAGE_*_PATH` 路径常量；`route-authority-matrix.json`（schemaVersion 1，sourceCommit `eeff8967`）denominator `expected: 94`，routes 展开为 **106** 条 method×path 记录，每行带 classification/policyProfile/callerBinding/runtimeLevel/currentAuthority 判定；callerBindings.CB1 当前 `partial` `[已实现·代码验证]`。
- 数据全在本机：`resolveSagePaths` 默认根 `~/Library/Application Support/Sage`（`SAGE_ROOT` 环境变量可覆盖，须绝对路径且不得等于/包含/位于 legacy `~/.dsh` 内，违例拒绝启动）；子目录 `electron/`、`harness/`（Harness 子进程唯一收到的 `DSH_HOME`）、`profiles/.sage-generations`（不可变世代 + `profile-current.json` 原子指针）、`drafts/` 等；profile 世代 receipt-sealed（`cordis.patch.yml` 一字节漂移即 hash 失配），用户层写入只进 `cordis.local.patch.yml`/`cordis.settings.patch.yml` 等根级文件 `[已实现·代码验证]`。
- 身份：OIDC/Logto 自建 IdP。ADR-0541 D1「自建 Logto 是唯一身份提供方……Issuer 固定为 `https://auth.sagegogo.com/oidc`。官网是 confidential Web client，App 是 Native public client + PKCE。不使用 Logto Cloud」，禁第二 IdP/第二用户池；desktop 侧 `SAGE_OIDC_*` 环境变量解析（issuer/resource/redirect/clientId/scopes，缺失即 fail-closed），packaged 读 resources `oidc-config.json`；生产 Logto 已部署（G6 note 2026-11-26：DNS→`81.68.192.59`、Let's Encrypt 至 2027-02-24、discovery issuer 一致、核心 `127.0.0.1:3201`/管理台 `:3202` 仅本机、nginx 443 公网）`[已实现·代码验证]`（代码+部署记录；desktop 端到端登录属运行证据）。
- billing-accounts：ADR-0542 accepted 2026-11-26「方案与票据已批准，**产品实施未开始**」；D1–D11 裁决本地业务优先、复用 Logto/Django 商务、BYOK 不重复扣模型 Credits、不同登录主体不得接管同一数据根、收件承载审批/验收/待补充事项 `[文档声明·未实施]`。

## 53 席专家体系（registry / preset / 授权三层分离）

- 注册表：`src/product/expert-registry.generated.ts`（由 `scripts/experts/renderer-assets.mjs --write` 生成）`counts: {"managers":3,"agents":50,"total":53}`，每席 `{id, roleKind: MGT|AGT, group, alias, title, mission, personality, avatar, designStatus:'design_only'}`；文件头自标「Catalogue content only; no runtime identities, grants or executable Presets.」`[已实现·代码验证]`。
- 组成：3 MGT（MGT-001 天时/CEO、MGT-002 地利/CGO、MGT-003 人和/CGOv）+ 50 AGT，分 8 业务组：经营与组织（AGT-001~005）、产品与创新（006~013）、供应与履约（014~020）、渠道经营（021~028）、品牌与增长（029~035）、服务与体验（036~039）、财务与合规（040~044）、数据与AI运行（045~050）；每席另有中文双字 alias（衡远/枢衡/立言…）`[已实现·代码验证]`。
- 上游投影：`assets/experts/expert-registry.json` `sourceProject: "AI组织变革（仓库外设计资产；本文件为只读投影，不承载生产授权）"`，`source_revision b54ff262`，`source_snapshot.files` 215 个文件带 sha256；`scripts/experts/build-expert-registry.mjs`（EP-0，ADR-0341 D3/D6、ADR-0431 CR-SB-004）把语义字段严格取自上游 catalog，8 席 UI-kit 文案改写只落 `display_*` 字段、绝不进 persona/preset/prompt `[已实现·代码验证]`。
- preset 生成：`config/sage-expert-presets.patch.yml`（6523 行）由 `scripts/experts/build-expert-presets.mjs`（A09/ADR-0493 D20）生成，文件头「Rows are emitted only for experts named in assets/experts/runtime-authorization.json. The plugin list is the pinned dsh-web-app standard preset; only the persona prefix differs.」——实测 **53** 个 `id: preset-<seat>` 行、53 个 `name: '@deepseek-ai/dsh-agent-preset'`；每 preset 插件清单逐字复制 pinned standard preset，仅 `dsh-persona` 的 `prefix` 换成岗位人格行（例：「你是「衡远」，岗位是「经营目标与资源统筹」。将经营目标拆解为业务优先级与资源需求……工作原则：每个优先级都必须说明放弃了什么」）；生成器还含 `RETIRED_PLUGIN_ROWS` 处理 0.2.2-rc.5 对上游 preset 的行退役 `[已实现·代码验证]`。
- 运行授权分层：`assets/experts/runtime-authorization.json`（schema `sage.expert-runtime-authorization.v1`，`decidedAt 2026-11-18`、`decidedBy owner`、`decisionRef ADR-0493 D20`）purpose「以下专家可以以自身身份（agent preset）在本机发起会话……与 expert-registry.json 的设计态投影分家——后者的文件头明确写着它不承载生产授权」；experts 列表恰 53 项 `[已实现·代码验证]`（owner 签认的本机运行事实；「本机」边界=非生产/非多租户）。
- preset 推断与校验：`session-channel.ts:440` `inferredPreset = input.agentPreset ?? input.text.match(/(?:推荐挂载专属技能包 \[|\[\s*@(?:preset|expert):)([a-z0-9-]+)\]/iu)?.[1]`——支持 `input.agentPreset` 显式传入或消息文本 `[@preset:agt-xxx]`/`[@expert:xxx]`/`推荐挂载专属技能包 [xxx]` 三种来源；`:444-451` 对 live roster（`readRuntimeEffective` → `capability.agentPresets`）校验，未知 preset 拒 `expert-preset-unknown`、已知但激活失败拒 `expert-preset-broken`，注释「Without this the host starts a session whose preset silently fails or falls back, and the user reads that as "the expert ran"」；`:452` 剥掉标记文本后 `ensureSession` + `applyRoutingChain` `[已实现·代码验证]`。
- 四态徽标：`expert-runtime-state.ts` `ExpertRuntimeState = 'runnable'|'catalog-only'|'preset-unavailable'|'unverified'`（中文标签 可运行/仅目录/预设未启用/未核验）；判定逻辑：无 preset 行→catalog-only（结构性）；roster 未观测→unverified（「never claim runnable on an unobserved roster」）；行在但未 enabled→preset-unavailable；enabled→runnable；presetId 来自生成物 `EXPERT_PRESET_BUNDLES`（`expert-skill-bundles.ts`，由 `build-skill-bundles.mjs` 从 `skill-map.json`+`role-assignments.json` 生成，每席带 `coreSkills` 清单）`[已实现·代码验证]`。
- 席位运行注册表：`assets/experts/pilot/seat-runtime-registry.json` `status: "draft_pending_owner_signoff"`、`version 1.0.0-draft`、`artifact_kind: sanbao_seat_registry_not_runtime_configuration`；frozen_decisions「53 = 50 AGT + 3 MGT, addressable seats, not concurrent processes」「fixed directory: no merge / no retire / no new seat」「MGT are T4 decision-rights rules, never agent sessions」「human_owner_ref sits in layer_0, not a seat」；tier T0–T4 定义 + tier_count T0=7/T1=5/T2=22/T3=16/T4=3、plane_count 经营管理5/业务运营35/独立控制5/数据与Agent平台5/决策权平面3；pilot `FLOW-02 × SCN-002`（manual_override，AGT-008 Lead + AGT-005 独立保障两 session，authorization_ref `.codex/sanbao-pilot-authorization-flow02-scn002-20261104.md`）；单席 `admission_status: "UNVERIFIED"`、`production_authorized: false`、`human_owner_ref: "PENDING"` `[draft·未签认]`。

## Playbook（⚠️ 与 KB「Role Playbook」同名不同物，必须消歧）

- **Sage Playbook = 用户编排的自动化剧本**（ADR-0441/B6）：`playbook-store.ts` 头注「A Playbook owns only what the author approved: name, ordered steps, provenance……Nothing here schedules anything」；步骤字段 `{ordinal, instruction, expertRef, dependsOn?, role?: 'executor'|'verifier'}`，`dependsOn` 必须指向更小 ordinal（DAG，缺省退化为顺序 `[ordinal-1]`）；规模上限 MAX_NAME=100/MAX_STEPS=64/MAX_INSTRUCTION=4000/MAX_PLAYBOOKS=256/MAX_RUNS=512；`savedFrom: 'delivery'|'orchestration'`；存储 `playbooks/playbooks.json`+`runs.json`（0600 原子写，损坏文件 fail-closed 为 `playbook-store-corrupt` 拒写）`[已实现·代码验证]`。
- 运行状态机：run 步骤态 `unrun|running|succeeded|failed|skipped`；wave 调度——依赖全 succeeded 才进 ready 波；依赖 failed/skipped 传播为 `skipped`（reason `previous-step-failed`）；**A26 Independent Verifier Guard**：verifier 步与上游 executor 同 `expertRef` 直接 `failed: verifier-same-as-executor` `[已实现·代码验证]`。
- 步骤执行接线（`main-playbook-wiring.ts`）：`executeStep` = `sessionChannel.send`，matterRef 形如 `playbook:<playbookRef>:<runRef>:step-<ordinal>`，文本模板 `[@preset:<expertId>] 【Playbook 步骤 N】instruction <playbook_handoff_envelope>…`；**ADR-0493 D12 完成判定**：「`send` only returns an ack, so a step is `succeeded` only after a new `turn/end` with a non-empty reply」——先读 `lastTurnEndEdge` 基线，轮询 `readStatus`（默认 600s 超时/500ms 间隔）等**新边**+`lastTurnEnd==='completed'`+非空回复，否则具名失败（`turn-<kind>`/`turn-empty-reply`/`turn-timeout`/`completion-unobservable`）；`deferred`→`step-deferred`；verifier 回复含 `[VERIFIER_REJECT]`→`verifier-rejected`；`validateExpertRef` 校验 EXPERT_REGISTRY（id 或 alias）+自定义 expert 目录（`readExpertDirectory`，USR- 用户自建专家）`[已实现·代码验证]`。
- **消歧**：KB 侧 `06-playbooks/role-playbooks/AGT-xxx.md` 的 Role Playbook 是「岗位十节契约」（使命/人格灵魂/触发输入边界/六步执行/产物合同/协同方法/Skills工具记忆/评估晋级/DSH映射/验收清单，见 n11）；Sage 仓内的 Playbook 是运行时可执行的用户剧本存储，两者只有名字相同——Sage 侧专家「技能/Playbook 治理」语义另见 AGT-048 积知与 `assets/experts/skill-map.json` `[已实现·代码验证]`。

## 扩展与 MCP 连接器

- 统一入口：`/.sage/extensions`（GET 读）+ `/.sage/extensions/catalog`、`/.sage/extensions/install`（T17/ADR-0486 写语法；Wave M3/ADR-0533 两阶段市场安装与多源管理）、`/.sage/extensions/mcp`（T6 写语法）、`/.sage/extensions/skill-source-pick`；四类 `plugins/skills/connectors/agents`——plugins 读 `cordis.local.patch.yml`，其余三类读 `$SAGE_ROOT/extensions/{category}.json` `[已实现·代码验证]`。
- 系统行隔离（PM01/ADR-0531）：`RESERVED_SYSTEM_PATCH_IDS`（sandbox-policy、tool-agent-team、session-query-sqlite、worktree、tool-worktree）+ `mcp-client-*` 前缀永不进入用户插件列表、不被用户写覆盖 `[已实现·代码验证]`。
- MCP 持久化（`main/extensions/mcp.ts`，Ticket T6）：一台保存的 server = `cordis.local.patch.yml` 里恰好一行 `{insert:[{id:'mcp-client-<serverName>', name:'@deepseek-ai/dsh-mcp-client', config}]}`，下次启动 host 合并即挂载（HMR 关闭，会话中不热挂载）；serverName 形状 `^[A-Za-z0-9_-]{1,32}$`、上限 **16** 台、重名 `mcp-name-taken`、超限 `mcp-limit-reached`；transport 支持 `stdio` 与 `streamable-http`；stdio 的 command/args 在保存时经 `wrapStdioConfig` 包 Seatbelt：`sandbox-exec -p <profile> -- …`（BR-64；profile 复用 BR-63 生成器，read-deny 根=canonical Sage 数据根，writable=cwd(须为目录)+/tmp+tmpdir 且剔除受保护根，退化则只剩临时目录）`[已实现·代码验证]`。
- MCP 状态三态+如实上报：`saved`（行已持久、下次启动挂载）/`mounted`（live registry 在 `mcp__<serverName>__*` 命名空间有工具）/`saved-no-tools`（行在但无工具，server 挂或列举失败）/`unavailable`（patch 或 bridge 读不到，带 code）；状态由 `mcp/tools` bridge 实报 `ctx.tools.schemas()`（与模型可见列表同源，「registered」与「model-visible」不可能不一致）；执行授权不属本 store——`mcp__*` 工具走组合标准 `tools/execute` 审批瀑布（policy `ask`），「the catalog says so verbatim rather than implying a separate MCP grant exists」；写路径串行化 + ADR-0518 remint（patch 是 sealed-generation 输入，每次写后须让 active generation 重新配对 runtime descriptor）`[已实现·代码验证]`。

## 审批、授权与持久化边界

- 审批瀑布：`host/approval-relay.ts`（Ticket 041/US-197~199）——base `ApprovalService.request()` 经 scoped `approval/request` waterfall 阻塞等答案，relay 以 `prepend:true` 抢在前注册（防 profile 组合的远程 answerer 吞掉问题），只 claim 带 agent.id（=session id）的请求，其余 `next()` 委托；UI 侧答案词表封闭 `DECISIONS=['allowed-once','rejected']`，其余一律 `approval-outcome-invalid`；withdraw/asker abort/teardown 一律结算 `cancelled`（「never a grant」「fail-closed」），`unavailable` 是 service 侧缺 answerer/抛错的兜底 `[已实现·代码验证]`。
- 审计对：base 侧 `approval/asked`…`approval/decided` durable 审计对（relay 注释引述）；bridge 端点 `session/approvals`(read)/`session/approve`(write)/`session/approval-withdraw`(write)，后者 abort asker signal 使等待结算 `cancelled`，「a late answer is discarded — never converted into an approval」`[已实现·代码验证]`。
- 授权账本：`main/authority/approval-grants.ts`（TODO-B03）设备本地账本 `<root>/approvals/grants.v1`（schema `sage.approval-grants.v1`，0600，共享设备密钥，单次原子 rename，MAX_GRANTS=64）；scope 词表 `matter|workspace|file|connector`，但 **`file` 永不注册**（`if (scope.scope === 'file') continue`——等待事实里没有文件引用可匹配，注册等于虚假授权）；`ref` 必须与 matter 自身事实一致（matter→matterRef、workspace→可信默认 workspace root、connector→`mcp__<id>__*` 解析出的 connector id），不匹配的 ref 授权落空；`allowedOnce` 单次即焚（首个覆盖等待即消费）；`expiresAt` 过期与 `revokedAt` 撤销的 grant 永不覆盖；覆盖命中自动以 `via:'grant'` 回答 `allowed-once` `[已实现·代码验证]`。
- lapsed 语义：`session/approvals.ts` `ApprovalReceiptState='accepted'|'effective'|'lapsed'|'unknown'`；「A lapsed wait carries NO readable outcome (its submission is void and needs a fresh…)」，`outcome` 对 lapsed/unknown 恒为 `null`；暂停期间等待在 runtime 已 lapsed、「nothing recorded」——lapsed 不转授权、fail-closed `[已实现·代码验证]`。

## 其他业务面

- Matter 状态机：`domain/business-matter.ts` `BusinessMatterStage='created'|'evidence'|'running'|'clarification'|'artifact-receipt'|'failed-retry'`，`Conclusion='completed'|'stopped'`；事件溯源投影（matter-created/attempt/artifact-recorded/receipt-recorded/matter-stopped…），`artifact-recorded`→artifact-receipt，receipt `accepted`→completed 否则 failed-retry，`enterEvidence` 有 stage 门（running 中不可进 evidence、artifact-receipt 未结 receipt 不可修订）`[已实现·代码验证]`。
- 收件分诊：`main/inbox/` 频道轮询在 Electron main（S047–S053/Q-H3），`source:'file'`（本地 drop 目录，无凭据）与 `source:'platform'`（ADR-0515 scoped `credentials/resolve` seam；**飞书可拉取，企微 `wecom` 恒 `inbox-provider-not-wired`**）；凭据只见名字不见值；指数退避 `intervalSec*2^failures` 封顶 1h（内存态）；(channelId,externalId) 去重；`/.sage/inbox/channels|messages` 路由在册 `[已实现·代码验证]`（企微接线 `[文档声明·未实施]`——如实报 not-wired）。
- 知识/记忆/进化：`memory-store.ts` `$SAGE_ROOT/memory/items.json`+`settings.json`（0600，三类 about-me/recent-projects/lessons，损坏 fail-closed）；`proposal-store.ts`（A16/ADR-0501）lesson 提案账本 `memory/proposals.json`，**提案永不进召回链**（items.json 是唯一被读文件），晋级=人工动作且必须附 A03 回归证据引用；`evolution-verifier.ts`（A25）只读不可变尺守卫（禁触 `scripts/eval/`、`scripts/gates/`、`test/`、`exemptions.json`、`decisions.json`、`route-authority-matrix.json`）+ sha256 reportDigest 重算 + 四载体最小 diff（memory/workspace-rule/skill-md/model-routing）`[已实现·代码验证]`。
- 成果验收：`artifact-versions.ts`（R13+Wave3 F07/ADR-0521）ArtifactRecord.history 版本列表 + 两版本行级 diff（≤120 行 hunk）；`acceptance-store.ts`（R5）`<root>/acceptance/decisions.v1`（0600）——「nothing here is derived from a turn ending」，决定只在用户真做时写、锁定只来自命名版本的 `accepted` 决定、锁定后同 matter 后续决定具名拒绝 `[已实现·代码验证]`。
- 自动化调度：`automation-scheduler.ts`（A08）30s tick、分钟粒度、`executor-not-wired` 诚实边界（无 executor 时 firing 记 `skipped/executor-not-wired`，`previous-run-in-flight` 防重入）；设置页 11 个 leaf 中 4 个有真实源（connection/security/workspace-index/memory），其余 7 个（desktop-pet/data-import/hooks/computer-use/mobile/network/task-monitor）恒 `unavailable`+`provider-not-wired`——「没接线就是没接线，不改写成停用结论」`[已实现·代码验证]`（7 项未接线=代码如实声明，非缺陷）。

## 206 状态矩阵回归守卫与外部输入

- Sanbao 承载面：`main/shell/sanbao-surface.ts`——`sage-sanbao://` 特权 scheme 只读服务 sanbao_ui 静态产物（realpath 穿越防护、GET/HEAD、404 兜底），独立非持久 partition `sage-sanbao`（sandbox+contextIsolation+nodeIntegration:false），sandboxed preload 经 contextBridge 注入 `window.__SANBAO_HOST__`（protocolVersion 1）→ `ipcMain.handle('sanbao-host:call')` 方法白名单；**生产默认 facts 每个方法如实 unavailable（「壳尚未提供该类事实」）——只搭承载与通道，不发明业务事实** `[已实现·代码验证]`。
- 状态矩阵：`scripts/gates/sage-sanbao-state-matrix.mjs`——PIN 钉 `vendor/sanbao-prototype` commit `38d57f1f` + catalog/ledger/stateIds/sourceRows/prototypeRows 五个 sha256；tracked 矩阵 `docs/specs/2026-09-27-sanbao-to-sage-ui-state-map.json` 当前 **237 行**（README/票据仍称「206 状态」——票据记载 10-26→10-28 三批把组级伞行展开成叶，矩阵 206→237 行、required 148→179）；每行 delivery 五维 `ui/applicationService/hostIntegration/electronAcceptance/visualAcceptance`，当前全部收口为 `verified|not-applicable`（ui 133v/104na、appService 122v/115na、hostIntegration 36v/201na、electronAcceptance 133v/104na、visualAcceptance 133v/104na）；prototype 侧 normalizedStatus：host-wired 69 / honest-unwired 61 / entry-verified 2 / not-applicable 105；行内证据注记仍记录若干子范围 pending（如 P13 确认流未装配）`[已实现·代码验证]`。
- 仓外输入：README「Sanbao 原型提供交互输入，**Career 提供经营事项语义**」；`assets/experts/expert-registry.json`「**AI组织变革**（仓库外设计资产；本文件为只读投影，不承载生产授权）」+ seat-runtime-registry `generated_from` 指向 `AI组织变革/docs/05-agents/role-catalog.json`(50)+`04-organization/management/management-catalog.json`(3) `[已实现·代码验证]`（投影关系；两仓语义权威在仓外）。

## 测试与门禁规模

- `apps/sage-shell/test/` 393 个 spec 文件（.ts/.tsx）、约 **3800** 个 `it|test(` 声明（grep 口径，未实跑），vitest + `vitest.electron.config.ts` Electron 探针（如 `sanbao-surface-window.spec.ts` 经 `test/support/sanbao-surface-probe.mjs` 真机验证 `__SANBAO_HOST__` 通道）；`scripts/gates/` 含 adr-agent-records、billing-desktop-reuse-admission、expert-registry-bundles、figma-surface-alignment、sage-sanbao-state-matrix/route-crosscheck 等门禁 `[已实现·代码验证]`。

## 蒸馏去向

- 卡片候选：`cards/methodology/sage-product-surface.md`（三层/路由矩阵/审批账本）、`cards/org-design/expert-seat-runtime.md`（53 席三层分离/preset 生成/四态徽标）、`cards/agent-network/sage-playbook-vs-role-playbook.md`（同名消歧）。
- 图谱候选：`graph/instances/` 新增 sage-product 实例节点（版本戳 0.2.2-rc.5 / product 0.2.2b1 / HEAD 48eeea1）。

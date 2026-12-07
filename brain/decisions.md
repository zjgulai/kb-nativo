# decisions.md — 已拍板的架构与取舍决定

规则：每条 = 问题 + 选择 + 理由 + 日期。推翻旧决定须先与用户确认并在此追加新条目不删旧条。

## MCP 与接口

- [2026-12-05] **工具名保留 `kb_*` 前缀**（非 get_/search_/submit_ 动词族）。
  理由：Sage-MCP-Provider-Kit 明确要求保留已有工具名；改名破坏现有消费者。
  代价已知：Sage 把未知名按写操作分类 → 多一次人工确认，方向保守可接受。
- [2026-12-05] **校验失败走 `isError:true`，零命中走 `isError:false`**。
  实现：`ToolContractError` + `INVALID_ARGUMENT/FORBIDDEN/NOT_FOUND` 前缀，
  SDK 自动转 CallToolResult isError。理由：客户端必须能区分「调用失败」与「知识库未覆盖」。
- [2026-12-05] **显式 `TransportSecuritySettings`**（Host 白名单 + Origin 空表）。
  理由：host=0.0.0.0 时 MCP SDK 不自动启用任何防护（仅回环地址才自动开）——
  不显式配置等于零 DNS-rebinding 防护。
- [2026-12-05] **无 STDIO transport**。理由：标准不要求双传输，公网部署形态只走 HTTP。

## bot 与学习管道

- [2026-11-30] **群非定向消息静默采集 + 附件回执**。群消息只进 learn 队列不回复；
  附件/文档链接给「已收到」回执（报真实抽取状态）。理由：不打扰群聊 vs 用户需要确认信号，
  初版连附件也静默导致用户以为没学。
- [2026-11-30] **「学习一下…」判定为投喂意图**，优先回执 10 分钟内已采集材料；
  防误吞规则：泛名词（资料/书）+ 真疑问句式仍走 QA。理由：投喂句被当问题→零命中澄清卡，
  比没回更误导。
- [2026-11-30] **EXP 草稿卡落在 `kb_root/experience/` 内**，bot 60s 热加载后可引用
  （出处标 draft）。理由：草稿区本意设计——未晋升但可见；移出会失去热加载。
- [2026-12-07] **云文档只抓 docx/wiki**（wiki 先 get_node 解析真实类型，非 docx 记
  unsupported）。sheets/base/slides 明确回「暂不支持」而非抓空。

## 仓库与治理

- [2026-12-07] **仓库 `zjgulai/kb-nativo` 公开**，MIT License，EXP 草稿含群聊原文
  不脱敏（用户明确拍板）。事实：无真实密钥入库；deploy.sh 服务器 IP 公开可见。
- [2026-12-07] **brain/ 工作系统按《Agent 专家指南》建立**；`me.md`/`voice.md`
  （个人画像）省略——用户全局 agent 规则已覆盖，本仓只沉淀项目事实。
- [2026-11-28] **知识库人审门禁**：群聊/附件未审原料不直接进回答层；
  EXP 草稿 → approved → 人工蒸馏为 qa/cards。机器不自动晋升内容。

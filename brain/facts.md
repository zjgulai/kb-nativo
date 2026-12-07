# facts.md — 已核实的项目事实

规则：只写经实测/代码确认的事实，每条标日期；未核实项标「待核实」。

## 部署与基础设施

- [2026-12-07] 生产服务器 `root@81.68.192.59`（腾讯云）。部署：`./deploy/deploy.sh` —— git archive **HEAD** → scp → 服务器侧 docker build → compose up。未提交的代码不会被部署。
- [2026-12-07] 容器：`kb-nativo-workbench`（内网 8011）、`kb-nativo-mcp`（uvicorn :8000）、`kb-nativo-bot`（无端口，飞书 WS 长连接出站）。镜像 tag = `<sha>-<yyyymmdd>`。
- [2026-12-07] nginx：`agent.sagegogo.com/kb/` → workbench；`agent.sagegogo.com/kb/mcp/` → MCP（127.0.0.1:8012）。
- [2026-12-07] 服务器路径：`/opt/kb-nativo`（compose/构建）、`/data/kb-nativo/logs/`（qa-*/fb-*/learn-*/mcp-*/drafter-cron .jsonl）、`/data/kb-nativo/bot.env`、`kb_root` 挂 `/app/docs/knowledge/nativo-agent-qa`。
- [2026-12-07] cron：`30 7 * * * docker exec kb-nativo-bot python -m experience_drafter scan`（每日蒸馏，输出进服务器 experience/ 卷；已记入 deploy.sh 注释防丢失）。

## MCP 服务

- [2026-12-07] Streamable HTTP，协商协议 `2025-06-18`，serverName `kb-nativo`（MCP SDK 1.30.0），合同 v1。5 工具：kb_search/kb_read/kb_graph/kb_health/kb_feedback。
- [2026-12-07] 鉴权：每请求 Bearer，`KB_MCP_TOKENS="name=token,..."`（env，不在仓库）。已发放消费者：sage、dsh。Host/Origin 白名单已启用（公网经域名访问，直连 IP/带 Origin → 拒绝）。
- [2026-12-07] 错误契约：调用失败 → `isError:true` + `INVALID_ARGUMENT:`/`FORBIDDEN:`/`NOT_FOUND:` 前缀；检索零命中 → `isError:false`（领域空结果）。kb_feedback ack 含 schema_version/status。

## 飞书 bot

- [2026-12-07] 应用：主管 `cli_ab8323ddd4f8dce0`（bot open_id `ou_0ccaa2c0711fce6a5a1f8e49365d91eb`）。已生效权限：`im:message.group_msg`（群学习实测已采集）、`docx:document:readonly` + `wiki:wiki:readonly`（2026-12-07 实测可读 wiki 节点 → docx raw_content）。
- [2026-12-07] learn 管道：群消息旁听 + 附件抽取（pdf/docx/xlsx/pptx/html/txt/md/csv/图片，≤10MB）+ 云文档链接（docx/wiki 抓取正文，其余记 unsupported）。群非定向附件有回执；「学习一下…」意图走材料回执而非问答。
- [2026-12-07] 会话记忆：deque maxlen=3 轮；术语映射渲染（DSH→底座运行时）在发送层做，日志存原始文本。

## 代码与仓库

- [2026-12-07] GitHub：`zjgulai/kb-nativo` **public**，main 跟踪 origin/main。本地测试 `PYTHONPATH=src python -m pytest tests/ -q`，当前 246 用例。
- [2026-12-07] 知识库规模：514 chunks（qa 69 / card 401 / glossary 44），图谱 184 节点 / 840 边 / 9 社区。
- [2026-12-07] 本地 `.venv` 会被外部清理；重建 `python -m venv .venv && pip install -r requirements-dev.txt -r requirements.txt`。
- [2026-12-07] `REVIEW-PRECHECK.md` 由 kb_audit 自动重生成，日期戳会随运行更新——非手工改动属正常。

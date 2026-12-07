# projects/kb-nativo.md — 项目主页

- **最后更新**：2026-12-07

## 目标与现状

AI 组织变革项目的知识资产层：514 检索块 + 184n/840e 图谱，经飞书 bot（群问答+学习）、
MCP（Sage 等 Agent 接入）、Web 工作台三个入口消费；反馈飞轮每日蒸馏、人审晋升。
生产已部署，Sage MCP 接入合规修复已上线（详见 docs/MCP-DELIVERY-REPORT.md）。

## 关键路径（排错时先看）

- 问答链路：飞书事件 → `src/kb_bot/bot.py`（分发/回执）→ `retrieval`（BM25+图谱）
- 学习链路：`src/kb_bot/learn.py`（附件/云文档/群消息）→ `learn-*.jsonl` →
  `src/experience_drafter.py`（cron 07:30）→ `experience/EXP-*` → 人审晋升
- MCP 链路：nginx `/kb/mcp/` → `src/kb_mcp/`（auth 中间件 → FastMCP → tools）

## 试过行不通 / 已踩过的坑

- [2026-12-05] `host="0.0.0.0"` + `transport_security=None` → SDK 零防护（仅 loopback 自动启用），必须显式配置
- [2026-12-05] 工作台 fetch 相对路径 `mcp/` 依赖页面 URL 形态 → 用绝对 `/kb/mcp/`
- [2026-11-30] 全 app 级测试必须 `TestClient(app)` 作 context manager（lifespan/task group），否则 RuntimeError
- [2026-11-30] uvicorn 旧进程会按启动目录服务过期静态文件——改前端后先 `lsof -ti :<port> | xargs kill` 再重启验证

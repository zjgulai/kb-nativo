# KB-Nativo MCP Server 接入指南

把知识库暴露为标准 MCP server（streamable-http），任何兼容客户端的 AI Agent
（Sage.app、DeepSeek Harness、Claude Code、Codex 等）都能检索和反馈。

- 端点：`https://agent.sagegogo.com/kb/mcp/`（公网，Bearer token 鉴权）
- serverName：`kb-nativo` → 工具全名 `mcp__kb-nativo__<tool>`
- 传输：streamable-http（POST 承载 JSON-RPC，GET 为 SSE 流；SSE-only 客户端
  走同一端点即可）
- 健康检查：`GET /kb/mcp/healthz`（无鉴权，nginx 透传）

## 工具清单

| 工具 | 风险类别 | 参数 | 说明 |
|---|---|---|---|
| `kb_search` | 只读 | `query` 必填，`kind`(card\|qa\|glossary) 可选，`limit` 默认 5 上限 10 | BM25 检索，返回片段+来源路径+分数 |
| `kb_read` | 只读 | `path` 必填 | 读全文。白名单：`cards/`、`qa/`、根级 `INDEX/SOURCES/COVERAGE/CONFLICTS/QUERY/UPDATING*.md`；拒绝 `experience/`、`graph/`、`raw/`、路径穿越 |
| `kb_graph` | 只读 | `query` 必填 | 实体解析 + 1-2 跳邻域（≤30 边），与飞书 bot 注入同源 |
| `kb_health` | 只读 | — | chunk 分类计数、卡/QA 数、图谱规模、audit 状态 |
| `kb_feedback` | 写入（低风险，追加 fb-*.jsonl 遥测，无业务对象变更） | `query` 必填，`verdict`(up\|down\|comment)，`comment`/`tool_used` 可选 | 写 fb-*.jsonl 喂飞轮，带 consumer 归因 |

工具契约说明：校验类失败（非法路径/越界/白名单/空 query/坏 verdict）
返回 MCP `isError:true` 且消息以稳定错误码开头（`INVALID_ARGUMENT` /
`FORBIDDEN` / `NOT_FOUND`）；域内正常结果（检索零命中、图谱未解析实体）
仍是成功响应。

Agent 使用约定（server instructions 已内置）：先 `kb_search` → `kb_read` 取证 →
引用 source 路径作答；实体关系用 `kb_graph`；库内无据明确说不知道；答完调
`kb_feedback`。只读知识，写知识仍走人审晋升。

## Token 模型

每消费者独立 token，存在服务器 `/data/kb-nativo/mcp.env`：

```
KB_MCP_TOKENS="sage=<48-hex>,dsh=<48-hex>,alice=<48-hex>"
```

- name = 消费方标识，进 `kb_feedback` 日志的 `consumer` 字段（审计归因）
- token = `openssl rand -hex 24` 生成
- 单个泄露：改 mcp.env 删该 name 对 → `docker compose up -d mcp`（或重启容器）
- 全部轮换：重写 mcp.env → 重启 mcp 容器；客户端同步换 token
- 缺省/为空：服务 fail-closed 拒绝启动（不会裸奔）

## Sage.app 接入

底层为 `@deepseek-ai/dsh-mcp-client`，与 DSH 同一 schema。

1. 「扩展 → 连接器 → 添加 MCP」→ JSON 标签页 → 粘贴
   `deploy/mcp/sage-connector.json` 内容 →「预览」自动填名称/地址
2. **切回表单页**，传输类型选 **HTTP**（即 streamable-http；SSE 选项
   保存时会被拒绝），确认名称 `kb-nativo`、地址无误
3. 添加 Header：`Authorization` = `Bearer <sage token>`
   （JSON 导入不携带 headers，必须手工加这一行）
4. 保存 → **重启 Sage**（patch 在下次启动挂载）
5. 验证：对话中应出现 `mcp__kb-nativo__kb_search` 等工具；每次调用过
   `tools/execute` 批准瀑布（Sage 既定行为）

## DeepSeek Harness 接入

1. 服务器下发 dsh token 后，本机 shell：
   `export KB_MCP_TOKEN=<dsh token>`（写进 shell profile 持久化）
2. 把 `deploy/mcp/dsh-cordis.patch.yml` 的 `- insert:` 片段追加进 DSH
   profile/bundle 的 cordis patch（替换 `id` 若与现有冲突）
3. 重启/重载 DSH → 工具以 `mcp__kb-nativo__*` 出现
4. 断线自动重连 ×10；`failOnStartupError: true` 使配置错误立即可见

`!!js` 在加载期求值，token 不落明文进配置文件。备选：`expandTemplates: true`
+ `headers.Authorization: "Bearer ${credential:KB_MCP_TOKEN}"`（走 credential
provider，语义相同）。

## 通用 MCP 客户端

```json
{
  "mcpServers": {
    "kb-nativo": {
      "type": "streamable-http",
      "url": "https://agent.sagegogo.com/kb/mcp/",
      "headers": { "Authorization": "Bearer <token>" }
    }
  }
}
```

Claude Code / Codex 等支持 remote MCP + headers 的客户端同理。

## 验收清单

- [ ] `curl -X POST https://agent.sagegogo.com/kb/mcp/ -d '{}'` → 401
- [ ] 带 token `initialize` → 返回 serverInfo `kb-nativo` + instructions
- [ ] `tools/list` → 5 个工具
- [ ] `tools/call kb_health` → chunks/cards/graph 真实计数
- [ ] Sage 导入后重启 → `mcp__kb-nativo__*` mounted
- [ ] `kb_feedback` 一条 → 服务器 `/data/kb-nativo/logs/fb-*.jsonl` 出现
  `channel:"mcp"` + `consumer` 记录

## 运维备注

- MCP 容器与 bot/workbench 同镜像，compose service 名 `mcp`，
  端口 `127.0.0.1:8012`（仅宿主机回环，公网只走 nginx `/kb/mcp/`）
- nginx：`/kb/mcp/` location 先于 `/kb/` 命中（最长前缀）；
  `limit_req zone=kb_mcp` 需 `/etc/nginx/conf.d/kb-mcp-limit.conf` 提供
  `limit_req_zone`（http 上下文），配置见 `deploy/nginx-kb.fragment`
- `kb_feedback` 与飞书 bot 共用 `fb-*.jsonl`；`experience_drafter scan`
  会把 `channel:"mcp"` 记录按 query 自成聚合桶进飞轮
- MCP 调用不写 qa 日志（防噪声）；访问审计靠 nginx access log + 限流

## 版本声明

| 项 | 值 |
|---|---|
| MCP 协议协商版本 | `2025-06-18`（2026-12-05 公网实测 initialize 返回） |
| 服务版本 | 部署 git SHA（deploy.sh 只发布已提交代码；本次合规修复合入后以新 SHA 为准） |
| 服务合同主版本 | `v1`（5 工具名与字段语义冻结；破坏性变化走 v2 + 迁移说明） |
| MCP SDK | `mcp` Python SDK `1.30.0`（requirements.txt 锁定 `>=1.30,<2`） |
| 已验证 Sage 基线 | **未运行**——Sage 桌面端联调尚未执行 |

## 传输安全边界（2026-12-05 起生效）

- **Host 白名单**:`agent.sagegogo.com`、`127.0.0.1:*`、`localhost:*`、`[::1]:*`、
  `kb-nativo-mcp:8000`；其余 Host → HTTP 421（DNS rebinding 保护）
- **Origin**：任何带 Origin 头的请求 → HTTP 403（本服务无浏览器用例）
- POST 必须 `Content-Type: application/json`（否则 400）
- 客户端报 421/403/400 时先核对该边界；`/healthz` 在鉴权/安全层之前不受影响

## 实测记录（2026-11-30）

公网端点全链路已验证（`initialize` → `mcp-session-id` → `notifications/initialized` → `tools/call kb_search`）：Bearer `sage` token 鉴权通过，`kb_search("八阶段协同协议")` 返回真实命中片段（score ≥20，含来源路径）。带 token 的即贴即用连接器副本在本地 `~/Desktop/kb-nativo-mcp-connector.json`（chmod 600，未入仓）。

调用遥测：每次工具调用记 `mcp-YYYY-MM-DD.jsonl`（consumer/tool/latency_ms/status），与 qa/fb 同卷，供飞轮与用量分析。

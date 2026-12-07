---
name: sage-mcp-onboarding
description: 为消费方开通 kb-nativo MCP 接入并验收。当用户说「给 XX 开 MCP」「接入新客户端」「发个 token」「Sage 连不上知识库」「配置 MCP 连接」、或要生成给同事/Agent 的 MCP 配置与使用提示词时使用。覆盖发令牌 → 服务端生效 → 出配置 → 远端验收全链路。
---

# sage-mcp-onboarding

工作台 `#/mcp` 页（`https://agent.sagegogo.com/kb/#/mcp`）已有现成的连接配置 JSON
与消费方提示词模板（token 为占位符）——**优先让需求方自助复制**，本 skill 负责
令牌签发、服务端生效与验收这些页面做不了的环节。

## 1. 签发令牌（每消费方独立，可单独撤销）

```bash
# 本地生成 48-hex token
TOKEN=$(openssl rand -hex 24)
# 服务器追加到 /data/kb-nativo/mcp.env 的 KB_MCP_TOKENS（格式 name=token 逗号分隔）
ssh -i <key> root@81.68.192.59 \
  'grep KB_MCP_TOKENS /data/kb-nativo/mcp.env'
# 改为 KB_MCP_TOKENS="sage=<旧>,dsh=<旧>,<新name>=$TOKEN" 后：
ssh -i <key> root@81.68.192.59 \
  'cd /opt/kb-nativo && docker compose up -d mcp'
```

- `name` = 消费方标识，进 `mcp-*.jsonl` 与 `fb-*.jsonl` 的 `consumer` 字段（审计归因）。
- mcp.env 为空/缺失时服务 fail-closed 拒绝启动——不会裸奔。
- 撤销单个消费者：mcp.env 删该 `name=` 对 → `docker compose up -d mcp`。

## 2. 交付给消费方

```
https://agent.sagegogo.com/kb/#/mcp
```

让 TA 在页面上：① 点「连通性自检」确认 401=在线 → ② 复制 mcpServers JSON →
③ 把你私下给的 token 粘进 `Authorization: Bearer <token>` → ④ 复制消费方提示词
注入其 Agent。

- **token 永不进页面/仓库/聊天记录明文区**——私下渠道单独给。
- Sage.app 特有坑（docs/MCP-SETUP.md「Sage.app 接入」节）：JSON 导入**不携带
  headers**，须回表单页手加 `Authorization` 一行；传输类型必须选 **HTTP**
  （选 SSE 保存被拒）；保存后**重启 Sage** 才挂载。

## 3. 远端验收（服务侧可独立做完）

```bash
# 免令牌 → 401（鉴权层存活）
curl -s -o /dev/null -w '%{http_code}' -X POST https://agent.sagegogo.com/kb/mcp/ -d '{}'
# 带新 token initialize → protocolVersion 2025-06-18 + serverInfo kb-nativo
curl -s -X POST https://agent.sagegogo.com/kb/mcp/ \
  -H "Authorization: Bearer $TOKEN" -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"probe","version":"0"}}}'
# 会话内 tools/list = 5 工具；tools/call kb_health → 真实计数
```

- 客户端调用发生后：`ssh ... 'tail /data/kb-nativo/logs/mcp-*.jsonl'` 应出现
  `{"consumer":"<新name>","tool":"kb_*"}`——链路通的最终证据。
- 约定消费方验证提问：「八阶段协同协议是什么」→ 应答带 `qa/` 或 `cards/` 出处。

## 4. 报错速查（先核对边界再怀疑代码）

| 现象 | 原因 |
|---|---|
| 401 | token 错/漏 Bearer 前缀；mcp.env 未生效（忘了 up -d mcp） |
| 421 | Host 头不在白名单——必须走 `agent.sagegogo.com` 域名，直连 IP 被拒 |
| 403 | 带了 Origin 头（浏览器/跨域请求），本服务无浏览器用例 |
| 400 | POST Content-Type 非 application/json |
| `isError:true` + `INVALID_ARGUMENT/FORBIDDEN/NOT_FOUND:` | 调用参数问题，按错误码修正，≠服务故障 |
| Sage 看不到工具 | 没重启 Sage / headers 没手加 / 传输选了 SSE |

## 踩坑记录

- [2026-12-07] 工作台公网无鉴权——提示词模板里 token 只能是占位符，
  真令牌私下发；曾经把含真 token 的连接器官司放桌面 chmod 600，不入仓。
- [2026-12-05] Host/Origin 校验上线后，一切「换个域名/IP 访问」的客户端都会
  421/403，排错先问对方走的什么地址。
- 契约版本 v1（5 工具名+字段冻结）；协议协商 `2025-06-18`；SDK `mcp>=1.30,<2`。

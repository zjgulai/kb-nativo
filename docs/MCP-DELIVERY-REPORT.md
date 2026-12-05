# KB-Nativo MCP 服务交付报告

按 `Sage-MCP-Provider-Kit/06-delivery-report-template.md` 填写。日期：2026-12-05。
状态词：`已实现未验证 / 已验证 / 失败 / 未运行 / 不适用及理由`。
证据分三类标注：**[公网]** 现部署版本实测；**[本地]** 本次修复后本地验证；**[静态]** 代码/配置核对。

## 1. 交付结论

- 项目与服务名称：**kb-nativo**（KB-Nativo 知识库 MCP 服务，仓库 `Sage_hub/kb-nativo`）
- 维护负责人：pray（本项目）
- 工作类型：**优化已有服务**
- 结论：**服务端已完成，可进入 Sage 联调**。Sage 桌面验收未运行。
- 当前阻断项：服务端无。部署与 Sage 桌面联调待执行（见 §9）。
- 未运行项与原因：
  - C05 Sage 桌面「保存→重启→实际调用」：无 Sage 实机会话，标未运行，不代替验收
  - C25 生产令牌实际撤销：未在生产做破坏性验证，本地等价验证通过
  - C06/C08/C13–C21/C23–C24/C26：不适用（理由见 §7）
- 本次未实施范围：STDIO 传输（标准不要求双实现）；写工具族与长任务（本服务无该业务需求）；MCP OAuth（首版静态 Header，标准 §4.2 不宣称支持）

## 2. 版本和环境

| 项目 | 实际值 |
| --- | --- |
| 代码提交或工作树状态 | 基线 `9fbc742`；本次修复在工作树未提交（资料包规则：未获独立授权不提交不部署） |
| 服务版本、合同主版本 | 服务版本 = 部署 git SHA；合同主版本 **v1**（本次无工具名/字段语义破坏） |
| SDK 与锁定版本 | `mcp` Python SDK **1.30.0**（`requirements.txt`: `mcp>=1.30,<2`） |
| 实际协商的 MCP 协议版本 | **`2025-06-18`**（公网实测 initialize 响应，2026-12-05） |
| 传输与支持平台 | Streamable HTTP 单端点；Linux 容器（Docker，python:3.12-slim） |
| 发布物来源或摘要 | `deploy/deploy.sh` → `git archive HEAD` → 服务器 `docker build`（同镜像三容器） |
| 测试环境与数据类型 | 本地 pytest（真实 KB 内容 + tmp_path 合成日志目录）；公网生产端点只读探测 |
| 实际 Sage 构建与运行环境 | **未运行**——Sage 桌面联调未执行 |

## 3. Sage 添加输入

### 公共字段

- `serverName`：`kb-nativo`（9 字符，含连字符，合规）
- `displayName`：`Nativo 组织知识库`（表单可改）
- `transport`：`streamable-http`
- 是否真实知识服务：**是**。本服务即知识检索服务，`autoCreateKnowledgeBase` 可按需开启（非伪装登记）
- 预期工具名清单：`kb_search`、`kb_read`、`kb_graph`、`kb_health`、`kb_feedback`（5 项，`tools/list` 实测逐项相等）

### 远程输入

- MCP 端点：`https://agent.sagegogo.com/kb/mcp/`（已部署，实测可用）
- Header 名称与格式：`Authorization`，值为完整 `Bearer <成员令牌>`（使用者在密码输入框填写）
- 成员令牌领取、权限申请、有效期、手工轮换与撤销方法：
  - 领取：向服务方索取成员 token（服务端 `openssl rand -hex 24` 生成，登记在 `/data/kb-nativo/mcp.env` 的 `KB_MCP_TOKENS` 中 `name=token` 一对）
  - 权限范围：当前为「知识库只读 + 反馈写入」统一范围，按消费者名做审计归因
  - 有效期：静态令牌，无自动过期；离职/泄漏时在 mcp.env 删除对应 `name=` 项并 `docker compose up -d mcp` 即撤销
  - 轮换：生成新 token 替换该成员旧值并重启 mcp 容器，客户端同步更新 Header
- 配置文件：`deploy/mcp/sage-connector.json`（单服务无密钥 JSON，与资料包 `templates/http.template.json` 同构）

### 本地输入

不适用——本服务不提供 STDIO 传输（远程已满足，非双实现）。

## 4. 业务工具与真实实现映射

| 工具名 | 原业务入口：文件/函数/API | 查询或写入及副作用 | 输入/输出合同位置 | 权限与审批 | 状态 |
| --- | --- | --- | --- | --- | --- |
| `kb_search` | `src/kb_mcp/tools.py::kb_search` → `kb_ops.web.service.search`（BM25+mtime 缓存） | 查询，无副作用 | `src/kb_mcp/server.py` FastMCP 签名；输出 markdown 片段 | Bearer token 即授权 | 已验证[本地]+[公网] |
| `kb_read` | `src/kb_mcp/tools.py::kb_read` → 文件读 + 路径白名单 | 查询，无副作用 | 同上；输出 `# path` + 全文 | 白名单路径外一律 `FORBIDDEN` | 已验证[本地]+[公网] |
| `kb_graph` | `src/kb_mcp/tools.py::kb_graph` → `graph_query.GraphIndex` | 查询，无副作用 | 同上；输出实体+邻域文本 | 同 token | 已验证[本地] |
| `kb_health` | `src/kb_mcp/tools.py::kb_health` → `service.stats/health` | 查询，无副作用 | 同上；输出计数文本 | 同 token | 已验证[本地]+[公网] |
| `kb_feedback` | `src/kb_mcp/tools.py::kb_feedback` → append `fb-*.jsonl` | **写入**：低风险遥测追加，无业务对象状态变更，无资金/发送类效果 | 输入 verdict 枚举校验；输出含 `schema_version`/`status` 的 JSON ack | 同 token；属 Sage「写入」风险分类（名非动词前缀，未知名按写入处理——分类正确） | 已验证[本地] |

## 5. 差距与改动

| 要求 | 改前证据 | 本次最小变化 | 文件与位置 | 兼容影响 | 验证结果 |
| --- | --- | --- | --- | --- | --- |
| §5.4 isError+错误码 | 校验失败返回**成功**文本（`"不可读"`/`"仅支持"` 以 isError:false 回包，[公网]实测可见） | 校验失败改抛 `ToolContractError`，消息带 `INVALID_ARGUMENT/FORBIDDEN/NOT_FOUND` 前缀；SDK 转 `isError:true` 并原文透出。零命中/未解析保持成功域结果 | `src/kb_mcp/tools.py`（kb_read/kb_feedback），新增 `ToolContractError` | 错误语义修正，非破坏；客户端现在可区分「调用失败」与「零命中」 | 已验证[本地]：`test_wire_*` 3 例 isError 断言通过 |
| §2.1 Origin/Host 边界 | `host=0.0.0.0` 时 SDK 不启用任何 transport security（SDK 仅回环自动启用），零防护 | `TransportSecuritySettings`：Host 白名单（公网域名+回环/容器名），Origin 空表（带 Origin 一律 403），POST 强制 JSON Content-Type | `src/kb_mcp/server.py` `_ALLOWED_HOSTS` + build_server | 仅收紧；`/healthz` 在鉴权层之前不受影响；公网正常请求无感 | 已验证[本地]：421/403/200 三例通过 |
| §5.3.5 schema_version/status | `kb_feedback` ack JSON 仅 `{ok,recorded,file}` | ack 增 `"schema_version":"1.0"`、`"status":"recorded"` 纯增量字段 | `src/kb_mcp/tools.py` | 向后兼容（纯增字段） | 已验证[本地] |
| §5.1 动词命名 | `kb_*` 前缀非 `get_/list_/search_` 开头；`kb_feedback` 非 `submit_*` | **不改名**。资料包要求保留既有工具名；改名=合同破坏。Sage 侧未知名按写入处理：4 只读工具将多一次人工确认（保守方向，安全），`kb_feedback` 本即写入、分类恰好正确 | —（记录于本节与 §4） | 无（保留现状） | 不适用（判定项） |
| §6 request_id/幂等 | 唯一写工具为 `kb_feedback`（append-only 遥测） | **不加 request_id**。无业务对象状态/资金/发送；重复提交仅多一行遥测日志，飞轮人审兜底。非 §6 目标的高风险写类 | — | 无 | 不适用（低风险遥测，见 §6） |
| §2.3 版本声明 | 无协议版本/合同版本正式记录 | `docs/MCP-SETUP.md` 新增「版本声明」节（协议 2025-06-18 实测、合同 v1、SDK 1.30.0、Sage 基线未运行）+「传输安全边界」节 | `docs/MCP-SETUP.md` | 无（文档） | 已验证（本报告 §2 同源） |
| §3.1 工具风险列 | 工具表无风险类别列 | 工具表加「风险类别」列（4 只读 + 1 低风险写入） | `docs/MCP-SETUP.md` | 无（文档） | 已验证（文档核对） |

- 原有工具、字段、认证及客户端保留情况：**全部保留**。5 工具名、参数名、返回文本格式、Bearer token 机制、`mcp.env` 格式、连接器 JSON 均未变。
- 是否有需要用户另行批准的迁移或破坏性变化：**无**。
- Sage 客户端侧阻断和最小复现：无服务端无法消化的新阻断；命名分类后果已记录（保守方向，非阻断）。

## 6. 写入和任务合同

- `request_id` 的生成、重用与作用域：**不适用**——本服务无业务写入/任务提交类工具；`kb_feedback` 为 append-only 遥测追加，重复提交的业务效果=重复一行日志，不构成错误效果。
- 去重持久化、并发约束与保留窗口：不适用（同上）。`fb-*.jsonl` 为只追加日志，由 `experience_drafter` 人审消费。
- 相同请求改参数的错误：不适用。
- 响应丢失后的查询工具与恢复方法：不适用。`kb_feedback` 失败对调用方即 `isError:true` 可见，重发同内容仅产生重复日志。
- 对象版本、金额、数量、店铺和审批约束：不适用（无此类业务对象）。
- 任务状态、持久化、查询与结果领取：不适用（无长任务）。
- Sage 或 STDIO 退出后的行为：不适用（无后台任务）。
- 取消、权限撤销、费用和预算边界：令牌撤销即全部拒绝新调用（401）；无费用面；`limit` ≤10 封顶查询批量。

## 7. C01–C26 验收结果

检查定义见资料包 `02-build-and-onboard-sop.md` 第 5 节。命令均为 2026-12-05 实测。

| ID | 结果 | 测试命令或操作 | 脱敏证据/业务读回 | 未验原因或不适用理由 |
| --- | --- | --- | --- | --- |
| C01 | 已验证[静态] | `deploy/deploy.sh` + `deploy/compose.yml` 核对 | git archive→docker build 链；compose `mcp` service 固定镜像 tag 机制；维护人=pray | — |
| C02 | 已验证[公网] | `curl -X POST /kb/mcp/ initialize` | `protocolVersion:"2025-06-18"`、`serverInfo{kb-nativo,1.30.0}`、`mcp-session-id` 下发、capabilities 协商 | — |
| C03 | 已验证[公网] | `tools/list` | `['kb_search','kb_read','kb_graph','kb_health','kb_feedback']` 与声明 5 项逐项相等 | — |
| C04 | 已验证[公网]+[本地] | `tools/call kb_health` / 本地 `_call_tool` | content[0].text 返回模型可读文本；SDK 同步生成同值 `structuredContent.result` | — |
| C05 | 未运行 | Sage 桌面「保存→受控重启→挂载核对→实际调用」 | — | 无 Sage 实机会话；不能由本侧替代 |
| C06 | 不适用 | — | 本服务即知识服务，`autoCreateKnowledgeBase` 开启是预期而非误登记 | 非「普通执行服务」场景 |
| C07 | 已验证[公网]+[本地] | `curl` 无 token/假 token → 401；pytest `test_*401*` | `{"error":"unauthorized"}`，无令牌回显；空配置 fail-closed 拒启 | — |
| C08 | 不适用 | — | 服务无按成员隔离的对象/请求号/结果引用；全部消费者读同一公共 KB，feedback 只追加不提供读回接口 | 无成员对象模型 |
| C09 | 已验证[静态] | `tools.py` 签名核对 | 工具无 `role`/`org`/`tenant_id`/`confirmed` 参数；consumer 仅来自 token（`auth.py`） | — |
| C10 | 已验证[静态]+[公网] | 遥测字段核对 + 401 响应核对 | `mcp-*.jsonl` 仅 ts/channel/consumer/tool/latency/status；错误响应无 token；token 仅存服务器 `mcp.env` | — |
| C11 | 已验证[本地] | pytest `test_search_*`/`test_read_*` + 常量核对 | `limit`≤10、片段≤900、read≤40k、graph≤3 实体/12 边、fb 字段截断 500 | — |
| C12 | 已验证[公网] | `tools/call kb_health` | 真实计数（chunks 514 / cards 93 / graph 184 节点）；`kb_read` 返回文件原文 | — |
| C13 | 不适用 | — | 无审批类写工具；`kb_feedback` 为低风险遥测，verdict 枚举先校验后写 | 无高风险写工具 |
| C14 | 不适用 | — | 无高风险操作可被宽授权跳过；`kb_feedback` 在 Sage 侧本就按写入类审批 | 无高风险写工具 |
| C15 | 不适用 | — | 无 `request_id` 幂等写工具 | 见 §6 |
| C16 | 不适用 | — | 同上 | 见 §6 |
| C17 | 不适用 | — | 无「业务已执行但响应丢失」类写入 | 见 §6 |
| C18 | 不适用 | — | 无状态机/金额/数量约束的业务对象 | 无业务写入 |
| C19 | 不适用 | — | 无长任务提交工具 | 无长任务 |
| C20 | 不适用 | — | 无后台任务需跨重启恢复查询 | 无长任务 |
| C21 | 不适用 | — | 无可取消的持久效果；令牌撤销即停新调用 | 无长任务/无业务效果 |
| C22 | 已验证[静态] | 白名单与数据域核对 | KB 为方法论/组织设计文档，无客户 PII；`experience/`/`raw/`/`graph/` 不开放 | — |
| C23 | 不适用 | — | 不提供 STDIO | 远程单传输 |
| C24 | 不适用 | — | 同上 | 远程单传输 |
| C25 | 已实现未验证[本地] | TestClient 令牌字典移除后请求 → 401（auth.py 每请求查表） | 鉴权为逐请求求值，删除令牌即刻失效；生产实际撤销=删 mcp.env 项+重启 | 生产破坏性验证未做 |
| C26 | 不适用 | — | 合同 v1 为首版，无旧合同客户端 | 无历史合同 |

## 8. 运维与交付文件

- 安装、启动及验证步骤：`deploy/deploy.sh`（归档→服务器构建→compose up→健康检查）；验证 `curl /kb/mcp/` 401 + 带 token initialize
- 令牌撤销及泄漏处理：删除 `mcp.env` 对应 `name=` 项 → `docker compose up -d mcp` → 客户端换 token
- 后台任务停用和结果保留：无后台任务；`mcp-*.jsonl`/`fb-*.jsonl` 日志随卷持久化，由 drafter 人审消费
- 升级、旧版迁移、回退及卸载：合同 v1 内增量兼容；破坏性变化须 v2+迁移说明（当前无计划）；回退=部署旧 git SHA；卸载=`docker compose stop mcp`+删 nginx location
- 一页业务操作规程：`docs/MCP-SETUP.md`（接入步骤+token 模型+验收清单+运维备注）
- 可选 Skill：不适用（检索服务无需额外 Skill；使用约定已内置于 server instructions）
- 交付文件清单（实际存在）：
  - `deploy/mcp/sage-connector.json`（无密钥单服务配置）
  - `deploy/mcp/dsh-cordis.patch.yml`（DSH 消费者配置）
  - `docs/MCP-SETUP.md`（接入/令牌/安全边界/验收/运维）
  - `docs/MCP-DELIVERY-REPORT.md`（本报告）
  - `src/kb_mcp/`（server.py / tools.py / auth.py / __main__.py）
  - `tests/test_kb_mcp.py` + `tests/test_kb_mcp_auth.py`（43 例，含 wire 层 isError 与 transport security）

## 9. 最终确认

- 产品方实现与测试负责人：pray（Devin 代理执行）
- Sage 联调负责人及未验项：Sage 操作者——C05 桌面联调全流程未运行
- 生产业务授权：未申请（本次仅服务端合规修复与文档，未请求新授权）
- 下一步唯一必要动作：**确认提交并部署本修复**（工作树未提交），随后 Sage 桌面按 `docs/MCP-SETUP.md` 执行 C05 联调验收

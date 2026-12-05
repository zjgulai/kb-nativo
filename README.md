# kb-nativo — AI-Native 组织知识资产运营平台

**让 AI 员工有据可查。** 把散落在文档、群聊和专家脑中的方法论，沉淀为可检索、可审计、可进化的企业知识资产，并通过飞书、MCP、Web 三个入口喂给 AI 员工和真人员工。

本仓库承载「AI 组织变革」项目的知识资产层：50 个 AI 岗位契约、20 个场景工单、八阶段协同协议、价值流口径、Native Agent 工程方法与 Sage 产品对照案例（514 个检索块 / 184 节点 · 840 边知识图谱）。

## 解决什么问题

| 企业痛点 | 本平台的做法 |
|---|---|
| AI 员工 / Agent 回答无出处、口径漂移 | 强制「有据可查」纪律：每条回答带 source 出处，命中不足明说边界，不编造 |
| 方法论锁在文档与专家脑中，新人/新 Agent 无法消费 | 卡片 + QA + 术语三件套结构化沉淀，BM25 + 知识图谱双通道检索 |
| 知识静止腐化，写完就没人维护 | 使用反馈驱动的进化飞轮：问答日志、点赞/负反馈、群聊与附件学习，每日自动蒸馏为草稿卡，人审后晋升 |
| AI 工具链各自为战 | MCP 标准协议输出，Sage 等任何 MCP 兼容 Agent 即插即用 |

## 核心能力：三入口，一闭环

```mermaid
flowchart LR
    subgraph 触达层
        A[飞书主管 bot<br/>群内问答 · 附件学习 · 反馈采集]
        B[MCP Server<br/>Sage 等 Agent 标准接入]
        C[Web 工作台<br/>检索 · 图谱 · 摄入 · 审计]
    end
    subgraph 资产层
        D[(知识库<br/>cards / qa / glossary<br/>+ experience 草稿区)]
    end
    subgraph 进化飞轮
        E[learn / qa / fb 日志] --> F[experience_drafter<br/>每日 07:30 蒸馏]
        F --> G[EXP 草稿卡<br/>人审] -->|approved| D
    end
    A --> D
    B --> D
    C --> D
    A & B -.-> E
```

### 飞书主管 bot（`src/kb_bot/`）

- 群内问答：@bot 提问 → 检索作答并附出处；命中不足出澄清卡而非编造
- 会话记忆：近 3 轮上下文，支持「它/这个」指代与追问
- 群学习：`im:message.group_msg` 旁听群消息进学习队列；附件（PDF/DOCX/XLSX/HTML/图片）自动抽取全文；飞书 docx/wiki 云文档链接直接抓取
- 反馈飞轮：👍/「不对」回复进入质量日志；术语映射按受众渲染
- 诚实边界：未覆盖问题如实说「没找到」，这是设计而非缺陷

### MCP Server（`src/kb_mcp/`）

- Streamable HTTP（协议 2025-06-18），5 个单动作工具：`kb_search` / `kb_read` / `kb_graph` / `kb_health` / `kb_feedback`
- 每消费者独立 Bearer 令牌，可单独撤销轮换；消费遥测分线记录
- 企业级边界：路径白名单（经验区/原始日志/图谱原始数据不可读）、Host/Origin 校验、每请求鉴权
- 错误契约清晰：`isError:true` + `INVALID_ARGUMENT`/`FORBIDDEN`/`NOT_FOUND` 稳定前缀，与领域空结果严格区分
- 接入说明见 [docs/MCP-SETUP.md](docs/MCP-SETUP.md)；工作台 `#/mcp` 页有可视化配置指引

### Web 工作台（`src/kb_ops/web/` + `static/`）

- Cards / QA / Graph（184n·840e 可交互图谱）/ Search / Ingest / Health / MCP 七视图
- 摄入流水线：拖入文件 → 抽取 → 蒸馏简报 → 状态流转（uploaded→published）
- 健康度审计：validate + kb_audit + 图谱孤儿/覆盖度 + 冲突表一站式巡检

### 进化飞轮（`src/experience_drafter.py`）

- 三类信号自动聚合成 EXP 草稿卡：问答日志（无命中/低分/高频）、反馈判定、学习队列（附件/云文档/群聊）
- 服务器 cron 每日 07:30 蒸馏；草稿落在知识库 `experience/` 区，可热加载但标明 draft
- **人审是硬门禁**：approved → 蒸馏为正式 QA/卡片；rejected → frozen。机器不自动晋升内容

## 谁该用

- **企业 AI 转型团队**：给 AI 员工/Agent 配一个可信、可审计的知识源
- **咨询/交付方**：把方法论产品化，交付「活的知识库」而非一次性文档
- **知识密集型业务**：客服、投放、运营等需要一致口径与快速沉淀的场景

## 快速开始

```bash
# 依赖（Python 3.12+）
pip install -r requirements.txt

# 工作台：检索/图谱/摄入/审计
PYTHONPATH=src python -m kb_ops.web --port 8000
# → http://127.0.0.1:8000  （MCP 接入指引在 #/mcp 页）

# 本地验证 MCP 服务（无鉴权开发态）
KB_MCP_TOKENS="dev=test" PYTHONPATH=src python -m kb_mcp --port 8012

# 测试
python -m pytest tests/ -q        # 246 用例
```

生产部署（Docker Compose + nginx 反代 + 飞书 WS 长连接）见 [deploy/deploy.sh](deploy/deploy.sh) 与 [docs/MCP-SETUP.md](docs/MCP-SETUP.md)。

## 安全与边界

- 无密钥入库：令牌/密钥全部走环境变量（`.env` 已 gitignore），仓库只有 `*.example` 模板
- MCP 暴露面最小化：只读知识库本体 + 质量回执单写口；`experience/`、原始日志、图谱原始数据白名单排除
- Host/Origin 边界显式声明（DNS rebinding 防护），公网仅经反代域名可达
- 内容安全靠流程而非自觉：群聊/附件属未审原料，不直接进回答层；晋升必须过人审

## 文档地图

| 文档 | 内容 |
|---|---|
| [docs/MCP-SETUP.md](docs/MCP-SETUP.md) | MCP 接入 SOP：连接器、令牌、版本声明、故障分级 |
| [docs/MCP-DELIVERY-REPORT.md](docs/MCP-DELIVERY-REPORT.md) | Sage 接入标准 v1 合规交付报告（改动/证据/未验项） |
| [docs/UPSTREAM-FIXES.md](docs/UPSTREAM-FIXES.md) | 上游依赖修复记录 |
| [docs/knowledge/nativo-agent-qa/](docs/knowledge/nativo-agent-qa/) | 知识库本体：cards / qa / glossary / experience / graph |
| [AGENTS.md](AGENTS.md) | 项目级协作规则（Agent 开发指引） |

## License

[MIT](LICENSE)

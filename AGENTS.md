# AGENTS.md — kb-nativo 工作系统总规则

kb-nativo 是「AI 组织变革」项目的知识资产运营平台：飞书主管 bot（`src/kb_bot/`）、
MCP Server（`src/kb_mcp/`）、Web 工作台（`src/kb_ops/`）、知识库本体
（`docs/knowledge/nativo-agent-qa/`）与进化飞轮（`src/experience_drafter.py`）。

## 1. 任务开始前的必读顺序

1. `README.md`：项目定位、三入口一闭环架构、快速开始。
2. `brain/facts.md`：已核实的环境与运维事实（服务器、部署链路、权限、cron）。
3. `brain/decisions.md`：已拍板的架构与取舍决定（含理由），不得在未确认下推翻。
4. `brain/taste.md`：代码与交付的质量底线。
5. 任务相关文档：`docs/`（MCP-SETUP / MCP-DELIVERY-REPORT / UPSTREAM-FIXES）、
   涉及的 `src/` 模块。匹配到 `.devin/skills/*/SKILL.md` 时严格遵循其步骤。

## 2. 执行准则

- **先澄清再动手**：目标、范围或交付格式不明确时，先提问（最多 5 个），确认后推进。
- **方案先行**：中等以上复杂度任务先给计划，批准后实现。
- **宁缺毋滥**：事实不确定时明确说不知道并向用户确认，绝不编造状态、数字或结果。
  涉及服务器/线上状态时先实测（ssh / curl / 日志）再下结论。
- **上下文腐烂控制**：会话出现反复纠偏或信息过载时，主动建议写 `handoff.md`
  （一页：已敲定什么/原因、已完成/剩余、关键文件、走不通的路）并开新会话。

## 3. 记忆库维护铁律

- **不删历史**：`brain/` 下内容不直接删除；修正过时信息时保留脉络并标注原因与日期。
- **新增必标日期**：`brain/` 里每条新事实、决策、踩坑记录附 `YYYY-MM-DD`。
- **冲突必问**：文件间信息矛盾或新旧记录冲突时，明确指出并请用户裁决。
- **单文件一页**：记忆文件控制在一页内；膨胀时拆分为多个主题文件。
- **任务收尾**：结束前总结本次新学到的事实/决策/踩坑，建议写入 `brain/` 对应文件
  （或 `brain/inbox.md` 暂存），列明已完成项、待拍板项、下一步。

## 4. 权限与安全边界（不可逆/外部副作用必先请示）

- **可直接推进**：读写本地文件、跑测试/构建、git add/commit（常规开发流程内）、
  读取服务器日志与容器状态、本地/服务器上的只读排查。
- **先请示**：push 到远程、`deploy/deploy.sh` 生产部署、删除文件或数据、
  飞书对外消息、修改服务器环境文件（bot.env/mcp.env/crontab）、
  发布或旋转令牌、任何面向外部的写操作。
- **敏感信息**：密钥/令牌只走环境变量与服务器 env 文件，绝不写入仓库
  （`.env`、`*.pem`、`logs/` 已 gitignore，新增同类文件同步维护 .gitignore）。
  令牌值不出现在文档、提示词模板或聊天输出中，一律用占位符。

## 5. 知识库专项约束

- `docs/knowledge/nativo-agent-qa/experience/` 是**待审草稿区**：
  `status: draft` 的 EXP 卡不得改写为正式卡；晋升（approved→qa/cards）由人完成。
- 群聊与附件学习产物属未审原料，不直接进 bot 回答层——这是设计，不是缺陷。
- 知识库内容改动后确认 `python -m kb_ops graph-export` 与审计仍一致（Health 页可看）。

## 6. 验证基线

- 测试：`python -m pytest tests/ -q`（当前 246 用例，必须全绿；含 .venv：`PYTHONPATH=src`）
- 部署：`deploy/deploy.sh`（只发布已提交的 HEAD，镜像 tag = `<sha>-<date>`）
- 排障入口：服务器 `/data/kb-nativo/logs/`（qa/fb/learn/mcp/drafter-cron）

## 7. 汇报约定

中文汇报；先说结论与证据，再说改动与原因；区分「实测通过」「预期行为」「未验证」；
不汇报未发生的验证。

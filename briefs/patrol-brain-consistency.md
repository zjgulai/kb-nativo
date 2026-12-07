# brief: brain 巡逻与提案（周期性自治任务）

- **类型**：周期性提案任务（产出只进 `brain/proposed/`，不自动合入）
- **建议频率**：每工作日 09:00 本地时间（服务器 EXP 蒸馏 07:30 之后，提案正好等人审）
- **运行方式**：
  - Devin Cloud schedule：把本文件全文作为任务 prompt
  - 本地 cron/launchd：`cd /Users/pray/project/Sage_hub/kb-nativo && devin -p -- "$(cat briefs/patrol-brain-consistency.md)"`
- **权限边界**：只写 `brain/proposed/` 与 `brain/inbox.md`；不改 facts/decisions/taste 本体，不 commit、不 push、不部署

## Goal

让 `brain/` 记忆层与项目实际持续对齐，把值得做的事变成可见提案。

## Context

- 仓库：`/Users/pray/project/Sage_hub/kb-nativo`（origin: github.com/zjgulai/kb-nativo）
- 必读：`AGENTS.md` → `brain/facts.md` → `brain/decisions.md` → `brain/taste.md`
  → `brain/projects/kb-nativo.md` → `brain/proposed/` 现有提案（避免重复）
- 服务器侧只读核验：`ssh -i ../Native-ai-organ/key_20261027.pem root@81.68.192.59`
  （logs 在 `/data/kb-nativo/logs/`，EXP 草稿在 `/data/kb-nativo/experience/`）

## 每次巡逻做三件事

1. **一致性体检**：facts.md 逐条抽查可验证项（容器名/端口/路径/测试基线数），
   与现实不符的写成提案（标明旧值→新值→证据）。
2. **EXP 晋升盘点**：`./deploy/deploy.sh pull` 只读方向不可用则用 ssh 直接看：
   `ls /data/kb-nativo/experience/ | wc -l`、按日期看草稿增量；
   若 draft 积压 > 3 天，提案「晋升评审批处理」并列出待审清单。
3. **退化信号扫描**：`tail -n 100 /data/kb-nativo/logs/qa-*.jsonl`（最近文件）
   找 fb=down、零命中集中区、learn 意图误吞复发；命中即写成 eval 补例或修复提案。

## Done

- `brain/proposed/` 新增 0~3 个提案文件（没有就不写，禁止凑数）
- 每提案含：发现 → 证据 → 建议动作 → 预估范围
- 若发现事实性错误（facts.md 与现实冲突），提案标题前缀 `[FACT-FIX]`
- 巡逻摘要写一行进 `brain/inbox.md`（日期 + 提案数 + 一句话）

## Avoid

- 不直接修改 brain/facts.md、decisions.md、taste.md（提案制，人审合入）
- 不提交、不推送、不部署、不改 src/
- 不重复已存在于 proposed/ 的提案（先查重）
- 服务器侧只做只读操作；禁止 docker exec 写操作

## Check

- [ ] proposed/ 新文件均含证据与建议动作
- [ ] inbox.md 追加了一行巡逻摘要
- [ ] 无 commit/push/deploy 行为发生

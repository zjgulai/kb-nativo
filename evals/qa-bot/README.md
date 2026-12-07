# evals/qa-bot — 飞书问答 bot 质量回归集

从生产 `qa-*.jsonl` + `fb-*.jsonl`（2026-11-27 ~ 11-30）抽出的 **20 个真实案例**。
用途：检索/路由/prompt 变更前后的回归评测；每周或每次大改后跑一轮。

## 构成

- `cases/<NN>-<slug>/input.md` — 用户原话（注释含群聊上下文与 fb 裁决）
- `cases/<NN>-<slug>/great.md` — 合格答案必含要素（grading 目标，非逐字金标准）
- `cases/<NN>-<slug>/notes.md` — 已知陷阱 + 线上实际表现
- `grader.md` — PASS/FAIL 判断题评分器
- `results/` — 每轮评测落一份 `YYYY-MM-DD.md`

## 案例分布

| 类 | 案例 | 考察点 |
|---|---|---|
| 基准正确 | 01–04, 06, 09–13 | 事实/出处/结构（fb=up 验证过） |
| 诚实边界 | 05, 07, 08, 15, 17 | 无据明说、归纳标注、越界拒答、零上下文不猜 |
| 口径冲突 | 14, 16 | 并列呈现不选边；纠正用户错误前提 |
| 意图路由故障 | 18, 19 | learn 意图被 QA 兜底吞掉的回归 |
| 争议基准 | 20 | fb=down——提醒 fb 是信号不是金标准 |

## 跑法（LLM 评分）

1. 对每个 `input.md` 拿一份候选答案（线上 bot 实测或本地复跑检索链）
2. 把 `input + 候选答案 + great + notes` 交给评分模型，按 `grader.md` 判断题逐项裁断
3. 结果写 `results/YYYY-MM-DD.md`；FAIL 案例进 brain/inbox 或直接开 brief

## 加案例

`./deploy/deploy.sh pull` 拉回最新 qa/fb 日志尾部 → 挑有意思的记录（异常、
fb=down、新意图）→ 按现有三文件格式建 `cases/<NN>-<slug>/` → 在上方分布表登记。

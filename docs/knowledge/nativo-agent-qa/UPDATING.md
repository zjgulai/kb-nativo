---
title: 知识库增量更新 SOP
doc_type: knowledge
module: nativo-agent-qa
topic: updating
status: stable
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# UPDATING.md — 知识库增量更新 SOP

新源文档进入知识库的标准流程（对齐 AD ingest 管道）：

## 流程

```
新源 → staging/inbox/ 投放 → ingest 解析(extracted) → briefs/ 蒸馏简报
     → 人工/AI 写卡片(cards/) + QA(qa/) + 图谱边(graph/instances/) + 术语(terms.json)
     → SOURCES.md 登记 → INDEX.md 更新 → COVERAGE.md 边界复核 → CONFLICTS.md 登记冲突
     → validate.py PASS → graph_export 重建 → git commit → deploy 重建镜像
```

## 规则

1. **先快照后蒸馏**：源快照（或摘要+来源指针）存仓外私有存储，卡片必须可溯源到 SOURCES.md 的 ID。
2. **卡片结构**：核心问题 → 系统解答 → 高频问答索引；每卡 frontmatter 含 status。
3. **QA 自包含**：答案不依赖卡片上下文；标注 `source_card` 溯源。
4. **冲突不静默**：多源口径不一致 → CONFLICTS.md 登记 + `nao:conflicts_with` 边 + 卡片并列呈现。
5. **待决不当既定**：标注「待决/候选/HOLD」的内容必须保留状态标记，不得写成既定事实。
6. **图谱同步**：新实体/关系先进 instances 分片草稿，`validate.py` PASS 后入库。
7. **覆盖边界**：新增领域后复核 COVERAGE.md，更新「库内没有什么」。
8. **外部实证复核触发**：Sage 发布大版本时，复核 `cards/methodology/sage-agentic-os-case.md` 的版本戳与「已实现/文档声明」分层是否仍成立；preset schema 结论变化须同步回填 `role-playbook-anatomy.md` §9 与 `preset-pipeline.md` 的 Sage 实证参照。

## 卡片定稿：引用热度重算

定稿标准与节奏见 REVIEW.md「定稿标准」。热度数据在服务器 `/data/kb-nativo/logs/qa-*.jsonl`，重算：

```bash
# 本地：先回流日志摘要再统计（覆盖近 200 行/文件）
./deploy/deploy.sh pull
python3 -c "
import json, glob, collections
cnt = collections.Counter()
for f in glob.glob('staging/logs/server-tail-*.txt'):
    for line in open(f):
        if not line.startswith('{'):
            continue
        for h in json.loads(line).get('hits', []):
            s = h.get('source', '')
            if s.startswith('cards/'):
                cnt[s] += 1
for s, n in cnt.most_common(15):
    print(f'{n:4d}  {s}')
"
# 全量口径：SSH 到服务器对 /data/kb-nativo/logs/qa-*.jsonl 跑同一统计
```

统计结果回填 REVIEW.md 热度快照表，按表定稿 top-N。

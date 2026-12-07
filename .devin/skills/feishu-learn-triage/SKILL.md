---
name: feishu-learn-triage
description: 排查 kb-nativo 飞书学习链路。当用户说「学习没生效」「发的文件没进知识库」「云文档链接没反应」「EXP 草稿没出来」、发来飞书文档但读不到、或要查 learn/experience_drafter 链路时使用。按「投喂入口 → 采集门控 → 抽取 → 日志 → 每日蒸馏 → 人审」逐段定位，不跳段猜因。
---

# feishu-learn-triage

学习链路全景（改动/排错先对照）：

```
飞书消息 ─┬─ 附件(file/doc/image) → capture_message    （需「获取群组中所有消息」权限）
          ├─ 含云文档链接        → capture_docs        （优先于反馈/问答判定）
          ├─ 「学习一下…」意图    → 回执最近采集/投喂指引 （不走问答，见坑 #4）
          └─ 其余               → 反馈判定 → 问答
                ↓ 全部写 learn-YYYY-MM-DD.jsonl + learn_files/ 全文
        每日 07:30 cron: docker exec kb-nativo-bot python -m experience_drafter scan
                ↓ 产出 EXP-*.md → /data/kb-nativo/experience（60s 热加载）
        人审晋升 → 卡片转正可检索
```

## 定位顺序（逐段验，找到断点即停）

1. **消息有没有进采集**——看门控配置，最容易被忽略的段：
   - `LEARN_SCOPE`（`bot.env`）：默认 **off**；`all` 才收全部群消息，否则只收
     `LEARN_CHATS` 白名单 chat_id。
   - `LEARN_ATTACHMENTS` / `LEARN_DOCS`（默认 1）；`LEARN_MAX_FILE_MB` 超限拒收。
   - 定向消息（@bot）不进 `capture_message`，走问答/学习意图判定。
2. **采集有没有落日志**——服务器 `tail /data/kb-nativo/logs/learn-*.jsonl`：
   - 有记录看 `extract_status`/`reason`；无记录回到第 1 段查门控与权限。
   - stderr 关键字：`[learn token failed]`、`[learn download]`、
     `[learn doc api failed]`、`[learn write failed]`。
3. **云文档抓取失败**——几乎都是权限，不是代码：
   - 文档必须共享给 **bot 应用 `cli_ab8323ddd4f8dce0`（主管）**，共享给真人账号无效；
     user identity 调 API 回 3380004 no-permission 是正常且预期。
   - 核验路径：`tenant_access_token` → `POST /wiki/v2/spaces/get_node`（wiki 链接
     先解出 obj_token）→ `GET /docx/v1/documents/{obj_token}/raw_content`。
   - creds：服务器 `/data/kb-nativo/bot.env` 的 `LARK_APP_ID/LARK_APP_SECRET`。
4. **蒸馏有没有跑**——`tail /data/kb-nativo/logs/drafter-cron.log`；
   手动补跑 `docker exec kb-nativo-bot python -m experience_drafter scan`。
   产出落 `/data/kb-nativo/experience/EXP-*.md`（status:draft）。
5. **可检索≠已产出**——EXP draft 不进检索索引，须人审晋升后才可命中。

## 已踩过的坑

- [2026-12-07] 「学习一下这份文件」是**独立意图路由**：只回执已采集材料或投喂
  指引，不会触发问答，也不会凭空抓文件——用户以为「说了学习就会去读」是误解。
- [2026-12-07] 图片附件 v1 无 OCR：只记元数据、不下载不抽取，`extract_status`
  标注跳过；别当 bug 修。
- [2026-12-07] 群聊全量采集需要飞书开放平台额外权限「获取群组中所有消息」；
  没开这个权限时只有 @bot 的定向消息可见。
- 大文件超限（`LEARN_MAX_FILE_MB`）会写一条 reason 记录而非静默——查日志先
  看 reason 字段。
- `learn_files/` 全文经 `deploy.sh pull` 会同步到仓内 `staging/logs/learn_files/`；
  服务器上是原始出处。

## 完工自检

- [ ] 断点段已定位（门控/日志/权限/cron 其一），不是「大概差不多」
- [ ] 若改了 env：重启 bot 容器后实测一条真实消息落 learn-*.jsonl
- [ ] 若是权限问题：给出「把文档共享给应用 cli_ab8323ddd4f8dce0」的明确指引

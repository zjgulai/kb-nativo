# 上游修复清单（kb-nativo fork → 周健）

本 fork 在 2026-11-30 部署 `b5d8cb5`，修复了与上游共享的一批缺陷。
上游（飞书广告知识库同源代码）存在**完全相同**的问题，可直接对照移植。
每项给：症状 → 根因 → 本侧修法（文件级）。

## 1. 长回答截断丢出处（最严重）

- **症状**：回答超 ~1200 字被硬切，模型写在末尾的「来源：」行一起被切掉；
  token 上限 1500 时先在 token 层截断。
- **根因**：`llm.py` `answer[:max_answer_chars]` + `max_tokens=1500` +
  `config.py max_answer_chars=1200`。
- **修法**：出处改由**代码生成**——按命中 chunk 的 `source` 字段渲染
  （`textops.sources_from_hits`），不依赖模型末尾写；`max_tokens`/`max_answer_chars`
  提至 4000 作兜底；`finish_reason=="length"` 时尾部提示「回复『继续』」并支持续写
  （assistant 消息续写机制，`llm.py` `continue_from`）。

## 2. 回复追问被吞成反馈

- **症状**：用户回复 bot 回答的任何文本都记为 feedback 并回「已记录反馈」，
  追问路径物理上不存在。
- **根因**：`bot.py` `parent_id` 命中已答消息即判反馈，无内容判定。
- **修法**：`textops.is_feedback_reply`——含指代词（上面/第N项/这个/继续/展开）
  或超过 30 字的非 up/down 文本视为追问走正常问答；只有短句反馈词才记 feedback。

## 3. 无会话记忆

- **症状**：「上面第 2 周」类指代问连检索都跑偏（指代词无实体命中）。
- **修法**：`_sessions[(chat_id, sender_open_id)] → deque(maxlen=3)` 进程内存会话；
  指代词或 ≤6 字短句命中时，用近 2 轮问题拼接改写检索 query（`textops.effective_query`）；
  历史块进 LLM 消息（`llm._history_block`，每条回答截 400 字）。

## 4. 零命中模板句泄内部路径

- **症状**：检索失败时用户看到「参考 qa/COVERAGE.md」——仓内路径露出。
- **修法**：`_CLARIFY_TEXT` 澄清卡——说明真实覆盖域 + 2~3 个示例问法 +
  「补充关键词再查」；用户面字符串全部审计，内部路径只留在 `> 溯源：` 引用行。

## 5. 知识更新须重启（实际不是必须的）

- **修法**：`kb._reload()` 已存在未接线。`bot._maybe_reload_kb` 每问题轮询
  `kb_root` mtime（60s 间隔），变更才重载并失效 `_GRAPH` 缓存。
  注意：`experience/` 是 compose 卷，EXP 卡晋升触发热加载；核心卡片仍走镜像重建
  （版本化知识过 git 是正确路径）。

## 6. qa 日志缺成本字段

- **修法**：`_log_qa` 增 `latency_ms/model/tokens/session_turn/effective_query`——
  飞轮能看到慢查询与成本信号。

## 7. 输出层术语映射

- **修法**：`textops.TERM_MAP`（DSH→底座运行时），`_build_card` 渲染时替换；
  底座内部代号不到用户面。

## 8. 群学习采集（新功能，上游可借鉴）

- `learn.py`：`LEARN_SCOPE=all` 时采集非定向群消息（需开放平台
  「获取群组中所有消息」权限，未授权时飞书不投递事件，开关无害）；
  附件 file/image/audio/media → tenant token 下载 → 9 种格式文本抽取
  （pdf/docx/xlsx/pptx/txt/md/csv/json/yaml，图片 v1 只记元数据）；
  `learn-*.jsonl` 与 qa/fb 同卷；`experience_drafter._aggregate_learn`
  把附件（按名幂等）与群摘要（≥20 条/日）转成伪问题桶复用 EXP 卡机制。

## 9. MCP per-consumer 遥测

- **修法**：`server.py _timed` 包装 5 个工具，`mcp-YYYY-MM-DD.jsonl` 记
  `consumer/tool/latency_ms/status`——此前只有 kb_feedback 带 consumer 归因，
  search/read/graph 调用量按消费方不可见。

## 10. 卡片 2.0 markdown（待实测后升级）

- 现状：`interactive` 卡片 + `plain_text` 元素 + `_strip_markdown` + prompt 禁表格。
- 建议：先在目标飞书版本实测 card 2.0 `lark_md` 元素渲染，确认后再放开
  prompt 表格禁令与 `_strip_markdown`——这是十个域共享的决策，建议共测。

## 测试

`tests/test_kb_bot.py` 75 个纯函数测试（textops/learn/drafter 聚合），
`pytest tests/` 190 passed。bot.py 顶层 lark_oapi 依赖已用
textops.py 抽离解决——可测逻辑无外部依赖。

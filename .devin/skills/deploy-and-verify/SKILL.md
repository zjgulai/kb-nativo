---
name: deploy-and-verify
description: kb-nativo 生产部署与上线验证 SOP。当用户说「部署」「发布」「上线」「deploy」「推到生产」「让服务器生效」「更新线上」时使用，改完代码要发布也必须走此流程。部署后未经公网实测不算完成——容器健康≠线上生效。
---

# deploy-and-verify

把已提交的代码发布到生产服务器 `root@81.68.192.59`，并完成部署后实测。

## 前置检查（不满足先停下来）

- `git status` 干净或只有无关未跟踪文件——**deploy.sh 用 `git archive HEAD`，未提交改动不会上生产**。
- `pytest -q` 全绿（当前基线 246）。
- 确认本次要发布的 commit 已在 main 顶端。

## 部署

```bash
./deploy/deploy.sh            # 默认 tag = <short-sha>-<yyyymmdd>
./deploy/deploy.sh <tag>      # 指定 tag
./deploy/deploy.sh pull       # 反向：服务器 experience/ + 日志摘要拉回本地仓
```

脚本顺序：归档 HEAD → 服务器 `/opt/kb-nativo/build` docker build →
`KB_TAG=<tag> docker compose up -d`（3 容器：bot / workbench :8011 / mcp :8012）→
内联健康检查 → 尾部日志。

## 部署后验证（必做，按顺序）

1. **容器面**（脚本已输出，复核一遍）：
   `docker ps --filter name=kb-nativo` 三个都 `Up`，bot/mcp 日志尾部无 traceback。
2. **公网健康**：
   - `curl -sf https://agent.sagegogo.com/kb/api/health`（workbench 经 nginx）
   - `curl -X POST https://agent.sagegogo.com/kb/mcp/ -d '{}'` → **401**（鉴权层存活）
3. **行为面**（本次改了哪条链路就实测哪条）：
   - MCP：`initialize` → `protocolVersion:2025-06-18`；`tools/list` = 5 工具；
     涉及契约变更时验证 `isError` 语义与错误码前缀。
   - 工作台：改动页面用浏览器实渲染一次，确认 nav/静态资源为新版。
   - bot：`docker logs --tail 30 kb-nativo-bot` 无报错；必要时发一条测试消息。
4. **报告**：明说「线上实测证据」与「未验项」，不写成「已上线没问题」。

## 回滚

```bash
ssh -i <key> root@81.68.192.59 \
  'cd /opt/kb-nativo && KB_TAG=<旧tag> docker compose up -d'
```

旧镜像留在服务器，回滚是秒级；镜像列表 `docker images kb-nativo`。

## 踩坑记录

- [2026-12-05] 未提交改动不上生产：git archive 只打 HEAD，先 commit 再 deploy。
- [2026-12-05] 本地起 uvicorn 验证前端前先 `lsof -ti :<port> | xargs kill`——
  旧进程按启动目录服务过期静态文件，会造成「改了没生效」假象。
- [2026-11-30] 数据卷属主必须 uid 10001（deploy.sh 已 chown）；手工建目录后忘了
  chown 会导致 bot/workbench 写入 500。
- 服务器 `/data/kb-nativo/mcp.env` 缺失时 mcp 容器起不来（脚本会 WARN）。
- deploy.sh pull 只拉日志尾部 200 行摘要；全量日志永远在服务器
  `/data/kb-nativo/logs/`。

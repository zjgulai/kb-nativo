#!/usr/bin/env bash
# KB-Nativo 部署脚本：git archive HEAD → 传服务器 → 服务器侧 docker build → compose up
# 用法: ./deploy/deploy.sh [tag]（默认 git sha + 日期）
#       ./deploy/deploy.sh pull     反向同步：服务器 experience/ 与日志摘要回本地仓
#
# 服务器 crontab（root）：每日 07:30 CST 在 bot 容器内跑草稿蒸馏，产出落
# /data/kb-nativo/experience（kb_root 内，60s 热加载可检索）与 drafter-cron.log：
#   30 7 * * * docker exec kb-nativo-bot python -m experience_drafter scan >> /data/kb-nativo/logs/drafter-cron.log 2>&1
# 前置: SSH key 可用 KEY 覆盖；默认依次找 repo 根 key_20261027.pem、
#       ../Native-ai-organ/key_20261027.pem
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SERVER="${SERVER:?请设置 SERVER（生产服务器地址见内部部署说明、不进仓）}"
KEY="${KEY:-}"
if [ -z "$KEY" ]; then
  for cand in "$REPO_ROOT/key_20261027.pem" "$REPO_ROOT/../Native-ai-organ/key_20261027.pem" \
              "$REPO_ROOT/../AD/key_20261027.pem"; do
    [ -f "$cand" ] && KEY="$cand" && break
  done
fi
[ -n "$KEY" ] || { echo "ERROR: 找不到 SSH key，用 KEY=/path/key.pem 指定"; exit 1; }
REMOTE_DIR="/opt/kb-nativo"
DATA_DIR="/data/kb-nativo"

# pull 方向：服务器 experience/ → 仓内 docs/knowledge/nativo-agent-qa/experience；
# 日志尾部摘要 → staging/logs/（人审后随仓提交，飞轮草稿回版本控制）
if [ "${1:-}" = "pull" ]; then
  echo "==> pull: 服务器 $DATA_DIR → 本地仓"
  mkdir -p "$REPO_ROOT/docs/knowledge/nativo-agent-qa/experience" "$REPO_ROOT/staging/logs"
  rsync -az -e "ssh -i $KEY -o BatchMode=yes" \
    "$SERVER:$DATA_DIR/experience/" \
    "$REPO_ROOT/docs/knowledge/nativo-agent-qa/experience/"
  rsync -az -e "ssh -i $KEY -o BatchMode=yes" \
    "$SERVER:$DATA_DIR/staging/" \
    "$REPO_ROOT/staging/" 2>/dev/null || true
  # qa/fb/learn 日志只拉尾部摘要（全量留服务器），learn_files 全文目录同步
  ssh -i "$KEY" -o BatchMode=yes "$SERVER" \
    "cd $DATA_DIR/logs 2>/dev/null && for f in qa-*.jsonl fb-*.jsonl learn-*.jsonl; do if [ -f \"\$f\" ]; then echo \"=== \$f ===\"; tail -n 200 \"\$f\"; fi; done" \
    > "$REPO_ROOT/staging/logs/server-tail-$(date +%Y%m%d).txt" || true
  rsync -az -e "ssh -i $KEY -o BatchMode=yes" \
    "$SERVER:$DATA_DIR/logs/learn_files/" \
    "$REPO_ROOT/staging/logs/learn_files/" 2>/dev/null || true
  echo "==> pull 完成：experience/ 与 staging/logs/ 已同步，人审后 git add 提交"
  exit 0
fi

TAG="${1:-$(git -C "$REPO_ROOT" rev-parse --short HEAD)-$(date +%Y%m%d)}"
IMAGE="kb-nativo:$TAG"

echo "==> [1/6] 归档 HEAD 源码并传输到 $SERVER:$REMOTE_DIR/build"
# 容器以 uid 10001(kb) 运行，数据卷须属主一致否则 bot/workbench 写入 500
ssh -i "$KEY" -o BatchMode=yes "$SERVER" \
  "mkdir -p $REMOTE_DIR/build $DATA_DIR/staging $DATA_DIR/logs $DATA_DIR/experience && chown -R 10001:10001 $DATA_DIR"
git -C "$REPO_ROOT" archive HEAD | ssh -i "$KEY" -o BatchMode=yes "$SERVER" \
  "tar -x -C $REMOTE_DIR/build"

echo "==> [2/6] 服务器侧构建 ${IMAGE}（python:3.12-slim 已缓存，pip 走 tuna）"
ssh -i "$KEY" -o BatchMode=yes "$SERVER" \
  "cd $REMOTE_DIR/build && docker build -t $IMAGE ."

echo "==> [3/6] compose 配置与启动"
scp -i "$KEY" -o BatchMode=yes "$REPO_ROOT/deploy/compose.yml" "$SERVER:$REMOTE_DIR/compose.yml"
ssh -i "$KEY" -o BatchMode=yes "$SERVER" \
  "cd $REMOTE_DIR && KB_TAG=$TAG docker compose up -d"

echo "==> [4/6] 健康检查（workbench + mcp 容器）"
sleep 3
ssh -i "$KEY" -o BatchMode=yes "$SERVER" \
  "curl -sf http://127.0.0.1:8011/api/health && echo && curl -sf http://127.0.0.1:8012/healthz && echo && docker ps --filter name=kb-nativo --format '{{.Names}} {{.Status}}'"

# mcp.env 缺失提示（env_file 缺失会让 mcp 容器起不来；token 由人工生成）
ssh -i "$KEY" -o BatchMode=yes "$SERVER" \
  "[ -f $DATA_DIR/mcp.env ] || echo 'WARN: $DATA_DIR/mcp.env 不存在，mcp 容器将无法启动（见 deploy/mcp.env.example）'"

echo "==> [5/6] bot 容器状态（WS 长连接，日志在 /data/kb-nativo/logs）"
ssh -i "$KEY" -o BatchMode=yes "$SERVER" \
  "docker logs --tail 15 kb-nativo-bot 2>&1 | tail -15; docker logs --tail 8 kb-nativo-mcp 2>&1 | tail -8"

echo "==> [6/6] 完成"
echo "    workbench 内网: http://127.0.0.1:8011  （公网经 agent.sagegogo.com/kb/ 反代）"
echo "    bot: 无端口，飞书 WS 长连接出站"
echo "    回滚: ssh $SERVER 'cd $REMOTE_DIR && KB_TAG=<旧tag> docker compose up -d'"

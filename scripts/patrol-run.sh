#!/usr/bin/env bash
# brain 巡逻任务运行器：launchd / cron / 手动 均可调用。
# 产出只落 brain/proposed/ 与 brain/inbox.md（提案制，见 brief 权限边界）。
set -uo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOG_DIR="$HOME/Library/Logs/kb-nativo-patrol"
mkdir -p "$LOG_DIR"
LOG="$LOG_DIR/patrol-$(date +%Y%m%d-%H%M%S).log"

cd "$REPO" || exit 1
{
  echo "=== patrol start $(date -Iseconds) ==="
  devin -p -- "$(cat briefs/patrol-brain-consistency.md)"
  echo "=== patrol exit=$? $(date -Iseconds) ==="
} >> "$LOG" 2>&1

# 只留最近 30 份巡逻日志
ls -t "$LOG_DIR"/patrol-*.log 2>/dev/null | tail -n +31 | xargs rm -f 2>/dev/null

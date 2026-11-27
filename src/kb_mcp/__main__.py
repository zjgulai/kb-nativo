"""入口：python -m kb_mcp

环境变量：
  KB_ROOT           知识库根（默认 repo 内 docs/knowledge/nativo-agent-qa）
  KB_MCP_TOKENS     "name=token,name2=token2" 逗号分隔；缺省/为空 → 拒绝启动
  KB_MCP_LOG_DIR    反馈日志目录（默认 /data/kb-nativo/logs）
  HOST / PORT       监听地址（默认 0.0.0.0:8000）
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

from kb_ops.paths import ensure_src_path, kb_root

ensure_src_path()


def main() -> None:
    from .auth import parse_tokens
    from .server import build_app

    tokens = parse_tokens(os.environ.get("KB_MCP_TOKENS", ""))
    if not tokens:
        print("[kb_mcp] KB_MCP_TOKENS 未配置——fail-closed 拒绝启动", file=sys.stderr)
        sys.exit(2)

    root = Path(os.environ.get("KB_ROOT", str(kb_root())))
    log_dir = Path(os.environ.get("KB_MCP_LOG_DIR", "/data/kb-nativo/logs"))
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", "8000"))

    import uvicorn
    app = build_app(root, log_dir, tokens)
    print(f"[kb_mcp] {len(tokens)} token(s) ｜ kb={root} ｜ log={log_dir} ｜ {host}:{port}",
          file=sys.stderr)
    uvicorn.run(app, host=host, port=port, log_level="info")


if __name__ == "__main__":
    main()

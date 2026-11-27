"""Bearer token 鉴权 + consumer 归因（纯 ASGI 中间件）。

KB_MCP_TOKENS="sage=tok1,dsh=tok2" → {token: consumer_name}。
- lifespan scope 原样转发（FastMCP session manager 依赖它）
- GET/POST /healthz 免鉴权，直答 {"ok": true}（compose healthcheck 用，无敏感数据）
- 其余 http 请求必须带 `Authorization: Bearer <token>`，命中后把 consumer 名
  写进 contextvar（kb_feedback 据此归因）与 scope["state"]
"""

from __future__ import annotations

import json
from contextvars import ContextVar
from typing import Awaitable, Callable

current_consumer: ContextVar[str] = ContextVar("kb_mcp_consumer", default="")

_SCOPE = dict
_Send = Callable[[dict], Awaitable[None]]
_Receive = Callable[[], Awaitable[dict]]


def parse_tokens(raw: str) -> dict[str, str]:
    """'sage=abc,dsh=def' → {'abc': 'sage', 'def': 'dsh'}；非法项静默跳过。"""
    out: dict[str, str] = {}
    for pair in (raw or "").split(","):
        pair = pair.strip()
        if not pair or "=" not in pair:
            continue
        name, _, token = pair.partition("=")
        name, token = name.strip(), token.strip()
        if name and token:
            out[token] = name
    return out


def _bearer_token(scope: _SCOPE) -> str | None:
    for key, value in scope.get("headers", []):
        if key == b"authorization":
            text = value.decode("latin-1")
            if text.lower().startswith("bearer "):
                return text[7:].strip() or None
    return None


async def _json_response(send: _Send, status: int, obj: dict) -> None:
    body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
    await send({
        "type": "http.response.start",
        "status": status,
        "headers": [
            (b"content-type", b"application/json; charset=utf-8"),
            (b"content-length", str(len(body)).encode()),
        ],
    })
    await send({"type": "http.response.body", "body": body})


class ConsumerAuthMiddleware:
    """包在 MCP ASGI app 外层：healthz 放行，其余要求 Bearer token。"""

    def __init__(self, app, tokens: dict[str, str]) -> None:
        self.app = app
        self.tokens = tokens

    async def __call__(self, scope: _SCOPE, receive: _Receive, send: _Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        if scope.get("path") == "/healthz":
            await _json_response(send, 200, {"ok": True, "service": "kb-nativo-mcp"})
            return
        consumer = self.tokens.get(_bearer_token(scope) or "")
        if consumer is None:
            await _json_response(send, 401, {"error": "unauthorized"})
            return
        scope.setdefault("state", {})["consumer"] = consumer
        ctx = current_consumer.set(consumer)
        try:
            await self.app(scope, receive, send)
        finally:
            current_consumer.reset(ctx)

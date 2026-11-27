"""kb_mcp 鉴权中间件测试：401/200/healthz/consumer 归因。"""

import json

import pytest
from starlette.applications import Starlette
from starlette.responses import PlainTextResponse
from starlette.routing import Route
from starlette.testclient import TestClient

from kb_mcp.auth import ConsumerAuthMiddleware, current_consumer, parse_tokens

TOKENS = {"tok-sage": "sage", "tok-dsh": "dsh"}


def _app() -> Starlette:
    async def whoami(request):
        return PlainTextResponse(current_consumer.get())
    return Starlette(routes=[Route("/whoami", whoami)])


@pytest.fixture()
def client():
    return TestClient(ConsumerAuthMiddleware(_app(), TOKENS))


def test_parse_tokens():
    # partition 只切第一个 =："x=y=z" → name=x, token="y=z"
    assert parse_tokens("sage=abc, dsh=def,,bad,x=y=z") == {
        "abc": "sage", "def": "dsh", "y=z": "x",
    }
    assert parse_tokens("") == {}
    assert parse_tokens("noequals,, =v,k=") == {}


def test_healthz_open(client):
    r = client.get("/healthz")
    assert r.status_code == 200
    assert r.json()["ok"] is True


def test_no_token_401(client):
    assert client.get("/whoami").status_code == 401


def test_bad_token_401(client):
    r = client.get("/whoami", headers={"Authorization": "Bearer wrong"})
    assert r.status_code == 401


def test_non_bearer_401(client):
    r = client.get("/whoami", headers={"Authorization": "tok-sage"})
    assert r.status_code == 401


def test_valid_token_sets_consumer(client):
    r = client.get("/whoami", headers={"Authorization": "Bearer tok-sage"})
    assert r.status_code == 200
    assert r.text == "sage"


def test_second_consumer(client):
    r = client.get("/whoami", headers={"Authorization": "Bearer tok-dsh"})
    assert r.text == "dsh"


def test_consumer_reset_after_request(client):
    client.get("/whoami", headers={"Authorization": "Bearer tok-sage"})
    assert current_consumer.get() == ""

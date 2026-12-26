"""La IP que usan los límites de intentos no debe poder elegirla el visitante."""
import os

os.environ["DATABASE_URL"] = "sqlite://"

import pytest
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient
from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware

from core.ratelimit import RateLimiter, client_ip
from routers import demo_requests

REAL = "192.0.2.10"


@pytest.fixture
def client(monkeypatch):
    monkeypatch.delenv("DISABLE_RATE_LIMIT", raising=False)
    monkeypatch.setattr(demo_requests, "_request_times", {})
    limiter = RateLimiter(max_hits=2, window_seconds=900)
    app = FastAPI()

    @app.get("/login")
    def login(ip: str = Depends(client_ip)):
        limiter.hit(ip)
        return ip

    @app.get("/demo", dependencies=[Depends(demo_requests._enforce_rate_limit)])
    def demo():
        return "ok"

    # Igual que el comando de arranque de Render: --proxy-headers --forwarded-allow-ips="*"
    return TestClient(ProxyHeadersMiddleware(app, trusted_hosts="*"))


@pytest.mark.parametrize("path, limit", [("/login", 2), ("/demo", demo_requests.RATE_LIMIT)])
def test_changing_x_forwarded_for_does_not_reset_the_limit_on_render(client, monkeypatch, path, limit):
    monkeypatch.setenv("RENDER", "true")
    codes = [
        client.get(path, headers={"X-Forwarded-For": f"203.0.113.{n}", "CF-Connecting-IP": REAL}).status_code
        for n in range(limit + 1)
    ]
    assert codes == [200] * limit + [429]
    # Otro visitante conserva su propio cupo.
    assert client.get(path, headers={"CF-Connecting-IP": "192.0.2.11"}).status_code == 200


@pytest.mark.parametrize("value", [None, "", "no-es-una-ip"])
def test_missing_or_invalid_header_on_render_falls_back_to_the_proxy_ip(client, monkeypatch, value):
    monkeypatch.setenv("RENDER", "true")
    headers = {"X-Forwarded-For": "203.0.113.5"} | ({} if value is None else {"CF-Connecting-IP": value})
    assert client.get("/login", headers=headers).json() == "203.0.113.5"


def test_cloudflare_header_is_ignored_outside_render(client, monkeypatch):
    monkeypatch.delenv("RENDER", raising=False)
    headers = {"X-Forwarded-For": "203.0.113.5", "CF-Connecting-IP": REAL}
    assert client.get("/login", headers=headers).json() == "203.0.113.5"

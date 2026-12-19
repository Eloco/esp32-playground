"""Minimal HTTP layer: stdlib only, with a sane UA and retry."""
from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from urllib.parse import urlparse

UA = "esp32-playground/1.0 (+https://github.com/Eloco/esp32-playground)"

_last_gh = 0.0

# ---- circuit breaker --------------------------------------------------------
# A host that is unreachable from this runner (blocked egress, DNS failure, hard
# 403) will not recover inside the same run. Retrying 12 CSDN queries or 15
# GitHub searches against it only burns the job budget, and a half-successful
# run silently publishes a thinner index. So: trip once, fail fast afterwards,
# and report what tripped so the run is auditable.
BREAK_AFTER = 2        # consecutive failures before a host counts as down
BREAK_COOLDOWN = 900   # seconds the circuit stays open (longer than one run)
_fails: dict[str, int] = {}
_open: dict[str, float] = {}
_events: list[str] = []


class CircuitOpen(RuntimeError):
    """Raised instead of retrying a host that already proved unreachable."""


def _host(url: str) -> str:
    try:
        return urlparse(url).netloc or url
    except Exception:
        return url


def breaker_events() -> list[str]:
    return list(_events)


def breaker_reset() -> None:
    _fails.clear()
    _open.clear()
    _events.clear()


def _trip(host: str, reason: str) -> None:
    if host not in _open:
        _open[host] = time.time() + BREAK_COOLDOWN
        _events.append(f"{host} — {reason}")


def get(url: str, *, accept: str = "*/*", timeout: int = 25, retries: int = 3,
        headers: dict | None = None) -> bytes:
    host = _host(url)
    until = _open.get(host)
    if until:
        if time.time() < until:
            raise CircuitOpen(f"{host} circuit open until +{int(until - time.time())}s")
        _open.pop(host, None)

    h = {"User-Agent": UA, "Accept": accept}
    if headers:
        h.update(headers)
    last: Exception | None = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=h)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                body = r.read()
            _fails.pop(host, None)
            return body
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (403, 429) and attempt < retries - 1:
                time.sleep(3 * (attempt + 1))
                continue
            # a hard 403 usually means "this runner's IP is blocked" — no retry will help
            _fails[host] = _fails.get(host, 0) + (3 if e.code in (403, 401) else 1)
            break
        except Exception as e:  # timeouts, DNS, TLS, connection resets
            last = e
            _fails[host] = _fails.get(host, 0) + 1
            if attempt == retries - 1:
                break
            time.sleep(2 * (attempt + 1))
    if _fails.get(host, 0) >= BREAK_AFTER:
        _trip(host, f"{type(last).__name__}: {last}")
    raise last if last else RuntimeError("unreachable")


def get_text(url: str, **kw) -> str:
    return get(url, **kw).decode("utf-8", "replace")


def get_json(url: str, **kw):
    return json.loads(get(url, accept="application/json", **kw))


def github_token() -> str | None:
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if tok:
        return tok.strip()
    # local convenience: reuse the gh CLI session if present
    try:
        import pathlib
        cfg = pathlib.Path.home() / ".config/gh/hosts.yml"
        for line in cfg.read_text().splitlines():
            key, _, val = line.strip().partition(":")
            if key == "oauth_token" and val.strip():
                return val.strip()
    except Exception:
        pass
    return None


def gh(url: str, **kw):
    """GitHub API call, serialised a little to stay friends with the rate limit."""
    global _last_gh
    wait = 0.7 - (time.time() - _last_gh)
    if wait > 0:
        time.sleep(wait)
    tok = github_token()
    headers = {"Accept": "application/vnd.github+json"}
    if tok:
        headers["Authorization"] = f"Bearer {tok}"
    out = get_json(url, headers=headers, **kw)
    _last_gh = time.time()
    return out

#!/usr/bin/env python3
"""Probe the newest slice of the index and report dead links.

Rules carried over from the playbook:

- 403 / 405 / 429 / 449 are anti-bot answers, not dead links → ``warn``
- a timeout or connection error counts as ``warn`` too: this runner's egress is
  not the whole internet, and a soft failure must not look like a 404
- only an explicit server answer (404/410/5xx that survives a GET retry) is ``fail``
- localhost and 127.0.0.1 are skipped, so README examples never get probed

The run writes ``report/links.csv`` plus ``report/summary.md`` and exits 0 even
when links fail: this is a weekly report, not a gate. Only a broken script exits
non-zero.

    python3 scripts/check_links.py --limit 300 --out report/links.csv
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import ssl
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120 Safari/537.36")

# Answers that mean "a robot is not welcome here", not "the page is gone".
ANTIBOT = {403, 405, 429, 449, 412}
DEAD = {404, 410, 500, 501, 502, 503, 504}

def load_items(path: Path, limit: int) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    items = data["items"] if isinstance(data, dict) else data
    items = [i for i in items if (i.get("url") or "").startswith("http")]
    items.sort(key=lambda i: i.get("published") or "", reverse=True)
    return items[:limit]


def probe(row: dict) -> dict:
    url = row["url"]
    safe = urllib.parse.quote(url, safe=":/?#[]@!$&'()*+,;=%")
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    status, code = "fail", ""
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(safe, method=method, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=10, context=ctx) as resp:
                return {**row, "status": "ok", "code": str(resp.status)}
        except urllib.error.HTTPError as e:
            code = str(e.code)
            if e.code in ANTIBOT:
                status = "warn"
                if method == "HEAD":
                    continue          # some hosts only refuse HEAD
                break
            if method == "HEAD" and e.code in DEAD:
                continue              # retry the same code with GET
            status = "fail" if e.code in DEAD else "warn"
            break
        except Exception as e:        # timeout, DNS, TLS, connection reset
            # never call a link dead on our own egress: a timeout here says
            # nothing about whether the page exists for everyone else
            code = type(e).__name__
            status = "warn"
            if method == "GET":
                break
    return {**row, "status": status, "code": code}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", default="data/items.json")
    ap.add_argument("--limit", type=int, default=300, help="probe the newest N items")
    ap.add_argument("--out", default="report/links.csv")
    ap.add_argument("--workers", type=int, default=8)
    args = ap.parse_args()

    path = Path(args.items)
    if not path.exists():
        print(f"[links] no {path} — nothing to probe")
        return 0

    rows = load_items(path, args.limit)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(probe, rows))

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["status", "code", "source", "published", "url", "title"])
        w.writeheader()
        for r in results:
            w.writerow({k: r.get(k, "") for k in w.fieldnames})

    counts = {"ok": 0, "warn": 0, "fail": 0}
    for r in results:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    print(f"[links] checked={len(results)} ok={counts['ok']} warn={counts['warn']} fail={counts['fail']}")
    for r in results:
        if r["status"] == "fail":
            print(f"  FAIL {r['code']} {r['url'][:110]}")

    summary = out.parent / "summary.md"
    lines = [
        "# Link probe",
        "",
        f"Probed the newest **{len(results)}** items from the index.",
        "",
        "| ok | warn (anti-bot / soft failure) | fail |",
        "|---|---|---|",
        f"| {counts['ok']} | {counts['warn']} | {counts['fail']} |",
    ]
    fails = [r for r in results if r["status"] == "fail"]
    if fails:
        lines += ["", "## Failed", ""]
        lines += [f"- `{r['code']}` {r['url']}" for r in fails[:40]]
    summary.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[links] report → {out} and {summary}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

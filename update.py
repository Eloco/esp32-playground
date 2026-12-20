#!/usr/bin/env python3
"""One entry point: collect, rank, render.

    python3 update.py              # full run (writes data/ and public/)
    python3 update.py --offline    # rebuild site from data/items.json
    python3 update.py --allow-drop # bypass the 50% volume-drop guard

Data is kept out of the code branch: `data/` is git-ignored on `main` and mirrored
to the single-commit `data` branch by CI, so the repo never accumulates snapshots.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from playground.score import build, summarise          # noqa: E402
from playground.site import build_site                  # noqa: E402
from playground.sources import collect_all               # noqa: E402
from playground.validate import sanitize                 # noqa: E402

BASE = "https://eloco.github.io/esp32-playground"
HISTORY_KEEP = 120          # 120 runs x 6h = 30 days
DROP_GUARD = 0.5            # fail if the index shrinks below 50% of the previous run
WARN_GUARD = 0.8            # warn-only below 80%


def key_of(item: dict) -> str:
    return item.get("url") or item.get("title") or ""


def fingerprint(items: list) -> str:
    """Stable hash of the facts, ignoring fields recomputed from "now"."""
    rows = sorted(f"{i.get('url')}|{i.get('title')}|{i.get('published')}|{bool(i.get('title_zh'))}|{bool(i.get('title_ru'))}" for i in items)
    return hashlib.sha1("\n".join(rows).encode("utf-8")).hexdigest()


def delta_of(prev: list, cur: list) -> dict:
    """New / updated / gone, keyed by url. `updated` = same url, changed payload."""
    p = {key_of(i): i for i in prev}
    c = {key_of(i): i for i in cur}
    added = [k for k in c if k not in p]
    gone = [k for k in p if k not in c]
    updated = [k for k in c if k in p
               and json.dumps(p[k], sort_keys=True) != json.dumps(c[k], sort_keys=True)]
    return {"added": len(added), "updated": len(updated), "removed": len(gone)}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true", help="skip network, reuse data/items.json")
    ap.add_argument("--min-items", type=int, default=200,
                    help="if a live run collects fewer items than this, keep the committed index")
    ap.add_argument("--allow-drop", action="store_true", help="bypass the volume-drop guard")
    ap.add_argument("--base-url", default=BASE, help="canonical site URL used in feeds")
    args = ap.parse_args()

    data_dir = ROOT / "data"
    data_dir.mkdir(exist_ok=True)
    items_path = data_dir / "items.json"

    prev: list = []
    if items_path.exists():
        try:
            prev = json.loads(items_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print("[warn] unreadable data/items.json, treating as empty")
            prev = []

    if args.offline and items_path.exists():
        items = prev
        print(f"[offline] reused {len(items)} items")
    else:
        raw = collect_all()
        items = build(raw)
        items, vreport = sanitize(items)
        if vreport["dropped"]:
            print(f"[validate] dropped {vreport['dropped']}/{vreport['total']} items")
            for row in vreport["hard"][:10]:
                print(f"  - {row}")
            if vreport["dropped"] > max(5, vreport["total"] * 0.1):
                print(f"[fatal] more than 10% of the index breaks the snapshot rules "
                      f"({vreport['dropped']}/{vreport['total']})", file=sys.stderr)
                return 4
        if len(items) < args.min_items:
            # a runner behind a blocked egress IP can reach only a handful of
            # sources; never let a partial crawl overwrite a full index
            if len(prev) > len(items):
                print(f"[warn] live run got {len(items)} items (< {args.min_items}); "
                      f"keeping {len(prev)} from data/items.json")
                items = prev
            elif not items:
                print("[error] collection returned nothing; keeping existing data")
                return 1
        print(f"[collect] {len(items)} builds from {len(raw)} raw hits")

    # ---- volume guard: a silent source failure must page, not quietly empty the site
    if prev and not args.allow_drop:
        ratio = len(items) / max(len(prev), 1)
        if ratio < DROP_GUARD:
            print(f"[fatal] index dropped to {len(items)} from {len(prev)} ({ratio:.0%}) — "
                  f"below the {DROP_GUARD:.0%} guard; re-run with --allow-drop if intentional",
                  file=sys.stderr)
            return 3
        if ratio < WARN_GUARD:
            print(f"[warn] index shrank to {len(items)} from {len(prev)} ({ratio:.0%}); "
                  f"check source health", file=sys.stderr)

    try:
        from playground.translate import enrich as _translate_enrich
        _translate_enrich(items, data_dir / "translations.json")
    except Exception as e:
        print(f"[warn] translation skipped: {type(e).__name__}: {e}")
    delta = delta_of(prev, items)
    meta = summarise(items)
    build_site(items, meta, ROOT / "public", base=args.base_url)

    # ---- idempotency -------------------------------------------------------
    # age_days and score are recomputed from "now" on every run, so comparing
    # whole payloads would never match. Compare a *fingerprint of the facts*
    # instead: which items exist and what they say. Same index in → no commit,
    # no push. That is what makes several scheduled attempts a day affordable.
    fp = fingerprint(items)
    prev_fp = ""
    prev_status_path = data_dir / "status.json"
    if prev_status_path.exists():
        try:
            prev_fp = json.loads(prev_status_path.read_text(encoding="utf-8")).get("fingerprint", "")
        except json.JSONDecodeError:
            prev_fp = ""
    changed = fp != prev_fp
    (ROOT / ".changed").write_text("1" if changed else "0", encoding="utf-8")

    if not changed:
        print(f"[skip] index unchanged (fingerprint {fp[:8]}, {len(items)} items) — "
              f"no file touched, no commit, no push")
        print(f"[site] {ROOT/'public'} (rebuilt from the same snapshot)")
        return 0

    if args.offline:
        print("[offline] snapshot not written (reuse mode)")
        return 0

    items_path.write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
    now = datetime.now(timezone.utc)
    stamp = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    (data_dir / "status.json").write_text(json.dumps(
        {"generated_at": stamp, "fingerprint": fp, **meta, "delta": delta},
        ensure_ascii=False, indent=1), encoding="utf-8")

    # rolling activity log; the data branch is recreated every run,
    # so this file is the only thing that survives as history
    hist = data_dir / "history.jsonl"
    rows = []
    if hist.exists():
        rows = [x for x in hist.read_text(encoding="utf-8").splitlines() if x.strip()]
    rows.append(json.dumps({"ts": stamp, "total": len(items), "fresh": meta["fresh_count"],
                            **delta}, ensure_ascii=False))
    hist.write_text("\n".join(rows[-HISTORY_KEEP:]) + "\n", encoding="utf-8")

    # conventional commit message for the data branch, plus whatever the
    # breaker had to abandon during the run
    try:
        from playground.http import breaker_events
        tripped = breaker_events()
    except Exception:
        tripped = []
    body = (f"+{delta['added']} ~{delta['updated']} -{delta['removed']} · "
            f"total {len(items)} · fresh {meta['fresh_count']} · "
            f"level {str(meta['level_code']).lower()} {meta['heat']}")
    if tripped:
        body += "\n\nsources skipped:\n" + "\n".join(f"- {t}" for t in tripped)
    (ROOT / ".commit-msg").write_text(f"chore(data): refresh {stamp}\n\n{body}\n", encoding="utf-8")

    print(f"[level] {meta['level']} {meta['level_code']} heat={meta['heat']} "
          f"fresh={meta['fresh_count']} total={meta['total_count']}")
    print(f"[delta] +{delta['added']} ~{delta['updated']} -{delta['removed']}")
    if tripped:
        print("[breaker] " + "; ".join(tripped))
    print(f"[site] {ROOT/'public'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

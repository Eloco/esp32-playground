#!/usr/bin/env python3
"""Turn the shared downloaded ESP32 snapshot into this site's published dataset."""
from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from playground.score import build, summarise

ROOT = Path(__file__).resolve().parent
FINGERPRINT_FIELDS = (
    "url", "title", "summary", "published", "pushed", "image", "source",
    "source_label", "points", "stars", "views", "title_zh", "summary_zh",
    "title_ru", "summary_ru",
)


def fingerprint(items: list[dict]) -> str:
    rows = sorted(json.dumps({key: item.get(key) for key in FINGERPRINT_FIELDS},
                             ensure_ascii=False, sort_keys=True, separators=(",", ":"))
                  for item in items)
    return hashlib.sha256("\n".join(rows).encode("utf-8")).hexdigest()


def delta_of(previous: list[dict], current: list[dict]) -> dict:
    old = {item.get("url") or item.get("title") or "": item for item in previous}
    new = {item.get("url") or item.get("title") or "": item for item in current}
    return {
        "added": sum(key not in old for key in new),
        "updated": sum(key in old and old[key] != item for key, item in new.items()),
        "removed": sum(key not in new for key in old),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, required=True,
                        help="items.json from open-source-downloads/data branch")
    parser.add_argument("--data-dir", type=Path, required=True,
                        help="this repository's data branch directory")
    parser.add_argument("--min-items", type=int, default=200)
    parser.add_argument("--allow-drop", action="store_true")
    args = parser.parse_args()

    changed_path = ROOT / ".changed"
    message_path = ROOT / ".commit-msg"
    try:
        raw = json.loads(args.snapshot.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        parser.error(f"cannot read shared download snapshot: {exc}")
    if not isinstance(raw, list):
        parser.error("shared snapshot must contain a JSON array")

    data_dir = args.data_dir.resolve()
    data_dir.mkdir(parents=True, exist_ok=True)
    items_path = data_dir / "items.json"
    status_path = data_dir / "status.json"
    previous: list[dict] = []
    previous_status: dict = {}
    if items_path.exists():
        try:
            previous = json.loads(items_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            pass
    if status_path.exists():
        try:
            previous_status = json.loads(status_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            pass

    items = build(raw)
    if len(items) < args.min_items and not args.allow_drop:
        if previous:
            print(f"[skip] snapshot has {len(items)} items; keeping {len(previous)} site items")
            changed_path.write_text("0", encoding="utf-8")
            return 0
        if len(items) < args.min_items:
            print(f"[error] initial snapshot has only {len(items)} items")
            return 1

    if previous and not args.allow_drop:
        ratio = len(items) / max(len(previous), 1)
        if ratio < 0.5:
            print(f"[error] site index fell to {len(items)} from {len(previous)}; keeping old data")
            return 1
        if ratio < 0.8:
            print(f"[warn] site index count fell to {len(items)} from {len(previous)}")

    fp = fingerprint(items)
    if fp == previous_status.get("fingerprint"):
        changed_path.write_text("0", encoding="utf-8")
        print(f"[skip] no published site facts changed ({len(items)} items)")
        return 0

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    delta = delta_of(previous, items)
    meta = summarise(items)
    items_path.write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
    status = {"generated_at": now, "fingerprint": fp, "delta": delta, **meta}
    status_path.write_text(json.dumps(status, ensure_ascii=False, indent=1), encoding="utf-8")

    history_path = data_dir / "history.jsonl"
    history = []
    if history_path.exists():
        history = [line for line in history_path.read_text(encoding="utf-8").splitlines()
                   if line.strip()]
    history.append(json.dumps({"ts": now, "total": len(items),
                               "fresh": meta["fresh_count"], **delta}, ensure_ascii=False))
    history_path.write_text("\n".join(history[-120:]) + "\n", encoding="utf-8")
    body = (f"+{delta['added']} ~{delta['updated']} -{delta['removed']} · "
            f"total {len(items)} · fresh {meta['fresh_count']} · "
            f"level {meta['level_code'].lower()} {meta['heat']}")
    message_path.write_text(f"chore(data): refresh {now}\n\n{body}\n", encoding="utf-8")
    changed_path.write_text("1", encoding="utf-8")
    print(f"[prepared] {len(items)} site items; +{delta['added']} "
          f"~{delta['updated']} -{delta['removed']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

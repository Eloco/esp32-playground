"""Snapshot rules, applied to every item before a run is allowed to publish.

The six hard rules (see repo-playbook) mapped onto this index:

  1. ``url`` present, unique, ``http(s)`` only
  2. required fields present: title, url, source, score, categories
  3. ``source`` from a closed vocabulary — a typo must not invent a new source
  4. ``categories`` drawn from the thirteen-category vocabulary
  5. ``score`` a number inside 0..10
  6. a non-empty ``published`` parses as ISO-8601 UTC

Hard failures drop the item: bad data must never reach a published table.
Soft findings (no date on a source that publishes none, no summary, no image)
are counted and printed but never block.

Run standalone for a visible check in CI:

    python3 -m playground.validate
"""
from __future__ import annotations

import json
import re
from pathlib import Path

SOURCES = frozenset({
    "hackaday", "adafruit", "cnx", "rnt", "hn", "github", "csdn",
    "juejin", "bilibili", "habr", "heise", "linuxgizmos", "embedded",
})

CATEGORIES = frozenset({
    "audio", "display", "handheld", "home", "input", "misc", "radio",
    "retro", "robot", "security", "systems", "vision", "wearable",
})

REQUIRED = ("title", "url", "source", "score", "categories")

URL_RE = re.compile(r"^https?://[^\s]+$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")

MAX_REPORTED = 20


def check(item: dict) -> tuple[list[str], list[str]]:
    """Return (hard problems, soft findings) for one item."""
    hard: list[str] = []
    soft: list[str] = []

    for field in REQUIRED:
        value = item.get(field)
        if value is None or value == "" or (field == "categories" and not value):
            hard.append(f"missing {field}")

    url = (item.get("url") or "").strip()
    if url and not URL_RE.match(url):
        hard.append(f"url not http(s): {url[:60]}")

    src = item.get("source")
    if src and src not in SOURCES:
        hard.append(f"unknown source: {src!r}")

    cats = item.get("categories")
    if cats is not None:
        if not isinstance(cats, list) or not 1 <= len(cats) <= 3:
            hard.append(f"categories must be a list of 1..3, got {cats!r}"[:80])
        else:
            stray = [c for c in cats if c not in CATEGORIES]
            if stray:
                hard.append(f"categories outside vocabulary: {stray}")

    score = item.get("score")
    if score is not None:
        if not isinstance(score, (int, float)) or isinstance(score, bool) or not 0 <= score <= 10:
            hard.append(f"score outside 0..10: {score!r}")

    published = item.get("published") or ""
    if published and not DATE_RE.match(published):
        hard.append(f"published not ISO-8601 UTC: {published[:30]}")
    elif not published:
        soft.append("no published date")

    if not (item.get("summary") or "").strip():
        soft.append("no summary")
    if not (item.get("image") or "").strip():
        soft.append("no image")

    return hard, soft


def sanitize(items: list[dict]) -> tuple[list[dict], dict]:
    """Drop items that break a hard rule; report everything that was found."""
    kept: list[dict] = []
    seen: set[str] = set()
    hard_rows: list[str] = []
    soft_counts: dict[str, int] = {}
    dropped = 0

    for item in items:
        hard, soft = check(item)
        url = (item.get("url") or "").strip()
        if url and url in seen:
            hard.append("duplicate url")
        if hard:
            dropped += 1
            label = (item.get("title") or url or "?")[:50]
            for reason in hard:
                if len(hard_rows) < MAX_REPORTED:
                    hard_rows.append(f"{label} — {reason}")
        else:
            seen.add(url)
            kept.append(item)
        for finding in soft:
            soft_counts[finding] = soft_counts.get(finding, 0) + 1

    return kept, {
        "total": len(items),
        "kept": len(kept),
        "dropped": dropped,
        "hard": hard_rows,
        "soft": soft_counts,
    }


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    path = root / "data" / "items.json"
    if not path.exists():
        print("[validate] no data/items.json (nothing collected yet) — skipped")
        return 0

    items = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(items, dict) and "items" in items:
        items = items["items"]
    kept, report = sanitize(items)

    print(f"[validate] {report['total']} items · {report['kept']} kept · {report['dropped']} dropped")
    for finding, count in sorted(report["soft"].items(), key=lambda kv: -kv[1]):
        print(f"  soft  {finding}: {count}")
    for row in report["hard"]:
        print(f"  hard  {row}")

    if report["dropped"]:
        print(f"[validate] FAIL — {report['dropped']} items break a hard rule")
        return 1
    print("[validate] ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Render the public site from the data snapshot distributed to this repository."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from playground.score import build, summarise  # noqa: E402
from playground.site import build_site  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data",
                        help="directory containing items.json from the data branch")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "public")
    parser.add_argument("--base-url", default="https://eloco.github.io/esp32-playground")
    args = parser.parse_args()

    items_path = args.data_dir / "items.json"
    if not items_path.is_file():
        print(f"[error] missing data snapshot: {items_path}", file=sys.stderr)
        return 1
    try:
        raw = json.loads(items_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[error] cannot read data snapshot: {exc}", file=sys.stderr)
        return 1
    if not isinstance(raw, list):
        print("[error] data/items.json must contain a JSON array", file=sys.stderr)
        return 1

    items = build(raw)
    meta = summarise(items)
    build_site(items, meta, args.output_dir, base=args.base_url)
    print(f"[render] {len(items)} items → {args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

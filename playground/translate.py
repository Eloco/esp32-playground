"""Build-time title/summary translation with a persistent cache.

Free endpoints, tried in order; failures just leave the original text.
Cache lives in data/translations.json (carried on the data branch), so each
run only translates new items plus a bounded backfill slice.

Parallel: 12 workers, title+summary in one request per target language.
Attempted targets are remembered (``_done``) so items already in the target
language (Chinese cards for zh, Habr for ru) do not eat the backfill cap
again on every run — that was why coverage crawled.
"""
from __future__ import annotations

import hashlib
import os
import json
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CJK = re.compile(r"[\u4e00-\u9fff]")
CYRILLIC = re.compile(r"[\u0400-\u04ff]")
KANA = re.compile(r"[\u3040-\u30ff]")
TARGETS = [("zh", "zh-CN"), ("ja", "ja"), ("ru", "ru")]
CAP_PER_RUN = 400
WORKERS = 12
SEP = "\n@@@\n"
_throttle = threading.Semaphore(WORKERS)


def _get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "esp32-playground/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read()


def _google(text: str, tl: str) -> str | None:
    q = urllib.parse.urlencode({"client": "gtx", "sl": "auto", "tl": tl, "dt": "t", "q": text})
    data = json.loads(_get(f"https://translate.googleapis.com/translate_a/single?{q}"))
    out = "".join(seg[0] for seg in data[0] if seg and seg[0])
    return out or None


def _mymemory(text: str, tl: str) -> str | None:
    pair = "en|zh-CN" if tl.startswith("zh") else f"en|{tl}"
    params = {"q": text, "langpair": pair}
    contact = os.environ.get("MYMEMORY_EMAIL")
    if contact:
        params["de"] = contact
    q = urllib.parse.urlencode(params)
    data = json.loads(_get(f"https://api.mymemory.translated.net/get?{q}"))
    out = (data.get("responseData") or {}).get("translatedText") or ""
    if "MYMEMORY WARNING" in out or "INVALID" in out:
        return None
    return out or None


def _call(text: str, tl: str) -> str | None:
    for attempt in range(3):
        for fn in (_google, _mymemory):
            try:
                out = fn(text, tl)
                if out:
                    return out
            except urllib.error.HTTPError as e:
                if e.code in (429, 503):
                    time.sleep(2 * (attempt + 1))
                continue
            except Exception:
                continue
    return None


def _already(text: str, tl: str) -> bool:
    if tl.startswith("zh"):
        return bool(CJK.search(text))
    if tl.startswith("ja"):
        return bool(KANA.search(text))
    return bool(CYRILLIC.search(text))


def _translate_item(it: dict, missing: list) -> dict:
    entry: dict = {}
    for suffix, tl in missing:
        fields = [f for f in ("title", "summary")
                  if (it.get(f) or "").strip() and not _already(it[f], tl)]
        if fields:
            joined = SEP.join(it[f].strip()[:480] for f in fields)
            out = _call(joined, tl)
            if out:
                parts = [p.strip() for p in out.split("@@@")]
                if len(parts) == len(fields):
                    for f, p in zip(fields, parts):
                        if p and p.lower() != it[f].strip().lower():
                            entry[f + "_" + suffix] = p
                else:  # separator mangled: fall back per field
                    for f in fields:
                        o = _call(it[f].strip()[:480], tl)
                        if o and o.strip().lower() != it[f].strip().lower():
                            entry[f + "_" + suffix] = o.strip()
    return entry


def enrich(items: list[dict], cache_path: Path) -> int:
    cache: dict = {}
    if cache_path.exists():
        try:
            cache = json.loads(cache_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            cache = {}
    jobs = []
    for it in items:
        key = hashlib.sha1((it.get("url") or "").encode()).hexdigest()[:16]
        entry = cache.get(key) or {}
        done_targets = set(entry.get("_done") or [])
        # legacy entries: a present *_zh/*_ru counts as attempted
        for suffix, _tl in TARGETS:
            if any(k.endswith("_" + suffix) for k in entry):
                done_targets.add(suffix)
        missing = [t for t in TARGETS if t[0] not in done_targets]
        if missing and len(jobs) < CAP_PER_RUN:
            jobs.append((key, it, missing, entry))
        elif entry:
            it.update({k: v for k, v in entry.items() if v and not k.startswith("_")})
    if jobs:
        with ThreadPoolExecutor(max_workers=WORKERS) as pool:
            results = list(pool.map(lambda j: _translate_item(j[1], j[2]), jobs))
        for (key, it, missing, entry), new in zip(jobs, results):
            entry = dict(entry)
            entry.update(new)
            entry["_done"] = sorted(set(entry.get("_done") or []) | {t[0] for t in missing})
            cache[key] = entry
            it.update({k: v for k, v in entry.items() if v and not k.startswith("_")})
    cache_path.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
    print(f"[translate] {len(jobs)} attempted ({WORKERS} workers), cache {len(cache)} entries")
    return len(jobs)

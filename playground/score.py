"""Rank builds by "how much do I want to build this", and rate the week."""
from __future__ import annotations

import math
from datetime import datetime, timezone

LEVELS = [
    (0, ("QUIET", "Quiet", "安静", "静か", "هادئ", "Тихо")),
    (1, ("PICKUP", "Pickup", "有货", "動きはじめ", "بداية", "Оживление")),
    (2, ("BUSY", "Busy", "热闹", "にぎやか", "مزدحم", "Активно")),
    (3, ("CARNIVAL", "Carnival", "狂欢", "お祭り", "كرنفال", "Карнавал")),
]


def age_days(iso: str) -> float | None:
    if not iso:
        return None
    try:
        dt = datetime.strptime(iso, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        return None
    return (datetime.now(timezone.utc) - dt).total_seconds() / 86400


def score(item: dict) -> float:
    src = item.get("source")
    age = age_days(item.get("published", ""))

    if src == "hackaday":
        # already edited by a human who decided it was worth writing up
        s = 4.0
        if age is not None and age <= 7:
            s += 1.6
        elif age is not None and age <= 21:
            s += 0.8
    elif src == "adafruit":
        s = 3.2 + (1.0 if age is not None and age <= 7 else 0.0)
    elif src == "rnt":
        s = 3.0 + (1.0 if age is not None and age <= 7 else 0.0)
    elif src == "cnx":
        s = 2.8 + (0.9 if age is not None and age <= 7 else 0.0)
    elif src == "bilibili":
        # a video means somebody filmed the thing working
        s = 2.5 + (0.8 if age is not None and age <= 30 else 0.0)
        s += min(0.4, math.log10(max(item.get("views") or 1, 1)) * 0.2)
    elif src == "juejin":
        # short, edited Chinese engineering posts
        s = 2.6 + (0.9 if age is not None and age <= 30 else 0.0)
        s += min(0.4, math.log10(max(item.get("views") or 1, 1)) * 0.2)
    elif src == "csdn":
        # high volume, mixed quality: ranked below every editorial source
        s = 1.9 + (0.4 if age is not None and age <= 30 else 0.0)
        s += min(0.3, math.log10(max(item.get("views") or 1, 1)) * 0.15)
    elif src == "habr":
        # Russian engineering community, long-form build write-ups
        s = 3.0 + (0.9 if age is not None and age <= 14 else 0.0)
    elif src == "heise":
        s = 2.7 + (0.8 if age is not None and age <= 14 else 0.0)
    elif src in ("linuxgizmos", "embedded"):
        s = 2.4 + (0.7 if age is not None and age <= 14 else 0.0)
    elif src == "hn":
        pts = item.get("points", 0)
        s = 1.8 + min(2.2, math.log10(max(pts, 1)) * 1.4)
        if item.get("title", "").lower().startswith("show hn"):
            s += 0.5
    elif src == "github":
        stars = item.get("stars", 0)
        s = 1.0 + min(2.5, math.log10(max(stars, 1)) * 1.15)
        # recency boost follows last push, not creation: an old repo
        # actively developed this month is more copyable than a new dead one
        pushed_age = age_days(item.get("pushed", ""))
        eff = min([a for a in (age, pushed_age) if a is not None], default=None)
        if eff is not None:
            s += 0.6 * max(0.0, 1 - min(eff, 365) / 365)
    else:
        s = 1.0

    if item.get("summary"):
        s += 0.2
    # "fun" proxies: a photo/demo means a finished object, not a repo skeleton
    if item.get("image"):
        s += 0.35
    blob = f"{item.get('title','')} {item.get('summary','')}".lower()
    if any(w in blob for w in ("demo", "video", "watch", "build log", "3d print", "enclosure")):
        s += 0.25
    if any(w in blob for w in ("sdk", "framework", "library", "driver", "toolchain", "protocol stack")):
        s -= 0.5
    n_cats = len(item.get("categories") or [])
    s += min(0.6, 0.2 * max(0, n_cats - 1))
    return round(s, 2)


def _tokens(title: str) -> set:
    import re
    stop = {"the", "a", "an", "with", "for", "and", "using", "esp32", "esp8266",
            "show", "hn", "build", "built", "make", "makes", "your", "this"}
    return {w for w in re.findall(r"[a-z0-9]+", title.lower()) if len(w) > 2 and w not in stop}


def build(raw: list[dict]) -> list[dict]:
    from .classify import classify

    out, seen, seen_tokens = [], set(), []
    for it in raw:
        key = (it.get("title") or "").strip().lower()[:60]
        url = (it.get("url") or "").strip()
        if not key or not url or url in seen or key in seen:
            continue
        # cross-source dedup: same build covered by Hackaday and HN under
        # different titles; token-set Jaccard >= 0.55 counts as the same build
        toks = _tokens(it.get("title") or "")
        if toks and any(len(toks & t) / max(1, len(toks | t)) >= 0.55 for t in seen_tokens):
            continue
        seen.add(url)
        seen.add(key)
        seen_tokens.append(toks)
        it = dict(it)
        it["categories"] = classify(it)
        it["score"] = score(it)
        it["age_days"] = age_days(it.get("published", ""))
        out.append(it)
    out.sort(key=lambda x: (-x["score"], x["title"].lower()))
    return out


def summarise(items: list[dict], fresh_days: int = 7) -> dict:
    fresh = [i for i in items if (i.get("age_days") or 999) <= fresh_days]
    n = len(fresh)
    lv = 3 if n >= 15 else 2 if n >= 8 else 1 if n >= 4 else 0
    avg = sum(i["score"] for i in fresh) / n if n else 0.0
    heat = round(min(10.0, n * 0.55 + avg * 0.45), 2)

    counts: dict[str, int] = {}
    for i in items:
        for c in i["categories"]:
            counts[c] = counts.get(c, 0) + 1

    return {
        "level": lv,
        "level_code": LEVELS[lv][1][0],
        "level_en": LEVELS[lv][1][1],
        "level_zh": LEVELS[lv][1][2],
        "level_ja": LEVELS[lv][1][3],
        "level_ar": LEVELS[lv][1][4],
        "level_ru": LEVELS[lv][1][5],
        "heat": heat,
        "fresh_count": n,
        "total_count": len(items),
        "categories": dict(sorted(counts.items(), key=lambda kv: -kv[1])),
    }

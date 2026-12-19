# ESP32 Playground Index

[![Latest release](https://img.shields.io/github/v/release/Eloco/esp32-playground?label=release)](https://github.com/Eloco/esp32-playground/releases)
[![Index size](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FEloco%2Fesp32-playground%2Fdata%2Fdata%2Fstatus.json&query=%24.total_count&label=builds&color=blue)](https://github.com/Eloco/esp32-playground/tree/data)
[![Last snapshot](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FEloco%2Fesp32-playground%2Fdata%2Fdata%2Fstatus.json&query=%24.generated_at&label=updated&color=brightgreen)](https://github.com/Eloco/esp32-playground/tree/data)
[![update](https://github.com/Eloco/esp32-playground/actions/workflows/update.yml/badge.svg)](https://github.com/Eloco/esp32-playground/actions/workflows/update.yml)

[English](README.md) · [中文](README.zh.md) · [日本語](README.ja.md) · [العربية](README.ar.md) · [Русский](README.ru.md)

**What people are actually building with ESP32 this week.**

A weekly index of *finished, copyable* ESP32 builds — desk gadgets, handhelds, robots,
home hacks, OS ports.

**Live site → https://eloco.github.io/esp32-playground/**
&nbsp;·&nbsp; [中文](https://eloco.github.io/esp32-playground/?lang=zh) &nbsp;·&nbsp;
[日本語](https://eloco.github.io/esp32-playground/?lang=ja) &nbsp;·&nbsp;
[العربية](https://eloco.github.io/esp32-playground/?lang=ar) (RTL) &nbsp;·&nbsp;
[Русский](https://eloco.github.io/esp32-playground/?lang=ru)

<img src="docs/screenshot-en.png" width="49%" alt="English"> <img src="docs/screenshot-ar.png" width="49%" alt="Arabic (RTL)">

---

## What it collects

Thirteen sources, ~2 100 items on a full run, refreshed every six hours.

| Source | What it contributes | Why |
| --- | --- | --- |
| **Hackaday** — tags `esp32` (8 archive pages), `esp8266`, `esphome`, `home-assistant`, `wled` | Editor-picked finished builds | Every item is a thing somebody actually completed and photographed. Highest signal per entry. |
| **Adafruit Blog** — `esp32`, `esp8266` | Demos, teardowns, product-adjacent builds | Fills the gap between hobby blog and vendor announcement. |
| **CNX Software** — `esp32`, `esp8266` | Board launches with real pinouts | Catches new silicon the day it ships. |
| **Random Nerd Tutorials** — main feed, ESP-filtered | End-to-end walkthroughs | The most copyable format there is: wiring + code + result. |
| **Hacker News** — Algolia across 12 queries, 90-day window | Technical discussion, `Show HN` launches | Catches work before the blogs write it up. |
| **GitHub** — 13 topics (`esp32`, `esp8266`, `esp32-s3/c3/c6/p4/s2`, `esphome`, `esp32-cam`, `m5stack`, `wled`, `tasmota`, `home-assistant`) + 2 name/description searches | Cloneable repositories | The only source that gives you code. |
| **CSDN** — search API, 6 queries × 2 pages | The largest body of Chinese ESP32 write-ups | 200k+ Chinese ESP32 posts exist and almost none reach English feeds. Ranked below every editorial source: quality varies wildly. |
| **Juejin** — search API, 4 queries | Shorter, better-edited Chinese engineering posts | Higher signal than CSDN, a tenth of the volume. |
| **Bilibili** — WBI-signed search API, 6 queries × 2 pages | Chinese build videos — the thing actually running on camera | A video is the hardest thing to fake, so it ranks above every text source: `2.5` base. |
| **Habr** — search RSS `esp32`, `esp8266` | Russian long-form build write-ups | The Russian-speaking maker scene is large and almost never reaches English feeds. |
| **heise** — main Atom feed, ESP-filtered | German maker/tech press | Europe's biggest DIY-electronics publisher. |
| **LinuxGizmos** — main feed, ESP-filtered | Board and module launches | Catches Espressif-module products early. |
| **Embedded.com** — main feed, ESP-filtered | Embedded industry coverage | Vendor-side view of new silicon. |

Libraries, SDKs, drivers, BSPs and frameworks are filtered out — this is an index of
projects*, not of infrastructure.

## Thirteen categories

`Systems & Ports` · `Displays & Lights` · `Handhelds & Games` · `Retro & Terminals` ·
`Audio & Synth` · `Radio & Comms` · `Robots & Motion` · `Home & Environment` ·
`Tools & Security` · `Input Devices` · `Wearables` · `Vision` · `Other`

Classification looks only at the title and summary. GitHub topics are ignored on purpose:
every ESP32 repository carries `esp32`, `wifi` and `iot`, so topics would tag the entire
list "Radio & Comms".

## Ranking

Ordering only — this is not a quality score.

| Source | Base | Boost |
| --- | --- | --- |
| Hackaday | 4.0 | +1.6 if ≤7 days old, +0.8 if ≤21 |
| Hacker News | 1.8 + log10(points)×1.4 (cap 2.2) | +0.5 for `Show HN` |
| GitHub | 1.0 + log10(stars)×1.15 (cap 2.5) | up to +0.6 decaying by repo age |
| Bilibili | 2.5 | +0.8 if ≤30 days, +log10(plays)×0.2 |
| Juejin | 2.6 | +0.9 if ≤30 days, +log10(views)×0.2 |
| CSDN | 1.9 | +0.4 if ≤30 days, +log10(views)×0.15 |
| Habr | 3.0 | +0.9 if ≤14 days |
| heise | 2.7 | +0.8 if ≤14 days |
| LinuxGizmos / Embedded.com | 2.4 | +0.7 if ≤14 days |

A description adds `+0.2`, each extra category `+0.2` (cap `+0.6`).

Three sort modes on the site: **Top** (score order), **Latest** (by publish date), and
**Discover** — interestingness-weighted random sampling (Efraimidis–Spirakis,
`key = u^(1/w)` with `w = score² × freshness decay (45-day half-life, floor 0.15) × 1.4 if it has a photo`),
so strong builds surface often but old gems still get found. "Shuffle" re-rolls.

Titles and summaries are machine-translated to Chinese and Russian at build time (cached in
`data/translations.json` on the data branch; only new items are translated each run).
Switching the UI to 中文 or Русский shows the translation, English shows the original.

The **week level** is driven by how many *new* builds appeared in the last 7 days:

| Level | Name | New builds / 7d |
| --- | --- | --- |
| 0 | Quiet | < 4 |
| 1 | Pickup | 4 – 7 |
| 2 | Busy | 8 – 14 |
| 3 | Carnival | ≥ 15 |

## Endpoints

Everything the site shows is also published as plain files — no key, no CORS games.

| Path | Purpose |
| --- | --- |
| `/api/items.json` | Every indexed build, ranked |
| `/api/latest.json` | Only the last 7 days |
| `/api/meta.json` | Level, heat, counts, category breakdown |
| `/api/i18n.json` | UI strings in `en`, `zh`, `ja`, `ar`, `ru` |
| `/feed.xml` | RSS 2.0, newest 50 |
| `/atom.xml` | Atom, newest 50 |
| `/llms.txt` | One-file orientation for agents |
| `/level.txt` | `2|7.68|BUSY|Cheap LED Clock Fixed by New ESP32` |
| `/sitemap.xml`, `/robots.txt` | Crawling |

`level.txt` exists so a microcontroller can render the whole state in one HTTP GET:
`<level>|<heat>|<CODE>|<ascii brief>`. Level `0`–`3` maps to Quiet / Pickup / Busy / Carnival.

Every item carries its own `source`, so `api/items.json` can be filtered by origin. Cards stay in their original language; titles and summaries also carry machine translations cached at build time, and a card shows in the UI language when a translation exists.

### For agents

Read `llms.txt` first — it describes the schema, the level contract and the current
status. Then pull `api/latest.json`. Every item carries its own `url`, so cite the
project itself rather than this index.

## Run it locally

Pure Python 3.10+, standard library only. No `pip install`.

```bash
python3 update.py            # collect → rank → data/ + public/
python3 update.py --offline  # rebuild the site from data/items.json
python3 -m http.server -d public 8000
```

A GitHub token is picked up from `GITHUB_TOKEN`, `GH_TOKEN`, or an existing
`gh` CLI session (`~/.config/gh/hosts.yml`). Without one the GitHub calls run at
60 requests/hour, which is enough for four queries but leaves no headroom.

```
playground/
  http.py       # stdlib fetch + retry + GitHub auth
  sources.py    # the collectors, all normalised to ISO-8601 UTC
  classify.py   # 13 categories, keyword driven, short tokens are word-bounded
  score.py      # ranking + week level
  i18n.py       # UI strings, en / zh / ja / ar / ru
  site.py       # HTML + feeds + JSON API + llms.txt
  translate.py  # build-time zh/ru translation, cached
update.py       # single entry point
```

## Automation

`.github/workflows/update.yml` runs every six hours (and on demand):

1. restores the previous snapshot from the `data` branch
2. `python3 update.py` — collects, ranks, renders. Two guards:
   - **volume**: refuses to publish if the index shrinks by more than 50% in one run
   - **circuit breaker**: a host that fails twice is skipped for the rest of the run, so a
     blocked source cannot burn the job budget or thin the index silently
3. rewrites the `data` branch as **one commit** — but only when the item fingerprint moved;
   unchanged runs commit nothing
4. publishes `public/` to GitHub Pages

`weekly-release.yml` cuts a `v0.1.N` release every Monday with the week's numbers, so the
Releases page is a usable activity log. `compact.yml` runs monthly and keeps history flat:
it squashes the `data` branch back to one commit if anything drifted and deletes Actions
run records older than 14 days.

Before publishing, a snapshot check drops any item without an `http(s)` URL, with a duplicate
URL, with a source outside the known vocabulary, with a category outside the thirteen, or with
a score outside 0-10; if more than 10% of the index trips a rule, the run fails instead. A
separate weekly `links` workflow probes the newest 300 links and reports dead ones without
blocking the publish.

No database, no build cache, no state that can drift: one JSON snapshot is the whole memory,
and `data/history.jsonl` (30 days of counts) is the only thing that accumulates.

```
main   → code only (data/ is git-ignored)
data   → one commit: data/items.json, data/status.json, data/history.jsonl, data/translations.json
```

## License

MIT — see [LICENSE](LICENSE). Linked projects keep their own licenses.

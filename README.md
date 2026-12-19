# ESP32 Playground Index

[![Latest release](https://img.shields.io/github/v/release/Eloco/esp32-playground?label=release)](https://github.com/Eloco/esp32-playground/releases)
[![Index size](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FEloco%2Fesp32-playground%2Fdata%2Fdata%2Fstatus.json&query=%24.total_count&label=builds&color=blue)](https://github.com/Eloco/esp32-playground/tree/data)
[![Last snapshot](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FEloco%2Fesp32-playground%2Fdata%2Fdata%2Fstatus.json&query=%24.generated_at&label=updated&color=brightgreen)](https://github.com/Eloco/esp32-playground/tree/data)
[![publish](https://github.com/Eloco/esp32-playground/actions/workflows/publish.yml/badge.svg)](https://github.com/Eloco/esp32-playground/actions/workflows/publish.yml)

**What people are actually building with ESP32 this week.**

A weekly index of *finished, copyable* ESP32 builds — desk gadgets, handhelds, robots,
home hacks, OS ports.

**Live site → https://eloco.github.io/esp32-playground/**
&nbsp;·&nbsp; [中文](https://eloco.github.io/esp32-playground/?lang=zh) &nbsp;·&nbsp;
[العربية](https://eloco.github.io/esp32-playground/?lang=ar) (RTL) &nbsp;·&nbsp;
[Русский](https://eloco.github.io/esp32-playground/?lang=ru)

<img src="docs/screenshot-en.png" width="49%" alt="English"> <img src="docs/screenshot-ar.png" width="49%" alt="Arabic (RTL)">

---

## Thirteen categories

`Systems & Ports` · `Displays & Lights` · `Handhelds & Games` · `Retro & Terminals` ·
`Audio & Synth` · `Radio & Comms` · `Robots & Motion` · `Home & Environment` ·
`Tools & Security` · `Input Devices` · `Wearables` · `Vision` · `Other`

Classification looks only at the title and summary. GitHub topics are ignored on purpose:
every ESP32 repository carries `esp32`, `wifi` and `iot`, so topics would tag the entire
list "Radio & Comms".

## Endpoints

Everything the site shows is also published as plain files — no key, no CORS games.

| Path | Purpose |
| --- | --- |
| `/api/items.json` | Every indexed build, ranked |
| `/api/latest.json` | Only the last 7 days |
| `/api/meta.json` | Level, heat, counts, category breakdown |
| `/api/i18n.json` | UI strings in `en`, `zh`, `ar`, `ru` |
| `/feed.xml` | RSS 2.0, newest 50 |
| `/atom.xml` | Atom, newest 50 |
| `/llms.txt` | One-file orientation for agents |
| `/level.txt` | `2|7.68|BUSY|Cheap LED Clock Fixed by New ESP32` |
| `/sitemap.xml`, `/robots.txt` | Crawling |

`level.txt` exists so a microcontroller can render the whole state in one HTTP GET:
`<level>|<heat>|<CODE>|<ascii brief>`. Level `0`–`3` maps to Quiet / Pickup / Busy / Carnival.

Each item includes its original link and source label for attribution. Cards retain their original language and show an available translation when the interface language changes.

### For agents

Read `llms.txt` first — it describes the schema, the level contract and the current
status. Then pull `api/latest.json`. Every item carries its own `url`, so cite the
project itself rather than this index.

## Updates

The catalog is refreshed by its maintainers. This repository serves the public index, website, and data endpoints.

## License

MIT — see [LICENSE](LICENSE). Linked projects keep their own licenses.

# data branch

Snapshot of the index behind **[esp32-playground](https://eloco.github.io/esp32-playground/)**.

**The code is on [`main`](../../tree/main) — this branch carries numbers only.**

| file | what it holds |
| --- | --- |
| `data/items.json` | every indexed build: title, url, summary, image, source, category, heat |
| `data/status.json` | latest run: level, heat, fresh count, per-category counts, fingerprint |
| `data/history.jsonl` | one line per run — total / fresh / added / removed, last 30 days |

Rewritten to a single commit on every run by `update.yml`, compacted monthly by
`compact.yml`. Nothing here is meant to be edited by hand.

- live site — https://eloco.github.io/esp32-playground/
- RSS — https://eloco.github.io/esp32-playground/feed.xml
- Atom — https://eloco.github.io/esp32-playground/atom.xml
- for agents — https://eloco.github.io/esp32-playground/llms.txt
- JSON API — https://eloco.github.io/esp32-playground/api/items.json

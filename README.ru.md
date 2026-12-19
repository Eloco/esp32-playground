# Индекс проектов ESP32

[English](README.md) · [中文](README.zh.md) · [العربية](README.ar.md) · **Русский**

[![site](https://img.shields.io/badge/site-live-3ddc84)](https://eloco.github.io/esp32-playground/?lang=ru)
[![rss](https://img.shields.io/badge/rss-feed.xml-orange)](https://eloco.github.io/esp32-playground/feed.xml)
[![json](https://img.shields.io/badge/api-json-4f9cf9)](https://eloco.github.io/esp32-playground/api/latest.json)
[![llms](https://img.shields.io/badge/llms.txt-for%20agents-8b97a5)](https://eloco.github.io/esp32-playground/llms.txt)
[![license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

**Что люди на самом деле собирают на ESP32 на этой неделе.**

Еженедельный индекс *готовых, повторяемых* проектов на ESP32 — настольные гаджеты,
портативные консоли, роботы, домашние хаки, порты операционных систем.

**Сайт → https://eloco.github.io/esp32-playground/?lang=ru**
&nbsp;·&nbsp; [English](https://eloco.github.io/esp32-playground/?lang=en) &nbsp;·&nbsp; [中文](https://eloco.github.io/esp32-playground/?lang=zh) &nbsp;·&nbsp; [العربية](https://eloco.github.io/esp32-playground/?lang=ar) (RTL)

<img src="docs/screenshot-ru.png" width="49%" alt="Русский"> <img src="docs/screenshot-en.png" width="49%" alt="English">

---

## Тринадцать категорий

`Системы и порты` · `Дисплеи и свет` · `Портативки и игры` · `Ретро и терминалы` ·
`Аудио и синтезаторы` · `Радио и связь` · `Роботы и движение` · `Дом и среда` ·
`Инструменты и безопасность` · `Устройства ввода` · `Носимые устройства` · `Зрение` · `Прочее`

Классификация смотрит только на заголовок и описание. Топики GitHub игнорируются
сознательно: у каждого репозитория ESP32 стоят `esp32`, `wifi` и `iot`, и топики
пометили бы весь список как «Радио и связь».

## Эндпоинты

Всё, что показывает сайт, публикуется и обычными файлами — без ключей и CORS-игр.

| Путь | Назначение |
| --- | --- |
| `/api/items.json` | Все проиндексированные проекты, по рейтингу |
| `/api/latest.json` | Только последние 7 дней |
| `/api/meta.json` | Уровень, активность, счётчики, разбивка по категориям |
| `/api/i18n.json` | Строки интерфейса на `en`, `zh`, `ar`, `ru` |
| `/feed.xml` | RSS 2.0, новейшие 50 |
| `/atom.xml` | Atom, новейшие 50 |
| `/llms.txt` | Однофайловая ориентация для агентов |
| `/level.txt` | `2|7.68|BUSY|Cheap LED Clock Fixed by New ESP32` |
| `/sitemap.xml`, `/robots.txt` | Краулинг |

`level.txt` существует, чтобы микроконтроллер мог отрисовать всё состояние одним HTTP GET:
`<level>|<heat>|<CODE>|<ascii brief>`. Уровни `0`–`3` — Тихо / Оживление / Активно / Карнавал.

У каждой записи есть исходная ссылка и подпись источника. Карточки сохраняют оригинальный язык; при переключении интерфейса показывается доступный перевод.

### Для агентов

Сначала читайте `llms.txt` — там схема, контракт уровня и текущее состояние.
Затем тяните `api/latest.json`. У каждой записи свой `url`, поэтому цитируйте сам
проект, а не этот индекс.

## Обновления

Каталог регулярно обновляют сопровождающие; этот репозиторий предоставляет открытый индекс, сайт и API данных.

## Лицензия

MIT — см. [LICENSE](LICENSE). У связанных проектов свои лицензии.

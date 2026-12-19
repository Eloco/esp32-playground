# ESP32 玩法索引

[English](README.md) · **中文** · [العربية](README.ar.md) · [Русский](README.ru.md)

[![site](https://img.shields.io/badge/site-live-3ddc84)](https://eloco.github.io/esp32-playground/?lang=zh)
[![rss](https://img.shields.io/badge/rss-feed.xml-orange)](https://eloco.github.io/esp32-playground/feed.xml)
[![json](https://img.shields.io/badge/api-json-4f9cf9)](https://eloco.github.io/esp32-playground/api/latest.json)
[![llms](https://img.shields.io/badge/llms.txt-for%20agents-8b97a5)](https://eloco.github.io/esp32-playground/llms.txt)
[![license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

**这周大家在拿 ESP32 做什么。**

一份每周更新的索引，只收**做完了、能照着抄**的东西——桌面摆件、掌机、机器人、家居改造、
操作系统移植。

**线上站点 → https://eloco.github.io/esp32-playground/?lang=zh**
&nbsp;·&nbsp; [English](https://eloco.github.io/esp32-playground/?lang=en) &nbsp;·&nbsp; [العربية](https://eloco.github.io/esp32-playground/?lang=ar) (RTL) &nbsp;·&nbsp; [Русский](https://eloco.github.io/esp32-playground/?lang=ru)

<img src="docs/screenshot-zh.png" width="49%" alt="中文"> <img src="docs/screenshot-en.png" width="49%" alt="English">

---

## 13 个类别

`系统与移植` · `屏幕与灯` · `掌机与游戏` · `复古与终端` ·
`音频与合成` · `无线与通信` · `机器人与运动` · `家居与环境` ·
`工具与安全` · `输入设备` · `可穿戴` · `视觉` · `其他`

归类只看标题和摘要。GitHub 的 topics 是刻意忽略的：每个 ESP32 仓库都带
`esp32`、`wifi`、`iot`，拿 topics 归类会把整张表都打成「无线与通信」。

## 端点

站点上看到的全部内容，同时也以纯文件形式发布——不用密钥，没有 CORS 限制。

| 路径 | 用途 |
| --- | --- |
| `/api/items.json` | 全部条目，已排序 |
| `/api/latest.json` | 最近 7 天 |
| `/api/meta.json` | 等级、热度、数量、分类分布 |
| `/api/i18n.json` | `en` / `zh` / `ar` / `ru` 四语文案 |
| `/feed.xml` | RSS 2.0，最新 50 条 |
| `/atom.xml` | Atom，最新 50 条 |
| `/llms.txt` | 给 agent 的单文件说明 |
| `/level.txt` | `2\|6.5\|BUSY\|Cheap LED Clock Fixed by New ESP32 Bra` |
| `/sitemap.xml`、`/robots.txt` | 抓取用 |

`level.txt` 的存在是为了让一块单片机一次 HTTP GET 就拿到完整状态：
`<等级>|<热度>|<CODE>|<ASCII 简报>`。等级 `0`–`3` 对应 安静 / 有货 / 热闹 / 狂欢。

每条都保留原始链接和来源标注，方便查看原文。卡片保留原文语言；切换界面语言时，有译文的条目会显示对应译文。

### 给 agent

先读 `llms.txt`——里面写了 schema、level 契约和当前状态。然后拉 `api/latest.json`。
每一条都带自己的 `url`，引用时引项目原始地址，别引这份索引。

## 更新

目录由维护者定期更新；本仓库提供公开索引、网页和数据接口。

## 许可

MIT —— 见 [LICENSE](LICENSE)。被收录的项目保留各自许可。

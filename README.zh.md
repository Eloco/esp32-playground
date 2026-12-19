# ESP32 玩法索引

[English](README.md) · **中文** · [日本語](README.ja.md) · [العربية](README.ar.md) · [Русский](README.ru.md)

[![site](https://img.shields.io/badge/site-live-3ddc84)](https://eloco.github.io/esp32-playground/?lang=zh)
[![rss](https://img.shields.io/badge/rss-feed.xml-orange)](https://eloco.github.io/esp32-playground/feed.xml)
[![json](https://img.shields.io/badge/api-json-4f9cf9)](https://eloco.github.io/esp32-playground/api/latest.json)
[![llms](https://img.shields.io/badge/llms.txt-for%20agents-8b97a5)](https://eloco.github.io/esp32-playground/llms.txt)
[![license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

**这周大家在拿 ESP32 做什么。**

一份每周更新的索引，只收**做完了、能照着抄**的东西——桌面摆件、掌机、机器人、家居改造、
操作系统移植。

**线上站点 → https://eloco.github.io/esp32-playground/?lang=zh**
&nbsp;·&nbsp; [English](https://eloco.github.io/esp32-playground/?lang=en) &nbsp;·&nbsp; [日本語](https://eloco.github.io/esp32-playground/?lang=ja) &nbsp;·&nbsp;
[العربية](https://eloco.github.io/esp32-playground/?lang=ar) (RTL) &nbsp;·&nbsp; [Русский](https://eloco.github.io/esp32-playground/?lang=ru)

<img src="docs/screenshot-zh.png" width="49%" alt="中文"> <img src="docs/screenshot-en.png" width="49%" alt="English">

---

## 收什么

十三个源，一次全量约 2100 条，每六小时刷新。

| 源 | 提供什么 | 为什么选它 |
| --- | --- | --- |
| **Hackaday** — 标签 `esp32`（8 页归档）、`esp8266`、`esphome`、`home-assistant`、`wled` | 编辑筛过的成品项目 | 每一条都是有人真做完、拍了照的实物。单条信息量最高。 |
| **Adafruit Blog** — `esp32`、`esp8266` | 贴近产品的项目、演示、拆解 | 补上「爱好者博客」和「厂商公告」之间的空档。 |
| **CNX Software** — `esp32`、`esp8266` | 带真实引脚图和固件说明的新板 | 芯片发布当天就能抓到。 |
| **Random Nerd Tutorials** — 主 feed 过滤 ESP | 从接线到跑通的完整教程 | 最可照抄的形态：接线 + 代码 + 结果。 |
| **Hacker News** — Algolia 12 组查询、90 天窗口（`esp32`、`esp32-s3`、`esp32-c3`、`esp32-p4`、`esp32-cam`、`m5stack`、`wled`、`tasmota`、`micropython esp32`…） | 技术讨论、`Show HN` 首发 | 能在博客写之前先抓到。 |
| **GitHub** — 13 个 topic（`esp32`、`esp8266`、`esp32-s3/c3/c6/p4/s2`、`esphome`、`esp32-cam`、`m5stack`、`wled`、`tasmota`、`home-assistant`）+ 2 组名称/描述搜索 | 能直接 clone 的仓库 | 唯一能给代码的源。 |
| **CSDN** — 搜索 API，6 组查询 × 2 页 | 中文 ESP32 写作体量最大的一块 | 站内有 22 万篇 ESP32 相关文章，几乎一篇都进不了英文 feed。质量参差，所以排在所有编辑源之下。 |
| **掘金** — 搜索 API，4 组查询 | 更短、更好的中文工程文 | 信噪比高于 CSDN，量约十分之一。 |
| **B 站** — WBI 签名搜索 API，6 组查询 × 2 页 | 中文实拍视频：东西真的在镜头前跑起来了 | 视频最难作假，所以基础分 `2.5`，排在所有文字源之上。 |
| **Habr** — 搜索 RSS `esp32`、`esp8266` | 俄语长文实作 | 俄语极客圈很大，几乎进不了英文 feed。 |
| **heise** — 主 Atom feed 过滤 ESP | 德国极客/科技媒体 | 欧洲最大的 DIY 电子出版方。 |
| **LinuxGizmos** — 主 feed 过滤 ESP | 开发板与模组新品 | 乐鑫模组产品抓得早。 |
| **Embedded.com** — 主 feed 过滤 ESP | 嵌入式行业报道 | 厂商视角看新芯片。 |

库、SDK、驱动、BSP、框架全部过滤掉——这是**项目**索引，不是基础设施索引。

## 13 个类别

`系统与移植` · `屏幕与灯` · `掌机与游戏` · `复古与终端` ·
`音频与合成` · `无线与通信` · `机器人与运动` · `家居与环境` ·
`工具与安全` · `输入设备` · `可穿戴` · `视觉` · `其他`

归类只看标题和摘要。GitHub 的 topics 是刻意忽略的：每个 ESP32 仓库都带
`esp32`、`wifi`、`iot`，拿 topics 归类会把整张表都打成「无线与通信」。

## 排序

只用来排先后，不是质量评分。

| 源 | 基础分 | 加成 |
| --- | --- | --- |
| Hackaday | 4.0 | 7 天内 +1.6，21 天内 +0.8 |
| Adafruit Blog | 3.2 | 7 天内 +1.0 |
| Random Nerd Tutorials | 3.0 | 7 天内 +1.0 |
| CNX Software | 2.8 | 7 天内 +0.9 |
| Hacker News | 1.8 + log10(▲)×1.4（上限 2.2） | `Show HN` +0.5 |
| GitHub | 1.0 + log10(★)×1.15（上限 2.5） | 新建仓按天衰减，最多 +0.6 |
| B 站 | 2.5 | 30 天内 +0.8，log10(播放)×0.2 |
| 掘金 | 2.6 | 30 天内 +0.9，log10(阅读)×0.2 |
| CSDN | 1.9 | 30 天内 +0.4，log10(阅读)×0.15 |

有摘要 +0.2，每多命中一个类别 +0.2（上限 +0.6）；有缩略图 +0.15；
既没摘要也没图的 −0.3。

**周等级**看最近 7 天新增多少个 build：

| 等级 | 名称 | 7 天新增 |
| --- | --- | --- |
| 0 | 安静 Quiet | < 5 |
| 1 | 有货 Pickup | 5 – 14 |
| 2 | 热闹 Busy | 15 – 49 |
| 3 | 狂欢 Carnival | ≥ 50 |

## 端点

站点上看到的全部内容，同时也以纯文件形式发布——不用密钥，没有 CORS 限制。

| 路径 | 用途 |
| --- | --- |
| `/api/items.json` | 全部条目，已排序 |
| `/api/latest.json` | 最近 7 天 |
| `/api/meta.json` | 等级、热度、数量、分类分布 |
| `/api/i18n.json` | `en` / `zh` / `ja` / `ar` / `ru` 五语文案 |
| `/feed.xml` | RSS 2.0，最新 50 条 |
| `/atom.xml` | Atom，最新 50 条 |
| `/llms.txt` | 给 agent 的单文件说明 |
| `/level.txt` | `2\|6.5\|BUSY\|Cheap LED Clock Fixed by New ESP32 Bra` |
| `/sitemap.xml`、`/robots.txt` | 抓取用 |

`level.txt` 的存在是为了让一块单片机一次 HTTP GET 就拿到完整状态：
`<等级>|<热度>|<CODE>|<ASCII 简报>`。等级 `0`–`3` 对应 安静 / 有货 / 热闹 / 狂欢。

每条都带自己的 `source`，想只看某个来源，就在 `api/items.json` 里按 `source` 筛。卡片保留原文语言，构建时另存一份译文缓存，界面切到对应语言且已有译文时显示译文，否则显示原文。

### 给 agent

先读 `llms.txt`——里面写了 schema、level 契约和当前状态。然后拉 `api/latest.json`。
每一条都带自己的 `url`，引用时引项目原始地址，别引这份索引。

## 本地跑

纯 Python 3.10+，只用标准库，不需要 `pip install`。

```bash
python3 update.py            # 采集 → 排序 → data/ + public/
python3 update.py --offline  # 只用 data/items.json 重建站点
python3 -m http.server -d public 8000
```

GitHub token 会从 `GITHUB_TOKEN`、`GH_TOKEN` 或已登录的 `gh` CLI 会话
（`~/.config/gh/hosts.yml`）里自动读取。没有 token 时 GitHub 接口限速 60 次/小时，
够跑四次查询但没什么余量。

```
playground/
  http.py       # 标准库抓取 + 重试 + GitHub 鉴权
  sources.py    # 六个采集器，时间统一成 ISO-8601 UTC
  classify.py   # 13 个类别，关键词驱动，短词强制词边界
  score.py      # 排序 + 周等级
  i18n.py       # en / zh / ar 文案
  site.py       # HTML + feeds + JSON API + llms.txt
update.py       # 唯一入口
```

## 自动化

`.github/workflows/update.yml` 每 6 小时跑一次（也可手动触发）：

1. 从 `data` 分支取回上一份快照
2. `python3 update.py` —— 采集、排序、渲染。两道闸：
   - **体量**：一轮缩水超过 50% 就拒绝发布
   - **熔断**：一个主机连续失败两次，本轮余下时间跳过，避免被封的源拖垮整轮
3. 把 `data` 分支重写成**单个提交**——只有条目指纹变了才写，没变就不提交
4. 把 `public/` 发布到 GitHub Pages

发布前还有一道快照校验：没有 `http(s)` 链接、URL 重复、来源不在词表、类别不在十三类内、
评分越界的条目直接丢弃，不上站；这类条目超过 10%，本轮直接失败。另有一个每周一跑的
`links` 工作流，探测最新 300 条链接，只出报告、不阻断发布。

`weekly-release.yml` 每周一出 `v0.1.N` 版本，把当周数字写进 Release；`compact.yml` 每月
把 `data` 分支压回一个提交，并清掉 14 天前的 Actions 运行记录。

没有数据库，没有构建缓存，没有会漂移的状态：一个 JSON 快照就是全部记忆，
`data/history.jsonl`（30 天计数）是唯一累积的文件。

## 许可

MIT —— 见 [LICENSE](LICENSE)。被收录的项目保留各自许可。

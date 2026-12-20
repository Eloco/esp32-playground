# ESP32 Playground Index

[![Latest release](https://img.shields.io/github/v/release/Eloco/esp32-playground?label=release)](https://github.com/Eloco/esp32-playground/releases)
[![Index size](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FEloco%2Fesp32-playground%2Fdata%2Fdata%2Fstatus.json&query=%24.total_count&label=builds&color=blue)](https://github.com/Eloco/esp32-playground/tree/data)
[![Last snapshot](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FEloco%2Fesp32-playground%2Fdata%2Fdata%2Fstatus.json&query=%24.generated_at&label=updated&color=brightgreen)](https://github.com/Eloco/esp32-playground/tree/data)
[![update](https://github.com/Eloco/esp32-playground/actions/workflows/update.yml/badge.svg)](https://github.com/Eloco/esp32-playground/actions/workflows/update.yml)

[English](README.md) · [中文](README.zh.md) · **日本語** · [العربية](README.ar.md) · [Русский](README.ru.md)

**今週、みんなが ESP32 で実際に作っているもの。**

*完成していて真似できる* ESP32 の作例を毎週まとめた索引です。卓上ガジェット、携帯機、ロボット、家の改造、OS の移植など。

**公開サイト → https://eloco.github.io/esp32-playground/?lang=ja**
&nbsp;·&nbsp; [English](https://eloco.github.io/esp32-playground/?lang=en) &nbsp;·&nbsp;
[中文](https://eloco.github.io/esp32-playground/?lang=zh) &nbsp;·&nbsp;
[العربية](https://eloco.github.io/esp32-playground/?lang=ar) (RTL) &nbsp;·&nbsp;
[Русский](https://eloco.github.io/esp32-playground/?lang=ru)

<img src="docs/screenshot-ja.png" width="49%" alt="日本語"> <img src="docs/screenshot-en.png" width="49%" alt="English">

---

## 何を集めているか

13 の情報源、フル実行で約 2,100 件、6 時間ごとに更新。

| 情報源 | 提供するもの | 理由 |
| --- | --- | --- |
| **Hackaday** — タグ `esp32`（アーカイブ 8 ページ）、`esp8266`、`esphome`、`home-assistant`、`wled` | 編集者が選んだ完成品 | すべて「誰かが本当に作り上げて写真に撮ったもの」。1 件あたりの信号が最も強い。 |
| **Adafruit Blog** — `esp32`、`esp8266` | デモ、分解記事、製品に近い作例 | 趣味ブログとベンダー発表の隙間を埋める。 |
| **CNX Software** — `esp32`、`esp8266` | 実際のピン配置付きの新ボード情報 | 新しいチップが出た当日に拾える。 |
| **Random Nerd Tutorials** — メインフィードを ESP で絞り込み | 端から端までの手順 | 最も真似しやすい形式：配線＋コード＋結果。 |
| **Hacker News** — Algolia で 12 クエリ、90 日窓 | 技術的な議論、`Show HN` の発表 | ブログに書かれる前の段階で拾える。 |
| **GitHub** — 13 トピック（`esp32`、`esp8266`、`esp32-s3/c3/c6/p4/s2`、`esphome`、`esp32-cam`、`m5stack`、`wled`、`tasmota`、`home-assistant`）＋名前・説明検索 2 本 | clone できるリポジトリ | コードそのものを渡せる唯一の情報源。 |
| **CSDN** — 検索 API、6 クエリ×2 ページ | 中国語 ESP32 記事の最大の山 | 中国語の ESP32 投稿は 20 万件以上あり、英語圏のフィードにはほぼ届かない。品質のばらつきが大きいので、編集系の情報源より下位に置く。 |
| **Juejin** — 検索 API、4 クエリ | 短く、編集の効いた中国語エンジニア記事 | 信号は CSDN より強く、量は 10 分の 1。 |
| **Bilibili** — WBI 署名付き検索 API、6 クエリ×2 ページ | 中国語の作例動画——実際に動いているところ | 動画は偽装が最も難しいので、テキスト系より上位（基準 `2.5`）。 |
| **Habr** — 検索 RSS `esp32`、`esp8266` | ロシア語の長編作例記事 | ロシア語圏のメイカーは多く、英語圏のフィードにはほぼ出てこない。 |
| **heise** — メイン Atom フィードを ESP で絞り込み | ドイツのメイカー／技術メディア | 欧州最大の DIY エレクトロニクス系出版社。 |
| **LinuxGizmos** — メインフィードを ESP で絞り込み | ボードとモジュールの発売情報 | Espressif モジュール製品を早く拾える。 |
| **Embedded.com** — メインフィードを ESP で絞り込み | 組み込み業界の報道 | 新しいチップをベンダー側の視点で。 |

ライブラリ、SDK、ドライバ、BSP、フレームワークは除外します。これは*プロジェクト*の索引で、
インフラの索引ではありません。

## 13 のカテゴリ

`Systems & Ports` · `Displays & Lights` · `Handhelds & Games` · `Retro & Terminals` ·
`Audio & Synth` · `Radio & Comms` · `Robots & Motion` · `Home & Environment` ·
`Tools & Security` · `Input Devices` · `Wearables` · `Vision` · `Other`

分類はタイトルと要約だけを見ます。GitHub のトピックを意図的に無視するのは、ESP32 のリポジトリは
どれも `esp32`、`wifi`、`iot` を付けていて、トピックを使うと全件が「Radio & Comms」になるからです。

## ランキング

順序を決めるだけで、品質の点数ではありません。

| 情報源 | 基礎点 | 加点 |
| --- | --- | --- |
| Hackaday | 4.0 | 7 日以内 +1.6、21 日以内 +0.8 |
| Hacker News | 1.8 + log10(points)×1.4（上限 2.2） | `Show HN` は +0.5 |
| GitHub | 1.0 + log10(stars)×1.15（上限 2.5） | リポジトリの年齢で減衰しながら最大 +0.6 |
| Bilibili | 2.5 | 30 日以内 +0.8、+log10(再生数)×0.2 |
| Juejin | 2.6 | 30 日以内 +0.9、+log10(閲覧数)×0.2 |
| CSDN | 1.9 | 30 日以内 +0.4、+log10(閲覧数)×0.15 |
| Habr | 3.0 | 14 日以内 +0.9 |
| heise | 2.7 | 14 日以内 +0.8 |
| LinuxGizmos / Embedded.com | 2.4 | 14 日以内 +0.7 |

説明文があれば `+0.2`、追加カテゴリ 1 つにつき `+0.2`（上限 `+0.6`）。

サイトの並べ替えは 3 種類：**Top**（スコア順）、**Latest**（公開日順）、
**Discover**——面白さで重み付けしたランダム抽出（Efraimidis–Spirakis、
`key = u^(1/w)`、`w = score² × 鮮度減衰（45 日半減、下限 0.15）× 写真があれば 1.4`）。
強い作例はよく出てくるが、古い掘り出し物も拾える。「Shuffle」で引き直し。

タイトルと要約はビルド時に中国語・日本語・ロシア語へ機械翻訳します（`data` ブランチの
`data/translations.json` にキャッシュし、毎回は新規分だけ翻訳）。UI を 中文／日本語／Русский に
切り替えると訳文が出て、English では原文が出ます。

**週レベル**は直近 7 日の新着数で決まります：

| レベル | 名前 | 新着 / 7 日 |
| --- | --- | --- |
| 0 | 静か | 4 未満 |
| 1 | 動きはじめ | 4 – 7 |
| 2 | にぎやか | 8 – 14 |
| 3 | お祭り | 15 以上 |

## エンドポイント

サイトに出ているものはすべて素のファイルとしても公開しています。鍵も CORS の小細工も不要。

| パス | 用途 |
| --- | --- |
| `/api/items.json` | 収録した全作例、ランク順 |
| `/api/latest.json` | 直近 7 日のみ |
| `/api/meta.json` | レベル、熱量、件数、カテゴリ内訳 |
| `/api/i18n.json` | `en`、`zh`、`ja`、`ar`、`ru` の UI 文字列 |
| `/feed.xml` | RSS 2.0、新しい順に 50 件 |
| `/atom.xml` | Atom、新しい順に 50 件 |
| `/llms.txt` | agent 向けの 1 ファイル案内 |
| `/level.txt` | `2|7.68|BUSY|Cheap LED Clock Fixed by New ESP32` |
| `/sitemap.xml`、`/robots.txt` | クロール用 |

`level.txt` は、マイコンが HTTP GET 1 回で状態全体を描けるようにするためのものです：
`<level>|<heat>|<CODE>|<ascii brief>`。レベル `0`–`3` は 静か／動きはじめ／にぎやか／お祭りに対応します。

各項目は自分の `source` を持つので、`api/items.json` は出所で絞り込めます。カードは原文の言語のまま表示し、
タイトルと要約にはビルド時にキャッシュした機械翻訳も持たせています。訳がある場合は UI の言語で表示されます。

### agent 向け

まず `llms.txt` を読んでください。スキーマ、レベル契約、現在の状態が書いてあります。
そのあと `api/latest.json` を取得します。各項目は自分の `url` を持つので、この索引ではなく
プロジェクトそのものを引用してください。

## ローカルで動かす

Python 3.10+、標準ライブラリのみ。`pip install` は不要。

```bash
python3 update.py            # 収集 → ランク → data/ + public/
python3 update.py --offline  # data/items.json からサイトを再構築
python3 -m http.server -d public 8000
```

GitHub トークンは `GITHUB_TOKEN`、`GH_TOKEN`、または既存の `gh` CLI セッション
（`~/.config/gh/hosts.yml`）から拾います。無い場合 GitHub 呼び出しは 60 リクエスト/時で、
4 クエリなら足りますが余裕はありません。

```
playground/
  http.py       # 標準ライブラリの取得＋リトライ＋GitHub 認証
  sources.py    # 各コレクタ、すべて ISO-8601 UTC に正規化
  classify.py   # 13 カテゴリ、キーワード駆動、短い語は単語境界で判定
  score.py      # ランキング＋週レベル
  i18n.py       # UI 文字列、en / zh / ja / ar / ru
  site.py       # HTML＋フィード＋JSON API＋llms.txt
  translate.py  # ビルド時の zh/ja/ru 翻訳、キャッシュ付き
update.py       # 単一のエントリポイント
```

## 自動化

`.github/workflows/update.yml` は 6 時間ごと（および手動）に走ります：

1. `data` ブランチから前回のスナップショットを復元
2. `python3 update.py` — 収集、ランク、描画。ガードは 2 つ：
   - **量**：1 回で索引が 50% を超えて縮むなら公開を拒否
   - **サーキットブレーカー**：2 回失敗したホストはその実行の間スキップ。ブロックされた情報源が
     ジョブの予算を焼いたり、索引を静かに痩せさせたりできない
3. `data` ブランチを**1 コミット**として書き換え——ただし項目の指紋が動いたときだけ。
   変化のない実行は何もコミットしない
4. `public/` を GitHub Pages に公開

`weekly-release.yml` は毎週月曜にその週の数字付きで `v0.1.N` リリースを切るので、Releases ページが
そのまま活動ログになります。`compact.yml` は毎月走り、履歴を平坦に保ちます（ずれがあれば `data`
ブランチを 1 コミットに潰し、14 日より古い Actions の実行記録を削除）。

公開前にスナップショット検査が走り、`http(s)` URL を持たない項目、URL が重複する項目、
既知の語彙にない情報源、13 カテゴリの外にあるカテゴリ、0〜10 の外のスコアを落とします。
索引の 10% 超が規則に触れたら実行は失敗します。別途、週次の `links` ワークフローが
最新 300 リンクを叩いて死んでいるものを報告しますが、公開は止めません。

データベースもビルドキャッシュも、ずれうる状態もありません。JSON スナップショット 1 つが記憶のすべてで、
蓄積するのは `data/history.jsonl`（30 日分の件数）だけです。

```
main   → コードのみ（data/ は git 管理外）
data   → 1 コミット：data/items.json、data/status.json、data/history.jsonl、data/translations.json
```

## ライセンス

MIT — [LICENSE](LICENSE) を参照。リンク先のプロジェクトはそれぞれのライセンスに従います。

"""Render the static site: HTML, feeds, JSON API, llms.txt."""
from __future__ import annotations

import html
import json
import re
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path

from .classify import LABELS
from .i18n import LANGS, all_strings

SITE_NAME = "ESP32 Playground Index"
DEFAULT_BASE = "https://eloco.github.io/esp32-playground"


def esc(s: str) -> str:
    return html.escape(s or "", quote=True)


def _isotime(iso: str) -> str:
    return iso or "1970-01-01T00:00:00Z"


def _rfc822(iso: str) -> str:
    try:
        dt = datetime.strptime(_isotime(iso), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        dt = datetime.now(timezone.utc)
    return format_datetime(dt)


def _human_age(days: float | None, lang: str = "en") -> str:
    if days is None:
        return ""
    if days < 1:
        d, unit = max(1, int(days * 24)), "h"
        return {"en": f"{d}h ago", "zh": f"{d} 小时前", "ja": f"{d} 時間前", "ar": f"قبل {d} ساعة", "ru": f"{d} ч назад"}.get(lang, f"{d}h ago")
    d = int(days)
    if d < 30:
        return {"en": f"{d}d ago", "zh": f"{d} 天前", "ja": f"{d} 日前", "ar": f"قبل {d} يوم", "ru": f"{d} дн назад"}.get(lang, f"{d}d ago")
    m = d // 30
    return {"en": f"{m}mo ago", "zh": f"{m} 个月前", "ja": f"{m} か月前", "ar": f"قبل {m} شهر", "ru": f"{m} мес назад"}.get(lang, f"{m}mo ago")


CSS = """
:root{--bg:#0b0d10;--card:#14181d;--line:#232a32;--fg:#e8edf3;--dim:#8b97a5;
--ha:#3ddc84;--hn:#ff7a45;--gh:#4f9cf9;--accent:#3ddc84}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);
font:15px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,
"Noto Sans Arabic","PingFang SC","Microsoft YaHei",sans-serif}
a{color:inherit;text-decoration:none}
.wrap{max-width:1180px;margin:0 auto;padding:28px 20px 60px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:flex-start;justify-content:space-between}
h1{margin:0;font-size:26px;letter-spacing:-.4px}
.tag{margin:6px 0 0;color:var(--dim);font-size:14px}
.note{margin:4px 0 0;color:#5f6b7a;font-size:12.5px}
.langs{display:flex;gap:6px}
.langs button{background:transparent;border:1px solid var(--line);color:var(--dim);
border-radius:999px;padding:5px 12px;font-size:12.5px;cursor:pointer}
.langs button.on{border-color:var(--accent);color:var(--accent)}
.stats{display:flex;flex-wrap:wrap;gap:26px;align-items:center;margin:24px 0 6px;
padding:20px 22px;background:var(--card);border:1px solid var(--line);border-radius:14px}
.big{font-size:42px;font-weight:700;line-height:1;color:var(--accent)}
.big small{display:block;font-size:12px;font-weight:400;color:var(--dim);margin-top:6px}
.big.alt{font-size:26px;color:#cfd9e4}
.lvl{font-size:19px;font-weight:600}
.lvl span{font-size:12px;color:var(--dim);font-weight:400;margin-inline-start:6px}
.catcloud{margin-inline-start:auto;display:flex;flex-wrap:wrap;gap:6px 14px;justify-content:flex-end;
max-width:56%;font-size:12.5px;color:var(--dim)}
.catcloud b{color:var(--fg);font-weight:600}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:20px 0 18px}
.chips button{background:transparent;border:1px solid var(--line);color:var(--dim);
border-radius:999px;padding:6px 13px;font-size:13px;cursor:pointer}
.chips button.on{background:var(--accent);border-color:var(--accent);color:#07120c;font-weight:600}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;
display:flex;flex-direction:column;transition:border-color .15s,transform .15s}
.card:hover{border-color:#33404d;transform:translateY(-2px)}
.card img{width:100%;height:150px;object-fit:cover;display:block;background:#0e1216}
.body{padding:14px 16px 12px;flex:1;display:flex;flex-direction:column}
.t{font-size:15.5px;font-weight:600;line-height:1.35;margin:0 0 7px}
.s{color:var(--dim);font-size:13px;line-height:1.5;margin:0 0 10px;
display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.tags{display:flex;flex-wrap:wrap;gap:5px;margin-bottom:12px}
.tags span{font-size:11px;color:#9fb0c2;background:#1b222a;border-radius:5px;padding:2px 7px}
.foot{display:flex;align-items:center;gap:9px;margin-top:auto;font-size:12px;color:var(--dim)}
.src{font-weight:600;padding:2px 8px;border-radius:5px;font-size:11px}
.src.hackaday{background:rgba(61,220,132,.12);color:var(--ha)}
.src.hn{background:rgba(255,122,69,.12);color:var(--hn)}
.src.github{background:rgba(79,156,249,.12);color:var(--gh)}
.meta{margin-inline-start:auto;font-variant-numeric:tabular-nums}
.more{margin:26px auto 0;display:block;background:transparent;border:1px solid var(--line);
color:var(--fg);border-radius:10px;padding:11px 22px;font-size:13.5px;cursor:pointer}
.more:hover{border-color:var(--accent);color:var(--accent)}
footer{margin-top:44px;padding-top:22px;border-top:1px solid var(--line);
display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:24px;font-size:13px;color:var(--dim)}
footer h3{font-size:12px;text-transform:uppercase;letter-spacing:.9px;color:#5f6b7a;margin:0 0 8px}
footer a{display:block;padding:2px 0;color:#a8b6c6}
footer a:hover{color:var(--accent)}
footer p{margin:0 0 8px;line-height:1.65;color:#7b8794}
[dir=rtl] .catcloud{justify-content:flex-start}
@media(max-width:760px){
 .stats{gap:16px}.catcloud{max-width:100%;justify-content:flex-start;margin-inline-start:0}
 .big{font-size:34px}h1{font-size:21px}
}
"""

JS = """
const I18N = __I18N__, LANGS = __LANGS__;
const PAGE = 24;
let lang = new URLSearchParams(location.search).get('lang') ||
  localStorage.getItem('lang') || (navigator.language||'en').slice(0,2).toLowerCase();
if(!I18N.title[lang]) lang = 'en';
let cat = 'all', shown = PAGE, sortMode = 'top', shuffleSeed = Math.random();
const all = __ITEMS__;

const L = k => (I18N[k] && (I18N[k][lang] || I18N[k].en)) || k;
function esc(s){return String(s||'').replace(/[&<>"']/g,c=>
  ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
function age(d){if(d==null)return '';
  if(d<1){const h=Math.max(1,Math.round(d*24));
    return lang==='zh'?h+' 小时前':lang==='ja'?h+' 時間前':lang==='ar'?'قبل '+h+' ساعة':lang==='ru'?h+' ч назад':h+'h ago';}
  const n=Math.floor(d);
  if(n<30)return lang==='zh'?n+' 天前':lang==='ja'?n+' 日前':lang==='ar'?'قبل '+n+' يوم':lang==='ru'?n+' дн назад':n+'d ago';
  const m=Math.floor(n/30);
  return lang==='zh'?m+' 个月前':lang==='ja'?m+' か月前':lang==='ar'?'قبل '+m+' شهر':lang==='ru'?m+' мес назад':m+'mo ago';}
function applyLang(){
  const dir = (LANGS.find(l=>l[0]===lang)||['','','ltr'])[2];
  document.documentElement.lang = lang;
  document.documentElement.dir = dir;
  document.querySelectorAll('[data-i18n]').forEach(el=>{el.textContent = L(el.dataset.i18n);});
  document.querySelectorAll('.langs button').forEach(b=>
    b.classList.toggle('on', b.dataset.lang===lang));
  render();
}
const $ = id => document.getElementById(id);
function render(){
  const box = $('grid');
  $('fresh').textContent = META.fresh_count;
  if($('total')) $('total').textContent = META.total_count;
  $('lvl').textContent = META['level_'+lang] || META.level_en;
  $('heat').textContent = META.heat;
  $('cats').innerHTML = META.cat_list.filter(c=>c.key!=='misc')
    .slice(0,12).map(c=>`<span>${esc(c.label[lang]||c.label.en)} <b>${c.n}</b></span>`).join('');
  const sorts = $('sorts');
  sorts.innerHTML = [['top','sort_top'],['latest','sort_latest'],['discover','sort_discover']]
    .map(([m,k])=>`<button data-m="${m}">${esc(L(k))}</button>`).join('')
    + (sortMode==='discover' ? `<button data-m="shuffle">${esc(L('reshuffle'))}</button>` : '');
  sorts.querySelectorAll('button').forEach(b=>{
    b.classList.toggle('on', b.dataset.m===sortMode);
    b.onclick=()=>{ if(b.dataset.m==='shuffle'){ shuffleSeed=Math.random()*233280; }
      else { sortMode=b.dataset.m; } shown=PAGE; render(); };
  });
  const chips = $('chips');
  chips.innerHTML = `<button data-c="all">${esc(L('all'))}</button>` +
    META.cat_list.map(c=>`<button data-c="${c.key}">${esc(c.label[lang]||c.label.en)} · ${c.n}</button>`).join('');
  chips.querySelectorAll('button').forEach(b=>{
    b.classList.toggle('on', b.dataset.c===cat);
    b.onclick=()=>{cat=b.dataset.c;shown=PAGE;render();};
  });
  let list = cat==='all'? all.slice() : all.filter(p=>p.categories.includes(cat));
  if(sortMode==='latest'){
    list.sort((a,b)=>String(b.published||'').localeCompare(String(a.published||'')));
  } else if(sortMode==='discover'){
    // interestingness-weighted random (Efraimidis-Spirakis):
    // weight = score^2 (editorial/popularity signal) x freshness decay
    // (half-life ~45d, floor 0.15 so old gems still surface) x image bonus.
    // key = u^(1/w) gives weighted sampling without replacement.
    let seed = shuffleSeed;
    const rnd = ()=>{ seed = (seed*9301+49297)%233280; return seed/233280; };
    list = list.map(p=>{
      const ageD = p.age_days==null? 180 : p.age_days;
      const fresh = Math.max(0.15, Math.pow(0.5, ageD/45));
      const w = Math.pow(Math.max(p.score||1,0.1),2) * fresh * (p.image?1.4:1);
      return [Math.pow(Math.max(rnd(),1e-9), 1/w), p];
    }).sort((a,b)=>b[0]-a[0]).map(x=>x[1]);
  }
  const slice = list.slice(0,shown);
  box.innerHTML = slice.map(p=>{
    const cats=(p.categories||[]).map(c=>{
      const lb=(CATS[c]||{});return `<span>${esc(lb[lang]||lb.en||c)}</span>`;}).join('');
    const img = p.image? `<img src="${esc(p.image)}" alt="" loading="lazy"
      onerror="this.remove()">`:'';
    const pop = p.stars? '★ '+p.stars : (p.points? '▲ '+p.points : '');
    return `<a class="card" href="${esc(p.url)}" target="_blank" rel="noopener">${img}
      <div class="body"><p class="t" dir="auto">${esc(p['title_'+(lang==='zh'?'zh':lang)] || p.title)}</p>
      <p class="s" dir="auto">${esc(p['summary_'+(lang==='zh'?'zh':lang)] || p.summary || '')}</p>
      <div class="tags">${cats}</div>
      <div class="foot"><span class="src ${esc(p.source)}">${esc(p.source_label)}</span>
      <span>${age(p.age_days)}</span>
      <span class="meta">${pop?esc(pop)+' · ':''}${p.score}</span></div></div></a>`;
  }).join('');
  const more = $('more');
  if(list.length>shown){
    more.style.display='block';
    more.textContent = `${L('more')} (${list.length-shown} ${L('more_of')} ${list.length})`;
    more.onclick=()=>{shown+=PAGE;render();};
  } else { more.style.display='none'; }
}
document.getElementById('langs').innerHTML = LANGS.map(l=>
  `<button data-lang="${l[0]}" onclick="setLang('${l[0]}')">${l[1]}</button>`).join('');
function setLang(l){lang=l;localStorage.setItem('lang',l);applyLang();}
applyLang();
"""

HTML = """<!doctype html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ESP32 Playground Index — what people build with ESP32</title>
<meta name="description" content="A weekly index of finished, copyable ESP32 builds: gadgets, handhelds, robots, home hacks, OS ports.">
<link rel="alternate" type="application/rss+xml" title="RSS" href="feed.xml">
<link rel="alternate" type="application/atom+xml" title="Atom" href="atom.xml">
<link rel="alternate" type="application/json" title="JSON API" href="api/items.json">
<meta property="og:title" content="ESP32 Playground Index">
<meta property="og:description" content="What people are actually building with ESP32 this week.">
<meta property="og:type" content="website">
<style>__CSS__</style>
</head>
<body>
<div class="wrap">
<header>
  <div>
    <h1 data-i18n="title">ESP32 Playground Index</h1>
    <p class="tag" data-i18n="tagline"></p>
    <p class="note" data-i18n="blurb"></p>
  </div>
  <div class="langs" id="langs"></div>
</header>

<div class="stats">
  <div class="big"><span id="fresh">0</span><small data-i18n="fresh"></small></div>
  <div class="big alt"><span id="total">0</span><small data-i18n="total"></small></div>
  <div class="lvl"><span id="lvl"></span><span><span data-i18n="heat"></span> <b id="heat"></b></span></div>
  <div class="catcloud" id="cats"></div>
</div>

<div class="chips" id="sorts"></div>
<div class="chips" id="chips"></div>
<div class="grid" id="grid"></div>
<button class="more" id="more"></button>

<footer>
  <div>
    <h3 data-i18n="about"></h3>
    <p data-i18n="about_body"></p>
  </div>
  <div>
    <h3 data-i18n="feeds"></h3>
    <a href="feed.xml" data-i18n="feed_rss"></a>
    <a href="atom.xml" data-i18n="feed_atom"></a>
    <a href="api/items.json" data-i18n="api_items"></a>
    <a href="api/latest.json" data-i18n="api_latest"></a>
    <a href="api/meta.json" data-i18n="api_meta"></a>
    <a href="llms.txt" data-i18n="llms"></a>
  </div>
  <div>
    <h3 data-i18n="sources"></h3>
    <a href="https://hackaday.com/tag/esp32/" target="_blank" rel="noopener">Hackaday · ESP32</a>
    <a href="https://news.ycombinator.com/" target="_blank" rel="noopener">Hacker News</a>
    <a href="https://github.com/topics/esp32" target="_blank" rel="noopener">GitHub · topic:esp32</a>
  </div>
</footer>
</div>
<script>__JS__</script>
</body>
</html>
"""


def _public_card(item: dict) -> dict:
    return {
        "title": item["title"],
        "url": item["url"],
        "summary": item.get("summary", ""),
        "source": item["source"],
        "source_label": item["source_label"],
        "published": item.get("published", ""),
        "age_days": round(item["age_days"], 2) if item.get("age_days") is not None else None,
        "score": item["score"],
        "categories": item["categories"],
        "image": item.get("image", ""),
        **{k: item[k] for k in ("title_zh", "summary_zh", "title_ja", "summary_ja",
                                  "title_ru", "summary_ru") if item.get(k)},
        **({"stars": item["stars"]} if "stars" in item else {}),
        **({"points": item["points"]} if "points" in item else {}),
    }


def build_site(items: list[dict], meta: dict, out: Path, base: str = DEFAULT_BASE) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / "api").mkdir(exist_ok=True)
    now = datetime.now(timezone.utc)
    generated = now.strftime("%Y-%m-%dT%H:%M:%SZ")

    cards = [_public_card(i) for i in items]
    cat_list = [
        {"key": k, "n": n, "label": LABELS.get(k, {"en": k, "zh": k, "ja": k, "ar": k, "ru": k})}
        for k, n in meta["categories"].items()
    ]
    payload_meta = {
        "site": SITE_NAME,
        "generated_at": generated,
        "level": meta["level"],
        "level_code": meta["level_code"],
        "level_en": meta["level_en"],
        "level_zh": meta["level_zh"],
        "level_ja": meta.get("level_ja", meta["level_en"]),
        "level_ar": meta["level_ar"],
        "level_ru": meta.get("level_ru", meta["level_en"]),
        "heat": meta["heat"],
        "fresh_count": meta["fresh_count"],
        "total_count": meta["total_count"],
        "categories": meta["categories"],
        "cat_list": cat_list,
        "feeds": {"rss": f"{base}/feed.xml", "atom": f"{base}/atom.xml",
                  "items": f"{base}/api/items.json", "latest": f"{base}/api/latest.json"},
    }
    fresh = [c for c in cards if (c["age_days"] is None or c["age_days"] <= 7)]

    def dump(path: Path, obj) -> None:
        path.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")

    dump(out / "api/items.json", {"generated_at": generated, "count": len(cards),
                                  "url": f"{base}/api/items.json", "items": cards})
    dump(out / "api/latest.json", {"generated_at": generated, "window_days": 7,
                                   "count": len(fresh),
                                   "url": f"{base}/api/latest.json", "items": fresh})
    dump(out / "api/meta.json", payload_meta)
    dump(out / "api/i18n.json", all_strings())

    # HTML
    js = (JS.replace("__I18N__", json.dumps(all_strings(), ensure_ascii=False))
            .replace("__LANGS__", json.dumps(LANGS, ensure_ascii=False))
            .replace("__ITEMS__", json.dumps(cards, ensure_ascii=False))
            .replace("</", "<\\/"))
    cats_js = json.dumps({k: v for k, v in LABELS.items()}, ensure_ascii=False)
    js = f"const CATS = {cats_js};const META = {json.dumps(payload_meta, ensure_ascii=False)};" + js
    (out / "index.html").write_text(
        HTML.replace("__CSS__", CSS).replace("__JS__", js.replace("</script", "<\\/script")),
        encoding="utf-8")

    # RSS 2.0
    rss_items = []
    for c in cards[:50]:
        cats = "".join(f"<category>{esc(LABELS.get(k, {}).get('en', k))}</category>"
                       for k in c["categories"])
        desc = esc(c["summary"]) or esc(c["title"])
        rss_items.append(
            "<item>"
            f"<title>{esc(c['title'])}</title>"
            f"<link>{esc(c['url'])}</link>"
            f"<guid isPermaLink=\"true\">{esc(c['url'])}</guid>"
            f"<pubDate>{_rfc822(c['published'])}</pubDate>"
            f"<description>{desc}</description>"
            f"{cats}<source url=\"{base}/feed.xml\">{esc(c['source_label'])}</source>"
            "</item>")
    (out / "feed.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n<channel>\n'
        f"<title>{SITE_NAME}</title>\n<link>{base}/</link>\n"
        f"<description>What people are actually building with ESP32 this week.</description>\n"
        f"<language>en</language>\n<lastBuildDate>{_rfc822(generated)}</lastBuildDate>\n"
        f'<atom:link href="{base}/feed.xml" rel="self" type="application/rss+xml"/>\n'
        + "\n".join(rss_items) + "\n</channel>\n</rss>\n", encoding="utf-8")

    # Atom
    entries = []
    for c in cards[:50]:
        entries.append(
            "<entry>"
            f"<title>{esc(c['title'])}</title>"
            f'<link href="{esc(c["url"])}"/>'
            f"<id>{esc(c['url'])}</id>"
            f"<updated>{_isotime(c['published'])}</updated>"
            f"<summary>{esc(c['summary'])}</summary>"
            + "".join(f'<category term="{esc(LABELS.get(k, {}).get("en", k))}"/>'
                      for k in c["categories"])
            + "</entry>")
    (out / "atom.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<feed xmlns="http://www.w3.org/2005/Atom">\n'
        f"<title>{SITE_NAME}</title>\n<subtitle>What people build with ESP32.</subtitle>\n"
        f'<link href="{base}/atom.xml" rel="self"/>\n<link href="{base}/"/>\n'
        f"<id>{base}/</id>\n<updated>{generated}</updated>\n<author><name>Eloco</name></author>\n"
        + "\n".join(entries) + "\n</feed>\n", encoding="utf-8")

    # plain text contract for microcontrollers
    top = cards[0]["title"] if cards else "nothing new"
    brief = re.sub(r"[^\x20-\x7e]", "", top).strip()[:38] or "esp32 project"
    (out / "level.txt").write_text(
        f"{meta['level']}|{meta['heat']}|{meta['level_code']}|{brief}\n", encoding="utf-8")

    # llms.txt — what an agent needs to know in one file
    lines = [
        f"# {SITE_NAME}",
        "",
        "> A machine-readable index of finished, copyable ESP32 projects, refreshed every six hours.",
        "",
        "## What this is",
        "Aggregates thirteen sources - Hackaday (editor-curated finished builds), Adafruit Blog,",
        "CNX Software, Random Nerd Tutorials, Hacker News, GitHub (cloneable repositories), CSDN,",
        "Juejin and Bilibili (Chinese write-ups and build videos), Habr (Russian long-form builds),",
        "heise, LinuxGizmos and Embedded.com - into one ranked list of things people build.",
        "",
        "## Endpoints",
        f"- All items (JSON): {base}/api/items.json",
        f"- Last 7 days (JSON): {base}/api/latest.json",
        f"- Status and category counts (JSON): {base}/api/meta.json",
        f"- UI strings in en/zh/ar/ru (JSON): {base}/api/i18n.json",
        f"- RSS 2.0: {base}/feed.xml",
        f"- Atom: {base}/atom.xml",
        f"- Plain-text level (for microcontrollers): {base}/level.txt",
        "",
        "## Item schema",
        "title, url, summary, source (hackaday|hn|github), source_label, published (ISO-8601 UTC),",
        "age_days, score (0-6, ordering only), categories (1-3 of: "
        + ", ".join(k for k in LABELS if k != "misc") + "),",
        "image (optional), stars (github), points (hn).",
        "",
        "## Level contract (level.txt)",
        "'<level>|<heat>|<CODE>|<ascii brief>' e.g. '2|7.11|BUSY|Cheap LED Clock Fixed by New ESP32'.",
        "level: 0 QUIET, 1 PICKUP, 2 BUSY, 3 CARNIVAL — based on how many new builds appeared in 7 days.",
        "",
        f"## Current status",
        f"- Level: {meta['level']} ({meta['level_code']}), heat {meta['heat']}",
        f"- {meta['fresh_count']} new builds this week, {meta['total_count']} indexed",
        f"- Updated: {generated}",
        "",
        "## How to cite",
        f"Link to the project's own URL. Attribute the index as {SITE_NAME} ({base}/).",
        "",
    ]
    (out / "llms.txt").write_text("\n".join(lines), encoding="utf-8")

    (out / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n"
        f"Sitemap: {base}/sitemap.xml\n", encoding="utf-8")

    (out / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"<url><loc>{base}/</loc><lastmod>{generated[:10]}</lastmod>"
        "<changefreq>hourly</changefreq><priority>1.0</priority></url>\n"
        "<url><loc>" + base + "/llms.txt</loc><priority>0.5</priority></url>\n"
        "</urlset>\n", encoding="utf-8")

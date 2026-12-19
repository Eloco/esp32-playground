"""Collectors, one per source family.

English:
  Hackaday        - editor-curated finished builds (best signal for "what can I make")
  Adafruit Blog   - demos and teardowns
  CNX Software    - board launches with pinouts
  Random Nerd Tutorials - wiring + code walkthroughs
  Hacker News     - discussion and Show HN launches
  GitHub          - the only source that yields code

Chinese:
  CSDN            - the largest body of Chinese ESP32 write-ups (high volume, mixed quality)
  Juejin          - shorter, better-edited Chinese engineering posts
  Bilibili        - Chinese build videos: the thing working on camera
"""
from __future__ import annotations

import hashlib
import json
import re
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from urllib.parse import quote, urlencode
from datetime import datetime, timedelta, timezone

from .http import get, get_json, gh

HACKADAY_PAGES = 8
HACKADAY_TAGS = ["esp32", "esp8266", "esphome", "home-assistant", "wled"]

# (url, source key, label, accept_everything)
FEEDS = [
    *[(f"https://hackaday.com/tag/{t}/feed/", "hackaday", "Hackaday", True) for t in HACKADAY_TAGS],
    *[(f"https://hackaday.com/tag/esp32/feed/?paged={p}", "hackaday", "Hackaday", True)
      for p in range(2, HACKADAY_PAGES + 1)],
    ("https://blog.adafruit.com/tag/esp32/feed/", "adafruit", "Adafruit Blog", False),
    ("https://blog.adafruit.com/tag/esp8266/feed/", "adafruit", "Adafruit Blog", False),
    ("https://www.cnx-software.com/tag/esp32/feed/", "cnx", "CNX Software", True),
    ("https://www.cnx-software.com/tag/esp8266/feed/", "cnx", "CNX Software", False),
    ("https://randomnerdtutorials.com/feed/", "rnt", "Random Nerd Tutorials", False),
    # Russia / Europe geek press
    ("https://habr.com/ru/rss/search/?q=esp32", "habr", "Habr", True),
    ("https://habr.com/ru/rss/search/?q=esp8266", "habr", "Habr", False),
    ("https://www.heise.de/rss/heise-atom.xml", "heise", "heise (DE)", False),
    ("https://linuxgizmos.com/feed/", "linuxgizmos", "LinuxGizmos", False),
    ("https://www.embedded.com/feed/", "embedded", "Embedded.com", False),
]

ESP_WORDS = re.compile(
    r"\b(ESP32|ESP8266|ESP32-S2|ESP32-S3|ESP32-C2|ESP32-C3|ESP32-C6|ESP32-H2|ESP32-P4|"
    r"ESPHome|ESP-?IDF|Espressif|M5Stack|M5Stick|WLED|Tasmota|ESP-?EYE|ESP-?NOW)\b"
    r"|乐鑫|合宙|嘉立创|立创|安信可|开发板|单片机", re.I)
# infrastructure, not builds
LIB_WORDS = re.compile(
    r"\b(library|sdk|driver|framework|bindings?|api wrapper|component|port of|bsp|"
    r"board support|platform for|toolchain)\b", re.I)
LIB_NAME = re.compile(r"(?:^|[-_/])(sdk|lib|library|driver|framework|toolchain)$", re.I)
CONFIG_NAME = re.compile(r"(?:^|[-_/])(dotfiles|config)$|home-assistant-config|hass-config", re.I)
CONFIG_DESC = re.compile(r"\bmy (home assistant|esphome|ha) config", re.I)

HN_QUERIES = ["esp32", "esp8266", "esphome", "esp32-s3", "esp32-c3", "esp32-p4", "m5stack",
              "wled", "tasmota", "esp32-cam", "micropython esp32", "esp32 project"]
HN_SEARCH = ("https://hn.algolia.com/api/v1/search?query={q}&tags=story"
             "&numericFilters=created_at_i>{since},points>{pts}&hitsPerPage=60")

GH_QUERIES = [
    "topic:esp32", "topic:esp8266", "topic:esp32-s3", "topic:esp32-c3", "topic:esp32-c6",
    "topic:esp32-p4", "topic:esp32-s2", "topic:esphome", "topic:esp32-cam",
    "topic:m5stack", "topic:wled", "topic:tasmota", "topic:home-assistant",
    "esp32 in:name,description", "esp8266 in:name,description",
]
GH_SEARCH = ("https://api.github.com/search/repositories?q={q}"
             "&sort=stars&order=desc&per_page=100")

CSDN_QUERIES = ["esp32", "esp8266", "esphome", "esp32-s3", "esp32-c3", "乐鑫 esp32"]
JUEJIN_QUERIES = ["esp32", "esp8266", "esphome", "esp32-c3"]

# Chinese search results are polluted by recruiting posts, courses and thesis ads
CN_NOISE = re.compile(r"(招聘|求职|简历|外包|代做|代写|课程推荐|付费专栏|限时优惠|培训班|"
                      r"面经|面试题|毕设代|接单|广告位)", re.I)


def _clean(text: str | None, limit: int = 300) -> str:
    if not text:
        return ""
    text = re.sub(r"<[^>]+>", " ", text)
    for a, b in (("&nbsp;", " "), ("&amp;", "&"), ("&quot;", '"'), ("&#8217;", "'"),
                 ("&#8220;", '"'), ("&#8221;", '"'), ("&#8211;", "-"),
                 ("&#8230;", "..."), ("&#39;", "'"), ("&#8212;", "—")):
        text = text.replace(a, b)
    text = re.sub(r"\s+", " ", text).strip()
    return text[:limit]


def _pd(iso: str) -> str:
    if not iso:
        return ""
    for fmt in ("%a, %d %b %Y %H:%M:%S %z", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M:%SZ",
                "%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
        try:
            dt = datetime.strptime(iso.replace("GMT", "+0000").strip(), fmt)
            if dt.tzinfo is None:
                # CSDN et al. publish Beijing time
                dt = dt.replace(tzinfo=timezone(timedelta(hours=8))) \
                    if fmt == "%Y-%m-%d %H:%M:%S" else dt.replace(tzinfo=timezone.utc)
            return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        except ValueError:
            continue
    return ""


def _from_ts_ms(ts) -> str:
    """CSDN returns epoch milliseconds; other APIs return seconds."""
    try:
        n = int(str(ts).strip())
    except Exception:
        return ""
    return _from_ts(n / 1000 if n > 10 ** 11 else n)


def _from_ts(ts) -> str:
    try:
        return datetime.fromtimestamp(int(ts), timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    except Exception:
        return ""


def _first_image(html: str) -> str:
    m = re.search(r'<img[^>]+src="([^"]+)"', html or "", re.I)
    return m.group(1) if m else ""


def _fetch_feed(spec) -> list[dict]:
    url, key, label, always = spec
    try:
        raw = get(url, timeout=15, retries=2)
    except Exception as e:
        print(f"[warn] feed {label} {url[:58]}: {type(e).__name__}")
        return []
    try:
        root = ET.fromstring(raw)
    except ET.ParseError:
        return []
    out = []
    for node in root.iter():
        tag = node.tag.split("}")[-1]
        if tag not in ("item", "entry"):
            continue
        title = link = summary = published = ""
        raw_desc = ""
        for ch in node:
            name = ch.tag.split("}")[-1]
            if name == "title":
                title = _clean(ch.text)
            elif name == "link":
                link = (ch.text or ch.attrib.get("href") or "").strip()
            elif name in ("description", "summary", "content"):
                raw_desc = raw_desc or (ch.text or "")
                summary = summary or _clean(raw_desc, 300)
            elif name in ("pubDate", "published", "updated"):
                published = published or (ch.text or "").strip()
        if not title or not link:
            continue
        if not always and not ESP_WORDS.search(f"{title} {summary}"):
            continue
        out.append({
            "title": title,
            "url": link,
            "summary": summary,
            "published": _pd(published),
            "image": _first_image(raw_desc) or _first_image(ET.tostring(node, encoding="unicode")),
            "source": key,
            "source_label": label,
            "group": "feed",
        })
    return out


def collect_feeds() -> list[dict]:
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=8) as pool:
        chunks = list(pool.map(_fetch_feed, FEEDS))
    out: list[dict] = []
    for chunk in chunks:
        out.extend(chunk)
    print(f"[feeds] {len(out)} raw entries from {len(FEEDS)} feeds")
    return out


def collect_hn(days: int = 90) -> list[dict]:
    since = int((datetime.now(timezone.utc) - timedelta(days=days)).timestamp())
    seen, out = set(), []
    for q in HN_QUERIES:
        try:
            data = get_json(HN_SEARCH.format(q=q.replace(" ", "%20"), since=since, pts=0))
        except Exception as e:
            print(f"[warn] hn {q}: {type(e).__name__}")
            continue
        for h in data.get("hits", []):
            title = _clean(h.get("title"))
            key = title.lower()[:60]
            if not key or key in seen:
                continue
            if not ESP_WORDS.search(f"{title} {h.get('story_text') or ''}"):
                continue
            seen.add(key)
            out.append({
                "title": title,
                "url": h.get("url") or f"https://news.ycombinator.com/item?id={h.get('objectID')}",
                "summary": _clean(h.get("story_text"), 300),
                "published": _pd((h.get("created_at") or "").replace("Z", "+0000")),
                "points": h.get("points") or 0,
                "comments": h.get("num_comments") or 0,
                "hn_url": f"https://news.ycombinator.com/item?id={h.get('objectID')}",
                "source": "hn",
                "source_label": "Hacker News",
                "group": "search",
            })
    return out


def collect_github(days: int = 365, min_stars: int = 5) -> list[dict]:
    now = datetime.now(timezone.utc)
    since = (now - timedelta(days=days)).strftime("%Y-%m-%d")
    seen, out = set(), []
    for base_q in GH_QUERIES:
        for page in (1, 2):
            q = f"{base_q} pushed:>{since}"
            try:
                data = gh(GH_SEARCH.format(q=q.replace(" ", "+").replace(":", "%3A")
                                           + f"&page={page}"))
            except Exception as e:
                print(f"[warn] github {base_q[:26]} p{page}: {type(e).__name__}")
                break
            rows = data.get("items", [])
            for r in rows:
                name = r["full_name"]
                if name in seen or r.get("stargazers_count", 0) < min_stars:
                    continue
                if r.get("archived") or r.get("fork"):
                    continue
                desc = r.get("description") or ""
                if LIB_WORDS.search(desc) or LIB_NAME.search(name):
                    continue
                if CONFIG_NAME.search(name) or CONFIG_DESC.search(desc):
                    continue
                blob = f"{name} {desc} {' '.join(r.get('topics') or [])}"
                if not ESP_WORDS.search(blob):
                    continue
                seen.add(name)
                out.append({
                    "title": name,
                    "url": r["html_url"],
                    "summary": _clean(desc, 300),
                    "published": _pd((r.get("created_at") or "").replace("+00:00", "Z")),
                    "pushed": _pd((r.get("pushed_at") or "").replace("+00:00", "Z")),
                    "stars": r.get("stargazers_count", 0),
                    "topics": r.get("topics") or [],
                    "language": r.get("language") or "",
                    "source": "github",
                    "source_label": "GitHub",
                    "group": "repo",
                })
            if len(rows) < 100:
                break
    return out


def collect_csdn(pages: int = 2) -> list[dict]:
    out, seen = [], set()
    for q in CSDN_QUERIES:
        for p in range(1, pages + 1):
            url = f"https://so.csdn.net/api/v3/search?q={quote(q)}&t=blog&p={p}"
            try:
                data = get_json(url, headers={"Referer": "https://so.csdn.net/"
                                              }, timeout=15)
            except Exception as e:
                print(f"[warn] csdn {q} p{p}: {type(e).__name__}")
                break
            rows = data.get("result_vos") or []
            if not rows:
                break
            for r in rows:
                # search results carry ?ops_request_misc=... tracking junk
                link = (r.get("url") or "").split("?")[0].strip()
                title = _clean(r.get("title"))
                if not link or not title or link in seen:
                    continue
                if CN_NOISE.search(title):
                    continue
                if not ESP_WORDS.search(f"{title} {r.get('description') or ''}"):
                    continue
                seen.add(link)
                out.append({
                    "title": title,
                    "url": link,
                    "summary": _clean(r.get("description") or r.get("digest"), 300),
                    "published": _from_ts_ms(r.get("create_time")),
                    "views": int(r.get("view") or 0) if str(r.get("view") or "0").isdigit() else 0,
                    "source": "csdn",
                    "source_label": "CSDN",
                    "group": "cn",
                })
            time.sleep(1.0)
    return out


def collect_juejin() -> list[dict]:
    out, seen = [], set()
    for q in JUEJIN_QUERIES:
        url = ("https://api.juejin.cn/search_api/v1/search?query=" + quote(q)
               + "&id_type=0&cursor=0&limit=20&search_type=0")
        try:
            data = get_json(url, headers={"Referer": "https://juejin.cn/"
                                          }, timeout=15)
        except Exception as e:
            print(f"[warn] juejin {q}: {type(e).__name__}")
            continue
        for row in data.get("data") or []:
            model = row.get("result_model") or {}
            info = model.get("article_info") or {}
            aid = str(info.get("article_id") or "")
            title = _clean(info.get("title"))
            if not aid or not title or aid in seen:
                continue
            if CN_NOISE.search(title):
                continue
            if not ESP_WORDS.search(f"{title} {info.get('brief_content') or ''}"):
                continue
            seen.add(aid)
            out.append({
                "title": title,
                "url": f"https://juejin.cn/post/{aid}",
                "summary": _clean(info.get("brief_content"), 300),
                "published": _from_ts(info.get("ctime")),
                "views": info.get("view_count") or 0,
                "likes": info.get("digg_count") or 0,
                "image": info.get("cover_image") or "",
                "source": "juejin",
                "source_label": "Juejin",
                "group": "cn",
            })
        time.sleep(1.0)
    return out


# ---------------------------------------------------------------- Bilibili
# The search endpoint is WBI-signed: `nav` hands out img_key/sub_key (no login
# needed), the two are permuted by a fixed table into a 32-char mixin key, and
# every request signs its sorted query string + wts with md5.
#
# Two behaviours make this host fragile, and both are handled here instead of in
# http.py: an un-warmed client gets a `v_voucher` risk token back (HTTP 200, zero
# results), and a datacentre exit IP earns a 412. Neither is exceptional, so they
# must not trip the global circuit breaker — one 412 there would silently cost
# the whole source for the run.
_WBI_TAB = [46, 47, 18, 2, 53, 8, 23, 32, 15, 50, 10, 31, 58, 3, 45, 35, 27, 43, 5, 49,
            33, 9, 42, 19, 29, 28, 14, 39, 12, 38, 41, 13, 37, 48, 7, 16, 24, 55, 40, 61,
            26, 17, 0, 1, 60, 51, 30, 4, 22, 25, 54, 21, 56, 59, 6, 63, 57, 62, 11, 36,
            20, 34, 44, 52]
# interleaved on purpose: the risk token usually arrives after the first few
# queries, so Chinese and English keywords take turns instead of queueing
BILI_QUERIES = ["esp32", "esp32 自制", "esp8266", "esp32 项目",
                "esphome", "esp32-s3", "esp32 开发板", "esp32-c3"]
BILI_ORDERS = ("pubdate", "click")
# the default bot UA gets an empty result set back, not an error
BILI_UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
           "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")


def _bili_get(url: str, hdrs: dict, timeout: int = 15) -> dict | None:
    """Direct fetch: Bilibili's risk responses are routine, the breaker is not."""
    try:
        req = urllib.request.Request(url, headers=hdrs)
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8", "replace"))
    except urllib.error.HTTPError as e:
        print(f"[warn] bilibili http {e.code}")
    except Exception as e:
        print(f"[warn] bilibili {type(e).__name__}")
    return None


def _bili_cookie() -> str:
    """Visit the homepage first: without a real buvid the search endpoint
    answers with a v_voucher risk token instead of results."""
    try:
        h = {"User-Agent": BILI_UA, "Accept": "text/html,application/xhtml+xml"}
        req = urllib.request.Request("https://www.bilibili.com/", headers=h)
        with urllib.request.urlopen(req, timeout=20) as r:
            raw = r.headers.get_all("Set-Cookie") or []
        return "; ".join(c.split(";", 1)[0] for c in raw)
    except Exception as e:
        print(f"[warn] bilibili cookie: {type(e).__name__}")
        return ""


def _bili_mixin(cookie: str) -> str:
    nav = _bili_get("https://api.bilibili.com/x/web-interface/nav",
                    {"Referer": "https://www.bilibili.com/", "User-Agent": BILI_UA,
                     "Cookie": cookie}) or {}
    img = nav["data"]["wbi_img"]["img_url"].rsplit("/", 1)[-1].split(".")[0]
    sub = nav["data"]["wbi_img"]["sub_url"].rsplit("/", 1)[-1].split(".")[0]
    return "".join((img + sub)[i] for i in _WBI_TAB)[:32]


def collect_bilibili(pages: int = 2) -> list[dict]:
    cookie = _bili_cookie()
    try:
        mixin = _bili_mixin(cookie)
    except Exception as e:
        print(f"[warn] bilibili nav: {type(e).__name__}")
        return []
    hdrs = {"Referer": "https://www.bilibili.com/", "Origin": "https://www.bilibili.com",
            "User-Agent": BILI_UA, "Cookie": cookie, "Accept": "application/json"}
    out, seen, empty = [], set(), 0
    for q in BILI_QUERIES:
        if empty >= 5:
            print(f"[warn] bilibili: {empty} consecutive empty queries, stopping early")
            break
        for order in BILI_ORDERS:
            got = 0
            for page in range(1, pages + 1):
                params = {"search_type": "video", "keyword": q, "page": page,
                          "page_size": 20, "order": order, "wts": int(time.time())}
                query = urlencode(sorted(params.items()))
                rid = hashlib.md5((query + mixin).encode()).hexdigest()
                data = _bili_get("https://api.bilibili.com/x/web-interface/wbi/search/type?"
                                 + query + "&w_rid=" + rid, hdrs)
                if data is None:
                    break
                payload = data.get("data") or {}
                rows = payload.get("result") or []
                if not rows:
                    if "v_voucher" in payload:
                        print(f"[warn] bilibili {q}/{order}: risk token")
                    break
                got += len(rows)
                for v in rows:
                    bvid = v.get("bvid") or ""
                    title = _clean(re.sub(r"</?em[^>]*>", "", v.get("title") or ""))
                    if not bvid or not title or bvid in seen:
                        continue
                    if CN_NOISE.search(title):
                        continue
                    if not ESP_WORDS.search(f"{title} {v.get('description') or ''}"):
                        continue
                    seen.add(bvid)
                    pic = v.get("pic") or ""
                    out.append({
                        "title": title,
                        "url": f"https://www.bilibili.com/video/{bvid}",
                        "summary": _clean(v.get("description"), 300),
                        "published": _from_ts(v.get("pubdate")),
                        "image": ("https:" + pic) if pic.startswith("//") else pic,
                        "views": v.get("play") or 0,
                        "author": v.get("author") or "",
                        "source": "bilibili",
                        "source_label": "Bilibili",
                        "group": "cn",
                    })
                time.sleep(1.5)
                if len(rows) < 20:
                    break
            if got:
                empty = 0
                break          # this query already produced rows, second order is redundant
            empty += 1
            time.sleep(1.5)
    print(f"[bilibili] {len(out)} videos kept ({len(BILI_QUERIES)} queries, 2 orders)")
    return out


def collect_all() -> list[dict]:
    items: list[dict] = []
    for fn in (collect_feeds, collect_hn, collect_github, collect_csdn, collect_juejin,
               collect_bilibili):
        started = time.time()
        try:
            got = fn()
            print(f"[source] {fn.__name__}: {len(got)} ({time.time() - started:.0f}s)")
            items.extend(got)
        except Exception as e:  # one dead source must not kill the run
            print(f"[warn] {fn.__name__} failed: {type(e).__name__}: {e}")
    return items

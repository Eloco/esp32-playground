"""UI strings for the five languages the site ships."""
from __future__ import annotations

LANGS = [
    ("en", "English", "ltr"),
    ("zh", "中文", "ltr"),
    ("ja", "日本語", "ltr"),
    ("ar", "العربية", "rtl"),
    ("ru", "Русский", "ltr"),
]

STRINGS = {
    "title": {
        "en": "ESP32 Playground Index",
        "zh": "ESP32 玩法索引",
        "ar": "فهرس مشاريع ESP32",
    },
    "tagline": {
        "en": "What people are actually building with ESP32 this week.",
        "zh": "这周大家在拿 ESP32 做什么。",
        "ar": "ما الذي يبنيه الناس فعلاً بـ ESP32 هذا الأسبوع.",
    },
    "blurb": {
        "en": "Finished builds you can copy — desk gadgets, handhelds, robots, home hacks.",
        "zh": "能照着复刻的成品：桌面小玩意、掌机、机器人、家里的改造。",
        "ar": "مشاريع مكتملة يمكنك تقليدها: أدوات مكتبية، أجهزة محمولة، روبوتات، تحسينات منزلية.",
    },
    "fresh": {"en": "new this week", "zh": "本周新增", "ar": "جديد هذا الأسبوع"},
    "total": {"en": "builds indexed", "zh": "收录项目", "ar": "مشروع مفهرس"},
    "heat": {"en": "heat", "zh": "热度", "ar": "السخونة"},
    "all": {"en": "All", "zh": "全部", "ar": "الكل"},
    "sort_top": {"en": "Top", "zh": "推荐", "ar": "الأفضل"},
    "sort_latest": {"en": "Latest", "zh": "最新", "ar": "الأحدث"},
    "sort_discover": {"en": "Discover", "zh": "随机发现", "ar": "اكتشاف"},
    "reshuffle": {"en": "Shuffle", "zh": "换一批", "ar": "خلط"},
    "filter": {"en": "Filter", "zh": "筛选", "ar": "تصفية"},
    "more": {"en": "Show more", "zh": "再看一些", "ar": "عرض المزيد"},
    "more_of": {"en": "of", "zh": "共", "ar": "من"},
    "sources": {"en": "Sources", "zh": "数据源", "ar": "المصادر"},
    "feeds": {"en": "Feeds & API", "zh": "订阅与接口", "ar": "الخلاصات والواجهة"},
    "about": {"en": "About", "zh": "关于", "ar": "حول"},
    "updated": {"en": "Updated", "zh": "更新于", "ar": "آخر تحديث"},
    "level": {"en": "Week", "zh": "本周", "ar": "الأسبوع"},
    "lang": {"en": "Language", "zh": "语言", "ar": "اللغة"},
    "no_results": {"en": "Nothing in this category yet.", "zh": "这个类别还没有内容。", "ar": "لا يوجد شيء في هذا التصنيف بعد."},
    "about_body": {
        "en": ("Thirteen sources: Hackaday (editor-picked finished builds), "
               "Adafruit Blog and CNX Software (board news and demos), Random Nerd Tutorials "
               "(wiring + code walkthroughs), Hacker News (technical discussion and Show HN), "
               "GitHub (repos you can clone), CSDN, Juejin and Bilibili for Chinese write-ups "
               "and build videos, Habr for Russian long-form builds, and heise, LinuxGizmos "
               "and Embedded.com for the European and embedded press. "
               "Ranking is source weight + freshness + popularity, used only to order the list."),
        "zh": ("十三个源：Hackaday（编辑筛过的成品）、Adafruit Blog 和 CNX Software（新板消息与演示）、"
               "Random Nerd Tutorials（接线 + 代码的完整教程）、Hacker News（技术讨论和 Show HN 首发）、"
               "GitHub（能直接 clone 的仓库），中文的 CSDN、掘金、B 站（实作视频），"
               "俄语长文的 Habr，以及 heise、LinuxGizmos、Embedded.com 的欧洲与嵌入式媒体。"
               "排序分只用于排先后，不是质量评分。"),
        "ar": ("ثلاثة عشر مصدراً: Hackaday (مشاريع مكتملة يختارها المحررون)، وAdafruit Blog "
               "وCNX Software (أخبار اللوحات والعروض)، وRandom Nerd Tutorials (توصيل وكود خطوة بخطوة)، "
               "وHacker News (نقاش تقني وإطلاقات Show HN)، وGitHub (مستودعات جاهزة للاستنساخ)، "
               "وCSDN وJuejin وBilibili للمقالات الصينية وفيديوهات البناء، "
               "وHabr للمقالات الروسية الطويلة، وheise وLinuxGizmos وEmbedded.com للصحافة الأوروبية والمتخصصة. "
               "الترتيب يعتمد على وزن المصدر والحداثة والشعبية فقط."),
    },
    "feed_rss": {"en": "RSS feed", "zh": "RSS 订阅", "ar": "خلاصة RSS"},
    "feed_atom": {"en": "Atom feed", "zh": "Atom 订阅", "ar": "خلاصة Atom"},
    "api_items": {"en": "All items (JSON)", "zh": "全部条目 JSON", "ar": "كل العناصر JSON"},
    "api_latest": {"en": "This week (JSON)", "zh": "本周 JSON", "ar": "هذا الأسبوع JSON"},
    "api_meta": {"en": "Status (JSON)", "zh": "状态 JSON", "ar": "الحالة JSON"},
    "llms": {"en": "llms.txt for agents", "zh": "给 agent 的 llms.txt", "ar": "llms.txt للوكلاء"},
    "repos": {"en": "GitHub repo", "zh": "GitHub 仓库", "ar": "مستودع GitHub"},
}

_RU = {'title': 'Индекс проектов ESP32', 'tagline': 'Что люди на самом деле собирают на ESP32 на этой неделе.', 'blurb': 'Готовые сборки, которые можно повторить: настольные гаджеты, портативки, роботы, домашние поделки.', 'fresh': 'новых за неделю', 'total': 'проектов в индексе', 'heat': 'активность', 'all': 'Все', 'sort_top': 'Лучшие', 'sort_latest': 'Новые', 'sort_discover': 'Случайно', 'reshuffle': 'Ещё', 'filter': 'Фильтр', 'more': 'Показать ещё', 'more_of': 'из', 'sources': 'Источники', 'feeds': 'Ленты и API', 'about': 'О проекте', 'updated': 'Обновлено', 'level': 'Неделя', 'lang': 'Язык', 'no_results': 'В этой категории пока пусто.', 'about_body': 'Тринадцать источников: Hackaday (готовые проекты, отобранные редакторами), Adafruit Blog и CNX Software (новости плат и демо), Random Nerd Tutorials (подключение и код по шагам), Hacker News (технические обсуждения и Show HN), GitHub (репозитории, которые можно клонировать), CSDN, Juejin и Bilibili для китайских материалов, Habr для русскоязычных статей, heise, LinuxGizmos и Embedded.com. Рейтинг — вес источника + свежесть + популярность, только для порядка в списке.', 'feed_rss': 'RSS-лента', 'feed_atom': 'Atom-лента', 'api_items': 'Все записи (JSON)', 'api_latest': 'Эта неделя (JSON)', 'api_meta': 'Статус (JSON)', 'llms': 'llms.txt для агентов', 'repos': 'Репозиторий GitHub'}
for _k, _v in _RU.items():
    STRINGS.setdefault(_k, {})["ru"] = _v

_JA = {'title': 'ESP32 Playground Index', 'tagline': '今週、みんなが ESP32 で実際に作っているもの。', 'blurb': 'そのまま真似できる完成品：卓上ガジェット、携帯機、ロボット、家の改造。', 'fresh': '今週の新着', 'total': '件を収録', 'heat': '熱量', 'all': 'すべて', 'sort_top': 'おすすめ', 'sort_latest': '新しい順', 'sort_discover': 'ランダム発見', 'reshuffle': '入れ替え', 'filter': '絞り込み', 'more': 'もっと見る', 'more_of': '/', 'sources': 'データ源', 'feeds': 'フィードと API', 'about': 'このサイトについて', 'updated': '更新', 'level': '今週', 'lang': '言語', 'no_results': 'このカテゴリはまだ空です。', 'about_body': '13 の情報源：Hackaday（編集者が選んだ完成品）、Adafruit Blog と CNX Software（新ボードのニュースとデモ）、Random Nerd Tutorials（配線とコードの手順）、Hacker News（技術的な議論と Show HN）、GitHub（clone できるリポジトリ）、中国語の CSDN・掘金・Bilibili（実作記事と動画）、ロシア語の長文は Habr、さらに heise・LinuxGizmos・Embedded.com の欧州・組み込み系メディア。順位は情報源の重み＋新しさ＋人気で決まるだけで、品質評価ではありません。', 'feed_rss': 'RSS フィード', 'feed_atom': 'Atom フィード', 'api_items': '全項目（JSON）', 'api_latest': '今週（JSON）', 'api_meta': 'ステータス（JSON）', 'llms': 'agent 向け llms.txt', 'repos': 'GitHub リポジトリ'}
for _k, _v in _JA.items():
    STRINGS.setdefault(_k, {})["ja"] = _v

def t(key: str, lang: str = "en") -> str:
    row = STRINGS.get(key, {})
    return row.get(lang) or row.get("en") or key


def all_strings() -> dict:
    return STRINGS

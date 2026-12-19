"""UI strings for the four languages the site ships."""
from __future__ import annotations

LANGS = [
    ("en", "English", "ltr"),
    ("zh", "中文", "ltr"),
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
    "feeds": {"en": "Feeds & API", "zh": "订阅与接口", "ar": "الخلاصات والواجهة"},
    "about": {"en": "About", "zh": "关于", "ar": "حول"},
    "updated": {"en": "Updated", "zh": "更新于", "ar": "آخر تحديث"},
    "level": {"en": "Week", "zh": "本周", "ar": "الأسبوع"},
    "lang": {"en": "Language", "zh": "语言", "ar": "اللغة"},
    "no_results": {"en": "Nothing in this category yet.", "zh": "这个类别还没有内容。", "ar": "لا يوجد شيء في هذا التصنيف بعد."},
    "about_body": {
        "en": "A weekly index of finished ESP32 projects with category filters, multiple languages, and downloadable data feeds.",
        "zh": "每周更新的 ESP32 成品项目索引，支持分类浏览、多语言切换和数据订阅。",
        "ar": "فهرس أسبوعي لمشاريع ESP32 المكتملة، مع تصنيفات وواجهات متعددة اللغات وخلاصات بيانات.",
    },
    "feed_rss": {"en": "RSS feed", "zh": "RSS 订阅", "ar": "خلاصة RSS"},
    "feed_atom": {"en": "Atom feed", "zh": "Atom 订阅", "ar": "خلاصة Atom"},
    "api_items": {"en": "All items (JSON)", "zh": "全部条目 JSON", "ar": "كل العناصر JSON"},
    "api_latest": {"en": "This week (JSON)", "zh": "本周 JSON", "ar": "هذا الأسبوع JSON"},
    "api_meta": {"en": "Status (JSON)", "zh": "状态 JSON", "ar": "الحالة JSON"},
    "llms": {"en": "llms.txt for agents", "zh": "给 agent 的 llms.txt", "ar": "llms.txt للوكلاء"},
    "repos": {"en": "GitHub repo", "zh": "GitHub 仓库", "ar": "مستودع GitHub"},
}

_RU = {'title': 'Индекс проектов ESP32', 'tagline': 'Что люди на самом деле собирают на ESP32 на этой неделе.', 'blurb': 'Готовые сборки, которые можно повторить: настольные гаджеты, портативки, роботы, домашние поделки.', 'fresh': 'новых за неделю', 'total': 'проектов в индексе', 'heat': 'активность', 'all': 'Все', 'sort_top': 'Лучшие', 'sort_latest': 'Новые', 'sort_discover': 'Случайно', 'reshuffle': 'Ещё', 'filter': 'Фильтр', 'more': 'Показать ещё', 'more_of': 'из', 'feeds': 'Ленты и API', 'about': 'О проекте', 'updated': 'Обновлено', 'level': 'Неделя', 'lang': 'Язык', 'no_results': 'В этой категории пока пусто.', 'about_body': 'Еженедельный индекс готовых проектов ESP32 с категориями, несколькими языками и потоками данных для подписки.', 'feed_rss': 'RSS-лента', 'feed_atom': 'Atom-лента', 'api_items': 'Все записи (JSON)', 'api_latest': 'Эта неделя (JSON)', 'api_meta': 'Статус (JSON)', 'llms': 'llms.txt для агентов', 'repos': 'Репозиторий GitHub'}
for _k, _v in _RU.items():
    STRINGS.setdefault(_k, {})["ru"] = _v

def t(key: str, lang: str = "en") -> str:
    row = STRINGS.get(key, {})
    return row.get(lang) or row.get("en") or key


def all_strings() -> dict:
    return STRINGS

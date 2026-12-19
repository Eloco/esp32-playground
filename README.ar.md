# فهرس ملعب ESP32

[English](README.md) · [中文](README.zh.md) · **العربية** · [Русский](README.ru.md)

[![site](https://img.shields.io/badge/site-live-3ddc84)](https://eloco.github.io/esp32-playground/)
[![rss](https://img.shields.io/badge/rss-feed.xml-orange)](https://eloco.github.io/esp32-playground/feed.xml)
[![json](https://img.shields.io/badge/api-json-4f9cf9)](https://eloco.github.io/esp32-playground/api/latest.json)
[![llms](https://img.shields.io/badge/llms.txt-for%20agents-8b97a5)](https://eloco.github.io/esp32-playground/llms.txt)
[![license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

**ما الذي يبنيه الناس فعلاً باستخدام ESP32 هذا الأسبوع.**

فهرس أسبوعي لمشاريع ESP32 *المكتملة والقابلة للنسخ* — أدوات مكتبية، أجهزة محمولة، روبوتات،
تعديلات منزلية، نقل أنظمة تشغيل.

**الموقع المباشر → https://eloco.github.io/esp32-playground/**
&nbsp;·&nbsp; [English](https://eloco.github.io/esp32-playground/?lang=en) &nbsp;·&nbsp;
[中文](https://eloco.github.io/esp32-playground/?lang=zh) &nbsp;·&nbsp;
[Русский](https://eloco.github.io/esp32-playground/?lang=ru)

<img src="docs/screenshot-ar.png" width="49%" alt="العربية"> <img src="docs/screenshot-en.png" width="49%" alt="English">

---

## ثلاث عشرة فئة

`أنظمة ومنافذ` · `شاشات وإضاءة` · `أجهزة محمولة وألعاب` · `ريترو وطرفيات` ·
`صوت وسينث` · `راديو واتصالات` · `روبوتات وحركة` · `منزل وبيئة` ·
`أدوات وأمن` · `أجهزة إدخال` · `أجهزة قابلة للارتداء` · `رؤية` · `أخرى`

التصنيف ينظر إلى العنوان والملخص فقط. تُتجاهل وسوم GitHub عمداً: كل مستودع ESP32 يحمل
`esp32` و`wifi` و`iot`، فكانت الوسوم ستضع القائمة كلها في «راديو واتصالات».

## نقاط النهاية

كل ما يعرضه الموقع منشور أيضاً كملفات عادية — بلا مفتاح، بلا مشاكل CORS.

| المسار | الغرض |
| --- | --- |
| `/api/items.json` | كل المشاريع المفهرسة، مرتبة |
| `/api/latest.json` | آخر 7 أيام فقط |
| `/api/meta.json` | المستوى والحرارة والعدادات وتوزيع الفئات |
| `/api/i18n.json` | نصوص الواجهة بـ `en` و`zh` و`ar` و`ru` |
| `/feed.xml` | RSS 2.0، أحدث 50 |
| `/atom.xml` | Atom، أحدث 50 |
| `/llms.txt` | ملف تعريف واحد للوكلاء |
| `/level.txt` | `2|6.5|BUSY|Cheap LED Clock Fixed by New ESP32 Bra` |
| `/sitemap.xml` و`/robots.txt` | للزحف |

`level.txt` موجود ليتمكن متحكم دقيق من رسم الحالة كلها بطلب HTTP واحد:
`<level>|<heat>|<CODE>|<ascii brief>`. المستويات `0`–`3` تعني هادئ / نشاط / مزدحم / كرنفال.

يتضمن كل عنصر رابطه الأصلي واسم المصدر. تحتفظ البطاقات بلغتها الأصلية، ويظهر النص المترجم عند توفره وتبديل لغة الواجهة.

### للوكلاء

اقرأ `llms.txt` أولاً — يشرح المخطط وعقد المستوى والحالة الراهنة. ثم اسحب `api/latest.json`.
كل عنصر يحمل `url` الخاص به، فاستشهد بالمشروع نفسه لا بهذا الفهرس.

## التحديثات

يُحدّث المشرفون الفهرس دوريًا؛ يوفّر هذا المستودع الفهرس العام والموقع وواجهات البيانات.

## الترخيص

MIT — انظر [LICENSE](LICENSE). المشاريع المرتبطة تحتفظ بتراخيصها الخاصة.

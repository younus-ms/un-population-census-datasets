# تعدادات الأمم المتحدة — UN population census datasets

**أسئلة يجيبها:** أي البلدان نشرت تعدادها؟ وما الذي يبقى غير منشور؟
**Questions it answers:** Which countries published their census, and what stays unpublished?

> **البيانات غير مضمّنة في هذا المستودع** — ترخيص المصدر لا يسمح بإعادة توزيع البيانات. الكود وسكربتات البناء والتحليلات موجودة كاملة، وطريقة تنزيل البيانات من المصدر مشروحة في قسم تحديث البيانات أدناه.
> **The data is not included in this repository** — the source licence does not permit redistribution. The code, build scripts and analyses are complete; how to fetch the data yourself is described in the data-refresh section below.


![لقطة من البرنامج / Screenshot](shots/overview-ar.png)


**ملف واحد يفتح بالنقر المزدوج، يعمل بدون إنترنت، عربي + إنجليزي.**
**One file, opens by double-click, works fully offline, Arabic + English.**

---

## ما هذا المشروع — What this is

تطبيق تحليلي لبيانات تعدادات السكان التي تجمعها شعبة الإحصاء بالأمم المتحدة من الأجهزة الإحصائية الوطنية منذ ١٩٩٥: عشرون دولة، من تعداد ١٩٤٨ إلى تعداد ٢٠٢٤، و١٣ جدولاً خاماً، و١٢٢ تحليلاً مرقّماً، وخمس بطاقات محاكاة.

An analysis app for the population census datasets the UN Statistics Division collects from national statistical offices since 1995: twenty countries, censuses from 1948 to 2024, thirteen raw tables, 122 numbered analyses and five simulation cards.

**المصدر — Source:** United Nations Statistics Division, *Demographic Statistics Database (POP)*, product page
<https://unstats.un.org/unsd/demographic-social/products/dyb/dybcensusdata/> — data served from `data.un.org`.

**الترخيص — Licence:** بيانات الأمم المتحدة متاحة للاستخدام غير التجاري مع ذكر المصدر، والاستخدام التجاري أو إعادة النشر تحتاج إذناً كتابياً. هذا الملف أداة تحليل شخصية: لا ينشر البيانات ولا يبيعها. (النص الكامل داخل التطبيق، شاشة المصادر والمنهج.)
UN data may be used for non-commercial purposes with attribution; commercial use or redistribution needs written permission. This file is a personal analysis tool and neither republishes nor sells the data. (Full wording inside the app, on the sources screen.)

---

## كيف تفتحه — How to open

انقر مزدوجاً على `UN-Census.html`. يفتح في أي متصفح حديث، بلا سيرفر وبلا إنترنت وبلا أي مكتبة خارجية.
Double-click `UN-Census.html`. It opens in any modern browser with no server, no internet and no external library.

- زر العربية / English في الأعلى، وقائمة **اللغة الافتراضية** تحدد لغة الفتح القادمة (محفوظة في المتصفح).
- روابط مباشرة: `UN-Census.html?tab=analyses&lang=ar` أو `?tab=simulate&lang=en`.
- `?selftest=1` يشغّل الاختبار الذاتي ويكتب نتيجته في الصفحة.

---

## الشاشات الست — The six screens

| الشاشة | Screen | المحتوى |
|---|---|---|
| نظرة عامة | Overview | ستة أرقام رئيسية لمصر، رسم سكان مصر في كل تعداد، جدول تغطية المؤشرات |
| السلاسل | Series | مؤشر واحد سنة بسنة لدولة واحدة، بجدول ووسم السنوات الغائبة |
| المقارنة | Comparison | ترتيب الدول العشرين في مؤشر واحد، كل دولة في آخر تعداد لها |
| المحاكاة | Simulation | خمس بطاقات: المعادلة بالأرقام، المقاس مقابل المحسوب، وحساب عكسي |
| التحليلات | Analyses | ١٢٢ تحليلاً مرقّماً في عشرة أقسام |
| المصادر والمنهج | Sources and method | المصدر، الترخيص، ما لا تقوله البيانات، وطريقة التحقق |

كل شاشة وكل رسم وكل جدول وكل متحكم يحمل شرحاً مبسطاً مطوياً (ما الذي يقيسه، مثال من الحياة، من أين تأتي الأرقام، لماذا يهم).

---

## التغطية — Coverage

- **٢٠ دولة:** مصر، السعودية، المغرب، الأردن، تركيا، جنوب أفريقيا، الجزائر، تونس، ليبيا، السودان، الإمارات، الكويت، قطر، لبنان، العراق، اليمن، عُمان، البحرين، فلسطين، سوريا.
- **١٣ جدولاً:** ١ (السكان والجنس والحضر)، ٢٢ (السن والجنس)، ٢٣ (الحالة الزواجية)، ٢٤ (المولودون في الخارج)، ٢٨ (الدين)، ٢٩ (الالتحاق بالمدرسة)، ٣٠ (التحصيل التعليمي)، ٣١ (القراءة والكتابة)، ٣٢ (النشاط الاقتصادي)، ٤٠ (الأطفال المولودون أحياء)، ٤٤ (بلد الميلاد)، ٥٠ (حجم الأسرة)، ١٢٦ (الجنسية).
- **٤٨ مؤشراً** محسوباً من الجداول، منها ٢٩ مؤشراً في شاشتي السلاسل والمقارنة، و١٠٦ جدول توزيع سنّي.

---

## الأرقام وكيف تُقرأ — The numbers and how to read them

- كل رقم يحمل جدوله وسنة تعداده. لا يوجد رقم واحد بلا مصدر مسمّى.
- **السنوات الغائبة تبقى فجوات** ولا تُستوفى بالاستيفاء أو بالصفر. الخانة الفارغة تعني «غير منشور».
- صفوف التقديرات (Estimate) مستبعدة تماماً؛ السلسلة تعدادات فعلية فقط.
- لكل دولة وسنة مفهوم تعداد واحد (حاضر de facto أو مقيم de jure)، ولا تُخلط الجولات المختلفة المفهوم.
- توزيع الأعمار يُبنى من عائلة واحدة: فئات خمسية أو سنوات مفردة، لا الاثنين معاً.
- أي جدول لا تجمع أجزاؤه إلى الإجمالي المطبوع يُرفض ويُسجَّل في سجل الفحص.

---

## ما تحقّقنا منه — What was checked

- **سكربت تحقق مستقل** (`build/verify.py`) يعيد حساب ٥٢ رقماً من ملفات CSV الخام بكود منفصل تماماً عن التطبيق، ويقارنها بما الصفحة تطبعه في متصفح حقيقي: **٥٢ من ٥٢ متطابقة**.
- **اختبار ذاتي** داخل التطبيق: يفتح الشاشات الست في اللغتين، ويمشي على كل مؤشر وكل دولة وكل متحكم محاكاة، ويفتح كل شرح، ويتأكد أن كل تحليل فيه أرقام ومعادلة وافتراض وخلاصة: **١٦٥٣ فحصاً، صفر أخطاء**.
- **مراجعة بصرية** لصور الشاشات الحقيقية، وأُصلح ما أظهرته: تراكم كروت الأرقام، وانقلاب اتجاه المعادلات العربية.

### خطأ بيانات حقيقي أُمسك — a real data error caught

في جدول الأمم المتحدة للأمية (الجدول ٣١) لمصر سنة ٢٠٠٦، الصفوف مقلوبة: «قارئ» ١٧٬٠٢٣٬٥١٧ و«أمّي» ٤٠٬٣٦٥٬٤٢٢ من أصل ٥٧٬٤٣٤٬٨٨٤ في سن ١٠+، أي أمية ٧٠.٣٪، مقابل ٢٥.٨٪ في ٢٠١٧ ونحو ٢٩.٦٪ في تعداد ٢٠٠٦ الرسمي. الرقمان هما بالضبط قيمتا الأمي والقارئ الرسميتين لكن مقلوبتين. **استُبعدت سنة ٢٠٠٦ من سلسلة الأمية** ولم تُصحَّح يدوياً، والخطأ موثّق في التحليل ١٢٢ وفي شاشة المصادر.

In the UN literacy table (31) for Egypt 2006 the rows are inverted: "literate" 17,023,517 against "illiterate" 40,365,422 of 57,434,884 aged 10+ (70.3%), against 25.8% in 2017 and about 29.6% in the official 2006 census. The two numbers are exactly the official illiterate and literate counts, swapped. The 2006 year is excluded from the illiteracy series and was not hand-corrected; the fault is documented in analysis 122 and on the sources screen.

---

## ما لا تقوله البيانات — Limits

- نقاط قليلة لكل مؤشر (واحدة إلى ثلاث لكل دولة)، فلا اتجاه إحصائي موثوق.
- السنوات مختلفة بين الدول، وأي مجموع إقليمي تقديري لا سنة واحدة.
- سن أساس جدول الحالة الزواجية يختلف (١٥+ أو ١٦+ أو ١٨+) حسب الدولة والجولة، والمقارنة الصحيحة هي فئة عمرية ثابتة (٣٠–٣٤).
- لا دخل ولا فقر ولا جودة خدمة في هذه الجداول.
- التعداد يقيس من أُحصي، ومن لم يُحصَ لا يظهر.

---

## الملفات — Files

```
UN-Census.html                     التطبيق (ملف واحد، بدون إنترنت)
README.md                          هذا الملف
LOG.md                             سجل البناء والقرارات
CODE-GUIDE.md                      شرح الكود وكيف يعاد بناؤه
UN-Census-source.zip               البيانات الخام + سكربتات البناء + data.json + analyses.json
screenshots/                       صور حقيقية من التطبيق (٨ صور)
```

## إعادة البناء — Rebuilding

```bash
python3 build/extract.py        # raw/*.csv  -> out/data.json
python3 build/make_analyses.py  # data.json  -> out/analyses.json
python3 build/make_app.py       # -> dist/UN-Census.html
python3 build/verify.py         # independent check against a real browser
```

## لينكس / Linux

```bash
bash run.sh
```

البيانات غير مضمّنة هنا، فالسكربت يتأكد من بايثون ويترجم سكربتات البناء ويطبع أمر البناء `python3 build/extract.py` بعد تنزيل البيانات من المصدر.

```bash
bash run.sh
```

The data is not included, so the script checks python3, compiles the build scripts and prints the build command `python3 build/extract.py` to run after fetching the data from the source.

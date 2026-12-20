# HISN — Arabic vulnerability assessment & reporting tool

**حِصن** — أداة تقييم الثغرات وشرح الإصلاح

**HISN** is a single-file, offline-first web app for penetration testers and security teams who work in Arabic: score findings with **CVSS v3.1**, look up any of the **60 vulnerability types** with detection steps and fixes, enrich CVEs with **NVD, EPSS and CISA KEV**, import **Nmap / ZAP / Nessus** results, and generate a client-ready report. No server, no account, no build step.

**[Live tool →](https://mohamedhanyegdm-sudo.github.io/hisn-vuln-tool/)** · **[Admin console](https://mohamedhanyegdm-sudo.github.io/hisn-vuln-tool/admin.html)** · **[Architecture](docs/ARCHITECTURE.md)**

---

أداة عربية في ملف واحد: بتقيّم خطورة الثغرة بدرجة **CVSS v3.1**، وبتشرح نوعها وإزاي تصلحها،
وبتقرا سكرين شوت أو وصف بالعربي وتقولك نوع الثغرة، وبتجمع كذا ثغرة في **تقرير واحد** جاهز للتسليم.
الواجهة كلها بالعربي والمصطلحات التقنية بالإنجليزي، وبتشتغل بالكامل من غير إنترنت.

**[افتح الأداة](https://mohamedhanyegdm-sudo.github.io/hisn-vuln-tool/)** ·
**[لوحة التحكم](https://mohamedhanyegdm-sudo.github.io/hisn-vuln-tool/admin.html)** ·
**[شرح البنية](docs/ARCHITECTURE.md)**

![حاسبة CVSS — درجة 9.8 مع المتجه الجاهز للنسخ](docs/screenshots/00-hero.png)

---

## إيه اللي بتعمله

| القسم | اللي بتاخده |
| --- | --- |
| **حاسبة CVSS** | درجة من 10 ومتجه `CVSS:3.1/...` جاهز للنسخ، مع شرح كل مقياس |
| **دليل الثغرات** | 60 نوع ثغرة: يعني إيه، إزاي تكتشفها، إزاي تصلحها بالترتيب، مثال كود، ATT&CK، وامتثال |
| **بحث CVE** | رقم CVE واحد → درجة من NVD + احتمال EPSS + هل هو في CISA KEV + الحكم النهائي |
| **وصف بكلامك** | تكتب اللي شوفته بالعربي، والأداة تقترح نوع الثغرة والمتجه مع سبب لكل مقياس |
| **تحليل صورة** | ترفع سكرين شوت للثغرة، والأداة تقراها وتقول نوعها والدليل اللي شافته وأول خطوة إصلاح |
| **استيراد فحص** | نتيجة **Nmap** أو **ZAP** أو **Nessus** تتقرا في المتصفح وتتطابق على دليل الثغرات، مع معاينة قبل الإضافة |
| **الثغرات والتقرير** | تجمع الثغرات في قائمة، والتقرير يتولّد لوحده: ملخص تنفيذي، توزيع الخطورة، تفاصيل، خطة إصلاح |
| **سلسلة الهجوم** | تربط الثغرات ببعضها بمنطق المهاجم، وتحسب خطورة السلسلة كلها |

الفكرة الأساسية: **الدرجة لوحدها مش قرار.** CVSS بيقيس الضرر لو حصل استغلال، EPSS بيقيس احتمال
إنه يحصل، وCISA KEV بيقول إنه حصل فعلًا. الأداة بتجمع التلاتة في حكم واحد: ابدأ بيها النهاردة،
خلال 48 ساعة، خلال أسبوع، ولا في دورة الصيانة.

---

## تحليل الصورة — مفتاحك انت، في متصفحك انت

قراءة السكرين شوت بتستخدم **Gemini API** بمفتاح مجاني بتجيبه بنفسك من
[aistudio.google.com/apikey](https://aistudio.google.com/apikey). المفتاح بيتحفظ في متصفحك
(`localStorage`) وبيتبعت لجوجل وقت التحليل بس.

**مفيش مفتاح مكتوب في الموقع ولا في المستودع.** كل زائر بيستخدم مفتاحه، ولو مش عايز مفتاح
خالص، «وصف بكلامك» شغال بقواعد محلية بدون أي مفتاح ولا إنترنت.

الصورة بتتصغّر في المتصفح قبل ما تتبعت (أقصى ضلع 1600px)، والأداة بتختار الموديل المتاح
للمفتاح لوحدها، فلو جوجل غيّرت أسماء الموديلات الميزة بتكمل شغالة.

---

## استيراد نتيجة فحص — Nmap وZAP وNessus

بدل ما تكتب اللي لقيته بإيدك، ارفع نتيجة الفحص نفسها: **Nmap XML** (`nmap -oX`)،
**OWASP ZAP JSON**، أو **Nessus** (`.nessus`). الملف بيتقرا في المتصفح بس — مفيش رفع لأي سيرفر،
والصيغة بتتعرّف من محتوى الملف مش من امتداده.

الأداة بتحوّل كل نتيجة لمرشح، وبتطابقه على نوع في دليل الثغرات بقواعد مكتوبة:

- **ZAP:** اسم التنبيه (و`cweid` لو الاسم مش واضح) → أقرب نوع في الدليل.
- **Nessus:** اسم الفحص، وبعده `cwe` اللي الأداة كتبته.
- **Nmap:** المنفذ واسم الخدمة والبانر (RDP، VNC، Telnet، قواعد بيانات مكشوفة، TLS قديم من
  سكربت `ssl-enum-ciphers` …).

بعد كده بتشوف معاينة: إيه اللي اتطابق مؤكد، إيه اللي مطابقة تقريبية، وإيه اللي محتاج فرز —
وتختار اللي يتضاف. اللي بيتضاف بيتعامل زي أي ثغرة يدوية: بياخد درجة، بيظهر في التقرير،
وبيدخل PDF العميل.

**قاعدة صارمة: مفيش درجة ولا CWE بنخترعها.** لو مفيش مطابقة في الدليل والأداة مدّت درجة
CVSS، الثغرة بتتحفظ «بانتظار الفرز» من غير درجة خالص، ومعاها نص الأداة زي ما هو — لحد ما
تفرزها وتكتب متجه بنفسك. والملفات الكبيرة بتتقرا على قطع مع شريط تقدم: أقصى 80 ميجا،
وأقصى 2,500 نتيجة في المرة، ورسالة واضحة لو الملف عدّى الحد.

---

## لقطات الشاشة

اضغط على أي صورة تفتحها بالحجم الكامل.

<table>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/01-cvss-calculator.png"><img src="docs/screenshots/01-cvss-calculator.png" width="370" alt="حاسبة CVSS"></a><br><sub><b>حاسبة CVSS</b> — الدرجة والمتجه لكل مقياس بشرحه</sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/02-vulnerability-playbook.png"><img src="docs/screenshots/02-vulnerability-playbook.png" width="370" alt="دليل الثغرات"></a><br><sub><b>دليل الثغرات</b> — 60 نوع بشرح وإصلاح وكود وATT&CK</sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/03-cve-lookup.png"><img src="docs/screenshots/03-cve-lookup.png" width="370" alt="بحث CVE"></a><br><sub><b>بحث CVE</b> — NVD + EPSS + KEV والحكم النهائي</sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/04-describe-in-your-words.png"><img src="docs/screenshots/04-describe-in-your-words.png" width="370" alt="تحليل صورة أو وصف بكلامك"></a><br><sub><b>صورة أو كلام</b> — سكرين شوت بالذكاء الاصطناعي، أو وصف بقواعد محلية</sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/05-findings-and-report.png"><img src="docs/screenshots/05-findings-and-report.png" width="370" alt="الثغرات والتقرير"></a><br><sub><b>الثغرات والتقرير</b> — القائمة والتقرير جنب بعض</sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/07-attack-chain.png"><img src="docs/screenshots/07-attack-chain.png" width="370" alt="سلسلة الهجوم"></a><br><sub><b>سلسلة الهجوم</b> — ترتيب بمنطق المهاجم ودرجة للسلسلة</sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/06-report-preview.png"><img src="docs/screenshots/06-report-preview.png" width="240" alt="معاينة التقرير"></a><br><sub><b>التقرير</b> — <a href="docs/screenshots/06b-report-full.png">التقرير كامل</a></sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/08-admin-token-gate.png"><img src="docs/screenshots/08-admin-token-gate.png" width="370" alt="لوحة التحكم مقفولة"></a><br><sub><b>لوحة التحكم</b> — <a href="docs/screenshots/09-admin-editor-texts.png">محرر النصوص</a> · <a href="docs/screenshots/10-admin-editor-playbook.png">محرر الثغرات</a> (لقطات قديمة)</sub></td>
</tr>
</table>

---

## المخططات — الموقع كله في خمس صور

خمس مخططات بتغطي النظام من أوله لآخره. كل واحد بيتفتح في المتصفح كـ SVG (بيكبر من غير ما يتشوّه)،
ومعه نسخة `.drawio` تتفتح في [diagrams.net](https://app.diagrams.net) وتتعدّل براحتك
(File › Open From › Device).

<table>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/diagrams/01-overview.svg"><img src="docs/diagrams/01-overview.png" width="440" alt="الصورة الكاملة"></a><br><sub><b>١ · الصورة الكاملة</b> — من فتح الصفحة للتقرير: المدخلات، الوحدات، المخرجات، التخزين، الخدمات الخارجية، والأوفلاين<br><a href="docs/diagrams/01-overview.svg">SVG</a> · <a href="docs/diagrams/01-overview.drawio">drawio</a></sub></td>
<td width="50%" align="center" valign="top"><a href="docs/diagrams/02-cvss-engine.svg"><img src="docs/diagrams/02-cvss-engine.png" width="440" alt="محرك CVSS"></a><br><sub><b>٢ · محرك CVSS</b> — الـ8 مقاييس بأوزانها، معادلة FIRST خطوة بخطوة، الدرجة والمتجه، وسلم الأولويات<br><a href="docs/diagrams/02-cvss-engine.svg">SVG</a> · <a href="docs/diagrams/02-cvss-engine.drawio">drawio</a></sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/diagrams/03-content-and-report.svg"><img src="docs/diagrams/03-content-and-report.png" width="440" alt="المحتوى والتقرير"></a><br><sub><b>٣ · المحتوى والتقرير</b> — حقول الـ60 نوع، مين بيستخدم الدليل، أقسام التقرير، ودورة تعديل المحتوى من اللوحة<br><a href="docs/diagrams/03-content-and-report.svg">SVG</a> · <a href="docs/diagrams/03-content-and-report.drawio">drawio</a></sub></td>
<td width="50%" align="center" valign="top"><a href="docs/diagrams/04-screenshot-analysis.svg"><img src="docs/diagrams/04-screenshot-analysis.png" width="440" alt="تحليل الصورة"></a><br><sub><b>٤ · تحليل الصورة</b> — الرفع والتصغير، المفتاح، اختيار الموديل، الطلب والرد، وكل مسارات الفشل<br><a href="docs/diagrams/04-screenshot-analysis.svg">SVG</a> · <a href="docs/diagrams/04-screenshot-analysis.drawio">drawio</a></sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/diagrams/05-offline-online.svg"><img src="docs/diagrams/05-offline-online.png" width="440" alt="أوفلاين وأونلاين"></a><br><sub><b>٥ · أوفلاين وأونلاين</b> — إيه اللي بيشتغل من غير إنترنت، وإيه اللي بيحتاج اتصال، وبديل كل خدمة<br><a href="docs/diagrams/05-offline-online.svg">SVG</a> · <a href="docs/diagrams/05-offline-online.drawio">drawio</a></sub></td>
<td width="50%" align="center" valign="top"><sub><b>ملفات تانية</b><br><a href="docs/ARCHITECTURE.md">شرح البنية</a> — كل وحدة إزاي بتشتغل، ماذا يحدث عند التحميل، أوفلاين/أونلاين، أين تعيش البيانات<br><a href="SETUP-ADMIN.md">إعداد لوحة التحكم</a> — عمل التوكن، نشره، وإلغاؤه، والأخطاء الشائعة</sub></td>
</tr>
</table>

---

## أوفلاين وأونلاين

الأداة بتشتغل كاملة بدون إنترنت: الحاسبة، الدليل، التصنيف، التقرير، السلسلة، وفحص CISA KEV
(الكتالوج مضمّن — 1,861 ثغرة)، واستيراد نتيجة الفحص. اللي بيحتاج اتصال أربع حاجات اختيارية فقط:
تحليل الصورة، بحث أي CVE في NVD، جلب EPSS، وتحديث كتالوج KEV.
لو فشلت واحدة منهم، رسالة واضحة والأداة تكمل.

كل حاجة بتتحفظ على جهازك في `localStorage` المتصفح. مفيش حساب، مفيش سيرفر بيستقبل بياناتك،
ومفيش تتبّع. اللي بيخرج من جهازك هو أربع طلبات بس: الصورة لجوجل، ورقم الـCVE لـNVD وEPSS،
وطلب كتالوج KEV — والتفاصيل في [مخطط ٥](docs/diagrams/05-offline-online.svg).

---

## الحدود — بصراحة

- **CVSS v3.1 بس.** لو CVE متقيّم في NVD بـv2 فقط، الأداة بتقول كده ومش بتخمّن.
- **قراءة الصورة بالذكاء الاصطناعي ممكن تغلط.** كل نتيجة معاها تنبيه تراجعها بنفسك،
  ولو الصورة مش واضحة الأداة بتقول كده بدل ما تخترع ثغرة.
- **المصنّف قائم على قواعد، مش ذكاء اصطناعي.** بيفهم صياغات شائعة، ولو الوصف غامض بيقول
  إنه مش متأكد ويعرض أقرب احتمالين بدل ما يخترع إجابة.
- **ربط الامتثال إشارة لأقرب ضابط** (ISO 27001، PCI DSS، قانون 151/2020)، مش رأي قانوني.
- **الأداة مش بديل لمراجعة الكود يدويًا** ولا لفحص آلي حقيقي.
- **الاستيراد بيغطي Nmap وZAP وNessus بس.** Burp وAcunetix وغيرهم لسه مش مدعومين،
  والاستيراد بيطابق على أنواع الدليل — اللي براه بيتحفظ بانتظار الفرز بدون درجة.

---

## التشغيل محليًا

حمّل `index.html` وافتحه بالدبل كليك. مش محتاج تثبيت ولا build ولا سيرفر.
لو عايز النسخة اللي بتقرأ `content.json`، شغّل أي سيرفر بسيط في المجلد:

```bash
python3 -m http.server 8000
# ثم افتح http://localhost:8000
```

ملاحظة: تحليل الصورة محتاج الصفحة تفتح من `http` أو من الموقع الأونلاين — المتصفح بيمنع
الطلبات دي من ملف مفتوح مباشرة (`file://`). باقي الأداة شغال عادي في الحالتين.

التعديل على المحتوى (الاسم، النصوص، الـ60 ثغرة) بيتم من `admin.html` — التفاصيل في
[SETUP-ADMIN.md](SETUP-ADMIN.md).

---

## الترخيص

MIT — شوف [LICENSE](LICENSE).

---

## English summary

**HISN** (حِصن) is a single-file Arabic web tool for vulnerability assessment. It scores a
vulnerability on the **CVSS v3.1** base metrics, explains 60 vulnerability classes with detection
and remediation steps, looks up a CVE on NVD and enriches it with **EPSS** and **CISA KEV** into one
prioritised verdict, classifies a vulnerability from a plain-language description, reads a screenshot
of a finding with Gemini vision, and assembles multiple findings into a printable report with an
executive summary and a remediation plan.

It runs entirely offline (the KEV catalogue is embedded); only the screenshot read, the NVD lookup,
the EPSS fetch and the KEV refresh need a connection. Data stays in the browser's local storage. No
accounts, no server, no tracking, no build step — one HTML file with the Arabic font embedded.

The screenshot reader uses a **bring-your-own free Gemini key**: the visitor pastes it once, it lives
in their browser's `localStorage`, and it is sent to Google only when they run an analysis. No key is
ever committed to this repository or embedded in the page.

Content (app name, UI strings, all 60 playbook entries) lives in `content.json` and is edited through
`admin.html`, which commits it to the repo with a fine-grained GitHub token that never leaves the
browser. How it works, module by module: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) ·
five diagrams covering the whole system: [docs/diagrams](docs/diagrams) (SVG + editable draw.io).

Licensed under the MIT licence.

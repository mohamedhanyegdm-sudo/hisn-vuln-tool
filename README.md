# حِصن — أداة تقييم الثغرات وشرح الإصلاح

أداة عربية في ملف واحد: بتقيّم خطورة الثغرة بدرجة **CVSS v3.1**، وبتشرح نوعها وإزاي تصلحها،
وبتجمع كذا ثغرة في **تقرير واحد** جاهز للتسليم. الواجهة كلها بالعربي والمصطلحات التقنية بالإنجليزي،
وبتشتغل بالكامل من غير إنترنت.

**[افتح الأداة](https://mohamedhanyegdm-sudo.github.io/hisn-vuln-tool/)** ·
**[لوحة التحكم](https://mohamedhanyegdm-sudo.github.io/hisn-vuln-tool/admin.html)** ·
**[شرح البنية](docs/ARCHITECTURE.md)**

![حاسبة CVSS — درجة 9.8 مع المتجه الجاهز للنسخ](docs/screenshots/00-hero.png)

---

## إيه اللي بتعمله

| القسم | اللي بتاخده |
| --- | --- |
| **حاسبة CVSS** | درجة من 10 ومتجه `CVSS:3.1/...` جاهز للنسخ، مع شرح كل مقياس |
| **دليل الثغرات** | 25 نوع ثغرة: يعني إيه، إزاي تكتشفها، إزاي تصلحها بالترتيب، مثال كود، ATT&CK، وامتثال |
| **بحث CVE** | رقم CVE واحد → درجة من NVD + احتمال EPSS + هل هو في CISA KEV + الحكم النهائي |
| **وصف بكلامك** | تكتب اللي شوفته بالعربي، والأداة تقترح نوع الثغرة والمتجه مع سبب لكل مقياس |
| **الثغرات والتقرير** | تجمع الثغرات في قائمة، والتقرير يتولّد لوحده: ملخص تنفيذي، توزيع الخطورة، تفاصيل، خطة إصلاح |
| **سلسلة الهجوم** | تربط الثغرات ببعضها بمنطق المهاجم، وتحسب خطورة السلسلة كلها |

الفكرة الأساسية: **الدرجة لوحدها مش قرار.** CVSS بيقيس الضرر لو حصل استغلال، EPSS بيقيس احتمال
إنه يحصل، وCISA KEV بيقول إنه حصل فعلًا. الأداة بتجمع التلاتة في حكم واحد: ابدأ بيها النهاردة،
خلال 48 ساعة، خلال أسبوع، ولا في دورة الصيانة.

---

## لقطات الشاشة

اضغط على أي صورة تفتحها بالحجم الكامل.

<table>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/01-cvss-calculator.png"><img src="docs/screenshots/01-cvss-calculator.png" width="370" alt="حاسبة CVSS"></a><br><sub><b>حاسبة CVSS</b> — الدرجة والمتجه لكل مقياس بشرحه</sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/02-vulnerability-playbook.png"><img src="docs/screenshots/02-vulnerability-playbook.png" width="370" alt="دليل الثغرات"></a><br><sub><b>دليل الثغرات</b> — 25 نوع بشرح وإصلاح وكود وATT&CK</sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/03-cve-lookup.png"><img src="docs/screenshots/03-cve-lookup.png" width="370" alt="بحث CVE"></a><br><sub><b>بحث CVE</b> — NVD + EPSS + KEV والحكم النهائي</sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/04-describe-in-your-words.png"><img src="docs/screenshots/04-describe-in-your-words.png" width="370" alt="وصف بكلامك"></a><br><sub><b>وصف بكلامك</b> — تصنيف الثغرة من وصف بالعربي</sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/05-findings-and-report.png"><img src="docs/screenshots/05-findings-and-report.png" width="370" alt="الثغرات والتقرير"></a><br><sub><b>الثغرات والتقرير</b> — القائمة والتقرير جنب بعض</sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/07-attack-chain.png"><img src="docs/screenshots/07-attack-chain.png" width="370" alt="سلسلة الهجوم"></a><br><sub><b>سلسلة الهجوم</b> — ترتيب بمنطق المهاجم ودرجة للسلسلة</sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/06-report-preview.png"><img src="docs/screenshots/06-report-preview.png" width="240" alt="معاينة التقرير"></a><br><sub><b>التقرير</b> — <a href="docs/screenshots/06b-report-full.png">التقرير كامل</a></sub></td>
<td width="50%" align="center" valign="top"><a href="docs/screenshots/08-admin-token-gate.png"><img src="docs/screenshots/08-admin-token-gate.png" width="370" alt="لوحة التحكم مقفولة"></a><br><sub><b>لوحة التحكم</b> — <a href="docs/screenshots/09-admin-editor-texts.png">محرر النصوص</a> · <a href="docs/screenshots/10-admin-editor-playbook.png">محرر الثغرات</a></sub></td>
</tr>
</table>

---

## المخططات والوثائق

| الملف | إيه فيه |
| --- | --- |
| [مخطط تدفق البيانات](docs/overview-flow.svg) | من فتح الصفحة → طبقة المحتوى → الحساب وEPSS/KEV → الحكم → السلسلة → التقرير |
| [مخطط لوحة التحكم](docs/admin-flow.svg) | من فتح اللوحة → قراءة `content.json` → التعديل → النشر → إعادة بناء الموقع |
| [شرح البنية](docs/ARCHITECTURE.md) | كل وحدة إزاي بتشتغل، ماذا يحدث عند التحميل، أوفلاين/أونلاين، أين تعيش البيانات، وسلوك الأداة لو `content.json` غاب |
| [إعداد لوحة التحكم](SETUP-ADMIN.md) | عمل التوكن، نشره، وإلغاؤه، والأخطاء الشائعة |

المخططان ملفات SVG — بتفتح في المتصفح وبتكبر بدون ما تتشوّه.

---

## أوفلاين وأونلاين

الأداة بتشتغل كاملة بدون إنترنت: الحاسبة، الدليل، التصنيف، التقرير، السلسلة، وفحص CISA KEV
(الكتالوج مضمّن — 1,861 ثغرة). اللي بيحتاج اتصال ثلاث حاجات اختيارية فقط:
بحث أي CVE في NVD، جلب EPSS، وتحديث كتالوج KEV. لو فشلت واحدة منهم، رسالة واضحة والأداة تكمل.

كل حاجة بتتحفظ على جهازك في `localStorage` المتصفح. مفيش حساب، مفيش سيرفر بيستقبل بياناتك،
ومفيش تتبّع.

---

## الحدود — بصراحة

- **CVSS v3.1 بس.** لو CVE متقيّم في NVD بـv2 فقط، الأداة بتقول كده ومش بتخمّن.
- **المصنّف قائم على قواعد، مش ذكاء اصطناعي.** بيفهم صياغات شائعة، ولو الوصف غامض بيقول
  إنه مش متأكد ويعرض أقرب احتمالين بدل ما يخترع إجابة.
- **ربط الامتثال إشارة لأقرب ضابط** (ISO 27001، PCI DSS، قانون 151/2020)، مش رأي قانوني.
- **الأداة مش بديل لمراجعة الكود يدويًا** ولا لفحص آلي حقيقي.
- **مفيش تكامل مع أدوات الفحص** (Burp، Nessus، إلخ) — الإدخال يدوي أو من رقم CVE.

---

## التشغيل محليًا

حمّل `index.html` وافتحه بالدبل كليك. مش محتاج تثبيت ولا build ولا سيرفر.
لو عايز النسخة اللي بتقرأ `content.json`، شغّل أي سيرفر بسيط في المجلد:

```bash
python3 -m http.server 8000
# ثم افتح http://localhost:8000
```

التعديل على المحتوى (الاسم، النصوص، الـ25 ثغرة) بيتم من `admin.html` — التفاصيل في
[SETUP-ADMIN.md](SETUP-ADMIN.md).

---

## الترخيص

MIT — شوف [LICENSE](LICENSE).

---

## English summary

**HISN** (حِصن) is a single-file Arabic web tool for vulnerability assessment. It scores a
vulnerability on the **CVSS v3.1** base metrics, explains 25 vulnerability classes with detection
and remediation steps, looks up a CVE on NVD and enriches it with **EPSS** and **CISA KEV** into one
prioritised verdict, classifies a vulnerability from a plain-language description, and assembles
multiple findings into a printable report with an executive summary and a remediation plan.

It runs entirely offline (the KEV catalogue is embedded); only the NVD lookup, the EPSS fetch and
the KEV refresh need a connection. Data stays in the browser's local storage. No accounts, no server,
no tracking, no build step — one HTML file with the Arabic font embedded.

Content (app name, UI strings, all 25 playbook entries) lives in `content.json` and is edited through
`admin.html`, which commits it to the repo with a fine-grained GitHub token that never leaves the
browser. How it works, module by module: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) ·
data-flow diagrams: [overview](docs/overview-flow.svg) and [admin](docs/admin-flow.svg).

Licensed under the MIT licence.

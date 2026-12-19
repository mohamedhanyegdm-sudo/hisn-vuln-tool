#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""The five HISN diagrams. Geometry only; diaglib does the drawing."""

from diaglib import (iso, Diagram, tw, INK, BODY, MUTED, LINE, CARD, BG,
                     TEAL, BLUE, AMBER, PURPLE, GREEN, RED, OFFLINE, ONLINE)


def stack(y0, y1, heights):
    n = len(heights)
    gap = (y1 - y0 - sum(heights)) / (n - 1)
    ys, y = [], y0
    for h in heights:
        ys.append(y)
        y += h + gap
    return ys, gap


def ext_card(d, x, y, w, h, name, url, lines, color=PURPLE):
    d.rect(x, y, w, h, "#ffffff", color, 1.4, 12, dash="6 5")
    d.rect(x + w - 6, y + 12, 6, h - 24, color, rx=3)
    d.text(x + w - 20, y + 27, name, size=16, weight=700, fill=INK, rtl=False, anchor="end")
    d.text(x + w - 20, y + 48, url, size=10.5, fill=color, mono=True, rtl=False, anchor="end")
    yy = y + 50
    for ln in lines:
        yy += 21
        d.text(x + w - 20, yy, ln, size=12.5, fill=BODY)
        if tw(ln, 12.5) > w - 44:
            d.warnings.append("ext overflow: " + ln[:50])


# ---------------------------------------------------------------- 1. overview
def d1():
    W, H = 1840, 1420
    d = Diagram(W, H)
    d.header("الصورة الكاملة — من فتح الصفحة لحد التقرير",
             "حِصن · صفحة واحدة index.html على GitHub Pages · كل الحساب بيحصل في المتصفح، مفيش سيرفر",
             num=1)

    # ---- external band (outside the browser)
    d.text(W - 56, 142, "٤ · اللي بيخرج من جهازك — أربع خدمات، وكلها اختيارية",
           size=17, weight=700, fill=PURPLE)
    d.text(W - 56, 164, "الخط المتقطع = طلب بيخرج وردّ بيرجع. مفيش سيرفر للأداة، ولا تحليلات، ولا تتبّع.",
           size=13, fill=MUTED)

    ey, eh, ew = 182, 132, 392
    exs = [1352, 936, 520, 104]
    ext_card(d, exs[0], ey, ew, eh, "Gemini API",
             "generativelanguage.googleapis.com",
             ["بيتبعت: الصورة بعد ما تتصغّر", "بيرجع: نوع الثغرة + الدليل + الإصلاح",
              "من: تحليل الصورة"], PURPLE)
    ext_card(d, exs[1], ey, ew, eh, "NVD API",
             "services.nvd.nist.gov/rest/json/cves/2.0",
             ["بيتبعت: رقم الـCVE بس", "بيرجع: الدرجة والمتجه والوصف",
              "من: بحث CVE"], PURPLE)
    ext_card(d, exs[2], ey, ew, eh, "FIRST EPSS",
             "api.first.org/data/v1/epss",
             ["بيتبعت: رقم الـCVE", "بيرجع: احتمال الاستغلال في 30 يوم",
              "من: بحث CVE"], PURPLE)
    ext_card(d, exs[3], ey, ew, eh, "CISA KEV",
             "raw.githubusercontent.com/cisagov/kev-data",
             ["بيتبعت: مفيش — طلب للكتالوج", "بيرجع: الكتالوج كامل كل 12 ساعة",
              "من: تحديث الكتالوج"], PURPLE)

    # ---- browser frame
    fy0, fy1 = 360, 1344
    d.rect(60, fy0, 1720, fy1 - fy0, "#ffffff", LINE, 1.8, 18)
    d.text(1744, 392, "المتصفح — جهاز الزائر", size=15, weight=700, fill=INK)
    d.text(1744, 412, "index.html من GitHub Pages · مفيش سيرفر ومفيش build ومفيش مكتبات خارجية",
           size=12.5, fill=MUTED)

    for cx in (1548, 1132, 716, 300):
        d.arrow([(cx, fy0), (cx, ey + eh + 2)], PURPLE, 1.8, dashed=True)

    # ---- column headers
    d.colhead(1744, 448, "١ · اللي بتدخله", TEAL)
    d.colhead(1380, 448, "٢ · اللي بيحصل جوه الصفحة", BLUE)
    d.colhead(740, 448, "٣ · اللي بيطلعلك", AMBER)

    y0, y1 = 466, 1146

    # ---- inputs (right column)
    rx, rw, rh = 1424, 320, 99
    rys, _ = stack(y0, y1, [rh] * 5)
    inputs = [
        ("سكرين شوت", ["من المتصفح أو Burp أو التيرمنال", "ارفع · اسحب · Ctrl+V"], ONLINE),
        ("رقم CVE", ["CVE-2021-44228", "20 CVE مشهورة مضمّنة أوفلاين"], ONLINE),
        ("وصف بكلامك", ["جملة بالعربي عن اللي شوفته", "25 مثال جاهز للتجربة"], OFFLINE),
        ("متجه CVSS", ["تختار 8 مقاييس", "أو تبدأ من نوع في الدليل"], OFFLINE),
        ("نوع من الدليل", ["25 نوع بمتجه جاهز", "شرح · كشف · إصلاح · كود"], OFFLINE),
    ]
    for (t, b, flag), y in zip(inputs, rys):
        d.card(rx, y, rw, rh, t, b, color=TEAL,
               flag=("أوفلاين" if flag == OFFLINE else "محتاج إنترنت", flag))

    # ---- modules (middle column)
    mx, mw, mh = 796, 584, 120
    mys, _ = stack(y0, y1, [mh] * 5)
    mods = [
        ("تحليل الصورة — HISN_VISION",
         ["Gemini بيقرا الصورة ويرجّع JSON", "بيختار موديل متاح للمفتاح تلقائيًا",
          "نوع من الـ25 · الدليل · أول إصلاح"], ONLINE),
        ("بيانات CVE والحكم — HISN_RISK · " + iso("verdict()"),
         ["NVD: الدرجة الرسمية · EPSS: احتمال الاستغلال", "CISA KEV: مستغل فعليًا (الكتالوج مضمّن)",
          "الدرجة + الاحتمال + الاستغلال = حكم ومهلة"], ONLINE),
        ("تصنيف الوصف — HISN_CLASSIFY",
         ["25 مجموعة قواعد: عبارة قوية (3) وكلمة عامة (1)", "متجه مقترح + سبب لكل مقياس",
          "لو الحالتين متقاربتين: بيقول «مش متأكد»"], OFFLINE),
        ("محرك CVSS — " + iso("cvss()"),
         ["معادلة FIRST الرسمية على 8 مقاييس", "درجة من 10 + متجه جاهز للنسخ",
          "التقريب لأعلى خانة عشرية زي NVD"], OFFLINE),
        ("دليل الثغرات — PLAYBOOK",
         ["25 ثغرة: شرح · كشف · إصلاح مرتب · كود", "ATT&CK + امتثال + شرح لغير المتخصصين",
          "المحتوى في content.json أو المضمّن"], OFFLINE),
    ]
    for (t, b, flag), y in zip(mods, mys):
        d.card(mx, y, mw, mh, t, b, color=BLUE,
               flag=("أوفلاين" if flag == OFFLINE else "محتاج إنترنت", flag))

    # ---- outputs (left column)
    lx, lw, lh = 96, 644, 119
    lys, _ = stack(y0, y1, [lh] * 4)
    outs = [
        ("النتيجة على الشاشة", "من أي مسار من الخمسة",
         ["نوع الثغرة + الدرجة + المتجه", "اللي شافه في الصورة + الدليل + ليه", "أول خطوة إصلاح"]),
        ("قائمة الثغرات — HISN_FINDINGS", "بتتجمّع من كل المسارات",
         ["كل ثغرة بدرجتها ومتجهها ومراجعها", "من أي مسار: حاسبة · دليل · CVE · صورة · كلام",
          "بتتحفظ في المتصفح وبتفضل بعد ما تقفل"]),
        ("التقرير — HISN_REPORT", "بيتبني من القائمة",
         ["ملخص تنفيذي + توزيع الخطورة + جدول", "تفاصيل كل ثغرة + خطة إصلاح مرتبة",
          "طباعة Ctrl+P أو نسخ كنص"]),
        ("سلسلة الهجوم — HISN_CHAIN", "اختياري، وبيظهر جوّه التقرير",
         ["بتختار ثغرتين أو أكتر من القائمة", "autoOrder بيرتّبهم بمراحل المهاجم",
          "chainScore بيدي درجة للسلسلة كلها"]),
    ]
    for (t, sub, b), y in zip(outs, lys):
        d.card(lx, y, lw, lh, t, b, sub=sub, color=AMBER)

    # ---- arrows: input -> module (exactly horizontal)
    for yr, ym in zip(rys, mys):
        yy = (yr + rh / 2 + ym + mh / 2) / 2
        d.arrow([(rx, yy), (mx + mw, yy)], MUTED, 1.8)

    # ---- arrows: module -> result (fan-in bus)
    bus = 768
    ymid = lys[0] + lh / 2
    for ym in mys:
        d.arrow([(mx, ym + mh / 2), (bus, ym + mh / 2)], MUTED, 1.6, head=False)
    d.arrow([(bus, mys[0] + mh / 2), (bus, mys[-1] + mh / 2)], MUTED, 1.6, head=False)
    d.arrow([(bus, ymid), (lx + lw, ymid)], MUTED, 2)

    # ---- arrows inside the output column
    d.arrow([(400, lys[0] + lh), (400, lys[1])], MUTED, 2, label="أضف الثغرة للتقرير")
    d.arrow([(400, lys[1] + lh), (400, lys[2])], MUTED, 2, label="التقرير بيتبني من القائمة")
    d.arrow([(400, lys[3]), (400, lys[2] + lh)], MUTED, 2, dashed=True,
            label="قسم اختياري جوّه التقرير")

    # ---- storage strip
    sy0, sy1 = 1180, 1320
    d.rect(96, sy0, 1648, sy1 - sy0, "#f8fafc", GREEN, 1.4, 14, dash="6 5")
    d.text(1744, sy0 + 30, "اللي بيتخزن على جهاز الزائر — localStorage", size=15, weight=700, fill=GREEN)
    d.text(1744, sy0 + 50, "بيتحفظ في المتصفح ده بس، وبيترجع تاني أول ما تفتح الصفحة. مفيش حساب ومفيش سيرفر.",
           size=12.5, fill=MUTED)

    keys = ["hisn.calc  ·  الحاسبة", "hisn.v2.findings  ·  الثغرات", "hisn.v2.chain  ·  السلسلة",
            "hisn.v2.rep  ·  التقرير", "hisn.epss.<CVE>  ·  آخر EPSS",
            "hisn.kev  ·  كتالوج KEV", "hisn.gemkey  ·  مفتاح Gemini", "hisn.gemmodel  ·  الموديل",
            "hisn.nvdkey  ·  مفتاح NVD", "hisn.admin.token  ·  اللوحة"]
    cw_, g_, cwid = 306, 10, 326
    for i, k in enumerate(keys):
        row, ci = divmod(i, 5)
        x = 1744 - cw_ - ci * cwid
        y = sy0 + 66 + row * 36
        d.rect(x, y, cw_, 26, "#ffffff", "#bbf7d0", 1.1, 13)
        d.text(x + cw_ / 2, y + 17.5, k, size=11.5, fill="#166534", anchor="middle", mono=True, rtl=False)

    d.arrow([(400, sy0), (400, y1 + 2)], GREEN, 1.8, dashed=True, head=True, tail=True)
    d.arrow([(1200, sy0), (1200, y1 + 2)], GREEN, 1.8, dashed=True, head=True, tail=True)

    # ---- legend + footer
    d.legend(1384, [("solid", "بيانات جوه الصفحة", MUTED),
                    ("dashed", "طلب بيخرج من الجهاز", PURPLE),
                    ("dashed", "بيتحفظ في المتصفح", GREEN),
                    (OFFLINE, "شغال أوفلاين"),
                    (ONLINE, "محتاج إنترنت")])
    d.footer("hisn-vuln-tool · docs/diagrams/01-overview · MIT")
    return d


SPECS = {"01-overview": d1}


# ---------------------------------------------------------------- helpers
def code_block(d, x, y, w, lines, size=13.5, pad=14, fill="#f8fafc"):
    """LTR monospace block; `lines` is a list of (text, colour) or (text, colour, size)."""
    h = pad * 2 + sum((l[2] if len(l) > 2 else size) * 1.62 for l in lines)
    d.rect(x, y, w, h, fill, "#e2e8f0", 1.1, 10)
    yy = y + pad
    for l in lines:
        s, col = l[0], l[1]
        sz = l[2] if len(l) > 2 else size
        yy += sz * 1.15
        d.text(x + pad, yy, s, size=sz, fill=col, mono=True, rtl=False, anchor="start")
        yy += sz * 0.47
        if tw(s, sz, True) > w - pad * 2:
            d.warnings.append("code overflow: " + s[:60])
    return h


def key_chip(d, x_right, y, text, color=TEAL, w=44, h=24):
    d.rect(x_right - w, y, w, h, "#ffffff", color, 1.2, 7)
    d.text(x_right - w / 2, y + h / 2 + 4.5, text, size=12, weight=700, fill=color,
           anchor="middle", mono=True, rtl=False)


# ---------------------------------------------------------------- 2. cvss
def d2():
    W, H = 1840, 1180
    d = Diagram(W, H)
    d.header("محرك CVSS — إزاي الدرجة بتتحسب، وإزاي بقت قرار",
             "المعادلة الرسمية من FIRST على 8 مقاييس، وبعدها الحكم اللي بيجمع الدرجة مع احتمال الاستغلال",
             num=2)

    # ---- metrics column
    ax, aw = 1300, 484
    d.colhead(1784, 146, "١ · تختار ٨ مقاييس", TEAL, "كل مقياس له وزن ثابت في المعادلة")
    metrics = [
        ("AV", "متجه الهجوم", "N 0.85 · A 0.62 · L 0.55 · P 0.20", "بيوصل من فين؟"),
        ("AC", "تعقيد الهجوم", "L 0.77 · H 0.44", "محتاج ظروف خاصة؟"),
        ("PR", "الصلاحيات المطلوبة", "N 0.85 · L 0.62 · H 0.27", "محتاج حساب الأول؟"),
        ("UI", "تفاعل المستخدم", "N 0.85 · R 0.62", "محتاج المستخدم يعمل حاجة؟"),
        ("S", "نطاق التأثير", "U  مستقل · C  متغيّر", "بيأثر على مكوّن تاني؟"),
        ("C", "السرية", "H 0.56 · L 0.22 · N 0", "بيقرا بيانات؟"),
        ("I", "السلامة", "H 0.56 · L 0.22 · N 0", "بيغيّر بيانات؟"),
        ("A", "التوفر", "H 0.56 · L 0.22 · N 0", "بيوقّف الخدمة؟"),
    ]
    y = 172
    for key, name, opts, q in metrics:
        d.rect(ax, y, aw, 58, "#ffffff", CARD, 1.2, 10)
        d.rect(ax + aw - 5, y + 10, 5, 38, TEAL, rx=2.5)
        key_chip(d, ax + aw - 16, y + 9, key)
        d.text(ax + aw - 68, y + 26, name, size=13.5, weight=700, fill=INK)
        d.text(ax + 16, y + 26, q, size=11.5, fill=MUTED, anchor="end")
        d.text(ax + aw - 16, y + 45, opts, size=11, fill=MUTED, mono=True, rtl=False, anchor="end")
        d.record(ax, y, aw, 58, key + " · " + name, sub=q, bullets=[opts], font=13.5, pad=10)
        y += 65
    d.text(1784, y + 8, "لو S = C الأوزان بتزيد: PR  حساب عادي 0.68 · إداري 0.5", size=11.5, fill=MUTED)

    # ---- formula column
    fx, fw = 700, 560
    d.colhead(1260, 146, "٢ · المعادلة بتتطبّق بالترتيب", BLUE, "نفس ترتيب FIRST — مفيش تقريب في النص")
    d.rect(fx, 172, fw, 501, "#ffffff", CARD, 1.3, 12)
    d.rect(fx + fw - 6, 184, 6, 477, BLUE, rx=3)

    steps = [
        ("١", "نطاق التأثير — ISS",
         [("ISS = 1 − (1−C) × (1−I) × (1−A)", INK)]),
        ("٢", "التأثير — Impact",
         [("S = U:  Impact = 6.42 × ISS", INK),
          ("S = C:  Impact = 7.52 × (ISS−0.029) − 3.25 × (ISS−0.02)^15", INK, 12)]),
        ("٣", "سهولة الاستغلال — Exploitability",
         [("Exploitability = 8.22 × AV × AC × PR × UI", INK)]),
        ("٤", "الدرجة النهائية — Score",
         [("S = U:  Score = roundup(min(Impact + Exploitability, 10))", INK, 12.5),
          ("S = C:  Score = roundup(min(1.08 × (Impact + Exploitability), 10))", INK, 12),
          ("roundup = لأعلى لخانة عشرية واحدة، زي NVD", MUTED, 11.5)]),
    ]
    yy = 196
    for num, title, lines in steps:
        d.circle(fx + fw - 34, yy + 4, 13, BLUE, 0.10)
        d.text(fx + fw - 34, yy + 8.5, num, size=12.5, weight=700, fill=BLUE, anchor="middle")
        d.text(fx + fw - 56, yy + 8, title, size=14, weight=700, fill=INK)
        h = code_block(d, fx + 20, yy + 20, fw - 40, lines)
        d.record(fx + 12, yy - 6, fw - 24, h + 30, num + " · " + title,
                 bullets=[l[0] for l in lines], font=14, pad=10)
        yy += 20 + h + 22

    # ---- result column
    cx, cw = 96, 564
    d.colhead(660, 146, "٣ · اللي بيطلع", AMBER, "درجة من 10 + متجه جاهز للنسخ")

    d.rect(cx, 172, cw, 228, "#ffffff", CARD, 1.3, 12)
    d.rect(cx + cw - 6, 184, 6, 204, AMBER, rx=3)
    d.text(cx + cw - 24, 198, "مثال: SQL Injection", size=12.5, fill=MUTED)
    d.text(cx + cw - 24, 240, "حرجة", size=24, weight=700, fill="#f85149")
    d.text(cx + cw - 86, 240, "Critical", size=13, fill=MUTED, mono=True, rtl=False, anchor="end")
    d.text(cx + cw - 24, 330, "9.8", size=76, weight=700, fill="#f85149", mono=True,
           rtl=False, anchor="end")

    d.record(cx, 172, cw, 228, "النتيجة — مثال SQL Injection",
             bullets=["الدرجة 9.8 — حرجة Critical", "الفئات: 9.0–10 حرجة · 7.0–8.9 مرتفعة · "
                      "4.0–6.9 متوسطة · 0.1–3.9 منخفضة · 0 لا شيء"], font=15)
    for i, (rng, name, col) in enumerate([("9.0 – 10", "حرجة", "#f85149"),
                                          ("7.0 – 8.9", "مرتفعة", "#f0883e"),
                                          ("4.0 – 6.9", "متوسطة", "#e3b341"),
                                          ("0.1 – 3.9", "منخفضة", "#3fb950"),
                                          ("0", "لا شيء", "#7d8b99")]):
        yy = 218 + i * 27
        active = i == 0
        d.circle(cx + 36, yy - 4, 5 if active else 4, col)
        d.text(cx + 50, yy, rng, size=11.5, fill=MUTED if not active else INK, mono=True, rtl=False)
        d.text(cx + 130, yy, name, size=12.5, weight=700 if active else 400,
               fill=col if active else BODY, anchor="end")

    # band scale
    bands = [(0, 0.1, "#7d8b99"), (0.1, 3.9, "#3fb950"), (4, 6.9, "#e3b341"),
             (7, 8.9, "#f0883e"), (9, 10, "#f85149")]
    bx, bw, by = cx + 24, cw - 48, 358
    for lo, hi, col in bands:
        x0 = bx + bw * lo / 10.0
        x1 = bx + bw * hi / 10.0 + (1 if hi >= 10 else 0)
        d.rect(x0, by, max(3, x1 - x0), 12, col, rx=3)
    d.arrow([(bx + bw * 0.98, by - 6), (bx + bw * 0.98, by - 22)], "#f85149", 2, head=True)
    for tick in (0, 4, 7, 9, 10):
        d.text(bx + bw * tick / 10.0, by + 32, str(tick), size=11, fill=MUTED,
               anchor="middle", mono=True, rtl=False)

    d.rect(cx, 416, cw, 96, "#ffffff", CARD, 1.3, 12)
    d.rect(cx + cw - 6, 426, 6, 76, AMBER, rx=3)
    d.text(cx + cw - 22, 442, "المتجه — جاهز للنسخ", size=13, weight=700, fill=INK)
    d.text(cx + 24, 470, "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H", size=12.5, fill=TEAL,
           mono=True, rtl=False)
    d.text(cx + cw - 22, 496, "بيتحفظ مع الثغرة وبيطلع في التقرير زي ما هو", size=12, fill=MUTED)
    d.record(cx, 416, cw, 96, "المتجه — جاهز للنسخ",
             bullets=["CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H",
                      "بيتحفظ مع الثغرة وبيطلع في التقرير زي ما هو"], font=13)

    d.card(cx, 532, cw, 141, "اللي بتاخده من الحاسبة",
           ["الدرجة + الفئة (منخفضة / متوسطة / مرتفعة / حرجة)",
            "المتجه الرسمي اللي أي أداة تانية تفهمه",
            "شرح لكل مقياس: ليه الوزن ده وليه الاختيار ده",
            "زرار «أضف للتقرير» بينقلها لقائمة الثغرات بدرجتها"],
           color=AMBER)

    # ---- verdict ladder
    d.text(1784, 764, "٤ · من الدرجة للقرار — verdict()", size=17, weight=700, fill=PURPLE)
    d.text(1784, 786, "الدرجة لوحدها مش قرار: verdict() بيجمع الدرجة + احتمال الاستغلال (EPSS) + الاستغلال الفعلي (KEV) ويطلع حكم ومهلة.",
           size=12.5, fill=MUTED)

    ladder = [
        ("في KEV و CVSS ≥ 9", "فوري — ابدأ بيها النهاردة", "مهلة يومين", "#b91c1c"),
        ("في KEV (أي درجة)", "فوري — استغلال مؤكد", "مهلة ٣ أيام", "#dc2626"),
        ("EPSS ≥ 50%", "خلال 48 ساعة", "مهلة يومين", "#ea580c"),
        ("CVSS ≥ 9", "خلال 48 ساعة", "مهلة يومين", "#f97316"),
        ("EPSS ≥ 10%", "خلال أسبوع", "مهلة ٧ أيام", "#ca8a04"),
        ("CVSS ≥ 7", "خلال أسبوع", "مهلة ٧ أيام", "#eab308"),
        ("CVSS ≥ 4", "خلال شهر", "مهلة ٣٠ يوم", "#65a30d"),
        ("غير كده", "في دورة الصيانة القادمة", "مهلة ٩٠ يوم", "#15803d"),
    ]
    w4, g4 = 404, 24
    for i, (cond, verd, days, col) in enumerate(ladder):
        row, col_i = divmod(i, 4)
        x = 1784 - w4 - col_i * (w4 + g4)
        y = 806 + row * 140
        d.rect(x, y, w4, 120, "#ffffff", CARD, 1.3, 12)
        d.rect(x + w4 - 5, y + 12, 5, 96, col, rx=2.5)
        d.text(x + w4 - 18, y + 28, cond, size=13.5, weight=700, fill=INK)
        d.text(x + w4 - 18, y + 58, verd, size=15, weight=700, fill=col)
        d.text(x + w4 - 18, y + 84, days, size=12.5, fill=MUTED)
        d.record(x, y, w4, 120, cond, sub=verd, bullets=[days], font=13.5)

    d.legend(1122, [("solid", "بيانات جوه الصفحة", MUTED),
                    (OFFLINE, "أوفلاين"), (ONLINE, "محتاج إنترنت")])
    d.footer("hisn-vuln-tool · docs/diagrams/02-cvss-engine · MIT")
    return d


SPECS["02-cvss-engine"] = d2


# ---------------------------------------------------------------- 3. content + report
def d3():
    W, H = 1840, 1250
    d = Diagram(W, H)
    d.header("المحتوى والتقرير — من الـ٢٥ نوع للتقرير اللي بيتسلّم",
             "content.json هو اللي بيتعدّل، والتقرير بيتبني من قائمة الثغرات — مفيش قاعدة بيانات ومفيش سيرفر",
             num=3)

    # ---------- A: content.json
    ax, aw = 1220, 564
    d.colhead(1784, 146, "١ · المحتوى — content.json", TEAL, "ملف واحد في المستودع، بيتقرأ عند كل فتح")

    d.rect(ax, 180, aw, 232, "#ffffff", CARD, 1.3, 12)
    d.rect(ax + aw - 6, 192, 6, 208, TEAL, rx=3)
    d.text(ax + aw - 22, 208, "النوع الواحد = ١٦ حقل", size=15.5, weight=700, fill=INK)
    fields = ["id", "ar", "en", "cat", "cwe", "stage", "vector", "what",
              "why", "find", "whyScore", "fix[]", "code", "attack[]", "compliance", "plain[]"]
    for i, f in enumerate(fields):
        row, col = divmod(i, 4)
        w = (aw - 44 - 3 * 10) / 4
        x = ax + aw - 22 - w - col * (w + 10)
        y = 224 + row * 40
        d.rect(x, y, w, 30, "#f8fafc", "#e2e8f0", 1, 7)
        d.text(x + w / 2, y + 20, f, size=11.5, fill=TEAL, anchor="middle", mono=True, rtl=False)
    d.record(ax, 180, aw, 232, "النوع الواحد = 16 حقل",
             bullets=[", ".join(fields[:8]), ", ".join(fields[8:])], font=15.5)

    d.card(ax, 432, aw, 214, "إيه اللي جوه كل نوع",
           ["what و why — يعني إيه، وليه هو خطر",
            "find — إزاي تكتشفه خطوة بخطوة",
            "fix[] — إصلاح مرتب بالأولوية",
            "code — مثال كود للثغرة وللإصلاح",
            "attack[] — تقنيات MITRE ATT&CK",
            "compliance — ISO 27001 · PCI DSS · قانون 151/2020"],
           color=TEAL)

    d.card(ax, 666, aw, 152, "اللي مش بيتعدّل من اللوحة",
           ["منطق الحساب: CVSS والحكم والترتيب",
            "بنية الصفحة و index.html نفسه",
            "كتالوج KEV المضمّن ومفاتيح التخزين"],
           color=MUTED)

    # ---------- B: where the guide is used
    bx, bw = 640, 540
    d.colhead(1180, 146, "٢ · الدليل فين بيستخدم", BLUE, "نفس الـ٢٥ نوع في كل المسارات")
    uses = [
        ("حاسبة CVSS", ["تختار النوع → المتجه بيتحط جاهز", "وتعدّل المقاييس لو محتاج"]),
        ("قائمة الثغرات", ["زرار واحد يضيف الثغرة بدرجتها", "الوصف وخطوات الإصلاح بيتعبّوا لوحدهم"]),
        ("تحليل الصورة", ["Gemini بيرجّع id من الـ٢٥", "الأداة بتجيب المتجه والشرح من الدليل"]),
        ("تصنيف الوصف", ["نفس الـ٢٥ نوع، بس بقواعد كلمات", "لو النوع مش في الدليل: بيقول كده صريح"]),
    ]
    bys = [180, 340, 500, 660]
    for (t, b), y in zip(uses, bys):
        d.card(bx, y, bw, 140, t, b, color=BLUE)
        d.arrow([(ax, y + 70), (bx + bw, y + 70)], MUTED, 1.8)

    # ---------- C: the report
    cx, cw = 96, 504
    d.colhead(600, 146, "٣ · التقرير — HISN_REPORT", AMBER, "بيتبني في الصفحة نفسها، جاهز للطباعة")
    d.rect(cx, 180, cw, 660, "#ffffff", CARD, 1.3, 12)
    d.rect(cx + cw - 6, 192, 6, 636, AMBER, rx=3)
    sections = [
        ("١", "رأس التقرير", "جهة التقييم، المرجع، التاريخ"),
        ("٢", "بيانات التقرير", "العميل، النطاق، المنهجية"),
        ("٣", "ملخص تنفيذي", "عدد كل درجة، أعلى درجة، أهم ٣ أولويات"),
        ("٤", "توزيع الخطورة", "رسم بياني بالأعمدة"),
        ("٥", "جدول الثغرات", "كل ثغرة ودرجتها ومتجهها"),
        ("٦", "تفاصيل كل ثغرة", "وصف، تأثير، إصلاح، ATT&CK، مراجع"),
        ("٧", "خطة الإصلاح", "مرتبة بالأولوية والمهلة"),
        ("٨", "اختياري", "نسخة لغير المتخصصين + سلسلة الهجوم"),
    ]
    yy = 180
    for num, title, sub in sections:
        d.circle(cx + cw - 34, yy + 40, 13, AMBER, 0.12)
        d.text(cx + cw - 34, yy + 44.5, num, size=12.5, weight=700, fill=AMBER, anchor="middle")
        d.text(cx + cw - 56, yy + 38, title, size=14, weight=700, fill=INK)
        d.text(cx + cw - 56, yy + 60, sub, size=11.5, fill=MUTED)
        d.record(cx + 10, yy + 12, cw - 20, 68, num + " · " + title, sub=sub, font=14, pad=10)
        yy += 76
    d.text(cx + cw - 22, 812, "الطباعة من المتصفح (Ctrl+P) بأنماط طباعة مخصّصة", size=11.5, fill=MUTED)

    # ---------- bottom: the publish loop
    d.text(1784, 892, "٤ · إزاي المحتوى بيتغيّر — admin.html", size=17, weight=700, fill=PURPLE)
    d.text(1784, 914, "اللوحة بتكتب في المستودع عن طريق GitHub API، والتوكن في متصفح المشرف بس.",
           size=12.5, fill=MUTED)

    steps = [
        ("توكن GitHub", ["fine-grained، صلاحية Contents: RW", "بيتخزن في المتصفح بس"]),
        ("GET content.json", ["بيرجع المحتوى base64", "ومعه sha الملف الحالي"]),
        ("validate()", ["معرّف مكرر أو فاضي؟", "متجه ناقص؟ → مش هينشر"]),
        ("PUT + sha", ["الـsha القديم يمنع الكتابة فوق", "تعديل حد تاني (409)"]),
        ("كوميت + نشر", ["GitHub بيعمل كوميت على main", "Pages بيبني تاني في دقيقة أو دقيقتين"]),
        ("loadContent()", ["أول فتح بعد كده بيقرأ", "النسخة الجديدة"]),
    ]
    w6, g6 = 260, 26
    for i, (t, lines) in enumerate(steps):
        x = 1784 - w6 - i * (w6 + g6)
        y = 934
        d.rect(x, y, w6, 126, "#ffffff", CARD, 1.3, 12)
        d.rect(x + w6 - 5, y + 12, 5, 102, PURPLE, rx=2.5)
        d.circle(x + 24, y + 24, 11, PURPLE, 0.12)
        d.text(x + 24, y + 28, str(i + 1), size=11, weight=700, fill=PURPLE, anchor="middle", mono=True, rtl=False)
        d.text(x + w6 - 16, y + 30, t, size=13.5, weight=700, fill=INK)
        yy = y + 58
        for ln in lines:
            d.text(x + w6 - 16, yy, ln, size=11.5, fill=BODY)
            if tw(ln, 11.5) > w6 - 34:
                d.warnings.append("step overflow: " + ln[:40])
            yy += 22
        d.record(x, y, w6, 126, t, bullets=lines, font=13.5)
        if i < len(steps) - 1:
            d.arrow([(x, y + 63), (x - g6 + 2, y + 63)], MUTED, 1.8)

    d.legend(1124, [("solid", "بيانات جوه الصفحة", MUTED),
                    ("dashed", "طلب بيخرج من الجهاز", PURPLE)])
    d.footer("hisn-vuln-tool · docs/diagrams/03-content-and-report · MIT")
    return d


SPECS["03-content-and-report"] = d3


# ---------------------------------------------------------------- 4. screenshot analysis
def d4():
    W, H = 1840, 1320
    d = Diagram(W, H)
    d.header("تحليل الصورة — من سكرين شوت لنوع ثغرة",
             "الصورة بتتصغّر في المتصفح، المفتاح في متصفح الزائر، والطلب بيروح لجوجل وبس",
             num=4)

    # ---------- Gemini, outside the page
    d.text(1784, 140, "الخدمة الوحيدة اللي بتشوف الصورة", size=15, weight=700, fill=PURPLE)
    d.rect(1390, 158, 394, 92, "#ffffff", PURPLE, 1.4, 12, dash="6 5")
    d.rect(1778, 170, 6, 68, PURPLE, rx=3)
    d.text(1762, 186, "Gemini API", size=15, weight=700, fill=INK, rtl=False, anchor="end")
    d.text(1762, 206, "generativelanguage.googleapis.com", size=10.5, fill=PURPLE, mono=True, rtl=False, anchor="end")
    d.text(1762, 232, "بيشوف الصورة والبرومبت، وبيرجّع JSON", size=12, fill=BODY)
    d.record(1390, 158, 394, 92, "Gemini API",
             bullets=["generativelanguage.googleapis.com", "بيشوف الصورة والبرومبت، وبيرجّع JSON"],
             font=15, dashed=True, stroke=PURPLE)

    # ---------- stages
    stages = [
        ("١ · المستخدم", "الرفع والتصغير", TEAL,
         ["ارفع · اسحب · Ctrl+V", "PNG · JPG · WebP · GIF · BMP", "أقصى ضلع 1600px · JPEG 85%", "الشفافية بتتحوّل خلفية بيضا"]),
        ("٢ · المفتاح", "من المتصفح لجوجل بس", GREEN,
         ["localStorage: hisn.gemkey", "مفيش مفتاح مكتوب في الصفحة", "ولا في المستودع", "زرار حفظ وزرار حذف"]),
        ("٣ · الموديل", "بيتحدد لوحده", BLUE,
         ["GET /v1beta/models", "بيختار موديل بيدعم generateContent", "Flash-Lite الأول (حصة أكبر)", "لغاية 5 محاولات لو مشغول"]),
        ("٤ · الطلب", "صورة + برومبت JSON", AMBER,
         ["POST models/<model>:generateContent", "thinkingBudget 0 · temperature 0.15", "maxOutputTokens 1200 · مهلة 45 ثانية", "بيطلب رد JSON صريح"]),
        ("٥ · الرد", "JSON → نتيجة عربية", PURPLE,
         ["verdict · type_id · confidence", "see · why · evidence[] · fix_ar", "type_id بيتطابق مع الـ25", "3 أزرار: حاسبة · تقرير · شرح"]),
    ]
    w5 = 328
    gap5 = (1784 - 96 - 5 * w5) / 4
    xs = [1784 - w5 - i * (w5 + gap5) for i in range(5)]
    for (t, sub, col, bullets), x in zip(stages, xs):
        d.card(x, 300, w5, 200, t, bullets, sub=sub, color=col)
    for i in range(4):
        d.arrow([(xs[i], 400), (xs[i + 1] + w5, 400)], MUTED, 2.2)

    # the model call leaves the page
    d.arrow([(xs[3] + w5 / 2, 300), (xs[3] + w5 / 2, 272), (1500, 272), (1500, 252)],
            PURPLE, 1.8, dashed=True, head=True,
            label="الطلب بيخرج هنا", label_at=0.72, label_color=PURPLE, label_bg=BG)

    # ---------- the JSON contract
    d.text(1784, 560, "شكل الرد اللي الأداة بتطلبه", size=15, weight=700, fill=INK)
    d.text(1784, 582, "البرومبت بيمنع أي كلام بره الـJSON، وبيدّي الموديل قائمة الـ25 نوع بالـid.",
           size=12, fill=MUTED)
    jh = code_block(d, 1076, 598, 708, [
        ('{"verdict": "vuln | not_vuln | unclear",', TEAL),
        (' "type_id": "sql-injection",  "title_ar": "حقن SQL",', TEAL),
        (' "confidence": "high | medium | low",', TEAL),
        (' "see": "اللي ظاهر في الصورة",  "why": "ليه دي ثغرة",', TEAL),
        (' "evidence": ["دليل من الصورة", "..."],  "fix_ar": "أول خطوة",', TEAL),
        (' "alt_ids": ["نوع تاني محتمل"]}', TEAL)], size=12.5)
    d.record(1076, 598, 708, jh, "شكل الرد (JSON)",
             bullets=['{"verdict": "vuln|not_vuln|unclear", "type_id": "...", "confidence": "..."}',
                      '"see" · "why" · "evidence"[] · "fix_ar" · "alt_ids"[]'], font=13)

    # ---------- what the tool does with the answer
    d.card(96, 598, 940, 200, "الأداة بعد ما الرد يوصل",
           ["لو verdict = vuln و type_id موجود في الـ25: بتعرض النوع والمتجه ودرجته من الدليل",
            "لو الثغرة مش في الـ25: بتقول كده وتحوّلك لدليل الثغرات أو الحاسبة",
            "لو verdict = not_vuln: بتقول مفيش دليل واضح، وبتقترح صورة أوضح أو الوصف بالكلام",
            "لو unclear: بتطلب تقريب على الجزء المهم بدل ما تخمّن",
            "كل نتيجة معاها سطر: «القراءة دي بالذكاء الاصطناعي — راجعها بنفسك»"],
           color=GREEN)

    # ---------- failure paths
    d.text(1784, 844, "٦ · لو حصلت مشكلة — كل مسار ورسالته", size=17, weight=700, fill=RED)
    d.text(1784, 866, "الأداة مش بتفشل بصمت: كل حالة ليها رسالة بالعربي وبديل شغال.",
           size=12.5, fill=MUTED)

    fails = [
        ("مفيش مفتاح", "رسالة + زرار للمفتاح + زرار «اكتب وصف بكلامي»"),
        ("مفيش إنترنت", "بتقول كده وتحوّلك للتصنيف بالكلام — شغال أوفلاين"),
        ("الصفحة من ملف (file://)", "المتصفح بيمنع الطلبات — بتطلب النسخة الأونلاين"),
        ("400 / 403", "المفتاح غلط أو مش مسموح — بتطلب مفتاح جديد"),
        ("429", "خلصت حصة النهاردة — بتقول تجدد امتى وبتقترح البديل"),
        ("404", "الموديل مش موجود — بتجرّب الموديل اللي بعده لوحدها"),
        ("500 / 502 / 503", "جوجل مضغوط — بتجرّب موديل تاني، وبعدين رسالة"),
        ("مهلة أو رد فاضي", "بتقول اتأخر، وبتقترح صورة أصغر أو الوصف"),
    ]
    w4, g4 = 404, 24
    for i, (t, b) in enumerate(fails):
        row, col_i = divmod(i, 4)
        x = 1784 - w4 - col_i * (w4 + g4)
        y = 888 + row * 140
        d.rect(x, y, w4, 120, "#ffffff", CARD, 1.3, 12)
        d.rect(x + w4 - 5, y + 12, 5, 96, RED, rx=2.5)
        d.text(x + w4 - 18, y + 30, t, size=14, weight=700, fill=INK)
        d.text(x + w4 - 18, y + 58, b, size=11.5, fill=BODY)
        d.record(x, y, w4, 120, t, bullets=[b], font=14)
        if tw(b, 11.5) > w4 - 40:
            d.warnings.append("fail overflow: " + b[:40])

    d.text(1784, 1182, "مفيش مفتاح في الريبو ولا في الصفحة: كل زائر بيستخدم مفتاحه، وبيتبعت لجوجل وقت التحليل بس.",
           size=12.5, weight=700, fill=GREEN)
    d.footer("hisn-vuln-tool · docs/diagrams/04-screenshot-analysis · MIT")
    return d


SPECS["04-screenshot-analysis"] = d4


# ---------------------------------------------------------------- 5. offline / online
def d5():
    W, H = 1840, 1090
    d = Diagram(W, H)
    d.header("أوفلاين وأونلاين — إيه اللي بيشتغل من غير إنترنت",
             "الأداة بتفتح وتشتغل من غير شبكة. أربع خدمات بس محتاجة اتصال، وكل واحدة ليها بديل.",
             num=5)

    cols = [("الوظيفة", 1784, 1164), ("بدون إنترنت", 1164, 784),
            ("مع إنترنت", 784, 404), ("لو الاتصال قطع أو الخدمة فشلت", 404, 96)]
    rows = [
        ("حاسبة CVSS — الدرجة والمتجه", "شغال", "شغال", "مفيش اتصال أصلاً — الحساب كله محلي"),
        ("دليل الثغرات — 25 نوع", "شغال", "شغال", "مفيش اتصال — المحتوى من content.json أو المضمّن"),
        ("تصنيف الوصف — قواعد كلمات", "شغال", "شغال", "مفيش اتصال — القواعد جوه الملف"),
        ("تحليل الصورة — Gemini", "محتاج اتصال", "شغال", "رسالة واضحة + البديل: «وصف بكلامك»"),
        ("بحث CVE — NVD", "جزئي", "شغال", "20 CVE مشهورة مضمّنة + رسالة وزر إعادة محاولة"),
        ("EPSS — احتمال الاستغلال", "جزئي", "شغال", "آخر قيمة محفوظة في hisn.epss.<CVE>"),
        ("CISA KEV — المستغل فعليًا", "شغال", "شغال", "الكتالوج المضمّن 1,861 ثغرة يفضل شغال"),
        ("قائمة الثغرات — التخزين", "شغال", "شغال", "لو المتصفح رافض التخزين: تنبيه إن التقرير هيضيع"),
        ("التقرير — HISN_REPORT", "شغال", "شغال", "بيتبني في الصفحة — مفيش سيرفر بيشارك فيه"),
        ("سلسلة الهجوم — HISN_CHAIN", "شغال", "شغال", "الحساب محلي بالكامل"),
    ]
    status = {"شغال": GREEN, "جزئي": ONLINE, "محتاج اتصال": RED}

    # header row
    hy = 176
    d.rect(96, hy, 1688, 48, "#f1f5f9", "#e2e8f0", 1.2, 10)
    for label, xr, xl in cols:
        if label.startswith("الوظيفة"):
            d.text(xr - 20, hy + 30, label, size=13, weight=700, fill=INK)
        else:
            d.text((xr + xl) / 2, hy + 30, label, size=12.5, weight=700, fill=INK, anchor="middle")

    y = hy + 48
    for i, (name, off, on, fallback) in enumerate(rows):
        h = 52
        if i % 2 == 0:
            d.rect(96, y, 1688, h, "#ffffff", None, 0, 0)
        d.rect(96, y + h - 1, 1688, 1, "#eef2f6")
        d.text(1784 - 20, y + 31, name, size=13.5, fill=INK)
        for val, xr, xl in ((off, 1164, 784), (on, 784, 404)):
            col = status[val]
            w = tw(val, 11.5) + 34
            cx = (xr + xl) / 2
            d.rect(cx - w / 2, y + 15, w, 22, "#ffffff", col, 1.1, 11)
            d.circle(cx - w / 2 + 11, y + 26, 3.4, col)
            d.text(cx - w / 2 + 18, y + 30, val, size=11.5, fill=col, anchor="end")
        d.text(404 - 20, y + 31, fallback, size=12, fill=BODY)
        if tw(fallback, 12) > 288:
            d.warnings.append("row overflow: " + fallback[:40])
        for cx0, cw0, txt, al in ((1164, 620, name, "right"), (784, 380, off, "center"),
                                  (404, 380, on, "center"), (96, 308, fallback, "right")):
            d.record(cx0, y, cw0, h, txt, rounded=0, align=al, valign="middle", font=12.5,
                     bold=False, stroke="#eef2f6", pad=12)
        y += h

    d.text(1784, y + 26, "الحساب كله محلي: مفيش سيرفر بيستقبل الثغرات ولا التقرير. اللي بيخرج بس هو الأربع طلبات اللي تحت.",
           size=12.5, fill=MUTED)

    # ---------- the four calls
    d.text(1784, 812, "الخدمات الأربعة بالتفصيل", size=17, weight=700, fill=PURPLE)
    calls = [
        ("Gemini API", "تحليل الصورة", ["بيروح: الصورة بعد التصغير + البرومبت",
                                        "مهلة 45 ثانية · 5 محاولات بموديلات مختلفة",
                                        "لو فشل: رسالة + البديل «وصف بكلامك»",
                                        "مش بيتحفظ أي كاش للصورة"]),
        ("NVD API", "بحث CVE", ["بيروح: رقم الـCVE بس",
                                 "مهلة 15 ثانية · 5 طلبات كل 30 ثانية بدون مفتاح",
                                 "بمفتاح مجاني: 50 طلب كل 30 ثانية",
                                 "لو فشل: 20 CVE مضمّنة في الملف"]),
        ("FIRST EPSS", "احتمال الاستغلال", ["بيروح: رقم الـCVE",
                                             "مهلة 10 ثواني",
                                             "بيتحفظ في hisn.epss.<CVE>",
                                             "لو فشل: آخر قيمة محفوظة أو «غير متاح»"]),
        ("CISA KEV", "الاستغلال الفعلي", ["بيروح: مفيش — طلب للكتالوج كامل",
                                           "كل 12 ساعة، والنتيجة في hisn.kev",
                                           "الكتالوج المضمّن: 1,861 ثغرة · 2026.12.18",
                                           "لو فشل: الكتالوج المضمّن يفضل شغال"]),
    ]
    w4, g4 = 404, 24
    for i, (name, role, lines) in enumerate(calls):
        x = 1784 - w4 - i * (w4 + g4)
        y0 = 838
        d.rect(x, y0, w4, 172, "#ffffff", PURPLE, 1.4, 12, dash="6 5")
        d.rect(x + w4 - 5, y0 + 12, 5, 148, PURPLE, rx=2.5)
        d.text(x + w4 - 18, y0 + 28, name, size=15, weight=700, fill=INK, rtl=False, anchor="end")
        d.text(x + w4 - 18, y0 + 48, role, size=11.5, fill=PURPLE)
        yy = y0 + 48
        for ln in lines:
            yy += 22
            d.text(x + w4 - 18, yy, ln, size=11.5, fill=BODY)
            if tw(ln, 11.5) > w4 - 36:
                d.warnings.append("call overflow: " + ln[:40])
        d.record(x, y0, w4, 172, name, sub=role, bullets=lines, font=15, dashed=True, stroke=PURPLE)

    d.legend(1042, [(OFFLINE, "شغال بدون اتصال"), (ONLINE, "جزئي — كاش أو بيانات مضمّنة"),
                    (RED, "محتاج اتصال")])
    d.footer("hisn-vuln-tool · docs/diagrams/05-offline-online · MIT")
    return d


SPECS["05-offline-online"] = d5

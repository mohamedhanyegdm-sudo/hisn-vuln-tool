#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Small SVG / draw.io layout toolkit for the HISN diagrams.

Everything is laid out in absolute coordinates so the SVG and the .drawio
share exactly the same geometry: one source of truth, two renderings.
"""

FONT = "'Cairo','Noto Sans Arabic','Segoe UI',Tahoma,Arial,sans-serif"
MONO = "'JetBrains Mono','Consolas','Courier New',monospace"

INK = "#0f172a"       # headings
BODY = "#334155"      # body text
MUTED = "#64748b"     # secondary
LINE = "#cbd5e1"      # hairlines
CARD = "#e2e8f0"      # card border
BG = "#f7f9fb"

TEAL = "#0f766e"
BLUE = "#1d4ed8"
AMBER = "#b45309"
PURPLE = "#6d28d9"
GREEN = "#15803d"
RED = "#b91c1c"

OFFLINE = "#15803d"
ONLINE = "#b45309"


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def esc_attr(s):
    return esc(s).replace('"', "&quot;")


def tw(s, size, mono=False):
    """Advance width estimate, per character, so mixed Arabic/Latin lines fit."""
    total = 0.0
    for ch in s:
        o = ord(ch)
        if ch == " ":
            total += 0.28
        elif 0x0600 <= o <= 0x06FF or 0xFB50 <= o <= 0xFDFF or 0xFE70 <= o <= 0xFEFF:
            total += 0.53
        elif ch.isdigit():
            total += 0.60 if mono else 0.56
        elif "A" <= ch <= "Z":
            total += 0.63 if mono else 0.63
        elif ch.isalpha():
            total += 0.60 if mono else 0.52
        elif ch in ".:/,()[]·—–-+":
            total += 0.34 if mono else 0.32
        else:
            total += 0.42
    return total * size * 1.03


class Diagram:
    def __init__(self, w, h, bg=BG):
        self.w = w
        self.h = h
        self.bg = bg
        self.parts = []
        self.markers = {}
        self.vertices = []
        self.edges = []
        self._vid = 0
        self._eid = 0
        self.warnings = []

    # ---------------- primitives ----------------
    def raw(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=14, weight=400, fill=BODY, anchor="start",
             rtl=True, mono=False, opacity=None, italic=False, spacing=None):
        fam = MONO if mono else FONT
        attrs = [
            'x="%g"' % x, 'y="%g"' % y,
            'font-family="%s"' % fam,
            'font-size="%g"' % size,
        ]
        if weight != 400:
            attrs.append('font-weight="%d"' % weight)
        if fill:
            attrs.append('fill="%s"' % fill)
        if anchor != "start":
            attrs.append('text-anchor="%s"' % anchor)
        if rtl:
            attrs.append('direction="rtl"')
        if opacity is not None:
            attrs.append('opacity="%g"' % opacity)
        if italic:
            attrs.append('font-style="italic"')
        if spacing:
            attrs.append('letter-spacing="%g"' % spacing)
        self.raw("<text %s>%s</text>" % (" ".join(attrs), esc(s)))
        return tw(s, size, mono)

    def rect(self, x, y, w, h, fill="#ffffff", stroke=None, sw=1.2, rx=0, dash=None, opacity=None):
        a = ['x="%g"' % x, 'y="%g"' % y, 'width="%g"' % w, 'height="%g"' % h]
        if rx:
            a.append('rx="%g"' % rx)
        a.append('fill="%s"' % fill)
        if stroke:
            a.append('stroke="%s"' % stroke)
            a.append('stroke-width="%g"' % sw)
        if dash:
            a.append('stroke-dasharray="%s"' % dash)
        if opacity is not None:
            a.append('opacity="%g"' % opacity)
        self.raw("<rect %s/>" % " ".join(a))

    def circle(self, cx, cy, r, fill, opacity=None):
        a = ['cx="%g"' % cx, 'cy="%g"' % cy, 'r="%g"' % r, 'fill="%s"' % fill]
        if opacity is not None:
            a.append('opacity="%g"' % opacity)
        self.raw("<circle %s/>" % " ".join(a))

    def marker(self, color):
        key = "m" + color.strip("#")
        if key not in self.markers:
            self.markers[key] = color
        return "url(#%s)" % key

    # ---------------- composite ----------------
    def header(self, title, sub, num=None, total=5):
        self.rect(0, 0, self.w, 104, "#ffffff")
        self.rect(0, 104, self.w, 2, TEAL)
        self.text(self.w - 56, 52, title, size=29, weight=700, fill=INK)
        self.text(self.w - 56, 84, sub, size=14.5, fill=MUTED)
        if num:
            label = "%02d / %02d" % (num, total)
            w = tw(label, 13, mono=True) + 26
            self.rect(56, 40, w, 28, "#ffffff", LINE, 1.2, 14)
            self.text(56 + w / 2, 59, label, size=13, fill=MUTED, anchor="middle", mono=True, rtl=False)

    def zone(self, x, y, w, h, label, color=TEAL, dash=None, fill="#ffffff", rx=18):
        self.rect(x, y, w, h, fill, "#cbd5e1" if not dash else color, 1.6, rx, dash)
        if label:
            self.text(x + w - 24, y + 30, label, size=15, weight=700, fill=color)

    def colhead(self, x_right, y, label, color, note=None):
        self.text(x_right, y, label, size=17, weight=700, fill=color)
        if note:
            self.text(x_right, y + 22, note, size=12.5, fill=MUTED)

    def card(self, x, y, w, h, title, bullets=(), sub=None, color=BLUE,
             accent=True, flag=None, title_size=16.5, bullet_size=13, mono_title=False,
             id_=None, pad=20):
        """A white card with a coloured accent bar on the right (RTL start side)."""
        self.rect(x, y, w, h, "#ffffff", CARD, 1.3, 12)
        if accent:
            self.rect(x + w - 6, y + 12, 6, h - 24, color, rx=3)

        tr = x + w - pad
        ty = y + 25
        if mono_title:
            self.text(tr, ty, title, size=title_size, weight=700, fill=INK, mono=True, rtl=False, anchor="end")
        else:
            self.text(tr, ty, title, size=title_size, weight=700, fill=INK)
        avail = w - pad - 14
        self._fit(title, title_size, avail, title)

        yy = ty
        if sub:
            yy += 21
            self.text(tr, yy, sub, size=12.5, fill=MUTED)
            self._fit(sub, 12.5, avail, title)

        for b in bullets:
            yy += 21
            self.circle(tr + 6, yy - 4.6, 2.4, color, 0.85)
            self.text(tr - 8, yy, b, size=bullet_size, fill=BODY)
            self._fit(b, bullet_size, avail, title)

        if flag:
            label, fcolor = flag
            fy = y + h - 14
            self.text(x + w - pad, fy, label, size=11.5, fill=fcolor)
            self.circle(x + w - pad - tw(label, 11.5) - 9, fy - 4, 3.2, fcolor)

        vid = self.record(x, y, w, h, title, sub=sub, bullets=bullets, font=title_size,
                          color=INK, pad=pad)
        return vid


    def record(self, x, y, w, h, title, sub=None, bullets=(), fill="#ffffff",
               stroke=CARD, rounded=1, align="right", valign="top", font=13.5,
               bold=True, color=INK, dashed=False, pad=14):
        """Register a box for the .drawio export only (for layouts drawn by hand)."""
        self._vid += 1
        vid = "v%d" % self._vid
        self.vertices.append({
            "id": vid, "x": x, "y": y, "w": w, "h": h, "title": title, "sub": sub,
            "bullets": list(bullets), "fill": fill, "stroke": stroke, "rounded": rounded,
            "align": align, "valign": valign, "font": font, "bold": bold,
            "color": color, "dashed": dashed, "pad": pad,
        })
        return vid

    def _fit(self, s, size, avail, ctx):
        need = tw(s, size)
        if need > avail:
            self.warnings.append("overflow %.0f > %.0f : %s" % (need, avail, s[:60]))

    def chip(self, x, y, text, size=12, fill="#f1f5f9", stroke=None, color=BODY, mono=True, padx=12, h=26):
        w = tw(text, size, mono) + padx * 2
        self.rect(x, y, w, h, fill, stroke, 1.1, h / 2)
        self.text(x + w / 2, y + h / 2 + size * 0.36, text, size=size, fill=color,
                  anchor="middle", mono=mono, rtl=False)
        return w

    def chip_row(self, items, x_right, y, x_left, h=26, size=11.5, fill="#ffffff",
                 stroke="#bbf7d0", color="#166534"):
        widths = [tw(t, size, True) + 24 for t in items]
        avail = x_right - x_left
        gap = (avail - sum(widths)) / max(1, len(items) - 1)
        x = x_right
        for t, w in zip(items, widths):
            self.chip(x - w, y, t, size=size, fill=fill, stroke=stroke, color=color, h=h)
            x -= w + gap

    def arrow(self, pts, color=MUTED, width=2, dashed=False, head=True, tail=False,
              label=None, label_size=12.5, label_color=MUTED, label_at=0.5,
              label_dx=0, label_dy=-8, label_bg=BG, r=10, opacity=None):
        d = self._path(pts, r)
        a = ['d="%s"' % d, 'fill="none"', 'stroke="%s"' % color, 'stroke-width="%g"' % width]
        a.append('stroke-linejoin="round"')
        a.append('stroke-linecap="round"')
        if dashed:
            a.append('stroke-dasharray="7 6"')
        if head:
            a.append('marker-end="%s"' % self.marker(color))
        if tail:
            a.append('marker-start="%s"' % self.marker(color))
        if opacity is not None:
            a.append('opacity="%g"' % opacity)
        self.raw("<path %s/>" % " ".join(a))

        if label:
            # point along the path at label_at of its total length
            lx, ly = self._point(pts, label_at)
            lx += label_dx
            ly += label_dy
            w = tw(label, label_size) + 12
            self.rect(lx - w / 2, ly - label_size + 2, w, label_size + 10, label_bg, rx=4)
            self.text(lx, ly + 3, label, size=label_size, fill=label_color, anchor="middle")

        self._eid += 1
        self.edges.append({"id": "e%d" % self._eid, "pts": list(pts), "label": label,
                           "dashed": dashed, "color": color, "width": width})

    @staticmethod
    def _path(pts, r):
        if len(pts) == 2:
            return "M %g,%g L %g,%g" % (pts[0][0], pts[0][1], pts[1][0], pts[1][1])
        out = ["M %g,%g" % pts[0]]
        for i in range(1, len(pts) - 1):
            x0, y0 = pts[i - 1]
            x1, y1 = pts[i]
            x2, y2 = pts[i + 1]
            d1 = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
            d2 = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
            rr = min(r, d1 / 2, d2 / 2)
            ax = x1 - (x1 - x0) / d1 * rr if d1 else x1
            ay = y1 - (y1 - y0) / d1 * rr if d1 else y1
            bx = x1 + (x2 - x1) / d2 * rr if d2 else x1
            by = y1 + (y2 - y1) / d2 * rr if d2 else y1
            out.append("L %g,%g" % (ax, ay))
            out.append("Q %g,%g %g,%g" % (x1, y1, bx, by))
        out.append("L %g,%g" % pts[-1])
        return " ".join(out)

    @staticmethod
    def _point(pts, t):
        segs = []
        total = 0.0
        for i in range(len(pts) - 1):
            d = ((pts[i + 1][0] - pts[i][0]) ** 2 + (pts[i + 1][1] - pts[i][1]) ** 2) ** 0.5
            segs.append((total, d, pts[i], pts[i + 1]))
            total += d
        target = total * t
        for start, d, p, q in segs:
            if target <= start + d or d == 0:
                k = 0 if d == 0 else (target - start) / d
                return p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k
        return pts[-1]

    def legend(self, y, items, x_right=None, gap=34):
        x = x_right if x_right is not None else self.w - 56
        for item in items:
            kind, label = item[0], item[1]
            color = item[2] if len(item) > 2 else MUTED
            w = tw(label, 12.5)
            if kind in ("solid", "dashed"):
                self.arrow([(x - 34, y - 4), (x, y - 4)], color, 2, kind == "dashed", label_bg=BG)
                x -= 40
            else:
                self.rect(x - 14, y - 12, 14, 14, kind, rx=3)
                x -= 20
            self.text(x, y, label, size=12.5, fill=MUTED)
            x -= w + gap

    def footer(self, text):
        self.text(56, self.h - 26, text, size=11.5, fill="#94a3b8", mono=True, rtl=False)

    # ---------------- output ----------------
    def svg(self):
        defs = []
        for key, color in self.markers.items():
            defs.append(
                '<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7.5" '
                'markerHeight="7.5" orient="auto-start-reverse">'
                '<path d="M0,0 L10,5 L0,10 z" fill="%s"/></marker>' % (key, color))
        out = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
               'font-family="%s">' % (self.w, self.h, self.w, self.h, FONT),
               "<defs>%s</defs>" % "".join(defs),
               '<rect width="%d" height="%d" fill="%s"/>' % (self.w, self.h, self.bg)]
        out.extend(self.parts)
        out.append("</svg>")
        return "\n".join(out)

    def drawio(self, name):
        cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
        for v in self.vertices:
            fs = v.get("font", 13.5)
            bold = "700" if v.get("bold", True) else "400"
            html = ['<div style="font-family:Cairo,sans-serif;font-size:%gpx;font-weight:%s;'
                    'color:%s;direction:rtl;text-align:%s;line-height:1.3">%s</div>'
                    % (fs, bold, v.get("color", INK),
                       "right" if v.get("align", "right") == "right" else "center", v["title"])]
            if v.get("sub"):
                html.append('<div style="font-family:Cairo,sans-serif;font-size:12.5px;'
                            'color:%s;direction:rtl;text-align:%s;margin-top:2px">%s</div>'
                            % (MUTED, "right" if v.get("align", "right") == "right" else "center",
                               v["sub"]))
            for b in v.get("bullets", []):
                html.append('<div style="font-family:Cairo,sans-serif;font-size:12.5px;color:%s;'
                            'direction:rtl;text-align:%s;line-height:1.45;margin-top:2px">'
                            '&#8226;&nbsp;%s</div>'
                            % (BODY, "right" if v.get("align", "right") == "right" else "center", b))
            style = ("rounded=%d;arcSize=8;whiteSpace=wrap;html=1;fillColor=%s;strokeColor=%s;"
                     "strokeWidth=1.3;align=%s;verticalAlign=%s;spacingRight=%d;spacingLeft=10;"
                     "spacingTop=6;container=1;collapsible=0;fontFamily=Cairo;%s"
                     % (v.get("rounded", 1), v.get("fill", "#ffffff"), v.get("stroke", CARD),
                        v.get("align", "right"), v.get("valign", "top"), v.get("pad", 14),
                        "dashed=1;dashPattern=6 5;" if v.get("dashed") else ""))
            cells.append(
                '<mxCell id="%s" value="%s" style="%s" vertex="1" parent="1">'
                '<mxGeometry x="%g" y="%g" width="%g" height="%g" as="geometry"/></mxCell>'
                % (v["id"], esc_attr("".join(html)), style, v["x"], v["y"], v["w"], v["h"]))
        for e in self.edges:
            pts = e["pts"]
            style = ("edgeStyle=none;rounded=1;html=1;endArrow=block;endFill=1;strokeColor=%s;"
                     "strokeWidth=%g;%sfontFamily=Cairo;fontSize=12;labelBackgroundColor=#f7f9fb;"
                     "direction=rtl;" % (e["color"], e["width"],
                                         "dashed=1;dashPattern=7 6;" if e["dashed"] else ""))
            way = "".join('<mxPoint x="%g" y="%g"/>' % (p[0], p[1]) for p in pts[1:-1])
            arr = '<Array as="points">%s</Array>' % way if way else ""
            cells.append(
                '<mxCell id="%s" value="%s" style="%s" edge="1" parent="1">'
                '<mxGeometry relative="1" as="geometry"><mxPoint x="%g" y="%g" as="sourcePoint"/>'
                '<mxPoint x="%g" y="%g" as="targetPoint"/>%s</mxGeometry></mxCell>'
                % (e["id"], esc_attr(e["label"] or ""), style,
                   pts[0][0], pts[0][1], pts[-1][0], pts[-1][1], arr))
        model = ('<mxGraphModel dx="1600" dy="1000" grid="0" gridSize="10" guides="1" tooltips="1" '
                 'connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="%d" pageHeight="%d" '
                 'math="0" shadow="0" background="%s">' % (self.w, self.h, self.bg))
        xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<mxfile host="app.diagrams.net" type="device">'
               '<diagram id="hisn-%s" name="%s">%s<root>%s</root></mxGraphModel></diagram></mxfile>'
               % (name, esc_attr(name), model, "".join(cells)))
        return xml


def iso(s):
    """Isolate a Latin run so punctuation like () keeps its LTR direction in RTL text."""
    return "\u2066" + s + "\u2069"

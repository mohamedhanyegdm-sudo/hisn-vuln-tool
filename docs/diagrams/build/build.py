#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "docs", "diagrams")
TMP = os.path.join(HERE, "render")


def font_css():
    """The site's own embedded Cairo font, so the PNG matches the tool exactly."""
    path = os.path.join(HERE, "fonts.css")
    if os.path.exists(path):
        return open(path, encoding="utf-8").read()
    html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    rules = re.findall(r"@font-face\{[^}]*\}", html)
    css = "\n".join(r for r in rules if "Cairo" in r)
    open(path, "w", encoding="utf-8").write(css)
    return css


def render(name, d):
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(TMP, exist_ok=True)

    svg_path = os.path.join(OUT, name + ".svg")
    open(svg_path, "w", encoding="utf-8").write(d.svg())
    open(os.path.join(OUT, name + ".drawio"), "w", encoding="utf-8").write(d.drawio(name))

    html = ("<!doctype html><html><head><meta charset=\"utf-8\"><style>%s\n"
            "html,body{margin:0;padding:0;background:%s;overflow:hidden}"
            "svg{display:block}</style></head><body>%s</body></html>"
            % (font_css(), d.bg, d.svg()))
    html_path = os.path.join(TMP, name + ".html")
    open(html_path, "w", encoding="utf-8").write(html)

    png = os.path.join(OUT, name + ".png")
    if os.path.exists(png):
        os.remove(png)
    cmd = ["google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox",
           "--hide-scrollbars", "--force-device-scale-factor=2",
           "--window-size=%d,%d" % (d.w, d.h),
           "--screenshot=" + png, "file://" + html_path]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if not os.path.exists(png):
        print("CHROME FAILED", r.stdout[-800:], r.stderr[-800:])
    return svg_path, png


def main():
    import specs
    names = sys.argv[1:] or list(specs.SPECS)
    for name in names:
        d = specs.SPECS[name]()
        svg, png = render(name, d)
        print("%-22s %5dx%-5d vertices=%-3d edges=%-3d" %
              (name, d.w, d.h, len(d.vertices), len(d.edges)))
        for w in d.warnings:
            print("   ! " + w)


if __name__ == "__main__":
    main()

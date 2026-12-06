#!/usr/bin/env python
"""
Generate the site favicon: a bookmark mark on the brand colour.

    python tools/make_favicon.py

Writes assets/favicon.svg, assets/favicon.ico (16/32/48) and
assets/apple-touch-icon.png (180x180). No fonts, no image model — pure shapes,
so it stays sharp at 16 px.
"""

import os

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")

BRAND = (180, 83, 42)      # #B4532A terracotta
PAPER = (255, 248, 242)    # #FFF8F2

SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="Between Lines">
  <rect width="64" height="64" rx="14" fill="#B4532A"/>
  <path d="M22 14h20v38l-10-8-10 8z" fill="#FFF8F2"/>
  <path d="M27 23h10M27 29h10" stroke="#B4532A" stroke-width="2.6" stroke-linecap="round"/>
</svg>
"""


def draw(size):
    """Draw at 4x then downsample, so edges stay clean."""
    scale = 4
    s = size * scale
    img = Image.new("RGB", (s, s), BRAND)
    d = ImageDraw.Draw(img)

    # rounded square background
    d.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * 14 / 64), fill=BRAND)

    # bookmark
    pts = [(22, 14), (42, 14), (42, 52), (32, 44), (22, 52)]
    d.polygon([(x * s / 64, y * s / 64) for x, y in pts], fill=PAPER)

    # two lines
    width = max(1, int(2.6 * s / 64))
    for y in (23, 29):
        d.line(
            [(27 * s / 64, y * s / 64), (37 * s / 64, y * s / 64)],
            fill=BRAND, width=width,
        )
        # round caps
        r = width / 2
        for x in (27 * s / 64, 37 * s / 64):
            d.ellipse([x - r, y * s / 64 - r, x + r, y * s / 64 + r], fill=BRAND)

    return img.resize((size, size), Image.LANCZOS)


def main():
    os.makedirs(ASSETS, exist_ok=True)

    with open(os.path.join(ASSETS, "favicon.svg"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SVG)

    master = draw(512)
    master.resize((180, 180), Image.LANCZOS).save(
        os.path.join(ASSETS, "apple-touch-icon.png"), "PNG", optimize=True)

    master.save(
        os.path.join(ASSETS, "favicon.ico"),
        format="ICO",
        sizes=[(16, 16), (32, 32), (48, 48)],
    )

    for name in ("favicon.svg", "favicon.ico", "apple-touch-icon.png"):
        path = os.path.join(ASSETS, name)
        print("  %-24s %6d B" % (name, os.path.getsize(path)))


if __name__ == "__main__":
    main()

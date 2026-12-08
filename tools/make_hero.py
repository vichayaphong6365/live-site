#!/usr/bin/env python
"""Homepage hero image variants.

    python tools/make_hero.py

Reads content/images/home-hero-source.jpg (4:5 portrait) and writes
assets/img/home-hero-{480,720,960}.{avif,webp,jpg}. Kept separate from
make_variants because the hero is portrait and only needs small widths.
"""

import os
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "content", "images", "home-hero-source.jpg")
OUT = os.path.join(ROOT, "assets", "img")
WIDTHS = (480, 720, 960)
QUALITY = {"jpg": 82, "webp": 80, "avif": 62}


def main() -> int:
    if not os.path.exists(SRC):
        print("missing source:", SRC)
        return 1
    image = Image.open(SRC).convert("RGB")
    base_w, base_h = image.size
    ratio = base_h / base_w
    made = 0
    for width in WIDTHS:
        if width > base_w:
            continue
        height = round(width * ratio)
        frame = image.resize((width, height), Image.LANCZOS)
        for ext, quality in QUALITY.items():
            path = os.path.join(OUT, "home-hero-%d.%s" % (width, ext))
            if ext == "jpg":
                frame.save(path, "JPEG", quality=quality, optimize=True, progressive=True)
            elif ext == "webp":
                frame.save(path, "WEBP", quality=quality, method=6)
            else:
                frame.save(path, "AVIF", quality=quality, speed=6)
            made += 1
        print("  %4d×%-4d  %s" % (width, height, ", ".join(QUALITY)))
    print("wrote", made, "files to assets/img/home-hero-*")
    return 0


if __name__ == "__main__":
    sys.exit(main())

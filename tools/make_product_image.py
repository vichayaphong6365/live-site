#!/usr/bin/env python
"""
Prepare the product mockup for the web.

    python tools/make_product_image.py [source.jpg]

Trims the empty border, resizes to two widths and writes WebP + JPEG.
The studio background is kept on purpose: the site shows it inside a light
"product tile", which looks intentional in both themes and avoids cut-out
artefacts around the book's soft shadow.

Outputs:
    assets/img/product-cover-full.webp / .jpg   (686 px wide)
    assets/img/product-cover-half.webp / .jpg   (450 px wide)
    preview-product.png                          (light/dark check, project root)
"""

import os
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img")
DEFAULT_SRC = os.path.join(ROOT, "content", "product-upload-0.jpg")


def trim_white(img: Image.Image, tolerance: int = 6, pad: int = 10) -> Image.Image:
    rgb = img.convert("RGB")
    w, h = rgb.size
    px = rgb.load()

    def white(p):
        return min(p) >= 255 - tolerance

    left, top, right, bottom = w, h, 0, 0
    for y in range(h):
        for x in range(w):
            if not white(px[x, y]):
                left = min(left, x)
                right = max(right, x)
                top = min(top, y)
                bottom = max(bottom, y)

    if right <= left or bottom <= top:
        return img

    return img.crop((max(0, left - pad), max(0, top - pad),
                     min(w, right + pad), min(h, bottom + pad)))


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SRC
    if not os.path.exists(src):
        sys.exit("source not found: %s" % src)

    os.makedirs(OUT, exist_ok=True)

    with Image.open(src) as raw:
        art = trim_white(raw)

    if art.width > 900:
        art = art.resize((900, round(art.height * 900 / art.width)), Image.LANCZOS)

    for width, label in ((art.width, "full"), (450, "half")):
        frame = art if width == art.width else art.resize(
            (width, round(art.height * width / art.width)), Image.LANCZOS)
        base = os.path.join(OUT, "product-cover-" + label)
        frame.save(base + ".webp", "WEBP", quality=88, method=6)
        frame.save(base + ".jpg", "JPEG", quality=88, optimize=True, progressive=True)
        print("  %-30s %5dpx  %6.1f KB / %6.1f KB"
              % (os.path.basename(base), width,
                 os.path.getsize(base + ".webp") / 1024,
                 os.path.getsize(base + ".jpg") / 1024))

    # preview on both themes
    scale = 0.55
    thumb = art.resize((round(art.width * scale), round(art.height * scale)), Image.LANCZOS)
    gap = 26
    tile_w = thumb.width + gap * 2
    canvas = Image.new("RGB", (tile_w * 2 + gap, thumb.height + gap * 2), "#fdfbf7")
    canvas.paste(Image.new("RGB", (tile_w, thumb.height + gap * 2), "#fdfbf7"), (0, 0))
    canvas.paste(Image.new("RGB", (tile_w, thumb.height + gap * 2), "#1a1412"), (tile_w + gap, 0))
    canvas.paste(thumb, (gap, gap))
    canvas.paste(thumb, (tile_w + gap * 2, gap))
    canvas.save(os.path.join(ROOT, "preview-product.png"), "PNG", optimize=True)
    print("  preview -> preview-product.png")


if __name__ == "__main__":
    main()

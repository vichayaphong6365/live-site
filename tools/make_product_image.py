#!/usr/bin/env python
"""
Prepare the product mockup for the web.

    python tools/make_product_image.py [source] [--checker]

Handles three kinds of source:
  * PNG/WebP with a real alpha channel      -> used as-is
  * a render whose "transparency" is a baked checkerboard pattern -> pattern
    is flood-filled away from the border
  * a normal studio photo on white         -> kept, shown inside a tile

Outputs (transparent when possible):
    assets/img/product-cover-full.png / .webp
    assets/img/product-cover-half.png / .webp
    preview-product.png  (light/dark composite, project root)
"""

import os
import sys
from collections import deque

from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img")


def is_alpha(img: Image.Image) -> bool:
    if img.mode in ("RGBA", "LA"):
        lo, hi = img.getchannel("A").getextrema()
        return lo < 250
    return False


def checkerboard_alpha(img: Image.Image) -> Image.Image:
    """Remove a baked checkerboard (two neutral greys) with a flood fill."""
    rgb = img.convert("RGB")
    w, h = rgb.size
    px = rgb.load()

    def bg(p):
        chroma = max(p) - min(p)
        if chroma > 25:
            return False
        v = min(p)
        return v <= 70 or 100 <= v <= 185

    alpha = Image.new("L", (w, h), 255)
    ap = alpha.load()
    seen = bytearray(w * h)
    queue = deque()

    for x in range(w):
        queue.append((x, 0))
        queue.append((x, h - 1))
    for y in range(h):
        queue.append((0, y))
        queue.append((w - 1, y))

    while queue:
        x, y = queue.popleft()
        idx = y * w + x
        if seen[idx]:
            continue
        seen[idx] = 1
        if not bg(px[x, y]):
            continue
        ap[x, y] = 0
        if x > 0:
            queue.append((x - 1, y))
        if x < w - 1:
            queue.append((x + 1, y))
        if y > 0:
            queue.append((x, y - 1))
        if y < h - 1:
            queue.append((x, y + 1))

    return alpha


def smooth_mask(alpha: Image.Image) -> Image.Image:
    """Close small notches on the silhouette, then soften the edge."""
    alpha = alpha.filter(ImageFilter.MaxFilter(5))
    alpha = alpha.filter(ImageFilter.MinFilter(5))
    alpha = alpha.filter(ImageFilter.MinFilter(3))
    return alpha.filter(ImageFilter.GaussianBlur(0.7))


def flatten_on_white(img: Image.Image, alpha: Image.Image) -> Image.Image:
    """Replace the removed background with white instead of transparency."""
    canvas = Image.new("RGB", img.size, "white")
    canvas.paste(img, (0, 0), alpha)
    return canvas


def trim(img: Image.Image, pad: int = 10) -> Image.Image:
    box = img.getbbox()
    if not box:
        return img
    l, t, r, b = box
    return img.crop((max(0, l - pad), max(0, t - pad),
                     min(img.width, r + pad), min(img.height, b + pad)))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    checker = "--checker" in sys.argv

    src = args[0] if args else os.path.join(ROOT, "content", "product-transparent-0.jpg")
    if not os.path.isabs(src):
        src = os.path.join(ROOT, src)
    if not os.path.exists(src):
        sys.exit("source not found: %s" % src)

    os.makedirs(OUT, exist_ok=True)

    with Image.open(src) as raw:
        if is_alpha(raw):
            art = raw.convert("RGBA")
            print("  mode: real alpha")
        elif checker:
            alpha = smooth_mask(checkerboard_alpha(raw))
            art = flatten_on_white(raw.convert("RGB"), alpha)
            print("  mode: baked checkerboard replaced with white")
        else:
            art = raw.convert("RGB")
            print("  mode: photo (white background kept)")

        art = trim(art)

    if art.width > 900:
        art = art.resize((900, round(art.height * 900 / art.width)), Image.LANCZOS)

    transparent = art.mode == "RGBA"
    ext = ("png", "webp") if transparent else ("jpg", "webp")

    for width, label in ((art.width, "full"), (450, "half")):
        frame = art if width == art.width else art.resize(
            (width, round(art.height * width / art.width)), Image.LANCZOS)
        base = os.path.join(OUT, "product-cover-" + label)
        frame.save(base + ".webp", "WEBP", quality=88, method=6, alpha_quality=95)
        if transparent:
            frame.save(base + ".png", "PNG", optimize=True)
        else:
            frame.save(base + ".jpg", "JPEG", quality=88, optimize=True, progressive=True)
        print("  %-26s %4dpx  %6.1f KB (webp)"
              % (os.path.basename(base), width, os.path.getsize(base + ".webp") / 1024))

    scale = 0.5
    thumb = art.resize((round(art.width * scale), round(art.height * scale)), Image.LANCZOS)
    gap = 30
    canvas = Image.new("RGB", (thumb.width * 2 + gap * 3, thumb.height + gap * 2), "#fdfbf7")
    canvas.paste(Image.new("RGB", (thumb.width + gap * 2, thumb.height + gap * 2), "#fdfbf7"), (0, 0))
    canvas.paste(Image.new("RGB", (thumb.width + gap * 2, thumb.height + gap * 2), "#1a1412"),
                 (thumb.width + gap * 2, 0))
    canvas.paste(thumb, (gap, gap), thumb if transparent else None)
    canvas.paste(thumb, (thumb.width + gap * 3, gap), thumb if transparent else None)
    canvas.save(os.path.join(ROOT, "preview-product.png"), "PNG", optimize=True)
    print("  preview -> preview-product.png")


if __name__ == "__main__":
    main()

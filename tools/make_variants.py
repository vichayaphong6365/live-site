#!/usr/bin/env python
"""
Build responsive image variants (AVIF + WebP + JPEG) from the downloaded originals.

    python tools/make_variants.py            # every <slug>-source.jpg in content/images
    python tools/make_variants.py <slug>     # one post

Originals come from tools/fetch_images.py (Openverse, CC0). Output goes to
assets/img/ as <slug>-<width>.{avif,webp,jpg} at a 16:10 crop, plus the
1200x630 social card <slug>-og.jpg.
"""

import os
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(ROOT, "content", "images")
OUT_DIR = os.path.join(ROOT, "assets", "img")

WIDTHS = (400, 800, 1200, 1600, 2400)
RATIO = 16 / 10
OG_SIZE = (1200, 630)
QUALITY = {"jpg": 82, "webp": 80, "avif": 62}

def crop_to(image, width, height):
    target = width / height
    w, h = image.size
    if w / h > target:
        new_w = int(h * target)
        left = (w - new_w) // 2
        box = (left, 0, left + new_w, h)
    else:
        new_h = int(w / target)
        top = (h - new_h) // 2
        box = (0, top, w, top + new_h)
    return image.crop(box).resize((width, height), Image.LANCZOS)


def variant_widths(size) -> list[int]:
    """Never upscale past the source, and never exceed 1600px (display cap)."""
    width, height = size
    natural = min(width, int(height * RATIO), 1600)
    natural -= natural % 20
    widths = [w for w in WIDTHS if w < natural]
    widths.append(natural)
    return sorted(set(widths))


def build(slug, quiet=False):
    src_path = os.path.join(SRC_DIR, slug + "-source.jpg")
    if not os.path.exists(src_path):
        print("  missing original: %s" % src_path)
        return
    os.makedirs(OUT_DIR, exist_ok=True)

    with Image.open(src_path) as raw:
        image = raw.convert("RGB")
        widths = variant_widths(image.size)

        total = 0
        for width in widths:
            height = round(width / RATIO)
            frame = crop_to(image, width, height)
            for ext, quality in QUALITY.items():
                path = os.path.join(OUT_DIR, "%s-%d.%s" % (slug, width, ext))
                if ext == "jpg":
                    frame.save(path, "JPEG", quality=quality, optimize=True, progressive=True)
                elif ext == "webp":
                    frame.save(path, "WEBP", quality=quality, method=6)
                else:
                    frame.save(path, "AVIF", quality=quality, speed=6)
                total += os.path.getsize(path)

        og_path = os.path.join(OUT_DIR, "%s-og.jpg" % slug)
        crop_to(image, *OG_SIZE).save(og_path, "JPEG", quality=84, optimize=True, progressive=True)
        total += os.path.getsize(og_path)

    if not quiet:
        print("  %-32s %d files (%s px), %.1f MB" % (
            slug, len(widths) * 3 + 1, "/".join(str(w) for w in widths), total / 1024 / 1024))


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else None
    slugs = [target] if target else sorted(
        name[: -len("-source.jpg")]
        for name in os.listdir(SRC_DIR)
        if name.endswith("-source.jpg")
    )
    for slug in slugs:
        print(slug)
        build(slug)
    print("\nvariants ready in %s" % OUT_DIR)


if __name__ == "__main__":
    main()

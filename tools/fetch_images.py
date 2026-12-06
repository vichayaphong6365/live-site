#!/usr/bin/env python
"""
Fetch CC0 / public-domain cover images from Openverse, then build web sizes.

    python tools/fetch_images.py --dry-run     # list candidates only
    python tools/fetch_images.py               # download + generate sizes

Outputs (into assets/img/):
    <slug>-1600.jpg   1600x1000 hero
    <slug>-800.jpg     800x500  card / srcset
    <slug>-og.jpg     1200x630  social card

Metadata is written back into content/posts/<slug>.json under "image".
Only CC0 and Public Domain Mark results are accepted (commercial use, no
attribution required).
"""

import json
import os
import sys
import urllib.parse
import urllib.request

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS_DIR = os.path.join(ROOT, "content", "posts")
SRC_DIR = os.path.join(ROOT, "content", "images")
OUT_DIR = os.path.join(ROOT, "assets", "img")

API = "https://api.openverse.org/v1/images/"
UA = "BetweenLinesSiteBuilder/1.0 (local static site)"

QUERIES = {
    "why-we-read-slower": ["person reading book window light", "reading book cafe"],
    "three-morning-pages": ["open journal writing", "notebook pen morning desk",
                            "open notebook handwriting", "open notebook desk",
                            "journal pen paper", "notebook pencil desk"],
    "notification-diet": ["browsing smartphone", "smartphone on table coffee",
                          "phone screen off desk"],
    "remember-what-you-read": ["notes book pencil study", "reading notes notebook"],
    "focus-without-force": ["minimal desk workspace window", "clean desk laptop plant"],
    "writing-that-others-can-follow": ["writing laptop desk", "typewriter paper desk"],
    "read-news-critically": ["newspaper coffee morning", "newspaper reading table"],
}

BAD_WORDS = ("logo", "diagram", "chart", "icon", "map", "screenshot", "poster", "sign")

# Pinned choices (chosen after visual review) — matched by foreign_landing_url.
PICKS = {
    "notification-diet": "https://stocksnap.io/photo/browsing-smartphone-QBV7MANABA",
}


def search(query, limit=20):
    params = {
        "q": query,
        "license": "cc0,pdm",
        "extension": "jpg",
        "page_size": str(limit),
    }
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.loads(res.read().decode("utf-8"))


def usable(item):
    try:
        width = int(item.get("width") or 0)
        height = int(item.get("height") or 0)
    except (TypeError, ValueError):
        return False
    if width < 1400 or height < 800:
        return False
    ratio = width / height if height else 0
    if not 1.2 <= ratio <= 2.0:
        return False
    title = (item.get("title") or "").lower()
    if any(word in title for word in BAD_WORDS):
        return False
    return item.get("license") in ("cc0", "pdm")


def pick(slug):
    wanted = PICKS.get(slug)
    first = None
    for query in QUERIES[slug]:
        try:
            data = search(query)
        except Exception as exc:  # network / rate limit
            print("  ! search failed for %r: %s" % (query, exc))
            continue
        for item in data.get("results", []):
            if not usable(item):
                continue
            if wanted and item.get("foreign_landing_url") == wanted:
                return query, item
            if first is None:
                first = (query, item)
            if not wanted:
                return query, item
    return first if first else (None, None)


def download(url, path):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as res:
        data = res.read()
    with open(path, "wb") as fh:
        fh.write(data)
    return len(data)


def crop_to(image, width, height):
    """Center-crop to the target aspect, then resize."""
    target_ratio = width / height
    w, h = image.size
    ratio = w / h
    if ratio > target_ratio:
        new_w = int(h * target_ratio)
        left = (w - new_w) // 2
        box = (left, 0, left + new_w, h)
    else:
        new_h = int(w / target_ratio)
        top = (h - new_h) // 2
        box = (0, top, w, top + new_h)
    return image.crop(box).resize((width, height), Image.LANCZOS)


def save(image, path, width, height, quality=82):
    out = crop_to(image, width, height)
    out.save(path, "JPEG", quality=quality, optimize=True, progressive=True)
    return os.path.getsize(path)


def update_post(slug, meta):
    path = os.path.join(POSTS_DIR, slug + ".json")
    with open(path, encoding="utf-8") as fh:
        post = json.load(fh)
    post["image"] = meta
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(post, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


def main():
    dry = "--dry-run" in sys.argv
    os.makedirs(SRC_DIR, exist_ok=True)
    os.makedirs(OUT_DIR, exist_ok=True)

    for slug in QUERIES:
        print("\n%s" % slug)
        query, item = pick(slug)
        if not item:
            print("  no usable CC0 result")
            continue
        print("  query   %s" % query)
        print("  title   %s" % item.get("title"))
        print("  size    %sx%s  license=%s" % (item.get("width"), item.get("height"), item.get("license")))
        print("  source  %s" % item.get("foreign_landing_url"))
        if dry:
            continue

        src_path = os.path.join(SRC_DIR, slug + "-source.jpg")
        try:
            size = download(item["url"], src_path)
        except Exception as exc:
            print("  ! download failed: %s" % exc)
            continue
        print("  fetched %.1f KB" % (size / 1024))

        with Image.open(src_path) as img:
            img = img.convert("RGB")

        import make_variants
        make_variants.build(slug, quiet=True)
        print("  wrote responsive variants (400-2400, avif/webp/jpg) + og")

        license_label = "CC0" if item.get("license") == "cc0" else "Public Domain"
        source_name = (item.get("source") or "").capitalize() or "Openverse"
        update_post(slug, {
            "src": slug,
            "alt": post_alt(slug),
            "caption": {"th": "ภาพ: %s · %s" % (source_name, license_label),
                        "en": "Photo: %s · %s" % (source_name, license_label)},
            "license": license_label,
            "credit": item.get("creator") or "",
            "source_url": item.get("foreign_landing_url") or "",
            "query": query,
        })


ALT = {
    "why-we-read-slower": (
        "คนนั่งอ่านหนังสืออยู่ริมหน้าต่างที่มีแสงธรรมชาติส่องเข้ามา",
        "A person reading a book by a window in natural light",
    ),
    "three-morning-pages": (
        "สมุดโน้ตเปิดพร้อมปากกาสีวางอยู่บนโต๊ะสีขาว",
        "An open notebook with coloured pens on a white table",
    ),
    "notification-diet": (
        "มือถือเครื่องหนึ่งถูกถือไว้ข้างแก้วกาแฟ",
        "Hands holding a phone next to a cup of coffee",
    ),
    "remember-what-you-read": (
        "หนังสือเปิดพร้อมกระดาษจดบันทึกและดินสอ",
        "An open book with handwritten notes and a pencil",
    ),
    "focus-without-force": (
        "โต๊ะทำงานโล่งที่มีเพียงแล็ปท็อปและต้นไม้เล็ก ๆ",
        "A clear desk with a laptop and a small plant",
    ),
    "writing-that-others-can-follow": (
        "แล็ปท็อปและสมุดจดบนโต๊ะสำหรับงานเขียน",
        "A laptop and a notebook on a writing desk",
    ),
    "read-news-critically": (
        "หนังสือพิมพ์วางบนโต๊ะข้างแก้วกาแฟ",
        "A newspaper on a table next to a cup of coffee",
    ),
}


def post_alt(slug):
    th, en = ALT[slug]
    return {"th": th, "en": en}


if __name__ == "__main__":
    main()

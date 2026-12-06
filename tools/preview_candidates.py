#!/usr/bin/env python
"""Preview Openverse CC0 candidates as a contact sheet.

    python tools/preview_candidates.py <slug> "query one" "query two" ...

Writes preview-<slug>.jpg in the project root and prints an index of
candidates (title / size / source) so a specific one can be pinned in
fetch_images.py via PICKS.
"""

import io
import json
import os
import sys
import urllib.parse
import urllib.request

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://api.openverse.org/v1/images/"
UA = "BetweenLinesSiteBuilder/1.0 (local static site)"


def search(query, limit=20):
    params = {"q": query, "license": "cc0,pdm", "extension": "jpg", "page_size": str(limit)}
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.loads(res.read().decode("utf-8"))


def usable(item):
    try:
        w = int(item.get("width") or 0)
        h = int(item.get("height") or 0)
    except (TypeError, ValueError):
        return False
    if w < 1400 or h < 800:
        return False
    ratio = w / h if h else 0
    return 1.2 <= ratio <= 2.0


def main():
    slug = sys.argv[1]
    queries = sys.argv[2:] or ["reading"]
    items = []
    seen = set()
    for query in queries:
        try:
            data = search(query)
        except Exception as exc:
            print("search failed:", exc)
            continue
        for item in data.get("results", []):
            if not usable(item):
                continue
            key = item.get("foreign_landing_url") or item.get("id")
            if key in seen:
                continue
            seen.add(key)
            items.append(item)
    items = items[:12]

    W, H, COLS = 300, 190, 4
    rows = max(1, (len(items) + COLS - 1) // COLS)
    sheet = Image.new("RGB", (W * COLS, (H + 30) * rows), "white")
    draw = ImageDraw.Draw(sheet)

    for index, item in enumerate(items):
        col, row = index % COLS, index // COLS
        x, y = col * W, row * (H + 30)
        try:
            req = urllib.request.Request(item.get("thumbnail") or item["url"], headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as res:
                thumb = Image.open(io.BytesIO(res.read())).convert("RGB")
            thumb.thumbnail((W, H))
            sheet.paste(thumb, (x + (W - thumb.width) // 2, y + (H - thumb.height) // 2))
        except Exception as exc:
            draw.text((x + 8, y + 80), "load error", fill="red")
            print("  ! thumbnail failed:", exc)
        draw.text((x + 8, y + H + 6), "%02d  %s" % (index, (item.get("title") or "")[:34]), fill="black")
        print("%02d  %sx%s  %s  %s" % (
            index, item.get("width"), item.get("height"),
            (item.get("title") or "")[:48], item.get("foreign_landing_url")))

    path = os.path.join(ROOT, "preview-%s.jpg" % slug)
    sheet.save(path, quality=85)
    print("\nwrote", path)


if __name__ == "__main__":
    main()

#!/usr/bin/env python
"""
Import the CalmBeforeClick logo pack into assets/brand/ and rebuild the icons.

    python tools/import_logo.py [path-to-pack]

Source pack: Desktop\\CalmBeforeClick-Logo-Pack
Outputs:
    assets/brand/logo-day.svg, logo-dark.svg
    assets/brand/favicon.svg          (app icon, rounded tile)
    assets/brand/favicon.ico          (16/32/48)
    assets/brand/apple-touch-icon.png (180x180)
"""

import os
import shutil
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "brand")
DEFAULT_PACK = r"C:\Users\PC\Desktop\CalmBeforeClick-Logo-Pack"

FILE_MAP = {
    "calmbeforeclick-logo-horizontal-day.svg": "logo-day.svg",
    "calmbeforeclick-logo-horizontal-dark.svg": "logo-dark.svg",
    "calmbeforeclick-icon-day.svg": "favicon.svg",
    "calmbeforeclick-icon-day-1024.png": "icon-day-1024.png",
    "calmbeforeclick-icon-dark-1024.png": "icon-dark-1024.png",
    "calmbeforeclick-favicon-512.png": "favicon-512.png",
    "calmbeforeclick-mark-transparent-light.svg": "mark-light.svg",
    "calmbeforeclick-mark-transparent-dark.svg": "mark-dark.svg",
}


def main():
    pack = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_PACK
    if not os.path.isdir(pack):
        sys.exit("logo pack not found: %s" % pack)

    os.makedirs(OUT, exist_ok=True)
    for src_name, dst_name in FILE_MAP.items():
        src = os.path.join(pack, src_name)
        if not os.path.exists(src):
            print("  missing %s" % src_name)
            continue
        shutil.copyfile(src, os.path.join(OUT, dst_name))
        print("  %-28s %6d B" % (dst_name, os.path.getsize(os.path.join(OUT, dst_name))))

    source = os.path.join(OUT, "favicon-512.png")
    if not os.path.exists(source):
        sys.exit("favicon-512.png missing")

    with Image.open(source) as img:
        img = img.convert("RGBA")
        img.resize((180, 180), Image.LANCZOS).save(
            os.path.join(OUT, "apple-touch-icon.png"), "PNG", optimize=True)
        img.save(os.path.join(OUT, "favicon.ico"), format="ICO",
                 sizes=[(16, 16), (32, 32), (48, 48)])

    for name in ("apple-touch-icon.png", "favicon.ico"):
        print("  %-28s %6d B" % (name, os.path.getsize(os.path.join(OUT, name))))


if __name__ == "__main__":
    main()

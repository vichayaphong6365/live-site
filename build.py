#!/usr/bin/env python
"""
Between Lines — static site generator (Python standard library only).

Reads  content/site.json + content/posts/*.json
Writes public/  (index.html, en/index.html, post/<slug>/index.html,
                 en/post/<slug>/index.html, sitemap.xml, robots.txt, assets/)

    python build.py

Every article becomes a real, indexable URL in both languages, with
canonical / hreflang / OpenGraph / JSON-LD and an automatic table of contents.
"""

from __future__ import annotations

import html as htmllib
import json
import math
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENT_DIR = os.path.join(ROOT, "content")
POSTS_DIR = os.path.join(CONTENT_DIR, "posts")
ASSETS_DIR = os.path.join(ROOT, "assets")
OUT_DIR = os.path.join(ROOT, "public")

# Dev mode (serve.py) injects the live-reload endpoint; production builds
# (GitHub Pages / any static host) must not poll for a server that is not there.
DEV_MODE = os.environ.get("LIVE_SITE_DEV") == "1"

LANGS = ("th", "en")
OTHER = {"th": "en", "en": "th"}
OG_LOCALE = {"th": "th_TH", "en": "en_US"}
SCHEMA_LANG = {"th": "th-TH", "en": "en"}

TH_MONTHS = ["มกราคม", "กุมภาพันธ์", "มีนาคม", "เมษายน", "พฤษภาคม", "มิถุนายน",
             "กรกฎาคม", "สิงหาคม", "กันยายน", "ตุลาคม", "พฤศจิกายน", "ธันวาคม"]
EN_MONTHS = ["January", "February", "March", "April", "May", "June",
             "July", "August", "September", "October", "November", "December"]

UI = {
    "th": {
        "nav_home": "หน้าแรก",
        "all": "ทั้งหมด",
        "toc": "สารบัญ",
        "faq": "คำถามที่พบบ่อย",
        "related": "บทความที่เกี่ยวข้อง",
        "older": "เก่ากว่า",
        "newer": "ใหม่กว่า",
        "copy": "คัดลอกลิงก์",
        "copied": "คัดลอกลิงก์แล้ว",
        "theme_dark": "เปิดโหมดมืด",
        "theme_light": "เปิดโหมดสว่าง",
        "lang_label": "EN",
        "lang_label_full": "English",
        "lang_switch": "อ่านภาษาอังกฤษ",
        "updated": "อัปเดต",
        "min_read": "อ่าน {n} นาที",
        "skip": "ข้ามไปเนื้อหา",
        "crumb": "เส้นทาง",
    },
    "en": {
        "nav_home": "Home",
        "all": "All",
        "toc": "Contents",
        "faq": "Frequently asked questions",
        "related": "Related posts",
        "older": "Older",
        "newer": "Newer",
        "copy": "Copy link",
        "copied": "Link copied",
        "theme_dark": "Switch to dark mode",
        "theme_light": "Switch to light mode",
        "lang_label": "TH",
        "lang_label_full": "ภาษาไทย",
        "lang_switch": "Read in Thai",
        "updated": "Updated",
        "min_read": "{n} min read",
        "skip": "Skip to content",
        "crumb": "Breadcrumb",
    },
}


# --------------------------------------------------------------------------
# small helpers
# --------------------------------------------------------------------------

def esc(value) -> str:
    return htmllib.escape(str(value if value is not None else ""), quote=True)


def strip_tags(value: str) -> str:
    value = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", value or "", flags=re.S | re.I)
    value = re.sub(r"<[^>]+>", " ", value)
    return re.sub(r"\s+", " ", htmllib.unescape(value)).strip()


def url_for(lang: str, slug: str | None = None) -> str:
    """Root-relative URL, always ending with a slash (directory index)."""
    if slug is None:
        return "" if lang == "th" else "en/"
    return "post/%s/" % slug if lang == "th" else "en/post/%s/" % slug


def rel(url: str, target: str) -> str:
    """Relative link from a page whose URL is `url` to site-root path `target`."""
    return "../" * url.count("/") + target


def fmt_date(iso: str, lang: str) -> str:
    try:
        year, month, day = (int(p) for p in iso.split("-"))
    except (ValueError, AttributeError):
        return iso or ""
    if lang == "th":
        return "%d %s %d" % (day, TH_MONTHS[month - 1], year + 543)
    return "%d %s %d" % (day, EN_MONTHS[month - 1], year)


def reading_time(post: dict, lang: str) -> int:
    text = strip_tags((post[lang].get("body") or ""))
    for item in post[lang].get("faq") or []:
        text += " " + item.get("q", "") + " " + item.get("a", "")
    if lang == "th":
        chars = len(re.sub(r"\s+", "", text))
        return max(1, math.ceil(chars / 600))
    words = len(text.split())
    return max(1, math.ceil(words / 230))


def jsonld(data) -> str:
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return payload.replace("</", "<\\/")


def count_internal_links(body: str) -> int:
    return len(re.findall(r"\[\[[a-z0-9-]+(?:\|[^\]]+)?\]\]", body or ""))


# --------------------------------------------------------------------------
# responsive images
# --------------------------------------------------------------------------

IMG_WIDTHS = (400, 800, 1200, 1600, 2400)
HERO_SIZES = "(max-width: 764px) calc(100vw - 44px), 720px"
CARD_SIZES = "(max-width: 700px) calc(100vw - 44px), (max-width: 1000px) 50vw, 33vw"


def srcset(slug: str, url: str, ext: str) -> str:
    return ", ".join(
        "%s %dw" % (rel(url, "assets/img/%s-%d.%s" % (slug, width, ext)), width)
        for width in IMG_WIDTHS
    )


def picture(slug: str, alt: str, sizes: str, url: str,
            eager: bool = False, priority: bool = False) -> str:
    """AVIF -> WebP -> JPEG, five widths, correct sizes and intrinsic ratio."""
    loading = "eager" if eager else "lazy"
    prio = ' fetchpriority="high"' if priority else ""
    return (
        "<picture>"
        '<source type="image/avif" srcset="%s" sizes="%s">'
        '<source type="image/webp" srcset="%s" sizes="%s">'
        '<img src="%s" srcset="%s" sizes="%s" width="2400" height="1500" alt="%s" '
        'loading="%s" decoding="async"%s>'
        "</picture>"
    ) % (
        esc(srcset(slug, url, "avif")), esc(sizes),
        esc(srcset(slug, url, "webp")), esc(sizes),
        esc(rel(url, "assets/img/%s-1200.jpg" % slug)),
        esc(srcset(slug, url, "jpg")), esc(sizes),
        esc(alt), loading, prio,
    )


# --------------------------------------------------------------------------
# loading
# --------------------------------------------------------------------------

def load_site() -> dict:
    with open(os.path.join(CONTENT_DIR, "site.json"), encoding="utf-8") as fh:
        site = json.load(fh)
    override = os.environ.get("SITE_BASE_URL")
    if override:
        site["base_url"] = override.rstrip("/")
    return site


def load_posts() -> list[dict]:
    """Load metadata JSON plus optional <slug>.<lang>.html body files."""
    posts = []
    for name in sorted(os.listdir(POSTS_DIR)):
        if not name.endswith(".json"):
            continue
        with open(os.path.join(POSTS_DIR, name), encoding="utf-8") as fh:
            post = json.load(fh)
        for lang in LANGS:
            body_path = os.path.join(POSTS_DIR, "%s.%s.html" % (post["slug"], lang))
            if os.path.exists(body_path):
                with open(body_path, encoding="utf-8") as fh:
                    post[lang]["body"] = fh.read()
        posts.append(post)
    posts.sort(key=lambda p: p["date"], reverse=True)
    return posts


# --------------------------------------------------------------------------
# body preparation: [[slug]] links + heading ids + TOC
# --------------------------------------------------------------------------

def prepare_body(body: str, lang: str, url: str, by_slug: dict) -> tuple[str, list]:
    def link(match):
        slug, label = match.group(1), match.group(2)
        target = by_slug.get(slug)
        if not target:
            return match.group(0)
        text = label or (target[lang].get("title") or slug)
        return '<a href="%s">%s</a>' % (
            esc(rel(url, url_for(lang, slug))), esc(text))

    body = re.sub(r"\[\[([a-z0-9-]+)(?:\|([^\]]+))?\]\]", link, body or "")

    heads: list[tuple[str, str]] = []

    def heading(match):
        attrs, inner = match.group(1), match.group(2)
        found = re.search(r'id="([^"]+)"', attrs)
        if found:
            anchor = found.group(1)
        else:
            anchor = "s-%d" % (len(heads) + 1)
            attrs = attrs + ' id="%s"' % anchor
        heads.append((anchor, strip_tags(inner)))
        return "<h2%s>%s</h2>" % (attrs, inner)

    body = re.sub(r"<h2([^>]*)>(.*?)</h2>", heading, body, flags=re.S | re.I)
    return body, heads


def render_toc(heads: list, lang: str) -> str:
    if len(heads) < 2:
        return ""
    items = "".join('<li><a href="#%s">%s</a></li>' % (esc(a), esc(t)) for a, t in heads)
    return ('<nav class="toc" aria-label="%s"><h2>%s</h2><ol>%s</ol></nav>'
            % (esc(UI[lang]["toc"]), esc(UI[lang]["toc"]), items))


def render_faq(faq: list, lang: str) -> str:
    if not faq:
        return ""
    parts = ['<h2 id="faq">%s</h2>' % esc(UI[lang]["faq"])]
    for item in faq:
        parts.append(
            '<details class="faq-item"><summary>%s</summary><div class="faq-a"><p>%s</p></div></details>'
            % (esc(item.get("q", "")), esc(item.get("a", "")))
        )
    return "".join(parts)


# --------------------------------------------------------------------------
# page shell
# --------------------------------------------------------------------------

def page_shell(*, lang: str, url: str, head: str, body: str, site: dict,
               other_url: str, nav_label: str) -> str:
    t = UI[lang]
    home = rel(url, url_for(lang))
    brand = site["name"].split(" ")
    brand_html = esc(brand[0]) if len(brand) == 1 else "%s <em>%s</em>" % (
        esc(brand[0]), esc(" ".join(brand[1:])))
    lang_attr = "th" if lang == "th" else "en"

    return """<!doctype html>
<html lang="%(lang)s" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="%(icon_svg)s" type="image/svg+xml">
<link rel="icon" href="%(icon_ico)s" sizes="any">
<link rel="apple-touch-icon" href="%(icon_apple)s">
<script>try{var t=localStorage.getItem("bl-theme")||(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light");document.documentElement.dataset.theme=t}catch(e){}</script>
%(head)s
<link rel="stylesheet" href="%(css)s">
<script src="%(js)s" defer></script>
</head>
<body>
<div id="progress" aria-hidden="true"></div>
<a class="skip" href="#main">%(skip)s</a>
<header class="topbar">
  <div class="wrap bar">
    <a class="brand" href="%(home)s">%(brand)s</a>
    <nav class="nav"><a href="%(home)s">%(nav)s</a></nav>
    <div class="actions">
      <a class="pill" href="%(other)s" hreflang="%(other_lang)s" lang="%(other_lang)s" title="%(lang_full)s">%(lang_label)s</a>
      <button id="themeBtn" class="pill icon" type="button"
              data-label-dark="%(ld)s" data-label-light="%(ll)s" aria-label="%(ld)s">☾</button>
    </div>
  </div>
</header>
<main id="main" class="wrap">
%(body)s
</main>
<footer class="footer">
  <div class="wrap"><p>%(footer)s</p></div>
</footer>
</body>
</html>
""" % {
        "lang": lang_attr,
        "head": head,
        "body": body,
        "css": esc(rel(url, "assets/style.css")),
        "js": esc(rel(url, "assets/app.js")),
        "icon_svg": esc(rel(url, "assets/favicon.svg")),
        "icon_ico": esc(rel(url, "favicon.ico")),
        "icon_apple": esc(rel(url, "assets/apple-touch-icon.png")),
        "skip": esc(t["skip"]),
        "home": esc(home),
        "brand": brand_html,
        "nav": esc(t["nav_home"]),
        "other": esc(other_url),
        "other_lang": OTHER[lang],
        "lang_full": esc(UI[OTHER[lang]]["lang_label_full"]),
        "lang_label": esc(t["lang_label"]),
        "ld": esc(t["theme_dark"]),
        "ll": esc(t["theme_light"]),
        "footer": esc(site[lang]["footer"]),
    }


def head_block(*, lang: str, url: str, title: str, description: str,
               site: dict, page_type: str, alternates: dict,
               structured: list, extra: str = "", image: dict | None = None,
               preload: str = "") -> str:
    base = site["base_url"].rstrip("/")
    canonical = base + "/" + url
    alt = "".join('<link rel="alternate" hreflang="%s" href="%s">\n' % (
        esc(code), esc(base + "/" + alt_url)) for code, alt_url in alternates.items())
    alt += '<link rel="alternate" hreflang="x-default" href="%s">\n' % esc(
        base + "/" + alternates["th"])
    graph = {"@context": "https://schema.org", "@graph": structured}

    image_tags = ""
    card_type = "summary"
    if image:
        abs_image = base + "/" + image["path"]
        image_tags = (
            '<meta property="og:image" content="%(src)s">\n'
            '<meta property="og:image:type" content="image/jpeg">\n'
            '<meta property="og:image:width" content="%(w)d">\n'
            '<meta property="og:image:height" content="%(h)d">\n'
            '<meta property="og:image:alt" content="%(alt)s">\n'
            '<meta name="twitter:image" content="%(src)s">\n'
            '<meta name="twitter:image:alt" content="%(alt)s">\n'
        ) % {"src": esc(abs_image), "w": image["width"], "h": image["height"],
             "alt": esc(image["alt"])}
        card_type = "summary_large_image"

    lr_meta = ('<meta name="lr-endpoint" content="%s">\n' % esc(rel(url, "__mtime"))
               if DEV_MODE else "")

    return """<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="%(canon)s">
%(alt)s<meta property="og:type" content="%(ptype)s">
<meta property="og:site_name" content="%(site_name)s">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(canon)s">
<meta property="og:locale" content="%(locale)s">
<meta property="og:locale:alternate" content="%(locale_alt)s">
%(image)s<meta name="twitter:card" content="%(card)s">
<meta name="twitter:title" content="%(title)s">
<meta name="twitter:description" content="%(desc)s">
<meta name="theme-color" content="#faf7f2" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#14120e" media="(prefers-color-scheme: dark)">
%(lr)s%(preload)s%(extra)s<script type="application/ld+json">%(ld)s</script>
""" % {
        "title": esc(title),
        "desc": esc(description),
        "canon": esc(canonical),
        "alt": alt,
        "image": image_tags,
        "card": card_type,
        "ptype": page_type,
        "site_name": esc(site["name"]),
        "locale": OG_LOCALE[lang],
        "locale_alt": OG_LOCALE[OTHER[lang]],
        "lr": lr_meta,
        "preload": preload,
        "extra": extra,
        "ld": jsonld(graph),
    }


# --------------------------------------------------------------------------
# components
# --------------------------------------------------------------------------

def tag_chip(post: dict, lang: str, site: dict) -> str:
    out = []
    for tag in post.get("tags") or []:
        label = (site.get("tags", {}).get(tag) or {}).get(lang, tag)
        out.append('<span class="tag">%s</span>' % esc(label))
    return "".join(out)


def post_card(post: dict, lang: str, url: str, site: dict, eager: bool = False) -> str:
    t = UI[lang]
    slug = post["slug"]
    href = esc(rel(url, url_for(lang, slug)))
    c = post[lang]
    img = post.get("image")
    media = ""
    if img:
        media = '<div class="card-media">%s</div>' % picture(
            slug, (img.get("alt") or {}).get(lang, ""), CARD_SIZES, url, eager=eager)
    return """<a class="card" href="%(href)s" data-tags="%(tags)s">
%(media)s
<div class="card-body">
<div class="card-meta"><time datetime="%(date)s">%(fdate)s</time><span aria-hidden="true">·</span><span>%(read)s</span></div>
<h2>%(title)s</h2>
<p>%(excerpt)s</p>
<div class="card-tags">%(chips)s</div>
</div>
</a>""" % {
        "href": href,
        "tags": esc(",".join(post.get("tags") or [])),
        "media": media,
        "date": esc(post["date"]),
        "fdate": esc(fmt_date(post["date"], lang)),
        "read": esc(t["min_read"].format(n=reading_time(post, lang))),
        "title": esc(c["title"]),
        "excerpt": esc(c.get("excerpt", "")),
        "chips": tag_chip(post, lang, site),
    }


def related_block(post: dict, posts: list, lang: str, url: str, site: dict) -> str:
    tags = set(post.get("tags") or [])
    scored = []
    for other in posts:
        if other["slug"] == post["slug"]:
            continue
        overlap = len(tags & set(other.get("tags") or []))
        scored.append((overlap, other["date"], other))
    scored.sort(key=lambda item: (item[0], item[1]), reverse=True)
    picks = [item[2] for item in scored[:3]]
    if not picks:
        return ""
    cards = "".join(post_card(p, lang, url, site) for p in picks)
    return ('<section class="related"><h2>%s</h2><div class="grid">%s</div></section>'
            % (esc(UI[lang]["related"]), cards))


def postnav_block(post: dict, posts: list, lang: str, url: str) -> str:
    idx = next((i for i, p in enumerate(posts) if p["slug"] == post["slug"]), -1)
    if idx < 0:
        return ""
    newer = posts[idx - 1] if idx > 0 else None
    older = posts[idx + 1] if idx < len(posts) - 1 else None
    if not newer and not older:
        return ""
    t = UI[lang]
    left = right = "<span></span>"
    if older:
        left = ('<a class="pn" href="%s"><span>← %s</span><strong>%s</strong></a>'
                % (esc(rel(url, url_for(lang, older["slug"]))), esc(t["older"]),
                   esc(older[lang]["title"])))
    if newer:
        right = ('<a class="pn right" href="%s"><span>%s →</span><strong>%s</strong></a>'
                 % (esc(rel(url, url_for(lang, newer["slug"]))), esc(t["newer"]),
                    esc(newer[lang]["title"])))
    return '<footer class="postnav">%s%s</footer>' % (left, right)


# --------------------------------------------------------------------------
# pages
# --------------------------------------------------------------------------

def render_post(post: dict, lang: str, posts: list, by_slug: dict, site: dict) -> str:
    t = UI[lang]
    slug = post["slug"]
    url = url_for(lang, slug)
    c = post[lang]
    seo = (post.get("seo") or {}).get(lang) or {}
    alt_other = url_for(OTHER[lang], slug)

    body_html, heads = prepare_body(c.get("body", ""), lang, url, by_slug)
    body_html += render_faq(c.get("faq") or [], lang)
    toc = render_toc(heads, lang)

    title = seo.get("title") or "%s · %s" % (c["title"], site["name"])
    description = seo.get("description") or c.get("excerpt", "")

    updated = ""
    if post.get("updated") and post["updated"] != post["date"]:
        updated = ('<span aria-hidden="true">·</span><span>%s %s</span>'
                   % (esc(t["updated"]), esc(fmt_date(post["updated"], lang))))

    crumbs = ('<nav class="crumbs" aria-label="%s"><ol><li><a href="%s">%s</a></li>'
              '<li aria-current="page">%s</li></ol></nav>'
              % (esc(t["crumb"]), esc(rel(url, url_for(lang))), esc(t["nav_home"]),
                 esc(c["title"])))

    img = post.get("image")
    hero = ""
    hero_preload = ""
    og_image = None
    if img:
        alt_text = (img.get("alt") or {}).get(lang, "")
        hero_src = rel(url, "assets/img/%s-1200.jpg" % slug)
        og_path = "assets/img/%s-og.jpg" % slug
        hero = ('<figure class="post-hero">%s%s</figure>' % (
            picture(slug, alt_text, HERO_SIZES, url, eager=True, priority=True),
            ('<figcaption>%s</figcaption>' % esc((img.get("caption") or {}).get(lang, ""))
             if (img.get("caption") or {}).get(lang) else "")))
        hero_preload = ('<link rel="preload" as="image" type="image/avif" '
                        'imagesrcset="%s" imagesizes="%s">\n'
                        % (esc(srcset(slug, url, "avif")), esc(HERO_SIZES)))
        og_image = {"path": og_path, "width": 1200, "height": 630, "alt": alt_text}

    structured = [
        {
            "@type": "Article",
            "headline": c["title"][:110],
            "description": description,
            "datePublished": post["date"],
            "dateModified": post.get("updated") or post["date"],
            "inLanguage": SCHEMA_LANG[lang],
            "mainEntityOfPage": {"@type": "WebPage",
                                 "@id": site["base_url"].rstrip("/") + "/" + url},
            "url": site["base_url"].rstrip("/") + "/" + url,
            "author": {"@type": "Organization", "name": site["author"]},
            "publisher": {"@type": "Organization", "name": site["author"]},
            "articleSection": [((site.get("tags", {}).get(x) or {}).get(lang, x))
                               for x in (post.get("tags") or [])],
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": t["nav_home"],
                 "item": site["base_url"].rstrip("/") + "/" + url_for(lang)},
                {"@type": "ListItem", "position": 2, "name": c["title"]},
            ],
        },
    ]
    if og_image:
        structured[0]["image"] = {
            "@type": "ImageObject",
            "url": site["base_url"].rstrip("/") + "/" + og_image["path"],
            "width": 1200,
            "height": 630,
            "caption": og_image["alt"],
        }
    if c.get("faq"):
        structured.append({
            "@type": "FAQPage",
            "inLanguage": SCHEMA_LANG[lang],
            "mainEntity": [
                {"@type": "Question", "name": item["q"],
                 "acceptedAnswer": {"@type": "Answer", "text": item["a"]}}
                for item in c["faq"]
            ],
        })

    head = head_block(
        lang=lang, url=url, title=title, description=description, site=site,
        page_type="article",
        alternates={"th": url_for("th", slug), "en": url_for("en", slug)},
        structured=structured,
        image=og_image,
        preload=hero_preload,
        extra='<meta property="article:published_time" content="%s">\n'
              '<meta property="article:modified_time" content="%s">\n'
              % (esc(post["date"]), esc(post.get("updated") or post["date"]))
              + "".join('<meta property="article:tag" content="%s">\n' % esc(x)
                        for x in (post.get("tags") or [])),
    )

    body = """<article class="post">
%(crumbs)s
<header class="post-head">
  <div class="meta"><time datetime="%(iso)s">%(fdate)s</time><span aria-hidden="true">·</span><span>%(read)s</span>%(updated)s</div>
  <h1>%(h1)s</h1>
  <p class="lede">%(excerpt)s</p>
  <div class="card-tags">%(chips)s</div>
  <button class="btn ghost" type="button" data-copy data-label-copied="%(copied)s">%(copy)s</button>
</header>
%(hero)s
%(toc)s
<div class="prose">
%(content)s
</div>
%(related)s
%(postnav)s
</article>""" % {
        "crumbs": crumbs,
        "hero": hero,
        "iso": esc(post["date"]),
        "fdate": esc(fmt_date(post["date"], lang)),
        "read": esc(t["min_read"].format(n=reading_time(post, lang))),
        "updated": updated,
        "h1": esc(c["title"]),
        "excerpt": esc(c.get("excerpt", "")),
        "chips": tag_chip(post, lang, site),
        "copied": esc(t["copied"]),
        "copy": esc(t["copy"]),
        "toc": toc,
        "content": body_html,
        "related": related_block(post, posts, lang, url, site),
        "postnav": postnav_block(post, posts, lang, url),
    }

    return page_shell(lang=lang, url=url, head=head, body=body, site=site,
                      other_url=rel(url, alt_other), nav_label=t["nav_home"])


def render_home(lang: str, posts: list, site: dict) -> str:
    t = UI[lang]
    url = url_for(lang)
    s = site[lang]
    base = site["base_url"].rstrip("/")

    tags = []
    for post in posts:
        for tag in post.get("tags") or []:
            if tag not in tags:
                tags.append(tag)

    chips = ""
    if tags:
        chips = '<div class="chips" data-chips><button type="button" class="chip active" data-filter="">%s</button>' % esc(t["all"])
        for tag in tags:
            label = (site.get("tags", {}).get(tag) or {}).get(lang, tag)
            chips += ('<button type="button" class="chip" data-filter="%s">%s</button>'
                      % (esc(tag), esc(label)))
        chips += "</div>"

    cards = "".join(
        post_card(p, lang, url, site, eager=index < 3)
        for index, p in enumerate(posts)
    )

    lead = next((p for p in posts if p.get("image")), None)
    home_image = None
    if lead:
        home_image = {"path": "assets/img/%s-og.jpg" % lead["slug"],
                      "width": 1200, "height": 630, "alt": s["tagline"]}

    structured = [
        {"@type": "WebSite", "name": site["name"], "url": "%s/%s" % (base, url),
         "inLanguage": SCHEMA_LANG[lang],
         "description": s["tagline"]},
        {"@type": "Organization", "name": site["author"], "url": base + "/"},
        {"@type": "Blog", "name": site["name"], "url": "%s/%s" % (base, url),
         "inLanguage": SCHEMA_LANG[lang],
         "blogPost": [
             {"@type": "BlogPosting", "headline": p[lang]["title"],
              "description": p[lang].get("excerpt", ""),
              "datePublished": p["date"],
              "url": base + "/" + url_for(lang, p["slug"])}
             for p in posts
         ]},
    ]

    head = head_block(
        lang=lang, url=url, title=s["seo_title"], description=s["seo_description"],
        site=site, page_type="website",
        alternates={"th": url_for("th"), "en": url_for("en")},
        structured=structured,
        image=home_image,
    )

    body = """<section class="hero">
<p class="eyebrow">%(tagline)s</p>
<h1>%(h1)s</h1>
<p class="lede">%(text)s</p>
</section>
%(chips)s
<section class="grid" data-grid>
%(cards)s
</section>""" % {
        "tagline": esc(s["tagline"]),
        "h1": esc(s["hero_title"]),
        "text": esc(s["hero_text"]),
        "chips": chips,
        "cards": cards,
    }

    return page_shell(lang=lang, url=url, head=head, body=body, site=site,
                      other_url=rel(url, url_for(OTHER[lang])),
                      nav_label=t["nav_home"])


# --------------------------------------------------------------------------
# sitemap / robots
# --------------------------------------------------------------------------

def render_sitemap(posts: list, site: dict) -> str:
    base = site["base_url"].rstrip("/")
    entries = []

    def entry(lang, slug, lastmod, priority):
        loc = base + "/" + url_for(lang, slug if slug else None)
        alt = "".join(
            '<xhtml:link rel="alternate" hreflang="%s" href="%s"/>'
            % (code, base + "/" + url_for(code, slug if slug else None))
            for code in LANGS
        )
        alt += ('<xhtml:link rel="alternate" hreflang="x-default" href="%s"/>'
                % (base + "/" + url_for("th", slug if slug else None)))
        entries.append(
            "<url><loc>%s</loc>%s<lastmod>%s</lastmod><priority>%s</priority></url>"
            % (esc(loc), alt, esc(lastmod), priority))

    newest = posts[0]["date"] if posts else "2026-01-01"
    entry("th", None, newest, "1.0")
    entry("en", None, newest, "0.9")
    for post in posts:
        lastmod = post.get("updated") or post["date"]
        entry("th", post["slug"], lastmod, "0.8")
        entry("en", post["slug"], lastmod, "0.7")

    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n%s\n</urlset>\n'
            % "\n".join(entries))


def render_robots(site: dict) -> str:
    return "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % site["base_url"].rstrip("/")


# --------------------------------------------------------------------------
# SEO lint
# --------------------------------------------------------------------------

def check_seo(posts: list, site: dict) -> list[str]:
    warnings = []
    seen_titles = {}
    for post in posts:
        for lang in LANGS:
            c = post[lang]
            seo = (post.get("seo") or {}).get(lang) or {}
            where = "%s [%s]" % (post["slug"], lang)
            title = seo.get("title") or ""
            desc = seo.get("description") or ""
            body = c.get("body") or ""
            text = strip_tags(body)
            faq = c.get("faq") or []
            links = count_internal_links(body)

            if not 30 <= len(title) <= 68:
                warnings.append("%s: title %d chars (aim 30-68)" % (where, len(title)))
            if not 110 <= len(desc) <= 170:
                warnings.append("%s: description %d chars (aim 110-170)" % (where, len(desc)))
            if len(re.findall(r"<h2[ >]", body, flags=re.I)) < 4:
                warnings.append("%s: fewer than 4 H2 sections" % where)
            if lang == "en" and len(text.split()) < 800:
                warnings.append("%s: %d words (aim 800+)" % (where, len(text.split())))
            if lang == "th" and len(re.sub(r"\s+", "", text)) < 3000:
                warnings.append("%s: %d chars (aim 3000+)" % (where, len(re.sub(r"\s+", "", text))))
            if links < 2:
                warnings.append("%s: %d internal links (aim 2+)" % (where, links))
            if len(faq) < 3:
                warnings.append("%s: %d FAQ items (aim 3+)" % (where, len(faq)))

            if title:
                key = title.strip().lower()
                if key in seen_titles:
                    warnings.append("%s: duplicate title with %s" % (where, seen_titles[key]))
                seen_titles[key] = where
    return warnings


# --------------------------------------------------------------------------
# build
# --------------------------------------------------------------------------

def write_file(relpath: str, content: str) -> None:
    path = os.path.join(OUT_DIR, relpath)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)


def load_manifest() -> set[str]:
    path = os.path.join(OUT_DIR, ".manifest.json")
    try:
        with open(path, encoding="utf-8") as fh:
            return set(json.load(fh))
    except (OSError, ValueError):
        return set()


def save_manifest(files: set[str]) -> None:
    path = os.path.join(OUT_DIR, ".manifest.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(sorted(files), fh, ensure_ascii=False, indent=1)


def build(quiet: bool = False) -> int:
    site = load_site()
    posts = load_posts()
    if not posts:
        print("no posts found in content/posts/")
        return 1

    by_slug = {p["slug"]: p for p in posts}
    duplicates = len(by_slug) != len(posts)
    if duplicates:
        print("duplicate slugs found — fix content/posts/*.json")
        return 1

    # Rebuild in place: the dev server may be holding files open on Windows,
    # so instead of wiping public/ we overwrite and prune what we generated
    # last time (tracked in .manifest.json).
    os.makedirs(OUT_DIR, exist_ok=True)
    previous = load_manifest()

    pages = {
        "index.html": render_home("th", posts, site),
        "en/index.html": render_home("en", posts, site),
    }
    for post in posts:
        pages["post/%s/index.html" % post["slug"]] = render_post(post, "th", posts, by_slug, site)
        pages["en/post/%s/index.html" % post["slug"]] = render_post(post, "en", posts, by_slug, site)

    pages["sitemap.xml"] = render_sitemap(posts, site)
    pages["robots.txt"] = render_robots(site)
    pages[".nojekyll"] = ""

    for relpath, content in pages.items():
        write_file(relpath, content)

    generated = set(pages)
    assets_out = os.path.join(OUT_DIR, "assets")
    if os.path.isdir(ASSETS_DIR):
        shutil.copytree(ASSETS_DIR, assets_out, dirs_exist_ok=True)
        for dirpath, _dirnames, filenames in os.walk(assets_out):
            for name in filenames:
                full = os.path.join(dirpath, name)
                generated.add(os.path.relpath(full, OUT_DIR).replace(os.sep, "/"))

    # legacy /favicon.ico at the site root
    icon = os.path.join(ASSETS_DIR, "favicon.ico")
    if os.path.exists(icon):
        shutil.copyfile(icon, os.path.join(OUT_DIR, "favicon.ico"))
        generated.add("favicon.ico")

    for stale in sorted(previous - generated):
        try:
            os.remove(os.path.join(OUT_DIR, stale))
        except OSError:
            pass
    for dirpath, dirnames, filenames in os.walk(OUT_DIR, topdown=False):
        if dirpath == OUT_DIR:
            continue
        if not os.listdir(dirpath):
            try:
                os.rmdir(dirpath)
            except OSError:
                pass

    save_manifest(generated)

    mode = "dev" if DEV_MODE else "prod"
    with open(os.path.join(OUT_DIR, ".build-mode"), "w", encoding="utf-8") as fh:
        fh.write(mode + "\n")

    if not quiet:
        count = 2 + len(posts) * 2
        print("built %d pages + sitemap/robots -> %s" % (count, OUT_DIR))
        warnings = check_seo(posts, site)
        if warnings:
            print("\nSEO check (%d warnings):" % len(warnings))
            for line in warnings:
                print("  ! " + line)
        else:
            print("SEO check: all good")
    return 0


if __name__ == "__main__":
    sys.exit(build(quiet="--quiet" in sys.argv))

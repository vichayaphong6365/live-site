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
import urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENT_DIR = os.path.join(ROOT, "content")
POSTS_DIR = os.path.join(CONTENT_DIR, "posts")
PAGES_DIR = os.path.join(CONTENT_DIR, "pages")
PRODUCTS_DIR = os.path.join(CONTENT_DIR, "products")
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
        "nav_articles": "บทความ",
        "nav_products": "สินค้า",
        "nav_about": "เกี่ยวกับเรา",
        "nav_contact": "ติดต่อเรา",
        "menu": "เมนู",
        "latest": "บทความล่าสุด",
        "view_all": "ดูทั้งหมด",
        "products_title": "หนังสือและคู่มือ",
        "products_lede": "หนังสือ อีบุ๊ก และคู่มือที่เขียนและออกแบบเอง — ซื้อผ่านอีเมลได้เลย",
        "about_title": "เกี่ยวกับ Between Lines",
        "contact_title": "ติดต่อเรา",
        "contact_lede": "มีคำถามเรื่องหนังสือ คำขอทำคอนเทนต์ หรืออยากร่วมงานกัน — ส่งข้อความมาได้เลย",
        "email": "อีเมล",
        "social": "ช่องทางอื่น",
        "buy": "สอบถาม / สั่งซื้อ",
        "buy_subject": "สอบถามเรื่องหนังสือ",
        "cta_line": "สนใจหนังสือ หรืออยากคุยเรื่องการอ่าน?",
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
        "nav_articles": "Articles",
        "nav_products": "Products",
        "nav_about": "About",
        "nav_contact": "Contact",
        "menu": "Menu",
        "latest": "Latest articles",
        "view_all": "View all",
        "products_title": "Books & guides",
        "products_lede": "Books, e-books and guides we write and design ourselves — order by email.",
        "about_title": "About Between Lines",
        "contact_title": "Contact",
        "contact_lede": "Questions about a book, a content request, or a collaboration — send a message.",
        "email": "Email",
        "social": "Elsewhere",
        "buy": "Ask / Order",
        "buy_subject": "Book enquiry",
        "cta_line": "Interested in a book, or just want to talk about reading?",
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


PAGE_PATHS = {
    "home": "",
    "articles": "articles/",
    "products": "products/",
    "about": "about/",
    "contact": "contact/",
}


def page_url(lang: str, name: str) -> str:
    path = PAGE_PATHS[name]
    return ("en/" + path) if lang == "en" else path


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


_CSS_CACHE: str | None = None


def inlined_css() -> str:
    """Read the stylesheet once and inline it (removes a render-blocking request)."""
    global _CSS_CACHE
    if _CSS_CACHE is not None:
        return _CSS_CACHE
    path = os.path.join(ASSETS_DIR, "style.css")
    with open(path, encoding="utf-8") as fh:
        css = fh.read()
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,])\s*", r"\1", css)
    css = css.replace(";}", "}")
    _CSS_CACHE = css.strip()
    return _CSS_CACHE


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
        if target:
            text = label or (target[lang].get("title") or slug)
            return '<a href="%s">%s</a>' % (
                esc(rel(url, url_for(lang, slug))), esc(text))
        if slug in PAGE_PATHS:
            text = label or UI[lang]["nav_" + slug]
            return '<a href="%s">%s</a>' % (
                esc(rel(url, page_url(lang, slug))), esc(text))
        return match.group(0)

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

def nav_html(lang: str, url: str, active: str) -> str:
    items = [("home", "nav_home"), ("articles", "nav_articles"), ("products", "nav_products"),
             ("about", "nav_about"), ("contact", "nav_contact")]
    links = []
    for name, key in items:
        target = page_url(lang, name)
        current = ' aria-current="page"' if name == active else ""
        links.append('<a href="%s"%s>%s</a>' % (esc(rel(url, target)), current,
                                                esc(UI[lang][key])))
    return '<nav class="nav" id="site-nav">%s</nav>' % "".join(links)


def page_shell(*, lang: str, url: str, head: str, body: str, site: dict,
               other_url: str, active: str = "home") -> str:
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
<style>%(css)s</style>
<noscript><style>.burger{display:none!important}.nav{display:flex!important;position:static!important;flex-direction:row!important;flex-wrap:wrap;box-shadow:none!important;border:0!important}</style></noscript>
<script src="%(js)s" defer></script></head>
<body>
<div id="progress" aria-hidden="true"></div>
<a class="skip" href="#main">%(skip)s</a>
<header class="topbar">
  <div class="wrap bar">
    <a class="brand" href="%(home)s">%(brand)s</a>
    %(nav)s
    <div class="actions">
      <a class="pill" href="%(other)s" hreflang="%(other_lang)s" lang="%(other_lang)s" title="%(lang_full)s">%(lang_label)s</a>
      <button id="themeBtn" class="pill icon" type="button"
              data-label-dark="%(ld)s" data-label-light="%(ll)s" aria-label="%(ld)s">☾</button>
    </div>
    <button class="burger" type="button" aria-label="%(menu)s" aria-controls="site-nav" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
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
        "css": inlined_css(),
        "js": esc(rel(url, "assets/app.js")),
        "icon_svg": esc(rel(url, "assets/favicon.svg")),
        "icon_ico": esc(rel(url, "favicon.ico")),
        "icon_apple": esc(rel(url, "assets/apple-touch-icon.png")),
        "skip": esc(t["skip"]),
        "home": esc(home),
        "brand": brand_html,
        "nav": nav_html(lang, url, active),
        "other": esc(other_url),
        "other_lang": OTHER[lang],
        "lang_full": esc(UI[OTHER[lang]]["lang_label_full"]),
        "lang_label": esc(t["lang_label"]),
        "ld": esc(t["theme_dark"]),
        "ll": esc(t["theme_light"]),
        "menu": esc(t["menu"]),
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


def post_card(post: dict, lang: str, url: str, site: dict, eager: bool = False,
              priority: bool = False) -> str:
    t = UI[lang]
    slug = post["slug"]
    href = esc(rel(url, url_for(lang, slug)))
    c = post[lang]
    img = post.get("image")
    media = ""
    if img:
        media = '<div class="card-media">%s</div>' % picture(
            slug, (img.get("alt") or {}).get(lang, ""), CARD_SIZES, url,
            eager=eager, priority=priority)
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
                      other_url=rel(url, alt_other), active="articles")


def render_home(lang: str, posts: list, site: dict, products: list | None = None) -> str:
    t = UI[lang]
    url = url_for(lang)
    s = site[lang]
    base = site["base_url"].rstrip("/")
    products = products or []

    latest = posts[:3]
    cards = "".join(
        post_card(p, lang, url, site, eager=True, priority=(i == 0))
        for i, p in enumerate(latest)
    )

    product_cards = "".join(product_card(p, lang, url, site, i)
                            for i, p in enumerate(products[:3]))

    lead = next((p for p in posts if p.get("image")), None)
    home_image = None
    home_preload = ""
    if lead:
        home_image = {"path": "assets/img/%s-og.jpg" % lead["slug"],
                      "width": 1200, "height": 630, "alt": s["tagline"]}
        home_preload = ('<link rel="preload" as="image" type="image/avif" '
                        'imagesrcset="%s" imagesizes="%s">\n'
                        % (esc(srcset(lead["slug"], url, "avif")), esc(CARD_SIZES)))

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
        preload=home_preload,
    )

    body = """<section class="hero">
<p class="eyebrow">%(tagline)s</p>
<h1>%(h1)s</h1>
<p class="lede">%(text)s</p>
</section>
<section class="section">
<div class="section-head"><h2>%(latest)s</h2><a class="more" href="%(articles)s">%(all)s →</a></div>
<div class="grid">%(cards)s</div>
</section>
%(product_section)s
<section class="cta">
<p>%(cta)s</p>
<a class="btn" href="%(contact)s">%(contact_label)s</a>
</section>""" % {
        "tagline": esc(s["tagline"]),
        "h1": esc(s["hero_title"]),
        "text": esc(s["hero_text"]),
        "latest": esc(t["latest"]),
        "all": esc(t["view_all"]),
        "articles": esc(rel(url, page_url(lang, "articles"))),
        "cards": cards,
        "product_section": ("" if not product_cards else
                            '<section class="section"><div class="section-head"><h2>%s</h2>'
                            '<a class="more" href="%s">%s →</a></div>'
                            '<div class="grid products">%s</div></section>'
                            % (esc(t["products_title"]),
                               esc(rel(url, page_url(lang, "products"))),
                               esc(t["view_all"]), product_cards)),
        "cta": esc(t["cta_line"]),
        "contact": esc(rel(url, page_url(lang, "contact"))),
        "contact_label": esc(t["nav_contact"]),
    }

    return page_shell(lang=lang, url=url, head=head, body=body, site=site,
                      other_url=rel(url, url_for(OTHER[lang])), active="home")


# --------------------------------------------------------------------------
# products / static pages
# --------------------------------------------------------------------------

def load_page(name: str) -> dict:
    with open(os.path.join(PAGES_DIR, name + ".json"), encoding="utf-8") as fh:
        data = json.load(fh)
    for lang in LANGS:
        data.setdefault(lang, {})
        body_path = os.path.join(PAGES_DIR, "%s.%s.html" % (name, lang))
        if os.path.exists(body_path):
            with open(body_path, encoding="utf-8") as fh:
                data[lang]["body"] = fh.read()
    return data


def load_products() -> list[dict]:
    items = []
    if not os.path.isdir(PRODUCTS_DIR):
        return items
    for name in sorted(os.listdir(PRODUCTS_DIR)):
        if name.endswith(".json"):
            with open(os.path.join(PRODUCTS_DIR, name), encoding="utf-8") as fh:
                items.append(json.load(fh))
    items.sort(key=lambda p: p.get("order", 99))
    return items


def chips_html(lang: str, posts: list, site: dict) -> str:
    tags = []
    for post in posts:
        for tag in post.get("tags") or []:
            if tag not in tags:
                tags.append(tag)
    if not tags:
        return ""
    out = ('<div class="chips" data-chips><button type="button" class="chip active" '
           'data-filter="">%s</button>' % esc(UI[lang]["all"]))
    for tag in tags:
        label = (site.get("tags", {}).get(tag) or {}).get(lang, tag)
        out += ('<button type="button" class="chip" data-filter="%s">%s</button>'
                % (esc(tag), esc(label)))
    return out + "</div>"


def price_text(product: dict) -> str:
    price = product.get("price")
    if price in (None, "", 0):
        return ""
    currency = product.get("currency", "THB")
    return ("฿%s" % price) if currency == "THB" else ("%s %s" % (price, currency))


def product_card(product: dict, lang: str, url: str, site: dict, index: int = 0) -> str:
    title = (product.get("title") or {}).get(lang, "")
    subtitle = (product.get("subtitle") or {}).get(lang, "")
    fmt = (product.get("format") or {}).get(lang, "")
    price = price_text(product)
    email = (site.get("contact") or {}).get("email", "")
    href = product.get("href")
    if href:
        link, attrs = href, ' rel="noopener"'
    elif email:
        link = "mailto:%s?subject=%s" % (email, urllib.parse.quote(title))
        attrs = ""
    else:
        link, attrs = rel(url, page_url(lang, "contact")), ""

    meta = []
    if price:
        meta.append('<span class="price">%s</span>' % esc(price))
    if fmt:
        meta.append('<span class="fmt">%s</span>' % esc(fmt))

    return """<article class="product">
<div class="book t%(tone)d" aria-hidden="true">
  <span class="book-title">%(title)s</span>
  <span class="book-brand">Between Lines</span>
</div>
<div class="product-body">
  <h2>%(title)s</h2>
  <p>%(subtitle)s</p>
  <div class="product-meta">%(meta)s</div>
  <a class="btn" href="%(link)s"%(attrs)s>%(buy)s</a>
</div>
</article>""" % {
        "tone": (index % 3) + 1,
        "title": esc(title),
        "subtitle": esc(subtitle),
        "meta": "".join(meta),
        "link": esc(link),
        "attrs": attrs,
        "buy": esc(UI[lang]["buy"]),
    }


def page_shell_simple(*, lang: str, name: str, site: dict, title: str, lede: str,
                      body_html: str, schema_type: str = "WebPage",
                      extra_structured: list | None = None,
                      preload: str = "", image: dict | None = None) -> str:
    url = page_url(lang, name)
    base = site["base_url"].rstrip("/")
    t = UI[lang]
    s = site[lang]
    structured = [{
        "@type": schema_type,
        "name": title,
        "url": base + "/" + url,
        "inLanguage": SCHEMA_LANG[lang],
        "description": s.get("%s_seo_description" % name, ""),
        "isPartOf": {"@type": "WebSite", "url": base + "/", "name": site["name"]},
    }]
    if extra_structured:
        structured.extend(extra_structured)

    head = head_block(
        lang=lang, url=url,
        title=s.get("%s_seo_title" % name) or "%s · %s" % (title, site["name"]),
        description=s.get("%s_seo_description" % name, ""),
        site=site, page_type="website",
        alternates={"th": page_url("th", name), "en": page_url("en", name)},
        structured=structured, image=image, preload=preload,
    )

    body = '<header class="page-head"><h1>%s</h1>%s</header>%s' % (
        esc(title), '<p class="lede">%s</p>' % esc(lede) if lede else "", body_html)

    return page_shell(lang=lang, url=url, head=head, body=body, site=site,
                      other_url=rel(url, page_url(OTHER[lang], name)), active=name)


def render_articles(lang: str, posts: list, site: dict) -> str:
    t = UI[lang]
    s = site[lang]
    url = page_url(lang, "articles")
    cards = "".join(
        post_card(p, lang, url, site, eager=i < 3, priority=(i == 0))
        for i, p in enumerate(posts)
    )
    first = next((p for p in posts if p.get("image")), None)
    preload = ""
    if first:
        preload = ('<link rel="preload" as="image" type="image/avif" '
                   'imagesrcset="%s" imagesizes="%s">\n'
                   % (esc(srcset(first["slug"], url, "avif")), esc(CARD_SIZES)))
    body = chips_html(lang, posts, site) + '<section class="grid" data-grid>%s</section>' % cards
    items = [{"@type": "ListItem", "position": i + 1, "url": site["base_url"].rstrip("/") + "/"
              + url_for(lang, p["slug"]), "name": p[lang]["title"]} for i, p in enumerate(posts)]
    return page_shell_simple(
        lang=lang, name="articles", site=site, title=t["nav_articles"],
        lede=s.get("articles_lede", ""), body_html=body, schema_type="CollectionPage",
        extra_structured=[{"@type": "ItemList", "itemListElement": items}],
        preload=preload,
    )


def render_products(lang: str, products: list, site: dict) -> str:
    t = UI[lang]
    s = site[lang]
    cards = "".join(product_card(p, lang, page_url(lang, "products"), site, i)
                    for i, p in enumerate(products))
    body = '<section class="grid products">%s</section>' % cards
    items = [{"@type": "ListItem", "position": i + 1, "name": p["title"][lang]} for i, p in enumerate(products)]
    return page_shell_simple(
        lang=lang, name="products", site=site, title=t["products_title"],
        lede=t["products_lede"], body_html=body, schema_type="CollectionPage",
        extra_structured=[{"@type": "ItemList", "itemListElement": items}],
    )


def render_about(lang: str, posts: list, by_slug: dict, site: dict) -> str:
    data = load_page("about")
    url = page_url(lang, "about")
    title = data["title"][lang]
    body_html, heads = prepare_body((data[lang].get("body") or ""), lang, url, by_slug)
    toc = render_toc(heads, lang)
    t = UI[lang]
    body = ('<header class="page-head"><h1>%s</h1>%s</header>%s<div class="prose">%s</div>'
            % (esc(title), '<p class="lede">%s</p>' % esc(data[lang].get("lede", ""))
               if data[lang].get("lede") else "", toc, body_html))
    base = site["base_url"].rstrip("/")
    head = head_block(
        lang=lang, url=url,
        title=data["seo"][lang]["title"],
        description=data["seo"][lang]["description"],
        site=site, page_type="website",
        alternates={"th": page_url("th", "about"), "en": page_url("en", "about")},
        structured=[{
            "@type": "AboutPage", "name": title, "url": base + "/" + url,
            "inLanguage": SCHEMA_LANG[lang],
            "description": data["seo"][lang]["description"],
            "isPartOf": {"@type": "WebSite", "url": base + "/", "name": site["name"]},
        }],
    )
    return page_shell(lang=lang, url=url, head=head, body=body, site=site,
                      other_url=rel(url, page_url(OTHER[lang], "about")), active="about")


def render_contact(lang: str, site: dict) -> str:
    t = UI[lang]
    contact = site.get("contact") or {}
    email = contact.get("email", "")
    cards = ['<div class="contact-grid">']
    if email:
        cards.append('<a class="contact-card" href="mailto:%s"><span class="cc-label">%s</span>'
                     '<strong>%s</strong></a>' % (esc(email), esc(t["email"]), esc(email)))
    for item in contact.get("social") or []:
        if not item.get("url"):
            continue
        cards.append('<a class="contact-card" href="%s" rel="noopener">'
                     '<span class="cc-label">%s</span><strong>%s</strong></a>'
                     % (esc(item["url"]), esc(item.get("label", "")),
                        esc(item.get("handle") or item.get("label", ""))))
    cards.append("</div>")
    note = contact.get("note", {}).get(lang, "")
    body = "".join(cards) + ('<p class="contact-note">%s</p>' % esc(note) if note else "")
    return page_shell_simple(
        lang=lang, name="contact", site=site, title=t["contact_title"],
        lede=t["contact_lede"], body_html=body, schema_type="ContactPage",
    )


# --------------------------------------------------------------------------
# sitemap / robots
# --------------------------------------------------------------------------

def render_sitemap(posts: list, site: dict) -> str:
    base = site["base_url"].rstrip("/")
    entries = []

    def add(path_th, path_en, lastmod, priority):
        alt = ('<xhtml:link rel="alternate" hreflang="th" href="%s"/>' % (base + "/" + path_th)
               + '<xhtml:link rel="alternate" hreflang="en" href="%s"/>' % (base + "/" + path_en)
               + '<xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % (base + "/" + path_th))
        entries.append(
            "<url><loc>%s</loc>%s<lastmod>%s</lastmod><priority>%s</priority></url>"
            % (esc(base + "/" + path_th), alt, esc(lastmod), priority))

    newest = posts[0]["date"] if posts else "2026-01-01"

    add(url_for("th"), url_for("en"), newest, "1.0")
    for name in ("articles", "products", "about", "contact"):
        add(page_url("th", name), page_url("en", name), newest, "0.7")
    for post in posts:
        lastmod = post.get("updated") or post["date"]
        add(url_for("th", post["slug"]), url_for("en", post["slug"]), lastmod, "0.8")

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

    products = load_products()

    pages = {
        "index.html": render_home("th", posts, site, products),
        "en/index.html": render_home("en", posts, site, products),
        "articles/index.html": render_articles("th", posts, site),
        "en/articles/index.html": render_articles("en", posts, site),
        "products/index.html": render_products("th", products, site),
        "en/products/index.html": render_products("en", products, site),
        "about/index.html": render_about("th", posts, by_slug, site),
        "en/about/index.html": render_about("en", posts, by_slug, site),
        "contact/index.html": render_contact("th", site),
        "en/contact/index.html": render_contact("en", site),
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
        count = 10 + len(posts) * 2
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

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
import hashlib
import json
import math
import os
import re
import shutil
import sys
import urllib.parse
from datetime import date, datetime, timedelta, timezone
from email.utils import format_datetime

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
        "reach": "ช่องทาง",
        "follow": "ติดตาม",
        "latest": "บทความล่าสุด",
        "view_all": "ดูทั้งหมด",
        "products_title": "หนังสือและคู่มือ",
        "products_lede": "หนังสือ อีบุ๊ก และคู่มือที่เขียนและออกแบบเอง — ซื้อผ่านอีเมลได้เลย",
        "about_title": "เกี่ยวกับ Between Lines",
        "contact_title": "ติดต่อเรา",
        "nav_privacy": "นโยบายความเป็นส่วนตัว",
        "nav_terms": "ข้อกำหนดการใช้บริการ",
        "nav_author": "ผู้เขียน",
        "nav_checklist": "เช็กลิสต์ฟรี",
        "written_by": "เขียนโดย",
        "author_name": "เด็ด",
        "author_bio": "เทรดเดอร์ Forex ที่ยืนได้ด้วยระบบ — คุมความเสียหายได้ และไม่ล้างพอร์ตมาหลายปี",
        "author_role": "เทรดเดอร์ที่ยืนได้ด้วยระบบ · ผู้เรียบเรียงคู่มือ",
        "author_link": "อ่านว่าผมเขียนจากอะไร",
        "cta_kicker": "ก่อนกดออเดอร์ครั้งถัดไป",
        "cta_title": "ดาวน์โหลดเช็กลิสต์ 15 ข้อ (ฟรี)",
        "cta_text": "พิมพ์แปะข้างจอได้ ไม่ต้องสมัคร ใช้ได้เลย",
        "cta_btn": "รับเช็กลิสต์ฟรี",
        "cta_prod_kicker": "อยากได้ระบบครบทั้ง 15 บท",
        "cta_prod_title": "คู่มือ PDF: หยุด 10 วินาทีก่อนคลิก",
        "cta_prod_text": "5 ภาค 15 บท + เทมเพลตบันทึกการเทรด + ของแถม 3 รายการ",
        "cta_prod_btn": "ดูคู่มือ ฿490",
        "legal_label": "ข้อมูลทางกฎหมาย",
        "rss": "RSS",
        "see_toc": "ดูสารบัญ 5 ภาค 15 บท",
        "read_sample": "ยังไม่แน่ใจ? อ่านบทที่ 1 ฟรี",
        "sample_cta_title": "อ่านต่อให้จบทั้ง 15 บท",
        "sample_cta_body": "บทที่ 2–15 พร้อมเช็กลิสต์ก่อนกดออเดอร์ เทมเพลตบันทึกการเทรด และแบบฝึกที่ใช้หน้ากราฟได้จริง",
        "sample_more": "ดูรายละเอียดคู่มือ",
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
        "nav_cta": "รับเช็กลิสต์ฟรี",
        "timer_start": "เริ่มนับถอยหลัง 10 วินาที",
        "timer_title": "หยุด 10 วินาที",
        "timer_hint": "หายใจเข้า 4 วินาที · กลั้น 2 วินาที · หายใจออก 4 วินาที แล้วค่อยกด",
        "sound": "เสียง",
        "check_title": "เช็กลิสต์ก่อนกดออเดอร์",
        "breath_hint": "หายใจเข้า 4 · กลั้น 2 · หายใจออก 4",
        "unit": "วินาที",
        "stat_parts": "ภาค",
        "stat_chapters": "บท",
        "stat_price": "ราคาเปิดตัว",
        "instant": "ดาวน์โหลดทันที (PDF)",
        "editors_pick": "บทความเด่น",
        "read_article": "อ่านบทความ",
        "latest_articles": "บทความล่าสุด",
        "articles_n": "{n} บทความ",
        "track_cta": "เริ่มอ่านเส้นทาง",
        "related_title": "อ่านต่อก่อนตัดสินใจ",
        "related_lede": "บทความฟรีที่อธิบายแนวคิดเบื้องหลังคู่มือ — อ่านก่อนซื้อได้เลย",
        "no_results": "ไม่พบบทความที่ค้นหา",
        "search": "ค้นหาบทความ",
        "what_you_get": "หลังอ่านจบ:",
        "free_bonus": "ของแถม",
        "value": "มูลค่า %s",
        "email_label": "อีเมลของคุณ",
        "subscribe": "สมัครฟรี",
        "no_spam": "ไม่มีสแปม ยกเลิกได้ทุกเมื่อ · ฟอร์มนี้เป็นตัวอย่าง ยังไม่เชื่อมระบบอีเมล",
        "subscribed": "สมัครเรียบร้อย (ตัวอย่าง)",
        "close": "ปิด",
        "ms_title": "แบบประเมินสภาวะจิตใจก่อนเทรด",
        "ms_lede": "ให้คะแนน 1 (น้อย) ถึง 5 (มาก) ตามความรู้สึกตอนนี้",
        "ms_run": "ดูผลประเมิน",
        "ms_score": "คะแนนความพร้อม",
        "ms_ready": "จิตใจพร้อมตามแผน",
        "ms_caution": "ควรลดขนาดไม้ลง",
        "ms_stop": "หยุดพักหน้าจอก่อน",
        "mindset_items": ["ความสงบ", "ความโลภ", "อยากเอาคืน", "ความล้า", "แผนชัดเจน"],
        "checkout_title": "ชำระเงิน (ตัวอย่าง)",
        "checkout_note": "ส่วนนี้เป็น mockup — ยังไม่ได้เชื่อมระบบชำระเงินจริง เมื่อเชื่อม Gumroad หรือ Stripe แล้วปุ่มนี้จะพาไปหน้าจ่ายเงิน",
        "checkout_hint": "ระบบชำระเงินยังไม่เปิดให้บริการ — ปุ่มนี้เปิดตัวอย่างขั้นตอนชำระเงินเท่านั้น",
        "offer_sample": "อ่านตัวอย่างบทแรก (ฟรี)",
        "offer_badge": "อยู่ในระหว่างเขียน — ยังไม่เปิดขาย",
        "offer_1": "วางโครง 5 ภาค 15 บท — บทที่เขียนเสร็จจะทยอยอัปเดตให้ผู้สมัครก่อนใคร",
        "offer_2": "ตัวอย่างบทแรกอ่านฟรี ไม่ต้องสมัคร",
        "offer_3": "ไม่มีราคา ไม่มีปุ่มซื้อ จนกว่าเล่มจะเสร็จจริง",
        "offer_cta": "แจ้งเตือนเมื่อเล่มเสร็จ",
        "home_bio": "เทรดเดอร์ที่ยืนได้ด้วยระบบ — คุมความเสียหายได้ ไม่ล้างพอร์ตมาหลายปี · ไม่มีสัญญาณซื้อขาย และไม่สัญญาผลตอบแทน",
        "prelaunch_note": "เล่มนี้อยู่ในระหว่างเขียน — ยังไม่เปิดให้ซื้อ ลงชื่อรับแจ้งเตือน หรืออ่านตัวอย่างบทแรกได้เลย",
        "prelaunch_cta": "อ่านตัวอย่างบทแรก",
        "status_title": "สถานะการเปิดขาย",
        "sources_title": "อ่านเพิ่มเติม",
        "sources_lede": "หนังสือที่แนวคิดในบทความนี้อ้างอิงถึง — สรุปด้วยคำของเราเอง ไม่ได้คัดลอกข้อความ",
        "contact_sent": "ส่งข้อความแล้ว (ตัวอย่าง) — ยังไม่มีการส่งจริง ใช้ลิงก์อีเมลด้านบนแทน",
    },
    "en": {
        "nav_home": "Home",
        "nav_articles": "Articles",
        "nav_products": "Products",
        "nav_about": "About",
        "nav_contact": "Contact",
        "menu": "Menu",
        "reach": "Reach us",
        "follow": "Follow",
        "latest": "Latest articles",
        "view_all": "View all",
        "products_title": "Books & guides",
        "products_lede": "Books, e-books and guides we write and design ourselves — order by email.",
        "about_title": "About Between Lines",
        "contact_title": "Contact",
        "nav_privacy": "Privacy policy",
        "nav_terms": "Terms of service",
        "nav_author": "Author",
        "nav_checklist": "Free checklist",
        "written_by": "Written by",
        "author_name": "Ded",
        "author_bio": "A Forex trader who stands on his own system — damage controlled, no blown account in several years.",
        "author_role": "Trader standing on his own system · Editor",
        "author_link": "Read how I write this",
        "cta_kicker": "Before your next order",
        "cta_title": "Download the 15-point checklist (free)",
        "cta_text": "Print it and keep it next to your screen. No signup needed.",
        "cta_btn": "Get the free checklist",
        "cta_prod_kicker": "Want the full system",
        "cta_prod_title": "The PDF handbook: Ten Seconds Before You Click",
        "cta_prod_text": "5 parts, 15 chapters, the trading journal template and 3 bonuses",
        "cta_prod_btn": "See the handbook (฿490)",
        "legal_label": "Legal",
        "rss": "RSS",
        "see_toc": "See the 5 parts",
        "read_sample": "Not sure yet? Read chapter 1 free",
        "sample_cta_title": "Keep reading — all 15 chapters",
        "sample_cta_body": "Chapters 2–15 include the pre-click checklist, the trading journal template and drills you can run in front of a chart.",
        "sample_more": "See the manual",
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
        "nav_cta": "Free checklist",
        "timer_start": "Start the 10-second countdown",
        "timer_title": "Ten seconds",
        "timer_hint": "Inhale 4s · hold 2s · exhale 4s, then click",
        "sound": "Sound",
        "check_title": "Checklist before the click",
        "breath_hint": "Inhale 4 · hold 2 · exhale 4",
        "unit": "seconds",
        "stat_parts": "parts",
        "stat_chapters": "chapters",
        "stat_price": "intro price",
        "instant": "Instant download (PDF)",
        "editors_pick": "Editor's pick",
        "read_article": "Read the article",
        "latest_articles": "Latest articles",
        "articles_n": "{n} articles",
        "track_cta": "Start the path",
        "related_title": "Read before you decide",
        "related_lede": "Free articles behind the ideas in the manual — read them before you buy",
        "no_results": "No matching articles",
        "search": "Search articles",
        "what_you_get": "After this part:",
        "free_bonus": "Free bonus",
        "value": "worth %s",
        "email_label": "Your email",
        "subscribe": "Subscribe",
        "no_spam": "No spam. Unsubscribe any time. This form is a demo — no email system is connected yet.",
        "subscribed": "Subscribed (demo)",
        "close": "Close",
        "ms_title": "Pre-trade mindset check",
        "ms_lede": "Rate 1 (low) to 5 (high) as you feel right now",
        "ms_run": "See the result",
        "ms_score": "Readiness score",
        "ms_ready": "Ready to trade the plan",
        "ms_caution": "Reduce position size",
        "ms_stop": "Step away from the screen",
        "mindset_items": ["Calm", "Greed", "Revenge", "Fatigue", "Plan clarity"],
        "checkout_title": "Checkout (demo)",
        "checkout_note": "This is a mockup — no payment provider is connected yet. Once Gumroad or Stripe is wired up, this button opens the real checkout.",
        "checkout_hint": "Payments are not open yet — this button only shows a preview of the checkout.",
        "offer_sample": "Read the first chapter (free)",
        "offer_badge": "In progress — not on sale yet",
        "offer_1": "The 15-chapter structure is planned; finished chapters go to subscribers first",
        "offer_2": "The first chapter is free to read, no signup",
        "offer_3": "No price, no buy button, until the book is actually finished",
        "offer_cta": "Tell me when it is ready",
        "home_bio": "A trader standing on his own system — damage controlled, no blown account in several years, no signals and no promised returns",
        "prelaunch_note": "This book is still being written — it is not on sale yet. Join the list for updates, or read the first chapter now.",
        "prelaunch_cta": "Read the first chapter",
        "status_title": "Release status",
        "sources_title": "Further reading",
        "sources_lede": "Books the ideas in this article draw on — summarised in our own words, never quoted at length.",
        "contact_sent": "Sent (demo) — nothing was actually delivered; use the email link above",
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
    return "articles/%s/" % slug if lang == "th" else "en/articles/%s/" % slug


PAGE_PATHS = {
    "home": "",
    "articles": "articles/",
    "products": "products/",
    "about": "about/",
    "contact": "contact/",
    "privacy": "privacy/",
    "terms": "terms/",
    "sample": "sample/",
    "author": "author/",
    "checklist": "checklist/",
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

IMG_WIDTHS = (400, 800, 1200, 1600, 2400)  # candidates; each post only ships what its source supports
HERO_SIZES = "(max-width: 764px) calc(100vw - 44px), 720px"
CARD_SIZES = "(max-width: 700px) calc(100vw - 44px), (max-width: 1000px) 50vw, 33vw"
_width_cache: dict[str, list[int]] = {}
_ver_cache: dict[str, str] = {}


def image_widths(slug: str) -> list[int]:
    """Widths actually generated for this slug (never upscaled past the source)."""
    if slug not in _width_cache:
        folder = os.path.join(ASSETS_DIR, "img")
        found = []
        prefix = slug + "-"
        for name in os.listdir(folder):
            if name.startswith(prefix) and name.endswith(".jpg"):
                tail = name[len(prefix):-4]
                if tail.isdigit():
                    found.append(int(tail))
        _width_cache[slug] = sorted(set(found)) or [1200]
    return _width_cache[slug]


def image_query(slug: str) -> str:
    """Short content hash so replaced artwork busts the immutable image cache."""
    if slug in _ver_cache:
        return _ver_cache[slug]
    ver = ""
    for suffix in ("1600.jpg", "1200.jpg"):
        path = os.path.join(ROOT, "assets", "img", "%s-%s" % (slug, suffix))
        if os.path.exists(path):
            digest = hashlib.sha1()
            with open(path, "rb") as fh:
                digest.update(fh.read(131072))
            ver = "?v=" + digest.hexdigest()[:8]
            break
    _ver_cache[slug] = ver
    return ver


def srcset(slug: str, url: str, ext: str) -> str:
    q = image_query(slug)
    return ", ".join(
        "%s%s %dw" % (rel(url, "assets/img/%s-%d.%s" % (slug, width, ext)), q, width)
        for width in image_widths(slug)
    )


def picture(slug: str, alt: str, sizes: str, url: str,
            eager: bool = False, priority: bool = False) -> str:
    """AVIF -> WebP -> JPEG at every width the source supports, with intrinsic ratio."""
    loading = "eager" if eager else "lazy"
    prio = ' fetchpriority="high"' if priority else ""
    widths = image_widths(slug)
    max_w = widths[-1]
    max_h = round(max_w / 1.6)
    fallback = max_w if 1200 not in widths else 1200
    return (
        "<picture>"
        '<source type="image/avif" srcset="%s" sizes="%s">'
        '<source type="image/webp" srcset="%s" sizes="%s">'
        '<img src="%s" srcset="%s" sizes="%s" width="%d" height="%d" alt="%s" '
        'loading="%s" decoding="async"%s>'
        "</picture>"
    ) % (
        esc(srcset(slug, url, "avif")), esc(sizes),
        esc(srcset(slug, url, "webp")), esc(sizes),
        esc(rel(url, "assets/img/%s-%d.jpg" % (slug, fallback)) + image_query(slug)),
        esc(srcset(slug, url, "jpg")), esc(sizes),
        max_w, max_h, esc(alt), loading, prio,
    )


_CSS_CACHE: dict[str, str] = {}


def inlined_css(url: str = "") -> str:
    """Inline style.css (+ self-hosted @font-face), with page-relative font URLs."""
    prefix = rel(url, "assets/fonts/")
    if prefix in _CSS_CACHE:
        return _CSS_CACHE[prefix]

    with open(os.path.join(ASSETS_DIR, "style.css"), encoding="utf-8") as fh:
        css = fh.read()

    fonts_path = os.path.join(ASSETS_DIR, "fonts", "fonts.css")
    if os.path.exists(fonts_path):
        with open(fonts_path, encoding="utf-8") as fh:
            css = fh.read() + "\n" + css

    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,])\s*", r"\1", css)
    css = css.replace(";}", "}")
    css = css.replace("url(fonts/", "url(" + prefix)
    brand_prefix = rel(url, "assets/brand/")
    css = css.replace('url("brand/', 'url("' + brand_prefix)
    css = css.replace("url(brand/", "url(" + brand_prefix)
    _CSS_CACHE[prefix] = css.strip()
    return _CSS_CACHE[prefix]


def font_preloads(url: str) -> str:
    """Preload the face used by the LCP heading (Sarabun 700: Thai + Latin digits)."""
    names = ("sarabun-700-thai.woff2", "sarabun-700-latin.woff2")
    out = ""
    for name in names:
        if os.path.exists(os.path.join(ASSETS_DIR, "fonts", name)):
            out += ('<link rel="preload" as="font" type="font/woff2" crossorigin href="%s">\n'
                    % esc(rel(url, "assets/fonts/" + name)))
    return out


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
        # target article not written yet — show readable text, never raw [[brackets]]
        fallback = label or slug.replace("-", " ")
        return '<span class="pending-link">%s</span>' % esc(fallback)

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
    links.append('<a class="nav-cta" href="%s">%s</a>'
                 % (esc(rel(url, page_url(lang, "checklist"))), esc(UI[lang]["nav_cta"])))
    return '<nav class="nav" id="site-nav">%s</nav>' % "".join(links)

def footer_nav(lang: str, url: str) -> str:
    items = [("home", "nav_home"), ("articles", "nav_articles"), ("products", "nav_products"),
             ("about", "nav_about"), ("author", "nav_author"), ("contact", "nav_contact")]
    return "".join('<li><a href="%s">%s</a></li>'
                   % (esc(rel(url, page_url(lang, name))), esc(UI[lang][key]))
                   for name, key in items)


def breadcrumb(lang: str, site: dict, name: str, label: str) -> dict:
    base = site["base_url"].rstrip("/")
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": UI[lang]["nav_home"],
         "item": base + "/" + url_for(lang)},
        {"@type": "ListItem", "position": 2, "name": label,
         "item": base + "/" + page_url(lang, name)},
    ]}


def zebra_bands(html: str) -> str:
    """Give every second `.section` a full-bleed tint so pages read in bands."""
    counter = {"n": 0}

    def repl(match):
        counter["n"] += 1
        return match.group(0) + (" band" if counter["n"] % 2 else "")

    return re.sub(r'<section class="section(?=[ "])', repl, html)


def page_shell(*, lang: str, url: str, head: str, body: str, site: dict,
               other_url: str, active: str = "home") -> str:
    t = UI[lang]
    home = rel(url, url_for(lang))
    brand_html = ('<img class="logo logo-day" src="%s" alt="%s" width="880" height="160">'
                  '<img class="logo logo-dark" src="%s" alt="%s" width="880" height="160">'
                  % (esc(rel(url, "assets/brand/logo-day.svg")), esc(site["name"]),
                     esc(rel(url, "assets/brand/logo-dark.svg")), esc(site["name"])))
    lang_attr = "th" if lang == "th" else "en"

    socials = [s for s in ((site.get("contact") or {}).get("social") or []) if s.get("url")]
    social_chips = "".join(
        '<a class="social-chip" href="%s" rel="noopener" target="_blank">%s'
        '<span class="arrow" aria-hidden="true">↗</span></a>'
        % (esc(s["url"]), esc(s.get("label", "")))
        for s in socials
    )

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
%(fonts)s<noscript><style>.burger{display:none!important}.nav{display:flex!important;position:static!important;flex-direction:row!important;flex-wrap:wrap;box-shadow:none!important;border:0!important}</style></noscript>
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
              data-label-dark="%(ld)s" data-label-light="%(ll)s" aria-label="%(ld)s"><svg class="ico ico-moon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M20.6 13.6A8.6 8.6 0 1 1 10.4 3.4a6.8 6.8 0 0 0 10.2 10.2Z"/></svg><svg class="ico ico-sun" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="4.4"/><path d="M12 2.4v2.3M12 19.3v2.3M2.4 12h2.3M19.3 12h2.3M5.2 5.2l1.6 1.6M17.2 17.2l1.6 1.6M18.8 5.2l-1.6 1.6M6.8 17.2l-1.6 1.6"/></svg></button>
    </div>
    <button class="burger" type="button" aria-label="%(menu)s" aria-controls="site-nav" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>
<main id="main" class="wrap">
%(body)s
</main>
%(modals)s
<footer class="footer">
  <div class="wrap footer-grid">
    <div class="footer-brand">
      <a class="brand" href="%(home)s" aria-label="%(brand_name)s">%(brand_logo)s</a>
      <p class="footer-tagline">%(tagline)s</p>
    </div>
    <nav class="footer-col" aria-label="%(menu_label)s">
      <h2>%(menu_label)s</h2>
      <ul>%(footer_nav)s</ul>
    </nav>
    <div class="footer-col">
      <h2>%(reach_label)s</h2>
      <ul>
        <li><a href="mailto:%(email)s">%(email)s</a></li>
        <li><a href="%(products_url)s">%(manual)s</a></li>
        <li><a href="%(contact_url)s">%(contact_page)s</a></li>
        <li><a href="%(checklist_url)s">%(checklist_label)s</a></li>
        <li><a href="%(feed_url)s" type="application/rss+xml">%(rss)s</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap footer-social">
    <p>%(follow)s <span class="handle">%(handle)s</span></p>
    <div class="social-row">%(social_chips)s</div>
  </div>
  <div class="wrap footer-bottom">
    <div class="footer-legal-row">
      <p>© %(year)s %(brand_name)s</p>
      <nav class="legal-links" aria-label="%(legal_label)s">
        <a href="%(privacy_url)s">%(privacy_label)s</a>
        <a href="%(terms_url)s">%(terms_label)s</a>
      </nav>
    </div>
    <p class="disclaimer">%(disclaimer)s</p>
  </div>
</footer>
</body>
</html>
""" % {
        "lang": lang_attr,
        "head": head,
        "body": zebra_bands(body),
        "css": inlined_css(url),
        "fonts": font_preloads(url),
        "js": esc(rel(url, "assets/app.js")),
        "icon_svg": esc(rel(url, "assets/brand/favicon.svg")),
        "icon_ico": esc(rel(url, "favicon.ico")),
        "icon_apple": esc(rel(url, "assets/brand/apple-touch-icon.png")),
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
        "modals": modals_html(lang),
        "nav_label": esc(t["menu"]),
        "menu_label": esc(t["menu"]),
        "reach_label": esc(t["reach"]),
        "footer_nav": footer_nav(lang, url),
        "brand_logo": brand_html,
        "brand_name": esc(site["name"]),
        "tagline": esc(site[lang]["tagline"]),
        "email": esc((site.get("contact") or {}).get("email", "")),
        "contact_url": esc(rel(url, page_url(lang, "contact"))),
        "contact_page": esc(t["contact_title"]),
        "checklist_url": esc(rel(url, page_url(lang, "checklist"))),
        "checklist_label": esc(t["nav_checklist"]),
        "products_url": esc(rel(url, page_url(lang, "products"))),
        "manual": esc(t["nav_cta"]),
        "year": str(date.today().year),
        "legal_label": esc(t["legal_label"]),
        "rss": esc(t["rss"]),
        "feed_url": esc(rel(url, "feed.xml" if lang == "th" else "en/feed.xml")),
        "privacy_url": esc(rel(url, page_url(lang, "privacy"))),
        "privacy_label": esc(t["nav_privacy"]),
        "terms_url": esc(rel(url, page_url(lang, "terms"))),
        "terms_label": esc(t["nav_terms"]),
        "follow": esc(t["follow"]),
        "handle": esc(socials[0].get("handle", "") if socials else ""),
        "social_chips": social_chips,
        "disclaimer": esc(site[lang].get("disclaimer", "")),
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
    feed_path = "feed.xml" if lang == "th" else "en/feed.xml"
    feed_link = ('<link rel="alternate" type="application/rss+xml" title="%s" href="%s">\n'
                 % (esc(site["name"] + " — RSS"), esc(base + "/" + feed_path)))

    return """<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="%(canon)s">
%(alt)s%(feed)s<meta property="og:type" content="%(ptype)s">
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
        "feed": feed_link,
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
<h3>%(title)s</h3>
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
        og_path = "assets/img/%s-og.jpg%s" % (slug, image_query(slug))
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
            "author": {"@type": "Person", "@id": person_id(site),
                       "name": t["author_name"],
                       "url": site["base_url"].rstrip("/") + "/" + page_url(lang, "author")},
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

    if (post.get("cta") or "checklist") == "products":
        cta_target = page_url(lang, "products")
        cta_kicker, cta_title, cta_text, cta_btn = (
            t["cta_prod_kicker"], t["cta_prod_title"], t["cta_prod_text"], t["cta_prod_btn"])
    else:
        cta_target = page_url(lang, "checklist")
        cta_kicker, cta_title, cta_text, cta_btn = (
            t["cta_kicker"], t["cta_title"], t["cta_text"], t["cta_btn"])

    post_cta = (
        '<aside class="post-cta">'
        '<p class="post-cta-kicker">%s</p>'
        '<p class="post-cta-title">%s</p>'
        '<p class="post-cta-text">%s</p>'
        '<a class="btn" href="%s">%s</a>'
        '</aside>'
        % (esc(cta_kicker), esc(cta_title), esc(cta_text),
           esc(rel(url, cta_target)), esc(cta_btn)))

    author_box = (        '<aside class="author-box">'
        '<img src="%s" alt="" width="56" height="56" loading="lazy">'
        '<div><p class="author-label">%s</p>'
        '<p class="author-name"><a href="%s">%s</a></p>'
        '<p class="author-bio">%s <a href="%s">%s →</a></p></div></aside>'
        % (esc(rel(url, "assets/brand/icon-day-1024.png")), esc(t["written_by"]),
           esc(rel(url, page_url(lang, "author"))), esc(t["author_name"]),
           esc(t["author_bio"]), esc(rel(url, page_url(lang, "author"))),
           esc(t["author_link"])))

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

    sources = ""
    if post.get("sources"):
        items = "".join('<li><strong>%s</strong> — %s</li>' % (esc(s["title"]), esc(s["author"]))
                        for s in post["sources"])
        sources = ('<section class="section sources"><h2>%s</h2>'
                   '<p class="section-lede">%s</p><ul>%s</ul></section>'
                   % (esc(t["sources_title"]), esc(t["sources_lede"]), items))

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
%(sources)s
%(post_cta)s
%(author_box)s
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
        "sources": sources,
        "post_cta": post_cta,
        "author_box": author_box,
        "related": related_block(post, posts, lang, url, site),
        "postnav": postnav_block(post, posts, lang, url),
    }

    return page_shell(lang=lang, url=url, head=head, body=body, site=site,
                      other_url=rel(url, alt_other), active="articles")


# --------------------------------------------------------------------------
# shared page data + components
# --------------------------------------------------------------------------

def loc(value, lang: str) -> str:
    """Pick the language string out of a {th, en} object."""
    return (value or {}).get(lang, "")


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


def search_text(post: dict) -> str:
    """Everything the client-side search should look at."""
    parts = [post["slug"]]
    for lang in LANGS:
        c = post.get(lang) or {}
        parts.append(c.get("title", ""))
        parts.append(c.get("excerpt", ""))
    return esc(" ".join(parts).lower())


def person_id(site: dict) -> str:
    """One canonical Person node for the author, shared by every page."""
    return site["base_url"].rstrip("/") + "/author/#person"


def money(product: dict) -> str:
    price = product.get("price")
    if price in (None, "", 0):
        return ""
    currency = product.get("currency", "THB")
    return ("฿%s" % price) if currency == "THB" else ("%s %s" % (price, currency))


def price_row_html(product: dict, big: bool = False) -> str:
    """Price, plus a struck-through old price only when one is actually declared."""
    cls = "price-row big" if big else "price-row"
    full = product.get("price_full")
    if full:
        return '<div class="%s"><strong>%s</strong><s>฿%s</s></div>' % (
            cls, esc(money(product)), esc(full))
    return '<div class="%s"><strong>%s</strong></div>' % (cls, esc(money(product)))


def jpeg_size(path: str) -> tuple[int, int]:
    """Read width/height from a JPEG header (no Pillow needed in CI)."""
    with open(path, "rb") as fh:
        data = fh.read()
    i = 2
    while i < len(data) - 9:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height = int.from_bytes(data[i + 5:i + 7], "big")
            width = int.from_bytes(data[i + 7:i + 9], "big")
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = int.from_bytes(data[i + 2:i + 4], "big")
        i += 2 + length
    return 0, 0


def product_visual(lang: str, url: str, product: dict, eager: bool = False) -> str:
    """Real mockup if it exists, otherwise the CSS book fallback."""
    big = os.path.join(ASSETS_DIR, "img", "product-cover-full.jpg")
    small = os.path.join(ASSETS_DIR, "img", "product-cover-half.jpg")
    if not (os.path.exists(big) and os.path.exists(small)):
        return book_cover(product, lang, 1)

    width, height = jpeg_size(big)
    small_w, _small_h = jpeg_size(small)
    sizes = "(max-width: 900px) 62vw, 300px"
    loading = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'

    def srcset(ext):
        return "%s %dw, %s %dw" % (
            esc(rel(url, "assets/img/product-cover-full.%s" % ext)), width,
            esc(rel(url, "assets/img/product-cover-half.%s" % ext)), small_w)

    return ('<picture>'
            '<source type="image/webp" srcset="%s" sizes="%s">'
            '<img src="%s" srcset="%s" sizes="%s" width="%d" height="%d" alt="%s" '
            '%s decoding="async">'
            "</picture>"
            % (srcset("webp"), sizes,
               esc(rel(url, "assets/img/product-cover-half.jpg")), srcset("jpg"), sizes,
               width, height, esc(loc(product.get("title"), lang)), loading))


def book_cover(product: dict, lang: str, tone: int = 1) -> str:
    return ('<div class="book t%d" aria-hidden="true"><span class="book-title">%s</span>'
            '<span class="book-brand">CalmBeforeClick</span></div>'
            % (tone, esc(loc(product.get("title"), lang))))


def timer_widget(lang: str) -> str:
    t = UI[lang]
    return """<div class="tool-card">
  <div class="timer" data-timer>
    <svg class="ring" viewBox="0 0 120 120" aria-hidden="true">
      <circle class="ring-bg" cx="60" cy="60" r="54"></circle>
      <circle class="ring-fg" cx="60" cy="60" r="54"></circle>
    </svg>
    <span class="timer-num" data-timer-num>10</span>
  </div>
  <div class="tool-actions">
    <button class="btn" type="button" data-timer-start>%(start)s</button>
    <label class="switch"><input type="checkbox" data-chime checked> %(sound)s</label>
  </div>
</div>""" % {"start": esc(t["timer_start"]), "sound": esc(t["sound"])}


def newsletter_block(lang: str, title: str, body: str, compact: bool = False) -> str:
    t = UI[lang]
    return """<section class="newsletter%(compact)s" id="newsletter">
  <div class="newsletter-copy">
    <h2>%(title)s</h2>
    <p>%(body)s</p>
  </div>
  <form class="newsletter-form" data-newsletter novalidate>
    <label class="sr-only" for="nl-email">%(label)s</label>
    <input id="nl-email" type="email" name="email" placeholder="%(label)s" required>
    <button class="btn" type="submit">%(submit)s</button>
    <p class="form-note">%(note)s</p>
    <p class="form-success" hidden>%(ok)s</p>
  </form>
</section>""" % {
        "compact": " compact" if compact else "",
        "title": esc(title),
        "body": esc(body),
        "label": esc(t["email_label"]),
        "submit": esc(t["subscribe"]),
        "note": esc(t["no_spam"]),
        "ok": esc(t["subscribed"]),
    }


# --------------------------------------------------------------------------
# home
# --------------------------------------------------------------------------

def hero_art(url: str, lang: str) -> str:
    """Homepage hero visual: a quiet still-life photograph (4:5, served ≤ 960px).

    Kept eager but never preloaded — the hero text stays the LCP element.
    """
    sizes = "(max-width: 860px) 88vw, 440px"
    alt = {
        "th": "โต๊ะไม้ในแสงเช้า มีสมุดเปิดอยู่ แก้วชา และหินก้อนเล็ก — ภาพแทนช่วงหยุดสั้น ๆ ก่อนตัดสินใจ",
        "en": "A wooden desk in morning light with an open notebook, a cup of tea and a small stone",
    }[lang]
    avif = ", ".join("%s %dw" % (rel(url, "assets/img/home-hero-%d.avif" % w), w)
                     for w in (480, 720, 960))
    webp = ", ".join("%s %dw" % (rel(url, "assets/img/home-hero-%d.webp" % w), w)
                     for w in (480, 720, 960))
    jpg = ", ".join("%s %dw" % (rel(url, "assets/img/home-hero-%d.jpg" % w), w)
                    for w in (480, 720, 960))
    return (
        '<figure class="hero-media">'
        '<picture>'
        '<source type="image/avif" srcset="%s" sizes="%s">'
        '<source type="image/webp" srcset="%s" sizes="%s">'
        '<img src="%s" srcset="%s" sizes="%s" width="960" height="1200" alt="%s" '
        'loading="eager" decoding="async">'
        '</picture>'
        "</figure>"
    ) % (avif, sizes, webp, sizes,
         rel(url, "assets/img/home-hero-720.jpg"), jpg, sizes, esc(alt))





def render_home(lang: str, posts: list, site: dict) -> str:
    t = UI[lang]
    s = site[lang]
    url = url_for(lang)
    home = load_page("home")
    prod = load_page("products")
    base = site["base_url"].rstrip("/")

    home_image = {"path": "assets/img/og-home-%s.jpg" % lang,
                  "width": 1200, "height": 630, "alt": s["tagline"]}
    # no image preload here: the cards sit below the fold while the hero text is
    # the LCP element, so preloading them only competes for bandwidth

    structured = [
        {"@type": "WebSite", "name": site["name"], "url": base + "/",
         "inLanguage": SCHEMA_LANG[lang], "description": s["tagline"]},
        {"@type": "Organization", "name": site["author"], "url": base + "/",
         "logo": {"@type": "ImageObject", "url": base + "/assets/brand/favicon-512.png",
                  "width": 512, "height": 512},
         "sameAs": [x["url"] for x in ((site.get("contact") or {}).get("social") or []) if x.get("url")]},
    ]

    structured.append({
        "@type": "FAQPage",
        "inLanguage": SCHEMA_LANG[lang],
        "mainEntity": [{"@type": "Question", "name": loc(f["q"], lang),
                        "acceptedAnswer": {"@type": "Answer", "text": loc(f["a"], lang)}}
                       for f in home["faq"]["items"]],
    })

    head = head_block(
        lang=lang, url=url, title=s["seo_title"], description=s["seo_description"],
        site=site, page_type="website",
        alternates={"th": url_for("th"), "en": url_for("en")},
        structured=structured, image=home_image,
    )

    problem_cards = "".join("""<article class="problem-card">
  <span class="problem-num">%02d</span>
  <h3>%s</h3>
  <p>%s</p>
</article>""" % (i + 1, esc(loc(c["title"], lang)), esc(loc(c["body"], lang)))
        for i, c in enumerate(home["problem"]["cards"]))

    questions = "".join("<li>%s</li>" % esc(loc(q, lang)) for q in home["tools"]["questions"])

    pillars = "".join("""<li class="pillar">
  <span class="pillar-num">%s</span>
  <h3>%s</h3>
  <p>%s</p>
</li>""" % (esc(p["num"]), esc(loc(p["title"], lang)), esc(loc(p["body"], lang)))
        for p in home["pillars"]["items"])

    # the insight cards sit far below the fold — never compete with the hero
    cards = "".join(post_card(p, lang, url, site)
                    for p in posts[:3])

    standards_title = esc(loc(home["quotes"]["standards_title"], lang))
    standards = "".join('<li><strong>%s</strong> %s</li>' % (
        esc(loc(item["title"], lang)), esc(loc(item["body"], lang)))
        for item in home["quotes"]["standards"])

    body = """<section class="hero-simple">
  <div class="hero-copy">
  <p class="kicker">%(eyebrow)s</p>
  <h1>%(h1)s</h1>
  <p class="hero-lede">%(text)s</p>
  <div class="hero-actions">
    <a class="btn" href="#tools">%(cta1)s</a>
    <a class="btn ghost" href="%(products)s">%(cta2)s</a>
  </div>
  </div>
  %(art)s
</section>

<section class="section">
  <div class="section-head"><h2>%(problem_title)s</h2></div>
  <p class="section-lede">%(problem_lede)s</p>
  <div class="grid three">%(problem_cards)s</div>
</section>

<section class="section" id="tools">
  <div class="section-head"><h2>%(tools_title)s</h2></div>
  <p class="section-lede">%(tools_lede)s</p>
  <div class="tools">
    %(timer)s
    <div class="checklist">
      <h3>%(check_title)s</h3>
      <ul>%(questions)s</ul>
      <button class="btn ghost" type="button" data-open="mindset">%(mindset)s</button>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head"><h2>%(pillars_title)s</h2></div>
  <p class="section-lede">%(pillars_lede)s</p>
  <ol class="pillars">%(pillars)s</ol>
</section>

<section class="section">
  <div class="product-split">
    <div class="product-visual">%(cover)s</div>
    <div class="product-copy">
      <p class="badge">%(badge)s</p>
      <h2>%(book_title)s</h2>
      <p class="section-lede">%(book_sub)s</p>
      <ul class="bullets">%(bullets)s</ul>
      <a class="btn" href="#newsletter">%(buy)s</a>
      <p class="offer-alt"><a href="%(sample)s">%(sample_link)s</a></p>
    </div>
  </div>
</section>

<section class="section band">
  <div class="section-head"><h2>%(fit_title)s</h2></div>
  <div class="fit-grid">
    <div class="fit-col fit-yes">
      <h3>%(fit_for_title)s</h3>
      <ul>%(fit_for)s</ul>
    </div>
    <div class="fit-col fit-no">
      <h3>%(fit_not_title)s</h3>
      <ul>%(fit_not)s</ul>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head"><h2>%(insights_title)s</h2><a class="more" href="%(articles)s">%(view_all)s →</a></div>
  <p class="section-lede">%(insights_lede)s</p>
  <div class="grid">%(cards)s</div>
</section>

<section class="section">
  <aside class="author-box">
    <img src="%(author_icon)s" alt="" width="56" height="56" loading="lazy">
    <div>
      <p class="author-label">%(author_label)s</p>
      <p class="author-name"><a href="%(author_url)s">%(author_name)s</a></p>
      <p class="author-bio">%(author_bio_home)s <a href="%(author_url)s">%(author_link)s →</a></p>
    </div>
  </aside>
</section>

<section class="section">
  <div class="quote-grid">
    <figure class="stoic-quote">
      <blockquote>%(quote)s</blockquote>
      <figcaption>— %(quote_author)s</figcaption>
    </figure>
    <div class="standards">
      <h2>%(standards_title)s</h2>
      <ul>%(standards)s</ul>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head"><h2>%(faq_title)s</h2></div>
  <div class="faq-list">%(faq_items)s</div>
</section>

%(newsletter)s
""" % {
        "eyebrow": esc(loc(home["hero"]["eyebrow"], lang)),
        "h1": esc(s["hero_title"]),
        "text": esc(s["hero_text"]),
        "cta1": esc(loc(home["hero"]["cta1"], lang)),
        "cta2": esc(loc(home["hero"]["cta2"], lang)),
        "products": esc(rel(url, page_url(lang, "products"))),
        "articles": esc(rel(url, page_url(lang, "articles"))),
        "breath": esc(t["breath_hint"]),
        "unit": esc(t["unit"]),
        "art": hero_art(url, lang),
        "stat_parts": esc(t["stat_parts"]),
        "stat_chapters": esc(t["stat_chapters"]),
        "stat_price": esc(t["stat_price"]),
        "problem_title": esc(loc(home["problem"]["title"], lang)),
        "problem_lede": esc(loc(home["problem"]["lede"], lang)),
        "problem_cards": problem_cards,
        "tools_title": esc(loc(home["tools"]["title"], lang)),
        "tools_lede": esc(loc(home["tools"]["lede"], lang)),
        "timer": timer_widget(lang),
        "check_title": esc(t["check_title"]),
        "questions": questions,
        "mindset": esc(loc(home["tools"]["mindset"], lang)),
        "pillars_title": esc(loc(home["pillars"]["title"], lang)),
        "pillars_lede": esc(loc(home["pillars"]["lede"], lang)),
        "pillars": pillars,
        "cover": product_visual(lang, url, prod),
        "badge": esc(t["instant"]),
        "book_title": esc(loc(prod["title"], lang)),
        "book_sub": esc(loc(prod["subtitle"], lang)),
        "bullets": "".join("<li>%s</li>" % esc(loc(b, lang)) for b in prod["bullets"]),
        "price": esc(money(prod)),
        "badge": esc(t["offer_badge"]),
        "bullets": "".join("<li>%s</li>" % esc(t["offer_%d" % i]) for i in (1, 2, 3)),
        "buy": esc(t["offer_cta"]),
        "author_icon": esc(rel(url, "assets/brand/icon-day-1024.png")),
        "author_label": esc(t["written_by"]),
        "author_url": esc(rel(url, page_url(lang, "author"))),
        "author_name": esc(t["author_name"]),
        "author_bio_home": esc(t["home_bio"]),
        "author_link": esc(t["author_link"]),
        "sample": esc(rel(url, page_url(lang, "sample"))),
        "sample_link": esc(t["offer_sample"]),
        "fit_title": esc(loc(home["fit"]["title"], lang)),
        "fit_for_title": esc(loc(home["fit"]["for_title"], lang)),
        "fit_for": "".join("<li>%s</li>" % esc(loc(x, lang)) for x in home["fit"]["for_items"]),
        "fit_not_title": esc(loc(home["fit"]["not_title"], lang)),
        "fit_not": "".join("<li>%s</li>" % esc(loc(x, lang)) for x in home["fit"]["not_items"]),
        "faq_title": esc(loc(home["faq"]["title"], lang)),
        "faq_items": "".join(
            '<details class="faq-item"><summary>%s</summary><div class="faq-a"><p>%s</p></div></details>'
            % (esc(loc(f["q"], lang)), esc(loc(f["a"], lang)))
            for f in home["faq"]["items"]),
        "insights_title": esc(loc(home["insights"]["title"], lang)),
        "insights_lede": esc(loc(home["insights"]["lede"], lang)),
        "view_all": esc(t["view_all"]),
        "cards": cards,
        "quote": esc(loc(home["quotes"]["quote"], lang)),
        "quote_author": esc(home["quotes"]["author"]),
        "standards_title": standards_title,
        "standards": standards,
        "newsletter": newsletter_block(lang, loc(home["final"]["title"], lang),
                                       loc(home["final"]["body"], lang)),
    }

    return page_shell(lang=lang, url=url, head=head, body=body, site=site,
                      other_url=rel(url, url_for(OTHER[lang])), active="home")


# --------------------------------------------------------------------------
# articles
# --------------------------------------------------------------------------

def render_articles(lang: str, posts: list, site: dict) -> str:
    t = UI[lang]
    s = site[lang]
    data = load_page("articles")
    url = page_url(lang, "articles")

    featured = posts[0] if posts else None
    rest = posts[1:]

    featured_html = ""
    if featured:
        c = featured[lang]
        has_media = bool(featured.get("image"))
        featured_html = """<article class="featured%(cls)s">
  %(media_block)s
  <div class="featured-copy">
    <p class="badge">%(pick)s</p>
    <h3><a href="%(link)s">%(title)s</a></h3>
    <p>%(excerpt)s</p>
    <p class="meta-line">%(date)s · %(read)s</p>
    <a class="btn" href="%(link)s">%(read_more)s</a>
  </div>
</article>""" % {
            "cls": "" if has_media else " no-media",
            "link": esc(rel(url, url_for(lang, featured["slug"]))),
            "media_block": (
                '<a class="featured-media" href="%s">%s</a>'
                % (esc(rel(url, url_for(lang, featured["slug"]))),
                   picture(featured["slug"], loc(featured.get("image", {}).get("alt"), lang),
                           CARD_SIZES, url, eager=True, priority=True))
                if has_media else ""),
            "pick": esc(t["editors_pick"]),
            "title": esc(c["title"]),
            "excerpt": esc(c.get("excerpt", "")),
            "date": esc(fmt_date(featured["date"], lang)),
            "read": esc(UI[lang]["min_read"].format(n=reading_time(featured, lang))),
            "read_more": esc(t["read_article"]),
        }

    cards = "".join(post_card(p, lang, url, site, eager=(i == 0), priority=(i == 0))
                    for i, p in enumerate(rest))

    by_tag: dict = {}
    for p in posts:
        for tag in p.get("tags") or []:
            by_tag.setdefault(tag, []).append(p)

    def track_html(item: dict) -> str:
        tag = item.get("tag") or ""
        group = by_tag.get(tag, [])
        minutes = sum(reading_time(x, lang) for x in group)
        meta = ("%s · %s" % (t["articles_n"].format(n=len(group)),
                             t["min_read"].format(n=minutes))
                if group else loc(item["meta"], lang))
        return """<a class="track" href="%(href)s" data-track="%(tag)s">
  <h3>%(title)s</h3>
  <p class="track-meta">%(meta)s</p>
  <p>%(body)s</p>
  <span class="track-cta">%(cta)s <span aria-hidden="true">→</span></span>
</a>""" % {
            # tracks live on this page only — keep the query local
            "href": esc("?tag=" + tag),
            "tag": esc(tag),
            "title": esc(loc(item["title"], lang)),
            "meta": esc(meta),
            "body": esc(loc(item["body"], lang)),
            "cta": esc(t["track_cta"]),
        }

    tracks = "".join(track_html(item) for item in data["tracks"])

    items = [{"@type": "ListItem", "position": i + 1,
              "url": site["base_url"].rstrip("/") + "/" + url_for(lang, p["slug"]),
              "name": p[lang]["title"]} for i, p in enumerate(posts)]

    first = next((p for p in posts if p.get("image")), None)
    preload = ""
    if first:
        preload = ('<link rel="preload" as="image" type="image/avif" '
                   'imagesrcset="%s" imagesizes="%s">\n'
                   % (esc(srcset(first["slug"], url, "avif")), esc(CARD_SIZES)))

    body = """<section class="page-head article-head">
  <h1>%(title)s</h1>
  <p class="lede">%(lede)s</p>
  <div class="search">
    <label class="sr-only" for="article-search">%(search_label)s</label>
    <input id="article-search" type="search" data-search placeholder="%(search)s">
    <p class="search-count" data-search-count></p>
  </div>
  <p class="popular">%(popular)s %(tags)s</p>
</section>
%(chips)s
%(featured)s
<section class="section">
  <div class="section-head"><h2>%(latest)s</h2></div>
  <div class="grid" data-grid>%(cards)s</div>
  <p class="empty" data-empty hidden>%(empty)s</p>
</section>
<section class="section">
  <div class="section-head"><h2>%(tracks_title)s</h2></div>
  <div class="grid three">%(tracks)s</div>
</section>
<section class="breather">
  <div>
    <h2>%(breather_title)s</h2>
    <p>%(breather_body)s</p>
  </div>
  <button class="btn" type="button" data-open="timer">%(breather_cta)s</button>
</section>
%(newsletter)s
""" % {
        "title": esc(loc(data["hero"]["title"], lang)),
        "lede": esc(loc(data["hero"]["lede"], lang)),
        "search_label": esc(t["search"]),
        "search": esc(loc(data["hero"]["search"], lang)),
        "popular": esc(loc(data["hero"]["popular"], lang)),
        "tags": "".join('<span class="tag">%s</span>' % esc(x) for x in data["hero"]["tags"]),
        "chips": chips_html(lang, posts, site),
        "featured": featured_html,
        "latest": esc(t["latest_articles"]),
        "cards": cards,
        "empty": esc(t["no_results"]),
        "tracks_title": esc(loc(data["tracks_title"], lang)),
        "tracks": tracks,
        "breather_title": esc(loc(data["breather"]["title"], lang)),
        "breather_body": esc(loc(data["breather"]["body"], lang)),
        "breather_cta": esc(loc(data["breather"]["cta"], lang)),
        "newsletter": newsletter_block(lang, loc(data["newsletter"]["title"], lang),
                                       loc(data["newsletter"]["body"], lang), compact=True),
    }

    base = site["base_url"].rstrip("/")
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t["nav_home"],
         "item": base + "/" + url_for(lang)},
        {"@type": "ListItem", "position": 2, "name": t["nav_articles"],
         "item": base + "/" + url},
    ]}
    og_image = None
    if featured and featured.get("image"):
        og_image = {"path": "assets/img/%s-og.jpg" % featured["slug"],
                    "width": 1200, "height": 630,
                    "alt": (featured["image"].get("alt") or {}).get(lang, featured[lang]["title"])}

    return page_shell_simple(
        lang=lang, name="articles", site=site, title=t["nav_articles"],
        body_html=body, schema_type="CollectionPage",
        extra_structured=[{"@type": "ItemList", "itemListElement": items}, crumbs],
        preload=preload, image=og_image,
    )


# --------------------------------------------------------------------------
# products page
# --------------------------------------------------------------------------

def render_products(lang: str, posts: list, site: dict) -> str:
    t = UI[lang]
    s = site[lang]
    p = load_page("products")
    url = page_url(lang, "products")

    problem_cards = "".join("""<article class="problem-card">
  <h3>%s</h3>
  <p>%s</p>
</article>""" % (esc(loc(c["title"], lang)), esc(loc(c["body"], lang)))
        for c in p["problem_cards"])

    parts = "".join("""<details class="part"%(open)s>
  <summary><span class="part-num">%(num)s</span><span class="part-title">%(title)s</span><span class="part-ch">%(chapters)s</span></summary>
  <div class="part-body">
    <p>%(body)s</p>
    <ol class="chapter-list">%(chapter_list)s</ol>
    <p class="outcome"><strong>%(outcome_label)s</strong> %(outcome)s</p>
  </div>
</details>""" % {
        "open": " open" if i == 0 else "",
        "num": esc(part["num"]),
        "title": esc(loc(part["title"], lang)),
        "chapters": esc(loc(part["chapters"], lang)),
        "body": esc(loc(part["body"], lang)),
        "chapter_list": "".join(
            '<li><span class="ch-num">%s</span>%s</li>' % (esc(c["n"]), esc(c[lang]))
            for c in part.get("chapter_list") or []),
        "outcome_label": esc(t["what_you_get"]),
        "outcome": esc(loc(part["outcome"], lang)),
    } for i, part in enumerate(p["parts"]))

    bonuses = "".join("""<article class="bonus">
  <p class="badge">%(free)s</p>
  <h3>%(title)s</h3>
  <p class="value">%(value)s</p>
  <p>%(body)s</p>
</article>""" % {
        "free": esc(t["free_bonus"]),
        "title": esc(loc(item["title"], lang)),
        "value": esc(t["value"] % item["value"]),
        "body": esc(loc(item["body"], lang)),
    } for item in p["bonuses"])

    faqs = "".join("""<details class="faq-item">
  <summary>%s</summary>
  <div class="faq-a"><p>%s</p></div>
</details>""" % (esc(loc(f["q"], lang)), esc(loc(f["a"], lang))) for f in p["faqs"])

    compare = "".join("""<div class="compare-col %(cls)s">
  <h3>%(title)s</h3>
  <ul>%(items)s</ul>
</div>""" % {
        "cls": cls,
        "title": esc(loc(side["title"], lang)),
        "items": "".join("<li>%s</li>" % esc(loc(i, lang)) for i in side["items"]),
    } for cls, side in (("bad", p["compare"]["a"]), ("good", p["compare"]["b"])))

    structured = [{
        "@type": "Product",
        "name": loc(p["title"], lang),
        "description": loc(p["subtitle"], lang),
        "brand": {"@type": "Brand", "name": site["name"]},
        "offers": {"@type": "Offer", "price": str(p["price"]),
                   "priceCurrency": p.get("currency", "THB"),
                   "availability": "https://schema.org/PreOrder",
                   "url": site["base_url"].rstrip("/") + "/" + url},
    }, {
        "@type": "FAQPage",
        "inLanguage": SCHEMA_LANG[lang],
        "mainEntity": [{"@type": "Question", "name": loc(f["q"], lang),
                        "acceptedAnswer": {"@type": "Answer", "text": loc(f["a"], lang)}}
                       for f in p["faqs"]],
    }]
    structured[0]["image"] = (site["base_url"].rstrip("/")
                              + "/assets/img/og-products-%s.jpg" % lang)

    structured.append({
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": t["nav_home"],
             "item": site["base_url"].rstrip("/") + "/" + url_for(lang)},
            {"@type": "ListItem", "position": 2, "name": t["nav_products"],
             "item": site["base_url"].rstrip("/") + "/" + url},
        ],
    })

    related_cards = "".join(post_card(x, lang, url, site) for x in posts[:3])

    body = """<section class="product-hero">
  <div class="product-copy">
    <p class="prelaunch">%(prelaunch_note)s</p>
    <p class="badge">%(badge)s</p>
    <h1>%(h1)s</h1>
    <p class="lede">%(sub)s</p>
    <ul class="bullets">%(bullets)s</ul>
    <div class="hero-actions">
      <a class="btn" href="%(sample)s">%(prelaunch_cta)s</a>
      <a class="btn ghost" href="%(checklist)s">%(cta2)s</a>
    </div>
    <p class="checkout-hint">%(checkout_hint)s</p>
    <a class="hero-sub-link" href="#curriculum">%(see_toc)s ↓</a>
  </div>
  <div class="product-visual">%(cover)s</div>
</section>

<section class="section">
  <div class="section-head"><h2>%(problem_title)s</h2></div>
  <div class="grid two">%(problem_cards)s</div>
</section>

<section class="section" id="curriculum">
  <div class="section-head"><h2>%(curriculum_title)s</h2></div>
  <div class="parts">%(parts)s</div>
</section>

<section class="section pricing-box">
  <h2>%(status_title)s</h2>
  <a class="btn" href="%(sample)s">%(prelaunch_cta)s</a>
  <p class="checkout-hint">%(prelaunch_note)s</p>
  <p class="pricing-sample"><a href="%(sample)s">%(read_sample)s →</a> · <a href="%(checklist)s">%(checklist_label)s →</a></p>
  <div class="faq-list">%(faqs)s</div>
</section>

<section class="section">
  <div class="section-head"><h2>%(related_title)s</h2><a class="more" href="%(articles)s">%(view_all)s →</a></div>
  <p class="section-lede">%(related_lede)s</p>
  <div class="grid">%(related_cards)s</div>
</section>
""" % {
        "badge": esc(t["instant"]),
        "h1": esc(loc(p["title"], lang)),
        "sub": esc(loc(p["subtitle"], lang)),
        "bullets": "".join("<li>%s</li>" % esc(loc(b, lang)) for b in p["bullets"]),
        "price": esc(money(p)),
        "price_row": price_row_html(p),
        "price_row_big": price_row_html(p, big=True),
        "checkout_hint": esc(t["checkout_hint"]),
        "prelaunch_note": esc(t["prelaunch_note"]),
        "prelaunch_cta": esc(t["prelaunch_cta"]),
        "cta": esc(loc(p["cta"], lang)),
        "cta2": esc(loc(p["cta2"], lang)),
        "cover": product_visual(lang, url, p, eager=True),
        "problem_title": esc(loc(p["problem_title"], lang)),
        "problem_cards": problem_cards,
        "curriculum_title": esc(loc(p["curriculum_title"], lang)),
        "parts": parts,
        "bonus_title": esc(loc(p["bonus_title"], lang)),
        "bonuses": bonuses,
        "status_title": esc(t["status_title"]),
        "includes": "".join("<li>%s</li>" % esc(loc(i, lang)) for i in p["includes"]),
        "guarantee": esc(loc(p["guarantee"], lang)),
        "faqs": faqs,
        "compare_title": esc(loc(p["compare_title"], lang)),
        "compare": compare,
        "related_title": esc(t["related_title"]),
        "related_lede": esc(t["related_lede"]),
        "related_cards": related_cards,
        "articles": esc(rel(url, page_url(lang, "articles"))),
        "view_all": esc(t["view_all"]),
        "sample": esc(rel(url, page_url(lang, "sample"))),
        "checklist": esc(rel(url, page_url(lang, "checklist"))),
        "checklist_label": esc(t["nav_checklist"]),
        "see_toc": esc(t["see_toc"]),
        "read_sample": esc(t["read_sample"]),
    }

    base = site["base_url"].rstrip("/")
    head = head_block(
        lang=lang, url=url, title=s["products_seo_title"],
        description=s["products_seo_description"], site=site, page_type="product",
        alternates={"th": page_url("th", "products"), "en": page_url("en", "products")},
        structured=structured,
        image={"path": "assets/img/og-products-%s.jpg" % lang, "width": 1200, "height": 630,
               "alt": loc(p["title"], lang)},
    )
    shell = page_shell(lang=lang, url=url, head=head, body=body, site=site,
                       other_url=rel(url, page_url(OTHER[lang], "products")), active="products")
    return shell


# --------------------------------------------------------------------------
# contact
# --------------------------------------------------------------------------

def render_contact(lang: str, site: dict) -> str:
    t = UI[lang]
    s = site[lang]
    data = load_page("contact")
    contact = site.get("contact") or {}
    email = contact.get("email", "")
    f = data["form"]

    topics = "".join('<option value="%d">%s</option>' % (i + 1, esc(loc(x, lang)))
                     for i, x in enumerate(f["topics"]))

    socials = ""
    for item in contact.get("social") or []:
        inner = ('<span class="social-name">%s</span><span class="social-handle">%s</span>'
                 % (esc(item.get("label", "")), esc(item.get("handle") or "")))
        if item.get("url"):
            socials += ('<a class="social-card" href="%s" rel="noopener" target="_blank">%s</a>'
                        % (esc(item["url"]), inner))
        else:
            socials += '<div class="social-card is-static">%s</div>' % inner

    faqs = "".join("""<details class="faq-item">
  <summary>%s</summary>
  <div class="faq-a"><p>%s</p></div>
</details>""" % (esc(loc(item["q"], lang)), esc(loc(item["a"], lang)))
        for item in data["faqs"])

    body = """<section class="page-head narrow">
  <h1>%(title)s</h1>
  <p class="lede">%(lede)s</p>
</section>

<section class="section contact-layout">
  <form class="contact-form" data-contact novalidate>
    <h2>%(form_title)s</h2>
    <div class="field">
      <label for="cf-name">%(name)s</label>
      <input id="cf-name" name="name" type="text" required>
    </div>
    <div class="field">
      <label for="cf-email">%(email_label)s</label>
      <input id="cf-email" name="email" type="email" required>
    </div>
    <div class="field">
      <label for="cf-topic">%(topic)s</label>
      <select id="cf-topic" name="topic">%(topics)s</select>
    </div>
    <div class="field">
      <label for="cf-message">%(message)s</label>
      <textarea id="cf-message" name="message" rows="5" required></textarea>
    </div>
    <button class="btn" type="submit">%(submit)s</button>
    <p class="form-note">%(mock_note)s</p>
    <p class="form-success" hidden>%(success)s</p>
  </form>

  <aside class="contact-side">
    <h2>%(social_title)s</h2>
    <div class="social-grid">%(socials)s</div>
    <p class="contact-note"><a href="mailto:%(mail)s">%(mail)s</a></p>
  </aside>
</section>

<section class="section">
  <div class="section-head"><h2>%(faq_title)s</h2></div>
  <div class="faq-list">%(faqs)s</div>
</section>

<section class="section letter-box">
  <h2>%(hours_title)s</h2>
  <ul>%(hours)s</ul>
  <p>%(hours_note)s</p>
  <blockquote>%(quote)s</blockquote>
</section>
""" % {
        "title": esc(loc(data["hero"]["title"], lang)),
        "lede": esc(loc(data["hero"]["lede"], lang)),
        "form_title": esc(loc(f["title"], lang)),
        "name": esc(loc(f["name"], lang)),
        "email_label": esc(loc(f["email"], lang)),
        "topic": esc(loc(f["topic"], lang)),
        "topics": topics,
        "message": esc(loc(f["message"], lang)),
        "submit": esc(loc(f["submit"], lang)),
        "mock_note": esc(loc(f["mock_note"], lang)),
        "success": esc(loc(f["success"], lang)),
        "social_title": esc(loc(data["social_title"], lang)),
        "socials": socials,
        "mail": esc(email),
        "faq_title": esc(loc(data["faq_title"], lang)),
        "faqs": faqs,
        "hours_title": esc(loc(data["hours_title"], lang)),
        "hours": "".join("<li>%s</li>" % esc(loc(x, lang)) for x in data["hours"]),
        "hours_note": esc(loc(data["hours_note"], lang)),
        "quote": esc(loc(data["quote"], lang)),
    }

    return page_shell_simple(
        lang=lang, name="contact", site=site, title=t["contact_title"],
        body_html=body, schema_type="ContactPage",
        extra_structured=[breadcrumb(lang, site, "contact", t["contact_title"])],
        image={"path": "assets/img/og-contact-%s.jpg" % lang, "width": 1200, "height": 630,
               "alt": loc(data["hero"]["title"], lang)},
    )

# --------------------------------------------------------------------------
# shared shell for simple pages + global modals
# --------------------------------------------------------------------------

def page_shell_simple(*, lang: str, name: str, site: dict, title: str,
                      body_html: str, schema_type: str = "WebPage",
                      extra_structured: list | None = None,
                      preload: str = "", image: dict | None = None) -> str:
    url = page_url(lang, name)
    base = site["base_url"].rstrip("/")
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

    return page_shell(lang=lang, url=url, head=head, body=body_html, site=site,
                      other_url=rel(url, page_url(OTHER[lang], name)), active=name)


def modals_html(lang: str) -> str:
    t = UI[lang]
    rows = "".join(
        '<label class="ms-row"><span>%s</span>'
        '<input type="range" min="1" max="5" value="3" data-ms></label>' % esc(x)
        for x in t["mindset_items"]
    )
    return """<dialog class="modal" id="timerModal">
  <form method="dialog" class="modal-inner">
    <button class="modal-close" value="close" aria-label="%(close)s">×</button>
    <h2>%(timer_title)s</h2>
    <div class="timer big" data-timer>
      <svg class="ring" viewBox="0 0 120 120" aria-hidden="true">
        <circle class="ring-bg" cx="60" cy="60" r="54"></circle>
        <circle class="ring-fg" cx="60" cy="60" r="54"></circle>
      </svg>
      <span class="timer-num" data-timer-num>10</span>
    </div>
    <p class="modal-lede">%(timer_hint)s</p>
    <button class="btn" type="button" data-timer-start>%(timer_start)s</button>
  </form>
</dialog>

<dialog class="modal" id="mindsetModal">
  <form method="dialog" class="modal-inner">
    <button class="modal-close" value="close" aria-label="%(close)s">×</button>
    <h2>%(ms_title)s</h2>
    <p class="modal-lede">%(ms_lede)s</p>
    <div class="ms-rows">%(rows)s</div>
    <button class="btn" type="button" data-ms-run>%(ms_run)s</button>
    <div class="ms-result" data-ms-result hidden>
      <p class="ms-score" data-ms-score></p>
      <p class="ms-advice" data-ms-advice></p>
    </div>
  </form>
</dialog>

<dialog class="modal" id="checkoutModal">
  <form method="dialog" class="modal-inner">
    <button class="modal-close" value="close" aria-label="%(close)s">×</button>
    <h2>%(checkout_title)s</h2>
    <p class="modal-lede">%(checkout_note)s</p>
    <div class="checkout-options">
      <span class="pay-chip">PromptPay QR</span>
      <span class="pay-chip">Visa</span>
      <span class="pay-chip">Mastercard</span>
      <span class="pay-chip">Stripe</span>
    </div>
    <button class="btn" value="close">%(close)s</button>
  </form>
</dialog>""" % {
        "close": esc(t["close"]),
        "timer_title": esc(t["timer_title"]),
        "timer_hint": esc(t["timer_hint"]),
        "timer_start": esc(t["timer_start"]),
        "ms_title": esc(t["ms_title"]),
        "ms_lede": esc(t["ms_lede"]),
        "rows": rows,
        "ms_run": esc(t["ms_run"]),
        "checkout_title": esc(t["checkout_title"]),
        "checkout_note": esc(t["checkout_note"]),
    }


def render_legal(lang: str, name: str, site: dict) -> str:
    data = load_page(name)
    url = page_url(lang, name)
    title = data["title"][lang]
    body_html, heads = prepare_body((data[lang].get("body") or ""), lang, url, {})
    toc = render_toc(heads, lang)
    lede = data[lang].get("lede", "")
    body = ('<header class="page-head"><h1>%s</h1>%s</header>'
            '<section class="section">%s<div class="prose legal">%s</div></section>'
            % (esc(title),
               '<p class="lede">%s</p>' % esc(lede) if lede else "",
               toc, body_html))
    base = site["base_url"].rstrip("/")
    head = head_block(
        lang=lang, url=url,
        title=data["seo"][lang]["title"],
        description=data["seo"][lang]["description"],
        site=site, page_type="website",
        alternates={"th": page_url("th", name), "en": page_url("en", name)},
        structured=[{
            "@type": "WebPage", "name": title, "url": base + "/" + url,
            "inLanguage": SCHEMA_LANG[lang],
            "description": data["seo"][lang]["description"],
            "isPartOf": {"@type": "WebSite", "url": base + "/", "name": site["name"]},
        }, breadcrumb(lang, site, name, title)],
        image={"path": "assets/img/og-%s-%s.jpg" % (name, lang),
               "width": 1200, "height": 630, "alt": title},
    )
    return page_shell(lang=lang, url=url, head=head, body=body, site=site,
                      other_url=rel(url, page_url(OTHER[lang], name)), active="")


def render_404(site: dict) -> str:
    """Branded not-found page. GitHub Pages serves this for every unknown path."""
    base = site["base_url"].rstrip("/")
    year = date.today().year
    css = inlined_css("")
    t = UI["th"]
    return """<!doctype html>
<html lang="th" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ไม่พบหน้านี้ — %(name)s</title>
<meta name="robots" content="noindex, follow">
<meta name="theme-color" content="#fdfbf7">
<link rel="icon" href="%(base)s/favicon.ico">
<link rel="icon" type="image/svg+xml" href="%(base)s/assets/brand/favicon.svg">
<script>try{var t=localStorage.getItem("bl-theme")||(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light");document.documentElement.dataset.theme=t}catch(e){}</script>
<style>%(css)s</style>
<style>
body.nf-page{min-height:100vh;display:flex;flex-direction:column}
body.nf-page main{flex:1 0 auto;display:flex;align-items:center}
.nf-bar{display:flex;align-items:center;justify-content:space-between;gap:16px;height:64px}
.nf-bar .brand{order:1}
.nf-bar .actions{order:2;margin-left:auto}
.nf{max-width:660px;margin:0 auto;padding:clamp(52px,9vw,104px) 0 clamp(60px,10vw,120px);text-align:center}
.nf-code{margin:0 0 10px;font-family:var(--serif);font-weight:700;font-size:1rem;letter-spacing:.24em;color:var(--accent)}
.nf h1{margin:0 0 .4em;font-size:clamp(1.85rem,4.6vw,2.8rem)}
.nf .lede{margin:0 auto 28px;max-width:44ch}
.nf .hero-actions{justify-content:center;flex-wrap:wrap}
.nf-hint{margin:26px 0 0;font-size:.86rem;color:var(--muted)}
.nf-hint a{color:var(--accent-ink)}
</style>
</head>
<body class="nf-page">
<header class="topbar">
  <div class="wrap nf-bar">
    <a class="brand" href="%(base)s/" aria-label="%(name)s">
      <img class="logo logo-day" src="%(base)s/assets/brand/logo-day.svg" alt="%(name)s" width="880" height="160">
      <img class="logo logo-dark" src="%(base)s/assets/brand/logo-dark.svg" alt="%(name)s" width="880" height="160">
    </a>
    <div class="actions">
      <a class="pill" href="%(base)s/en/" hreflang="en" lang="en" data-en-href="%(base)s/" data-en="TH">EN</a>
    </div>
  </div>
</header>
<main id="main" class="wrap">
  <section class="nf">
    <p class="nf-code">404</p>
    <h1 data-en="Page not found">ไม่พบหน้านี้</h1>
    <p class="lede" data-en="This link may be old, moved, or mistyped. Start again from one of these pages.">ลิงก์นี้อาจเก่า ถูกย้าย หรือพิมพ์ผิด — กลับไปเริ่มจากหน้าที่มีอยู่จริงได้เลย</p>
    <div class="hero-actions">
      <a class="btn" href="%(base)s/" data-en-href="%(base)s/en/" data-en="Home">หน้าแรก</a>
      <a class="btn ghost" href="%(base)s/articles/" data-en-href="%(base)s/en/articles/" data-en="Articles">อ่านบทความ</a>
      <a class="btn ghost" href="%(base)s/products/" data-en-href="%(base)s/en/products/" data-en="The manual">ดูคู่มือ ฿490</a>
    </div>
    <p class="nf-hint" data-en="Looking for something specific? <a href=&quot;%(base)s/en/contact/&quot;>Tell us</a> and we will point you to it.">หาสิ่งที่ต้องการไม่เจอ? <a href="%(base)s/contact/">บอกเราได้</a> แล้วเราชี้ทางให้</p>
  </section>
</main>
<footer class="footer">
  <div class="wrap footer-bottom">
    <div class="footer-legal-row">
      <p>© %(year)s %(name)s</p>
      <nav class="legal-links" aria-label="Legal">
        <a href="%(base)s/privacy/" data-en-href="%(base)s/en/privacy/" data-en="Privacy policy">นโยบายความเป็นส่วนตัว</a>
        <a href="%(base)s/terms/" data-en-href="%(base)s/en/terms/" data-en="Terms of service">ข้อกำหนดการใช้บริการ</a>
      </nav>
    </div>
  </div>
</footer>
<script>
(function () {
  if (location.pathname.indexOf("/en/") === -1) return;
  document.documentElement.lang = "en";
  document.title = "Page not found — %(name)s";
  var nodes = document.querySelectorAll("[data-en]");
  for (var i = 0; i < nodes.length; i++) {
    var el = nodes[i];
    el.innerHTML = el.getAttribute("data-en");
  }
  var links = document.querySelectorAll("[data-en-href]");
  for (var j = 0; j < links.length; j++) {
    links[j].setAttribute("href", links[j].getAttribute("data-en-href"));
  }
})();
</script>
</body>
</html>
""" % {"base": base, "name": esc(site["name"]), "css": css, "year": year}


def render_author(lang: str, site: dict) -> str:
    data = load_page("author")
    url = page_url(lang, "author")
    t = UI[lang]
    title = data["title"][lang]
    body_html, heads = prepare_body((data[lang].get("body") or ""), lang, url, {})
    toc = render_toc(heads, lang)
    base = site["base_url"].rstrip("/")
    card = ('<div class="author-card">'
            '<img class="author-mark" src="%s" alt="" width="88" height="88" loading="lazy">'
            '<div class="author-card-body">'
            '<p class="author-label">%s</p>'
            '<h2 class="author-name">%s</h2>'
            '<p class="author-role">%s</p>'
            '<p class="author-facts">%s</p>'
            '</div></div>'
            % (esc(rel(url, "assets/brand/icon-day-1024.png")), esc(t["written_by"]),
               esc(t["author_name"]), esc(t["author_role"]), esc(t["author_bio"])))
    lede = data[lang].get("lede", "")
    body = ('<header class="page-head"><h1>%s</h1>%s</header>'
            '<section class="section"><div class="author-wrap">%s%s'
            '<div class="prose">%s</div></div></section>'
            % (esc(title), '<p class="lede">%s</p>' % esc(lede) if lede else "",
               card, toc, body_html))
    pid = person_id(site)
    head = head_block(
        lang=lang, url=url,
        title=data["seo"][lang]["title"],
        description=data["seo"][lang]["description"],
        site=site, page_type="profile",
        alternates={"th": page_url("th", "author"), "en": page_url("en", "author")},
        structured=[{
            "@type": "Person",
            "@id": pid,
            "name": t["author_name"],
            "jobTitle": t["author_role"],
            "description": t["author_bio"],
            "url": base + "/" + url,
            "knowsAbout": ["Trading Psychology", "Behavioural Finance",
                           "Risk Management", "Trading Discipline"],
        }, {
            "@type": "ProfilePage",
            "name": title,
            "url": base + "/" + url,
            "inLanguage": SCHEMA_LANG[lang],
            "mainEntity": {"@id": pid},
            "isPartOf": {"@type": "WebSite", "url": base + "/", "name": site["name"]},
        }, breadcrumb(lang, site, "author", title)],
        image={"path": "assets/img/og-about-%s.jpg" % lang,
               "width": 1200, "height": 630, "alt": title},
    )
    return page_shell(lang=lang, url=url, head=head, body=body, site=site,
                      other_url=rel(url, page_url(OTHER[lang], "author")), active="")


def render_checklist(lang: str, site: dict) -> str:
    data = load_page("checklist")
    url = page_url(lang, "checklist")
    title = data["title"][lang]
    body_html, heads = prepare_body((data[lang].get("body") or ""), lang, url, {})
    toc = render_toc(heads, lang)
    base = site["base_url"].rstrip("/")
    lede = data[lang].get("lede", "")
    body = ('<header class="page-head"><h1>%s</h1>%s</header>'
            '<section class="section"><div class="prose checklist-page">%s%s</div></section>'
            % (esc(title), '<p class="lede">%s</p>' % esc(lede) if lede else "", toc, body_html))
    head = head_block(
        lang=lang, url=url,
        title=data["seo"][lang]["title"],
        description=data["seo"][lang]["description"],
        site=site, page_type="website",
        alternates={"th": page_url("th", "checklist"), "en": page_url("en", "checklist")},
        structured=[{
            "@type": "WebPage", "name": title, "url": base + "/" + url,
            "inLanguage": SCHEMA_LANG[lang],
            "description": data["seo"][lang]["description"],
            "isPartOf": {"@type": "WebSite", "url": base + "/", "name": site["name"]},
        }, breadcrumb(lang, site, "checklist", title)],
        image={"path": "assets/img/og-about-%s.jpg" % lang,
               "width": 1200, "height": 630, "alt": title},
    )
    return page_shell(lang=lang, url=url, head=head, body=body, site=site,
                      other_url=rel(url, page_url(OTHER[lang], "checklist")), active="articles")


def render_sample(lang: str, site: dict) -> str:
    data = load_page("sample")
    product = load_page("products")
    t = UI[lang]
    url = page_url(lang, "sample")
    title = data["title"][lang]
    body_html, heads = prepare_body((data[lang].get("body") or ""), lang, url, {})
    toc = render_toc(heads, lang)
    lede = data[lang].get("lede", "")
    note = ""
    found = re.search(r'<p class="sample-note">.*?</p>', body_html, re.S)
    if found:
        note = found.group(0)
        body_html = body_html.replace(note, "", 1)
    cta = """<aside class="sample-cta">
  <p class="badge">%(badge)s</p>
  <h2>%(cta_title)s</h2>
  <p>%(cta_body)s</p>
  %(price_row)s
  <div class="hero-actions">
    <button class="btn" type="button" data-open="checkout">%(buy)s</button>
    <a class="btn ghost" href="%(products)s">%(more)s</a>
  </div>
</aside>""" % {
        "badge": esc(t["instant"]),
        "cta_title": esc(t["sample_cta_title"]),
        "cta_body": esc(t["sample_cta_body"]),
        "price": esc(money(product)),
        "price_row": price_row_html(product),
        "buy": esc(loc(product["cta"], lang)),
        "products": esc(rel(url, page_url(lang, "products"))),
        "more": esc(t["sample_more"]),
    }
    body = ('<header class="page-head"><h1>%s</h1>%s%s</header>'
            '<section class="section">%s<div class="prose legal">%s</div></section>'
            '<section class="section"><div class="sample-wrap">%s</div></section>'
            % (esc(title),
               '<p class="lede">%s</p>' % esc(lede) if lede else "",
               note, toc, body_html, cta))
    base = site["base_url"].rstrip("/")
    head = head_block(
        lang=lang, url=url,
        title=data["seo"][lang]["title"],
        description=data["seo"][lang]["description"],
        site=site, page_type="article",
        alternates={"th": page_url("th", "sample"), "en": page_url("en", "sample")},
        structured=[{
            "@type": "Article", "headline": title,
            "description": data["seo"][lang]["description"],
            "url": base + "/" + url,
            "inLanguage": SCHEMA_LANG[lang],
            "author": {"@type": "Organization", "name": site["author"]},
            "publisher": {"@type": "Organization", "name": site["author"]},
            "isPartOf": {"@type": "Book", "name": loc(product["title"], lang)},
        }, breadcrumb(lang, site, "sample", title)],
        image={"path": "assets/img/og-sample-%s.jpg" % lang,
               "width": 1200, "height": 630, "alt": title},
    )
    return page_shell(lang=lang, url=url, head=head, body=body, site=site,
                      other_url=rel(url, page_url(OTHER[lang], "sample")), active="products")


def render_about(lang: str, posts: list, by_slug: dict, site: dict) -> str:
    data = load_page("about")
    url = page_url(lang, "about")
    title = data["title"][lang]
    body_html, heads = prepare_body((data[lang].get("body") or ""), lang, url, by_slug)
    toc = render_toc(heads, lang)
    body = ('<header class="page-head"><h1>%s</h1>%s</header><section class="section">%s<div class="prose">%s</div></section>'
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
        }, breadcrumb(lang, site, "about", title)],
        image={"path": "assets/img/og-about-%s.jpg" % lang, "width": 1200, "height": 630,
               "alt": title},
    )
    return page_shell(lang=lang, url=url, head=head, body=body, site=site,
                      other_url=rel(url, page_url(OTHER[lang], "about")), active="about")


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
        # every language gets its own <url> entry so both versions can be indexed
        for path in (path_th, path_en):
            entries.append(
                "<url><loc>%s</loc>%s<lastmod>%s</lastmod><priority>%s</priority></url>"
                % (esc(base + "/" + path), alt, esc(lastmod), priority))

    newest = posts[0]["date"] if posts else "2026-01-01"

    add(url_for("th"), url_for("en"), newest, "1.0")
    for name in ("articles", "products", "about", "contact", "privacy", "terms"):
        add(page_url("th", name), page_url("en", name), newest, "0.7")
    add(page_url("th", "sample"), page_url("en", "sample"), newest, "0.6")
    add(page_url("th", "author"), page_url("en", "author"), newest, "0.5")
    add(page_url("th", "checklist"), page_url("en", "checklist"), newest, "0.6")
    for post in posts:
        lastmod = post.get("updated") or post["date"]
        add(url_for("th", post["slug"]), url_for("en", post["slug"]), lastmod, "0.8")

    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n%s\n</urlset>\n'
            % "\n".join(entries))


def render_feed(lang: str, posts: list, site: dict) -> str:
    base = site["base_url"].rstrip("/")
    s = site[lang]
    self_path = "feed.xml" if lang == "th" else "en/feed.xml"
    feed_url = base + "/" + self_path
    tz = timezone(timedelta(hours=7))
    items = []
    for post in posts:
        c = post[lang]
        link = base + "/" + url_for(lang, post["slug"])
        raw_date = post.get("updated") or post["date"]
        try:
            dt = datetime.fromisoformat(raw_date).replace(tzinfo=tz)
        except ValueError:
            dt = datetime.now(tz)
        cats = "".join(
            "<category>%s</category>" % esc((site.get("tags", {}).get(x) or {}).get(lang, x))
            for x in post.get("tags") or [])
        items.append("""<item>
<title>%s</title>
<link>%s</link>
<guid isPermaLink="true">%s</guid>
<pubDate>%s</pubDate>
<description>%s</description>
%s
</item>""" % (esc(c["title"]), esc(link), esc(link), format_datetime(dt),
             esc(c.get("excerpt", "")), cats))
    newest = posts[0]["date"] if posts else "2026-01-01"
    try:
        built = format_datetime(datetime.fromisoformat(newest).replace(tzinfo=tz))
    except ValueError:
        built = format_datetime(datetime.now(tz))
    title = "%s — %s" % (site["name"], UI[lang]["nav_articles"])
    return """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
<title>%s</title>
<link>%s</link>
<description>%s</description>
<language>%s</language>
<lastBuildDate>%s</lastBuildDate>
<atom:link href="%s" rel="self" type="application/rss+xml"/>
%s
</channel>
</rss>
""" % (esc(title), esc(base + "/" + page_url(lang, "articles")),
       esc(s.get("articles_seo_description") or s.get("seo_description", "")),
       "th-TH" if lang == "th" else "en-US", built, esc(feed_url),
       "\n".join(items))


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
        "articles/index.html": render_articles("th", posts, site),
        "en/articles/index.html": render_articles("en", posts, site),
        "products/index.html": render_products("th", posts, site),
        "en/products/index.html": render_products("en", posts, site),
        "about/index.html": render_about("th", posts, by_slug, site),
        "en/about/index.html": render_about("en", posts, by_slug, site),
        "contact/index.html": render_contact("th", site),
        "en/contact/index.html": render_contact("en", site),
        "privacy/index.html": render_legal("th", "privacy", site),
        "en/privacy/index.html": render_legal("en", "privacy", site),
        "terms/index.html": render_legal("th", "terms", site),
        "en/terms/index.html": render_legal("en", "terms", site),
        "sample/index.html": render_sample("th", site),
        "en/sample/index.html": render_sample("en", site),
        "author/index.html": render_author("th", site),
        "en/author/index.html": render_author("en", site),
        "checklist/index.html": render_checklist("th", site),
        "en/checklist/index.html": render_checklist("en", site),
    }
    for post in posts:
        pages["articles/%s/index.html" % post["slug"]] = render_post(post, "th", posts, by_slug, site)
        pages["en/articles/%s/index.html" % post["slug"]] = render_post(post, "en", posts, by_slug, site)

    pages["sitemap.xml"] = render_sitemap(posts, site)
    pages["404.html"] = render_404(site)
    pages["feed.xml"] = render_feed("th", posts, site)
    pages["en/feed.xml"] = render_feed("en", posts, site)
    pages["robots.txt"] = render_robots(site)
    pages[".nojekyll"] = ""
    # ignored by GitHub Pages, picked up by Cloudflare Workers / Pages / Netlify
    pages["_headers"] = (
        "# Cloudflare Workers / Pages / Netlify — GitHub Pages ignores this file\n"
        "# `! Header` detaches the platform default before setting a new value\n"
        "/assets/*\n"
        "  ! Cache-Control\n"
        "  Cache-Control: public, max-age=31536000, immutable\n"
        "\n"
        "/feed.xml\n"
        "  ! Cache-Control\n"
        "  ! Content-Type\n"
        "  Cache-Control: public, max-age=3600\n"
        "  Content-Type: application/rss+xml; charset=utf-8\n"
        "\n"
        "/en/feed.xml\n"
        "  ! Cache-Control\n"
        "  ! Content-Type\n"
        "  Cache-Control: public, max-age=3600\n"
        "  Content-Type: application/rss+xml; charset=utf-8\n"
        "\n"
        "/*\n"
        "  X-Content-Type-Options: nosniff\n"
        "  Referrer-Policy: strict-origin-when-cross-origin\n"
        "  Permissions-Policy: geolocation=(), microphone=(), camera=(), payment=()\n"
        "  X-Frame-Options: SAMEORIGIN\n"
        "  Strict-Transport-Security: max-age=31536000; includeSubDomains\n"
    )
    # keep build bookkeeping files off the public site (Workers reads this at upload)
    pages[".assetsignore"] = ".build-mode\n.manifest.json\n.nojekyll\n"

    # 301s so /articles and /articles/ are one URL (Workers/Netlify honour this file)
    redirects = ["/en /en/ 301",
                 # legacy sales URL from the content plan (CFG-07/08)
                 "/products/trading-psychology-book /products/ 301",
                 "/en/products/trading-psychology-book /en/products/ 301",
                 # trailing-slash variants of the legacy sales URLs
                 "/products/trading-psychology-book/ /products/ 301",
                 "/en/products/trading-psychology-book/ /en/products/ 301"]
    for lang in LANGS:
        for name in ("articles", "products", "about", "contact", "privacy", "terms", "sample",
                 "author", "checklist"):
            path = page_url(lang, name).rstrip("/")
            redirects.append("/%s /%s/ 301" % (path, path))
    for post in posts:
        for lang in LANGS:
            path = url_for(lang, post["slug"]).rstrip("/")
            redirects.append("/%s /%s/ 301" % (path, path))
            # legacy structure: /post/<slug>/ -> /articles/<slug>/
            old = ("post/%s" if lang == "th" else "en/post/%s") % post["slug"]
            redirects.append("/%s /%s/ 301" % (old, path))
            # same legacy URL requested with a trailing slash
            redirects.append("/%s/ /%s/ 301" % (old, path))
    pages["_redirects"] = "\n".join(sorted(set(redirects))) + "\n"

    for relpath, content in pages.items():
        write_file(relpath, content)

    generated = set(pages)
    assets_out = os.path.join(OUT_DIR, "assets")
    if os.path.isdir(ASSETS_DIR):
        # style.css is only the build-time source for the inlined CSS — never served
        shutil.copytree(ASSETS_DIR, assets_out, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("style.css"))
        # reflect the *source* tree, not leftovers already sitting in public/
        for dirpath, _dirnames, filenames in os.walk(ASSETS_DIR):
            for name in filenames:
                relp = os.path.relpath(os.path.join(dirpath, name), ASSETS_DIR)
                if relp.replace(os.sep, "/") == "style.css":
                    continue
                generated.add("assets/" + relp.replace(os.sep, "/"))

    # legacy /favicon.ico at the site root
    icon = os.path.join(ASSETS_DIR, "brand", "favicon.ico")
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
        count = 20 + len(posts) * 2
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

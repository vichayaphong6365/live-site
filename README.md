# Between Lines — เว็บ 2 ภาษา + dark mode + บทความ (SEO เต็มระบบ)

Static site generator ด้วย Python stdlib ล้วน — ไม่มี npm ไม่มี build tool
แก้บทความแล้ว **หน้าเว็บรีเฟรชเองใน ~1 วินาที** และทุกบทความมี URL จริงที่ Google index ได้

## เริ่มใช้งาน

```pwsh
cd C:\Users\PC\Desktop\live-site
python serve.py
```

เปิด `http://127.0.0.1:8080/` ทิ้งไว้ — แก้ไฟล์ใน `content\` หรือ `assets\` แล้วเว็บจะรีบิลด์ + รีเฟรชเอง

```pwsh
python build.py        # สร้าง public/ ครั้งเดียว + รายงาน SEO check
python serve.py 3000   # เปลี่ยนพอร์ต
```

## โครงสร้าง

```
live-site\
├─ build.py               ตัว generator (อ่าน content → เขียน public)
├─ serve.py               dev server + auto rebuild + live reload
├─ content\
│  ├─ site.json           ชื่อเว็บ, โดเมน, ข้อมูลติดต่อ, SEO ของแต่ละหน้า
│  ├─ posts\              บทความ (<slug>.json + .th.html + .en.html)
│  ├─ products\           สินค้า (<slug>.json)
│  └─ pages\              หน้าคงที่ (about.json + about.th.html + about.en.html)
├─ assets\                style.css + app.js + img\ (ถูกคัดลอกไป public\assets)
│  └─ img\                <slug>-1600.jpg / -800.jpg / -og.jpg
├─ content\images\        ต้นฉบับที่ดาวน์โหลดมา (ไม่ถูกเสิร์ฟ)
├─ tools\
│  ├─ fetch_images.py     ดึงรูป CC0 จาก Openverse
│  ├─ preview_candidates.py  ดูตัวอย่างรูปก่อนเลือก
│  ├─ make_variants.py    สร้าง variant 5 ขนาด × AVIF/WebP/JPEG
│  └─ make_favicon.py     สร้าง favicon (svg / ico / apple-touch-icon)
└─ public\                ★ ไฟล์เว็บที่ generate แล้ว (ลบทิ้งได้ สร้างใหม่ได้)
   ├─ index.html                 หน้าแรก TH          → /
   ├─ articles\index.html        บทความ              → /articles/
   ├─ products\index.html        สินค้า              → /products/
   ├─ about\index.html           เกี่ยวกับเรา         → /about/
   ├─ contact\index.html         ติดต่อเรา           → /contact/
   ├─ en\...                     ทุกหน้าซ้ำภาษาอังกฤษ → /en/...
   ├─ post\<slug>\index.html     บทความ TH          → /post/<slug>/
   ├─ sitemap.xml, robots.txt
   └─ assets\...
```

## หน้าเว็บ (5 หน้า × 2 ภาษา)

| หน้า | แก้ที่ |
|---|---|
| หน้าแรก | `content\site.json` (`hero_title`, `hero_text`) — เนื้อหาอื่นดึงอัตโนมัติ |
| บทความ | อัตโนมัติจาก `content\posts\` |
| สินค้า | `content\products\<slug>.json` |
| เกี่ยวกับเรา | `content\pages\about.json` + `about.th.html` / `about.en.html` |
| ติดต่อเรา | `content\site.json` → `contact` (`email`, `social[]`, `note`) |

### เพิ่มสินค้า

```json
{
  "order": 4,
  "slug": "my-book",
  "price": 249,
  "currency": "THB",
  "format": { "th": "e-book (PDF)", "en": "e-book (PDF)" },
  "title": { "th": "ชื่อหนังสือ", "en": "Book title" },
  "subtitle": { "th": "คำอธิบายสั้น", "en": "Short description" },
  "href": ""
}
```

- `href` ว่าง → ปุ่มจะกลายเป็น `mailto:` ถึงอีเมลใน `site.json` พร้อมหัวข้อเป็นชื่อหนังสือ
- ใส่ `href` เป็นลิงก์ร้านค้า (เช่น Gumroad) เมื่อพร้อมขายจริง
- ปกหนังสือวาดด้วย CSS (ไม่มีไฟล์ภาพ) — ไล่สี 3 โทนอัตโนมัติตามลำดับ

### เปิดโซเชียลในหน้าติดต่อ

ใน `content\site.json` → `contact.social` ใส่ `url` แล้วมันจะขึ้นเป็นการ์ดอัตโนมัติ:

```json
{ "label": "Facebook", "handle": "@yourpage", "url": "https://facebook.com/yourpage" }
```

## เพิ่มบทความใหม่ (3 ไฟล์)

1. `content\posts\my-slug.json`

```json
{
  "slug": "my-slug",
  "date": "2026-12-10",
  "updated": "2026-12-12",
  "tags": ["reading", "focus"],
  "seo": {
    "th": { "title": "หัวข้อ SEO 30–68 ตัวอักษร · Between Lines", "description": "คำอธิบาย 110–170 ตัวอักษร" },
    "en": { "title": "SEO title 30–68 chars · Between Lines", "description": "Description 110–170 chars" }
  },
  "th": {
    "title": "H1 ภาษาไทย",
    "excerpt": "คำโปรย 1–2 บรรทัด",
    "faq": [{ "q": "คำถาม", "a": "คำตอบ" }]
  },
  "en": { "title": "H1", "excerpt": "Lede", "faq": [{ "q": "Q", "a": "A" }] }
}
```

2. `content\posts\my-slug.th.html` — เนื้อหาไทย (HTML ล้วน เริ่มด้วย `<h2>`)
3. `content\posts\my-slug.en.html` — เนื้อหาอังกฤษ

### รูปแบบที่ระบบทำให้อัตโนมัติ

| ทำอะไร | ได้อะไร |
|---|---|
| `<h2>` ตั้งแต่ 2 หัวข้อ | สารบัญ + anchor link |
| `faq` ใน JSON | กล่อง FAQ + `FAQPage` schema (ติดดาวในผลค้นหา) |
| `[[slug]]` ในเนื้อหา | ลิงก์Internal ไปบทความนั้น (ใช้ชื่อเรื่องตามภาษาให้เอง) |
| `[[slug|ข้อความเอง]]` | ลิงก์Internal พร้อมข้อความกำหนดเอง |
| ไฟล์ `.th/.en.html` | URL แยกภาษา + `hreflang` คู่กัน + canonical |
| `date` / `updated` | `datePublished` / `dateModified` ใน Article schema |

## SEO ที่ติดตั้งให้แล้ว

- **URL จริงแยกภาษา**: `/post/<slug>/` และ `/en/post/<slug>/` (ไม่ใช้ `#`)
- `<title>`, meta description, canonical, `hreflang` + `x-default`
- OpenGraph + Twitter card + `article:published_time` / `article:tag`
- JSON-LD: `Article`, `BreadcrumbList`, `FAQPage`, `WebSite`, `Organization`, `Blog`
- `sitemap.xml` (มี `xhtml:link` alternate), `robots.txt`
- TOC อัตโนมัติ, breadcrumb, related posts, prev/next, skip-link
- `build.py` มี **SEO check**: เตือน title/description ยาวเกิน-สั้นเกิน, H2 น้อยกว่า 4, เนื้อหาสั้นกว่าเป้า, ลิงก์ภายในน้อย, FAQ น้อย

## รูปภาพ (CC0 จาก Openverse)

ทุกรูปเป็น **CC0 / Public Domain** → ใช้เชิงพาณิชย์ได้ ไม่ต้องแสดงเครดิต
(แต่เว็บใส่แคปชันกำกับไว้ให้อยู่แล้ว)

```pwsh
python tools\fetch_images.py --dry-run          # ดูว่าจะใช้รูปไหน
python tools\preview_candidates.py my-slug "query"   # ดูตัวเลือก 12 รูป
python tools\fetch_images.py                    # ดาวน์โหลด + สร้าง variant ครบ
python tools\make_variants.py                   # สร้าง/สร้างใหม่จากต้นฉบับที่มีอยู่
```

### Responsive / adaptive images

ต่อบทความได้ **16 ไฟล์** (`assets\img\`):

| ขนาด | ฟอร์แมต | ใช้ที่ไหน |
|---|---|---|
| 400 / 800 / 1200 / 1600 / 2400 px (16:10) | **AVIF, WebP, JPEG** | hero + การ์ด + related (เบราว์เซอร์เลือกเอง) |
| 1200×630 | JPEG | `og:image` / Twitter / JSON-LD (โซเชียลไม่รองรับ AVIF) |

HTML ที่ generate:
```html
<picture>
  <source type="image/avif" srcset="…-400.avif 400w, …-2400.avif 2400w" sizes="…">
  <source type="image/webp" srcset="…-400.webp 400w, …-2400.webp 2400w" sizes="…">
  <img src="…-1200.jpg" srcset="…-400.jpg 400w, …-2400.jpg 2400w"
       sizes="…" width="2400" height="1500" alt="…" loading="lazy" decoding="async">
</picture>
```

- `sizes` ตรงกับเลย์เอาต์จริง: hero `(max-width: 764px) calc(100vw - 44px), 720px`, การ์ด `(max-width: 700px) calc(100vw - 44px), (max-width: 1000px) 50vw, 33vw`
- hero ใช้ `loading="eager"` + `fetchpriority="high"` + `<link rel=preload type="image/avif">` (LCP)
- การ์ด lazy ยกเว้น 3 ใบแรก
- `width`/`height` + `aspect-ratio` กัน layout shift

ผลจริงบนหน้าแรก: รูป 7 ใบรวม **~60 KB** (เดิม ~280 KB), hero บทความ **15 KB** (เดิม 109 KB)

**เปลี่ยนรูปเอง:** วางไฟล์ `<slug>-1600/-800/-og.jpg` ทับใน `assets\img\` ได้เลย
หรือแก้ `PICKS` ใน `tools\fetch_images.py` เพื่อล็อกรูปที่เลือกไว้

## Performance

- **CSS ถูก inline ลง `<head>`** ทุกหน้า (ตัด render-blocking request) — แก้ที่ `assets\style.css` แล้ว build ใหม่
- **รูป LCP** (การ์ดใบแรก/hero) มาพร้อม `fetchpriority="high"` + `<link rel=preload type=image/avif>`
- รูปเป็น AVIF/WebP/JPEG 5 ขนาด (ดูหัวข้อรูปภาพด้านบน)
- ไม่มีฟอนต์ภายนอก ใช้ system font
- `public\assets\style.css` ยังถูกคัดลอกไว้ให้ดาวน์โหลด แต่หน้าเว็บไม่ได้เรียกแล้ว

## Deploy ขึ้น GitHub Pages (auto)

มี workflow พร้อมแล้วที่ `.github\workflows\deploy.yml` — push ขึ้น branch `main` แล้วเว็บอัปเดตเอง

```pwsh
git init
git add .
git commit -m "Between Lines: static site"
git branch -M main
git remote add origin https://github.com/<user>/live-site.git
git push -u origin main
```

จากนั้นใน repo: **Settings → Pages → Source = GitHub Actions** (ครั้งเดียว)
ทุก push ต่อไปจะรัน `python build.py` แล้ว deploy `public/` ให้อัตโนมัติ

`SITE_BASE_URL` ถูกคำนวณใน workflow ให้เอง:
`https://<user>.github.io/live-site` (หรือ `https://<user>.github.io` ถ้า repo ชื่อ `<user>.github.io`)

### ใช้ custom domain

1. ใส่โดเมนใน **Settings → Pages → Custom domain**
2. แก้ `SITE_BASE_URL` ใน workflow เป็น `https://yourdomain.com` (หรือรัน build ด้วย env นั้น)
3. วางไฟล์ `CNAME` ที่ root ของ repo แล้วให้ build คัดลอกลง `public/` (หรือเพิ่มใน `build.py`)

### หมายเหตุ

- `public/` ถูก gitignore — CI สร้างใหม่ทุกครั้ง
- รูปทั้งหมด (`assets\img`, 112 ไฟล์) commit ขึ้น repo เพราะ CI ไม่ต้องใช้ Pillow
- ตอน dev (`serve.py`) จะมี `<meta name="lr-endpoint">` สำหรับ live reload
  แต่ build บน CI จะไม่มี → ไม่มี request ไปหา `/__mtime` บนเว็บจริง

## ก่อนเอาขึ้นโฮสต์จริง

แก้ `base_url` ใน `content\site.json` เป็นโดเมนจริง เช่น `https://yourdomain.com`
แล้วอัปโหลด **ทั้งโฟลเดอร์ `public\`** ขึ้น GitHub Pages / Netlify / Cloudflare Pages ได้เลย
(ทุก path เป็น relative — วางใต้ subfolder ก็ได้ แต่ควรแก้ `base_url` ให้ตรง)

> `base_url` มีผลกับ canonical, sitemap และ OG url เท่านั้น ไม่กระทบการเปิดดูในเครื่อง

## ค่าเริ่มต้น

- ธีมจำใน `localStorage` (`bl-theme`), ครั้งแรกตามระบบเครื่อง
- ภาษาแยกด้วย URL ไม่ใช้ cookie → แคช/CDN ทำงานถูกต้อง
- ไม่มีโฆษณา ไม่มีตัวติดตาม ไม่เรียก CDN

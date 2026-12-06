# CalmBeforeClick — เว็บจิตวิทยาการเทรด (static, 2 ภาษา)

เว็บสาธิต/พร้อมใช้ ที่สร้างจากสเปก `โครงสร้างเว็บไซต์ใหม่ (CalmBeforeClick)`
Static site ล้วน — ไม่มี build tool ไม่มี framework แก้ไฟล์แล้ว `serve.py` รีบิลด์ + รีเฟรชให้เอง

> ⚠️ **สถานะ:** เนื้อหา/โครงครบทั้ง 4 หน้า แต่บางส่วนเป็น **mockup** (ดูหัวข้อท้ายไฟล์)

## รันในเครื่อง

```pwsh
cd C:\Users\PC\Desktop\live-site
python serve.py          # http://127.0.0.1:8080
python build.py          # build ครั้งเดียว + SEO check
```

## โครงสร้าง

```
build.py                  generator (อ่าน content/ → เขียน public/)
serve.py                  dev server + auto rebuild + live reload
content/
  site.json               แบรนด์, โดเมน, ติดต่อ, social, SEO ของแต่ละหน้า
  pages/
    home.json             ข้อความทุก section หน้าแรก
    products.json         คู่มือ ฿490 (ราคา, สารบัญ 5 ภาค, ของแถม, FAQ)
    articles.json         hero/search, tracks, breather
    contact.json          ฟอร์ม, FAQ, เวลาทำการ
    about.json + about.th.html / about.en.html
  posts/                  บทความ (<slug>.json + .th.html + .en.html)
  products/               (ว่าง — สินค้าเดียวอยู่ใน pages/products.json)
assets/                   style.css, app.js, favicon, img/, fonts/, brand/
public/                   ไฟล์เว็บที่ generate แล้ว (ไม่ commit)
```

## หน้าเว็บ (6 URLs × 2 ภาษา)

| หน้า | URL | section |
|---|---|---|
| หน้าแรก | `/` | hero+เครื่องมือ, 3 กับดัก, timer+เช็กลิสต์, 5 เสาหลัก, สินค้า, 3 บทความ, quote+รีวิว, newsletter |
| บทความ | `/articles/` | hero+search, ตัวกรองหมวด, บทความเด่น, คลังบทความ, learning tracks, breather, newsletter |
| คู่มือ | `/products/` | hero+ราคา, 4 อาการ, สารบัญ accordion, ของแถม 3, ราคา+FAQ, ตารางเปรียบเทียบ |
| เกี่ยวกับเรา | `/about/` | prose + สารบัญ (เพิ่มเองเพื่อ E-E-A-T) |
| ติดต่อเรา | `/contact/` | hero, ฟอร์ม, social 6, FAQ, เวลาทำการ |

## ฟีเจอร์อินเทอร์แอคทีฟ (vanilla JS, ไม่มี dependency)

- **10-Second Timer** — วงแหวนนับถอยหลัง + เสียง chime (WebAudio, เปิด/ปิดได้) ใช้ได้ทั้งในหน้าแรกและ modal
- **Mindset Check** — 5 สเกล → คะแนนความพร้อม 0–100% + คำแนะนำ 3 ระดับ
- **ค้นหาบทความ** — กรองการ์ดสด (มี debounce) + ตัวนับผล
- **ตัวกรองหมวด** — chip
- **Modal** ใช้ `<dialog>` ของเบราว์เซอร์ (Esc ปิดได้)

## การตลาด/SEO ที่ติดตั้งให้

- URL จริงแยกภาษา `/` + `/en/...`, `hreflang`, canonical
- title/description แยกหน้า, OpenGraph/Twitter, `og:image` 1200×630
- JSON-LD: `Product` + `Offer`, `FAQPage`, `CollectionPage`, `AboutPage`, `ContactPage`, `Article`
- sitemap.xml (พร้อม alternates) + robots.txt
- CSS inline (ไม่มี render-blocking), รูป AVIF/WebP/JPEG หลายขนาด (ไม่เกินความละเอียดต้นฉบับ), preload รูป LCP
- dark mode + คอนทราสต์ผ่าน AA (ตรวจแล้ว 0 fail)

## โลโก้และ favicon

มาจากชุด `Desktop\CalmBeforeClick-Logo-Pack` — คัดลอกเข้า `assets\brand\` ด้วย

```pwsh
python tools\import_logo.py
```

- `logo-day.svg` / `logo-dark.svg` — ใช้ใน header (สลับตามธีมอัตโนมัติด้วย CSS)
- `favicon.svg`, `favicon.ico`, `apple-touch-icon.png` — สร้างจาก `favicon-512.png` ในชุด
- `mark-light.svg` / `mark-dark.svg` — เก็บไว้ใช้กับ OG image หรือหน้าอื่นในอนาคต

แก้โลโก้: วางไฟล์ชุดใหม่ทับใน `assets\brand\` แล้วรัน `import_logo.py` อีกครั้ง

## OG image (รูปตอนแชร์ลิงก์)

การ์ด 1200×630 สำหรับหน้า `/products/`, `/about/`, `/contact/` (ไทย+อังกฤษ) ทำจาก
`tools\og\card.html` — เปิดไฟล์นี้ในเบราว์เซอร์ (ต้องรัน `python serve.py` ไว้เพราะดึงรูปผ่าน
`http://127.0.0.1:8080`) แล้วแคปเจอร์เฉพาะ 1200×630 เก็บเป็น `assets\img\og-<หน้า>-<lang>.jpg`

หน้าบทความใช้ `<slug>-og.jpg` ที่ `make_variants.py` สร้างให้อยู่แล้ว และหน้า `/articles/`
ยืม og ของบทความเด่น

## รูปสินค้า (mockup)

ภาพปกคู่มือมาจากไฟล์ที่ได้มา (`content\product-upload-0.jpg`) แล้วประมวลผลด้วย

```pwsh
python tools\make_product_image.py
```

จะได้ `assets\img\product-cover-full.jpg|webp` (699px) และ `-half` (450px)
`build.py` ใส่ `<picture>` + `srcset` + `sizes` ให้อัตโนมัติ และถ้าไม่มีไฟล์รูปจะ fallback ไปใช้ "ปกหนังสือวาดด้วย CSS"

> ภาพเก็บพื้นหลังสตูดิโอไว้ แล้วแสดงในกรอบขาวมุมโค้ง — ตั้งใจให้ดูเป็น photo tile
> เพราะการตัดพื้นหลังอัตโนมัติทำให้ขอบหนังสือขาดและเงาเพี้ยน

## Mockup / สิ่งที่ยังต้องเชื่อมจริง

| ส่วน | สถานะ |
|---|---|
| ปุ่มชำระเงิน | **mockup** — เปิด modal แสดงช่องทาง (PromptPay/Visa/Stripe) ยังไม่ตัดเงิน |
| ฟอร์มติดต่อ | **mockup** — กดส่งแล้วขึ้นข้อความสำเร็จ แต่ไม่ส่งอีเมล (ต้องต่อ Formspree/Tally) |
| Newsletter | **mockup** — ยังไม่เก็บอีเมล (ต้องต่อ Buttondown/Mailchimp) |
| บทความ | 3 บทความตัวอย่างสั้น ๆ (ต้องเขียนเต็มตามแผน) |
| รีวิวในหน้าแรก | ข้อความตัวอย่างจากสเปก — **ต้องเปลี่ยนเป็นรีวิวจริง** ก่อนเผยแพร่ |
| ฟอนต์ | **self-host แล้ว** — Merriweather 700 (latin) + Sarabun 400/600/700 (thai+latin) ใน `assets\fonts\` (110 KB) พร้อม OFL licence, `font-display: swap`, preload 2 ไฟล์ |

## Deploy

**Production: Cloudflare Workers (static assets)**
`https://calmbeforeclick.vichayaphong6365.workers.dev` — push `main` แล้ว Workers Builds
รัน `python build.py` + `npx wrangler deploy` เอง (ตั้งค่าใน `wrangler.toml`)

`base_url` ฝังอยู่ใน `content/site.json` แล้ว → ไม่ต้องตั้ง env ใน dashboard
(ถ้าตั้ง `SITE_BASE_URL` ใน dashboard ด้วย ค่านั้นจะ override)

### GitHub Pages (เดิม — **ปิดแล้ว** 2026-12-06)

`.github/workflows/deploy.yml` ถูกเปลี่ยนชื่อเป็น `deploy.yml.disabled` → GitHub ไม่รันอีก
(ยังเก็บไว้ดูย้อนหลัง; ถ้าอยากเปิดคืนให้เปลี่ยนชื่อกลับเป็น `.yml`)

หน้าเว็บเดิม `vichayaphong6365.github.io/live-site/` ยัง **เปิดให้เข้าถึงได้** จนกว่าจะปิดใน
repo → Settings → Pages → Source = **None** (ทำในเบราว์เซอร์เท่านั้น)

## Cloudflare Workers (static assets) — ทางที่ dashboard เสนอตอนนี้

ถ้าเลือก **Workers** แทน Pages ต้องมี `wrangler.toml` (มีอยู่ใน repo แล้ว) และตั้งค่า:

| ช่อง (Settings → Build) | ค่า |
|---|---|
| Build command | `python build.py` |
| Deploy command | `npx wrangler deploy` |
| Environment variable | `SITE_BASE_URL` = `https://<worker>.<account>.workers.dev` |

`wrangler.toml` กำหนด `[assets] directory = "./public"`, `not_found_handling = "404-page"`
(ใช้ `public/404.html` เป็นหน้า 404 จริง) และ `html_handling = "auto-trailing-slash"`

> `name` ใน `wrangler.toml` ต้องตรงกับชื่อ Worker ใน dashboard ไม่งั้นจะไปสร้างตัวใหม่
> ไฟล์ `_headers` / `_redirects` ใน `public/` ทำงานเหมือนบน Pages

## ย้ายไป Cloudflare Pages (ฟรี — auto deploy + cache immutable)
Cloudflare Pages ต่อ repo แล้ว build/deploy เองทุกครั้งที่ push `main` (เหมือน GitHub Actions)
แต่ได้ `Cache-Control: immutable` จาก `_headers`, bandwidth ไม่จำกัด และ preview URL ต่อ PR

### ค่าที่ต้องกรอกตอน Connect to Git

| ช่อง | ค่า |
|---|---|
| Production branch | `main` |
| Framework preset | None |
| Build command | `python build.py` |
| Build output directory | `public` |
| Environment variable | `SITE_BASE_URL` = `https://<ชื่อโปรเจกต์>.pages.dev` |

> Build image v3 มี Python 3.13 มาให้แล้ว (สคริปต์ใช้ stdlib ล้วน ไม่ต้องมี `requirements.txt`)
> ห้ามตั้ง `LIVE_SITE_DEV` ใน production — ตัวแปรนี้เปิดโหมด dev (live reload + meta `lr-endpoint`)

### หลัง deploy ครั้งแรก

1. เปิด `https://<project>.pages.dev` ตรวจหน้าแรก + `/en/` + 404
2. ตรวจว่า canonical/sitemap ชี้โดเมนใหม่ (build อ่านจาก `SITE_BASE_URL`)
3. ยืนยัน `Cache-Control: public, max-age=31536000, immutable` ที่ `/assets/*`
4. อัปเดต sitemap ใน Google Search Console เป็นโดเมนใหม่
5. ปิด workflow GitHub Pages (ถ้าไม่ต้องการ deploy สองที่) — เนื้อหาจะซ้ำกันคนละโดเมน

### ย้อนกลับ

Dashboard → Deployments → เลือก deployment เก่า → **Rollback** (ทันที ไม่ต้อง build)

## Performance (สรุป)

- CSS inline ลง `<head>` ทุกหน้า — ไม่มี render-blocking stylesheet
- ฟอนต์ self-host + preload เฉพาะ `sarabun-700` (ไทย+ละติน, 21 KB) ที่ H1 ใช้
- Hero H1 ใช้ sans (Sarabun) ไม่ใช่ Merriweather 48 KB — LCP มือถือ 1.0s
- ไม่ preload รูปใต้ fold (หน้าแรกมีแค่ฟอนต์), `/articles/` preload รูป featured
- รูปสินค้า 600 / 450 px (WebP 15 / 10 KB) + `sizes` ให้เดสก์ท็อปเลือก 450w
- รูปบทความ **ไม่ upscale เกินต้นฉบับ** — ต้นฉบับ 960px จึงได้ 400/800/960 เท่านั้น
  (เดิม generate ถึง 2400 = ภาพเบลอปลอม ๆ แต่ไฟล์ใหญ่) → รูปรวม 4.99 MB → **1.74 MB**
- รูปใต้ fold ทั้งหมด `loading="lazy"` + `decoding="async"` — เฉพาะ hero / featured ที่ eager
  (หน้าแรกโหลดรูปแค่ ~6 ใบ ~38 KB, `/products/` 3 ใบ ~12 KB ก่อนเลื่อนจอ)
- `public\_headers` ใส่ `Cache-Control: immutable` ให้ `/assets/*`
  (GitHub Pages ไม่สนใจไฟล์นี้ — ถ้าย้ายไป Cloudflare Pages / Netlify จะมีผลทันที)

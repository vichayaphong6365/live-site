# CalmBeforeClick — แผนบทความ & SEO v3.5 (Production Ready)

**เว็บ:** https://calmbeforeclick.vichayaphong6365.workers.dev  
**วันที่:** 2026-12-07  
**สถานะ:** v3.4 + แก้ CTA ให้ตรงกับสิ่งที่ `/sample/` มีจริง · แก้โครง FAQPage · กัน `sameAs` ชี้โปรไฟล์ปลอม

---

## 0_อ่านก่อน (v3.5 แก้อะไรจาก v3.4)

| # | ปัญหาใน v3.4 | สิ่งที่แก้ใน v3.5 |
| :--- | :--- | :--- |
| 1 | **CTA สัญญาไฟล์ที่ยังไม่มี:** 13 แถวชี้ `/sample/` แต่เขียนว่า "รับ Pre-Trade Checklist / แบบฝึก 4 อารมณ์ / Circuit Breaker sheet / 12 กับดักอคติ / เช็กลิสต์ก่อนนอน" — หน้าตัวอย่างมีแค่บทที่ 1 | เขียน CTA ใหม่ให้ตรงความจริง: **"อ่านบทที่ 1 ตัวอย่างฟรี แล้วดูว่าบทที่ X ตอบเรื่องนี้อย่างไร"** (ไม่สัญญาไฟล์ที่ไม่มี) |
| 2 | **FAQPage JSON-LD ผิดโครงสร้าง:** `mainEntity: ["{{FAQ_ITEMS}}"]` เป็น string | เปลี่ยนเป็น array ของ `Question` + `acceptedAnswer` พร้อม placeholder 3 ชุด |
| 3 | **`sameAs` เสี่ยงชี้โปรไฟล์ปลอม:** YouTube/X ของ `@calmbeforeclick` ตอบ 404 | เพิ่มคำเตือน: ใส่เฉพาะโปรไฟล์ที่มีจริง ไม่งั้นไม่ต้องใส่ฟิลด์นี้ |
| 4 | กฎ Two-Tier เขียนว่า TOFU/MOFU "รับ Checklist" | ปรับถ้อยคำกฎให้ตรงกับหน้าตัวอย่างจริง |

> **อัปเดต 2026-12-07:** มีหน้า `/author/` และ `/checklist/` จริงแล้ว — CTA กลุ่ม MOFU จึงชี้ `/checklist/` (เช็กลิสต์ฟรี 15 ข้อ) แทนการสัญญาไฟล์ที่ไม่มี

> **หมายเหตุข้อมูล Demand:** ตัวเลข Signal = จำนวนคำแนะนำจาก Google Autocomplete (0–10) ไม่ใช่ Search Volume — ต้องยืนยันตัวเลขค้นหาจริงใน Google Keyword Planner ก่อนเริ่มผลิตแต่ละเฟส

---

## 1_Chapter_15 (สารบัญคู่มือ PDF — 15 บท)

*สินค้าหลัก: **คู่มือ PDF (฿490)** + ของแถม **Notion Trading Journal + Pre-Trade Checklist + Screen Wallpapers***

| บทที่ | ภาค | ชื่อบท (TH) | ชื่อบท (EN) | บทความที่อ้างอิง |
| :--- | :--- | :--- | :--- | :--- |
| 1 | I | แผนที่จิตวิทยานักเทรด 3 ระดับ | The Three Levels of a Trader's Psychology | ART-01 / EN-001 |
| 2 | I | 4 อารมณ์ที่ทำลายพอร์ต | The Four Emotions That Wreck Accounts | ART-02 / EN-002 |
| 3 | I | Routine ของนักล่า: เทรดน้อยแต่ได้มาก | The Hunter's Routine | ART-05 / EN-005 |
| 4 | II | ศิลปะการรอคอยแบบสไนเปอร์ | The Sniper's Patience | ART-03 / EN-003 |
| 5 | II | Circuit Breaker ทางอารมณ์ | The Emotional Circuit Breaker | ART-04 / EN-004 |
| 6 | II | Somatic Trading: อ่านร่างกายก่อนอ่านกราฟ | Somatic Trading | ART-08 / EN-008 |
| 7 | III | ปลดล็อก Prospect Theory | Unlocking Prospect Theory | ART-06 / EN-006 |
| 8 | III | 12 กับดักอคติทางจิตวิทยา | Twelve Cognitive Traps | ART-07 / EN-007 |
| 9 | III | Discipline OS: วินัยที่ไม่ต้องใช้พลังใจ | Discipline OS | ART-09 / EN-009 |
| 10 | IV | Trading Plan & Journal ที่ใช้ได้จริง | A Trading Plan and Journal | ART-10 / EN-010 |
| 11 | IV | แผนฟื้นฟู 90 วันหลังล้างพอร์ต | The 90-Day Recovery Plan | ART-11 / EN-011 |
| 12 | IV | คิดแบบคาสิโน: Probabilistic Edge | Think Like the House | ART-12 / EN-012 |
| 13 | V | ถือออเดอร์ข้ามคืนอย่างไม่แพนิค | Holding Overnight Without Panic | ART-16 / EN-016 |
| 14 | V | Drawdown ในตลาดไซด์เวย์ | Drawdowns in Sideways Markets | ART-17 / EN-017 |
| 15 | V | Multi-timeframe Hierarchy ที่ไม่สับสน | A Multi-Timeframe Hierarchy | ART-18 / EN-018 |

---

## 2_TH_v3.5 (18 บทความไทย — ปรับ Title CTR, Intent & Two-Tier CTA)

| ID | Tier | Pillar | หัวข้อ | Primary KW | Signal | Priority | บท | Slug | Title (≤60 - ปรับ CTR) | Meta Description (120–155 ตัวอักษร) | Silo Links | สถานะ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **ART-01** | Pillar | PL1 | จิตวิทยาการเทรดคืออะไร | `จิตวิทยาการเทรด` | 2/10 | **P1** | 1 | `/articles/trading-psychology-guide/` | จิตวิทยาการเทรดคืออะไร? 3 ระดับความคิดแยกคนรอด | จิตวิทยาการเทรดคืออะไร ทำไมสำคัญกว่าอินดิเคเตอร์ รวมหลักคิด 3 ระดับที่แยกคนอยู่รอดจากคนล้างพอร์ต พร้อมแบบฝึกเช็กสติก่อนกดออเดอร์ | `ART-02` (จิตวิทยาการลงทุน 4 อารมณ์)<br>`ART-10` (คู่มือบันทึกการเทรด)<br>`ART-06` (หลักคิดการคัทลอส) | Planned |
| **ART-02** | Pillar | PL2 | จิตวิทยาการลงทุน & 4 อารมณ์ | `จิตวิทยาการลงทุน` | 2/10 | **P1** | 2 | `/articles/4-emotions-that-wreck-accounts/` | จิตวิทยาการลงทุน: คุม 4 อารมณ์ก่อนพอร์ตพัง | จิตวิทยาการลงทุนและการเทรดเริ่มจากการคุม 4 อารมณ์หลัก กลัว โลภ หวัง แค้น ดูสัญญาณทางร่างกายและวิธีตัดวงจรก่อนกดออเดอร์ใน 3 นาที | `ART-01` (จิตวิทยาการเทรดคืออะไร)<br>`ART-03` (หยุดอาการ FOMO ไล่ราคา)<br>`ART-04` (หยุดวงจร Revenge Trading) | Published (variant) |
| **ART-03** | Cluster | PL2 | FOMO ในการเทรด | `fomo ในการเทรด คือ` | 1/10 | **P1** | 4 | `/articles/fomo-trading-how-to-stop/` | FOMO ในการเทรด: วิธีหยุดไล่ราคาติดดอย | FOMO ในการเทรดคืออะไร เกิดจากกลไกสมองส่วนไหน และจะหยุดนิสัยไล่ราคาตามแท่งเขียวได้อย่างไร ด้วยกฎรอราคาย้อนกลับที่ใช้ได้จริงหน้ากราฟ | `ART-02` (จิตวิทยาการลงทุน 4 อารมณ์)<br>`ART-04` (หยุด Revenge Trading)<br>`ART-09` (สร้างกฎวินัยการเทรด) | Planned |
| **ART-04** | Cluster | PL2 | Revenge Trading | `revenge trading คือ` | 1/10 | **P2** | 5 | `/articles/revenge-trading-stop-the-cycle/` | Revenge Trading: วิธีหยุดวงจรเทรดแก้มือ | Revenge Trading คืออะไร สังเกตอาการเริ่มต้นอย่างไรเมื่อขาดทุนติดกัน และวิธีติดตั้งกฎหยุดเทรดอัตโนมัติไม่ให้พอร์ตพังยับภายในคืนเดียว | `ART-02` (จิตวิทยาการลงทุน 4 อารมณ์)<br>`ART-11` (แผนฟื้นฟูหลังล้างพอร์ต)<br>`ART-05` (แก้ปัญหา Overtrading) | Planned |
| **ART-05** | Cluster | PL3 | Overtrading | `overtrading คือ` | 1/10 | **P2** | 3 | `/articles/overtrading-signs-and-fix/` | Overtrading: ทำไมยิ่งเทรดเยอะยิ่งขาดทุน | Overtrading คืออะไร เช็กสัญญาณเตือนของคนเสพติดการเข้าออเดอร์ ดูตัวเลขค่าคอมมิชชันที่กัดกินกำไร พร้อมตารางกิจวัตรลดจำนวนไม้อย่างมีระบบ | `ART-10` (คู่มือบันทึกการเทรด)<br>`ART-09` (สร้างวินัยการเทรด)<br>`ART-03` (หยุดอาการ FOMO) | Published (variant) |
| **ART-06** | Cluster | PL1 | Loss Aversion | `คัทลอส คือ` | 5/10 | **P1** | 7 | `/articles/loss-aversion-cut-losses/` | คัทลอส คืออะไร: ทำไมทนดอยได้แต่รีบขายหมู | คัทลอส คืออะไร ทำไมสมองมนุษย์ถึงยอมทนติดลบหนักได้นานแต่รีบปิดกำไรนิดเดียว เรียนรู้หลัก Prospect Theory และวิธีตั้ง Stop Loss ตามค่า R | `ART-01` (จิตวิทยาการเทรดคืออะไร)<br>`ART-12` (คิดแบบความน่าจะเป็น)<br>`ART-07` (รู้ทันอคติในการเทรด) | Planned |
| **ART-07** | Cluster | PL1 | Confirmation Bias | `อคติในการเทรด` | 0/10 | **P3** | 8 | `/articles/confirmation-bias-trading/` | อคติในการเทรด: หยุดเข้าข้างกราฟจนพอร์ตพัง | อคติในการเทรด (Confirmation Bias) ทำให้เราเลือกเสพแต่ข้อมูลที่เข้าข้างตัวเอง รู้ทันสัญญาณหลงรักสถานะและวิธีมองกราฟอย่างเป็นกลาง | `ART-01` (จิตวิทยาการเทรดคืออะไร)<br>`ART-06` (หลักคิดเรื่องการคัทลอส)<br>`ART-10` (จดบันทึกการเทรด) | Planned |
| **ART-08** | Cluster | PL2 | ความกลัวในการเทรด | `กลัวการเทรด` | 0/10 | **P2** | 6 | `/articles/fear-in-trading/` | กลัวการเทรด: แก้อาการมือสั่นก่อนกดออเดอร์ | กลัวการเทรดจนมือสั่นและลังเลไม่กล้าเข้าตามระบบเกิดจากอะไร ดูความสัมพันธ์ระหว่างขนาดไม้กับระดับความเครียด พร้อมวิธีคำนวณล็อตให้กดได้อย่างสงบ | `ART-02` (จิตวิทยาการลงทุน 4 อารมณ์)<br>`ART-16` (ถือออเดอร์ข้ามคืนไม่แพนิค)<br>`ART-06` (ตั้งจุดคัทลอสที่สบายใจ) | Planned |
| **ART-09** | Cluster | PL3 | วินัยการเทรด | `วินัยการเทรด` | 1/10 | **P2** | 9 | `/articles/trading-discipline-rules/` | วินัยการเทรด: สร้างกฎให้ทำตามแผนได้จริง | วินัยการเทรดสร้างได้อย่างไร ทำไมการใช้พลังใจฝืนบังคับตัวเองถึงล้มเหลวเสมอ พร้อมวิธีออกแบบสภาพแวดล้อมและกฎเหล็ก 5 ข้อที่ทำตามได้จริงทุกวัน | `ART-10` (วางแผนและบันทึกการเทรด)<br>`ART-15` (10 กฎการเทรด)<br>`ART-05` (ลดอาการ Overtrading) | Planned |
| **ART-10** | Pillar | PL3 | Trading Plan & Journal | `บันทึกการเทรด` | 4/10 | **P1** | 10 | `/articles/trading-plan-and-journal/` | บันทึกการเทรด: คู่มือวางแผนและจดบันทึก | บันทึกการเทรดควรจดอะไรเพิ่มเติมนอกเหนือจากตัวเลขกำไรขาดทุน แจกโครงสร้างแผนการเทรด 1 หน้าและวิธีอ่านบันทึกเพื่ออุดรอยรั่วทางอารมณ์ของพอร์ต | `ART-01` (จิตวิทยาการเทรดคืออะไร)<br>`ART-09` (สร้างวินัยการเทรด)<br>`ART-05` (เช็กสถิติ Overtrading) | Planned |
| **ART-11** | Cluster | PL1 | ฟื้นฟูหลังล้างพอร์ต | `ล้างพอร์ต` | 4/10 | **P1** | 11 | `/articles/drawdown-recovery-90-days/` | ล้างพอร์ตแล้วทำไงดี: แผนฟื้นฟู 90 วัน | ล้างพอร์ตแล้วควรหยุดพักนานแค่ไหน จะประเมินอย่างไรว่าสภาพจิตใจพร้อมกลับเข้าตลาด พร้อมแผนฟื้นฟู 90 วันแบบ 3 เฟสที่ช่วยให้กลับมาอย่างปลอดภัย | `ART-01` (จิตวิทยาการเทรดคืออะไร)<br>`ART-04` (หยุดวงจร Revenge Trading)<br>`ART-10` (เริ่มจดบันทึกการเทรดใหม่) | Published (variant) |
| **ART-12** | Cluster | PL1 | Probabilistic Thinking | `คิดแบบความน่าจะเป็น` | 0/10 | **P3** | 12 | `/articles/probabilistic-thinking-trading/` | คิดแบบความน่าจะเป็น: แพ้ 60% แต่ยังกำไร | คิดแบบความน่าจะเป็นในการเทรดคืออะไร ทำไมแพ้ 6 ไม้จาก 10 ไม้ยังทำกำไรได้ เรียนรู้วิธีคำนวณ Expectancy และประเมินผลลัพธ์เป็นชุด 100 ออเดอร์ | `ART-01` (จิตวิทยาการเทรดคืออะไร)<br>`ART-06` (เข้าใจหลักการคัทลอส)<br>`ART-17` (รับมือ Drawdown ไซด์เวย์) | Planned |
| **ART-13** | Bridge | PL1, PL3 | กับดักมือใหม่เน้นกราฟลืมใจ | `เทรดหุ้น มือใหม่` | 10/10 | **P1** | Sales | `/articles/why-good-traders-lose/` | เทรดหุ้น มือใหม่: ทำไมรู้กราฟแล้วยังขาดทุน | เทรดหุ้น มือใหม่มักทุ่มเวลาเรียนอินดิเคเตอร์แต่ยังขาดทุน เพราะ 80% ของผลลัพธ์อยู่ที่จิตวิทยาและการคุมขนาดไม้ ดูจุดบอดที่กราฟบอกคุณไม่ได้ | `ART-01` (จิตวิทยาการเทรดคืออะไร)<br>`ART-10` (วางแผนและบันทึกการเทรด)<br>`ART-14` (รีวิวหนังสือจิตวิทยาการเทรด) | Planned |
| **ART-14** | Bridge | PL1 | รีวิวหนังสือจิตวิทยาการเทรด | `หนังสือจิตวิทยาการเทรด` | 1/10 | **P2** | Sales | `/articles/trading-psychology-books-review/` | หนังสือจิตวิทยาการเทรด: เล่มไหนเหมาะกับคุณ | รีวิวหนังสือจิตวิทยาการเทรด 5 เล่มดัง เปรียบเทียบจุดเด่นข้อจำกัดว่าเล่มไหนเหมาะกับมือใหม่ คนเทรดจริง และคนที่มองหาคู่มือลงมือทำภาษาไทย | `ART-01` (จิตวิทยาการเทรดคืออะไร)<br>`ART-13` (กับดักเทรดหุ้นมือใหม่)<br>`ART-12` (คิดแบบความน่าจะเป็น) | Planned |
| **ART-15** | Bridge | PL3 | 10 กฎเหล็กนักเทรด 1% | `กฎการเทรด` | 2/10 | **P2** | Sales | `/articles/10-trading-rules/` | กฎการเทรด 10 ข้อที่ทำให้รอดในทุกสภาวะ | กฎการเทรด 10 ข้อที่นักเทรดมืออาชีพใช้รักษาเงินต้นไม่ว่าตลาดจะเป็นขาขึ้น ขาลง หรือไซด์เวย์ พร้อมแนวทางนำกฎไปใช้จริงในแผนเทรดประจำวัน | `ART-10` (คู่มือบันทึกการเทรด)<br>`ART-09` (สร้างวินัยการเทรด)<br>`ART-13` (กับดักเทรดหุ้นมือใหม่) | Planned |
| **ART-16** | Cluster | PL2 | ถือออเดอร์ข้ามคืน | `ถือออเดอร์ข้ามคืน` | 0/10 | **P3** | 13 | `/articles/overnight-holding-psychology/` | ถือออเดอร์ข้ามคืน: วิธีคุมใจไม่ให้แพนิค | ถือออเดอร์ข้ามคืนแล้วนอนไม่หลับต้องตื่นมาเช็กกราฟกลางดึก แก้ที่ขนาดไม้ก่อนเสมอ ดูสูตรคำนวณล็อตสำหรับ Swing Trade และเช็กลิสต์ก่อนเข้านอน | `ART-02` (จิตวิทยาการลงทุน 4 อารมณ์)<br>`ART-08` (จัดการความกลัวในการเทรด)<br>`ART-17` (รับมือตลาดไซด์เวย์) | Planned |
| **ART-17** | Cluster | PL3 | Drawdown ตลาดไซด์เวย์ | `drawdown ตลาดไซด์เวย์` | 0/10 | **P3** | 14 | `/articles/sideways-market-drawdown/` | Drawdown ตลาดไซด์เวย์: กติกาลดขนาดไม้ | Drawdown ช่วงตลาดไซด์เวย์ทำให้ระบบตามเทรนด์โดนสับขาหลอกติดกัน ดูวิธีแยกแยะว่าช่วงนี้ระบบพังหรือแค่ตลาดไม่เอื้อ พร้อมกติกาลดขนาดไม้รักษาทุน | `ART-10` (วางแผนและบันทึกการเทรด)<br>`ART-12` (คิดแบบความน่าจะเป็น)<br>`ART-16` (ถือออเดอร์ข้ามคืน) | Planned |
| **ART-18** | Cluster | PL3 | เทรดหลาย Timeframe | `เทรดหลาย timeframe` | 0/10 | **P3** | 15 | `/articles/multi-timeframe-discipline/` | เทรดหลาย Timeframe: วิธีไม่ให้สับสนสัญญาณ | เทรดหลาย Timeframe แล้วเกิดอาการลังเลเปลี่ยนแผนกลางทางทุกครั้ง เพราะขาดลำดับชั้นข้อมูล ดูวิธีกำหนด TF หลัก-รอง และกฎห้ามแก้แผนหน้างาน | `ART-10` (วางแผนและบันทึกการเทรด)<br>`ART-09` (สร้างวินัยการเทรด)<br>`ART-03` (หยุดอาการ FOMO) | Planned |

### FAQ 3 ข้อ + รูปประกอบ (TH)

| ID | FAQ 1 | FAQ 2 | FAQ 3 | รูปที่ต้องใช้ |
| :--- | :--- | :--- | :--- | :--- |
| ART-01 | จิตวิทยาการเทรดต่างจากเทคนิคอลอย่างไร | ต้องเทรดกี่ปีจึงจะคุมอารมณ์ได้ | คนที่เทรดเก่งแล้วยังขาดทุนเพราะอะไร | แผนภาพ 3 ระดับ (mind map) |
| ART-02 | อารมณ์ไหนทำลายพอร์ตมากที่สุด | ทำไมความกลัวแพ้แล้วยังเทรดต่อ | แยกอารมณ์ออกจากสัญญาณกราฟได้อย่างไร | ภาพ 4 อารมณ์ + กราฟจุดเข้า |
| ART-03 | FOMO ต่างจากความมั่นใจอย่างไร | ไล่ราคาแล้วติดดอย แก้ยังไง | ตั้งกฎรอราคาย้อนกลับได้จริงไหม | กราฟไล่ราคา 15m + จุดที่ควรอด |
| ART-04 | อาการเริ่มต้นของ revenge trading | ขาดทุนติดกันกี่ไม้ควรหยุด | หยุดเทรดแล้วรู้สึกผิด แก้ยังไง | บันทึกเทรดช่วงแก้มือ (ปิดตัวเลข) |
| ART-05 | เทรดวันละกี่ไม้ถือว่าโอเวอร์ | ค่าคอมกินกำไรจริงไหม | ลดจำนวนไม้แล้วรู้สึกพลาดโอกาส ทำไง | สถิติจำนวนไม้/วัน เทียบกำไรสุทธิ |
| ART-06 | ทำไมทนติดลบได้นานแต่กำไรนิดเดียวรีบปิด | คัทลอสแล้วราคาเด้งกลับ ทำไงไม่ให้เสียใจ | ตั้ง SL ตามอะไรจึงไม่ถูกสะบัด | กราฟทนดอย vs คัทลอส + ตัวเลข R |
| ART-07 | หลงรักสถานะสังเกตได้อย่างไร | หาข่าวเข้าข้างตัวเองผิดตรงไหน | ทำให้ตัวเองเป็นกลางหน้ากราฟได้จริงไหม | ภาพ 2 คอลัมน์ ข่าวดี/ข่าวร้าย |
| ART-08 | มือสั่นก่อนกดออเดอร์เกิดจากอะไร | Position size เกี่ยวกับความกลัวอย่างไร | กลัวจนไม่กล้าเข้าตามระบบ แก้ยังไง | ภาพขนาดไม้ 3 ระดับ + ระดับเครียด |
| ART-09 | วินัยสร้างได้จริงหรือต้องมีพรสวรรค์ | ทำตามแผนได้ 3 วันแล้วหลุด แก้ยังไง | ต้องมีกฎกี่ข้อจึงพอดี | ตารางกฎ 5 ข้อที่ใช้จริง |
| ART-10 | แผนเทรดที่ดีต้องมีอะไรบ้าง | บันทึกการเทรดควรจดอะไรเพิ่มจากตัวเลข | ใช้ Notion หรือ Excel ดีกว่า | เทมเพลตแผน 1 หน้า + ตัวอย่างกรอก |
| ART-11 | ล้างพอร์ตแล้วควรพักเทรดนานแค่ไหน | จะรู้ได้ไงว่าพร้อมกลับเข้าตลาด | จัดการความรู้สึกผิดหวังหลังพอร์ตแตกยังไง | ไทม์ไลน์ 90 วัน 3 เฟส |
| ART-12 | แพ้ติดกันกี่ไม้ถือว่าปกติทางสถิติ | Win rate ต่ำกว่า 50% กำไรได้จริงไหม | คำนวณ expectancy เองได้ไหม | ตารางจำลองผล 100 ไม้ |
| ART-13 | เก่งกราฟแล้วยังเสียเงินเพราะอะไร | ควรแก้ที่จิตวิทยาหรือเทคนิคก่อน | คู่มือ PDF ต่างจากคอร์สอย่างไร | อินโฟกราฟิก 20% เทคนิค / 80% จิตวิทยา |
| ART-14 | Trading in the Zone เหมาะกับมือใหม่ไหม | หนังสือไทยเล่มไหนอ่านแล้วใช้ได้จริง | ควรเริ่มเล่มไหนก่อนถ้าเวลาจำกัด | ภาพเปรียบเทียบหนังสือ 5 เล่ม |
| ART-15 | กฎข้อไหนสำคัญที่สุดสำหรับมือใหม่ | ต้องใช้นานแค่ไหนกว่าจะเป็นนิสัย | กฎข้อไหนคนรู้แต่ชอบละเมิด | การ์ดสรุป 10 กฎ |
| ART-16 | นอนไม่หลับเพราะถือข้ามคืน แก้ยังไง | ขนาดไม้เท่าไรจึงถือข้ามวันได้ | ควรปิดก่อนข่าวสำคัญไหม | กราฟ Swing + เช็กลิสต์ก่อนนอน |
| ART-17 | ขาดทุนติดกันกี่ไม้จึงลดขนาด | ดูอย่างไรว่าตลาดไซด์เวย์ | แยกระบบพังกับตลาดไม่เข้ากันยังไง | กราฟ sideways + ตารางลดไม้ |
| ART-18 | ควรเริ่มวิเคราะห์จาก TF ไหนก่อน | TF เล็กขัด TF ใหญ่ เชื่ออันไหน | ใช้กี่ TF จึงพอดี | ภาพ TF 4 ระดับซ้อนกัน |

---

## 3_EN_v3.5 (18 Articles — Updated Priority & Outcome-Driven Titles)

| ID | Tier | Pillar | Topic | Primary KW | Signal | Priority | Ch. | Slug | Title (≤60) | Meta (120–155) | Silo links + TH pair |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **EN-PSY-001** | Pillar | PL1 | Mastering Trading Psychology | `trading psychology` | 10/10 | **P1** | Ch. 1 | `/en/articles/trading-psychology-guide/` | Trading Psychology: 3 Levels of Mastery | What trading psychology is, why it beats indicators, and the three levels that separate survivors from blown accounts, with a pre-trade drill. | Links: `EN-002`, `EN-010`, `EN-006`<br>TH: `ART-01` |
| **EN-PSY-002** | Pillar | PL2 | The 4 Destructive Emotions | `emotions in trading` | 10/10 | **P1** | Ch. 2 | `/en/articles/4-emotions-that-wreck-accounts/` | The 4 Emotions That Destroy Trading Accounts | Fear, greed, hope and revenge, how each one shows up in your body, and a three-minute drill to break the loop before you click. | Links: `EN-001`, `EN-003`, `EN-004`<br>TH: `ART-02` |
| **EN-PSY-003** | Cluster | PL2 | How to Stop FOMO | `fomo in trading` | 10/10 | **P1** | Ch. 4 | `/en/articles/fomo-trading-how-to-stop/` | How to Stop FOMO in Trading (Practical Steps) | FOMO in trading explained: why you chase green candles, what it costs, and the waiting rules that stop the pattern for good. | Links: `EN-002`, `EN-004`, `EN-009`<br>TH: `ART-03` |
| **EN-PSY-004** | Cluster | PL2 | Revenge Trading | `revenge trading` | 10/10 | **P2** | Ch. 5 | `/en/articles/revenge-trading-stop-the-cycle/` | Revenge Trading: How to Break the Cycle | Revenge trading anatomy, the early warning signs, and a stop-trading circuit breaker that protects your account from one bad night. | Links: `EN-002`, `EN-011`, `EN-005`<br>TH: `ART-04` |
| **EN-PSY-005** | Cluster | PL3 | Overtrading | `overtrading` | 10/10 | **P2** | Ch. 3 | `/en/articles/overtrading-signs-and-fix/` | Overtrading: Why Trading More Loses More | Overtrading signs, the commission math, a daily trade cap, and a routine that cuts trade count without cutting opportunity. | Links: `EN-010`, `EN-009`, `EN-003`<br>TH: `ART-05` |
| **EN-PSY-006** | Cluster | PL1 | Loss Aversion | `loss aversion trading` | 7/10 | **P1** | Ch. 7 | `/en/articles/loss-aversion-cut-losses/` | Loss Aversion: Why You Hold Losers Too Long | Prospect theory explains why holding a losing trade feels safer than taking a small loss, and how R-multiple rules fix it. | Links: `EN-001`, `EN-012`, `EN-007`<br>TH: `ART-06` |
| **EN-PSY-007** | Cluster | PL1 | Confirmation Bias | `confirmation bias trading` | 5/10 | **P3** | Ch. 8 | `/en/articles/confirmation-bias-trading/` | Confirmation Bias: Stop Marrying Your Trades | How confirmation bias turns analysis into an echo chamber, the signs you are married to a position, and a process to stay neutral. | Links: `EN-001`, `EN-006`, `EN-010`<br>TH: `ART-07` |
| **EN-PSY-008** | Cluster | PL2 | Fear in Trading | `fear in trading` | 10/10 | **P2** | Ch. 6 | `/en/articles/fear-in-trading/` | Fear in Trading: How to Stop Hesitating | Trading fear comes from position size, not volatility. Learn the body checklist and sizing rules that make entries calm. | Links: `EN-002`, `EN-016`, `EN-006`<br>TH: `ART-08` |
| **EN-PSY-009** | Cluster | PL3 | Trading Discipline | `trading discipline` | 10/10 | **P2** | Ch. 9 | `/en/articles/trading-discipline-rules/` | Trading Discipline: Build Rules You Follow | Discipline is a system, not willpower. Design five rules you can actually keep, build the environment, and stop relying on motivation. | Links: `EN-010`, `EN-015`, `EN-005`<br>TH: `ART-09` |
| **EN-PSY-010** | Pillar | PL3 | Trading Plan & Journal | `trading journal` | 10/10 | **P1** | Ch. 10 | `/en/articles/trading-plan-and-journal/` | Trading Plan & Journal: A Practical Template | A one-page trading plan and a five-field journal that take minutes a day and show exactly where your edge leaks. Start today. | Links: `EN-001`, `EN-009`, `EN-005`<br>TH: `ART-10` |
| **EN-PSY-011** | Cluster | PL1 | Drawdown Recovery | `blown trading account` | 10/10 | **P1** | Ch. 11 | `/en/articles/drawdown-recovery-90-days/` | Blown Account? The 90-Day Recovery Plan | How long to stay out after blowing an account, how to know you are ready to return, and a three-phase 90-day plan that works. | Links: `EN-001`, `EN-004`, `EN-010`<br>TH: `ART-11` |
| **EN-PSY-012** | Cluster | PL1 | Probabilistic Thinking | `probabilistic thinking trading` | 3/10 | **P3** | Ch. 12 | `/en/articles/probabilistic-thinking-trading/` | Probabilistic Thinking: Win With a 40% Rate | Why losing six of ten trades can still be profitable, how to calculate expectancy, and how to judge results in batches of 100. | Links: `EN-001`, `EN-006`, `EN-017`<br>TH: `ART-12` |
| **EN-PSY-013** | Bridge | PL1, PL3 | Why Good Traders Lose | `why traders fail` | 10/10 | **P1** | Sales | `/en/articles/why-good-traders-lose/` | Why Good Traders Still Lose Money | Technical analysis is 20% of the result. See where the other 80% hides and what to fix before your next trade, step by step. | Links: `EN-001`, `EN-010`, `EN-014`<br>TH: `ART-13` |
| **EN-PSY-014** | Bridge | PL1 | Best Psychology Books | `best trading psychology books` | 10/10 | **P2** | Sales | `/en/articles/trading-psychology-books-review/` | Best Trading Psychology Books (Reviewed) | Five trading psychology books compared: which suits beginners, which suits active traders, and which actually changes behaviour. | Links: `EN-001`, `EN-013`, `EN-012`<br>TH: `ART-14` |
| **EN-PSY-015** | Bridge | PL3 | 10 Golden Rules | `trading psychology rules` | 4/10 | **P2** | Sales | `/en/articles/10-trading-rules/` | 10 Trading Rules That Keep You Alive | Ten rules professionals use to protect capital in trending, falling and sideways markets, plus a printable card you can keep. | Links: `EN-010`, `EN-009`, `EN-013`<br>TH: `ART-15` |
| **EN-PSY-016** | Cluster | PL2 | Overnight Holding | `overnight holding psychology trading` | 0/10 | **P3** | Ch. 13 | `/en/articles/overnight-holding-psychology/` | Overnight Holding: Sleep Through Volatility | Overnight anxiety is a sizing problem. Learn the swing position formula and the pre-sleep checklist that ends 3am chart checks. | Links: `EN-002`, `EN-008`, `EN-017`<br>TH: `ART-16` |
| **EN-PSY-017** | Cluster | PL3 | Choppy Market Drawdowns | `choppy market trading psychology` | 0/10 | **P3** | Ch. 14 | `/en/articles/sideways-market-drawdown/` | Sideways Market Drawdown: Position Rules | How to tell normal drawdown from a broken system in ranging markets, and the rules for cutting size before damage compounds. | Links: `EN-010`, `EN-012`, `EN-016`<br>TH: `ART-17` |
| **EN-PSY-018** | Cluster | PL3 | Multi-Timeframe Discipline | `multi timeframe trading discipline` | 0/10 | **P3** | Ch. 15 | `/en/articles/multi-timeframe-discipline/` | Multi-Timeframe Discipline: End Chart Paralysis | A fixed top-down timeframe hierarchy, the rule for conflicting signals, and why plan changes mid-trade cost more than bad entries. | Links: `EN-010`, `EN-009`, `EN-003`<br>TH: `ART-18` |

---

## 4_CTA_v3.5 (Two-Tier Conversion Funnel)

> **กฎ Two-Tier CTA (อัปเดต 2026-12-07 — หน้า `/checklist/` มีจริงแล้ว):**
> - **TOFU / MOFU (`ART-01`–`10`, `ART-16`–`18`):** Primary → **`/checklist/`** (เช็กลิสต์ 15 ข้อ พิมพ์/บันทึก PDF ได้) + ลิงก์รอง `/sample/` (บทที่ 1 ตัวอย่าง)
> - **BOFU (`ART-11`–`15`):** Primary → **`/products/`** (คู่มือ PDF ฿490)
>
> ห้ามสัญญาไฟล์หรือของแถมที่ไม่มีอยู่จริงบนหน้าที่ลิงก์ไป

| Article | Funnel | Primary Destination | จุดขายที่อ้าง | ตำแหน่ง | ข้อความ Primary CTA (TH) | ข้อความ Primary CTA (EN) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| ART-01 | TOFU | `/checklist/` | บทที่ 1 | Mid + End | ดาวน์โหลด **เช็กลิสต์ 15 ข้อก่อนกดออเดอร์** ฟรี (หรืออ่านบทที่ 1 ตัวอย่าง) | Download the **15-point pre-trade checklist** free (or read Chapter 1) |
| ART-02 | MOFU | `/checklist/` | บทที่ 2 | In-text + End | รับเช็กลิสต์ก่อนกดออเดอร์ฟรี แล้วดูบทที่ 2 เรื่อง 4 อารมณ์ในคู่มือ | Get the free pre-trade checklist, then see Chapter 2 on the 4 emotions |
| ART-03 | MOFU | `/checklist/` | บทที่ 4 | Mid Callout | เช็ก 15 ข้อก่อนกดออเดอร์ (ฟรี) — บทที่ 4 อธิบายศิลปะการรอคอย | Run the free 15-point check — Chapter 4 explains the sniper's patience |
| ART-04 | MOFU | `/checklist/` | บทที่ 5 | End Highlight | รับเช็กลิสต์หยุดเทรดฟรี — บทที่ 5 คือ Circuit Breaker ฉบับเต็ม | Free stop-trading checklist — Chapter 5 is the full circuit breaker |
| ART-05 | MOFU | `/checklist/` | บทที่ 3 | In-text + End | ดาวน์โหลดเช็กลิสต์ฟรี เพื่อลดไม้เกินจำเป็น — บทที่ 3 คือ Routine นักล่า | Free checklist to cut overtrading — Chapter 3 is the hunter's routine |
| ART-06 | MOFU | `/checklist/` | บทที่ 7 | End + กราฟ | เช็กก่อนตัด SL ทุกครั้ง (ฟรี) — บทที่ 7 อธิบาย Prospect Theory | Check before you move a stop (free) — Chapter 7 covers prospect theory |
| ART-07 | MOFU | `/checklist/` | บทที่ 8 | Mid Box | ใช้เช็กลิสต์ฟรีกันการเข้าข้างตัวเอง — บทที่ 8 คือ 12 กับดักอคติ | Use the free checklist against bias — Chapter 8 lists 12 traps |
| ART-08 | MOFU | `/checklist/` | บทที่ 6 | Mid Callout | มือสั่นไหม? ลองเช็กลิสต์ฟรีก่อนกด — บทที่ 6 คือ Somatic Trading | Hands shaking? Run the free checklist — Chapter 6 is somatic trading |
| ART-09 | MOFU | `/checklist/` | บทที่ 9 | Mid Focus | ดาวน์โหลดเช็กลิสต์ฟรี แล้วต่อยอดด้วย Discipline OS ในบทที่ 9 | Get the free checklist, then build the Discipline OS in Chapter 9 |
| ART-10 | MOFU | `/checklist/` | บทที่ 10 | Download Box | เริ่มจากเช็กลิสต์ฟรี แล้วใช้เทมเพลตแผนและบันทึกในบทที่ 10 | Start with the free checklist, then use the plan & journal in Chapter 10 |
| ART-11 | BOFU | `/products/` | บทที่ 11 | Empathy Callout | คู่มือ PDF 15 บท — บทที่ 11 แผนฟื้นฟู 90 วันหลังล้างพอร์ต (฿490) | PDF handbook — Chapter 11: the 90-day recovery plan (฿490) |
| ART-12 | BOFU | `/products/` | บทที่ 12 | Text + End | คู่มือ PDF 15 บท — บทที่ 12 คิดแบบคาสิโนและวัด edge (฿490) | PDF handbook — Chapter 12: think like the house (฿490) |
| ART-13 | BOFU | `/products/` | ทั้งเล่ม | Hero + End | คู่มือ PDF 15 บท + Notion Journal: เติมอีก 80% ที่กราฟให้ไม่ได้ (฿490) | 15-chapter PDF + Notion journal: the missing 80% (฿490) |
| ART-14 | BOFU | `/products/` | ทั้งเล่ม | Comparison | ดูสารบัญ 15 บท และอ่านบทที่ 1 ฟรีก่อนตัดสินใจ (฿490) | See all 15 chapters and read Chapter 1 free before buying |
| ART-15 | BOFU | `/products/` | ทั้งเล่ม | Sticky + End | คู่มือ PDF + การ์ด 10 กฎ + Pre-Trade Checklist ในชุดเดียว (฿490) | PDF handbook + 10-rule card + pre-trade checklist (฿490) |
| ART-16 | MOFU | `/checklist/` | บทที่ 13 | Mid Sizing | เช็กลิสต์ฟรีสำหรับ Swing Trader — บทที่ 13 คือถือออเดอร์ข้ามคืน | Free checklist for swing traders — Chapter 13 covers overnight holds |
| ART-17 | MOFU | `/checklist/` | บทที่ 14 | Mid + End | เช็กขนาดไม้ก่อนกด (ฟรี) — บทที่ 14 คือ Drawdown ในตลาดไซด์เวย์ | Check your size (free) — Chapter 14 covers sideways drawdowns |
| ART-18 | MOFU | `/checklist/` | บทที่ 15 | Text + End | ใช้เช็กลิสต์ฟรีคุมวินัยหลาย TF — บทที่ 15 คือ Multi-Timeframe hierarchy | Use the free checklist for multi-TF discipline — Chapter 15 has the hierarchy |

---

## 5_Calendar_18w (Adjusted Priority Sequence)

| สัปดาห์ | เริ่ม (จันทร์) | TH | EN | Priority | เป้าหมาย |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2026-12-15 | ART-01 | EN-PSY-001 | **P1** | Pillar 1 — เปิดตัว + วางโครง Hub `/articles/` |
| 2 | 2026-12-22 | ART-06 | EN-PSY-006 | **P1** | KW 5/10 (คัทลอส) — intent สูง |
| 3 | 2026-12-29 | ART-10 | EN-PSY-010 | **P1** | Pillar 3 — ชู Notion template |
| 4 | 2027-01-05 | ART-11 | EN-PSY-011 | **P1** | KW 4/10 (ล้างพอร์ต) — conversion สูง |
| 5 | 2027-01-12 | ART-02 | EN-PSY-002 | **P1** | Pillar 2 — KW 2/10 (จิตวิทยาการลงทุน) |
| 6 | 2027-01-19 | ART-03 | EN-PSY-003 | **P1** | **เลื่อนขึ้น P1:** FOMO (EN 10/10, TH 1/10) |
| 7 | 2027-01-26 | ART-13 | EN-PSY-013 | **P1** | Bridge — KW 10/10 (เทรดหุ้น มือใหม่) |
| 8 | 2027-02-02 | ART-15 | EN-PSY-015 | **P2** | Bridge — 10 กฎ ปิดการขาย |
| 9 | 2027-02-09 | ART-04 | EN-PSY-004 | **P2** | Revenge (EN 10/10) |
| 10 | 2027-02-16 | ART-05 | EN-PSY-005 | **P2** | Overtrading (EN 10/10) |
| 11 | 2027-02-23 | ART-09 | EN-PSY-009 | **P2** | วินัย (EN 10/10) |
| 12 | 2027-03-02 | ART-14 | EN-PSY-014 | **P2** | Bridge — รีวิวหนังสือ |
| 13 | 2027-03-09 | ART-08 | EN-PSY-008 | **P2** | ความกลัว (EN 10/10) |
| 14 | 2027-03-16 | ART-07 | EN-PSY-007 | **P3** | อคติ (TH 0, EN 5) |
| 15 | 2027-03-23 | ART-12 | EN-PSY-012 | **P3** | Probabilistic (EN 3) |
| 16 | 2027-03-30 | ART-16 | EN-PSY-016 | **P3** | ถือข้ามคืน (0) |
| 17 | 2027-04-06 | ART-17 | EN-PSY-017 | **P3** | Drawdown ไซด์เวย์ (0) |
| 18 | 2027-04-13 | ART-18 | EN-PSY-018 | **P3** | Multi-TF (0) |

---

## 6_Technical_EEAT_KPI (YMYL Hardening)

### 1. Hub Architecture & Internal Link Depth
- **หน้า `/articles/` และ `/en/articles/`:** ต้องจัดหมวดหมู่ตาม 3 Pillar (`PL1: Mindset & Bias`, `PL2: Emotions & Execution`, `PL3: Systems & Discipline`) เพื่อลด Click Depth ให้ทุกบทความอยู่ห่างจากหน้าแรก **ไม่เกิน 2 คลิก** และฝัง `CollectionPage` + `ItemList` Schema
- **กฎการวาง Internal Link ในเนื้อหา:** ลิงก์แรกในบทความ (ช่วง 25% แรกของเนื้อหา) ต้องชี้กลับไปหา Pillar แม่ของตนเอง (`ART-01`, `ART-02`, หรือ `ART-10`) เสมอ ส่วนอีก 2 ลิงก์วางในเนื้อหาช่วงกลางและท้าย

### 2. E-E-A-T / YMYL Proof
- **หน้า `/author/` + `/en/author/`:** แยกจาก `/about` ระบุประสบการณ์การเทรดจริง การออกแบบระบบบันทึกวินัย **หมวด Editorial Standards & Sources** (การอ้างอิงหลักจิตวิทยาพฤติกรรม เช่น Prospect Theory, Cognitive Biases) และ **Non-Advisory Disclosure** (ไม่ใช่ที่ปรึกษาการลงทุนที่ได้รับใบอนุญาต)
- **First-hand proof:** ทุกบทความมีภาพถ่าย/ทำเอง ≥1 ภาพ (กราฟจุดเข้า-ออก, บันทึกเทรดที่ปิดเลขบัญชี, mind map)
- **Risk disclaimer:** กล่องท้ายทุกบทความ + หน้า Sales Page + หน้า `/sample/`

### 3. JSON-LD (ตัวอย่างบทความ — เพิ่ม `sameAs` & `knowsAbout`)
```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Article",
      "headline": "{{TITLE}}",
      "description": "{{META}}",
      "inLanguage": "th",
      "image": ["{{OG_IMAGE_URL}}"],
      "datePublished": "{{YYYY-MM-DD}}",
      "dateModified": "{{YYYY-MM-DD}}",
      "author": {
        "@type": "Person",
        "name": "{{AUTHOR}}",
        "url": "https://calmbeforeclick.vichayaphong6365.workers.dev/author/",
        "knowsAbout": ["Trading Psychology", "Behavioral Finance", "Risk Management", "Trading Discipline"],
        "sameAs": ["{{AUTHOR_SOCIAL_OR_PROFILE_URL}}"]
      },
      "publisher": {
        "@type": "Organization",
        "name": "CalmBeforeClick",
        "url": "https://calmbeforeclick.vichayaphong6365.workers.dev/"
      },
      "mainEntityOfPage": { "@type": "WebPage", "@id": "{{CANONICAL}}" }
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        { "@type": "ListItem", "position": 1, "name": "หน้าแรก", "item": "https://calmbeforeclick.vichayaphong6365.workers.dev/" },
        { "@type": "ListItem", "position": 2, "name": "บทความ", "item": "https://calmbeforeclick.vichayaphong6365.workers.dev/articles/" },
        { "@type": "ListItem", "position": 3, "name": "{{H1}}", "item": "{{CANONICAL}}" }
      ]
    },
    {
      "@type": "FAQPage",
      "mainEntity": [
        { "@type": "Question", "name": "{{FAQ_1_Q}}",
          "acceptedAnswer": { "@type": "Answer", "text": "{{FAQ_1_A}}" } },
        { "@type": "Question", "name": "{{FAQ_2_Q}}",
          "acceptedAnswer": { "@type": "Answer", "text": "{{FAQ_2_A}}" } },
        { "@type": "Question", "name": "{{FAQ_3_Q}}",
          "acceptedAnswer": { "@type": "Answer", "text": "{{FAQ_3_A}}" } }
      ]
    }
  ]
}
```
*หน้า `/products/` ใช้ `Product` + `Offer` ราคา `490` `THB` (ยังไม่กำหนด USD)*
> **คำเตือน `sameAs`:** ใส่เฉพาะโปรไฟล์ที่มีตัวตนจริงเท่านั้น — ปัจจุบันบัญชี `youtube.com/@calmbeforeclick` และ `x.com/calmbeforeclick` ตอบ **404** ถ้ายังไม่มีบัญชีจริง ให้ลบฟิลด์ `sameAs` ออก ดีกว่าปล่อยลิงก์เสียใน schema
> **Author Box:** ต้องมีหน้า `/author/` จริงก่อน ไม่งั้น `author.url` จะชี้ 404

### 4. KPI & Content Refresh
- GSC + analytics ตั้งแต่วันแรก; events: `click_sample`, `click_book_cta`, `newsletter_submit`
- **30 วัน:** ตรวจ index coverage + hreflang (คาด 2–8 สัปดาห์สำหรับโดเมนใหม่)
- **60 วัน:** Impressions/position ของ EN-001…006, 010, 011, 013 และ TH ART-01, 03, 06, 10, 11
- **90 วัน:** CTR < 2% → ปรับ title/meta; คำที่อยู่อันดับ 11–20 → เพิ่ม H2/H3

---

## 7_AI_Handover_Prompt (สำหรับส่งต่อให้ AI ตัวอื่นวิเคราะห์หรือเขียนต่อ)

คัดลอกชุดคำสั่งด้านล่างนี้พร้อมแนบไฟล์ `plan-v3.5-2026-12-07.md` เพื่อสั่งงาน AI ตัวถัดไปได้ทันที:

```text
คุณคือ Senior SEO Strategist และ Content Architect สาย YMYL / Finance จงใช้ข้อมูลทั้งหมดในไฟล์ `plan-v3.5-2026-12-07.md` เป็น Single Source of Truth เพื่อทำงานในขั้นตอนถัดไป:

[เลือกคำสั่งที่ต้องการใช้งาน 1 ข้อ]
- โหมด A (Audit & Stress-Test): รีวิวแผน v3.4 นี้แบบเข้มงวด โดยตรวจสอบ 1) ความสอดคล้องของ Primary KW และ Search Intent ในทุกแถว 2) โครงสร้าง Silo Internal Link และ Hub Page 3) ประสิทธิภาพของ Two-Tier CTA (/sample/ vs /products/) 4) ความครบถ้วนของ E-E-A-T และ JSON-LD Schema ตอบเป็นตาราง: ประเด็น | ความรุนแรง | หลักฐานในไฟล์ | ข้อเสนอ
- โหมด B (Draft Article): เขียนบทความรหัส [ระบุ ID เช่น ART-01 หรือ EN-PSY-001] ฉบับสมบูรณ์ โดยยึด Title, Meta, Primary KW, Silo Links (วางลิงก์แรกกลับหา Pillar แม่ในช่วง 25% แรกของบทความ), FAQ 3 ข้อท้ายบทความ, ตำแหน่งวางรูปประกอบต้นฉบับ 1 ภาพ, กล่อง Two-Tier CTA ตามชีต 4 และปิดท้ายด้วย Author Box + Risk Disclaimer ห้ามใช้คำโฆษณาเกินจริงหรือการันตีผลกำไร
```
# CalmBeforeClick — แผนบทความ & SEO v3.1

**เว็บ:** https://calmbeforeclick.vichayaphong6365.workers.dev  
**วันที่:** 2026-12-07  
**สถานะ:** รวม v3 (โครง+ชีตเทคนิค) กับ v2 (ข้อมูล demand) และคืนคอลัมน์ที่หายไป

---

## 0_อ่านก่อน (v3.1 แก้อะไรจาก v3)

| # | ปัญหาใน v3 | สิ่งที่แก้ใน v3.1 |
| :--- | :--- | :--- |
| 1 | คีย์เวิร์ดไทยเปลี่ยนเป็นคำที่ autocomplete = 0 | คืนคำที่มีคนค้นจริง (`คัทลอส คือ` 5, `ล้างพอร์ต` 4, `บันทึกการเทรด` 4, `เทรดหุ้น มือใหม่` 10) |
| 2 | ตัวเลข EN '14 จาก 18' ไม่จริง | แก้เป็น **12 จาก 18** และระบุ 3 เรื่องที่ 0 signal ตรง ๆ |
| 3 | ปฏิทินขัดกับ priority ในชีต 7 แถว | ใช้ค่า priority ชุดเดียวทั้งสองที่ |
| 4 | CTA ใช้ชื่อเก่า 'Calm Before the Click' + ราคา $19 | ใช้ชื่อที่ยืนยัน + ราคา ฿490 (ยังไม่ตั้ง USD) |
| 5 | หาย Slug / Title / Meta / Internal link | คืนครบทั้ง 4 คอลัมน์ |
| 6 | 'Mapping 1:1' แต่ 3 แถวไป Sales Page | เปลี่ยนหัวเป็น 'บทความ → บท หรือ Sales Page' |
| 7 | KPI 'index ภายใน 7 วัน' | ปรับเป็น 2–8 สัปดาห์ตามจริง |

> **ข้อจำกัดข้อมูล:** ตัวเลข autocomplete = จำนวนคำแนะนำที่ Google เสนอ (สัญญาณว่ามีคนค้น) ไม่ใช่ Search Volume — ต้องยืนยันใน Google Keyword Planner ก่อนลงทุนเขียน

---

## 1_Chapter_15 (สารบัญคู่มือ PDF)

| บทที่ | ภาค | ชื่อบท (TH) | ชื่อบท (EN) | บทความที่ลิงก์มา |
| :--- | :--- | :--- | :--- | :--- |
| 1 | I | แผนที่จิตวิทยานักเทรด 3 ระดับ | The Three Levels of a Trader's Psychology | ART-01 / EN-001 |
| 2 | I | 4 อารมณ์ที่ทำลายพอร์ต | The Four Emotions That Wreck Accounts | ART-02 / EN-002 |
| 3 | I | Routine ของนักล่า: เทรดน้อยแต่ได้มาก | The Hunter's Routine | ART-05 / EN-005 |
| 4 | II | ศิลปะการรอคอยแบบสไนเปอร์ | The Sniper's Patience | ART-03 / EN-003 |
| 5 | II | Circuit Breaker ทางอารมณ์ | The Emotional Circuit Breaker | ART-04 / EN-004 |
| 6 | II | Somatic Trading: อ่านร่างกายก่อนอ่านกราฟ | Somatic Trading | ART-08 / EN-008 |
| 7 | III | ปลดล็อก Prospect Theory | Unlocking Prospect Theory | ART-06 / EN-006 |
| 8 | III | 12 กับดักอคติทางจิตวิทยา | Twelve Cognitive Traps | ART-07 / EN-007 |
| 9 | III | Discipline OS: วินัยที่ไม่ต้องใช้พลังใจ | Discipline OS | ART-09, ART-15 / EN-009, 015 |
| 10 | IV | Trading Plan & Journal ที่ใช้ได้จริง | A Trading Plan and Journal | ART-10 / EN-010 |
| 11 | IV | แผนฟื้นฟู 90 วันหลังล้างพอร์ต | The 90-Day Recovery Plan | ART-11 / EN-011 |
| 12 | IV | คิดแบบคาสิโน: Probabilistic Edge | Think Like the House | ART-12 / EN-012 |
| 13 | V | ถือออเดอร์ข้ามคืนอย่างไม่แพนิค | Holding Overnight Without Panic | ART-16 / EN-016 |
| 14 | V | Drawdown ในตลาดไซด์เวย์ | Drawdowns in Sideways Markets | ART-17 / EN-017 |
| 15 | V | Multi-timeframe Hierarchy ที่ไม่สับสน | A Multi-Timeframe Hierarchy | ART-18 / EN-018 |

*บทความ Bridge (ART-13/14, EN-013/014) ลิงก์ไปหน้า Sales Page แทนบทใดบทหนึ่ง*

---

## 2_TH_v3.1 (18 บทความไทย)

| ID | Tier | Pillar (PL) | หัวข้อ | Primary KW | Autocomplete | ลำดับ | บท | Slug | Title (≤60) | Meta (120–155) | Internal links | สถานะ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **ART-01** | Pillar | PL1 | จิตวิทยาการเทรดคืออะไร (คู่มือฉบับสมบูรณ์) | `จิตวิทยาการเทรด` | 2/10 | **P1** | 1 | `/articles/trading-psychology-guide/` | จิตวิทยาการเทรดคืออะไร: คู่มือฉบับสมบูรณ์ | จิตวิทยาการเทรดคืออะไร ทำไมสำคัญกว่าอินดิเคเตอร์ รวมหลักคิด 3 ระดับที่แยกคนรอดกับคนล้างพอร์ต พร้อมแบบฝึกก่อนกดออเดอร์ | ART-02, ART-10 | Planned |
| **ART-02** | Pillar | PL2 | 4 อารมณ์ที่ทำลายพอร์ต | `จิตวิทยาการลงทุน` | 2/10 | **P1** | 2 | `/articles/4-emotions-that-wreck-accounts/` | 4 อารมณ์ที่ทำลายพอร์ต และวิธีคุมหน้างาน | กลัว โลภ หวัง แค้น ทำลายพอร์ตอย่างไร เรียนรู้สัญญาณทางร่างกายและวิธีตัดวงจรอารมณ์ก่อนกดออเดอร์ใน 3 นาที | ART-03, ART-08 | Published (variant) |
| **ART-03** | Cluster | PL2 | FOMO ในการเทรด | `fomo ในการเทรด คือ` | 1/10 | **P2** | 4 | `/articles/fomo-trading-how-to-stop/` | FOMO ในการเทรด: วิธีหยุดไล่ราคาติดดอย | FOMO ในการเทรดคืออะไร เกิดจากอะไร และจะหยุดไล่ราคาได้อย่างไร กับกฎรอราคาย้อนกลับที่ใช้ได้จริงหน้ากราฟ | ART-04, ART-06 | Planned |
| **ART-04** | Cluster | PL2 | Revenge Trading | `revenge trading คือ` | 1/10 | **P2** | 5 | `/articles/revenge-trading-stop-the-cycle/` | Revenge Trading: วิธีหยุดวงจรเทรดแก้มือ | Revenge Trading คืออะไร อาการเริ่มต้นเป็นอย่างไร และจะหยุดวงจรหัวร้อนที่ทำให้พอร์ตพังในคืนเดียวได้อย่างไร | ART-05, ART-09 | Planned |
| **ART-05** | Cluster | PL3 | Overtrading | `overtrading คือ` | 1/10 | **P2** | 3 | `/articles/overtrading-signs-and-fix/` | Overtrading: ทำไมยิ่งเทรดเยอะยิ่งขาดทุน | Overtrading คืออะไร มีสัญญาณเตือนอะไรบ้าง ค่าคอมและความถี่ในการเทรดกัดกำไรอย่างไร พร้อมวิธีลดจำนวนไม้อย่างมีระบบ | ART-03, ART-15 | Published (variant) |
| **ART-06** | Cluster | PL1 | Loss Aversion | `คัทลอส คือ` | 5/10 | **P1** | 7 | `/articles/loss-aversion-cut-losses/` | คัทลอส คืออะไร: ทำไมทนดอยได้แต่รีบขายกำไร | คัทลอส คืออะไร ทำไมสมองถึงยอมทนขาดทุนนานแต่รีบปิดกำไรนิดเดียว พร้อมวิธีตั้ง Stop Loss และกฎ R-multiple ที่ใช้ได้จริง | ART-07, ART-12 | Planned |
| **ART-07** | Cluster | PL1 | Confirmation Bias | `อคติในการเทรด` | 0 | **P3** | 8 | `/articles/confirmation-bias-trading/` | อคติในการเทรด: หลงรักหุ้นจนพอร์ตพัง | อคติในการเทรดทำให้เราหาแต่ข่าวที่เข้าข้างตัวเอง รู้ทันสัญญาณหลงรักหุ้นและวิธีบังคับตัวเองให้มองกราฟตามความจริง | ART-06, ART-08 | Planned |
| **ART-08** | Cluster | PL2 | ความกลัวในการเทรด | `กลัวการเทรด` | 0 | **P3** | 6 | `/articles/fear-in-trading/` | กลัวการเทรด: แก้อาการมือสั่นก่อนกดออเดอร์ | ความกลัวในการเทรดทำให้มือสั่นและพลาดจังหวะ ดูความเชื่อมโยงระหว่างขนาดไม้กับความกลัว พร้อมวิธีฝึกใจให้กดตามระบบ | ART-06, ART-10 | Planned |
| **ART-09** | Cluster | PL3 | วินัยการเทรด | `วินัยการเทรด` | 1/10 | **P2** | 9 | `/articles/trading-discipline-rules/` | วินัยการเทรด: สร้างกฎให้ทำตามแผนได้จริง | วินัยการเทรดสร้างได้อย่างไร ทำไมใช้พลังใจบังคับตัวเองถึงไม่เคยได้ผล พร้อมวิธีออกแบบกฎ 5 ข้อที่ทำตามได้จริงทุกวัน | ART-10, ART-15 | Planned |
| **ART-10** | Pillar | PL3 | Trading Plan & Journal | `บันทึกการเทรด` | 4/10 | **P1** | 10 | `/articles/trading-plan-and-journal/` | บันทึกการเทรด: คู่มือวางแผนและจดบันทึก | บันทึกการเทรดควรจดอะไรเกินกว่าตัวเลขกำไรขาดทุน พร้อมเทมเพลตแผน 1 หน้าและวิธีอ่านบันทึกเพื่อหาจุดที่ต้องแก้จริง | ART-01, ART-09 | Planned |
| **ART-11** | Cluster | PL1 | ฟื้นฟูหลังล้างพอร์ต | `ล้างพอร์ต` | 4/10 | **P1** | 11 | `/articles/drawdown-recovery-90-days/` | ล้างพอร์ตแล้วทำไงดี: แผนฟื้นฟู 90 วัน | ล้างพอร์ตแล้วควรพักนานแค่ไหน จะรู้ได้อย่างไรว่าพร้อมกลับเข้าตลาด พร้อมแผนฟื้นฟู 90 วันแบบ 3 เฟสที่ทำตามได้จริง | ART-06, ART-09 | Published (variant) |
| **ART-12** | Cluster | PL1 | Probabilistic Thinking | `คิดแบบความน่าจะเป็น` | 0 | **P3** | 12 | `/articles/probabilistic-thinking-trading/` | คิดแบบความน่าจะเป็น: หัวใจของเทรดเดอร์อาชีพ | คิดแบบความน่าจะเป็นคืออะไร ทำไมแพ้ 6 ไม้จาก 10 ยังกำไรได้ วิธีคำนวณ expectancy และอ่านผลลัพธ์เป็นชุด 100 ไม้ | ART-06, ART-15 | Planned |
| **ART-13** | Bridge | PL1 | ทำไมอ่านเทคนิคอลเยอะแต่ยังขาดทุน | `เทรดหุ้น มือใหม่` | 10/10 | **P1** | Sales | `/articles/why-good-traders-lose/` | ทำไมเทรดหุ้นมือใหม่ถึงขาดทุนทั้งที่อ่านกราฟเป็น | อ่านกราฟเป็นแต่ยังขาดทุน เพราะ 80% ของผลลัพธ์มาจากจิตวิทยาและขนาดไม้ ไม่ใช่อินดิเคเตอร์ ดูว่าช่องว่างอยู่ตรงไหน | ART-01, ART-10 | Planned |
| **ART-14** | Bridge | PL1 | รีวิวหนังสือจิตวิทยาการเทรด | `หนังสือจิตวิทยาการเทรด` | 1/10 | **P2** | Sales | `/articles/trading-psychology-books-review/` | หนังสือจิตวิทยาการเทรด: เล่มไหนเหมาะกับคุณ | รีวิวหนังสือจิตวิทยาการเทรด 5 เล่มดัง พร้อมบอกว่าเล่มไหนเหมาะกับมือใหม่ คนเทรดจริง และคนที่กำลังหาคู่มือภาษาไทย | ART-01, ART-13 | Planned |
| **ART-15** | Bridge | PL3 | 10 กฎเหล็กนักเทรด 1% | `กฎการเทรด` | 2/10 | **P1** | 9 | `/articles/10-trading-rules/` | กฎการเทรด 10 ข้อที่ทำให้รอดในทุกสภาวะ | กฎการเทรด 10 ข้อที่นักเทรดมืออาชีพใช้ป้องกันทุน ไม่ว่าจะตลาดขาขึ้น ขาลง หรือไซด์เวย์ พร้อมการ์ดสรุปแปะหน้าจอ | ART-09, ART-13 | Planned |
| **ART-16** | Cluster | PL2 | ถือออเดอร์ข้ามคืน | `ถือออเดอร์ข้ามคืน` | 0 | **P3** | 13 | `/articles/overnight-holding-psychology/` | ถือออเดอร์ข้ามคืน: วิธีคุมใจไม่ให้แพนิค | ถือออเดอร์ข้ามคืนแล้วนอนไม่หลับ แก้ที่ขนาดไม้ก่อนเสมอ ดูวิธีคำนวณล็อตสำหรับ Swing และเช็กลิสต์ก่อนนอน | ART-08, ART-17 | Planned |
| **ART-17** | Cluster | PL3 | Drawdown ตลาดไซด์เวย์ | `drawdown ตลาดไซด์เวย์` | 0 | **P3** | 14 | `/articles/sideways-market-drawdown/` | Drawdown ตลาดไซด์เวย์: กติกาลดขนาดไม้ | ตลาดไซด์เวย์ทำให้ระบบเทรนด์โดนสับขาหลอกติดกัน ดูวิธีแยกว่าเป็น drawdown ปกติหรือระบบพัง พร้อมกติกาลดล็อต | ART-16, ART-12 | Planned |
| **ART-18** | Cluster | PL3 | เทรดหลาย Timeframe | `เทรดหลาย timeframe` | 0 | **P3** | 15 | `/articles/multi-timeframe-discipline/` | เทรดหลาย Timeframe: วิธีไม่ให้สับสนสัญญาณ | เปิดกราฟ 4 TF แล้วลังเลทุกครั้ง เพราะขาดลำดับชั้น ดูวิธีกำหนด TF หลัก-รอง และกฎห้ามเปลี่ยนแผนกลางทาง | ART-03, ART-09 | Planned |

### FAQ 3 ข้อ + รูปประกอบ (TH)

| ID | FAQ 1 | FAQ 2 | FAQ 3 | รูปที่ต้องใช้ |
| :--- | :--- | :--- | :--- | :--- |
| ART-01 | จิตวิทยาการเทรดต่างจากเทคนิคอลอย่างไร | ต้องเทรดกี่ปีจึงจะคุมอารมณ์ได้ | คนที่เทรดเก่งแล้วยังขาดทุนเพราะอะไร | แผนภาพ 3 ระดับ (mind map) |
| ART-02 | อารมณ์ไหนทำลายพอร์ตมากที่สุด | ทำไมความกลัวแพ้แล้วยังเทรดต่อ | แยกอารมณ์ออกจากสัญญาณกราฟได้อย่างไร | ภาพ 4 อารมณ์ + กราฟจุดเข้า |
| ART-03 | FOMO ต่างจากความมั่นใจอย่างไร | ไล่ราคาแล้วติดดอย แก้ยังไง | ตั้งกฎรอราคาย้อนกลับได้จริงไหม | กราฟไล่ราคา 15m + จุดที่ควรอด |
| ART-04 | อาการเริ่มต้นของ revenge trading | ขาดทุนติดกันกี่ไม้ควรหยุด | หยุดเทรดแล้วรู้สึกผิด แก้ยังไง | บันทึกเทรดช่วงแก้มือ (ปิดตัวเลข) |
| ART-05 | เทรดวันละกี่ไม้ถือว่าโอเวอร์ | ค่าคอมกินกำไรจริงไหม | ลดจำนวนไม้แล้วรู้สึกพลาดโอกาส ทำไง | สถิติจำนวนไม้/วัน เทียบกำไรสุทธิ |
| ART-06 | ทำไมทนติดลบได้นานแต่กำไรนิดเดียวรีบปิด | คัทลอสแล้วราคาเด้งกลับ ทำไงไม่ให้เสียใจ | ตั้ง SL ตามอะไรจึงไม่ถูกสะบัด | กราฟทนดอย vs คัทลอส + ตัวเลข R |
| ART-07 | หลงรักหุ้นสังเกตได้อย่างไร | หาข่าวเข้าข้างตัวเองผิดตรงไหน | ทำให้ตัวเองเป็นกลางหน้ากราฟได้จริงไหม | ภาพ 2 คอลัมน์ ข่าวดี/ข่าวร้าย |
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

## 3_EN_v3.1 (18 articles)

| ID | Tier | Pillar | Topic | Primary KW | Autocomplete | Priority | Ch. | Slug | Title (≤60) | Meta (120–155) | TH pair |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **EN-PSY-001** | Pillar | PL1 | Mastering Trading Psychology | `trading psychology` | 10/10 | **P1** | Ch. 1 | `/en/articles/trading-psychology-guide/` | Trading Psychology: The Complete Guide | What trading psychology is, why it beats indicators, and the three levels that separate survivors from blown accounts, with a pre-trade drill. | `ART-01` |
| **EN-PSY-002** | Pillar | PL2 | The 4 Destructive Emotions | `emotions in trading` | 10/10 | **P1** | Ch. 2 | `/en/articles/4-emotions-that-wreck-accounts/` | The 4 Emotions That Destroy Trading Accounts | Fear, greed, hope and revenge, how each one shows up in your body, and a three-minute drill to break the loop before you click. | `ART-02` |
| **EN-PSY-003** | Cluster | PL2 | How to Stop FOMO | `fomo in trading` | 10/10 | **P2** | Ch. 4 | `/en/articles/fomo-trading-how-to-stop/` | How to Stop FOMO in Trading (Practical Steps) | FOMO in trading explained: why you chase green candles, what it costs, and the waiting rules that stop the pattern for good. | `ART-03` |
| **EN-PSY-004** | Cluster | PL2 | Revenge Trading | `revenge trading` | 10/10 | **P2** | Ch. 5 | `/en/articles/revenge-trading-stop-the-cycle/` | Revenge Trading: How to Break the Cycle | The anatomy of revenge trading, the early warning signs, and a stop-trading circuit breaker that protects your account. | `ART-04` |
| **EN-PSY-005** | Cluster | PL3 | Overtrading | `overtrading` | 10/10 | **P2** | Ch. 3 | `/en/articles/overtrading-signs-and-fix/` | Overtrading: Why Trading More Loses More | Overtrading signs, the commission math, a daily trade cap, and a routine that cuts trade count without cutting opportunity. | `ART-05` |
| **EN-PSY-006** | Cluster | PL1 | Loss Aversion | `loss aversion trading` | 7/10 | **P1** | Ch. 7 | `/en/articles/loss-aversion-cut-losses/` | Loss Aversion: Why You Hold Losers Too Long | Prospect theory explains why holding a losing trade feels safer than taking a small loss, and how R-multiple rules fix it. | `ART-06` |
| **EN-PSY-007** | Cluster | PL1 | Confirmation Bias | `confirmation bias trading` | 5/10 | **P3** | Ch. 8 | `/en/articles/confirmation-bias-trading/` | Confirmation Bias in Trading: Stay Objective | How confirmation bias turns analysis into an echo chamber, the signs you are married to a position, and a process to stay neutral. | `ART-07` |
| **EN-PSY-008** | Cluster | PL2 | Fear in Trading | `fear in trading` | 10/10 | **P3** | Ch. 6 | `/en/articles/fear-in-trading/` | Fear in Trading: How to Stop Hesitating | Trading fear comes from position size, not volatility. Learn the body checklist and sizing rules that make entries calm. | `ART-08` |
| **EN-PSY-009** | Cluster | PL3 | Trading Discipline | `trading discipline` | 10/10 | **P2** | Ch. 9 | `/en/articles/trading-discipline-rules/` | Trading Discipline: Build Rules You Follow | Discipline is a system, not willpower. Design five rules you can actually keep, and stop relying on motivation. | `ART-09` |
| **EN-PSY-010** | Pillar | PL3 | Trading Plan & Journal | `trading journal` | 10/10 | **P1** | Ch. 10 | `/en/articles/trading-plan-and-journal/` | Trading Plan & Journal: A Practical Template | A one-page trading plan and a five-field journal that take minutes a day and show exactly where your edge leaks. | `ART-10` |
| **EN-PSY-011** | Cluster | PL1 | Drawdown Recovery | `blown trading account` | 10/10 | **P1** | Ch. 11 | `/en/articles/drawdown-recovery-90-days/` | Blown Account? The 90-Day Recovery Plan | How long to stay out after blowing an account, how to know you are ready, and a three-phase plan to return safely. | `ART-11` |
| **EN-PSY-012** | Cluster | PL1 | Probabilistic Thinking | `probabilistic thinking trading` | 3/10 | **P3** | Ch. 12 | `/en/articles/probabilistic-thinking-trading/` | Probabilistic Thinking: Think Like the House | Why losing six of ten trades can still be profitable, how to calculate expectancy, and how to read results in batches. | `ART-12` |
| **EN-PSY-013** | Bridge | PL1 | Why Good Traders Lose | `why traders fail` | 10/10 | **P1** | Sales | `/en/articles/why-good-traders-lose/` | Why Good Traders Still Lose Money | Technical analysis is 20% of the result. See where the other 80% hides, and what to fix before your next trade. | `ART-13` |
| **EN-PSY-014** | Bridge | PL1 | Best Psychology Books | `best trading psychology books` | 10/10 | **P2** | Sales | `/en/articles/trading-psychology-books-review/` | Best Trading Psychology Books (Reviewed) | Five trading psychology books compared: which suits beginners, which suits active traders, and which actually changes behaviour. | `ART-14` |
| **EN-PSY-015** | Bridge | PL3 | 10 Golden Rules | `trading psychology rules` | 4/10 | **P1** | Ch. 9 | `/en/articles/10-trading-rules/` | 10 Trading Rules That Keep You Alive | Ten rules professionals use to protect capital in trending, falling and sideways markets, plus a printable card. | `ART-15` |
| **EN-PSY-016** | Cluster | PL2 | Overnight Holding | `overnight holding psychology trading` | 0 | **P3** | Ch. 13 | `/en/articles/overnight-holding-psychology/` | Overnight Holding: Sleep Through Volatility | Overnight anxiety is a sizing problem. Learn the swing position formula and the pre-sleep checklist that ends 3am chart checks. | `ART-16` |
| **EN-PSY-017** | Cluster | PL3 | Choppy Market Drawdowns | `choppy market trading psychology` | 0 | **P3** | Ch. 14 | `/en/articles/sideways-market-drawdown/` | Sideways Market Drawdown: Position Rules | How to tell normal drawdown from a broken system in ranging markets, and the rules for cutting size before damage compounds. | `ART-17` |
| **EN-PSY-018** | Cluster | PL3 | Multi-Timeframe Discipline | `multi timeframe trading discipline` | 0 | **P3** | Ch. 15 | `/en/articles/multi-timeframe-discipline/` | Multi-Timeframe Discipline Without Confusion | A fixed top-down timeframe hierarchy, the rule for conflicting signals, and why plan changes mid-trade cost more than bad entries. | `ART-18` |

> **สรุป demand EN:** มีสัญญาณ 7/10 ขึ้นไป **12 จาก 18** เรื่อง · 3 เรื่องสุดท้าย (016–018) ได้ **0/10** — ควรทำหลังจาก 15 เรื่องแรกเท่านั้น

---

## 4_CTA (บทความ → บท หรือ Sales Page)

| Article | Funnel | ปลายทาง | ตำแหน่ง | ข้อความ TH | ข้อความ EN |
| :--- | :--- | :--- | :--- | :--- | :--- |
| ART-01 | TOFU | บทที่ 1 | Mid + End | อ่านต่อบทที่ 1 — แผนที่จิตวิทยานักเทรด 3 ระดับ ในคู่มือ PDF (฿490) | Read Chapter 1: The Three Levels of a Trader's Psychology (PDF, ฿490) |
| ART-02 | MOFU | บทที่ 2 | In-text + Sidebar | ถอดรหัส 4 อารมณ์ที่ทำลายพอร์ต พร้อมแบบฝึกในบทที่ 2 | Decode the 4 Account-Wrecking Emotions in Chapter 2 |
| ART-03 | MOFU | บทที่ 4 | Mid Callout | ฝึกศิลปะการรอคอยแบบสไนเปอร์และกติกาไม่เข้าเทรด ในบทที่ 4 | Master The Sniper's Patience in Chapter 4 |
| ART-04 | MOFU | บทที่ 5 | End Highlight | ติดตั้ง Circuit Breaker ทางอารมณ์ + กฎหยุดเทรด ในบทที่ 5 | Install your Emotional Circuit Breaker in Chapter 5 |
| ART-05 | MOFU | บทที่ 3 | In-text | ดู Routine ของนักล่า: เทรดน้อยแต่ได้มาก ในบทที่ 3 | Copy The Hunter's Routine in Chapter 3 |
| ART-06 | MOFU | บทที่ 7 | End + กราฟ | ปลดล็อก Prospect Theory และวิธีปล่อยกำไรให้วิ่ง ในบทที่ 7 | Unlock Prospect Theory in Chapter 7 |
| ART-07 | MOFU | บทที่ 8 | Mid Box | เช็กลิสต์ 12 กับดักอคติที่ต้องระวัง ในบทที่ 8 | Audit 12 Cognitive Traps in Chapter 8 |
| ART-08 | MOFU | บทที่ 6 | Mid Callout | ใช้เช็กลิสต์ Somatic Trading 60 วินาที ในบทที่ 6 | Use the 60-second Somatic Check in Chapter 6 |
| ART-09 | MOFU | บทที่ 9 | Mid Focus | สร้าง Discipline OS ที่ไม่ต้องฝืนใช้พลังใจ ในบทที่ 9 | Build your Discipline OS in Chapter 9 |
| ART-10 | MOFU | บทที่ 10 | Download Box | รับเทมเพลต Trading Plan 1 หน้า + Notion Journal ในบทที่ 10 | Get the 1-Page Plan & Notion Journal in Chapter 10 |
| ART-11 | BOFU | บทที่ 11 | Empathy Callout | ทำตามแผนฟื้นฟู 90 วันหลังล้างพอร์ต ในบทที่ 11 | Follow the 90-Day Recovery Plan in Chapter 11 |
| ART-12 | BOFU | บทที่ 12 | Text + End | ฝึกคิดแบบคาสิโนและวัด Probabilistic Edge ในบทที่ 12 | Think Like the House in Chapter 12 |
| ART-13 | BOFU | Sales Page | Hero + End | อ่านคู่มือฉบับเต็ม: 80% ของผลลัพธ์อยู่ที่จิตวิทยา (PDF ฿490) | Get the full handbook: 80% of the edge is psychology |
| ART-14 | BOFU | Sales Page | Comparison | ดูสารบัญ 15 บทและตัวอย่างบทฟรีก่อนตัดสินใจ | See all 15 chapters and the free sample chapter |
| ART-15 | BOFU | Sales Page | Sticky | ดาวน์โหลดคู่มือ PDF + การ์ด 10 กฎ + Pre-Trade Checklist | Download the PDF + 10-Rule card + Pre-Trade Checklist |
| ART-16 | MOFU | บทที่ 13 | Mid Sizing | สูตรคำนวณขนาดไม้ถือข้ามคืน + เช็กลิสต์ก่อนนอน ในบทที่ 13 | Overnight sizing formula & bedtime checklist in Chapter 13 |
| ART-17 | MOFU | บทที่ 14 | Mid + End | กติกาลดขนาดไม้ช่วงตลาดไซด์เวย์ ในบทที่ 14 | Sideways-market position rules in Chapter 14 |
| ART-18 | MOFU | บทที่ 15 | Text + End | จัดลำดับ Multi-Timeframe hierarchy ให้ไม่สับสน ในบทที่ 15 | Follow the strict Multi-Timeframe Hierarchy in Chapter 15 |

---

## 5_Calendar_18w (priority ตรงกับชีต 2)

| สัปดาห์ | เริ่ม (จันทร์) | TH | EN | ลำดับ | หมายเหตุ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2026-12-15 | ART-01 | EN-PSY-001 | **P1** | เสาหลัก 1 — วางโครง internal link ทั้งหมด |
| 2 | 2026-12-22 | ART-06 | EN-PSY-006 | **P1** | KW demand สูงสุดของกลุ่มจิตวิทยา (5/10) |
| 3 | 2026-12-29 | ART-10 | EN-PSY-010 | **P1** | เสาหลัก 3 — โปรโมตเทมเพลต Notion |
| 4 | 2027-01-05 | ART-11 | EN-PSY-011 | **P1** | KW 'ล้างพอร์ต' 4/10 — conversion สูง |
| 5 | 2027-01-12 | ART-02 | EN-PSY-002 | **P1** | เสาหลัก 2 — เชื่อมไป ART-03/04/08 |
| 6 | 2027-01-19 | ART-15 | EN-PSY-015 | **P1** | Bridge เริ่มปิดการขาย |
| 7 | 2027-01-26 | ART-13 | EN-PSY-013 | **P1** | KW 'เทรดหุ้น มือใหม่' 10/10 — แรงสุด |
| 8 | 2027-02-02 | ART-03 | EN-PSY-003 | **P2** | คลัสเตอร์ FOMO |
| 9 | 2027-02-09 | ART-04 | EN-PSY-004 | **P2** | คลัสเตอร์ Revenge |
| 10 | 2027-02-16 | ART-05 | EN-PSY-005 | **P2** | คลัสเตอร์ Overtrading |
| 11 | 2027-02-23 | ART-09 | EN-PSY-009 | **P2** | คลัสเตอร์วินัย |
| 12 | 2027-03-02 | ART-14 | EN-PSY-014 | **P2** | Bridge — รีวิวหนังสือ |
| 13 | 2027-03-09 | ART-07 | EN-PSY-007 | **P3** | อคติ (demand 0 — ใช้ long-tail) |
| 14 | 2027-03-16 | ART-08 | EN-PSY-008 | **P3** | ความกลัว (demand 0) |
| 15 | 2027-03-23 | ART-12 | EN-PSY-012 | **P3** | Probabilistic (demand 0) |
| 16 | 2027-03-30 | ART-16 | EN-PSY-016 | **P3** | ถือข้ามคืน (demand 0) |
| 17 | 2027-04-06 | ART-17 | EN-PSY-017 | **P3** | Drawdown ไซด์เวย์ (demand 0) |
| 18 | 2027-04-13 | ART-18 | EN-PSY-018 | **P3** | Multi-TF (demand 0) |

---

## 6_Technical_EEAT_KPI

### 1. Schema (JSON-LD)
- **Article/BlogPosting:** headline, author → `/author/`, datePublished, dateModified, inLanguage (th/en)
- **BreadcrumbList:** Home > Articles > [บทความ]
- **FAQPage:** เฉพาะ Q&A ท้ายบทความที่ปรากฏบนหน้าจริง (ใช้ FAQ 3 ข้อในชีต 2)
- **Product + Offer:** หน้า `/products/` — ราคา `490 THB`, `InStock` (ยังไม่ใส่ USD จนกว่าจะตั้งราคาจริง)

### 2. E-E-A-T / YMYL
- **Author Box ท้ายบทความ** → ลิงก์ `/author/` (ต้องสร้างหน้าใหม่ ไม่ใช่ `/about` เพราะ /about เป็นหน้าแบรนด์)
- **First-hand evidence:** ทุกบทความมีภาพที่ถ่าย/ทำเอง 1 ภาพ (กราฟจริง, บันทึกเทรดที่ปิดตัวเลข, mind map)
- **Financial disclaimer:** กล่องข้อความท้ายบทความ (มีอยู่ในเว็บแล้ว)

### 3. KPI
- ติดตั้ง **GSC + analytics** ตั้งแต่บทความแรก
- Events: `click_book_cta`, `click_sample` (หน้าบทฟรีมีอยู่แล้ว), `newsletter_submit`
- **30 วัน:** ตรวจ coverage + hreflang (คาดว่า index 2–8 สัปดาห์สำหรับโดเมนใหม่)
- **60 วัน:** Impressions/Average position ของ EN-001…008
- **90 วัน:** CTR < 2% → ปรับ title/meta; วัด conversion บทความ → หน้าขาย

### 4. Content refresh
- ทุก 90 วัน: ดู GSC query report — คำที่อยู่อันดับ 11–20 เอามาเพิ่มเป็น H2/H3
- ทุก 6 เดือน: อัปเดต dateModified หลังแก้กราฟ/สถิติ

---

## 7_Changes_v3_to_v3.1

| รายการ | v3 | v3.1 |
| :--- | :--- | :--- |
| KW ไทย ART-06 | ทนดอย ไม่กล้าคัทลอส (0) | **คัทลอส คือ (5)** |
| KW ไทย ART-11 | ฟื้นฟูจิตใจหลังล้างพอร์ต (0) | **ล้างพอร์ต (4)** |
| KW ไทย ART-13 | ทำไมเทรดขาดทุน (0) | **เทรดหุ้น มือใหม่ (10)** |
| KW ไทย ART-10 | บันทึกการเทรด (4) | คงเดิม (ดีอยู่แล้ว) |
| ตัวเลข EN | 14/18 | **12/18** + ระบุ 3 เรื่องที่ 0 |
| ปฏิทิน | priority ขัดกับชีต | ใช้ชุดเดียวกัน |
| Slug | ไม่มี | มีครบ 18 + EN |
| Title/Meta | ไม่มี | มีครบ 36 แถว |
| Internal links | ไม่มี | มี 2–3 เป้าต่อบทความ |
| ราคา | $19 | ฿490 เท่านั้น |
| ชื่อแบรนด์ EN | Calm Before the Click (เก่า) | ไม่ระบุชื่อเก่า |

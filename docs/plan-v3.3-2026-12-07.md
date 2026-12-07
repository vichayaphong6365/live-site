# CalmBeforeClick — แผนบทความ & SEO v3.3

**เว็บ:** https://calmbeforeclick.vichayaphong6365.workers.dev  
**วันที่:** 2026-12-07  
**สถานะ:** รวมโครง v3.2 (meta/silo/CTA/schema) + ข้อมูลที่ตรวจแล้วของ v3.1 (demand, FAQ, รูป, สถานะ)

---

## 0_อ่านก่อน (v3.3 แก้อะไรจาก v3.2)

| # | ปัญหาใน v3.2 | สิ่งที่แก้ใน v3.3 |
| :--- | :--- | :--- |
| 1 | ART-02 ใช้ `อารมณ์ในการเทรด` แต่ระบุ 2/10 (วัดจริง = **0**) | เปลี่ยนเป็น **`จิตวิทยาการลงทุน` (2/10 จริง)** + ปรับ title/meta ให้ตรง |
| 2 | ART-13 ใช้ `ทำไมเทรดขาดทุน` ระบุ 2/10 (วัดจริง = **0**) และทิ้งคำ 10/10 | คืน **`เทรดหุ้น มือใหม่` (10/10)** พร้อม title ที่ยังตรง intent |
| 3 | FAQ 3 ข้อ/บทความหายไป (schema ว่าง) | คืนครบ 18 บทความ |
| 4 | รูปประกอบ + สถานะ หายไป | คืนทั้งสองคอลัมน์ |
| 5 | EN meta 7 แถวสั้นกว่า 120 | ขยายครบทุกแถว |
| 6 | ART-08 = P3 แต่ EN 10/10 | ปรับเป็น **P2** |
| 7 | Article schema ไม่มี `image`, `inLanguage` เป็น placeholder | เพิ่ม `image` + ใช้ค่าจริง `th`/`en` |

> **ตัวเลข Signal = จำนวนคำแนะนำจาก Google Autocomplete** (สัญญาณ demand) ไม่ใช่ Search Volume — ยืนยันใน Keyword Planner อีกครั้งก่อนเขียน

---

## 1_Chapter_15 (สารบัญคู่มือ PDF)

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

## 2_TH_v3.3 (18 บทความไทย)

| ID | Tier | Pillar | หัวข้อ | Primary KW | Signal | Priority | บท | Slug | Title (≤60) | Meta (120–155) | Silo links | สถานะ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **ART-01** | Pillar | PL1 | จิตวิทยาการเทรดคืออะไร (คู่มือฉบับสมบูรณ์) | `จิตวิทยาการเทรด` | 2/10 | **P1** | 1 | `/articles/trading-psychology-guide/` | จิตวิทยาการเทรดคืออะไร: คู่มือฉบับสมบูรณ์ | จิตวิทยาการเทรดคืออะไร ทำไมจึงสำคัญกว่าอินดิเคเตอร์ รวมหลักคิด 3 ระดับที่แยกคนอยู่รอดออกจากคนล้างพอร์ต พร้อมแบบฝึกเช็กสติก่อนกดออเดอร์ | `ART-02` (4 อารมณ์ที่ทำลายพอร์ต)<br> `ART-10` (วางแผนและบันทึกการเทรด)<br> `ART-06` (แก้ปัญหาทนดอยไม่กล้าคัทลอส) | Planned |
| **ART-02** | Pillar | PL2 | 4 อารมณ์ที่ทำลายพอร์ต | `จิตวิทยาการลงทุน` | 2/10 | **P1** | 2 | `/articles/4-emotions-that-wreck-accounts/` | จิตวิทยาการลงทุน: 4 อารมณ์ที่ทำลายพอร์ต | จิตวิทยาการลงทุนอธิบายว่าความกลัว โลภ หวัง และแค้น ทำลายพอร์ตอย่างไร ดูสัญญาณทางร่างกายและวิธีตัดวงจรก่อนกดออเดอร์ใน 3 นาที | `ART-01` (คู่มือจิตวิทยาการเทรด)<br> `ART-03` (หยุดอาการ FOMO ไล่ราคา)<br> `ART-04` (หยุดวงจร Revenge Trading) | Published (variant) |
| **ART-03** | Cluster | PL2 | FOMO ในการเทรด | `fomo ในการเทรด คือ` | 1/10 | **P2** | 4 | `/articles/fomo-trading-how-to-stop/` | FOMO ในการเทรด: วิธีหยุดไล่ราคาติดดอย | FOMO ในการเทรดคืออะไร เกิดจากกลไกสมองส่วนไหน และจะหยุดนิสัยไล่ราคาตามแท่งเขียวได้อย่างไร ด้วยกฎรอราคาย้อนกลับที่ใช้ได้จริงหน้ากราฟ | `ART-02` (4 อารมณ์ในการเทรด)<br> `ART-04` (หยุด Revenge Trading)<br> `ART-09` (สร้างกฎวินัยการเทรด) | Planned |
| **ART-04** | Cluster | PL2 | Revenge Trading | `revenge trading คือ` | 1/10 | **P2** | 5 | `/articles/revenge-trading-stop-the-cycle/` | Revenge Trading: วิธีหยุดวงจรเทรดแก้มือ | Revenge Trading คืออะไร สังเกตอาการเริ่มต้นอย่างไรเมื่อขาดทุนติดกัน และวิธีติดตั้งกฎหยุดเทรดอัตโนมัติไม่ให้พอร์ตพังยับภายในคืนเดียว | `ART-02` (4 อารมณ์ในการเทรด)<br> `ART-11` (แผนฟื้นฟูหลังล้างพอร์ต)<br> `ART-05` (แก้ปัญหา Overtrading) | Planned |
| **ART-05** | Cluster | PL3 | Overtrading | `overtrading คือ` | 1/10 | **P2** | 3 | `/articles/overtrading-signs-and-fix/` | Overtrading: ทำไมยิ่งเทรดเยอะยิ่งขาดทุน | Overtrading คืออะไร เช็กสัญญาณเตือนของคนเสพติดการเข้าออเดอร์ ดูตัวเลขค่าคอมมิชชันที่กัดกินกำไร พร้อมตารางกิจวัตรลดจำนวนไม้อย่างมีระบบ | `ART-10` (คู่มือบันทึกการเทรด)<br> `ART-09` (สร้างวินัยการเทรด)<br> `ART-03` (หยุดอาการ FOMO) | Published (variant) |
| **ART-06** | Cluster | PL1 | Loss Aversion | `คัทลอส คือ` | 5/10 | **P1** | 7 | `/articles/loss-aversion-cut-losses/` | คัทลอส คืออะไร: ทำไมทนดอยได้แต่รีบขายหมู | คัทลอส คืออะไร ทำไมสมองมนุษย์ถึงยอมทนติดลบหนักได้นานแต่รีบปิดกำไรนิดเดียว เรียนรู้หลัก Prospect Theory และวิธีตั้ง Stop Loss ตามค่า R | `ART-01` (คู่มือจิตวิทยาการเทรด)<br> `ART-12` (คิดแบบความน่าจะเป็น)<br> `ART-07` (รู้ทันอคติในการเทรด) | Planned |
| **ART-07** | Cluster | PL1 | Confirmation Bias | `อคติในการเทรด` | 0/10 | **P3** | 8 | `/articles/confirmation-bias-trading/` | อคติในการเทรด: หลงรักหุ้นจนพอร์ตพัง | อคติในการเทรด (Confirmation Bias) ทำให้เราเลือกเสพแต่ข่าวที่เข้าข้างตัวเอง รู้ทันสัญญาณหลงรักสถานะและวิธีบังคับตัวเองให้มองกราฟอย่างเป็นกลาง | `ART-01` (คู่มือจิตวิทยาการเทรด)<br> `ART-06` (หลักคิดเรื่องการคัทลอส)<br> `ART-10` (จดบันทึกการเทรด) | Planned |
| **ART-08** | Cluster | PL2 | ความกลัวในการเทรด | `กลัวการเทรด` | 0/10 | **P2** | 6 | `/articles/fear-in-trading/` | กลัวการเทรด: แก้อาการมือสั่นก่อนกดออเดอร์ | กลัวการเทรดจนมือสั่นและลังเลไม่กล้าเข้าตามระบบเกิดจากอะไร ดูความสัมพันธ์ระหว่างขนาดไม้กับระดับความเครียด พร้อมวิธีคำนวณล็อตให้กดได้อย่างสงบ | `ART-02` (4 อารมณ์ในการเทรด)<br> `ART-16` (ถือออเดอร์ข้ามคืนไม่แพนิค)<br> `ART-06` (ตั้งจุดคัทลอสที่สบายใจ) | Planned |
| **ART-09** | Cluster | PL3 | วินัยการเทรด | `วินัยการเทรด` | 1/10 | **P2** | 9 | `/articles/trading-discipline-rules/` | วินัยการเทรด: สร้างกฎให้ทำตามแผนได้จริง | วินัยการเทรดสร้างได้อย่างไร ทำไมการใช้พลังใจฝืนบังคับตัวเองถึงล้มเหลวเสมอ พร้อมวิธีออกแบบสภาพแวดล้อมและกฎเหล็ก 5 ข้อที่ทำตามได้จริงทุกวัน | `ART-10` (วางแผนและบันทึกการเทรด)<br> `ART-15` (10 กฎการเทรด)<br> `ART-05` (ลดอาการ Overtrading) | Planned |
| **ART-10** | Pillar | PL3 | Trading Plan & Journal | `บันทึกการเทรด` | 4/10 | **P1** | 10 | `/articles/trading-plan-and-journal/` | บันทึกการเทรด: คู่มือวางแผนและจดบันทึก | บันทึกการเทรดควรจดอะไรเพิ่มเติมนอกเหนือจากตัวเลขกำไรขาดทุน แจกโครงสร้างแผนการเทรด 1 หน้าและวิธีอ่านบันทึกเพื่ออุดรอยรั่วทางอารมณ์ของพอร์ต | `ART-01` (คู่มือจิตวิทยาการเทรด)<br> `ART-09` (สร้างวินัยการเทรด)<br> `ART-05` (เช็กสถิติ Overtrading) | Planned |
| **ART-11** | Cluster | PL1 | ฟื้นฟูหลังล้างพอร์ต | `ล้างพอร์ต` | 4/10 | **P1** | 11 | `/articles/drawdown-recovery-90-days/` | ล้างพอร์ตแล้วทำไงดี: แผนฟื้นฟู 90 วัน | ล้างพอร์ตแล้วควรหยุดพักนานแค่ไหน จะประเมินอย่างไรว่าสภาพจิตใจพร้อมกลับเข้าตลาด พร้อมแผนฟื้นฟู 90 วันแบบ 3 เฟสที่ช่วยให้กลับมาอย่างปลอดภัย | `ART-01` (คู่มือจิตวิทยาการเทรด)<br> `ART-04` (หยุดวงจร Revenge Trading)<br> `ART-10` (เริ่มจดบันทึกการเทรดใหม่) | Published (variant) |
| **ART-12** | Cluster | PL1 | Probabilistic Thinking | `คิดแบบความน่าจะเป็น` | 0/10 | **P3** | 12 | `/articles/probabilistic-thinking-trading/` | คิดแบบความน่าจะเป็น: หัวใจของเทรดเดอร์ | คิดแบบความน่าจะเป็นในการเทรดคืออะไร ทำไมแพ้ 6 ไม้จาก 10 ไม้ยังทำกำไรได้ เรียนรู้วิธีคำนวณ Expectancy และประเมินผลลัพธ์เป็นชุด 100 ออเดอร์ | `ART-01` (คู่มือจิตวิทยาการเทรด)<br> `ART-06` (เข้าใจหลักการคัทลอส)<br> `ART-17` (รับมือ Drawdown ไซด์เวย์) | Planned |
| **ART-13** | Bridge | PL1, PL3 | ทำไมอ่านเทคนิคอลเยอะแต่ยังขาดทุน | `เทรดหุ้น มือใหม่` | 10/10 | **P1** | Sales | `/articles/why-good-traders-lose/` | ทำไมเทรดหุ้นมือใหม่ถึงขาดทุนทั้งที่อ่านกราฟเป็น | ทำไมเทรดหุ้นมือใหม่ถึงขาดทุนทั้งที่อ่านกราฟเป็น เพราะ 80% ของผลลัพธ์มาจากจิตวิทยาและขนาดไม้ ไม่ใช่อินดิเคเตอร์ มาดูช่องว่างตรงนั้น | `ART-01` (คู่มือจิตวิทยาการเทรด)<br> `ART-10` (วางแผนและบันทึกการเทรด)<br> `ART-14` (รีวิวหนังสือจิตวิทยาการเทรด) | Planned |
| **ART-14** | Bridge | PL1 | รีวิวหนังสือจิตวิทยาการเทรด | `หนังสือจิตวิทยาการเทรด` | 1/10 | **P2** | Sales | `/articles/trading-psychology-books-review/` | หนังสือจิตวิทยาการเทรด: เล่มไหนเหมาะกับคุณ | รีวิวหนังสือจิตวิทยาการเทรด 5 เล่มดัง เปรียบเทียบจุดเด่นข้อจำกัดว่าเล่มไหนเหมาะกับมือใหม่ คนเทรดจริง และคนที่มองหาคู่มือลงมือทำภาษาไทย | `ART-01` (คู่มือจิตวิทยาการเทรด)<br> `ART-13` (ทำไมเทรดขาดทุน)<br> `ART-12` (คิดแบบความน่าจะเป็น) | Planned |
| **ART-15** | Bridge | PL3 | 10 กฎเหล็กนักเทรด 1% | `กฎการเทรด` | 2/10 | **P1** | 9 | `/articles/10-trading-rules/` | กฎการเทรด 10 ข้อที่ทำให้รอดในทุกสภาวะ | กฎการเทรด 10 ข้อที่นักเทรดมืออาชีพใช้รักษาเงินต้นไม่ว่าตลาดจะเป็นขาขึ้น ขาลง หรือไซด์เวย์ พร้อมแนวทางนำกฎไปใช้จริงในแผนเทรดประจำวัน | `ART-10` (คู่มือบันทึกการเทรด)<br> `ART-09` (สร้างวินัยการเทรด)<br> `ART-13` (ทำไมเทรดขาดทุน) | Planned |
| **ART-16** | Cluster | PL2 | ถือออเดอร์ข้ามคืน | `ถือออเดอร์ข้ามคืน` | 0/10 | **P3** | 13 | `/articles/overnight-holding-psychology/` | ถือออเดอร์ข้ามคืน: วิธีคุมใจไม่ให้แพนิค | ถือออเดอร์ข้ามคืนแล้วนอนไม่หลับต้องตื่นมาเช็กกราฟกลางดึก แก้ที่ขนาดไม้ก่อนเสมอ ดูสูตรคำนวณล็อตสำหรับ Swing Trade และเช็กลิสต์ก่อนเข้านอน | `ART-02` (4 อารมณ์ในการเทรด)<br> `ART-08` (จัดการความกลัวในการเทรด)<br> `ART-17` (รับมือตลาดไซด์เวย์) | Planned |
| **ART-17** | Cluster | PL3 | Drawdown ตลาดไซด์เวย์ | `drawdown ตลาดไซด์เวย์` | 0/10 | **P3** | 14 | `/articles/sideways-market-drawdown/` | Drawdown ตลาดไซด์เวย์: กติกาลดขนาดไม้ | Drawdown ช่วงตลาดไซด์เวย์ทำให้ระบบตามเทรนด์โดนสับขาหลอกติดกัน ดูวิธีแยกแยะว่าช่วงนี้ระบบพังหรือแค่ตลาดไม่เอื้อ พร้อมกติกาลดขนาดไม้รักษาทุน | `ART-10` (วางแผนและบันทึกการเทรด)<br> `ART-12` (คิดแบบความน่าจะเป็น)<br> `ART-16` (ถือออเดอร์ข้ามคืน) | Planned |
| **ART-18** | Cluster | PL3 | เทรดหลาย Timeframe | `เทรดหลาย timeframe` | 0/10 | **P3** | 15 | `/articles/multi-timeframe-discipline/` | เทรดหลาย Timeframe: วิธีไม่ให้สับสนสัญญาณ | เทรดหลาย Timeframe แล้วเกิดอาการลังเลเปลี่ยนแผนกลางทางทุกครั้ง เพราะขาดลำดับชั้นข้อมูล ดูวิธีกำหนด TF หลัก-รอง และกฎห้ามแก้แผนหน้างาน | `ART-10` (วางแผนและบันทึกการเทรด)<br> `ART-09` (สร้างวินัยการเทรด)<br> `ART-03` (หยุดอาการ FOMO) | Planned |

### FAQ 3 ข้อ + รูปประกอบ (คืนจาก v3.1)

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

## 3_EN_v3.3 (18 articles)

| ID | Tier | Pillar | Topic | Primary KW | Signal | Priority | Ch. | Slug | Title (≤60) | Meta (120–155) | Silo links + TH pair |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **EN-PSY-001** | Pillar | PL1 | Mastering Trading Psychology | `trading psychology` | 10/10 | **P1** | Ch. 1 | `/en/articles/trading-psychology-guide/` | Trading Psychology: The Complete Guide | What trading psychology is, why it beats indicators, and the three levels that separate survivors from blown accounts, with a pre-trade drill. | Links: `EN-002`, `EN-010`, `EN-006`<br>TH: `ART-01` |
| **EN-PSY-002** | Pillar | PL2 | The 4 Destructive Emotions | `emotions in trading` | 10/10 | **P1** | Ch. 2 | `/en/articles/4-emotions-that-wreck-accounts/` | The 4 Emotions That Destroy Trading Accounts | Fear, greed, hope and revenge, how each one shows up in your body, and a three-minute drill to break the loop before you click. | Links: `EN-001`, `EN-003`, `EN-004`<br>TH: `ART-02` |
| **EN-PSY-003** | Cluster | PL2 | How to Stop FOMO | `fomo in trading` | 10/10 | **P2** | Ch. 4 | `/en/articles/fomo-trading-how-to-stop/` | How to Stop FOMO in Trading (Practical Steps) | FOMO in trading explained: why you chase green candles, what it costs, and the waiting rules that stop the pattern for good. | Links: `EN-002`, `EN-004`, `EN-009`<br>TH: `ART-03` |
| **EN-PSY-004** | Cluster | PL2 | Revenge Trading | `revenge trading` | 10/10 | **P2** | Ch. 5 | `/en/articles/revenge-trading-stop-the-cycle/` | Revenge Trading: How to Break the Cycle | Revenge trading anatomy, the early warning signs, and a stop-trading circuit breaker that protects your account from one bad night. | Links: `EN-002`, `EN-011`, `EN-005`<br>TH: `ART-04` |
| **EN-PSY-005** | Cluster | PL3 | Overtrading | `overtrading` | 10/10 | **P2** | Ch. 3 | `/en/articles/overtrading-signs-and-fix/` | Overtrading: Why Trading More Loses More | Overtrading signs, the commission math, a daily trade cap, and a routine that cuts trade count without cutting opportunity. | Links: `EN-010`, `EN-009`, `EN-003`<br>TH: `ART-05` |
| **EN-PSY-006** | Cluster | PL1 | Loss Aversion | `loss aversion trading` | 7/10 | **P1** | Ch. 7 | `/en/articles/loss-aversion-cut-losses/` | Loss Aversion: Why You Hold Losers Too Long | Prospect theory explains why holding a losing trade feels safer than taking a small loss, and how R-multiple rules fix it. | Links: `EN-001`, `EN-012`, `EN-007`<br>TH: `ART-06` |
| **EN-PSY-007** | Cluster | PL1 | Confirmation Bias | `confirmation bias trading` | 5/10 | **P3** | Ch. 8 | `/en/articles/confirmation-bias-trading/` | Confirmation Bias in Trading: Stay Objective | How confirmation bias turns analysis into an echo chamber, the signs you are married to a position, and a process to stay neutral. | Links: `EN-001`, `EN-006`, `EN-010`<br>TH: `ART-07` |
| **EN-PSY-008** | Cluster | PL2 | Fear in Trading | `fear in trading` | 10/10 | **P2** | Ch. 6 | `/en/articles/fear-in-trading/` | Fear in Trading: How to Stop Hesitating | Trading fear comes from position size, not volatility. Learn the body checklist and sizing rules that make entries calm. | Links: `EN-002`, `EN-016`, `EN-006`<br>TH: `ART-08` |
| **EN-PSY-009** | Cluster | PL3 | Trading Discipline | `trading discipline` | 10/10 | **P2** | Ch. 9 | `/en/articles/trading-discipline-rules/` | Trading Discipline: Build Rules You Follow | Discipline is a system, not willpower. Design five rules you can actually keep, build the environment, and stop relying on motivation. | Links: `EN-010`, `EN-015`, `EN-005`<br>TH: `ART-09` |
| **EN-PSY-010** | Pillar | PL3 | Trading Plan & Journal | `trading journal` | 10/10 | **P1** | Ch. 10 | `/en/articles/trading-plan-and-journal/` | Trading Plan & Journal: A Practical Template | A one-page trading plan and a five-field journal that take minutes a day and show exactly where your edge leaks. Start today. | Links: `EN-001`, `EN-009`, `EN-005`<br>TH: `ART-10` |
| **EN-PSY-011** | Cluster | PL1 | Drawdown Recovery | `blown trading account` | 10/10 | **P1** | Ch. 11 | `/en/articles/drawdown-recovery-90-days/` | Blown Account? The 90-Day Recovery Plan | How long to stay out after blowing an account, how to know you are ready to return, and a three-phase 90-day plan that works. | Links: `EN-001`, `EN-004`, `EN-010`<br>TH: `ART-11` |
| **EN-PSY-012** | Cluster | PL1 | Probabilistic Thinking | `probabilistic thinking trading` | 3/10 | **P3** | Ch. 12 | `/en/articles/probabilistic-thinking-trading/` | Probabilistic Thinking: Think Like the House | Why losing six of ten trades can still be profitable, how to calculate expectancy, and how to judge results in batches of 100. | Links: `EN-001`, `EN-006`, `EN-017`<br>TH: `ART-12` |
| **EN-PSY-013** | Bridge | PL1, PL3 | Why Good Traders Lose | `why traders fail` | 10/10 | **P1** | Sales | `/en/articles/why-good-traders-lose/` | Why Good Traders Still Lose Money | Technical analysis is 20% of the result. See where the other 80% hides and what to fix before your next trade, step by step. | Links: `EN-001`, `EN-010`, `EN-014`<br>TH: `ART-13` |
| **EN-PSY-014** | Bridge | PL1 | Best Psychology Books | `best trading psychology books` | 10/10 | **P2** | Sales | `/en/articles/trading-psychology-books-review/` | Best Trading Psychology Books (Reviewed) | Five trading psychology books compared: which suits beginners, which suits active traders, and which actually changes behaviour. | Links: `EN-001`, `EN-013`, `EN-012`<br>TH: `ART-14` |
| **EN-PSY-015** | Bridge | PL3 | 10 Golden Rules | `trading psychology rules` | 4/10 | **P1** | Ch. 9 | `/en/articles/10-trading-rules/` | 10 Trading Rules That Keep You Alive | Ten rules professionals use to protect capital in trending, falling and sideways markets, plus a printable card you can keep. | Links: `EN-010`, `EN-009`, `EN-013`<br>TH: `ART-15` |
| **EN-PSY-016** | Cluster | PL2 | Overnight Holding | `overnight holding psychology trading` | 0/10 | **P3** | Ch. 13 | `/en/articles/overnight-holding-psychology/` | Overnight Holding: Sleep Through Volatility | Overnight anxiety is a sizing problem. Learn the swing position formula and the pre-sleep checklist that ends 3am chart checks. | Links: `EN-002`, `EN-008`, `EN-017`<br>TH: `ART-16` |
| **EN-PSY-017** | Cluster | PL3 | Choppy Market Drawdowns | `choppy market trading psychology` | 0/10 | **P3** | Ch. 14 | `/en/articles/sideways-market-drawdown/` | Sideways Market Drawdown: Position Rules | How to tell normal drawdown from a broken system in ranging markets, and the rules for cutting size before damage compounds. | Links: `EN-010`, `EN-012`, `EN-016`<br>TH: `ART-17` |
| **EN-PSY-018** | Cluster | PL3 | Multi-Timeframe Discipline | `multi timeframe trading discipline` | 0/10 | **P3** | Ch. 15 | `/en/articles/multi-timeframe-discipline/` | Multi-Timeframe Discipline Without Confusion | A fixed top-down timeframe hierarchy, the rule for conflicting signals, and why plan changes mid-trade cost more than bad entries. | Links: `EN-010`, `EN-009`, `EN-003`<br>TH: `ART-18` |

---

## 4_CTA (ทุกปุ่ม → Sales Page)

> ทุก CTA ชี้ `/products/` (EN: `/en/products/`) โดยใช้เลขบทเป็นเหตุผลในการคลิก — ไม่มีปุ่มใดพาไปหน้าที่ไม่มี

| Article | Funnel | จุดขายที่อ้าง | ตำแหน่ง | ข้อความ TH | ข้อความ EN |
| :--- | :--- | :--- | :--- | :--- | :--- |
| ART-01 | TOFU | บทที่ 1 | Mid + End | ปลดล็อกระบบฝึกใจ 3 ระดับในบทที่ 1 — ดูคู่มือ PDF + ของแถม (฿490) | Unlock the 3 mindset levels in Chapter 1 — see the PDF + bonuses |
| ART-02 | MOFU | บทที่ 2 | In-text + End | ฝึกตัดวงจร 4 อารมณ์พังพอร์ตพร้อมแบบฝึกในบทที่ 2 → ดูสารบัญคู่มือ | Master the 4-emotion circuit breaker in Chapter 2 — view the handbook |
| ART-03 | MOFU | บทที่ 4 | Mid Callout | รับกติกาไม่เข้าเทรดแบบสไนเปอร์ในบทที่ 4 + Pre-Trade Checklist | Get the Sniper's non-entry rules in Chapter 4 + checklist |
| ART-04 | MOFU | บทที่ 5 | End Highlight | ติดตั้ง Circuit Breaker หยุดเทรดอัตโนมัติในบทที่ 5 → ดูคู่มือ PDF | Install your circuit breaker in Chapter 5 — get the PDF |
| ART-05 | MOFU | บทที่ 3 | In-text + End | คัดลอก Routine นักล่าในบทที่ 3 เพื่อลดไม้เกินจำเป็น → ดูคู่มือ | Copy The Hunter's Routine in Chapter 3 to cut overtrading |
| ART-06 | MOFU | บทที่ 7 | End + กราฟ | ปลดล็อก Prospect Theory และกฎ R-multiple ในบทที่ 7 → อ่านบทฟรี | Unlock Prospect Theory in Chapter 7 — read the free sample |
| ART-07 | MOFU | บทที่ 8 | Mid Box | เช็กอคติ 12 ข้อก่อนกดออเดอร์ในบทที่ 8 → ดูคู่มือ + Checklist | Audit 12 cognitive traps in Chapter 8 — PDF + checklist |
| ART-08 | MOFU | บทที่ 6 | Mid Callout | ใช้เช็กลิสต์ Somatic Trading 60 วินาทีในบทที่ 6 → ดูคู่มือ | Use the 60-second somatic check in Chapter 6 |
| ART-09 | MOFU | บทที่ 9 | Mid Focus | สร้าง Discipline OS ที่ไม่ต้องฝืนใจในบทที่ 9 → ดูรายละเอียด | Build your Discipline OS in Chapter 9 — see details |
| ART-10 | MOFU | บทที่ 10 | Download Box | รับเทมเพลตแผน 1 หน้า (บทที่ 10) + Notion Journal ในชุดคู่มือ | Get the 1-page plan (Chapter 10) + Notion journal |
| ART-11 | BOFU | บทที่ 11 | Empathy Callout | เริ่มแผนฟื้นฟู 90 วันหลังล้างพอร์ตในบทที่ 11 → ดูคู่มือ PDF | Start the 90-day recovery plan in Chapter 11 |
| ART-12 | BOFU | บทที่ 12 | Text + End | ฝึกคิดแบบคาสิโนและวัด edge ในบทที่ 12 → ดูสารบัญคู่มือ | Think like the house in Chapter 12 — view the handbook |
| ART-13 | BOFU | ทั้งเล่ม | Hero + End | เติมอีก 80% ที่กราฟให้ไม่ได้: คู่มือ PDF 15 บท + Notion Template (฿490) | Master the missing 80%: 15-chapter PDF + Notion template |
| ART-14 | BOFU | ทั้งเล่ม | Comparison | ดูสารบัญ 15 บทและทดลองอ่านบทฟรีก่อนตัดสินใจ (PDF ฿490) | See all 15 chapters and the free sample chapter |
| ART-15 | BOFU | ทั้งเล่ม | Sticky + End | ดาวน์โหลดคู่มือ PDF + การ์ด 10 กฎ + Pre-Trade Checklist | Download the PDF + 10-rule card + checklist |
| ART-16 | MOFU | บทที่ 13 | Mid Sizing | สูตรคำนวณขนาดไม้ถือข้ามคืน + เช็กลิสต์ก่อนนอนในบทที่ 13 | Overnight sizing formula in Chapter 13 |
| ART-17 | MOFU | บทที่ 14 | Mid + End | กติกาลดขนาดไม้ช่วงตลาดไซด์เวย์ในบทที่ 14 → ดูคู่มือ | Sideways-market position rules in Chapter 14 |
| ART-18 | MOFU | บทที่ 15 | Text + End | จัดลำดับ Multi-Timeframe ในบทที่ 15 → ดูคู่มือฉบับเต็ม | Follow the timeframe hierarchy in Chapter 15 |

---

## 5_Calendar_18w

| สัปดาห์ | เริ่ม (จันทร์) | TH | EN | Priority | เป้าหมาย |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2026-12-15 | ART-01 | EN-PSY-001 | **P1** | Pillar 1 — เปิดตัว + วางโครง internal link |
| 2 | 2026-12-22 | ART-06 | EN-PSY-006 | **P1** | KW 5/10 (คัทลอส) — intent สูง |
| 3 | 2026-12-29 | ART-10 | EN-PSY-010 | **P1** | Pillar 3 — ชู Notion template |
| 4 | 2027-01-05 | ART-11 | EN-PSY-011 | **P1** | KW 4/10 (ล้างพอร์ต) — conversion สูง |
| 5 | 2027-01-12 | ART-02 | EN-PSY-002 | **P1** | Pillar 2 — KW 2/10 (จิตวิทยาการลงทุน) |
| 6 | 2027-01-19 | ART-15 | EN-PSY-015 | **P1** | Bridge — 10 กฎ ปิดการขาย |
| 7 | 2027-01-26 | ART-13 | EN-PSY-013 | **P1** | Bridge — KW 10/10 (เทรดหุ้น มือใหม่) |
| 8 | 2027-02-02 | ART-03 | EN-PSY-003 | **P2** | FOMO (EN 10/10) |
| 9 | 2027-02-09 | ART-04 | EN-PSY-004 | **P2** | Revenge (EN 10/10) |
| 10 | 2027-02-16 | ART-05 | EN-PSY-005 | **P2** | Overtrading (EN 10/10) |
| 11 | 2027-02-23 | ART-09 | EN-PSY-009 | **P2** | วินัย (EN 10/10) |
| 12 | 2027-03-02 | ART-14 | EN-PSY-014 | **P2** | Bridge — รีวิวหนังสือ |
| 13 | 2027-03-09 | ART-08 | EN-PSY-008 | **P2** | ความกลัว (EN 10/10 → P2) |
| 14 | 2027-03-16 | ART-07 | EN-PSY-007 | **P3** | อคติ (TH 0, EN 5) |
| 15 | 2027-03-23 | ART-12 | EN-PSY-012 | **P3** | Probabilistic (EN 3) |
| 16 | 2027-03-30 | ART-16 | EN-PSY-016 | **P3** | ถือข้ามคืน (0) |
| 17 | 2027-04-06 | ART-17 | EN-PSY-017 | **P3** | Drawdown ไซด์เวย์ (0) |
| 18 | 2027-04-13 | ART-18 | EN-PSY-018 | **P3** | Multi-TF (0) |

---

## 6_Technical_EEAT_KPI

### 1. E-E-A-T / YMYL
- **หน้า `/author/` + `/en/author/`** แยกจาก `/about` — ระบุประสบการณ์จริง ขอบเขตความเชี่ยวชาญ และ Non-Advisory Disclosure
- **First-hand proof:** ทุกบทความมีภาพถ่าย/ทำเอง ≥1 ภาพ (กราฟจุดเข้า-ออก, บันทึกเทรดที่ปิดเลขบัญชี, mind map)
- **Risk disclaimer:** กล่องท้ายทุกบทความ + หน้า Sales Page (มีอยู่ในเว็บแล้ว)

### 2. JSON-LD (ตัวอย่างบทความ)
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
      "author": { "@type": "Person", "name": "{{AUTHOR}}", "url": ".../author/" },
      "publisher": { "@type": "Organization", "name": "CalmBeforeClick", "url": ".../" },
      "mainEntityOfPage": { "@type": "WebPage", "@id": "{{CANONICAL}}" }
    },
    { "@type": "BreadcrumbList", "itemListElement": [
      { "@type": "ListItem", "position": 1, "name": "หน้าแรก", "item": ".../" },
      { "@type": "ListItem", "position": 2, "name": "บทความ", "item": ".../articles/" },
      { "@type": "ListItem", "position": 3, "name": "{{H1}}", "item": "{{CANONICAL}}" } ] },
    { "@type": "FAQPage", "mainEntity": [ {{FAQ_ITEMS_THAT_APPEAR_ON_PAGE}} ] }
  ]
}
```
*หน้า `/products/` ใช้ `Product` + `Offer` ราคา `490` `THB` (ยังไม่กำหนด USD)*

### 3. KPI
- GSC + analytics ตั้งแต่วันแรก; events: `click_book_cta`, `click_sample`, `newsletter_submit`
- 30 วัน: ตรวจ index coverage + hreflang (คาด 2–8 สัปดาห์สำหรับโดเมนใหม่)
- 60 วัน: Impressions/position ของ EN-001…006, 010, 011, 013 และ TH ART-01, 06, 10, 11
- 90 วัน: CTR < 2% → ปรับ title/meta; คำที่อยู่อันดับ 11–20 → เพิ่ม H2/H3

---

## 7_Changes_v3.2_to_v3.3

| รายการ | v3.2 | v3.3 |
| :--- | :--- | :--- |
| ART-02 KW | อารมณ์ในการเทรด (อ้าง 2/10) | **จิตวิทยาการลงทุน (2/10 จริง)** |
| ART-13 KW | ทำไมเทรดขาดทุน (อ้าง 2/10, จริง 0) | **เทรดหุ้น มือใหม่ (10/10)** |
| FAQ 3 ข้อ | มีแค่ placeholder | **18 บทความครบ** |
| รูปประกอบ | ไม่มี | **มีทุกแถว** |
| สถานะ | ไม่มี | **มี** |
| EN meta | 7 แถว 111–119 | **≥120 ทุกแถว** |
| ART-08 priority | P3 (ทั้งที่ EN 10/10) | **P2** |
| Article schema | ไม่มี image, inLanguage placeholder | **เพิ่ม image + ค่าจริง** |

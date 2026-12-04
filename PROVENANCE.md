# ที่มาต้นทางและความแตกต่างจากการปรับปรุง (Provenance & Improvements)

เอกสารนี้บันทึกที่มาต้นทาง (Upstream Provenance), สัญญาอนุญาต (License) และความแตกต่างที่เกิดจากการสร้างหรือปรับปรุงของเราสำหรับสกิลด้านเอกสารภาษาไทยทั้ง 9 ตัวในคลังนี้

---

## 1. `report-th` — สังเคราะห์และปรับปรุงต่อยอดโดยเรา

### ที่มาต้นทาง
อ้างอิงจาก [`skills/report-th/references/sources-and-adaptations.md`](skills/report-th/references/sources-and-adaptations.md) สกิลนี้ถูกสร้างขึ้นเมื่อ **29 ตุลาคม 2026** และปรับปรุงครั้งสำคัญเมื่อ **พฤศจิกายน–ธันวาคม 2026** โดยสังเคราะห์แนวคิดจากแหล่งต่าง ๆ ดังนี้:

| แหล่งต้นทาง | ส่วนที่นำมาใช้ | การปรับขอบเขตให้เข้ากับรายงานไทย |
| --- | --- | --- |
| `report-writer-th` (`PiNocPie/thai-claude-skills` / `VoltAgent/awesome-agent-skills` `academic-report`, MIT) | โครงร่างพื้นฐานและวัตถุประสงค์ของรายงานวิชาการ | เพิ่มการจับคู่เกณฑ์ประเมินกับหลักฐานจริง (Rubric-to-Evidence) และไม่ล็อกจำนวนหน้าหรือเทคโนโลยีตายตัว |
| `documents` และ `pdf` (OpenAI runtime) | แนวปฏิบัติเรื่องมุมผู้เขียน ความชัดของหัวข้อ/ตาราง และการตรวจภาพจริงของไฟล์ DOCX/PDF | เขียนใหม่เป็นกติกาในมุมผู้ใช้/กลุ่มผู้จัดทำ **ไม่ได้คัดลอกไฟล์ซอร์สที่มีข้อจำกัด License ของ OpenAI เข้ามา** |
| `deslopify` (`JuliusBrussee/skills`, `tells.md` และ `voices.md`) | แนวทางการสแกนสำนวนเชิงกลไก วิเคราะห์บริบท แก้ตามความหมาย และตรวจซ้ำ | ไม่รับประกันผล AI detector และคงศัพท์เทคนิค ความไม่แน่นอนทางสถิติ และคำเปิดเผยตามเกณฑ์ |
| `kien-thai` (`chakrit/kien-thai`, `register.md` และ `style-rules.md`, MIT) | โครงสร้างประโยคไทยธรรมชาติ การลดคำฟุ่มเฟือย การใช้กริยาตรง และความสม่ำเสมอของศัพท์ | ใช้เฉพาะ register `Academic long-form` ไม่ใช้กฎสรรพนามการตลาดหรือคำลงท้ายกันเอง และไม่บังคับใช้โมเดล Ollama ภายนอก |
| `thai-humanizer` (`citelogics-th/thai-humanizer`, `banned-words-th.md` และ `examples-th.md`, MIT) | รายการ AI-tell เฉพาะภาษาไทย (คำเชื่อมหัวประโยคซ้ำถี่, translationese, คำยกย่องเกินจริง, เศษคำแชตบอต, bullet หัวข้อหนา+โคลอน, การตรวจรอบสอง) | ผสานเพิ่มเมื่อ 2 ธ.ค. 2026 โดยกำหนดให้กฎของ `report-th` อยู่เหนือกว่า: รักษาระดับวิชาการ ไม่เติม `ครับ/ค่ะ` ไม่ตัด hedging และไม่แทรกผล 4 ขั้นตอนลงในรายงาน |
| `citation-formatter-th` (`PiNocPie/thai-claude-skills` / `VoltAgent/awesome-agent-skills`, MIT) | มาตรฐานความสม่ำเสมอของการอ้างอิง | เพิ่มกฎบังคับตรวจสอบ metadata ต้นทางก่อน ห้ามเดา DOI หรือข้อมูลบรรณานุกรมที่ขาด |
| บทเรียนจากงานจริงของผู้ใช้ | การคุมมุมผู้จัดทำ, ภาพหน้าจอจากระบบจริง, ลิงก์ที่ใช้งานได้จริง, การตรวจระบบและบันทึกเฝ้าระวัง | วางเป็นกติกากลางโดยไม่ฝังข้อมูลส่วนตัว URL หรือผลคะแนนของโปรเจกต์ใดไว้เป็นค่าเริ่มต้น |

### ความแตกต่างจากการปรับปรุงของเรา
เมื่อเทียบกับสกิลรายงานต้นทาง (`report-writer-th` ที่มีเพียง 46 บรรทัด) และระหว่างรุ่นแรกของ `report-th` (29 ต.ค. 2026) กับรุ่นล่าสุด (ธ.ค. 2026):

1. **ระบบหลักฐานและข้อเท็จจริง (`references/evidence-and-delivery.md`)**:
   - มี Working Ledger จับคู่ข้อเรียกร้องกับแหล่งข้อมูล รุ่น/วันที่ และผลที่สังเกตได้จริง
   - แยกชุด `validation` ออกจาก `test`, ห้ามเรียก $R^2$ ว่าเปอร์เซ็นต์ความแม่นยำ และแยกผลจริงออกจากข้อเสนอปรับปรุง
   - กำหนดขั้นตอนถ่ายภาพหน้าจอระบบจริง (รอผลคำนวณนิ่งก่อนจับภาพ) และตรวจสอบลิงก์ปลายทาง
2. **การคุมมุมผู้จัดทำและคุณภาพตาราง/เนื้อหา (`SKILL.md`)**:
   - แยกสรรพนามงานกลุ่ม (`เรา / ของเรา / คณะผู้จัดทำ`) และงานเดี่ยว (`ผู้จัดทำ`) และตัดประโยคมุมผู้ช่วย/ผู้ตรวจภายนอก
   - เพิ่มกฎการใช้ป้ายสถานะในตารางให้สั้นและตรงกันทุกจุด ไม่เติมวงเล็บอธิบายเรื่องสามัญสำนึก และตัดรหัสอ้างอิงไฟล์ภายในหรือเลขบรรทัดออกจากการอ้างอิง
   - เพิ่มการเรียกใช้ `project-management-th` แบบมีเงื่อนไขเมื่อรายงานมีส่วนบริหารโครงการ พร้อมตรวจความตรงกันกับไฟล์ติดตามงาน (`.xlsx`)
3. **การจัดย่อหน้ากระจายไทยใน Word / Google Docs (`references/evidence-and-delivery.md`)**:
   - แก้ปัญหา `WD_ALIGN_PARAGRAPH.THAI_JUSTIFY` ที่ทำให้ Word ยืดตัวอักษรห่างผิดปกติ (`ล ะ ล า ย`) ด้วย 4 กฎร่วมกัน: แยก alignment หัวข้อ/ตารางแคบเป็น `LEFT`, ตั้ง `w:rFonts` + `<w:lang w:val="th-TH" .../>`, แทรก Zero-Width Space (`U+200B`) เฉพาะช่วงตัวอักษรไทยด้วย PyThaiNLP `newmm` (ไม่แตะชื่อไฟล์/URL/อังกฤษ) และจัดการช่องว่างรอบ `/` ในตารางแคบ
4. **สคริปต์ตรวจรายงานอัตโนมัติ (`scripts/audit_report.py`)**:
   - อ่านไฟล์ `.txt`, `.md`, `.docx`, `.pdf` และออกรายงาน JSON ของจุดที่ควรทบทวน
   - รุ่นปรับปรุงเพิ่มกฎตรวจ `register_review` (เช่น `ครับ/ค่ะ`), `format_slop` (bullet หัวข้อหนา+โคลอน และอีโมจิ), ขยาย `assistant_voice` และ `style_candidate` จาก `thai-humanizer`, และเพิ่ม `_iter_thai_paragraphs` สำหรับจับ `connective_cluster` เมื่อมีคำเชื่อมหัวประโยคซ้ำตั้งแต่ 2 คำขึ้นไปในย่อหน้าเดียว

---

## 2. `project-management-th` — สร้างใหม่โดยเรา (Original)

### ที่มาต้นทาง
สร้างขึ้นใหม่เมื่อ **26 พฤศจิกายน 2026** จากประสบการณ์และบทเรียนการบริหารโครงการและการตรวจเอกสาร PM ในงาน Capstone, โปรเจกต์วิศวกรรม และการแข่งขัน (ไม่ได้ดัดแปลงจากสกิลภายนอก)

### ความสามารถและจุดแตกต่างที่ออกแบบไว้
- **Planning & Cut-List**: แตกงานให้ครบทุกสายงานพร้อม Owner 1 คน + Predecessor + Priority & Cut-List ล่วงหน้า และตั้ง Buffer ก่อนเส้นตาย
- **Measurable AC & Shared DoD**: กำหนดเกณฑ์ผ่านที่วัดเป็นตัวเลข/สถานะได้จริง หลีกเลี่ยงคำกว้าง ๆ
- **Risk with Measurable Triggers**: แยกหมวด `Human / Environment / Technical` พร้อม Trigger ตัวเลข/เงื่อนไข, วิธีลดความเสี่ยง และ Plan B
- **Single Source of Truth**: บังคับให้ Excel Tracker (Planner / Gantt / Risk / Checkpoint / Decision Log) ตรงกับรายงาน Word/PDF เสมอ พร้อมเช็กลิสต์ความเรียบร้อยของ Gantt (`Period Highlight`, `Actual Start` vs `Predecessor`, ไม่ขึ้น `###`)
- **Decision Log & Cross-Verification**: บันทึกการตัดสินใจแม้ในกรณี "คงแผน (Hold Plan)" ทุก Checkpoint, กำหนด Cross-Owner Check (ผู้ตรวจรับต้องไม่ใช่ Owner) และ `Keep / Problem / Try` ที่ระบุ Owner และวิธีวัดผล

---

## 3. `kien-thai` — ต้นฉบับจากชุมชน (คงสภาพเดิม)

- **ที่มาต้นทาง**: [`chakrit/kien-thai`](https://github.com/chakrit/kien-thai) โดย Chakrit Wichian (`skills/kien-thai`, License: MIT)
- **ความแตกต่างจากการปรับปรุงของเรา**: **ไม่มีการแก้ไขไฟล์ภายในสกิล** (คัดลอกตรงจากต้นฉบับ 100% พร้อมแนบ `LICENSE` MIT จาก root ของ repo ต้นทาง) แต่ถูกนำไปใช้เป็นฐานโครงสร้างประโยคไทย 7 เฟรมใน `report-th` เฉพาะระดับ `Academic long-form`

---

## 4. `thai-humanizer` — ต้นฉบับจากชุมชน (คงสภาพเดิม)

- **ที่มาต้นทาง**: [`citelogics-th/thai-humanizer`](https://github.com/citelogics-th/thai-humanizer) (License: MIT; ต้นทางระบุว่าดัดแปลงแนวคิดจาก [`blader/humanizer`](https://github.com/blader/humanizer) และ Wikipedia *Signs of AI writing*)
- **ความแตกต่างจากการปรับปรุงของเรา**: **ไม่มีการแก้ไขไฟล์ภายในสกิล** (คัดลอกตรงจาก commit `17615e9` บน `main` ของ repo ต้นทาง 100%) แต่แนวคิดและรายการคำต้องห้ามถูกนำไปบูรณาการใน `report-th` และ `audit_report.py` พร้อมกฎ Override เพื่อคงระดับภาษาเชิงวิชาการ

---

## 5. ชุดสกิลเอกสารภาษาไทยจาก `PiNocPie/thai-claude-skills` (5 สกิล — คงสภาพเดิม)

| สกิล | ต้นทางชั้นแรก (Upstream) | ผู้แปล/ดัดแปลงเป็นไทย | License | การแก้ไขของเรา |
| --- | --- | --- | --- | --- |
| `report-writer-th` | `VoltAgent/awesome-agent-skills` (`skills/academic-report`) | `PiNocPie/thai-claude-skills` | MIT | **ไม่แก้ไขตัวไฟล์เดิม** (นำแนวคิดไปต่อยอดเป็น `report-th`) |
| `citation-formatter-th` | `VoltAgent/awesome-agent-skills` (`skills/citation-formatter`) | `PiNocPie/thai-claude-skills` | MIT | **ไม่แก้ไขตัวไฟล์เดิม** (เรียกใช้อ้างอิงร่วมกับ `report-th` พร้อมเพิ่มกฎตรวจ metadata ใน `report-th`) |
| `paper-summary-th` | `VoltAgent/awesome-agent-skills` (`skills/paper-summarizer`) | `PiNocPie/thai-claude-skills` | MIT | **ไม่แก้ไขตัวไฟล์เดิม** |
| `meeting-minutes-th` | `VoltAgent/awesome-agent-skills` (`skills/meeting-minutes`) | `PiNocPie/thai-claude-skills` | MIT | **ไม่แก้ไขตัวไฟล์เดิม** |
| `business-case-th` | `w95/awesome-claude-corporate-skills` (`07-operations/business-case-builder`) | `PiNocPie/thai-claude-skills` | MIT | **ไม่แก้ไขตัวไฟล์เดิม** |

> หมายเหตุ: จากการตรวจสอบ ณ วันที่ 4 ธันวาคม 2026 ลิงก์คลัง `https://github.com/PiNocPie/thai-claude-skills.git` ไม่สามารถเข้าถึงได้แล้ว (`Repository not found`) แต่ข้อความระบุที่มาต้นทางและ License MIT ยังคงปรากฏครบถ้วนใน `SKILL.md` ของแต่ละสกิล

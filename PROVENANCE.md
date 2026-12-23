# ที่มาต้นทางและความแตกต่างจากการปรับปรุง (Provenance & Improvements)

เอกสารนี้บันทึกที่มาต้นทาง (Upstream Provenance), สัญญาอนุญาต (License) และความแตกต่างที่เกิดจากการสร้างหรือปรับปรุงของเราสำหรับสกิลด้านเอกสารภาษาไทย (`skills/`) และสายออกแบบ UI (`ui/`) ในคลังนี้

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
เมื่อเทียบกับสกิลรายงานต้นทาง (`report-writer-th` ที่มีเพียง 46 บรรทัด) และระหว่างรุ่นแรกของ `report-th` (29 ต.ค. 2026) กับรุ่นล่าสุด (5–9 ธ.ค. 2026):

1. **ระบบหลักฐานและโหมดเอกสารฝั่งลูกค้า (`SKILL.md`, `references/evidence-and-delivery.md`)**:
   - มี Working Ledger จับคู่ข้อเรียกร้องกับแหล่งข้อมูล รุ่น/วันที่ และผลที่สังเกตได้จริง
   - แยกชุด `validation` ออกจาก `test`, ห้ามเรียก $R^2$ ว่าเปอร์เซ็นต์ความแม่นยำ และแยกผลจริงออกจากข้อเสนอปรับปรุง
   - ผนวกความสามารถจาก `report-writer-th` และเพิ่มโหมดเอกสารผู้มีส่วนได้ส่วนเสีย/ลูกค้า (`--audience stakeholder`) พร้อมหลักขอข้อมูลจากลูกค้าแบบยืดหยุ่น และรูปแบบแผนภาพ Workflow แนวนอน A4 พร้อมรหัสอ้างอิงขั้นตอน
   - กำหนดขั้นตอนถ่ายภาพหน้าจอระบบจริง (รอผลคำนวณนิ่งก่อนจับภาพ) และตรวจสอบลิงก์ปลายทาง
2. **การคุมมุมผู้จัดทำและคุณภาพตาราง/เนื้อหา (`SKILL.md`)**:
   - แยกสรรพนามงานกลุ่ม (`เรา / ของเรา / คณะผู้จัดทำ`) และงานเดี่ยว (`ผู้จัดทำ`) และตัดประโยคมุมผู้ช่วย/ผู้ตรวจภายนอก
   - กำหนดการเรียกบุคคลจากองค์กรภายนอกด้วยตำแหน่ง/บทบาททางการแบบบุคคลที่สาม
   - เพิ่มกฎการใช้ป้ายสถานะในตารางให้สั้นและตรงกันทุกจุด ไม่เติมวงเล็บอธิบายเรื่องสามัญสำนึก และตัดรหัสอ้างอิงไฟล์ภายในหรือเลขบรรทัดออกจากการอ้างอิง
   - เพิ่มการเรียกใช้ `project-management-th` แบบมีเงื่อนไขเมื่อรายงานมีส่วนบริหารโครงการ พร้อมตรวจความตรงกันของทุกไฟล์อ้างอิงร่วมกัน
3. **มาตรฐานการจัดหน้าเอกสารไทยเหนือค่าเริ่มต้นสากลของ `documents` และการจัดย่อหน้ากระจายไทย (`SKILL.md`, `references/evidence-and-delivery.md`)**:
   - กำหนดให้มาตรฐานเอกสารไทยของ `report-th` ชนะค่าเริ่มต้นแบบตะวันตกของ `documents`: ใช้กระดาษ **A4** (แทน US Letter 8.5×11), ขอบกระดาษไทย, ฟอนต์ `TH Sarabun New` / `TH SarabunPSK` 16 pt (หรือ `Sarabun` 13–14 pt), **ย่อหน้าบรรทัดแรก** สำหรับรายงานวิชาการ/ราชการไทย (`first_line_indent` 0.5 นิ้ว / 1.25 ซม.), ตารางพื้นขาวเรียบง่าย (ไม่บังคับหัวตารางสีน้ำเงินเข้ม+แถบสลับสีแบบสากล), วันที่ `พ.ศ.` และปก/เลขหน้าแบบไทย
   - แก้ปัญหา `WD_ALIGN_PARAGRAPH.THAI_JUSTIFY` ที่ทำให้ Word ยืดตัวอักษรห่างผิดปกติด้วย 4 กฎร่วมกัน: แยก alignment หัวข้อ/ตารางแคบเป็น `LEFT`, ตั้ง `w:rFonts` + `<w:lang w:val="th-TH" .../>`, แทรก `U+200B` เฉพาะช่วงตัวอักษรไทยด้วย PyThaiNLP `newmm` + พจนานุกรมคำเฉพาะ, ใช้ `U+2011` กับรหัส/ช่วงค่า (`DATA-01`, `50-100`), ตั้ง `w:tblHeader`/`w:cantSplit`/`w:tblLayout="fixed"`, และคู่มือส่งออกผ่าน Word COM บน Windows อย่างปลอดภัย
4. **สคริปต์ตรวจรายงานอัตโนมัติ (`scripts/audit_report.py`)**:
   - อ่านไฟล์ `.txt`, `.md`, `.docx`, `.pdf` (normalize `U+200B` และ `U+2011` ก่อนตรวจ) และออกรายงาน JSON ของจุดที่ควรทบทวน
   - รองรับ `--audience stakeholder` สำหรับกรองศัพท์พัฒนาเชิงลึกในเอกสารฝั่งลูกค้า และเพิ่มกฎ `register_review`, `format_slop`, ขยาย `assistant_voice` / `style_candidate` จาก `thai-humanizer`, รวมถึง `_iter_thai_paragraphs` จับ `connective_cluster`

---

## 2. `thai-prose-craft` — ควบรวมและปรับปรุง `SKILL.md` โดยเรา

### ที่มาต้นทาง
ควบรวมจากสกิลโอเพนซอร์ส 2 ตัว (สร้างเมื่อ **7 ธันวาคม 2026** และปรับปรุง `SKILL.md` เพิ่มเติมเมื่อ **9 ธันวาคม 2026**, License: MIT ใน [`skills/thai-prose-craft/LICENSE`](skills/thai-prose-craft/LICENSE)):
- [`chakrit/kien-thai`](https://github.com/chakrit/kien-thai) โดย Chakrit Wichian (License: MIT) — โฟลเดอร์ `references/` (8 ไฟล์) และ `scripts/`
- [`citelogics-th/thai-humanizer`](https://github.com/citelogics-th/thai-humanizer) (License: MIT) — `banned-words-th.md` และ `examples-th.md`

### ความแตกต่างจากการปรับปรุงของเรา
- รวมไฟล์อ้างอิงและสคริปต์ของทั้งสองสกิลไว้ในชุดเดียวโดยคงเนื้อหาใน `references/` และ `scripts/` ไว้ครบถ้วน
- แก้ปัญหาฉบับควบรวมแรกที่ย่อ `SKILL.md` เหลือ 32 บรรทัดจนสไตล์เปลี่ยน ด้วยการเขียน [`skills/thai-prose-craft/SKILL.md`](skills/thai-prose-craft/SKILL.md) ใหม่ (83 บรรทัด) ให้ครบทั้ง **7 เฟรมโครงสร้างประโยค (`f1`–`f7`)**, **6 Register families + Person deixis**, โควตาคำเชื่อม, `no-recap-close`, **AI-tell 17 รูปแบบ**, กฎ Scope precedence เมื่อเรียกใช้จาก `report-th`, และ Reference Map ชี้ครบทุกไฟล์ใน `references/`

---

## 3. `project-management-th` — สร้างใหม่โดยเรา (Original)

### ที่มาต้นทาง
สร้างขึ้นใหม่เมื่อ **26 พฤศจิกายน 2026** จากประสบการณ์และบทเรียนการบริหารโครงการและการตรวจเอกสาร PM ในงาน Capstone, โปรเจกต์วิศวกรรม และการแข่งขัน (ไม่ได้ดัดแปลงจากสกิลภายนอก)

### ความสามารถและจุดแตกต่างที่ออกแบบไว้
- **Planning & Cut-List**: แตกงานให้ครบทุกสายงานพร้อม Owner 1 คน + Predecessor + Priority & Cut-List ล่วงหน้า และตั้ง Buffer ก่อนเส้นตาย
- **Measurable AC & Shared DoD**: กำหนดเกณฑ์ผ่านที่วัดเป็นตัวเลข/สถานะได้จริง หลีกเลี่ยงคำกว้าง ๆ
- **Risk with Measurable Triggers**: แยกหมวด `Human / Environment / Technical` พร้อม Trigger ตัวเลข/เงื่อนไข, วิธีลดความเสี่ยง และ Plan B
- **Single Source of Truth**: บังคับให้ Excel Tracker (Planner / Gantt / Risk / Checkpoint / Decision Log) ตรงกับรายงาน Word/PDF เสมอ พร้อมเช็กลิสต์ความเรียบร้อยของ Gantt (`Period Highlight`, `Actual Start` vs `Predecessor`, ไม่ขึ้น `###`)
- **Decision Log & Cross-Verification**: บันทึกการตัดสินใจแม้ในกรณี "คงแผน (Hold Plan)" ทุก Checkpoint, กำหนด Cross-Owner Check (ผู้ตรวจรับต้องไม่ใช่ Owner) และ `Keep / Problem / Try` ที่ระบุ Owner และวิธีวัดผล

---

## 4. `kien-thai` — ต้นฉบับจากชุมชน (คงสภาพเดิม)

- **ที่มาต้นทาง**: [`chakrit/kien-thai`](https://github.com/chakrit/kien-thai) โดย Chakrit Wichian (`skills/kien-thai`, License: MIT)
- **ความแตกต่างจากการปรับปรุงของเรา**: **ไม่มีการแก้ไขไฟล์ภายในสกิล** (คัดลอกตรงจากต้นฉบับ 100% พร้อมแนบ `LICENSE` MIT จาก root ของ repo ต้นทาง) ปัจจุบันถูกรวมเข้าใน `thai-prose-craft` แล้ว แต่ยังคงชุดแยกตัวไว้เพื่อการอ้างอิง

---

## 5. `thai-humanizer` — ต้นฉบับจากชุมชน (คงสภาพเดิม)

- **ที่มาต้นทาง**: [`citelogics-th/thai-humanizer`](https://github.com/citelogics-th/thai-humanizer) (License: MIT; ต้นทางระบุว่าดัดแปลงแนวคิดจาก [`blader/humanizer`](https://github.com/blader/humanizer) และ Wikipedia *Signs of AI writing*)
- **ความแตกต่างจากการปรับปรุงของเรา**: **ไม่มีการแก้ไขไฟล์ภายในสกิล** (คัดลอกตรงจาก commit `17615e9` บน `main` ของ repo ต้นทาง 100%) ปัจจุบันถูกรวมเข้าใน `thai-prose-craft` แล้ว แต่ยังคงชุดแยกตัวไว้เพื่อการอ้างอิง

---

## 6. ชุดสกิลเอกสารภาษาไทยจาก `PiNocPie/thai-claude-skills` (5 สกิล — คงสภาพเดิม)

| สกิล | ต้นทางชั้นแรก (Upstream) | ผู้แปล/ดัดแปลงเป็นไทย | License | การแก้ไขของเรา |
| --- | --- | --- | --- | --- |
| `report-writer-th` | `VoltAgent/awesome-agent-skills` (`skills/academic-report`) | `PiNocPie/thai-claude-skills` | MIT | **ไม่แก้ไขตัวไฟล์เดิม** (นำแนวคิดไปต่อยอดเป็น `report-th`) |
| `citation-formatter-th` | `VoltAgent/awesome-agent-skills` (`skills/citation-formatter`) | `PiNocPie/thai-claude-skills` | MIT | **ไม่แก้ไขตัวไฟล์เดิม** (เรียกใช้อ้างอิงร่วมกับ `report-th` พร้อมเพิ่มกฎตรวจ metadata ใน `report-th`) |
| `paper-summary-th` | `VoltAgent/awesome-agent-skills` (`skills/paper-summarizer`) | `PiNocPie/thai-claude-skills` | MIT | **ไม่แก้ไขตัวไฟล์เดิม** |
| `meeting-minutes-th` | `VoltAgent/awesome-agent-skills` (`skills/meeting-minutes`) | `PiNocPie/thai-claude-skills` | MIT | **ไม่แก้ไขตัวไฟล์เดิม** |
| `business-case-th` | `w95/awesome-claude-corporate-skills` (`07-operations/business-case-builder`) | `PiNocPie/thai-claude-skills` | MIT | **ไม่แก้ไขตัวไฟล์เดิม** |

> หมายเหตุ: จากการตรวจสอบ ณ วันที่ 4 ธันวาคม 2026 ลิงก์คลัง `https://github.com/PiNocPie/thai-claude-skills.git` ไม่สามารถเข้าถึงได้แล้ว (`Repository not found`) แต่ข้อความระบุที่มาต้นทางและ License MIT ยังคงปรากฏครบถ้วนใน `SKILL.md` ของแต่ละสกิล

---

## 7. `ui/ui-design-studio` — สกิลรวมสาย UI/UX (สังเคราะห์และจัดโครงสร้างโดยเรา)

รวมสกิลสายออกแบบและพัฒนา UI 6 ตัวเข้าด้วยกันในโฟลเดอร์ [`ui/ui-design-studio/`](ui/ui-design-studio/SKILL.md) โดยแยกเป็น 2 โหมดหลัก (**Mode A: Build New UI** และ **Mode B: Redesign / Polish Existing UI**) พร้อมคงไฟล์ `SKILL.md`, `references/`, `scripts/`, `data/` และไฟล์ License ของแต่ละโมดูลไว้ใน `modules/`:

| โมดูลย่อย (`modules/`) | แหล่งที่มา / ผู้พัฒนา | License ต้นทาง | บทบาทที่นำมาใช้ |
| --- | --- | --- | --- |
| `hallmark` | `Hallmark contributors` | MIT (`modules/hallmark/LICENSE`) | กฎคุณภาพขั้นต่ำ (The Floor), gates, และสคริปต์ `sloplint.mjs` |
| `unslop` | Damir Sokolovsky (`heydamir/unslop`) | CC-BY-4.0 (ระบุผู้สร้างใน `SKILL.md`) | เวิร์กโฟลว์ตรวจและแก้หน้าตา AI-slop 9 ขั้นตอน + `snapshot.mjs` |
| `ui-ux-pro-max` | `ui-ux-pro-max` local intelligence | — | ฐานข้อมูล `data/` และ `scripts/` ค้นหาสไตล์ คู่สี ฟอนต์ และแนวทาง UX |
| `interface-kit` | `interface-kit` | — | แนวทาง Component, Accessibility, Motion และ Spatial craft |
| `ui-styling` | `claudekit` (`ui-styling`) | MIT (`modules/ui-styling/LICENSE.txt`) | รูปแบบ `shadcn/ui`, Tailwind CSS, `canvas-fonts/` และ `scripts/` |
| `frontend-design` | `frontend-design` | Apache-2.0 (`modules/frontend-design/LICENSE.txt`) | แนวทางวาง Aesthetic direction ให้หน้าเว็บมีเอกลักษณ์ |

**ส่วนที่พัฒนาและจัดทำเพิ่มเติมใน `ui-design-studio`:**
- เขียน [`SKILL.md`](ui/ui-design-studio/SKILL.md) กลางเพื่อแบ่งหน้าที่ชัดเจนระหว่างการสร้างหน้าเว็บใหม่กับงานรีดีไซน์หน้าเก่า พร้อมเพิ่มหมวด **Field-Tested Mobile & Live-State UI Patterns** (เช็ก `390×500` ตอนเปิดคีย์บอร์ด, grid สำหรับ multi-actor, การแยกสถานะด้วยสี, `@keyframes` กันหน้าจอกะพริบ, และแนวทาง concept-first redesign)
- สร้าง [`references/frontend-ecosystem-stack.md`](ui/ui-design-studio/references/frontend-ecosystem-stack.md) รวมกฎเช็ก `package.json` ก่อนลงแพ็กเกจ, กฎรวมชุด `shadcn/ui` และลิงก์เอกสาร/`llms.txt` ของเครื่องมือ UI และ Animation/2D/3D (รวม 25 รายการ)

---

## 8. `report-en` และ `deslopify` (ซิงก์เพิ่มจากเครื่อง — 21 ธันวาคม 2026)

| สกิล | แหล่งที่มา / ผู้พัฒนา | องค์ประกอบที่ซิงก์ | หมายเหตุ |
| --- | --- | --- | --- |
| [`report-en`](skills/report-en/SKILL.md) | สร้างและสังเคราะห์คู่ขนานกับ `report-th` (29 ต.ค. 2026) | `SKILL.md`, `agents/openai.yaml`, `references/evidence-and-delivery.md`, `references/sources-and-adaptations.md`, `scripts/audit_report.py` (5 ไฟล์) | บันทึกที่มาครบถ้วนใน [`skills/report-en/references/sources-and-adaptations.md`](skills/report-en/references/sources-and-adaptations.md) ไม่รวมซอร์สของ OpenAI runtime |
| [`deslopify`](skills/deslopify/SKILL.md) | `JuliusBrussee/skills` (`deslopify`) | `SKILL.md`, `cli.py`, `core.py`, `references/`, `scripts/`, `tests/` (32 ไฟล์) | คัดกรองไม่รวม `__pycache__/`, `*.pyc`, และ `.DS_Store` |

---

## 9. `video/video-editor` (ซิงก์เพิ่มจากเครื่อง — 23 ธันวาคม 2026)

| สกิล | องค์ประกอบที่ซิงก์ | ความสามารถหลัก | หมายเหตุ |
| --- | --- | --- | --- |
| [`video-editor`](video/video-editor/SKILL.md) | `SKILL.md`, `references/scripted-pipeline-and-qa.md`, `scripts/clip_helper.py` (3 ไฟล์) | ตัดต่อวิดีโอบนเครื่องด้วย `FFmpeg`, `auto-editor`, และ Python (trim, merge, reframe 9:16 crop/blur, auto-cut silence, แปลง `.MOV`→`.MP4`, แยก/เปลี่ยนเสียง, ฝังซับไตเติล) + แนวทางซิงก์ `.srt`/`.ass` และ QA | ตรวจสอบแล้วไม่มี path เฉพาะเครื่องหรือข้อมูลส่วนตัว; ใช้ `shutil.which` / `imageio_ffmpeg` fallback |

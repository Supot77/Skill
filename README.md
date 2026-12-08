# Agent Skills Collection

คลังรวม Agent Skills สำหรับงานเอกสารภาษาไทยเชิงวิชาการ/โครงการ (`skills/`) และงานออกแบบพัฒนา UI (`ui/`) รวบรวมจากสกิลที่พัฒนา/สังเคราะห์เอง และสกิลโอเพนซอร์สจากชุมชนภายใต้ License ต้นทาง

> หมายเหตุ: สกิลระดับระบบที่มีข้อจำกัดด้าน License เชิงพาณิชย์/ห้ามเผยแพร่ต่อ (เช่น `documents` และ `pdf` จาก OpenAI runtime) **ไม่ได้ถูกรวมไว้ในคลังนี้**

## หมวด UI / Frontend (`ui/`)

| สกิล | บทบาทหลัก | สถานะการพัฒนาในคลังนี้ | องค์ประกอบภายใน |
| --- | --- | --- | --- |
| [`ui-design-studio`](ui/ui-design-studio/SKILL.md) | สกิลรวมสาย UI/UX ครบวงจร (Build New UI + Redesign/Polish ลดหน้าตา AI-slop + คลัง Stack & Animation) | **สังเคราะห์และรวมโมดูลเอง** | รวม `hallmark`, `unslop`, `ui-ux-pro-max`, `interface-kit`, `ui-styling`, `frontend-design` และคู่มือ [`frontend-ecosystem-stack.md`](ui/ui-design-studio/references/frontend-ecosystem-stack.md) |

## หมวดงานเอกสารและภาษาไทย (`skills/` — 9 สกิล)

| สกิล | บทบาทหลัก | สถานะการพัฒนาในคลังนี้ | ที่มาต้นทาง |
| --- | --- | --- | --- |
| [`report-th`](skills/report-th/SKILL.md) | จัดทำและตรวจรายงานภาษาไทย (Word / PDF / Markdown / Google Docs) แบบอิงหลักฐานและมุมผู้จัดทำ | **สร้างและปรับปรุงต่อยอดเอง** | สังเคราะห์จาก `report-writer-th`, `kien-thai`, `thai-humanizer`, `deslopify`, `citation-formatter-th`, แนวปฏิบัติ `documents`/`pdf` และข้อแก้ไขจริง |
| [`project-management-th`](skills/project-management-th/SKILL.md) | บริหารโครงการและซิงก์เอกสารติดตามงาน (`.xlsx`) กับรายงาน (Word/PDF) | **สร้างใหม่เอง (Original)** | พัฒนาขึ้นใหม่เองจากบทเรียนการทำโปรเจกต์และการตรวจเอกสาร PM |
| [`kien-thai`](skills/kien-thai/SKILL.md) | ปรับโครงสร้างประโยคไทย 7 เฟรมให้อ่านลื่นแบบคนไทยเขียนจริง | ต้นฉบับเดิม (ไม่แก้ไข) | [`chakrit/kien-thai`](https://github.com/chakrit/kien-thai) (MIT) |
| [`thai-humanizer`](skills/thai-humanizer/SKILL.md) | ตรวจจับและลบร่องรอย AI เฉพาะภาษาไทย 17 รูปแบบ + ลิสต์คำต้องห้าม | ต้นฉบับเดิม (ไม่แก้ไข) | [`citelogics-th/thai-humanizer`](https://github.com/citelogics-th/thai-humanizer) (MIT) |
| [`report-writer-th`](skills/report-writer-th/SKILL.md) | โครงร่างเขียนรายงานวิชาภาษาไทยสำหรับนักศึกษา | ต้นฉบับเดิม (ไม่แก้ไข) | `PiNocPie/thai-claude-skills` ← [`VoltAgent/awesome-agent-skills` (`academic-report`)](https://github.com/VoltAgent/awesome-agent-skills/tree/main/skills/academic-report) (MIT) |
| [`citation-formatter-th`](skills/citation-formatter-th/SKILL.md) | จัดรูปแบบรายการอ้างอิง APA / MLA / Chicago | ต้นฉบับเดิม (ไม่แก้ไข) | `PiNocPie/thai-claude-skills` ← [`VoltAgent/awesome-agent-skills` (`citation-formatter`)](https://github.com/VoltAgent/awesome-agent-skills/tree/main/skills/citation-formatter) (MIT) |
| [`paper-summary-th`](skills/paper-summary-th/SKILL.md) | สรุปและตีความงานวิจัยภาษาอังกฤษเป็นภาษาไทย | ต้นฉบับเดิม (ไม่แก้ไข) | `PiNocPie/thai-claude-skills` ← [`VoltAgent/awesome-agent-skills` (`paper-summarizer`)](https://github.com/VoltAgent/awesome-agent-skills/tree/main/skills/paper-summarizer) (MIT) |
| [`meeting-minutes-th`](skills/meeting-minutes-th/SKILL.md) | สรุปรายงานการประชุมพร้อม action items, owner และ deadline | ต้นฉบับเดิม (ไม่แก้ไข) | `PiNocPie/thai-claude-skills` ← [`VoltAgent/awesome-agent-skills` (`meeting-minutes`)](https://github.com/VoltAgent/awesome-agent-skills/tree/main/skills/meeting-minutes) (MIT) |
| [`business-case-th`](skills/business-case-th/SKILL.md) | ร่างเอกสาร Business Case สำหรับเสนออนุมัติ | ต้นฉบับเดิม (ไม่แก้ไข) | `PiNocPie/thai-claude-skills` ← [`w95/awesome-claude-corporate-skills` (`business-case-builder`)](https://github.com/w95/awesome-claude-corporate-skills/tree/main/07-operations/business-case-builder) (MIT) |

รายละเอียดที่มาต้นทางและการเปรียบเทียบความแตกต่างทั้งหมดดูได้ที่ [PROVENANCE.md](PROVENANCE.md)

## สรุปการปรับปรุงสำคัญของเรา

1. **`report-th` (สังเคราะห์และต่อยอดอย่างเป็นระบบ)**
   - ยกระดับจากคำแนะนำสั้น ๆ ของ `report-writer-th` ให้มี **Rubric-to-Evidence Ledger**, **มุมมองผู้จัดทำ** (`เรา/คณะผู้จัดทำ` หรือ `ผู้จัดทำ`) และแยกผล `validation` ออกจาก `test`
   - รวมกฎจาก `kien-thai` (`Academic long-form`) และ `thai-humanizer` เข้าด้วยกันโดยให้กฎวิชาการของ `report-th` อยู่เหนือกว่า (ไม่ลดทอนเป็นภาษากันเอง ไม่เติมครับ/ค่ะ ไม่ตัด hedging ทางสถิติ และไม่แก้ข้อความอ้างอิงตรงในภาคผนวก)
   - พัฒนา [`scripts/audit_report.py`](skills/report-th/scripts/audit_report.py) ตรวจ `.txt`, `.md`, `.docx`, `.pdf` สำหรับชี้จุดตรวจซ้ำ รวมถึงตรวจคลัสเตอร์คำเชื่อมหัวประโยคภาษาไทย (`connective_cluster` ≥ 2 คำในย่อหน้าเดียว), `format_slop`, `register_review` และ `outside_author`
   - เพิ่มคู่มือเทคนิคการจัดย่อหน้ากระจายไทยใน Word / Google Docs (`WD_ALIGN_PARAGRAPH.THAI_JUSTIFY` + แทรก `U+200B` เฉพาะช่วงตัวอักษรไทยด้วย PyThaiNLP `newmm` + `w:lang th-TH`) ใน [`references/evidence-and-delivery.md`](skills/report-th/references/evidence-and-delivery.md) เพื่อแก้ปัญหาตัวอักษรถูกยืดห่างหรือตัดขาดกลางคำ
   - เชื่อมต่อแบบมีเงื่อนไขกับ `project-management-th` เมื่อรายงานมีเนื้อหาการบริหารโครงการ และเพิ่มกฎความสม่ำเสมอของป้ายสถานะในตารางและการตัดรหัสอ้างอิงภายในไฟล์ที่ไม่ใช่อ้างอิงทางวิชาการ

2. **`project-management-th` (สร้างใหม่)**
   - ออกแบบวงจรบริหารโครงการ 5 ขั้น (`วางแผน → ติดตาม → ตอบสนอง → ตรวจยืนยัน → เรียนรู้`) ที่ผูกกับงานเอกสารจริง
   - เน้น **Single Source of Truth** ระหว่างสเปรดชีตติดตามงาน (`.xlsx` / Gantt) กับรายงาน (Word/PDF), Risk พร้อม Trigger เชิงตัวเลข, AC/DoD ที่วัดผลได้, Decision Log ที่บันทึกแม้กรณี "คงแผน", Cross-Owner Check และ Keep/Problem/Try

3. **สกิลต้นฉบับจากภายนอก 7 ตัว (`kien-thai`, `thai-humanizer` และชุด 5 สกิลจาก `PiNocPie`)**
   - คงไฟล์ต้นฉบับไว้ครบถ้วนโดยไม่ได้แก้ไขไฟล์ภายใน เพื่อรักษาความถูกต้องของต้นทางและ License MIT ของผู้สร้างเดิม แล้วนำแนวคิดมาเชื่อมต่อและควบคุมขอบเขตการใช้งานผ่าน `report-th`

## การใช้งาน

คัดลอกโฟลเดอร์สกิลที่ต้องการจาก `skills/<skill-name>` หรือ `ui/<skill-name>` ไปวางในไดเรกทอรีสกิลของ Agent ที่ใช้งาน เช่น:
- `.codex/skills/`
- `.claude/skills/`
- `.gemini/config/skills/`
- `.agents/skills/`

หากใช้ `report-th` คู่กับสคริปต์ตรวจรายงานและเอกสาร `.docx` / `.pdf`:
```bash
python skills/report-th/scripts/audit_report.py path/to/report.docx --language th --author group
```
(การสแกนไฟล์ `.pdf` ต้องใช้แพ็กเกจ `pypdf` และการจัดคำกระจายไทยใน `.docx` ตามคู่มือใช้ `pythainlp` และ `python-docx`)

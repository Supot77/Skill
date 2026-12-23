# Agent Skills Collection

คลังรวม Agent Skills สำหรับงานเอกสารภาษาไทย/อังกฤษ (`skills/`), งานออกแบบพัฒนา UI (`ui/`), และงานตัดต่อวิดีโอบนเครื่อง (`video/`) รวบรวมจากสกิลที่พัฒนา/สังเคราะห์เอง และสกิลโอเพนซอร์สจากชุมชนภายใต้ License ต้นทาง

> หมายเหตุ: สกิลระดับระบบที่มีข้อจำกัดด้าน License เชิงพาณิชย์/ห้ามเผยแพร่ต่อ (เช่น `documents` และ `pdf` จาก OpenAI runtime) **ไม่ได้ถูกรวมไว้ในคลังนี้**

## หมวดตัดต่อวิดีโอบนเครื่อง (`video/`)

| สกิล | บทบาทหลัก | สถานะการพัฒนาในคลังนี้ | องค์ประกอบภายใน |
| --- | --- | --- | --- |
| [`video-editor`](video/video-editor/SKILL.md) | ตัด, trim, merge, แปลง 16:9→9:16 (Shorts/TikTok), ตัดช่วงเงียบ (dead air), แปลง `.MOV`→`.MP4`, แยก/เปลี่ยนเสียง และฝังซับไตเติลบนเครื่องด้วย `FFmpeg`, `auto-editor`, และ Python | ซิงก์จากเครื่อง (ไม่มีข้อมูลส่วนตัว/path ตายตัว) | `SKILL.md`, [`references/scripted-pipeline-and-qa.md`](video/video-editor/references/scripted-pipeline-and-qa.md), [`scripts/clip_helper.py`](video/video-editor/scripts/clip_helper.py) |

## หมวด UI / Frontend (`ui/`)

| สกิล | บทบาทหลัก | สถานะการพัฒนาในคลังนี้ | องค์ประกอบภายใน |
| --- | --- | --- | --- |
| [`ui-design-studio`](ui/ui-design-studio/SKILL.md) | สกิลรวมสาย UI/UX ครบวงจร (Build New UI + Redesign/Polish ลดหน้าตา AI-slop + คลัง Stack & Animation + Mobile/Live-State Patterns) | **สังเคราะห์และรวมโมดูลเอง** | รวม `hallmark`, `unslop`, `ui-ux-pro-max`, `interface-kit`, `ui-styling`, `frontend-design` และคู่มือ [`frontend-ecosystem-stack.md`](ui/ui-design-studio/references/frontend-ecosystem-stack.md) |

## หมวดงานเอกสารและภาษา (`skills/` — 12 สกิล: 9 สกิลใช้งานหลัก + 3 ต้นฉบับแยกตัว)

| สกิล | บทบาทหลัก | สถานะการพัฒนาในคลังนี้ | ที่มาต้นทาง |
| --- | --- | --- | --- |
| [`report-th`](skills/report-th/SKILL.md) | จัดทำและตรวจรายงานภาษาไทย (Word / PDF / Markdown / Google Docs) แบบอิงหลักฐาน มุมผู้จัดทำ และมาตรฐานจัดหน้าไทย | **สร้างและปรับปรุงต่อยอดเอง** | สังเคราะห์จาก `report-writer-th`, `thai-prose-craft` (`kien-thai` + `thai-humanizer`), `deslopify`, `citation-formatter-th`, แนวปฏิบัติ `documents`/`pdf` และข้อแก้ไขจริง |
| [`report-en`](skills/report-en/SKILL.md) | จัดทำและตรวจรายงานภาษาอังกฤษ (Word / PDF / Markdown / Google Docs) แบบอิงหลักฐานและมุมผู้จัดทำ | **สร้างและปรับปรุงต่อยอดเอง** | คู่ขนานของ `report-th` สำหรับรายงานภาษาอังกฤษ สังเคราะห์แนวปฏิบัติร่วมกับ `deslopify`, `citation-formatter-th` และข้อแก้ไขจริง |
| [`thai-prose-craft`](skills/thai-prose-craft/SKILL.md) | สกิลรวมการเขียน/เกลาภาษาไทยธรรมชาติ 7 เฟรม + 6 Register + ลบร่องรอย AI 17 รูปแบบ | **ควบรวมและปรับปรุง `SKILL.md` เอง** | ควบรวม [`chakrit/kien-thai`](https://github.com/chakrit/kien-thai) (MIT) + [`citelogics-th/thai-humanizer`](https://github.com/citelogics-th/thai-humanizer) (MIT) และคืนกฎครบชุดลง `SKILL.md` |
| [`deslopify`](skills/deslopify/SKILL.md) | เกลาสำนวนภาษาอังกฤษที่ดูเป็น AI ให้เป็นธรรมชาติโดยคงโครงสร้าง Markdown และข้อเท็จจริง | ซิงก์จากเครื่อง (รวมสคริปต์และชุดทดสอบ) | `JuliusBrussee/skills` (`deslopify`) |
| [`project-management-th`](skills/project-management-th/SKILL.md) | บริหารโครงการและซิงก์เอกสารติดตามงาน (`.xlsx`) กับรายงาน (Word/PDF) | **สร้างใหม่เอง (Original)** | พัฒนาขึ้นใหม่เองจากบทเรียนการทำโปรเจกต์และการตรวจเอกสาร PM |
| [`citation-formatter-th`](skills/citation-formatter-th/SKILL.md) | จัดรูปแบบรายการอ้างอิง APA / MLA / Chicago | ต้นฉบับเดิม (ไม่แก้ไข) | `PiNocPie/thai-claude-skills` ← [`VoltAgent/awesome-agent-skills` (`citation-formatter`)](https://github.com/VoltAgent/awesome-agent-skills/tree/main/skills/citation-formatter) (MIT) |
| [`paper-summary-th`](skills/paper-summary-th/SKILL.md) | สรุปและตีความงานวิจัยภาษาอังกฤษเป็นภาษาไทย | ต้นฉบับเดิม (ไม่แก้ไข) | `PiNocPie/thai-claude-skills` ← [`VoltAgent/awesome-agent-skills` (`paper-summarizer`)](https://github.com/VoltAgent/awesome-agent-skills/tree/main/skills/paper-summarizer) (MIT) |
| [`meeting-minutes-th`](skills/meeting-minutes-th/SKILL.md) | สรุปรายงานการประชุมพร้อม action items, owner และ deadline | ต้นฉบับเดิม (ไม่แก้ไข) | `PiNocPie/thai-claude-skills` ← [`VoltAgent/awesome-agent-skills` (`meeting-minutes`)](https://github.com/VoltAgent/awesome-agent-skills/tree/main/skills/meeting-minutes) (MIT) |
| [`business-case-th`](skills/business-case-th/SKILL.md) | ร่างเอกสาร Business Case สำหรับเสนออนุมัติ | ต้นฉบับเดิม (ไม่แก้ไข) | `PiNocPie/thai-claude-skills` ← [`w95/awesome-claude-corporate-skills` (`business-case-builder`)](https://github.com/w95/awesome-claude-corporate-skills/tree/main/07-operations/business-case-builder) (MIT) |
| [`kien-thai`](skills/kien-thai/SKILL.md) | *(ต้นฉบับแยกตัว)* ปรับโครงสร้างประโยคไทย 7 เฟรม (ควบรวมเข้า `thai-prose-craft` แล้ว) | ต้นฉบับเดิม (คงไว้เพื่ออ้างอิง) | [`chakrit/kien-thai`](https://github.com/chakrit/kien-thai) (MIT) |
| [`thai-humanizer`](skills/thai-humanizer/SKILL.md) | *(ต้นฉบับแยกตัว)* ลบร่องรอย AI ภาษาไทย 17 รูปแบบ (ควบรวมเข้า `thai-prose-craft` แล้ว) | ต้นฉบับเดิม (คงไว้เพื่ออ้างอิง) | [`citelogics-th/thai-humanizer`](https://github.com/citelogics-th/thai-humanizer) (MIT) |
| [`report-writer-th`](skills/report-writer-th/SKILL.md) | *(ต้นฉบับแยกตัว)* โครงร่างเขียนรายงานวิชาภาษาไทยสำหรับนักศึกษา (ผนวกเข้า `report-th` แล้ว) | ต้นฉบับเดิม (คงไว้เพื่ออ้างอิง) | `PiNocPie/thai-claude-skills` ← [`VoltAgent/awesome-agent-skills` (`academic-report`)](https://github.com/VoltAgent/awesome-agent-skills/tree/main/skills/academic-report) (MIT) |

รายละเอียดที่มาต้นทางและการเปรียบเทียบความแตกต่างทั้งหมดดูได้ที่ [PROVENANCE.md](PROVENANCE.md)

## สรุปการปรับปรุงสำคัญของเรา

1. **`report-th` (สังเคราะห์และต่อยอดอย่างเป็นระบบ)**
   - ยกระดับและรวมข้อดีของ `report-writer-th` เพิ่ม **Rubric-to-Evidence Ledger**, **มุมมองผู้จัดทำ**, โหมดเอกสารฝั่งลูกค้า/ผู้มีส่วนได้ส่วนเสีย (`--audience stakeholder`), การขอเอกสารแบบยืดหยุ่น และแยกผล `validation` ออกจาก `test`
   - เชื่อมกับ `thai-prose-craft` โดยกำหนดระดับ **`Academic long-form`** (หรือภาษาปฏิบัติงานสำหรับลูกค้า) และให้กฎวิชาการของ `report-th` อยู่เหนือกว่า (ไม่เติมครับ/ค่ะ ไม่ตัด hedging ทางสถิติ และไม่แก้ข้อความอ้างอิงตรงในภาคผนวก)
   - พัฒนา [`scripts/audit_report.py`](skills/report-th/scripts/audit_report.py) ตรวจ `.txt`, `.md`, `.docx`, `.pdf` (รองรับ `--audience stakeholder` และ normalize `U+200B`/`U+2011`) รวมถึงตรวจ `connective_cluster` ≥ 2 คำในย่อหน้าเดียว, `format_slop`, `register_review` และ `outside_author`
   - เพิ่ม **มาตรฐานการจัดหน้าแบบเอกสารไทยเหนือค่าเริ่มต้นสากลของ `documents`** ใน [`references/evidence-and-delivery.md`](skills/report-th/references/evidence-and-delivery.md): กระดาษ **A4**, ขอบกระดาษไทย, ฟอนต์ `TH Sarabun New`/`TH SarabunPSK` 16 pt (หรือ `Sarabun`), ย่อหน้าบรรทัดแรกในเนื้อหาวิชาการ/ราชการไทย, ตารางพื้นขาวเรียบง่าย, วันที่ `พ.ศ.`, ปกและเลขหน้าแบบไทย, การกระจายไทย `WD_ALIGN_PARAGRAPH.THAI_JUSTIFY` + `U+200B` (`newmm`) + `U+2011`, และวิธีส่งออกผ่าน Word COM บน Windows อย่างปลอดภัย
   - เชื่อมต่อแบบมีเงื่อนไขกับ `project-management-th` เมื่อรายงานมีเนื้อหาการบริหารโครงการ

2. **`thai-prose-craft` (ควบรวมและกู้คืนกฎครบชุด)**
   - รวมโฟลเดอร์ `references/` และ `scripts/` ของ `kien-thai` และ `thai-humanizer` เข้าไว้ด้วยกันอย่างครบถ้วน
   - ปรับ [`SKILL.md`](skills/thai-prose-craft/SKILL.md) ใหม่จากฉบับย่อ 32 บรรทัดให้กลับมาครบ **7 เฟรม (`f1`–`f7`)**, **6 Register families + Person deixis**, โควตาคำเชื่อม, กฎ `no-recap-close`, **AI-tell ครบ 17 รูปแบบ**, กฎ Override สำหรับเอกสารทางการ, และชี้เชื่อมครบทุกไฟล์ใน `references/`

3. **`project-management-th` (สร้างใหม่)**
   - ออกแบบวงจรบริหารโครงการ 5 ขั้น (`วางแผน → ติดตาม → ตอบสนอง → ตรวจยืนยัน → เรียนรู้`) ที่ผูกกับงานเอกสารจริง
   - เน้น **Single Source of Truth** ระหว่างสเปรดชีตติดตามงาน (`.xlsx` / Gantt) กับรายงาน (Word/PDF), Risk พร้อม Trigger เชิงตัวเลข, AC/DoD ที่วัดผลได้, Decision Log ที่บันทึกแม้กรณี "คงแผน", Cross-Owner Check และ Keep/Problem/Try

4. **สกิลต้นฉบับจากภายนอกที่คงไฟล์เดิมไว้ (`kien-thai`, `thai-humanizer` และชุด 5 สกิลจาก `PiNocPie`)**
   - คงไฟล์ต้นฉบับไว้ครบถ้วนโดยไม่ได้แก้ไขไฟล์ภายใน เพื่อรักษาความถูกต้องของต้นทางและ License MIT ของผู้สร้างเดิม

## การใช้งาน

คัดลอกโฟลเดอร์สกิลที่ต้องการจาก `skills/<skill-name>`, `ui/<skill-name>` หรือ `video/<skill-name>` ไปวางในไดเรกทอรีสกิลของ Agent ที่ใช้งาน เช่น:
- `.codex/skills/`
- `.claude/skills/`
- `.gemini/config/skills/`
- `.agents/skills/`

หากใช้ `report-th` คู่กับสคริปต์ตรวจรายงานและเอกสาร `.docx` / `.pdf`:
```bash
python skills/report-th/scripts/audit_report.py path/to/report.docx --language th --author group
```
(การสแกนไฟล์ `.pdf` ต้องใช้แพ็กเกจ `pypdf` และการจัดคำกระจายไทยใน `.docx` ตามคู่มือใช้ `pythainlp` และ `python-docx`)

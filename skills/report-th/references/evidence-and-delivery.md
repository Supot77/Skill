# Evidence and delivery

Use this reference when the report requires results, live application evidence, source links or an exported document. It supplements the author-voice rules in SKILL.md.

## Establish what the evidence supports

Build a small working ledger before writing substantive results:

| Requirement or claim | Owning source | Version and date | Observed result | Report location or gap |
| --- | --- | --- | --- | --- |

The ledger is working material, not a mandatory report appendix. Inspect actual data, executed outputs, saved metrics and release records. Separate current artifacts from scaffolds, earlier experiments and proposed work. Where useful, reconcile dataset fingerprints, model hashes, split sizes and model settings. Do not retrain merely to fill a report if the task does not authorize it or project instructions require another environment.

Report comparisons on the same evaluation population. Preserve units, sample sizes, timing and the distinction between held-out, validation, repeated-test and live-operation evidence. Application tests verify software behaviour; prediction logs without true outcomes do not establish accuracy. Do not assign a test pass to a case whose actual result was never observed.

If a required result is unavailable, continue with supported sections and state the actual gap. Do not manufacture completed contributions, prompt history, monitoring observations, participant names or student IDs. Approved blank identity fields are acceptable; avoid scattering unnecessary editing instructions through the body.

## Links and references

- Include the destinations required by this assignment: source repository, current notebook or training route, deployed application, data source or approved distribution route, and relevant evidence. GitHub, Colab and Streamlit are examples, not requirements for every report.
- Link the notebook that reproduces the deployed model. Label historical notebooks and scores clearly. Record a revision or release when mutable links could make results ambiguous.
- Prefer canonical usable URLs without tracking parameters. Do not remove signed-access parameters needed for a resource to work. Separate access needed for reading from access needed to execute or edit.
- Check links using the available connector or browser when access matters. Finding a URL in a file is not evidence that it works. A public repository does not imply that its dataset or private Drive folder is available to an assessor.
- Cite the page or artifact that supports the associated claim. Preserve verified author, title, date and publication details; never invent a DOI or fill bibliographic gaps by guessing. Apply the requested style consistently to in-text citations and the reference list. Use citation-formatter-th for APA/MLA/Chicago work when it is available and appropriate, including for English references.
- Match citation format to the report type so internal artifacts never masquerade as formal references:

| Report type | In-body citation | Reference section | Avoid |
| --- | --- | --- | --- |
| Academic / research (`--report-type academic`) | Consistent APA 7 `(Author, Year)` or IEEE `[N]` paired 1-to-1 with the end list | Formal Bibliography / เอกสารอ้างอิง with verified scholarly/official sources only | Mixing `.md`/`.py`/`.xlsx`/meeting notes into References; bare URLs in prose; Wikipedia/blogs as primary evidence; fabricated DOIs |
| Project / client / stakeholder (`--report-type project` or `stakeholder`) | Plain mention of the official policy, standard, law, or named deliverable (no academic clutter tags) | Short external-sources/standards list or separate deliverable-links table/appendix | Academic-style internal codes `(SW01, AI04)`, line numbers `(L40)`, audio timestamps, or tracker statuses (`open`/`close`/`closed`) inside narrative prose |

## Actual screenshots and monitoring

1. Use an existing authorized browser tab or the appropriate connector. Read the actual controls and current page before acting. A loading page is not a successful deployment check.
2. Run a representative case using non-sensitive inputs. Wait for the displayed result to settle; do not photograph an old prediction after changing inputs but before the new calculation completes.
3. Capture the real interface with enough context to identify the application, inputs and output. Keep an unaltered original. When an iframe or internal scroll region prevents a complete capture, use labelled upper and lower views of the same case. Do not fabricate or reconstruct a successful screenshot.
4. If tests are required, include relevant boundary or invalid cases and observed outcomes. Compare a saved-model reference only when the matching model and input values are known, accounting for display rounding.
5. Record case ID, observation time and timezone, application URL, available release reference, exact inputs, expected behaviour, actual result, units, status and screenshot filename. Leave true outcomes empty when unknown. A manual log can demonstrate basic monitoring; do not describe it as automatic persistent logging.
6. Explain one meaningful review trigger based on the system and available outcomes. Label proposed thresholds as proposed; do not present them as established requirements or exercised controls.

If the application is unavailable, make a bounded appropriate retry and report the observed state. Do not redeploy, change sharing permissions, purchase services or repair unrelated production systems solely to improve report evidence without authorization. Once working access is supplied, replace stale availability statements with the new verified observation.

## Prompts and AI assistance

Follow the rubric's disclosure requirements and the actual assistance used. Place required prompt records in an appropriate appendix rather than inserting assistant boilerplate into the report body. For each supported record, provide the stage, actual prompt or clearly labelled faithful summary, use of the output, verification and corrections, and an evidence pointer. A missing original prompt must not become an invented quotation. Identity and role assignment do not establish who authored or understood the code.

Removing stock wording and correcting pronouns is an editing task. It does not justify concealing required disclosure or claiming entirely unaided authorship. No language scan can certify that a report is human-written or will pass a detector.

## Produce and verify the files

- Preserve an existing template and the requested structure. Use the rubric or supplied template for paper size, fonts, margins, reference style and page budget; do not impose an unrelated old project's layout. When creating a new Thai `.docx`/`.pdf` **without** a supplied template or rubric layout specification, follow the Thai layout defaults below rather than `documents`'s US-Letter / Western corporate-memo defaults.
- Use the runtime and authoring tools required by the active artifact skills. Read their current operation-marker, renderer and import instructions rather than guessing a command or installing a system-wide dependency unnecessarily.
- Use clear title and heading styles, readable prose, captions with units and sources, and tables only where they support comparisons or structured records. Avoid decorative rules inherited under a title. Preserve legible type rather than shrinking text to force a page count.
- Scientific charts should come from the actual data or saved experiment output using ordinary plotting tools. Inspect equations as rendered; use a reliable editable math or rendered equation path as appropriate. Do not substitute an illustrative graphic for measured evidence.
- For workflow or process diagrams in client/stakeholder reports, keep diagram nodes concise with top-level phase headings and numbered step codes (using an A4 Landscape page when multi-column/multi-stage) and place full step-by-step explanations keyed to those same codes in the following section instead of squeezing dense prose into boxes.
- For external client data-request tables, state submission flexibility upfront (accept existing formats such as Excel, Word, PowerPoint, PDF, screenshots or short notes; allow masking personal data; allow phased delivery or brief interview/team-drafted templates), give flexible alternatives per row, and pair clear Objectives (Why) with Practical Usage (How it helps) in a balanced-width column.
- Maintain a single source of truth across companion artifacts (e.g., Markdown spec, Python `.docx` builder script, `.docx`, `.pdf`, and PM `.xlsx`). After edits, run a quick automated parity check verifying row counts, code lists (e.g., `DATA-01..N`), required labels, and zero disallowed terms (normalizing `U+200B` and `U+2011`). When comparing parallel team drafts, inspect rendered page PNGs alongside text extraction so layout cramping and page breaks are caught directly.
- For Thai, confirm the chosen font covers Thai glyphs and inspect vowels, tone marks, line wrapping and PDF text selection. For English, inspect word wrapping, abbreviations and technical identifiers. Check that translations preserve numbers, units, conditions and uncertainty.
- Render the actual final DOCX/PDF and inspect all pages. Check clipping, overlaps, captions, page breaks, repeating table headers, page numbering and working hyperlinks. Re-render after edits. Text extraction supports content checks but does not replace visual inspection.
- For requested native Google Docs, follow the current documents and Google Drive workflow, including local document verification and import where required. Do not silently substitute a local file for a native document.
- Preserve the previous revision. Deliver only requested final files and useful supporting evidence, with material pending items described separately. Do not expose private working paths, credentials or account data in the report. Do not publish or submit externally unless the user has authorized that action.

### Thai document layout & typography defaults (override `documents` Western defaults)

Unless an institutional template, rubric, or explicit user instruction specifies otherwise, Thai reports must use Thai document conventions rather than `documents`'s US-Letter / corporate-memo defaults:

1. **Paper size & margins**: Default to **A4 Portrait** (`210 × 297 mm` / `8.27 × 11.69 in` — never US Letter `8.5 × 11 in`). Use **A4 Landscape** only for wide multi-stage diagrams or wide matrices. Default margins: Top `1.0 in` (`2.54 cm`), Bottom `1.0 in` (`2.54 cm`), Left `1.25 in` (`3.18 cm`, or `1.5 in` / `3.81 cm` for bound academic reports; `0.9–1.0 in` when digital-only with wide tables), Right `0.9–1.0 in` (`2.29–2.54 cm`).
2. **Thai font & sizing**: Prefer **`TH Sarabun New`** / **`TH SarabunPSK`** at **`16 pt`** for body prose (`16–18 pt` bold for headings; `14–16 pt` for tables/captions; `1.15–1.3` line spacing) because Sarabun-PSK family metrics are visually smaller than Latin fonts. If unavailable in the rendering environment, use **`Sarabun`** (`13–14 pt` body, `14–16 pt` bold headings) or **`Noto Sans Thai`** — never fall back to Western sans-serif defaults (`Gill Sans`, `Calibri`, `Arial`) at `11–12 pt`.
3. **Thai paragraph indentation (`ย่อหน้า`)**:
   - **Academic / official / formal Thai reports (default):** Indent the first line of body prose paragraphs (`first_line_indent = Inches(0.5)` or `Cm(1.25)`) with `WD_ALIGN_PARAGRAPH.THAI_JUSTIFY` and tight inter-paragraph spacing (`space_after = Pt(0)` to `Pt(4)`), rather than Western `0`-indent block paragraphs. Keep `first_line_indent = Pt(0)` on titles, headings, captions, table cells, and bullet/numbered lists.
   - **Modern operational / stakeholder spec docs:** Use `first_line_indent = Pt(0)` with `space_after = Pt(4)–Pt(6)` only when the document is primarily structured lists/requirements tables or follows a modern template.
4. **Thai table styling**: For academic and formal Thai reports, prefer **clean white-background tables with `#000000` or `#404040` borders** and a plain bold header (or subtle `#F2F2F2` light-gray header fill with black text, or classic 3-line academic borders). Do **not** impose heavy dark-navy/dark-gray corporate banners with white text and alternating zebra row shading from `documents` unless the user asks for a modern corporate/brand look.
5. **Cover page, dates & page numbering**:
   - **Dates & numbers:** Default to Thai **Buddhist Era (`พ.ศ.`)** with full Thai month names (e.g. `9 ธันวาคม 2569`), using Arabic or Thai numerals consistently per institutional rule (Arabic numerals are standard for technical/engineering reports).
   - **Cover page:** Use standard Thai report cover structure centered cleanly (ชื่อเรื่องภาษาไทย/อังกฤษ, ประเภทเอกสาร/รายวิชา/โครงการ, เสนอ..., จัดทำโดย..., หน่วยงาน/คณะ/มหาวิทยาลัย, ภาค/ปีการศึกษา พ.ศ.) without Western accent bars or metadata side-cards.
   - **Page numbering:** Suppress the page number on the cover (`section.different_first_page_header_footer = True`); place page numbers at **top-right** (standard Thai academic/official) or **bottom-center** (`หน้า X` or `X`), never mixing Western running title banners unless requested.

### Thai distributed justification and word-boundary wrapping (DOCX / Google Docs)

When generating `.docx` reports (which also import cleanly into Google Docs) with full Thai justification, `WD_ALIGN_PARAGRAPH.THAI_JUSTIFY` (`thaiDistribute`) alone causes Word to stretch individual characters wide apart (e.g. `ล ะ ล า ย`) whenever a long unspaced Thai clause or long underscore filename wraps to the next line, and narrow table cells can still break mid-word. Use all four rules together:

1. **Alignment separation**: Set `WD_ALIGN_PARAGRAPH.THAI_JUSTIFY` on `Normal` and body prose paragraphs (with Thai `first_line_indent` per rule 3 above for academic/formal prose, or `Pt(0)` for bullet lists). Keep Titles, Headings, captions, and narrow table cells `LEFT` (`first_line_indent = Pt(0)`, or `CENTER`/`RIGHT` for numeric IDs/counts).
2. **Font & Thai language tags**: Set `w:rFonts` (`w:ascii`, `w:hAnsi`, `w:eastAsia`, `w:cs`) to a complete Thai font (`TH Sarabun New` or `Sarabun`) AND set `<w:lang w:val="th-TH" w:eastAsia="th-TH" w:bidi="th-TH"/>` on both `Normal` style and runs.
3. **Word-boundary hints (`U+200B`) + domain vocabulary + non-breaking codes (`U+2011`)**: Curate a domain dictionary (`DOMAIN_WORDS`) merged with `thai_words()` so compound domain phrases do not break mid-phrase, normalize hyphenated codes and time/numeric ranges (e.g. `DATA-01`, `50-100`, `00:00:02-00:38:24`) with non-breaking hyphen `\u2011` first, and insert `\u200b` only on contiguous Thai runs (`[\u0E01-\u0E5B]+`). Never insert `\u200b` inside English identifiers, filenames, URLs, or numbers:

```python
import re
from pythainlp.corpus.common import thai_words
from pythainlp.tokenize import Tokenizer
from pythainlp.util import dict_trie

DOMAIN_WORDS = {"ผู้จัดทำ", "เจ้าหน้าที่ผู้ดูแล", "ก่อนเข้าอยู่อาศัย", "เชิงรุก"}
_THAI_TOKENIZER = Tokenizer(dict_trie(set(thai_words()) | DOMAIN_WORDS), engine="newmm")
_THAI_RUN_RE = re.compile(r"[\u0E01-\u0E5B]+")
_KEEP_HYPHEN_RE = re.compile(r"\b(?:DATA-\d+|FR-\d+|\d{1,4}-\d{1,4}|\d{2}:\d{2}:\d{2}-\d{2}:\d{2}:\d{2})\b")

def shape_thai(text: str) -> str:
    if not text:
        return text
    text = _KEEP_HYPHEN_RE.sub(lambda m: m.group(0).replace("-", "\u2011"), text)
    return _THAI_RUN_RE.sub(
        lambda m: m.group(0) if len(m.group(0)) <= 3 else "\u200b".join(t for t in _THAI_TOKENIZER.word_tokenize(m.group(0)) if t),
        text,
    )
```

4. **Table spacing, OOXML pagination & structured cells**: Put spaces around slashes (` / `) in slashed phrases inside narrow table cells, and keep long unbreakable filenames/URLs inside metadata tables, table captions, or appendices rather than mid-sentence justified Thai prose. Set `w:tblHeader` on the header row (so multi-page tables repeat headers cleanly), `w:cantSplit` on every row, and fixed layout (`w:tblLayout="fixed"` + `w:tblGrid` widths matching the printable page width). Rebalance column widths generously for explanation/purpose columns, use mixed bold lead-ins + regular body runs (`ทางเลือกที่ยืดหยุ่น: `, `วัตถุประสงค์: `, `การนำไปใช้: `) separated by `\n` (`<w:br/>`) inside multi-part cells, and visually inspect every rendered page PNG after building.

### Integrating `documents` OOXML & QA scripts with `report-th`

When `documents` is installed alongside `report-th`, reuse its deterministic OOXML and QA utilities instead of re-implementing XML edits by hand, while keeping `report-th`'s Thai layout rules above `documents`'s Western defaults:

| Need | `documents` utility / guide | `report-th` rule / override |
| --- | --- | --- |
| Supplied `.docx` template | `template-distill.md` → `template-create.md` | Keep the template's page/font/style system intact |
| Headings & Table of Contents | `scripts/heading_audit.py`, `scripts/insert_toc.py` | Check H1–H3 hierarchy before inserting TOC |
| Mixed portrait/landscape & headers | `scripts/section_audit.py` | Verify `Link to Previous` and page numbers on A4 Landscape sections |
| Style & multi-page table QA | `scripts/style_lint.py`, `scripts/a11y_audit.py --fix_table_headers` | Ensure `w:tblHeader` and clean Thai table borders |
| Captions & cross-references | `scripts/captions_and_crossrefs.py`, `scripts/fields_materialize.py` | Use Thai labels (`ตารางที่`, `รูปที่`) and materialize before PDF QA |
| Revision comparison | `scripts/render_and_diff.py` | Compare old vs revised page PNGs after Thai wording/layout edits |
| Pre-delivery metadata cleanup | `scripts/privacy_scrub.py` | Strip personal metadata / `rsid*` before external submission |
| Google Docs import | `scripts/google_docs_title_sanitize.py` | Strip Word `Title` blue-rule residue before Drive import |

**Runtime & Unicode overrides:**
- `U+200B` (Thai `newmm` word hints) and `U+2011` (non-breaking hyphens in codes/ranges) **override `documents`'s "Prefer ASCII punctuation" rule**.
- Outside a Codex container (e.g., Windows / Antigravity), skip Codex-only preflight (`container_tools/mark_artifact_operation_started.mjs`, `/mnt/data/` paths) and run scripts with the active Python `.venv`, using Word COM (below) or local LibreOffice for visual PNG/PDF QA.

### Safe DOCX-to-PDF rendering and lock handling on Windows (Word COM)

When LibreOffice (`soffice.exe`) is unavailable on Windows and Microsoft Word COM is used for visual QA:

1. **Copy before opening**: Copy the `.docx` to a non-hidden temp file inside the workspace before opening via Word COM so Protected View or dot-folder restrictions do not stall the call.
2. **Silence dialogs & update fields before export**: Set `$wordApp.Visible = $false`, `$wordApp.DisplayAlerts = 0`, `$wordApp.AutomationSecurity = 3`, open read-only (`$false, $true`), then call `$doc.Fields.Update()`, update footer `Fields` across sections (otherwise `PAGE / NUMPAGES` footers stay frozen at `1 / 1`), and call `$doc.Repaginate()` before `$doc.ExportAsFixedFormat($pdfPath, 17)`.
3. **Preserve interactive user Word windows**: Check `$initialDocs = $wordApp.Documents.Count` before opening the temporary document and only call `$wordApp.Quit(...)` when `$initialDocs -eq 0` (never blindly terminate all `WINWORD.EXE` processes).
4. **Target lock recovery**: If saving the final `.docx` raises `PermissionError` because the user has it open in Word, keep the verified staged copy alongside the updated Markdown source, report that Word is holding a write lock, and wait for the user to close Word before overwriting rather than forcing Word closed.

For PowerPoint COM export, ZWSP-aware DOCX editing (`\u200b` / `keep_with_next` / `ข้อ N` cross-ref checks), pre-render internal-tag cleanup, and patching Thai text inside embedded `mxfile` PNG diagrams, see [windows-office-and-docx-qa.md](windows-office-and-docx-qa.md).

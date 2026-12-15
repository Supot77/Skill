# Windows Office COM, Thai DOCX Editing & Embedded Diagram QA

Supplemental procedures for editing Thai `.docx` / `.pptx` deliverables and running visual QA on Windows without repeating `v1..v8` render-fix loops.

## 1. Safe ZWSP-Aware & Structure-Safe DOCX Editing

1. **Strip `\u200b` before matching, re-apply `shape_thai()` after:** Once a Thai `.docx` contains zero-width space hints (`\u200b`), naive `.replace()` or regex matching fails on split words. Normalize by stripping `\u200b` from each run before text replacement, then pass changed Thai runs back through `shape_thai()`:

```python
def clean_text_preserve_zwsp(run, transform_fn) -> bool:
    raw = run.text.replace("\u200b", "")
    updated = transform_fn(raw)
    if updated != raw:
        run.text = shape_thai(updated)
        return True
    return False
```

2. **Remove mid-sentence hard `\n` inside `THAI_JUSTIFY` paragraphs:** A stray `\n` inside a justified Thai paragraph leaves a short line stretched wide across the column. Strip hard line breaks within prose runs and ensure `w:lang` (`val="th-TH"`, `eastAsia="th-TH"`, `bidi="th-TH"`) is present on the style and run.
3. **Break `keep_with_next` chains when deleting trailing paragraphs:** When deleting a trailing metadata or traceability paragraph (e.g., `ปลดล็อก: ...`) below a block or question, set `prev_p.paragraph_format.keep_with_next = False` on the preceding paragraph so Word does not push the whole preceding block to the next page and leave a large blank gap.
4. **Re-audit cross-references after inserting or renumbering items:** After adding, removing, or renumbering numbered items (`ข้อ 1..N`), scan all body paragraphs and table cells (with `\u200b` stripped) for `ข้อ\s*\d+` and group-count headers (e.g., `แนวทางดำเนินการ X ข้อ`) so stale cross-references do not survive into delivery.

## 2. Pre-Delivery Hygiene Scan (Before First Render)

Before exporting the first review PDF, scan body paragraphs, tables, headers, footers, and speaker notes (normalizing `\u200b`) for internal authoring residue that does not belong in client or academic deliverables:
- Source line-number pointers such as `(L40)` or `(L71–76)`
- Audio/meeting timestamps or durations such as `(ความยาว 07:58 นาที)` or `(00:00:06–00:01:35)`
- Internal engineering/review labels such as `Hard Blockers B1–B15`, `Red-Team`, `ตำแหน่งที่พบ:`, `ปลดล็อก:`, or `(อุดด้วย...)`
- Agent/process meta-narration (e.g., explaining how the assistant summarized a source or why certain names/dates were copied)

## 3. Patching Thai Labels in Embedded Raster Diagrams (`mxfile` PNG)

When a role or domain label changes inside an embedded draw.io PNG (`word/media/image*.png`) and no separate editable `.drawio` source exists:
1. **Update embedded `mxfile` metadata:** Read `im.info.get("mxfile", "")`, URL-unquote it, decode the `<diagram>` payload (`base64` -> `zlib.decompress(raw, -15)` -> UTF-8 URL-unquote), replace the term in XML, and re-encode (`quote` -> `zlib.compressobj(level=9, wbits=-15)` -> `base64`) back into `PngImagePlugin.PngInfo()`.
2. **Render replacement Thai text via Headless Chrome (not raw PIL):** PIL bitmap/TrueType drawing misaligns Thai combining vowels/tone marks compared with draw.io. Render a minimal HTML box at `--force-device-scale-factor=2`, convert to grayscale (`"L"`), downsample with `Image.Resampling.LANCZOS` to `1x` (eliminating RGB ClearType color fringes), crop to ink bounds, verify width fits inside the card border, and composite onto a cleanly cleared interior band.

## 4. Windows PowerPoint COM & Headless Office Cleanup

When exporting `.pptx` slides to PDF on Windows via PowerPoint COM (`POWERPNT`):

```powershell
# Clean only headless zombie Office processes (MainWindowHandle -eq 0), never interactive user windows
Get-Process WINWORD -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -eq 0 } | Stop-Process -Force -ErrorAction SilentlyContinue
Get-Process POWERPNT -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -eq 0 } | Stop-Process -Force -ErrorAction SilentlyContinue
```

- Copy the `.pptx` to a non-hidden temp path inside `tmp/`, open with `$pp.Presentations.Open($tmpCopy, -1, 0, 0)` (ReadOnly, Untitled, WithWindow=False), export via `$pres.SaveAs($outPdf, 32)` (`ppSaveAsPDF`), and clean up `$pres` + `$pp` in `try/finally` with `[Runtime.InteropServices.Marshal]::FinalReleaseComObject(...)` and `[GC]::Collect()`.
- Never leave `~$*` Office lock files or temporary `render-copy.*` files outside `tmp/`.

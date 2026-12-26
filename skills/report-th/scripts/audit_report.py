#!/usr/bin/env python3
"""Flag report voice/style review candidates; never classify authorship or auto-rewrite."""
import argparse
import importlib
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile, BadZipFile

RULES = {
    'en': [
        ('outside_author', r'\bthe project owner\b|\bthe user (?:asked|requested|instructed)\b|\bthe group should\b|\beach member should\b|\bretrieved for report preparation\b|\breport-time audit\b'),
        ('assistant_voice', r'\bas an (?:AI|artificial intelligence)(?: assistant| model)?\b|\bhere is (?:your|the requested) report\b|\bI (?:can|will) (?:help|write|draft) (?:you|your)\b'),
        ('stock_contrast', r'\bnot (?:just|only|merely|simply)\b[^.;\n]{2,90}\bbut\b|\bless about\b[^.;\n]{2,70}\bthan\b'),
        ('style_candidate', r'\b(?:delve|tapestry|seamless(?:ly)?|game.chang(?:er|ing)|holistic|synergy)\b|\bin today.s fast.paced\b|\bit.s worth noting\b'),
        ('unsupported_guarantee', r'\b100\s*%\s*(?:human.written|AI.free)\b|\bguaranteed to (?:pass|avoid) (?:an? )?AI detect\w*\b'),
        ('plan_status_leak', r'(?:\bstatus\s*[:=-]\s*(?:open|closed?|wip|tbd|todo)\b|\(\s*(?:open|closed?|wip|tbd)\s*\)|\b(?:plan|action|item|issue|task|risk)\s+(?:is\s+)?(?:currently\s+)?(?:open|closed?)\b)'),
        ('internal_ref_leak', r'(?:file:///|[A-Za-z]:\\(?:Users|Windows|Project|Projects|Desktop|Documents)\\|/mnt/data/|/Users/[^/\s]+/|\(\s*(?:L\d+|\d{1,2}:\d{2}(?::\d{2})?\s*[-–]\s*\d{1,2}:\d{2}(?::\d{2})?)\s*\)|\b(?:SW|AI|FR|TASK|REQ)\d{2}\b[^)\n]{0,12},)'),
    ],
    'th': [
        ('outside_author', r'ผู้ใช้(?:ขอ|สั่ง|ต้องการ)ให้|เจ้าของโครงการ(?:ขอ|สั่ง|ต้องการ)|กลุ่มควร(?:นำ|เติม|ตรวจ|ทำ)|สมาชิกแต่ละคนควร'),
        ('assistant_voice', r'ในฐานะ(?:โมเดล|ผู้ช่วย|ปัญญาประดิษฐ์|เอไอ|\s*AI)|ต่อไปนี้คือรายงาน(?:ที่คุณขอ|ของคุณ)|ฉันจะช่วยคุณ(?:เขียน|ทำ)รายงาน|หวังว่าจะเป็นประโยชน์|หากมีคำถามเพิ่มเติม|หากต้องการให้ขยายส่วนไหน|เป็นคำถามที่ดีมาก|ด้วยความยินดี'),
        ('register_review', r'(?:นะครับ|นะคะ|ค่ะ|ครับ)(?=$|[\s\u200b.,!?"\'\)\]])'),
        ('style_candidate', r'ทำการดำเนินการ|ดำเนินการทำการ|ในยุค(?:ดิจิทัล|ปัจจุบัน)ที่[^\n]{0,30}เปลี่ยนแปลงอย่างรวดเร็ว|ในโลกที่เปลี่ยนแปลงอย่างรวดเร็ว|ไม่เพียงแต่[^\n]{2,90}แต่ยัง|ไม่ใช่แค่[^\n]{2,90}แต่(?:ยัง)?|(?:ถือเป็น|นับเป็น)(?:ก้าว|จุดเปลี่ยน)สำคัญ|ศักยภาพอันไร้ขีดจำกัด|อย่างไร้ที่ติ|สุดพิเศษ|เหนือระดับ|อนาคตสดใสรออยู่|ก้าวไปสู่ความสำเร็จ|เป็นอีกหนึ่งทางเลือกที่น่าสนใจ|คุ้มค่าอย่างแน่นอน|ห้ามพลาด|อย่าพลาด|ถูกออกแบบมาเพื่อทำให้มั่นใจว่า|ทำให้มั่นใจว่า|เพื่อที่จะทำให้บรรลุ|เนื่องด้วยข้อเท็จจริงที่ว่า|เป็นสิ่งที่สำคัญที่จะต้องทราบว่า|คุณเคยสงสัยไหมว่า|จะเป็นอย่างไรถ้า|วันนี้เราจะมา|เดี๋ยวเราจะพาไป|ไปดูกันเลย|ท้ายที่สุดนี้'),
        ('format_slop', r'^\s*[-*]\s+\*\*[^*\n]{1,60}(?:[:：]\*\*|\*\*\s*[:：])|[✅🚀💡✨🌟🔥🎯]'),
        ('unsupported_guarantee', r'รับประกัน[^\n]{0,35}(?:AI detector|ตรวจจับ\s*AI)|ผ่าน\s*AI detector\s*(?:แน่นอน|100\s*%)|มนุษย์เขียน\s*100\s*%'),
        ('plan_status_leak', r'(?:สถานะ\s*(?:ของ)?\s*(?:แผน|งาน|ข้อเสนอ|รายการ|issue|task)?\s*[:=-]?\s*(?:ยัง\s*)?(?:เป็น\s*)?(?:open|closed?|wip|tbd|todo)|\(\s*(?:open|closed?|wip|tbd)\s*\)|แผน(?:นี้|งานนี้|ดังกล่าว)?\s*(?:ยัง\s*)?(?:เป็น\s*|อยู่\s*ใน\s*สถานะ\s*)?(?:open|closed?)\b|ปิด\s*\(\s*closed?\s*\)|เปิด\s*\(\s*open\s*\))'),
        ('internal_ref_leak', r'(?:file:///|[A-Za-z]:\\(?:Users|Windows|Project|Projects|Desktop|Documents)\\|/mnt/data/|/Users/[^/\s]+/|\([^)\n]*(?:หัวข้อ\s*\d+\s*,\s*L\d+|\bL\d+\b|\d{1,2}:\d{2}(?::\d{2})?\s*[-–]\s*\d{1,2}:\d{2}(?::\d{2})?)[^)\n]*\)|\([^)\n]*\b(?:SW|AI|FR|TASK|REQ)\d{2}\b[^)\n]*\))'),
    ],
}
UNIVERSAL_RULES = [
    ('ai_artifact_leak', r'(?:\[cite(?:_start|_end)?\s*[:\]]|:codex-file-citation\{|\bturn\d+search\d+\b|\boaicite\b|\bcontentReference\b|【\d+†[^】]+】|utm_source=(?:chatgpt|openai|perplexity))'),
    ('low_trust_source', r'https?://(?:[a-z0-9-]+\.)?(?:wikipedia\.org|pantip\.com|medium\.com|blogspot\.com|wordpress\.com|quora\.com|reddit\.com)\b'),
]
RAW_MARKDOWN_IN_BINARY_RE = re.compile(r'\*\*[^*\n]{1,120}\*\*|^\s*#{1,6}\s+\S|`[^`\n]{1,80}`')
RAW_URL_RE = re.compile(r'https?://[^\s\)\]>"]+')
REF_HEADING_RE = re.compile(
    r'^\s*(?:#{1,6}\s+)?(?:\d+(?:\.\d+)*\.?\s*)?(?:เอกสารอ้างอิง|บรรณานุกรม|อ้างอิง|References?|Bibliography)\s*$',
    re.I,
)
INTERNAL_FILE_IN_REF_RE = re.compile(
    r'(?:\.(?:md|py|ipynb|xlsx|csv|txt|json|yaml|yml)\b|บันทึกการประชุม|แชท|chat\s*log|working\s*draft|ไฟล์ภายใน)',
    re.I,
)
IEEE_CITE_RE = re.compile(r'\[(\d{1,3})\]')
APA_CITE_RE = re.compile(r'\([A-Za-zก-๙][^\n()]{1,60},\s*(?:19|20|25)\d{2}[a-z]?\)')
THAI_OPENER_CONNECTIVES_RE = re.compile(
    r'นอกจากนี้|อีกทั้ง|ยิ่งไปกว่านั้น|ดังนั้น|ด้วยเหตุนี้|ทั้งนี้|อย่างไรก็ตาม|อย่างไรก็ดี|ในขณะเดียวกัน|ในส่วนของ|สำหรับในด้าน'
)
AUTHOR_RULES = {
    ('en', 'group'): r'\b(?:I|my)\b',
    ('en', 'individual'): r'\b(?:we|our)\b',
    ('th', 'group'): r'(?:ผม|ดิฉัน|กระผม|ข้าพเจ้า)',
    ('th', 'individual'): r'คณะผู้จัดทำ|กลุ่มของเรา',
}
STAKEHOLDER_RULES = {
    'th': [
        (
            'stakeholder_jargon',
            r'\b(?:LLM|Zero-shot|Few-shot|fine-tun\w*|hyperparameter|clustering|multi-objective|prompt(?:ing)?|API|JSON|schema|backend|frontend)\b'
            r'|ฝึก(?:และทดสอบ)?โมเดล|เทรนโมเดล|สคีมาฐานข้อมูล|แบ็กเอนด์|ฟรอนต์เอนด์',
        ),
    ],
    'en': [
        (
            'stakeholder_jargon',
            r'\b(?:LLM|Zero-shot|Few-shot|fine-tun\w*|hyperparameter|clustering|multi-objective|prompt(?:ing)?|API|JSON|schema|backend|frontend)\b',
        ),
    ],
}


def normalize_for_audit(text):
    """Strip Thai ZWSP hints and normalize non-breaking hyphens so regex rules still match."""
    if not text:
        return text
    return text.replace('\u200b', '').replace('\u2011', '-')


def _extract_docx_paragraph_text(par, w_ns):
    """Extract paragraph text cleanly while turning Word soft breaks into newlines."""
    t_tag = f'{{{w_ns}}}t'
    br_tag = f'{{{w_ns}}}br'
    tab_tag = f'{{{w_ns}}}tab'
    parts = []
    for node in par.iter():
        if node.tag == t_tag and node.text:
            parts.append(node.text)
        elif node.tag == br_tag:
            parts.append('\n')
        elif node.tag == tab_tag:
            parts.append('\t')
    return normalize_for_audit(''.join(parts))


def extract_units(path):
    suffix = path.suffix.lower()
    if suffix in {'.txt', '.md', '.markdown'}:
        return [
            (f'line {i}', normalize_for_audit(line))
            for i, line in enumerate(path.read_text(encoding='utf-8-sig').splitlines(), 1)
        ]
    if suffix == '.docx':
        w_ns = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
        ns = {'w': w_ns}
        result = []
        with ZipFile(path) as archive:
            parts = [n for n in archive.namelist() if n == 'word/document.xml' or re.fullmatch(r'word/(?:header|footer)\d+\.xml', n)]
            for part in parts:
                tree = ET.fromstring(archive.read(part))
                for i, par in enumerate(tree.findall('.//w:p', ns), 1):
                    value = _extract_docx_paragraph_text(par, w_ns)
                    if value.strip():
                        result.append((f'{part} paragraph {i}', value))
        return result
    if suffix == '.pdf':
        try:
            pypdf = importlib.import_module('pypdf')
        except ImportError as exc:
            raise ValueError('PDF extraction requires pypdf; use the available workspace dependency runtime or audit the DOCX/text source.') from exc
        result = []
        for page_no, page in enumerate(pypdf.PdfReader(path).pages, 1):
            text = page.extract_text() or ''
            if not text.strip():
                raise ValueError(f'Page {page_no} has no extractable text. Inspect/OCR it with the appropriate PDF workflow; an empty scan is not a clean report.')
            result.extend((f'page {page_no} line {i}', normalize_for_audit(line)) for i, line in enumerate(text.splitlines(), 1))
        return result
    raise ValueError('Use a UTF-8 .txt/.md file, .docx, or text-based .pdf.')


def _iter_thai_paragraphs(units):
    """Group contiguous Markdown/text prose lines into paragraphs; keep DOCX paragraphs and PDF lines intact."""
    buf = []
    start_loc = None

    def flush():
        nonlocal start_loc
        if buf:
            text = ' '.join(buf)
            loc = start_loc
            buf.clear()
            start_loc = None
            return loc, text
        return None

    for location, value in units:
        if not location.startswith('line '):
            item = flush()
            if item:
                yield item
            yield location, value
            continue
        stripped = value.strip()
        if not stripped:
            item = flush()
            if item:
                yield item
        elif (
            stripped.startswith(('#', '```', '>', '|'))
            or bool(re.match(r'^(?:[-*+]|\d+[.)])\s+', stripped))
        ):
            item = flush()
            if item:
                yield item
            yield location, value
        else:
            if not buf:
                start_loc = location
            buf.append(stripped)
    item = flush()
    if item:
        yield item


def _audit_citations(units, language, report_type, is_binary_doc):
    findings = []
    ref_idx = None
    for idx, (_, raw_val) in enumerate(units):
        val = normalize_for_audit(raw_val).strip()
        if REF_HEADING_RE.match(val):
            ref_idx = idx
            break
    body_units = units[:ref_idx] if ref_idx is not None else units
    ref_units = units[ref_idx + 1:] if ref_idx is not None else []

    if is_binary_doc:
        for loc, raw_val in units:
            val = normalize_for_audit(raw_val)
            for match in RAW_MARKDOWN_IN_BINARY_RE.finditer(val):
                findings.append({
                    'location': loc,
                    'category': 'ai_artifact_leak',
                    'language': language,
                    'match': match.group(0),
                    'excerpt': val[max(0, match.start()-40):match.end()+80],
                })

    # Bare URLs in body prose (outside reference list)
    for loc, raw_val in body_units:
        val = normalize_for_audit(raw_val)
        for match in RAW_URL_RE.finditer(val):
            findings.append({
                'location': loc,
                'category': 'raw_url_review',
                'language': language,
                'match': match.group(0),
                'excerpt': val[max(0, match.start()-40):match.end()+80],
            })

    # Check IEEE [N] and APA (Author, Year) pairing
    body_ieee = set()
    body_apa_hits = 0
    first_cite_loc = None
    for loc, raw_val in body_units:
        val = normalize_for_audit(raw_val)
        for m in IEEE_CITE_RE.finditer(val):
            body_ieee.add(m.group(1))
            if first_cite_loc is None:
                first_cite_loc = loc
        hits = APA_CITE_RE.findall(val)
        if hits:
            body_apa_hits += len(hits)
            if first_cite_loc is None:
                first_cite_loc = loc

    if ref_idx is None:
        if report_type == 'academic' or body_ieee or body_apa_hits:
            findings.append({
                'location': first_cite_loc or 'document',
                'category': 'citation_review',
                'language': language,
                'match': f'missing_references_section (ieee={len(body_ieee)}, apa={body_apa_hits})',
                'excerpt': 'Found in-text citations or academic report type without a References / เอกสารอ้างอิง section.',
            })
        return findings

    ref_ieee = set()
    for loc, raw_val in ref_units:
        val = normalize_for_audit(raw_val).strip()
        if not val:
            continue
        m = re.match(r'^\[(\d{1,3})\]', val)
        if m:
            ref_ieee.add(m.group(1))
        if report_type == 'academic':
            internal = INTERNAL_FILE_IN_REF_RE.search(val)
            if internal:
                findings.append({
                    'location': loc,
                    'category': 'citation_review',
                    'language': language,
                    'match': internal.group(0),
                    'excerpt': val[:160],
                })

    if body_ieee and ref_ieee:
        missing_in_refs = sorted(body_ieee - ref_ieee, key=int)
        unused_in_body = sorted(ref_ieee - body_ieee, key=int)
        if missing_in_refs:
            findings.append({
                'location': 'references',
                'category': 'citation_review',
                'language': language,
                'match': f'ieee_cited_but_missing_in_refs: {missing_in_refs}',
                'excerpt': 'In-text numeric citation(s) have no matching entry in the References section.',
            })
        if unused_in_body:
            findings.append({
                'location': 'references',
                'category': 'citation_review',
                'language': language,
                'match': f'ieee_in_refs_but_unused: {unused_in_body}',
                'excerpt': 'Reference entry/entries are not cited in the report body.',
            })

    return findings


def audit(units, language, author, audience='academic', report_type='auto', is_binary_doc=False):
    effective_type = report_type if report_type != 'auto' else ('stakeholder' if audience == 'stakeholder' else 'project')
    findings = []
    languages = ['th', 'en'] if language == 'both' else [language]
    for location, raw_value in units:
        value = normalize_for_audit(raw_value)
        for category, pattern in UNIVERSAL_RULES:
            for match in re.finditer(pattern, value, re.I):
                findings.append({'location': location, 'category': category, 'language': language,
                    'match': match.group(0), 'excerpt': value[max(0, match.start()-55):match.end()+100]})
        for lang in languages:
            rules = list(RULES[lang])
            if audience == 'stakeholder':
                rules.extend(STAKEHOLDER_RULES.get(lang, []))
            if author != 'impersonal':
                rules.append(('author_pronoun_review', AUTHOR_RULES[(lang, author)]))
            for category, pattern in rules:
                for match in re.finditer(pattern, value, re.I):
                    findings.append({'location': location, 'category': category, 'language': lang,
                        'match': match.group(0), 'excerpt': value[max(0, match.start()-55):match.end()+100]})
    if 'th' in languages:
        normalized_units = [(loc, normalize_for_audit(val)) for loc, val in units]
        for location, paragraph in _iter_thai_paragraphs(normalized_units):
            matches = list(THAI_OPENER_CONNECTIVES_RE.finditer(paragraph))
            if len(matches) >= 2:
                terms = ', '.join(m.group(0) for m in matches)
                start = max(0, matches[0].start() - 30)
                end = min(len(paragraph), matches[0].start() + 180)
                findings.append({
                    'location': location,
                    'category': 'connective_cluster',
                    'language': 'th',
                    'match': f'{terms} ({len(matches)} in paragraph)',
                    'excerpt': paragraph[start:end],
                })
    findings.extend(_audit_citations(units, language, effective_type, is_binary_doc))
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('report', type=Path)
    default_language = 'th' if Path(__file__).resolve().parents[1].name == 'report-th' else 'en'
    parser.add_argument('--language', choices=['th', 'en', 'both'], default=default_language)
    parser.add_argument('--author', choices=['group', 'individual', 'impersonal'], default='group')
    parser.add_argument('--audience', choices=['academic', 'stakeholder'], default='academic')
    parser.add_argument('--report-type', choices=['auto', 'academic', 'project', 'stakeholder'], default='auto')
    parser.add_argument('--output', type=Path, help='Optional JSON output file; input is never changed.')
    args = parser.parse_args(argv)
    try:
        units = extract_units(args.report)
        if not any(value.strip() for _, value in units):
            raise ValueError('No report text was extracted. An empty scan cannot establish a clean report.')
        is_binary_doc = args.report.suffix.lower() in {'.docx', '.pdf'}
        findings = audit(units, args.language, args.author, args.audience, args.report_type, is_binary_doc)
    except (OSError, ValueError, KeyError, ET.ParseError, BadZipFile) as exc:
        parser.exit(2, f'Cannot audit report: {exc}\n')
    result = {'file': str(args.report.resolve()), 'language': args.language, 'author': args.author,
        'audience': args.audience, 'report_type': args.report_type, 'units_read': len(units), 'review_candidates': len(findings),
        'interpretation': 'Review candidates only. Check context, quotations, references, forms, disclosure requirements and real actors. Zero matches does not prove factual correctness, authorship, natural prose or visual quality.',
        'findings': findings}
    rendered = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered+'\n', encoding='utf-8')
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    print(rendered)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

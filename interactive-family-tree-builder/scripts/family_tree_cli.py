#!/usr/bin/env python3
# Copyright 2026 Jacob Cuthbertson (@ItsCuthulhu)
# Licensed under the Apache License, Version 2.0 (see LICENSE and NOTICE).
#
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Stdlib-only CLI for Ahnentafel math, biological/provenance/privacy auditing,
single-file interactive surname-colored HTML family tree generation, and
strictly living-redacted GEDCOM 5.5.1 export.

Subcommands:
  ahnentafel     Inspect Ahnentafel relationships (generation, parents, child, spouse, lineage path)
  audit          Run biological, chronological, provenance, weakest-link & living-privacy checks on tree.json
  build-html     Generate a self-contained, XSS-escaped, living-redacted interactive HTML family tree
  export-gedcom  Export a strictly living-redacted GEDCOM 5.5.1 file
"""

import argparse
import hashlib
import html
import json
import math
import os
import re
from datetime import datetime, timezone

VALID_LEVELS = {'Document', 'Published', 'Family', 'Missing'}
PII_PATTERNS = [
    (re.compile(r'\b\d{3}-\d{2}-\d{4}\b'), 'Possible US SSN pattern'),
    (re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'), 'Email address'),
    (re.compile(r'(?<!\d)(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]\d{3}[-.\s]\d{4}(?!\d)'), 'Phone number'),
]


def parse_year(val: str | None) -> int | None:
    if not val:
        return None
    m = re.search(r'\b(1\d{3}|20\d{2})\b', str(val))
    return int(m.group(1)) if m else None


def safe_url(url: str | None) -> str:
    if not url:
        return ''
    u = str(url).strip()
    if u.lower().startswith(('http://', 'https://')):
        return u
    return ''


def is_living_or_unknown(person: dict) -> bool:
    """Treat living=True OR missing/unknown death (unless born > 115 yrs ago) as living for privacy safety."""
    if person.get('living') is True:
        return True
    if person.get('living') is False:
        return False
    death = person.get('death') or {}
    if isinstance(death, dict) and (death.get('date') or death.get('place')):
        return False
    birth = person.get('birth') or {}
    by = parse_year(birth.get('date') if isinstance(birth, dict) else '')
    if by is not None and (datetime.now(timezone.utc).year - by) >= 115:
        return False
    return True


def canonical_surname(name: str) -> str:
    cleaned = re.sub(r'\([^)]*\)', ' ', name or '').strip()
    cleaned = re.sub(r'\s+', ' ', cleaned)
    if not cleaned or cleaned.lower() in ('unknown', 'missing', '?'):
        return 'Unknown'
    tokens = cleaned.split()
    if len(tokens) == 1:
        return tokens[0]
    particles = {'de', 'del', 'la', 'las', 'los', 'da', 'do', 'dos', 'di', 'van', 'von', 'der', 'den', 'op', 'ten', 'ter', 'mac', 'mc', 'st', 'st.'}
    # Preserve multi-word surnames like "Di Leo", "Van Liew", "de la Cruz"
    i = len(tokens) - 1
    parts = [tokens[i]]
    while i > 1 and tokens[i - 1].lower() in particles:
        i -= 1
        parts.insert(0, tokens[i])
    return ' '.join(parts)


def surname_color(surname: str) -> str:
    if not surname or surname == 'Unknown':
        return '#64748b'
    h = int(hashlib.sha256(surname.lower().encode('utf-8')).hexdigest()[:8], 16)
    hue = h % 360
    sat = 64 + (h >> 8) % 16
    lit = 36 + (h >> 16) % 10
    return f'hsl({hue}, {sat}%, {lit}%)'


def ahnentafel_info(n: int) -> dict:
    if n < 1:
        raise ValueError('Ahnentafel number must be >= 1')
    gen = int(math.floor(math.log2(n))) + 1
    path = []
    cur = n
    while cur > 1:
        path.append('Father' if cur % 2 == 0 else 'Mother')
        cur //= 2
    path.reverse()
    side = 'Root' if n == 1 else ('Paternal' if path[0] == 'Father' else 'Maternal')
    return {
        'ahnentafel': n,
        'generation': gen,
        'side': side,
        'lineage_from_root': ' -> '.join(['Root'] + path),
        'father_ahnentafel': 2 * n,
        'mother_ahnentafel': 2 * n + 1,
        'child_ahnentafel': None if n == 1 else n // 2,
        'partner_ahnentafel': None if n == 1 else (n + 1 if n % 2 == 0 else n - 1),
    }


def sanitize_person_for_output(person: dict) -> dict:
    """Hard privacy firewall: living/unknown-death people get NAME + Ahnentafel ONLY."""
    n = int(person['ahnentafel'])
    living = is_living_or_unknown(person)
    name = str(person.get('name') or 'Unknown').strip()
    sname = canonical_surname(name)
    base = {
        'ahnentafel': n,
        'generation': int(math.floor(math.log2(n))) + 1,
        'name': name,
        'surname': sname,
        'surname_color': surname_color(sname),
        'living': living,
        'link_to_child_proven': bool(person.get('link_to_child_proven', True)),
    }
    if living:
        base['privacy_redacted'] = True
        base['highest_level'] = 'Family'
        return base

    def clean_fact(fact):
        if not isinstance(fact, dict):
            return {'date': '', 'precision': '', 'place': '', 'level': 'Missing', 'source': '', 'url': ''}
        lvl = fact.get('level') if fact.get('level') in VALID_LEVELS else ('Published' if fact.get('source') else 'Missing')
        return {
            'date': str(fact.get('date') or '').strip(),
            'precision': str(fact.get('precision') or '').strip(),
            'place': str(fact.get('place') or '').strip(),
            'level': lvl,
            'source': str(fact.get('source') or '').strip(),
            'url': safe_url(fact.get('url')),
        }

    birth = clean_fact(person.get('birth'))
    marriage = clean_fact(person.get('marriage'))
    death = clean_fact(person.get('death'))
    extra_sources = []
    for s in person.get('sources') or []:
        if isinstance(s, dict):
            extra_sources.append({
                'label': str(s.get('label') or s.get('title') or 'Source').strip(),
                'level': s.get('level') if s.get('level') in VALID_LEVELS else 'Published',
                'url': safe_url(s.get('url')),
            })
        elif isinstance(s, str) and s.strip():
            extra_sources.append({'label': s.strip(), 'level': 'Published', 'url': ''})

    rank = {'Document': 3, 'Published': 2, 'Family': 1, 'Missing': 0}
    levels = [birth['level'], marriage['level'], death['level']] + [s['level'] for s in extra_sources]
    highest = max(levels, key=lambda x: rank.get(x, 0)) if levels else 'Missing'

    base.update({
        'alt_names': [str(a).strip() for a in (person.get('alt_names') or []) if str(a).strip()],
        'birth': birth,
        'marriage': marriage,
        'death': death,
        'occupation': str(person.get('occupation') or '').strip(),
        'story': str(person.get('story') or '').strip(),
        'siblings': [str(s).strip() for s in (person.get('siblings') or []) if str(s).strip()],
        'doubts': str(person.get('doubts') or '').strip(),
        'missing_document': str(person.get('missing_document') or '').strip(),
        'sources': extra_sources,
        'highest_level': highest,
    })
    return base


# --- 1. Subcommand: ahnentafel ---
def cmd_ahnentafel(args):
    return ahnentafel_info(args.number)


# --- 2. Subcommand: audit ---
def cmd_audit(args):
    raw = json.load(open(args.input, encoding='utf-8'))
    people = raw.get('people') if isinstance(raw, dict) else raw
    by_num = {}
    errors = []
    warnings = []
    privacy_flags = []
    next_docs = []

    for p in people:
        n = int(p['ahnentafel'])
        if n in by_num:
            errors.append({'ahnentafel': n, 'type': 'DUPLICATE_AHNENTAFEL', 'detail': f'Duplicate Ahnentafel #{n}'})
        by_num[n] = p

        # Living / unknown-death PII check
        living = is_living_or_unknown(p)
        if living:
            leaked_fields = []
            for fld in ('birth', 'marriage', 'death', 'occupation', 'story', 'siblings', 'address', 'email', 'phone', 'id_number'):
                val = p.get(fld)
                if isinstance(val, dict) and any(str(v).strip() for v in val.values()):
                    leaked_fields.append(fld)
                elif isinstance(val, (str, list)) and val:
                    leaked_fields.append(fld)
            if leaked_fields:
                privacy_flags.append({
                    'ahnentafel': n,
                    'name': p.get('name', ''),
                    'detail': f'Living/unknown-death person carries non-name fields ({", ".join(leaked_fields)}); build-html and export-gedcom will strip these automatically.',
                })

        # Scan all strings for raw SSN / email / phone leaks
        blob = json.dumps(p, ensure_ascii=False)
        for pat, desc in PII_PATTERNS:
            if pat.search(blob):
                privacy_flags.append({'ahnentafel': n, 'name': p.get('name', ''), 'detail': f'Detected {desc} in record!'})

        if living:
            continue

        birth = p.get('birth') or {}
        marriage = p.get('marriage') or {}
        death = p.get('death') or {}
        by = parse_year(birth.get('date') if isinstance(birth, dict) else '')
        my = parse_year(marriage.get('date') if isinstance(marriage, dict) else '')
        dy = parse_year(death.get('date') if isinstance(death, dict) else '')

        if by and dy:
            if dy < by:
                errors.append({'ahnentafel': n, 'name': p.get('name', ''), 'type': 'DEATH_BEFORE_BIRTH', 'detail': f'Death {dy} before birth {by}'})
            elif dy - by > 105:
                warnings.append({'ahnentafel': n, 'name': p.get('name', ''), 'type': 'LIFESPAN_OVER_105', 'detail': f'Lifespan {dy - by} yrs ({by}–{dy}); verify dates'})
        if by and my and my < by + 13:
            warnings.append({'ahnentafel': n, 'name': p.get('name', ''), 'type': 'MARRIAGE_TOO_YOUNG', 'detail': f'Marriage {my} vs birth {by}'})

        # Provenance completeness
        for fname, fobj in (('birth', birth), ('marriage', marriage), ('death', death)):
            if isinstance(fobj, dict) and (fobj.get('date') or fobj.get('place')):
                lvl = fobj.get('level')
                if lvl not in VALID_LEVELS:
                    errors.append({'ahnentafel': n, 'name': p.get('name', ''), 'type': 'MISSING_FACT_LEVEL', 'detail': f'{fname} missing valid level ({sorted(VALID_LEVELS)})'})
                if lvl != 'Missing' and not fobj.get('source'):
                    warnings.append({'ahnentafel': n, 'name': p.get('name', ''), 'type': 'MISSING_FACT_SOURCE', 'detail': f'{fname} ({lvl}) has no source citation'})

        if p.get('missing_document'):
            next_docs.append({'ahnentafel': n, 'name': p.get('name', ''), 'missing_document': p['missing_document'], 'proven_link': bool(p.get('link_to_child_proven', True))})

    # Parent-child biological chronology checks
    weak_links = []
    for n, child in sorted(by_num.items()):
        if not child.get('link_to_child_proven', True):
            weak_links.append({'ahnentafel': n, 'name': child.get('name', ''), 'generation': ahnentafel_info(n)['generation'], 'doubts': child.get('doubts', '')})
        cb = parse_year((child.get('birth') or {}).get('date') if isinstance(child.get('birth'), dict) else '')
        for role, pn in (('Father', 2 * n), ('Mother', 2 * n + 1)):
            parent = by_num.get(pn)
            if not parent or is_living_or_unknown(parent):
                continue
            pb = parse_year((parent.get('birth') or {}).get('date') if isinstance(parent.get('birth'), dict) else '')
            pd = parse_year((parent.get('death') or {}).get('date') if isinstance(parent.get('death'), dict) else '')
            pm = parse_year((parent.get('marriage') or {}).get('date') if isinstance(parent.get('marriage'), dict) else '')
            if cb and pb:
                age = cb - pb
                if age < 14:
                    errors.append({'ahnentafel': pn, 'name': parent.get('name', ''), 'type': 'PARENT_UNDER_14', 'detail': f'{role} age {age} at child #{n} birth ({cb})'})
                if role == 'Mother' and age > 55:
                    warnings.append({'ahnentafel': pn, 'name': parent.get('name', ''), 'type': 'MOTHER_OVER_55', 'detail': f'Mother age {age} at child #{n} birth ({cb})'})
            if cb and pd:
                max_after = 1 if role == 'Father' else 0
                if cb > pd + max_after:
                    errors.append({'ahnentafel': pn, 'name': parent.get('name', ''), 'type': 'BIRTH_AFTER_PARENT_DEATH', 'detail': f'Child #{n} born {cb} after {role} death {pd}'})
            if cb and pm and cb < pm:
                warnings.append({'ahnentafel': n, 'name': child.get('name', ''), 'type': 'BIRTH_BEFORE_PARENTS_MARRIAGE', 'detail': f'Child #{n} born {cb} before {role} marriage {pm} — verify or explain on card'})

    max_gen = max((ahnentafel_info(n)['generation'] for n in by_num), default=0)
    return {
        'title': raw.get('title', 'Family Tree') if isinstance(raw, dict) else 'Family Tree',
        'total_people': len(by_num),
        'max_generation_depth': max_gen,
        'status': 'FAIL_ERRORS_FOUND' if errors else ('PASS_WITH_WARNINGS' if (warnings or privacy_flags) else 'PASS_CLEAN'),
        'error_count': len(errors),
        'warning_count': len(warnings),
        'privacy_flag_count': len(privacy_flags),
        'errors': errors,
        'warnings': warnings,
        'privacy_flags': privacy_flags,
        'weakest_unproven_links': weak_links,
        'next_documents_queue': next_docs,
    }


# --- 3. Subcommand: export-gedcom ---
def build_gedcom_text(people_clean: list[dict], title: str) -> str:
    by_num = {p['ahnentafel']: p for p in people_clean}
    now_date = datetime.now(timezone.utc).strftime('%d %b %Y').upper()
    lines = [
        '0 HEAD',
        '1 SOUR GenealogyAgentSkills',
        '2 VERS 2.0',
        f'2 NAME {title}',
        f'1 DATE {now_date}',
        '1 GEDC',
        '2 VERS 5.5.1',
        '2 FORM LINEAGE-LINKED',
        '1 CHAR UTF-8',
    ]

    # Build families keyed by child's parent pair (2n, 2n+1)
    fams = {}
    for p in people_clean:
        n = p['ahnentafel']
        f_id = 2 * n
        m_id = 2 * n + 1
        if f_id in by_num or m_id in by_num:
            fam_key = (f_id if f_id in by_num else None, m_id if m_id in by_num else None)
            fams.setdefault(fam_key, []).append(n)

    fam_ids = {k: f'F{i + 1}' for i, k in enumerate(fams.keys())}

    for p in sorted(people_clean, key=lambda x: x['ahnentafel']):
        n = p['ahnentafel']
        sname = p['surname']
        full = p['name']
        if sname != 'Unknown' and full.endswith(sname):
            given = full[: -len(sname)].strip()
            ged_name = f'{given} /{sname}/'
        else:
            ged_name = full
        lines.append(f'0 @I{n}@ INDI')
        lines.append(f'1 NAME {ged_name}')
        if n > 1:
            lines.append('1 SEX ' + ('M' if n % 2 == 0 else 'F'))
        # HARD LIVING PRIVACY FIREWALL: living/unknown-death people get NAME + family link ONLY!
        if not p['living']:
            for tag, key in (('BIRT', 'birth'), ('DEAT', 'death')):
                fobj = p.get(key) or {}
                if fobj.get('date') or fobj.get('place'):
                    lines.append(f'1 {tag}')
                    if fobj.get('date'):
                        prefix = 'ABT ' if fobj.get('precision') == 'about' else ('BEF ' if fobj.get('precision') == 'before' else '')
                        lines.append(f'2 DATE {prefix}{fobj["date"]}')
                    if fobj.get('place'):
                        lines.append(f'2 PLAC {fobj["place"]}')
                    if fobj.get('source'):
                        lines.append(f'2 NOTE [{fobj.get("level", "Published")}] {fobj["source"]}')
            if p.get('occupation'):
                lines.append(f'1 OCCU {p["occupation"]}')
            if p.get('doubts'):
                lines.append(f'1 NOTE DOUBTS: {p["doubts"]}')
            if p.get('missing_document'):
                lines.append(f'1 NOTE NEXT DOC: {p["missing_document"]}')
        # Link to parent family
        fk = (2 * n if (2 * n) in by_num else None, (2 * n + 1) if (2 * n + 1) in by_num else None)
        if fk in fam_ids:
            lines.append(f'1 FAMC @{fam_ids[fk]}@')
        for k, fid in fam_ids.items():
            if n in k:
                lines.append(f'1 FAMS @{fid}@')

    for (f_id, m_id), children in fams.items():
        fid = fam_ids[(f_id, m_id)]
        lines.append(f'0 @{fid}@ FAM')
        if f_id:
            lines.append(f'1 HUSB @I{f_id}@')
        if m_id:
            lines.append(f'1 WIFE @I{m_id}@')
        # Add marriage ONLY if neither parent is living
        husb = by_num.get(f_id) if f_id else None
        wife = by_num.get(m_id) if m_id else None
        if (not husb or not husb['living']) and (not wife or not wife['living']):
            marr = (husb or wife or {}).get('marriage') or {}
            if marr.get('date') or marr.get('place'):
                lines.append('1 MARR')
                if marr.get('date'):
                    lines.append(f'2 DATE {marr["date"]}')
                if marr.get('place'):
                    lines.append(f'2 PLAC {marr["place"]}')
        for c in children:
            lines.append(f'1 CHIL @I{c}@')

    lines.append('0 TRLR')
    return '\n'.join(lines) + '\n'


def cmd_export_gedcom(args):
    raw = json.load(open(args.input, encoding='utf-8'))
    people_raw = raw.get('people') if isinstance(raw, dict) else raw
    title = raw.get('title', 'Ancestral Tree') if isinstance(raw, dict) else 'Ancestral Tree'
    clean = [sanitize_person_for_output(p) for p in people_raw]
    ged = build_gedcom_text(clean, title)
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(ged)
    print(f'Wrote privacy-redacted GEDCOM 5.5.1 to {args.output} ({len(clean)} individuals)')
    return None


# --- 4. Subcommand: build-html ---
HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>__TITLE__</title>
<style>
  :root { --bg:#0f172a; --panel:#1e293b; --card:#111827; --text:#f8fafc; --muted:#94a3b8; --border:#334155; --accent:#38bdf8; }
  * { box-sizing:border-box; }
  body { margin:0; font-family:system-ui,-apple-system,sans-serif; background:var(--bg); color:var(--text); }
  header { position:sticky; top:0; z-index:20; background:rgba(15,23,42,.95); backdrop-filter:blur(8px); border-bottom:1px solid var(--border); padding:12px 16px; display:flex; flex-wrap:wrap; gap:10px; align-items:center; justify-content:space-between; }
  header h1 { margin:0; font-size:1.1rem; }
  .controls { display:flex; flex-wrap:wrap; gap:8px; align-items:center; }
  input[type="search"] { background:#020617; color:var(--text); border:1px solid var(--border); border-radius:8px; padding:6px 10px; min-width:210px; }
  button { background:#1e293b; color:var(--text); border:1px solid var(--border); border-radius:8px; padding:6px 10px; cursor:pointer; font-size:.85rem; }
  button:hover { border-color:var(--accent); }
  .legend { display:flex; flex-wrap:wrap; gap:10px; padding:8px 16px; background:#0b1220; border-bottom:1px solid var(--border); font-size:.78rem; color:var(--muted); align-items:center; }
  .badge { display:inline-block; padding:2px 7px; border-radius:999px; font-size:.72rem; font-weight:600; }
  .lvl-Document { background:#14532d; color:#bbf7d0; }
  .lvl-Published { background:#1e3a8a; color:#bfdbfe; }
  .lvl-Family { background:#78350f; color:#fde68a; }
  .lvl-Missing { background:#3f3f46; color:#e4e4e7; }
  .layout { display:grid; grid-template-columns:1fr 360px; min-height:68vh; }
  @media (max-width: 900px) { .layout { grid-template-columns:1fr; } }
  .canvas-wrap { overflow:auto; padding:16px; }
  .columns { display:flex; gap:18px; align-items:flex-start; transform-origin:top left; }
  .gen-col { min-width:235px; max-width:255px; display:flex; flex-direction:column; gap:10px; }
  .gen-head { font-size:.78rem; text-transform:uppercase; letter-spacing:.06em; color:var(--muted); padding-bottom:4px; border-bottom:1px solid var(--border); }
  .card { background:var(--card); border:1px solid var(--border); border-left:5px solid var(--sname-color, #64748b); border-radius:10px; padding:10px; cursor:pointer; transition:transform .12s, border-color .12s; }
  .card.unproven { border-style:dashed; border-left-style:solid; }
  .card:hover, .card.active { border-color:var(--accent); transform:translateY(-1px); }
  .card.hidden { display:none; }
  .card-top { display:flex; justify-content:space-between; gap:6px; align-items:flex-start; }
  .card-name { font-weight:700; font-size:.92rem; line-height:1.25; }
  .ahn-tag { font-size:.7rem; color:var(--muted); font-family:ui-monospace,monospace; }
  .card-meta { font-size:.78rem; color:var(--muted); margin-top:4px; }
  .sname-pill { display:inline-block; margin-top:5px; padding:1px 7px; border-radius:999px; font-size:.7rem; color:#fff; background:var(--sname-color, #64748b); }
  aside { background:var(--panel); border-left:1px solid var(--border); padding:16px; overflow:auto; }
  aside h2 { margin:0 0 6px; font-size:1.05rem; }
  .fact-box { background:#0f172a; border:1px solid var(--border); border-radius:8px; padding:9px; margin:8px 0; font-size:.84rem; }
  .rel-btns { display:flex; flex-wrap:wrap; gap:6px; margin:8px 0; }
  .summaries { display:grid; grid-template-columns:1fr 1fr; gap:16px; padding:16px; border-top:1px solid var(--border); background:#0b1220; }
  @media (max-width: 800px) { .summaries { grid-template-columns:1fr; } }
  .sum-box { background:var(--panel); border:1px solid var(--border); border-radius:10px; padding:12px; }
  .sum-box h3 { margin:0 0 8px; font-size:.95rem; }
  .sum-box ul { margin:0; padding-left:18px; font-size:.85rem; line-height:1.5; }
  .link-btn { background:none; border:none; color:var(--accent); padding:0; text-decoration:underline; cursor:pointer; font-size:inherit; text-align:left; }
  textarea { width:100%; background:#020617; color:var(--text); border:1px solid var(--border); border-radius:8px; padding:8px; font-family:inherit; font-size:.82rem; }
  a { color:var(--accent); }
</style>
</head>
<body>
<header>
  <div>
    <h1>__TITLE__</h1>
    <div style="font-size:.76rem;color:var(--muted)">Ahnentafel Tree (Root=1, Father=2n, Mother=2n+1) · Distinct Surname Colors · Living People Redacted to Name Only</div>
  </div>
  <div class="controls">
    <input id="search" type="search" placeholder="Search name or place..." aria-label="Search tree" />
    <button id="zoomOut" type="button">−</button>
    <button id="zoomReset" type="button">Overview</button>
    <button id="zoomIn" type="button">+</button>
    <button id="exportGed" type="button">Export GEDCOM</button>
    <button id="exportNotes" type="button">Export Family Notes</button>
  </div>
</header>
<div class="legend">
  <span><strong>Proof Levels:</strong></span>
  <span class="badge lvl-Document">Document (Original Record)</span>
  <span class="badge lvl-Published">Published (Index / Book / Tree)</span>
  <span class="badge lvl-Family">Family (Oral / Living)</span>
  <span class="badge lvl-Missing">Missing</span>
  <span>· Dashed border + <strong>?</strong> = unproven/probable parent link</span>
  <span>· Left bar & pill = canonical surname color</span>
</div>
<div class="layout">
  <main class="canvas-wrap"><div id="columns" class="columns"></div></main>
  <aside id="detail" aria-live="polite"><p style="color:var(--muted)">Select any person card (or use arrow keys) to inspect per-fact evidence, doubts, missing documents, and clickable relatives.</p></aside>
</div>
<section class="summaries">
  <div class="sum-box"><h3>Main Findings</h3><ul id="findingsList"></ul></div>
  <div class="sum-box"><h3>Next Documents To Get</h3><ul id="nextDocsList"></ul></div>
</section>
<script>
const TREE = __DATA_JSON__;
const GEDCOM_TEXT = __GEDCOM_JSON__;
const STORAGE_KEY = 'genealogy_family_notes_' + TREE.title;
let scale = 1;
let activeNum = null;
const byNum = new Map(TREE.people.map(p => [p.ahnentafel, p]));

function esc(s) {
  return String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}
function loadNotes() {
  try { return JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}'); } catch { return {}; }
}
function saveNote(num, text) {
  const notes = loadNotes();
  if (text.trim()) notes[num] = text.trim(); else delete notes[num];
  localStorage.setItem(STORAGE_KEY, JSON.stringify(notes));
}
function factLine(label, f) {
  if (!f || (!f.date && !f.place && f.level === 'Missing')) return `<div class="fact-box"><strong>${esc(label)}:</strong> <span class="badge lvl-Missing">Missing</span></div>`;
  const src = f.url ? `<a href="${esc(f.url)}" target="_blank" rel="noopener noreferrer">${esc(f.source || f.url)}</a>` : esc(f.source || 'No source recorded');
  const prec = f.precision && f.precision !== 'exact' ? ` (${esc(f.precision)})` : '';
  return `<div class="fact-box"><div><strong>${esc(label)}:</strong> ${esc(f.date || '—')}${prec} · ${esc(f.place || '—')} <span class="badge lvl-${esc(f.level)}">${esc(f.level)}</span></div><div style="margin-top:4px;color:var(--muted)">Source: ${src}</div></div>`;
}
function renderTree(filter = '') {
  const q = filter.trim().toLowerCase();
  const cols = document.getElementById('columns');
  cols.innerHTML = '';
  const maxGen = Math.max(1, ...TREE.people.map(p => p.generation));
  for (let g = 1; g <= maxGen; g++) {
    const col = document.createElement('div');
    col.className = 'gen-col';
    col.innerHTML = `<div class="gen-head">Gen ${g}</div>`;
    const members = TREE.people.filter(p => p.generation === g).sort((a, b) => a.ahnentafel - b.ahnentafel);
    for (const p of members) {
      const searchable = p.living ? p.name.toLowerCase() : [p.name, ...(p.alt_names || []), p.birth?.place, p.death?.place, p.occupation].join(' ').toLowerCase();
      const matched = !q || searchable.includes(q);
      const card = document.createElement('div');
      card.className = 'card' + (p.link_to_child_proven ? '' : ' unproven') + (matched ? '' : ' hidden') + (activeNum === p.ahnentafel ? ' active' : '');
      card.style.setProperty('--sname-color', p.surname_color);
      card.tabIndex = 0;
      const years = p.living ? 'Living (details hidden)' : `${p.birth?.date || '?'} – ${p.death?.date || '?'}`;
      const place = p.living ? '' : (p.birth?.place || p.death?.place || '');
      const qmark = p.link_to_child_proven ? '' : ' <span title="Unproven / probable link" style="color:#fbbf24">?</span>';
      card.innerHTML = `
        <div class="card-top"><div class="card-name">${esc(p.name)}${qmark}</div><span class="ahn-tag">#${p.ahnentafel}</span></div>
        <div class="card-meta">${esc(years)}${place ? ' · ' + esc(place) : ''}</div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-top:4px;">
          <span class="sname-pill">${esc(p.surname)}</span>
          <span class="badge lvl-${esc(p.highest_level)}">${esc(p.highest_level)}</span>
        </div>`;
      card.onclick = () => selectPerson(p.ahnentafel);
      card.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); selectPerson(p.ahnentafel); } };
      col.appendChild(card);
    }
    cols.appendChild(col);
  }
}
function selectPerson(num) {
  const p = byNum.get(num);
  if (!p) return;
  activeNum = num;
  renderTree(document.getElementById('search').value);
  const d = document.getElementById('detail');
  const rels = [];
  if (num > 1 && byNum.has(Math.floor(num / 2))) rels.push(['Child', Math.floor(num / 2)]);
  if (byNum.has(2 * num)) rels.push(['Father', 2 * num]);
  if (byNum.has(2 * num + 1)) rels.push(['Mother', 2 * num + 1]);
  const spouseNum = num > 1 ? (num % 2 === 0 ? num + 1 : num - 1) : null;
  if (spouseNum && byNum.has(spouseNum)) rels.push(['Partner', spouseNum]);
  const relHtml = rels.map(([lbl, id]) => `<button type="button" onclick="selectPerson(${id})">${esc(lbl)}: ${esc(byNum.get(id).name)}</button>`).join('');

  if (p.living) {
    d.innerHTML = `<h2>${esc(p.name)} <span class="ahn-tag">#${p.ahnentafel}</span></h2>
      <p style="color:var(--muted);font-size:.86rem">Living (or death status unconfirmed). By privacy rule, no dates, places, IDs, or personal notes are displayed or exported.</p>
      <div class="rel-btns">${relHtml}</div>`;
    return;
  }
  const notes = loadNotes();
  const extraSrc = (p.sources || []).map(s => `<li><span class="badge lvl-${esc(s.level)}">${esc(s.level)}</span> ${s.url ? `<a href="${esc(s.url)}" target="_blank" rel="noopener noreferrer">${esc(s.label)}</a>` : esc(s.label)}</li>`).join('');
  d.innerHTML = `
    <h2>${esc(p.name)} <span class="ahn-tag">#${p.ahnentafel} · Gen ${p.generation}</span></h2>
    <div style="margin-bottom:8px;"><span class="sname-pill" style="--sname-color:${esc(p.surname_color)}">${esc(p.surname)}</span> ${p.link_to_child_proven ? '<span class="badge lvl-Document">Proven Parent Link</span>' : '<span class="badge lvl-Family">? Probable / Unproven Link</span>'}</div>
    ${p.alt_names?.length ? `<div style="font-size:.8rem;color:var(--muted);margin-bottom:6px">Also spelled: ${esc(p.alt_names.join(', '))}</div>` : ''}
    <div class="rel-btns">${relHtml}</div>
    ${factLine('Birth', p.birth)}
    ${factLine('Marriage', p.marriage)}
    ${factLine('Death', p.death)}
    ${p.occupation ? `<div class="fact-box"><strong>Occupation:</strong> ${esc(p.occupation)}</div>` : ''}
    ${p.story ? `<div class="fact-box"><strong>Story:</strong> ${esc(p.story)}</div>` : ''}
    ${p.siblings?.length ? `<div class="fact-box"><strong>Siblings:</strong> ${esc(p.siblings.join('; '))}</div>` : ''}
    ${p.doubts ? `<div class="fact-box" style="border-color:#d97706"><strong>Doubts / Conflicts:</strong> ${esc(p.doubts)}</div>` : ''}
    ${p.missing_document ? `<div class="fact-box" style="border-color:#38bdf8"><strong>Missing Document Needed:</strong> ${esc(p.missing_document)}</div>` : ''}
    ${extraSrc ? `<div class="fact-box"><strong>Additional Sources:</strong><ul style="margin:6px 0 0;padding-left:18px">${extraSrc}</ul></div>` : ''}
    <div class="fact-box"><strong>Family Corrections / Notes (Stored Locally, Separate From Researched Data):</strong>
      <textarea id="famNote" rows="3" placeholder="Add a family memory or correction for this deceased ancestor...">${esc(notes[num] || '')}</textarea>
      <button type="button" style="margin-top:6px" onclick="saveNote(${num}, document.getElementById('famNote').value)">Save Local Note</button>
    </div>`;
}
function renderSummaries() {
  const fList = document.getElementById('findingsList');
  const nList = document.getElementById('nextDocsList');
  const maxGen = Math.max(1, ...TREE.people.map(p => p.generation));
  const docBacked = TREE.people.filter(p => !p.living && p.highest_level === 'Document');
  fList.innerHTML = `<li>Total people: <strong>${TREE.people.length}</strong> across <strong>${maxGen}</strong> generations (${docBacked.length} backed by primary original documents).</li>`
    + docBacked.slice(0, 8).map(p => `<li><button class="link-btn" onclick="selectPerson(${p.ahnentafel})">${esc(p.name)} (#${p.ahnentafel})</button> — ${esc(p.birth?.date || '?')} ${esc(p.birth?.place || '')}</li>`).join('');
  const needDocs = TREE.people.filter(p => !p.living && p.missing_document);
  nList.innerHTML = needDocs.length
    ? needDocs.map(p => `<li><button class="link-btn" onclick="selectPerson(${p.ahnentafel})">${esc(p.name)} (#${p.ahnentafel})</button>: ${esc(p.missing_document)}</li>`).join('')
    : '<li>No open missing-document prompts recorded yet.</li>';
}
document.getElementById('search').addEventListener('input', e => renderTree(e.target.value));
document.getElementById('zoomIn').onclick = () => { scale = Math.min(1.4, scale + 0.12); document.getElementById('columns').style.transform = `scale(${scale})`; };
document.getElementById('zoomOut').onclick = () => { scale = Math.max(0.55, scale - 0.12); document.getElementById('columns').style.transform = `scale(${scale})`; };
document.getElementById('zoomReset').onclick = () => { scale = 1; document.getElementById('columns').style.transform = 'scale(1)'; };
document.getElementById('exportGed').onclick = () => {
  const blob = new Blob([GEDCOM_TEXT], {type: 'text/plain;charset=utf-8'});
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'family_tree.ged'; a.click();
};
document.getElementById('exportNotes').onclick = () => {
  const blob = new Blob([JSON.stringify(loadNotes(), null, 2)], {type: 'application/json'});
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'family_corrections.json'; a.click();
};
renderTree();
renderSummaries();
if (byNum.has(1)) selectPerson(1);
</script>
</body>
</html>
"""


def cmd_build_html(args):
    raw = json.load(open(args.input, encoding='utf-8'))
    people_raw = raw.get('people') if isinstance(raw, dict) else raw
    title = args.title or (raw.get('title', 'Interactive Family Tree') if isinstance(raw, dict) else 'Interactive Family Tree')
    clean = [sanitize_person_for_output(p) for p in people_raw]
    payload = {'title': title, 'people': clean}
    ged_text = build_gedcom_text(clean, title)

    # Escape </script> safely inside embedded JSON strings
    data_json = json.dumps(payload, ensure_ascii=False).replace('</', '<\\/')
    ged_json = json.dumps(ged_text, ensure_ascii=False).replace('</', '<\\/')
    rendered = (
        HTML_TEMPLATE.replace('__TITLE__', html.escape(title))
        .replace('__DATA_JSON__', data_json)
        .replace('__GEDCOM_JSON__', ged_json)
    )
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(rendered)
    print(f'Wrote self-contained interactive HTML tree to {args.output} ({len(clean)} people; living redacted)')
    return None


def main():
    p = argparse.ArgumentParser(description='Interactive Ahnentafel family tree builder, sanity auditor & GEDCOM 5.5.1 exporter')
    sub = p.add_subparsers(dest='cmd', required=True)

    p1 = sub.add_parser('ahnentafel', help='Compute generation, parent, child, and lineage path for an Ahnentafel number')
    p1.add_argument('--number', type=int, required=True)
    p1.add_argument('--output', required=True)

    p2 = sub.add_parser('audit', help='Audit JSON tree for date/biology errors, missing sources, weakest links & living PII')
    p2.add_argument('--input', required=True)
    p2.add_argument('--output', required=True)

    p3 = sub.add_parser('build-html', help='Build a single-file, living-redacted, surname-colored interactive HTML tree')
    p3.add_argument('--input', required=True)
    p3.add_argument('--title', default='')
    p3.add_argument('--output', required=True)

    p4 = sub.add_parser('export-gedcom', help='Export a strictly living-redacted GEDCOM 5.5.1 file')
    p4.add_argument('--input', required=True)
    p4.add_argument('--output', required=True)

    args = p.parse_args()
    handlers = {
        'ahnentafel': cmd_ahnentafel,
        'audit': cmd_audit,
        'build-html': cmd_build_html,
        'export-gedcom': cmd_export_gedcom,
    }
    result = handlers[args.cmd](args)
    if result is not None:
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f'Wrote {args.output} ({args.cmd})')


if __name__ == '__main__':
    main()

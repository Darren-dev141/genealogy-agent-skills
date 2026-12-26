#!/usr/bin/env python3
# Copyright 2026 Jacob Cuthbertson (@ItsCuthulhu)
# Licensed under the Apache License, Version 2.0 (see LICENSE and NOTICE).
#
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Live stdlib-only CLI for Jewish genealogy across Austria, Romania, Libya & Eastern Europe.

Subcommands:
  doew          Query Austria's DÖW Victims Database JSON API (Shoah, Gestapo, Political)
  cdec          Query Italy's CDEC Digital Library (Italian & Libyan Jewish records, Giado/Bergen-Belsen)
  dm-soundex    Compute official 6-digit multi-branch Daitch-Mokotoff Soundex codes
  route-region  Route a town/region/nationality across Austria, Romania, Libya, Poland, Galicia & Lithuania
"""

import argparse
import fcntl
import html as html_lib
import http.cookiejar
import json
import os
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request

LOCK_PATH = '/tmp/jewish_archives_ratelimit.lock'
MIN_INTERVAL = 1.0
UA = 'Mozilla/5.0 (compatible; GenealogyAgentSkills/1.0; +https://github.com/ItIsCuthNotCup/genealogy-agent-skills)'


def polite_wait():
    os.makedirs(os.path.dirname(LOCK_PATH), exist_ok=True)
    with open(LOCK_PATH, 'a+', encoding='utf-8') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.seek(0)
        raw = f.read().strip()
        last = float(raw) if raw else 0.0
        now = time.time()
        if now - last < MIN_INTERVAL:
            time.sleep(MIN_INTERVAL - (now - last))
        f.seek(0)
        f.truncate()
        f.write(f'{time.time():.6f}')
        fcntl.flock(f, fcntl.LOCK_UN)


def strip_tags(s: str) -> str:
    s = re.sub(r'<br\s*/?>', ' | ', s, flags=re.I)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', html_lib.unescape(s)).strip()


# --- 1. Live Austria DÖW Victims Database JSON API ---
def cmd_doew(args):
    cj = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
    opener.addheaders = [('User-Agent', UA)]

    init_params = {
        'lastname': args.lastname or '',
        'firstname': args.firstname or '',
        'birthplace': args.birthplace or '',
        'residence': args.residence or '',
        'shoah': 'on',
        'gestapo': 'on',
        'politisch': 'on',
        'spiegelgrund': 'on',
        'suchen': 'Suchen',
        'lang': 'de',
    }
    if args.phonetic:
        init_params['phonetisch'] = 'on'

    polite_wait()
    opener.open('https://www.doew.at/personensuche?' + urllib.parse.urlencode(init_params), timeout=20).read()

    ajax_params = {
        'lastname': args.lastname or '',
        'firstname': args.firstname or '',
        'birthplace': args.birthplace or '',
        'residence': args.residence or '',
        'shoah': '1',
        'gestapo': '1',
        'politisch': '1',
        'spiegelgrund': '1',
        'iDisplayStart': '0',
        'iDisplayLength': str(args.limit),
        'sEcho': '1',
    }
    if args.phonetic:
        ajax_params['phonetisch'] = '1'

    url = 'https://www.doew.at/ajaxsearch?' + urllib.parse.urlencode(ajax_params)
    polite_wait()
    data = json.loads(opener.open(url, timeout=20).read().decode('utf-8', 'replace'))
    records = []
    for row in data.get('aaData') or []:
        if not isinstance(row, list) or len(row) < 6:
            continue
        records.append({
            'first_name': strip_tags(str(row[0] or '')),
            'last_name': strip_tags(str(row[1] or '')),
            'birth_date': strip_tags(str(row[2] or '')),
            'birth_place': strip_tags(str(row[3] or '')),
            'last_residence': strip_tags(str(row[4] or '')).strip(' |'),
            'doew_id': str(row[5] or ''),
            'detail_url': f'https://www.doew.at/result?id={row[5]}&cat=1' if row[5] else '',
        })
    return {
        'source': 'DÖW — Dokumentationsarchiv des österreichischen Widerstandes (Opferdatenbank)',
        'status': 'VERIFIED_LIVE_API',
        'query': {k: v for k, v in ajax_params.items() if k in ('lastname', 'firstname', 'birthplace', 'residence', 'phonetisch') and v},
        'total_records': data.get('iTotalDisplayRecords', len(records)),
        'returned': len(records),
        'records': records,
    }


# --- 2. Live Italy & Libya CDEC Digital Library Person Search ---
def fetch_cdec_detail(url: str) -> dict:
    polite_wait()
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    raw = urllib.request.urlopen(req, timeout=20).read().decode('utf-8', 'replace')
    body = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', raw, flags=re.S | re.I)
    text = re.sub(r'<[^>]+>', '\n', body)
    lines = [html_lib.unescape(l).strip() for l in text.splitlines() if l.strip()]

    info = {'url': url}
    labels = {
        'tipologia': 'categories',
        'professione': 'profession',
        'biografia': 'biography',
        'Data di nascita': 'birth_date',
        'Luogo di nascita': 'birth_place',
        'Data di morte': 'death_date',
        'Luogo di morte': 'death_place',
        'Luogo di arresto': 'arrest_place',
        'Data di arresto': 'arrest_date',
        'Luogo di deportazione': 'deportation_place',
    }
    stop_keys = set(labels.keys()) | {
        'Relazioni parentali', 'Risorse dalla Digital Library', 'Collegamenti esterni',
        'Fonti', 'Note', 'Condividi', 'Torna ai risultati', 'figlio/figlia di:',
        'fratello/sorella di:', 'coniuge di:', 'genitore di:',
    }

    rel_lines = []
    for i, line in enumerate(lines):
        if line in labels:
            vals = []
            for j in range(i + 1, min(len(lines), i + 10)):
                if lines[j] in stop_keys or lines[j].startswith('©'):
                    break
                vals.append(lines[j])
            if vals:
                info[labels[line]] = ' '.join(vals)
        elif line in ('figlio/figlia di:', 'fratello/sorella di:', 'coniuge di:', 'genitore di:'):
            vals = []
            for j in range(i + 1, min(len(lines), i + 10)):
                if lines[j] in stop_keys or lines[j].startswith('©'):
                    break
                if lines[j] != '-':
                    vals.append(lines[j])
            if vals:
                rel_lines.append(f'{line} {", ".join(vals)}')
    if rel_lines:
        info['family_relations'] = rel_lines
    return info


def cmd_cdec(args):
    params = {'query': args.query}
    url = 'https://digital-library.cdec.it/cdec-opac/search/person?' + urllib.parse.urlencode(params)
    polite_wait()
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    page = urllib.request.urlopen(req, timeout=20).read().decode('utf-8', 'replace')

    seen = set()
    hits = []
    for m in re.finditer(r'href="(/cdec-opac/person/detail/[^"]+)"[^>]*>(.*?)</a>', page, re.S | re.I):
        href = m.group(1)
        if href in seen:
            continue
        name = strip_tags(m.group(2))
        if not name:
            continue
        seen.add(href)
        hits.append({
            'name': name,
            'detail_url': 'https://digital-library.cdec.it' + href,
        })
        if len(hits) >= args.limit:
            break

    for h in hits[: max(0, args.fetch_details)]:
        try:
            h['details'] = fetch_cdec_detail(h['detail_url'])
        except Exception as exc:
            h['details_error'] = str(exc)

    return {
        'source': 'Fondazione CDEC Digital Library (Milan — Italian & Libyan Jewish Authority Files & Shoah Database)',
        'status': 'VERIFIED_LIVE_PORTAL',
        'query': args.query,
        'search_url': url,
        'returned': len(hits),
        'records': hits,
    }


# --- 3. Official Multi-Branch Daitch-Mokotoff Soundex (1985) ---
# Rule tuple: (pattern, start_code, before_vowel_code, other_code) — supports dual-branch tuples
DM_VOWELS = set('AEIOUJY')
DM_RULES = [
    ('SCHTSCH', '2', '4', '4'), ('SCHTSH', '2', '4', '4'), ('SCHTCH', '2', '4', '4'),
    ('SHTCH', '2', '4', '4'), ('SHCH', '2', '4', '4'), ('SHTSH', '2', '4', '4'),
    ('STCH', '2', '4', '4'), ('STSCH', '2', '4', '4'), ('STRZ', '2', '4', '4'),
    ('STRS', '2', '4', '4'), ('STSH', '2', '4', '4'),
    ('SZCZ', '2', '4', '4'), ('SZCS', '2', '4', '4'),
    ('SCHT', '2', '43', '43'), ('SCHD', '2', '43', '43'),
    ('TSCH', '4', '4', '4'), ('TTCH', '4', '4', '4'), ('TTSCH', '4', '4', '4'),
    ('TCH', '4', '4', '4'), ('DZH', '4', '4', '4'), ('DZS', '4', '4', '4'),
    ('SCH', '4', '4', '4'), ('SHT', '2', '43', '43'), ('SHD', '2', '43', '43'),
    ('SZT', '2', '43', '43'), ('SZD', '2', '43', '43'),
    ('CHS', '5', '54', '54'), ('CSZ', '4', '4', '4'), ('CZS', '4', '4', '4'),
    ('DRZ', '4', '4', '4'), ('DRS', '4', '4', '4'), ('TRZ', '4', '4', '4'), ('TRS', '4', '4', '4'),
    ('TSH', '4', '4', '4'), ('TTS', '4', '4', '4'), ('TTZ', '4', '4', '4'),
    ('ZHD', '2', '43', '43'), ('ZDZ', '2', '4', '4'), ('ZDS', '2', '4', '4'),
    ('AI', '0', '1', ''), ('AJ', '0', '1', ''), ('AY', '0', '1', ''),
    ('AU', '0', '7', ''), ('EI', '0', '1', ''), ('EJ', '0', '1', ''), ('EY', '0', '1', ''),
    ('EU', '1', '1', ''), ('IA', '1', '', ''), ('IE', '1', '', ''), ('IO', '1', '', ''),
    ('IU', '1', '', ''), ('OI', '0', '1', ''), ('OJ', '0', '1', ''), ('OY', '0', '1', ''),
    ('UI', '0', '1', ''), ('UJ', '0', '1', ''), ('UY', '0', '1', ''),
    ('CH', ('5', '4'), ('5', '4'), ('5', '4')),
    ('CK', ('5', '45'), ('5', '45'), ('5', '45')),
    ('CS', '4', '4', '4'), ('CZ', '4', '4', '4'), ('DS', '4', '4', '4'),
    ('DZ', '4', '4', '4'), ('DT', '3', '3', '3'), ('FB', '7', '7', '7'),
    ('KH', '5', '5', '5'), ('KS', '5', '54', '54'), ('MN', '', '66', '66'),
    ('NM', '', '66', '66'), ('PF', '7', '7', '7'), ('PH', '7', '7', '7'),
    ('RZ', ('94', '4'), ('94', '4'), ('94', '4')), ('RS', ('94', '4'), ('94', '4'), ('94', '4')),
    ('SC', '2', '4', '4'), ('SH', '4', '4', '4'), ('ST', '2', '43', '43'),
    ('SD', '2', '43', '43'), ('SZ', '4', '4', '4'), ('TC', '4', '4', '4'),
    ('TH', '3', '3', '3'), ('TS', '4', '4', '4'), ('TZ', '4', '4', '4'),
    ('ZD', '2', '43', '43'), ('ZH', '4', '4', '4'), ('ZS', '4', '4', '4'),
    ('A', '0', '', ''), ('E', '0', '', ''), ('I', '0', '', ''), ('O', '0', '', ''),
    ('U', '0', '', ''), ('Y', '1', '', ''),
    ('B', '7', '7', '7'), ('C', ('5', '4'), ('5', '4'), ('5', '4')),
    ('D', '3', '3', '3'), ('F', '7', '7', '7'), ('G', '5', '5', '5'),
    ('H', '5', '5', ''), ('J', ('1', '4'), ('', '4'), ('', '4')),
    ('K', '5', '5', '5'), ('L', '8', '8', '8'), ('M', '6', '6', '6'),
    ('N', '6', '6', '6'), ('P', '7', '7', '7'), ('Q', '5', '5', '5'),
    ('R', '9', '9', '9'), ('S', '4', '4', '4'), ('T', '3', '3', '3'),
    ('V', '7', '7', '7'), ('W', '7', '7', '7'), ('X', '5', '54', '54'),
    ('Z', '4', '4', '4'),
]


def dm_soundex(word: str) -> list[str]:
    clean = unicodedata.normalize('NFKD', word).encode('ascii', 'ignore').decode().upper()
    clean = re.sub(r'[^A-Z]', '', clean)
    if not clean:
        return []
    # State is list of (code_str, last_raw_digit_for_dedupe)
    states = [('', '')]
    i = 0
    n = len(clean)
    while i < n:
        matched = None
        for rule in DM_RULES:
            pat = rule[0]
            if clean.startswith(pat, i):
                matched = rule
                break
        if not matched:
            i += 1
            continue
        pat, c_start, c_bv, c_other = matched
        next_pos = i + len(pat)
        if i == 0:
            choice = c_start
        elif next_pos < n and clean[next_pos] in DM_VOWELS:
            choice = c_bv
        else:
            choice = c_other
        options = choice if isinstance(choice, tuple) else (choice,)
        new_states = []
        for code, prev_raw in states:
            for opt in options:
                if not opt:
                    new_states.append((code, ''))
                elif opt == prev_raw and pat not in ('MN', 'NM'):
                    new_states.append((code, opt))
                else:
                    new_states.append(((code + opt)[:6], opt))
        # Deduplicate states
        states = list(dict.fromkeys(new_states))
        i = next_pos
    return sorted({(c + '000000')[:6] for c, _ in states})


def cmd_dm_soundex(args):
    names = [s.strip() for s in args.surnames.split(',') if s.strip()]
    return {
        'algorithm': 'Daitch-Mokotoff Soundex (1985 multi-branch, 6-digit)',
        'results': [{'surname': n, 'codes': dm_soundex(n)} for n in names],
    }


# --- 4. Regional & Nationality Routing Matrix ---
ROUTES = {
    'austria': {
        'jurisdiction_note': 'Disambiguate pre-1918 "Austria": Vienna/Lower Austria vs Galicia (Poland/Ukraine) vs Bukovina (Romania/Ukraine) vs Bohemia/Moravia (Czechia).',
        'surname_adoption_year': '1787 (Austrian Empire Patent of Joseph II)',
        'primary_archives': [
            {'name': 'DÖW Opferdatenbank (Live JSON CLI: doew)', 'url': 'https://www.doew.at/personensuche', 'status': 'VERIFIED', 'holds': '64,630+ Shoah, 6,535+ Gestapo, 8,232+ political victims; exact Vienna addresses & birthplaces'},
            {'name': 'ANNO Austrian National Library Newspapers', 'url': 'https://anno.onb.ac.at/anno-suche/', 'status': 'VERIFIED', 'holds': 'Neue Freie Presse death notices (Todesanzeigen), Wiener Zeitung, Czernowitzer Tagblatt'},
            {'name': 'Wienbibliothek Lehmann Wiener Adressbuch (1859–1942)', 'url': 'https://www.digital.wienbibliothek.at/', 'status': 'VERIFIED', 'holds': 'Annual Vienna street addresses, occupations, Wwe. widow switches, post-1938 disappearance year'},
            {'name': 'IKG Wien Cemeteries & Archives', 'url': 'https://www.ikg-wien.at/en/rabbinate/cemeteries', 'status': 'VERIFIED', 'holds': 'Online cemetery search (secure.ikg-wien.at) through 1945; IKG Matriken 1784–1938 (indexed at GenTeam.at)'},
            {'name': 'Findbuch / ÖStA 1938 Vermögensanmeldungen', 'url': 'https://www.findbuch.at/genealogy', 'status': 'VERIFIED', 'holds': 'April 1938 forced Jewish asset declarations + WStLA Meldezettel registration cards'},
            {'name': 'Arolsen Archives + Yad Vashem', 'url': 'https://collections.arolsen-archives.org/en/search/', 'status': 'VERIFIED', 'holds': 'Deportation, camp, and postwar DP files (submit free Arolsen inquiry if unindexed online!)'},
        ],
    },
    'romania': {
        'jurisdiction_note': 'CRITICAL 4-Jurisdiction Border-Jump Rule: (1) Old Kingdom/Regat (Moldavia & Wallachia, civil reg 1865+, pre-1919 foreign consular protégés & Monitorul Oficial naturalizations); (2) Bukovina (Austrian until 1918 -> ANNO + Czernowitz-L); (3) Transylvania/Banat/Maramureș (Hungarian until 1918 -> JewishGen Hungary + tri-lingual town names); (4) Bessarabia (Russian until 1918 -> Russian/Hebrew Revision Lists & Metrical Books).',
        'surname_adoption_year': '1870s (Old Kingdom); 1787 (Bukovina/Transylvania under Habsburgs); 1804–1845 (Bessarabia under Russia)',
        'primary_archives': [
            {'name': 'JewishGen Romania Database (1.2M+ records)', 'url': 'https://www.jewishgen.org/databases/romania/', 'status': 'VERIFIED', 'holds': '1942 Tabele Barbatilor (20,296 men), 1942 town censuses (Arad 9,698, Tecuci, Bucharest labor), Bessarabia 124k+ births / 52k+ deaths'},
            {'name': 'Romanian Transnistria Deportation Lists (JewishGen)', 'url': 'https://www.jewishgen.org/databases/holocaust/RomaniatoTransnistriaDeportations.html', 'status': 'VERIFIED', 'holds': 'Bukovina & Bessarabia deportation lists to Transnistria (1941–1944)'},
            {'name': 'Czernowitz-L / Bukovina Archive Portal', 'url': 'https://czernowitz.ehpes.com/', 'status': 'VERIFIED', 'holds': 'Bukovina directories, cemetery indexes, community & Holocaust records'},
            {'name': 'ANNO Austrian Newspapers (for Bukovina)', 'url': 'https://anno.onb.ac.at/anno-suche/', 'status': 'VERIFIED', 'holds': 'Czernowitzer Tagblatt & Czernowitzer Allgemeine Zeitung'},
            {'name': 'GenealogyIndexer Historical Directories', 'url': 'https://genealogyindexer.org/', 'status': 'VERIFIED', 'holds': 'Full-text OCR business/city directories for Bucharest, Iași, Czernowitz, Kishinev'},
            {'name': 'Routes to Roots + Romanian National Archives (ANR)', 'url': 'https://www.rtrfoundation.org/archdta1b.shtml', 'status': 'VERIFIED', 'holds': 'Town-level Stare Civilă survival (100-year privacy closure) & 1820–1859 Catagrafii tax rolls'},
            {'name': 'JDC Archives & Central Zionist Archives (post-1948 Aliyah)', 'url': 'https://search.archives.jdc.org/', 'status': 'DOCUMENTED', 'holds': 'Relief, transit, and emigration files for ~300,000 Romanian Jews moving to Israel'},
        ],
    },
    'libya': {
        'jurisdiction_note': 'Libyan Jewish research is done in Rome, London, New York, Jerusalem & Paris — NOT Libya. Identify (a) community: Tripoli (Hara), Benghazi (Cyrenaica), or Jebel Nafusa mountains (Gharyan, Yafran, Tigrinna); and (b) 1938–1951 NATIONALITY (Libyan -> Giado camp; British -> Italy then Bergen-Belsen/Austria; French/Tunisian -> Tunisia/Algeria; Italian/Livornese -> Livorno/Tuscany bridges).',
        'surname_adoption_year': 'Hereditary family names + Hebrew patronymic chains (X ben Y ben Z) in Ketubbot; Italian colonial Stato Civile 1911–1943',
        'primary_archives': [
            {'name': 'CDEC Digital Library Milan (Live CLI: cdec)', 'url': 'https://digital-library.cdec.it/cdec-opac/search/person', 'status': 'VERIFIED', 'holds': 'Italian & Libyan Jewish authority files, Giado/Bergen-Belsen records, Edoth/TRAME 139 Libyan oral interviews'},
            {'name': 'JDC Archives (NY & Jerusalem — richest 1943–1951 holding)', 'url': 'https://search.archives.jdc.org/', 'status': 'DOCUMENTED', 'holds': 'Tripoli office, Giado evacuation, 1949–1951 & 1967 Italian DP/transit lists to Israel'},
            {'name': 'Arolsen Archives (Giado, Labor Camps & Bergen-Belsen)', 'url': 'https://collections.arolsen-archives.org/en/search/', 'status': 'VERIFIED', 'holds': 'Giado, Central Location Index (M.18), and British-subject Libyan deportees to Bergen-Belsen/Austria'},
            {'name': 'NLI CAHJP URO BEG Reparation Files & Ketubbot', 'url': 'https://www.nli.org.il/', 'status': 'DOCUMENTED', 'holds': 'Giado survivor BEG compensation claims (Tel Aviv/Frankfurt URO) + historic Tripoli/Benghazi Ketubbot'},
            {'name': 'IRO Eligibility Files (Archives Nationales, Paris)', 'url': 'https://sephardicgenealogy.com/jews-of-libya/', 'status': 'DOCUMENTED', 'holds': '1948–1951 Italian DP forms (WARNING: watch for false European birthplaces claimed to bypass IRO ineligibility!)'},
            {'name': 'UK National Archives (FO 160 / FO 1015) & AIU Paris', 'url': 'https://www.nationalarchives.gov.uk/', 'status': 'DOCUMENTED', 'holds': 'British protégé lists & 1943–1951 British Military Administration of Tripolitania/Cyrenaica; AIU Tripoli/Benghazi schools (1890+)'},
            {'name': 'Israeli Moshav Village-Cluster Bridge & Or Shalom Bat Yam', 'url': 'https://www.jewishgen.org/databases/', 'status': 'DOCUMENTED', 'holds': '1949–1951 moshav resettlement mapping (Gharyan->Porat/Alma, Zliten->Zetan/Shalva, Khoms->Ben Zakai, Tripoli/Benghazi->Netanya/Bat Yam) + JOWBR Libyan burial lists'},
        ],
    },
    'poland-galicia': {
        'jurisdiction_note': 'Check Routes to Roots FIRST — one town often splits across Ukraine (Lviv), Poland (AGAD Fond 300), and local USC civil registries (100-yr birth / 80-yr marriage & death closure).',
        'surname_adoption_year': '1787 (Galicia/Austria); 1821 (Congress Poland)',
        'primary_archives': [
            {'name': 'Routes to Roots Archival Survival Inventory', 'url': 'https://www.rtrfoundation.org/archdta1b.shtml', 'status': 'VERIFIED', 'holds': 'Town-by-town surviving books & exact fond/opis/delo or zespol/sygnatura'},
            {'name': 'JRI-Poland Legacy Search (6.1M+ index entries)', 'url': 'https://legacy.jri-poland.org/jriplfaq.htm', 'status': 'VERIFIED', 'holds': 'Index ONLY (use Legacy, not limited new test search) — pair with Szukaj w Archiwach / AGAD scans'},
            {'name': 'Gesher Galicia All Galicia DB & Cadastral Map Room', 'url': 'https://maps.geshergalicia.org/datamap/', 'status': 'VERIFIED', 'holds': '982k+ records + 1820s–1860s house-number cadastral overlays matching vital registers'},
            {'name': 'Yad Vashem & Arolsen Archives', 'url': 'https://www.yadvashem.org/remembrance/names-recovery-project/why-collect-names.html', 'status': 'VERIFIED', 'holds': '5M Shoah victim names & 17.5M+ Arolsen camp/DP records'},
        ],
    },
    'lithuania': {
        'jurisdiction_note': 'Historical Kovno, Vilna, and Suwałki provinces span modern Lithuania, Belarus, and Poland.',
        'surname_adoption_year': '1804 / 1835 / 1845 (Russian Pale edicts)',
        'primary_archives': [
            {'name': 'LitvakSIG All Lithuania Database (2.8M+ records)', 'url': 'https://www.litvaksig.org/', 'status': 'VERIFIED', 'holds': 'Revision lists, vital records, tax/voter lists, internal passports (1795–1940)'},
            {'name': 'Routes to Roots Inventory', 'url': 'https://www.rtrfoundation.org/archdta1b.shtml', 'status': 'VERIFIED', 'holds': 'Exact LVIA / Kaunas / Vilnius archive references'},
            {'name': 'Yad Vashem, Arolsen & JewishGen JOWBR / Yizkor Books', 'url': 'https://collections.arolsen-archives.org/en/search/', 'status': 'VERIFIED', 'holds': 'Holocaust fate, emigrant landsmanshaftn, and town necrologies'},
        ],
    },
}


def cmd_route(args):
    reg = args.region.lower()
    if reg not in ROUTES:
        raise SystemExit(f'Unknown region {reg}. Choose from: {", ".join(ROUTES.keys())}')
    out = dict(ROUTES[reg])
    out['region'] = reg
    if args.town:
        out['town'] = args.town
    if args.nationality:
        out['nationality_hint'] = args.nationality
        if reg == 'libya':
            nat = args.nationality.lower()
            if 'brit' in nat or 'uk' in nat or 'malt' in nat:
                out['priority_path'] = 'British passport/protégé -> Interned Italy (Jan 1942) -> Bergen-Belsen/Germany/Austria -> Search Arolsen Archives + CDEC + UK TNA FO 160/FO 1015 FIRST.'
            elif 'liby' in nat or 'ital' in nat:
                out['priority_path'] = 'Libyan/Italian status -> 1938 Racial Laws & 1942 Giado camp (Cyrenaica) -> Search CDEC + JDC Archives + Arolsen + NLI CAHJP URO BEG Reparation Files + Livorno/Antenati (if Grana merchant line).'
            elif 'fren' in nat or 'tunis' in nat:
                out['priority_path'] = 'French/Tunisian status -> Transported to Tunisia/Algeria -> Search French/Tunisian archives + AIU Paris + JDC Archives.'
    return out


def main():
    p = argparse.ArgumentParser(description='Jewish genealogy CLI (Austria, Romania, Libya & Holocaust-affected Europe)')
    sub = p.add_subparsers(dest='cmd', required=True)

    p1 = sub.add_parser('doew', help='Search Austria DÖW Victims Database JSON API')
    p1.add_argument('--lastname', default='')
    p1.add_argument('--firstname', default='')
    p1.add_argument('--birthplace', default='')
    p1.add_argument('--residence', default='')
    p1.add_argument('--phonetic', action='store_true')
    p1.add_argument('--limit', type=int, default=20)
    p1.add_argument('--output', required=True)

    p2 = sub.add_parser('cdec', help='Search Italy/Libya CDEC Digital Library')
    p2.add_argument('--query', required=True)
    p2.add_argument('--limit', type=int, default=15)
    p2.add_argument('--fetch-details', type=int, default=3, dest='fetch_details')
    p2.add_argument('--output', required=True)

    p3 = sub.add_parser('dm-soundex', help='Compute 6-digit multi-branch Daitch-Mokotoff Soundex codes')
    p3.add_argument('--surnames', required=True, help='Comma-separated surnames')
    p3.add_argument('--output', required=True)

    p4 = sub.add_parser('route-region', help='Route Austria/Romania/Libya/Poland-Galicia/Lithuania research')
    p4.add_argument('--region', required=True, choices=list(ROUTES.keys()))
    p4.add_argument('--town', default='')
    p4.add_argument('--nationality', default='')
    p4.add_argument('--output', required=True)

    args = p.parse_args()
    handlers = {'doew': cmd_doew, 'cdec': cmd_cdec, 'dm-soundex': cmd_dm_soundex, 'route-region': cmd_route}
    result = handlers[args.cmd](args)
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(f'Wrote {args.output} ({args.cmd})')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
# Copyright 2026 Jacob Cuthbertson (@ItsCuthulhu)
# Licensed under the Apache License, Version 2.0 (see LICENSE and NOTICE).
#
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""CLI client for Ulster-Scots, Northern Ireland & Scottish Genealogy:
- PRONI Will Calendars (apps.proni.gov.uk — survived the 1922 Four Courts fire)
- IGP-Web & FailteRomhat county parish/census/Griffith/Flaxgrower transcript scanner
  with automatic Scots/Ulster spelling-drift regex expansion.

Stdlib-only, cross-process file-locked 1 req/s rate limit, file-based JSON output.
"""

import argparse
import fcntl
import html as html_lib
import json
import os
import re
import sys
import time
from urllib import error as urllib_error
from urllib import parse as urllib_parse
from urllib import request as urllib_request

LOCK_FILE = '/tmp/ulster_scots_ratelimit.lock'
MIN_INTERVAL = 1.0

ULSTER_DRIFT_GROUPS = {
    'cuthbertson': r'cuth?bert\w*|cul[bv]ert\w*|cutherbert\w*|cudbert\w*|coulbert\w*',
    'fife': r'\bf[yi]ff?e?s?\b',
    'nicholl': r'\b(?:mc)?nick?l?e\w*|\b(?:mc)?nicholl?e?\w*|\bnicoll?s?\b',
    'read': r'\br[ei][ae]d\b',
    'corscaden': r'cor?sc?add?en\w*',
    'mcgrath': r'm[ac]*grath\w*',
    'crozier': r'cro[sz]ier\w*',
    'maxwell': r'maxwell\w*',
    'caldwell': r'caldwell\w*',
    'robb': r'\brobb?e?\b',
}


def rate_limited_open(req_or_url, timeout: int = 25, retries: int = 3):
    for attempt in range(retries):
        with open(LOCK_FILE, 'a+') as lf:
            fcntl.flock(lf, fcntl.LOCK_EX)
            lf.seek(0)
            raw = lf.read().strip()
            last_ts = float(raw) if raw else 0.0
            now = time.monotonic()
            if last_ts > now:
                last_ts = 0.0
            wait = MIN_INTERVAL - (now - last_ts)
            if wait > 0:
                time.sleep(wait)
            lf.seek(0)
            lf.truncate()
            lf.write(f'{time.monotonic():.6f}')
            lf.flush()
            fcntl.flock(lf, fcntl.LOCK_UN)

        if isinstance(req_or_url, str):
            req = urllib_request.Request(
                req_or_url,
                headers={'User-Agent': 'Mozilla/5.0 (compatible; UlsterScotsCLI/1.0)'},
            )
        else:
            req = req_or_url
        try:
            with urllib_request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode('utf-8', errors='replace')
        except urllib_error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < retries - 1:
                time.sleep(2 ** attempt)
                continue
            body = ''
            try:
                body = e.read().decode('utf-8', errors='replace')[:800]
            except OSError:
                body = str(e.reason)
            raise RuntimeError(f'HTTP {e.code}: {body}') from e
        except urllib_error.URLError as e:
            if attempt == retries - 1:
                raise RuntimeError(f'Connection error: {e}') from e
            time.sleep(2 ** attempt)


def strip_tags(s: str) -> str:
    return re.sub(r'\s+', ' ', html_lib.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


def scan_transcript_url(url: str, surname: str, townland: str, limit: int) -> dict:
    """Fetch an IGP-Web / FailteRomhat transcript page and match with Ulster spelling drift."""
    html = rate_limited_open(url)
    key = surname.strip().lower()
    pat = ULSTER_DRIFT_GROUPS.get(key, re.escape(surname.strip()))
    rx = re.compile(pat, re.I)
    tl_rx = re.compile(re.escape(townland.strip()), re.I) if townland.strip() else None

    # Convert table rows / line breaks into searchable lines
    text = re.sub(r'</tr>|</p>|<br\s*/?>', '\n', html, flags=re.I)
    text = html_lib.unescape(re.sub(r'<[^>]+>', ' ', text))

    hits = []
    for raw_ln in text.splitlines():
        ln = re.sub(r'\s+', ' ', raw_ln).strip()
        if len(ln) < 6:
            continue
        if rx.search(ln):
            if tl_rx and not tl_rx.search(ln):
                continue
            hits.append(ln[:300])
            if len(hits) >= limit:
                break

    return {
        'url': url,
        'surname': surname,
        'drift_regex': pat,
        'townland_filter': townland,
        'hit_count': len(hits),
        'hits': hits,
    }


def query_proni_wills(surname: str, forename: str, keywords: str, limit: int) -> dict:
    """Query PRONI Will Calendars ASP.NET WebForms search (apps.proni.gov.uk)."""
    url = 'https://apps.proni.gov.uk/WillsCalendar_IE/WillsSearch.aspx'
    opener = urllib_request.build_opener(urllib_request.HTTPCookieProcessor())
    req_get = urllib_request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with opener.open(req_get, timeout=25) as r:
        form_html = r.read().decode('utf-8', errors='replace')

    # Extract ASP.NET hidden state fields
    fields = {}
    for m in re.finditer(r'<input[^>]+type="hidden"[^>]*>', form_html, re.I):
        tag = m.group(0)
        nm = re.search(r'name="([^"]+)"', tag)
        vl = re.search(r'value="([^"]*)"', tag)
        if nm:
            fields[nm.group(1)] = html_lib.unescape(vl.group(1)) if vl else ''

    fields['ctl00$ContentPlaceHolder1$txtSurname'] = surname
    fields['ctl00$ContentPlaceHolder1$txtForename'] = forename
    fields['ctl00$ContentPlaceHolder1$txtAbstract'] = keywords
    fields['ctl00$ContentPlaceHolder1$grpMatch'] = 'rbMatchAll'
    fields['ctl00$ContentPlaceHolder1$btnSearch'] = 'Search'

    data = urllib_parse.urlencode(fields).encode('utf-8')
    req_post = urllib_request.Request(
        url,
        data=data,
        headers={
            'User-Agent': 'Mozilla/5.0',
            'Content-Type': 'application/x-www-form-urlencoded',
            'Referer': url,
        },
    )
    time.sleep(MIN_INTERVAL)
    with opener.open(req_post, timeout=30) as r:
        step1_html = r.read().decode('utf-8', errors='replace')

    m_next = re.search(r'(WillsSearchResults\.aspx[^"\']*)', step1_html, re.I)
    next_url = 'https://apps.proni.gov.uk/WillsCalendar_IE/' + (
        m_next.group(1) if m_next else 'WillsSearchResults.aspx'
    )
    time.sleep(MIN_INTERVAL)
    with opener.open(urllib_request.Request(next_url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30) as r:
        res_html = r.read().decode('utf-8', errors='replace')

    rows = []
    for tr in re.findall(r'<tr[^>]*>.*?</tr>', res_html, re.S):
        tds = [strip_tags(td) for td in re.findall(r'<td[^>]*>.*?</td>', tr, re.S)]
        if len(tds) >= 5 and any(surname.lower() in c.lower() for c in tds[:2]):
            rows.append({
                'surname': tds[0],
                'forename': tds[1],
                'date_of_death': tds[2],
                'date_of_grant': tds[3],
                'abstract': tds[4],
            })
            if len(rows) >= limit:
                break

    return {
        'archive': 'PRONI Will Calendars (Northern Ireland)',
        'search_url': url,
        'query': {'surname': surname, 'forename': forename, 'keywords': keywords},
        'count': len(rows),
        'results': rows,
    }


def write_output(data: dict, output_path: str):
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f'Success! Data written to: {output_path}')


def main():
    parser = argparse.ArgumentParser(description='Ulster-Scots, PRONI & Irish/Scottish Transcript CLI')
    sub = parser.add_subparsers(dest='command', required=True)

    p_igp = sub.add_parser('igp-scan', help='Scan an IGP-Web or FailteRomhat transcript with Ulster spelling drift')
    p_igp.add_argument('--url', required=True, help='Transcript page URL')
    p_igp.add_argument('--surname', required=True, help='Target surname (auto-expands known Ulster drift groups)')
    p_igp.add_argument('--townland', default='', help='Optional townland filter (e.g., Drumlongfield, Makenny)')
    p_igp.add_argument('--limit', type=int, required=True, help='Maximum matching lines to return')
    p_igp.add_argument('--output', required=True, help='Output JSON path')

    p_proni = sub.add_parser('proni-wills', help='Query PRONI Will Calendars (apps.proni.gov.uk)')
    p_proni.add_argument('--surname', required=True, help='Testator surname')
    p_proni.add_argument('--forename', default='', help='Optional forename')
    p_proni.add_argument('--keywords', default='', help='Optional townland/county/abstract keyword')
    p_proni.add_argument('--limit', type=int, required=True, help='Maximum results to return')
    p_proni.add_argument('--output', required=True, help='Output JSON path')

    args = parser.parse_args()
    try:
        if args.command == 'igp-scan':
            data = scan_transcript_url(args.url, args.surname, args.townland, args.limit)
        elif args.command == 'proni-wills':
            data = query_proni_wills(args.surname, args.forename, args.keywords, args.limit)
        else:
            sys.exit(1)
        write_output(data, args.output)
    except Exception as e:
        print(f'Error: {e}', file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()

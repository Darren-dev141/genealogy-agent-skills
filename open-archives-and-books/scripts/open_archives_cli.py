#!/usr/bin/env python3
# Copyright 2026 Jacob Cuthbertson (@ItsCuthulhu)
# Licensed under the Apache License, Version 2.0 (see LICENSE and NOTICE).
#
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""CLI client for open European & Full-Text Book/Microfilm Archives:
- OpenArchieven.nl JSON API (260M+ Dutch, Belgian & Rhineland-border DTB/civil records)
- Internet Archive Full-Text Inside-Book OCR Search (40M+ digitized books, histories, directories)

Stdlib-only, cross-process file-locked 1 req/s rate limit, file-based JSON output.
"""

import argparse
import fcntl
import json
import os
import sys
import time
from urllib import error as urllib_error
from urllib import parse as urllib_parse
from urllib import request as urllib_request

LOCK_FILE = '/tmp/open_archives_books_ratelimit.lock'
MIN_INTERVAL = 1.0


class RateLimitError(Exception):
    """Raised on HTTP 429."""


def rate_limited_get_json(url: str, timeout: int = 25, retries: int = 3) -> dict:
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

        req = urllib_request.Request(
            url,
            headers={
                'User-Agent': 'Mozilla/5.0 (compatible; GenealogyOpenArchivesCLI/1.0)',
                'Accept': 'application/json',
            },
        )
        try:
            with urllib_request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode('utf-8', errors='replace'))
        except urllib_error.HTTPError as e:
            if e.code == 429 and attempt < retries - 1:
                time.sleep(2 ** attempt)
                continue
            if e.code >= 500 and attempt < retries - 1:
                time.sleep(2 ** attempt)
                continue
            body = ''
            try:
                body = e.read().decode('utf-8', errors='replace')[:800]
            except OSError:
                body = str(e.reason)
            if e.code == 429:
                raise RateLimitError(f'HTTP 429 from {url}: {body}') from e
            raise RuntimeError(f'HTTP {e.code} from {url}: {body}') from e
        except urllib_error.URLError as e:
            if attempt == retries - 1:
                raise RuntimeError(f'Connection error on {url}: {e}') from e
            time.sleep(2 ** attempt)


def search_openarch(name: str, place: str, eventtype: str, limit: int) -> dict:
    """Query OpenArchieven.nl (api.openarch.nl/1.0/records/search.json)."""
    params = {'name': name, 'number_show': str(min(max(limit, 1), 100))}
    if place:
        params['eventplace'] = place
    if eventtype:
        params['eventtype'] = eventtype
    url = 'https://api.openarch.nl/1.0/records/search.json?' + urllib_parse.urlencode(params)
    raw = rate_limited_get_json(url)
    resp = raw.get('response', {})
    docs = []
    for d in (resp.get('docs') or [])[:limit]:
        docs.append({
            'personname': d.get('personname'),
            'eventtype': d.get('eventtype'),
            'eventdate': d.get('eventdate'),
            'eventplace': d.get('eventplace'),
            'archive': d.get('archive'),
            'sourcetype': d.get('sourcetype'),
            'url': d.get('url'),
        })
    return {
        'archive': 'OpenArchieven.nl (Dutch / Belgian / Rhineland DTB & Civil)',
        'query_url': url,
        'number_found': resp.get('number_found', len(docs)),
        'returned': len(docs),
        'records': docs,
    }


def search_ia_fulltext(query: str, limit: int) -> dict:
    """Query Internet Archive Full-Text Inside-Book OCR Search API."""
    params = {
        'service_backend': 'fts',
        'hits_per_page': str(min(max(limit, 5), 50)),
        'user_query': query,
    }
    url = 'https://archive.org/services/search/beta/page_production/?' + urllib_parse.urlencode(params)
    raw = rate_limited_get_json(url)
    hits_box = raw.get('response', {}).get('body', {}).get('hits', {})
    hits = []
    for h in (hits_box.get('hits') or [])[:limit]:
        fields = h.get('fields') or {}
        ident = fields.get('identifier') or h.get('id', '')
        hits.append({
            'identifier': ident,
            'title': fields.get('title'),
            'creator': fields.get('creator'),
            'date': fields.get('date') or fields.get('year'),
            'url': f'https://archive.org/details/{ident}' if ident else '',
            'snippets': (h.get('highlight') or {}).get('text', [])[:3],
        })
    return {
        'archive': 'Internet Archive Full-Text Inside-Book OCR Search',
        'query_url': url,
        'query': query,
        'total_hits': hits_box.get('total', len(hits)),
        'returned': len(hits),
        'results': hits,
    }


def write_output(data: dict, output_path: str):
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f'Success! Data written to: {output_path}')


def main():
    parser = argparse.ArgumentParser(description='OpenArchieven.nl & Internet Archive Full-Text Genealogy CLI')
    sub = parser.add_subparsers(dest='command', required=True)

    p_oa = sub.add_parser('openarch', help='Search OpenArchieven.nl (260M+ Dutch/Belgian/Rhineland records)')
    p_oa.add_argument('--name', required=True, help='Person name or surname (keep town separate in --place!)')
    p_oa.add_argument('--place', default='', help='Optional town/place filter (e.g., Hoek, Meeden, Dinteloord)')
    p_oa.add_argument('--eventtype', default='', help='Optional Dutch event type (Doop, Trouwen, Begraven, Geboorte, Overlijden)')
    p_oa.add_argument('--limit', type=int, required=True, help='Maximum records to return')
    p_oa.add_argument('--output', required=True, help='Output JSON path')

    p_ia = sub.add_parser('ia-fulltext', help='Full-text inside-book OCR search across 40M+ Internet Archive books & histories')
    p_ia.add_argument('--query', required=True, help='Boolean/phrase query (e.g., \'"Drumlongfield" Cuthbertson\')')
    p_ia.add_argument('--limit', type=int, required=True, help='Maximum book hits to return')
    p_ia.add_argument('--output', required=True, help='Output JSON path')

    args = parser.parse_args()
    try:
        if args.command == 'openarch':
            data = search_openarch(args.name, args.place, args.eventtype, args.limit)
        elif args.command == 'ia-fulltext':
            data = search_ia_fulltext(args.query, args.limit)
        else:
            sys.exit(1)
        write_output(data, args.output)
    except Exception as e:
        print(f'Error: {e}', file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()

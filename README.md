# Genealogy Agent Skills

A suite of six open-source, evidence-first AI agent skills and stdlib-only Python CLIs for **Genealogical Proof Standard (GPS)** multi-archive family-history research — originally built, live-tested, and battle-hardened during a deep multi-country archival investigation across the United States, Northern Ireland, Scotland, England, Southern Italy, the Netherlands, Germany, and France.

Every tool is **100% stdlib-only Python 3.10+** (runnable directly via `uv run`), enforces polite cross-process file-locked rate limiting (`1 req/s`), writes structured JSON output to disk, and strictly refuses to bypass CAPTCHAs, paywalls, or bot gates.

---

## Skills Included

| Skill | Purpose | Bundled CLI / Live Archives |
| --- | --- | --- |
| [`genealogy-gps-research`](./genealogy-gps-research/SKILL.md) | End-to-end GPS research protocol: `A / B / C / D` probability grading, multi-record-class escalation, low-cost subagent fan-out, notable ancestor deed verification, and living-privacy & anti-hallucination guardrails. | Protocol & checklists |
| [`surname-reverse-engineering`](./surname-reverse-engineering/SKILL.md) | Reverse-engineers Americanized, Ellis-Island, census-garbled, and pre-modern regional-dialect surnames (Italian/Neapolitan/Sicilian, Scots/Ulster-Scots, German/Palatine, French Huguenot, Dutch, Ashkenazi) into boolean/regex queries and archive routing. | [`surname_variants.py`](./surname-reverse-engineering/scripts/surname_variants.py) |
| [`italian-state-archives-genealogy`](./italian-state-archives-genealogy/SKILL.md) | Queries open Southern Italian State Archive military rolls (*Liste di Leva*, *Ruoli Matricolari*), runs **Cognomix multi-surname commune micro-geolocation** (onomastic triangulation), and guides pre-1861 dialect/boundary analysis & `ItalianParishRecords.org` Drive scans. | [`italian_archives_cli.py`](./italian-state-archives-genealogy/scripts/italian_archives_cli.py) (`salerno`, `cosenza`, `messina`, `surname-triangulate`) |
| [`us-vital-census-bridge`](./us-vital-census-bridge/SKILL.md) | Exhausts US primary archives before jumping overseas: queries live **NARA 1950 U.S. Census JSON/IIIF API**, performs $O(\log N)$ **binary-search OCR** over scanned alphabetical state vital-index PDFs (e.g. PA PHMC Birth/Death indices), and runs the Emigrant-Sibling Bridge protocol. | [`us_vital_census_cli.py`](./us-vital-census-bridge/scripts/us_vital_census_cli.py) (`nara-1950`, `pdf-bsearch`) |
| [`ulster-scots-genealogy`](./ulster-scots-genealogy/SKILL.md) | Bridges the 1922 Dublin Four Courts fire across Ulster & Lowland Scotland via live **PRONI Will Calendars**, **Registry of Deeds Ireland (1708–1929 fire survivor!)**, **HistoricGraves.com** headstone inscriptions, **IGP-Web / FailteRomhat** spelling-drift scanning, and Scottish Commissariot Testament analysis. | [`ulster_scots_cli.py`](./ulster-scots-genealogy/scripts/ulster_scots_cli.py) (`proni-wills`, `irish-deeds`, `historic-graves`, `igp-scan`) |
| [`open-archives-and-books`](./open-archives-and-books/SKILL.md) | Queries unconventional wide-open APIs (**OpenArchieven.nl** 260M+ Dutch/Belgian/Rhineland records, **Official London/Edinburgh/Belfast Gazette** 1665–present statutory probate/military notices, **Internet Archive Full-Text Inside-Book & Reverse Street-Address OCR**, **Europeana**, and **Wikidata SPARQL**) plus **15 unconventional brick-wall discovery playbooks**. | [`open_archives_cli.py`](./open-archives-and-books/scripts/open_archives_cli.py) (`openarch`, `uk-gazette`, `ia-fulltext`, `ia-address`, `europeana`, `wikidata`) |

---

## Quick Start

Install [`uv`](https://docs.astral.sh/uv/) (optional: `tesseract-ocr` + `poppler-utils` only if using `pdf-bsearch` on scanned state vital-index PDFs), then run any CLI directly:

```bash
# 1. Generate regional-dialect surname variants & regexes
uv run surname-reverse-engineering/scripts/surname_variants.py \
  --surname "Cuthbertson" --origin ulster_scots --output /tmp/cuthbertson_variants.json

# 2. Query Salerno Liste di Leva (Campania) or triangulate Italian surnames to a village
uv run italian-state-archives-genealogy/scripts/italian_archives_cli.py salerno \
  --surname "Napoletano" --comune "Eboli" --limit 25 --output /tmp/salerno_eboli.json
uv run italian-state-archives-genealogy/scripts/italian_archives_cli.py surname-triangulate \
  --surnames "Calderaro,Randazzo" --region SICILIA --province MESSINA --limit 15 --output /tmp/triangulate.json

# 3. Query Official Belfast / Edinburgh / London Gazette probate & military notices (1665-present)
uv run open-archives-and-books/scripts/open_archives_cli.py uk-gazette \
  --query "Cuthbertson Fermanagh" --edition Belfast --limit 15 --output /tmp/gazette.json

# 4. Search Registry of Deeds Ireland (1708-1929 — survived the 1922 Dublin fire!)
uv run ulster-scots-genealogy/scripts/ulster_scots_cli.py irish-deeds \
  --surname "Cuthbertson" --start-year 1700 --end-year 1900 --limit 25 --output /tmp/irish_deeds.json

# 5. Reverse street-address OCR search across 40M+ Internet Archive books & directories
uv run open-archives-and-books/scripts/open_archives_cli.py ia-address \
  --number "5745" --street "Vine" --city "Philadelphia" --limit 10 --output /tmp/ia_vine.json

# 6. Binary-search a 400-page scanned alphabetical state death index PDF in ~9 OCR probes
uv run us-vital-census-bridge/scripts/us_vital_census_cli.py pdf-bsearch \
  --pdf /path/to/D-75_M-N-O.pdf --target "MATALUCCI JENNIE" --output /tmp/hit.json
```

---

## License & Attribution

Licensed under the **Apache License, Version 2.0** (see [`LICENSE`](./LICENSE) and [`NOTICE`](./NOTICE)).

You are free to use, modify, redistribute, and build upon these skills and scripts commercially or non-commercially — **provided you retain the copyright notice, license, and attribution to Jacob Cuthbertson (`@ItsCuthulhu`) as required by Apache-2.0 and `NOTICE`**.

# Genealogy Agent Skills

A suite of **ten** open-source, evidence-first AI agent skills and stdlib-only Python CLIs for **Genealogical Proof Standard (GPS)** multi-archive family-history research — battle-hardened across North America, Europe, North Africa, South Asia, and Southeast Asia.

Every tool is **100% stdlib-only Python 3.10+** (runnable directly via `uv run`), enforces polite cross-process file-locked rate limiting (`1 req/s`), writes structured JSON output to disk, separates **`VERIFIED`** from **`DOCUMENTED`** sources honestly, flags myths and dead/partial archives explicitly, and strictly refuses to bypass CAPTCHAs, paywalls, or bot gates.

---

## Skills Included (10)

| Skill | Purpose | Bundled CLI / Live Archives |
| --- | --- | --- |
| [`genealogy-gps-research`](./genealogy-gps-research/SKILL.md) | End-to-end GPS research protocol: `A / B / C / D` probability grading, multi-record-class escalation, low-cost subagent fan-out, notable ancestor deed verification, and living-privacy & anti-hallucination guardrails. | Protocol & checklists |
| [`surname-reverse-engineering`](./surname-reverse-engineering/SKILL.md) | Reverse-engineers Americanized, census-garbled, multi-alphabet, and pre-modern regional-dialect surnames (Italian/Neapolitan/Sicilian, Scots/Ulster-Scots, German/Palatine, French Huguenot, Dutch, Ashkenazi, Romanian/Bukovina, and Libyan Judeo-Arabic/Italian) into boolean/regex queries and archive routing. | [`surname_variants.py`](./surname-reverse-engineering/scripts/surname_variants.py) |
| [`immigrant-name-change-forensics`](./immigrant-name-change-forensics/SKILL.md) | Sequential forensic workflow for proving where & when an immigrant's name actually changed (replacing the Ellis Island myth): departure vs. arrival survival (Hamburg w/ 1915–19 gap, Bremen surviving runs, UK `BT 27`), post-1906 USCIS `C-Files` & Certificates of Arrival, manifest margin/Detained/BSI annotations, Stephen Morse One-Step, censuses/directories, signed WWI/WWII draft & SSA `SS-5`, county court petitions, and NARA `RG 85 Entry 26`. | [`name_change_cli.py`](./immigrant-name-change-forensics/scripts/name_change_cli.py) (`decode-manifest`, `timeline-audit`, `plan-search`) |
| [`jewish-holocaust-and-diaspora-genealogy`](./jewish-holocaust-and-diaspora-genealogy/SKILL.md) | Evidence-first Jewish genealogy for Holocaust-affected Europe (**Poland, Galicia, Lithuania, Pale of Settlement**) plus dedicated playbooks for **Austria** (DÖW, ANNO, Lehmann's, IKG Wien, 1938 *Vermögensanmeldungen*), **Romania** (4-jurisdiction border-jump: Old Kingdom, Bukovina, Transylvania, Bessarabia + 1942 *Tabele Bărbaților*), and **Libya** (1938–1951 Nationality-Determines-Archive matrix, CDEC, JDC, Giado/Bergen-Belsen, IRO DP warnings & Israeli moshav clustering). | [`jewish_archives_cli.py`](./jewish-holocaust-and-diaspora-genealogy/scripts/jewish_archives_cli.py) (`doew` live JSON, `cdec` live portal, `dm-soundex`, `route-region`) |
| [`indian-south-asian-genealogy`](./indian-south-asian-genealogy/SKILL.md) | Subgroup-routed genealogy across **India, Pakistan, Bangladesh & the Indentured Diaspora**: British India Office ecclesiastical (`IOR/N` via FIBIS/FamilySearch/Findmypast + BL cyber-attack warning), military (`IOR/L/MIL/14`), in-person & FamilySearch *panda bahi* ledgers, revenue *shajra nasab* pedigrees, Fiji (`60,965` NLA passes), Suriname (`34,000+` Nationaal Archief live API), Mauritius/Caribbean/Natal, 1947 Partition evacuee/RL-2 files, Goa/Pondicherry, and electoral rolls. | [`indian_archives_cli.py`](./indian-south-asian-genealogy/scripts/indian_archives_cli.py) (`fibis` live, `suriname` live JSON, `route-subgroup`) |
| [`thai-lineage-genealogy`](./thai-lineage-genealogy/SKILL.md) | Practical access-and-naming workflow for **Thai & Chinese-Thai lineages**: 1913 Surname Act & 1962 Person Name Act, district *amphoe/khet* civil & *tabien baan* (`Tor Ror 14/14-1/12`), exact Buddhist Era & pre-1941 April-1 / Rattanakosin Era conversions, cremation memorial volumes (*Wat Bowonniwet*, *Thammasat*, National Library), Chinese-Thai *sae* decoding & Teochew Cemetery/*zupu* bridges, National Archives, and Royal Gazette. | [`thai_genealogy_cli.py`](./thai-lineage-genealogy/scripts/thai_genealogy_cli.py) (`convert-date`, `analyze-surname`, `plan-district`) |
| [`italian-state-archives-genealogy`](./italian-state-archives-genealogy/SKILL.md) | Queries open Southern Italian State Archive military rolls (*Liste di Leva*, *Ruoli Matricolari*), runs **Cognomix multi-surname commune micro-geolocation** (onomastic triangulation), and guides pre-1861 dialect/boundary analysis & `ItalianParishRecords.org` Drive scans. | [`italian_archives_cli.py`](./italian-state-archives-genealogy/scripts/italian_archives_cli.py) (`salerno`, `cosenza`, `messina`, `surname-triangulate`) |
| [`us-vital-census-bridge`](./us-vital-census-bridge/SKILL.md) | Exhausts US primary archives before jumping overseas: queries live **NARA 1950 U.S. Census JSON/IIIF API**, performs $O(\log N)$ **binary-search OCR** over scanned alphabetical state vital-index PDFs (e.g. PA PHMC Birth/Death indices), and runs the Emigrant-Sibling Bridge protocol. | [`us_vital_census_cli.py`](./us-vital-census-bridge/scripts/us_vital_census_cli.py) (`nara-1950`, `pdf-bsearch`) |
| [`ulster-scots-genealogy`](./ulster-scots-genealogy/SKILL.md) | Bridges the 1922 Dublin Four Courts fire across Ulster & Lowland Scotland via live **PRONI Will Calendars**, **Registry of Deeds Ireland (1708–1929 fire survivor!)**, **HistoricGraves.com** headstone inscriptions, **IGP-Web / FailteRomhat** spelling-drift scanning, and Scottish Commissariot Testament analysis. | [`ulster_scots_cli.py`](./ulster-scots-genealogy/scripts/ulster_scots_cli.py) (`proni-wills`, `irish-deeds`, `historic-graves`, `igp-scan`) |
| [`open-archives-and-books`](./open-archives-and-books/SKILL.md) | Queries unconventional wide-open APIs (**OpenArchieven.nl** 260M+ Dutch/Belgian/Rhineland/Suriname records, **Official London/Edinburgh/Belfast Gazette** 1665–present statutory probate/military notices, **Internet Archive Full-Text Inside-Book & Reverse Street-Address OCR**, **Europeana**, and **Wikidata SPARQL**) plus **15 unconventional brick-wall discovery playbooks**. | [`open_archives_cli.py`](./open-archives-and-books/scripts/open_archives_cli.py) (`openarch`, `uk-gazette`, `ia-fulltext`, `ia-address`, `europeana`, `wikidata`) |

---

## Quick Start

Install [`uv`](https://docs.astral.sh/uv/) (optional: `tesseract-ocr` + `poppler-utils` only if using `pdf-bsearch` on scanned state vital-index PDFs), then run any CLI directly:

```bash
# 1. Live query of Austria's DÖW Shoah/Gestapo Victims JSON API (also catches Galicia/Bukovina/Romania birthplaces)
uv run jewish-holocaust-and-diaspora-genealogy/scripts/jewish_archives_cli.py doew \
  --lastname "Goldstein" --birthplace "Wien" --limit 10 --output /tmp/doew.json

# 2. Live query of Italy's CDEC Digital Library (Italian & Libyan Jews — Tripoli/Benghazi/Giado/Bergen-Belsen)
uv run jewish-holocaust-and-diaspora-genealogy/scripts/jewish_archives_cli.py cdec \
  --query "Labi" --fetch-details 3 --limit 10 --output /tmp/cdec_labi.json

# 3. Official 6-digit multi-branch Daitch-Mokotoff Soundex
uv run jewish-holocaust-and-diaspora-genealogy/scripts/jewish_archives_cli.py dm-soundex \
  --surnames "Kohnovalsky,Chaimovici,Halfon" --output /tmp/dm.json

# 4. Live FIBIS (2M+ British India Office) & Nationaal Archief Suriname Hindostani (1873–1916) queries
uv run indian-south-asian-genealogy/scripts/indian_archives_cli.py fibis \
  --surname "Pennell" --output /tmp/fibis.json
uv run indian-south-asian-genealogy/scripts/indian_archives_cli.py suriname \
  --name "Narain" --limit 15 --output /tmp/suriname.json

# 5. Exact Thai Buddhist Era (with pre-1941 April-1 shift!) & Chinese-Thai sae analysis
uv run thai-lineage-genealogy/scripts/thai_genealogy_cli.py convert-date \
  --era BE --year 2473 --month 2 --output /tmp/thai_date.json

# 6. Decode manifest annotations, check departure-list survival (Bremen/Hamburg/BT 27) & audit name-change windows
uv run immigrant-name-change-forensics/scripts/name_change_cli.py decode-manifest \
  --port Bremen --year 1903 --marks "X,SI,C/A" --output /tmp/manifest.json

# 7. Query Salerno Liste di Leva, Italian surname triangulation, Belfast Gazette, Irish Deeds & IA reverse address
uv run italian-state-archives-genealogy/scripts/italian_archives_cli.py surname-triangulate \
  --surnames "Calderaro,Randazzo" --region SICILIA --province MESSINA --limit 15 --output /tmp/triangulate.json
uv run open-archives-and-books/scripts/open_archives_cli.py uk-gazette \
  --query "Cuthbertson Fermanagh" --edition Belfast --limit 15 --output /tmp/gazette.json
uv run ulster-scots-genealogy/scripts/ulster_scots_cli.py irish-deeds \
  --surname "Cuthbertson" --start-year 1700 --end-year 1900 --limit 25 --output /tmp/irish_deeds.json
```

---

## License & Attribution

Licensed under the **Apache License, Version 2.0** (see [`LICENSE`](./LICENSE) and [`NOTICE`](./NOTICE)).

You are free to use, modify, redistribute, and build upon these skills and scripts commercially or non-commercially — **provided you retain the copyright notice, license, and attribution to Jacob Cuthbertson (`@ItsCuthulhu`) as required by Apache-2.0 and `NOTICE`**.

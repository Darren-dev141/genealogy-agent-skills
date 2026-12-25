---
name: open-archives-and-books
description: >-
  Queries wide-open non-standard genealogy APIs to break hard brick walls:
  OpenArchieven.nl (260M+ Dutch, Belgian, and Rhineland-border DTB baptisms,
  marriages, and burials back to the 1500s) and Internet Archive's Full-Text
  Inside-Book OCR Search (40M+ digitized county histories, statutes, land
  returns, city directories, and copyright cards). Also documents 10 creative
  brick-wall discovery strategies (FAN-club/same-block neighbors, reverse
  street-address searches, ship-manifest INS stamp decoding, Soundex microfilm
  binary search, cemetery burial-lot cards, and Y-DNA/Leeds clustering).
---

# Open European Archives, Full-Text Books & Brick-Wall Discovery

## Overview
When standard vital indexes stall, breakthroughs come from **unconventional
open APIs and indirect record classes**:
1. **OpenArchieven.nl (`api.openarch.nl`)** — instant JSON search over 260M+
   Dutch, Flemish/Belgian, and Lower-Rhineland DTB (*Doop / Trouwen / Begraven*)
   and civil records back to the late 1500s.
2. **Internet Archive Full-Text OCR (`service_backend=fts`)** — searches *inside*
   40M+ digitized county histories, parliamentary land returns, parish books,
   and directories (uncovering statutory boundary shifts like 6 & 7 William IV
   cap. 84, rare surname mentions, and historical biographical notes).

## Dependencies
- `uv` (to run `scripts/open_archives_cli.py`)
- Pair with `surname-reverse-engineering` and `us-vital-census-bridge`.

## Quick Start
```bash
# 1. Query OpenArchieven.nl (ALWAYS pass town via --place, never inside --name!)
uv run scripts/open_archives_cli.py openarch \
  --name "Keukelaere" --place "Hoek" --limit 10 --output /tmp/openarch_hoek.json

# 2. Full-text inside-book OCR search across 40M+ Internet Archive volumes
uv run scripts/open_archives_cli.py ia-fulltext \
  --query '"Drumlongfield" Cuthbertson' --limit 10 --output /tmp/ia_drumlongfield.json
```

## Utility Scripts

### `openarch` — Live OpenArchieven.nl API
Searches Dutch provincial archives (*Zeeuws Archief*, *Groninger Archieven*,
*Stadsarchief Amsterdam*, *BHIC*, *Gelders Archief*, etc.). Always pass
`--place` separately from `--name` so exact town filtering succeeds (e.g.,
`--name "Keukelaere" --place "Hoek"` returns 1608 *Zeeuws Archief* baptisms!).

### `ia-fulltext` — Internet Archive Inside-Book Full-Text OCR Search
Searches OCR text inside digitized books, statutory land acts, directories,
newspapers, and copyright registrations — returning exact book `identifier`,
direct `archive.org/details/<id>` URL, and highlighted text snippets.

## Ten Unconventional Brick-Wall Discovery Playbooks
1. **FAN-Club / Same-Block Neighbors:** Trace next-door neighbors, boarders,
   ship-manifest line neighbors, and wedding witnesses — chain migration put
   neighbors from the exact same European village on the exact same city block.
2. **Microfilm Roll $O(\log N)$ Binary Search:** Jump across digitized NARA
   1900–1920 Soundex or city directory rolls on `archive.org` when no web index
   exists.
3. **Reverse Street-Address & Employer Searches:** Street numbers and factory
   names don't suffer surname garbling in digitized newspapers.
4. **Ship-Manifest Margin Stamp Decoding (`District-File-Form505-Date`):**
   Handwritten 1930s–1940s INS lookup codes point straight to federal
   naturalization or USCIS Alien Registration (`C-File` / `A-File`) records.
5. **Social Security NUMIDENT (SS-5):** Applications filed by immigrants or
   younger siblings list both parents' full names (including mother's maiden
   name) and exact birth town.
6. **1942 WWII "Old Man's Draft" (born 1877–1897) & Pre-1925 US Passports:**
   Explicitly ask for exact birth village/province, employer, and next-of-kin
   (with photographs on pre-1925 passports).
7. **Cemetery Burial-Lot Owner Cards:** One query for a single grave reveals
   every family member and married daughter buried in the same family plot.
8. **Valuation Revision Strike-Throughs & Intestate/Orphans' Court Heirs:**
   Land-occupancy transfers prove succession even when no will was ever written.
9. **Open Institutional APIs:** Combine OpenArchieven.nl, Internet Archive FTS,
   PRONI Will Calendars, Salerno/Cosenza/Messina State Archives, and NARA 1950.
10. **One-Place Townland Reconstruction + Genetic Genealogy (Y-DNA / Leeds):**
    Reconstruct every family in a small townland or village and pair with
    Big-Y / autosomal shared-match clustering where 1700s records burned.

## Rate Limiting
Cross-process file-locked `1 req/s` polite ceiling (`/tmp/open_archives_books_ratelimit.lock`).

## Common Mistakes
1. **Putting the town inside `--name` on OpenArchieven.nl:** Always split `--name` and `--place` (`eventplace`), or OpenArchieven returns 0 results.
2. **Using `archive.org/advancedsearch.php` expecting inside-book OCR hits:** `advancedsearch.php` searches metadata only; use `ia-fulltext` (`service_backend=fts`) to search inside page text.
3. **Assuming a book snippet belongs to your ancestor without checking dates and location:** Always verify ages, towns, and dates against primary vital records.

---
name: ulster-scots-genealogy
description: >-
  Bridges the 1922 Dublin Four Courts fire and pre-1864 Irish record gap across
  Counties Fermanagh, Donegal, Tyrone, and Lowland Scotland. Queries live PRONI
  Will Calendars (apps.proni.gov.uk), scans IGP-Web and FailteRomhat county
  church/burial/Griffith/Flaxgrower transcripts with automatic Ulster-Scots
  spelling-drift regexes (Cuthbertson/Culbertson/Culvertson/Cutherbertson,
  Fife/Fyffe, Nickle/Nicholl/McNicholl), and guides Scottish Commissariot
  Testament (SRS) & 1608-1796 Ulster Plantation migration analysis while
  strictly separating regional surname history from unproven parent links.
---

# Ulster-Scots, PRONI & Scottish Archival Bridge

## Overview
Because the 1922 Four Courts fire destroyed most 19th-century Irish censuses
and pre-1858 probate originals, Ulster-Scots genealogy relies on **surviving
parallel record classes**: PRONI Will Calendars & Will Books (`1858–1965`),
PRONI Valuation Revision Books (`VAL/12/B`), local Church of Ireland &
Presbyterian transcripts (`IGP-Web`), Tithe Applotments (`1823–1837`),
Griffith's Valuation (`1848–1864`), the `1796` Flax Growers List, `1663–1666`
Hearth Money Rolls, `1630–1631` Ulster Muster Rolls, and Scottish Commissariot
Testaments (`CC9/7` Glasgow, Edinburgh, Ayr, Dumfries, Lauder).

## Dependencies
- `uv` (to run `scripts/ulster_scots_cli.py`)
- `surname-reverse-engineering` (for full spelling-drift variants)
- `us-vital-census-bridge` (for tracing emigrant siblings in PA/Ontario/Australia)

## Quick Start
```bash
# 1. Query PRONI Will Calendars (live ASP.NET WebForms search)
uv run scripts/ulster_scots_cli.py proni-wills \
  --surname "Fyfe" --keywords "Fermanagh" --limit 25 --output /tmp/proni_fyfe.json

# 2. Scan an IGP-Web parish or census page with automatic spelling-drift matching
uv run scripts/ulster_scots_cli.py igp-scan \
  --url "https://www.igp-web.com/IGPArchives/ire/fermanagh/churches/tubrid-bur-old.html" \
  --surname "Cuthbertson" --limit 50 --output /tmp/tubrid_burials.json
```

## Utility Scripts

### `proni-wills` — Live PRONI Will Calendars (`apps.proni.gov.uk`)
Submits ASP.NET ViewState-authenticated searches against PRONI's open Will
Calendar index and captures testator, death date, grant date, townland, and
calendar abstract (pointing directly to digitized PRONI Will Book scans).

### `igp-scan` — Spelling-Drift Transcript Scanner (`igp-web.com`, `failteromhat.com`)
Automatically expands Ulster-Scots drift families — e.g., searching
`Cuthbertson` automatically matches `Cuthbertson`, `Culbertson`, `Culvertson`,
`Cutherbertson`, `Cudbertson`, and `Coulbert` — preventing misses like the
1901 Fermanagh census where all 13 county entries were spelled `Cutherbertson`!

## Four-Stage Ulster-Scots Research Workflow
1. **Lock the Exact Townland (Not Just County):** In Ireland, a townland
   (e.g., *Drumlongfield*, *Grouse Lodge*, *Makenny*, *Glenagarran*, *Corlave*,
   *Tievemore*) is the primary identifier. Cross-reference parish registers,
   witnesses, and `VAL/12/B` land-occupancy changes on the exact same townland.
2. **Exploit Reciprocal Witnesses & Rare Middle Names:** Parallel middle names
   in the same year and townland (e.g., `1856 John Caldwell Cuthbertson` + `1856
   John Caldwell Knox` + `1859 Caldwell Hamilton` beside `Mary Anne Caldwell` of
   Drumlongfield) uncover hidden maternal links (`Grade C` clues).
3. **Trace Pre-1800 Surname Geography Honestly:** Map Scottish Lowland surname
   clusters (e.g., North Ayrshire/Renfrewshire/East Lothian Commissariot
   testaments) → 1608–1631 Plantation/Muster → 1641 Depositions → 1663–66 Hearth
   Money → 1796 Flax Growers, **always labeling regional context separately from
   direct father-to-son pedigree links** unless a specific document crosses the
   c. 1665–1790 gap.
4. **Never Bypass Bot-Gated Sites:** If `irishgenealogy.ie` returns Cloudflare
   403 or `census.nationalarchives.ie` times out, pivot cleanly to PRONI,
   IGP-Web, FailteRomhat, and North American emigrant-sibling records.

## Rate Limiting
Cross-process file-locked `1 req/s` polite ceiling (`/tmp/ulster_scots_ratelimit.lock`).

## Common Mistakes
1. **Searching only `Cuthbertson` in 1901 Fermanagh or 1879–1890 civil births:** One couple's 6 children can span `Culvertson`, `Culbertson`, `Cuthbertson`, and `Cutherbertson` in a single decade.
2. **Misreading a sibling wedding witness as a parent:** Always verify witness ages and reciprocal weddings before treating a witness as mother or father.
3. **Treating surname origin as proven descent:** Scottish Commissariot testaments prove *where* a surname clustered before the Plantation, not a direct grandfather link without bridging parish/estate records.

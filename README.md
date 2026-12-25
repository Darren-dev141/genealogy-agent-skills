# Genealogy Agent Skills

**Author:** Jacob Cuthbertson ([@ItsCuthulhu](https://x.com/ItsCuthulhu) · [GitHub](https://github.com/ItIsCuthNotCup))  
**License:** Apache License 2.0 (with required attribution via [`NOTICE`](./NOTICE))

A suite of battle-tested AI agent skills and stdlib-only Python CLIs built for deep, primary-source genealogy across the United States, Ireland/Northern Ireland, Scotland, Southern Italy, and Continental Europe.

These skills encode the strategies behind tracing families across 15–20 generations without hallucinating links or assuming European records were lost:

1. **Reverse-engineer Americanized & Ellis-Island names** (`Napoletano ↔ Neapolitan ↔ Nofalitany`, `Francia ↔ Franco ↔ Fuonica`, `Trapani ↔ Trappen ↔ Traffan`, `Cuthbertson ↔ Culbertson ↔ Culvertson ↔ Cutherbertson`).
2. **Route surname origins to the exact archives that survive** (Scottish Commissariot Testaments, Ulster PRONI Will Books & Hearth Money, pre-1861 Southern Italian *Liste di Leva* & renamed comuni).
3. **Exhaust home-country records and emigrant siblings first** (official NARA 1950 Census JSON API + high-res IIIF scans, and $O(\log N)$ binary-search OCR on scanned state vital-index PDFs).
4. **Grade every link honestly (`A / B / C / D`)** so plausible leads stay preserved without contaminating proven branches.
5. **Fan out cheap subagents (`flash` / `flash_lite`)** for keyword scanning and document reading while reserving frontier reasoning for cross-record synthesis.
6. **Hunt notable historical ancestor deeds** backed strictly by primary charters, petitions, ships, courts, and military records.

---

## Included Skills

| Skill | What It Does | Bundled CLI |
|---|---|---|
| [`genealogy-gps-research`](./genealogy-gps-research/SKILL.md) | Master GPS orchestration protocol: `A/B/C/D` probability grading, multi-record-class escalation, cheap subagent wave fan-out, notable ancestor deed verification, and living-privacy guardrails | Protocol / orchestrator |
| [`surname-reverse-engineering`](./surname-reverse-engineering/SKILL.md) | Reconstructs Americanized, Ellis-Island, census-garbled, and regional-dialect surname variants (Italian, Scots/Ulster, German, French Huguenot, Dutch, Jewish) and routes to surviving archives | `scripts/surname_variants.py` |
| [`italian-state-archives-genealogy`](./italian-state-archives-genealogy/SKILL.md) | Queries open Southern Italian State Archives (**Salerno *Liste di Leva*** `assa.cultura.gov.it`, **Cosenza *PosterCosenza*** `postercosenza.cultura.gov.it`, **Messina *Distretto Militare*** `asmessina.cultura.gov.it`) + handles pre-1861 dialect & renamed comuni | `scripts/italian_archives_cli.py` |
| [`us-vital-census-bridge`](./us-vital-census-bridge/SKILL.md) | Queries the official **NARA 1950 U.S. Census JSON API** + downloads high-res IIIF schedules, performs **$O(\log N)$ binary-search OCR** on scanned alphabetical state vital-index PDFs (e.g., PA PHMC 1906–1975), and runs the Emigrant-Sibling Bridge protocol | `scripts/us_vital_census_cli.py` |
| [`ulster-scots-genealogy`](./ulster-scots-genealogy/SKILL.md) | Queries live **PRONI Will Calendars** (`apps.proni.gov.uk`), scans **IGP-Web / FailteRomhat** county parish, census, Griffith's & Flaxgrower transcripts with automatic Ulster spelling-drift regexes, and guides Scottish Lowland → Ulster Plantation analysis | `scripts/ulster_scots_cli.py` |
| [`open-archives-and-books`](./open-archives-and-books/SKILL.md) | Queries live **OpenArchieven.nl** (260M+ Dutch/Belgian/Rhineland DTB records) & **Internet Archive Full-Text Inside-Book OCR** (40M+ books/directories/histories), plus 10 brick-wall discovery playbooks | `scripts/open_archives_cli.py` |

---

## Quick Start

All CLI tools use Python 3.10+ standard library only (no `pip install` needed; `poppler-utils` and `tesseract` optional for scanned PDF binary search) and enforce polite cross-process file-locked rate limits (`1 req/s`).

```bash
# 1. Generate Americanized / dialect surname variants
uv run surname-reverse-engineering/scripts/surname_variants.py variants \
  --surname "Napoletano" --origin italian --output /tmp/variants.json

# 2. Search official NARA 1950 U.S. Census API
uv run us-vital-census-bridge/scripts/us_vital_census_cli.py census1950 \
  --state PA --county Philadelphia --name "Neapolitan" --limit 10 \
  --output /tmp/c1950.json

# 3. O(log N) binary-search a 400-page scanned state vital-index PDF
uv run us-vital-census-bridge/scripts/us_vital_census_cli.py pdf-bsearch \
  --pdf /path/to/D-75_M-N-O.pdf --surname "MATALUCCI" --window 2 \
  --output /tmp/pa_death_hits.json

# 4. Query live PRONI Will Calendars (Northern Ireland)
uv run ulster-scots-genealogy/scripts/ulster_scots_cli.py proni-wills \
  --surname "Fyfe" --keywords "Fermanagh" --limit 10 \
  --output /tmp/proni_fyfe.json

# 5. Query live Southern Italian State Archives (Salerno / Cosenza / Messina)
uv run italian-state-archives-genealogy/scripts/italian_archives_cli.py cosenza \
  --surname "Di Leo" --comune "Nocara" --limit 25 \
  --output /tmp/cosenza_nocara.json
```

---

## Installing in AI Agent Tools

Copy the skill folders (`genealogy-gps-research/`, `surname-reverse-engineering/`, `italian-state-archives-genealogy/`, `us-vital-census-bridge/`, `ulster-scots-genealogy/`) into your agent's skills directory:

- **Antigravity:** `~/.gemini/config/skills/` (global) or `.agents/skills/` (project)
- **Claude Code:** `~/.claude/skills/` (global) or `.claude/skills/` (project)
- **Codex:** `~/.agents/skills/` (global) or `.agents/skills/` (project)
- **Gemini CLI:** `~/.gemini/skills/` (global) or `.gemini/skills/` (project)

---

## License & Attribution

Licensed under the **Apache License, Version 2.0** — you may freely use, modify, redistribute, and build upon these skills for personal or commercial use, provided you include a copy of [`LICENSE`](./LICENSE) and retain the attribution notice in [`NOTICE`](./NOTICE) crediting **Jacob Cuthbertson ([@ItsCuthulhu](https://x.com/ItsCuthulhu))**.

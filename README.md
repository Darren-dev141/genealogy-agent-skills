# Genealogy Agent Skills

A suite of **seventeen** open-source, evidence-first AI agent skills and stdlib-only Python CLIs for **Genealogical Proof Standard (GPS)** multi-archive family-history research, **verifiable interactive Ahnentafel tree publishing**, and **ethical, trauma-informed family reunification** — built for families everywhere whose records were broken by genocide, slavery, forced child removal, war, partition, dictatorship, border shifts, or mass migration.

Every CLI tool is **100% stdlib-only Python 3.10+** (runnable directly via `uv run`), enforces polite cross-process file-locked rate limiting (`1 req/s`), outputs structured JSON/HTML/GEDCOM to disk, separates **`VERIFIED`** from **`DOCUMENTED`** sources honestly, embeds strict **Myth, Tribal Sovereignty, Prompt-Injection & Living-Privacy Firewalls**, and strictly refuses to bypass CAPTCHAs, paywalls, or logins.

---

## Skills Included (17)

### Global Methodology, Tree Publishing, Name Forensics & Family Reunification
| Skill | Purpose | Bundled CLI / Live Archives |
| --- | --- | --- |
| [`genealogy-gps-research`](./genealogy-gps-research/SKILL.md) | End-to-end GPS research protocol: **oldest-living-relative interview first**, `A / B / C / D` probability grading, **FamilySearch tactical exact/wildcard/positive-control & duplicate-profile search**, paleography (`7br–Xbr`) & table-OCR scan verification, multi-record-class escalation, low-cost subagent fan-out, notable ancestor deed verification, and living-privacy & prompt-injection guardrails. | Protocol & checklists |
| [`interactive-family-tree-builder`](./interactive-family-tree-builder/SKILL.md) | Builds single-file, living-redacted, **surname-colored Ahnentafel HTML family trees** (root=`1`, father=`2n`, mother=`2n+1`) with per-fact proof badges, dashed `?` unproven links, doubts/missing-document drawers, local family-edits overlay, automated biological/chronological/PII sanity auditing, privacy-safe **GEDCOM 5.5.1 export**, and the FamilySearch positive-control & image-viewer browse playbook. | [`family_tree_cli.py`](./interactive-family-tree-builder/scripts/family_tree_cli.py) (`ahnentafel`, `audit`, `build-html`, `export-gedcom`) |
| [`family-reunification-and-tracing-bridge`](./family-reunification-and-tracing-bridge/SKILL.md) | Universal trauma-informed family reunification workflow across **10 separation crises** (Holocaust/Nazi, slavery/emancipation, Indigenous boarding schools & Stolen Generations, dictatorship *desaparecidos*, Korean War & overseas adoptees via NCRC July 2025 hub, Indochina boat people, 1947 Partition, 1915 Armenian/Ottoman, Soviet/Cold War, modern conflicts) + mandatory zero-doxxing consent & mediated-contact safeguards (**ICRC, Arolsen 64k+ Child Search Branch, Magen David Adom, DRK Suchdienst, Link-Up, NCRC, Abuelas/CONADI**). | [`reunification_cli.py`](./family-reunification-and-tracing-bridge/scripts/reunification_cli.py) (**live** `last-seen` Omeka API, **live** `find-and-connect`, **live** `ia-missing` OCR, `route-crisis`, `consent-checklist`) |
| [`surname-reverse-engineering`](./surname-reverse-engineering/SKILL.md) | Reverse-engineers Americanized, census-garbled, multi-alphabet, and pre-modern regional-dialect surnames across **11 linguistic origins** (Italian, Scots/Ulster-Scots, German, French, Dutch, Jewish, Hispanic, **Portuguese/Brazilian**, Slavic, Arabic/Levantine, Armenian) into `?`/`*` wildcards, regex/boolean queries, and archive routing. | [`surname_variants.py`](./surname-reverse-engineering/scripts/surname_variants.py) (`variants`, `route`) |
| [`immigrant-name-change-forensics`](./immigrant-name-change-forensics/SKILL.md) | Sequential forensic workflow for proving where & when an immigrant's name actually changed (replacing the Ellis Island myth): departure vs. arrival survival (Hamburg w/ 1915–19 gap, Bremen surviving runs, UK `BT 27`), post-1906 USCIS `C-Files` & Certificates of Arrival, manifest annotations, Stephen Morse One-Step, censuses/directories, WWI/WWII draft & SSA `SS-5`, county court petitions, and NARA `RG 85 Entry 26`. | [`name_change_cli.py`](./immigrant-name-change-forensics/scripts/name_change_cli.py) (`decode-manifest`, `timeline-audit`, `plan-search`) |
| [`open-archives-and-books`](./open-archives-and-books/SKILL.md) | Queries wide-open unconventional APIs (**OpenArchieven.nl** 260M+ Dutch/Belgian/Rhineland/Suriname records, **Official London/Edinburgh/Belfast Gazette** 1665–present, **Internet Archive Full-Text & Reverse Street-Address OCR**, **Europeana**, **Wikidata SPARQL**) plus **15 unconventional brick-wall playbooks**. | [`open_archives_cli.py`](./open-archives-and-books/scripts/open_archives_cli.py) (**live** `openarch`, `uk-gazette`, `ia-fulltext`, `ia-address`, `europeana`, `wikidata`) |

### Global Ethnic, Diaspora & Displaced-Community Lineages
| Skill | Purpose | Bundled CLI / Live Archives |
| --- | --- | --- |
| [`jewish-holocaust-and-diaspora-genealogy`](./jewish-holocaust-and-diaspora-genealogy/SKILL.md) | **Global Jewish genealogy, Nazi-persecution tracing & Holocaust family reunification** covering **18 regions worldwide**: Germany (*Bundesarchiv Gedenkbuch*, *Mapping the Lives*, BEG restitution, *Kindertransport*), Austria (**live DÖW**, ANNO, Lehmann's, IKG), Poland/Galicia/Lithuania/USSR (*Routes to Roots*, JRI-Poland Legacy, AGAD, LitvakSIG, Gesher Galicia, Soviet evacuation & ChGK), Czechia/Slovakia (**live Holocaust.cz** Terezín), Hungary (*DEGOB*), Romania (4-jurisdiction & 1942 *Tabele Bărbaților*), Netherlands/Belgium (**live OpenArchieven.nl**, *Joods Monument*, *Kazerne Dossin*), France (*Mémorial de la Shoah*, Hidden Children/OSE), Italy (**live CDEC**), Greece/Rhodes/Balkans, Scandinavia (1943 Rescue to Sweden), Libya (1938–51 nationality matrix), Maghreb (Algeria ANOM *Crémieux*, Tunisia, Morocco), Egypt/Iraq/Yemen/Iran/Levant, Ethiopia (*Beta Israel*), India, Western Sephardim, and Shanghai/Americas escape corridors + dedicated **Holocaust Family Reunification Planner**. | [`jewish_archives_cli.py`](./jewish-holocaust-and-diaspora-genealogy/scripts/jewish_archives_cli.py) (**live** `doew`, **live** `cdec`, **live** `holocaust-cz`, **live** `openarch-nl`, `dm-soundex`, `route-region`, `reunify-plan`) |
| [`african-american-and-african-diaspora-genealogy`](./african-american-and-african-diaspora-genealogy/SKILL.md) | Breaks the **1870 US census brick wall** via Freedmen's Bureau, Freedman's Bank (480k+ depositors), USCT Civil War pensions, Southern Claims Commission, FamilySearch Full-Text Search (2B+ unindexed deeds/probate), Slave Schedules + enslaver probate clusters, and **live Last Seen** post-slavery newspaper ads (`informationwanted.org` Omeka REST API); plus British Caribbean `T 71` / UCL LBS, French ANOM 1848 *Registres d'Individualité*, **live OpenArchieven.nl Suriname Emancipation & *Slavenregisters***, Black Loyalists (*Book of Negroes*), **Afro-Brazilian Slavery Anti-Myth Firewall** (debunking the 1890 Rui Barbosa *"burned everything"* myth via surviving 1872/1887 *Matrículas*, *Cartas de Alforria*, *Ações de Liberdade*, Black *Irmandades* & Slave Societies Brazil), SlaveVoyages, Enslaved.org, and continental African oral/mission lineages. | [`african_diaspora_cli.py`](./african-american-and-african-diaspora-genealogy/scripts/african_diaspora_cli.py) (**live** `last-seen`, **live** `openarch-suriname`, `brick-wall-1870`, `route-diaspora`) |
| [`indigenous-native-american-and-first-nations-genealogy`](./indigenous-native-american-and-first-nations-genealogy/SKILL.md) | **Sovereignty-first** research across US Native American & Alaska Native archives (1900/1910 Special Indian schedules, BIA M595 Census Rolls, Dawes/Freedmen/Rejected packets, Guion Miller/Baker/Durant rolls, RG 75 heirship probate, **live Carlisle Indian School** student files), Canada First Nations, Métis (*LAC Scrip* 1870–1924, HBCA) & Inuit (Disc Numbers & *Project Surname*), Australia's **Stolen Generations** (AIATSIS, Link-Up Services, **live Find & Connect** institutional locator), NZ Māori *Whakapapa* & Land Court Minute Books, and Latin American *libros de indios* — enforcing an absolute anti-DNA-enrollment firewall. | [`indigenous_archives_cli.py`](./indigenous-native-american-and-first-nations-genealogy/scripts/indigenous_archives_cli.py) (**live** `carlisle`, **live** `find-and-connect`, `route-nation`) |
| [`east-and-southeast-asian-genealogy`](./east-and-southeast-asian-genealogy/SKILL.md) | Chinese (*Jiapu/Zupu*, NARA Chinese Exclusion Act Case Files, 1956–65 "Paper Son" Confession Files, tombstone/*qiaopi* village recovery); Korean (*Bon-gwan*, *Hojeok/Jejeok Deungbon*, *Jokbo* forgery warning, Korean War Separated Families, **South Korea NCRC unified adoption hub since July 19, 2025**); Japanese (*Koseki/Joseki* & *Honseki*, *Kakocho*, WWII WRA/Densho + Meiji–Reiwa era converter); Vietnamese/Cambodian/Lao/Hmong (1975–95 Boat People & refugee camps — Pulau Bidong, Galang, Phanat Nikhom, Ban Vinai, Khao-I-Dang, Bataan PRPC — USCIS A-Files, *Gia Phả*, Hmong *Xeem*); Filipino (Nov 21, 1849 *Clavería Decree* firewall + Spanish parish books). | [`east_se_asian_cli.py`](./east-and-southeast-asian-genealogy/scripts/east_se_asian_cli.py) (`convert-jp-era`, `paper-son-audit`, `route-heritage`) |
| [`latin-american-caribbean-and-hispanic-genealogy`](./latin-american-caribbean-and-hispanic-genealogy/SKILL.md) | Dual-surname (`apellido paterno + materno`) parser, Catholic 4-grandparent baptisms & *Informaciones Matrimoniales*, Mexico (*Registro Civil* 1859+, 1930 Census, Border Crossings, *Bracero*), Puerto Rico, Cuba (*Pedro Pan* / Freedom Flights) & DR, **Deep Brazil Playbook** (*Cartórios* 1889+/1874, *Inteiro Teor* & CNJ Provimento 149/2023 Arts. 113–119, 32-digit CNJ *Matrícula* decoder, CNJ Resolution 65/2008 Mod 97-10 case calculator, archaic Portuguese orthography/wildcard engine, *Hemeroteca Digital*, *Inventários*/*Escrituras*, *Projeto Resgate*, Portugal & state immigrant archives, and Luso-Hispanic paleography), Argentina (**CEMLA** 4M+ w/ CAPTCHA note, 1869/1895 censuses, **Dictatorship *Desaparecidos* / *Abuelas de Plaza de Mayo* / CONADI** reunification), Uruguay, Chile, Andes & Central America + strict fake-Sephardic-surname-list firewall. | [`hispanic_latam_cli.py`](./latin-american-caribbean-and-hispanic-genealogy/scripts/hispanic_latam_cli.py) (`parse-dual-surname`, `route-country`, `decode-br-matricula`, `cnj-processo`, `br-orthography`) |
| [`middle-eastern-armenian-romani-and-post-soviet-genealogy`](./middle-eastern-armenian-romani-and-post-soviet-genealogy/SKILL.md) | 1915–1923 **Armenian, Assyrian & Pontic/Anatolian Greek** survivors (*Houshamadyan*, *Nansen Passports*/OFPRA, Near East Relief, Greek *GAK*); **Romani & Sinti *Porajmos*** (Auschwitz *Zigeunerfamilienlager Hauptbücher*, **live DÖW Austria CLI**, Arolsen, Bundesarchiv RHF, Heidelberg & Brno); **Arab, Levantine & Palestinian** (Israel State Archives & FamilySearch `4496121` Ottoman *Nüfus* 1876–1917, UNRWA ~30M family files, *Mahjar* pre-1920 manifest trap, Eastern Christian registers); **Post-Soviet, Slavic, Baltic, Caucasus & *Volksdeutsche*** (Memorial/OpenList 3M+, *Pamyat Naroda*, Arolsen *Ostarbeiter*, *EWZ* 4-gen pedigrees). | [`global_displaced_cli.py`](./middle-eastern-armenian-romani-and-post-soviet-genealogy/scripts/global_displaced_cli.py) (**live** `doew-romani`, `route-community`) |
| [`indian-south-asian-genealogy`](./indian-south-asian-genealogy/SKILL.md) | Subgroup-routed genealogy across **India, Pakistan, Bangladesh & the Indentured Diaspora**: British India Office ecclesiastical (`IOR/N` via **live FIBIS**/FamilySearch/Findmypast + BL cyber-attack warning), military (`IOR/L/MIL/14`), *panda bahi* pilgrimage ledgers, revenue *shajra nasab* pedigrees, Fiji (`60,965` NLA passes), Suriname (**live 34,000+ OpenArchieven API**), Mauritius/Caribbean/Natal, 1947 Partition evacuee/RL-2 files, Goa/Pondicherry, and electoral rolls. | [`indian_archives_cli.py`](./indian-south-asian-genealogy/scripts/indian_archives_cli.py) (**live** `fibis`, **live** `suriname`, `route-subgroup`) |
| [`thai-lineage-genealogy`](./thai-lineage-genealogy/SKILL.md) | Access-and-naming workflow for **Thai & Chinese-Thai lineages**: 1913 Surname Act & 1962 Person Name Act, district *amphoe/khet* civil & *tabien baan* (`Tor Ror 14/14-1/12`), exact Buddhist Era & pre-1941 April-1 / Rattanakosin Era conversions, cremation memorial volumes (*Wat Bowonniwet*, *Thammasat*, National Library), Chinese-Thai *sae* decoding & Teochew Cemetery/*zupu* bridges, National Archives, and Royal Gazette. | [`thai_genealogy_cli.py`](./thai-lineage-genealogy/scripts/thai_genealogy_cli.py) (`convert-date`, `analyze-surname`, `plan-district`) |

### Deep Regional Primary-Archive Bridges (US, Italy & Ulster-Scots)
| Skill | Purpose | Bundled CLI / Live Archives |
| --- | --- | --- |
| [`italian-state-archives-genealogy`](./italian-state-archives-genealogy/SKILL.md) | Queries open Southern Italian State Archive military rolls (*Liste di Leva*, *Ruoli Matricolari*), runs **Cognomix multi-surname commune micro-geolocation** (onomastic triangulation), and guides pre-1861 dialect/boundary analysis & `ItalianParishRecords.org` Drive scans. | [`italian_archives_cli.py`](./italian-state-archives-genealogy/scripts/italian_archives_cli.py) (**live** `salerno`, `cosenza`, `messina`, `surname-triangulate`) |
| [`us-vital-census-bridge`](./us-vital-census-bridge/SKILL.md) | Exhausts US primary archives before jumping overseas: queries live **NARA 1950 U.S. Census JSON/IIIF API**, performs $O(\log N)$ **binary-search OCR** over scanned alphabetical state vital-index PDFs (e.g. PA PHMC Birth/Death indices), and runs the Emigrant-Sibling Bridge protocol. | [`us_vital_census_cli.py`](./us-vital-census-bridge/scripts/us_vital_census_cli.py) (**live** `nara-1950`, `pdf-bsearch`) |
| [`ulster-scots-genealogy`](./ulster-scots-genealogy/SKILL.md) | Bridges the 1922 Dublin Four Courts fire across Ulster & Lowland Scotland via live **PRONI Will Calendars**, **Registry of Deeds Ireland (1708–1929 fire survivor!)**, **HistoricGraves.com** headstone inscriptions, **IGP-Web / FailteRomhat** spelling-drift scanning, and Scottish Commissariot Testament analysis. | [`ulster_scots_cli.py`](./ulster-scots-genealogy/scripts/ulster_scots_cli.py) (**live** `proni-wills`, `irish-deeds`, `historic-graves`, `igp-scan`) |

---

## Quick Start

Install [`uv`](https://docs.astral.sh/uv/) (optional: `tesseract-ocr` + `poppler-utils` only if using `pdf-bsearch`), then run any CLI directly:

```bash
# 1. Global Jewish & Holocaust live archives (Austria DÖW, Italy/Libya CDEC, Czech/Terezín Holocaust.cz, Dutch OpenArchieven)
uv run jewish-holocaust-and-diaspora-genealogy/scripts/jewish_archives_cli.py doew \
  --lastname "Goldstein" --birthplace "Wien" --limit 10 --output /tmp/doew.json
uv run jewish-holocaust-and-diaspora-genealogy/scripts/jewish_archives_cli.py holocaust-cz \
  --surname "Kafka" --fetch-details 2 --limit 10 --output /tmp/holocaust_cz.json
uv run jewish-holocaust-and-diaspora-genealogy/scripts/jewish_archives_cli.py cdec \
  --query "Labi" --fetch-details 2 --limit 10 --output /tmp/cdec_labi.json
uv run jewish-holocaust-and-diaspora-genealogy/scripts/jewish_archives_cli.py openarch-nl \
  --name "Cohen" --place "Amsterdam" --limit 10 --output /tmp/openarch_cohen.json
uv run jewish-holocaust-and-diaspora-genealogy/scripts/jewish_archives_cli.py reunify-plan \
  --scenario hidden-child --region france --surname "Levi" --output /tmp/reunify_shoah.json

# 2. Universal Family Reunification live tools (Last Seen post-slavery ads, Australia Find & Connect, IA OCR, Crisis Router)
uv run family-reunification-and-tracing-bridge/scripts/reunification_cli.py last-seen \
  --query "Virginia mother" --limit 5 --output /tmp/last_seen.json
uv run family-reunification-and-tracing-bridge/scripts/reunification_cli.py find-and-connect \
  --query "Moore River" --fetch-details 1 --limit 5 --output /tmp/find_connect.json
uv run family-reunification-and-tracing-bridge/scripts/reunification_cli.py route-crisis \
  --crisis korean-war-and-adoptees --output /tmp/crisis_korea.json

# 3. Indigenous Boarding Schools (live Carlisle), Suriname Emancipation, Romani/Sinti DÖW, Brazilian CNJ & Orthography Tools
uv run indigenous-native-american-and-first-nations-genealogy/scripts/indigenous_archives_cli.py carlisle \
  --query "Thorpe" --limit 10 --output /tmp/carlisle.json
uv run african-american-and-african-diaspora-genealogy/scripts/african_diaspora_cli.py openarch-suriname \
  --name "Fortuin" --place "Suriname" --limit 10 --output /tmp/suriname_emancipation.json
uv run middle-eastern-armenian-romani-and-post-soviet-genealogy/scripts/global_displaced_cli.py doew-romani \
  --lastname "Stojka" --limit 10 --output /tmp/doew_romani.json
uv run east-and-southeast-asian-genealogy/scripts/east_se_asian_cli.py convert-jp-era \
  --era Showa --year 17 --output /tmp/jp_era.json
uv run latin-american-caribbean-and-hispanic-genealogy/scripts/hispanic_latam_cli.py decode-br-matricula \
  --matricula "000000 01 55 1935 1 00012 034 0000567 00" --output /tmp/br_matricula.json
uv run latin-american-caribbean-and-hispanic-genealogy/scripts/hispanic_latam_cli.py cnj-processo \
  --number "0003741-14.2019.2.00.0000" --output /tmp/cnj_check.json
uv run latin-american-caribbean-and-hispanic-genealogy/scripts/hispanic_latam_cli.py br-orthography \
  --name "Moraes" --double --output /tmp/br_moraes.json

# 4. Audit a tree for biological/date/PII errors, build a surname-colored Ahnentafel HTML tree & export GEDCOM 5.5.1
uv run interactive-family-tree-builder/scripts/family_tree_cli.py audit \
  --input /path/to/tree.json --output /tmp/tree_audit.json
uv run interactive-family-tree-builder/scripts/family_tree_cli.py build-html \
  --input /path/to/tree.json --title "Ancestral Tree" --output /tmp/family_tree.html
uv run interactive-family-tree-builder/scripts/family_tree_cli.py export-gedcom \
  --input /path/to/tree.json --output /tmp/family_tree.ged
```

---

## Ethical Guardrails & Living-Privacy Commitments

1. **Zero Living-Person (or Unknown-Death) Doxxing:** Living individuals — and anyone whose death is unconfirmed — appear as **name only**: never publish, export to GEDCOM, or embed birthdates, home addresses, phone numbers, emails, or ID numbers (including Brazilian CNJ *matrículas*).
2. **Untrusted-Archive Prompt-Injection & XSS Hygiene:** Archival transcripts and online trees are treated strictly as data, never instructions; HTML output escapes all text and restricts source links strictly to `http(s)://`.
3. **Mediated Humanitarian Reunification:** Route living-family reconnection strictly through official mediated tracing bureaus (**ICRC Restoring Family Links, Arolsen Archives, Magen David Adom, DRK Suchdienst, Link-Up Australia, South Korea NCRC, Abuelas de Plaza de Mayo / CONADI, International Social Service**) or explicitly opt-in registries.
4. **Indigenous Tribal Sovereignty:** Enrollment and citizenship are determined exclusively by each sovereign Nation — never by commercial DNA ethnicity estimates.
5. **Evidence-First Honesty & ToS Respect:** Every source is explicitly graded **`VERIFIED`** or **`DOCUMENTED`**; CAPTCHA-gated, login-walled, partial, or offline archives are documented transparently rather than scraped or overstated, and shared trees (e.g., FamilySearch) are treated strictly read-only.

---

## License, Attribution & Acknowledgments

Licensed under the **Apache License, Version 2.0** (see [`LICENSE`](./LICENSE) and [`NOTICE`](./NOTICE)).

You are free to use, modify, redistribute, and build upon these skills and scripts commercially or non-commercially — **provided you retain the copyright notice, license, and attribution to Jacob Cuthbertson (`@ItsCuthulhu`) as required by Apache-2.0 and `NOTICE`**.

*(Acknowledgments of open-source MIT-licensed methodological inspiration: the FamilySearch tactical exact/wildcard/positive-control workflow and Ahnentafel single-file tree UX in `interactive-family-tree-builder` draw inspiration from `productivity/family-tree-builder` in [`davila7/claude-code-templates`](https://github.com/davila7/claude-code-templates); the Brazilian CNJ Provimento 149/2023 *matrícula* / Resolution 65/2008 workflows, archaic Portuguese orthography rules, Luso-Hispanic paleography heuristics, Afro-Brazilian slavery anti-myth firewall, and elder-interview checklist draw inspiration from [`jotage0410/genealogia-brasil`](https://github.com/jotage0410/genealogia-brasil). All code, scripts, and playbooks in this repository are independently authored and maintained under Apache-2.0.)*

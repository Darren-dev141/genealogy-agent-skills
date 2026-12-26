---
name: jewish-holocaust-and-diaspora-genealogy
description: Evidence-first Jewish genealogy workflow for Holocaust-affected Central & Eastern European lines (Poland, Galicia, Lithuania, Pale of Settlement, Austria, Romania/Bukovina/Transylvania/Bessarabia) and North African/Mediterranean lines (Libya — Tripoli, Benghazi, Jebel Nafusa). Combines live open CLIs for Austria's DÖW Shoah/Gestapo JSON API and Italy's CDEC Digital Library (covering Italian & Libyan Jews), exact Daitch-Mokotoff Soundex encoding, town-survival inventories (Routes to Roots), JRI-Poland Legacy, AGAD Fond 300, LitvakSIG, Gesher Galicia, Yad Vashem, Arolsen Archives, JDC Archives, Romanian 4-jurisdiction border-jump & 1942 Tabele Barbatilor routing, and the Libyan 1938–1951 Nationality-Determines-Archive matrix — with explicit VERIFIED vs DOCUMENTED grading and strict myth firewalls.
---
# Jewish Genealogy: Holocaust-Affected Europe, Austria, Romania & Libya

## Overview
Jewish genealogy rarely breaks because *"every record was destroyed"* — it breaks because **borders moved, jurisdictions split one town across two or three countries, surnames arrived late (1787–1870s) or shifted across five alphabets, and Holocaust/postwar displacement sent different nationalities into completely different archives**.

This skill provides a **triangulation-first protocol** covering:
1. **Holocaust-affected Eastern & Central Europe** (Congress Poland, Galicia, Lithuania, Russian Pale of Settlement)
2. **Austria & Habsburg Crownlands** (Vienna IKG, DÖW, ANNO, Lehmann's *Wiener Adressbuch*, ÖStA 1938 *Vermögensanmeldungen*)
3. **Romania's Four Historical Jurisdictions** (Old Kingdom/*Regat*, Bukovina, Transylvania/Banat, Bessarabia, plus the 1942 *Tabele Bărbaților* & Transnistria lists)
4. **Libya** (Tripoli, Benghazi, Jebel Nafusa — where **1938–1951 nationality** routes families into archives in **Rome, London, New York, Jerusalem, and Paris**, *not* Libya!)

## Dependencies
- `uv` (to run the bundled stdlib-only Python 3.10+ CLI `scripts/jewish_archives_cli.py`)
- Pair with `surname-reverse-engineering`, `immigrant-name-change-forensics`, and `open-archives-and-books`.

## Quick Start
```bash
# 1. Live query of Austria's DÖW Victims Database (64,630+ Shoah, 6,535+ Gestapo, 8,232+ political entries)
uv run scripts/jewish_archives_cli.py doew \
  --lastname "Goldstein" --birthplace "Jassy" --limit 15 --output /tmp/doew_goldstein.json

# 2. Live query of Italy's CDEC Digital Library (Italian & Libyan Jews, Tripoli/Benghazi/Giado/Bergen-Belsen)
uv run scripts/jewish_archives_cli.py cdec \
  --query "Labi" --fetch-details 5 --limit 15 --output /tmp/cdec_labi.json

# 3. Compute official 6-digit multi-branch Daitch-Mokotoff Soundex codes
uv run scripts/jewish_archives_cli.py dm-soundex \
  --surnames "Kohnovalsky,Goldstein,Chaimovici,Halfon" --output /tmp/dm_codes.json

# 4. Route a town/region to exact verified archives, border history & survival traps
uv run scripts/jewish_archives_cli.py route-region \
  --region libya --town "Benghazi" --nationality british --output /tmp/libya_route.json
```

---

## Part A — Core 9-Method Framework for Holocaust-Affected Europe

Every source below is graded **`VERIFIED`** (opened and checked directly) or **`DOCUMENTED`** (described by credible archive/secondary guides), with explicit **Not What People Claim** warnings.

### 1. Victims & Survivors Name Nets: Yad Vashem + Arolsen Archives
- **Yad Vashem Central Database of Shoah Victims' Names** (`https://www.yadvashem.org/remembrance/names-recovery-project/why-collect-names.html`, `VERIFIED`): ~**5 million names**, including ~**2.8 million** from scanned *Pages of Testimony* (collected since 1955) plus archival lists.
  - **Crucial method:** Always record the **submitter's name and relationship** on every Page of Testimony — submitters are often unknown surviving relatives who unlock whole branches!
  - **Strict limit:** A *Page of Testimony* is **commemorative memory submitted years later, NOT an official death certificate**. Dates, birthplaces, and spellings conflict frequently across duplicate Pages. Absence proves nothing (millions remain unidentified).
- **Arolsen Archives (formerly ITS)** (`https://collections.arolsen-archives.org/en/search/`, `VERIFIED` portal; holdings `DOCUMENTED` via Arolsen press releases): ~**17.5 million people** (26M+ digitized documents online covering camp/Gestapo files, transports, forced labor, and postwar DP files, ~1933–1950s).
  - **Source reality check:** Arolsen is **NOT fully online or fully name-indexed** despite its 2025 goal. Always turn on the *Synonyms* option, AND if online search returns nothing, **submit a free formal inquiry** — absence online is not absence from Arolsen.

### 2. Town-Level Survival Inventory FIRST: Routes to Roots Foundation
- **Routes to Roots Eastern European Archival Database** (`https://www.rtrfoundation.org/archdta1b.shtml`, `VERIFIED`): **Inventory database (not a name index)** mapping exactly which vital books, censuses, voter/tax/recruit lists survive per town across Belarus, Lithuania, Moldova, Poland, Ukraine, and selected Russia/Latvia/Romania holdings.
- **Why run this FIRST:** Survival varies wildly from one town to the next, and border shifts split ONE town across multiple countries. Example (Berezhany): 1846–1864 births sit in Lviv (Ukraine, fond 701), 1864–1898 in AGAD Warsaw (Poland, fond 300), and 1899–1942 in the Warsaw Civil Registry! Note exact `fond / opis / delo` (former USSR) or `zespół / sygnatura` (Poland) before requesting copies.

### 3. Surviving Civil Metrical Books via Indexes: JRI-Poland, Szukaj w Archiwach & AGAD Fond 300
- **JRI-Poland** (`https://legacy.jri-poland.org/jriplfaq.htm`, `VERIFIED`): **Index only (not a record archive)** covering **6.1M+ records** across **550+ towns** (~1808–1940s, current & former Poland including former Galicia).
  - **Critical UI trap (`DOCUMENTED`):** The newer search on the main site is a limited test set; **use the Legacy search** (`legacy.jri-poland.org`) with *Daitch-Mokotoff* ("Sounds Like") or *Beider-Morse* ("Phonetically Like") plus radius search (families registered in nearby administrative towns).
  - **Galicia marriage & batch-registration traps:** Many Galician couples married only in religious ceremonies unrecognized by Austrian state registrars (no civil marriage exists, and children may be recorded under the mother's surname as "illegitimate"!). Delayed batch birth registrations are common — siblings registered the same year are rarely twins.
- **Polish State Archives Scans (`Szukaj w Archiwach`, `DOCUMENTED`) & AGAD Fond 300 (`DOCUMENTED` via 2018 AGAD brochure):** Once you have `town + year + record type + akt number`, read the **actual register scan** (`mojżeszowe` denomination) for parents' ages, occupations, house numbers, and witnesses omitted from indexes. **AGAD Fond 300** (Warsaw) holds **4,065 units** (1789–1945) of Jewish metrical books from east of the Bug River (western Ukraine/eastern Galicia). Privacy closures in Poland: **100 years** for births, **80 years** for marriages/deaths.

### 4. Regional SIG Deep Databases: LitvakSIG & Gesher Galicia
- **LitvakSIG All Lithuania Database** (`https://www.litvaksig.org/`, `VERIFIED`): **2.8M+ free records** (updated quarterly) covering Kovno, Vilna, and Suwałki provinces (1795–1940 — revision lists, vital records, tax/voter lists, internal passports). Note: many linked FamilySearch images are access-locked (`DOCUMENTED`), requiring archive copy orders.
- **Gesher Galicia All Galicia Database & Map Room** (`https://search.geshergalicia.org/`, `DOCUMENTED` ~982,719 records; `https://maps.geshergalicia.org/datamap/`, `VERIFIED`): Vital records, Josephine (1785–1788) & Franciscan (1819–1820) cadastres, voters, schools. **Map Room trick:** Overlay 1820s–1860s Austrian cadastral maps on modern satellite imagery — **house numbers on vital records often match the exact house plot on the cadastral map!** (Remember: cadastres list *owners*, not poor tenants.)

### 5. Sideways Emigrant Bridge: Landsmanshaftn, YIVO & JOWBR
- Immigrants from the same shtetl formed hometown societies (**landsmanshaftn**) in New York and other destination cities, buying shared cemetery plots and compiling postwar martyr lists.
- **JewishGen JOWBR** (`https://www.jewishgen.org/databases/`, `VERIFIED` — counts vary by page/date from 3M+ to 7M+ burial records; always cite page and date!): Find the society plot name to recover a forgotten European town, AND **read the Hebrew gravestone inscription (`X ben/bat [Father]`)** to recover the father's Hebrew given name!
- **YIVO & Center for Jewish History** (`DOCUMENTED` via `cjh.org/pdfs/Landsmanschaftn.pdf` & `yivo.org/Family-History-Research`): YIVO holds records of 1,000–2,000 landsmanshaftn (1859–1984) and ~1,000 yizkor books — **warning: YIVO generally does NOT hold vital records**; use it for society minutes, burial plots, and aid files.

### 6. Reconstruct Destroyed Communities: Yizkor Books, Necrologies & KehilaLinks
- Search JewishGen's **Yizkor Book Necrology Database** (350,000+ entries) and **Yizkor Book Master Name Index** (100,000+ entries) + **KehilaLinks** (6,000+ communities).
- Treat yizkor books as **memorial testimony** (prone to memory errors, omissions, and duplicates) — corroborate against Yad Vashem and Arolsen.

### 7. JewishGen Ecosystem + USHMM (Fall 2026 Address Warning)
- Register free on **JewishGen** (`jewishgen.org`): run Unified Search (*Phonetically Like*), then drill into specific **Country Databases** (Poland 2.7M+, Lithuania 2.3M+, Ukraine 2M+, Hungary 1.7M+, Romania 1.2M+, Belarus 1M+), **Communities Database & Gazetteer** (multi-language town names), **Given Names Database** (Hebrew/Yiddish ↔ civil equivalents), and **JewishGen Family Finder** (600,000+ researcher entries — fastest way to locate a cousin who holds prewar family photos!).
- **USHMM Holocaust Survivors and Victims Database** (`DOCUMENTED`): Indexes thousands of ghetto, camp, and survivor lists (e.g., *Pinkas HaNitzolim*). **Migration warning:** USHMM's legacy `ushmm.org/online/hsv/...` URL is being retired in **Fall 2026**; verify the new museum portal address before bookmarking.

### 8. Survivor Testimony & Endogamy-Aware DNA
- **USC Shoah Foundation Visual History Archive** (`DOCUMENTED` ~61,006 testimonies, 2.1M+ indexed names): Search by *People* (interviewees AND people mentioned!) and *Place*. Viewing full videos typically requires partner institutional access or a family copy request.
- **DNA Endogamy Firewall:** Ashkenazi (and many Sephardic/Maghrebi) communities descend from small endogamous founder populations. **Total shared cM dramatically overstates closeness** (a predicted 2nd/3rd cousin may be a 5th–7th cousin via multiple small segments). Always sort by **longest shared segment (cM)**, test the oldest living generation first, and **never add an ancestor on DNA alone without documentary convergence**.

---

## Part B — Dedicated Playbook for Austria (Vienna & Habsburg Crownlands)

1. **Disambiguate "Austria" on 1880–1918 Records First:** Before 1918, "Austria" on US manifests/censuses frequently means **Galicia** (Poland/Ukraine), **Bukovina** (Romania/Ukraine), **Bohemia/Moravia** (Czechia), or **Vienna/Lower Austria/Burgenland/Styria**. Pin down the exact town before picking archives!
2. **DÖW Austrian Victims Database (`doew.at/personensuche` — `VERIFIED`, live JSON CLI `doew`):** Covers **64,630+ Austrian Shoah victims**, **6,535+ Gestapo victims**, and **8,232+ political victims**. Returns exact birth date, birthplace (often naming towns in Galicia, Bukovina, or Romania like *Jassy* or *Brody*!), last Vienna apartment address (`Wien 2, Novaragasse...`), and deportation fate.
3. **ANNO Austrian National Library Historic Newspapers (`https://anno.onb.ac.at/anno-suche/`, `VERIFIED` live HTTP 200):** Search *Neue Freie Presse* for **Todesanzeigen (death notices)** — Viennese Jewish families published multi-generation family trees in every obituary listing spouse, children, sons/daughters-in-law, grandchildren, siblings, and street address! Also hosts *Wiener Zeitung* (court/name-change notices), *Dr. Bloch's Oesterreichische Wochenschrift*, and *Czernowitzer Tagblatt*.
4. **Lehmann's *Wiener Adressbuch* 1859–1942 (`https://www.digital.wienbibliothek.at/`, `VERIFIED` live HTTP 200):** Annual Vienna directory tracking exact street/district addresses, occupations, switches to `Wwe.` (widow), and the exact year a Jewish household disappeared after the 1938 *Anschluss*.
5. **IKG Wien Vital & Cemetery Records (`https://www.ikg-wien.at/en/archive`, `https://www.ikg-wien.at/en/rabbinate/cemeteries`, `https://secure.ikg-wien.at/`, `VERIFIED`):** Vienna's Jewish *Matriken* (1784–1938) remarkably survived the war! Indexed free via **GenTeam.at** (free login) and digitized on FamilySearch. The online IKG cemetery database (`secure.ikg-wien.at`) covers **burials up to 1945** (Zentralfriedhof Tor I & IV, Währing, Rossau); later burials require emailing `friedhof-tor-4@ikg-wien.at`.
6. **1938 *Vermögensanmeldungen* (Asset Declarations) & *Meldezettel*:** Use **Findbuch** (`https://www.findbuch.at/genealogy`, `VERIFIED`) and the **Austrian State Archives (ÖStA)** for April 1938 forced Jewish property declarations (rich family & financial inventories) and **Vienna Municipal Archives (WStLA)** for *Meldezettel* resident registration cards (showing parents, birthplace, every Vienna move, and emigration destination!).

---

## Part C — Dedicated Playbook for Romania (Moldavia, Wallachia, Bukovina, Transylvania, Bessarabia)

1. **The Four-Jurisdiction Border-Jump Rule (CRITICAL):** Pre-1918 "Romania" was split across **four empires**, each with different languages, laws, and surviving archives:
   - **Old Kingdom (*Regat* — Moldavia & Wallachia: Iași, Bucharest, Botoșani, Galați, Dorohoi, Bacău, Piatra Neamț, Focșani, Brăila):** Civil registration began **1865** (Romanian Latin script after Cyrillic transition). **Pre-1919 Citizenship Trap:** Most Jews were classified as stateless or *supuși străini* (Austrian/Russian/Prussian/Ottoman foreign protégés) — check **Austrian consular registers** in Iași/Galați/Bucharest and **Monitorul Oficial al României** (published every parliamentary naturalization decree, commercial firm registration, and name change!).
   - **Bukovina (Czernowitz/Chernivtsi, Rădăuți, Suceava, Siret, Gura Humorului, Câmpulung):** Austrian Crownland until 1918! Bridges Austria & Romania directly — search German *Matrikelbücher*, **ANNO** (*Czernowitzer Tagblatt*), **Czernowitz-L** (`https://czernowitz.ehpes.com/`, `VERIFIED`), and **JewishGen Romania/Bukovina**.
   - **Transylvania, Banat, Crișana, Maramureș (Oradea/Nagyvárad, Cluj/Kolozsvár, Timișoara/Temesvár, Sighet/Máramarossziget, Arad, Satu Mare):** Kingdom of Hungary until 1918! Records are in **Hungarian** (state civil reg from Oct 1895; pre-1895 Jewish *anyakönyvek*) — search **JewishGen Hungary Database** AND search every town under its **Hungarian, German, and Romanian names**!
   - **Bessarabia (Chișinău/Kishinev, Bălți, Soroca, Ismail, Cetatea Albă):** Russian Empire until 1918 (Romania 1918–1940; Moldova/Ukraine today). Records are in **Russian & Hebrew** (Revision Lists 1835–1858, Metrical Books, 1897 Census) — heavily indexed on **JewishGen Romania/Bessarabia** (`124,238+` births, `52,341+` deaths, `11,659+` court records as of Dec 2025–Jun 2026!).
2. **1942 Romanian Jewish Censuses & Transnistria Deportations (`https://www.jewishgen.org/databases/romania/`, `VERIFIED`):**
   - ***Tabele Bărbaților* (1942 Census of Jewish Men, Fond III 400 E/1942 — 20,296 men across T1 nationwide age 50+, T2 Bucharest ages 21–50, T3 Bucharest ages 15–16):** Gives birth date, birthplace, profession, and address!
   - **Local 1942 Censuses & Forced Labor Lists:** Arad 1942 (9,698 records), Tecuci 1942, Bucharest Oct 1942 labor lists, plus **Transnistria Deportation Lists** (`jewishgen.org/databases/holocaust/RomaniatoTransnistriaDeportations.html`) and **Balta Ghetto** listings.
3. **Historical Directories & Postwar Aliyah:** Search **GenealogyIndexer** (`https://genealogyindexer.org/`, `VERIFIED` live HTTP 200 — covers Bucharest, Iași, Czernowitz, Kishinev directories), Romanian National Archives (*Arhivele Naționale ale României* — *Stare Civilă* open after 100 years & 1820–1859 *Catagrafii* tax lists), **JDC Archives** (`https://search.archives.jdc.org/`), and **Central Zionist Archives** (for the ~300,000 Romanian Jews who made *Aliyah* 1948–1989).

---

## Part D — Dedicated Playbook for Libya (Tripoli, Benghazi, Jebel Nafusa)

> **Golden Rule of Libyan Jewish Genealogy (`DOCUMENTED` via `sephardicgenealogy.com/jews-of-libya/` & CDEC/NLI):**
> *"Libyan Jewish research is done in Rome, London, New York, Jerusalem, and Paris — NOT in Libya."*
> And **the decisive archival key between 1938 and 1951 is NATIONALITY**, because nationality dictated which camp, deportation, or refugee bureaucracy recorded the family!

### 1. Identify the Community (Three Distinct Worlds)
- **Tripoli (*Hara*):** ~1/4 of Tripoli's population; 44 synagogues functioning in 1941; mix of ancient indigenous Maghrebi Arabic-speaking Jews and Italian/Livornese (*Grana*) merchant families.
- **Benghazi (Cyrenaica):** ~3,650 Jews in June 1939, heavily impacted by the 1942 desert deportation to **Giado (Jadu)** concentration camp.
- **Jebel Nafusa Mountain & Coastal Communities:** Gharyan, Yafran, Tigrinna (historic cave-dwelling Jewish villages), plus Amrus, Derna, Khoms, Mesallata, Misrata, Sirte, Tajura, Zanzur, Zawiya, Zliten, and Zuara.
- **Historical Correction (Anti-Myth):** Libya's base Jewish population is **ancient indigenous Maghrebi (present since 3rd c. BCE)**, NOT 1492 Spanish exiles (Spain's 1510 conquest of Tripoli actually *expelled* Tripoli's Jews until Ottoman rule in 1551!). The genuine Western Sephardi thread in Libya ran mainly **through Livorno (Italy)** — meaning Livornese-Libyan families (*Raccah, Labì, Arbib, Nahum, Halfon, Barda, Tayar, Luzon, Nunes Vais, Forti*) often bridge directly into **Livorno Jewish Community & Antenati Tuscany** records!

### 2. The 1938–1951 Nationality-Determines-Archive Matrix
| Nationality Status (1938–1951) | Wartime / Postwar Fate | Exact Primary Archives to Search |
| --- | --- | --- |
| **Libyan nationality** (incl. ~2,500 Cyrenaican/Benghazi Jews + ~50 Italian Jews) | 1938 Italian Racial Laws (*Censimento degli Ebrei della Libia*); 1942 trucked 5 days across desert to **Giado (Jadu)** camp & labor camps | **CDEC Digital Library** (`digital-library.cdec.it`, live CLI `cdec`), **Arolsen Archives**, **JDC Archives** (financed Giado evacuation & 1943–51 relief), **Yad Vashem**, **NLI CAHJP URO Tel Aviv/Frankfurt BEG Reparation Files** (postwar German compensation claims filed by Giado survivors in Israel!) |
| **British passports / protégés** (Maltese/Gibraltarian/British-protected Tripoli & Benghazi families) | Interned in Italy from Jan 1942; after Mussolini's fall deported to **Bergen-Belsen** & camps in Germany/Austria | **Arolsen Archives** (camp & Central Location Index M.18 cards!), **CDEC Digital Library**, **UK National Archives** (Foreign Office `FO 160` / `FO 1015` consular & British Military Administration of Tripolitania/Cyrenaica 1943–51) |
| **French or Tunisian nationality** | Trucked west to Tunisia or Algeria | French & Tunisian archives, **Alliance Israélite Universelle (AIU Paris)** school & community rolls (Tripoli from 1890, Benghazi) |
| **1948–1951 Aliyah / Italy Transit** (~31,000 of ~36,000–40,000 left for Israel) | Tripoli transit camps → Italian DP camps → Haifa (*Shaar HaAliyah*) | **JDC Archives** (`search.archives.jdc.org` — richest single 1943–51 holding!), **IRO Eligibility Files** (*Archives Nationales*, Paris), **Central Zionist Archives** & **Israel State Archives** |
| **1967 Exodus to Italy** (~4,000–6,000 fled June 1967) | Resettled in Rome & Milan | **CDEC *Edoth* / *TRAME* Collection** (139 Libyan oral interviews in Milan & Rome), **Comunità Ebraica di Roma**, Italian *Anagrafe* |

### 3. Critical Libyan Traps & Workarounds
- **1948–1951 IRO Italian DP Camp False-Origin Trap (`DOCUMENTED`):** In May 1949 the International Refugee Organization began stamping North African Jews *"not within the mandate of the IRO"*. Group leaders sometimes confiscated papers and told youths to claim European origins (e.g., *Sofia, Bulgaria*) to gain DP eligibility. **Never accept a European birthplace in a 1948–1951 Italian DP file at face value for an otherwise North African family!**
- **Israeli Moshav Origin-Village Triangulation (Libyan FAN-Club):** During the 1949–1951 *Aliyah*, entire Libyan towns resettled together in specific Israeli *moshavim* and urban quarters (e.g., Gharyan/Jebel Nafusa → *Porat*, *Alma*; Zliten → *Zetan*, *Shalva*; Khoms/Msallata → *Ben Zakai*; Tripoli & Benghazi → *Netanya*, *Bat Yam*, *Or Yehuda*). Identifying a family's 1950s Israeli settlement frequently pinpoints their exact ancestral Libyan town!
- **Ketubbot (Marriage Contracts) & Patronymics:** Because civil vital registration in Libya only ran during the Italian colonial period (1911–1943, *Stato Civile di Tripoli/Bengasi*), pre-1911 depth comes from **Hebrew *Ketubbot*** (National Library of Israel Ketubot Collection & **Or Shalom** Libyan Jewry Heritage Center in Bat Yam, Israel — note `or-shalom.org.il` may be intermittently unreachable from automated cloud IPs; check via browser/email), **JewishGen Sephardic/JOWBR** Libyan burial indices, and **patronymic chains (`X ben Y ben Z`)**!

---

## Traps & Myths Firewall (All Regions)
1. **Late Fixed Surnames:** Ashkenazi surnames were imposed late — Austrian Empire **1787**, Russian Pale **1804/1835/1845**, Kingdom of Poland **1821**, France **1808**, German states **1807–1834**, Romania **1870s**. Pre-1800 lines follow patronymics (`ben/bat`) and household/revision lists.
2. **"Bought Pretty Names / Bribery" Folklore:** Unsupported by archival scholarship (Alexander Beider, Johannes Czakai). Do not repeat as fact.
3. **Grammatical & Phonetic Variants:** Polish `-ski` (m) / `-ska` (f), Romanian `-escu/-ovici`, German/Yiddish `ch/kh/h`, Judeo-Arabic/Italian `Guetta/Gheta`, `Haddad/Chadad`, `Arbib/Harbib`, `Halfon/Khalfon`, `Raccah/Rakah`, `Labi/Labì`. Always search phonetically (`dm-soundex` / Beider-Morse).
4. **Same Surname ≠ Related:** Common names (`Cohen`, `Levin`, `Kaplan`, `Goldstein`, `Haddad`, `Nahum`) were adopted independently by unrelated families.
5. **Privacy Closures & Archive Geography:** Poland closes births **100 yrs**, marriages/deaths **80 yrs**; Romania closes civil registers **100 yrs**. Always verify which modern country holds pre-1918/1945 registers.

## Rate Limiting
Cross-process file-locked `1 req/s` polite ceiling (`/tmp/jewish_archives_ratelimit.lock`). Never bypass CAPTCHAs, Cloudflare gates, or authenticated logins.

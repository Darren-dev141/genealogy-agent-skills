---
name: latin-american-caribbean-and-hispanic-genealogy
description: >-
  Evidence-first genealogy and family-reunification workflow for Latin
  American, Hispanic, Luso-Brazilian, and Caribbean lineages: leveraging the
  dual-surname (apellido paterno + materno) system and Catholic Informaciones
  Matrimoniales / 4-grandparent baptisms; Mexico (Registro Civil 1859+, 1930
  Census, US-Mexico Border Crossings 1895–1964, Bracero 1942–64); Puerto Rico,
  Cuba (incl. Operation Pedro Pan & Freedom Flights) & Dominican Republic;
  Brazil (Cartórios, Museu da Imigração de São Paulo, Arquivo Nacional SIAN);
  Argentina (CEMLA 4M+ arrivals w/ CAPTCHA note, 1869/1895 censuses, and
  Dictatorship Desaparecidos reunification via Abuelas de Plaza de Mayo /
  CONADI / BNDG); Uruguay, Chile, Andes & Central America — plus a strict
  anti-myth firewall against fake commercial "Sephardic/Converso surname lists."
---

# Latin American, Caribbean & Hispanic Genealogy

## Overview
Hispanic and Luso-Brazilian records possess two built-in superpowers that researchers unfamiliar with the system routinely waste:
1. **Dual Surnames (*Apellido Paterno + Apellido Materno*):** In Spanish-speaking countries, children inherit **both** the father's first surname and the mother's first surname (e.g., *Carlos Mendoza García* → father's surname `Mendoza`, mother's maiden surname `García`). In Portuguese/Brazilian tradition, the order is typically **reversed** (`Mother's surname + Father's surname`, e.g., *João Silva Santos* → paternal `Santos` last!). **Women traditionally retain their maiden surnames for life** (sometimes appending `de [Husband]`).
2. **Four-Grandparent Catholic Parish Books & *Informaciones Matrimoniales*:** Spanish and Portuguese colonial/19th-century baptisms (*bautismos*) and marriage investigations (*informaciones matrimoniales* / *dispensas*) routinely name **both parents AND all four grandparents (`abuelos paternos` and `abuelos maternos`)**, plus origin towns and blood-kinship diagrams — jumping **two full generations in a single record**!

## Dependencies
- `uv` (to run the bundled stdlib-only Python 3.10+ CLI `scripts/hispanic_latam_cli.py`)
- Pair with `family-reunification-and-tracing-bridge`, `indigenous-native-american-and-first-nations-genealogy`, `african-american-and-african-diaspora-genealogy`, and `immigrant-name-change-forensics`.

## Quick Start
```bash
# 1. Parse Hispanic/Brazilian dual surnames & generate US-record anglicization/truncation traps
uv run scripts/hispanic_latam_cli.py parse-dual-surname \
  --full-name "María Guadalupe de la Cruz Hernández" --tradition spanish --output /tmp/dual_name.json

# 2. Route research across Mexico, PR/Cuba/DR, Brazil, Argentina/Uruguay/Chile, Andes/Central America, or Sephardic/Converso audit
uv run scripts/hispanic_latam_cli.py route-country \
  --region argentina-uruguay-chile --country "Argentina" --output /tmp/route_arg.json
```

---

## Country & Regional Archive Playbooks

| Region / Country | Primary Archives & High-Yield Record Classes | Critical Traps & Breakthroughs |
| --- | --- | --- |
| **Mexico & US–Mexico Borderlands** | **Mexican *Registro Civil* (from 1859, nationwide ~1867+; heavily digitized free on FamilySearch!)** — civil births/marriages/deaths name parents, ages, towns, and often **grandparents**!; **1930 Mexican National Census** (only surviving nationwide nominal census!); **Catholic *Bautismos* & *Informaciones Matrimoniales*** (back to 1500s–1600s); **NARA US–Mexico Border Crossings (1895–1964)** (`M1711`, `A3379` — name exact Mexican *municipio*, nearest relative left behind, & physical description!); ***Bracero* Program Records (1942–1964)**. | **US Clerk Dual-Surname Trap:** US census takers and Social Security clerks routinely dropped the *apellido materno* OR filed a Hispanic immigrant under their **maternal** surname (because it came last!). Always search US records under **both** surnames! Watch **1910–1920 Mexican Revolution** border displacement & missing municipal books. |
| **Puerto Rico, Cuba & Dominican Republic** | **Puerto Rico:** Civil Registration from **1885** (FamilySearch), **1910–1950 US Federal Censuses**, *Registro Central de Esclavos* (1872), Spanish parish books. **Cuba:** Civil Registration from **1885**, Catholic parish books (*libros de blancos / pardos y morenos*), **1959+ *Operation Pedro Pan*** (~14,000 unaccompanied Cuban children sent to the US 1960–62) & **1965–73 *Freedom Flights*** (USCIS A-Files, Miami Refugee Center files). **Dominican Republic:** Civil registry (1801/1844+), Catholic registers, plus **Sosúa** (1940 Jewish Holocaust refugee colony). | In **Cuba**, post-1959 emigration split families across Miami, Spain, and Cuba; bridge via **USCIS A-Files**, **Pedro Pan Archives** (Barry Univ. / Univ. of Miami Cuban Heritage Collection), and Spanish consular/citizenship recovery files (*Ley de Memoria Democrática*). |
| **Brazil (Luso-Brazilian & Immigrant Corridors)** | ***Cartórios de Registro Civil*** (nationwide from **1889** — heavily digitized on FamilySearch!), **Museu da Imigração do Estado de São Paulo** (`acervodigital.museudaimigracao.org.br`, `VERIFIED` — Hospedaria de Imigrantes landing lists for millions of Italian, Portuguese, Spanish, Japanese, Syrian-Lebanese & German immigrants!), **Arquivo Nacional SIAN** (Rio de Janeiro ship manifests & *Cartões de Imigração* with photos!), Catholic parish registers (1600s–1900s). | **Portuguese Surname Order:** In Brazil, the **paternal surname is typically LAST** (opposite of Spanish!). Also note millions of Italian/German/Japanese/Middle Eastern immigrants went to Brazil/Argentina instead of the US — check **Brazilian & Argentine arrival lists** when a European sibling "vanishes"! |
| **Argentina, Uruguay & Chile** | **Argentina:** **CEMLA** (`https://cemla.com/buscador/`, `VERIFIED` — **4M+ arrivals 1800–1960**; **CAPTCHA-gated**, search interactively in browser!), **1869 & 1895 Argentine National Censuses** (FamilySearch), Provincial *Registro Civil* (1886+), Catholic parish books, **Dictatorship *Desaparecidos* Reunification (1976–1983):** **Abuelas de Plaza de Mayo** (`abuelas.org.ar`), **CONADI**, and **Banco Nacional de Datos Genéticos (BNDG)**! **Uruguay & Chile:** *Registro Civil* (Uruguay 1879+, Chile 1885+ — heavily digitized on FamilySearch!) & Catholic parish books. | **Argentina Dictatorship Reunification (`DOCUMENTED`):** An estimated ~500 infants born to political prisoners (*desaparecidos*) were illegally appropriated during 1976–1983; **Abuelas de Plaza de Mayo** & **CONADI** have restored the true identities of 130+ grandchildren via free, confidential genetic & documentary verification. Never ambush a suspected *nieto/a* directly — route straight to CONADI/Abuelas! |
| **Andes & Central America** (Colombia, Peru, Ecuador, Venezuela, Guatemala, El Salvador, Honduras, Nicaragua, Costa Rica, Panama) | **FamilySearch Catholic Parish Registers** (1500s–1900s — *bautismos*, *matrimonios*, *defunciones*, *dispensas matrimoniales* with multi-generation pedigree charts!), National/Municipal *Registro Civil* (dates vary: Colombia 1853/1938, Peru 1852, Costa Rica 1888, El Salvador 1880s), **Archivo General de Indias (PARES, Spain)** (*Pasajeros a Indias* 1509–1790!). | Watch **civil wars & armed conflicts** (El Salvador, Guatemala, Colombia, Peru) that destroyed municipal registries — Catholic diocesan copies and **ICRC / UNHCR** tracing often survive where town halls burned! |

---

## Mandatory Anti-Myth Firewall: Fake "Sephardic / Converso Surname Lists"

> **CRITICAL EVIDENCE FIREWALL:**
> Viral internet lists claiming *"if your surname is Garcia, Rodriguez, Martinez, Morales, Perez, or Gomez, you are Sephardic Jewish"* are **HISTORICALLY FALSE AND GENEALOGICALLY WORTHLESS**.
> - **Reality:** When Iberian Jews converted (*conversos*) in 1391–1497, they overwhelmingly took the **exact same common Christian patronymic, noble, or geographic surnames** already borne by millions of Old Christians (e.g., *Fernández, López, Pérez, Morales, Medina, Mendoza*).
> - **What Actually Proves Converso / Crypto-Jewish Descent:** Continuous generation-by-generation documentary linkage (civil + parish + notarial) back to a documented **Inquisition trial (*Archivo General de la Nación — Ramo Inquisición*, *PARES*, *Torre do Tombo* Lisbon)**, a ***Limpieza de Sangre* investigation**, a **colonial Monterrey/New Mexico/Northeastern Brazil documented *converso* pioneer**, or a verified **Western Sephardi synagogue register** (Amsterdam, Curaçao, Livorno, Bayonne). Never declare Sephardic ancestry from a surname list alone!

## Traps & Myths Firewall (General)
1. **Dropping or Swapping the Maternal Surname in US Records:** Always test both *apellido paterno* and *apellido materno* separately in US censuses, SSNs, and draft cards.
2. **Ignoring *Dispensas Matrimoniales*:** Because cousins frequently married in rural parishes, Catholic **marriage dispensations** contain full drawn 4-to-5-generation family trees proving exact parentage when parish baptisms are torn or missing!
3. **Treating CEMLA as Scrapable:** `cemla.com/buscador/` uses a CAPTCHA — search interactively in a browser and never automate around it.

#!/usr/bin/env python3
# Copyright 2026 Jacob Cuthbertson (@ItsCuthulhu)
# Licensed under the Apache License, Version 2.0 (see LICENSE and NOTICE).
#
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Stdlib-only CLI for Latin American, Caribbean & Hispanic genealogy.

Subcommands:
  parse-dual-surname  Parse Spanish or Portuguese/Brazilian dual surnames & emit US-record search traps
  route-country       Route Mexico, PR/Cuba/DR, Brazil, Argentina/Uruguay/Chile, Andes/Central America, or Converso audit
"""

import argparse
import json
import os
import re

PARTICLES = {'de', 'del', 'la', 'las', 'los', 'y', 'e', 'da', 'das', 'do', 'dos', 'san', 'santa'}


def tokenize_name_units(full_name: str) -> list[str]:
    raw_tokens = [t for t in re.split(r'\s+', full_name.strip()) if t]
    units = []
    buf = []
    for tok in raw_tokens:
        if tok.lower() in PARTICLES:
            buf.append(tok)
        else:
            if buf:
                units.append(' '.join(buf + [tok]))
                buf = []
            else:
                units.append(tok)
    if buf:
        units.append(' '.join(buf))
    return units


def cmd_parse_dual(args):
    units = tokenize_name_units(args.full_name)
    trad = args.tradition.lower()
    if len(units) < 2:
        return {'input': args.full_name, 'error': 'Provide at least a given name and surname.'}

    married_husband = ''
    # Detect married Spanish form "... de [Husband]" when >= 4 units and last unit starts with "de "
    if trad == 'spanish' and len(units) >= 4 and units[-1].lower().startswith('de ') and not units[-1].lower().startswith('de la '):
        married_husband = units[-1][3:].strip()
        core = units[:-1]
    else:
        core = units

    if len(core) >= 3:
        s1, s2 = core[-2], core[-1]
        given = ' '.join(core[:-2])
    else:
        given, s1, s2 = core[0], core[1], ''

    if trad == 'spanish':
        paternal = s1
        maternal = s2
    else:  # portuguese/brazilian
        paternal = s2 or s1
        maternal = s1 if s2 else ''

    us_variants = []
    if given and paternal:
        us_variants.append(f'{given} {paternal}')
    if given and maternal:
        us_variants.append(f'{given} {maternal}  (TRAP: US clerk indexed under last token!)')
    if given and paternal and maternal:
        us_variants.append(f'{given} {paternal}-{maternal}')
        us_variants.append(f'{given} {paternal} {maternal}')
    if married_husband:
        us_variants.append(f'{given} {married_husband}  (married form)')

    return {
        'input_name': args.full_name,
        'naming_tradition': trad,
        'given_names': given,
        'paternal_surname': paternal,
        'maternal_maiden_surname': maternal,
        'married_husband_surname_hint': married_husband,
        'us_census_and_index_search_variants': us_variants,
        'tip': (
            'In Spanish records, paternal surname comes FIRST and maternal maiden surname SECOND; '
            'in Portuguese/Brazilian records, maternal surname usually precedes paternal surname. '
            'Always search US records under BOTH surnames!'
        ),
    }


COUNTRY_ROUTES = {
    'mexico': {
        'title': 'Mexico & US–Mexico Borderlands',
        'archives': [
            {'name': 'Mexican Registro Civil (1859+, nationwide ~1867+ — digitized free on FamilySearch)', 'url': 'https://www.familysearch.org/', 'status': 'DOCUMENTED'},
            {'name': '1930 Mexican National Census (FamilySearch)', 'url': 'https://www.familysearch.org/', 'status': 'DOCUMENTED'},
            {'name': 'Catholic Bautismos & Informaciones Matrimoniales (1500s–1900s — name all 4 grandparents!)', 'url': 'https://www.familysearch.org/', 'status': 'DOCUMENTED'},
            {'name': 'NARA US–Mexico Border Crossings (1895–1964) & Bracero Program (1942–64)', 'url': 'https://www.archives.gov/', 'status': 'DOCUMENTED'},
        ],
    },
    'puerto-rico-cuba-dr': {
        'title': 'Puerto Rico, Cuba & Dominican Republic',
        'archives': [
            {'name': 'Puerto Rico Registro Civil (1885+) & 1910–1950 US Censuses', 'url': 'https://www.familysearch.org/', 'status': 'DOCUMENTED'},
            {'name': 'Cuba Registro Civil (1885+), Parish Books, Operation Pedro Pan & Freedom Flights (USCIS A-Files)', 'url': 'https://www.uscis.gov/records/genealogy', 'status': 'DOCUMENTED'},
            {'name': 'Dominican Republic Civil & Parish Registers (+ Sosúa 1940 Jewish colony via JDC)', 'url': 'https://www.familysearch.org/', 'status': 'DOCUMENTED'},
        ],
    },
    'brazil': {
        'title': 'Brazil (Cartórios, Colonial Parishes & Mass Immigration)',
        'archives': [
            {'name': 'Cartórios de Registro Civil (1889+, digitized free on FamilySearch)', 'url': 'https://www.familysearch.org/', 'status': 'DOCUMENTED'},
            {'name': 'Museu da Imigração de São Paulo (Hospedaria landing lists — Italian/Portuguese/Spanish/Japanese/German/Levantine)', 'url': 'https://acervodigital.museudaimigracao.org.br/', 'status': 'VERIFIED'},
            {'name': 'Arquivo Nacional SIAN (Rio de Janeiro manifests & photo Cartões de Imigração)', 'url': 'https://sian.an.gov.br/', 'status': 'DOCUMENTED'},
        ],
    },
    'argentina-uruguay-chile': {
        'title': 'Argentina, Uruguay & Chile (Incl. Dictatorship Disappeared Reunification)',
        'archives': [
            {'name': 'CEMLA Argentina (4M+ arrivals 1800–1960 — CAPTCHA-gated, open in interactive browser!)', 'url': 'https://cemla.com/buscador/', 'status': 'VERIFIED'},
            {'name': '1869 & 1895 Argentine National Censuses + Registro Civil (AR 1886+, UY 1879+, CL 1885+)', 'url': 'https://www.familysearch.org/', 'status': 'DOCUMENTED'},
            {'name': 'Abuelas de Plaza de Mayo & CONADI / BNDG (1976–1983 Argentine Dictatorship Disappeared Children Reunification)', 'url': 'https://www.abuelas.org.ar/', 'status': 'DOCUMENTED'},
        ],
    },
    'andes-central-america': {
        'title': 'Andes & Central America (Colombia, Peru, Ecuador, Venezuela, Guatemala, El Salvador, Honduras, Nicaragua, Costa Rica, Panama)',
        'archives': [
            {'name': 'FamilySearch Catholic Parish Registers & Dispensas Matrimoniales (1500s–1900s)', 'url': 'https://www.familysearch.org/', 'status': 'DOCUMENTED'},
            {'name': 'PARES Spain (Archivo General de Indias — Pasajeros a Indias & colonial padrones)', 'url': 'https://pares.cultura.gob.es/', 'status': 'DOCUMENTED'},
        ],
    },
    'sephardic-converso-audit': {
        'title': 'Sephardic / Converso Documentary Proof Audit (Anti-Myth Firewall)',
        'firewall': (
            'REJECT viral internet "Sephardic surname lists" — Iberian conversos took standard Christian surnames '
            'shared by millions of Old Christians. Require primary documentary convergence: Inquisition files '
            '(AGN Mexico Ramo Inquisición / PARES / Torre do Tombo Lisbon), Limpieza de Sangre dossiers, or '
            'documented colonial crypto-Jewish lineages.'
        ),
        'archives': [
            {'name': 'PARES Portal de Archivos Españoles (Inquisición & Limpieza de Sangre)', 'url': 'https://pares.cultura.gob.es/', 'status': 'DOCUMENTED'},
            {'name': 'Arquivo Nacional da Torre do Tombo (Lisbon — Portuguese Inquisition trials digitized!)', 'url': 'https://digitarq.arquivos.pt/', 'status': 'DOCUMENTED'},
            {'name': 'AGN Mexico Ramo Inquisición & Monterrey/New Mexico colonial parish dispensations', 'url': 'https://www.familysearch.org/', 'status': 'DOCUMENTED'},
        ],
    },
}


def cmd_route(args):
    out = dict(COUNTRY_ROUTES[args.region])
    out['region'] = args.region
    if args.country:
        out['country_hint'] = args.country
    return out


def main():
    p = argparse.ArgumentParser(description='Latin American, Caribbean & Hispanic genealogy CLI')
    sub = p.add_subparsers(dest='cmd', required=True)

    p1 = sub.add_parser('parse-dual-surname', help='Parse Spanish or Portuguese/Brazilian dual surnames')
    p1.add_argument('--full-name', required=True, dest='full_name')
    p1.add_argument('--tradition', default='spanish', choices=['spanish', 'portuguese'])
    p1.add_argument('--output', required=True)

    p2 = sub.add_parser('route-country', help='Route Latin American, Caribbean & Converso research')
    p2.add_argument('--region', required=True, choices=list(COUNTRY_ROUTES.keys()))
    p2.add_argument('--country', default='')
    p2.add_argument('--output', required=True)

    args = p.parse_args()
    handlers = {'parse-dual-surname': cmd_parse_dual, 'route-country': cmd_route}
    result = handlers[args.cmd](args)
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(f'Wrote {args.output} ({args.cmd})')


if __name__ == '__main__':
    main()

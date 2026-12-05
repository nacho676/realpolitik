#!/usr/bin/env python3
"""Audit a folder of yearly HOI4 saves and write Markdown reports (read-only on the saves).

Usage:
    python herramientas/auditar_saves.py <folder_with_saves> [--out <report_folder>] [--procs 6]

Saves must be plain text (not ironman). Each save is read once and cached as JSON in
<out>/_cache, so re-running only parses new saves. Reports (Spanish):
    00_resumen.md          counts per year + list of saves
    01_fronteras.md        states that change owner between consecutive saves
    02_facciones.md        faction members per year, who joined/left, NATO vs reality
    03_ue_otan_euro.md     EU / NATO / euro membership per year vs reality
    04_lideres.md          leader and ruling-party changes per country
    05_guerras.md          war goals per year
    06_banderas_globales.md  dated global flags of the last save
    paises/<TAG>.md        per country: leaders, focuses completed (year first seen), dated flags
"""
import argparse
import glob
import json
import os
import re
import sys
from multiprocessing import Pool

PARTIES = ('democratic', 'communism', 'fascism', 'neutrality', 'nationalist')
KEEP_IDEAS = {'EU_member', 'NATO_member', 'euro', 'Major_Non_NATO_Ally', 'EU_pre_accession_assistance'}
# Top-level sections are lowercase; the game also writes country-tag blocks (e.g. "CAN={") at column 0 inside states.
SECTION = re.compile(r'^([a-z_]+)=\{')
NOISY_FLAG = re.compile(r'^(mdr_|GAME_RULE|spending_|md_applied|trade_agreement|mutual_investment|sp_|'
                        r'economic_project|space_|is_under_|recently_|has_intel|gpu_|public_ignored|'
                        r'energy_|update_|calculated_)|_flag$', re.I)

# Real-world membership for comparison (MD tags: SLO = Slovakia, SLV = Slovenia, ENG = United Kingdom).
NATO_1999 = set('USA CAN ENG FRA GER ITA BEL HOL LUX DEN NRY ICE POR SPR GRE TUR POL CZE HUN'.split())
NATO_JOINS = [(2004, 'BUL ROM SLO SLV EST LAT LIT'), (2009, 'ALB CRO'), (2017, 'MNT'), (2020, 'FYR'),
              (2023, 'FIN'), (2024, 'SWE')]
EU_1999 = set('AUS BEL DEN FIN FRA GER GRE IRE ITA LUX HOL POR SPR SWE ENG'.split())
EU_JOINS = [(2004, 'CYP CZE EST HUN LAT LIT MLT POL SLO SLV'), (2007, 'BUL ROM'), (2013, 'CRO')]
EU_LEAVES = [(2020, 'ENG')]


def real_set(base, joins, leaves, year):
    s = set(base)
    for y, tags in joins:
        if year >= y + (1 if y in (2023, 2024) else 0):  # 1 Jan of the year: spring/late joins not yet in
            s |= set(tags.split())
    for y, tags in leaves:
        if year > y:
            s -= set(tags.split())
    return s


def parse_save(path):
    out = dict(date=None, gflags=[], owners={}, ctrl={}, chars={}, countries={}, factions=[])
    section = None
    cur_state = cid = cur = None
    inpol = inideas = inflags = infocus_flags = inmem = False
    party = None
    fname = None
    with open(path, 'r', encoding='utf-8', errors='replace') as fh:
        for l in fh:
            if not l:
                continue
            c0 = l[0]
            if c0 not in '\t \r\n':
                if l.startswith('date="') and out['date'] is None:
                    out['date'] = l.split('"')[1]
                    continue
                m = SECTION.match(l)
                if m:
                    section = m.group(1)
                    if section == 'faction':
                        out['factions'].append({'icon': None, 'template': None, 'members': []})
                        inmem = False
                    elif section == 'countries':
                        cur = None
                if section in ('strategic_air',):
                    break
                continue
            if section == 'flags':
                m = re.match(r'^\t([^=\s]+)=\{$', l)
                if m:
                    fname = m.group(1)
                elif 'date="' in l and fname:
                    out['gflags'].append((l.split('"')[1], fname))
                    fname = None
            elif section == 'states':
                m = re.match(r'^\t(\d+)=\{$', l)
                if m:
                    cur_state = m.group(1)
                elif cur_state:
                    if l.startswith('\t\towner='):
                        out['owners'][cur_state] = l.split('"')[1]
                    elif l.startswith('\t\tcontroller='):
                        out['ctrl'][cur_state] = l.split('"')[1]
            elif section == 'character_manager':
                m = re.match(r'^\t\t\tid=\{ id=(\d+) type=73 \}', l)
                if m:
                    cid = m.group(1)
                elif cid and l.startswith('\t\t\tname="'):
                    out['chars'][cid] = l.split('"')[1]
                    cid = None
            elif section == 'countries':
                m = re.match(r'^\t([A-Za-z0-9_]+)=\{$', l)
                if m:
                    cur = m.group(1)
                    out['countries'][cur] = d = dict(parties={}, foc=[], flags=[], wg=[], ideas=[])
                    inpol = inideas = inflags = False
                    party = None
                    continue
                if cur is None:
                    continue
                d = out['countries'][cur]
                if inideas:
                    d['ideas'] += [t for t in l.split() if t in KEEP_IDEAS]
                    if '}' in l:
                        inideas = False
                    continue
                if l.startswith('\t\tpolitics={'):
                    inpol = True
                    continue
                if inpol:
                    if l.startswith('\t\t}'):
                        inpol = False
                        continue
                    m = re.match(r'^\t\t\t\t([a-z]+)=\{$', l)
                    if m and m.group(1) in PARTIES:
                        party = m.group(1)
                        d['parties'][party] = dict(pop=0.0, leaders=[])
                    elif party and l.startswith('\t\t\t\t\tpopularity='):
                        d['parties'][party]['pop'] = float(l.split('=')[1])
                    elif party and 'ideology="' in l:
                        d['parties'][party]['leaders'].append([l.split('"')[1], None])
                    elif party and 'character={ id=' in l and d['parties'][party]['leaders']:
                        d['parties'][party]['leaders'][-1][1] = re.search(r'id=(\d+)', l).group(1)
                    elif l.startswith('\t\t\truling_party='):
                        d['rp'] = l.split('=')[1].strip()
                    elif l.startswith('\t\t\tlast_election='):
                        d['le'] = l.split('"')[1]
                    elif l.startswith('\t\t\telections_allowed='):
                        d['ea'] = l.split('=')[1].strip()
                    elif l.startswith('\t\t\tideas={'):
                        inideas = True
                    continue
                if inflags:
                    if l.startswith('\t\t}'):
                        inflags = False
                        continue
                    m = re.match(r'^\t\t\t([^=\s]+)=\{$', l)
                    if m:
                        fname = m.group(1)
                    elif 'date="' in l and fname:
                        d['flags'].append((l.split('"')[1], fname))
                        fname = None
                    continue
                if l.startswith('\t\tflags={'):
                    inflags = True
                elif l.startswith('\t\t\tcompleted="'):
                    d['foc'].append(l.split('"')[1])
                elif l.startswith('\t\tcapital='):
                    d['capital'] = l.split('=')[1].strip()
                elif l.startswith('\t\tstability='):
                    d['stab'] = float(l.split('=')[1])
                elif l.startswith('\t\tcosmetic_tag='):
                    d['cos'] = l.split('"')[1]
                elif 'wargoaldata_actor="' in l:
                    d['wg'].append([l.split('"')[1], None])
                elif 'wargoaldata_recipient="' in l and d['wg']:
                    d['wg'][-1][1] = l.split('"')[1]
            elif section == 'faction':
                fac = out['factions'][-1]
                if l.startswith('\ticon="'):
                    fac['icon'] = l.split('"')[1]
                elif l.startswith('\ttemplate="'):
                    fac['template'] = l.split('"')[1]
                elif l.startswith('\tmembers={'):
                    inmem = True
                elif inmem:
                    m = re.match(r'^\t\t"([A-Za-z0-9_]+)"', l)
                    if m:
                        fac['members'].append(m.group(1))
                    elif l.startswith('\t}'):
                        inmem = False
    return out


def load(path, cache_dir):
    st = os.stat(path)
    cp = os.path.join(cache_dir, '%s_%d_%d.json' % (os.path.basename(path), st.st_size, int(st.st_mtime)))
    if os.path.exists(cp):
        with open(cp, 'r', encoding='utf-8') as f:
            return json.load(f)
    data = parse_save(path)
    with open(cp, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return data


def _worker(a):
    path, cache_dir = a
    d = load(path, cache_dir)
    return path, d['date']


def year_of(date):
    return int(date.split('.')[0])


def date_key(s):
    return tuple(int(p) for p in s.split('.'))


def leader(d, c):
    cd = d['countries'].get(c)
    if not cd:
        return None
    p = cd.get('rp')
    ls = cd['parties'].get(p, {}).get('leaders') if p else None
    if not ls:
        return None
    return d['chars'].get(ls[0][1], '?') if ls[0][1] else '?'


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('folder')
    ap.add_argument('--out')
    ap.add_argument('--procs', type=int, default=6)
    a = ap.parse_args()
    out = a.out or os.path.join(a.folder, 'informe')
    cache = os.path.join(out, '_cache')
    os.makedirs(cache, exist_ok=True)
    paths = sorted(glob.glob(os.path.join(a.folder, '*.hoi4')))
    if not paths:
        sys.exit('No .hoi4 files in ' + a.folder)
    with Pool(a.procs) as p:
        dates = dict(p.map(_worker, [(x, cache) for x in paths]))
    saves = sorted(((year_of(dt), dt, pth) for pth, dt in dates.items() if dt), key=lambda x: date_key(x[1]))
    D = {}
    for y, dt, pth in saves:
        D[dt] = load(pth, cache)
    keys = [dt for _, dt, _ in saves]
    years = {dt: year_of(dt) for dt in keys}
    last = D[keys[-1]]

    # 00 summary
    L = ['# Auditoría de saves', '', '| Fecha | Archivo | Países con estados | Miembros UE | Miembros OTAN (idea) |', '|---|---|---|---|---|']
    for y, dt, pth in saves:
        d = D[dt]
        n = len(set(d['owners'].values()))
        eu = sum(1 for c in d['countries'].values() if 'EU_member' in c['ideas'])
        na = sum(1 for c in d['countries'].values() if 'NATO_member' in c['ideas'])
        L.append('| %s | %s | %d | %d | %d |' % (dt, os.path.basename(pth), n, eu, na))
    write(os.path.join(out, '00_resumen.md'), '\n'.join(L) + '\n')

    # 01 borders
    L = ['# Cambios de dueño de estados entre saves consecutivos', '',
         'Se cuentan los estados cuyo dueño cambió. Ids de estado entre paréntesis (hasta 8).', '']
    for i in range(1, len(keys)):
        a0, b0 = D[keys[i - 1]], D[keys[i]]
        ch = {}
        for s, o in b0['owners'].items():
            if a0['owners'].get(s) != o:
                ch.setdefault((a0['owners'].get(s), o), []).append(s)
        L.append('## %s -> %s: %d estados' % (keys[i - 1].split('.')[0], keys[i].split('.')[0], sum(map(len, ch.values()))))
        for (f, t), ss in sorted(ch.items(), key=lambda x: -len(x[1])):
            L.append('- %s -> %s: %d (%s)' % (f, t, len(ss), ', '.join(ss[:8])))
        L.append('')
    L += ['## Países sin estados al final (existían al principio)', '',
          ', '.join(sorted(set(D[keys[0]]['owners'].values()) - set(last['owners'].values()))), '',
          '## Países nuevos al final', '',
          ', '.join(sorted(set(last['owners'].values()) - set(D[keys[0]]['owners'].values()))), '']
    write(os.path.join(out, '01_fronteras.md'), '\n'.join(L))

    # 02 factions
    L = ['# Facciones por año', '', 'Se muestra solo cuando cambia la lista. "Entran" y "salen" respecto del save anterior.', '']
    prev = {}
    for dt in keys:
        d = D[dt]
        cur = {(f['icon'] or '?', f['template'] or '?'): sorted(f['members']) for f in d['factions']}
        for k, mem in cur.items():
            old = prev.get(k)
            if old is None:
                L.append('## %s — %s (nueva)' % (dt.split('.')[0], k[0]))
                L.append('Miembros (%d): %s' % (len(mem), ' '.join(mem)))
            elif old != mem:
                L.append('## %s — %s' % (dt.split('.')[0], k[0]))
                L.append('Entran: %s | Salen: %s | Total: %d' % (
                    ' '.join(sorted(set(mem) - set(old))) or '-', ' '.join(sorted(set(old) - set(mem))) or '-', len(mem)))
        for k in set(prev) - set(cur):
            L.append('## %s — %s (desaparece)' % (dt.split('.')[0], k[0]))
        prev = cur
        L.append('')
    write(os.path.join(out, '02_facciones.md'), '\n'.join(L))

    # 03 EU / NATO / euro
    L = ['# UE, OTAN y euro por año (1 de enero) contra la realidad', '',
         'UE y euro salen de las ideas `EU_member` y `euro`; OTAN de la facción con ícono nato más grande.', '']
    for dt in keys:
        d = D[dt]
        y = years[dt]
        eu = {t for t, c in d['countries'].items() if 'EU_member' in c['ideas']}
        ez = {t for t, c in d['countries'].items() if 'euro' in c['ideas']}
        natos = [f for f in d['factions'] if 'nato' in (f['icon'] or '')]
        nato = set(max(natos, key=lambda f: len(f['members']))['members']) if natos else set()
        reu = real_set(EU_1999, EU_JOINS, EU_LEAVES, y)
        rna = real_set(NATO_1999, NATO_JOINS, [], y)
        L.append('## %d' % y)
        L.append('- UE: %d (real %d). Sobran: %s. Faltan: %s' % (len(eu), len(reu), ' '.join(sorted(eu - reu)) or '-', ' '.join(sorted(reu - eu)) or '-'))
        L.append('- OTAN: %d (real %d). Sobran: %s. Faltan: %s' % (len(nato), len(rna), ' '.join(sorted(nato - rna)) or '-', ' '.join(sorted(rna - nato)) or '-'))
        L.append('- Euro: %d países: %s' % (len(ez), ' '.join(sorted(ez))))
        L.append('')
    write(os.path.join(out, '03_ue_otan_euro.md'), '\n'.join(L))

    # 04 leaders
    tags = sorted(set(last['owners'].values()) | set(D[keys[0]]['owners'].values()))
    L = ['# Líderes y partido gobernante: cambios por país', '',
         'Formato: año (1 de enero en que se ve el cambio): líder [partido gobernante]. Revisar a mano contra la historia.', '']
    for t in tags:
        seq = []
        lastv = None
        for dt in keys:
            d = D[dt]
            cd = d['countries'].get(t)
            if not cd:
                continue
            v = (leader(d, t), cd.get('rp'))
            if v != lastv:
                seq.append('%d: %s [%s]' % (years[dt], v[0], v[1]))
                lastv = v
        L.append('- **%s** — %s' % (t, ' → '.join(seq)))
    write(os.path.join(out, '04_lideres.md'), '\n'.join(L) + '\n')

    # 05 wars
    L = ['# Metas de guerra por año', '', 'Pares actor -> objetivo. "Nuevas" y "terminadas" respecto del save anterior.', '']
    prevw = set()
    for dt in keys:
        d = D[dt]
        cur = {(c, w[1]) for c, cd in d['countries'].items() for w in cd['wg']}
        L.append('## %d' % years[dt])
        L.append('- Nuevas: ' + (', '.join('%s->%s' % x for x in sorted(cur - prevw)) or '-'))
        L.append('- Terminadas: ' + (', '.join('%s->%s' % x for x in sorted(prevw - cur)) or '-'))
        occ = {}
        for s, c in d['ctrl'].items():
            if c != d['owners'].get(s):
                occ[(d['owners'].get(s), c)] = occ.get((d['owners'].get(s), c), 0) + 1
        L.append('- Estados ocupados: ' + (', '.join('%s por %s x%d' % (k[0], k[1], n) for k, n in sorted(occ.items())) or '-'))
        L.append('')
        prevw = cur
    write(os.path.join(out, '05_guerras.md'), '\n'.join(L))

    # 06 global flags
    L = ['# Banderas globales con fecha (del último save)', '']
    for dt, n in sorted(last['gflags'], key=lambda x: date_key(x[0])):
        L.append('- %s %s' % (dt, n))
    write(os.path.join(out, '06_banderas_globales.md'), '\n'.join(L) + '\n')

    # per country
    for t in tags:
        L = ['# %s' % t, '']
        L.append('## Líder y partido por año')
        lastv = None
        for dt in keys:
            cd = D[dt]['countries'].get(t)
            if not cd:
                continue
            v = (leader(D[dt], t), cd.get('rp'))
            if v != lastv:
                L.append('- %d: %s [%s] estab=%.2f' % (years[dt], v[0], v[1], cd.get('stab', 0)))
                lastv = v
        L += ['', '## Enfoques completados (año en que aparecen por primera vez)']
        seen = set()
        for dt in keys:
            cd = D[dt]['countries'].get(t)
            if not cd:
                continue
            new = [f for f in cd['foc'] if f not in seen]
            if new:
                L.append('- %d: %s' % (years[dt], ', '.join(new)))
                seen |= set(new)
        L += ['', '## Banderas con fecha (último save, sin ruido)']
        cd = last['countries'].get(t)
        if cd:
            for dt, n in sorted(cd['flags'], key=lambda x: date_key(x[0])):
                if not NOISY_FLAG.search(n):
                    L.append('- %s %s' % (dt, n))
        L += ['', '## Estados que tuvo (primer y último save)']
        o0 = sorted(s for s, o in D[keys[0]]['owners'].items() if o == t)
        o1 = sorted(s for s, o in last['owners'].items() if o == t)
        L.append('- %s: %d estados; %s: %d estados' % (keys[0].split('.')[0], len(o0), keys[-1].split('.')[0], len(o1)))
        write(os.path.join(out, 'paises', t + '.md'), '\n'.join(L) + '\n')
    print('Listo: %d saves, %d países -> %s' % (len(keys), len(tags), out))


if __name__ == '__main__':
    main()

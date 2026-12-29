# Generates common/scripted_effects/mdr_ai_elections.txt: the party that really governs each country by date.
# MD party index: 1 conservative, 2 liberal, 3 social democrat (the rest in the CLAUDE.md of the mod and in MD's party localisation).
# Edit T, then run: python herramientas/make_ai_elections.py   (--ver lists what each election of the game will give)
# Governments of national unity or technocrats keep the previous party; populist and nationalist governments are mapped to the closest
# conventional party. Where MD has no slot for a real party (Correa, Macron, most Panama parties) the country keeps MD's own result.
# The generator adds the margin itself (fechas_voto.py): the rows hold real vote days only, and it stops if a row does not look like one.
import datetime, glob, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fechas_voto as F

HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, '..', '..', 'Millennium-Dawn-2.0.3', 'history', 'countries')

# Each row is 'year.month.day:slot'. It is the day of the VOTE that brought that party in, never the day it took office.
# A leading * marks a row that is not a vote (coup, no-confidence, coalition swap, or a party fixed for the whole game).
T = {
    'USA': '2000.11.7:1 2008.11.4:2 2016.11.8:1 2020.11.3:2 2024.11.5:1',
    'ENG': '2010.5.6:1 2024.7.4:3',
    'FRA': '2012.5.6:3 2017.5.7:2',
    'GER': '2005.9.18:1 2021.9.26:3 2025.2.23:1',
    'ITA': '2001.5.13:1 2006.4.9:3 2008.4.13:1 *2011.11.16:0 2013.2.24:3 2018.3.4:5 *2021.2.13:0 2022.9.25:20',
    'SPR': '2004.3.14:3 2011.11.20:1 *2018.6.2:3',
    'CAN': '2006.1.23:1 2015.10.19:2',
    'AST': '2007.11.24:3 2013.9.7:1 2022.5.21:3',
    'JAP': '2009.8.30:2 2012.12.16:1',
    'POL': '2001.9.23:3 2005.9.25:1 2007.10.21:2 2015.10.25:1 2023.10.15:2',
    'HOL': '2002.5.15:1 2010.6.9:2',
    'BEL': '2007.6.10:1 2010.6.13:3 2014.5.25:2 2024.6.9:1',
    'DEN': '2001.11.20:2 2011.9.15:3 2015.6.18:2 2019.6.5:3',
    'SWE': '2006.9.17:1 2014.9.14:3 2022.9.11:1',
    'NRY': '2005.9.12:3 2013.9.9:1 2021.9.13:3',
    'FIN': '2003.3.16:14 2011.4.17:2 2015.4.19:14 2019.4.14:3 2023.4.2:2',
    'POR': '2002.3.17:1 2005.2.20:3 2011.6.5:1 2015.10.4:3 2024.3.10:1',
    'GRE': '2004.3.7:1 2009.10.4:3 2012.6.17:1 2015.1.25:3 2019.7.7:1',
    'AUS': '*2000.2.4:1 2006.10.1:3 2017.10.15:1',
    'CZE': '2006.6.3:1 2013.10.26:3 2017.10.21:13 2021.10.9:1 2025.10.4:13',
    'HUN': '2002.4.21:3 2010.4.25:14',
    # 2009.11 to 2025: governments that changed in parliament.
    'ROM': '2000.11.26:3 2004.11.28:2 2008.11.30:14 *2012.5.7:3 *2019.11.4:2 *2023.6.15:3 *2025.6.23:2',
    # 2021.4.4 repeats the party in power: it tells the game election of April 2021 that a real vote was right there.
    'BUL': '2001.6.17:2 2005.6.25:3 2009.7.5:0 2013.5.12:3 2014.10.5:0 2021.4.4:0 2021.11.14:2 2024.10.27:0',
    'SLO': '2006.6.17:3 2010.6.12:2 2012.3.10:3 2020.2.29:1 2023.9.30:3',
    'SLV': '2004.10.3:14 2008.9.21:3 2011.12.4:14 *2013.3.20:2 2014.7.13:0 *2020.3.13:14 2022.4.24:2',
    'CRO': '2003.11.23:1 2011.12.4:3 2016.9.11:1',
    'EST': '*2002.1.28:2 2003.3.2:16 *2005.4.12:2',
    'LIT': '*2001.7.5:3 2008.10.26:14 2012.10.28:3 2020.10.25:14 2024.10.27:3',
    'ISR': '2001.2.6:1 2006.3.28:1 2009.2.10:1 2021.3.23:2 2022.11.1:1',
    'KOR': '2002.12.19:3 2007.12.19:1 2017.5.9:3 2022.3.9:1 2025.6.3:3',
    'TAI': '2000.3.18:2 2008.3.22:1 2016.1.16:2',
    'TUR': '2002.11.3:12',
    'NZL': '2008.11.8:1 2017.9.23:3 2023.10.14:1',
    'BRA': '2002.10.6:5 *2016.5.12:15 2018.10.7:20 2022.10.2:5',
    'ARG': '*2002.1.2:13 2003.4.27:6 2015.10.25:1 2019.10.27:6 2023.10.22:16',
    'MEX': '2000.7.2:1 2012.7.1:2 2018.7.1:5',
    'CHL': '2006.1.15:18 2010.1.17:2 2013.12.15:18 2017.12.17:2 2021.12.19:18 2025.12.14:1',
    'COL': '2002.5.26:1 2010.6.20:18 2018.6.17:20 2022.6.19:3',
    'PRU': '2001.6.3:2 2006.6.4:5 2011.6.5:18 2016.6.5:2',
    # Added with the party audit of the 2000-2023 run: MD starts these three in a state the real world did not have.
    # Uruguay has no conservative party in MD's 2000 array (a target with no popularity cannot win), so only the Colorado and Frente Amplio eras.
    'URG': '*2000.1.1:2 2004.10.31:5',
    'SIN': '*2000.1.1:1',
    'SWI': '*2000.1.1:20',
    # Asia, Africa, Americas and the rest of Europe. Party indices are the ones each country has in MD's 2000 setup (history/countries):
    # India's BJP is 14 (neutral conservatism) and Congress 3; ANC, FRELIMO, MPLA, SWAPO, ZANU-PF and CCM are fixed because MD would
    # otherwise let an opposition win. A single row from 2000.1.1 pins one party for the whole period.
    'RAJ': '2004.5.13:3 2014.5.16:14',
    'IND': '*2001.7.23:5 2004.9.20:14 2014.7.9:5 2024.2.14:6',
    'PHI': '*2001.1.20:1 2010.5.10:2 2016.5.9:5 2022.5.9:0',
    'SIA': '2001.1.6:18 *2006.9.19:13 *2008.12.17:1 2011.7.3:18 *2014.5.22:13 2023.5.14:18',
    'MAY': '2018.5.9:3 *2020.3.1:20 2022.11.19:3',
    'BAN': '2001.10.1:20 2008.12.29:6',
    'SRI': '2001.12.5:14 2004.4.2:18 2015.1.8:14 2019.11.16:18',
    'SAF': '*2000.1.1:5',
    'NIG': '*2000.1.1:14',
    'GAH': '2000.12.28:1 2008.12.28:3 2016.12.7:1 2024.12.7:3',
    'KEN': '*2000.1.1:14 2013.3.4:20',
    'SEN': '2000.3.19:2',
    'BOT': '*2000.1.1:14',
    'ZAM': '*2000.1.1:3 2011.9.20:18 2021.8.12:2',
    'MOZ': '*2000.1.1:5',
    'AGL': '*2000.1.1:5',
    'NAM': '*2000.1.1:5',
    'ZIM': '*2000.1.1:5',
    'TNZ': '*2000.1.1:18',
    'ETH': '*2000.1.1:5',
    'ECU': '2006.11.26:5 2017.4.2:2 2021.4.11:14',   # PAIS left wing is slot 5, its right-wing split slot 2, PSC slot 14
    'BOL': '2005.12.18:5 *2019.11.12:1 2020.10.18:5 2025.10.19:1',
    'COS': '2002.4.7:1 2006.2.5:2 2014.4.6:3',
    'DOM': '2000.5.16:3 2004.5.16:2 2020.7.5:18',
    'PAR': '2008.4.20:2 2013.4.21:14',
    'IRE': '2011.2.25:14 2020.2.8:1',
    'ICE': '2009.4.25:3 2013.4.27:15 2016.10.29:1 2017.10.28:18 2024.11.30:3',
    'LUX': '*2000.1.1:14 2013.10.20:2 2023.10.8:14',
    'MLT': '2013.3.9:3',
    'CYP': '2003.2.16:0 2008.2.24:4 2013.2.24:1',
    'ALB': '2005.7.3:1 2013.6.23:3',
    'SER': '2000.12.23:2 2003.12.28:14 2008.5.11:2 2012.5.6:13',
    'FYR': '2002.9.15:3 2006.7.5:20 2016.12.11:3 2024.5.8:20',
    'MNT': '*2000.1.1:15 2020.8.30:14',
    # The rest of the Americas (no micro-islands), Europe, Middle East and Asia. Authoritarian or dominant-party countries get one row
    # so an AI election never flips them. Iran: 8 moderate Shia, 9 hardline Shia (MD's own indices).
    'PER': '2005.6.24:9 2013.6.14:8 2021.6.18:9 2024.7.5:8',
    'SYR': '*2000.1.1:14',
    'YEM': '*2000.1.1:0',
    'AFG': '*2002.6.19:0 *2021.8.15:12',
    'PAK': '2008.2.18:3 2013.5.11:6 2018.7.25:20 *2022.4.11:6',
    'KAZ': '*2000.1.1:7',
    'KYR': '*2000.1.1:7',
    'CBD': '*2000.1.1:7',
    'MON': '2012.6.28:2 2016.6.29:4',
    'TIM': '*2000.1.1:18',
    'GEO': '*2000.1.1:7',
    'ARM': '*2018.5.8:2',
    'AZE': '*2000.1.1:13',
    'VEN': '*2000.1.1:5',
    'GUA': '2003.12.28:1 2007.11.4:3 2011.11.6:2 2015.10.25:1',
    'ELS': '2009.3.15:5 2019.2.3:1',
    'HON': '2001.11.25:20 2005.11.27:2 2009.11.29:20 2021.11.28:2',
    'NIC': '2001.11.4:2 2006.11.5:5',
    'GUY': '2015.5.11:3 2020.3.2:5',
    'SUR': '*2000.1.1:18',
    'LAT': '*2000.1.1:13',
    'SOV': '*2000.1.1:6',
    'BLR': '*2000.1.1:6',
    'UKR': '*2000.1.1:14',
    # 2009.4.5 repeats the party in power (a real vote three months after the game's).
    'MLV': '2001.2.25:4 2009.4.5:4 2009.7.29:18',
    'BOS': '*2000.1.1:1',
    'KOS': '2007.11.17:14 2021.2.14:18',
    # Egypt: NDP (0) until 2011, SCAF (22), Muslim Brotherhood (12) 2012-13, army again, then Sisi (alt of slot 0). Algeria FLN (7),
    # Morocco's palace party (0), Uganda NRM, Togo RPT and Cameroon CPDM are one-party fixtures. Tunisia: RCD (0), Ennahda (12) 2011,
    # Nidaa Tounes (2) 2014. Myanmar: Tatmadaw (22), USDA (20) 2010, NLD (16) 2015, Tatmadaw 2021.
    'EGY': '*2000.1.1:0 *2011.2.11:22 2012.6.17:12 *2013.7.3:22 2014.5.28:0',
    'ALG': '*2000.1.1:7',
    'MOR': '*2000.1.1:0',
    'TUN': '*2000.1.1:0 2011.10.23:12 2014.10.26:2',
    'UGA': '*2000.1.1:13',
    'SUD': '*2000.1.1:13 *2019.4.11:22',
    'TOG': '*2000.1.1:13',
    'CAM': '*2000.1.1:0',
    'CHA': '*2000.1.1:13',
    'BRM': '*2000.1.1:22 2010.11.7:20 2015.11.8:16 *2021.2.1:22',
}

# Weekday of national votes (0 Monday ... 6 Sunday); weekend if not listed. A row on another day is almost always the date the new
# government took office, which is the error this table had: the AI brought back the old government and every change came one election late.
DAYS = {'USA': (1,), 'ENG': (3,), 'CAN': (0,), 'HOL': (2,), 'DEN': (1, 2, 3), 'NRY': (0, 5, 6), 'IRE': (4, 5), 'ISR': (1, 2),
        'KOR': (1, 2, 3), 'IND': (0, 2), 'PHI': (0,), 'MAY': (2, 5), 'BAN': (0, 3), 'SRI': (2, 3, 4, 5), 'GAH': (2, 3, 5, 6),
        'KEN': (0,), 'ZAM': (1, 3), 'DOM': (1, 6), 'BOL': (6,), 'GUY': (0,), 'PAK': (0, 2, 5), 'MON': (2, 3), 'MLV': (2, 6),
        'EGY': (2, 6), 'PER': (4,), 'BUL': (5, 6), 'RAJ': (3, 4), 'FYR': (2, 6), 'MNT': (6,)}


def rows_of(tag):
    out = []
    for item in T[tag].split():
        d, p = item.lstrip('*').split(':')
        out.append((d, int(p), not item.startswith('*')))
    return out


def game_calendar(tag):
    """Election dates of the 2000 start, from MD's history."""
    found = glob.glob(os.path.join(MD, tag + ' - *.txt')) or glob.glob(os.path.join(MD, tag + '*.txt'))
    if not found:
        sys.exit('no MD history for ' + tag)
    s = re.sub(r'#[^\n]*', '', open(found[0], encoding='utf-8-sig', errors='replace').read())
    s = re.split(r'\n20(?:1|2)\d\.\d+\.\d+\s*=\s*\{', s)[0]
    last = re.search(r'last_election\s*=\s*"?([\d.]+)', s)
    freq = re.search(r'election_frequency\s*=\s*(\d+)', s)
    return F.calendar(last[1], int(freq[1])) if last and freq else []


def check():
    """Rows that are not a vote day, and rows out of step with the 2020 table (a second, independent list of real votes)."""
    bad = []
    for tag in T:
        rows = rows_of(tag)
        if [F.date(d) for d, _, _ in rows] != sorted(F.date(d) for d, _, _ in rows):
            bad.append(f'{tag}: filas fuera de orden')
        for d, _, vote in rows:
            day = datetime.date(*F.date(d)).weekday()
            if vote and day not in DAYS.get(tag, (5, 6)):
                bad.append(f'{tag} {d}: no es un dia de votacion; poner el dia del voto, no el de la asuncion (o * si no fue un voto)')
    src = open(os.path.join(HERE, 'politica_2020.py'), encoding='utf-8').read().split("COUNTRIES = '''")[1].split("'''")[0]
    today = F.months(F.date(TODAY))
    for line in src.splitlines():
        p = line.split('|')
        if len(p) < 8 or p[0] not in T or p[5] == '-':
            continue
        for d, s in (e.split(':') for e in p[5].split()):
            v = F.months(F.date(d))
            if v > today:
                continue
            votes = [(d2, F.months(F.date(d2))) for d2, _, vote in rows_of(p[0]) if vote]
            if any(abs(x - v) <= 2.5 for _, x in votes):   # the same election (first round and runoff)
                continue
            bad += [f'{p[0]} {d2}: la tabla de 2020 dice que se voto el {d}' for d2, x in votes if 2.5 < x - v <= 8]
    return bad


def build():
    """{tag: [(date from which it applies, party)]} and the game elections of each listed country."""
    out, cal = {}, {}
    for tag in T:
        cal[tag] = game_calendar(tag)
        votes = [d for d, _, vote in rows_of(tag) if vote]
        out[tag] = [(F.start(d, votes, cal[tag]) if vote else d, p) for d, p, vote in rows_of(tag)]
        if [F.date(d) for d, _ in out[tag]] != sorted(F.date(d) for d, _ in out[tag]):
            sys.exit(f'{tag}: las fechas calculadas quedan fuera de orden: {out[tag]}')
    return out, cal


TODAY = '2026.12.28'
errors = check()
if errors:
    print('\n'.join(errors))
    sys.exit(f'{len(errors)} filas mal fechadas: no se genera nada.')
ROWS, CAL = build()
if '--ver' in sys.argv:
    for tag in T:
        got = []
        for d in CAL[tag]:
            party = None
            for start, p in ROWS[tag]:
                if F.months(F.date(start)) < d + 0.4:   # MD counts about 12 days after the date
                    party = p
            got.append(f'{F.text(d).rsplit(".", 1)[0]}:{"-" if party is None else party}')
        print(tag, ' '.join(got))
    sys.exit()

HEADER = """# Elections of AI countries until 2030: the party that really governs on that date (generated by herramientas/make_ai_elections.py).
# Sets the temp variable mdr_target_party to the MD party index (1 conservative, 2 liberal, 3 social democrat).
# Countries not listed are not touched at all (MD counts their vote on its own); a listed country after its last row keeps the party in power. Rows run in date order, the last one that applies wins.
# Governments of national unity or technocrats keep the previous party; populist and nationalist governments are mapped to the closest
# conventional party, so that an AI never drifts out of its alliances by an election.
mdr_ai_election_target = {
	set_temp_variable = { mdr_target_party = ruling_party }
"""

out = [HEADER.rstrip('\n')]
for tag, rows in ROWS.items():
    out.append('\tif = {\n\t\tlimit = { original_tag = %s }' % tag)
    for d, p in rows:
        out.append('\t\tif = { limit = { date > %s } set_temp_variable = { mdr_target_party = %d } }' % (d, p))
    out.append('\t}')
out.append('\t# The 2020 start follows its own table, by the date of each vote (herramientas/politica_2020.py).')
out.append('\tif = { limit = { mdr_start_2020 = yes } mdr_2020_election_target = yes }')
out += ['\t# Al Gore won in 2000: from there on, his own rule (make_gore.py).', '\tif = { limit = { original_tag = USA has_country_flag = mdr_gore_path } mdr_gore_election_target = yes }']
# Paths chosen with the game rule (caminos_ia_tabla.py): their own winners, in both starts.
import caminos_ia
PATH_ROWS, PATH_TRIGGERS = caminos_ia.rows()
out += ['\t# Paths of the AI chosen with a game rule (herramientas/caminos_ia_tabla.py).'] + PATH_ROWS
out.append('}\n')

# Trigger for the hidden event mdr_ai.3: only listed countries are held, the rest keep MD's own election.
trig = ['# Countries with a row in mdr_ai_election_target (generated by herramientas/make_ai_elections.py). Only these get the vote held.',
        'mdr_ai_election_listed = {', '\tOR = {']
for tag in T:
    trig.append('\t\toriginal_tag = %s' % tag)
trig += PATH_TRIGGERS + ['\t\tAND = { mdr_start_2020 = yes mdr_2020_election_listed = yes }', '\t}', '}\n']
tpath = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'common', 'scripted_triggers', 'mdr_ai_elections.txt')
with open(tpath, 'w', encoding='utf-8', newline='') as f:
    f.write('\n'.join(trig))
print('written', tpath)

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'common', 'scripted_effects', 'mdr_ai_elections.txt')
with open(path, 'w', encoding='utf-8', newline='') as f:
    f.write('\n'.join(out))
print('written', path)

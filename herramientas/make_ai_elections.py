# Generates common/scripted_effects/mdr_ai_elections.txt: the party that really governs each country by date.
# MD party index: 1 conservative, 2 liberal, 3 social democrat. Hungary uses 14 (neutrality conservatism), as MD does. Edit T, then run: python herramientas/make_ai_elections.py
# Rows run in date order, the last one that applies wins. Governments of national unity or technocrats keep the previous
# party; populist and nationalist governments are mapped to the closest conventional party.
import os

T = {
    'USA': [('2001.1.20', 1), ('2009.1.20', 2), ('2017.1.20', 1), ('2021.1.20', 2), ('2025.1.20', 1)],
    'ENG': [('2010.5.11', 1), ('2024.7.5', 3)],
    'FRA': [('2012.5.15', 3), ('2017.5.14', 2)],
    'GER': [('2005.11.22', 1), ('2021.12.8', 3), ('2025.5.6', 1)],
    'ITA': [('2001.6.11', 1), ('2006.5.17', 3), ('2008.5.8', 1), ('2013.4.28', 3), ('2022.10.22', 1)],
    'SPR': [('2004.4.17', 3), ('2011.12.21', 1), ('2018.6.2', 3)],
    'CAN': [('2006.2.6', 1), ('2015.11.4', 2)],
    'AST': [('2007.12.3', 3), ('2013.9.18', 1), ('2022.5.23', 3)],
    'JAP': [('2009.9.16', 2), ('2012.12.26', 1)],
    'POL': [('2001.10.19', 3), ('2005.10.31', 1), ('2007.11.16', 2), ('2015.11.16', 1), ('2023.12.13', 2)],
    'HOL': [('2002.7.22', 1), ('2010.10.14', 2)],
    'BEL': [('2008.3.20', 1), ('2011.12.6', 3), ('2014.10.11', 2), ('2025.2.3', 1)],
    'DEN': [('2001.11.27', 2), ('2011.10.3', 3), ('2015.6.28', 2), ('2019.6.27', 3)],
    'SWE': [('2006.10.6', 1), ('2014.10.3', 3), ('2022.10.18', 1)],
    'NRY': [('2005.10.17', 3), ('2013.10.16', 1), ('2021.10.14', 3)],
    'FIN': [('2003.4.17', 2), ('2011.6.22', 1), ('2015.5.29', 2), ('2019.6.6', 3), ('2023.6.20', 1)],
    'POR': [('2002.4.6', 1), ('2005.3.12', 3), ('2011.6.21', 1), ('2015.11.26', 3), ('2024.4.2', 1)],
    'GRE': [('2004.3.10', 1), ('2009.10.6', 3), ('2012.6.20', 1), ('2015.1.26', 3), ('2019.7.8', 1)],
    'AUS': [('2000.2.4', 1), ('2007.1.11', 3), ('2017.12.18', 1)],
    'CZE': [('2006.9.4', 1), ('2014.1.29', 3), ('2017.12.13', 2), ('2021.12.17', 1), ('2025.12.9', 2)],
    'HUN': [('2002.5.27', 3), ('2010.5.29', 14)],
    'ROM': [('2000.12.28', 3), ('2004.12.28', 2), ('2008.12.22', 1), ('2012.5.7', 3), ('2019.11.4', 2), ('2023.6.15', 3), ('2025.6.23', 2)],
    'BUL': [('2001.7.24', 2), ('2005.8.16', 3), ('2009.7.27', 1), ('2013.5.29', 3), ('2014.11.7', 1), ('2021.12.13', 2), ('2025.1.16', 1)],
    'SLO': [('2006.7.4', 3), ('2010.7.8', 2), ('2012.4.4', 3), ('2020.3.21', 1), ('2023.10.25', 3)],
    'SLV': [('2004.11.3', 1), ('2008.11.21', 3), ('2012.2.10', 1), ('2013.3.20', 3), ('2014.9.18', 2), ('2020.3.13', 1), ('2022.6.1', 2)],
    'CRO': [('2003.12.23', 1), ('2011.12.23', 3), ('2016.10.19', 1)],
    'EST': [('2002.1.28', 2)],
    'LIT': [('2001.7.5', 3), ('2008.12.9', 1), ('2012.12.13', 3), ('2020.12.11', 1), ('2024.12.12', 3)],
    'ISR': [('2001.3.7', 1), ('2006.5.4', 2), ('2009.3.31', 1), ('2021.6.13', 2), ('2022.12.29', 1)],
    'KOR': [('2003.2.25', 3), ('2008.2.25', 1), ('2017.5.10', 3), ('2022.5.10', 1), ('2025.6.4', 3)],
    'TAI': [('2000.5.20', 2), ('2008.5.20', 1), ('2016.5.20', 2)],
    'TUR': [('2002.11.19', 1)],
    'NZL': [('2008.11.19', 1), ('2017.10.26', 3), ('2023.11.27', 1)],
    'BRA': [('2003.1.1', 3), ('2016.5.12', 2), ('2019.1.1', 1), ('2023.1.1', 3)],
    'ARG': [('2015.12.10', 1), ('2019.12.10', 3), ('2023.12.10', 1)],
    'MEX': [('2000.12.1', 1), ('2012.12.1', 2), ('2018.12.1', 3)],
    'CHL': [('2010.3.11', 1), ('2014.3.11', 3), ('2018.3.11', 1), ('2022.3.11', 3), ('2026.3.11', 1)],
    'COL': [('2002.8.7', 1), ('2010.8.7', 2), ('2018.8.7', 1), ('2022.8.7', 3)],
    'PRU': [('2001.7.28', 2), ('2006.7.28', 3), ('2016.7.28', 2), ('2021.7.28', 3)],
    # Added with the party audit of the 2000-2023 run: MD starts these three in a state the real world did not have.
    # Uruguay has no conservative party in MD's 2000 array (a target with no popularity cannot win), so only the Colorado and Frente Amplio eras.
    'URG': [('2000.1.1', 2), ('2005.3.1', 3)],
    'SIN': [('2000.1.1', 1)],
    'SWI': [('2000.1.1', 1)],
    # Added 3 December 2026: Asia, Africa, Americas and the rest of Europe. Party indices are the ones each country has in MD's 2000 setup
    # (history/countries): India's BJP is 14 (neutral conservatism) and Congress 3; ANC, FRELIMO, MPLA, SWAPO, ZANU-PF and CCM are fixed
    # because MD would otherwise let an opposition win. A single row from 2000.1.1 pins one party for the whole period.
    'RAJ': [('2004.5.22', 3), ('2014.5.26', 14)],
    'IND': [('2000.1.1', 1)],
    'PHI': [('2001.1.20', 1), ('2010.6.30', 2), ('2016.6.30', 1)],
    'SIA': [('2001.2.9', 20), ('2006.9.19', 1), ('2011.8.5', 20), ('2014.5.22', 1), ('2023.8.22', 20)],
    'MAY': [('2018.5.10', 3), ('2020.3.1', 20), ('2022.11.24', 3)],
    'BAN': [('2001.10.10', 20), ('2009.1.6', 6)],
    'SRI': [('2001.12.5', 14), ('2004.4.2', 18), ('2015.1.9', 14), ('2019.11.18', 18)],
    'SAF': [('2000.1.1', 5)],
    'NIG': [('2000.1.1', 14)],
    'GAH': [('2001.1.7', 1), ('2009.1.7', 3), ('2017.1.7', 1), ('2025.1.7', 3)],
    'KEN': [('2000.1.1', 14)],
    'SEN': [('2000.4.1', 2), ('2012.4.2', 18)],
    'BOT': [('2000.1.1', 14)],
    'ZAM': [('2000.1.1', 3), ('2021.8.24', 2)],
    'MOZ': [('2000.1.1', 5)],
    'AGL': [('2000.1.1', 5)],
    'NAM': [('2000.1.1', 5)],
    'ZIM': [('2000.1.1', 5)],
    'TNZ': [('2000.1.1', 18)],
    'ETH': [('2000.1.1', 5)],
    'ECU': [('2007.1.15', 3), ('2021.5.24', 1)],
    'BOL': [('2006.1.22', 5), ('2019.11.12', 1), ('2020.11.8', 5), ('2025.11.8', 1)],
    'COS': [('2002.5.8', 1), ('2006.5.8', 2)],
    'DOM': [('2000.8.16', 3), ('2004.8.16', 2)],
    'PAR': [('2008.8.15', 2), ('2013.8.15', 14)],
    'IRE': [('2011.3.9', 14), ('2020.6.27', 1)],
    'ICE': [('2009.2.1', 3), ('2013.5.23', 1), ('2024.12.21', 3)],
    'LUX': [('2000.1.1', 14), ('2013.12.4', 2), ('2023.11.17', 14)],
    'MLT': [('2013.3.11', 3)],
    'CYP': [('2008.2.28', 4), ('2013.2.28', 1)],
    'ALB': [('2005.9.8', 1), ('2013.9.15', 3)],
    'SER': [('2000.12.25', 2), ('2012.7.27', 20)],
    'FYR': [('2002.11.1', 3), ('2006.8.26', 20), ('2017.6.1', 3), ('2024.6.23', 20)],
    'MNT': [('2000.1.1', 15), ('2020.12.4', 14)],
    # Second batch (3 December 2026): the rest of the Americas (no micro-islands), Europe, Middle East and Asia. Authoritarian or dominant-party
    # countries get one row so an AI election never flips them. Iran: 8 moderate Shia, 9 hardline Shia (MD's own indices).
    'PER': [('2005.8.3', 9), ('2013.8.3', 8), ('2021.8.3', 9), ('2024.7.28', 8)],
    'SYR': [('2000.1.1', 7)],
    'YEM': [('2000.1.1', 0)],
    'AFG': [('2002.6.19', 0), ('2021.8.15', 12)],
    'PAK': [('2008.3.25', 3)],
    'KAZ': [('2000.1.1', 7)],
    'KYR': [('2000.1.1', 7)],
    'CBD': [('2000.1.1', 7)],
    'MON': [('2012.8.21', 18), ('2016.7.1', 4)],
    'TIM': [('2000.1.1', 18)],
    'GEO': [('2000.1.1', 7)],
    'ARM': [('2018.5.8', 2)],
    'AZE': [('2000.1.1', 13)],
    'VEN': [('2000.1.1', 5)],
    'GUA': [('2004.1.14', 1)],
    'ELS': [('2009.6.1', 5), ('2019.6.1', 14)],
    'HON': [('2002.1.27', 20), ('2006.1.27', 2), ('2010.1.27', 20), ('2022.1.27', 2)],
    'NIC': [('2002.1.10', 2), ('2007.1.10', 5)],
    'PAN': [('2004.9.1', 3), ('2009.7.1', 1), ('2019.7.1', 3), ('2024.7.1', 1)],
    'GUY': [('2015.5.16', 3), ('2020.8.2', 5)],
    'SUR': [('2000.1.1', 18)],
    'LAT': [('2000.1.1', 2)],
    'SOV': [('2000.1.1', 6)],
    'BLR': [('2000.1.1', 6)],
    'UKR': [('2000.1.1', 14)],
    'MLV': [('2001.4.4', 4), ('2009.9.25', 18)],
    'BOS': [('2000.1.1', 1)],
    'KOS': [('2008.1.9', 14), ('2021.3.22', 2)],
}

# Corrections after checking every row against the party names MD gives to each slot (localisation MD_politics_view_parties: slot -> real party).
# Slots: 0 Western autocracy/technocrats, 1 conservative, 2 liberal, 3 social democrat, 4-7 left/radical, 12-19 neutrality group, 20-22 nationalist.
# Where MD has no slot for a real party (Correa, Macron, most Panama and Honduras parties) the country keeps MD's own result.
T.update({
    'ITA': [('2001.6.11', 1), ('2006.5.17', 3), ('2008.5.8', 1), ('2011.11.16', 0), ('2013.4.28', 3), ('2018.6.1', 5), ('2021.2.13', 0), ('2022.10.22', 20)],
    'FIN': [('2003.4.17', 14), ('2011.6.22', 2), ('2015.5.29', 14), ('2019.6.6', 3), ('2023.6.20', 2)],
    'ROM': [('2000.12.28', 3), ('2004.12.28', 2), ('2008.12.22', 14), ('2012.5.7', 3), ('2019.11.4', 2), ('2023.6.15', 3), ('2025.6.23', 2)],
    'BUL': [('2001.7.24', 2), ('2005.8.16', 3), ('2009.7.27', 0), ('2013.5.29', 3), ('2014.11.7', 0), ('2021.12.13', 2), ('2025.1.16', 0)],
    'SLV': [('2004.11.3', 14), ('2008.11.21', 3), ('2012.2.10', 14), ('2013.3.20', 2), ('2014.9.18', 0), ('2020.3.13', 14), ('2022.6.1', 2)],
    'EST': [('2002.1.28', 2), ('2003.4.10', 16), ('2005.4.12', 2)],
    'LIT': [('2001.7.5', 3), ('2008.12.9', 14), ('2012.12.13', 3), ('2020.12.11', 14), ('2024.12.12', 3)],
    'ISR': [('2001.3.7', 1), ('2006.5.4', 1), ('2009.3.31', 1), ('2021.6.13', 2), ('2022.12.29', 1)],
    'CZE': [('2006.9.4', 1), ('2014.1.29', 3), ('2017.12.13', 13), ('2021.12.17', 1), ('2025.12.9', 13)],
    'TUR': [('2002.11.19', 12)],
    'BRA': [('2003.1.1', 5), ('2016.5.12', 15), ('2019.1.1', 20), ('2023.1.1', 5)],
    'ARG': [('2002.1.2', 13), ('2003.5.25', 6), ('2015.12.10', 1), ('2019.12.10', 6), ('2023.12.10', 16)],
    'CHL': [('2006.3.11', 18), ('2010.3.11', 2), ('2014.3.11', 18), ('2018.3.11', 2), ('2022.3.11', 18), ('2026.3.11', 1)],
    'MEX': [('2000.12.1', 1), ('2012.12.1', 2), ('2018.12.1', 5)],
    'COL': [('2002.8.7', 1), ('2010.8.7', 18), ('2018.8.7', 20), ('2022.8.7', 3)],
    'PRU': [('2001.7.28', 2), ('2006.7.28', 5), ('2011.7.28', 18), ('2016.7.28', 2)],
    'URG': [('2000.1.1', 2), ('2005.3.1', 5)],
    'SWI': [('2000.1.1', 20)],
    'IND': [('2001.7.23', 5), ('2004.10.20', 14), ('2014.10.20', 5), ('2024.10.20', 6)],
    'PHI': [('2001.1.20', 1), ('2010.6.30', 2), ('2016.6.30', 5), ('2022.6.30', 0)],
    'SIA': [('2001.2.9', 18), ('2006.9.19', 13), ('2008.12.17', 1), ('2011.8.5', 18), ('2014.5.22', 13), ('2023.8.22', 18)],
    'SEN': [('2000.4.1', 2)],
    'KEN': [('2000.1.1', 14), ('2013.4.9', 20)],
    'ZAM': [('2000.1.1', 3), ('2011.9.23', 18), ('2021.8.24', 2)],
    'COS': [('2002.5.8', 1), ('2006.5.8', 2), ('2014.5.8', 3)],
    'DOM': [('2000.8.16', 3), ('2004.8.16', 2), ('2020.8.16', 18)],
    'ICE': [('2009.2.1', 3), ('2013.5.23', 15), ('2017.1.11', 1), ('2017.11.30', 18), ('2024.12.21', 3)],
    'CYP': [('2003.3.1', 0), ('2008.2.28', 4), ('2013.2.28', 1)],
    'SER': [('2000.12.25', 2), ('2004.3.3', 14), ('2008.7.7', 2), ('2012.7.27', 13)],
    'PAK': [('2008.3.25', 3), ('2013.6.5', 6), ('2018.8.18', 20), ('2022.4.11', 6)],
    'MON': [('2012.8.21', 2), ('2016.7.1', 4)],
    'KOS': [('2008.1.9', 14), ('2021.3.22', 18)],
    'GUA': [('2004.1.14', 1), ('2008.1.14', 3), ('2012.1.14', 2), ('2016.1.14', 1)],
    'ELS': [('2009.6.1', 5), ('2019.6.1', 1)],
    'SYR': [('2000.1.1', 14)],
    'LAT': [('2000.1.1', 13)],
})
# Added 4 December 2026 after the 30-year run (slots read from each country's party_pop_array comments in MD's history/countries).
# Egypt: NDP (0) until 2011, SCAF (22), Muslim Brotherhood (12) 2012-13, army again, then Sisi's Nation's Future (alt of slot 0). Algeria FLN (7), Morocco's palace party (0),
# Uganda NRM, Togo RPT and Cameroon CPDM are one-party fixtures. Tunisia: RCD (0), Ennahda (12) 2011, Nidaa Tounes (2) 2015. Myanmar: Tatmadaw (22), USDA (20) 2011, NLD (16) 2016, Tatmadaw 2021.
T.update({
    'EGY': [('2000.1.1', 0), ('2011.2.11', 22), ('2012.6.30', 12), ('2013.7.3', 22), ('2014.6.8', 0)],
    'ALG': [('2000.1.1', 7)],
    'MOR': [('2000.1.1', 0)],
    'TUN': [('2000.1.1', 0), ('2011.12.23', 12), ('2015.2.6', 2)],
    'UGA': [('2000.1.1', 13)],
    'SUD': [('2000.1.1', 13), ('2019.4.11', 22)],
    'TOG': [('2000.1.1', 13)],
    'CAM': [('2000.1.1', 0)],
    'CHA': [('2000.1.1', 13)],
    'BRM': [('2000.1.1', 22), ('2011.3.30', 20), ('2016.3.30', 16), ('2021.2.1', 22)],
})
T['ECU'] = [('2007.1.15', 5), ('2017.5.24', 2), ('2021.5.24', 14)]   # PAIS left wing is slot 5, its right-wing split slot 2, PSC slot 14
T.pop('PAN', None)

HEADER = """# Elections of AI countries until 2030: the party that really governs on that date (generated by herramientas/make_ai_elections.py).
# Sets the temp variable mdr_target_party to the MD party index (1 conservative, 2 liberal, 3 social democrat).
# Countries not listed are not touched at all (MD counts their vote on its own); a listed country after its last row keeps the party in power. Rows run in date order, the last one that applies wins.
# Governments of national unity or technocrats keep the previous party; populist and nationalist governments are mapped to the closest
# conventional party, so that an AI never drifts out of its alliances by an election.
mdr_ai_election_target = {
	set_temp_variable = { mdr_target_party = ruling_party }
"""

out = [HEADER.rstrip('\n')]
for tag, rows in T.items():
    out.append('\tif = {\n\t\tlimit = { original_tag = %s }' % tag)
    for d, p in rows:
        out.append('\t\tif = { limit = { date > %s } set_temp_variable = { mdr_target_party = %d } }' % (d, p))
    out.append('\t}')
out.append('\t# The 2020 start follows its own table, by the date of each vote (herramientas/politica_2020.py).')
out.append('\tif = { limit = { mdr_start_2020 = yes } mdr_2020_election_target = yes }')
# Paths chosen with the game rule (caminos_ia_tabla.py): their own winners, in both starts.
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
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

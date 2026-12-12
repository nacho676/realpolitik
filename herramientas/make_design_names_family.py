# -*- coding: utf-8 -*-
"""Family-based design names for every country MD leaves with a generic name (e.g. "4th Gen AS", "Train 2075").
Mechanism (same as MD): the generic key X_N is overridden per country by TAG_X_N. Writes
localisation/{english,spanish}/mdr_design_names_family_l_*.yml. Never overwrites a key MD (or make_design_names.py) already defines.
Names are invented but follow each country's designation convention. Localisation only: no stats, costs or research touched.
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(ROOT, '..', 'Millennium-Dawn-2.0.3')
LOC = os.path.join(MD, 'localisation', 'english', 'equipment_l_english.yml')
OWN = os.path.join(ROOT, 'localisation', 'english')

# stem -> (category, count, first index)
STEMS = {
 'AS_Fighter': ('fighter', 8, 1), 'MR_Fighter': ('fighter2', 8, 1), 'CV_MR_Fighter': ('fighter2', 8, 1),
 'Strike_fighter': ('strike', 7, 1), 'L_Strike_fighter': ('strike', 7, 1), 'CV_L_Strike_fighter': ('strike', 5, 1),
 'cas': ('cas', 5, 1), 'Air_UAV': ('uav', 4, 1), 'naval_plane': ('mpa', 6, 1), 'strategic_bomber': ('bomber', 6, 1),
 'transport_plane': ('trans', 7, 1), 'train_equipment_': ('train', 4, 1),
 'SP_arty_': ('spg', 5, 1), 'SP_R_arty_': ('mlrs', 5, 1), 'SP_Anti_Air_': ('spaa', 5, 1), 'artillery_': ('art', 6, 1),
 'Rec_tank_': ('rec', 6, 1), 'Anti_tank_': ('atgm', 9, 1), 'Heavy_Anti_tank_': ('atgm2', 9, 1),
 'Anti_Air_': ('manpads', 9, 1), 'attack_helicopter_': ('ah', 7, 1), 'transport_helicopter_': ('th', 7, 1), 'APC_': ('apc', 8, 1), 'IFV_': ('ifv', 8, 1),
}
# category -> base numbers progression (index i -> base + step*i)
NUM = {'fighter': (14, 9), 'fighter2': (16, 8), 'strike': (15, 8), 'cas': (10, 11), 'uav': (1, 14), 'mpa': (3, 9),
       'bomber': (1, 7), 'trans': (130, 12), 'train': (95, 20), 'spg': (109, 7), 'mlrs': (21, 6), 'spaa': (35, 8),
       'art': (102, 5), 'rec': (551, 9), 'atgm': (7, 6), 'atgm2': (7, 6), 'manpads': (7, 5), 'ah': (1, 9), 'th': (1, 9), 'apc': (113, 9), 'ifv': (114, 9)}
# family -> category -> prefix
F = {
 'us': dict(fighter='F-', fighter2='F/A-', strike='F-', cas='A-', uav='MQ-', mpa='P-', bomber='B-', trans='C-', train='EMD SD', spg='M', mlrs='M', spaa='M', art='M', rec='M', atgm='FGM-', atgm2='BGM-', manpads='FIM-', ah='AH-', th='UH-', apc='M', ifv='M'),
 'ru': dict(fighter='Su-', fighter2='MiG-', strike='Su-', cas='Su-', uav='Orlan-', mpa='Be-', bomber='Tu-', trans='An-', train='ES', spg='2S', mlrs='9K', spaa='9K', art='2A', rec='2S', atgm='9M', atgm2='9M', manpads='9K', ah='Mi-', th='Mi-', apc='BTR-', ifv='BMP-'),
 'cn': dict(fighter='J-', fighter2='J-', strike='JH-', cas='Q-', uav='CH-', mpa='SC-', bomber='H-', trans='Y-', train='CR', spg='PLZ-', mlrs='PHL-', spaa='PGZ-', art='PL-', rec='ZTQ-', atgm='HJ-', atgm2='HJ-', manpads='FN-', ah='Z-', th='Z-', apc='ZBL-', ifv='ZBD-'),
 'jp': dict(fighter='F-', fighter2='F-', strike='F-', cas='T-', uav='JUAV-', mpa='P-', bomber='B-', trans='C-', train='Series E', spg='Type ', mlrs='Type ', spaa='Type ', art='Type ', rec='Type ', atgm='Type ', atgm2='Type ', manpads='Type ', ah='AH-', th='UH-', apc='Type ', ifv='Type '),
 'eu': dict(fighter='Rafale-', fighter2='EF-', strike='Mirage ', cas='AMX-', uav='Watchkeeper ', mpa='Atlantique ', bomber='Vulcan ', trans='A', train='BB ', spg='AS-', mlrs='MLRS-', spaa='Roland-', art='FH-', rec='ERC-', atgm='Milan-', atgm2='Spike-', manpads='Mistral-', apc='VAB-', ifv='VBCI-'),
 'in': dict(fighter='Tejas-', fighter2='AMCA-', strike='HAL-', cas='HF-', uav='Rustom-', mpa='Netra-', bomber='HB-', trans='HAL-', train='WAP-', spg='K-', mlrs='Pinaka-', spaa='Akash-', art='Dhanush-', rec='Zorawar-', atgm='Nag-', atgm2='Helina-', manpads='Igla-', ah='LCH-', th='ALH-', apc='WhAP-', ifv='Abhay-'),
 'kr': dict(fighter='KF-', fighter2='KF-', strike='FA-', cas='TA-', uav='KUS-', mpa='P-', bomber='KB-', trans='KC-', train='KTX-', spg='K', mlrs='K', spaa='K', art='KH', rec='K', atgm='Hyeongung-', atgm2='Hyeongung-', manpads='Chiron-', apc='K', ifv='K'),
 'tr': dict(fighter='TF-', fighter2='TF-', strike='Hurjet-', cas='Hurkus-', uav='Bayraktar TB', mpa='Aksungur-', bomber='Anka-', trans='A', train='E', spg='T-', mlrs='T-', spaa='Korkut-', art='Panter-', rec='Kaplan-', atgm='Kornet-', atgm2='Karaok-', manpads='Igla-', apc='Pars-', ifv='Tulpar-'),
 'il': dict(fighter='F-', fighter2='Lavi-', strike='Kfir-', cas='Arava-', uav='Heron-', mpa='Seascan-', bomber='Eitan-', trans='Nesher-', train='ISR-', spg='Sholef-', mlrs='Lynx-', spaa='Machbet-', art='Rascal-', rec='Merkava Mk', atgm='Spike-', atgm2='Spike-NLOS ', manpads='Stunner-', apc='Namer-', ifv='Eitan-'),
 'br': dict(fighter='AF-', fighter2='AF-', strike='AMX-', cas='AMX-', uav='Falcao-', mpa='P-', bomber='B-', trans='KC-', train='Bom ', spg='AP-', mlrs='Astros-', spaa='Gepard-', art='ARTI-', rec='EE-', atgm='MSS-', atgm2='MSS-', manpads='Igla-', apc='EE-', ifv='Guarani-'),
}
FAM = {}
for fam, tags in {
 'us': 'USA CAN AST NZL ENG PHI TAI HOL BEL DEN NRY POL CZE SLO HUN ROM BUL GRE', 'ru': 'SOV BLR KAZ UZB KYR TAJ ARM AZE TRK UKR SER MON',
 'cn': 'CHI NKO VIE LAO CAM BRM SIA MAL SIN PAK BAN', 'jp': 'JAP',  'in': 'RAJ SRI NEP', 'kr': 'KOR', 'tr': 'TUR', 'il': 'ISR', 'br': 'BRA ARG MEX CHL COL VEN PRU ECU URG PAR BOL CUB DOM GUA HON NIC PAN ELS COS'}.items():
    for t in tags.split(): FAM[t] = fam
# every other tag falls into: Arab/African/other -> russian-export style ('ru') or western ('us') by tag below
ARAB = 'SAU UAE KUW QAT OMA BHR IRQ SYR JOR LEB YEM EGY ALG TUN LBA MOR SUD'.split()

def md_state():
    t = open(LOC, encoding='utf-8-sig').read()
    keys = set(re.findall(r'^ ([A-Za-z0-9_]+):', t, re.M))
    for f in os.listdir(OWN):
        if f.startswith('mdr_design_names_') and 'family' not in f:
            keys |= set(re.findall(r'^ ([A-Za-z0-9_]+):', open(os.path.join(OWN, f), encoding='utf-8-sig').read(), re.M))
    tags = sorted(set(re.findall(r'^ ([A-Z0-9]{3})_infantry_weapons_1:', t, re.M)))
    return keys, tags

BAD = set('ABK AQY BSH CRM DPR DRP ISI JUB KUR LPR LRP LUR MLC NOV NUS PUN RCD ROJ SHA SHB SMA SNA SOO TAL TIE TTP TUA UNI PMR TAT ADO AFR HLS MNC STK STL STV VER SAO SWA'.split())

def design(fam, tag, cat, i):
    off = sum(map(ord, tag)) % 5
    base, step = NUM[cat]
    CODE = dict(ah='AH', th='TH', fighter='F', fighter2='FA', strike='S', cas='A', uav='U', mpa='P', bomber='B', trans='T', train='R', spg='SG', mlrs='RL', spaa='AA', art='H', rec='LT', atgm='AT', atgm2='AT', manpads='MP', apc='APC', ifv='IFV')
    pref = F[fam].get(cat) or ('%s-%s' % (tag, CODE[cat])) if fam in F else '%s-%s' % (tag, CODE[cat])
    n = base + step * i + (off if cat not in ('train',) else 0)
    if cat == 'train': return '%s%02d' % (pref if fam in F else pref + ' ', (1995, 2015, 2045, 2075)[i] % 100)
    if cat in ('uav', 'mpa', 'bomber') and fam in ('ru', 'us'): return '%s%d%s' % (pref, n, 'abcdefgh'[i % 8].upper())
    return '%s%d%s' % (pref, n, ['', 'A', 'B', 'C'][off % 4] if cat in ('spg', 'art', 'rec', 'apc', 'ifv', 'spaa') else '')

def main():
    keys, tags = md_state()
    lines = []
    for tag in tags:
        if tag in BAD: continue
        fam = FAM.get(tag, 'ru' if tag in ARAB and tag in 'SYR IRQ LBA ALG YEM SUD' else 'us' if tag in ARAB else 'gen')
        for stem, (cat, n, first) in STEMS.items():
            for i in range(n):
                k = '%s_%s%d' % (tag, stem, first + i)
                if k in keys: continue
                nm = design(fam, tag, cat, i)
                lines.append(' %s: "%s"' % (k, nm)); lines.append(' %s_short: "%s"' % (k, nm))
    for lang in ('english', 'spanish'):
        p = os.path.join(ROOT, 'localisation', lang, 'mdr_design_names_family_l_%s.yml' % lang)
        open(p, 'w', encoding='utf-8-sig', newline='\n').write('l_%s:\n' % lang + '\n'.join(lines) + '\n')
    print(len(tags), 'tags,', len(lines) // 2, 'keys')

if __name__ == '__main__': main()

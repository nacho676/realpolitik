"""17 August 2020 start: what had already happened. Marks every dated event of our own systems before that day as done, without
windows, leaves each system in its real state of 2020 and starts the game with COVID-19 under way.

Run from anywhere: python herramientas/make_2020_past.py   (after make_mercosur.py, make_kremlin.py, make_sports.py or make_gas.py)
Writes common/scripted_effects/mdr_2020_past_gen.txt (tables and check). The logic is in common/scripted_effects/mdr_2020_past.txt.
Figures: UNHCR end of 2019, Johns Hopkins 17 August 2020, IEA/Eurostat 2019-2020, UN treaty lists; from memory, rounded.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import mercosur_data  # noqa: E402

START = (2020, 8, 17)
TAGS = {p.name[:3] for p in (ROOT / 'history/countries').glob('*.txt')} | {'LEB'}  # Millennium Dawn writes Lebanon inside Syria's file


def split(s):
    out = s.split()
    bad = [t for t in out if t not in TAGS]
    if bad:
        sys.exit(f'Unknown tags: {bad}')
    if len(out) != len(set(out)):
        sys.exit(f'Repeated tags: {[t for t in out if out.count(t) > 1]}')
    return out


def pairs(s, kind=float):
    d = {}
    for item in s.split():
        t, v = item.split(':')
        if t not in TAGS or t in d:
            sys.exit(f'Bad or repeated tag: {t}')
        d[t] = kind(v)
    return d


# ---- COVID-19 on 17 August 2020 ----
# Confirmed deaths, thousands.
DEATHS = pairs('''USA:170.5 BRA:108.5 MEX:57.0 RAJ:51.8 ENG:41.4 ITA:35.4 FRA:30.4 SPR:28.6 PRU:26.5 PER:19.8 SOV:15.7 COL:15.4 SAF:12.0
CHL:10.5 BEL:9.9 GER:9.2 CAN:9.0 PAK:6.2 HOL:6.2 IND:6.2 ECU:6.1 TUR:6.0 IRQ:5.9 SWE:5.8 ARG:5.8 EGY:5.2 CHI:4.6 BOL:4.1 BAN:3.7 SAU:3.4
ROM:3.0 PHI:2.7 GUA:2.4 UKR:2.1 SWI:2.0 POL:1.9 POR:1.8 PAN:1.8 IRE:1.8 HON:1.6 DOM:1.5 KYR:1.5 AFG:1.4 ALG:1.4 KAZ:1.3 JAP:1.1 NIG:1.0
MLV:0.9 ARM:0.8 SUD:0.8 AUS:0.7 SER:0.7 MOR:0.7 ISR:0.7 HUN:0.6 DEN:0.6 BLR:0.6 OMA:0.6 ELS:0.6 YEM:0.5 KUW:0.5 AZE:0.5 BUL:0.5 FYR:0.5
BOS:0.5 KEN:0.5 ETH:0.5 AST:0.4 CZE:0.4 KOS:0.4 CAM:0.4 UAE:0.4 FIN:0.3 KOR:0.3 VEN:0.3 NRY:0.3 SEN:0.3 GRE:0.2 ALB:0.2 UZB:0.3 DRC:0.2
GAH:0.2 QAT:0.2 HAI:0.2 ZAM:0.3 BHR:0.2 CRO:0.2 MAD:0.2 MAU:0.2 LUX:0.1 SLV:0.1 COS:0.3 PAR:0.1 NIC:0.1 MAY:0.1 LEB:0.1 NEP:0.1 MAL:0.1
CDI:0.1 ZIM:0.1 CUB:0.1 HKG:0.1 SYR:0.1 SOM:0.1''')
WORLD_DEAD = 777

# Real first big wave of the countries still clean, in days from the start (they get the event mdr_covid.2 then).
WAVES = pairs('''BRM:20 JOR:27 MAY:45 SRI:52 ERI:120 SEY:135 STV:135 BAR:135 STL:160 CBD:190 PAP:195 MRT:200 MON:205 TIM:205 SIA:230 LAO:245
FIJ:250 VIE:255 TAI:270 STK:285 DMI:350 BRU:355 GRA:370 PAU:500 BHU:505 SOL:515 KIR:520 GRN:520 TON:535 NZL:545 VAN:565 SAM:575 NKO:633''', int)
CLEAN = split('CHI MAC NAU TUL MIC MAR HLS KAC KAR SHN WAA NPM')  # no wave of their own while the pandemic lasts

# Quarantine grade: 3 hard, 1 light, 0 none; 2 is the rest of the countries with cases. Clean countries only if listed.
Q3 = split('PRU ARG COL BOL HON VEN PHI KUW PAN IRQ AZE ERI')
Q1 = split('''GER FRA ITA AUS SWI HOL BEL POL CZE SLO SLV HUN DEN NRY FIN EST LAT LIT BUL ROM SER CRO GRE CYP SWE ICE LUX IRE JAP KOR SOV BRA MEX
CHI NZL SIA MAY AFG YEM SYR SOM PUN SML DRC MAL NGR CAR CAM CDI BEN TOG CHA GUI HOU TAL AIA NUS HOR FSA ROJ HEZ MNC LIC SMA ADO FAO TAJ UZB''')
Q0 = split('BLR NIC TNZ BUR TRK SWA LES')
QCLEAN2 = split('VIE JOR')

# Borders shut on that day and the day they really reopened, in days from the start.
BORDERS = pairs('''AST:440 NZL:560 TAI:640 CHI:870 MAC:870 HKG:760 MON:540 VIE:575 SIA:440 MAY:590 PHI:540 LAO:630 BRM:600 SRI:155 RAJ:450 IND:420
FIJ:470 SAM:700 SOL:680 VAN:680 BHU:760 PAP:500 JAP:560 CAN:355 ARG:77 CHL:98 COL:35 PRU:49 VEN:75 PAN:56 URG:440 PAR:60 CUB:90 SAF:45 MOR:25
ALG:288 NIG:19 GAH:15 AGL:30 ERI:230 SAU:140 KUW:349 OMA:45 AZE:600 GEO:170 SOV:240 NEP:60 NKO:1100 TRK:900''', int)
EARLY = split('AST NZL TAI VIE MON SIA CHI MAC FIJ SAM SOL VAN BHU LAO CBD')  # closed before the wave
PREPARED = split('TAI KOR SIN VIE')

# ---- refugees abroad: source, host, thousands, 1 settled or 2 camps ----
REFUGEES = '''SYR TUR 3580 1; SYR LEB 910 1; SYR JOR 655 2; SYR IRQ 245 2; SYR EGY 129 1; SYR GER 572 1; SYR SWE 113 1; SYR AUS 52 1; SYR HOL 32 1
VEN COL 1770 1; VEN PRU 830 1; VEN CHL 457 1; VEN ECU 363 1; VEN BRA 253 1; VEN ARG 180 1; VEN PAN 121 1; VEN USA 350 1; VEN SPR 320 1; VEN DOM 115 1
BRM BAN 860 2; BRM MAY 101 1; BRM SIA 93 2; BRM RAJ 21 1
AFG PAK 1430 2; AFG PER 951 1; AFG GER 148 1; AFG AUS 40 1
SSU UGA 882 2; SSU SUD 735 2; SSU ETH 330 2; SSU KEN 123 2; SSU DRC 90 2
SOM KEN 256 2; SOM YEM 250 2; SOM ETH 192 2; SOM UGA 39 2
SUD CHA 336 2; SUD SSU 285 2; SUD EGY 48 1
DRC UGA 398 2; DRC RWA 77 2; DRC BUR 78 2; DRC TNZ 74 2; DRC ZAM 50 2
CAR CAM 292 2; CAR DRC 172 2; CAR CHA 94 2
BUR TNZ 165 2; BUR RWA 72 2; BUR UGA 48 2; BUR DRC 45 2
ERI ETH 139 2; ERI SUD 120 2; ERI GER 55 1
NIG NGR 162 2; NIG CAM 113 2; NIG CHA 15 2
MAL MAU 58 2; MAL NGR 58 2; MAL BFA 25 2
IRQ GER 136 1; IRQ JOR 67 1; IRQ TUR 170 1; IRQ PER 28 1'''
WAR_CAUSE = split('SYR AFG YEM SOM')  # still at war: their people go home when it ends

# ---- war exhaustion, 0 to 30 ----
WEX_WAR = pairs('AFG:19.1 TAL:9.3 YEM:20.7 HOU:10.9 SAU:6.3 LBA:13.7 HOR:10.3 SOM:17.3 AIA:7.9 PUN:8.7')
WEX_POST = pairs('''SYR:21.3 NUS:12.1 SSU:14.9 FSA:11.7 DPR:11.3 LPR:11.3 CAR:10.9 UKR:9.7 IRQ:9.1 ROJ:8.9 DRC:8.3 HAM:8.1 SUD:7.3 MAL:7.1 NIG:6.7 PAL:6.1 KUR:5.9
BFA:5.3 BRM:5.1 CAM:4.9 HEZ:4.7 USA:4.3 NGR:4.1 MOZ:3.9 CHA:3.7 TUR:3.7 LEB:3.3 BUR:3.1 ERI:3.1 COL:2.9 NKR:2.9 PAK:2.7 ETH:2.3 PHI:2.3
SOV:2.3 AZE:2.1 ARM:1.9 EGY:1.9 PER:1.7 SRI:1.7 ISR:1.3 UAE:1.3 GEO:1.3 ENG:1.1 RAJ:1.1 RWA:0.9 CDI:0.9''')

# ---- aging: the level of 2020 (none for the rest; the demographic bonus of 2000 stays, except for listed tags) ----
AGING = {
    3: split('JAP ITA GER POR GRE SPR BUL CRO SLV LIT LAT KOR HKG'),
    2: split('FIN AUS SWI HUN CZE POL SLO ROM UKR BLR SOV BOS SER EST BEL HOL FRA DEN SWE ENG CAN CHI TAI CUB MLT SIA SIN GEO MAC MNT'),
    1: split('USA NRY IRE AST NZL ICE LUX CHL URG ARM MLV FYR ALB CYP MRT TRI BAR NKO COS DPR LPR'),
}

# ---- treaties of 2020 (numbers of mdr_treaties.txt) ----
NO_NPT = split('RAJ PAK ISR SSU NKO')
NO_CTBT = split('RAJ PAK NKO SAU SYR SSU')
NO_OTTAWA = split('''USA SOV CHI RAJ PAK ISR KOR NKO PER EGY SYR CUB VIE LBA SAU UAE MOR GEO ARM AZE KAZ KYR UZB MON LAO BRM NEP SIN BHR LEB TAI
TON MIC MAR HOU TAL AIA NUS HOR''')
CCM = split('''AFG ALB ADO ANT AUS BEL BLZ BEN BOL BOS BOT BUL BFA BUR CAM CAN CHA CHL COL COM CNG COS CDI CRO CUB CZE DEN DOM ECU ELS FIJ FRA GER GAH
GRA GUA GUI GUB GUY HOL HON HUN ICE IRE IRQ ITA JAP LAO LEB LES LIC LIT LUX MAD MLW MAL MLT MAU MRT MEX MLD MLV MNC MNT MOZ NAM NAU NZL NIC NGR
NRY PAL PAN PAR PRU PHI POR RWA STK STV SML SMA SAO SEN SEY SIE SLO SLV SAM SOM SAF SPR SRI SWA SWE SWI TOG TRI TUN ENG URG ZAM AST FYR GAM HLS''')
NO_KYOTO = split('USA CAN TAI SSU')
NO_PARIS = split('PER LBA YEM IRQ TUR TAI ERI SSU')
PARIS_COST_DAYS = 2270  # the ten years of targets run until November 2026

# ---- gas imports of 2019-2020: supplier -> buyer: share, billion cubic metres ----
GAS = {
    'sov': '''BLR:0.99,18.9 EST:0.79,0.4 LAT:0.99,1.0 LIT:0.42,2.1 FIN:0.93,2.4 POL:0.54,9 SLO:0.85,4.7 CZE:0.87,7.5 HUN:0.74,8.6 AUS:0.76,5
GER:0.55,51 ITA:0.41,28 FRA:0.19,9 TUR:0.34,16 GRE:0.39,2.2 BUL:0.75,2.3 ROM:0.16,1.2 SER:0.89,2.2 BOS:0.99,0.2 CRO:0.47,1.4 SLV:0.61,0.5
FYR:0.99,0.3 MLV:0.99,2.9 GEO:0.08,0.2 ARM:0.84,2.1 HOL:0.27,11 DEN:0.49,1.4''',
    'alg': 'SPR:0.29,9 ITA:0.21,14',
    'bol': 'BRA:0.21,7 ARG:0.13,5',
}

# ---- MERCOSUR ----
MER_OUT = {29}  # the South American Defence Council died with UNASUR in 2019
MER_INTEG = pairs('BRA:36 ARG:57 PAR:47 URG:43 VEN:41 BOL:44 CHL:34', int)

# ---- systems whose dated steps carry a country flag ----
TAIWAN_SRC = 'common/scripted_effects/mdr_political_events.txt'


def past(d):
    return tuple(int(x) for x in d.split('.')) <= START


def flags_before(rel, kind, lookahead=260):
    """Flags of the pattern 'NOT = { has_<kind>_flag = X } ... date > past day' (either order, same limit)."""
    text = (ROOT / rel).read_text(encoding='utf-8-sig')
    out = []
    for m in re.finditer(r'limit = \{', text):
        depth, i = 1, m.end()
        while depth and i < len(text):
            depth += {'{': 1, '}': -1}.get(text[i], 0)
            i += 1
        body = text[m.end():i - 1]
        dates = re.findall(r'(?<![\w@])date > ([\d.]+)', body)
        names = re.findall(r'NOT = \{ has_' + kind + r'_flag = (\w+) \}', body)
        if dates and names and past(dates[0]):
            out += [n for n in names if n not in out]
    return out


L = []


def w(t, s=''):
    L.append('\t' * t + s)


def country(t, tag, body):
    w(t, f'if = {{ limit = {{ country_exists = {tag} }} {tag} = {{ {body} }} }}')


def ors(tags, key='original_tag'):
    return 'OR = { ' + ' '.join(f'{key} = {t}' for t in tags) + ' }'


def build():
    w(0, '# GENERATED by herramientas/make_2020_past.py: edit its tables, not this file. Tables of the 17 August 2020 start (mdr_2020_past.txt).')
    w(0)

    # Flags of the dated systems
    mer = flags_before('common/scripted_effects/mdr_mercosur.txt', 'global')
    mer = [f for f in mer if f.startswith('mdr_mer_s_') and f != 'mdr_mer_s_mate']
    kr = [f for f in flags_before('common/scripted_effects/mdr_kremlin.txt', 'global') if f.startswith('mdr_kr_s_')]
    ref = [f for f in flags_before('common/scripted_effects/mdr_refugees_history.txt', 'global') if f.startswith('mdr_ref_')]
    gas = [f for f in flags_before('common/scripted_effects/mdr_gas.txt', 'global') if f.startswith('mdr_gas_hist_')]
    demo = [f for f in flags_before('common/scripted_effects/mdr_demography.txt', 'global') if f.startswith('mdr_hdemo_')]
    twn = [f for f in flags_before(TAIWAN_SRC, 'country') if f.startswith('mdr_twn_evt_')]
    for name, got, least in (('mercosur', mer, 9), ('kremlin', kr, 6), ('refugees', ref, 14), ('gas', gas, 3), ('demography', demo, 3), ('taiwan', twn, 15)):
        if len(got) < least:
            sys.exit(f'{name}: only {len(got)} flags found ({got}); did its script change?')
    world = mer + kr + ref + gas + demo + ['mdr_alca_done', 'mdr_panama_done', 'mdr_bal_eurovision', 'mdr_kal_visas', 'mdr_kr_yukos_jailed', 'mdr_mer_haiti_done',
        'mdr_mer_mill_built', 'mdr_mer_itaipu_fair', 'mdr_space_hist_per', 'mdr_space_hist_uae', 'mdr_space_hist_ast', 'mdr_space_hist_tur',
        'mdr_pan_sars_began', 'mdr_pan_sars_ended', 'mdr_pan_sars_cleanup', 'mdr_pan_flu_now', 'mdr_pan_flu_began', 'mdr_pan_ebola_now', 'mdr_pan_ebola_began',
        'mdr_kyoto_open', 'mdr_kyoto_in_force', 'mdr_paris_open', 'mdr_paris_in_force', 'mdr_warming_1', 'mdr_ref_started']
    world = list(dict.fromkeys(world))
    w(0, '# World: steps of 2000 to August 2020 that will not run again, whatever the rule (historical or dynamic).')
    w(0, 'mdr_2020_past_flags = {')
    for f in world:
        w(1, f'set_global_flag = {f}')
    country(1, 'TAI', ' '.join(f'set_country_flag = {f}' for f in twn))
    country(1, 'USA', 'set_country_flag = mdr_911_lead_1 set_country_flag = mdr_911_lead_2 set_country_flag = mdr_911_lead_3 set_country_flag = USA_wot_intelligence_surge')
    w(0, '}'); w(0)

    # Treaties, country scope
    w(0, '# Country scope, from mdr_treaties_start: the treaties in force for it on that day. ABM and INF are dead, the Iran deal lost its other half.')
    w(0, 'mdr_2020_treaties_country = {')
    for n in range(1, 13):
        w(1, f'clr_country_flag = mdr_treaty_{n}')
    w(1, f'if = {{ limit = {{ NOT = {{ {ors(NO_NPT)} }} }} set_country_flag = mdr_treaty_1 }}')
    w(1, f'if = {{ limit = {{ NOT = {{ {ors(NO_CTBT)} }} }} set_country_flag = mdr_treaty_2 }}')
    w(1, 'if = { limit = { OR = { original_tag = USA original_tag = SOV } } set_country_flag = mdr_treaty_3 } # New START, 2011')
    w(1, 'if = { limit = { mdr_is_cfe_party = yes } set_country_flag = mdr_treaty_7 if = { limit = { NOT = { original_tag = SOV } } set_country_flag = mdr_treaty_6 } }')
    w(1, f'if = {{ limit = {{ NOT = {{ {ors(NO_OTTAWA)} }} }} set_country_flag = mdr_treaty_8 }}')
    w(1, f'if = {{ limit = {{ {ors(CCM)} }} set_country_flag = mdr_treaty_9 }}')
    w(1, f'if = {{ limit = {{ NOT = {{ {ors(NO_KYOTO)} }} NOT = {{ has_idea = non_state_actor }} }} set_country_flag = mdr_treaty_11 }}')
    w(1, f'if = {{ limit = {{ NOT = {{ {ors(NO_PARIS)} }} NOT = {{ has_idea = non_state_actor }} }}')
    w(2, 'set_country_flag = mdr_treaty_12')
    w(2, f'set_country_flag = {{ flag = mdr_paris_cost days = {PARIS_COST_DAYS} value = 1 }}')
    w(1, '}')
    w(0, '}'); w(0)

    # War exhaustion, country scope
    w(0, '# Country scope, from mdr_war_exhaustion_start: the wars of 2020, and the ones that ended or froze a short time ago (slow healing, five years).')
    w(0, 'mdr_2020_wex_table = {')
    first = True
    for t, v in WEX_WAR.items():
        w(1, f'{"if" if first else "else_if"} = {{ limit = {{ original_tag = {t} }} set_variable = {{ mdr_wex = {v} }} }}')
        first = False
    for t, v in WEX_POST.items():
        w(1, f'else_if = {{ limit = {{ original_tag = {t} }} set_variable = {{ mdr_wex = {v} }} set_country_flag = {{ flag = mdr_wex_postwar days = 1825 value = 1 }} }}')
    w(1, 'else_if = { limit = { has_war = yes } set_variable = { mdr_wex = 3.3 } }')
    w(0, '}'); w(0)

    # Aging
    w(0, 'mdr_2020_past_aging = {')
    w(1, 'every_country = {')
    w(2, f'limit = {{ {ors(AGING[1] + AGING[2] + AGING[3])} }}')
    for i in ('mdr_aging_1', 'mdr_aging_2', 'mdr_aging_3', 'mdr_demographic_bonus'):
        w(2, f'if = {{ limit = {{ has_idea = {i} }} remove_ideas = {i} }}')
    for n in (3, 2, 1):
        w(2, f'{"if" if n == 3 else "else_if"} = {{ limit = {{ {ors(AGING[n])} }} add_ideas = mdr_aging_{n} }}')
    w(1, '}')
    w(0, '}'); w(0)

    # Gas
    w(0, '# Ukraine has bought no gas from Russia since November 2015.')
    w(0, 'mdr_2020_past_gas = {')
    country(1, 'UKR', 'clear_variable = mdr_gas_dep_sov clear_variable = mdr_gas_bcm_sov')
    for s, rows in GAS.items():
        for item in rows.split():
            t, v = item.split(':')
            dep, bcm = v.split(',')
            if t not in TAGS:
                sys.exit(f'gas: {t}')
            country(1, t, f'set_variable = {{ mdr_gas_dep_{s} = {dep} }} set_variable = {{ mdr_gas_bcm_{s} = {bcm} }}')
    w(0, '}'); w(0)

    # Refugees
    w(0, 'mdr_2020_past_refugees = {')
    rows = [r.split() for line in REFUGEES.splitlines() for r in line.split(';')]
    for src in dict.fromkeys(r[0] for r in rows):
        hosts = [r for r in rows if r[0] == src]
        split(src + ' ' + ' '.join(r[1] for r in hosts))
        w(1, f'if = {{ limit = {{ country_exists = {src} }}')
        cause = ' set_country_flag = mdr_ref_war_cause' if src in WAR_CAUSE else ''
        w(2, f'{src} = {{ save_global_event_target_as = mdr_ref_src set_country_flag = mdr_ref_news_done{cause} }}')
        for _, h, k, p in hosts:
            country(2, h, f'set_temp_variable = {{ mdr_ref_off = {k} }} set_temp_variable = {{ mdr_ref_p = {p} }} mdr_2020_ref_seed = yes')
        w(1, '}')
    w(1, '# No first wave in the opening months: the ones of these wars are the people above.')
    w(1, 'every_country = {')
    w(2, f'limit = {{ OR = {{ has_war = yes has_civil_war = yes {" ".join("original_tag = " + s for s in dict.fromkeys(r[0] for r in rows))} }} }}')
    w(2, 'random_list = {')
    for d in (170, 240, 310, 390):
        w(3, f'25 = {{ set_country_flag = {{ flag = mdr_ref_src_cd days = {d} value = 1 }} }}')
    w(2, '}')
    w(1, '}')
    w(0, '}'); w(0)

    # MERCOSUR
    laws = [i for i, l in mercosur_data.LAWS.items() if (l if isinstance(l, dict) else l.__dict__)['hist'] not in (None, 'start')
            and past((l if isinstance(l, dict) else l.__dict__)['hist']) and i not in MER_OUT]
    w(0, '# Laws approved by then; the defence council is gone and the AI does not table it again.')
    w(0, 'mdr_2020_past_mer_laws = {')
    for i in laws:
        w(1, f'if = {{ limit = {{ NOT = {{ is_in_array = {{ global.mdr_mer_laws = {i} }} }} }} add_to_array = {{ global.mdr_mer_laws = {i} }} }}')
    for i in sorted(MER_OUT):
        w(1, f'set_global_flag = mdr_mer_rej_{i}')
    for t, v in MER_INTEG.items():
        country(1, t, f'mdr_mer_init_country = yes set_variable = {{ mdr_mer_integ = {v} }}')
    w(0, '}'); w(0)

    # COVID
    clean = list(WAVES) + CLEAN
    w(0, '# Countries with cases on 17 August 2020: all but these.')
    w(0, 'mdr_2020_covid_spread = {')
    w(1, 'every_country = {')
    w(2, f'limit = {{ NOT = {{ {ors(clean)} }} NOT = {{ has_idea = mdr_covid_wave }} }}')
    w(2, 'set_country_flag = mdr_pan_touched')
    w(2, '# The original mode has no vaccines of ours: the wave ends by itself, as in Millennium Dawn. Poor countries wait the longest.')
    w(2, 'if = { limit = { has_game_rule = { rule = mdr_rule_covid option = original } } add_timed_idea = { idea = mdr_covid_wave days = 210 } }')
    w(2, 'else_if = { limit = { check_variable = { gdp_per_capita > 6.999 } } add_timed_idea = { idea = mdr_covid_wave days = 470 } }')
    w(2, 'else = { add_timed_idea = { idea = mdr_covid_wave days = 520 } }')
    w(1, '}')
    for t, d in WAVES.items():
        country(1, t, f'country_event = {{ id = mdr_covid.2 days = {d} }}')
    w(0, '}'); w(0)
    w(0, 'mdr_2020_covid_deaths = {')
    for t, v in DEATHS.items():
        country(1, t, f'set_variable = {{ mdr_pan_dead_k = {v} }}')
    w(1, f'set_variable = {{ global.mdr_pan_dead_world_k = {WORLD_DEAD} }}')
    w(0, '}'); w(0)
    both = (set(Q3) & set(Q1)) | (set(Q3) & set(Q0)) | (set(Q1) & set(Q0))
    if both:
        sys.exit(f'quarantine: {both}')
    w(0, '# mdr_pan_q_cd holds the grade for a while, so the AI does not change it everywhere in the same week.')
    w(0, 'mdr_2020_covid_quarantine = {')
    w(1, 'every_country = {')
    w(2, f'limit = {{ NOT = {{ {ors(Q0 + [t for t in clean if t not in Q3 + Q1 + QCLEAN2])} }} }}')
    w(2, 'set_temp_variable = { mdr_pan_grade = 2 }')
    w(2, f'if = {{ limit = {{ {ors(Q3)} }} set_temp_variable = {{ mdr_pan_grade = 3 }} }}')
    w(2, f'else_if = {{ limit = {{ {ors(Q1)} }} set_temp_variable = {{ mdr_pan_grade = 1 }} }}')
    w(2, 'mdr_pan_set_quarantine = yes')
    w(2, 'set_country_flag = mdr_pan_applause')
    w(2, 'random_list = {')
    for d in (31, 43, 59, 74, 89):
        w(3, f'20 = {{ set_country_flag = {{ flag = mdr_pan_q_cd days = {d} value = 1 }} }}')
    w(2, '}')
    w(1, '}')
    w(0, '}'); w(0)
    w(0, 'mdr_2020_covid_borders = {')
    for t, d in BORDERS.items():
        country(1, t, f'mdr_border_close_emergency = yes set_country_flag = {{ flag = mdr_border_emergency_on days = {d} value = 1 }} country_event = {{ id = mdr_covid.3 days = {d} }}')
    w(1, f'every_country = {{ limit = {{ {ors(EARLY)} }} set_country_flag = mdr_pan_closed_early }}')
    w(1, f'every_country = {{ limit = {{ {ors(PREPARED)} }} set_country_flag = {{ flag = mdr_pan_prepared days = 2920 value = 1 }} }}')
    w(0, '}'); w(0)

    check(world, twn, laws, clean, rows)


def check(world, twn, laws, clean, rows):
    w(0, '# Writes in game.log with the diagnostic rule: day 1, day 30 (mdr_2020_pas.1) and day 140 (vaccines).')
    w(0, 'mdr_2020_past_check = {')
    w(1, 'if = { limit = { mdr_diag_on = yes }')
    w(2, 'set_variable = { global.mdr_2020_pas_bad = 0 }')

    def section(name, tests, cond=''):
        w(2, 'set_variable = { global.mdr_2020_pas_sec = 0 }')
        for lim, msg in tests:
            w(2, f'if = {{ limit = {{ {cond}{lim} }} add_to_variable = {{ global.mdr_2020_pas_sec = 1 }} log = "[GetDateText]: MDR 2020 PAS FALLA: {msg}" }}')
        ok = f'log = "[GetDateText]: MDR 2020 PAS OK: {name}"'
        w(2, f'if = {{ limit = {{ check_variable = {{ global.mdr_2020_pas_sec = 0 }} }} {ok} }}')
        w(2, 'add_to_variable = { global.mdr_2020_pas_bad = global.mdr_2020_pas_sec }')

    section(f'{len(world)} sucesos viejos marcados', [(f'NOT = {{ has_global_flag = {f} }}', f'falta la marca {f}') for f in world])
    section(f'Taiwan, {len(twn)} sucesos marcados', [(f'country_exists = TAI TAI = {{ NOT = {{ has_country_flag = {f} }} }}', f'Taiwan sin {f}') for f in twn])

    def has(t, n):
        return (f'country_exists = {t} {t} = {{ NOT = {{ has_country_flag = mdr_treaty_{n} }} }}', f'{t} deberia estar en el tratado {n}')

    def hasnt(t, n):
        return (f'country_exists = {t} {t} = {{ has_country_flag = mdr_treaty_{n} }}', f'{t} no deberia estar en el tratado {n}')
    # Only what has not changed yet on the day of the last check (day 140 is January 2021: the United States already left two).
    section('tratados de 2020', [has('USA', 3), has('SOV', 3), hasnt('USA', 4), hasnt('SOV', 5), hasnt('SOV', 6), has('SOV', 7), has('CUB', 1), hasnt('NKO', 1),
                                 hasnt('PER', 10), hasnt('PER', 12), has('FIN', 8), has('LIT', 9), hasnt('CAN', 11), has('AST', 11), has('GER', 12)])
    section('clima de 2020', [('NOT = { check_variable = { global.mdr_warming > 1.1 } }', 'calentamiento en [?global.mdr_warming|2]'),
                              ('NOT = { check_variable = { global.mdr_warming < 1.3 } }', 'calentamiento en [?global.mdr_warming|2]')], 'mdr_climate_on = yes ')
    section(f'MERCOSUR, {len(laws)} leyes, Venezuela suspendida', [(f'NOT = {{ is_in_array = {{ global.mdr_mer_laws = {i} }} }}', f'falta la ley {i} del MERCOSUR') for i in laws]
            + [('country_exists = VEN VEN = { NOT = { has_country_flag = mdr_mer_suspended } }', 'Venezuela no esta suspendida'),
               ('date < 2021.1.1 country_exists = URG URG = { NOT = { has_idea = mdr_mer_office_1 } }', 'Uruguay no preside el MERCOSUR')])
    section('Kremlin', [('country_exists = SOV SOV = { NOT = { check_variable = { mdr_kr_w_sil > 37 } } }', 'los servicios pesan [?SOV.mdr_kr_w_sil]')])
    section('sedes deportivas', [('has_global_flag = mdr_sp_tok2020_open', 'Tokio ya se inauguro'),
                                 ('country_exists = JAP NOT = { has_global_flag = mdr_sp_tok2020_awarded }', 'Tokio sin adjudicar'),
                                 ('country_exists = JAP NOT = { check_variable = { global.mdr_sp_tok2020_host = JAP.id } }', 'Tokio con otra sede'),
                                 ('country_exists = QAT NOT = { check_variable = { global.mdr_sp_wc2022_host = QAT.id } }', 'el Mundial de 2022 con otra sede')])
    section('refugiados', [(f'country_exists = {s} country_exists = {h} {h} = {{ NOT = {{ check_variable = {{ mdr_ref_from@{s} > {int(int(k) * 0.8)} }} }} }}',
                            f'{h} con [?{h}.mdr_ref_from@{s}] mil refugiados de {s}') for s, h, k, _ in rows if int(k) > 500])
    section('envejecimiento', [(f'country_exists = {t} {t} = {{ NOT = {{ has_idea = mdr_aging_{n} }} }}', f'{t} sin mdr_aging_{n}')
                               for t, n in (('JAP', 3), ('KOR', 3), ('CHI', 2), ('USA', 1))])
    section('cansancio de guerra', [(f'country_exists = {t} {t} = {{ NOT = {{ check_variable = {{ mdr_wex > {lo} }} }} }}', f'{t} con cansancio [?{t}.mdr_wex]')
                                    for t, lo in (('AFG', 15), ('SYR', 15), ('YEM', 15), ('SOM', 13), ('UKR', 7))])
    on = 'NOT = { has_game_rule = { rule = mdr_rule_covid option = disabled } } '
    section('pandemia en curso', [
        ('NOT = { has_global_flag = COVID_start_of_pandemic }', 'la pandemia no empezo'),
        ('NOT = { has_global_flag = mdr_out_covid }', 'el panel de pandemia esta cerrado'),
        ('NOT = { check_variable = { global.mdr_pan_dead_world_k > 770 } }', 'muertos en el mundo: [?global.mdr_pan_dead_world_k] mil'),
        ('date < 2020.12.1 country_exists = USA USA = { NOT = { has_idea = mdr_covid_wave } }', 'Estados Unidos sin casos'),
        ('country_exists = CHI CHI = { mdr_pan_has_covid = yes }', 'China con casos'),
        ('date < 2021.8.1 country_exists = NZL NZL = { NOT = { has_country_flag = mdr_pan_closed } }', 'Nueva Zelanda con la frontera abierta'),
        ('has_game_rule = { rule = mdr_rule_covid option = historical } date > 2020.12.28 NOT = { has_global_flag = mdr_covid_vaccines_started }', 'sin vacunas despues del 28 de diciembre')], on)
    section('sin pandemia (regla desactivada)', [
        ('OR = { has_global_flag = mdr_out_covid has_global_flag = COVID_start_of_pandemic any_country = { OR = { mdr_pan_has_covid = yes has_idea = mdr_2020_covid_1 has_idea = mdr_2020_covid_2 } } }',
         'hay pandemia con la regla desactivada')], 'has_game_rule = { rule = mdr_rule_covid option = disabled } ')
    w(2, 'log = "[GetDateText]: MDR 2020 PAS MUNDO: muertos por COVID [?global.mdr_pan_dead_world_k|0] mil, calentamiento [?global.mdr_warming|2]"')
    w(2, 'log = "[GetDateText]: MDR 2020 PAS FIN: [?global.mdr_2020_pas_bad] fallas"')
    w(1, '}')
    w(0, '}')


def main():
    build()
    text = '\n'.join(L) + '\n'
    if text.count('{') != text.count('}'):
        sys.exit('Unbalanced braces')
    (ROOT / 'common/scripted_effects/mdr_2020_past_gen.txt').write_text(text, encoding='utf-8', newline='\n')
    print(f'{len(L)} lines written')


if __name__ == '__main__':
    main()

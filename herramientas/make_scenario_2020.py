# Genera el inicio del 17 de agosto de 2020 (paz, reparto de estados, titeres y control):
#   common/scripted_effects/mdr_scenario_2020.txt   lo que corre al empezar la partida
#   history/states, history/countries               copias de MD con un bloque 2020.8.17 agregado, para que el menu ya muestre ese mapa
#   common/scripted_effects/mdr_2020_politics.txt    gobernantes, partidos, elecciones, enfoques, leyes y recursos (tabla: politica_2020.py)
#   common/scripted_effects/mdr_2020_factions.txt    facciones y organizaciones (tablas: facciones_2020.py)
#   common/scripted_effects/00_yearly_effects.txt    copia de MD sin los sucesos de 2000 en este inicio
#   history/units/MDR_2020_*.txt                     tropas de MD de FSA y NUS, llevadas a su propio territorio
# Todo sale de las tablas de abajo; valida estados y etiquetas contra Millennium Dawn. Correr desde la carpeta del mod:
#   python herramientas/make_scenario_2020.py
# Correrlo tambien despues de actualizar MD: avisa si un estado, un duenio inicial o una etiqueta cambio.
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facciones_2020
import politica_2020_gen
from proyectos_2020 import PROJECTS_2020   # special projects finished between 2000 and 2020
sys.stdout.reconfigure(encoding='utf-8')

MARK = '# Realpolitik 2020 start (herramientas/make_scenario_2020.py)'
DATE = '2020.8.17'

MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(os.path.dirname(MOD), 'Millennium-Dawn-2.0.3')
OUT = os.path.join(MOD, 'common/scripted_effects/mdr_scenario_2020.txt')

# Countries that are gone by 2020 -> who absorbs them, and the states that come with them.
GONE = [
	('CHE', 'SOV', [672]), ('ACE', 'IND', [622]), ('TML', 'SRI', [481]), ('NPM', 'NEP', [489]),
	('UNI', 'AGL', [297, 300, 301]), ('AFR', 'SIE', [357]), ('LUR', 'LIB', [356]),
	('MLC', 'DRC', [312, 314]), ('RCD', 'DRC', [310]),
	('PUK', 'KUR', [630]), ('IEK', 'KUR', [1078]),
	('SNA', 'SOM', [593, 1223, 1224]), ('SWS', 'SOM', [584]), ('JUB', 'SOM', [581]),
]
# Subjects of 2000 that are independent by 2020 (overlord, subject).
FREED = [('SER', 'MNT'), ('SYR', 'LEB'), ('PAL', 'HAM'), ('RWA', 'RCD'), ('UGA', 'MLC'), ('LIB', 'AFR')]
# Subjects of 2020 that MD does not have in 2000: overlord, subject, autonomy level (each has a _colored twin for MD's game rule).
SUBJECTS = [
	('IRQ', 'KUR', 'autonomy_autonomous_state'),
	('SOV', 'DPR', 'autonomy_satellite_state'), ('SOV', 'LPR', 'autonomy_satellite_state'),
	('SOV', 'ABK', 'autonomy_satellite_state'), ('SOV', 'SOO', 'autonomy_satellite_state'), ('SOV', 'PMR', 'autonomy_satellite_state'),
	('TUR', 'NCY', 'autonomy_satellite_state'), ('TUR', 'FSA', 'autonomy_satellite_state'),
]
# Subjects of 2000 that are still right.
KEPT = [('ARM', 'NKR'), ('CHI', 'HKG'), ('CHI', 'MAC'), ('DEN', 'FAO'), ('DEN', 'GRN'), ('ISR', 'PAL')]
# States that move between countries that exist in 2000.
MOVED = [('SOV', [669]), ('SUD', [923]), ('AFG', [409, 410, 412, 414, 415, 1207, 1208])]
# Countries that appear: tag, country the land comes from, states (the first one is transferred first), capital.
NEW = [
	('DPR', 'UKR', [693], 693), ('LPR', 'UKR', [1075], 1075),
	('TIM', 'IND', [734, 1226], 734),
	('ROJ', 'SYR', [193, 191, 994, 995], 193), ('NUS', 'SYR', [190], 190), ('FSA', 'SYR', [575], 575),
	('HOR', 'LBA', [396, 392, 395, 397, 579, 919, 920, 1100, 1101, 1202, 1203, 1204], 396),
	# 196 stays with Yemen: despite its name it is Shabwa (Ataq) down to the coast, not the Bayda highlands.
	('HOU', 'YEM', [195, 951, 1103, 1104], 195),
]
# Names and flags of 2000 that no longer applied. None = the country's own name and flag; KEEP_DYNAMIC keeps MD's flag switcher.
COSMETIC = {
	'SER': None, 'KUR': None, 'SSU': None, 'RWA': None, 'DRC': None, 'AFG': None, 'BRM': None,   # Yugoslavia, KDP, SPLA, old flags, Northern Alliance
	'KOS': 'KOS_democratic', 'GEO': 'GEO_democratic', 'MAU': 'MAU_NEW', 'IRQ': 'IRQ',            # MD's own tags
	'LBA': 'GNA', 'AIA': 'SHB_neutrality',                                                                   # Government of National Accord, Al-Shabaab
	'TAL': 'MDR_TALIBAN', 'FYR': 'MDR_NORTH_MACEDONIA', 'SWA': 'MDR_ESWATINI',                     # ours (gfx/flags, mdr_scenario_2020_l_*.yml)
}
# Wars of 2000 between countries that still exist in 2020: their declaration is skipped in this start, so there is no peace to announce.
NOWAR = {'ERI': ['ETH'], 'SUD': ['SSU']}
# Wars really being fought on 17 August 2020. MD_WARS are already declared by MD's history (2000.1.1) and simply go on; the others are
# declared in our 2020 block: attacker, defender, allies of the attacker. Left out on purpose: Donbas (truce of July 2020; Donetsk and Luhansk are
# Russian subjects, so it would be Russia against Ukraine), Idlib (the Moscow ceasefire of 5 March 2020 held until 27 November 2024; as a war, the AI took Idlib in 8 days) and the Free Syrian Army (subject of Turkey: it would be NATO against Damascus).
MD_WARS = [('TAL', 'AFG'), ('AIA', 'SOM'), ('AIA', 'PUN')]
NEW_WARS = [('LBA', 'HOR', []), ('YEM', 'HOU', ['SAU'])]
ARMY = {}   # since 23 December 2026 every army comes from ejercito_2020.py (MDR20A_*)
# Air wings: mar_aire_2020.py (MDR20V_*). Ukraine's fleet: Sevastopol -> Odesa.
AIR = {}
NAVY = {'UKR': ('UKR_2000_naval_mtg', 3686, 11670)}
# Capitals moved before the land changes hands (the old one is lost) and after it (the real one is recovered).
CAPITAL_BEFORE = [('YEM', 198), ('TAL', 1152)]
CAPITAL_AFTER = [('AFG', 414), ('LIB', 356), ('SOM', 593), ('BRM', 505)]
# Cores granted on top of what Millennium Dawn's states already have.
CORES = [('SOV', [669, 672]), ('IND', [622]), ('KUR', [1078]),
	('HOR', [391, 393, 918]), ('HOU', [194, 196, 197, 198, 199, 200, 952, 1077, 1105])]   # rival governments of the same country
# Rebel cores removed, as Millennium Dawn does when these wars end.
CORES_OFF = [('UNI', [296, 297, 298, 299, 300, 301]), ('AFR', [357, 358]), ('LUR', [355, 356]), ('NPM', [485, 489])]
# Wars of the 2000 history, as a second pass after the general one.
WARS = '''AFR-SIE LIB-SIE AIA-JUB AIA-SNA AIA-SOM AIA-SWS AIA-PUN ERI-ETH IND-ACE LUR-LIB LUR-AFR GUI-LIB GUI-AFR MLC-DRC RCD-DRC
UGA-DRC RWA-DRC NEP-NPM SNA-SOM SNA-SWS SNA-JUB SOM-SWS SOM-JUB SOV-CHE SRI-TML SUD-SSU TAL-AFG UNI-AGL'''.split()
# Countries whose states may start 2000 with provinces in enemy hands: full control goes back to the owner.
CONTROL = 'SSU SUD DRC AGL SIE LIB NEP SRI SOM PUN AIA AFG TAL ERI ETH'.split()
# Economy recalculated once the map is final (the new countries do it in Millennium Dawn's own new-nation effect).
REFRESH = 'SOV UKR IND SRI NEP AGL SIE LIB DRC SUD SSU AFG TAL KUR IRQ SOM SYR LBA YEM SER MNT LEB'.split()
# Untouched, but the diagnostic watches them as well.
WATCH = 'NKR ABK SOO PMR NCY HAM HEZ SHA KAC KAR SHN WAA KOS MNT LEB PUN SML UKR SYR LBA YEM IRQ KUR SSU SUD DRC RWA AIA SOM ERI ETH FSA PAL HKG MAC'.split()
FREE = 'KOS MNT LEB HAM'.split()

errs = []
def read(p): return re.sub(r'#.*', '', open(p, encoding='utf-8-sig', errors='replace').read())
state = {}
paths = {}
def ours(f): return MARK in open(f, encoding='utf-8-sig', errors='replace').read()
for f in glob.glob(MD + '/history/states/*.txt') + [f for f in glob.glob(MOD + '/history/states/*.txt') if not ours(f)]:
	if not re.match(r'\d', os.path.basename(f)): continue
	t = read(f); i = int(re.search(r'\bid\s*=\s*(\d+)', t).group(1))
	o = re.search(r'\bowner\s*=\s*(\w+)', t); paths[i] = f
	state[i] = dict(name=os.path.basename(f)[:-4].split('-', 1)[1].strip(), owner=o and o.group(1), cores=re.findall(r'add_core_of\s*=\s*(\w+)', t),
		ctl=(re.findall(r'\bcontroller\s*=\s*(\w+)', t) or [None])[-1], held=[(a, re.findall(r'set_province_controller\s*=\s*(\d+)', b)) for a, b in re.findall(r'\b([A-Z]\w\w)\s*=\s*\{((?:\s*set_province_controller\s*=\s*\d+)+)\s*\}', t)])
tags = set()
for f in glob.glob(MD + '/common/country_tags/*.txt'):
	tags |= set(re.findall(r'^\s*(\w{3})\s*=', read(f), re.M))
if not state or not tags: sys.exit('No encuentro Millennium Dawn en ' + MD)

final = {i: s['owner'] for i, s in state.items()}
def move(i, frm, to):
	if i not in state: errs.append(f'estado {i} no existe'); return
	if frm and final[i] != frm: errs.append(f'estado {i} {state[i]["name"]}: en MD es de {final[i]}, la tabla esperaba {frm}')
	final[i] = to
for old, new, ids in GONE:
	for i in ids: move(i, old, new)
for new, ids in MOVED:
	for i in ids: move(i, None, new)
for new, old, ids, cap in NEW:
	for i in ids: move(i, old, new)
	if cap not in ids: errs.append(f'capital de {new} fuera de sus estados')
for old, new, ids in GONE:
	left = [i for i, o in final.items() if o == old]
	if left: errs.append(f'{old} debia desaparecer y le quedan {left}')
POL = politica_2020_gen.Politics(MOD, MD, {o for o in final.values() if o})
errs += POL.err; POL.err.clear()
FAC = facciones_2020.Factions(MD, {o for o in final.values() if o}, {q[1]: q[0] for q in KEPT + SUBJECTS})
errs += FAC.err
for t, c in CAPITAL_BEFORE + CAPITAL_AFTER:
	if final.get(c) != t: errs.append(f'capital {c} no es de {t}')
used = {x for row in GONE for x in row[:2]} | {x for row in FREED + KEPT + [q[:2] for q in SUBJECTS] for x in row} | {r[0] for r in MOVED + CORES + CORES_OFF} | {x for r in NEW for x in r[:2]} | {x for w in WARS for x in w.split('-')} | set(CONTROL + REFRESH + WATCH)
errs += [f'etiqueta {t} no existe' for t in sorted(used - tags)]
# Every subject MD's history creates has to be freed, absorbed or listed as still right.
start_subjects = set()
politics = {}
for f in glob.glob(MD + '/history/countries/*.txt'):
	t = read(f); tag = os.path.basename(f)[:3]
	start_subjects |= set(re.findall(r'set_autonomy\s*=\s*\{\s*target\s*=\s*(\w+)', t)) | set(re.findall(r'(?<!\w)puppet\s*=\s*(\w{3})\b', t))
	if tag in [q[1] for q in SUBJECTS]:
		politics[tag] = dict(rp=POL.rows[tag]['rp']) if tag in POL.rows else {}
odd = start_subjects - {x[1] for x in FREED + KEPT}
if odd: errs.append(f'subditos de MD sin revisar: {sorted(odd)}')
if errs: sys.exit('ERROR\n  ' + '\n  '.join(errs))

L = []
def w(n, s=''): L.append('\t' * n + s if s else '')
def nm(i): return state[i]['name']

w(0, '# GENERATED by herramientas/make_scenario_2020.py: edit its tables, not this file.')
w(0, "# Second start, 17 August 2020 (common/bookmarks/mdr_2020.txt). Millennium Dawn's history files hold 2000.1.1 blocks, which also apply")
w(0, '# to a later start. The map, the subjects and the capitals already come right from our 2020.8.17 blocks in history/, so the menu shows them;')
w(0, '# this ends the wars, checks every state again and recalculates. Nothing else is moved to 2020 yet.')
w(0, '# Called once from on_startup (mdr_on_actions.txt) before any other calculation of ours, only when mdr_start_2020 is true.')
w(0)
w(0, 'mdr_scenario_2020 = {')
w(1, 'set_global_flag = mdr_2020_done')
w(1, '# Silences our own hooks (captured generals, land area) while the map is rebuilt; it expires by itself.')
w(1, 'set_global_flag = { flag = mdr_2020_building days = 2 value = 1 }')
w(1, 'mdr_2020_flags = yes')
w(1, 'mdr_2020_peace = yes')
w(1, 'mdr_2020_free_subjects = yes')
w(1, 'mdr_2020_states = yes')
w(1, 'mdr_2020_cores = yes')
w(1, 'mdr_2020_new_countries = yes')
w(1, 'mdr_2020_subjects = yes')
w(1, 'mdr_2020_focuses = yes')
w(1, 'mdr_2020_politics_repair = yes')
w(1, 'mdr_2020_factions = yes')
w(1, 'mdr_2020_resources = yes')
w(1, 'mdr_2020_recalculate = yes')
w(1, 'mdr_2020_tension = yes')
w(1, 'log = "[GetDateText]: MDR 2020: scenario set up"')
w(1, 'mdr_2020_check = yes')
w(1, 'mdr_2020_pol_check = yes')
w(1, 'mdr_2020_factions_check = yes')
w(1, 'mdr_2020_army_check = yes')
w(1, '# Remembers which players start in a faction: the repair one hour in must not undo what they did while paused.')
w(1, 'every_country = { limit = { is_ai = no is_in_faction = yes } set_country_flag = mdr_2020_started_in_faction }')
w(1, 'USA = {')
w(2, 'country_event = { id = mdr_2020.1 hours = 1 }')
w(2, 'country_event = { id = mdr_2020.2 days = 30 }')
w(2, 'country_event = { id = mdr_2020.2 days = 130 }')
w(2, 'country_event = { id = mdr_2020.4 days = 30 }')
w(1, '}')
w(0, '}')
w(0)
w(0, '# Marks as finished what already happened by 2020, so neither Millennium Dawn nor this mod plays it again over the new map.')
w(0, 'mdr_2020_flags = {')
w(1, "# MD's end-of-war hooks run on every annexation: without these flags they strip cores (Libya: every one of them), move capitals and show news.")
for f in ['GLOBAL_angolan_civil_war_over', 'GLOBAL_sierra_leonean_civil_war_over', 'GLOBAL_liberian_civil_war_over', 'GLOBAL_nepal_civil_war_over', 'GLOBAL_libyan_civil_war_over', 'second_sudanese_civil_war_over', 'war_in_darfur', 'war_in_darfur_over']:
	w(1, 'set_global_flag = ' + f)
w(1, '# Montenegro (2006) and Kosovo (2008) are independent: no referendum, no status talks (mdr_balkans.txt).')
for f in ['mdr_bal_mnt_done', 'mdr_kos_talks', 'mdr_kos_done', 'mdr_kos_declared', 'mdr_bal_icj_done', 'mdr_bal_brussels']:
	w(1, 'set_global_flag = ' + f)
w(1, 'SER = { set_country_flag = SER_montenegro_independence_dead }')
w(1, "# Millennium Dawn's troop treaty between NATO and the CSTO: its AI signed it on the second day of 2020.")
w(1, 'set_global_flag = NATO_CSTO_treaty_adandoned')
w(0, '}')
w(0)
w(0, '# Safety net: the history copies already skip these wars, so normally there is nothing to end (a white peace made here shows a popup).')
w(0, '# Every war of 2000 ends and the ones of 2020 go on. The list below only repeats the loop, in case it skips a side.')
w(0, 'mdr_2020_peace = {')
KEEP_WARS = [(a, b) for a, b in MD_WARS] + [(a, b) for a, b, _ in NEW_WARS] + [(x, b) for _, b, al in NEW_WARS for x in al]
def pair(a, b): return f'AND = {{ tag = {a} PREV = {{ tag = {b} }} }} AND = {{ tag = {b} PREV = {{ tag = {a} }} }}'
w(1, 'every_country = {')
w(2, 'limit = { has_war = yes }')
w(2, 'every_enemy_country = {')
w(3, 'limit = { NOT = { OR = { ' + ' '.join(pair(a, b) for a, b in KEEP_WARS) + ' } } }')
w(3, 'white_peace = PREV')
w(2, '}')
w(1, '}')
for x in WARS:
	a, b = x.split('-')
	if (a, b) not in KEEP_WARS: w(1, f'if = {{ limit = {{ {a} = {{ has_war_with = {b} }} }} {a} = {{ white_peace = {b} }} }}')
w(1, '# The wars of 2020 are declared in the history copies. Only if one of them is missing it is declared here.')
for a, b, al in NEW_WARS:
	w(1, f'if = {{ limit = {{ country_exists = {a} country_exists = {b} {a} = {{ NOT = {{ has_war_with = {b} }} }} }} {a} = {{ declare_war_on = {{ target = {b} type = civil_war }} }} }}')
	for x in al: w(1, f'if = {{ limit = {{ {a} = {{ has_war_with = {b} }} {x} = {{ NOT = {{ has_war_with = {b} }} }} }} {x} = {{ add_to_war = {{ targeted_alliance = {a} enemy = {b} }} }} }}')
w(1, '# Idlib: the Moscow ceasefire of 5 March 2020, until the offensive of November 2024 (make_2020_after.py declares that war).')
w(1, 'if = { limit = { country_exists = SYR country_exists = NUS SYR = { NOT = { has_war_with = NUS } } } SYR = { set_truce = { target = NUS days = 1561 } } }')
w(1, 'nep_remove_guerrilla_effect = yes')
w(1, 'NEP = { if = { limit = { has_idea = NEP_National_Unity_Campaign } remove_ideas = NEP_National_Unity_Campaign } }')
w(0, '}')
w(0)
w(0, '# Montenegro (2006), Lebanon (2005) and Gaza (Hamas since 2007) answer to nobody else by 2020; the rebel ones are freed so they can be absorbed cleanly.')
w(0, 'mdr_2020_free_subjects = {')
for o, s in FREED:
	w(1, f'if = {{ limit = {{ {s} = {{ is_subject_of = {o} }} }} {o} = {{ set_autonomy = {{ target = {s} autonomy_state = autonomy_free }} }} }}')
w(1, 'if = { limit = { KOS = { is_subject_of = SER } } SER = { set_autonomy = { target = KOS autonomy_state = autonomy_free } } }')
w(1, 'MNT = { drop_cosmetic_tag = yes clear_variable = dynamic_flag_variant }')
w(0, '}')
w(0)
w(0, 'mdr_2020_states = {')
w(1, '# Capitals out of the land about to be lost.')
for t, c in CAPITAL_BEFORE: w(1, f'{t} = {{ set_capital = {{ state = {c} }} }} # {nm(c)}')
w(1, "# Rebels of 2000: annexed, so MD's own on_annex cleans the UN, influence and GDP lists. Then each state is checked by hand.")
for old, new, ids in GONE:
	w(1, f'if = {{ limit = {{ country_exists = {old} }} {new} = {{ annex_country = {{ target = {old} transfer_troops = no }} }} }}')
	for i in ids: w(1, f'if = {{ limit = {{ NOT = {{ {i} = {{ is_owned_by = {new} }} }} }} {new} = {{ transfer_state = {i} }} }} # {nm(i)}')
w(1, '# Land that changes hands between countries that go on existing.')
for new, ids in MOVED:
	for i in ids: w(1, f'if = {{ limit = {{ NOT = {{ {i} = {{ is_owned_by = {new} }} }} }} {new} = {{ transfer_state = {i} }} }} # {nm(i)}')
w(1, '# Countries that did not exist in 2000. The first transfer creates them.')
for new, old, ids, cap in NEW:
	for i in ids: w(1, f'if = {{ limit = {{ NOT = {{ {i} = {{ is_owned_by = {new} }} }} }} {new} = {{ transfer_state = {i} }} }} # {nm(i)}')
	w(1, f'{new} = {{ set_capital = {{ state = {cap} }} }}')
for t, c in CAPITAL_AFTER: w(1, f'{t} = {{ set_capital = {{ state = {c} }} }} # {nm(c)}')
w(1, '# Provinces the 2000 history leaves in enemy hands (Upper Nile, South Kivu and scattered ones).')
for i in sorted(i for i, o in final.items() if o in CONTROL or o != state[i]['owner']):
	w(1, f'if = {{ limit = {{ NOT = {{ {i} = {{ is_fully_controlled_by = {final[i]} }} }} }} {final[i]} = {{ set_state_controller = {i} }} }} # {nm(i)}')
w(0, '}')
w(0)
w(0, 'mdr_2020_cores = {')
w(1, '# The old owners (Ukraine, Syria, Libya, Yemen) keep theirs.')
for t, ids in CORES + [(n[0], n[2]) for n in NEW]:
	for i in ids:
		if t not in state[i]['cores']: w(1, f'{i} = {{ add_core_of = {t} }}')
for t, ids in CORES_OFF:
	for i in ids:
		if t in state[i]['cores']: w(1, f'{i} = {{ remove_core_of = {t} }}')
w(0, '}')
w(0)
w(0, "# MD's start-up only covers the countries that exist on day one; ingame_startup_nations_effect is its own set-up for new ones")
w(0, '# (economy, politics, influence, technology of the parent, which is PREV). Only for a country MD has not started yet: the ones that')
w(0, '# already exist when the game loads (history/) went through its normal start-up.')
w(0, 'mdr_2020_new_countries = {')
w(1, '# No longer under United Nations administration.')
w(1, 'TIM = { drop_cosmetic_tag = yes }')
for new, old, ids, cap in NEW:
	w(1, f'if = {{ limit = {{ {new} = {{ NOT = {{ has_variable = last_quarter_gdp_total }} }} }} {old} = {{ {new} = {{ ingame_startup_nations_effect = yes if = {{ limit = {{ is_ai = yes }} give_AI_templates = yes }} }} }} }}')
w(0, '}')
w(0)
w(0, '# Subjects of 2020: the Kurdistan region of Iraq, the statelets Russia sustains and the two territories Turkey does.')
w(0, "# MD's on_puppet gives a new subject its overlord's party and pulls Russia's into the CSTO. To avoid both, the overlord shows the")
w(0, "# subject's own party and the subject carries the CSTO idea only while the autonomy is being set.")
w(0, 'mdr_2020_subjects = {')
for o, t, a in SUBJECTS:
	w(1, 'if = {')
	w(2, f'limit = {{ country_exists = {o} country_exists = {t} {t} = {{ NOT = {{ is_subject_of = {o} }} }} }}')
	if o == 'SOV': w(2, f'{t} = {{ add_ideas = CSTO_member }}')
	w(2, f'{o} = {{')
	w(3, 'set_variable = { mdr_2020_party = ruling_party }')
	w(3, f'set_variable = {{ ruling_party = {t}.ruling_party }}')
	w(3, 'if = {')
	w(4, 'limit = { has_global_flag = GAME_RULE_allow_colored_puppets }')
	w(4, f'set_autonomy = {{ target = {t} autonomy_state = {a}_colored end_wars = yes end_civil_wars = yes }}')
	w(3, '}')
	w(3, 'else = {')
	w(4, f'set_autonomy = {{ target = {t} autonomy_state = {a} end_wars = yes end_civil_wars = yes }}')
	w(3, '}')
	w(3, 'set_variable = { ruling_party = mdr_2020_party }')
	w(3, 'clear_variable = mdr_2020_party')
	w(2, '}')
	if o == 'SOV': w(2, f'{t} = {{ remove_ideas = CSTO_member }}')
	w(2, f'{t} = {{ mdr_2020_pol_{t} = yes }}')
	w(1, '}')
w(0, '}')
w(0)
w(0, '# Safety net, one hour in: only acts if the game ran on_puppet after the set-up instead of during it.')
w(0, 'mdr_2020_subjects_repair = {')
for o, t, a in SUBJECTS:
	w(1, f'if = {{ limit = {{ country_exists = {t} {t} = {{ NOT = {{ check_variable = {{ ruling_party = {politics[t]["rp"]} }} }} }} }} {t} = {{ mdr_2020_pol_{t} = yes }} }}')
	if o == 'SOV': w(1, f'if = {{ limit = {{ country_exists = {t} {t} = {{ has_idea = CSTO_member }} }} {t} = {{ remove_ideas = CSTO_member remove_from_tech_sharing_group = CSTO_Tech_Share if = {{ limit = {{ is_in_faction = yes }} leave_faction = yes }} }} }}')
w(0, '}')
w(0)
w(0, "# MD computed GDP, budget and neighbours in its own on_startup, with the 2000 map.")
w(0, 'mdr_2020_recalculate = {')
for t in REFRESH: w(1, f'if = {{ limit = {{ country_exists = {t} }} {t} = {{ mdr_2020_refresh = yes }} }}')
w(1, 'set_power_ranking_ideas_for_every_country = yes')
w(1, 'rebuild_country_classification_arrays = yes')
w(0, '}')
w(0)
w(0, 'mdr_2020_refresh = {')
w(1, 'ingame_update_setup = yes')
w(1, "# Same clean baseline as MD's start-up: otherwise the first quarter reads the land won or lost as growth or recession.")
w(1, 'set_variable = { gdpc_converging_var = gdp_per_capita }')
w(1, 'set_variable = { last_quarter_gdp_total = gdp_total }')
w(1, 'set_variable = { last_quarter_gdpc_total = gdp_per_capita }')
w(1, 'update_neighbors_effects = yes')
w(1, 'calculate_expected_spending = yes')
w(0, '}')
w(0)
w(0, '# Diagnostic rule only: writes MDR 2020 OK or MDR 2020 FALLA in game.log (at the start, 30 and 130 days later).')
w(0, 'mdr_2020_check = {')
w(1, 'if = { limit = { mdr_diag_on = yes }')
w(2, 'set_variable = { global.mdr_2020_bad = 0 }')
def section(title, rows):
	w(2, 'set_variable = { global.mdr_2020_sec = 0 }')
	for r in rows: w(2, r)
	w(2, f'if = {{ limit = {{ check_variable = {{ global.mdr_2020_sec = 0 }} }} log = "[GetDateText]: MDR 2020 OK: {title}" }}')
	w(2, 'add_to_variable = { global.mdr_2020_bad = global.mdr_2020_sec }')
BAD = 'add_to_variable = { global.mdr_2020_sec = 1 }'
# Countries at war: their land, capital and existence are only checked in the first days; later the front decides.
EARLY = 'has_global_flag = mdr_2020_building '
FIGHT = {x for q in KEEP_WARS for x in q}
watch = sorted(i for i, o in final.items() if o in set(WATCH) | {n[0] for n in NEW} | {t for t, _ in MOVED if t != 'SOV'} | {g[1] for g in GONE if g[1] not in ('SOV', 'IND')} or final[i] != state[i]['owner'])
section(f'{len(watch)} estados con su duenio y controlador', [f'{i} = {{ if = {{ limit = {{ {EARLY if final[i] in FIGHT else ""}{"NOT = { has_global_flag = mdr_aft_ok_kar_t } " if i in (1036, 1037) else ""}NOT = {{ is_owned_and_controlled_by = {final[i]} }} }} {BAD} log = "[GetDateText]: MDR 2020 FALLA: estado {i} {nm(i)} debia ser de {final[i]}, propietario [THIS.owner.GetTag], controlador [THIS.controller.GetTag]" }} }}' for i in watch])
# Iraq against Kuwait is left out: the automatic diagnostic starts that war by itself in the first weeks (mdr_dauto.9).
section(f'{len(KEEP_WARS)} guerras de 2020', [f'if = {{ limit = {{ {EARLY}{a} = {{ NOT = {{ has_war_with = {b} }} }} }} {BAD} log = "[GetDateText]: MDR 2020 FALLA: falta la guerra {a}-{b}" }}' for a, b in KEEP_WARS])
section('ninguna guerra de mas', [f'if = {{ limit = {{ {EARLY}}} every_country = {{ limit = {{ has_war = yes NOT = {{ OR = {{ ' + ' '.join(f'tag = {t}' for t in sorted(FIGHT)) + f' }} }} }} {BAD} log = "[GetDateText]: MDR 2020 FALLA: [THIS.GetTag] esta en guerra y no deberia" }} }}']
	+ [f'if = {{ limit = {{ {a} = {{ has_war_with = {b} }} }} {BAD} log = "[GetDateText]: MDR 2020 FALLA: sigue la guerra de 2000 {a}-{b}" }}' for a, b in (x.split('-') for x in WARS) if (a, b) not in KEEP_WARS])
section('desaparecieron ' + ' '.join(g[0] for g in GONE), [f'if = {{ limit = {{ country_exists = {g[0]} }} {BAD} log = "[GetDateText]: MDR 2020 FALLA: {g[0]} debia desaparecer y existe" }}' for g in GONE])
section('existen ' + ' '.join(n[0] for n in NEW), [f'if = {{ limit = {{ {EARLY if n[0] in FIGHT else ""}NOT = {{ country_exists = {n[0]} }} }} {BAD} log = "[GetDateText]: MDR 2020 FALLA: {n[0]} debia existir y no existe" }}' for n in NEW]
	+ [f'if = {{ limit = {{ country_exists = {n[0]} {n[0]} = {{ NOT = {{ check_variable = {{ gdp_total > 0 }} }} }} }} {BAD} log = "[GetDateText]: MDR 2020 FALLA: {n[0]} sin PIB" }}' for n in NEW])
pairs = KEPT + [q[:2] for q in SUBJECTS]
section(f'{len(pairs)} titeres correctos y ninguno de mas', [f'if = {{ limit = {{ country_exists = {t} NOT = {{ {t} = {{ is_subject_of = {o} }} }} }} {BAD} log = "[GetDateText]: MDR 2020 FALLA: {t} debia ser titere de {o}" }}' for o, t in pairs]
	+ ['every_country = { limit = { is_subject = yes NOT = { OR = { ' + ' '.join(f'tag = {t}' for _, t in pairs) + ' } } } ' + BAD + ' log = "[GetDateText]: MDR 2020 FALLA: [THIS.GetTag] es titere y no deberia" }']
	+ [f'if = {{ limit = {{ NOT = {{ country_exists = {t} }} }} {BAD} log = "[GetDateText]: MDR 2020 FALLA: {t} debia existir y no existe" }}' for t in FREE])
# Only in the first days: later an election may change them.
section('titeres con su propio partido al empezar', [f'if = {{ limit = {{ has_global_flag = mdr_2020_building country_exists = {t} {t} = {{ NOT = {{ check_variable = {{ ruling_party = {politics[t]["rp"]} }} }} }} }} {BAD} log = "[GetDateText]: MDR 2020 FALLA: {t} tiene el partido [?{t}.ruling_party]" }}' for _, t, _ in SUBJECTS])
section('capitales en estado propio', [f'if = {{ limit = {{ {EARLY if t in FIGHT else ""}country_exists = {t} {t} = {{ capital_scope = {{ NOT = {{ is_owned_by = {t} }} }} }} }} {BAD} log = "[GetDateText]: MDR 2020 FALLA: {t} tiene la capital en un estado ajeno" }}' for t in sorted({n[0] for n in NEW} | {n[1] for n in NEW} | {t for t, _ in CAPITAL_BEFORE + CAPITAL_AFTER})])
w(2, 'log = "[GetDateText]: MDR 2020 FIN: [?global.mdr_2020_bad] fallas"')
w(1, '}')
w(0, '}')

s = '\n'.join(L) + '\n'
assert s.count('{') == s.count('}')
s = s.replace('duenio', 'propietario').encode('ascii').decode()
open(OUT, 'w', encoding='utf-8', newline='\n').write(s)
print(f'{OUT}: {len(L)} lineas, {len(watch)} estados vigilados, {sum(final[i] != state[i]["owner"] for i in state)} cambian de propietario')

# ---- history: the same tables as dated blocks, which the game applies when the 2020 start is chosen (as the base game does with 1939)
def close_of(raw, start):
	"""Index of the brace that closes the block whose content begins at start (comments skipped)."""
	d, i = 1, start
	while True:
		c = raw[i]
		if c == '#': i = raw.index('\n', i)
		elif c == '{': d += 1
		elif c == '}':
			d -= 1
			if d == 0: return i
		i += 1
def text(f): return open(f, encoding='utf-8', newline='').read()
wrote = {}
def block(lines, n):
	t = '\t' * n
	return f'{t}{MARK}\n{t}{DATE} = {{\n' + ''.join(f'{t}\t{l}\n' for l in lines) + f'{t}}}\n'
gains = {}
for t, ids in CORES + [(n[0], n[2]) for n in NEW]:
	for i in ids: gains.setdefault(i, []).append(f'add_core_of = {t}') if t not in state[i]['cores'] else None
for t, ids in CORES_OFF:
	for i in ids: gains.setdefault(i, []).append(f'remove_core_of = {t}') if t in state[i]['cores'] else None
nstates = 0
for i, st in sorted(state.items()):
	o, lines = final[i], []
	held = [p for who, ps in st['held'] if who != o for p in ps]
	if o != st['owner']: lines.append(f'owner = {o}')
	if o != st['owner'] or (st['ctl'] and st['ctl'] != o): lines.append(f'controller = {o}')
	lines += gains.get(i, [])
	if held: lines.append(f'{o} = {{ ' + ' '.join(f'set_province_controller = {p}' for p in held) + ' }')
	if not lines: continue
	raw = text(paths[i]); h = re.search(r'(?m)^\s*history\s*=\s*\{', raw); e = close_of(raw, h.end())
	nl = raw.rindex('\n', 0, e) + 1
	assert not raw[nl:e].strip(), paths[i]
	new = raw[:nl] + block(lines, 2) + raw[nl:]
	wrote[f'history/states/{os.path.basename(paths[i])}'] = new; nstates += 1

country = {}
def c(t, *l): country.setdefault(t, []).extend(l)
for t, cap in CAPITAL_BEFORE + CAPITAL_AFTER: c(t, f'set_capital = {{ state = {cap} }}')
for new, old, ids, cap in NEW:
	if int(re.search(r'capital\s*=\s*(\d+)', read(glob.glob(f'{MD}/history/countries/{new} - *.txt')[0])).group(1)) != cap: c(new, f'set_capital = {{ state = {cap} }}')
c('MNT', 'SER = { set_autonomy = { target = MNT autonomy_state = autonomy_free } }', 'drop_cosmetic_tag = yes')
c('SYR', 'set_autonomy = { target = LEB autonomy_state = autonomy_free }')
c('PAL', 'set_autonomy = { target = HAM autonomy_state = autonomy_free }')
c('TIM', 'drop_cosmetic_tag = yes')
c('NPM', 'NEP = { set_province_controller = 4987 }')
for o, t, a in SUBJECTS:
	c(t, 'if = {', '\tlimit = { has_global_flag = GAME_RULE_allow_colored_puppets }', f'\t{o} = {{ set_autonomy = {{ target = {t} autonomy_state = {a}_colored }} }}', '\telse = {', f'\t\t{o} = {{ set_autonomy = {{ target = {t} autonomy_state = {a} }} }}', '\t}', '}')
for t, tag in COSMETIC.items():
	c(t, f'set_cosmetic_tag = {tag}' if tag else 'drop_cosmetic_tag = yes', 'clr_country_flag = dynamic_flag', 'clr_country_flag = dynamic_rebel_flag', 'clear_variable = dynamic_flag_variant')
# Russia: the flag with the eagle, as Millennium Dawn's own flag system gives Putin's party later on (variant 2). The system stays on.
c('SOV', 'set_cosmetic_tag = SOV_AUTH', 'set_variable = { dynamic_flag_variant = 2 }')
for t, foes in NOWAR.items():
	for x in foes: c(t, f'if = {{ limit = {{ has_war_with = {x} }} white_peace = {x} }}')
def no_war(raw):
	"""Every declare_war_on of the file only runs in the 2000 start."""
	out, pos, n = '', 0, 0
	for m in re.finditer(r'(?m)^\t(declare_war_on = \{)', raw):
		e = close_of(raw, m.end()) + 1
		out += raw[pos:m.start()] + '\tif = { # Realpolitik: not in the 2020 start\n\t\tlimit = { NOT = { has_start_date > 2020.1.1 } }\n' + '\n'.join('\t' + l for l in raw[m.start():e].split('\n')) + '\n\t}'
		pos = e; n += 1
	assert n, 'sin guerras'
	return out + raw[pos:]
for a, b, al in NEW_WARS:
	c(a, f'declare_war_on = {{ target = {b} type = civil_war }}', *[f'{x} = {{ add_to_war = {{ targeted_alliance = {a} enemy = {b} }} }}' for x in al])

for t, ps in PROJECTS_2020.items():
	assert t in final.values(), t
	done = text(glob.glob(f'{MD}/history/countries/{t} - *.txt')[0])
	for p in ps:
		assert f'sp:{p}\n' not in done.replace('\r', ''), f'{t} ya tiene {p} en Millennium Dawn'
		c(t, f'complete_special_project = sp:{p}')

# ---- armies on their side of the front
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
prov = {int(p): i for i in state for p in re.search(r'\bprovinces\s*=\s*\{([^}]*)\}', read(paths[i])).group(1).split()}
rgb = {}
for l in open(MOD + '/map/definition.csv', encoding='latin-1'):
	q = l.split(';')
	if q[0].isdigit() and int(q[0]) in prov: rgb[int(q[1]) << 16 | int(q[2]) << 8 | int(q[3])] = int(q[0])
im = np.asarray(Image.open(MOD + '/map/provinces.bmp').convert('RGB')).astype(np.int32)
lut = np.zeros(1 << 24, np.int32)
for k, v in rgb.items(): lut[k] = v
ids = lut[im[..., 0] << 16 | im[..., 1] << 8 | im[..., 2]]
touch = set()
for x, y in ((ids[:-1], ids[1:]), (ids[:, :-1], ids[:, 1:])):
	m = (x != y) & (x > 0) & (y > 0)
	touch |= {tuple(q) for q in np.unique(np.stack([x[m], y[m]], 1), axis=0).tolist()}
def front(t, enemy):
	out = {a for a, b in touch if final[prov[a]] == t and final[prov[b]] == enemy} | {b for a, b in touch if final[prov[b]] == t and final[prov[a]] == enemy}
	assert out, f'{t} y {enemy} no se tocan'
	return sorted(out)
def capital(t):
	blk = ' '.join(country.get(t, [])); m = re.search(r'set_capital = \{ state = (\d+)', blk)
	i = int(m.group(1)) if m else int(re.search(r'capital\s*=\s*(\d+)', read(glob.glob(f'{MD}/history/countries/{t} - *.txt')[0])).group(1))
	return [int(re.search(r'victory_points\s*=\s*\{\s*(\d+)', read(paths[i])).group(1))]
def army(t, name, copies, equip, spot, everybody, nsb):
	raw = text(f'{MD}/history/units/{name}.txt'); places = front(t, spot.split()[1]) if str(spot).startswith('front') else capital(t) if spot == 'capital' else spot
	if not nsb: raw = '\n'.join(l for l in raw.split('\n') if not (name == 'LBA_LNA_forces' and re.search(r'medium_tank_\w*chassis', l)))
	n = [0]; pos = 0; out = ''
	def spread(): n[0] += 1; return places[(n[0] * 7 if len(places) % 7 else n[0]) % len(places)]
	for m in re.finditer(r'(?m)^[ \t]*division\s*=\s*\{', raw):
		e = close_of(raw, m.end()) + 1; one = raw[m.start():e]
		for k in range(copies):
			def place(q): return q[1] + (q[2] if not everybody and not k and final[prov[int(q[2])]] == t else str(spread()))
			d = re.sub(r'(\blocation\s*=\s*)(\d+)', place, one, count=1)
			if equip: d = re.sub(r'(start_equipment_factor\s*=\s*)([\d.]+)', lambda q: q[1] + (q[2] if float(q[2]) >= equip else str(equip)), d)
			if k: d = re.sub(r'(\bname\s*=\s*"[^"]*)"', lambda q: q[1] + ' ' + 'I' * (k + 1) + '"', d, count=1); d = re.sub(r'(?s)\n\s*division_name\s*=\s*\{.*?\}', '', d, count=1); d = re.sub(r'(?s)\n\s*officer\s*=\s*\{.*?\n\t\t\}', '', d, count=1)
			out += (raw[pos:m.start()] if not k else '\n') + d
		pos = e
	res = out + raw[pos:]
	for q in re.findall(r'\blocation\s*=\s*(\d+)', re.sub('#.*', '', res)): assert final[prov[int(q)]] == t, (t, name, q)
	return res
for t, (names, copies, equip, spot, everybody) in ARMY.items():
	a, b = names.split()
	for k, name in (('nsb', a), ('nonnsb', b)):
		wrote[f'history/units/MDR_2020_{t}_{k}.txt'] = MARK + f": Millennium Dawn's {name}, every division on its own side of the 2020 borders\n" + army(t, name, copies, equip, spot, everybody, k == 'nsb')
	c(t, 'if = {', '\tlimit = { has_dlc = "No Step Back" }', f'\tset_oob = "MDR_2020_{t}_nsb"', f'\telse = {{ set_oob = "MDR_2020_{t}_nonnsb" }}', '}')
for t, (name, home) in AIR.items():
	assert final[home] == t
	raw = re.sub(r'(?m)^(\t)(\d+)(\s*=\s*\{)', lambda m: m[1] + (m[2] if final.get(int(m[2]), t) == t else str(home)) + m[3], text(f'{MD}/history/units/{name}.txt'))
	wrote[f'history/units/MDR_2020_{t}_bba.txt'] = MARK + f": Millennium Dawn's {name}, air wings of the lost states moved to state {home}\n" + raw
	c(t, f'if = {{ limit = {{ has_dlc = "By Blood Alone" }} set_air_oob = "MDR_2020_{t}_bba" }}')
for t, (name, old, new) in NAVY.items():
	assert final[prov[new]] == t
	raw = text(f'{MD}/history/units/{name}.txt'); assert re.search(rf'\b{old}\b', raw)
	wrote[f'history/units/MDR_2020_{t}_naval.txt'] = MARK + f": Millennium Dawn's {name}, based in {new} instead of {old}\n" + re.sub(rf'\b{old}\b', str(new), raw)
	c(t, f'set_naval_oob = "MDR_2020_{t}_naval"')
# MD gives the House of Representatives no technology (its own civil war copies Libya's): Libya's of 2000.
lba = text(glob.glob(f'{MD}/history/countries/LBA - *.txt')[0])
def techs(at): m = re.compile(r'set_technology = \{').search(lba, lba.index(at)); return ' '.join(re.sub('#.*', '', lba[m.start():close_of(lba, m.end()) + 1]).split())
# Libya's own projects: without them Haftar could not go on from the technology he inherits.
c('HOR', *(f'complete_special_project = sp:{x}' for x in ('sp_helicopter_project', 'sp_naval_vessel_project', 'sp_armoured_vehicle_project', 'sp_missile_project')))
c('HOR', 'if = {', '\tlimit = { has_dlc = "No Step Back" }', '\t' + techs('set_oob = "LBA_2000_nsb"'), '\telse = { ' + techs('set_oob = "LBA_2000_nonnsb"') + ' }', '}',
	techs('set_variable = { cb_policy_rate = 3 }'), 'if = { limit = { NOT = { has_dlc = "La Resistance" } } ' + techs('NOT = { has_dlc = "La Resistance" }') + ' }')

# ---- armies, fleets and air forces of 2020: tables of their own. Technologies go first in the block, so the designs are valid.
import ejercito_2020, mar_aire_2020
for part in (ejercito_2020, mar_aire_2020):
	for t, lines in part.HISTORY.items():
		assert t in final.values(), t
		c(t, *lines)

# ---- politics: last lines of each block. Lebanon has none of its own: MD writes its government in Syria's history, which is read later.
for t in sorted(POL.rows): c('SYR' if t == 'LEB' else t, *(['LEB = {'] + ['\t' + l for l in POL.history(t)] + ['}'] if t == 'LEB' else POL.history(t)))
for lead in ('USA', 'SOV', 'PER'): c(lead, *FAC.history(lead))
for part in (FAC.union(MD, POL.rows), FAC.access()):
	for t, lines in sorted(part.items()): c(t, *lines)
# Military access and guarantees: done while history loads, so nobody gets a notice on the first day.
import diplomacia_2020
for t, lines in sorted(diplomacia_2020.HISTORY.items()):
	assert t in final.values(), t
	c(t, *lines)
wrote['common/scripted_effects/mdr_2020_factions.txt'] = FAC.effects()
sea = {int(q[0]) for q in (l.split(';') for l in open(MOD + '/map/definition.csv', encoding='latin-1')) if q[0].isdigit() and q[5].strip() == 'true'}
coast = {final[prov[p]] for p in sea & set(prov)}
wrote['common/scripted_effects/mdr_2020_politics.txt'] = POL.effects(coast)
POL.esp.files()
if POL.err: sys.exit('ERROR\n  ' + '\n  '.join(POL.err))
# Millennium Dawn schedules the events of 2000 on every start-up (elections, coups, crises): not in this one.
# From the company milestones of 2000 on: mdr_2020_md_history sets their outcomes without events.
raw = text(MD + '/common/scripted_effects/00_yearly_effects.txt'); a = raw.index('\n\tgpu_development_milestone_2000 = yes', raw.index('MD_event_on_startup_events = {')); b = close_of(raw, raw.index('{', raw.index('MD_event_on_startup_events = {')) + 1)
assert raw.count('MD_event_on_startup_events = {') == 1 and 'days = 14' in raw[a:b]
# Three of them set the country up, whatever the date: Iran's modifiers, Slovenia's party names and Morocco's own later-start line.
KEPT_EVENTS = '\telse = {\n\t\tPER = { country_event = iranian_events.900 }\n\t\tSLV = { country_event = { id = slovenia.0 days = 1 } }\n\t\tMOR = { country_event = { id = morocco.401 days = 1 } }\n\t}\n'
for e in ('iranian_events.900', 'slovenia.0', 'morocco.401'): assert e in raw[a:b], e
wrote['common/scripted_effects/00_yearly_effects.txt'] = raw[:a] + '\n\tif = { # Realpolitik: the events of 2000 are not scheduled in the 2020 start (herramientas/make_scenario_2020.py)\n\t\tlimit = { NOT = { mdr_start_2020 = yes } }' + raw[a:b].rstrip() + '\n\t}\n' + KEPT_EVENTS + raw[b:]
# Raisi died in May 2024 (guerras_2026.py, event mdr_aft.217): Millennium Dawn's election of 2025, with him as a candidate, is not held then.
ELEC = '\tPER = { country_event = { id = PER_election_events.71 days = 90 } }'
assert wrote['common/scripted_effects/00_yearly_effects.txt'].count(ELEC) == 1
wrote['common/scripted_effects/00_yearly_effects.txt'] = wrote['common/scripted_effects/00_yearly_effects.txt'].replace(ELEC, '\t# Realpolitik: Raisi died in May 2024 and the election was brought forward (herramientas/guerras_2026.py, make_scenario_2020.py)\n\tif = { limit = { NOT = { has_global_flag = mdr_aft_ok_rai } } ' + ELEC.strip() + ' }')

# Two focuses that found the SCO and the BRICS send events and a news item. In the 2020 start they are done while history loads and everybody is
# already a member, so our copies of those trees do not send them there. actualizar_arboles.ps1 copies the trees again: run this after it.
for f, i, ev in (('05_china.txt', 'CHI_Form_the_SCO', r'\t+\w{3} = \{ country_event = \{ id = CHI_sco\.34 days = 1 \} \}\n'),
		('05_india.txt', 'RAJ_BRICS_integer', r'\t+(?:if = \{ limit = \{ country_exists = \w{3} \} \w{3} = \{ country_event = brics_join\.6 \} \}|news_event = RAJ_eastas\.2)\n')):
	p = f'{MOD}/common/national_focus/{f}'; raw = open(p, encoding='utf-8-sig', newline='').read(); nl = '\r\n' if '\r\n' in raw else '\n'; raw = raw.replace('\r\n', '\n')
	a = re.search(rf'\bid = {i}\n', raw).end(); b = raw.index('ai_will_do', a); part = raw[a:b]
	if 'mdr_start_2020' in part: continue
	part, n = re.subn(ev, lambda m: re.sub(r'^(\t+)(.*)\n', r'\1if = { limit = { NOT = { mdr_start_2020 = yes } } \2 }\n', m[0]), part); assert n == 5, (i, n)
	open(p, 'w', encoding='utf-8', newline='').write((raw[:a] + part + raw[b:]).replace('\n', nl))

# Focuses about things that were over before 2020 (Yeltsin, Lehman, the default of 2001...) and that the history cannot complete (they fire events, wars
# or new leaders), so the AI went through them in 2020. In this start they count as passed, without their reward: `bypass`. Table by country in
# enfoques_pasados_2020.py; add there whatever revisar_2020.py finds. The game only skips a focus that is available, and many ask for a leader or a
# date that is gone: their conditions only count in the 2000 start (OPEN). Never use `bypass_if_unavailable` for this: it skips the focus by itself whenever
# `available` fails, without looking at `bypass`, and in 1.2.7 one finished focus of the 2000 start carried several others with it.
import enfoques_pasados_2020
OVER = '# Realpolitik: over before 2020 (make_scenario_2020.py)'
OPEN = '# Realpolitik: only counts in the 2000 start (make_scenario_2020.py)'
# Focuses of today whose reward is a war or a border change that did not happen, or that make_2020_after.py runs on its real date: not for the AI until then.
AI_OFF = {'SOV_the_final_strike': '2030.1.1', 'SOV_secret_strike': '2030.1.1', 'SOV_2021_ukrainian_coup': '2030.1.1', 'ISR_yemen_war': '2030.1.1', 'GEO_tskinvali_attack': '2030.1.1',
	'ETH_eritrea_federation': '2030.1.1', 'TUR_side_with_azerbaijan_against_armenia': '2021.1.1', 'TUR_mediate_nagarno_karabakh': '2021.1.1'}
AI_NOTE = '# Realpolitik: 2020 start (make_scenario_2020.py)'   # also marks the price limit of the generic tree, which counts in both starts
trees = {p: open(p, encoding='utf-8-sig', newline='').read() for p in sorted(glob.glob(f'{MOD}/common/national_focus/*.txt'))}
FID = re.compile(r'(?m)^(\t+)id = ([\w.\-]+)[ \t]*(?:#.*)?\n')
PAST_OF = enfoques_pasados_2020.by_focus({m[2] for raw in trees.values() for m in FID.finditer(raw.replace('\r\n', '\n'))})
# The other side of an exclusive choice whose real side is past: closed in this start, or the game never skips the past one (seen in the game of 24 December 2026).
ROAD = 'mdr_2020_open_road = yes'; CLOSED = set()
# Past focuses the game never skips, whatever their alternative says (22 of 3617, all with one, in the game of 24 December 2026; 86 of China hung from 9 of them).
# They are completed in the history file, where no notice shows, and their reward only runs in the 2000 start.
STUCK = {'AFG': 'age_of_republican_leadership', 'CHI': 'the_610_office_mandate eat_imperial_grain the_great_wall the_komsomolsk_pipeline The_Cabbage_Strategy '
	'Respect_Nepalese_Neutrality the_historical_reckoning Bide_Your_Time HKG_media_freedom ETK_strike_hard_campaign TAI_combat_the_traitors', 'COM': 'a_federal_union',
	'DEN': 'keep_welfare', 'JAP': 'forced_mergers', 'LBA': 'limited_cooperation', 'MNT': 'german_inv seek_rus_trade', 'POL': 'establish_gddkia',
	'ROM': 'maintain_the_role_of_the_state', 'SWE': 'Pharmacia_focus strike_focus'}
STUCK = {t: [f'{t}_{x}' for x in l.split()] for t, l in STUCK.items()}; STUCK_ALL = {x for l in STUCK.values() for x in l}
for t, l in STUCK.items(): c(t, *[f'complete_national_focus = {x}' for x in l])
# Our branches of the generic tree: what each country had already done, by real year (generico_caminos.py). Their rewards do nothing while history loads.
import make_generico, generico_caminos, politica_2020
make_generico.load_branches(); make_generico.arbol_comun.finish(make_generico.__dict__, make_generico.ORDER, set()); GEN = generico_caminos.Roads(make_generico.F)
for t in sorted({x for l in politica_2020.GENERIC_OF.values() for x in l.split()}):
	assert t in GEN.kind, f'{t}: usa el arbol generico y no tiene camino en generico_caminos.py'
	c(t, *generico_caminos.history(t, GEN, make_generico.TIMED))
REWARD = 'if = { limit = { NOT = { mdr_start_2020 = yes } } # Realpolitik: done in history in 2020 (make_scenario_2020.py)'
def road():
	plain = {i for i, l in PAST_OF.items() if not set(l) & set(enfoques_pasados_2020.SHARED)}; done = {x for l in POL.focus.values() for x in l}
	for raw in trees.values():
		t = raw.replace('\r\n', '\n')
		for m in FID.finditer(t):
			if m[2] not in plain: continue
			a = t.rfind('focus = {', 0, m.start()) + 8; b = close_of(t, a + 1)
			CLOSED.update(re.findall(r'focus = ([\w.\-]+)', ' '.join(re.findall(r'mutually_exclusive\s*=\s*\{[^}]*\}', re.sub('#.*', '', t[m.end():b])))))
	CLOSED.difference_update(set(PAST_OF) | done)
road()
PRICED = []; left = set(PAST_OF) | set(AI_OFF); excl = {}; prior = {}; tree_ids = {}
def inside(txt, key, tab):
	"""(start, end, body) of `key = { ... }` at the focus's own level, or None."""
	m = re.search(rf'(?m)^{tab}{key}\s*=\s*\{{', txt)
	if m: e = close_of(txt, m.end()); return m.start(), e + 1, txt[m.end():e]
for p, raw in trees.items():
	nl = '\r\n' if '\r\n' in raw else '\n'; new = raw.replace('\r\n', '\n')
	# Ours from before goes away first, so running this twice gives the same files.
	new = re.sub(r'(?m)^\t+bypass = \{ mdr_start_2020 = yes[^\n#]*' + re.escape(OVER) + r'\n\t+\}\n', '', new)
	new = re.sub(r'bypass = \{ OR = \{ mdr_start_2020 = yes[^\n#]*' + re.escape(OVER) + r'\n\t+AND = \{(.*?)(?:\n\t+# available of its own.*?)?\n(\t+)\} \} \} # end 2020', r'bypass = {\1\n\2}', new, flags=re.S)
	new = re.sub(r'(?m)^\t+bypass_if_unavailable = yes ' + re.escape(OVER) + r'\n', '', new)
	new = re.sub(r' if = \{ limit = \{ NOT = \{ [^\n#]* \} \} ' + re.escape(OPEN) + r'\n', '', new); new = re.sub(r'\n\t+\} # end 2020 available\n\t+(?=\})', '', new)
	new = re.sub(r'(?m)^\t+modifier = \{[^\n]*' + re.escape(AI_NOTE) + r'\n', '', new)
	new = re.sub(r'(?m)^\t+available = \{ ' + ROAD + r' \}\n', '', new).replace(' ' + ROAD, '')
	new = new.replace(' ' + REWARD, '').replace('} # end 2020 reward\n', '')
	for m in reversed(list(FID.finditer(new))):
		i, tab = m[2], m[1]
		a = new.rfind('focus = {', 0, m.start()) + 8
		if a < 8 or new[new.rfind('\n', 0, a) + 1:a].count('\t') != len(tab) - 1: continue
		b = close_of(new, a + 1)
		if b < m.start(): continue
		part = new[m.end():b]; prior[i] = [re.findall(r'focus = ([\w.\-]+)', x) for x in re.findall(r'prerequisite\s*=\s*\{([^}]*)\}', re.sub('#.*', '', part))]
		excl[i] = set(re.findall(r'focus = ([\w.\-]+)', ' '.join(re.findall(r'mutually_exclusive\s*=\s*\{[^}]*\}', re.sub('#.*', '', part)))))
		tree_ids.setdefault(p, []).append(i)
		# Fixed prices of Millennium Dawn's generic tree (7.5 billion for one factory): with a GDP of 11 the AI ended with a debt of 60% of GDP in one day.
		price = max([float(x) for x in re.findall(r'treasury_change = -([\d.]+) \}', part)] or [0]) if os.path.basename(p) == '00_generic.txt' else 0
		dear = price >= 2 and inside(part, 'ai_will_do', tab)
		if i not in left and not dear and i not in CLOSED: continue
		if i in CLOSED:
			q = re.search(rf'(?m)^{tab}available\s*=\s*\{{', part)
			part = part[:q.end()] + ' ' + ROAD + part[q.end():] if q else f'{tab}available = {{ {ROAD} }}\n' + part
		if dear:
			line = f'{tab}\tmodifier = {{ factor = 0 check_variable = {{ gdp_total < {price * 13:.0f} }} }} {AI_NOTE}\n'
			head, body = part[:dear[1] - 1], part[dear[1] - 1:]; cut = head.rstrip('\t')
			part = cut + ('' if cut.endswith('\n') else '\n') + line + (head[len(cut):] or tab) + body; PRICED.append(i)
		if i in AI_OFF:
			q = inside(part, 'ai_will_do', tab); assert q, i
			line = f'{tab}\tmodifier = {{ factor = 0 mdr_start_2020 = yes date < {AI_OFF[i]} }} {AI_NOTE}\n'
			head, body = part[:q[1] - 1], part[q[1] - 1:]; cut = head.rstrip('\t')
			part = cut + ('' if cut.endswith('\n') else '\n') + line + (head[len(cut):] or tab) + body
		if i in STUCK_ALL:
			q = inside(part, 'completion_reward', tab); assert q and i in PAST_OF, i
			head = part[:q[0]]; part = head + f'{tab}completion_reward = {{ {REWARD}' + q[2].rstrip('\t') + '} # end 2020 reward\n' + tab + '}' + part[q[1]:]
		if i in PAST_OF:
			tags = PAST_OF[i]; shared = set(tags) & set(enfoques_pasados_2020.SHARED)
			start = 'mdr_start_2020 = yes' + (' OR = { ' + ' '.join('original_tag = ' + t for t in sorted(tags)) + ' }' if shared else ''); cond = f'{start} {OVER}'
			avail = inside(part, 'available', tab)
			if avail and 'bypass_if_unavailable = yes' not in part:
				no = f'AND = {{ {start} }}' if shared else start
				part = part[:avail[0]] + f'{tab}available = {{ if = {{ limit = {{ NOT = {{ {no} }} }} {OPEN}\n{avail[2]}\n{tab}\t}} # end 2020 available\n{tab}}}' + part[avail[1]:]
			own = inside(part, 'bypass', tab)
			# Millennium Dawn had one: it stays as it was.
			if own: part = part[:own[0]] + f'{tab}bypass = {{ OR = {{ {cond}\n{tab}\tAND = {{{own[2].rstrip()}\n{tab}}} }} }} # end 2020' + part[own[1]:]
			else: part = f'{tab}bypass = {{ {cond}\n{tab}}}\n' + part
		new = new[:m.end()] + part + new[b:]; left.discard(i)
	new = new.replace('\n', nl)
	if new != raw: assert new.count('{') - new.count('}') == raw.count('{') - raw.count('}'), p; open(p, 'w', encoding='utf-8', newline='').write(new)
assert not left, f'enfoques_pasados_2020.py o AI_OFF: no existen {sorted(left)}'
FILE_OF = {i: p for p, l in tree_ids.items() for i in l}
far = []
for t in enfoques_pasados_2020.PAST:
	gone = {i for i, l in PAST_OF.items() if t in l}; done = set(POL.focus.get(t, [])); both = gone | done
	assert not gone & done, f'{t}: hechos y pasados a la vez {sorted(gone & done)}'
	bad = [(i, x) for i in both for x in excl.get(i, ()) if x in both]; assert not bad, f'{t}: se excluyen {bad}'
	reach = set(done); more = True
	while more:
		add = {i for i in gone - reach if all(not g or set(g) & reach for g in prior[i])}; reach |= add; more = bool(add)
	far.extend(sorted(gone - reach))
	mine = {FILE_OF[i] for i in both}
	free = [i for p in mine for i in tree_ids[p] if i not in both and not excl[i] & both and all(set(g) & reach for g in prior[i] if g)]
	assert len(free) >= 5, f'{t}: solo quedan {len(free)} enfoques para elegir'
print(f'{len(CLOSED)} caminos alternativos cerrados en 2020'); print(f'enfoques: {len(PAST_OF)} pasados en {len(enfoques_pasados_2020.PAST)} paises, {len(AI_OFF)} frenados para la IA y {len(PRICED)} solo si el pais es chico; {len(far)} esperan a un padre que no se da por pasado: {" ".join(far)}')

TECH_LINES = json.load(open(MOD + '/herramientas/historia_2020_tech.json', encoding='utf-8')) if os.path.exists(MOD + '/herramientas/historia_2020_tech.json') else {}
# Countries whose history actualizar_historias.py already copies: our block goes on top of that copy.
PROJECTS = set(re.findall(r'"([A-Z]{3})": \(', open(MOD + '/herramientas/actualizar_historias.py', encoding='utf-8').read()))
# Those copies are taken again from Millennium Dawn, so that fuera_2020.apply starts from a clean file.
import subprocess, fuera_2020
import time
for n in range(8):   # OneDrive holds a file for a moment now and then
	r = subprocess.run([sys.executable, MOD + '/herramientas/actualizar_historias.py'], capture_output=True, text=True)
	if not r.returncode: break
	time.sleep(1 + n)
else: sys.exit('ERROR: actualizar_historias.py no termino; 20 historias quedaron sin su bloque de 2020, volver a correr\n' + r.stderr[-600:])
for t, lines in sorted(country.items()):
	f = glob.glob(f'{MD}/history/countries/{t} - *.txt')[0]; b = os.path.basename(f)
	m = os.path.join(MOD, 'history/countries', b)
	if t in PROJECTS: assert os.path.exists(m), f'falta {b}: correr antes actualizar_historias.py'
	raw = text(m).split(MARK)[0] if t in PROJECTS else text(f)
	if t in NOWAR: raw = no_war(raw)
	raw, _ = fuera_2020.apply(t, raw)
	# Technologies, doctrines and agencies: written by make_2020_tech.py, kept here so running this file does not lose them.
	wrote['history/countries/' + b] = raw.rstrip() + '\n\n' + block(lines, 0).replace(f'{DATE} = {{\n', f'{DATE} = {{\n' + TECH_LINES.get(t, ''), 1)
for d in ('states', 'countries', 'units'):
	for f in glob.glob(f'{MOD}/history/{d}/*.txt'):
		if ours(f) and f'history/{d}/{os.path.basename(f)}' not in wrote and not (d == 'countries' and os.path.basename(f)[:3] in PROJECTS): os.remove(f)
for rel, t in wrote.items():
	body = re.sub('#.*', '', t); assert body.count('{') == body.count('}'), rel
	os.makedirs(os.path.dirname(os.path.join(MOD, rel)), exist_ok=True)
	open(os.path.join(MOD, rel), 'w', encoding='utf-8', newline='').write(t)
n = sum(r.startswith('history/units') for r in wrote)
print(f'historias: {nstates} estados, {len(country)} paises, {n} de tropas')
print(f'politica: {len(POL.rows)} gobernantes, {sum(map(len, POL.focus.values()))} enfoques ya hechos, {len(POL.succ)} sucesores')
now = sorted({(a, b) for a, b in POL.generic if POL.rows[a]['name'] == b}); later = sorted(set(POL.generic) - set(now))
import shutil
for tag, src in sorted(set(POL.dump_files)):
	dst = os.path.join(MOD, 'gfx/leaders', tag, os.path.basename(src)); os.makedirs(os.path.dirname(dst), exist_ok=True)
	if not os.path.exists(dst): shutil.copyfile(os.path.join(MD, src), dst)
with open(MOD + '/herramientas/retratos_2020_faltantes.md', 'w', encoding='utf-8', newline='\n') as f:
	f.write('# Retratos que faltan en el inicio de 2020\n\nGenerado por `make_scenario_2020.py`. Hoy usan un retrato generico de Millennium Dawn. Para poner uno: guardarlo en `gfx/leaders/<ETIQUETA>/` y cambiar el nombre del archivo en `NEW` de `politica_2020.py`.\n')
	for title, l in (('Gobernantes al empezar', now), ('Sucesores (aparecen al ganar su eleccion)', later)): f.write(f'\n## {title} ({len(l)})\n\n' + ''.join(f'- {a}: {b}\n' for a, b in l))
print(f'retratos genericos por reemplazar: {len(now)} gobernantes y {len(later)} sucesores (herramientas/retratos_2020_faltantes.md)')

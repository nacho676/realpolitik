# Facciones y organizaciones del 17 de agosto de 2020: tablas y logica. La llama make_scenario_2020.py (no corre sola).
# En el juego un pais solo puede estar en UNA faccion (alianza militar). Por eso OCS, BRICS, Union Africana, Liga Arabe, etc. van como
# organizaciones, con las ideas de Millennium Dawn, y no como facciones. La UE y el euro los pone make_2020_economy.py.
import glob, os, re

# Facciones: lider, plantilla de MD, miembros, idea de miembro, grupo tecnologico
FACTIONS = {
	'OTAN': ('USA', 'faction_template_nato', 'BEL CAN DEN FRA ICE ITA LUX HOL NRY POR ENG GRE TUR GER SPR CZE HUN POL BUL EST LAT LIT ROM SLO SLV ALB CRO MNT FYR', 'NATO_member', 'NATO_Tech_Share'),
	'OTSC': ('SOV', 'faction_template_csto', 'ARM BLR KAZ KYR TAJ', 'CSTO_member', 'CSTO_Tech_Share'),
	# Sin los huties a proposito: estan en guerra con Arabia Saudita y podrian arrastrar a Iran.
	'Eje de la Resistencia': ('PER', 'faction_template_aor', 'HEZ SYR HAM', 'faction_resistance_axis_member', None),
}
# Aliados importantes de EE. UU. fuera de la OTAN. MD le quita la idea a todo gobierno de sus grupos emergente, salafista o nacionalista:
# por eso faltan Argentina, Brasil, Filipinas, Pakistan y Tailandia, que en 2020 lo eran.
MNNA = 'AST BHR EGY ISR JAP JOR KOR KUW MOR NZL TAI TUN AFG'
MNNA_OUT = 'BUL ARG'
SCO = 'CHI SOV KAZ KYR TAJ UZB RAJ PAK'
BRICS = 'BRA SOV RAJ CHI SAF'; BRICS_LEADER = 'RAJ'   # el sistema de MD lo maneja India
# (idea, entran, salen)
IDEAS = [
	('LoAS_member', '', 'SYR'),                      # suspendida en 2011
	('idea_GUAM_member_state', '', 'UZB'),           # salio en 2005
	('BRA_idea_associate_states', 'COL ECU PRU GUY SUR', ''),
	('wto_member', 'AFG ALB ARM CBD CHI CRO FYR GEO JOR KAZ LAO LIB LIT MLV MNT NEP OMA SAM SAU SEY SOV TAI TAJ TON UKR VAN VER VIE YEM', ''),
]
# Union Africana (reemplaza a la OUA desde 2002). Los demas son los 53 de la OUA. MD expulsa a las juntas: Sudan queda afuera.
AU_NEW = 'MOR SSU'

class Factions:
	def __init__(self, MD, owners, subjects):
		self.err = []; self.subjects = subjects
		known = {i for f in glob.glob(MD + '/common/ideas/*.txt') for i in re.findall(r'(?m)^\t\t(\w+) = \{', open(f, encoding='utf-8-sig', errors='replace').read())}
		templates = ''.join(open(f, encoding='utf-8-sig', errors='replace').read() for f in glob.glob(MD + '/common/factions/templates/*.txt'))
		seen = {}
		def tags(s, where):
			for t in s.split():
				if t not in owners: self.err.append(f'{where}: {t} no existe en 2020')
			if len(set(s.split())) != len(s.split()): self.err.append(f'{where}: miembro repetido')
		for n, (lead, tpl, mem, idea, _) in FACTIONS.items():
			tags(lead + ' ' + mem, n)
			if not re.search(rf'(?m)^{tpl} = \{{', templates): self.err.append(f'{n}: la plantilla {tpl} no existe')
			if idea not in known: self.err.append(f'{n}: la idea {idea} no existe')
			for t in (lead + ' ' + mem).split():
				if t in seen: self.err.append(f'{t}: esta en {seen[t]} y en {n}, y solo puede haber una faccion')
				if t in subjects and subjects[t] not in (lead + ' ' + mem).split(): self.err.append(f'{n}: {t} es titere de {subjects[t]}')
				seen[t] = n
			h = re.sub('#.*', '', open(glob.glob(f'{MD}/history/countries/{lead} - *.txt')[0], encoding='utf-8-sig').read())
			if tpl not in h: self.err.append(f'{n}: MD ya no la crea en la historia de {lead}')
			extra = set(re.findall(r'(?m)^\tadd_to_faction = (\w+)', h)) - set(mem.split())
			if extra: self.err.append(f'{n}: MD mete a {sorted(extra)} en 2000 y la tabla no los tiene')
		for s, w in [(MNNA, 'MNNA'), (SCO, 'OCS'), (BRICS, 'BRICS'), (AU_NEW, 'Union Africana')] + [(a + ' ' + b, i) for i, a, b in IDEAS]: tags(s, w)
		for t in set(MNNA.split()) & (set(FACTIONS['OTAN'][2].split()) | set(MNNA_OUT.split())): self.err.append(f'MNNA: {t} no puede estar')
		for i in ['Major_Non_NATO_Ally', 'CHI_sco_member', 'RAJ_BRICS', 'AU_member', 'OAU_member'] + [x[0] for x in IDEAS]:
			if i not in known: self.err.append(f'la idea {i} no existe')
	def union(self, MD, rows):
		"""African Union members with their focus already done, while history loads: from a script the game shows a notice for each focus.
		Same rule as Millennium Dawn: no military juntas (slot 22) and no jihadist governments (slot 11)."""
		old = {os.path.basename(f)[:3] for f in glob.glob(MD + '/history/countries/*.txt') if re.search(r'\bOAU_member\b', re.sub('#.*', '', open(f, encoding='utf-8-sig', errors='replace').read()))}
		out = {}
		for t in sorted((old | set(AU_NEW.split())) & set(rows)):
			L = [f'if = {{ limit = {{ has_idea = OAU_member }} remove_ideas = OAU_member }}']
			if rows[t]['rp'] not in (11, 22): L += ['if = { limit = { NOT = { has_idea = AU_member } } add_ideas = AU_member }', 'complete_national_focus = AFRICAN_UNION_shared_focus']
			out[t] = L
		return out
	def access(self):
		"""Military access between the new members of NATO and every ally, as NATO_join gives; from a script each one opens a window."""
		old = set('USA BEL CAN DEN FRA ICE ITA LUX HOL NRY POR ENG GRE TUR GER SPR CZE HUN POL'.split()); allm = ['USA'] + FACTIONS['OTAN'][2].split(); out = {}
		for t in allm:
			if t in old: continue
			for y in allm:
				if y == t or (y not in old and y < t): continue
				out.setdefault(t, []).append(f'if = {{ limit = {{ country_exists = {y} }} give_military_access = {y} {y} = {{ give_military_access = {t} }} }}')
		return out
	def history(self, tag):
		"""So that the menu already shows the faction: only who was not in it in 2000."""
		out = []
		for lead, _, mem, idea, _ in FACTIONS.values():
			if lead == tag:
				for t in mem.split(): out.append(f'if = {{ limit = {{ NOT = {{ {t} = {{ is_in_faction_with = {lead} }} }} }} add_to_faction = {t} {t} = {{ if = {{ limit = {{ NOT = {{ has_idea = {idea} }} }} add_ideas = {idea} }} }} }}')
		return out
	def effects(self):
		R = []
		for n, (lead, _, mem, idea, tech) in FACTIONS.items():
			allm = (lead + ' ' + mem).split(); subs = [s for s, o in self.subjects.items() if o in allm]
			R.append(f'# {n}')
			R.append(f'every_country = {{ limit = {{ is_in_faction_with = {lead} NOT = {{ OR = {{ ' + ' '.join(f'tag = {t}' for t in allm + subs) + ' } } } leave_faction = yes }')
			R.append(f'every_country = {{ limit = {{ has_idea = {idea} NOT = {{ OR = {{ ' + ' '.join(f'tag = {t}' for t in allm + subs) + f' }} }} }} remove_ideas = {idea} }}')
			for t in mem.split():
				R += [f'if = {{ limit = {{ country_exists = {t} {t} = {{ NOT = {{ is_in_faction_with = {lead} }} }} }}', f'\t{t} = {{ if = {{ limit = {{ is_in_faction = yes }} leave_faction = yes }} }}', f'\t{lead} = {{ add_to_faction = {t} }}', '}']
			for t in allm:
				x = f'if = {{ limit = {{ NOT = {{ has_idea = {idea} }} }} add_ideas = {idea} }}'
				if tech: x += f' add_to_tech_sharing_group = {tech}'
				if n == 'OTAN': x += ' if = { limit = { NOT = { is_in_array = { global.nato_members = THIS } } } add_to_array = { global.nato_members = THIS } } if = { limit = { has_idea = Major_Non_NATO_Ally } NATO_major_non_nato_ally_leave = yes }'
				R.append(f'if = {{ limit = {{ country_exists = {t} }} {t} = {{ {x} }} }}')
		old = set('USA BEL CAN DEN FRA ICE ITA LUX HOL NRY POR ENG GRE TUR GER SPR CZE HUN POL'.split())
		R.append('# What joining gives in Millennium Dawn (NATO_join), without its news: opinion and military access with every ally.')
		for t in FACTIONS['OTAN'][2].split():
			if t in old: continue
			R += [f'{t} = {{', '\tif = {', '\t\tlimit = { NOT = { has_country_flag = mdr_2020_nato } }', '\t\tset_country_flag = mdr_2020_nato', '\t\tfor_each_scope_loop = {', '\t\t\tarray = global.nato_members',
				'\t\t\tif = {', '\t\t\t\tlimit = { NOT = { tag = PREV } }', '\t\t\t\tif = { limit = { NOT = { has_opinion_modifier = NATO_member_modifier } } }',
				'\t\t\t\tadd_opinion_modifier = { target = PREV modifier = NATO_member_modifier }', '\t\t\t\treverse_add_opinion_modifier = { target = PREV modifier = NATO_member_modifier }',
				'\t\t\t\tif = { limit = { NOT = { has_military_access_to = PREV } } diplomatic_relation = { country = PREV relation = military_access active = yes } }',
				'\t\t\t\tPREV = { if = { limit = { NOT = { has_military_access_to = PREV } } diplomatic_relation = { country = PREV relation = military_access active = yes } } }', '\t\t\t}', '\t\t}', '\t}', '}']
		R = [r for r in R if r != '\t\t\t\tif = { limit = { NOT = { has_opinion_modifier = NATO_member_modifier } } }']
		R.append('# Major non-NATO allies')
		R += [f'if = {{ limit = {{ {t} = {{ has_idea = Major_Non_NATO_Ally }} }} {t} = {{ NATO_major_non_nato_ally_leave = yes }} }}' for t in MNNA_OUT.split()]
		R += [f'if = {{ limit = {{ {t} = {{ NOT = {{ has_idea = Major_Non_NATO_Ally }} }} }} {t} = {{ NATO_major_non_nato_ally_join = yes }} }}' for t in MNNA.split()]
		R.append('# Shanghai Cooperation Organisation: an organisation, not a faction (as in Millennium Dawn)')
		for t in SCO.split(): R.append(f'{t} = {{ if = {{ limit = {{ is_sco = no }} add_ideas = CHI_sco_member }} if = {{ limit = {{ NOT = {{ is_in_array = {{ global.sco_members = THIS }} }} }} add_to_array = {{ global.sco_members = THIS }} }} }}')
		R.append('# BRICS')
		for t in BRICS.split(): R.append(f'{t} = {{ if = {{ limit = {{ NOT = {{ has_idea = RAJ_BRICS }} }} add_ideas = RAJ_BRICS }} }}')
		# An idea given in the history files does not run on_add, which is what lists the member (India got it from its focus).
		for t in BRICS.split(): R.append(f'{t} = {{ ' + ' '.join(f'if = {{ limit = {{ NOT = {{ is_in_array = {{ global.{a} = THIS.id }} }} }} add_to_array = {{ global.{a} = THIS.id }} }}' for a in ('BRICS_member', 'BRICS_full_members')) + ' }')
		R.append(f'{BRICS_LEADER} = {{ if = {{ limit = {{ NOT = {{ has_dynamic_modifier = {{ modifier = RAJ_brics_leadership }} }} }} BRICS_update_brics_strength = yes add_dynamic_modifier = {{ modifier = RAJ_brics_leadership }} }} }}')
		R.append('# African Union: what AfricanUnion.1 does, without its window')
		R += ['if = {', '\tlimit = { NOT = { has_global_flag = African_Union_formed } }', '\tset_global_flag = African_Union_formed',
			'\tevery_country = {', '\t\tlimit = { has_idea = OAU_member }', '\t\tremove_ideas = OAU_member', '\t\tif = {', '\t\t\tlimit = { jihadist_government = no nationalist_military_junta_are_in_power = no }',
			'\t\t\tadd_ideas = AU_member', '\t\t}', '\t}']
		R += [f'\t{t} = {{ if = {{ limit = {{ NOT = {{ has_idea = AU_member }} }} add_ideas = AU_member }} }}' for t in AU_NEW.split()]
		# Ideas and focus come from the history files (union); here only the list of members and, if history failed, the focus.
		R += ['\tevery_country = { limit = { has_idea = AU_member NOT = { is_in_array = { global.AU_member = THIS } } } add_to_array = { global.AU_member = THIS } }',
			'\tevery_country = { limit = { has_idea = AU_member NOT = { has_completed_focus = AFRICAN_UNION_shared_focus } } complete_national_focus = AFRICAN_UNION_shared_focus log = "[GetDateText]: MDR 2020 FAC FALLA: [THIS.GetTag] hizo AFRICAN_UNION_shared_focus por script y no en su historia" }']
		R += ['\tif = { limit = { SUD = { nationalist_military_junta_are_in_power = yes } } remove_from_array = { global.AU_member = SUD } }',
			'\tif = { limit = { NOT = { is_in_array = { global.AU_member = SHA } } SHA = { has_idea = AU_member } } add_to_array = { global.AU_member = SHA } }',
			'\tSAF = { african_union_give_mandate = yes african_union_update_outlook_popularities = yes }', '}']
		R.append('# Other organisations')
		for i, a, b in IDEAS:
			R += [f'if = {{ limit = {{ {t} = {{ NOT = {{ has_idea = {i} }} }} }} {t} = {{ add_ideas = {i} }} }}' for t in a.split()] + [f'if = {{ limit = {{ {t} = {{ has_idea = {i} }} }} {t} = {{ remove_ideas = {i} }} }}' for t in b.split()]
		s = '# GENERATED by herramientas/make_scenario_2020.py from herramientas/facciones_2020.py: edit the tables, not this file.\n# Factions and organisations of 17 August 2020. Every line checks first, so it can run twice. EU and euro: mdr_2020_economy_gen.txt.\n\n'
		s += 'mdr_2020_factions = {\n' + ''.join(('\t' + r + '\n') for r in R) + '}\n\n# Diagnostic rule only.\nmdr_2020_factions_check = {\n' + ''.join('\t' + r + '\n' for r in self.check()) + '}\n'
		assert s.count('{') == s.count('}')
		return s
	def check(self):
		bad = 'add_to_variable = { global.mdr_2020_sec = 1 } log = "[GetDateText]: MDR 2020 FAC FALLA: '
		out = ['if = { limit = { mdr_diag_on = yes }', '\tset_variable = { global.mdr_2020_bad = 0 }']
		def sec(title, rows):
			out.append('\tset_variable = { global.mdr_2020_sec = 0 }'); out.extend('\t' + r for r in rows)
			out.append(f'\tif = {{ limit = {{ check_variable = {{ global.mdr_2020_sec = 0 }} }} log = "[GetDateText]: MDR 2020 FAC OK: {title}" }}'); out.append('\tadd_to_variable = { global.mdr_2020_bad = global.mdr_2020_sec }')
		ok = []
		for n, (lead, tpl, mem, idea, _) in FACTIONS.items():
			allm = (lead + ' ' + mem).split(); subs = [s for s, o in self.subjects.items() if o in allm]; ok += allm + subs
			# Game 1.20.2.1 creates these factions with the generic template, so the template is only a note and leadership is what is checked.
			rows = [f'if = {{ limit = {{ {lead} = {{ is_faction_leader = no }} }} {bad}{lead} no lidera {n}" }}']
			rows.append(f'if = {{ limit = {{ {lead} = {{ is_faction_leader = yes NOT = {{ has_faction_template = {tpl} }} }} }} log = "[GetDateText]: MDR 2020 FAC AVISO: {n} sin la plantilla {tpl}" }}')
			rows += [f'if = {{ limit = {{ country_exists = {t} {t} = {{ NOT = {{ is_in_faction_with = {lead} }} }} }} {bad}falta {t} en {n}" }}' for t in mem.split()]
			rows += [f'if = {{ limit = {{ country_exists = {t} {t} = {{ NOT = {{ has_idea = {idea} }} }} }} {bad}{t} esta sin la idea {idea}" }}' for t in allm]
			rows.append(f'every_country = {{ limit = {{ is_in_faction_with = {lead} NOT = {{ OR = {{ ' + ' '.join(f'tag = {t}' for t in allm + subs) + f' }} }} }} {bad}[THIS.GetTag] sobra en {n}" }}')
			sec(f'{n}, {len(allm)} miembros', rows)
		sec('ninguna otra faccion', ['every_country = { limit = { is_in_faction = yes NOT = { OR = { ' + ' '.join(f'tag = {t}' for t in ok) + ' } } } ' + bad + '[THIS.GetTag] esta en una faccion que no existe en 2020" }'])
		sec('OCS, BRICS y aliados fuera de la OTAN', [f'if = {{ limit = {{ {t} = {{ is_sco = no }} }} {bad}{t} fuera de la OCS" }}' for t in SCO.split()] + [f'if = {{ limit = {{ {t} = {{ NOT = {{ has_idea = RAJ_BRICS }} }} }} {bad}{t} fuera de los BRICS" }}' for t in BRICS.split()]
			+ [f'if = {{ limit = {{ {t} = {{ NOT = {{ is_in_array = {{ global.BRICS_full_members = THIS.id }} }} }} }} {bad}{t} no figura entre los miembros de los BRICS" }}' for t in BRICS.split()]
			+ [f'if = {{ limit = {{ {t} = {{ NOT = {{ has_idea = Major_Non_NATO_Ally }} }} }} {bad}{t} no es aliado fuera de la OTAN" }}' for t in MNNA.split()])
		return out + ['\tlog = "[GetDateText]: MDR 2020 FAC FIN: [?global.mdr_2020_bad] fallas"', '}']

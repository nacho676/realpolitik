# Logica de la parte politica del inicio de 2020: lee politica_2020.py, la comprueba contra Millennium Dawn y arma los bloques.
# No corre sola: la llama make_scenario_2020.py, que se detiene si aca aparece un error.
import glob, hashlib, os, pickle, re, tempfile, unicodedata
import fechas_voto
import politica_2020 as T
import espiritus_2020_gen

SLOTS = '''Western_Autocracy conservatism liberalism socialism communist_state anarchist_communism Conservative Autocracy Mod_Vilayat_e_Faqih Vilayat_e_Faqih
Kingdom Caliphate Neutral_Muslim_Brotherhood Neutral_Autocracy Neutral_conservatism oligarchism Neutral_Libertarian Neutral_green neutral_Social Neutral_Communism
Nat_Populism Nat_Fascism Nat_Autocracy Monarchist'''.split()
def group(s): return 'democratic' if s < 4 else 'communism' if s < 10 else 'fascism' if s < 12 else 'neutrality' if s < 20 else 'nationalist'
GROUPS = ('democratic', 'communism', 'fascism', 'neutrality', 'nationalist')
TRAIT = {'democratic': 'western_', 'communism': 'emerging_', 'fascism': 'salafist_', 'neutrality': 'neutrality_', 'nationalist': 'nationalist_'}
START = (2020, 8, 17)

def norm(s):
	s = unicodedata.normalize('NFKD', s.replace('ı', 'i').replace('ł', 'l').replace('ø', 'o').replace('đ', 'd').replace('Đ', 'D'))
	return re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in s if not unicodedata.combining(c)).lower()).strip()
def read(p):
	b = open(p, 'rb').read()
	try: return b.decode('utf-8-sig')
	except UnicodeDecodeError: return b.decode('cp1252', errors='replace')
TOKEN = re.compile(r'#[^\n]*|"[^"\n]*"|[{}]|[<>=]+|[^\s{}<>=#"]+')
def parse(text):
	"""Paradox script as nested lists of (key, operator, value)."""
	toks = [t for t in TOKEN.findall(text) if t[0] != '#']; i = 0
	def block():
		nonlocal i; out = []
		while i < len(toks):
			t = toks[i]
			if t == '}': i += 1; return out
			if i + 1 < len(toks) and re.fullmatch('[<>=]+', toks[i + 1]):
				op = toks[i + 1]; i += 2
				if i < len(toks) and toks[i] == '{': i += 1; out.append((t, op, block()))
				else: out.append((t, op, toks[i].strip('"') if i < len(toks) else '')); i += 1
			elif t == '{': i += 1; out.append((None, '', block()))
			else: out.append((t, None, None)); i += 1
		return out
	return block()
CACHE = os.path.join(tempfile.gettempdir(), 'mdr_politica_cache')
def parsed(path):
	"""parse(read(path)), remembered in the temporary folder until the file changes."""
	st = os.stat(path); os.makedirs(CACHE, exist_ok=True)
	c = os.path.join(CACHE, hashlib.md5(f'{os.path.abspath(path)}|{st.st_mtime_ns}|{st.st_size}'.encode()).hexdigest())
	try:
		with open(c, 'rb') as f: return pickle.load(f)
	except (OSError, EOFError, pickle.UnpicklingError): pass
	out = parse(read(path))
	with open(c, 'wb') as f: pickle.dump(out, f, 4)
	return out
def date(s): return tuple((list(map(int, s.split('.'))) + [1, 1])[:3])
def back(d, months):
	y, m, day = d; n = y * 12 + m - 1 - months
	return f'{n // 12}.{n % 12 + 1}.{min(day, 28)}'

class Politics:
	def __init__(self, MOD, MD, owners):
		self.MOD, self.MD, self.err = MOD, MD, []
		self.rows, self.notes = {}, []
		self.traits = {k for f in glob.glob(MD + '/common/country_leader/*.txt') for _, _, v in parse(read(f)) if isinstance(v, list) for k, _, w in v if isinstance(w, list)}
		self.hist = {os.path.basename(f)[:3]: re.sub('#.*', '', read(f)) for f in glob.glob(MD + '/history/countries/*.txt')}
		for l in T.COUNTRIES.split('\n'):
			if not l.strip() or l.startswith('#'): continue
			q = l.split('|')
			if len(q) != 10: self.err.append(f'politica: linea mal formada: {l[:60]}'); continue
			t, name, rp, coal, pop, el, freq, tl, flags, cat = q
			if t in self.rows: self.err.append(f'{t}: repetido en la tabla')
			self.rows[t] = dict(name=name, rp=int(rp), coal=[int(x) for x in coal.split(',')] if coal != '-' else [], pop={int(a): int(b) for a, b in (x.split(':') for x in pop.split())},
				el=[] if el == '-' else [(a, int(b)) for a, b in (x.split(':') for x in el.split())], freq=int(freq), tl=tl, flags=flags.split(), cat=cat)
		self.err += [f'{t}: existe en 2020 y no tiene fila en politica_2020.py' for t in sorted(owners - set(self.rows))]
		self.err += [f'{t}: tiene fila en politica_2020.py y no existe en 2020' for t in sorted(set(self.rows) - owners)]
		self.rows = {t: r for t, r in self.rows.items() if t in self.hist}
		self.leader_index(); self.check_rows(); self.focuses(); self.spirits(); self.elections_off()

	# ---- leaders
	def leader_index(self):
		self.all, self.chain = {}, {}
		def walk(l, tag, ctx, top):
			for k, _, v in l:
				if not isinstance(v, list): continue
				if k == 'create_country_leader':
					d = {x[0]: x[2] for x in v}
					if 'name' in d:
						self.all.setdefault((tag, norm(d['name'])), []).append(d)
						if ctx.get('var') and 'slot' in ctx: self.chain.setdefault(tag, {}).setdefault(ctx['slot'], []).append((ctx['var'], ctx['n'], d['name']))
				else:
					c = dict(ctx)
					for a, _, b in v:
						if a == 'limit':
							for x, _, y in b:
								if x == 'check_variable' and y and isinstance(y[0][2], str):
									if y[0][0] == 'ruling_party' and y[0][1] == '=': c['slot'] = int(y[0][2])
									elif str(y[0][0]).endswith('_leader') and re.fullmatch(r'\d+', y[0][2]): c['var'], c['n'] = y[0][0], int(y[0][2])
					walk(v, tag or (k if k and re.fullmatch('[A-Z]{3}', k) else None), c, False)
		for d in ('common/scripted_effects', 'events', 'history/countries', 'common/on_actions', 'common/decisions', 'common/national_focus', 'common/ideas'):
			for f in glob.glob(f'{self.MD}/{d}/*.txt'):
				raw = read(f)
				if 'create_country_leader' in raw:
					m = re.match(r'([A-Z]{3})(_political_leaders| - )', os.path.basename(f)); walk(parsed(f), m and m[1], {}, True)
	def picture(self, tag, pic):
		if not pic: return None
		if re.fullmatch(r'[a-z_]+_\d+', pic): pic = f'gfx/leaders/generic_politicians/{pic}.dds'
		pic = pic.strip()
		for base in (self.MOD, self.MD):
			for rel in (pic, f'gfx/leaders/{tag}/{pic}'):
				if os.path.isfile(os.path.join(base, rel)): return pic
	def leader(self, tag, name, slot):
		"""Lines of create_country_leader: Millennium Dawn's own data if it has that person, ours otherwise."""
		ideo, tr = SLOTS[slot], TRAIT[group(slot)] + SLOTS[slot]
		if tr not in self.traits: self.err.append(f'rasgo {tr} no existe')
		found = self.all.get((tag, norm(name))); extra = []; desc = None
		if name in T.NEW:
			pic, more = T.NEW[name]; more = more.split()
		elif found:
			d = next((x for x in found if x.get('ideology') == ideo), found[-1])
			name, pic, desc = d['name'], d.get('picture', ''), d.get('desc')
			more = [x[0] for x in d.get('traits') or [] if x[0]]
		else: self.err.append(f'{tag}: {name} no esta en Millennium Dawn ni en NEW'); return []
		if tag == 'PER': ideo, tr = 'Vilayat_e_Faqih', 'emerging_Vilayat_e_Faqih'   # as MD: the Supreme Leader leads whoever governs
		old = {TRAIT[group(i)] + s for i, s in enumerate(SLOTS)}
		more = [x for x in dict.fromkeys(more) if x not in old]
		for x in more:
			if x not in self.traits: self.err.append(f'{tag}: rasgo {x} de {name} no existe')
		src = next((v for (a, b), v in T.DUMP.items() if a == tag and norm(b) == norm(name)), None)
		if src:
			src = 'resources/portrait_dump/' + src
			if os.path.isfile(os.path.join(self.MD, src)): self.dump_files.append((tag, src))
			else: self.err.append(f'{tag}: MD ya no guarda {src}')
			p = f'gfx/leaders/{tag}/{os.path.basename(src)}'
		else: p = self.picture(tag, pic)
		if not p: self.err.append(f'{tag}: el retrato {pic} de {name} no existe')
		elif 'generic_politicians' in p: self.generic.append((tag, name))
		return ['create_country_leader = {', f'\tname = "{name}"', f'\tpicture = "{p}"', f'\tideology = {ideo}'] + ([f'\tdesc = "{desc}"'] if desc else []) + ['\ttraits = { ' + ' '.join([tr] + more) + ' }', '}']
	def counters(self, tag, row):
		"""Position of each party's list of leaders, so that the next change brings a successor and not somebody of 2000."""
		out, chain = [], self.chain.get(tag, {})
		def put(var, n): out.append(f'set_variable = {{ {var} = {n} }}')
		nxt = dict(T.NEXT.get(tag, {}))
		own = chain.get(row['rp'], [])
		if own and row['rp'] not in nxt:
			hit = [c for c in own if norm(c[2]) == norm(row['name'])]
			if hit: put(hit[-1][0], hit[-1][1] + 1)
			elif len({c[1] for c in own}) <= 2: put(own[0][0], max(c[1] for c in own) + 1)
		for slot, name in nxt.items():
			c = chain.get(slot)
			if not c: self.err.append(f'{tag}: MD no tiene lista de lideres para el casillero {slot} (NEXT)'); continue
			if name is None: put(c[0][0], max(x[1] for x in c) + 1); continue
			hit = [x for x in c if norm(x[2]) == norm(name)]
			if not hit: self.err.append(f'{tag}: {name} no esta en la lista {slot} de MD (NEXT)')
			else: put(hit[-1][0], hit[-1][1])
		return out

	# ---- rows
	def check_rows(self):
		self.generic, self.body, self.dump_files = [], {}, []
		locs = read(self.MD + '/common/scripted_localisation/00_MD_politicsview_scripted_localisation.txt')
		for t, r in self.rows.items():
			if sum(r['pop'].values()) != 100: self.err.append(f'{t}: las popularidades suman {sum(r["pop"].values())}')
			for s in [r['rp']] + r['coal'] + [w for _, w in r['el']]:
				if r['pop'].get(s, 0) < 1: self.err.append(f'{t}: el casillero {s} gobierna, es socio o gana una eleccion y tiene popularidad 0')
			if r['rp'] in r['coal'] or len(set(r['coal'])) != len(r['coal']): self.err.append(f'{t}: socios repetidos')
			ds = [date(d) for d, _ in r['el']]
			if ds and min(ds) <= START: self.err.append(f'{t}: eleccion antes del inicio')
			if ds != sorted(ds): self.err.append(f'{t}: elecciones fuera de orden')
			if r['el'] and r['freq'] < 12: self.err.append(f'{t}: frecuencia de elecciones {r["freq"]}')
			if r['cat'].rstrip('+') not in T.RESOURCES: self.err.append(f'{t}: categoria {r["cat"]}')
			for f in r['flags']:
				if not re.search(rf'has_country_flag = {f}\b', locs): self.err.append(f'{t}: la marca {f} no cambia ningun nombre de partido de MD')
			last = back(ds[0], r['freq']) if ds else back(START, r['freq'] - 12)
			# From when each winner applies: the game may vote months before the real day (fechas_voto.py).
			r['eff'] = []
			if r['el']:
				game, votes = fechas_voto.calendar(last, r['freq']), [d for d, _ in r['el']]
				for d, w in r['el']:
					e = fechas_voto.start(d, votes, game)
					r['eff'].append((e if fechas_voto.months(fechas_voto.date(e)) < fechas_voto.months(fechas_voto.date(d)) - 1.2 else d, w))
			if ds:
				y, m, _ = date(last); n = y * 12 + m - 1 + r['freq']
				if (n // 12, n % 12 + 1) != ds[0][:2]: self.err.append(f'{t}: la proxima eleccion no cae en {r["el"][0][0]}')
			g = {k: sum(v for s, v in r['pop'].items() if group(s) == k) for k in GROUPS}
			B = [f'set_country_flag = {f}' for f in r['flags']]
			B += ['kill_country_leader = yes', 'set_popularities = { ' + ' '.join(f'{k} = {g[k]}' for k in GROUPS) + ' }',
				f'set_politics = {{ ruling_party = {group(r["rp"])} last_election = "{last}" election_frequency = {r["freq"]} elections_allowed = {"yes" if ds else "no"} }}', 'start_politics_input = yes']
			B += [f'set_variable = {{ party_pop_array^{s} = {v / 100:g} }}' for s, v in sorted(r['pop'].items())]
			B += [f'set_variable = {{ ruling_party = {r["rp"]} }}'] + [f'add_to_array = {{ gov_coalition_array = {s} }}' for s in r['coal']]
			if 'set_partyall_banned' in self.hist[t]:
				B += ['set_country_flag = free_allow_parties', 'set_partyall_allowed = yes'] + ([] if t == 'LBA' else ['set_country_flag = free_ban_parties', 'set_partyall_banned = yes'])
			B += ['startup_politics = yes']
			lim, cur = (r['tl'].split('/') + ['1'])[:2] if r['tl'] != '-' else ('0', '1')
			B += [f'set_variable = {{ term_limit = {lim} }}', f'set_variable = {{ current_term = {cur} }}'] + self.counters(t, r)
			L = self.leader(t, r['name'], r['rp'])
			if L: r['name'] = re.search(r'name = "([^"]*)"', L[1])[1]
			self.body[t] = B + ['kill_country_leader = yes'] + L
		self.succ = []
		for t, d, s, n in T.SUCCESSORS:
			if t not in self.rows: self.err.append(f'sucesor de {t}: sin fila'); continue
			if (d, s) not in self.rows[t]['el']: self.err.append(f'{t}: el sucesor {n} no coincide con ninguna eleccion ({d}:{s})')
			self.succ.append((t, d, s, n, self.leader(t, n, s)))

	# ---- focuses
	BAD = re.compile(r'event|war(?!d|_support)|annex|puppet|leader|ruling|politics|transfer|release|autonomy|faction(?!_)|create_|kill|retire|division|unit|treasury|mission|focus|load|cosmetic|character|elections|coalition|nuclear|core|claim|power_balance|white_peace|guarantee|embargo|controller|cede|debt|occup|civil_war|kill|delete|collapse|special_project')
	OK = {'calculate_debt_fx_factor', 'calculate_energy_load_sharing', 'md_check_idle_nuclear_reactors_alert', 'md_check_nuclear_fuel_alert', 'modify_treasury_effect', 'treasury', 'treasury_change', 'add_war_support', 'unlock_national_focus', 'activate_mission_tooltip', 'modify_civil_war', 'add_core_growth'}
	# Popularity and money recalculations of Millennium Dawn: politics and treasury are put back afterwards, so what they do does not stay.
	TRUST = '''change_relative_party_popularity change_outlook_popularity recalculate_party recalculate_party_strength update_government_coalition_strength modify_treasury_effect
		ingame_update_setup calculate_gdp calculate_debt_fx_factor calculate_energy_load_sharing update_energy_production_and_consumption reset_coalition_ideas'''.split()
	# Crashes the game while it loads history (23 December 2026, BOS_post_war_effort).
	HEAVY = {'ingame_update_setup', 'calculate_gdp', 'update_energy_production_and_consumption', 'calculate_energy_load_sharing'}
	def focuses(self):
		trees, shared = {}, {}
		files = {os.path.basename(f): f for base in (self.MD, self.MOD) for f in glob.glob(base + '/common/national_focus/*.txt')}
		for f in files.values():
			for k, _, v in parsed(f):
				if k == 'focus_tree': trees[next(x[2] for x in v if x[0] == 'id')] = v
		effects = {}
		for base in (self.MD, self.MOD):
			for f in glob.glob(base + '/common/scripted_effects/*.txt'):
				if 'political_leaders' in f or '2020' in f: continue
				for k, _, v in parsed(f):
					if isinstance(v, list): effects[k] = v
		direct = {}
		def flat(l, out):
			for k, _, v in l:
				if k in (None, 'limit', 'effect_tooltip', 'log', 'custom_effect_tooltip', 'every_country_tooltip'): continue
				out.add(k)
				if isinstance(v, list) and not re.search('variable|array|modifier|trait', k): flat(v, out)
			return out
		def keys(l):
			"""Every effect a reward ends up running, through any number of scripted effects."""
			out, todo = set(), flat(l, set())
			while todo:
				k = todo.pop()
				if k in out: continue
				if k.startswith('mdr_gov_'): continue   # gobiernos.py: its limit never passes while the 2020 histories load
				out.add(k)
				if k in effects and k not in self.TRUST:
					if k not in direct: direct[k] = flat(effects[k], set())
					todo |= direct[k] - out
			return out
		def truth(tr, tag):
			for k, o, v in tr:
				if k in ('tag', 'original_tag'): r = v == tag
				elif k == 'NOT': r = not any(truth([x], tag) for x in v)
				elif k == 'OR': r = any(truth([x], tag) for x in v)
				elif k == 'AND': r = truth(v, tag)
				else: r = False
				if not r: return False
			return True
		def score(c, tag):
			s = float(next((x[2] for x in c if x[0] in ('factor', 'base')), 0) or 0)
			for k, _, v in c:
				if k == 'modifier' and truth([x for x in v if x[0] not in ('add', 'factor')], tag):
					for a, _, b in v: s = s + float(b) if a == 'add' else s * float(b) if a == 'factor' else s
			return s
		def tree_of(tag):
			best = (0.0, None)
			for i, v in trees.items():
				s = max([score(x[2], tag) for x in v if x[0] == 'country' and isinstance(x[2], list)] + [0.5 if any(x[0] == 'default' and x[2] == 'yes' for x in v) else 0])
				if s > best[0]: best = (s, i)
			return best[1]
		prefix = {'BHR': 'GCC_', 'KUW': 'GCC_', 'OMA': 'GCC_', 'QAT': 'GCC_', 'UAE': 'GCC_', 'GRN': 'GRN_focus_', 'FIJ': 'FIJ_focus_', 'ARG': 'mdr_arg_', 'MEX': 'mdr_mex_', 'MON': 'mdr_mon_',
			'PAK': 'mdr_pak_', 'PHI': 'mdr_phi_', 'SAF': 'mdr_saf_', 'TAI': 'mdr_twn_', 'VIE': 'mdr_vnm_'}
		want = {t: [prefix.get(t, t + '_') + x for x in l.split()] for t, l in T.FOCUS.items()}
		for kind, l in T.GENERIC_OF.items():
			for t in l.split():
				if t in want: self.err.append(f'{t}: enfoques repetidos')
				want[t] = ['GENERIC_' + x for x in T.GENERIC[kind].split()]
		none = set(T.NO_FOCUS.split())
		self.err += [f'{t}: sin decidir sus enfoques (FOCUS, GENERIC_OF o NO_FOCUS)' for t in sorted(set(self.rows) - set(want) - none)] + [f'{t}: tiene enfoques y esta en NO_FOCUS' for t in sorted(none & set(want))]
		self.focus = {}; cache = {}; self.timed = {}; self.given = {}
		def timed(l, out):
			"""Spirits with a deadline that a reward gives to its own country, through scripted effects too."""
			for k, _, v in l:
				if k in ('limit', 'effect_tooltip') or (k and re.fullmatch('[A-Z]{3}', k)): continue
				if k == 'add_timed_idea' and isinstance(v, list): out.add(next(x[2] for x in v if x[0] == 'idea'))
				elif isinstance(v, list): timed(v, out)
				elif k in effects and k not in seen: seen.add(k); timed(effects[k], out)
			return out
		def ideas(l, out, seen):
			"""Every spirit a reward may give."""
			for k, _, v in l:
				if k in ('add_ideas', 'add_idea') : out.update([v] if isinstance(v, str) else [a[0] for a in v])
				elif isinstance(v, list): ideas(v, out, seen)
				elif k in effects and k not in seen: seen.add(k); ideas(effects[k], out, seen)
			return out
		for t, ids in want.items():
			tid = tree_of(t)
			if tid not in cache: cache[tid] = {next(y[2] for y in x[2] if y[0] == 'id'): x[2] for x in trees[tid] if x[0] == 'focus'}
			F = cache[tid]; have = []
			for i in ids:
				if i not in F: self.err.append(f'{t}: el enfoque {i} no esta en su arbol ({tid})'); continue
				d = F[i]
				for g in [[z[2] for z in y[2] if z[0] == 'focus'] for y in d if y[0] == 'prerequisite']:
					if not any(p in ids for p in g): self.err.append(f'{t}: a {i} le falta un requisito: {" o ".join(g)}')
				for y in d:
					if y[0] == 'mutually_exclusive':
						for z in y[2]:
							if z[2] in ids: self.err.append(f'{t}: {i} y {z[2]} se excluyen')
				seen = set()
				for y in d:
					if y[0] == 'completion_reward':
						self.timed.setdefault(t, set()).update(timed(y[2], set()))
						self.given.setdefault(t, set()).update(ideas(y[2], set(), set()))
				ks = set()
				for y in d:
					if y[0] in ('completion_reward', 'select_effect'): ks |= keys(y[2])
				bad = sorted(k for k in ks if self.BAD.search(k) and k not in self.OK)
				if bad and i not in T.FOCUS_EVENTS_OK.split(): self.err.append(f'{t}: la recompensa de {i} no es segura: {bad[:5]}')
				if ks & self.HEAVY: self.err.append(f'{t}: {i} recalcula la economia y cierra el juego al cargar: {sorted(ks & self.HEAVY)}')
				# The game refuses add_resource while it loads history (one line each in error.log). That is right: make_2020_economy.py already
				# sets the real 2020 output of every state, and the reward would count twice.
				have.append(i)
			# parents first
			done = []
			while len(done) < len(have):
				step = [i for i in have if i not in done and all(any(p in done for p in g) for g in [[z[2] for z in y[2] if z[0] == 'focus'] for y in F[i] if y[0] == 'prerequisite'])]
				if not step: break
				done += step
			self.focus[t] = done

	def spirits(self):
		ideas = {i for f in glob.glob(self.MD + '/common/ideas/*.txt') for k, _, v in parse(read(f)) if k == 'ideas' for _, _, w in v if isinstance(w, list) for i, _, z in w if isinstance(z, list)}
		for t, l in T.SPIRITS.items():
			for a, b in l:
				if not re.search(rf'\b{a}\b', self.hist[t]): self.err.append(f'{t}: el espiritu {a} no esta en su historia de MD')
				if b and b not in ideas: self.err.append(f'el espiritu {b} no existe')
		self.esp = espiritus_2020_gen.Spirits(self.MOD, self.MD, parsed, self.hist, self.rows, self.given)
		self.err += self.esp.err

	OWN_ELECTIONS = ('AST', 'BOT', 'PER', 'ROM', 'SIN')
	def elections_off(self):
		for t, r in self.rows.items():
			if r['el'] and 'generic_election_killswitch' in self.hist[t] and t not in self.OWN_ELECTIONS and 'clr_country_flag = generic_election_killswitch' not in T.STATE.get(t, []):
				self.err.append(f'{t}: MD tiene apagada su eleccion generica (generic_election_killswitch): sin borrar la marca no votaria nunca')
	# ---- output
	def after(self, t):
		"""Spirits and marks: only once, in history."""
		# Crises and bonuses with a deadline belong to the year of their focus: the clock would start in August 2020.
		out = [f'if = {{ limit = {{ has_idea = {i} }} remove_ideas = {i} }}' for i in sorted(self.timed.get(t, set()) - set(T.TIMED_KEEP.split()))]
		for a, b in T.SPIRITS.get(t, []):
			out.append(f'if = {{ limit = {{ has_idea = {a} }} ' + (f'swap_ideas = {{ remove_idea = {a} add_idea = {b} }}' if b else f'remove_ideas = {a}') + ' }')
		return out + self.esp.lines(t) + T.STATE.get(t, [])
	def history(self, t):
		"""Focuses go in history so that they are simply done, with no notice on the first day. The game runs their rewards while it loads:
		focuses() refuses the ones that recalculate the economy (HEAVY), which crash it. Spirits, parties and leader go after them."""
		out = [f'complete_national_focus = {i}' for i in self.focus.get(t, [])]
		if out: out = ['set_variable = { mdr_2020_treasury = treasury }'] + out + ['set_variable = { treasury = mdr_2020_treasury }', 'clear_variable = mdr_2020_treasury']
		return out + [x for x in self.after(t) if not re.fullmatch(r'\w+ = yes', x)] + self.body[t]
	def resources(self, t, coast):
		cat = self.rows[t]['cat']; pp, army, navy, air, cp = T.RESOURCES[cat[0]]
		if cat.endswith('+'): army, navy, air = (round(x * T.COMBAT) for x in (army, navy, air))
		k = sum(map(ord, t)) % 11 - 5   # small fixed difference, so that a whole category does not start with the same number
		pp, army, air = pp + 2 * k, max(3, army + k), max(2, air + k // 2)
		navy = 0 if not coast else max(2, navy + k // 2)
		return pp, army, navy, air, min(cp + k // 2, T.COMMAND_CAP.get(t, 999))

	def effects(self, coast):
		L = ['# GENERATED by herramientas/make_scenario_2020.py from herramientas/politica_2020.py: edit the table, not this file.',
			'# Politics of the 17 August 2020 start. The history copies already apply all of it (that is what the menu shows); here it is repeated',
			'# as a safety net, plus what has to be set last: focuses the history could not complete, resources and laws.', '']
		w = L.append
		def block(name, lines, note=None):
			if note: w('# ' + note)
			w(name + ' = {'); L.extend('\t' + x for x in lines); w('}'); w('')
		for t in sorted(self.rows): block(f'mdr_2020_pol_{t}', self.body[t])
		R = []
		for t, ids in sorted(self.focus.items()):
			if not ids: continue
			R.append(f'if = {{ limit = {{ country_exists = {t} }} {t} = {{')
			R.append('\tset_variable = { mdr_2020_treasury = treasury }')
			R += [f'\tif = {{ limit = {{ NOT = {{ has_completed_focus = {i} }} }} complete_national_focus = {i} set_country_flag = {{ flag = mdr_2020_redo value = 1 days = 1 }} log = "[GetDateText]: MDR 2020 POL FALLA: {t} hizo {i} por script y no en su historia (al jugador le sale el aviso)" }}' for i in ids]
			R += ['\tset_variable = { treasury = mdr_2020_treasury }', '\tclear_variable = mdr_2020_treasury', '} }']
		# After the focuses: what they give must not survive the spirits and marks of 2020.
		for t in sorted(self.rows):
			if self.after(t): R.append(f'if = {{ limit = {{ country_exists = {t} }} {t} = {{ ' + ' '.join(self.after(t)) + ' } }')
		block('mdr_2020_focuses', R, 'Only acts on a focus that the history file did not complete; that country then gets its politics again (mdr_2020_redo).')
		R = []
		for t, r in sorted(self.rows.items()):
			R.append(f'if = {{ limit = {{ country_exists = {t} {t} = {{ OR = {{ has_country_flag = mdr_2020_redo NOT = {{ check_variable = {{ ruling_party = {r["rp"]} }} }} NOT = {{ has_country_leader = {{ name = "{r["name"]}" ruling_only = yes }} }} }} }} }} {t} = {{ mdr_2020_pol_{t} = yes clr_country_flag = mdr_2020_redo }} }}')
		block('mdr_2020_politics_repair', R, 'Only acts on a country whose party or leader is not the one of 2020.')
		R = []
		for t in sorted(self.rows):
			pp, a, n, f, c = self.resources(t, t in coast)
			R.append(f'if = {{ limit = {{ country_exists = {t} OR = {{ NOT = {{ has_global_flag = mdr_2020_hour }} {t} = {{ is_ai = yes }} }} }} {t} = {{ set_political_power = {pp} set_temp_variable = {{ mdr_xa = {a} }} set_temp_variable = {{ mdr_xn = {n} }} set_temp_variable = {{ mdr_xf = {f} }} set_temp_variable = {{ mdr_xc = {c} }} mdr_2020_set_resources = yes }} }}')
		block('mdr_2020_resources', R, "Final totals, not additions: whatever Millennium Dawn or a focus gave before does not count. No coast, no naval experience.")
		# What is added goes through each country's experience modifiers (Ukraine only gets 40 %), so it is repeated until it arrives.
		block('mdr_2020_set_resources', ['subtract_from_temp_variable = { mdr_xc = command_power }', 'add_command_power = mdr_xc'] + ['mdr_2020_add_experience = yes'] * 14)
		block('mdr_2020_add_experience', [x for v, k in (('mdr_xa', 'army'), ('mdr_xn', 'navy'), ('mdr_xf', 'air')) for x in (f'set_temp_variable = {{ mdr_xd = {v} }}', f'subtract_from_temp_variable = {{ mdr_xd = {k}_experience }}', f'{k}_experience = mdr_xd')])
		R = []
		for lv, tags in T.MEDIA.items():
			for t in tags.split():
				if t not in self.rows: self.err.append(f'MEDIA: {t} no existe en 2020')
			R.append('if = { limit = { OR = { ' + ' '.join(f'original_tag = {t}' for t in tags.split()) + f' }} }} set_temp_variable = {{ mdr_media_target = {lv} }} set_variable = {{ mdr_media_level = {lv} }} mdr_media_set_level = yes }}')
		names = ('assembly', 'ngo', 'union', 'surveillance')
		for t, lv in T.CIVIL.items():
			if t not in self.rows: self.err.append(f'CIVIL: {t} no existe en 2020')
			R.append(f'if = {{ limit = {{ original_tag = {t} }} ' + ' '.join(f'set_temp_variable = {{ mdr_civil_target = {x} }} mdr_{n}_set = yes' for n, x in zip(names, lv) if x) + ' }')
		block('mdr_2020_laws_country', R, 'Country scope, from mdr_country_init: right after the laws of 2000, also for countries born later (civil wars).')
		R = ['set_temp_variable = { mdr_target_party = ruling_party }']
		for t, r in sorted(self.rows.items()):
			if r['el']:
				R += [f'if = {{ limit = {{ original_tag = {t} }}'] + [f'\tif = {{ limit = {{ date > {d} }} set_temp_variable = {{ mdr_target_party = {s} }} }}' for d, s in r['eff']] + ['}']
		block('mdr_2020_election_target', R, 'Winner of each election by its own date (AI only; called by mdr_ai_election_target in the 2020 start).')
		R = []
		for t, d, s, n, lines in self.succ:
			fl = f'mdr_2020_succ_{t}_{date(d)[0]}'
			i = self.rows[t]['el'].index((d, s))
			later = self.rows[t]['eff'][i + 1:]
			until = f' date < {later[0][0]}' if later else ''
			since = self.rows[t]['eff'][i][0]
			R += [f'if = {{ limit = {{ original_tag = {t} date > {since}{until} check_variable = {{ ruling_party = {s} }} NOT = {{ has_country_flag = {fl} }} }}', f'\tset_country_flag = {fl}', '\tkill_country_leader = yes'] + ['\t' + x for x in lines] + ['}']
		with open(os.path.join(self.MOD, 'common/scripted_triggers/mdr_2020_politics.txt'), 'w', encoding='utf-8', newline='\n') as f:
			f.write('# GENERATED by herramientas/make_scenario_2020.py: countries whose elections are followed in the 2020 start.\nmdr_2020_election_listed = { OR = { ' + ' '.join(f'original_tag = {t}' for t, r in sorted(self.rows.items()) if r['el']) + ' } }\n')
		block('mdr_2020_successors', R, "Real winners that Millennium Dawn's lists do not have. Runs after the count, for whoever really governs then, the player included.")
		block('mdr_2020_pol_check', self.check(coast), 'Diagnostic rule only: writes MDR 2020 POL OK or FALLA in game.log, at the start and 30 days later.')
		s = '\n'.join(L); assert s.count('{') == s.count('}')
		return s

	def check(self, coast):
		bad = 'add_to_variable = { global.mdr_2020_sec = 1 } log = "[GetDateText]: MDR 2020 POL FALLA: '
		out = ['if = { limit = { mdr_diag_on = yes }', '\tset_variable = { global.mdr_2020_bad = 0 }']
		def sec(title, rows):
			out.append('\tset_variable = { global.mdr_2020_sec = 0 }'); out.extend('\t' + r for r in rows)
			out.append(f'\tif = {{ limit = {{ check_variable = {{ global.mdr_2020_sec = 0 }} }} log = "[GetDateText]: MDR 2020 POL OK: {title}" }}'); out.append('\tadd_to_variable = { global.mdr_2020_bad = global.mdr_2020_sec }')
		# An election held in the first month may already have changed the government.
		soon = {t for t, r in self.rows.items() if r['el'] and date(r['el'][0][0]) < (2020, 9, 20)}
		def rows(cond, msg): return [f'if = {{ limit = {{ {"has_global_flag = mdr_2020_building " if t in soon else ""}{"NOT = { has_global_flag = mdr_aft_ok_mal1 } " if t == "MAL" else ""}country_exists = {t} {t} = {{ {cond(t, r)} }} }} {bad}{t} {msg(t, r)}" }}' for t, r in sorted(self.rows.items())]
		n = len(self.rows)
		sec(f'{n} gobernantes', rows(lambda t, r: f'NOT = {{ has_country_leader = {{ name = "{r["name"]}" ruling_only = yes }} }}', lambda t, r: f'debia gobernarlo {r["name"]} y esta [{t}.GetLeader]'))
		sec(f'{n} partidos en el poder', rows(lambda t, r: f'NOT = {{ check_variable = {{ ruling_party = {r["rp"]} }} }}', lambda t, r: f'debia tener el partido {r["rp"]} y tiene [?{t}.ruling_party]'))
		sec(f'{n} paises con o sin elecciones', rows(lambda t, r: f'has_elections = {"no" if r["el"] else "yes"}', lambda t, r: 'debia tener elecciones' if r['el'] else 'no debia tener elecciones'))
		# One hour of growth is the only thing that can move these before the first check, so a small margin is enough.
		res = []
		for t in sorted(self.rows):
			pp, a, n, f, c = self.resources(t, t in coast)
			res.append(f'if = {{ limit = {{ has_global_flag = mdr_2020_building country_exists = {t} OR = {{ NOT = {{ has_global_flag = mdr_2020_hour }} {t} = {{ is_ai = yes }} }} {t} = {{ OR = {{ check_variable = {{ political_power < {pp - 2} }} check_variable = {{ political_power > {pp + 3} }} check_variable = {{ army_experience < {a - 1} }} check_variable = {{ army_experience > {a + 1} }} check_variable = {{ navy_experience > {n + 1} }} }} }} }} {bad}{t} recursos: [?{t}.political_power] de poder politico (debia {pp}) y [?{t}.army_experience] de experiencia de tierra (debia {a})" }}')
		sec('recursos iniciales', res)
		F = [(t, i) for t, l in sorted(self.focus.items()) for i in l]
		sec(f'{len(F)} enfoques ya hechos', [f'if = {{ limit = {{ country_exists = {t} {t} = {{ NOT = {{ has_completed_focus = {i} }} }} }} {bad}{t} no tiene hecho {i}" }}' for t, i in F])
		return out + ['\tlog = "[GetDateText]: MDR 2020 POL FIN: [?global.mdr_2020_bad] fallas"', '}']

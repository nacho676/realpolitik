"""Informe completo de una partida que empezo el 17 de agosto de 2020: que esta mal, en que pais y donde se arregla.

    python herramientas/revisar_2020.py [--saves N] [--logs CARPETA] [--save ARCHIVO ...] [--todos]

Cruza cuatro cosas: game.log (controles MDR 2020, fotos y sucesos de make_diag_2020.py), error.log entero (Millennium Dawn, el juego y nosotros),
los guardados automaticos en texto (espiritus, enfoques, tropas, guerras, misiones, investigaciones) y las tablas de herramientas/*_2020.py.
Solo lee. Escribe herramientas/informe_2020.md. Correr despues de cerrar el juego y antes de volver a abrirlo.
--saves: cuantos guardados leer (por defecto 3: el primero, uno del medio y el ultimo). --save: guardados concretos. --todos: sin limite de renglones.
"""
import json, unicodedata, argparse, collections, glob, os, re, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.dirname(HERE); USER = os.path.dirname(os.path.dirname(MOD))
MD = os.path.join(os.path.dirname(MOD), 'Millennium-Dawn-2.0.3'); sys.path.insert(0, HERE)
START = (2020, 8, 17)
VARS = {'ruling_party', 'gdp_total', 'gdp_per_capita', 'treasury', 'treasury_rate', 'debt', 'debt_ratio', 'interest_rate', 'inflation_rate_var', 'energy_balance_value_display',
	'energy_consumption', 'population_total_m', 'total_unemployed_percentage_display', 'mdr_wex', 'mdr_food_stock', 'mdr_ammo_k', 'mdr_covid_deaths_k', 'mdr_2020_gdpc', 'mdr_gdp_target'}
def ymd(s):
	q = [int(x) for x in re.findall(r'\d+', s)[:3]]
	return tuple(q + [1] * (3 - len(q)))
def days(a, b): return (b[0] - a[0]) * 365 + (b[1] - a[1]) * 30.4 + b[2] - a[2]

# ---------------------------------------------------------------- guardado
SEC = re.compile(r'^([a-z_]+)=\{'); KEY2 = re.compile(r'^\t([A-Za-z0-9_]+)=\{$')
def parse_save(path):
	"""One pass, by indentation: depth 0 section, depth 1 country or state, depth 2 field."""
	S = dict(path=path, date=None, flags=set(), owner={}, ctrl={}, chars={}, pics={}, C={}, factions=[], threat=[], fired=[])
	sec = cur = fld = cid = None; div = None; mem = False; rel = None
	with open(path, encoding='utf-8', errors='replace') as fh:
		for l in fh:
			c = l[0]
			if c not in '\t \r\n':
				if S['date'] is None and l.startswith('date="'): S['date'] = l.split('"')[1]; continue
				m = SEC.match(l)
				if m:
					sec = m[1]; cur = fld = None
					if sec == 'countries' and 'mdr_2020_done' not in S['flags']: return S     # started in 2000: nothing to compare
					if sec == 'faction': S['factions'].append(dict(template='', members=[])); mem = False
				continue
			if sec == 'flags':
				m = KEY2.match(l)
				if m: S['flags'].add(m[1])
			elif sec == 'fired_event_names':
				S['fired'] += re.findall(r'id=([\w.]+)', l)
			elif sec == 'states':
				m = KEY2.match(l)
				if m: cur = int(m[1]) if m[1].isdigit() else None
				elif cur and l.startswith('\t\towner="'): S['owner'][cur] = l.split('"')[1]
				elif cur and l.startswith('\t\tcontroller="'): S['ctrl'][cur] = l.split('"')[1]
			elif sec == 'character_manager':
				if l.startswith('\t\t\tid={ id='): cid = re.search(r'id=(\d+)', l[8:])[1]
				elif l.startswith('\t\t\tname="'): S['chars'][cid] = l.split('"')[1]
				elif l.startswith('\t\t\t\t\tlarge="'): S['pics'].setdefault(cid, l.split('"')[1])
			elif sec == 'faction':
				f = S['factions'][-1]
				if l.startswith('\ttemplate="'): f['template'] = l.split('"')[1]
				elif l.startswith('\tmembers={'): mem = True
				elif mem:
					if l.startswith('\t}'): mem = False
					elif '"' in l: f['members'].append(l.split('"')[1])
			elif sec == 'threat':
				if 'threat={' in l: S['threat'].append({})
				elif S['threat'] and '=' in l: k, v = l.strip().split('=', 1); S['threat'][-1][k] = v.strip('"')
			elif sec == 'countries':
				if l.startswith('\t') and l[1] != '\t':
					m = KEY2.match(l)
					if m:
						cur = m[1]; fld = None
						D = S['C'][cur] = dict(ideas=[], timed={}, leaders=[], focus=None, done=0, missions=[], wars=set(), research=0, divs=0, low=0, strength=0.0, org0=0, ships=0, v={}, delayed=[], pop={})
					continue
				if cur is None: continue
				if l.startswith('\t\t') and l[2] != '\t':
					fld = l[2:].split('=')[0]; val = l[2:].split('=', 1)[1].strip() if '=' in l else ''
					if fld in ('stability', 'war_support', 'capital', 'cosmetic_tag', 'research_slot'): D[fld] = val.strip('"')
					state = None; continue
				if fld == 'politics':
					if l.startswith('\t\t\tideas={'): state = 'ideas'
					elif l.startswith('\t\t\ttimed_idea={'): state = 'timed'
					elif state == 'ideas':
						if l.startswith('\t\t\t}'): state = None
						else:
							D['ideas'] += l.replace('}', '').split()
							if '}' in l: state = None
					elif state == 'timed' and 'idea="' in l: tid = l.split('"')[1]
					elif state == 'timed' and 'days=' in l: D['timed'][tid] = int(l.split('=')[1])
					elif re.match(r'^\t{4}[a-z]+=\{$', l): party = l.strip()[:-2]
					elif l.startswith('\t\t\t\t\tpopularity='): D['pop'][party] = float(l.split('=')[1])
					elif 'character={ id=' in l: D['leaders'].append((party, re.search(r'id=(\d+)', l)[1]))
					elif re.match(r'^\t\t\t(ruling_party|political_power|elections_allowed|last_election)=', l): k, v = l.strip().split('=', 1); D[k] = v.strip('"')
				elif fld == 'focus':
					if 'completed="' in l: D['done'] += 1
					elif 'current="' in l: D['focus'] = l.split('"')[1]
				elif fld == 'technology':
					if l.startswith('\t\t\tslots={'): state = 'slots'
					elif l.startswith('\t\t\t}'): state = None
					elif state == 'slots' and re.match(r'^\t{4}\w+=\{$', l): D['research'] += 1
				elif fld == 'units':
					if l == '\t\t\tdivision={\n': D['divs'] += 1; state = 'div'
					elif l.startswith('\t\t\t}'): state = None
					elif state == 'div' and l.startswith('\t\t\t\tstrength='):
						x = float(l.split('=')[1]); D['strength'] += x; D['low'] += x < 1
					elif state == 'div' and l.startswith('\t\t\t\torganisation='): D['org0'] += float(l.split('=')[1]) < 1
					elif l.strip() == 'ship={': D['ships'] += 1
				elif fld == 'decision_status':
					if 'active_timed_decision={' in l or 'active_mission' in l or 'active_targeted_decision={' in l: D['missions'].append(['', ''])
					elif D['missions'] and 'decision="' in l and not D['missions'][-1][0]: D['missions'][-1][0] = l.split('"')[1]
					elif D['missions'] and l.strip().startswith('days=') and not D['missions'][-1][1]: D['missions'][-1][1] = l.split('=')[1].strip()
				elif fld == 'delayed_event':
					if l.startswith('\t\t\tevent="'): D['delayed'].append([l.split('"')[1], 0])
					elif D['delayed'] and re.match(r'^\t\t\t(days|months|years)=', l): D['delayed'][-1][1] += int(l.split('=')[1]) * {'d': 1, 'm': 30, 'y': 365}[l.strip()[0]]
				elif fld == 'diplomacy':
					if 'war_relation={' in l: rel = []
					elif rel is not None and ('first="' in l or 'second="' in l):
						rel.append(l.split('"')[1])
						if len(rel) == 2: D['wars'].add(tuple(rel)); rel = None
				elif fld == 'variables':
					k = l.strip().split('=')[0]
					if k in VARS:
						try: D['v'][k] = float(l.split('=')[1])
						except ValueError: pass
	return S

# ---------------------------------------------------------------- lo que tendria que haber
def expected():
	import politica_2020 as T, facciones_2020 as F
	E = dict(leader={}, party={}, el={}, succ=collections.defaultdict(list), owner={}, div={}, gone=collections.defaultdict(set), given=collections.defaultdict(set))
	for l in T.COUNTRIES.split('\n'):
		q = l.split('|')
		if len(q) == 10: E['leader'][q[0]], E['party'][q[0]] = q[1], int(q[2]); E['el'][q[0]] = [] if q[5] == '-' else [(ymd(a), int(b)) for a, b in (x.split(':') for x in q[5].split())]
	for t, d, s, n in T.SUCCESSORS: E['succ'][t].append((ymd(d), s, n))
	E['fac'] = {n: (tpl, {lead} | set(m.split()), lead) for n, (lead, tpl, m, _, _) in F.FACTIONS.items()}
	# Coups of our own calendar (make_2020_after.py): from that day on the party of the election table no longer applies.
	E['coup'] = {}
	for t, d in re.findall(r'\("\w+", "(\w{3})", "([\d.]+)", \d+,', open(MOD + '/herramientas/make_2020_after.py', encoding='utf-8').read()): E['coup'].setdefault(t, ymd(d))
	files = {}
	for base in (MD, MOD):
		for f in glob.glob(base + '/history/states/*.txt'):
			m = re.match(r'(\d+)', os.path.basename(f))
			if m: files[int(m[1])] = f
	for i, f in files.items():
		o = re.findall(r'\bowner\s*=\s*(\w+)', re.sub('#.*', '', open(f, encoding='utf-8-sig', errors='replace').read()))
		if o: E['owner'][i] = o[-1]
	E['name'] = {i: os.path.basename(f)[:-4].split('-', 1)[-1].strip() for i, f in files.items()}
	for f in glob.glob(MOD + '/history/units/MDR20A_*_nsb.txt'): E['div'][os.path.basename(f)[7:10]] = len(re.findall(r'(?m)^\tdivision = \{', open(f, encoding='utf-8').read()))
	tag = None
	try:
		import espiritus_2020 as X
		for l in X.TABLE.split('\n'):
			if re.fullmatch('[A-Z]{3}|TODOS', l.strip()): tag = l.strip()
			elif l.startswith('- ') and tag: E['gone'][tag].add(l[2:].split('|')[0].strip())
			elif l.startswith('+ ') and tag: E['given'][tag].add(l[2:].split('|')[0].strip())
			elif '>' in l and tag: E['gone'][tag].add(l.split('>')[0].strip())
	except Exception as e: print('aviso: no pude leer espiritus_2020.py:', e)
	E['wars'] = {frozenset(x.split('-')) for x in 'TAL-AFG AIA-SOM AIA-PUN LBA-HOR YEM-HOU SAU-HOU'.split()}
	E['later'] = {frozenset(('AZE', 'NKR')): 'Karabaj, desde el 27/9/2020', frozenset(('SOV', 'UKR')): 'Ucrania, desde febrero de 2022', frozenset(('ISR', 'HAM')): 'Gaza, desde octubre de 2023'}
	for w in json.load(open(os.path.join(HERE, 'guerras_2026.json'), encoding='utf-8')):     # guerras con fecha (guerras_2026.py)
		for x in (w[1], *w[5]): E['later'][frozenset((x, w[2]))] = f'esperada, del {w[3]} al {w[4]}'
	return E

# ---------------------------------------------------------------- error.log
WHERE = [(r'MDR20A_|mdr_2020_army', 'ejercito_2020.py'), (r'MDR20[NV]_|mdr_2020_navair', 'mar_aire_2020.py'), (r'mdr_2020_economy', 'make_2020_economy.py'), (r'mdr_2020_(politics|factions)', 'politica_2020.py o facciones_2020.py'),
	(r'mdr_2020_spirits', 'espiritus_2020.py'), (r'mdr_2020_(after|diplomacy)|mdr_aft', 'make_2020_after.py'), (r'mdr_2020_past|mdr_covid', 'make_2020_past.py'), (r'mdr_2020_(tech|intel)', 'make_2020_tech.py'),
	(r'mdr_scenario_2020', 'make_scenario_2020.py'), (r'mdr_2020_diag', 'make_diag_2020.py'), (r'mdr_2020_tension', 'mdr_2020_tension.txt')]
KNOWN = [(r"add_resource can't be called from a history file", 'add_resource en la carga: a proposito, la economia de 2020 ya pone la produccion'), (r'17_ttbe_on_actions', 'archivo del juego base que MD no reemplaza'),
	(r'can.t compute small portrait path|into small portrait does not exist', 'retratos sin version chica (no se nota en el juego)'), (r'AI tried to post an invalid command', 'orden invalida de la IA (la escribe el motor)'),
	(r'Could not find DLC', 'DLC que no tenes'), (r'dynamic token', 'aviso del motor sobre partidas de varios jugadores'), (r'Invalid supported_version', 'version en los .mod')]
def errors(path):
	groups = collections.defaultdict(collections.Counter); sample = {}; when = {}
	raw = open(path, encoding='utf-8', errors='replace').read() if os.path.exists(path) else ''
	hist = {os.path.basename(f) for f in glob.glob(MOD + '/history/countries/*.txt')}
	for l in re.split(r'\n(?=\[\d\d:)', raw):
		m = re.match(r'\[[^\]]*\]\[([^\]]*)\]:?\s*(.*)', l, re.S)
		if not m: continue
		msg = ' '.join(m[2].split()); k = re.sub(r'\d+', 'N', msg)[:170]
		known = next((t for r, t in KNOWN if re.search(r, msg)), None)
		if known: groups['conocidos'][known] += 1; continue
		where = next((w for r, w in WHERE if re.search(r, msg)), None); f = re.search(r'((?:common|events|interface|localisation|gfx|history|map)/[^:"]+?\.\w+)', msg)
		if where: g = 'Inicio de 2020'; k += f'  -> arreglar en {where}'
		elif re.search(r'mdr_|MDR', msg): g = 'Realpolitik'
		elif f and f[1].startswith('history/countries') and os.path.basename(f[1]) in hist: g = 'Historias de paises (bloque de 2020 o MD)'
		elif f and os.path.exists(os.path.join(MOD, f[1])): g = 'Copias de Millennium Dawn en el mod'
		elif f and os.path.exists(os.path.join(MD, f[1])): g = 'Millennium Dawn'
		else: g = 'Juego base o sin archivo'
		groups[g][k] += 1; sample.setdefault(k, msg[:260]); when.setdefault(k, m[1])
	return groups, sample, when

# ---------------------------------------------------------------- eventos, enfoques y decisiones que se ejecutaron
def calendar():
	"""Ids of every event; those that leave a line in game.log; Millennium Dawn's calendar: year -> ids; what is due after 17 August 2020: id -> day."""
	import politica_2020_gen as P
	files = {os.path.basename(f): f for b in (MD, MOD) for f in glob.glob(b + '/events/*.txt')}; every, logged, year, due = {}, set(), collections.defaultdict(set), {}
	def find(l, key):
		for k, _, v in l:
			if k == key: yield v
			if isinstance(v, list): yield from find(v, key)
	for n, f in files.items():
		for k, _, v in P.parsed(f):
			if k in ('country_event', 'news_event', 'state_event') and isinstance(v, list):
				i = next((x[2] for x in v if x[0] == 'id'), None)
				if i:
					every[i] = n
					if any(isinstance(x, str) and i in x for x in find(v, 'log')): logged.add(i)
	def ids(l, out):
		for k, _, v in l:
			if k in ('country_event', 'news_event'):
				if isinstance(v, str): out.append((v, 0))
				else: d = {x[0]: x[2] for x in v}; out.append((d.get('id'), int(float(d.get('days', 0) or 0)) if re.fullmatch(r'[\d.]+', str(d.get('days', 0))) else 0))
			elif isinstance(v, list): ids(v, out)
		return out
	for k, _, v in P.parsed(os.path.join(MD, 'common/scripted_effects/00_yearly_effects.txt')):
		m = re.fullmatch(r'trigger_year_(\d+)_events', k or ''); y = int(m[1]) if m else 2000 if k == 'MD_event_on_startup_events' else None
		if y and isinstance(v, list): year[y] |= {i for i, _ in ids(v, []) if i}
	p = os.path.join(MOD, 'common/scripted_effects/mdr_2020_spirits.txt')
	if os.path.exists(p):
		for k, _, v in P.parsed(p):
			if k == 'mdr_2020_md_calendar': due = {i: d for i, d in ids(v, []) if i}
	return every, logged, year, due
def executed(run, every):
	"""(day, country name, kind, id, option) of each line written by an event option, a focus or a decision."""
	out = []; date = START
	for l in run:
		m = re.match(r'\[[^\]]*\]\[(\d+\.\d+\.\d+)[^\]]*\]:?\s*(.*)', l)
		if not m or 'MDR 2020' in m[2] or 'MDR DIAG' in m[2]: continue
		d = round(days(START, ymd(m[1]))); x = m[2]; q = re.search(r'\d{1,2}:\d\d[^:]*:\s*([^:]+):\s*(.*)', x); who, what = (q[1].strip(), q[2]) if q else ('?', x)
		k = re.search(r'\b(focus|decision)\s+([\w.]+)', what, re.I)
		if k: out.append((d, who, k[1].lower(), k[2], '')); continue
		for t in re.findall(r'[A-Za-z_][\w]*\.\d+(?:\.\w+)?', what):
			i = re.match(r'[A-Za-z_]\w*\.\d+', t)[0]
			if i in every: out.append((d, who, 'evento', i, t[len(i) + 1:])); break
	return out

# ---------------------------------------------------------------- limites para juzgar un pais (nombre, prueba, texto)
def num(x):
	try: return float(x)
	except (TypeError, ValueError): return None
def plain(s): return re.sub(r'[^a-z]', '', unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower())
# Resultados que no son un error: ventas de armas en el mercado del juego, o reservas de verdad mayores que el PIB en la escala de MD.
RICH = dict(SOL='vendio armas', SEY='vendio armas', SWI='reservas del Banco Nacional', HKG='reservas de la Autoridad Monetaria', TIM='fondo petrolero', LBA='reservas del Banco Central')
def judge(q, first, E, t, day):
	"""Problems of one photo: (severity, area, text). Severity 3 is broken, 2 is wrong, 1 is odd."""
	g = lambda k: num(q.get(k)) if num(q.get(k)) is not None else 0.0
	out = []; a = lambda s, area, x: out.append((s, area, x))
	if g('pib') <= 0: a(3, 'economia', 'PIB en 0')
	big = g('pib') > 3
	if first and num(first.get('pib')) and g('pib') > 0 and big:
		r = g('pib') / num(first['pib']) - 1; top = 0.05 + 0.13 * day / 365
		one = num(first.get('civ')) is not None and g('civ') > num(first['civ']) and num(first['civ']) < 5     # a tiny economy with a new factory: Millennium Dawn's own scale
		if abs(r) > top: a(1 if one and r > 0 else 3 if abs(r) > 3 * top else 2, 'economia', ('fabrica nueva: ' if one and r > 0 else '') + f'PIB {r:+.0%} en {day} dias ({num(first["pib"]):.1f} a {g("pib"):.1f})')
	if g('energiauso') > 0.05 and g('energia') < 0.9: a(3 if g('energia') < 0.5 else 2, 'economia', f'electricidad cubierta al {g("energia"):.0%}')
	if g('interes') > 28: a(2, 'economia', f'interes de {g("interes"):.1f}%')
	if g('inflacion') > 0.6: a(2, 'economia', f'inflacion de {g("inflacion"):.0%}')
	if g('desempleo') > 0.45 and big: a(1, 'economia', f'desempleo de {g("desempleo"):.0%}')
	if g('ratio') > 3.2: a(2, 'economia', f'deuda de {g("ratio"):.0%} del PIB')
	if g('pib') > 1:
		b = g('saldo') * 5200 / g('pib')
		if b < -11 or b > 11 and t not in RICH: a(2, 'economia', f'resultado fiscal de {b:+.0f}% del PIB por anio')
		if g('tesoro') < -0.12 * g('pib'): a(2, 'economia', f'tesoro en {g("tesoro"):.2f}')
	if g('estab') < 0.13: a(2, 'politica', f'estabilidad de {g("estab"):.0%}')
	if not (q.get('lider') or '').strip(): a(3, 'politica', 'sin lider')
	if g('pp') > 1300: a(1, 'politica', f'{g("pp"):.0f} de poder politico sin usar')
	if g('hambre') > 4: a(3 if g('hambre') > 40 else 2, 'comida', f'{g("hambre"):.0f}% de la gente sin comer')
	if t not in RICH and first and num(first.get('tesoro')) is not None and g('tesoro') > 0.9 * g('pib') and g('tesoro') > 5 * max(num(first['tesoro']), 1): a(3, 'economia', f'tesoro de {g("tesoro"):.0f} con un PIB de {g("pib"):.0f}')
	if g('municiontope') > 0 and g('municion') <= 0: a(2 if g('enguerra') else 1, 'militar', 'sin municion')
	if g('capitalajena'): a(3, 'guerra', 'no controla su capital')
	if g('rendicion') > 0.5: a(2, 'guerra', f'rendicion al {g("rendicion"):.0%}')
	n = E['div'].get(t, 0)
	if n >= 3 and g('div') < 0.5 * n and not g('enguerra'): a(2, 'militar', f'{g("div"):.0f} divisiones; la tabla tiene {n}')
	if n >= 3 and g('div') > 2.2 * n + 5: a(1, 'militar', f'{g("div"):.0f} divisiones; la tabla tiene {n}')
	return out

def main():
	p = argparse.ArgumentParser(); p.add_argument('--saves', type=int, default=3); p.add_argument('--logs', default=os.path.join(USER, 'logs')); p.add_argument('--save', nargs='*'); p.add_argument('--todos', action='store_true'); p.add_argument('--out', default=os.path.join(HERE, 'informe_2020.md'))
	a = p.parse_args(); E = expected(); cap = 10 ** 6 if a.todos else 40; R = []; w = R.append; main_problems = []
	game = open(os.path.join(a.logs, 'game.log'), encoding='utf-8', errors='replace').read().split('\n') if os.path.exists(os.path.join(a.logs, 'game.log')) else []
	# only the last 2020 start of the session
	st = [i for i, l in enumerate(game) if 'MDR 2020: scenario set up' in l]; run = game[st[-1]:] if st else []
	photo = collections.defaultdict(dict); world = {}; happen = []; checks = collections.defaultdict(lambda: dict(fin=0, bad=collections.OrderedDict())); last = None
	for l in run:
		m = re.match(r'\[[^\]]*\]\[(\d+\.\d+\.\d+)', l)
		if m: last = m[1]
		if 'MDR 2020 FOTO|' in l:
			q = l[l.index('FOTO|') + 5:].split('|'); photo[int(float(q[0]))].setdefault(q[1], {}).update(x.split('=', 1) for x in q[2:] if '=' in x)
		elif 'MDR 2020 MUNDO|' in l:
			q = l[l.index('MUNDO|') + 6:].split('|'); world[int(float(q[0]))] = dict(x.split('=', 1) for x in q[1:] if '=' in x)
		elif 'MDR 2020 SUCESO|' in l: happen.append((last, *l[l.index('SUCESO|') + 7:].split('|')))
		else:
			m = re.search(r'MDR 2020 (?:([A-Z]{3}) )?(FALLA|FIN|DETALLE|SALTEADO|ELEGIDO)\b:?\s*(.*)', l)
			if m:
				c = checks[m[1] or 'MAPA']
				if m[2] == 'FIN': c['fin'] += 1
				else: c['bad'].setdefault((m[2], m[3].strip()), last)
	diag = bool([l for l in run if 'MDR 2020 FIN' in l or 'MDR 2020 FOTO' in l]); played = days(START, ymd(last)) if last else 0

	# saves
	files = a.save or [f for f in glob.glob(os.path.join(USER, 'save games', '*.hoi4'))]
	cand = []
	for f in files:
		with open(f, 'rb') as h: head = h.read(4000).decode('utf-8', 'replace')
		m = re.search(r'\ndate="(\d+\.\d+\.\d+)', head)
		if m and ymd(m[1]) >= START and head.startswith('HOI4txt'): cand.append((ymd(m[1]), f))
	# only the saves of this game: written after the log began, and not later than its last date
	hh = [int(x[0]) * 3600 + int(x[1]) * 60 + int(x[2]) for x in (re.match(r'\[(\d+):(\d+):(\d+)\]', l).groups() for l in (run[0], [l for l in run if re.match(r'\[\d+:', l)][-1]))] if run else [0, 0]
	since = os.path.getmtime(os.path.join(a.logs, 'game.log')) - (hh[1] - hh[0]) % 86400 - 90 if run else 0
	if not a.save and last: cand = [c for c in cand if os.path.getmtime(c[1]) >= since and c[0] <= ymd(last)]
	cand.sort()
	if not a.save and len(cand) > a.saves: cand = [cand[round(i * (len(cand) - 1) / max(1, a.saves - 1))] for i in range(a.saves)]
	SV = []
	if cand:
		with Pool(min(3, len(cand))) as pool: SV = [s for s in pool.map(parse_save, [f for _, f in cand]) if s['C']]
	SV.sort(key=lambda s: ymd(s['date']))

	groups, sample, when = errors(os.path.join(a.logs, 'error.log'))
	P = collections.defaultdict(list)     # country -> problems
	dd = sorted(photo)
	for d in dd:
		for t, q in photo[d].items():
			if num(q.get('estados')) == 0: continue
			for s, area, x in judge(q, photo[dd[0]].get(t) if d != dd[0] else None, E, t, d): P[t].append((s, area, x, f'dia {d}'))
	# a player is not judged by the tables
	for t in E['leader']:
		if dd and t in photo[dd[0]] and photo[dd[0]][t].get('lider', '').strip() and plain(photo[dd[0]][t]['lider']) != plain(E['leader'][t]): P[t].append((3, 'politica', f'empieza con {photo[dd[0]][t].get("lider")} y tenia que ser {E["leader"][t]}', f'dia {dd[0]}'))
		if dd and t not in photo[dd[0]]: P[t].append((3, 'mapa', 'no existe al empezar', f'dia {dd[0]}'))
	for d in dd:
		now = {t: q for t, q in photo[d].items()}; date = world.get(d, {}).get('fecha', '')
		for t, el in E['el'].items():
			if t not in now or (t in E['coup'] and days(START, E['coup'][t]) <= d): continue
			gone = [(x, s) for x, s in el if days(START, x) + 40 < d]; want = gone[-1][1] if gone else E['party'][t]
			got = int(num(now[t].get('partido')) or 0); near = any(abs(days(START, x) - d) < 40 for x, _ in el)
			if got != want and not near: P[t].append((2, 'politica', f'gobierna el partido {got} y en la realidad seria el {want}' + (f' (voto del {gone[-1][0][2]}/{gone[-1][0][1]}/{gone[-1][0][0]})' if gone else ''), f'dia {d}'))
	for S in SV:
		date = S['date'].rsplit('.', 1)[0] if S['date'].count('.') == 3 else S['date']; d = days(START, ymd(S['date'])); alive = set(S['owner'].values()); S['alive'] = alive
		for t, c in S['C'].items():
			if t not in alive: continue
			ideas = set(c['ideas']); old = (ideas & (E['gone'].get(t, set()) | E['gone']['TODOS'])) - E['given'].get(t, set())
			if old: P[t].append((2, 'espiritus', 'volvieron espiritus de 2000: ' + ', '.join(sorted(old)), date))
			if not c['focus'] and d > 20 and t in E['leader']: P[t].append((1, 'enfoques', f'sin enfoque en curso ({c["done"]} hechos)', date))
			if not c['research'] and d > 10 and t in E['leader'] and num(c['v'].get('gdp_total')) and c['v']['gdp_total'] > 3: P[t].append((1, 'investigacion', 'sin investigar nada', date))
			if c['divs'] >= 3 and c['org0'] > c['divs'] / 2 and d > 20: P[t].append((2, 'militar', f'{c["org0"]} de {c["divs"]} divisiones sin organizacion', date))
			if c['divs'] >= 3 and c['low'] > c['divs'] / 2: P[t].append((2, 'militar', f'{c["low"]} de {c["divs"]} divisiones casi vacias', date))
			rp = c.get('ruling_party'); lead = [i for g, i in c['leaders'] if g == rp]
			pic = S['pics'].get(lead[0]) if lead else None
			if pic and pic.startswith('gfx/') and not any(os.path.exists(os.path.join(b, pic)) for b in (MOD, MD)) and 'generic' not in pic: P[t].append((1, 'retratos', f'el retrato {pic} de {S["chars"].get(lead[0])} no esta en MD ni en el mod (puede ser del juego base)', date))
	lands = []
	if SV:
		S = SV[-1]
		for i, o in sorted(E['owner'].items()):
			x = S['owner'].get(i)
			if x and x != o: lands.append(f'{E["name"].get(i, i)} ({i}): {o} -> {x}')
			elif x and S['ctrl'].get(i, x) != x: lands.append(f'{E["name"].get(i, i)} ({i}): de {x}, ocupado por {S["ctrl"][i]}')

	# ---- informe
	w('# Informe del inicio de 2020\n'); w(f'Partida hasta el {last or "?"} ({played:.0f} dias), {len(dd)} fotos, {len(SV)} guardados leidos: ' + (', '.join(os.path.basename(s['path']) + ' (' + s['date'] + ')' for s in SV) or 'ninguno') + '.\n')
	if not st: w('**No hay ninguna partida de 2020 en game.log.** El juego borra los registros al abrirse.\n')
	elif not diag: w('**El modo diagnostico estaba apagado:** faltan los controles y las fotos. Reglas de partida > Realpolitik > Modo diagnostico.\n')
	crash = sorted((d for d in glob.glob(os.path.join(USER, 'crashes', '*')) if os.path.isdir(d)), key=os.path.getmtime); gl = os.path.join(a.logs, 'game.log')
	if crash and os.path.exists(gl) and abs(os.path.getmtime(crash[-1]) - os.path.getmtime(gl)) < 300: w(f'**El juego se cerro de golpe** ({os.path.basename(crash[-1])}). Ultima linea: `{next((l for l in reversed(game) if l.strip()), "")[:160]}`\n')
	uniq = {}
	for t, l in P.items():
		best = {}
		for s, area, x, d in l:
			k = (area, re.sub(r'[-+]?[\d.,]+', 'N', x))
			o = best.get(k); best[k] = (max(s, o[0]) if o else s, area, x, o[3] if o else d, (o[4] if o else 0) + 1, d)
		uniq[t] = sorted(best.values(), key=lambda z: (-z[0], z[1]))
	nbad = sum(1 for c in checks.values() for (k, _) in c['bad'] if k == 'FALLA'); nerr = sum(sum(groups[g].values()) for g in ('Inicio de 2020', 'Realpolitik', 'Historias de paises (bloque de 2020 o MD)'))
	sev = collections.Counter(z[0] for l in uniq.values() for z in l)
	w('## Resumen\n'); w('| Que | Cuantos |\n|---|---|'); w(f'| Controles que fallaron | {nbad} |'); w(f'| Problemas graves en paises | {sev[3]} |'); w(f'| Problemas en paises | {sev[2]} |'); w(f'| Cosas raras en paises | {sev[1]} |'); w(f'| Errores nuestros en error.log | {nerr} |'); w(f'| Estados que cambiaron de manos | {len(lands)} |\n')
	w('## 1. Controles del inicio\n')
	parts = {'MAPA': 'mapa, guerras y titeres', 'POL': 'politica', 'FAC': 'facciones', 'TEC': 'investigaciones y agencias', 'ECO': 'economia', 'EJE': 'ejercito', 'MAR': 'marina y aviacion', 'PAS': 'lo ya ocurrido y COVID', 'SUC': 'sucesos y diplomacia', 'ESP': 'espiritus'}
	for k, n in parts.items():
		c = checks.get(k); bad = [x for x in c['bad'] if x[0] == 'FALLA'] if c else []
		w(f'- **{n}** ({k}): ' + ('NUNCA CORRIO' if not c or not c['fin'] else f'{c["fin"]} pasadas, {len(bad)} fallas distintas'))
		for (kind, x), d in list(c['bad'].items())[:cap] if c else []: w(f'  - {"" if kind == "FALLA" else kind + ": "}{x} ({d})')
		if c and len(c['bad']) > cap: w(f'  - ... y {len(c["bad"]) - cap} mas (--todos)')
	own = collections.OrderedDict()
	for l in run:
		m = re.search(r'MDR DIAG (FALLA|AVISO) (.*)', l)
		if m: own.setdefault(re.sub(r'\(valor.*', '', m[1] + ' ' + m[2]).strip(), l[:0] + m[2][:200])
	w(f'- **sistemas del mod y datos de MD** (control semanal): {len(own)} fallas o avisos'); R.extend('  - ' + x for x in list(own.values())[:cap])
	w('\n## 2. Paises con problemas\n')
	order = sorted(uniq, key=lambda t: (-sum(10 ** z[0] for z in uniq[t]), t))
	for area in sorted({z[1] for l in uniq.values() for z in l}): w(f'- {area}: {sum(any(z[1] == area for z in l) for l in uniq.values())} paises')
	w('')
	for t in order[:cap * 2]:
		w(f'- **{t}** ({E["leader"].get(t, "sin fila")}): ' + '; '.join(f'{"**" if s == 3 else ""}{x}{"**" if s == 3 else ""} [{d}{" a " + e if n > 1 else ""}]' for s, _, x, d, n, e in uniq[t]))
	if len(order) > cap * 2: w(f'- ... y {len(order) - cap * 2} paises mas (--todos)')
	w('\n## 3. Guerras, facciones y mapa\n')
	if SV:
		S = SV[-1]; wars = {frozenset(x) for c in S['C'].values() for x in c['wars']}
		w(f'Al {S["date"]}:\n'); [w(f'- Guerra {"-".join(sorted(x))}: ' + ('esperada' if x in E['wars'] else E['later'].get(x, '**no estaba prevista**'))) for x in sorted(wars, key=sorted)]
		for x in sorted(E['wars'] - wars, key=sorted): w(f'- Termino la guerra {"-".join(sorted(x))}')
		found = []
		for n, (tpl, mem, lead) in E['fac'].items():
			# By template, or by leader: game 1.20.2.1 creates these factions with the generic template.
			f = next((f for f in S['factions'] if f['template'] == tpl), None) or next((f for f in S['factions'] if f['members'][:1] == [lead]), None); subj = set('FAO GRN NCY FSA NKR DPR LPR ABK SOO PMR'.split())
			if not f: w(f'- **{n} no existe**'); continue
			found.append(f); out, extra = mem - set(f['members']), set(f['members']) - mem - subj
			w(f'- {n}: {len(f["members"])} miembros' + ('' if f['template'] == tpl else f' (sin su plantilla: `{f["template"]}`)') + (f'; **faltan {" ".join(sorted(out))}**' if out else '') + (f'; **sobran {" ".join(sorted(extra))}**' if extra else ''))
		for f in S['factions']:
			if f not in found: w(f'- Faccion no prevista `{f["template"]}`: {" ".join(f["members"])}')
		w('- Tension: ' + ('; '.join(f'{x.get("tag")} {x.get("label")} {x.get("final_threat")}' for x in S['threat'] if num(x.get('final_threat')) and num(x['final_threat']) > 0.3) or 'ninguna'))
		w(f'\nEstados que no son de quien los tenia al empezar ({len(lands)}):\n'); [w('- ' + x) for x in lands[:cap * 2]]
	else: w('Sin guardados de 2020 no se puede mirar. Los automaticos tienen que estar en texto y con frecuencia mensual.')
	who = [re.search(r'\]:\s*(?:.*?\d{4}: )?(.*)$', l)[1] for l in run if 'MDR ART5' in l]
	w('\n### Articulo 5 de la OTAN\n'); w(f'{len(who)} respuestas de miembros.' if who else 'Nadie ataco a un miembro.'); [w('- ' + x) for x in who[:cap]]
	inf = [m for m in (re.search(r'MDR DIAG (?:OK|FALLA) Enfoques: (\w+) paso (\d+) de (\d+)', l) for l in run) if m]
	w('\n### Enfoques viejos que el juego dio por pasados (dia 32)\n')
	if inf:
		low = [f'{m[1]} {m[2]} de {m[3]}' for m in inf if int(m[2]) < 0.87 * int(m[3])]
		w(f'{sum(int(m[2]) for m in inf)} de {sum(int(m[3]) for m in inf)} en {len(inf)} paises.' + (' Faltan (los nombres, en game.log, «no paso»): ' + ', '.join(low) + '.' if low else ''))
	else: w('Sin dato: la partida no llego al dia 32 o no tenia el diagnostico.')
	w('\n## 4. Sucesos registrados\n')
	cnt = collections.Counter(x[1] for x in happen); w(', '.join(f'{k}: {v}' for k, v in cnt.most_common()) or 'ninguno'); w('')
	loud = {'guerra', 'guerra_civil', 'paz', 'capitulacion', 'anexion', 'titere', 'pais_liberado', 'titere_liberado', 'entra_faccion', 'sale_faccion', 'crea_faccion', 'golpe', 'bomba_nuclear', 'cambia_partido', 'frente_frenado', 'estado_devuelto'}
	[w(f'- {d}: {k} {x} {y if y != x else ""}') for d, k, x, y in [h for h in dict.fromkeys(h for h in happen if len(h) == 4) if h[1] in loud][:cap * 4]]
	if world:
		w('\n## 5. El mundo mes a mes\n'); ks = list(next(iter(world.values())))[1:]
		w('| Dia | Paises | PIB mundial | En guerra | ' + ' | '.join(ks) + ' |\n|' + '---|' * (4 + len(ks)))
		for d in dd: w(f'| {d} | {len(photo[d])} | {sum(num(q.get("pib")) or 0 for q in photo[d].values()):.0f} | {sum((num(q.get("enguerra")) or 0) > 0 for q in photo[d].values())} | ' + ' | '.join(world.get(d, {}).get(k, '') for k in ks) + ' |')
	if run:
		every, logged, year, due = calendar(); did = executed(run, every); ev = [x for x in did if x[2] == 'evento']
		w('\n## 6. Eventos, enfoques y decisiones ejecutados\n')
		w(f'{len(ev)} opciones de {len({x[3] for x in ev})} eventos distintos, {sum(x[2] == "focus" for x in did)} enfoques y {sum(x[2] == "decision" for x in did)} decisiones. De los {len(every)} eventos que existen, {len(logged)} dejan registro: los demas (sobre todo noticias) no se pueden ver aca.\n')
		later = set().union(*[v for y, v in year.items() if y > 2020] or [set()]); old = set().union(*[v for y, v in year.items() if y < 2020] or [set()]) - later - set(due) - {'iranian_events.900', 'slovenia.0', 'morocco.401'}
		bad = [x for x in ev if x[3] in old]; w(f'**De otra epoca** (Millennium Dawn los agenda entre 2000 y 2019): {len(bad)}\n'); [w(f'- dia {d}: {c}, `{i}` opcion {o} ({every[i]})') for d, c, _, i, o in bad[:cap]]
		seen = {x[3] for x in ev}; miss = sorted((d, i) for i, d in due.items() if i in logged and i not in seen and d + 5 < played)
		w(f'\n**Tenian que salir y no aparecen** (calendario de agosto a diciembre de 2020; puede ser una condicion que no se cumplio): {len(miss)}\n'); [w(f'- `{i}`, dia {d} ({every.get(i, "no existe")})') for d, i in miss[:cap]]
		rep = [(n, k) for k, n in collections.Counter((x[1], x[2], x[3]) for x in did if x[0] > 0).items() if n > max(6, played / 12)]
		w(f'\n**Repetidos de mas** (el mismo pais, muchas veces: puede ser un bucle): {len(rep)}\n'); [w(f'- {n} veces: {c}, {k} `{i}`') for n, (c, k, i) in sorted(rep, reverse=True)[:cap]]
		first = collections.Counter((x[0], x[1]) for x in ev if x[3].startswith('mdr_')); burst = [(n, k) for k, n in first.items() if n > 4]
		w(f'\n**En cadena** (mas de 4 eventos nuestros el mismo dia en un pais): {len(burst)}\n'); [w(f'- dia {d}, {c}: {n}') for n, (d, c) in sorted(burst, reverse=True)[:cap]]
		w('\nTodos los eventos que salieron:\n'); by = collections.defaultdict(list)
		for d, c, _, i, o in ev: by[i].append(f'{c} dia {d}' + (f' ({o})' if o else ''))
		names = sorted(by, key=lambda i: int(re.search(r'dia (\d+)', by[i][0])[1])); [w(f'- `{i}`: ' + ', '.join(by[i][:6]) + (f' y {len(by[i]) - 6} mas' if len(by[i]) > 6 else '')) for i in names[:cap * 8]]
		if len(names) > cap * 8: w(f'- ... y {len(names) - cap * 8} mas (--todos)')
	if SV:
		S = SV[0]; w('\n## 7. Lo que el juego tiene agendado\n'); w(f'Misiones y decisiones con plazo al {S["date"]} (mirar si alguna es de otra epoca):\n')
		m = collections.defaultdict(list)
		for t, c in S['C'].items():
			if t in S['alive']:
				for n, d in c['missions']:
					if (num(d) or 0) > 1: m[n].append(f'{t} {d}')
		[w(f'- `{n}`: ' + ', '.join(v[:8]) + (f' y {len(v) - 8} mas' if len(v) > 8 else '')) for n, v in sorted(m.items())[:cap * 4]]
		w('\nEventos pendientes:\n'); m = collections.defaultdict(list)
		for t, c in S['C'].items():
			for n, d in c['delayed']: m[n].append(f'{t} en {d} dias')
		[w(f'- `{n}`: ' + ', '.join(v[:5]) + (f' y {len(v) - 5} mas' if len(v) > 5 else '')) for n, v in sorted(m.items())[:cap * 4]]
	w('\n## 8. error.log\n')
	for g in ('Inicio de 2020', 'Historias de paises (bloque de 2020 o MD)', 'Realpolitik', 'Copias de Millennium Dawn en el mod', 'Millennium Dawn', 'Juego base o sin archivo', 'conocidos'):
		if not groups.get(g): continue
		w(f'\n### {g}: {sum(groups[g].values())} lineas, {len(groups[g])} distintas\n')
		for k, n in groups[g].most_common(cap): w(f'- {n} × {sample.get(k, k)}' + (f'  **{k.split("  -> ")[1]}**' if '  -> ' in k else '') + (f' ({when[k]})' if k in when else ''))
		if len(groups[g]) > cap: w(f'- ... y {len(groups[g]) - cap} distintas mas (--todos)')
	t = '\n'.join(R) + '\n'; open(a.out, 'w', encoding='utf-8', newline='\n').write(t)
	print(f'{a.out}: {len(t) // 1024} KB. Controles con falla {nbad}, paises con algo grave {sum(any(z[0] == 3 for z in l) for l in uniq.values())}, errores nuestros {nerr}, estados cambiados {len(lands)}')
if __name__ == '__main__': main()

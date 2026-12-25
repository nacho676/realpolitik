"""Tecnologias y proyectos especiales que la historia de 2000 de Millennium Dawn da y que en agosto de 2020 no corresponden.
No corre solo. make_scenario_2020.py llama a apply(): lo marcado queda dentro de `if = { # Realpolitik: not in the 2020 start`, asi el inicio de
2000 no cambia. Los demas generadores leen las historias con alive(), que saca esos bloques. Motivos y fuentes: revision_2020_tech.md.

REMOVE: pais -> (patrones de tecnologia, proyectos). Al quitar un proyecto se van tambien las tecnologias que lo piden."""
import glob, os, re

MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(os.path.dirname(MOD), 'Millennium-Dawn-2.0.3')
SSBN, SUBS, NUKE = ['missile_submarine_hull_[1-9]'], ['attack_submarine_hull_[1-9]'], ['sp_medium_naval_nuclear_engines']
AIR = ['sp_aircraft_project', 'sp_awacs_project']
REMOVE = {
	# Nobody here builds ballistic missile submarines, and none has nuclear ships
	**{t: (SSBN, []) for t in 'CAN DEN GRE NRY POR SIN SPR'.split()},
	**{t: (SSBN + SUBS, []) for t in ('BEL', 'NZL')},                      # and these never built a submarine (Canada keeps the hull: its four Victoria class boats use it)
	**{t: (SSBN + ['tech_nuclear_power_systems_[1-9]'], NUKE) for t in 'GER ITA JAP SAF'.split()},
	**{t: (['tech_nuclear_power_systems_[1-9]'], NUKE) for t in ('KOR',)},
	'FIN': (SUBS + ['tech_nuclear_power_systems_[1-9]'], NUKE),
	'SIA': (SSBN + SUBS + ['carrier_hull_[1-9]'], []),                                   # HTMS Chakri Naruebet was built in Spain
	'HKG': (SSBN + ['attack_submarine_hull_[1-9]', 'destroyer_hull_[1-9]', 'tech_nuclear_power_systems_[1-9]'], NUKE),
	'PER': (['ICBM.*'], ['sp_nuclear_warhead_program']),                          # no ICBM and no warheads in 2020
	# No aircraft industry of any kind
	**{t: ([], AIR) for t in 'AIA HLS HOU TNZ LUX BOS'.split()},
	**{t: ([], AIR + ['sp_naval_vessel_project', 'sp_missile_project']) for t in ('FAO', 'GRN')},
}
MARK2 = 'if = { # Realpolitik: not in the 2020 start'
WHEN = 'limit = { NOT = { has_start_date > 2020.1.1 } }'


def close_of(t, i):
	d = 1
	while d: d += (t[i] == '{') - (t[i] == '}'); i += 1
	return i - 1


def alive(raw):
	"""The history as the 2020 start runs it. Before removing comments: the block is known by its comment."""
	while MARK2 in raw:
		i = raw.index(MARK2); raw = raw[:i] + raw[close_of(raw, raw.index('{', i) + 1) + 1:]
	return raw


GATE = {}
def gates():
	if not GATE:
		seen = {os.path.basename(f): f for d in (MD, MOD) for f in glob.glob(d + '/common/technologies/*.txt')}
		for f in seen.values():
			t = re.sub('#.*', '', open(f, encoding='utf-8-sig', errors='replace').read())
			for m in re.finditer(r'(?m)^\t(\w+) = \{', t):
				b = t[m.end():close_of(t, m.end())]; a = re.search(r'\ballow = \{', b)
				GATE[m[1]] = set(re.findall(r'sp:(\w+)', b[a.end():close_of(b, a.end())])) if a else set()
	return GATE


def apply(tag, raw):
	if tag not in REMOVE: return raw, []
	assert MARK2 not in raw or tag in ('ERI', 'SUD'), f'{tag}: la copia ya venia cambiada'
	pats, projects = REMOVE[tag]; nl = '\r\n' if '\r\n' in raw else '\n'; t = raw.replace('\r\n', '\n'); gone = []
	bad = lambda x: any(re.fullmatch(p, x) for p in pats) or bool(gates().get(x, set()) & set(projects))
	# projects: one line each
	def proj(m):
		if m[2] not in projects: return m[0]
		gone.append(m[2]); return f'{m[1]}{MARK2}\n{m[1]}\t{WHEN}\n{m[1]}\tcomplete_special_project = sp:{m[2]}\n{m[1]}}}\n'
	t = re.sub(r'(?m)^([ \t]*)complete_special_project = sp:(\w+)[ \t]*(?:#.*)?\n', proj, t)
	# technologies: out of their list, into a conditional one right after it
	i = 0
	while True:
		m = re.compile(r'(?m)^([ \t]*)set_technology\s*=\s*\{').search(t, i)
		if not m: break
		e = close_of(t, m.end()); body = t[m.end():e]; out = []
		if re.match(r'\s*$', t[max(0, m.start() - 1):m.start()]):
			def one(q):
				if not bad(q[1]): return q[0]
				out.append(q[1]); return ''
			body = re.sub(r'(?m)^[ \t]*(\w+)\s*=\s*1[ \t]*(?:#.*)?\n', one, body)
			body = re.sub(r'\b(\w+)\s*=\s*1\b', one, body)
		extra = f'\n{m[1]}{MARK2}\n{m[1]}\t{WHEN}\n{m[1]}\tset_technology = {{ ' + ' '.join(f'{x} = 1' for x in out) + f' }}\n{m[1]}}}' if out else ''
		t = t[:m.end()] + body + '}' + extra + t[e + 1:]; i = m.end() + len(body) + 1 + len(extra); gone += out
	# designs of hulls that are gone
	i = 0
	while True:
		m = re.compile(r'(?m)^([ \t]*)create_equipment_variant\s*=\s*\{').search(t, i)
		if not m: break
		e = close_of(t, m.end()) + 1; blk = t[m.start():e]; ty = re.search(r'\btype\s*=\s*(\w+_hull_\d+)', blk); i = e
		if ty and bad(ty[1]):
			new = f'{m[1]}{MARK2}\n{m[1]}\t{WHEN}\n' + '\n'.join('\t' + l for l in blk.split('\n')) + f'\n{m[1]}}}'
			t = t[:m.start()] + new + t[e:]; i = m.start() + len(new); gone.append('disenio ' + ty[1])
	assert gone, f'{tag}: nada que quitar'
	assert t.count('{') == t.count('}') or raw.count('{') - raw.count('}') == t.count('{') - t.count('}'), tag
	return t.replace('\n', nl), gone

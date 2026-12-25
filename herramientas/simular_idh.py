"""Efectos del Indice de Desarrollo Humano por pais, sin abrir el juego. Solo lee.

    python herramientas/simular_idh.py [GUARDADO_INICIAL [GUARDADO_POSTERIOR]]

Ejecuta el propio common/scripted_effects/mdr_hdi.txt (un interprete chico de las pocas ordenes que usa), con 5 decimales como el juego,
asi que un numero cambiado o una expresion mal formada se ven aca. Se detiene si aparece una orden que no conoce.
1) Primer dia con los datos del guardado inicial. 2) Lo que pasaria con los datos del posterior. 3) Primer dia de 2020 con la tabla real de IDH.
4) Casos: subir y bajar leyes, ir y volver, pais recien nacido. Sin argumentos usa los autoguardados mas viejo y mas nuevo.
"""
import re, sys
from multiprocessing import Pool
from pathlib import Path

MOD = Path(__file__).resolve().parent.parent
SAVES = MOD.parent.parent / 'save games'
FX = ('mdr_hdi_fx_pop', 'mdr_hdi_fx_corr', 'mdr_hdi_fx_drift', 'mdr_hdi_fx_train')
NAMES = ('poblacion', 'corrupcion', 'deriva', 'entrenamiento')
LIMIT = (.031, .1005, .067, .044)


def parse(path):
	tok = re.findall(r'"[^"]*"|[{}=<>]|[^\s{}=<>"]+', re.sub(r'#[^\n]*', '', path.read_text(encoding='utf-8')))
	pos = 0
	def block():
		nonlocal pos
		out = []
		while pos < len(tok) and tok[pos] != '}':
			key, op = tok[pos], tok[pos + 1]
			assert op in '=<>', (key, op)
			pos += 2
			if tok[pos] == '{':
				pos += 1
				val = block()
				assert tok[pos] == '}', 'llave sin cerrar'
			else: val = tok[pos]
			pos += 1
			out.append((key, op, val))
		return out
	res = block()
	assert pos == len(tok), 'llave de mas'
	return dict((k, v) for k, _, v in res)


CODE = parse(MOD / 'common/scripted_effects/mdr_hdi.txt')


class Country:
	def __init__(self, v, ideas=()): self.v, self.t, self.ideas, self.mods = dict(v), {}, set(ideas), set()
	def num(self, x):
		if isinstance(x, list): return self.math(x)
		try: return float(x)
		except ValueError: return self.t.get(x, self.v.get(x, 0.0))
	def math(self, ops):
		r = None
		for k, _, a in ops:
			if k == 'clamp':
				d = {n: self.num(b) for n, _, b in a}
				r = max(d.get('min', r), min(d.get('max', r), r))
				continue
			a = self.num(a)
			if k == 'value': r = a
			elif k == 'add': r += a
			elif k == 'subtract': r -= a
			elif k == 'multiply': r *= a
			elif k == 'divide': r /= a
			else: raise SystemExit(f'operacion desconocida: {k}')
			r = round(r, 5)
		return r
	def test(self, conds):
		for k, _, a in conds:
			if k == 'NOT': ok = not self.test(a)
			elif k == 'has_variable': ok = a in self.v
			elif k == 'has_idea': ok = a in self.ideas
			elif k == 'has_dynamic_modifier': ok = a[0][2] in self.mods
			elif k == 'check_variable':
				n, op, b = a[0]
				x, y = self.num(n), self.num(b)
				ok = x < y if op == '<' else x > y if op == '>' else x == y
			else: raise SystemExit(f'condicion desconocida: {k}')
			if not ok: return False
		return True
	def run(self, code):
		done = True
		for k, _, a in code:
			if k == 'limit': continue
			if k in ('if', 'else_if', 'else'):
				if k == 'if' or not done:
					done = all(self.test(c) for n, _, c in a if n == 'limit')
					if done: self.run(a); done = True
				continue
			if k in CODE: self.run(CODE[k]); continue
			if k == 'add_dynamic_modifier': self.mods.add(a[0][2]); continue
			m = re.fullmatch(r'(set|add_to|subtract_from|multiply|divide|clamp)_(temp_)?variable', k)
			if not m: raise SystemExit(f'orden desconocida: {k}')
			box = self.t if m[2] else self.v
			if m[1] == 'clamp':
				d = {n: b for n, _, b in a}
				box[d['var']] = max(float(d['min']), min(float(d['max']), box.get(d['var'], 0.0)))
				continue
			n, _, b = a[0]
			b, x = self.num(b), box.get(n, 0.0)
			box[n] = round({'set': b, 'add_to': x + b, 'subtract_from': x - b, 'multiply': x * b, 'divide': x / b if b else 0}[m[1]], 5)
	def month(self, n=1):
		for _ in range(n): self.t = {}; self.run(CODE['mdr_hdi_monthly'])
		return self
	def fx(self): return [self.v[k] for k in FX]


KEYS = rb'health_law|education_law|literacy_rate|gdp_per_capita|mdr_hdi_target|mdr_hdi|mdr_hdi_diff|mdr_hdi_lag|mdr_hdi_base|' + '|'.join(FX).encode()


def read(path):
	b = Path(path).read_bytes()
	date = re.search(rb'^date="([\d.]+)', b, re.M)[1].decode()
	own = set(re.findall(rb'^\t\towner="(\w+)"', b, re.M))
	c = b[b.index(b'\ncountries={'):]
	heads = [(m.start(), m[1]) for m in re.finditer(rb'^\t([A-Z][A-Z0-9]{2})=\{\r?$', c, re.M)] + [(len(c), b'')]
	out = {}
	for (s, t), (e, _) in zip(heads, heads[1:]):
		if t in own and t.decode() not in out:
			out[t.decode()] = {k.decode(): float(x) for k, x in re.findall(rb'^\t\t\t(' + KEYS + rb')=(-?[\d.]+)\r?$', c[s:e], re.M)}
	return date, out


def table(name):
	gen = (MOD / 'common/scripted_effects/mdr_hdi_gen.txt').read_text(encoding='utf-8')
	return {t: float(x) for t, x in re.findall(r'country_exists = (\w+) .*?mdr_hdi_target = ([\d.]+)', gen.split(name + ' = {')[1].split('\n}')[0])}


def report(title, C):
	print(f'\n== {title}: {len(C)} paises')
	bad = 0
	for i, n in enumerate(NAMES):
		L = sorted((c.fx()[i], t) for t, c in C.items())
		bad += sum(abs(x) > LIMIT[i] for x, _ in L)
		print(f'  {n:14} promedio {100 * sum(x for x, _ in L) / len(L):+6.2f}%   ' + '  '.join(f'{t} {100 * x:+.2f}%' for x, t in L[:3] + L[-3:]))
	d = [abs(c.v['mdr_hdi_diff']) for c in C.values()]
	print(f'  cambio del IDH: mayor {max(d):.3f}; tramos: ' + ', '.join(f'{n} {sum(a <= c.v["mdr_hdi"] < z for c in C.values())}' for n, a, z in (('bajo', 0, .55), ('medio', .55, .7), ('alto', .7, .8), ('muy alto', .8, 2))))
	print('  fuera de rango:', bad, '| sin modificador:', sum('mdr_hdi_effects' not in c.mods for c in C.values()))
	return bad


INPUT = ('health_law', 'education_law', 'literacy_rate', 'gdp_per_capita')


def main():
	files = sys.argv[1:]
	if not files:
		auto = sorted(SAVES.glob('autosave*.hoi4'), key=lambda p: p.stat().st_mtime)
		files = [auto[0], auto[-1]] if len(auto) > 1 else auto
	with Pool(2) as p: got = p.map(read, files[:2])
	date, A = got[0]
	T = table('mdr_hdi_targets_2020' if tuple(map(int, date.split('.')[:3])) >= (2020, 8, 17) else 'mdr_hdi_targets')
	C = {t: Country({k: v[k] for k in INPUT if k in v} | ({'mdr_hdi_target': T[t]} if t in T else {})).month(3) for t, v in A.items() if v.get('gdp_per_capita')}
	bad = report(f'Primer dia, datos del {date}', C)
	print('  no llegan a su IDH real (un indice topa en 1):', ', '.join(f'{t} {c.v["mdr_hdi"]:.3f}/{T[t]}' for t, c in C.items() if t in T and abs(c.v['mdr_hdi'] - T[t]) > .02) or 'ninguno')
	if len(got) > 1:
		date2, B = got[1]
		y, m = map(int, date.split('.')[:2]); y2, m2 = map(int, date2.split('.')[:2])
		n = max(1, (y2 - y) * 12 + m2 - m)
		D = {t: c for t, c in C.items() if t in B and B[t].get('gdp_per_capita')}
		for t, c in D.items(): c.v.update({k: B[t][k] for k in INPUT if k in B[t]}); c.month(n)
		bad += report(f'Con los datos del {date2} durante {n} meses', D)
		real = [(t, v) for t, v in B.items() if FX[0] in v]
		if real: print('  el guardado ya trae efectos:', len(real), 'paises; fuera de rango:', sum(abs(v.get(k, 0)) > l for _, v in real for k, l in zip(FX, LIMIT)))
		else: print('  el guardado es anterior a los efectos: solo se simula')
	T20 = table('mdr_hdi_targets_2020')
	bad += report('Primer dia de 2020 (tabla de IDH; leyes e ingreso tipicos)', {t: Country({'mdr_hdi_target': x, 'health_law': 3, 'education_law': 3, 'gdp_per_capita': 12}).month(3) for t, x in T20.items()})
	print('\n== Casos (IDH real 0,75, salud 2, educacion 2, 10 mil dolares por habitante)')
	base = {'mdr_hdi_target': .75, 'health_law': 2, 'education_law': 2, 'gdp_per_capita': 10}
	def case(name, months, start=base, settle=1, **new):
		c = Country(start).month(settle)
		c.v.update(new); c.month(months)
		print(f'  {name:46} IDH {c.v["mdr_hdi_base"]:.3f} -> {c.v["mdr_hdi"]:.3f}  ' + '  '.join(f'{n} {100 * x:+.2f}%' for n, x in zip(NAMES, c.fx())))
	case('nada cambia, 24 meses', 24)
	for m in (1, 12, 24): case(f'sube salud a 3 el primer mes, {m} meses', m, health_law=3)
	case('sube educacion a 3, 24 meses', 24, education_law=3)
	case('salud 5 y educacion 4, 60 meses', 60, health_law=5, education_law=4)
	case('recorta salud a 1, 24 meses', 24, health_law=1)
	case('recorta las dos a 1, 60 meses', 60, health_law=1, education_law=1)
	case('PIB por habitante al doble, 60 meses', 60, settle=3, gdp_per_capita=20)  # los 3 primeros meses el PIB todavia se acomoda y no cuenta
	case('recien nacido sin variables, 3 meses', 3, start={'gdp_per_capita': 6})
	c = Country(base).month(3)
	for _ in range(6): c.v['health_law'] = 3; c.month(1); c.v['health_law'] = 2; c.month(1)
	print(f'  {"salud 3 y 2 alternando cada mes, un anio":46} deriva {100 * c.fx()[2]:+.2f}%')
	print('\nRESULTADO:', 'todo en rango' if not bad else f'{bad} valores fuera de rango')


if __name__ == '__main__':
	main()

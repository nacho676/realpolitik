"""Simula la deuda publica (make_debt.py) con los datos de un guardado: en que nivel cae cada pais. Solo lee.

    python herramientas/simular_deuda.py GUARDADO [GUARDADO ...]

Con un guardado del primer mes usa la deuda y la tasa reales del inicio (mdr_real_economy_gen.txt); con uno posterior, lo que tenga el guardado.
Al final prueba casos: crisis con fecha y paises que se endeudan sin limite. Las cuentas son las de mdr_debt.txt; los numeros salen de make_debt.py.
"""
import re, sys
from pathlib import Path
import make_debt as G
MOD = Path(__file__).resolve().parent.parent
GEN = (MOD / 'common/scripted_effects/mdr_real_economy_gen.txt').read_text(encoding='utf-8')
def table(k): return {m[1]: float(m[2]) for m in re.finditer(r'country_exists = (\w+) .*?' + k + r' = ([\d.]+)', GEN)}
RATE, RATIO, GDP = table('mdr_debt_real_rate'), table('mdr_debt_ratio_2000'), table('mdr_gdp_target')
KEY = re.compile(r'^\t([A-Za-z0-9_]+)=\{$')
clamp = lambda x, a, b: max(a, min(b, x))

def read(path):
	"""Variables, ideas, marcas y estabilidad de cada pais con tierra."""
	C, own, sec, cur, fld, date, ideas = {}, set(), None, None, None, None, False
	with open(path, encoding='utf-8', errors='replace') as fh:
		for l in fh:
			if l[0] not in '\t \r\n':
				if date is None and l.startswith('date="'): date = l.split('"')[1]
				m = re.match(r'^([a-z_]+)=\{', l)
				if m: sec, cur, fld = m[1], None, None
				continue
			if sec == 'states' and l.startswith('\t\towner="'): own.add(l.split('"')[1])
			if sec != 'countries': continue
			if l[1:2] != '\t':
				m = KEY.match(l)
				if m: cur = C[m[1]] = dict(v={}, i=set(), f=set(), stab=.5); fld = None
				continue
			if cur is None: continue
			if l[2] != '\t':
				fld, ideas = l[2:].split('=')[0], False
				if fld == 'stability': cur['stab'] = float(l.split('=')[1])
			elif fld == 'politics':
				if l.startswith('\t\t\tideas={'): ideas = True
				elif ideas:
					if l.startswith('\t\t\t}'): ideas = False
					else: cur['i'].update(l.replace('}', '').split()); ideas = '}' not in l
			elif fld == 'variables':
				k, _, x = l.strip().partition('=')
				try: cur['v'][k] = float(x)
				except ValueError: pass
			elif fld == 'flags':
				m = re.match(r'^\t\t\t(\w+)=', l)
				if m: cur['f'].add(m[1])
	return date, {t: c for t, c in C.items() if t in own and c['v'].get('gdp_total', 0) > .02 and 'display_income' in c['v']}

def confidence(t, c, day, ratio, start2020):
	v, I, F = c['v'], c['i'], c['f']; g = v['gdp_total']
	cur = (29 if 'is_usd_issuer' in F else 27 if 'is_jpy_issuer' in F else 19 if F & {'is_gbp_issuer', 'is_chf_issuer'} else 13 if 'euro' in I
		else 11 if 'is_cny_issuer' in F and day > G.key('2009.7.1') else clamp((v.get('currency_strength', 1) - 1) * 23, -14, 5))
	rich = clamp(v['gdp_per_capita'] * .47, 0, 23.5)
	size = 11 if g > 7300 else 7 if g > 1900 else 4 if g > 470 else 1 if g > 93 else 0
	corr = next(((5 - int(x[-2:])) * 2.3 for x in I if x.startswith('corruption_level_')), 0)
	hist = -29 if F & {'recent_financial_collapse', 'mdr_debt_defaulted'} or 'mdr_arg_default_eterno' in I else -23 if I & {'mdr_2020_default', 'mdr_arg_default', 'mdr_pak_defaulter'} else -9 if I & {'mdr_2020_restructuring'} or 'mdr_debt_swapped' in F else 0
	hist += 7 * ('mdr_debt_austerity' in I) - 9 * ('mdr_swift_cut_idea' in I); panic = 0
	for tag, a, b, p in G.rows():
		if tag == t and G.key(a) < day < G.key(b): hist += p; panic += max(-p, 0) * G.PANIC
	parts = (cur, rich, size, clamp((c['stab'] - .5) * 37, -19, 11), corr, hist, clamp((ratio - 1.3) * -11, -37, 0))
	return clamp(17 + sum(parts), 0, 100), panic, parts

def risk(c, conf, ratio, rate):
	"""rate: tasa sin la amenaza mundial ni el recargo del espiritu."""
	v = c['v']; fx = v.get('debt_fx_factor') or 1
	svc = ratio * v['gdp_total'] * .019 * rate * fx / max(v['display_income'], 1e-4)
	w = min(svc, 70) + min(ratio * 25 * (.43 if v['gdp_per_capita'] < 5 else 1), 70)
	return 100 * w / (11 + .9 * conf), svc

def level(r): return sum(r > x for x in G.UP)
def relief(conf, ratio): return clamp((conf - 23) / 61, 0, .93) * clamp((5.3 - ratio) / 2.6, 0, 1)

def judge(t, c, date, day=None, ratio=None):
	v = c['v']; now = G.key('.'.join(date.split('.')[:3])); s20 = 'mdr_2020_gdpc' in v
	first = now < G.key('2000.2.15')
	r0 = RATIO.get(t, 0) / 100 if first and t in RATIO else v.get('debt', 0) / v['gdp_total']
	conf, panic, parts = confidence(t, c, now, r0, s20)
	rate = RATE[t] if first and t in RATE else max(v.get('interest_rate', 0) - v.get('threat_interest_premium', 0), .8) if r0 else 0
	if day or ratio:      # caso de prueba: otra fecha u otra deuda
		conf, p2, parts = confidence(t, c, day or now, ratio or r0, s20)
		rate = max(rate - panic + p2 + 10 * ((ratio or r0) - r0) * (1 - relief(conf, ratio or r0)), .8)
	r, svc = risk(c, conf, ratio or r0, rate)
	return dict(r=r, n=level(r), conf=conf, D=100 * (ratio or r0), rate=rate, svc=svc, parts=' '.join(f'{x:+.0f}' for x in parts))

SHOW = 'USA JAP GER FRA ENG ITA SPR GRE BEL CHI RAJ SOV BRA MEX ARG ECU VEN TUR LEB EGY PAK IND SRI ZAM UKR JAM'.split()
NAMES = 'sana pesada riesgosa CRISIS'.split()
def main():
	for path in sys.argv[1:]:
		date, C = read(path); R = {t: judge(t, c, date) for t, c in C.items()}
		print(f'\n===== {Path(path).name}, {date}: {len(R)} paises')
		for n in (3, 2, 1):
			L = sorted((t for t in R if R[t]['n'] == n), key=lambda t: -R[t]['r']); print(f'{NAMES[n]} ({len(L)}):', ' '.join(f"{t} {R[t]['r']:.0f}" for t in L))
		print(f"sana: {sum(x['n'] == 0 for x in R.values())}\n     nivel    riesgo confianza deuda% tasa intereses/ingresos | moneda ingreso tamano estabilidad corrupcion historia exceso")
		line = lambda t, x, note='': print(f"{t}  {NAMES[x['n']]:9}{x['r']:6.0f} {x['conf']:8.0f} {x['D']:7.0f} {x['rate']:5.1f} {x['svc']:8.0f} | {x['parts']} {note}")
		for t in SHOW:
			if t in R: line(t, R[t])
		print('-- casos')
		s20 = any('mdr_2020_gdpc' in c['v'] for c in C.values())
		cases = [('USA', None, 2), ('USA', None, 3), ('USA', None, 4), ('JAP', None, 2.6), ('JAP', None, 4)] + ([('SRI', '2022.6.1', 1.1), ('UKR', '2022.6.1', .8), ('BRA', None, 1.2), ('TUR', None, .6)] if s20 else
			[('ARG', '2001.12.1', .54), ('TUR', '2001.3.1', .7), ('GRE', '2010.5.1', 1.46), ('LEB', '2020.3.1', 1.7), ('ICE', '2008.11.1', .8), ('NIG', None, .7), ('PAK', None, .8)])
		for t, d, r in cases:
			if t in C: line(t, judge(t, C[t], date, d and G.key(d), r), d or '')
if __name__ == '__main__': main()

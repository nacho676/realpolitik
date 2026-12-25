# Reescribe la lista por pais de notas_2020_espiritus.md a partir de espiritus_2020.py. Correr desde la carpeta del mod despues de editar la tabla.
import re, sys
sys.path.insert(0, 'herramientas')
import espiritus_2020 as S
import glob
loc = {}
for f in glob.glob('../Millennium-Dawn-2.0.3/localisation/spanish/**/*.yml', recursive=True) + glob.glob('localisation/spanish/**/*.yml', recursive=True):
	for m in re.finditer(r'(?m)^\s*([\w.]+):\d*\s*"(.*)"', open(f, encoding='utf-8-sig', errors='replace').read()): loc[m[1]] = re.sub(r'§.|£\w+ ?|\[[^\]]*\]', '', m[2]).split('\\n')[0].strip()
def n(i): return f'{loc[i]} (`{i}`)' if loc.get(i) and '$' not in loc[i] else f'`{i}`'
rows, t = {}, None
for l in S.TABLE.split('\n'):
	l = l.strip()
	if re.fullmatch('[A-Z]{3}|TODOS', l): t = l; rows[t] = []
	elif l and not l.startswith('#'):
		a, why = l.rsplit(' | ', 1)
		if a[0] == '-': rows[t].append(f'- Se quita {n(a[2:])}: {why}.')
		elif a[0] == '+': rows[t].append(f'- Se agrega {n(a[2:])}: {why}.')
		elif a[0] == '!': rows[t].append(f'- `{a[2:]}`: {why}.')
		else: x, y = a.split(' > '); rows[t].append(f'- {n(x)} pasa a `{y}`: {why}.')
out = '\n'.join(f'### {k}\n\n' + '\n'.join(v) + '\n' for k, v in rows.items())
p = 'herramientas/notas_2020_espiritus.md'; s = open(p, encoding='utf-8').read(); a, b = '<!-- lista -->', '<!-- fin lista -->'
open(p, 'w', encoding='utf-8', newline='\n').write(s[:s.index(a) + len(a)] + '\n' + out + s[s.index(b):])
print(sum(map(len, rows.values())), 'cambios en', len(rows) - 1, 'paises')

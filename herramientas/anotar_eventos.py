"""Agrega a cada opcion de nuestros eventos la linea de registro que usa Millennium Dawn, para que game.log diga que evento salio y que se eligio.

    python herramientas/anotar_eventos.py          (se puede repetir: no agrega dos veces)

Correr al final, despues de regenerar cualquier archivo de eventos: los generadores no la escriben. No toca eventos de noticias (los recibe todo
el mundo: serian cientos de lineas), ni los del propio diagnostico, ni copias de Millennium Dawn. Un log no se ve en el juego ni cambia nada.
"""
import glob, os, re
MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def skip(s, i):
	"""Next index, jumping over comments and strings."""
	if s[i] == '#': j = s.find('\n', i); return len(s) if j < 0 else j
	if s[i] == '"':
		j = i + 1
		while s[j] != '"': j += 2 if s[j] == '\\' else 1
		return j + 1
	return i + 1
def close(s, i):
	d = 1
	while d:
		if s[i] == '{': d += 1
		elif s[i] == '}': d -= 1
		i = skip(s, i)
	return i - 1
def blocks(s, a, b, names):
	"""(name, content start, content end) of the blocks directly inside s[a:b]."""
	i = a; rx = re.compile(r'(' + '|'.join(names) + r')\s*=\s*\{')
	while i < b:
		m = rx.match(s, i) if (i == 0 or not (s[i - 1].isalnum() or s[i - 1] == '_')) else None
		if m: e = close(s, m.end()); yield m[1], m.end(), e; i = e + 1
		elif s[i] == '{': i = close(s, i + 1) + 1
		else: i = skip(s, i)
total = 0
for f in sorted(glob.glob(MOD + '/events/mdr_*.txt')):
	if 'diag' in os.path.basename(f): continue
	raw = open(f, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in raw else '\n'; s = raw.replace('\r\n', '\n'); put = []
	for _, a, b in blocks(s, 0, len(s), ['country_event', 'state_event']):
		q = re.search(r'\bid\s*=\s*([\w.]+)', s[a:b])
		if not q or not re.search(r'\boption\s*=|\bimmediate\s*=', s[a:b]): continue
		opt = list(blocks(s, a, b, ['option']))
		for n, (_, x, y) in enumerate(opt):
			if re.search(r'\blog\s*=', s[x:y]): continue
			name = re.search(r'\bname\s*=\s*([\w.]+)', s[x:y]); put.append((x, (name[1] if name and name[1].startswith(q[1]) else f'{q[1]}.{"abcdefgh"[n % 8]}')))
		if not opt:
			for _, x, y in list(blocks(s, a, b, ['immediate']))[:1]:
				if not re.search(r'\blog\s*=', s[x:y]): put.append((x, q[1]))
	for x, name in sorted(put, reverse=True):
		line = s[s.rfind('\n', 0, x) + 1:x]; tab = re.match(r'\t*', line)[0] + '\t'; text = f'log = "[GetDateText]: [This.GetName]: {name} executed"'
		s = s[:x] + ('\n' + tab + text if s[x:x + 1] == '\n' else ' ' + text) + s[x:]
	if put:
		open(f, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl)); total += len(put); print(f'{os.path.basename(f)}: {len(put)}')
print(f'{total} lineas de registro agregadas')
# Regenerating brings back the wide pictures: put the right size again.
import imagenes_eventos
imagenes_eventos.fix()
# English texts written with Spanish quotation marks (« »).
for f in glob.glob(MOD + '/localisation/english/mdr_*.yml'):
	s = open(f, encoding='utf-8-sig', newline='').read()
	if '«' in s or '»' in s: open(f, 'w', encoding='utf-8-sig', newline='').write(s.replace('«', "'").replace('»', "'"))

"""Valida y fusiona las traducciones de lotes/NN/out_KK.json en localisation/spanish/.

Uso: python fusionar.py [--solo-validar] [NN ...]
Rechaza una cadena si cambian las etiquetas ([..], $..$, §x, £icono, \\n, \\", #, @), si queda
vacía o si es igual al inglés. Las rechazadas se listan en lotes/NN/rechazadas.json para rehacerlas.
"""
import re, os, json, glob, shutil, sys, collections
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
MD = os.path.abspath(os.path.join(ROOT, '..', 'Millennium-Dawn-2.0.3', 'localisation'))
LOTES = os.path.join(os.path.dirname(__file__), 'lotes')
args = [a for a in sys.argv[1:] if not a.startswith('--')]
solo_validar = '--solo-validar' in sys.argv
TAG = re.compile(r'\[[^\]]*\]|\$[^$\s]*\$|§.|£\w+|\\n|\\"|@\w+|\d+(?:[.,]\d+)?%?')

def tags(s):
    return collections.Counter(t.replace(',', '.') for t in TAG.findall(s))

def ok(en, es):
    if not es.strip() or es == en: return 'vacía o igual al inglés'
    a, b = tags(en), tags(es)
    if a != b:
        falta = list((a - b).elements())[:3]; sobra = list((b - a).elements())[:3]
        return f'etiquetas distintas (faltan {falta}, sobran {sobra})'
    if es.count('"') != en.count('"') or '\n' in es: return 'comillas o salto de línea real'
    return None

LINE = re.compile(r'^(\s*)([\w.\-@\']+):(\d*)(\s+)"(.*)"(\s*#.*)?$')
carpetas = sorted(args) or sorted(os.listdir(LOTES))
por_archivo = collections.defaultdict(dict)
resumen = []
for c in carpetas:
    d = os.path.join(LOTES, c if len(c) == 2 else f'{int(c):02d}')
    en = {}
    for f in glob.glob(d + '/chunk_*.json'):
        for it in json.load(open(f, encoding='utf-8')): en[it['id']] = it['en']
    buenas, malas = 0, {}
    for f in sorted(glob.glob(d + '/out_*.json')):
        try: out = json.load(open(f, encoding='utf-8'))
        except Exception as e:
            malas[os.path.basename(f)] = f'JSON inválido: {e}'; continue
        for i, es in out.items():
            if i not in en: malas[i] = 'id desconocido'; continue
            r = ok(en[i], es)
            if r: malas[i] = r
            else:
                stem, key = i.split('::', 1); por_archivo[stem][key] = es; buenas += 1
    faltan = [i for i in en if i not in {k for s in por_archivo for k in [f'{s}::{x}' for x in por_archivo[s]]} and i not in malas]
    json.dump({'rechazadas': malas, 'sin_traducir': faltan}, open(d + '/rechazadas.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    resumen.append(f'lote {os.path.basename(d)}: {buenas} buenas, {len(malas)} rechazadas, {len(faltan)} sin traducir de {len(en)}')
print('\n'.join(resumen))
if solo_validar: sys.exit()
for stem, T in por_archivo.items():
    dst = f'{ROOT}/localisation/spanish/{stem}_l_spanish.yml'
    if not os.path.exists(dst): shutil.copy(f'{MD}/spanish/{stem}_l_spanish.yml', dst)
    raw = open(dst, encoding='utf-8-sig').read()
    nl = '\r\n' if '\r\n' in raw else '\n'
    lines = raw.split(nl); n = 0
    for i, l in enumerate(lines):
        m = LINE.match(l)
        if m and m.group(2) in T:
            lines[i] = f'{m.group(1)}{m.group(2)}:{m.group(3)}{m.group(4)}"{T[m.group(2)]}"{m.group(6) or ""}'; n += 1
    open(dst, 'w', encoding='utf-8-sig', newline='').write(nl.join(lines))
    print(f'{stem}: {n}/{len(T)} aplicadas')

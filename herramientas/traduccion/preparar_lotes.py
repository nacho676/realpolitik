"""Reparte las cadenas de MD sin traducir (iguales en español e inglés) en 20 lotes parejos.

Salida: herramientas/traduccion/lotes/NN/chunk_KK.json  (lista de {"id": "archivo::clave", "en": "..."}).
Cada sesión escribe lotes/NN/out_KK.json ({"id": "texto en español"}). Después: fusionar.py.
Los archivos que no son de enfoques van primero, así los lotes 1-4 son eventos, decisiones y paneles.
"""
import re, os, json, glob, shutil, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
MD = os.path.abspath(os.path.join(ROOT, '..', 'Millennium-Dawn-2.0.3', 'localisation'))
OUT = os.path.join(os.path.dirname(__file__), 'lotes')
N = 20
CHUNK = 22000  # caracteres por archivo de trabajo
R = re.compile(r'^\s*([\w.\-@\']+):\d*\s+"(.*)"\s*(#.*)?$')

def load(p):
    o = {}
    if os.path.exists(p):
        for l in open(p, encoding='utf-8-sig'):
            m = R.match(l)
            if m: o[m.group(1)] = m.group(2)
    return o

items = []  # (orden, stem, key, en)
for f in sorted(glob.glob(MD + '/english/*_l_english.yml')):
    stem = os.path.basename(f)[:-len('_l_english.yml')]
    en = load(f)
    es = load(f'{MD}/spanish/{stem}_l_spanish.yml')
    es.update(load(f'{ROOT}/localisation/spanish/{stem}_l_spanish.yml'))
    grp = 1 if '_focus_' in stem else 0
    for k, v in en.items():
        if k in es and es[k] == v and re.search(r'[a-z]{3,} [a-z]{3,}', v):
            items.append((grp, stem, k, v))
items.sort(key=lambda t: (t[0], t[1]))
total = sum(len(t[3]) for t in items)
target = total / N
if os.path.isdir(OUT): shutil.rmtree(OUT)
batches = [[] for _ in range(N)]
acc = 0
for t in items:
    b = min(int(acc / target), N - 1)
    batches[b].append(t)
    acc += len(t[3])
for i, b in enumerate(batches, 1):
    d = os.path.join(OUT, f'{i:02d}'); os.makedirs(d)
    chunks, cur, size = [], [], 0
    for _, stem, k, v in b:
        cur.append({'id': f'{stem}::{k}', 'en': v}); size += len(v)
        if size >= CHUNK: chunks.append(cur); cur, size = [], 0
    if cur: chunks.append(cur)
    for j, c in enumerate(chunks, 1):
        json.dump(c, open(os.path.join(d, f'chunk_{j:02d}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    files = sorted({t[1] for t in b})
    print(f'lote {i:02d}: {len(b)} cadenas, {sum(len(t[3]) for t in b)} car, {len(chunks)} chunks, {files[0]} .. {files[-1]}')
print('total', len(items), total)

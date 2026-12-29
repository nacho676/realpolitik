"""Every date comparison of the mod that is already past on 17 August 2020, and why it is safe in that start.

Run from anywhere: python herramientas/revisar_fechas_2020.py   (writes herramientas/fechas_2020.md)
Read only. A comparison is safe when it cannot run ("date < past day"), when its own limit also closes before the start, when the same limit
asks for a flag that the 2020 start sets, when the same limit only runs in the 2000 start, when it only weighs a choice (AI, focus, technology) or when REVIEWED explains it. The rest is PENDIENTE.
"""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT.parent / 'Millennium-Dawn-2.0.3'
START = (2020, 8, 17)

# Functions the start runs with their "mute" variable, or that set their own flags silently.
MUTED = {'mdr_treaties_historical': 'corre silenciado al empezar', 'mdr_straits_historical': 'corre silenciado al empezar',
         'mdr_disasters_historical': 'corre silenciado al empezar', 'mdr_shocks_historical': 'corre silenciado (mdr_2020_eco_oil)'}
# (file, top-level key or decision, reason). Read one by one.
REVIEWED = {
    'mdr_00_core.txt': {'mdr_weekly_global': 'COVID: ventana cerrada en junio de 2020; el modo dinamico exige NOT mdr_covid_launched y la marca la pone el inicio'},
    'mdr_real_economy.txt': {'mdr_real_economy_lock': 'espera hasta el 13 de septiembre de 2020 en este inicio'},
    'mdr_dsi.txt': {'mdr_dsi_case_try': 'desinformacion: casos conocidos, solo al empezar una campana; la de Estados Unidos de noviembre de 2020 es posterior al inicio'},
    'mdr_partitions.txt': {'*':'reparaciones sin ventana (Chechenia, Kurdistan, maoistas): solo actuan si el mapa las pide; Taliban excluido en este inicio'},
    'mdr_scandals.txt': {'mdr_scandal_monthly': 'azar mensual sin fecha propia (0,7 % por mes)'},
    'mdr_refugees.txt': {'mdr_ref_monthly_world': 'olas nuevas por guerra o hambre: cada pais en crisis tiene su espera (mdr_ref_src_cd)'},
    **{f'mdr_{k}.txt': {f'mdr_{k}_ai_vote': 'peso del voto de la IA', f'mdr_{k}_ai_table': 'solo propone lo que falta; lo anterior a 2020 ya esta en vigor (mdr_orgs_2020)',
        f'mdr_{k}_monthly_world': 'socios, suspensiones e historias viejas ya contados por mdr_orgs_2020', f'mdr_{k}_start': 'fundada por mdr_orgs_2020'} for k in ('bri', 'afu', 'gcc', 'sco', 'ase', 'arl')},
    'mdr_mercosur.txt': {'mdr_mer_ai_vote': 'peso del voto de la IA', 'mdr_mer_ai_table': 'solo propone leyes que faltan; las de antes de 2020 estan en vigor o rechazadas',
                         'mdr_mer_ai_monthly': 'mision a Haiti: marca mdr_mer_haiti_done puesta', 'mdr_mer_monthly_world': 'mate: evento de color sin fecha, 1 % por mes'},
    'mdr_kremlin.txt': {'mdr_kr_monthly': 'marcas mdr_kr_s_* puestas'},
    'mdr_balkans.txt': {'mdr_bal_kosovo_month': 'mdr_kos_talks y mdr_kos_done puestas', 'mdr_bal_montenegro': 'mdr_bal_mnt_done puesta'},
    'mdr_health.txt': {'mdr_pan_start_outbreaks': 'marcas de SARS, gripe A y ebola puestas'},
    'mdr_climate.txt': {'mdr_climate_treaties_world': 'marcas de Kioto y Paris puestas'},
    'mdr_shocks.txt': {'mdr_shocks_from_game': 'excepcion de guerras viejas', 'mdr_shocks_random': 'azar semanal del modo dinamico, sin fecha propia (1 en 750 por clase)'},
    'mdr_ai_elections.txt': {'*': 'tabla de elecciones: da el partido de la fecha, no dispara nada'},
    'mdr_mnc_gen.txt': {'*': 'nacimientos y curva de ganancias: en silencio, y mdr_2020_economy los corre al empezar'},
    'mdr_hdi.txt': {'*': 'calculo, sin suceso'},
    'mdr_debt.txt': {'mdr_debt_confidence': 'puntos de confianza vigentes en cada fecha: no dispara nada'},
    'mdr_gas_events.txt': {'*': 'peso de la IA'},
    'mdr_2020_after_on_actions.txt': {'*': 'entrada del calendario de guerras: solo en la partida que empieza en 2000'},
    **{f: {'*': 'eleccion de 2000 y Al Gore: solo en la partida que empieza en 2000 (mdr_gore_on_actions.txt)'} for f in ('mdr_gore.txt', 'mdr_gore_events.txt', 'mdr_gore_on_actions.txt', 'mdr_diag_gore.txt', 'mdr_diag_gore_on_actions.txt')},
    'mdr_911.txt': {'*': 'ventana cerrada en septiembre de 2001'},
    'mdr_gov_gen.txt': {f'mdr_gov_{k}': 'gobierno de un arbol (gobiernos.py): solo corre desde un enfoque o un evento; la fecha es el piso, no dispara nada'
                        for k in ('pak_imran', 'pak_kayani', 'tai_tsai', 'saf_ramaphosa')},
}
OLD_START = re.compile(r'NOT = \{ (?:mdr_start_2020 = yes|has_start_date > 2020\.1\.1) \}')
PASSIVE = ('ai_will_do', 'ai_chance', 'ai_weight', 'mean_time_to_happen', 'modifier', 'completion_reward')
PASSIVE_DIRS = ('national_focus', 'technologies', 'ai_strategy', 'ai_strategy_plans', 'scripted_triggers', 'scripted_localisation', 'scripted_guis',
                'ideas', 'ai_equipment', 'military_industrial_organization', 'special_projects', 'bookmarks')
TOKEN = re.compile(r'"[^"]*"|#[^\n]*|[{}=<>]|[^\s{}=<>#"]+|\n')


def only_2000(block):
    """True when the limit itself (not a branch of an OR) rules out the 2020 start."""
    return any(block.count('{', 0, m.start()) == block.count('}', 0, m.start()) for m in OLD_START.finditer(block))


def flags_set():
    out = set()
    for f in ('mdr_2020_past_gen.txt', 'mdr_2020_past.txt', 'mdr_scenario_2020.txt', 'mdr_2020_economy.txt', 'mdr_2020_tech.txt'):
        text = (ROOT / 'common/scripted_effects' / f).read_text(encoding='utf-8-sig')
        out |= set(re.findall(r'set_(?:global|country)_flag = (?:\{ flag = )?([\w@]+)', text))
    sports = (ROOT / 'common/scripted_effects/mdr_sports.txt').read_text(encoding='utf-8-sig')
    out |= set(re.findall(r'set_global_flag = (\w+)', sports.split('mdr_sports_mark_2020 = {')[1].split('\n}')[0]))
    # The 2020 start opens every wave of rare earth mines on the first day (mdr_rare_earths_start).
    ree = (ROOT / 'common/scripted_effects/mdr_rare_earths_start.txt').read_text(encoding='utf-8')
    out |= {f'mdr_hree_wave_{n}' for n in re.findall(r'mdr_rare_earths_wave_(\d) = yes', ree.split('mdr_start_2020 = yes')[1].split('\n')[0])}
    return out


def scan(path):
    """Yields (line, op, date, path of keys, block text of the innermost limit/trigger, negated)."""
    text = path.read_text(encoding='utf-8-sig', errors='replace')
    line, stack, prev, toks = 1, [], [], []
    for m in TOKEN.finditer(text):
        t = m[0]
        if t == '\n':
            line += 1
            continue
        if t[0] == '#':
            continue
        if t == '{':
            stack.append((prev[-2] if len(prev) > 1 and prev[-1] == '=' else '', m.end()))
        elif t == '}':
            if stack:
                stack.pop()
        toks = prev[-2:]
        if len(toks) == 2 and toks[1] in '<>' and toks[0] == 'date' and re.match(r'\d{4}\.', t):
            keys = [k for k, _ in stack]
            pos = next((p for k, p in reversed(stack) if k in ('limit', 'trigger', 'visible', 'available', 'activation', 'allowed')), stack[-1][1] if stack else 0)
            depth, i = 1, pos
            while depth and i < len(text):
                depth += {'{': 1, '}': -1}.get(text[i], 0)
                i += 1
            yield line, toks[1], tuple(int(x) for x in t.rstrip('.').split('.')), keys, re.sub(r'#[^\n]*', '', text[pos:i]), keys.count('NOT') % 2 == 1
        prev.append(t)
        if len(prev) > 4:
            prev.pop(0)


def main():
    flags = flags_set()
    rows, count, pending = defaultdict(Counter), Counter(), []
    for d in ('common', 'events'):
        for p in sorted((ROOT / d).rglob('*.txt')):
            rel = p.relative_to(ROOT).as_posix()
            text = p.read_text(encoding='utf-8-sig', errors='replace')
            if not re.search(r'\bdate\s*[<>]', text):
                continue
            md = MD / rel
            copied = Counter(x.strip() for x in md.read_text(encoding='utf-8-sig', errors='replace').splitlines()) if md.exists() else Counter()
            own = text.splitlines()
            for line, op, day, keys, block, neg in scan(p):
                if day > START:
                    count['posterior al inicio (sigue en su fecha)'] += 1
                    continue
                top = next((k for k in keys if k), '')
                why = None
                rev = REVIEWED.get(p.name, {})
                closes = [x for x in re.findall(r'\bdate < ([\d.]+)', block) if tuple(int(v) for v in x.split('.')) <= START]
                asked = re.findall(r'NOT = \{ has_(?:global|country)_flag = ([\w@]+) \}', block)
                if copied[own[line - 1].strip()]:
                    why = 'linea de Millennium Dawn'
                elif (op == '<') != neg and closes and op == '<':
                    why = 'ventana ya cerrada: no corre'
                elif op == '<' and neg is False:
                    why = 'ventana ya cerrada: no corre'
                elif closes:
                    why = 'ventana ya cerrada: no corre'
                elif top in MUTED:
                    why = MUTED[top]
                elif any(f in flags for f in asked):
                    why = 'marca puesta por el inicio de 2020'
                elif any(k in PASSIVE for k in keys):
                    why = 'peso de la IA o de un azar'
                elif len(Path(rel).parts) > 1 and Path(rel).parts[1] in PASSIVE_DIRS:
                    why = 'solo habilita o pesa (' + Path(rel).parts[1] + ')'
                elif top in rev or '*' in rev:
                    why = 'revisado: ' + rev.get(top, rev.get('*', ''))
                elif 'scripted_effects/mdr_2020_' in rel:
                    why = 'archivo propio del inicio de 2020'
                elif 'decisions/' in rel:
                    why = 'decision: habilita un boton, no dispara nada'
                elif only_2000(block):
                    why = 'solo corre en el inicio de 2000'
                if not why:
                    why = 'PENDIENTE'
                    pending.append(f'{rel}:{line} [{top}] date {op} {".".join(map(str, day))}')
                rows[rel][why] += 1
                count[why.split(':')[0] if why.startswith('revisado') else why] += 1
    out = ['# Fechas anteriores al 17 de agosto de 2020', '', 'Generado por `herramientas/revisar_fechas_2020.py`. No editar a mano.', '', '| Motivo | Comparaciones |', '|---|---|']
    out += [f'| {k} | {v} |' for k, v in count.most_common()]
    out += ['', f'**Pendientes: {len(pending)}**', ''] + [f'- `{x}`' for x in pending]
    out += ['', '## Por archivo', '', '| Archivo | Cantidad y motivo |', '|---|---|']
    out += [f'| `{f}` | ' + '; '.join(f'{n} {w}' for w, n in c.most_common()) + ' |' for f, c in sorted(rows.items())]
    (ROOT / 'herramientas/fechas_2020.md').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
    for k, v in count.most_common():
        print(f'{v:6} {k}')
    print('PENDIENTES:', len(pending))
    print('\n'.join(pending[:80]))
    return 1 if pending else 0


if __name__ == '__main__':
    sys.exit(main())

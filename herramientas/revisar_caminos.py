"""Control de los caminos de la IA (reglas de caminos_ia.py), sin abrir el juego. Lee los arboles y eventos ya generados.

    python herramientas/revisar_caminos.py [--base CARPETA] [--pais twn] [--partidas 12]

1. Historico igual que antes: sin las lineas de los caminos, cada peso es el de siempre. Con --base compara ademas con otra copia
   de los arboles (common/national_focus de antes del cambio), enfoque por enfoque y evento por evento.
2. Simula a la IA en los dos inicios: cada 7 dias por punto de costo elige como el juego (tira un numero entre 0 y el peso de cada
   enfoque disponible y toma el mayor) y dice cuantas partidas llegan a cada meta y en que fecha.
3. Cada opcion de la regla deja una marca que alguien lee, y tiene texto en los dos idiomas.
Lo que no se puede saber sin jugar se da por bueno: tesoro en positivo, estabilidad, que no haya guerra y que gane la eleccion el
partido que busca mdr_ai_election_target. Escribe herramientas/informe_caminos.md. Sale con error si algo falla.
"""
import argparse
import datetime
import os
import random
import re
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import caminos_ia as C

ROOT = C.ROOT
TOK = re.compile(r'"[^"\n]*"|[{}]|[<>=]+|[^\s{}<>=#"]+')


def parse(text):
    toks, stack, out = TOK.findall(re.sub(r"#[^\n]*", "", text)), [], []
    i = 0
    while i < len(toks):
        t = toks[i]
        if t == "}":
            out = stack.pop()
            i += 1
        elif i + 1 < len(toks) and toks[i + 1][0] in "<>=":
            if toks[i + 2] == "{":
                new = []
                out.append((t, "=", new))
                stack.append(out)
                out = new
            else:
                out.append((t, toks[i + 1], toks[i + 2]))
            i += 3
        else:
            out.append((t, "", ""))
            i += 1
    return out


def day(s):
    y, m, d = (list(map(int, s.split("."))) + [1, 1])[:3]
    return datetime.date(y, m, d)


class Game:
    """What the AI of one country knows on a given day."""
    def __init__(self, tag, flag, start, done):
        self.tag, self.flag, self.start, self.now = tag, flag, start, start
        self.done, self.given, self.party, self.assumed = set(done), set(), 0, Counter()
        self.slump = SLUMP.get(tag, 0) if start.year == 2000 else 0


# Economy of 1 January 2000 (history of each country). Only what the tree itself gives takes a country out of the slump.
SLUMP = {}
for _t, *_r in C.NAMES.values():
    _h = "".join(p.read_text(encoding="utf-8-sig", errors="replace") for p in (ROOT / "history/countries").glob(f"{_t} - *.txt")).split("2020.8.17")[0]
    SLUMP[_t] = 2 if re.search(r"(?m)^\s*depression\s*$", _h) else 1 if re.search(r"(?m)^\s*recession\s*$", _h) else 0
UNKNOWN_FALSE = {"has_war", "is_in_war", "has_active_mission", "has_war_with", "mdr_twn_china_weak"}


def true(b, g):
    return all(one(x, g) for x in b)


def one(x, g):
    k, op, v = x
    if k in ("AND", "hidden_trigger"):
        return true(v, g)
    if k == "OR":
        return any(one(y, g) for y in v)
    if k == "NOT":
        return not any(one(y, g) for y in v) if len(v) == 1 else not true(v, g)
    if k == "custom_trigger_tooltip":
        return true([y for y in v if y[0] != "tooltip"], g)
    if k == "if":
        lim = next(y[2] for y in v if y[0] == "limit")
        return true([y for y in v if y[0] != "limit"], g) if true(lim, g) else True
    if k == "date":
        return g.now > day(v) if op == ">" else g.now < day(v)
    if k == "always":
        return v == "yes"
    if k == "has_completed_focus":
        return v in g.done
    if k == "mdr_start_2020":
        return (g.start.year == 2020) == (v == "yes")
    if k == "mdr_2020_open_road":
        return g.start.year != 2020
    if k == "mdr_ai_hist_war_blocked":
        return (g.now < datetime.date(2030, 1, 1)) == (v == "yes")
    if k == "is_ai":
        return v == "yes"
    if k == "has_global_flag":
        return v == g.flag
    if k in ("has_country_flag", "has_idea"):
        name = v if isinstance(v, str) else next(y[2] for y in v if y[0] == "flag")
        if name in ("recession", "depression"):
            return g.slump == ("", "recession", "depression").index(name)
        m = re.fullmatch(r"mdr_twn_evt_(\d{4})", name)
        if m:
            return g.start.year == 2020 and int(m[1]) <= 2020 or g.now > day({"2000": "2000.5.19", "2004": "2004.3.19", "2008": "2008.3.22", "2012": "2012.1.14", "2016": "2016.1.16", "2020": "2020.1.11", "2024": "2024.1.13"}[m[1]])
        if name.startswith("PHI_edsa_dos"):
            return g.now > day("2001.1.20") and name.endswith("resolved")
        return name in g.given
    if k == "check_variable":
        n, o, val = v[0]
        if n == "ruling_party":
            return str(g.party) == val if o == "=" else False
        if n in ("treasury", "party_pop_array^2"):
            return o == ">"
        g.assumed[f"{n} {o} {val}"] += 1
        return False
    if k in ("has_stability", "has_war_support"):
        return op == ">"
    if k == "country_exists":
        return True
    if k == "has_government":
        return {"democratic": range(0, 4), "communism": range(4, 10), "fascism": range(10, 12), "neutrality": range(12, 20), "nationalist": range(20, 24)}[v].count(g.party) > 0
    if k in UNKNOWN_FALSE or k.endswith("_weak"):
        return False
    if k == "has_start_date":
        return g.start.year == 2020
    if re.fullmatch(r"[A-Z]{3}|\d+", k) or k in ("controls_state", "owns_state", "mdr_mer_member", "is_in_array", "mdr_vnm_east_sea_open"):
        g.assumed[k] += 1
        return False
    g.assumed[k] += 1
    return False


def focuses(path):
    """{id: dict} of a tree file. `text` keeps the raw block, to compare."""
    t, out = path.read_text(encoding="utf-8-sig").replace("\r\n", "\n"), {}
    for m in re.finditer(r"(?m)^\tfocus = \{", t):
        raw = t[m.start():C.close(t, m.end() - 1) + 1]
        b = parse(raw[raw.index("{") + 1:-1])
        g = lambda k: [v for q, _o, v in b if q == k]
        x = dict(id=g("id")[0], cost=float(g("cost")[0]), pre=[[q[2] for q in v] for v in g("prerequisite")], ex=[q[2] for v in g("mutually_exclusive") for q in v],
                 av=g("available")[0] if g("available") else [], by=g("bypass")[0] if g("bypass") else None, ai=g("ai_will_do")[0], text=raw,
                 gives=set(re.findall(r"set_country_flag = (\w+)|add_ideas = (\w+)", raw) and [a or c for a, c in re.findall(r"set_country_flag = (\w+)|add_ideas = (\w+)", raw)]))
        out[x["id"]] = x
    return out


def weight(ai, g):
    w = 1.0
    for k, _o, v in ai:
        if k == "base":
            w = float(v)
        elif k == "modifier":
            op, num = next((q, float(n)) for q, _x, n in v if q in ("factor", "add"))
            if true([y for y in v if y[0] not in ("factor", "add")], g):
                w = w * num if op == "factor" else w + num
    return w


ELECT = {}


def elections(tag):
    """{(tag, flag or ''): [(date, party)]} read from the generated effect, plus the 2020 table."""
    if not ELECT:
        t = (ROOT / "common/scripted_effects/mdr_ai_elections.txt").read_text(encoding="utf-8")
        for m in re.finditer(r"limit = \{ original_tag = (\w+)(?: has_global_flag = (\w+))? \}((?:\n\t\tif = .*)+)", t):
            ELECT[m[1], m[2] or ""] = [(day(d), n) for d, n in re.findall(r"date > ([\d.]+) \} set_temp_variable = \{ mdr_target_party = (\w+)", m[3])]
        t = (ROOT / "common/scripted_effects/mdr_2020_politics.txt").read_text(encoding="utf-8")
        t = t[t.index("mdr_2020_election_target = {"):]
        for m in re.finditer(r"limit = \{ original_tag = (\w+) \}((?:\n\t\tif = .*)+)", t[:C.close(t, 0)]):
            ELECT[m[1], "2020"] = [(day(d), n) for d, n in re.findall(r"date > ([\d.]+) \} set_temp_variable = \{ mdr_target_party = (\w+)", m[2])]
    return lambda flag, y: ELECT.get((tag, "2020" if y == 2020 else ""), []) , ELECT


def party_on(g):
    """Party in power: the real one by date, and the one of the path from its first election on (events of Taiwan included)."""
    _f, E = elections(g.tag)
    p = START_PARTY[g.tag][g.start.year == 2020]
    rows = [(d, 0, n) for d, n in E.get((g.tag, "2020" if g.start.year == 2020 else ""), [])] + [(d, 1, n) for d, n in E.get((g.tag, g.flag), [])]
    own = [d for d, k, _n in rows if k]
    if g.start.year == 2020 and own:   # nothing changes hands before the first vote after the start
        first = min([d for d, k, _n in rows if not k and d > g.start], default=day("2024.1.1"))
        rows = [(max(d, first) if k else d, k, n) for d, k, n in sorted(rows)]
        own = [max(d, first) for d in own]
    for d, k, n in sorted(rows, key=lambda r: r[:2]):
        if own and not k and d >= min(own):
            continue
        if g.now > d and (d > g.start or g.start.year == 2000) and n != "ruling_party":
            p = int(n)
    if g.tag == "TAI" and g.now < day("2000.5.20"):
        p = 1
    return p


START_PARTY = {"ARG": (3, 6), "MEX": (2, 5), "MON": (4, 4), "PAK": (22, 20), "TAI": (1, 2), "SAF": (5, 5), "VIE": (19, 19), "PHI": (13, 5)}


def play(tag, T, flag, start, done, seed, goals=()):
    """One game until 2034. Returns {focus: date completed}, the choices with weight zero avoided."""
    rng, g, when = random.Random(seed), Game(tag, flag, start, done), {}
    for i in g.done:
        g.given |= T[i]["gives"] if i in T else set()
    left = {i for i in T if i not in g.done}
    end = datetime.date(2034, 1, 1)
    while g.now < end:
        g.party = party_on(g)
        if g.start.year == 2020:
            left -= g.done
        best, top = None, 0
        for i in T:   # in file order, so the same seed gives the same game
            if i not in left:
                continue
            x = T[i]
            if any(e in g.done for e in x["ex"]) or not all(any(p in g.done for p in q) for q in x["pre"]) or not true(x["av"], g):
                continue
            w = weight(x["ai"], g)
            if w > 0:
                r = rng.uniform(0, w)
                if r > top:
                    best, top = i, r
        if best is None:
            g.now += datetime.timedelta(days=7)
            continue
        g.now += datetime.timedelta(days=int(7 * T[best]["cost"]))
        g.done.add(best)
        left.discard(best)
        g.given |= T[best]["gives"]
        g.slump = max(0, g.slump - T[best]["text"].count("increase_economic_growth = yes"))
        when[best] = g.now
        if goals and all(x in g.done for x in goals):
            break
    return when, g


PATHMOD = re.compile(r"[ \t]*modifier = \{ (?:add = \d+|factor = 0) has_global_flag = mdr_path_[^\n]*\n")


def plain(raw):
    """A focus as it was before the paths: without their lines, and without the empty wrapper they may have opened."""
    t = PATHMOD.sub("", raw)
    t = re.sub(r"ai_will_do = \{\n\t+base = ([\d.]+)\n\t+\}", r"ai_will_do = { base = \1 }", t)
    # nombres_bonus.py writes its brake on its own line in both shapes
    return re.sub(r"\s+", " ", t)


def country(c, base_dir, games):
    """Everything about one country: (lines of the report, failures)."""
    rep, bad = [], []
    say = rep.append
    tag, gen, es, _en = C.NAMES[c]
    pre, f = f"mdr_{c}_", ROOT / f"common/national_focus/mdr_{gen}.txt"
    T = focuses(f)
    say(f"\n## {es}\n")
    n = sum("mdr_path_" in x["text"] for x in T.values())
    if base_dir:
        old = focuses(Path(base_dir) / "national_focus" / f.name)
        diff = [i for i in set(T) | set(old) if i not in T or i not in old or plain(T[i]["text"]) != plain(old[i]["text"])]
        say(f"- Histórico contra la copia: {len(T)} enfoques, {n} con peso de camino, **{len(diff)} distintos**. {' '.join(sorted(diff)[:9])}")
        bad += [f"{tag}: el historico cambio en {i}" for i in diff]
    for i, x in T.items():   # without a flag no path line applies
        for y in x["ai"]:
            if y[0] == "modifier" and "mdr_path_" in str(y) and not any(q[0] == "has_global_flag" for q in y[2]):
                bad.append(f"{tag}: linea de camino sin marca en {i}")
    d20 = {i for i in C.start_2020(tag, pre) if i in T}
    ok = set(re.findall(r"complete_national_focus = (\w+)", "".join(p.read_text(encoding="utf-8-sig", errors="replace") for p in (ROOT / "history/countries").glob(f"{tag} - *.txt"))))
    more = True
    while more:   # a past focus only counts once one of each group of parents does
        new = {i for i in d20 - ok if all(set(g) & ok for g in T[i]["pre"])}
        ok |= new
        more = bool(new)
    known = set()
    for start, done in ((datetime.date(2000, 1, 1), set()), (datetime.date(2020, 8, 17), ok & set(T))):
        base = [play(tag, T, "", start, done, s)[0] for s in range(games)]
        for i in {i for b in base for i in b}:
            known.add(i)
        say(f"\n### Inicio de {start.year}\n")
        say(f"- Histórico: {sum(len(b) for b in base) // len(base)} enfoques por partida hasta 2034")
        for p in C.PATHS[c]:
            goals = [pre + i for i in (p["goals"] if start.year == 2000 else p["g20"])]
            if not goals:
                say(f"- {p['es']}: cerrado en 2020, sigue la historia")
                continue
            runs = [play(tag, T, C.flag(c, p), start, done, s, goals) for s in range(games)]
            got = {i: sorted(r[0][i] for r in runs if i in r[0]) for i in goals}
            txt = ", ".join(f"{i[len(pre):]} {len(v)}/{games}" + (f" ({v[len(v) // 2]:%Y-%m})" if v else "") for i, v in got.items())
            least = min(len(v) for v in got.values())
            rivals = {r for r in C.plan(c, PLANF(T), p)[start.year].items() if r[1][0] == "rival"}
            wrong = {i for r in runs for i in r[0] if i in {q for q, _ in rivals}}
            early = {k for k in p["late"]}
            wrong -= {pre + k for k in early}
            say(f"- **{p['es']}**: {'completo' if least == games else 'completo en ' + str(least) + ' de ' + str(games) if least else 'NO LLEGA'}. {txt}")
            need = [k for r in runs for k in r[1].assumed]
            if least < games * 0.75:
                bad.append(f"{tag} {p['key']} {start.year}: llega {least} de {games}")
                if need:
                    say(f"  - condiciones que se dieron por no cumplidas: {dict(Counter(need).most_common(6))}")
            if wrong:
                bad.append(f"{tag} {p['key']} {start.year}: tomo un excluyente {sorted(wrong)}")
    return rep, bad


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--base")
    a.add_argument("--pais")
    a.add_argument("--partidas", type=int, default=12)
    a = a.parse_args()
    rep, bad = ["# Caminos de la IA: control sin abrir el juego", ""], []
    say = lambda s: (print(s), rep.append(s))
    todo = [c for c in C.NAMES if not a.pais or a.pais == c]
    with ProcessPoolExecutor(min(len(todo), max(2, (os.cpu_count() or 4) // 2))) as pool:   # half the machine at most
        for lines, wrong in pool.map(country, todo, [a.base] * len(todo), [a.partidas] * len(todo)):
            for s in lines:
                say(s)
            bad += wrong
    # 3. rules, flags and texts
    rules = (ROOT / "common/game_rules/mdr_ai_paths_rules.txt").read_text(encoding="utf-8")
    acts = (ROOT / "common/on_actions/mdr_ai_paths_on_actions.txt").read_text(encoding="utf-8")
    used = "".join(p.read_text(encoding="utf-8-sig") for p in [*(ROOT / "common/national_focus").glob("mdr_*.txt")])
    for lang in ("spanish", "english"):
        loc = set(re.findall(r"(?m)^ (\S+): \"", (ROOT / f"localisation/{lang}/mdr_ai_paths_l_{lang}.yml").read_text(encoding="utf-8-sig")))
        bad += [f"falta el texto {k} ({lang})" for k in set(re.findall(r'"(MDR_\w+)"', rules)) - loc]
    for c in C.NAMES:
        for p in C.PATHS[c]:
            k = C.flag(c, p)
            if f"option = {p['key']} }}" not in acts or f"set_global_flag = {k} }}" not in acts:
                bad.append(f"{k}: la regla no pone la marca")
            if used.count(f"add = {C.FIRST} has_global_flag = {k}") < 3:
                bad.append(f"{k}: camino vacio")
    bad += [f"marca sin camino: {k}" for k in set(re.findall(r"mdr_path_\w+", used + acts)) - {C.flag(c, p) for c in C.NAMES for p in C.PATHS[c]}]
    say(f"\n**{'Sin fallas' if not bad else str(len(bad)) + ' fallas'}**")
    for b in bad[:25]:
        say("- " + b)
    if not a.pais:
        (ROOT / "herramientas/informe_caminos.md").write_text("\n".join(rep) + "\n", encoding="utf-8", newline="\n")
    sys.exit(bool(bad))


def PLANF(T):
    """The parsed tree in the shape caminos_ia.plan() expects."""
    if not hasattr(PLANF, "memo"):
        PLANF.memo = {}
    if id(T) not in PLANF.memo:
        out = []
        for x in T.values():
            m = re.search(r"\n\t\tavailable = \{", x["text"])
            av = x["text"][m.end():C.close(x["text"], m.end() - 1)] if m else ""
            out.append(dict(id=x["id"], pre=x["pre"], mutex=x["ex"], avail=av.replace("mdr_2020_open_road = yes", ""), ai=C.PATHS and x["text"].split("ai_will_do")[1]))
        PLANF.memo[id(T)] = out
    return PLANF.memo[id(T)]


if __name__ == "__main__":
    main()

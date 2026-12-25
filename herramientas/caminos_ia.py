"""Caminos de la IA de los ocho paises con arbol propio: una regla de partida por pais (historico, alternativos y al azar).

La tabla PATHS es lo unico que hay que tocar. De ella salen:
  - los pesos de los enfoques: herramientas/<pais>_ramas/zz_caminos.py llama tree() al final de cada arbol;
  - las opciones de eventos que decidirian otra cosa: events(), que llama cada make_<pais>.py al terminar;
  - quien gana las elecciones de la IA con ese camino: rows(), que usa make_ai_elections.py;
  - las reglas, las marcas y los textos: `python herramientas/caminos_ia.py` (este archivo).
Cada camino da metas (`goals`): el programa busca los requisitos que faltan hasta la raiz y sin cruzar excluyentes. Con la marca
del camino la IA pone primero esos enfoques y descarta sus excluyentes; sin marca (historico) el peso es el de siempre.
`g20`: metas en el inicio de 2020; sin ellas, en 2020 la IA sigue la historia. Todo va en ai_will_do y ai_chance: a un jugador no
lo toca. Despues de cambiar algo: los make_<pais>.py, make_ai_elections.py, este archivo y revisar_caminos.py.
"""
import glob
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIRST, URGENT = 700, 3700   # weight of a path focus (history goes up to 90); URGENT: it, or something it leads to, has a closing date

NAMES = {  # prefix: tag, generator, names shown in the rule
    "arg": ("ARG", "argentina", "Argentina", "Argentina"), "mex": ("MEX", "mexico", "México", "Mexico"),
    "mon": ("MON", "mongolia", "Mongolia", "Mongolia"), "pak": ("PAK", "pakistan", "Pakistán", "Pakistan"),
    "twn": ("TAI", "taiwan", "Taiwán", "Taiwan"), "saf": ("SAF", "sudafrica", "Sudáfrica", "South Africa"),
    "vnm": ("VIE", "vietnam", "Vietnam", "Vietnam"), "phi": ("PHI", "filipinas", "Filipinas", "Philippines"),
}


def P(key, es, en, des, den, goals, g20="", prefer="", gov=(), events=(), late=None, wait=None, extra=""):
    """prefer: which alternative to take when a goal can be reached in several ways; gov: (date, party) of each election, None keeps
    the party in power; events: "event.option"; late: {exclusive: date} from which the other road is allowed again (the path asks for
    something that may not happen); wait: {focus: condition} the AI does not take it before; extra: only if the world allows it."""
    return dict(key=key, es=es, en=en, des=des, den=den, goals=goals.split(), g20=g20.split(), prefer=prefer.split(), gov=list(gov),
                events=list(events), late=late or {}, wait=wait or {}, extra=extra.split())


exec(compile((ROOT / "herramientas/caminos_ia_tabla.py").read_text(encoding="utf-8"), "caminos_ia_tabla.py", "exec"))


def flag(pfx, p): return f"mdr_path_{pfx}_{p['key']}"


# ---------------------------------------------------------------- which focuses a path needs
def needs(x):
    """(groups of alternatives, focuses that must not be done) of a focus, `available` included."""
    av = x["avail"] or ""
    no = re.findall(r"has_completed_focus = (\S+)", " ".join(re.findall(r"NOT = \{[^{}]*\}", av)))
    av = re.sub(r"NOT = \{[^{}]*\}", "", av)
    groups = [list(g) for g in x["pre"]]
    for m in re.finditer(r"OR = \{((?:\s*has_completed_focus = \S+)+)\s*\}", av):
        groups.append(re.findall(r"has_completed_focus = (\S+)", m.group(1)))
    av = re.sub(r"OR = \{[^{}]*\}", "", av)
    return groups + [[i] for i in re.findall(r"has_completed_focus = (\S+)", av)], no


def solve(F, goals, prefer, done=frozenset(), start=(2000, 1, 1)):
    """Smallest consistent set of focuses that leads to every goal, starting from `done`."""
    by = {x["id"]: x for x in F}
    need = {i: needs(x) for i, x in by.items()}
    against = {i: set(x["mutex"]) for i, x in by.items()}
    for i, (_g, no) in need.items():
        for o in no:
            if o in by:
                against[i].add(o)
                against[o].add(i)
    weight = {i: (0 if "hist_war_blocked" in str(x["ai"]) else 1) for i, x in by.items()}
    taken = {o for i in done if i in by for o in against[i]}
    # a closing date that is already over when the game starts
    taken |= {i for i, x in by.items() if i not in done and any(tuple(map(int, d.split("."))) <= start for d in re.findall(r"(?<!\w)date < ([\d.]+)", x["avail"] or ""))}
    bad = [i for i in goals if i in taken]
    if bad:
        return None, bad
    steps = [0]

    def run(have, ids, forks):
        """Adds `ids` and what they need; the forks (one of several) are tried at the end, going back when a road closes."""
        steps[0] += 1
        ids = list(ids)
        while ids:
            i = ids.pop()
            if i in have or i in done:
                continue
            if i in taken or against[i] & have or steps[0] > 60000:
                return None
            have = have | {i}
            for grp in need[i][0]:
                if len(grp) == 1:
                    ids.append(grp[0])
                else:
                    forks = forks + (tuple(grp),)
        forks = tuple(g for g in forks if not set(g) & (have | done))
        if not forks:
            return have
        grp = forks[0]
        for q in sorted(grp, key=lambda q: (q not in prefer, -weight[q], grp.index(q))):
            r = run(have, [q], forks[1:])
            if r is not None:
                return r
        return None
    got = run(frozenset(), goals, ())
    if got is None:
        return None, [g for g in goals if run(frozenset(), [g], ()) is None] or ["(entre si)"]
    for i in got:   # every requirement is really covered
        assert all(set(g) & (got | done) for g in need[i][0]), (i, need[i][0])
        assert not against[i] & (got | done), (i, against[i] & (got | done))
    return got, []


def start_2020(tag, prefix):
    """Focuses already done or past in the 2020 start (history of the country and enfoques_pasados_2020.py)."""
    import enfoques_pasados_2020 as past
    text = "".join(Path(f).read_text(encoding="utf-8-sig", errors="replace") for f in glob.glob(str(ROOT / f"history/countries/{tag} - *.txt")))
    out = set(re.findall(r"complete_national_focus = ([\w.\-]+)", text))
    return out | {prefix + i for i in (past.PAST.get(tag, "") + " " + past.CHAIN.get(tag, "")).split()}


def deadlines(F, own):
    """Path focuses with a closing date, and everything they need before."""
    by, out = {x["id"]: x for x in F}, set()
    todo = [i for i in own if re.search(r"(?<!\w)date < ", by[i]["avail"] or "")]
    while todo:
        i = todo.pop()
        if i not in out:
            out.add(i)
            todo += [q for g in needs(by[i])[0] for q in g if q in own]
    return out


def plan(pfx, F, p):
    """{focus: (role, urgent)} for each start: role 'own' or 'rival'."""
    tag, _g, _es, _en = NAMES[pfx]
    pre, res = f"mdr_{pfx}_", {}
    for start, goals in ((2000, p["goals"]), (2020, p["g20"])):
        res[start] = {}
        if not goals:
            continue
        done = start_2020(tag, pre) if start == 2020 else set()
        got, bad = solve(F, [pre + i for i in goals], {pre + i for i in p["prefer"]}, frozenset(done), (2020, 8, 17) if start == 2020 else (2000, 1, 1))
        if got is None:
            raise SystemExit(f"caminos_ia: {tag} {p['key']} {start}: no se puede llegar a {bad}")
        hurry = deadlines(F, got)
        by = {x["id"]: x for x in F}
        for i in got:
            res[start][i] = ("own", i in hurry)
            for o in list(by[i]["mutex"]) + [q for q in needs(by[i])[1] if q in by]:
                assert o not in got, (i, o)
                res[start].setdefault(o, ("rival", False))
    return res


def mods_for(pfx, F):
    """{focus: [modifiers]} of every path of a country."""
    out = {}
    for p in PATHS[pfx]:
        fl, r = f"has_global_flag = {flag(pfx, p)}", plan(pfx, F, p)
        late = {f"mdr_{pfx}_{k}": v for k, v in p["late"].items()}
        wait = {f"mdr_{pfx}_{k}": v for k, v in p["wait"].items()}
        for i in sorted(set(r[2000]) | set(r[2020])):
            a, b = r[2000].get(i), r[2020].get(i)
            roles = [(a or b, "")] if a == b or not b or not a else [(a, " NOT = { mdr_start_2020 = yes }"), (b, " mdr_start_2020 = yes")]
            if len(roles) == 1 and roles[0][0][0] == "rival" and not (a and b) and p["g20"]:
                roles = [(roles[0][0], " mdr_start_2020 = yes" if b else " NOT = { mdr_start_2020 = yes }")]
            for (role, hurry), when in roles:
                if role == "own":
                    out.setdefault(i, []).append((f"add = {URGENT if hurry else FIRST}", fl + when))
                    if i in wait:
                        out[i].append((0, f"{fl}{when} {wait[i]}"))
                else:
                    out.setdefault(i, []).append((0, fl + when + (f" date < {late[i]}" if i in late else "")))
        for i in p["extra"]:
            out.setdefault(f"mdr_{pfx}_{i}", []).append((f"add = {FIRST}", fl))
    return out


def tree(g, pfx):
    """Last step of a tree: adds the paths to the weight of each focus. The rest of the focus does not change."""
    if "_tree" in g:   # exclusives declared with mx() are only written down in arbol_comun.finish()
        t = g["_tree"]
        for ids in t["pending"]:
            for a in ids:
                t["BY"][a]["mutex"] = sorted(set(t["BY"][a]["mutex"]) | {t["P"] + b for b in ids if b != a})
    by = {x["id"]: x for x in g["F"]}
    for x in g["F"]:
        for m in x["mutex"]:
            if x["id"] not in by[m]["mutex"]:
                by[m]["mutex"] = sorted(set(by[m]["mutex"]) | {x["id"]})
    for i, mods in mods_for(pfx, g["F"]).items():
        x = by[i]
        base, old = x["ai"] if isinstance(x["ai"], tuple) else (x["ai"], ())
        x["ai"] = (base, tuple(old) + tuple(mods))


# ---------------------------------------------------------------- events
def close(t, i):
    d = 0
    for m in re.compile(r"[{}]").finditer(t, i):
        d += 1 if m[0] == "{" else -1
        if not d:
            return m.start()


LINE = re.compile(r"\n?[ \t]*modifier = \{ (?:add = \d+|factor = 0) has_global_flag = mdr_path_\w+ \}")


def events(pfx=None):
    """Writes in ai_chance which option each path takes. Safe to repeat: it removes its own lines first."""
    want = {}
    for c in NAMES:
        for p in PATHS[c]:
            for e in p["events"]:
                ev, opt = e.rsplit(".", 1)
                want.setdefault(ev, []).append((opt, flag(c, p)))
    for f in sorted((ROOT / "events").glob("mdr_*.txt")):
        t = f.read_text(encoding="utf-8-sig")
        if not any(f"id = {ev}\n" in t for ev in want) and "mdr_path_" not in t:
            continue
        new = LINE.sub("", t)
        for ev, rows in want.items():
            m = re.search(rf"(?m)^\tid = {re.escape(ev)}$", new)
            if not m:
                continue
            a = new.rfind("country_event = {", 0, m.start())
            b = close(new, a)
            body, found = new[a:b], set()
            for o in reversed(list(re.finditer(r"(?m)^\toption = \{", body))):
                e = close(body, o.end() - 1)
                opt = body[o.start():e]
                name = re.search(r"name = \S+\.(\w+)", opt)[1]
                c = re.search(r"ai_chance = \{", opt)
                assert c, (ev, name, "sin ai_chance")
                q = close(opt, c.end() - 1)
                add = "".join(f" modifier = {{ {'add = 900' if name == k else 'factor = 0'} has_global_flag = {fl} }}" for k, fl in rows)
                found |= {name}
                if "\n" in opt[c.end():q]:   # one per line, like the rest of the block
                    add = "".join("\n\t\t\tmodifier" + s for s in add.split(" modifier")[1:]) + "\n\t\t"
                    opt = opt[:q].rstrip() + add + opt[q:]
                else:
                    opt = opt[:q].rstrip() + add + " " + opt[q:]
                body = body[:o.start()] + opt + body[e:]
            assert {k for k, _ in rows} <= found, (ev, rows, found)
            new = new[:a] + body + new[b:]
        assert new.count("{") == new.count("}"), f
        if new != t:
            f.write_text(new, encoding="utf-8", newline="\n")
            print("  opciones de eventos por camino:", f.name)


# ---------------------------------------------------------------- elections (make_ai_elections.py)
def rows():
    """Lines for mdr_ai_election_target and triggers for mdr_ai_election_listed."""
    eff, trig = [], []
    for c, (tag, *_r) in NAMES.items():
        for p in PATHS[c]:
            if not p["gov"]:
                continue
            lim = f"original_tag = {tag} has_global_flag = {flag(c, p)}"
            trig.append(f"\t\tAND = {{ {lim} }}")
            eff.append(f"\tif = {{\n\t\tlimit = {{ {lim} }}")
            eff += [f"\t\tif = {{ limit = {{ date > {d} }} set_temp_variable = {{ mdr_target_party = {'ruling_party' if n is None else n} }} }}" for d, n in p["gov"]]   # before the first date, history
            eff.append("\t}")
    return eff, trig


# ---------------------------------------------------------------- rules, flags and texts
HIST = {
    "es": ("Histórico", "La IA sigue la historia real mientras la conoce. Es lo que hace siempre."),
    "en": ("Historical", "The AI follows real history for as long as it knows it. This is what it has always done."),
}
RAND = {
    "es": ("Al azar", "Un sorteo al empezar la partida decide entre la historia y los demás caminos. Nadie te avisa cuál salió."),
    "en": ("Random", "A draw at the start of the game decides between history and the other paths. Nobody tells you which one came up."),
}
NOTE = {
    "es": ("§YInicio de 2020:§! ese camino ya se cerró y la IA sigue la historia.", "§YInicio de 2020:§! la IA toma lo que queda por delante de este camino."),
    "en": ("§Y2020 start:§! this road is already closed and the AI follows history.", "§Y2020 start:§! the AI takes what is still ahead on this road."),
}


def write():
    head = "# Generated by herramientas/caminos_ia.py (table in caminos_ia_tabla.py). Do not edit by hand."
    rule = [head, "# Which path the AI follows in each country with its own focus tree. A player is never limited by these rules.", ""]
    act = [head, "# The rule only leaves a global flag, read by ai_will_do, ai_chance and the AI elections. No flag means history.",
           "on_actions = {", "\ton_startup = {", "\t\teffect = {", "\t\t\trandom_country = {"]
    loc = {"es": ["l_spanish:", ' MDR_RULES_PATHS: "Realpolitik: caminos de la IA"'], "en": ["l_english:", ' MDR_RULES_PATHS: "Realpolitik: AI paths"']}
    for k, h, r in (("es", HIST, RAND), ("en", HIST, RAND)):
        loc[k] += [f' MDR_PATH_HISTORICAL: "{h[k][0]}"', f' MDR_PATH_HISTORICAL_DESC: "{h[k][1]}"', f' MDR_PATH_RANDOM: "{r[k][0]}"', f' MDR_PATH_RANDOM_DESC: "{r[k][1]}"']
    for c, (tag, _g, nes, nen) in NAMES.items():
        r, up = f"mdr_rule_path_{c}", f"MDR_PATH_{c.upper()}"
        loc["es"].append(f' {up}: "@{tag} {nes}"')
        loc["en"].append(f' {up}: "@{tag} {nen}"')
        rule += [f"{r} = {{", f'\tname = "{up}"', '\tgroup = "MDR_RULES_PATHS"', "", "\tdefault = {", "\t\tname = historical", '\t\ttext = "MDR_PATH_HISTORICAL"', '\t\tdesc = "MDR_PATH_HISTORICAL_DESC"', "\t}"]
        for p in PATHS[c]:
            k = f"{up}_{p['key'].upper()}"
            rule += ["\toption = {", f"\t\tname = {p['key']}", f'\t\ttext = "{k}"', f'\t\tdesc = "{k}_DESC"', "\t\tallow_achievements = yes", "\t}"]
            for lang, name, desc in (("es", p["es"], p["des"]), ("en", p["en"], p["den"])):
                assert '"' not in name + desc, k
                loc[lang] += [f' {k}: "{name}"', f' {k}_DESC: "{desc}\\n\\n{NOTE[lang][bool(p["g20"])]}"']
        rule += ["\toption = {", "\t\tname = random", '\t\ttext = "MDR_PATH_RANDOM"', '\t\tdesc = "MDR_PATH_RANDOM_DESC"', "\t\tallow_achievements = yes", "\t}", "}", ""]
        for p in PATHS[c]:
            when = "" if p["g20"] else " NOT = { mdr_start_2020 = yes }"
            act.append(f"\t\t\t\tif = {{ limit = {{ has_game_rule = {{ rule = {r} option = {p['key']} }}{when} }} set_global_flag = {flag(c, p)} }}")
        for start, ps in ((" NOT = { mdr_start_2020 = yes }", PATHS[c]), (" mdr_start_2020 = yes", [p for p in PATHS[c] if p["g20"]])):
            if ps:
                draw = " ".join(f"{61 // len(ps)} = {{ set_global_flag = {flag(c, p)} }}" for p in ps)
                act.append(f"\t\t\t\tif = {{ limit = {{ has_game_rule = {{ rule = {r} option = random }}{start} }} random_list = {{ 29 = {{ }} {draw} }} }}")
        for p in PATHS[c]:
            act.append(f"\t\t\t\tif = {{ limit = {{ has_global_flag = {flag(c, p)} }} log = \"[GetDateText]: MDR CAMINO {tag} {p['key']}\" }}")
    act += ["\t\t\t}", "\t\t}", "\t}", "}", ""]
    out = {"common/game_rules/mdr_ai_paths_rules.txt": ("\n".join(rule), "utf-8"), "common/on_actions/mdr_ai_paths_on_actions.txt": ("\n".join(act), "utf-8")}
    for k, lang in (("es", "spanish"), ("en", "english")):
        out[f"localisation/{lang}/mdr_ai_paths_l_{lang}.yml"] = ("\n".join(loc[k]) + "\n", "utf-8-sig")
    for f, (t, enc) in out.items():
        assert t.count("{") == t.count("}"), f
        (ROOT / f).write_text(t, encoding=enc, newline="\n")
        assert (ROOT / f).read_text(encoding=enc) == t, f
        print("escrito", f)


if __name__ == "__main__":
    write()
    events()

"""Cadenas de los enfoques pasados de 2020. Un enfoque solo se saltea si sus requisitos previos ya estan hechos o pasados y si su rama se ve.

La usa make_diag_guerras.py (que tendria que haber pasado y que no). Sola, muestra por pais lo que quedo lejos y el camino mas corto de padres que
habria que sumar a CHAIN de enfoques_pasados_2020.py (mirarlos uno por uno antes: algunos no ocurrieron):
    python herramientas/cadenas_2020.py [PAIS]
"""
import glob
import re
import sys

import enfoques_pasados_2020 as E

START = (2020, 8, 17)


def close(t, i):
    d = 1
    for m in re.compile(r"[{}]").finditer(t, i):
        d += 1 if m[0] == "{" else -1
        if not d:
            return m.start()


def block(b, key):
    m = re.search(rf"\b{key}\s*=\s*\{{", b)
    return b[m.end():close(b, m.end())] if m else None


def trees():
    out = {}
    for p in glob.glob("common/national_focus/*.txt"):
        t = re.sub(r"#.*", "", open(p, encoding="utf-8-sig", errors="replace").read())
        for m in re.finditer(r"\b(?:shared_|joint_)?focus\s*=\s*\{", t):
            if "\n" not in t[m.end():m.end() + 6]:
                continue
            b = t[m.end():close(t, m.end())]
            q = re.search(r"\bid\s*=\s*([\w.\-]+)", b)
            if q:
                ids = lambda key: [re.findall(r"focus\s*=\s*([\w.\-]+)", x) for x in re.findall(rf"{key}\s*=\s*\{{([^}}]*)\}}", b)]
                out[q[1]] = dict(pre=[g for g in ids("prerequisite") if g], ex={x for g in ids("mutually_exclusive") for x in g}, branch=block(b, "allow_branch"))
    for i, f in list(out.items()):
        for e in f["ex"]:
            if e in out:
                out[e]["ex"].add(i)
    return out


F = trees()
PAST = {}
for _i, _l in E.by_focus(set(F)).items():
    for _t in _l:
        PAST.setdefault(_t, set()).add(_i)


def done(t):
    """Enfoques que la historia de 2020 da por hechos."""
    return {x for p in glob.glob(f"history/countries/{t} - *.txt") for x in re.findall(r"complete_national_focus = ([\w.\-]+)", open(p, encoding="utf-8-sig", errors="replace").read())}


def shown(i):
    """False si la rama no se ve seguro o depende de algo que no se sabe sin jugar (una marca)."""
    b = F[i]["branch"]
    if b is None:
        return True
    if "has_country_flag" in b or "has_global_flag" in b or "has_completed_focus" in b:
        return False
    for sign, d in re.findall(r"\bdate\s*([<>])\s*([\d.]+)", b):
        d = tuple(map(int, d.split(".")))
        if (START < d) != (sign == "<"):
            return False
    return True


def status(t):
    """(tienen que pasar, esperan a un padre pendiente, en una rama oculta) entre los pasados del pais."""
    past, ok = PAST[t], done(t)
    grow = True
    while grow:
        new = {i for i in past - ok if all(set(g) & ok for g in F[i]["pre"])}
        ok |= new
        grow = bool(new)
    hid, grow = {i for i in past | ok if i in F and not shown(i)}, True
    while grow:
        new = {i for i in past - hid if any(all(x in hid for x in g) for g in F[i]["pre"])}
        hid |= new
        grow = bool(new)
    return sorted((past & ok) - hid), sorted(past - ok), sorted((past & ok) & hid)


def parents(t):
    """Camino mas corto de padres para lo que quedo lejos, sin cruzar excluyentes."""
    ok, past, add = done(t), PAST[t], set()

    def cost(i, stack):
        need = set()
        for g in F[i]["pre"]:
            if set(g) & (ok | need):
                continue
            best = None
            for x in g:
                if x not in F or x in stack or F[x]["ex"] & (ok | past | add | need):
                    continue
                c = cost(x, stack | {x})
                if c is None:
                    continue
                c |= set() if x in past else {x}
                if best is None or len(c) < len(best):
                    best = c
            if best is None:
                return None
            need |= best
        return need
    for i in status(t)[1]:
        add |= cost(i, {i}) or set()
    return sorted(add)


if __name__ == "__main__":
    for t in sys.argv[1:] or sorted(PAST):
        go, far, hid = status(t)
        if far or hid:
            print(f"{t}: {len(go)} pasan, {len(far)} lejos, {len(hid)} en ramas ocultas\n    lejos: {' '.join(far)}\n    padres que faltan: {' '.join(parents(t))}")

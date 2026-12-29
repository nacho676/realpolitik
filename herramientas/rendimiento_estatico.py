"""Analisis de carga sin abrir el juego: que corre cada dia, semana y mes, que ventanas se miran estando cerradas, y que texturas y textos pesan mas.

Cuenta instrucciones, no tiempo: sirve para ordenar sospechosos. El tiempo real lo mide el diagnostico de rendimiento (make_diag_rendimiento.py).
Las vueltas se multiplican por un tamano tipico (225 paises, 1280 estados, 6 estados por pais) y lo que solo corre para un pais o un jugador pesa 1/225.
Uso: python herramientas/rendimiento_estatico.py      (escribe herramientas/informe_rendimiento_estatico.md; solo lectura para lo demas)
"""
import collections, glob, os, re, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT.parent / "Millennium-Dawn-2.0.3"
COUNTRIES = 225
LOOPS = {"every_country": 225, "every_other_country": 225, "every_possible_country": 300, "random_country": 225, "random_other_country": 225, "any_country": 110, "any_other_country": 110, "all_country": 110,
         "every_state": 1280, "random_state": 1280, "any_state": 600, "every_owned_state": 6, "random_owned_state": 6, "any_owned_state": 3, "every_controlled_state": 6, "random_controlled_state": 6,
         "any_controlled_state": 3, "every_core_state": 6, "every_owned_controlled_state": 6, "random_owned_controlled_state": 6, "any_owned_controlled_state": 3, "every_neighbor_country": 5, "random_neighbor_country": 5,
         "any_neighbor_country": 3, "every_neighbor_state": 5, "for_each_scope_loop": 12, "for_each_loop": 12, "for_loop_effect": 12, "while_loop_effect": 12, "any_of_scopes": 6, "all_of_scopes": 6,
         "every_enemy_country": 2, "any_enemy_country": 1, "every_army_leader": 8, "every_unit_leader": 10, "every_character": 20, "every_faction_member": 4, "every_subject_country": 1}
FIRES = {"country_event", "news_event", "state_event", "annex_country", "declare_war_on", "white_peace", "create_wargoal", "start_civil_war", "transfer_state", "set_state_owner", "create_unit", "add_tech_bonus", "puppet",
         "create_faction", "add_ideas", "create_ship", "transfer_state_to", "leave_faction", "dismantle_faction", "remove_building", "create_corps_commander", "create_field_marshal"}


def tokens(path):
    s = re.sub(r"#[^\n]*", "", Path(path).read_text(encoding="utf-8-sig", errors="replace"))
    return re.findall(r'"[^"]*"|[{}]|[<>=]+|[^\s{}=<>"]+', s)


def parse(t):
    """Arbol de (clave, valor): valor es texto, None o una lista."""
    root = []; stack = [root]; i = 0; n = len(t)
    while i < n:
        k = t[i]
        if k == "}":
            if len(stack) > 1: stack.pop()
            i += 1; continue
        if k == "{": new = []; stack[-1].append(("", new)); stack.append(new); i += 1; continue
        if i + 1 < n and t[i + 1][0] in "=<>":
            if i + 2 < n and t[i + 2] == "{": new = []; stack[-1].append((k, new)); stack.append(new); i += 3; continue
            stack[-1].append((k, t[i + 2] if i + 2 < n else None)); i += 3; continue
        stack[-1].append((k, None)); i += 1
    return root


def merged(folder):
    """Archivos como los ve el juego: los nuestros pisan a los de MD con el mismo nombre. {nombre: (ruta, nuestro)}"""
    out = {}
    for base, ours in ((MD, False), (ROOT, True)):
        for p in sorted(glob.glob(str(base / folder / "*.txt"))): out[os.path.basename(p)] = (p, ours)
    return out


class Script:
    def __init__(self, floor=False):
        """floor: piso, cuenta las condiciones pero no lo que hay dentro de un `if` (sin eso es un techo: suma ramas que casi nunca corren)."""
        self.floor = floor; self.eff, self.own, self.memo, self.fire_memo = {}, {}, {}, {}
        for folder in ("common/scripted_triggers", "common/scripted_effects"):
            for name, (p, ours) in merged(folder).items():
                for k, v in parse(tokens(p)):
                    if isinstance(v, list): self.eff[k] = v; self.own[k] = ours and name.startswith("mdr_")
        self.effects = {k for _, (p, _) in merged("common/scripted_effects").items() for k, v in parse(tokens(p)) if isinstance(v, list)}

    def share(self, lim):
        """Fraccion de los paises (o de las veces) en que se cumple una condicion obvia."""
        r = 1.0
        for k, v in lim:
            if k in ("tag", "original_tag") or (k == "is_ai" and v == "no"): r = min(r, 1 / COUNTRIES)
            elif k in ("mdr_diag_on", "mdr_start_2020", "is_debug") and v == "yes": r = 0.0
            elif k == "NOT" and isinstance(v, list) and any(a == "has_global_flag" for a, _ in v):  # una vez por partida, o una vez por vuelta para todo el mundo
                r = min(r, 0 if any(re.search(r"(_init|_added|_started|_done|_start)$", str(b)) and str(b) != "on_weekly_global_done" for a, b in v if a == "has_global_flag") else 1 / COUNTRIES)
            elif k == "NOT" and isinstance(v, list) and any(a == "has_variable" for a, _ in v): r = min(r, 0.01)
            elif k == "check_variable" and isinstance(v, list) and any(a == "mdr_week_cd" for a, _ in v): r = min(r, 1 / 7)
            elif k == "NOT" and isinstance(v, list) and any(a == "has_country_flag" and str(b).endswith(("_init", "_done", "_migrated")) for a, b in v): r = min(r, 0.01)
            elif k == "OR" and isinstance(v, list) and v and all(a in ("tag", "original_tag") for a, _ in v): r = min(r, len(v) / COUNTRIES)
        return r

    def block(self, b, depth=0):
        n = 0.0
        for k, v in b:
            if isinstance(v, list):
                if k in ("if", "else_if", "else"):
                    lim = next((x for a, x in v if a == "limit" and isinstance(x, list)), [])
                    n += 1 + self.block(lim, depth) + (0 if self.floor and lim else self.share(lim)) * self.block([(a, x) for a, x in v if a != "limit"], depth)
                elif k == "random": n += 1 + float(next((x for a, x in v if a == "chance" and re.match(r"^[0-9.]+$", str(x))), 50)) / 100 * self.block(v, depth)
                elif k == "random_list": n += 1 + self.block(v, depth) / max(len(v), 1)
                else: n += 1 + LOOPS.get(k, 1) * self.block(v, depth)
            else:
                n += 1
                if v in ("yes", "no") and k in self.eff: n += self.cost(k, depth + 1)
        return n

    def cost(self, name, depth=0):
        if name in self.memo: return self.memo[name]
        if depth > 25: return 0
        self.memo[name] = 0  # corta las llamadas en circulo
        self.memo[name] = self.block(self.eff[name], depth); return self.memo[name]

    def fires(self, name):
        """True si el efecto puede abrir eventos, mover fronteras o repartir cosas: no se repite muchas veces."""
        if name in self.fire_memo: return self.fire_memo[name]
        self.fire_memo[name] = False
        def walk(b): return any(k in FIRES or (isinstance(v, list) and walk(v)) or (v == "yes" and k in self.effects and self.fires(k)) for k, v in b)
        self.fire_memo[name] = walk(self.eff[name]); return self.fire_memo[name]

    def calls(self, b, share=1.0, out=None, into=("mdr_week_tick", "mdr_country_weekly", "mdr_cad_daily", "mdr_cad_weekly", "mdr_cad_monthly")):
        """Efectos llamados desde un gancho, con la fraccion de paises que los corre."""
        out = collections.Counter() if out is None else out
        for k, v in b:
            if isinstance(v, list):
                if k in ("if", "else_if", "else"):
                    lim = next((x for a, x in v if a == "limit" and isinstance(x, list)), [])
                    self.calls([(a, x) for a, x in v if a != "limit"], share * self.share(lim), out, into)
                elif k != "limit": self.calls(v, share * LOOPS.get(k, 1), out, into)
            elif v == "yes" and k in self.effects:
                if k in into: self.calls(self.eff[k], share, out, into)
                else: out[k] += share
        return out


def hooks():
    """[(archivo, nuestro, gancho, cuerpo)] de todos los on_actions recurrentes."""
    out = []
    for name, (p, ours) in merged("common/on_actions").items():
        for k, v in parse(tokens(p)):
            if k == "on_actions" and isinstance(v, list):
                for h, body in v:
                    if re.match(r"on_(daily|weekly|monthly)(_|$)", h) and isinstance(body, list):
                        for a, x in body:
                            if a == "effect" and isinstance(x, list): out.append((name, ours, h, x))
    return out


def dds(p):
    with open(p, "rb") as f: h = f.read(128)
    if h[:4] != b"DDS " or len(h) < 128: return None
    H, W = struct.unpack("<II", h[12:20]); return W, H, h[84:88].strip(b"\0").decode("latin1") or "sin comprimir"


def main():
    s = Script(); low = Script(True); out = ["# Analisis de carga sin abrir el juego", "", "Generado por `herramientas/rendimiento_estatico.py`. Son instrucciones aproximadas, no tiempo. **Piso:** solo lo que corre siempre. **Techo:** suma tambien las ramas raras (noticias, castigos, ventas), asi que exagera; lo real esta en el medio y lo dice el diagnostico de rendimiento.", ""]
    # 1. on_actions
    per = {"on_daily": 1, "on_weekly": 7, "on_monthly": 30.4}; rows = collections.Counter(); base = collections.Counter(); where = {}; tot = collections.Counter()
    for name, ours, h, body in hooks():
        cad = next(c for c in per if h.startswith(c)); n = COUNTRIES if h == cad else 1
        ismd = not (ours and name.startswith("mdr_"))
        cs = s.calls(body)
        for e, sh in cs.items():
            c = s.cost(e) * sh * n / per[cad]; rows[(e, cad)] += c; base[(e, cad)] += low.cost(e) * sh * n / per[cad]; where[(e, cad)] = ("nuestro" if s.own.get(e) else "MD", name)
        tot[("MD" if ismd else "nuestro", cad)] += s.block(body) * n / per[cad]
    out += ["## Que corre solo", "", "Instrucciones del mundo entero por dia de juego (lo semanal dividido 7, lo mensual dividido 30). Nuestra pasada semanal cuelga del gancho diario (un septimo de los paises cada dia): figura en Diario.", "", "| Quien | Diario | Semanal | Mensual |", "|---|---|---|---|"]
    for w in ("nuestro", "MD"): out.append("| %s | %s |" % (w, " | ".join(f"{max(tot[(w, c)], 0):,.0f}" for c in per)))
    for title, own in (("Nuestros sistemas", "nuestro"), ("De MD, para comparar", "MD")):
        out += ["", f"### {title}", "", "| Efecto | Cuando | Piso | Techo | Archivo del gancho |", "|---|---|---|---|---|"]
        n = 0
        for (e, c), v in rows.most_common():
            if where[(e, c)][0] != own or v < 1: continue
            out.append(f"| `{e}` | {c[3:]} | {base[(e, c)]:,.0f} | {v:,.0f} | {where[(e, c)][1]} |"); n += 1
            if n >= (45 if own == "nuestro" else 15): break
    # 2. ventanas
    gui = []; mdgui = set(os.path.basename(x) for x in glob.glob(str(MD / "common/scripted_guis/*.txt")))
    def size(b): return sum(1 + (size(v) if isinstance(v, list) else 0) for _, v in b)
    for p in sorted(glob.glob(str(ROOT / "common/scripted_guis/*.txt"))):
        for k, v in parse(tokens(p)):
            if k != "scripted_gui": continue
            for n, b in v:
                if not isinstance(b, list): continue
                d = dict(b); ai = d.get("ai_enabled")
                gui.append((os.path.basename(p), n, os.path.basename(p) in mdgui, d.get("context_type"), size(d["visible"]) if isinstance(d.get("visible"), list) else 0, ai is None, isinstance(ai, list) and ("always", "no") in ai,
                            size(d.get("properties") or []) + size(d.get("triggers") or []), d.get("dirty")))
    mine = [g for g in gui if not g[2]]
    out += ["", "## Ventanas", "", f"{len(gui)} ventanas con script en el mod, {len(mine)} propias. Cerrada, una ventana solo evalua su `visible`; las que siguen abiertas siempre y no tienen `dirty` se redibujan solas.", "",
            f"**Sin `ai_enabled = {{ always = no }}`: {sum(g[5] for g in mine)} propias.** MD lo pide en toda ventana solo para el jugador: si falta, la IA de cada pais puede revisarla. Por archivo:", ""]
    c = collections.Counter(g[0] for g in mine if g[5]); out += [f"- `{k}`: {v}" for k, v in c.most_common()]
    out += ["", "Siempre a la vista o sin `visible`:", ""] + [f"- `{g[1]}` ({g[0]}), {g[7]} condiciones, dirty: {g[8] or 'no tiene'}" for g in mine if g[4] <= 1]
    # 3. IA, decisiones, enfoques
    def entries(folder, ours):
        n = m = 0
        for name, (p, o) in merged(folder).items():
            if o != ours: continue
            t = parse(tokens(p)); n += len(t) if "strategy" in folder else sum(len([1 for _, x in v if isinstance(x, list)]) for _, v in t if isinstance(v, list)); m += size(t)
        return n, m
    out += ["", "## Lo que la IA revisa seguido", "", "| Que | En archivos nuestros (copias incluidas) | En archivos de MD | ", "|---|---|---|"]
    for lab, folder in (("Estrategias de IA", "common/ai_strategy"), ("Decisiones", "common/decisions")):
        a, b = entries(folder, True), entries(folder, False); out.append(f"| {lab} | {a[0]} ({a[1]:,} instrucciones) | {b[0]} ({b[1]:,}) |")
    byp = [sum(len(re.findall(r"\bbypass = \{", Path(p).read_text(encoding="utf-8-sig", errors="replace"))) for p in glob.glob(str(r / "common/national_focus/*.txt"))) for r in (ROOT, MD)]
    out.append(f"| Enfoques con `bypass` (el juego los mira solo) | {byp[0]} | {byp[1]} en MD solo |")
    # 4. texturas y textos
    tex = []
    for top in ("gfx", "map"):
        for d, _, fs in os.walk(ROOT / top):
            for f in fs:
                if f.lower().endswith((".dds", ".tga", ".png")): p = Path(d) / f; tex.append((p.stat().st_size, p.relative_to(ROOT).as_posix(), dds(p) if f.lower().endswith(".dds") else None))
    tex.sort(reverse=True); raw = [t for t in tex if t[2] and t[2][2] == "sin comprimir" and t[1].startswith("gfx/interface")]
    out += ["", "## Texturas", "", f"{len(tex)} texturas, {sum(t[0] for t in tex) / 2**20:.0f} MB. Sin comprimir en la interfaz: {len(raw)}, {sum(t[0] for t in raw) / 2**20:.0f} MB; en DXT5 ocuparian un cuarto.", "", "| MB | Archivo | Medida y formato |", "|---|---|---|"]
    out += [f"| {t[0] / 2**20:.1f} | `{t[1]}` | {t[2] and '%d x %d, %s' % t[2]} |" for t in tex[:25]]
    out += ["", "## Textos", "", "| Idioma | MB nuestros | Archivos |", "|---|---|---|"]; big = []
    for lang in sorted((ROOT / "localisation").iterdir()):
        if lang.is_dir():
            fs = list(lang.rglob("*.yml")); out.append(f"| {lang.name} | {sum(f.stat().st_size for f in fs) / 2**20:.1f} | {len(fs)} |"); big += [(f.stat().st_size, f.relative_to(ROOT).as_posix()) for f in fs]
    out += ["", "Los mas grandes:", ""] + [f"- {a / 2**20:.1f} MB `{b}`" for a, b in sorted(big, reverse=True)[:12]]
    (ROOT / "herramientas/informe_rendimiento_estatico.md").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print("Escrito herramientas/informe_rendimiento_estatico.md")


if __name__ == "__main__": main()

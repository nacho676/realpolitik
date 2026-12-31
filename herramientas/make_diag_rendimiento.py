"""Diagnostico de rendimiento: arma dos mods acompanantes, fuera de este, que se activan solo para medir.

  mod/Realpolitik_Rendimiento      se activa junto con Realpolitik. Copias de nuestros archivos de calendario, ventanas, decisiones e IA con interruptores y contadores.
  mod/Realpolitik_Rendimiento_MD   se activa con Millennium Dawn solo: anota un renglon por dia y nada mas, para comparar.

No toca ningun archivo del mod: quien no los activa no paga nada. Las copias son una foto: volver a correrlo antes de medir si el mod cambio.
Primero van tramos de 14 dias (dos pasadas semanales completas), con uno de control entre cada dos; despues, medicion directa: cada sistema se repite muchas veces en un
mismo dia y game.log le pone la hora al principio y al final. Lo lee herramientas/revisar_rendimiento.py.
Uso: python herramientas/make_diag_rendimiento.py [--rondas 2] [--quitar]
"""
import argparse, glob, json, os, re, shutil, sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import rendimiento_estatico as R

ROOT, MD = R.ROOT, R.MD
MODS = ROOT.parent
OUT, OUT_MD = MODS / "Realpolitik_Rendimiento", MODS / "Realpolitik_Rendimiento_MD"
MARK = ".built_by_make_diag_rendimiento"
WARM, BLOCK = 20, 14   # dias de arranque sin medir, y largo de cada tramo
# nombre del tramo -> interruptores que apaga
TREAT = {"todo_lo_nuestro": "dia sem mes ia gui dec", "pasada_semanal": "sem", "calendario_diario": "dia", "estrategias_ia": "ia", "ventanas": "gui", "decisiones": "dec", "calendario_de_md": "md"}
CONTAINERS = {"mdr_week_tick", "mdr_country_weekly", "mdr_country_init", "mdr_init_constants", "mdr_add_state_slots", "mdr_cad_daily", "mdr_cad_weekly", "mdr_cad_monthly", "mdr_tactics_unlock"}
MD_BENCH = ["ingame_update_setup", "energy_on_daily", "resource_storage_system", "faction_goal_update_daily_caches", "microchip_update"]

# Solo corren para un pais, con una marca o con otra regla: medirlos en todos los paises no diria nada y podria romper algo.
NOBENCH = {"mdr_mon_monthly", "mdr_saf_monthly", "mdr_kr_monthly", "mdr_911_weekly", "mdr_arg_dated_weekly", "mdr_twn_history_events_weekly", "mdr_ct_auto_weekly", "mdr_ai_log_monthly", "mdr_ai_track_states",
           "mdr_aft_rail_owned"}
GUARD = {"mdr_ai_monthly": "is_ai = yes", "mdr_ai_side_weekly": "is_ai = yes", "mdr_factions_weekly": "is_ai = yes", "mdr_buildings_ai_tick": "is_ai = yes", "mdr_eu_ai_monthly": "is_ai = yes has_idea = EU_member", "mdr_partition_weekly": "mdr_split_locked = yes"}


def off(x): return f"NOT = {{ has_global_flag = mdr_pf_off_{x} }}"


def spans(s):
    """Arbol con posiciones: [clave, inicio de la clave, inicio del cuerpo, fin del cuerpo, hijos]. Ignora comentarios y textos."""
    m = re.sub(r'#[^\n]*|"[^"\n]*"', lambda x: " " * len(x[0]) if x[0][0] == "#" else '"' + "x" * (len(x[0]) - 2) + '"', s)
    root = ["", 0, 0, len(s), []]; st = [root]
    for t in re.finditer(r"([^\s{}=<>]+)\s*=\s*\{|\{|\}", m):
        if t[0] == "}":
            if len(st) == 1: raise SystemExit("ERROR: llave de mas")
            st.pop()[3] = t.start()
        else: n = [t[1] or "", t.start(), t.end(), None, []]; st[-1][4].append(n); st.append(n)
    if len(st) > 1: raise SystemExit(f"ERROR: llave sin cerrar en {st[-1][0]}")
    return root, m


def apply(s, ins):
    """Inserta [(posicion, fin, texto)] de atras para adelante."""
    for a, b, t in sorted(ins, reverse=True): s = s[:a] + t + s[b:]
    return s


def read(p): return Path(p).read_text(encoding="utf-8-sig").replace("\r\n", "\n")


class Build:
    def __init__(self, sc): self.sc, self.sys = sc, []   # sistemas contados: (indice, nombre, cadencia)

    def counter(self, name, cad):
        for i, n, c in self.sys:
            if (n, c) == (name, cad): return i
        self.sys.append((len(self.sys), name, cad)); return len(self.sys) - 1

    def wrap_calls(self, s, mask, a, b, cad, ins):
        for m in re.finditer(r"(?<![\w.])(\w+) = yes\b", mask[a:b]):
            n = m[1]
            if n not in self.sc.effects or n in CONTAINERS or n.startswith("mdr_diag") or n.endswith("_start") or not self.sc.own.get(n): continue
            i = self.counter(n, cad)
            ins.append((a + m.start(), a + m.end(), f"if = {{ limit = {{ {off(cad)} }} add_to_variable = {{ global.mdr_pf_c{i} = 1 }} {n} = yes }}"))

    def on_actions(self, name, s, mine):
        root, mask = spans(s); ins = []
        for top in root[4]:
            for h in top[4]:
                m = re.match(r"on_(daily|weekly|monthly)(_\w+)?$", h[0])
                if not m or (not mine and m[2]): continue
                cad = {"daily": "dia", "weekly": "sem", "monthly": "mes"}[m[1]]
                for e in h[4]:
                    if e[0] != "effect": continue
                    if name == "mdr_on_actions.txt": self.wrap_calls(s, mask, e[2], e[3], cad, ins)
                    elif mine:
                        i = self.counter(f"{name[:-4]}:{h[0]}", cad)
                        ins += [(e[2], e[2], f" if = {{ limit = {{ {off(cad)} }} add_to_variable = {{ global.mdr_pf_c{i} = 1 }}"), (e[3], e[3], "} ")]
                    else: ins += [(e[2], e[2], f" if = {{ limit = {{ {off('md')} }}"), (e[3], e[3], "} ")]
        return apply(s, ins) if ins else None

    def effects(self, s, cads):
        root, mask = spans(s); ins = []
        for e in root[4]:
            if e[0] in cads: self.wrap_calls(s, mask, e[2], e[3], cads[e[0]], ins)
        return apply(s, ins)


def gate(s, level, key, flag):
    """Pone la condicion al principio de `key` en cada bloque del nivel pedido; si no tiene `key`, se lo agrega."""
    root, _ = spans(s); nodes = root[4]; ins = []
    for _ in range(level): nodes = [c for n in nodes for c in n[4]]
    for n in nodes:
        v = next((c for c in n[4] if c[0] == key), None)
        ins.append((v[2], v[2], f" {off(flag)}") if v else (n[2], n[2], f" {key} = {{ {off(flag)} }}"))
    return apply(s, ins), len(ins)


def master(systems, bench, rounds):
    """El efecto que maneja todo: el primer pais de cada dia avanza el calendario; en los dias de medicion cada pais repite su sistema."""
    seq = ["control"]; T = list(TREAT)
    for r in range(rounds):
        for t in (T if r % 2 == 0 else T[::-1]): seq += [t, "control"]
    first_bench = WARM + BLOCK * len(seq) + 1; flags = sorted({f for v in TREAT.values() for f in v.split()})
    o = ["# Generated by herramientas/make_diag_rendimiento.py. Do not edit by hand.", "# Country scope, daily: the first country of each day moves the plan forward.", "mdr_pf_daily = {",
         "\tif = {", "\t\tlimit = { NOT = { check_variable = { global.mdr_pf_last = global.num_days } } }", "\t\tset_variable = { global.mdr_pf_last = global.num_days }",
         "\t\tadd_to_variable = { global.mdr_pf_day = 1 }", '\t\tlog = "MDR PERF DIA [?global.mdr_pf_day|0]"',
         "\t\tset_variable = { global.mdr_pf_bench = 0 }", "\t\tif = { limit = { check_variable = { global.mdr_pf_day = 1 } }",
         f'\t\t\tlog = "MDR PERF INICIO realpolitik arranque={WARM} tramo={BLOCK} tramos={len(seq)} medicion={first_bench} sistemas={len(bench)}"',
         '\t\t\tif = { limit = { mdr_diag_on = yes } log = "MDR PERF AVISO el modo diagnostico normal esta activado: ensucia la medicion" }', "\t\t}"]
    for i, t in enumerate(seq):
        o += [f"\t\tif = {{ limit = {{ check_variable = {{ global.mdr_pf_day = {WARM + BLOCK * i + 1} }} }}", "\t\t\tmdr_pf_report = yes"] + [f"\t\t\tclr_global_flag = mdr_pf_off_{f}" for f in flags]
        o += [f"\t\t\tset_global_flag = mdr_pf_off_{f}" for f in TREAT.get(t, "").split()] + [f'\t\t\tlog = "MDR PERF TRAMO {i} {t}"', "\t\t}"]
    o += [f"\t\tif = {{ limit = {{ check_variable = {{ global.mdr_pf_day = {first_bench} }} }}", "\t\t\tmdr_pf_report = yes"] + [f"\t\t\tclr_global_flag = mdr_pf_off_{f}" for f in flags] + ['\t\t\tlog = "MDR PERF MEDICION"', "\t\t}"]
    o += [f"\t\tif = {{ limit = {{ check_variable = {{ global.mdr_pf_day > {first_bench} }} check_variable = {{ global.mdr_pf_day < {first_bench + 1 + 2 * len(bench)} }} }}"]
    for j, (name, cad, k, who) in enumerate(bench):   # un dia de medicion y uno de descanso
        o.append(f'\t\t\tif = {{ limit = {{ check_variable = {{ global.mdr_pf_day = {first_bench + 1 + 2 * j} }} }} set_variable = {{ global.mdr_pf_bench = {j + 1} }} log = "MDR PERF A {name} {cad} {k} {who}" }}')
    o += ["\t\t}", f"\t\tif = {{ limit = {{ check_variable = {{ global.mdr_pf_day = {first_bench + 1 + 2 * len(bench)} }} }} log = \"MDR PERF FIN\" }}", "\t}",
          "\tif = { limit = { check_variable = { global.mdr_pf_bench > 0 } } mdr_pf_bench = yes }", "}", ""]
    o += ["# Country scope: one system repeated, on its measuring day. Every country leaves a line; the last one is the end.", "mdr_pf_bench = {"]
    for j, (name, cad, k, who) in enumerate(bench):
        body = "" if name == "vacio" else "set_temp_variable = { mdr_pf_x = 1 }" if name == "calibracion" else f"{name} = yes"
        loop = f"for_loop_effect = {{ end = {k} value = mdr_pf_i {body} }} " if body else ""
        lim = {"todos": "", "jugador": " is_ai = no", "mundo": " NOT = { check_variable = { global.mdr_pf_once = global.num_days } }"}[who]
        lim += " " + GUARD[name] if name in GUARD else ""
        once = "set_variable = { global.mdr_pf_once = global.num_days } " if who == "mundo" else ""
        tail = 'log = "MDR PERF Z [?global.mdr_pf_bench|0]"'
        o.append(f"\tif = {{ limit = {{ check_variable = {{ global.mdr_pf_bench = {j + 1} }}{lim} }} {once}{loop}{tail} }}")
    o += ["}", "", "# How many times each system ran since the last report.", "mdr_pf_report = {"]
    for a in range(0, len(systems), 8):
        o.append('\tlog = "MDR PERF CUENTA ' + " ".join(f"{i}=[?global.mdr_pf_c{i}|0]" for i, _, _ in systems[a:a + 8]) + '"')
    return "\n".join(o + [f"\tset_variable = {{ global.mdr_pf_c{i} = 0 }}" for i, _, _ in systems] + ["}", ""]), seq


def settings_audience():
    """Segun SETTINGS.txt, quien corre cada sistema de mdr_cadence.txt: {efecto: (cadencia, 'jugador' o 'todos')}"""
    gen = dict(re.findall(r"(?m)^mdr_run_(\w+) = \{ (.*?) \}", read(ROOT / "common/scripted_triggers/mdr_settings_gen.txt"))); out = {}
    for m in re.finditer(r"mdr_run_(\w+?)_(daily|weekly|monthly) = yes \}(.*?)\n?\t?\}(?=\n)", read(ROOT / "common/scripted_effects/mdr_cadence.txt"), re.S):
        v = gen[f"{m[1]}_{m[2]}"]
        if v == "always = no": continue
        for e in re.findall(r"(mdr_\w+) = yes", m[3]): out[e] = ({"daily": "dia", "weekly": "sem", "monthly": "mes"}[m[2]], "jugador" if m[2] == "daily" or "is_ai" in v else "todos")
    return out


def check(src, new, name):
    """Quitando lo agregado tiene que quedar el original, letra por letra."""
    a = re.sub(r"if = \{ limit = \{ NOT = \{ has_global_flag = mdr_pf_off_\w+ \} \} add_to_variable = \{ global\.mdr_pf_c\d+ = 1 \} (\w+ = yes) \}", r"\1", new)
    if re.search(r"add_to_variable = \{ global\.mdr_pf_c\d+|limit = \{ NOT = \{ has_global_flag = mdr_pf_off_md", a):
        a = re.sub(r" if = \{ limit = \{ NOT = \{ has_global_flag = mdr_pf_off_\w+ \} \}( add_to_variable = \{ global\.mdr_pf_c\d+ = 1 \})?", "", a); w = lambda x: re.sub(r"[\s}]+", "", x)
        same = w(a) == w(src)
    else:
        a = re.sub(r" (visible|enable) = \{ NOT = \{ has_global_flag = mdr_pf_off_\w+ \} \}", "", a); a = re.sub(r" NOT = \{ has_global_flag = mdr_pf_off_\w+ \}", "", a); same = a == src
    if not same: raise SystemExit(f"ERROR: {name} no vuelve al original")
    spans(new)


def clean(d):
    if d.exists():
        if not (d / MARK).exists() and any(d.iterdir()): raise SystemExit(f"ERROR: {d} existe y no la hizo este programa.")
        shutil.rmtree(d)


def write(p, s):
    p.parent.mkdir(parents=True, exist_ok=True); p.write_text(s, encoding="utf-8", newline="\n")


def descriptor(d, name, deps):
    t = 'version="1"\ntags={\n\t"Utilities"\n}\nname="%s"\nsupported_version="1.20.*"\ndependencies={\n%s}\n' % (name, "".join(f'\t"{x}"\n' for x in deps))
    write(d / "descriptor.mod", t); write(MODS / (d.name + ".mod"), t + f'path="{d.as_posix()}"\n'); write(d / MARK, "Rebuilt from scratch by herramientas/make_diag_rendimiento.py\n")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--rondas", type=int, default=2); ap.add_argument("--quitar", action="store_true"); a = ap.parse_args()
    for d in (OUT, OUT_MD): clean(d)
    if a.quitar:
        for d in (OUT, OUT_MD): (MODS / (d.name + ".mod")).unlink(missing_ok=True)
        print("Mods de medicion quitados."); return
    sc, low = R.Script(), R.Script(True); b = Build(sc); n = {}
    # calendario
    for name, (p, ours) in R.merged("common/on_actions").items():
        if "diag" in name: continue
        s = b.on_actions(name, read(p), ours and name.startswith("mdr_"))
        if s: check(read(p), s, name); write(OUT / "common/on_actions" / name, s); n["on_actions"] = n.get("on_actions", 0) + 1
    E = ROOT / "common/scripted_effects"
    write(OUT / "common/scripted_effects/mdr_week_pass.txt", b.effects(read(E / "mdr_week_pass.txt"), {"mdr_week_tick": "dia", "mdr_country_weekly": "sem"}))
    write(OUT / "common/scripted_effects/mdr_cadence.txt", b.effects(read(E / "mdr_cadence.txt"), {"mdr_cad_daily": "dia", "mdr_cad_weekly": "sem", "mdr_cad_monthly": "mes"}))
    # ventanas, decisiones y estrategias de la IA (solo archivos propios)
    for folder, level, key, flag in (("common/scripted_guis", 1, "visible", "gui"), ("common/decisions", 1, "visible", "dec"), ("common/decisions/categories", 0, "visible", "dec"), ("common/ai_strategy", 0, "enable", "ia")):
        for p in sorted(glob.glob(str(ROOT / folder / "mdr_*.txt"))):
            if "diag" in p or not read(p).strip(): continue
            s, c = gate(read(p), level, key, flag); check(read(p), s, p); write(OUT / folder / os.path.basename(p), s); n[folder] = n.get(folder, 0) + c
    for p in (ROOT / "common/scripted_guis/00_mdr_orgs_frame_gui.txt",):
        s, c = gate(read(p), 1, "visible", "gui"); write(OUT / "common/scripted_guis" / p.name, s); n["common/scripted_guis"] += c
    # medicion directa: repeticiones segun el conteo estatico; pocas si el sistema puede abrir eventos o cambiar el mundo
    bench = [("vacio", "nada", 1, "todos"), ("calibracion", "nada", 900, "todos")]; seen = set(); aud = settings_audience()
    for i, name, cad in b.sys:
        if ":" in name or name in seen or name in NOBENCH: continue
        seen.add(name)
        world = "world" in name or name in ("mdr_weekly_global", "mdr_sec_monthly", "mdr_te_monthly", "mdr_gas_monthly", "mdr_ult_nuke_monthly", "mdr_ref_monthly_world")
        who = "mundo" if world else "jugador" if cad == "dia" else "todos"
        if name in aud and name != "mdr_area_recalc": cad, who = aud[name]
        est = max((low.cost(name) + 1) * (sc.cost(name) + 1), 1) ** 0.5 * (R.COUNTRIES if who == "todos" else 1)
        k = int(3e6 / est); k = max(3, min(k, 12 if sc.fires(name) else 150))
        if who == "jugador": k = max(k, 100) if not sc.fires(name) else 20
        if name in ("mdr_disasters_monthly", "mdr_disasters_world_monthly", "mdr_scandal_monthly"): k = 3
        bench.append((name, cad, k, who))
    bench.append(("mdr_uld_monthly", "mes", 3, "todos"))   # cuelga de su propio archivo de on_actions
    bench += [(x, "md", max(3, min(60, int(3e6 / (max(low.cost(x) * sc.cost(x), 1) ** 0.5 * R.COUNTRIES)))), "todos") for x in MD_BENCH if x in sc.effects] + [("vacio", "nada", 1, "todos")]
    s, seq = master(b.sys, bench, a.rondas); write(OUT / "common/scripted_effects/mdr_pf.txt", s)
    hook = "# Generated by herramientas/make_diag_rendimiento.py. Do not edit by hand.\non_actions = {\n\ton_daily = { effect = { mdr_pf_daily = yes } }\n}\n"
    write(OUT / "common/on_actions/mdr_pf_on_actions.txt", hook)
    write(OUT / "sistemas.json", json.dumps({"sistemas": b.sys, "tramos": seq, "medicion": bench, "arranque": WARM, "tramo": BLOCK}, indent=0))
    mdnames = ["Millennium Dawn: Developer Version", "Millennium Dawn: A Modern Day Mod"]
    descriptor(OUT, "Realpolitik: diagnostico de rendimiento", mdnames + ["Millennium Dawn: Realpolitik"])
    # Millennium Dawn solo
    write(OUT_MD / "common/on_actions/mdr_pf_on_actions.txt", hook)
    write(OUT_MD / "common/scripted_effects/mdr_pf.txt", """# Generated by herramientas/make_diag_rendimiento.py. Do not edit by hand.
mdr_pf_daily = {
	if = {
		limit = { NOT = { check_variable = { global.mdr_pf_last = global.num_days } } }
		set_variable = { global.mdr_pf_last = global.num_days }
		add_to_variable = { global.mdr_pf_day = 1 }
		log = "MDR PERF DIA [?global.mdr_pf_day|0]"
		if = { limit = { check_variable = { global.mdr_pf_day = 1 } } log = "MDR PERF INICIO md" }
		if = { limit = { check_variable = { global.mdr_pf_day = 125 } } log = "MDR PERF FIN" }
	}
}
""")
    descriptor(OUT_MD, "Realpolitik: medir Millennium Dawn solo", mdnames)
    days = WARM + BLOCK * len(seq) + 2 * len(bench) + 2
    print(f"{OUT}\n  tramos {len(seq)}, sistemas medidos {len(bench)}, contados {len(b.sys)}, dias {days} (unos {days * 4.3 / 60:.0f} minutos a 4,3 s por dia, mas las repeticiones)\n  {n}\n{OUT_MD}")


if __name__ == "__main__": main()

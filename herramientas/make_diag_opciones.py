#!/usr/bin/env python3
"""Modo diagnostico: corre todas las opciones de los eventos propios que no son de los ocho paises con arbol (esos los corre
make_diag_countries.py). Lee events/mdr_*events.txt y escribe events/mdr_diag_opciones_events.txt y
common/on_actions/mdr_diag_opciones_on_actions.txt (no editar a mano). Volver a correrlo despues de cambiar cualquier evento.
Inicio de 2000, dias 301 a 304: es lo ultimo, porque deja el mundo patas arriba. Cada opcion escribe "MDR OPCION <id>"; revisar_logs.pl
las cuenta y dice que error tiene cada una. Quedan afuera, con su motivo, las que declaran guerras, mueven fronteras o necesitan a quien las mando.
"""
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
exec((ROOT / "herramientas/make_diag_countries.py").read_text(encoding="utf-8").split("def clean(t)")[1].join(["def clean(t)", ""]).split("\nhead = ")[0])  # clean, close, statements, flat
START, DAYS = 301, 4
# Votes and ultimatums need a live vote or a queue: make_un_votes.py, make_diag_auto.py and make_diag_novedades.py test them. mdr_2020*: only that start.
SKIP = re.compile(r"mdr_(diag|un_|ult_|ultimatum|welcome|worldnews|2020_events|2020_economy|2020_past|2020_tension|2020_spirits|argentina|mongolia|pakistan|mexico|taiwan|sudafrica|vietnam|filipinas)")
RISKY = re.compile(r"\b(annex_country|annex_everything|puppet|set_autonomy|start_civil_war|transfer_state|transfer_state_to|set_state_owner|change_tag_from|white_peace|declare_war_on|add_to_war|end_puppet|load_focus_tree|create_ship)\b")
HOME = {"kremlin": "SOV", "911": "USA", "gore": "USA", "balkan": "SER", "gas": "UKR", "kaliningrad": "LIT", "mercosur": "BRA", "alca": "BRA", "generico_ramas": "COL", "refugee": "TUR", "health": "CHI",
        "postwar": "USA", "strait_pressure": "JAP", "sport": "CAN", "scandal": "ITA", "traffic": "UKR", "treaty": "FRA", "swift": "PER", "sanctions": "PER", "space": "FRA",
        "bri": "SOV", "afu": "SAF", "gcc": "SAU", "sco": "CHI", "ase": "IND", "arl": "EGY"}       # regional organisations (make_orgs.py)

receivers = {}
CALL = re.compile(r"(?:\b([A-Z][A-Z0-9]{2}) = \{\s*)?\b(?:country|news)_event = \{\s*id = ([\w.]+)([^{}]*)\}")
for d in ("events", "common/scripted_effects", "common/decisions", "common/on_actions"):
    for p in (ROOT / d).glob("mdr_*.txt"):
        if "mdr_diag" not in p.name:
            for m in CALL.finditer(clean(p.read_text(encoding="utf-8-sig"))):
                if "title" not in m[3] and m[1]:
                    receivers.setdefault(m[2], Counter())[m[1]] += 1

steps, out_, total = {}, [], 0
for p in sorted((ROOT / "events").glob("mdr_*events.txt")):
    if SKIP.match(p.name):
        continue
    name = p.name[4:].replace("_events.txt", "")
    raw = p.read_text(encoding="utf-8-sig")
    t = re.sub(r"(?m)^\s*#.*$", "", raw)
    for m in re.finditer(r"^(?:country|news)_event\s*=\s*(?=\{)", clean(t), re.M):
        c = clean(t)
        st = statements(c[m.end() + 1:close(c, m.end()) - 1])
        eid = next(v for k, v, _ in st if k == "id")
        who = receivers[eid].most_common(1)[0][0] if eid in receivers else HOME.get(name, "BRA")
        imm = " ".join(flat(v) for k, v, _ in st if k == "immediate")
        imm = re.sub(r'log = "[^"]*"', "", imm)
        opts = [v for k, v, _ in st if k == "option"] or ([None] if imm else [])
        for v in opts:
            if v is None:
                key, eff, trig = eid, "", ""
            else:
                op = statements(v)
                g = re.search(r'log = "[^"]*?: ?(mdr_\w+\.\d+(?:\.\w+)?) executed"', v)
                if not g:
                    continue
                key = g[1]
                eff = " ".join(flat(f) for a, _x, f in op if a not in ("name", "trigger", "ai_chance", "log"))
                trig = " ".join(flat(x) for a, x, _ in op if a == "trigger")
            trig = re.sub(r"\bis_ai = no\b", "always = yes", trig)   # options only for a player run here too
            total += 1
            body = imm + " " + eff
            if RISKY.search(body):
                out_.append((key, "guerra o fronteras")); continue
            if re.search(r"\bFROM\b", body + trig):
                out_.append((key, "necesita a quien lo mando")); continue
            saved = set(re.findall(r"save_event_target_as = (\w+)", imm))
            need = [x for x in dict.fromkeys(re.findall(r"event_target:(\w+)", body + trig)) if x not in saved]
            pre = " ".join(f"{a} = {{ save_event_target_as = {x} }}" for x, a in zip(need, [z for z in ("USA", "FRA", "ENG", "CHI", "JAP") if z != who]))
            if name == "disaster":   # its effects read the victim, not the event
                pre += " BAN = { save_event_target_as = mdr_disaster_victim }"
            if name == "aid":        # its windows read who and how much from variables
                pre += " set_variable = { mdr_aid_to = FRA.id } set_variable = { mdr_aid_from = FRA.id } set_variable = { mdr_aid_kind = 1 } set_variable = { mdr_aid_amt = 0.13 } set_variable = { mdr_aid_gift = 0.13 } set_variable = { mdr_aid_lend = 0.13 } set_variable = { mdr_aid_ask = 0.13 }"
            run = f'log = "MDR OPCION {key}" {pre} {body}'
            if trig:
                run = f'if = {{ limit = {{ {trig} }} {run} }} else = {{ log = "MDR OPCION {key} no corresponde" }}'
            steps.setdefault(who, []).append(re.sub(r"\s+", " ", run))

head = "# Generated by herramientas/make_diag_opciones.py. Do not edit by hand.\n"
ev, cal, n = [head, "add_namespace = mdr_dopc\n"], {}, 0
for who, ss in sorted(steps.items()):
    size = -(-len(ss) // DAYS)
    for k in range(0, len(ss), size):
        n += 1
        ev.append(f"country_event = {{\n\tid = mdr_dopc.{n}\n\thidden = yes\n\tis_triggered_only = yes\n\timmediate = {{\n\t\tset_variable = {{ mdr_dpais_treasury = treasury }}\n"
                  + "".join(f"\t\t{s}\n" for s in ss[k:k + size])
                  + "\t\tset_variable = { treasury = mdr_dpais_treasury }\n\t\tset_stability = 0.61\n\t\tset_political_power = 137\n\t}\n}\n")
        cal.setdefault(START + k // size, []).append((who, n, [re.search(r"MDR OPCION (\S+?)\"", s)[1] for s in ss[k:k + size]]))
on = [head, "on_actions = {\n\ton_daily_USA = {\n\t\teffect = {\n",
      f"\t\t\tif = {{ limit = {{ mdr_diag_on = yes NOT = {{ mdr_start_2020 = yes }} check_variable = {{ global.mdr_diag_days > {START - 1} }} check_variable = {{ global.mdr_diag_days < {START + DAYS + 1} }} }}\n"]
for d in sorted(cal):
    on.append(f"\t\t\t\tif = {{ limit = {{ check_variable = {{ global.mdr_diag_days = {d} }} }}\n\t\t\t\t\tlog = \"MDR DIAG PRUEBA Opciones: dia {d - START + 1} de {DAYS}\"\n")
    for who, k, _ in cal[d]:
        on.append(f"\t\t\t\t\tif = {{ limit = {{ country_exists = {who} }} {who} = {{ country_event = {{ id = mdr_dopc.{k} }} }} }}\n\t\t\t\t\telse = {{ log = \"MDR DIAG INFO Opciones: no existe {who}, lote {k} salteado\" }}\n")
    on.append("\t\t\t\t}\n")
on.append(f"\t\t\t\tif = {{ limit = {{ check_variable = {{ global.mdr_diag_days = {START + DAYS} }} }} log = \"MDR DIAG OPCIONES FIN [GetDateText]\" }}\n\t\t\t}}\n\t\t}}\n\t}}\n}}\n")
for f, x in (("events/mdr_diag_opciones_events.txt", "\n".join(ev)), ("common/on_actions/mdr_diag_opciones_on_actions.txt", "".join(on))):
    assert x.count("{") == x.count("}"), f
    (ROOT / f).write_text(x, encoding="utf-8", newline="\n")
print(f"{total} opciones: {sum(map(len, steps.values()))} se fuerzan en {len(steps)} paises, {len(out_)} afuera")
for why in dict.fromkeys(w for _, w in out_):
    print(f"  {why}: " + " ".join(k for k, w in out_ if w == why))

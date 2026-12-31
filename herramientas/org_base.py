"""Shared base of the regional organisations (MERCOSUR, BRICS, African Union, Gulf, SCO, ASEAN, Arab League).

Two parts:
- Helpers used by everybody, make_mercosur.py included: window pieces (txt, btn, lst, win), chain() and the art (save_dds, ring_button, frame).
- Org(D): writes a whole organisation from its data module D (herramientas/<org>_data.py). make_orgs.py runs it for the six new ones.
  In the script templates "@" is the prefix of the organisation (mdr_bri...) and <<name>> a value put in by Python.

What a data module has:
  K, FILE, CAMEL        prefix (mdr_bri), file name (brics) and prefix of its dynamic texts (MdrBri)
  NAME, OF, IN          (es, en): "BRICS", "de los BRICS" / "of BRICS", "en los BRICS" / "in BRICS"
  SRC, MEMBER           Millennium Dawn's member array and the condition of a full member
  JOIN, LEAVE           Millennium Dawn's effect to come in and to go out (country scope)
  BORN                  None if it exists in 2000; else dict(date, by, tags, eff, text): real date, condition that says Millennium Dawn
                        already created it, founders, effect for each founder and the text of the invitation
  HANDOVER, CHAIRS, ROTATION, CHAIR20    month of the handover, {year: tag}, order afterwards, chair on 17 August 2020
  RULES                 [(law or 0, kind)]: first one in force wins. Kinds: consensus, minus2, two_thirds, majority
  INIT, INIT20, TARGET  commitment of each country in 2000 and 2020, and [(condition, value)] it drifts to
  BREACH                [(condition, monthly points)] or None when nobody can be suspended
  SUSP                  None or dict(eff, back, auto, hist): extra effect, condition to return, whether losing Millennium Dawn's idea counts as
                        a suspension, and [(from, to, tag)] of the real ones
  CANDS, JOINS, REFUSE  candidates [tags], real accessions [(date, tag, law or 0)] and [(tag, condition)] of who says no
  PARTNER, PARS, GRANTS condition of a partner without a vote, more tags to look at, and [(date, tag, effect)] of those that got a status without a vote
  LAWS, CATS, OFFICES, FUND, ACTIONS, STORIES, EVENTS(o), MONTHLY, CRISIS
"""
import math
import re
import struct
from pathlib import Path

from mdr_gen import DYN, HIST, MD, ROOT, Mod, fmt, story
from mdr_gen import money as raw_money
from mercosur_data import MODS

LINK = "https://raw.githubusercontent.com/nacho676/realpolitik/main/docs/leyes_{}_{}.png"
START20 = (2020, 8, 17)
ymd = lambda s: tuple(map(int, s.split(".")))
past20 = lambda s: ymd(s) <= START20


# ================================================================ helpers for every generator
def chain(var, cases):
    """if / else_if on a variable: cases = [(value, body)]."""
    out = ""
    for n, (v, body) in enumerate(cases):
        out += f"{'if' if n == 0 else 'else_if'} = {{ limit = {{ check_variable = {{ {var} = {v} }} }} {body} }}\n"
    return out


def txt(name, x, y, w, key, font="hoi_16mbs", align="left", h=20, tt=None):
    t = f'pdx_tooltip = "{tt}"' if tt else ""
    return f'instantTextBoxType = {{ name = "{name}" position = {{ x = {x} y = {y} }} font = "{font}" text = "{key}" maxWidth = {w} maxHeight = {h} fixedsize = yes format = {align} {t} }}'


def btn(name, x, y, key, tt=None, sprite="GFX_euro_general_button_small", font="hoi_16mbs", dtt=None, extra=""):
    t = f'pdx_tooltip = "{tt}"' if tt else ""
    d = f'pdx_tooltip_delayed = "{dtt}"' if dtt else ""
    return f'buttonType = {{ name = "{name}" position = {{ x = {x} y = {y} }} quadTextureSprite = "{sprite}" buttonFont = "{font}" buttonText = "{key}" clicksound = click_default {t} {d} {extra} }}'


def lst(name, grid, x, y, w, h, sw, sh, cols=1):
    return (f'containerWindowType = {{ name = "{name}" position = {{ x = {x} y = {y} }} size = {{ width = {w} height = {h} }} margin = {{ top = 4 bottom = 4 }} verticalScrollbar = "right_vertical_slider" '
            f'background = {{ name = "Background" quadTextureSprite = "GFX_tiled_window_transparent" }} '
            f'gridboxType = {{ name = "{grid}" position = {{ x = 0 y = 0 }} size = {{ width = 100%% height = 100%% }} slotsize = {{ width = {sw} height = {sh} }} format = "UPPER_LEFT" max_slots_horizontal = {cols} }} }}')


def win(name, body, x=0, y=0, w=659, h=665):
    return f'containerWindowType = {{ name = "{name}" position = {{ x = {x} y = {y} }} size = {{ width = {w} height = {h} }} {body} }}'


def save_dds(img, path):
    import numpy as np
    a = np.array(img.convert("RGBA"), dtype=np.uint8)
    h, w = a.shape[:2]
    head = struct.pack("<4s7I", b"DDS ", 124, 0x100F, h, w, w * 4, 0, 1) + b"\0" * 44
    head += struct.pack("<2I4s5I", 32, 0x41, b"\0\0\0\0", 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000) + struct.pack("<5I", 0x1000, 0, 0, 0, 0)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(head + a[:, :, [2, 1, 0, 3]].tobytes())


def ring_button(face):
    """Round button: Millennium Dawn's frame, shadow and shine of the European Union one, with our face(width) inside the ring."""
    import numpy as np
    from PIL import Image
    eu = Image.open(MD / "gfx/interface/help_gui/EU_help_button_custom.dds").convert("RGBA")
    w, h = eu.size
    A = np.array(eu).astype(float)
    yy, xx = np.mgrid[0:h, 0:w]
    cx, cy = (w - 1) / 2, (h - 1) / 2
    rad = np.hypot(xx - cx, yy - cy)
    blue = (A[:, :, 2] > A[:, :, 0] + 25) & (A[:, :, 3] > 200)
    r_in = rad[blue].max()
    F_ = np.array(face(w).resize((w, h), Image.LANCZOS)).astype(float)
    # shading of the original field: brighter on top, darker at the bottom and near the rim
    shade = np.clip(1.06 - 0.20 * (yy / h) - 0.24 * np.clip((rad / r_in - 0.72) / 0.28, 0, 1) ** 2, 0, 1.05)
    F_[:, :, :3] = np.clip(F_[:, :, :3] * shade[:, :, None], 0, 255)
    k = np.clip(r_in + 0.5 - rad, 0, 1)[:, :, None]
    res = A.copy()
    res[:, :, :3] = A[:, :, :3] * (1 - k) + F_[:, :, :3] * k
    return Image.fromarray(res.astype(np.uint8), "RGBA")


def frame(band):
    """Millennium Dawn's European window; band(width, height, top?) paints what replaces the circuit pattern of the header and the footer."""
    import numpy as np
    from PIL import Image
    base = np.array(Image.open(MD / "gfx/interface/euro/eu_ui_rework.dds").convert("RGBA")).astype(float)
    for (x0, y0, x1, y1, top) in ((16, 17, 639, 94, True), (16, 583, 639, 636, False)):
        g = np.array(band(x1 - x0, y1 - y0, top)).astype(float)
        cut = base[y0:y1, x0:x1].copy()
        pm = np.full(cut.shape[:2], 255, np.uint8)
        if top:
            pm[12:65, 126:496] = 0          # the title plate stays
        k = (pm / 255.0)[:, :, None]
        ed = np.minimum.reduce([np.arange(y1 - y0)[:, None].repeat(x1 - x0, 1), (y1 - y0 - 1 - np.arange(y1 - y0))[:, None].repeat(x1 - x0, 1), np.arange(x1 - x0)[None, :].repeat(y1 - y0, 0), (x1 - x0 - 1 - np.arange(x1 - x0))[None, :].repeat(y1 - y0, 0)])
        g[:, :, :3] *= np.clip(0.35 + ed / 9.0, 0.35, 1)[:, :, None]
        base[y0:y1, x0:x1, :3] = cut[:, :, :3] * (1 - k) + g[:, :, :3] * k
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGBA")


# ================================================================ helpers for the data modules
def two(s):
    """'español|english' -> (es, en)."""
    a = re.split(r"\|(?![^\[\]]*\])", s)          # the | of [?variable|0] does not count
    assert len(a) == 2, s
    return a[0].strip(), a[1].strip()


def new_laws():
    laws = {}

    def L(i, cat, short, title, desc, req=(), excl=(), h=None, lean=(0, 0), hard=0, mods=None, on="", off="", c=0, tags=None, big=False, md=None, on20=""):
        """h: real date, "start" if in force when the organisation enters the game, None if it never happened. lean: points of a western
        and of an emerging government. tags: {tag: points}, positive in favour. c: commitment every member gains. md: condition that says
        Millennium Dawn's own content already did it (the law enters by itself and its bonus is not added twice). on20: effect in the 2020 start."""
        assert i not in laws and i < 90, i
        laws[i] = dict(id=i, cat=cat, short=two(short), title=two(title), desc=two(desc), req=[[g] if isinstance(g, int) else list(g) for g in req], excl=list(excl),
                       hist=h, lean=lean, hard=hard, mods=mods or {}, on=on, off=off, c=c, tags=tags or {}, big=big, md=md, on20=on20)
    return laws, L


def money(b):
    """Billions for or from the treasury, never more than 3.1% of the GDP: the same contract is a fortune in Comoros (mdr_org_money, mdr_orgs.txt)."""
    return f"set_temp_variable = {{ treasury_change = {b} }} mdr_org_money = yes"


def tag_or(lst):
    lst = lst.split() if isinstance(lst, str) else lst
    return "OR = { " + " ".join(f"original_tag = {t}" for t in lst) + " }"


# ================================================================ one organisation
class Org:
    def __init__(o, D):
        o.D, o.K, o.U, o.C = D, D.K, D.K.upper(), D.CAMEL
        o.m = Mod(D.K, "make_orgs.py")
        o.IDS = sorted(D.LAWS)
        o.MEM = f"global.{D.K}_mem"
        o.USED = [k for k in MODS if any(k in l["mods"] for l in D.LAWS.values())]
        o.offs = [i for i in D.OFFICES if i > 1]
        o.check()

    # ---- text helpers
    def T(o, s, **kw):
        for k, v in kw.items():
            s = s.replace(f"<<{k}>>", str(v))
        assert "<<" not in s, re.findall(r"<<\w+>>", s)
        return s.replace("@", o.K)

    def L(o, key, es, en=None):
        """Text with the prefix; {o} name, {of} "de los BRICS", {in} "en los BRICS"."""
        if en is None:
            es, en = two(es)
        r = []
        for x, s in enumerate((es, en)):
            for a, b in (("{o}", o.D.NAME), ("{of}", o.D.OF), ("{in}", o.D.IN)):
                s = s.replace(a, b[x])
            r.append(s.replace("@", o.K))
        o.m.loc(key if key.startswith(o.K) else f"{o.U}_{key}", *r)

    def inlaw(o, i):
        return f"is_in_array = {{ global.{o.K}_laws = {i} }}"

    def each(o, body, limit=""):
        inner = f"if = {{ limit = {{ {limit} }} {body} }}" if limit else body
        return f"for_each_scope_loop = {{ array = {o.MEM} {inner} }}"

    def add_c(o, v):
        return f"set_temp_variable = {{ {o.K}_add = {v} }} {o.K}_c_add = yes"

    def add_b(o, v):
        return f"set_temp_variable = {{ {o.K}_add = {v} }} {o.K}_b_add = yes"

    # ---- the table has to make sense
    def check(o):
        for l in o.D.LAWS.values():
            for g in l["req"]:
                for r in g:
                    assert r in o.D.LAWS, (o.K, l["id"], r)
            for x in l["excl"]:
                assert l["id"] in o.D.LAWS[x]["excl"], ("exclusion must be mutual", o.K, l["id"], x)
            if l["hist"] not in (None, "start"):
                for g in l["req"]:
                    assert any(o.D.LAWS[r]["hist"] == "start" or (o.D.LAWS[r]["hist"] and ymd(o.D.LAWS[r]["hist"]) <= ymd(l["hist"])) for r in g), ("history breaks a requirement", o.K, l["id"], g)
            for k in l["mods"]:
                assert k in MODS, (o.K, l["id"], k)
            assert l["cat"] in o.D.CATS, (o.K, l["id"], l["cat"])

    # ================================================ triggers
    def triggers(o):
        D, m = o.D, o.m
        t = o.T("""
        # Millennium Dawn says who is a member; a suspended one keeps its idea but has no vote.
        @_on = { has_global_flag = @_founded }
        @_member = { <<member>> <<susp>> }
        @_vote_running = { check_variable = { global.@_vote > 0 } }
        @_is_president = { check_variable = { global.@_off_1 = THIS.id } }
        # May this country table something now? The president pays 25, the others 75.
        @_can_table = {
            @_member = yes
            custom_trigger_tooltip = { tooltip = mdr_org_no_vote_tt NOT = { @_vote_running = yes } }
            custom_trigger_tooltip = { tooltip = mdr_org_wait_tt NOT = { has_country_flag = @_table_cd } }
            <<breach>>
            OR = { has_political_power > 74.9 AND = { @_is_president = yes has_political_power > 24.9 } }
        }
        @_has_office = { OR = { <<offices>> } }
        @_candidate = { exists = yes is_subject = no <<cands>> NOT = { <<member>> } NOT = { has_country_flag = @_declined } NOT = { has_country_flag = @_suspended } }
        # It was in and is out: it left, Millennium Dawn took it out, or it is suspended. These may ask to come back.
        @_was_member = { OR = { has_country_flag = @_ex <<was_susp>> } NOT = { @_member = yes } }
        # A suspended one, only once the cause is over.
        @_may_ask = { <<cause>> }
        """, was_susp="has_country_flag = %s_suspended" % o.K if D.SUSP else "",
            cause="OR = { NOT = { has_country_flag = %s_suspended } AND = { %s } }" % (o.K, D.SUSP["back"]) if D.SUSP else "always = yes",
            member=D.MEMBER, susp="NOT = { has_country_flag = @_suspended }" if D.SUSP else "",
            breach="custom_trigger_tooltip = { tooltip = mdr_org_breach_tt check_variable = { @_b < 7 } }" if D.BREACH else "NOT = { has_country_flag = @_defaulted }",
            offices=" ".join(f"check_variable = {{ global.@_off_{i} = THIS.id }}" for i in o.offs), cands=tag_or(D.CANDS))
        if not D.SUSP:
            t = t.replace(f"NOT = {{ has_country_flag = {o.K}_suspended }}", "")
        else:
            t += o.T("@_suspendable = { @_member = yes OR = { check_variable = { @_b > 4.9 } <<now>> } }\n", now=D.SUSP.get("now", "has_elections = no"))
        for i in o.IDS:
            l = D.LAWS[i]
            body = f"NOT = {{ {o.inlaw(i)} }} "
            for g in l["req"]:
                k = f"{o.U}_REQ_" + "_".join(map(str, g))
                cond = " ".join(o.inlaw(r) for r in g)
                body += f"custom_trigger_tooltip = {{ tooltip = {k} {cond if len(g) == 1 else 'OR = { ' + cond + ' }'} }} "
                if k not in m.es:
                    m.loc(k, "Hace falta: §Y" + " o ".join(D.LAWS[r]["short"][0] for r in g) + "§!", "Requires: §Y" + " or ".join(D.LAWS[r]["short"][1] for r in g) + "§!")
            for x in l["excl"]:
                body += f"custom_trigger_tooltip = {{ tooltip = {o.U}_NOT_{x} NOT = {{ {o.inlaw(x)} }} }} "
                if f"{o.U}_NOT_{x}" not in m.es:
                    m.loc(f"{o.U}_NOT_{x}", f"No puede convivir con: §R{D.LAWS[x]['short'][0]}§!", f"Cannot coexist with: §R{D.LAWS[x]['short'][1]}§!")
            t += f"{o.K}_can_{i} = {{ {body} }}\n"
            deps = []
            for j in o.IDS:
                for g in D.LAWS[j]["req"]:
                    if i in g:
                        others = " ".join(f"NOT = {{ {o.inlaw(r)} }}" for r in g if r != i)
                        deps.append(f"NOT = {{ AND = {{ {o.inlaw(j)} {others} }} }}")
            dep = f"custom_trigger_tooltip = {{ tooltip = mdr_org_repeal_dep_tt {' '.join(deps)} }}" if deps else ""
            t += f"{o.K}_repeal_{i} = {{ {o.inlaw(i)} {dep} }}\n"
        t += o.T(getattr(D, "TRIGGERS", ""))
        m.write(f"common/scripted_triggers/{o.K}_triggers.txt", t)

    # ================================================ effects
    def rule_block(o):
        """Which votes pass, by the first rule in force."""
        test = {
            "consensus": "check_variable = { global.@_no^num = 0 } check_variable = { global.@_yes^num > 1 }",
            "minus2": "check_variable = { global.@_no^num < 3 } check_variable = { global.@_yes^num > 4 }",
            "two_thirds": "check_variable = { @_y3 > @_n2 } check_variable = { global.@_yes^num > 1 }",
            "majority": "check_variable = { global.@_yes^num > global.@_no^num } check_variable = { global.@_yes^num > 1 }",
        }
        out = "" if all(k != "two_thirds" for _l, k in o.D.RULES) else "set_temp_variable = { @_y3 = { value = global.@_yes^num add = 0.01 } } set_temp_variable = { @_n2 = { value = global.@_no^num multiply = 2 } }\n"
        for n, (law, kind) in enumerate(o.D.RULES):
            cond = o.inlaw(law) if law else "always = yes"
            out += f"{'if' if n == 0 else 'else_if'} = {{ limit = {{ {cond} }} if = {{ limit = {{ {test[kind]} }} set_global_flag = @_last_passed }} }}\n"
        return out

    def handover_term(o, y, mo):
        """Months already gone since the last handover, for a start in month mo."""
        left = (o.D.HANDOVER - mo) % 12 or 12
        return 12 - left

    def rotation(o):
        """Real chair of the year; if it cannot, or the table is over, the next member in the usual order."""
        D = o.D
        idx = {t: n + 1 for n, t in enumerate(D.ROTATION)}
        real = "".join(f"{'if' if n == 0 else 'else_if'} = {{ limit = {{ check_variable = {{ @_y = {y} }} country_exists = {t} {t} = {{ @_member = yes }} }} "
                       f"set_temp_variable = {{ @_found_it = 1 }} " + (f"set_variable = {{ global.@_rot = {idx[t]} }} " if t in idx else "") + f"{t} = {{ @_take_presidency = yes }} }}\n"
                       for n, (y, t) in enumerate(sorted(D.CHAIRS.items())))
        step = "\n".join(f"if = {{ limit = {{ check_variable = {{ @_found_it = 0 }} check_variable = {{ global.@_rot < {n + 1} }} country_exists = {t} {t} = {{ @_member = yes }} }} "
                         f"set_temp_variable = {{ @_found_it = 1 }} set_variable = {{ global.@_rot = {n + 1} }} {t} = {{ @_take_presidency = yes }} }}" for n, t in enumerate(D.ROTATION))
        return real, step

    def effects(o):
        D, K, m, IDS, LAWS = o.D, o.K, o.m, o.IDS, o.D.LAWS
        F = D.FUND
        real, step = o.rotation()
        recalc = " ".join(f"set_variable = {{ global.@_m_{k} = 0 }}" for k in o.USED)
        for i in IDS:
            if LAWS[i]["mods"]:
                own = f"NOT = {{ has_global_flag = @_md_{i} }}" if LAWS[i]["md"] else ""
                recalc += f" if = {{ limit = {{ {o.inlaw(i)} {own} }} " + " ".join(f"add_to_variable = {{ global.@_m_{k} = {v} }}" for k, v in LAWS[i]["mods"].items()) + " }"
        md = "\n".join(f"if = {{ limit = {{ NOT = {{ {o.inlaw(i)} }} {LAWS[i]['md']} }} add_to_array = {{ global.@_laws = {i} }} set_global_flag = @_md_{i} set_temp_variable = {{ @_new = 1 }} {LAWS[i]['on']} "
                       f"log = \"[GetDateText]: MDR ORG {D.FILE}: law {i} came in through Millennium Dawn\" }}" for i in IDS if LAWS[i]["md"])
        lean = []
        for i in IDS:
            l = LAWS[i]
            b = f"set_temp_variable = {{ @_s = {47 + l['hard']} }} "
            if l["lean"][0]:
                b += f"if = {{ limit = {{ has_government = democratic }} subtract_from_temp_variable = {{ @_s = {l['lean'][0]} }} }} "
            if l["lean"][1]:
                b += f"if = {{ limit = {{ OR = {{ has_government = communism has_government = nationalist }} }} subtract_from_temp_variable = {{ @_s = {l['lean'][1]} }} }} "
            for t, v in l["tags"].items():
                b += f"if = {{ limit = {{ original_tag = {t} }} subtract_from_temp_variable = {{ @_s = {v} }} }} "
            if l["hist"] not in (None, "start"):
                b += f"if = {{ limit = {{ {HIST} date > {l['hist']} }} set_temp_variable = {{ @_s = 0 }} }} "
            lean.append((i, b))
        joins20 = [(d, t, l) for d, t, l in D.JOINS]
        joins_vote = " ".join(f"if = {{ limit = {{ {HIST} date > {d} check_variable = {{ global.@_target = {t}.id }} }} set_temp_variable = {{ @_s = 0 }} }}" for d, t, _ in joins20)
        enact = [(i, f"add_to_array = {{ global.@_laws = {i} }} {LAWS[i]['on']} " + (o.each(o.add_c(LAWS[i]["c"])) if LAWS[i]["c"] else "")) for i in IDS]
        repeal = [(200 + i, f"remove_from_array = {{ global.@_laws = {i} }} {LAWS[i]['off']}") for i in IDS]
        big = [i for i in IDS if LAWS[i]["big"]]
        dated = sorted((ymd(l["hist"]), i) for i, l in LAWS.items() if l["hist"] not in (None, "start"))
        hist_laws = "\n".join(f"if = {{ limit = {{ check_variable = {{ @_id = 0 }} date > {LAWS[i]['hist']} NOT = {{ has_global_flag = @_rej_{i} }} @_can_{i} = yes }} set_temp_variable = {{ @_id = {i} }} }}" for _d, i in dated)
        hist_joins = "\n".join(f"if = {{ limit = {{ check_variable = {{ @_id = 0 }} date > {d} {o.inlaw(l) if l else ''} country_exists = {t} {t} = {{ @_candidate = yes }} NOT = {{ has_global_flag = @_rejt_{t} }} }} "
                               f"set_variable = {{ global.@_target = {t}.id }} set_temp_variable = {{ @_id = 92 }} }}" for d, t, l in sorted(joins20, key=lambda j: ymd(j[0])))
        dyn = " ".join(f"{max(3, 40 - LAWS[i]['hard'])} = {{ modifier = {{ factor = 0 OR = {{ NOT = {{ @_can_{i} = yes }} has_global_flag = @_rej_{i} }} }} "
                       + (f"modifier = {{ factor = 0 NOT = {{ date > {max(2000, ymd(LAWS[i]['hist'])[0] - 3)}.1.1 }} }} " if LAWS[i]["hist"] else f"modifier = {{ factor = 0 NOT = {{ date > {getattr(D, 'DREAM', 2012)}.1.1 }} }} ")
                       + f"set_temp_variable = {{ @_id = {i} }} }}" for i in IDS if LAWS[i]["hist"] != "start")

        t = """
        # ---- window refresh ----
        @_touch = {
            set_variable = { global.@_left = global.@_vote_end }
            subtract_from_variable = { global.@_left = global.num_days }
            clamp_variable = { var = global.@_left min = 0 max = 30 }
            mdr_org_touch = yes
        }
        """
        # ---- foundation
        zero = " ".join(f"set_variable = {{ global.@_off_{i} = 0 }}" for i in D.OFFICES)
        first = " ".join(f"add_to_array = {{ global.@_laws = {i} }}" for i in IDS if LAWS[i]["hist"] == "start")
        y0, m0 = (2000, 1) if not D.BORN else D.BORN.get("term") or ymd(D.BORN["date"])[:2]
        t += """
        # ---- foundation: laws in force that day, starting values and the first president ----
        @_found = {
            if = { limit = { NOT = { @_on = yes } }
                set_global_flag = @_founded
                <<first>> <<zero>>
                set_variable = { global.@_vote = 0 } set_variable = { global.@_bank = 0 } set_variable = { global.@_rot = 0 } <<cr>>
                set_variable = { global.@_term = <<term>> }
                @_sync = yes
                @_recalc = yes
                set_temp_variable = { @_year_back = <<back>> }
                if = { limit = { mdr_start_2020 = yes } set_temp_variable = { @_year_back = <<back20>> } }
                @_rotate = yes
                log = "[GetDateText]: MDR ORG <<file>>: founded with [?global.@_mem^num|0] members"
            }
        }
        """.replace("<<back>>", str(int(m0 < D.HANDOVER))).replace("<<back20>>", str(int(8 < D.HANDOVER))).replace("<<cr>>", "set_variable = { global.@_crisis = 0 }" if D.CRISIS else "").replace("<<first>>", first).replace("<<zero>>", zero).replace("<<term>>", str(o.handover_term(y0, m0))).replace("<<file>>", D.FILE)
        if D.BORN:
            ask = "random_country = { @_found_join = yes }" if D.BORN.get("quiet") else "\n".join(f"if = {{ limit = {{ country_exists = {tg} }} {tg} = {{ if = {{ limit = {{ is_ai = yes }} @_found_join = yes }} else = {{ country_event = {{ id = {K}.9 }} }} }} }}" for tg in D.BORN["tags"].split())
            t += """
            # It does not exist in 2000. Millennium Dawn's own content may create it earlier; if not, it is born on its real date.
            @_start = {
                if = { limit = { NOT = { @_on = yes } }
                    # A 2020 game saved before this system existed: it starts as on 17 August 2020.
                    if = { limit = { mdr_start_2020 = yes } @_2020 = yes }
                    else_if = { limit = { <<by>> } @_found = yes }
                    else_if = { limit = { date > <<date>> NOT = { has_global_flag = @_asked } } set_global_flag = @_asked <<ask>> }
                }
            }
            @_found_join = { <<eff>> }
            """.replace("<<by>>", D.BORN["by"]).replace("<<date>>", D.BORN["date"]).replace("<<ask>>", ask).replace("<<eff>>", D.BORN["eff"])
        else:
            t += """
            # A 2020 game saved before this system existed starts as on 17 August 2020.
            @_start = { if = { limit = { NOT = { @_on = yes } } if = { limit = { mdr_start_2020 = yes } @_2020 = yes } else = { @_found = yes } } }
            """

        # ---- countries
        init = "\n".join(f"{'if' if n == 0 else 'else_if'} = {{ limit = {{ original_tag = {tg} }} set_variable = {{ @_c = {v} }} }}" for n, (tg, v) in enumerate(D.INIT.items()))
        leave_off = " ".join(f"if = {{ limit = {{ check_variable = {{ global.@_off_{i} = THIS.id }} }} @_vacate_{i} = yes }}" for i in o.offs)
        toggles = " ".join(f"if = {{ limit = {{ has_idea = {g['idea']} }} remove_ideas = {g['idea']} }}" for g in F["toggles"])
        auto = ""
        if D.SUSP and D.SUSP.get("auto"):
            auto = "if = { limit = { exists = yes NOT = { has_country_flag = @_left_for_good } NOT = { has_country_flag = @_suspended } } set_country_flag = @_suspended set_country_flag = @_by_md set_variable = { @_out = 0 } add_to_array = { global.@_susp = THIS } add_ideas = @_suspended_idea country_event = { id = @.10 } }"
        unmark = ""
        if D.SUSP:
            unmark = "for_each_scope_loop = { array = global.@_susp if = { limit = { has_country_flag = @_by_md <<m>> } @_unmark = yes } }".replace("<<m>>", D.MEMBER) if D.SUSP.get("auto") else ""
        t += """
        # Country scope: first values. Commitment, 0 to 100: how much each government believes in the organisation.
        @_init_country = {
            if = { limit = { NOT = { has_country_flag = @_known } }
                set_country_flag = @_known
                set_variable = { @_c = 50 } set_variable = { @_b = 0 } set_variable = { @_debt = 0 }
                <<init>>
                add_to_array = { global.@_ever = THIS }
            }
        }

        # Our list of members with a vote, taken from Millennium Dawn's array. Whoever left loses the modifier, the offices and the ballots.
        @_sync = {
            <<dedupe>>
            <<unmark>>
            for_each_scope_loop = { array = <<src>>
                if = { limit = { exists = yes @_member = yes NOT = { is_in_array = { array = global.@_mem value = THIS } } }
                    add_to_array = { global.@_mem = THIS }
                    @_init_country = yes
                    <<back_in>>
                    clr_country_flag = @_declined
                    clr_country_flag = @_ex
                    clr_country_flag = @_left_for_good
                    if = { limit = { NOT = { has_dynamic_modifier = { modifier = @_modifier } } } add_dynamic_modifier = { modifier = @_modifier } }
                }
            }
            for_each_scope_loop = { array = global.@_ever
                if = { limit = { is_in_array = { array = global.@_mem value = THIS } OR = { exists = no NOT = { @_member = yes } } }
                    remove_from_array = { array = global.@_mem value = THIS }
                    @_drop_perks = yes
                    <<auto>>
                    if = { limit = { exists = yes <<not_susp>> } set_country_flag = @_ex }
                }
            }
            @_shares = yes
            @_doors = yes
        }
        @_door_in = {
            <<partner>>
            if = { limit = { @_candidate = yes } add_to_array = { global.@_door = THIS } }
        }
        # Who is at the door: suspended members and candidates (Council tab), and partners without a vote (third tab).
        @_doors = {
            clear_array = global.@_door
            <<clear_par>>
            <<door_susp>>
            <<door_c>>
        }

        @_drop_perks = {
            if = { limit = { has_dynamic_modifier = { modifier = @_modifier } } remove_dynamic_modifier = { modifier = @_modifier } }
            <<leave_off>>
            if = { limit = { has_idea = @_office_1 } remove_ideas = @_office_1 }
            <<toggles>>
            @_unvote = yes
        }

        # Population, share, average commitment and the support a joint declaration would get.
        @_shares = {
            set_variable = { global.@_pop = 0 } set_variable = { global.@_avg = 0 } set_variable = { global.@_support = 0 }
            for_each_scope_loop = { array = global.@_mem
                add_to_variable = { global.@_pop = THIS.population_total_m }
                add_to_variable = { global.@_avg = THIS.@_c }
                if = { limit = { check_variable = { @_c > 46.9 } } add_to_variable = { global.@_support = 100 } }
            }
            if = { limit = { check_variable = { global.@_mem^num > 0 } check_variable = { global.@_pop > 0 } }
                divide_variable = { global.@_avg = global.@_mem^num }
                divide_variable = { global.@_support = global.@_mem^num }
                for_each_scope_loop = { array = global.@_mem set_variable = { @_share = { value = population_total_m multiply = 100 divide = global.@_pop } } }
            }
        }
        @_c_add = { @_init_country = yes add_to_variable = { @_c = @_add } clamp_variable = { var = @_c min = 3 max = 97 } }
        @_b_add = { @_init_country = yes add_to_variable = { @_b = @_add } clamp_variable = { var = @_b min = 0 max = 12 } }

        # The laws in force add up into one modifier. Also what the Council tab offers: laws to table, then laws to repeal (200 + law).
        @_recalc = { <<recalc>>
            clear_array = global.@_offer
            <<offer>>
            for_each_scope_loop = { array = global.@_mem force_update_dynamic_modifier = yes }
        }

        # ---- presidency ----
        # @_year_back is 1 when the year's handover has not come yet (only when it is founded); otherwise it is not set and counts as 0.
        @_rotate = {
            if = { limit = { check_variable = { global.@_off_1 > 0 } } var:global.@_off_1 = { if = { limit = { has_idea = @_office_1 } remove_ideas = @_office_1 } } }
            set_variable = { global.@_off_1 = 0 }
            set_temp_variable = { @_found_it = 0 }
            set_temp_variable = { @_y = { value = global.year subtract = @_year_back } }
            <<real>>
            <<step>>
            if = { limit = { check_variable = { @_found_it = 0 } check_variable = { global.@_rot > 0 } }
                set_variable = { global.@_rot = 0 }
                <<step>>
            }
            @_touch = yes
        }
        @_take_presidency = {
            set_variable = { global.@_off_1 = THIS.id }
            if = { limit = { NOT = { has_idea = @_office_1 } } add_ideas = @_office_1 }
            if = { limit = { has_global_flag = @_first_term } country_event = { id = @.5 days = 3 } }
            set_global_flag = @_first_term
        }
        """
        door_c = "\n".join(f"if = {{ limit = {{ country_exists = {tg} }} {tg} = {{ @_door_in = yes }} }}" for tg in dict.fromkeys((D.CANDS + " " + getattr(D, "PARS", "")).split()))
        for a, b in (("init", init), ("src", D.SRC), ("dedupe", getattr(D, "DEDUPE", "")), ("unmark", unmark), ("auto", auto), ("leave_off", leave_off), ("toggles", toggles),
                     ("door_susp", "for_each_scope_loop = { array = global.@_susp add_to_array = { global.@_door = THIS } }" if D.SUSP else ""), ("door_c", door_c), ("clear_par", "clear_array = global.@_par" if D.PARTNER else ""), ("back_in", "clr_country_flag = @_left_for_good" if auto else ""), ("partner", f"if = {{ limit = {{ {D.PARTNER} }} add_to_array = {{ global.@_par = THIS }} }}" if D.PARTNER else ""), ("recalc", recalc),
                     ("offer", " ".join(f"if = {{ limit = {{ @_can_{i} = yes }} add_to_array = {{ global.@_offer = {i} }} }}" for i in IDS) + " " + " ".join(f"if = {{ limit = {{ @_repeal_{i} = yes }} add_to_array = {{ global.@_offer = {200 + i} }} }}" for i in IDS)),
                     ("real", real), ("step", step)):
            t = t.replace(f"<<{a}>>", str(b))

        # ---- offices
        t += "# ---- offices: two years each ----\n" + "\n".join(
            f"@_take_{i} = {{ set_variable = {{ global.@_off_{i} = THIS.id }} set_variable = {{ global.@_offm_{i} = 24 }} add_ideas = @_office_{i} }}\n"
            f"@_vacate_{i} = {{ if = {{ limit = {{ check_variable = {{ global.@_off_{i} > 0 }} }} var:global.@_off_{i} = {{ if = {{ limit = {{ has_idea = @_office_{i} }} remove_ideas = @_office_{i} }} }} }} set_variable = {{ global.@_off_{i} = 0 }} set_variable = {{ global.@_offm_{i} = 0 }} }}"
            for i in o.offs) + "\n"
        office_month = ""
        for i in o.offs:
            f = D.OFFICES[i]
            office_month += f"""if = {{ limit = {{ check_variable = {{ global.@_off_{i} > 0 }} }}
                subtract_from_variable = {{ global.@_offm_{i} = 1 }}
                if = {{ limit = {{ OR = {{ check_variable = {{ global.@_offm_{i} < 1 }} var:global.@_off_{i} = {{ NOT = {{ @_member = yes }} }} }} }} @_vacate_{i} = yes }} }}
            else_if = {{ limit = {{ {o.inlaw(f['law']) if f['law'] else 'always = yes'} }}
                subtract_from_variable = {{ global.@_offm_{i} = 1 }}
                # Vacant for three months: an AI member runs and gets it. The first holder is the real one when it is an AI.
                if = {{ limit = {{ check_variable = {{ global.@_offm_{i} < -2 }} }}
                    if = {{ limit = {{ NOT = {{ has_global_flag = @_first_{i} }} {f['first']} = {{ exists = yes is_ai = yes @_member = yes NOT = {{ @_has_office = yes }} }} }} {f['first']} = {{ @_take_{i} = yes }} }}
                    else = {{ random_scope_in_array = {{ array = global.@_mem limit = {{ is_ai = yes NOT = {{ @_has_office = yes }} check_variable = {{ @_b < 5 }} check_variable = {{ @_c > 41 }} }} @_take_{i} = yes }} }}
                    set_global_flag = @_first_{i} }} }}
            """
        t += """
        # Candidate scope; @_odds is shown in the tooltip, @_sup is the support a declaration of ours would get.
        @_odds_calc = {
            set_variable = { @_odds = { value = @_c multiply = 0.61 add = 23 subtract = { value = @_b multiply = 7 } } }
            set_variable = { @_sup = global.@_support }
            if = { limit = { @_is_president = yes } add_to_variable = { @_odds = 9 } add_to_variable = { @_sup = 7 } }
            clamp_variable = { var = @_odds min = 3 max = 93 }
            clamp_variable = { var = @_sup min = 0 max = 100 }
        }
        @_run = {
            add_political_power = -43
            @_odds_calc = yes
            clr_country_flag = @_won
            set_temp_variable_to_random = { var = @_dice min = 0 max = 100 }
            if = { limit = { check_variable = { @_dice < @_odds } } set_country_flag = @_won }
            else = { set_country_flag = { flag = @_run_cd days = 180 value = 1 } }
        }
        @_retire = { <<leave_off>> set_country_flag = { flag = @_run_cd days = 180 value = 1 } add_political_power = -11 @_touch = yes }

        # ---- votes ----
        # Proposer scope; input temp variable @_id: a law, 200 + law to repeal it, 90 suspend, 91 readmit, 92 admit (global.@_target).
        @_table = {
            if = { limit = { @_is_president = yes } add_political_power = -25 }
            else = { add_political_power = -75 }
            set_country_flag = { flag = @_table_cd days = 120 value = 1 }
            @_open_vote = yes
        }
        @_open_vote = {
            set_variable = { global.@_vote = @_id }
            set_variable = { global.@_vote_by = THIS.id }
            set_variable = { global.@_vote_end = global.num_days }
            add_to_variable = { global.@_vote_end = 30 }
            clear_array = global.@_yes
            clear_array = global.@_no
            log = "[GetDateText]: [THIS.GetName]: MDR ORG <<file>> vote opened, id [?global.@_vote]"
            for_each_scope_loop = { array = global.@_mem
                if = { limit = { check_variable = { global.@_vote_by = THIS.id } } add_to_array = { global.@_yes = THIS } }
                else_if = { limit = { check_variable = { global.@_vote > 89 } check_variable = { global.@_vote < 93 } check_variable = { global.@_target = THIS.id } } }
                else_if = { limit = { is_ai = yes } @_ai_vote = yes }
                else = { country_event = { id = @.1 } }
            }
            country_event = { id = @.2 days = 30 }
            @_touch = yes
        }
        @_unvote = {
            if = { limit = { is_in_array = { array = global.@_yes value = THIS } } remove_from_array = { array = global.@_yes value = THIS } }
            if = { limit = { is_in_array = { array = global.@_no value = THIS } } remove_from_array = { array = global.@_no value = THIS } }
        }
        @_vote_yes = { @_unvote = yes if = { limit = { @_vote_running = yes @_member = yes } add_to_array = { global.@_yes = THIS } } @_touch = yes }
        @_vote_no = { @_unvote = yes if = { limit = { @_vote_running = yes @_member = yes } add_to_array = { global.@_no = THIS } } @_touch = yes }

        # AI member scope. @_s is the commitment it needs: 47 plus the resistance of the law, less the lean of its government.
        # With historical events on, a decision whose real date has passed always gets the vote. Close to the line it abstains.
        @_ai_vote = {
            set_temp_variable = { @_s = 47 }
            if = { limit = { check_variable = { global.@_target > 0 } } var:global.@_target = { save_event_target_as = @_ev_target } }
            var:global.@_vote_by = { save_event_target_as = @_ev_by }
            set_temp_variable = { @_v = global.@_vote }
            <<lean>>
            if = { limit = { check_variable = { @_v > 199 } } set_temp_variable = { @_s = 53 } }
            <<ai90>>
            if = { limit = { check_variable = { @_v = 92 } }
                set_temp_variable = { @_s = 51 }
                if = { limit = { has_opinion = { target = event_target:@_ev_target value > 40 } } subtract_from_temp_variable = { @_s = 19 } }
                if = { limit = { has_opinion = { target = event_target:@_ev_target value < -20 } } add_to_temp_variable = { @_s = 23 } }
                if = { limit = { has_war_with = event_target:@_ev_target } add_to_temp_variable = { @_s = 100 } }
                <<joins_vote>>
            }
            # Who asks matters.
            if = { limit = { check_variable = { @_s > 0 } }
                if = { limit = { has_opinion = { target = event_target:@_ev_by value > 25 } } subtract_from_temp_variable = { @_s = 7 } }
                if = { limit = { has_opinion = { target = event_target:@_ev_by value < -25 } } add_to_temp_variable = { @_s = 13 } }
            }
            set_temp_variable = { @_w = { value = @_c subtract = @_s } }
            if = { limit = { check_variable = { @_v > 199 } } multiply_temp_variable = { @_w = -1 } }
            if = { limit = { check_variable = { @_w > 0 } } add_to_array = { global.@_yes = THIS } }
            else_if = { limit = { check_variable = { @_w < -11 } } add_to_array = { global.@_no = THIS } }
        }

        # Any scope, 30 days after the vote opened (event @.2; the monthly pass is the safety net).
        @_resolve = {
            if = { limit = { @_vote_running = yes NOT = { check_variable = { global.@_vote_end > global.num_days } } }
                set_variable = { global.@_last = global.@_vote }
                set_variable = { global.@_last_yes = global.@_yes^num }
                set_variable = { global.@_last_no = global.@_no^num }
                clr_global_flag = @_last_passed
                <<rule>>
                set_temp_variable = { @_v = global.@_vote }
                set_variable = { global.@_vote = 0 }
                if = { limit = { has_global_flag = @_last_passed } @_enact = yes }
                else = {
                    @_reject = yes
                    # Who asked to come back is not a member: it gets the answer here.
                    if = { limit = { check_variable = { @_v > 90 } check_variable = { @_v < 93 } }
                        var:global.@_target = { if = { limit = { is_ai = no @_was_member = yes } country_event = { id = @.3 } } }
                    }
                }
                log = "[GetDateText]: MDR ORG <<file>> vote [?global.@_last] closed: yes [?global.@_last_yes], no [?global.@_last_no]"
                for_each_scope_loop = { array = global.@_mem if = { limit = { is_ai = no } country_event = { id = @.3 } } }
                clear_array = global.@_yes
                clear_array = global.@_no
                @_touch = yes
            }
        }
        # A failed law is not tabled again by the AI for two years.
        @_reject = {
            for_each_scope_loop = { array = global.@_no var:global.@_vote_by = { add_opinion_modifier = { target = PREV modifier = mdr_org_vetoed } } }
            <<rej>>
        }
        @_enact = {
            <<enact>>
            <<repeal>>
            <<en90>>
            if = { limit = { check_variable = { @_v = 92 } } var:global.@_target = { country_event = { id = @.7 days = 1 } } }
            if = { limit = { check_variable = { @_v < 90 } }
                for_each_scope_loop = { array = global.@_yes set_temp_variable = { @_add = 1 } @_c_add = yes }
                for_each_scope_loop = { array = global.@_no set_temp_variable = { @_add = -4 } @_c_add = yes }
            }
            <<big>>
            @_recalc = yes
            @_shares = yes
        }
        # The candidate said yes: Millennium Dawn's own effect takes it in.
        @_admit = {
            <<join>>
            clr_country_flag = @_declined
            for_each_scope_loop = { array = global.@_mem if = { limit = { NOT = { tag = PREV } } add_opinion_modifier = { target = PREV modifier = mdr_org_partner } } }
            @_sync = yes
            @_recalc = yes
            @_touch = yes
            log = "[GetDateText]: [THIS.GetName]: MDR ORG <<file>>: new member"
        }
        # Former or suspended member: asks to come back. It is voted like any admission; if nobody is left, it walks in.
        @_ask_back = {
            add_political_power = -75
            set_country_flag = { flag = @_ex_cd days = 180 value = 1 }
            clr_country_flag = @_declined
            set_variable = { global.@_target = THIS.id }
            <<ask>>
            @_touch = yes
        }
        # Leaving. The way back is @_ask_back.
        @_leave = {
            add_political_power = -100
            add_stability = -0.031
            for_each_scope_loop = { array = global.@_mem if = { limit = { NOT = { tag = ROOT } } add_opinion_modifier = { target = ROOT modifier = mdr_org_insulted } set_temp_variable = { @_add = -2 } @_c_add = yes } }
            <<leave>>
            set_country_flag = @_ex
            set_country_flag = { flag = @_ex_cd days = 180 value = 1 }
            random_scope_in_array = { array = global.@_mem limit = { NOT = { tag = ROOT } } news_event = { id = @.6 days = 1 } }
            @_sync = yes
            @_touch = yes
        }
        """
        ai90 = en90 = ""
        if D.SUSP:
            ai90 = """
            # Suspension: breaches of the accused, and whether it is a friend. Readmission: whether the cause is over.
            if = { limit = { check_variable = { @_v = 90 } }
                set_temp_variable = { @_s = 71 }
                var:global.@_target = { set_temp_variable = { @_w = @_b } }
                multiply_temp_variable = { @_w = 6 }
                subtract_from_temp_variable = { @_s = @_w }
                if = { limit = { var:global.@_target = { NOT = { AND = { <<back>> } } } } subtract_from_temp_variable = { @_s = 17 } }
                if = { limit = { has_opinion = { target = event_target:@_ev_target value > 40 } } add_to_temp_variable = { @_s = 19 } }
                if = { limit = { has_opinion = { target = event_target:@_ev_target value < -20 } } subtract_from_temp_variable = { @_s = 13 } }
            }
            if = { limit = { check_variable = { @_v = 91 } }
                set_temp_variable = { @_s = 31 }
                if = { limit = { var:global.@_target = { NOT = { AND = { <<back>> } } } } add_to_temp_variable = { @_s = 47 } }
                if = { limit = { var:global.@_target = { has_country_flag = @_wants_back } } subtract_from_temp_variable = { @_s = 11 } }
            }""".replace("<<back>>", D.SUSP["back"])
            en90 = "if = { limit = { check_variable = { @_v = 90 } } var:global.@_target = { @_suspend = yes } } if = { limit = { check_variable = { @_v = 91 } } var:global.@_target = { @_readmit = yes } }"
            t += """
            # ---- suspension ----
            @_suspend = {
                if = { limit = { @_member = yes }
                    set_country_flag = @_suspended
                    add_to_array = { global.@_susp = THIS }
                    set_variable = { global.@_last_target = THIS.id }
                    set_variable = { @_out = 0 }
                    <<eff>>
                    add_ideas = @_suspended_idea
                    @_sync = yes
                    country_event = { id = @.10 }
                    news_event = { id = @.12 days = 1 }
                    @_touch = yes
                }
            }
            @_unmark = {
                clr_country_flag = @_suspended clr_country_flag = @_wants_back clr_country_flag = @_by_md clr_country_flag = @_long
                if = { limit = { is_in_array = { array = global.@_susp value = THIS } } remove_from_array = { array = global.@_susp value = THIS } }
                if = { limit = { has_idea = @_suspended_idea } remove_ideas = @_suspended_idea }
                set_variable = { @_b = 1 }
            }
            @_readmit = {
                if = { limit = { has_country_flag = @_suspended }
                    @_unmark = yes
                    <<ineff>>
                    @_sync = yes
                    country_event = { id = @.11 days = 1 }
                    @_touch = yes
                }
            }
            """.replace("<<eff>>", D.SUSP.get("eff", "")).replace("<<ineff>>", f"if = {{ limit = {{ NOT = {{ {D.MEMBER} }} }} {D.JOIN} }}")
        for a, b in (("lean", chain("@_v", lean)), ("ai90", ai90), ("en90", en90), ("joins_vote", joins_vote), ("rule", o.rule_block()), ("leave_off", leave_off),
                     ("rej", chain("@_v", [(i, f"set_global_flag = {{ flag = @_rej_{i} days = 730 value = 1 }}") for i in IDS if LAWS[i]["hist"] != "start"])
                      + ("if = { limit = { check_variable = { @_v = 92 } } " + chain("global.@_target", [(tg + ".id", f"set_global_flag = {{ flag = @_rejt_{tg} days = 730 value = 1 }}") for tg in sorted({j[1] for j in D.JOINS})]) + " }" if D.JOINS else "")),
                     ("enact", chain("@_v", enact)), ("repeal", chain("@_v", repeal)), ("join", D.JOIN),
                     ("ask", "if = { limit = { check_variable = { global.@_mem^num < 1 } } @_admit = yes }\n" + ("else_if = { limit = { has_country_flag = @_suspended } set_temp_variable = { @_id = 91 } @_open_vote = yes }\n" if D.SUSP else "") + "else = { set_temp_variable = { @_id = 92 } @_open_vote = yes }"),
                     ("not_susp", "NOT = { has_country_flag = @_suspended }" if D.SUSP else ""), ("leave", ("set_country_flag = @_left_for_good " if auto else "") + D.LEAVE), ("file", D.FILE),
                     ("big", ("if = { limit = { OR = { " + " ".join(f"check_variable = {{ @_v = {i} }}" for i in big) + " } } random_scope_in_array = { array = global.@_mem news_event = { id = @.4 days = 1 } } }") if big else "")):
            t = t.replace(f"<<{a}>>", str(b))

        # ---- campaigns, fund, actions
        t += """
        # ---- campaigns: @_dir is 1 (for) or -1 (against) ----
        @_campaign_home = {
            add_political_power = -31
            set_temp_variable_to_random = { var = @_dice min = 3 max = 8 }
            set_temp_variable = { @_add = { value = @_dice multiply = @_dir } }
            @_c_add = yes
            set_country_flag = { flag = @_camp_cd days = 120 value = 1 }
            @_shares = yes
            @_odds_calc = yes
            @_touch = yes
        }
        @_campaign_bloc = {
            add_political_power = -91
            for_each_scope_loop = { array = global.@_mem
                set_temp_variable_to_random = { var = @_dice min = 1 max = 5 }
                set_temp_variable = { @_add = { value = @_dice multiply = @_dir } }
                @_c_add = yes
                if = { limit = { NOT = { tag = ROOT } check_variable = { @_c < 41 } check_variable = { @_dir > 0 } } add_opinion_modifier = { target = ROOT modifier = mdr_org_vetoed } }
                if = { limit = { NOT = { tag = ROOT } check_variable = { @_c > 59 } check_variable = { @_dir < 0 } } add_opinion_modifier = { target = ROOT modifier = mdr_org_vetoed } }
            }
            set_country_flag = { flag = @_campb_cd days = 270 value = 1 }
            @_shares = yes
            @_odds_calc = yes
            @_touch = yes
        }

        # ---- fund, in billions ----
        @_fund_give = { <<give_m>> add_to_variable = { global.@_bank = <<give>> } add_to_variable = { @_given = <<give>> } set_temp_variable = { @_add = 2 } @_c_add = yes add_political_power = 5 set_country_flag = { flag = @_give_cd days = 90 value = 1 } @_touch = yes }
        @_fund_loan = {
            set_temp_variable = { @_w = <<loan>> }
            <<boss>>
            # A small economy gets a small loan: 4.7% of its GDP at most.
            set_temp_variable = { @_cap = { value = gdp_total multiply = 0.047 } }
            if = { limit = { check_variable = { @_w > @_cap } } set_temp_variable = { @_w = @_cap } }
            subtract_from_variable = { global.@_bank = @_w }
            set_temp_variable = { treasury_change = @_w }
            modify_treasury_effect = yes
            multiply_temp_variable = { @_w = <<rate>> }
            add_to_variable = { @_debt = @_w }
            @_touch = yes
        }
        @_fund_repay = {
            set_temp_variable = { treasury_change = { value = @_debt multiply = -1 } }
            modify_treasury_effect = yes
            add_to_variable = { global.@_bank = @_debt }
            set_variable = { @_debt = 0 }
            set_temp_variable = { @_add = -1 }
            @_b_add = yes
            @_touch = yes
        }
        @_default = {
            set_variable = { @_debt = 0 }
            set_temp_variable = { @_add = 3 }
            @_b_add = yes
            set_temp_variable = { @_add = -9 }
            @_c_add = yes
            set_country_flag = @_defaulted
            for_each_scope_loop = { array = global.@_mem if = { limit = { NOT = { tag = ROOT } } add_opinion_modifier = { target = ROOT modifier = mdr_org_insulted } } }
            @_touch = yes
        }
        """.replace("<<give_m>>", raw_money(-F["give"])).replace("<<give>>", str(F["give"])).replace("<<loan>>", str(F["loan"])).replace("<<rate>>", str(F.get("rate", 1.17))) \
            .replace("<<boss>>", f"if = {{ limit = {{ check_variable = {{ global.@_off_{F['boss']} = THIS.id }} check_variable = {{ global.@_bank > {F['loan'] * 2 - 0.01:.2f} }} }} set_temp_variable = {{ @_w = {F['loan'] * 2:.2f} }} }}" if F.get("boss") else "")
        t += "# ---- actions of the third tab ----\n"
        for a in D.ACTIONS:
            body = a["eff"]
            assert "ROOT" not in body, ("the AI acts from the monthly pass, where ROOT is somebody else: use PREV", o.K, a["id"])
            if a.get("sup"):
                body = f"if = {{ limit = {{ check_variable = {{ @_sup > 49.9 }} }} custom_effect_tooltip = mdr_org_decl_ok_tt {body} }} else = {{ add_political_power = -9 }}"
            t += f"@_act_{a['id']} = {{ add_political_power = -{a['cost']} set_country_flag = {{ flag = @_act_{a['id']}_cd days = {a['cd']} value = 1 }} @_odds_calc = yes {body} @_touch = yes }}\n"

        # ---- monthly
        crisis = ""
        if D.CRISIS:
            crisis = """
            # The member in the worst shape: civil war, capital lost, rebels, coup or collapse of order.
            set_variable = { global.@_crisis = 0 }
            set_temp_variable = { @_best = 30 }
            for_each_scope_loop = { array = global.@_mem
                set_temp_variable = { @_w = 0 }
                if = { limit = { has_civil_war = yes } add_to_temp_variable = { @_w = 47 } }
                if = { limit = { has_capitulated = yes } add_to_temp_variable = { @_w = 59 } }
                if = { limit = { has_war = yes any_enemy_country = { has_idea = non_state_actor } } add_to_temp_variable = { @_w = 31 } }
                if = { limit = { has_stability < 0.31 } add_to_temp_variable = { @_w = 19 } }
                if = { limit = { has_stability < 0.17 } add_to_temp_variable = { @_w = 13 } }
                if = { limit = { check_variable = { @_w > @_best } } set_temp_variable = { @_best = @_w } set_variable = { global.@_crisis = THIS.id } }
            }"""
        sh = ""
        if D.SUSP:
            # Only if what caused it happened in this game too: a junta, a war or no elections.
            why = "OR = { nationalist_military_junta_are_in_power = yes has_civil_war = yes has_elections = no }"
            for n, (a, b, tg) in enumerate(D.SUSP.get("hist", [])):
                sh += f"if = {{ limit = {{ {HIST} NOT = {{ has_global_flag = @_sh_{n} }} date > {a} date < {b} country_exists = {tg} {tg} = {{ is_ai = yes @_member = yes {why} }} }} set_global_flag = @_sh_{n} {tg} = {{ @_suspend = yes set_country_flag = @_long }} }}\n"
                sh += f"if = {{ limit = {{ has_global_flag = @_sh_{n} NOT = {{ has_global_flag = @_sb_{n} }} date > {b} country_exists = {tg} }} set_global_flag = @_sb_{n} {tg} = {{ clr_country_flag = @_long @_readmit = yes }} }}\n"
        grants = ""
        if D.GRANTS:
            gs = sorted(D.GRANTS, key=lambda g: ymd(g[0]))
            grants = "# Observers and partners of the real calendar, one a month as their date passes.\nif = { limit = { " + HIST + " }\n" + chain("global.@_g", [
                (n, f"if = {{ limit = {{ date > {d} }} set_variable = {{ global.@_g = {n + 1} }} if = {{ limit = {{ country_exists = {tg} {tg} = {{ is_ai = yes NOT = {{ {D.MEMBER} }} NOT = {{ {D.PARTNER} }} }} }} {tg} = {{ {e} }} }} }}") for n, (d, tg, e) in enumerate(gs)]) + "}\n"
        stories = "\n".join(story(f"@_s_{s[0]}", s[1], s[2], s[3], s[4], *(s[5:6])) for s in D.STORIES)
        target = "".join(f"{'if' if n == 0 else 'else_if'} = {{ limit = {{ {c} }} set_temp_variable = {{ @_add = {v} }} }}\n" for n, (c, v) in enumerate(D.TARGET))
        breach = "".join(f"{'if' if n == 0 else 'else_if'} = {{ limit = {{ {c} }} set_temp_variable = {{ @_add = {v} }} }}\n" for n, (c, v) in enumerate(D.BREACH or []))
        t += """
        # ---- monthly pass of the world: only the members are walked ----
        @_monthly_world = {
            @_start = yes
            set_temp_variable = { @_year_back = 0 }
            if = { limit = { @_on = yes check_variable = { <<src>>^num > 0 } }
                @_sync = yes
                <<md>>
                add_to_variable = { global.@_term = 1 }
                if = { limit = { check_variable = { global.@_term > 11.9 } } set_variable = { global.@_term = 0 } @_rotate = yes }
                else_if = { limit = { check_variable = { global.@_off_1 < 1 } } @_rotate = yes }
                else_if = { limit = { var:global.@_off_1 = { OR = { exists = no NOT = { @_member = yes } } } } @_rotate = yes }
                <<office_month>>
                <<crisis>>
                for_each_scope_loop = { array = global.@_mem @_monthly_member = yes }
                <<monthly>>
                <<sh>>
                <<grants>>
                if = { limit = { @_vote_running = yes } @_resolve = yes }
                else = { @_ai_table = yes }
                <<stories>>
                @_touch = yes
            }
        }

        @_monthly_member = {
            # Commitment drifts towards what its government is like.
            set_temp_variable = { @_add = 50 }
            <<target>>
            subtract_from_temp_variable = { @_add = @_c }
            multiply_temp_variable = { @_add = 0.017 }
            @_c_add = yes
            # Breaches: good conduct wears them off.
            set_temp_variable = { @_add = -0.07 }
            <<breach>>
            @_b_add = yes
            # Instalments: a thirtieth of the debt a month.
            if = { limit = { check_variable = { @_debt > 0.01 } }
                if = { limit = { check_variable = { treasury < 0 } NOT = { has_country_flag = @_late_cd } }
                    set_country_flag = { flag = @_late_cd days = 365 value = 1 }
                    country_event = { id = @.13 }
                }
                else = {
                    set_temp_variable = { @_w = { value = @_debt multiply = 0.033 } }
                    if = { limit = { check_variable = { @_w < 0.013 } } set_temp_variable = { @_w = @_debt } }
                    subtract_from_variable = { @_debt = @_w }
                    add_to_variable = { global.@_bank = @_w }
                    set_temp_variable = { treasury_change = { value = @_w multiply = -1 } }
                    modify_treasury_effect = yes
                }
            }
            <<fall>>
            if = { limit = { is_ai = yes } @_ai_monthly = yes }
        }

        # ---- AI: what a player does from the window, with the same costs ----
        @_ai_monthly = {
            if = { limit = { has_political_power > 120 NOT = { has_country_flag = @_camp_cd } has_war = no }
                random_list = {
                    93 = { }
                    4 = { modifier = { factor = 0 check_variable = { @_c < 57 } } modifier = { factor = 0 check_variable = { @_c > 73 } } set_temp_variable = { @_dir = 1 } @_campaign_home = yes }
                    3 = { modifier = { factor = 0 check_variable = { @_c > 43 } } modifier = { factor = 0 check_variable = { @_c < 31 } } set_temp_variable = { @_dir = -1 } @_campaign_home = yes }
                }
            }
            if = { limit = { <<fund_law>> }
                if = { limit = { check_variable = { treasury > <<rich>> } check_variable = { @_c > 52 } NOT = { has_country_flag = @_give_cd } } random = { chance = 7 @_fund_give = yes } }
                else_if = { limit = { check_variable = { treasury < 1 } check_variable = { @_debt < 0.5 } check_variable = { global.@_bank > <<loan_min>> } NOT = { has_country_flag = @_defaulted } <<loan_ok>> } random = { chance = 13 @_fund_loan = yes } }
                if = { limit = { check_variable = { @_debt > 0.01 } check_variable = { treasury > 23 } check_variable = { treasury > @_debt } } @_fund_repay = yes }
            }
            <<tog_ai>>
            <<act_ai>>
        }

        # What reaches the table when nobody is voting. Historical: the real decision in its real date. Dynamic: something possible, about twice a year.
        # The president tables it when it is an AI; otherwise any AI member does.
        @_ai_table = {
            set_temp_variable = { @_id = 0 }
            <<ai_susp>>
            # An AI that left or was taken out asks to come back about once a year, unless its government does not believe in this.
            for_each_scope_loop = { array = global.@_ever
                if = { limit = { check_variable = { @_id = 0 } exists = yes is_ai = yes has_country_flag = @_ex NOT = { @_member = yes } NOT = { has_country_flag = @_ex_cd } NOT = { has_country_flag = @_declined } is_subject = no has_war = no check_variable = { @_c > 39 } }
                    set_country_flag = { flag = @_ex_cd days = 410 value = 1 }
                    set_variable = { global.@_target = THIS.id }
                    set_temp_variable = { @_id = 92 }
                }
            }
            if = { limit = { <<hist>> }
                <<hist_joins>>
                <<hist_laws>>
            }
            else = { if = { limit = { check_variable = { @_id = 0 } } random = { chance = 17 random_list = { <<dyn>> } } } }
            if = { limit = { check_variable = { @_id > 0 } }
                if = { limit = { check_variable = { global.@_off_1 > 0 } var:global.@_off_1 = { is_ai = yes @_member = yes NOT = { AND = { check_variable = { @_id > 89 } check_variable = { @_id < 93 } check_variable = { global.@_target = THIS.id } } } } } var:global.@_off_1 = { @_open_vote = yes } }
                else = { random_scope_in_array = { array = global.@_mem limit = { is_ai = yes NOT = { AND = { check_variable = { @_id > 89 } check_variable = { @_id < 93 } check_variable = { global.@_target = THIS.id } } } } @_open_vote = yes } }
            }
        }
        """
        ai_susp = ""
        if D.SUSP:
            ai_susp = """
            # Suspended members come back once the cause is over, after a year at least.
            if = { limit = { check_variable = { global.@_susp^num > 0 } }
                for_each_scope_loop = { array = global.@_susp
                    add_to_variable = { @_out = 1 }
                    if = { limit = { exists = yes check_variable = { @_out > 11.9 } <<back>> NOT = { has_country_flag = @_long } check_variable = { @_id = 0 } }
                        set_variable = { @_out = 0 }
                        set_variable = { global.@_target = THIS.id }
                        set_temp_variable = { @_id = 91 }
                    }
                }
            }
            if = { limit = { check_variable = { @_id = 0 } NOT = { has_global_flag = @_susp_cd } }
                for_each_scope_loop = { array = global.@_mem
                    if = { limit = { check_variable = { @_b > 6.9 } check_variable = { @_id = 0 } } set_global_flag = { flag = @_susp_cd days = 540 value = 1 } set_variable = { global.@_target = THIS.id } set_temp_variable = { @_id = 90 } }
                }
            }""".replace("<<back>>", D.SUSP["back"])
        tog_ai = fall = ""
        for g in F["toggles"]:
            i = g["idea"]
            tog_ai += f"if = {{ limit = {{ {o.inlaw(g['law'])} NOT = {{ has_idea = {i} }} {g['ai']} {g.get('trig', '')} }} random = {{ chance = 9 add_ideas = {i} }} }}\n"
            if g.get("ai_off"):
                tog_ai += f"if = {{ limit = {{ has_idea = {i} {g['ai_off']} }} random = {{ chance = 7 remove_ideas = {i} }} }}\n"
            fall += f"if = {{ limit = {{ has_idea = {i} NOT = {{ {o.inlaw(g['law'])} }} }} remove_ideas = {i} }}\n"
        acts = [a for a in D.ACTIONS if a.get("ai")]
        act_ai = ""
        if acts:
            act_ai = "if = { limit = { has_political_power > 87 NOT = { has_country_flag = @_act_ai } } set_country_flag = { flag = @_act_ai days = 190 value = 1 } @_odds_calc = yes random_list = { 60 = { } " + " ".join(
                f"{a['ai'][0]} = {{ modifier = {{ factor = 0 NOT = {{ AND = {{ {o.inlaw(a['law']) if a['law'] else ''} {a.get('trig', '')} {a['ai'][1]} NOT = {{ has_country_flag = @_act_{a['id']}_cd }} {'check_variable = { @_sup > 49.9 }' if a.get('sup') else ''} }} }} }} @_act_{a['id']} = yes }}" for a in acts) + " } }"
        for a, b in (("src", D.SRC), ("md", ("set_temp_variable = { @_new = 0 }\n" + md + "\nif = { limit = { check_variable = { @_new > 0 } } @_recalc = yes }") if md else ""), ("office_month", office_month), ("crisis", crisis), ("monthly", D.MONTHLY), ("sh", sh), ("grants", grants), ("stories", stories),
                     ("target", target), ("breach", breach), ("fall", fall), ("fund_law", o.inlaw(F["law"]) if F["law"] else "always = yes"), ("rich", F.get("rich", 17)), ("loan_min", f"{F['loan'] + 0.1:.2f}"),
                     ("loan_ok", F.get("who", "")), ("tog_ai", tog_ai), ("act_ai", act_ai), ("ai_susp", ai_susp), ("hist", HIST), ("hist_joins", hist_joins), ("hist_laws", hist_laws), ("dyn", dyn)):
            t = t.replace(f"<<{a}>>", str(b))

        t += o.start20() + o.diag()
        t += """
        # Entry scope of a voter in the Council tab, ROOT the player: it changes sides (a favour paid in cash and political power).
        @_flip_do = {
            if = { limit = { is_in_array = { array = global.@_yes value = THIS } } @_unvote = yes add_to_array = { global.@_no = THIS } }
            else = { @_unvote = yes add_to_array = { global.@_yes = THIS } }
            <<plus>>
            ROOT = { add_political_power = -47 <<minus>> set_country_flag = { flag = @_flip_cd days = 30 value = 1 } @_touch = yes }
        }
        """.replace("<<plus>>", raw_money(0.3)).replace("<<minus>>", raw_money(-0.3))
        t += getattr(D, "EFFECTS", "")
        m.write(f"common/scripted_effects/{K}.txt", o.T(t))
        m.write(f"common/dynamic_modifiers/{K}_modifiers.txt", o.T(f"@_modifier = {{ icon = GFX_idea_{D.ICON} " + " ".join(f"{k} = global.@_m_{k}" for k in o.USED) + " }"),
                f"# The decisions in force, added up by {K}_recalc ({K}.txt).\n")
        o.L(f"{K}_modifier", "Normas {of}|Decisions {of}")

    # ---- 17 August 2020
    def start20(o):
        D, LAWS = o.D, o.D.LAWS
        past = [i for i in o.IDS if LAWS[i]["hist"] not in (None, "start") and past20(LAWS[i]["hist"])]
        o.past = past
        b = "\n".join(f"if = {{ limit = {{ NOT = {{ {o.inlaw(i)} }} }} add_to_array = {{ global.@_laws = {i} }} {LAWS[i]['on20']} }}" for i in past)
        if D.GRANTS:
            gs = [g for g in sorted(D.GRANTS, key=lambda g: ymd(g[0])) if past20(g[0])]
            b += "\n" + "\n".join(f"if = {{ limit = {{ country_exists = {tg} {tg} = {{ NOT = {{ {D.MEMBER} }} NOT = {{ {D.PARTNER} }} }} }} {tg} = {{ {e} }} }}" for d, tg, e in gs) + f"\nset_variable = {{ global.@_g = {len(gs)} }}"
        b += "\n" + " ".join(f"set_global_flag = @_s_{s[0]}" for s in D.STORIES if past20(s[1]))
        if D.SUSP:
            for n, (a, z, tg) in enumerate(D.SUSP.get("hist", [])):
                if past20(z):
                    b += f" set_global_flag = @_sh_{n} set_global_flag = @_sb_{n}"
                elif past20(a):
                    b += (f"\nset_global_flag = @_sh_{n} if = {{ limit = {{ country_exists = {tg} }} {tg} = {{ @_init_country = yes set_country_flag = @_suspended set_country_flag = @_long set_variable = {{ @_b = 7 }} "
                          f"if = {{ limit = {{ NOT = {{ is_in_array = {{ array = global.@_susp value = THIS }} }} }} add_to_array = {{ global.@_susp = THIS }} }} add_ideas = @_suspended_idea {D.SUSP.get('eff', '')} }} }}")
        b += "\n" + "\n".join(f"if = {{ limit = {{ country_exists = {tg} }} {tg} = {{ @_init_country = yes set_variable = {{ @_c = {v} }} }} }}" for tg, v in D.INIT20.items())
        b += "\n" + "\n".join(f"if = {{ limit = {{ country_exists = {f['now']} {f['now']} = {{ @_member = yes NOT = {{ has_idea = @_office_{i} }} }} }} {f['now']} = {{ @_take_{i} = yes }} set_variable = {{ global.@_offm_{i} = {f.get('left', 13)} }} }} set_global_flag = @_first_{i}"
                              for i, f in D.OFFICES.items() if i > 1 and f.get("now") and (not f["law"] or f["law"] in past or LAWS[f["law"]]["hist"] == "start"))
        return """
        # ---- 17 August 2020 start: everything already decided, without windows (called from mdr_orgs_2020) ----
        @_2020 = {
            @_found = yes
            set_variable = { global.@_bank = <<bank>> }
            <<b>>
            set_variable = { global.@_term = <<term>> }
            # Who really presided that day, when the summit of the year was late.
            if = { limit = { country_exists = <<chair>> NOT = { check_variable = { global.@_off_1 = <<chair>>.id } } <<chair>> = { @_member = yes } }
                if = { limit = { check_variable = { global.@_off_1 > 0 } } var:global.@_off_1 = { if = { limit = { has_idea = @_office_1 } remove_ideas = @_office_1 } } }
                clr_global_flag = @_first_term
                <<chair>> = { @_take_presidency = yes }
            }
            @_sync = yes
            @_recalc = yes
            <<extra>>
        }
        @_2020_check = {
            <<chk>>
        }
        """.replace("<<b>>", b).replace("<<bank>>", str(D.FUND.get("bank20", 0))).replace("<<chair>>", D.CHAIR20).replace("<<term>>", str(getattr(D, "TERM20", o.handover_term(2020, 8)))).replace("<<extra>>", getattr(D, "START20", "")).replace("<<chk>>", o.check20(past))

    def check20(o, past):
        D = o.D
        bad = lambda c, s: f"if = {{ limit = {{ {c} }} add_to_variable = {{ global.mdr_org_bad = 1 }} log = \"[GetDateText]: MDR 2020 ORG FALLA: {D.FILE}: {s}\" }}\n"
        t = bad("NOT = { @_on = yes }", "no esta fundada") + bad(f"check_variable = {{ global.@_mem^num < {D.COUNT20} }}", f"menos de {D.COUNT20} miembros ([?global.@_mem^num|0])")
        t += bad(f"NOT = {{ check_variable = {{ global.@_laws^num > {len(past) - 1} }} }}", f"faltan normas: hay [?global.@_laws^num|0] y ya se habian aprobado {len(past)}")
        t += bad(f"country_exists = {D.CHAIR20} NOT = {{ check_variable = {{ global.@_off_1 = {D.CHAIR20}.id }} }}", f"no preside {D.CHAIR20}")
        return t + f"log = \"[GetDateText]: MDR 2020 ORG {D.FILE}: [?global.@_mem^num|0] miembros, [?global.@_laws^num|0] normas, preside [?global.@_off_1.GetTag]\"\n"

    # ---- forced test of the 2000 start (make_orgs.py calls it on days 236 and 237)
    def diag(o):
        D = o.D
        ok = lambda c, s: f"if = {{ limit = {{ {c} }} log = \"MDR DIAG OK Organizaciones: {D.FILE}: {s} [GetDateText]\" }} else = {{ add_to_variable = {{ global.mdr_org_bad = 1 }} log = \"MDR DIAG FALLA Organizaciones: {D.FILE}: {s} [GetDateText]\" }}\n"
        order, done = [], set()
        while True:         # every law in an order that respects requirements, leaving out the second of two that exclude each other
            nxt = next((i for i in o.IDS if i not in done and not any(x in done for x in D.LAWS[i]["excl"]) and all(any(r in done for r in g) for g in D.LAWS[i]["req"])), None)
            if nxt is None:
                break
            done.add(nxt)
            order.append(nxt)
        o.diag_laws = len(order)
        found = "" if not D.BORN else f"if = {{ limit = {{ NOT = {{ @_on = yes }} }} {D.BORN['diag']} }}\n@_found = yes @_sync = yes\n" if D.BORN.get("diag") else "\n".join(f"if = {{ limit = {{ country_exists = {tg} NOT = {{ @_on = yes }} }} {tg} = {{ @_found_join = yes }} }}" for tg in D.BORN["tags"].split()) + "\n@_found = yes @_sync = yes\n"
        forced = "\n".join(f"if = {{ limit = {{ @_can_{i} = yes }} set_temp_variable = {{ @_v = {i} }} @_enact = yes }}" for i in order)
        a = """
        @_diag_1 = {
            log = "MDR DIAG PRUEBA Organizaciones: <<f>>"
            <<found>>
        """ + ok("@_on = yes check_variable = { global.@_mem^num > 1 }", "fundada y con miembros ([?global.@_mem^num|0])") + ok("check_variable = { global.@_off_1 > 0 }", "tiene presidencia ([?global.@_off_1.GetTag])") + """
            # A vote from beginning to end: the president tables the first law that can be tabled, everybody votes and it is counted at once.
            set_variable = { global.@_vote = 0 } clear_array = global.@_yes clear_array = global.@_no
            if = { limit = { check_variable = { global.@_offer^num > 0 } check_variable = { global.@_off_1 > 0 } }
                set_temp_variable = { @_id = global.@_offer^0 }
                var:global.@_off_1 = { @_open_vote = yes }
        """ + ok("check_variable = { global.@_yes^num > 0 }", "se abre una votacion ([?global.@_yes^num|0] a favor, [?global.@_no^num|0] en contra)") + """
                set_variable = { global.@_vote_end = 0 }
                var:global.@_off_1 = { @_resolve = yes }
        """ + ok("check_variable = { global.@_vote = 0 } check_variable = { global.@_last > 0 }", "la votacion se cuenta y se cierra") + """
            }
            <<forced>>
        """ + ok(f"check_variable = {{ global.@_laws^num > {len(order) - 1} }}", f"entran las {len(order)} normas compatibles ([?global.@_laws^num|0])") + """
            set_temp_variable = { @_year_back = 0 }
            @_rotate = yes
        """ + ok("check_variable = { global.@_off_1 > 0 }", "la presidencia rota ([?global.@_off_1.GetTag])") + """
            random_scope_in_array = { array = global.@_mem limit = { is_ai = yes }
                set_variable = { global.@_bank = 20 } set_variable = { @_debt = 0 }
                @_fund_loan = yes
        """ + ok("check_variable = { @_debt > 0 } check_variable = { global.@_bank < 20 }", "el fondo presta ([?@_debt|2])") + """
                @_fund_repay = yes
        """ + ok("check_variable = { @_debt < 0.01 }", "la deuda se cancela") + """
                @_ai_monthly = yes
            }
        }
        @_diag_2 = {
            @_monthly_world = yes
        """ + ok("check_variable = { global.@_mem^num > 1 }", "la pasada mensual no pierde miembros ([?global.@_mem^num|0])")
        if D.SUSP:
            a += """random_scope_in_array = { array = global.@_mem limit = { is_ai = yes NOT = { @_is_president = yes } } save_global_event_target_as = @_diag_t @_suspend = yes }
            """ + ok("event_target:@_diag_t = { has_country_flag = @_suspended NOT = { is_in_array = { array = global.@_mem value = THIS } } }", "se suspende a un miembro") + """
            event_target:@_diag_t = { @_readmit = yes }
            """ + ok("event_target:@_diag_t = { @_member = yes is_in_array = { array = global.@_mem value = THIS } }", "y vuelve") + "clear_global_event_target = @_diag_t\n"
        a += "}\n"
        return a.replace("<<f>>", D.FILE).replace("<<found>>", found).replace("<<forced>>", forced)

    # ================================================ ideas
    def ideas(o):
        D, m = o.D, o.m
        for i, f in D.OFFICES.items():
            es, en = f["name"]
            m.idea(f"{o.K}_office_{i}", f["pic"], f["mods"], f"{D.NAME[0]}: {es}", f"{D.NAME[1]}: {en}", *f["desc"])
        for g in D.FUND["toggles"]:
            m.idea(g["idea"].replace("@", o.K), g["pic"], g["mods"], *g["name"], *g["desc"])
        if D.SUSP:
            m.idea(f"{o.K}_suspended_idea", "generic_oppression", {"foreign_influence_modifier": -0.05, "political_power_factor": -0.05, "trade_opinion_factor": -0.05},
                   *[two(D.SUSP["idea"].split("//")[0])[x] for x in (0, 1)], *[two(D.SUSP["idea"].split("//")[1])[x] for x in (0, 1)])
        for iid, pic, mods, name, desc in getattr(D, "IDEAS", []):
            m.idea(f"{o.K}_{iid}", pic, mods, *two(name), *two(desc))
        m.write_ideas(f"{o.K}_ideas")

    # ================================================ texts
    def texts(o):
        D, m, C, U, K, IDS, LAWS = o.D, o.m, o.C, o.U, o.K, o.IDS, o.D.LAWS

        def vote_names(name, var, a="L", b="REP"):
            s = f"defined_text = {{ name = {name} "
            for i in IDS:
                s += f"text = {{ trigger = {{ check_variable = {{ {var} = {i} }} }} localization_key = {U}_{a}{i} }} text = {{ trigger = {{ check_variable = {{ {var} = {200 + i} }} }} localization_key = {U}_{b}{i} }} "
            for v in (90, 91, 92) if D.SUSP else (92,):
                s += f"text = {{ trigger = {{ check_variable = {{ {var} = {v} }} }} localization_key = {U}_V{v} }} "
            return s + f"text = {{ localization_key = {U}_V0 }} }}\n"
        s = vote_names(f"{C}VoteName", "global.@_vote") + vote_names(f"{C}LastName", "global.@_last") + vote_names(f"{C}RowName", "v", "N", "RN")
        s += f"defined_text = {{ name = {C}RowTT " + " ".join(f"text = {{ trigger = {{ OR = {{ check_variable = {{ v = {i} }} check_variable = {{ v = {200 + i} }} }} }} localization_key = {U}_T{i} }}" for i in IDS) + f" text = {{ localization_key = {U}_V0 }} }}\n"
        for i in D.OFFICES:
            s += f"defined_text = {{ name = {C}Off{i} text = {{ trigger = {{ check_variable = {{ global.@_off_{i} > 0 }} }} localization_key = {U}_OFF{i}_HOLDER }} text = {{ localization_key = MDR_ORG_VACANT }} }}\n"
            m.loc(f"{U}_OFF{i}_HOLDER", f"§Y[?global.{K}_off_{i}.GetName]§!", f"§Y[?global.{K}_off_{i}.GetName]§!")
        s += f"defined_text = {{ name = {C}Mood " + " ".join(f"text = {{ trigger = {{ check_variable = {{ @_c > {v} }} }} localization_key = MDR_ORG_MOOD_{n} }}" for n, v in ((5, 70), (4, 56), (3, 43), (2, 27))) + " text = { localization_key = MDR_ORG_MOOD_1 } }\n"
        s += f"defined_text = {{ name = {C}Rule " + " ".join(f"text = {{ {'trigger = { ' + o.inlaw(l) + ' }' if l else ''} localization_key = MDR_ORG_RULE_{k.upper()} }}" for l, k in D.RULES) + " }\n"
        s += f"defined_text = {{ name = {C}MyVote text = {{ trigger = {{ is_in_array = {{ array = global.@_yes value = THIS }} }} localization_key = MDR_ORG_MY_YES }} text = {{ trigger = {{ is_in_array = {{ array = global.@_no value = THIS }} }} localization_key = MDR_ORG_MY_NO }} text = {{ localization_key = MDR_ORG_MY_ABS }} }}\n"
        s += f"defined_text = {{ name = {C}Status text = {{ trigger = {{ @_member = yes }} localization_key = MDR_ORG_ST_MEMBER }} " + ("text = { trigger = { has_country_flag = @_suspended } localization_key = MDR_ORG_ST_SUSP } " if D.SUSP else "") + (f"text = {{ trigger = {{ {D.PARTNER} }} localization_key = {U}_ST_PARTNER }} " if D.PARTNER else "") + "text = { localization_key = MDR_ORG_ST_OUT } }\n"
        s += f"defined_text = {{ name = {C}DoorTT " + (f"text = {{ trigger = {{ has_country_flag = @_suspended }} localization_key = {U}_BACK_TT }} " if D.SUSP else "") + f"text = {{ localization_key = {U}_ADMIT_TT }} }}\n"
        if D.CRISIS:
            s += f"defined_text = {{ name = {C}Crisis text = {{ trigger = {{ check_variable = {{ global.@_crisis > 0 }} }} localization_key = {U}_CRISIS_1 }} text = {{ localization_key = {U}_CRISIS_0 }} }}\n"
            o.L("CRISIS_1", "Crisis más grave: §R[?global.@_crisis.GetName]§!|Worst crisis: §R[?global.@_crisis.GetName]§!")
            o.L("CRISIS_0", "§GNingún socio en crisis grave§!|§GNo member in a serious crisis§!")
        m.write(f"common/scripted_localisation/{K}_loc.txt", o.T(s))

        for i in IDS:
            l = LAWS[i]
            m.loc(f"{U}_L{i}", *l["title"])
            m.loc(f"{U}_N{i}", *l["short"])
            m.loc(f"{U}_RN{i}", f"§RDerogar:§! {l['short'][0]}", f"§RRepeal:§! {l['short'][1]}")
            m.loc(f"{U}_REP{i}", f"Derogar: {l['title'][0]}", f"Repeal: {l['title'][1]}")
            tt = []
            for x in (0, 1):
                s = f"§Y{l['title'][x]}§!\\n§g{D.CATS[l['cat']][2][x]}§!\\n\\n{l['desc'][x]}\\n\\n"
                for k, v in l["mods"].items():
                    nm = MODS[k]
                    val = f"{v * 100:+.1f}%" if nm[2] else f"{v:+.2f}"
                    s += f"{nm[x]}: §C{val.replace('.', ',') if x == 0 else val}§!\\n"
                if l["c"]:
                    s += (f"Compromiso de todos: §C{l['c']:+d}§!\\n" if x == 0 else f"Commitment of every member: §C{l['c']:+d}§!\\n")
                names = [[LAWS[r]["short"][x] for r in g] for g in l["req"]]
                if names:
                    s += ("\\nRequiere: §Y" if x == 0 else "\\nRequires: §Y") + ", ".join((" o " if x == 0 else " or ").join(g) for g in names) + "§!"
                if l["excl"]:
                    s += ("\\nExcluye: §R" if x == 0 else "\\nExcludes: §R") + ", ".join(LAWS[e]["short"][x] for e in l["excl"]) + "§!"
                tt.append(s)
            m.loc(f"{U}_T{i}", *tt)
        for i, f in D.OFFICES.items():
            m.loc(f"{U}_OFF{i}", *f["name"])
            need = ("", "") if not f["law"] else (f"\\n\\nLo crea: §Y{LAWS[f['law']]['short'][0]}§!", f"\\n\\nCreated by: §Y{LAWS[f['law']]['short'][1]}§!")
            ex = ("", "") if i == 1 else (f"\\n\\nCandidatura: 43 de poder político. Probabilidad: §Y[?{K}_odds|0]%§!. El mandato dura 2 años.", f"\\n\\nCandidacy: 43 political power. Chance: §Y[?{K}_odds|0]%§!. The term lasts 2 years.")
            m.loc(f"{U}_OFF{i}_TT", f"§Y{f['name'][0]}§!\\n{f['desc'][0]}{need[0]}{ex[0]}", f"§Y{f['name'][1]}§!\\n{f['desc'][1]}{need[1]}{ex[1]}")
            if i > 1:
                m.loc(f"{U}_OFF{i}_DTT", f"[!{K}_off_{i}_back_click_enabled]", f"[!{K}_off_{i}_back_click_enabled]")
        for a in D.ACTIONS:
            i = a["id"]
            o.L(f"ACT{i}", a["name"])
            es, en = two(a["desc"])
            sup = (f" Necesita la mitad de los socios: hoy la apoyaría el §Y[?{K}_sup|0]%§!. Si pierde, perdemos 9 más.", f" It needs half the members: today §Y[?{K}_sup|0]%§! would back it. If it fails, we lose 9 more.") if a.get("sup") else ("", "")
            n = two(a["name"])
            cap = (" Nunca más de 3,1% de nuestro PIB.", " Never more than 3.1% of our GDP.") if "mdr_org_money" in a["eff"] else ("", "")
            es, en = es + cap[0], en + cap[1]
            o.L(f"ACT{i}_TT", f"§Y{n[0]}§!\\n{es}\\n\\nCuesta {a['cost']} de poder político; una vez cada {a['cd']} días.{sup[0]}", f"§Y{n[1]}§!\\n{en}\\n\\nCosts {a['cost']} political power; once every {a['cd']} days.{sup[1]}")
            m.loc(f"{U}_ACT{i}_DTT", f"[!{K}_act_{i}_click_enabled]", f"[!{K}_act_{i}_click_enabled]")
        F = D.FUND
        for n, g in enumerate(F["toggles"], 1):
            o.L(f"TG{n}", g["btn"])
            o.L(f"TG{n}_TT", g["tt"])
            o.L(f"TG{n}B", g["btn2"])
        num = lambda v: (f"{v:g}".replace(".", ","), f"{v:g}")
        give, loan, loan2, cap = num(F["give"]), num(F["loan"]), num(round(F["loan"] * 2, 2)), num(round(F["loan"] * 2, 2))
        rate = round((F.get("rate", 1.17) - 1) * 100)
        fl = F["law"] and LAWS[F["law"]]["short"]
        o.L("TITLE", *D.TITLE)
        for n, (a, b) in enumerate(D.TABS, 1):
            o.L(f"TAB_{n}", a)
            o.L(f"TAB_{n}_TT", b)
        for k, v in {
            "MAP_TT": "Lista de normas {of}|Decision list {of}",
            "ROW_POP": "[?THIS.population_total_m|1]M|[?THIS.population_total_m|1]M", "ROW_SHARE": "[?THIS.@_share|1]%|[?THIS.@_share|1]%", "ROW_C": "[?THIS.@_c|Y0]|[?THIS.@_c|Y0]", "ROW_B": "[?THIS.@_b|R1]|[?THIS.@_b|R1]",
            "OWN": "Nosotros: §Y[?@_c|0]§! ([<C>Mood])|Us: §Y[?@_c|0]§! ([<C>Mood])",
            "AVG": "Promedio: §Y[?global.@_avg|0]§!|Average: §Y[?global.@_avg|0]§!",
            "POP": "Población: §Y[?global.@_pop|1]§! M|Population: §Y[?global.@_pop|1]§! M",
            "COUNT": "Miembros: §Y[?global.@_mem^num|0]§!|Members: §Y[?global.@_mem^num|0]§!",
            "STATUS": "Estado: [<C>Status]|Status: [<C>Status]", "ST_PARTNER": D.PARTNER_NAME,
            "LAWS_N": "Normas vigentes: §Y[?global.@_laws^num|0]§!|Decisions in force: §Y[?global.@_laws^num|0]§!",
            "C_BP_TT": "Campaña en todos los países {of}: entre 1 y 5 puntos más. Cuesta 91 de poder político; una cada 270 días. Los gobiernos desconfiados se molestan.|Campaign in every country {of}: 1 to 5 points more. Costs 91 political power; one every 270 days. Wary governments take offence.",
            "C_BM_TT": "Campaña en contra en todos los países {of}: entre 1 y 5 puntos menos. Cuesta 91 de poder político; una cada 270 días. Los convencidos no lo perdonan.|Campaign against it in every country {of}: 1 to 5 points less. Costs 91 political power; one every 270 days. Believers do not forgive it.",
            "LEAVE_TT": "§RSalir {of}.§! Cuesta 100 de poder político y 3,1% de estabilidad. Perdemos las normas, los cargos y el voto. A los 180 días podemos pedir el reingreso. El primer clic pregunta; el segundo firma.|§RLeave: no longer a member {of}.§! Costs 100 political power and 3.1% stability. We lose its decisions, offices and vote. After 180 days we can ask to come back. The first click asks; the second signs.",
            "PAR_T": D.PARTNER_LIST, "ACT_T": D.ACT_TITLE,
            "ACT_NOTE": "Apoyo de hoy: §Y[?@_sup|0]%§! de los miembros|Support today: §Y[?@_sup|0]%§! of the members",
            "VOTE_NAME": "§Y[<C>VoteName]§!|§Y[<C>VoteName]§!", "V0": "Nada en la mesa|Nothing on the table",
            "V92": "Admitir a [?global.@_target.GetName]|Admit [?global.@_target.GetName]",
            "VOTE_INFO": "Propone: §Y[?global.@_vote_by.GetName]§!. Cierra en §Y[?global.@_left|0]§! días. [<C>Rule]|Tabled by: §Y[?global.@_vote_by.GetName]§!. Closes in §Y[?global.@_left|0]§! days. [<C>Rule]",
            "VOTE_NONE": "Elegí una norma de la lista de abajo para llevarla a votación. [<C>Rule]|Pick a decision from the list below to put it to the vote. [<C>Rule]",
            "YES_T": "§GA favor§! ([?global.@_yes^num|0])|§GIn favour§! ([?global.@_yes^num|0])", "NO_T": "§REn contra§! ([?global.@_no^num|0])|§RAgainst§! ([?global.@_no^num|0])",
            "MYVOTE": "Nuestro voto: [<C>MyVote]|Our vote: [<C>MyVote]",
            "FLIP_TT": "Clic: convencer a §Y[THIS.GetName]§! de pasarse a nuestro lado. Cuesta 47 de poder político y 0,3 mil millones en favores. Solo funciona con quien nos tiene opinión de 0 o más; uno por votación.\\n\\n[!@_flip_click_enabled]|Click: persuade §Y[THIS.GetName]§! to join our side. Costs 47 political power and 0.3 billion in favours. Only works with those whose opinion of us is 0 or higher; one per vote.\\n\\n[!@_flip_click_enabled]",
            "DOOR_T": D.DOOR_TITLE, "ADMIT_TT": "Proponer que §Y[THIS.GetName]§! entre como miembro. Se vota, y después decide el invitado.|Propose §Y[THIS.GetName]§! as a member. It is put to the vote, and then the guest decides.",
            "ROW_DTT": "[!@_prop_btn_click_enabled]|[!@_prop_btn_click_enabled]",
            "BANK_T": F["title"], "BANK_NOTE": F["note"],
            "BANK_CAP": "Fondos disponibles: §Y[?global.@_bank|2]§! mil millones|Available funds: §Y[?global.@_bank|2]§! billion",
            "BANK_DEBT": "Lo que debemos: §R[?@_debt|2]§! mil millones|What we owe: §R[?@_debt|2]§! billion", "BANK_GIVEN": "Lo que aportamos: §G[?@_given|2]§! mil millones|What we have put in: §G[?@_given|2]§! billion",
        }.items():
            if v:
                o.L(k, v.replace("<C>", C))
        o.L("BANK_OFF", f"{F['off'][0]} Hace falta aprobar §Y{fl[0] if fl else ''}§! en la pestaña de votaciones.", f"{F['off'][1]} §Y{fl[1] if fl else ''}§! has to be passed in the votes tab.") if fl else None
        o.L("BG", f"Aportar {give[0]}", f"Contribute {give[1]}")
        o.L("BG_TT", f"Ponemos {give[0]} mil millones. +2 de compromiso y +5 de poder político; una vez cada 90 días.", f"We put in {give[1]} billion. +2 commitment and +5 political power; once every 90 days.")
        boss = (f" ({loan2[0]} si ocupamos el cargo que firma los créditos)", f" ({loan2[1]} if we hold the office that signs the loans)") if F.get("boss") else ("", "")
        o.L("BL_TT", f"Recibimos {loan[0]} mil millones{boss[0]}, como mucho 4,7% de nuestro PIB, y devolvemos {rate}% más en cuotas mensuales. No se puede con deuda mayor a {cap[0]} ni si alguna vez no pagamos.", f"We receive {loan[1]} billion{boss[1]}, 4.7% of our GDP at most, and pay back {rate}% more in monthly instalments. Not available with a debt above {cap[1]} or if we ever defaulted.")
        if D.BORN:
            o.L("UNBORN", D.BORN["soon"])
        if D.SUSP:
            o.L("V90", "Suspender a [?global.@_target.GetName]|Suspend [?global.@_target.GetName]")
            o.L("V91", "Readmitir a [?global.@_target.GetName]|Readmit [?global.@_target.GetName]")
            o.L("SUSP_TT", D.SUSP["tt"])
            o.L("BACK_TT", "Proponer que §Y[THIS.GetName]§! recupere su lugar.|Propose giving §Y[THIS.GetName]§! its seat back.")

    # ================================================ scripted gui
    def tab(o, n):
        return f"set_variable = {{ mdr_org_tab = {n} }} @_odds_calc = yes @_touch = yes"

    def scripted_gui(o):
        D, K, C, U = o.D, o.K, o.C, o.U
        P = D.PAGE

        def sub(name, vis, w=None):
            return f"""@_{name}_gui = {{ window_name = @_{w or name} context_type = player_context parent_scripted_gui = mdr_org_gui dirty = global.mdr_org_dirty
                visible = {{ is_ai = no has_country_flag = mdr_org_open check_variable = {{ mdr_org_page = {P} }} {vis} }} ai_enabled = {{ always = no }}"""
        tabv = lambda n: f"@_on = yes check_variable = {{ mdr_org_tab = {n} }}"
        need = lambda l: o.inlaw(l) if l else ""
        off_en = " ".join(f"""@_off_{i}_back_click_enabled = {{ @_member = yes
            custom_trigger_tooltip = {{ tooltip = mdr_org_office_law_tt {need(D.OFFICES[i]['law']) or 'always = yes'} }}
            custom_trigger_tooltip = {{ tooltip = mdr_org_office_free_tt NOT = {{ check_variable = {{ global.@_off_{i} > 0 }} }} }}
            custom_trigger_tooltip = {{ tooltip = mdr_org_office_one_tt NOT = {{ @_has_office = yes }} }}
            custom_trigger_tooltip = {{ tooltip = mdr_org_office_cd_tt NOT = {{ has_country_flag = @_run_cd }} }}
            has_political_power > 42.9 }}""" for i in o.offs)
        off_click = " ".join(f"@_off_{i}_back_click = {{ @_run = yes if = {{ limit = {{ has_country_flag = @_won }} @_take_{i} = yes }} @_touch = yes }}" for i in o.offs)
        act_en = " ".join(f"@_act_{a['id']}_click_enabled = {{ @_member = yes " + (f"custom_trigger_tooltip = {{ tooltip = {U}_REQA_{a['law']} {o.inlaw(a['law'])} }} " if a["law"] else "") + f"{a.get('trig', '')} custom_trigger_tooltip = {{ tooltip = mdr_org_act_cd_tt NOT = {{ has_country_flag = @_act_{a['id']}_cd }} }} has_political_power > {a['cost'] - 0.1:.1f} }}" for a in D.ACTIONS)
        for l in sorted({a["law"] for a in D.ACTIONS if a["law"]}):
            o.m.loc(f"{U}_REQA_{l}", f"Hace falta: §Y{D.LAWS[l]['short'][0]}§!", f"Requires: §Y{D.LAWS[l]['short'][1]}§!")
        act_click = " ".join(f"@_act_{a['id']}_click = {{ @_act_{a['id']} = yes }}" for a in D.ACTIONS)
        F = D.FUND
        tg = tc = ""
        for n, g in enumerate(F["toggles"], 1):
            tg += f"@_tg{n}_visible = {{ NOT = {{ has_idea = {g['idea']} }} }} @_tg{n}b_visible = {{ has_idea = {g['idea']} }} @_tg{n}_click_enabled = {{ @_member = yes custom_trigger_tooltip = {{ tooltip = {U}_REQT_{n} {o.inlaw(g['law'])} }} {g.get('trig', '')} }} "
            o.m.loc(f"{U}_REQT_{n}", f"Hace falta: §Y{D.LAWS[g['law']]['short'][0]}§!", f"Requires: §Y{D.LAWS[g['law']]['short'][1]}§!")
            tc += f"@_tg{n}_click = {{ add_ideas = {g['idea']} @_touch = yes }} @_tg{n}b_click = {{ remove_ideas = {g['idea']} {g.get('out', '')} @_touch = yes }} "
        flip = """custom_trigger_tooltip = { tooltip = mdr_org_flip_side_tt is_ai = yes OR = {
                        AND = { is_in_array = { array = global.@_yes value = THIS } is_in_array = { array = global.@_no value = ROOT } }
                        AND = { is_in_array = { array = global.@_no value = THIS } is_in_array = { array = global.@_yes value = ROOT } } } }
                    has_opinion = { target = ROOT value > -1 }
                    ROOT = { custom_trigger_tooltip = { tooltip = mdr_org_flip_once_tt NOT = { has_country_flag = @_flip_cd } } has_political_power > 46.9 check_variable = { treasury > 0.3 } }"""
        accused = "NOT = { AND = { check_variable = { global.@_vote = 90 } check_variable = { global.@_target = THIS.id } } }" if D.SUSP else ""
        susp_t = "@_susp_btn_click_enabled = { @_suspendable = yes NOT = { tag = ROOT } ROOT = { @_can_table = yes } } @_susp_btn_visible = { NOT = { tag = ROOT } @_suspendable = yes }" if D.SUSP else ""
        susp_c = f"@_susp_btn_click = {{ set_variable = {{ global.@_target = THIS.id }} ROOT = {{ set_temp_variable = {{ @_id = 90 }} @_table = yes {o.tab(4)} }} }}" if D.SUSP else ""
        door_c = ("if = { limit = { has_country_flag = @_suspended } ROOT = { set_temp_variable = { @_id = 91 } @_table = yes } } else = { ROOT = { set_temp_variable = { @_id = 92 } @_table = yes } }" if D.SUSP else "ROOT = { set_temp_variable = { @_id = 92 } @_table = yes }")
        s = f"""scripted_gui = {{
        # Every window of this organisation hangs from the shared frame (mdr_orgs_gui.txt).
        {sub("head", "")}
            triggers = {{ {" ".join(f"@_tab_{n}_visible = {{ @_on = yes }}" for n in range(1, 6))}
                @_foot_visible = {{ @_on = yes }}
                @_leave_visible = {{ @_on = yes @_member = yes NOT = {{ has_country_flag = mdr_org_leave_ask }} }}
                @_leave2_visible = {{ @_on = yes @_member = yes has_country_flag = mdr_org_leave_ask }}
                @_back_ask_visible = {{ @_on = yes @_was_member = yes }}
                @_back_ask_click_enabled = {{ has_political_power > 74.9 is_subject = no
                    custom_trigger_tooltip = {{ tooltip = mdr_org_back_cause_tt @_may_ask = yes }}
                    custom_trigger_tooltip = {{ tooltip = mdr_org_no_vote_tt NOT = {{ @_vote_running = yes }} }}
                    custom_trigger_tooltip = {{ tooltip = mdr_org_back_cd_tt NOT = {{ has_country_flag = @_ex_cd }} }} }}
                @_leave_click_enabled = {{ has_political_power > 99.9 has_war = no }} {'@_unborn_visible = { NOT = { @_on = yes } }' if D.BORN else ''} }}
            effects = {{ {" ".join(f"@_tab_{n}_click = {{ {o.tab(n)} }}" for n in range(1, 6))}
                @_leave_click = {{ set_country_flag = mdr_org_leave_ask mdr_org_touch = yes }}
                @_leave2_click = {{ clr_country_flag = mdr_org_leave_ask @_leave = yes }}
                @_back_ask_click = {{ @_ask_back = yes }} }}
        }}
        {sub("offices", tabv(1), "tab1")}
            properties = {{ {" ".join(f'@_off_{i}_flag = {{ image = "[?global.@_off_{i}.GetFlag]" }}' for i in D.OFFICES)} }}
            triggers = {{ {" ".join(f"@_off_{i}_flag_visible = {{ check_variable = {{ global.@_off_{i} > 0 }} }}" for i in D.OFFICES)} {off_en}
                @_retire_visible = {{ @_has_office = yes }} @_retire_click_enabled = {{ @_has_office = yes }} }}
            effects = {{ {off_click} @_retire_click = {{ @_retire = yes }} }}
        }}
        {sub("info", tabv(2), "tab2")}
            dynamic_lists = {{ @_info_list = {{ array = {o.MEM} entry_container = @_info_row change_scope = yes }} }}
            triggers = {{ {susp_t}
                @_c_hp_click_enabled = {{ @_member = yes has_political_power > 30.9 NOT = {{ has_country_flag = @_camp_cd }} }}
                @_c_hm_click_enabled = {{ @_member = yes has_political_power > 30.9 NOT = {{ has_country_flag = @_camp_cd }} }}
                @_c_bp_click_enabled = {{ @_member = yes NOT = {{ has_country_flag = @_campb_cd }} has_political_power > 90.9 }}
                @_c_bm_click_enabled = {{ @_member = yes NOT = {{ has_country_flag = @_campb_cd }} has_political_power > 90.9 }} }}
            effects = {{ {susp_c}
                @_c_hp_click = {{ set_temp_variable = {{ @_dir = 1 }} @_campaign_home = yes }}
                @_c_hm_click = {{ set_temp_variable = {{ @_dir = -1 }} @_campaign_home = yes }}
                @_c_bp_click = {{ set_temp_variable = {{ @_dir = 1 }} @_campaign_bloc = yes }}
                @_c_bm_click = {{ set_temp_variable = {{ @_dir = -1 }} @_campaign_bloc = yes }} }}
        }}
        {sub("act", tabv(3), "tab3")}
            dynamic_lists = {{ @_par_list = {{ array = global.@_{'par' if D.PARTNER else 'susp'} entry_container = @_par_row change_scope = yes }} }}
            triggers = {{ {act_en} }}
            effects = {{ {act_click} }}
        }}
        {sub("council", tabv(4), "tab4")}
            dynamic_lists = {{
                @_yes_list = {{ array = global.@_yes entry_container = @_yes_row change_scope = yes }}
                @_no_list = {{ array = global.@_no entry_container = @_no_row change_scope = yes }}
                @_door_list = {{ array = global.@_door entry_container = @_door_row change_scope = yes }}
                @_offer_list = {{ array = global.@_offer entry_container = @_offer_row }}
            }}
            triggers = {{
                @_prop_btn_click_enabled = {{ @_can_table = yes }}
                @_vote_info_visible = {{ @_vote_running = yes }}
                @_vote_none_visible = {{ NOT = {{ @_vote_running = yes }} }}
                @_b_yes_click_enabled = {{ @_member = yes @_vote_running = yes NOT = {{ is_in_array = {{ array = global.@_yes value = THIS }} }} {accused} }}
                @_b_no_click_enabled = {{ @_member = yes @_vote_running = yes NOT = {{ is_in_array = {{ array = global.@_no value = THIS }} }} {accused} }}
                @_b_abs_click_enabled = {{ @_vote_running = yes OR = {{ is_in_array = {{ array = global.@_no value = THIS }} is_in_array = {{ array = global.@_yes value = THIS }} }} }}
                @_flip_click_enabled = {{ {flip} }}
                @_flip2_click_enabled = {{ {flip} }}
                @_door_btn_click_enabled = {{ ROOT = {{ @_can_table = yes }} }}
            }}
            effects = {{
                @_prop_btn_click = {{ set_temp_variable = {{ @_id = v }} @_table = yes }}
                @_b_yes_click = {{ @_vote_yes = yes }}
                @_b_no_click = {{ @_vote_no = yes }}
                @_b_abs_click = {{ @_unvote = yes @_touch = yes }}
                @_flip_click = {{ @_flip_do = yes }}
                @_flip2_click = {{ @_flip_do = yes }}
                @_door_btn_click = {{ set_variable = {{ global.@_target = THIS.id }} {door_c} }}
            }}
        }}
        {sub("bank", tabv(5), "tab5")}
            triggers = {{ {'@_bank_off_visible = { NOT = { ' + o.inlaw(F['law']) + ' } }' if F['law'] else ''}
                @_bg_click_enabled = {{ @_member = yes {need(F['law'])} check_variable = {{ treasury > {F['give']} }} NOT = {{ has_country_flag = @_give_cd }} }}
                @_bl_click_enabled = {{ @_member = yes {need(F['law'])} check_variable = {{ global.@_bank > {F['loan'] - 0.01:.2f} }} check_variable = {{ @_debt < {F['loan'] * 2:.2f} }} NOT = {{ has_country_flag = @_defaulted }} }}
                @_br_click_enabled = {{ check_variable = {{ @_debt > 0.01 }} check_variable = {{ treasury > @_debt }} }}
                @_bd_click_enabled = {{ check_variable = {{ @_debt > 0.01 }} }} {tg} }}
            effects = {{ @_bg_click = {{ @_fund_give = yes }} @_bl_click = {{ @_fund_loan = yes }} @_br_click = {{ @_fund_repay = yes }} @_bd_click = {{ @_default = yes }} {tc} }}
        }}
        }}"""
        o.m.write(f"common/scripted_guis/{K}_gui.txt", o.T(s))

    # ================================================ windows
    def interface(o):
        D, U, C, K = o.D, o.U, o.C, o.K
        out = []
        h = txt("@_title", 180, 35 if len(D.TITLE[0]) < 22 else 41, 295, f"{U}_TITLE", "hoi_36header" if len(D.TITLE[0]) < 22 else "hoi_24header", "center", 40)
        h += btn("@_map_btn", 575, 15, "", f"{U}_MAP_TT", "GFX_help_button_custom", dtt="MDR_ORG_MAP_DTT", extra=f'web_link = "{LINK.format(D.FILE, "es")}"')
        h += btn("@_map_btn_en", 545, 21, "MDR_ORG_LIST_EN", "MDR_ORG_LIST_EN_TT", "GFX_tiled_window_transparent", extra=f'size = {{ x = 28 y = 22 }} web_link = "{LINK.format(D.FILE, "en")}"')
        for n in range(1, 6):
            h += btn(f"@_tab_{n}", 15 + (n - 1) * 125, 105, f"{U}_TAB_{n}", f"{U}_TAB_{n}_TT", font="hoi_18mbs")
        h += btn("@_leave", 18, 600, "MDR_ORG_LEAVE", f"{U}_LEAVE_TT") + btn("@_leave2", 18, 600, "MDR_ORG_LEAVE2", f"{U}_LEAVE_TT") + btn("@_back_ask", 18, 600, "MDR_ORG_BACK_ASK", "MDR_ORG_BACK_ASK_TT")
        h += txt("@_foot", 160, 612, 480, f"{U}_LAWS_N", align="right")
        if D.BORN:
            h += txt("@_unborn", 60, 250, 540, f"{U}_UNBORN", "hoi_20b", "center", 200)
        out.append(win("@_head", h))
        # tab 1: offices, 3 x 3
        b = ""
        for n, i in enumerate(D.OFFICES):
            x, y = 30 + 210 * (n % 3), 165 + 118 * (n // 3)
            b += btn(f"@_off_{i}_flag", x + 40, y + 13, "", f"{U}_OFF{i}_TT", "GFX_shield_medium") + btn(f"@_off_{i}_back", x, y, "", f"{U}_OFF{i}_TT", "GFX_european_union_office_header", dtt=f"{U}_OFF{i}_DTT" if i > 1 else None)
            b += txt(f"@_off_{i}_name", x - 22, y + 70, 210, f"{U}_OFF{i}", align="center") + txt(f"@_off_{i}_who", x - 22, y + 92, 210, f"[{C}Off{i}]", align="center")
        out.append(win("@_tab1", b + btn("@_retire", 266, 530, "MDR_ORG_RETIRE", "MDR_ORG_RETIRE_TT")))
        # tab 2: members
        b = txt("@_h1", 30, 165, 120, "MDR_ORG_H_COUNTRY") + txt("@_h2", 165, 165, 80, "MDR_ORG_H_POP", align="center") + txt("@_h3", 240, 165, 70, "MDR_ORG_H_SHARE", align="center") + txt("@_h4", 305, 165, 60, "MDR_ORG_H_C", align="center", tt="MDR_ORG_H_C_TT")
        if D.BREACH:
            b += txt("@_h5", 360, 165, 70, "MDR_ORG_H_B", align="center", tt="MDR_ORG_H_B_TT")
        b += lst("@_info_box", "@_info_list", 20, 188, 432, 385, 410, 38)
        for k, (nm, tt) in enumerate((("STATUS", None), ("OWN", "MDR_ORG_H_C_TT"), ("AVG", "MDR_ORG_H_C_TT"), ("COUNT", None), ("POP", None))):
            b += txt(f"@_i_{nm.lower()}", 466, 166 + 24 * k, 180, f"{U}_{nm}", tt=tt, h=22)
        for k, c in enumerate(("hp", "hm", "bp", "bm")):
            b += btn(f"@_c_{c}", 491, 300 + 56 * k + (18 if k > 1 else 0), f"MDR_ORG_C_{c.upper()}", f"MDR_ORG_C_{c.upper()}_TT" if k < 2 else f"{U}_C_{c.upper()}_TT")
        out.append(win("@_tab2", b))
        b = txt("@_r_name", 8, 8, 160, "[THIS.GetNameWithFlag]") + txt("@_r_pop", 143, 8, 80, f"{U}_ROW_POP", align="center") + txt("@_r_share", 218, 8, 70, f"{U}_ROW_SHARE", align="center") + txt("@_r_c", 283, 8, 60, f"{U}_ROW_C", align="center")
        if D.BREACH:
            b += txt("@_r_b", 330, 8, 50, f"{U}_ROW_B", align="center")
        if D.SUSP:
            b += btn("@_susp_btn", 382, 5, "", f"{U}_SUSP_TT", "GFX_closebutton_small")
        out.append(win("@_info_row", b, w=410, h=38))
        # tab 3: partners and joint action
        b = txt("@_p_t", 30, 165, 250, f"{U}_PAR_T", "hoi_20b", h=24) + lst("@_par_box", "@_par_list", 20, 192, 250, 380, 230, 28)
        b += txt("@_a_t", 300, 165, 335, f"{U}_ACT_T", "hoi_20b", h=24) + txt("@_a_note", 300, 194, 335, f"{U}_ACT_NOTE", h=22)
        if D.CRISIS:
            b += txt("@_a_crisis", 300, 218, 335, f"[{C}Crisis]", h=22)
        for n, a in enumerate(D.ACTIONS):
            b += btn(f"@_act_{a['id']}", 345, 250 + 46 * n, f"{U}_ACT{a['id']}", f"{U}_ACT{a['id']}_TT", "GFX_button_221x34", dtt=f"{U}_ACT{a['id']}_DTT")
        assert len(D.ACTIONS) < 8, "too many actions for the tab"
        out.append(win("@_tab3", b))
        out.append(win("@_par_row", txt("@_par_name", 8, 4, 210, "[THIS.GetNameWithFlag]"), w=230, h=28))
        # tab 4: votes
        b = txt("@_v_t", 30, 165, 200, "MDR_ORG_VOTE_T", "hoi_20b", h=24) + txt("@_v_name", 30, 192, 600, f"{U}_VOTE_NAME", "hoi_24header", h=28)
        b += txt("@_vote_info", 30, 226, 600, f"{U}_VOTE_INFO", h=40) + txt("@_vote_none", 30, 226, 600, f"{U}_VOTE_NONE", h=40) + txt("@_y_t", 30, 270, 190, f"{U}_YES_T") + txt("@_n_t", 240, 270, 190, f"{U}_NO_T")
        b += lst("@_yes_box", "@_yes_list", 20, 292, 200, 112, 180, 38) + lst("@_no_box", "@_no_list", 230, 292, 200, 112, 180, 38) + txt("@_my", 450, 270, 190, f"{U}_MYVOTE")
        for k, c in enumerate(("yes", "no", "abs")):
            b += btn(f"@_b_{c}", 480, 288 + 42 * k, f"MDR_ORG_B_{c.upper()}")
        b += txt("@_door_t", 385, 426, 260, f"{U}_DOOR_T") + lst("@_door_box", "@_door_list", 380, 448, 260, 128, 190, 36)
        b += txt("@_prop_t", 30, 412, 345, "MDR_ORG_PROP_T") + lst("@_offer_box", "@_offer_list", 20, 434, 345, 142, 320, 36)
        out.append(win("@_tab4", b))
        for nm, bn, tt in (("yes", "@_flip2", f"{U}_FLIP_TT"), ("no", "@_flip", f"{U}_FLIP_TT"), ("door", "@_door_btn", f"[{C}DoorTT]")):
            out.append(win(f"@_{nm}_row", btn(bn, 4, 2, "[THIS.GetNameWithFlag]", tt, "GFX_button_148x34"), w=180, h=36))
        out.append(win("@_offer_row", btn("@_prop_btn", 4, 2, "", f"[{C}RowTT]", "GFX_mdr_mer_row", dtt=f"{U}_ROW_DTT") + txt("@_prop_name", 14, 9, 290, f"[{C}RowName]").replace("fixedsize = yes", "fixedsize = yes alwaystransparent = yes"), w=320, h=36))
        # tab 5: fund
        b = txt("@_bk_t", 30, 168, 600, f"{U}_BANK_T", "hoi_24header", h=28)
        for k, key in enumerate(("CAP", "GIVEN", "DEBT")):
            b += txt(f"@_bk_{key.lower()}", 30, 206 + 28 * k, 600, f"{U}_BANK_{key}", "hoi_18mbs", h=22)
        b += txt("@_bk_note", 30, 296, 600, f"{U}_BANK_NOTE", h=60)
        for k, (c, key) in enumerate((("bg", f"{U}_BG"), ("bl", "MDR_ORG_BL"), ("br", "MDR_ORG_BR"), ("bd", "MDR_ORG_BD"))):
            b += btn(f"@_{c}", 40 + 150 * k, 370, key, f"{key}_TT" if k not in (1,) else f"{U}_BL_TT")
        tg = D.FUND["toggles"]
        for n, g in enumerate(tg, 1):
            x = 330 - 125 * len(tg) + 250 * (n - 1) + 14
            b += btn(f"@_tg{n}", x, 436, f"{U}_TG{n}", f"{U}_TG{n}_TT", "GFX_button_221x34") + btn(f"@_tg{n}b", x, 436, f"{U}_TG{n}B", f"{U}_TG{n}_TT", "GFX_button_221x34")
        if D.FUND["law"]:
            b += txt("@_bank_off", 60, 510, 540, f"{U}_BANK_OFF", "hoi_18mbs", "center", 60)
        out.append(win("@_tab5", b))
        o.m.write(f"interface/{K}.gui", o.T("guiTypes = { " + "\n".join(out) + " }"))
        o.m.used |= {"GFX_help_button_custom", "GFX_shield_medium", "GFX_european_union_office_header", "GFX_closebutton_small", "GFX_button_221x34", "GFX_button_148x34"}

    # ================================================ events every organisation has
    def events(o):
        from mdr_gen import O
        D, K, C = o.D, o.K, o.C
        P = D.PICS
        X = lambda s: tuple(o.T(v).replace("<C>", C).replace("{o}", D.NAME[x]).replace("{of}", D.OF[x]).replace("{in}", D.IN[x]) for x, v in enumerate(two(s)))
        q = D.TALK           # sentences of its own: ballot, ok, fail, news, term
        ev = o.m.ev
        ev(1, X("Se vota {in}|A Vote {in}"), X("[?global.@_vote_by.GetNameWithFlag] puso sobre la mesa: §Y[<C>VoteName]§!.\\n\\n[<C>Rule] " + two(q["ballot"])[0] + "|[?global.@_vote_by.GetNameWithFlag] has tabled: §Y[<C>VoteName]§!.\\n\\n[<C>Rule] " + two(q["ballot"])[1]),
           [O(("Votamos a favor", "We vote in favour"), o.T("hidden_effect = { @_vote_yes = yes }"), "base = 50"), O(("Votamos en contra", "We vote against"), o.T("hidden_effect = { @_vote_no = yes }"), "base = 10"),
            O(("Lo pensamos: votaremos desde la ventana", "Let us think: we will vote from the window"), "", "base = 1",
              tt=("Tenemos 30 días para votar en la ventana de organizaciones. Si no lo hacemos, cuenta como abstención.", "We have 30 days to vote in the organisations window. If we do not, it counts as an abstention."))],
           pic=P["vote"], comment="A human member gets the ballot; the AI votes by script.")
        ev(2, hidden=True, imm=f"{K}_resolve = yes", comment="30 days later: count the votes.")
        ev(3, X("El resultado {in}|The Result {in}"),
           [(f"has_global_flag = {K}_last_passed", *X("Se aprobó §Y[<C>LastName]§!. A favor: [?global.@_last_yes|0]; en contra: [?global.@_last_no|0].\\n\\n" + two(q["ok"])[0] + "|§Y[<C>LastName]§! has passed. In favour: [?global.@_last_yes|0]; against: [?global.@_last_no|0].\\n\\n" + two(q["ok"])[1])),
            (f"NOT = {{ has_global_flag = {K}_last_passed }}", *X("§Y[<C>LastName]§! no salió. A favor: [?global.@_last_yes|0]; en contra: [?global.@_last_no|0].\\n\\n" + two(q["fail"])[0] + "|§Y[<C>LastName]§! failed. In favour: [?global.@_last_yes|0]; against: [?global.@_last_no|0].\\n\\n" + two(q["fail"])[1]))],
           [O(("Tomamos nota", "Noted"), "", "base = 100")], pic=P["vote"])
        ev(4, X("{o}: [<C>LastName]|{o}: [<C>LastName]"), X(q["news"]), [O(two(q["news_opt"]), "", "base = 100")], pic=P["news"], news=True)
        ev(5, X("Nos toca presidir|Our Turn in the Chair"), X(q["term"]),
           [O(two(a), o.T(e), f"base = {w}") for a, e, w in D.TERM], pic=P["chair"], comment="Start of a term of the rotating presidency.")
        ev(6, X("Un lugar menos {in}|One Seat Fewer {in}"), X("[From.GetNameWithFlag] anunció que se va {of}. Los demás lamentan la decisión y ya preguntan quién paga su parte.|[From.GetNameWithFlag] has announced it is leaving: one member fewer {of}. The others regret it and are already asking who will pay its share."),
           [O(("Una silla que se corre", "One chair pushed back"), "", "base = 100")], pic=P["news"], news=True)
        no = "OR = { " + " ".join(f"AND = {{ original_tag = {t} {c} }}" for t, c in D.REFUSE) + " }" if D.REFUSE else ""
        ev(7, X("La invitación {of}|The Invitation {of}"), X(q["invite"]),
           [O(("Aceptamos", "We accept"), f"hidden_effect = {{ {K}_admit = yes }} add_political_power = 17", "base = 70 " + (f"modifier = {{ factor = 0 {no} }}" if no else "")),
            O(("Nuestro lugar es otro", "Our place is elsewhere"), f"set_country_flag = {{ flag = {K}_declined days = 1460 value = 1 }}", f"base = 5 modifier = {{ factor = 0 {HIST} {'NOT = { ' + no + ' }' if no else ''} }}")], pic=P["chair"], comment="The members voted yes; the guest has the last word.")
        if D.BORN:
            D.BORN.get("quiet") or ev(9, X(D.BORN["title"]), X(D.BORN["text"]), [O(("Firmamos", "We sign"), f"hidden_effect = {{ {K}_found_join = yes }} add_political_power = 23", "base = 90"), O(("Que empiecen sin nosotros", "Let them start without us"), f"set_country_flag = {{ flag = {K}_declined days = 1460 value = 1 }}", "base = 5")],
               pic=P["chair"], comment="Foundation on its real date, for a human founder.")
        if D.SUSP:
            ev(10, X(D.SUSP["title"]), X(D.SUSP["text"]),
               [O(("Volveremos con la frente alta", "We will be back with our heads high"), f"add_political_power = -17 set_country_flag = {K}_wants_back", "base = 60"),
                O(("Es una injerencia", "This is interference"), "add_war_support = 0.03 add_stability = 0.013 " + o.T("for_each_scope_loop = { array = global.@_mem reverse_add_opinion_modifier = { target = ROOT modifier = mdr_org_insulted } }"), "base = 20")], pic=P["susp"])
            ev(11, X("De vuelta {in}|Back {in}"), X("Votaron nuestro regreso. El cartel con nuestro nombre estaba guardado, con un poco de polvo.|They voted us back in. The sign with our name had been kept, with a little dust on it."), [O(("A trabajar", "Back to work"), "add_political_power = 23 add_stability = 0.013", "base = 100")], pic=P["chair"])
            ev(12, X("{o}: [?global.@_last_target.GetName], suspendido|{o}: [?global.@_last_target.GetName] Suspended"), X(D.SUSP["news"]), [O(("Veremos si alcanza", "We shall see if it is enough"), "", "base = 100")], pic=P["news"], news=True)
        ev(13, X("La cuota que vence|The Instalment Due"), X("Hay que pagarle al fondo {of} y la caja está vacía. El gerente es amable; los demás socios, no tanto.|The fund wants its instalment and the coffers are empty: a loan {of} is a loan. The manager is kind; the other members, less so."),
           [O(("Pagar igual", "Pay anyway"), o.T("add_stability = -0.017 ") + money(-0.1), "base = 60"), O(("Pedir un año de gracia", "Ask for a year's grace"), "add_political_power = -29", "base = 30"),
            O(("No pagamos", "We will not pay"), f"{K}_default = yes", "base = 10")], pic=P["chair"])
        D.EVENTS(o, ev, X)

    # ================================================ law list and art
    def mapa(o):
        import org_mapa
        D = o.D
        what = (("Lista de normas", ["El diagrama muestra todo lo que se puede aprobar: hacia dónde lleva cada norma y qué hace falta antes de proponerla.",
                                      "Línea entera: hace falta. Línea cortada: alcanza con una de las que llegan así. Borde rojo: no convive con otra. Se proponen en la cuarta pestaña."]),
                ("Decision List", ["The diagram shows everything that can be passed: where each decision leads and what must be in force before it can be proposed.",
                                   "Solid line: required. Dashed line: any one of those arriving like this is enough. Red border: cannot coexist with another. Propose them in the fourth tab."]))
        what = tuple((f"{t}: {D.SHORT[x]}", p) for x, (t, p) in enumerate(what))
        cache = ROOT / f"herramientas/{D.FILE}_mapa.json"
        depth = {}

        def dep(i):
            if i not in depth:
                depth[i] = 1 + max((dep(r) for g in D.LAWS[i]["req"] for r in g), default=0)
            return depth[i]
        return org_mapa.build(D.LAWS, {k: tuple(v) for k, v in D.CATS.items()}, what, cache, lambda w, h: D.FLAG(w, h), ROWS=max(D.ROWS, max(map(dep, D.LAWS))), SEEDS=2)

    def art(o, lists=True):
        from PIL import Image
        D = o.D
        out = ROOT / f"gfx/interface/mdr/orgs"
        em = emblem(D.EMBLEM)

        def face(w):
            s = w * 8
            im = Image.new("RGBA", (s, s), (*D.COLORS[2], 255))
            k = min(s * 0.62 / em.width, s * 0.62 / em.height)
            e = em.resize((int(em.width * k), int(em.height * k)), Image.LANCZOS)
            im.alpha_composite(e, ((s - e.width) // 2, (s - e.height) // 2))
            return im
        save_dds(ring_button(face), out / f"{D.FILE}_button.dds")

        def band(w, h, top):
            from PIL import ImageDraw, ImageFilter
            import org_fondos
            g = org_fondos.scene(D.FILE, w, h, top)
            d = ImageDraw.Draw(g)
            if top:
                k = min(66 / em.height, 100 / em.width)
                e = em.resize((max(1, int(em.width * k)), max(1, int(em.height * k))), Image.LANCZOS)
                x, y = 63 - e.width // 2, (h - e.height) // 2
                shade = Image.new("RGBA", g.size, (0, 0, 0, 0))
                shade.paste((0, 0, 0, 200), (x, y + 1), e.getchannel("A").point(lambda v: v * 200 // 255))
                g.alpha_composite(shade.filter(ImageFilter.GaussianBlur(5)))
                g.alpha_composite(e, (x, y))      # on the right are the buttons of the window
            d.line([(0, h - 3), (w, h - 3)], fill=(*D.COLORS[3], 255), width=2)
            return g
        save_dds(frame(band), out / f"{D.FILE}_background.dds")
        if not lists:
            return "-"
        mp = o.mapa()
        for k, lg in enumerate(("es", "en")):
            mp.draw(k).save(ROOT / f"docs/leyes_{D.FILE}_{lg}.png", optimize=True)
        return mp.CROSSINGS

    def build(o, art=True):
        o.triggers()
        o.effects()
        o.ideas()
        o.events()
        o.texts()
        o.scripted_gui()
        o.interface()
        o.m.write_events(f"{o.K}_events")
        o.m.write_loc(o.K)
        o.m.check_sprites()
        cr = o.art() if art else "-"
        print(f"{o.D.FILE}: {len(o.IDS)} laws ({len(o.past)} before August 2020), {len(o.m.events)} events, {len(o.m.es)} texts, {cr} crossings")


def emblem(path):
    """Millennium Dawn's emblem without its transparent border."""
    from PIL import Image
    im = Image.open(MD / path).convert("RGBA")
    return im.crop(im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox())


def plain_flag(path, field, text, ink, size=20, font="arialbd.ttf"):
    """Flag of the law list: a field, the emblem and the name."""
    def paint(w, h):
        from PIL import Image, ImageDraw, ImageFont
        S = 8
        im = Image.new("RGBA", (w * S, h * S), (*field, 255))
        e = emblem(path)
        k = min(0.62 * h * S / e.height, 0.86 * w * S / e.width)
        e = e.resize((int(e.width * k), int(e.height * k)), Image.LANCZOS)
        im.alpha_composite(e, ((w * S - e.width) // 2, int(0.40 * h * S - e.height / 2)))
        ImageDraw.Draw(im).text((w * S / 2, 0.87 * h * S), text, font=ImageFont.truetype(font, size * S), fill=ink, anchor="mm")
        return im
    return paint

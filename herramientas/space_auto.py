# Automatic mode of the space agency, for the player. It is a fifth page of Millennium Dawn's Automation Settings
# (politics tab), drawn as windows of our own so MD's files stay untouched: a tab under MD's pages opens it, and its
# bottom buttons go back to MD's four. Every week, with the master switch on, the agency runs itself with the options set.
# Writes: common/scripted_effects/mdr_space_auto.txt, common/scripted_guis/mdr_space_auto_gui.txt,
# interface/mdr_space_auto.gui, interface/mdr_space_auto.gfx, common/scripted_localisation/mdr_space_auto_loc.txt,
# localisation/*/mdr_space_auto_l_*.yml and the page button sprite.
# Run from the mod folder: python herramientas/space_auto.py (make_space_gui.py runs it too).
import sys

sys.path.insert(0, "herramientas")
import space_program as sp
from PIL import Image

T = "\t"
OUT = "gfx/interface/mdr/space/icons/"
# Checkboxes: country flag, Spanish, English, Spanish tooltip, English tooltip.
MASTER = ("mdr_space_auto", "Modo automático", "Automatic mode",
          "Con esto activado, la agencia se maneja sola cada semana con las opciones de esta página. Nunca gasta por debajo de la reserva.",
          "With this on, the agency runs itself every week with the options on this page. It never spends below the reserve.")
OPTIONS = {
    "projects": ("Iniciar proyectos", "Start projects", "Inicia un proyecto por semana cuando hay lugar, según la prioridad.", "Starts one project a week when there is room, by priority."),
    "missions": ("Lanzar misiones", "Launch missions", "Inicia misiones cuando hay lugar. Los lanzamientos solo si el éxito llega al mínimo de abajo.", "Starts missions when there is room. Launches only if success reaches the minimum below."),
    "goals": ("Reclamar objetivos cumplidos", "Claim achieved goals", "Reclama el prestigio de cada meta apenas se cumple.", "Claims each goal's prestige as soon as it is met."),
    "hq": ("Ampliar la sede", "Expand the headquarters", "Amplía la sede cuando sobran 30 de ciencia y el dinero no toca la reserva.", "Expands the headquarters when 30 science are spare and the money stays above the reserve."),
    "quiet": ("Sin avisos de proyectos terminados", "No notices of finished projects", "No muestra el evento de cada proyecto o misión terminada. Las fallas sí se avisan.", "Does not show the event of each finished project or mission. Failures are still shown."),
    "budget": ("Llevar el presupuesto a", "Bring the budget to", "Mueve el presupuesto hacia esta meta, de a 0,05% por semana.", "Moves the budget towards this target, 0.05% a week."),
    "cutback": ("Recortar si el tesoro baja de", "Cut back if the treasury falls below", "Con el tesoro debajo de la reserva baja el presupuesto 0,01% por semana y no inicia nada.", "With the treasury below the reserve, lowers the budget 0.01% a week and starts nothing."),
    "companies": ("Contratar empresas", "Hire companies", "Contrata una empresa para cada servicio que no tenga, de a una por semana.", "Hires a company for each service lacking one, one a week."),
    "staff": ("Contratar personal", "Hire staff", "Suma científicos e ingenieros mientras los sueldos no pasen 60% del presupuesto semanal, y astronautas hasta 12.", "Adds scientists and engineers while wages stay under 60% of the weekly budget, and astronauts up to 12."),
    "colonies": ("Cuidar las colonias", "Look after the colonies", "Abre la ruta de carga si falta algo, construye el módulo que hace falta y envía colonos con buena moral.", "Opens the cargo route when something runs short, builds the module needed and sends settlers when morale is good."),
}
DEFAULT_ON = ("projects", "goals", "hq", "budget", "cutback", "companies", "colonies")
# Agency level each control needs, read from mdr_space_tier (0 no agency, 1 agency without a launcher, 2 own launcher,
# 3 space power; common/scripted_effects/mdr_space.txt). Level 1 (tier > 0, an agency exists) is the gate of the agency's
# own buttons. Missions fly rockets (own launcher, level 2), colonies need a space power (level 3). Others need level 1.
REQUIRES = {"missions": 2, "chance": 2, "colonies": 3}


def need(name):
    return f"check_variable = {{ mdr_space_tier > {REQUIRES.get(name, 1) - 1} }}"
# Numbers: variable, step, shift step, low, high, default.
VALUES = {
    "chance": ("mdr_space_auto_min_chance", 1, 5, 80, 97, 90),
    "target": ("mdr_space_auto_target", 1, 10, 0, 500, 0),
    "reserve": ("mdr_space_auto_reserve", 1, 10, 0, 500, 12),
}
VALUE_TEXT = {
    "chance": ("Éxito mínimo de las misiones", "Lowest mission success", "[?mdr_space_auto_min_chance|0]%"),
    "target": ("", "", "[?mdr_space_auto_target_pct|2]%"),
    "reserve": ("", "", "$$[?mdr_space_auto_reserve|0]B"),
}
# Every colony: its route is opened when something runs short, settlers are sent with good morale, and it builds on its
# plan (mdr_<colony>_auto, herramientas/space_colony.py). Key, money kept for a module, cost of the trip.
COLONIES = tuple((c[0], 2.6, c[2]) for c in sp.COLONY_KEYS)
PLAN_COLONIES = tuple(c[0] for c in sp.COLONY_KEYS)


def flag(o):
    return f"mdr_space_auto_{o}"


def pay(amount, indent):
    return (f"{indent}set_temp_variable = {{ treasury_change = -{amount} }}\n{indent}subtract_from_variable = {{ mdr_space_spend_0 = treasury_change }}\n"
            f"{indent}modify_treasury_effect = yes\n")


def effects():
    s = "# Generated by herramientas/space_auto.py. Automatic mode of the space agency, for the player.\n\n"
    s += "# First time the page opens: the usual choices, and the budget kept where it is.\nmdr_space_auto_defaults = {\n\tif = { limit = { NOT = { has_country_flag = mdr_space_auto_ready } }\n\t\tset_country_flag = mdr_space_auto_ready\n"
    s += "".join(f"\t\tset_country_flag = {flag(o)}\n" for o in DEFAULT_ON)
    s += "".join(f"\t\tset_variable = {{ {v[0]} = {v[5]} }}\n" for k, v in VALUES.items() if k != "target")
    s += "\t\tset_variable = { mdr_space_auto_target = mdr_space_budget }\n\t\tset_variable = { mdr_space_auto_priority = 0 }\n\t}\n\tmdr_space_auto_figures = yes\n}\n\n"
    s += "mdr_space_auto_figures = {\n\tset_variable = { mdr_space_auto_target_pct = mdr_space_auto_target }\n\tdivide_variable = { mdr_space_auto_target_pct = 100 }\n\tadd_to_variable = { mdr_space_auto_dirty = 1 }\n}\n\n"
    s += "# Country scope, weekly, player with the master switch on and an agency.\nmdr_space_auto_weekly = {\n"
    s += "\tset_temp_variable = { mdr_space_auto_short = 0 }\n"
    s += "\tif = { limit = { has_country_flag = mdr_space_auto_cutback check_variable = { var = treasury compare = less_than value = mdr_space_auto_reserve } }\n\t\tset_temp_variable = { mdr_space_auto_short = 1 }\n"
    s += "\t\tif = { limit = { check_variable = { mdr_space_budget > 1 } } add_to_variable = { mdr_space_budget = -1 } ingame_update_setup = yes }\n\t}\n"
    s += "\telse_if = { limit = { has_country_flag = mdr_space_auto_budget NOT = { check_variable = { var = mdr_space_budget compare = equals value = mdr_space_auto_target } } }\n"
    s += "\t\tif = { limit = { check_variable = { var = mdr_space_budget compare = less_than value = mdr_space_auto_target } } add_to_variable = { mdr_space_budget = 5 } if = { limit = { check_variable = { var = mdr_space_budget compare = greater_than value = mdr_space_auto_target } } set_variable = { mdr_space_budget = mdr_space_auto_target } } }\n"
    s += "\t\telse = { add_to_variable = { mdr_space_budget = -5 } if = { limit = { check_variable = { var = mdr_space_budget compare = less_than value = mdr_space_auto_target } } set_variable = { mdr_space_budget = mdr_space_auto_target } } }\n"
    s += "\t\tingame_update_setup = yes\n\t}\n"
    # Goals.
    s += "\tif = { limit = { has_country_flag = mdr_space_auto_goals }\n"
    for g in sp.GOALS:
        s += f"\t\tif = {{ limit = {{ mdr_sg_{g[0]}_met = yes NOT = {{ has_country_flag = mdr_sg_{g[0]}_claimed }} }} set_country_flag = mdr_sg_{g[0]}_claimed add_to_variable = {{ mdr_space_prestige = {g[6]} }} }}\n"
    s += "\t}\n"
    # Nothing more costs money while the treasury is short.
    s += "\tif = { limit = { check_variable = { mdr_space_auto_short = 0 } }\n"
    s += "\t\tif = { limit = { has_country_flag = mdr_space_auto_hq check_variable = { mdr_space_hq < 5 } }\n"
    s += "\t\t\tset_temp_variable = { mdr_space_auto_need = mdr_space_hq_science_cost }\n\t\t\tadd_to_temp_variable = { mdr_space_auto_need = 30 }\n"
    s += "\t\t\tset_temp_variable = { mdr_space_auto_floor = mdr_space_auto_reserve }\n\t\t\tadd_to_temp_variable = { mdr_space_auto_floor = mdr_space_hq_money_cost }\n"
    s += "\t\t\tif = { limit = { check_variable = { var = mdr_space_science compare = greater_than_or_equals value = mdr_space_auto_need } check_variable = { var = treasury compare = greater_than value = mdr_space_auto_floor } } mdr_space_upgrade_hq = yes }\n\t\t}\n"
    s += "\t\tif = { limit = { has_country_flag = mdr_space_auto_staff }\n"
    s += "\t\t\tset_temp_variable = { mdr_space_auto_cap = mdr_space_budget_week }\n\t\t\tmultiply_temp_variable = { mdr_space_auto_cap = 0.6 }\n"
    s += "\t\t\tif = { limit = { check_variable = { var = mdr_space_payroll compare = less_than value = mdr_space_auto_cap } }\n"
    s += "\t\t\t\tset_temp_variable = { mdr_space_auto_ratio = mdr_space_scientists }\n\t\t\t\tmultiply_temp_variable = { mdr_space_auto_ratio = 3 }\n"
    s += "\t\t\t\tif = { limit = { check_variable = { var = mdr_space_engineers compare = less_than value = mdr_space_auto_ratio } } add_to_variable = { mdr_space_engineers = 100 } }\n\t\t\t\telse = { add_to_variable = { mdr_space_scientists = 50 } }\n\t\t\t}\n"
    s += "\t\t\tif = { limit = { has_tech = mdr_sp_crewed check_variable = { mdr_space_astronauts < 12 } } add_to_variable = { mdr_space_astronauts = 2 } }\n\t\t}\n"
    s += "\t\tif = { limit = { has_country_flag = mdr_space_auto_companies } mdr_space_ai_contracts = yes }\n"
    # Colonies.
    s += "\t\tif = { limit = { has_country_flag = mdr_space_auto_colonies }\n"
    for b, build, send in COLONIES:
        p = f"mdr_col_{b}"
        low = " ".join(f"check_variable = {{ {p}_{x} < 30 }}" for x in sp.SUPPLIES)
        s += f"\t\t\tif = {{ limit = {{ has_country_flag = {p} }}\n"
        s += f"\t\t\t\tif = {{ limit = {{ NOT = {{ has_country_flag = {p}_route }} OR = {{ {low} }} }} set_country_flag = {p}_route }}\n"
        s += f"\t\t\t\tset_temp_variable = {{ mdr_space_auto_floor = mdr_space_auto_reserve }}\n\t\t\t\tadd_to_temp_variable = {{ mdr_space_auto_floor = {build} }}\n"
        if b in PLAN_COLONIES:
            s += f"\t\t\t\tif = {{ limit = {{ check_variable = {{ var = treasury compare = greater_than value = mdr_space_auto_floor }} }} mdr_{b}_auto = yes }}\n"
        else:
            s += "\t\t\t\tif = { limit = { check_variable = { var = treasury compare = greater_than value = mdr_space_auto_floor } }\n"
            for n, (module, cond) in enumerate((("greenhouse", f"check_variable = {{ {p}_food < 40 }}"), ("mine", f"OR = {{ check_variable = {{ {p}_water < 40 }} check_variable = {{ {p}_oxygen < 40 }} }}"), ("reactor", f"check_variable = {{ {p}_energy < 40 }}"))):
                s += f"\t\t\t\t\t{'if' if n == 0 else 'else_if'} = {{ limit = {{ {cond} }}\n\t\t\t\t\t\tadd_to_variable = {{ {p}_{module} = 1 }}\n" + pay(build, "\t\t\t\t\t\t") + "\t\t\t\t\t}\n"
            s += "\t\t\t\t}\n"
        s += f"\t\t\t\tset_temp_variable = {{ mdr_space_auto_room = {p}_cap }}\n\t\t\t\tadd_to_temp_variable = {{ mdr_space_auto_room = -3 }}\n"
        s += f"\t\t\t\tset_temp_variable = {{ mdr_space_auto_floor = mdr_space_auto_reserve }}\n\t\t\t\tadd_to_temp_variable = {{ mdr_space_auto_floor = {send} }}\n"
        s += f"\t\t\t\tif = {{ limit = {{ check_variable = {{ {p}_morale > 60 }} check_variable = {{ var = {p}_pop compare = less_than value = mdr_space_auto_room }} check_variable = {{ var = treasury compare = greater_than value = mdr_space_auto_floor }} }} {p}_send = yes }}\n"
        s += "\t\t\t}\n"
    s += "\t\t}\n"
    # One project or mission a week, in the order of the chosen priority.
    s += "\t\tif = { limit = { check_variable = { var = mdr_space_active compare = less_than value = mdr_space_slots } }\n\t\t\tset_temp_variable = { mdr_space_auto_done = 0 }\n"
    projects = [a for a, k in sp.ACTIONS if k == "p"]
    missions = [a for a, k in sp.ACTIONS if k == "m"]
    for prio in range(len(sp.CATS_P) + 1):
        order = projects if prio == 0 else [a for a in projects if a[1] == prio] + [a for a in projects if a[1] != prio]
        s += f"\t\t\tif = {{ limit = {{ check_variable = {{ mdr_space_auto_priority = {prio} }} }}\n"
        for a in order + missions:
            kind = "m" if a in missions else "p"
            gate = "has_country_flag = mdr_space_auto_missions" if kind == "m" else "has_country_flag = mdr_space_auto_projects"
            if kind == "m" and a[1] in sp.ROLLED:
                gate += " check_variable = { var = mdr_space_chance_pct compare = greater_than_or_equals value = mdr_space_auto_min_chance }"
            s += f"\t\t\t\tif = {{ limit = {{ check_variable = {{ mdr_space_auto_done = 0 }} {gate} mdr_sa_{a[0]}_can = yes }}\n"
            s += f"\t\t\t\t\tset_temp_variable = {{ mdr_space_auto_floor = mdr_space_auto_reserve }}\n\t\t\t\t\tadd_to_temp_variable = {{ mdr_space_auto_floor = {a[7]} }}\n"
            s += f"\t\t\t\t\tif = {{ limit = {{ check_variable = {{ var = treasury compare = greater_than value = mdr_space_auto_floor }} }} mdr_sa_{a[0]}_begin = yes set_temp_variable = {{ mdr_space_auto_done = 1 }} }}\n\t\t\t\t}}\n"
        s += "\t\t\t}\n"
    s += "\t\t}\n\t}\n\tmdr_space_auto_figures = yes\n}\n"
    with open("common/scripted_effects/mdr_space_auto.txt", "wb") as f:
        f.write(s.encode("utf-8"))


# ---- Window.
def text(name, x, y, w, key, font="hoi_16mbs", tip=None, fmt="left"):
    end = f'pdx_tooltip = "{tip}"' if tip else "alwaystransparent = yes"
    return f'{T * 2}instantTextboxType = {{ name = "{name}" position = {{ x = {x} y = {y} }} font = "{font}" borderSize = {{ x = 0 y = 0 }} text = "{key}" maxWidth = {w} maxHeight = 22 fixedsize = yes format = {fmt} {end} }}\n'


def checkbox(name, x, y, key, tip):
    s = ""
    for state, sprite in (("off", "GFX_generic_checkbox_open"), ("on", "GFX_generic_checkbox_checked")):
        s += f'{T * 2}buttonType = {{ name = "{name}_{state}" position = {{ x = {x} y = {y} }} spriteType = "{sprite}" clicksound = click_checkbox pdx_tooltip = "{tip}" }}\n'
    return s + text(name + "_label", x + 30, y + 4, 300, key, tip=tip)


def stepper(name, x, y, value_key, tip):
    s = f'{T * 2}buttonType = {{ name = "{name}_minus" position = {{ x = {x} y = {y + 4} }} spriteType = "GFX_small_minus_button" clicksound = click_default pdx_tooltip = "{tip}" }}\n'
    s += text(name + "_value", x + 18, y + 4, 62, value_key, tip=tip, fmt="center")
    return s + f'{T * 2}buttonType = {{ name = "{name}_plus" position = {{ x = {x + 84} y = {y + 4} }} spriteType = "GFX_small_plus_button" clicksound = click_default pdx_tooltip = "{tip}" }}\n'


# Six page buttons in the row (MD's four, space, counter-terror): 106 px wide, 110 apart.
PAGE_W = 106
PAGE_STEP = 110
PAGES = [(1, "AUTOMATION_SETTINGS_GENERAL_PAGE"), (2, "AUTOMATION_SETTINGS_SPACE_PAGE"), (3, "AUTOMATION_SETTINGS_INFLUENCE_PAGE"), (4, "AUTOMATION_SETTINGS_ECONOMY_PAGE"), (5, "MDR_AUTO_PAGE"), (6, "MDR_CT_AUTO_PAGE")]


def gui():
    g = "# Generated by herramientas/space_auto.py.\nguiTypes = {\n"
    # The page, the same size and place as MD's.
    g += f'{T}containerWindowType = {{\n{T * 2}name = "mdr_space_auto_panel"\n{T * 2}position = {{ x = 551 y = 2 }}\n{T * 2}size = {{ width = 710 height = 560 }}\n{T * 2}clipping = no\n{T * 2}show_sound = open_sub_window\n\n'
    g += f'{T * 2}background = {{\n{T * 3}name = "background"\n{T * 3}quadTextureSprite = "GFX_MD_tiled_window1_close"\n{T * 2}}}\n'
    g += text("mdr_auto_title", 20, 14, 350, "AUTOMATION_SETTINGS_TITLE", "hoi_24header")
    g += f'{T * 2}instantTextboxType = {{ name = "mdr_auto_desc" position = {{ x = 20 y = 48 }} font = "hoi_16mbs" borderSize = {{ x = 0 y = 0 }} text = "MDR_AUTO_DESC" maxWidth = 650 maxHeight = 40 fixedsize = yes format = left alwaystransparent = yes }}\n'
    g += f'{T * 2}buttonType = {{ name = "mdr_auto_close" position = {{ x = -38 y = 10 }} quadTextureSprite = "GFX_closebutton" scale = 0.9 shortcut = "ESCAPE" Orientation = "UPPER_RIGHT" clicksound = click_close pdx_tooltip = "CLOSE" }}\n'
    # Left column: the agency, projects and missions.
    g += text("mdr_auto_head_agency", 20, 100, 320, "MDR_AUTO_HEAD_AGENCY", "hoi_20b")
    g += checkbox("mdr_auto_master", 20, 132, "MDR_AUTO_MASTER", "MDR_AUTO_MASTER_TT")
    g += text("mdr_auto_head_work", 20, 178, 320, "MDR_AUTO_HEAD_WORK", "hoi_20b")
    y = 210
    for o in ("projects", "missions"):
        g += checkbox(f"mdr_auto_{o}", 20, y, f"MDR_AUTO_{o.upper()}", f"MDR_AUTO_{o.upper()}_TT")
        y += 32
    g += text("mdr_auto_chance_label", 50, y + 4, 200, "MDR_AUTO_CHANCE", tip="MDR_AUTO_MISSIONS_TT") + stepper("mdr_auto_chance", 236, y, "MDR_AUTO_CHANCE_V", "MDR_AUTO_STEP_TT")
    y += 32
    g += text("mdr_auto_priority_label", 50, y + 4, 120, "MDR_AUTO_PRIORITY", tip="MDR_AUTO_PRIORITY_TT")
    g += f'{T * 2}buttonType = {{ name = "mdr_auto_priority" position = {{ x = 170 y = {y - 2} }} quadTextureSprite = "GFX_mdr_auto_small_btn" buttonFont = "hoi_16mbs" buttonText = "MDR_AUTO_PRIORITY_V" clicksound = click_default pdx_tooltip = "MDR_AUTO_PRIORITY_TT" }}\n'
    y += 36
    for o in ("goals", "hq", "quiet"):
        g += checkbox(f"mdr_auto_{o}", 20, y, f"MDR_AUTO_{o.upper()}", f"MDR_AUTO_{o.upper()}_TT")
        y += 32
    # Right column: money and colonies.
    g += text("mdr_auto_head_money", 370, 100, 320, "MDR_AUTO_HEAD_MONEY", "hoi_20b")
    g += checkbox("mdr_auto_budget", 370, 132, "MDR_AUTO_BUDGET", "MDR_AUTO_BUDGET_TT") + stepper("mdr_auto_target", 586, 164, "MDR_AUTO_TARGET_V", "MDR_AUTO_STEP_TT")
    g += checkbox("mdr_auto_cutback", 370, 196, "MDR_AUTO_CUTBACK", "MDR_AUTO_CUTBACK_TT") + stepper("mdr_auto_reserve", 586, 228, "MDR_AUTO_RESERVE_V", "MDR_AUTO_STEP_TT")
    g += checkbox("mdr_auto_companies", 370, 260, "MDR_AUTO_COMPANIES", "MDR_AUTO_COMPANIES_TT") + checkbox("mdr_auto_staff", 370, 292, "MDR_AUTO_STAFF", "MDR_AUTO_STAFF_TT")
    g += text("mdr_auto_head_colonies", 370, 338, 320, "MDR_AUTO_HEAD_COLONIES", "hoi_20b")
    g += checkbox("mdr_auto_colonies", 370, 370, "MDR_AUTO_COLONIES", "MDR_AUTO_COLONIES_TT")
    g += f'{T * 2}instantTextboxType = {{ name = "mdr_auto_state" position = {{ x = 20 y = 466 }} font = "hoi_16mbs" borderSize = {{ x = 0 y = 0 }} text = "MDR_AUTO_STATE" maxWidth = 670 maxHeight = 40 fixedsize = yes format = left alwaystransparent = yes }}\n'
    # Pages: MD's four and ours, a little narrower so five fit.
    for i, (page, key) in enumerate(PAGES):
        g += f'{T * 2}buttonType = {{ name = "mdr_auto_page_{page}" position = {{ x = {20 + i * PAGE_STEP} y = 518 }} quadTextureSprite = "GFX_mdr_auto_page_btn" buttonFont = "hoi_16mbs" buttonText = "{key}" clicksound = click_default }}\n'
    # The buttons that lead here and to the counter-terror page live inside MD's four pages (copy_md_window): as windows of
    # their own they were covered whenever MD showed a page again.
    g += f"{T}}}\n}}\n"
    with open("interface/mdr_space_auto.gui", "wb") as f:
        f.write(g.encode("utf-8"))


def scripted_gui():
    open_ = "is_ai = no has_country_flag = MD_automation_settings_open"
    redraw = f"{T * 4}mdr_space_auto_figures = yes\n"
    g = "# Generated by herramientas/space_auto.py.\nscripted_gui = {\n"
    g += f'{T}mdr_space_auto_gui = {{\n{T * 2}context_type = player_context\n{T * 2}window_name = "mdr_space_auto_panel"\n{T * 2}parent_window_token = politics_tab\n{T * 2}dirty = mdr_space_auto_dirty\n\n'
    g += f'{T * 2}visible = {{ {open_} check_variable = {{ automation_settings_page = 5 }} }}\n\n{T * 2}effects = {{\n'
    g += f"{T * 3}mdr_auto_close_click = {{\n{T * 4}clr_country_flag = MD_automation_settings_open\n{T * 3}}}\n"
    for page, _ in PAGES[:4] + PAGES[5:]:
        extra = f"{T * 4}space_auto_preview = yes\n" if page == 2 else f"{T * 4}mdr_ct_auto_defaults = yes\n" if page == 6 else ""
        g += f"{T * 3}mdr_auto_page_{page}_click = {{\n{T * 4}set_variable = {{ automation_settings_page = {page} }}\n{extra}{T * 3}}}\n"
    switches = [("master", MASTER[0])] + [(o, flag(o)) for o in OPTIONS]
    for name, fl in switches:
        g += f"{T * 3}mdr_auto_{name}_off_click = {{\n{T * 4}set_country_flag = {fl}\n{redraw}{T * 3}}}\n{T * 3}mdr_auto_{name}_on_click = {{\n{T * 4}clr_country_flag = {fl}\n{redraw}{T * 3}}}\n"
    for name, (var, step, big, low, high, _) in VALUES.items():
        for sign, side in ((-1, "minus"), (1, "plus")):
            for suffix, amount in (("", step), ("_shift", big)):
                g += f"{T * 3}mdr_auto_{name}_{side}{suffix}_click = {{\n{T * 4}add_to_variable = {{ {var} = {sign * amount} }}\n"
                g += f"{T * 4}if = {{ limit = {{ check_variable = {{ {var} < {low} }} }} set_variable = {{ {var} = {low} }} }}\n{T * 4}if = {{ limit = {{ check_variable = {{ {var} > {high} }} }} set_variable = {{ {var} = {high} }} }}\n{redraw}{T * 3}}}\n"
    count = len(sp.CATS_P) + 1
    g += f"{T * 3}mdr_auto_priority_click = {{\n{T * 4}add_to_variable = {{ mdr_space_auto_priority = 1 }}\n{T * 4}if = {{ limit = {{ check_variable = {{ mdr_space_auto_priority > {count - 1} }} }} set_variable = {{ mdr_space_auto_priority = 0 }} }}\n{redraw}{T * 3}}}\n"
    g += f"{T * 2}}}\n\n{T * 2}triggers = {{\n{T * 3}mdr_auto_page_5_click_enabled = {{ always = no }}\n"
    for name, fl in switches:
        g += f"{T * 3}mdr_auto_{name}_on_visible = {{ has_country_flag = {fl} }}\n{T * 3}mdr_auto_{name}_off_visible = {{ NOT = {{ has_country_flag = {fl} }} }}\n"
    # Each click is enabled only with the agency level its control needs (the buttons stay visible, greyed out).
    for name, _ in switches:
        for state in ("on", "off"):
            g += f"{T * 3}mdr_auto_{name}_{state}_click_enabled = {{ {need(name)} }}\n"
    for name in VALUES:
        for side in ("minus", "plus"):
            for suffix in ("", "_shift"):
                g += f"{T * 3}mdr_auto_{name}_{side}{suffix}_click_enabled = {{ {need(name)} }}\n"
    g += f"{T * 3}mdr_auto_priority_click_enabled = {{ {need('priority')} }}\n"
    g += f"{T * 2}}}\n\n{T * 2}ai_enabled = {{ always = no }}\n{T}}}\n}}\n"
    with open("common/scripted_guis/mdr_space_auto_gui.txt", "wb") as f:
        f.write(g.encode("utf-8"))


def loc():
    d = "# Generated by herramientas/space_auto.py.\ndefined_text = {\n\tname = mdr_space_auto_priority_name\n"
    d += "\ttext = {\n\t\ttrigger = { check_variable = { mdr_space_auto_priority = 0 } }\n\t\tlocalization_key = MDR_AUTO_PRIORITY_0\n\t}\n"
    d += "".join(f"\ttext = {{\n\t\ttrigger = {{ check_variable = {{ mdr_space_auto_priority = {i + 1} }} }}\n\t\tlocalization_key = MDR_SPACE_CAT_P{i + 1}\n\t}}\n" for i in range(len(sp.CATS_P)))
    d += "}\n\ndefined_text = {\n\tname = mdr_space_auto_state\n"
    d += "\ttext = {\n\t\ttrigger = { NOT = { check_variable = { mdr_space_tier > 0 } } }\n\t\tlocalization_key = MDR_AUTO_STATE_NONE\n\t}\n"
    d += "\ttext = {\n\t\ttrigger = { NOT = { has_country_flag = mdr_space_auto } }\n\t\tlocalization_key = MDR_AUTO_STATE_OFF\n\t}\n"
    d += "\ttext = {\n\t\ttrigger = { check_variable = { var = treasury compare = less_than value = mdr_space_auto_reserve } }\n\t\tlocalization_key = MDR_AUTO_STATE_SHORT\n\t}\n"
    d += "\ttext = {\n\t\tlocalization_key = MDR_AUTO_STATE_ON\n\t}\n}\n"
    with open("common/scripted_localisation/mdr_space_auto_loc.txt", "wb") as f:
        f.write(d.encode("utf-8"))
    words = {
        "MDR_AUTO_PAGE": ("Espacio", "Space"),
        "MDR_AUTO_TAB_TT": ("Automatizar el programa espacial: proyectos, misiones, presupuesto, empresas, personal y colonias.", "Automate the space programme: projects, missions, budget, companies, staff and colonies."),
        "MDR_AUTO_DESC": ("La agencia espacial puede manejarse sola cada semana. Elegí qué hace y con qué límites; lo demás sigue en su menú.", "The space agency can run itself every week. Choose what it does and within which limits; everything else stays in its menu."),
        "MDR_AUTO_HEAD_AGENCY": ("Agencia espacial", "Space agency"), "MDR_AUTO_HEAD_WORK": ("Proyectos y misiones", "Projects and missions"),
        "MDR_AUTO_HEAD_MONEY": ("Dinero y personal", "Money and staff"), "MDR_AUTO_HEAD_COLONIES": ("Colonias", "Colonies"),
        "MDR_AUTO_MASTER": (MASTER[1], MASTER[2]), "MDR_AUTO_MASTER_TT": (MASTER[3], MASTER[4]),
        "MDR_AUTO_CHANCE": ("Éxito mínimo", "Lowest success"), "MDR_AUTO_CHANCE_V": (VALUE_TEXT["chance"][2], VALUE_TEXT["chance"][2]),
        "MDR_AUTO_TARGET_V": (VALUE_TEXT["target"][2], VALUE_TEXT["target"][2]), "MDR_AUTO_RESERVE_V": (VALUE_TEXT["reserve"][2], VALUE_TEXT["reserve"][2]),
        "MDR_AUTO_STEP_TT": ("Clic: de a uno. §YMayús + clic§!: de a diez (de a cinco en el éxito).", "Click: by one. §YShift + click§!: by ten (by five for success)."),
        "MDR_AUTO_PRIORITY": ("Prioridad", "Priority"), "MDR_AUTO_PRIORITY_V": ("[mdr_space_auto_priority_name]", "[mdr_space_auto_priority_name]"),
        "MDR_AUTO_PRIORITY_TT": ("Qué categoría de proyectos va primero. Clic para cambiar. Equilibrada sigue el orden de la lista.", "Which project category goes first. Click to change. Balanced follows the order of the list."),
        "MDR_AUTO_PRIORITY_0": ("Equilibrada", "Balanced"),
        "MDR_AUTO_STATE": ("[mdr_space_auto_state]", "[mdr_space_auto_state]"),
        "MDR_AUTO_STATE_NONE": ("§gTodavía no hay agencia espacial: se crea desde el menú del Programa Espacial.§!", "§gThere is no space agency yet: it is founded from the Space Programme menu.§!"),
        "MDR_AUTO_STATE_OFF": ("§YModo automático apagado.§! La agencia solo hace lo que se le pide.", "§YAutomatic mode off.§! The agency only does what it is told."),
        "MDR_AUTO_STATE_SHORT": ("§RTesoro debajo de la reserva:§! no inicia nada y recorta si está marcado.", "§RTreasury below the reserve:§! it starts nothing and cuts back if ticked."),
        "MDR_AUTO_STATE_ON": ("§GModo automático encendido.§! Cada semana revisa todo lo marcado.", "§GAutomatic mode on.§! Every week it checks everything ticked."),
    }
    for o, v in OPTIONS.items():
        words[f"MDR_AUTO_{o.upper()}"] = (v[0], v[1])
        words[f"MDR_AUTO_{o.upper()}_TT"] = (v[2], v[3])
    for idx, lang in enumerate(("spanish", "english")):
        y = f"l_{lang}:\n" + "".join(f' {k}: "{v[idx]}"\n' for k, v in words.items())
        with open(f"localisation/{lang}/mdr_space_auto_l_{lang}.yml", "wb") as f:
            f.write(b"\xef\xbb\xbf" + y.encode("utf-8"))


def sprites():
    from make_space_icons import save_dds
    src = Image.open("../Millennium-Dawn-2.0.3/gfx/interface/scripted_gui/missiles/sat_target_button.dds").convert("RGBA")
    # MD's page button, narrower keeping its ends, so five fit in the window.
    w = PAGE_W
    out = Image.new("RGBA", (w, src.height), (0, 0, 0, 0))
    out.paste(src.crop((0, 0, 20, src.height)), (0, 0))
    out.paste(src.crop((20, 0, src.width - 20, src.height)).resize((w - 40, src.height), Image.LANCZOS), (20, 0))
    out.paste(src.crop((src.width - 20, 0, src.width, src.height)), (w - 20, 0))
    save_dds(out, f"{OUT}auto_page_btn.dds")
    small = out.resize((110, 26), Image.LANCZOS)
    save_dds(small, f"{OUT}auto_small_btn.dds")
    gfx = "# Generated by herramientas/space_auto.py.\nspriteTypes = {\n"
    for name, file in (("GFX_mdr_auto_page_btn", "auto_page_btn"), ("GFX_mdr_auto_small_btn", "auto_small_btn")):
        gfx += f'\tspriteType = {{\n\t\tname = "{name}"\n\t\ttextureFile = "{OUT}{file}.dds"\n\t\tnoOfFrames = 1\n\t\teffectFile = "gfx/FX/buttonstate.lua"\n\t}}\n'
    with open("interface/mdr_space_auto.gfx", "wb") as f:
        f.write((gfx + "}\n").encode("utf-8"))


def copy_md_window():
    # Copy of MD's Automation Settings window (interface/MD_automation_settings.gui, see COMPATIBILIDAD.md) with its four
    # page buttons narrower (130 px, our sprite), so the fifth, "Agencia espacial", fits in the same row.
    import re
    src = open("../Millennium-Dawn-2.0.3/interface/MD_automation_settings.gui", encoding="utf-8-sig").read()
    xs = {"20": 20, "190": 20 + PAGE_STEP, "360": 20 + 2 * PAGE_STEP, "530": 20 + 3 * PAGE_STEP}

    count = [0]

    def extra(key, tip, x, name):
        return (f'\n\n\t\tbuttonType = {{\n\t\t\tname = "{name}"\n\t\t\tposition = {{ x = {x} y = 518 }}\n\t\t\tquadTextureSprite = "GFX_mdr_auto_page_btn"\n'
                f'\t\t\tbuttonFont = "hoi_16mbs"\n\t\t\tbuttonText = "{key}"\n\t\t\tpdx_tooltip = "{tip}"\n\t\t\tclicksound = click_default\n\t\t}}')

    def narrow(m):
        block = m.group(0).replace('"GFX_sat_target_button"', '"GFX_mdr_auto_page_btn"')
        block = re.sub(r"position = \{ x = (20|190|360|530) y = 518 \}", lambda p: f"position = {{ x = {xs[p.group(1)]} y = 518 }}", block)
        count[0] += 1
        # After the fourth button of each window: the buttons to the space and counter-terror pages (inside MD's window, so nothing covers them).
        if count[0] % 4 == 0:
            block += extra("MDR_AUTO_PAGE", "MDR_AUTO_TAB_TT", 20 + 4 * PAGE_STEP, "mdr_tab_space_btn") + extra("MDR_CT_AUTO_PAGE", "MDR_CT_AUTO_TAB_TT", 20 + 5 * PAGE_STEP, "mdr_tab_ct_btn")
        return block

    out, n = re.subn(r'buttonType = \{\s*name = "automation_\w+_page_button".*?\n\t\t\}', narrow, src, flags=re.S)
    assert n == 16, n
    with open("interface/MD_automation_settings.gui", "wb") as f:
        f.write(out.encode("utf-8"))


def copy_md_scripted_gui():
    # Copy of MD's scripted GUI of the Automation Settings with, in each of its four pages, the clicks of the two buttons added by
    # copy_md_window (they open our space and counter-terror pages).
    import re
    src = open("../Millennium-Dawn-2.0.3/common/scripted_guis/01_automation_settings_scripted_gui.txt", encoding="utf-8-sig").read().replace("\r\n", "\n")
    add = ("\t\t\tmdr_tab_space_btn_click = {\n\t\t\t\tset_variable = { automation_settings_page = 5 }\n\t\t\t\tmdr_space_auto_defaults = yes\n\t\t\t}\n"
           "\t\t\tmdr_tab_ct_btn_click = {\n\t\t\t\tset_variable = { automation_settings_page = 6 }\n\t\t\t\tmdr_ct_auto_defaults = yes\n\t\t\t}\n")
    out, n = re.subn(r'(window_name = "MD_automation_settings_(?:space_|influence_|economy_)?panel".*?\n\t\teffects = \{\n)', lambda m: m.group(1) + add, src, flags=re.S)
    assert n == 4, n
    with open("common/scripted_guis/01_automation_settings_scripted_gui.txt", "wb") as f:
        f.write(out.encode("utf-8"))


def write_all():
    copy_md_window()
    copy_md_scripted_gui()
    effects()
    gui()
    scripted_gui()
    loc()
    sprites()
    import ct_auto
    ct_auto.write_all()


if __name__ == "__main__":
    write_all()
    print("ok")

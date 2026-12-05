# Automatic mode of the counter-terror system, for the player. It is a sixth page of Millennium Dawn's Automation Settings
# (politics tab), next to the space page (herramientas/space_auto.py, which also writes the shared page sprites and runs this
# file from write_all). Every week, with the master switch on, it picks a terror organisation and runs the chosen national and
# international actions within the limits set. The actions are MD's own AI effects (00_ct_ai_effects.txt: ct_ai_*), so the
# numbers, costs and events are the ones of the menu's buttons; only the domestic security button is copied here (the AI has none).
# Writes: common/scripted_effects/mdr_ct_auto.txt, common/scripted_guis/mdr_ct_auto_gui.txt, interface/mdr_ct_auto.gui,
# common/scripted_localisation/mdr_ct_auto_loc.txt and localisation/*/mdr_ct_auto_l_*.yml.
# Run from the mod folder: python herramientas/ct_auto.py (make_space_gui.py runs it through space_auto.py).
import sys

sys.path.insert(0, "herramientas")
import space_auto as sa

T = "\t"
P = "mdr_ct_auto"
MASTER = (P, "Modo automático", "Automatic mode",
          "Con esto activado, el antiterrorismo se maneja solo cada semana con las opciones de esta página. Nunca gasta poder político por debajo de la reserva.",
          "With this on, counter-terrorism runs itself every week with the options on this page. It never spends political power below the reserve.")
# key: Spanish, English, Spanish tooltip, English tooltip. Flag is mdr_ct_auto_<key>.
OPTIONS = {
    "gather": ("Recolección de inteligencia", "Intel gathering", "Hace la operación de recolección apenas termina su enfriamiento (210 días). Cuesta 100 de poder político y a veces causa protestas.", "Runs the intel gathering operation as soon as its cooldown (210 days) ends. Costs 100 political power and sometimes causes protests."),
    "exploit": ("Explotar con reserva de", "Exploit stored intel at", "Explota la inteligencia acumulada contra la organización cuando llega al valor de la derecha. Es gratis.", "Exploits the intelligence stored against the organisation once it reaches the value on the right. It is free."),
    "infiltrate": ("Infiltrar si el éxito es", "Infiltrate if success is", "Infiltra un agente (50 de poder político) si la chance de éxito, precisión más agencia, llega al valor de la derecha. Una vez por organización; si falla espera su enfriamiento.", "Infiltrates an agent (50 political power) if the chance of success, accuracy plus agency, reaches the value on the right. Once per organisation; after a failure it waits out its cooldown."),
    "analyst": ("Foco de analistas", "Analyst focus", "Pone a los analistas sobre la organización elegida cuando casi no hay precisión específica contra ella (50 de poder político).", "Puts the analysts on the chosen organisation when there is almost no specific accuracy against it (50 political power)."),
    "arrest": ("Arrestar si amenaza más de", "Arrest if threat above", "Arresta simpatizantes (100 de poder político) si la amenaza pasa el valor de la derecha y la precisión es mayor de 15. Baja la amenaza de 2 a 6.", "Arrests sympathizers (100 political power) if the threat passes the value on the right and accuracy is above 15. Lowers the threat by 2 to 6."),
    "seize": ("Confiscar activos", "Seize assets", "Confisca activos (100 de poder político) con la misma amenaza mínima de los arrestos, precisión mayor de 40 y fuera del enfriamiento de 210 días. Da dinero y baja la amenaza.", "Seizes assets (100 political power) at the same minimum threat as arrests, with accuracy above 40 and outside the 210-day cooldown. Gives money and lowers the threat."),
    "funding": ("Gasto antiterror hasta", "Counter-terror spending up to", "Sube la defensa nacional de a 0,5 (50 de poder político, +1% de costo policial) hasta el valor de la derecha.", "Raises national defence by 0.5 (50 political power, +1% police cost) up to the value on the right."),
    "domestic": ("Seguridad interna hasta", "Domestic security up to", "Sube la defensa de a 1 (100 de poder político) hasta el valor de la derecha. Cuesta 2% de popularidad del partido y puede causar protestas. Apagada por defecto.", "Raises defence by 1 (100 political power) up to the value on the right. Costs 2% party popularity and may cause protests. Off by default."),
    "pause": ("Esperar si hay protestas", "Wait while protests last", "No hace recolección, arrestos ni seguridad interna mientras dure la protesta que causaron antes.", "Does no gathering, arrests or domestic security while the protest they caused earlier lasts."),
    "training": ("Entrenar con aliados", "Train with allies", "Ofrece entrenamiento conjunto (100 de poder político) a un miembro de tu facción cada 60 días. Ellos aceptan o no.", "Offers joint training (100 political power) to a member of your faction every 60 days. They accept or not."),
    "advisors": ("Asesores a aliados", "Advisors to allies", "Envía asesores antiterroristas (100 de poder político) a un miembro de tu facción cada 60 días. Ellos aceptan o no.", "Sends counter-terror advisors (100 political power) to a member of your faction every 60 days. They accept or not."),
    "drones": ("Preparar drones", "Prepare drones", "Prepara una operación con drones (100 de poder político) en el país de la sede de la organización, si no es de tu facción y la precisión es mayor de 24. Puede traer consecuencias diplomáticas. Apagado por defecto.", "Prepares a drone operation (100 political power) in the country hosting the organisation's headquarters, if it is not in your faction and accuracy is above 24. May have diplomatic consequences. Off by default."),
}
DEFAULT_ON = ("gather", "exploit", "infiltrate", "analyst", "arrest", "seize", "funding", "pause")
# Numbers: variable, step, shift step, low, high, default, text shown.
VALUES = {
    "reserve": (f"{P}_reserve", 10, 50, 0, 500, 100, "[?mdr_ct_auto_reserve|0]"),
    "acts": (f"{P}_acts", 1, 1, 1, 4, 2, "[?mdr_ct_auto_acts|0]"),
    "minthreat": (f"{P}_minthreat", 1, 5, 0, 90, 15, "[?mdr_ct_auto_minthreat|0]"),
    "store": (f"{P}_store", 1, 5, 1, 30, 1, "[?mdr_ct_auto_store|0]"),
    "infil": (f"{P}_infil", 1, 10, 5, 95, 45, "[?mdr_ct_auto_infil|0]%"),
    "arrestthr": (f"{P}_arrestthr", 1, 5, 30, 95, 40, "[?mdr_ct_auto_arrestthr|0]"),
    "risk": (f"{P}_risk", 1, 10, 0, 100, 60, "[?mdr_ct_auto_risk|0]%"),
    "fund": (f"{P}_fund", 0.5, 1, 0, 6, 2, "[?mdr_ct_auto_fund|1]"),
    "dom": (f"{P}_dom", 1, 1, 0, 8, 3, "[?mdr_ct_auto_dom|0]"),
}
VALUE_LABELS = {
    "reserve": ("Reserva de poder político", "Political power reserve", "Nunca gasta poder político por debajo de este valor. Clic: de a 10. §YMayús + clic§!: de a 50."),
    "acts": ("Acciones por semana", "Actions per week", "Cuántas acciones contra una organización puede hacer cada semana (sin contar explotar, que es gratis). Clic: de a 1."),
    "minthreat": ("Amenaza mínima para actuar", "Lowest threat to act", "No actúa contra una organización cuya amenaza es menor. Clic: de a 1. §YMayús + clic§!: de a 5."),
    "store": ("", "", "Cantidad de inteligencia acumulada a partir de la cual explota. Clic: de a 1. §YMayús + clic§!: de a 5."),
    "infil": ("", "", "Chance de éxito mínima para intentar infiltrar. Clic: de a 1. §YMayús + clic§!: de a 10."),
    "arrestthr": ("", "", "Amenaza mínima (más de 30) para arrestar y confiscar. Clic: de a 1. §YMayús + clic§!: de a 5."),
    "risk": ("Riesgo máximo de protesta", "Highest protest risk", "Los arrestos con más riesgo de protesta que esto no se hacen. El riesgo es 100 menos la precisión y la agencia. Clic: de a 1. §YMayús + clic§!: de a 10."),
    "fund": ("", "", "Defensa nacional que busca el gasto antiterror. Clic: de a 0,5. §YMayús + clic§!: de a 1."),
    "dom": ("", "", "Defensa nacional que busca la seguridad interna. Clic: de a 1."),
}
EN_TIP = {
    "reserve": "Never spends political power below this value. Click: by 10. §YShift + click§!: by 50.",
    "acts": "How many actions against an organisation it may take each week (exploiting does not count, it is free). Click: by 1.",
    "minthreat": "Does not act against an organisation whose threat is lower. Click: by 1. §YShift + click§!: by 5.",
    "store": "Amount of stored intelligence at which it exploits. Click: by 1. §YShift + click§!: by 5.",
    "infil": "Lowest chance of success to try an infiltration. Click: by 1. §YShift + click§!: by 10.",
    "arrestthr": "Lowest threat (above 30) to arrest and seize. Click: by 1. §YShift + click§!: by 5.",
    "risk": "Arrests with a higher protest risk than this are not made. The risk is 100 minus accuracy and agency. Click: by 1. §YShift + click§!: by 10.",
    "fund": "National defence the counter-terror spending aims at. Click: by 0.5. §YShift + click§!: by 1.",
    "dom": "National defence the domestic security aims at. Click: by 1.",
}
# Last action codes, in the order of the status line.
LAST = ("none", "gather", "infiltrate", "arrest", "seize", "analyst", "funding", "domestic", "training", "advisors", "drones", "exploit")
LAST_ES = ("ninguna", "recolección de inteligencia", "infiltración", "arrestos", "confiscación de activos", "foco de analistas", "gasto antiterror", "seguridad interna", "entrenamiento conjunto", "asesores", "drones", "explotar inteligencia")
LAST_EN = ("none", "intel gathering", "infiltration", "arrests", "asset seizure", "analyst focus", "counter-terror spending", "domestic security", "joint training", "advisors", "drones", "exploiting intel")
MODES = ("Mayor amenaza", "Rotar entre todas", "La elegida en el menú"), ("Highest threat", "Rotate through all", "The one picked in the menu")


def flag(o):
    return f"{P}_{o}"


def need(cost, ind):
    # political power needed: the reserve plus the cost
    return f"{ind}set_temp_variable = {{ mdr_ct_need = {P}_reserve }}\n{ind}add_to_temp_variable = {{ mdr_ct_need = {cost} }}\n"


PP_OK = "NOT = { check_variable = { political_power_var < mdr_ct_need } }"
LEFT = "check_variable = { mdr_ct_acts < mdr_ct_auto_acts }"


def done(code, ind):
    return f"{ind}add_to_temp_variable = {{ mdr_ct_acts = 1 }}\n{ind}set_variable = {{ {P}_last = {code} }}\n{ind}add_to_variable = {{ {P}_total = 1 }}\n"


def effects():
    s = "# Generated by herramientas/ct_auto.py. Automatic mode of the counter-terror system, for the player.\n\n"
    s += "# First time the page opens: the usual choices and limits.\nmdr_ct_auto_defaults = {\n\tif = { limit = { NOT = { has_country_flag = mdr_ct_auto_ready } }\n\t\tset_country_flag = mdr_ct_auto_ready\n"
    s += "".join(f"\t\tset_country_flag = {flag(o)}\n" for o in DEFAULT_ON)
    s += "".join(f"\t\tset_variable = {{ {v[0]} = {v[5]} }}\n" for v in VALUES.values())
    s += f"\t\tset_variable = {{ {P}_mode = 0 }}\n\t}}\n\tadd_to_variable = {{ {P}_dirty = 1 }}\n}}\n\n"
    s += "# Country scope, weekly: the player with the master switch on.\nmdr_ct_auto_weekly = {\n"
    s += "\tif = { limit = { NOT = { salafist_caliphate_are_in_power = yes } NOT = { salafist_caliphate_are_in_coalition = yes } }\n"
    s += "\t\tset_temp_variable = { mdr_ct_saved_org = selected_org }\n\t\tset_temp_variable = { mdr_ct_acts = 0 }\n\t\tset_temp_variable = { mdr_ct_n = global.active_terror_orgs^num }\n"
    s += f"\t\tset_variable = {{ {P}_t = -1 }}\n"
    s += "\t\tif = { limit = { check_variable = { mdr_ct_n > 0 } }\n"
    # Target: highest threat, rotate, or the menu's.
    s += f"\t\t\tif = {{ limit = {{ check_variable = {{ {P}_mode = 0 }} }}\n\t\t\t\tset_variable = {{ {P}_sc = -1 }}\n"
    s += "\t\t\t\tfor_each_loop = {\n\t\t\t\t\tarray = global.active_terror_orgs\n\t\t\t\t\tvalue = v\n\t\t\t\t\tindex = i\n"
    s += f"\t\t\t\t\tif = {{ limit = {{ check_variable = {{ global.active_terror_org_threat_lvl^i > {P}_sc }} }}\n\t\t\t\t\t\tset_variable = {{ {P}_sc = global.active_terror_org_threat_lvl^i }}\n\t\t\t\t\t\tset_variable = {{ {P}_t = i }}\n\t\t\t\t\t}}\n\t\t\t\t}}\n\t\t\t}}\n"
    s += f"\t\t\telse_if = {{ limit = {{ check_variable = {{ {P}_mode = 1 }} }}\n\t\t\t\tadd_to_variable = {{ {P}_rot = 1 }}\n"
    s += f"\t\t\t\tif = {{ limit = {{ check_variable = {{ var = {P}_rot compare = greater_than_or_equals value = mdr_ct_n }} }} set_variable = {{ {P}_rot = 0 }} }}\n\t\t\t\tset_variable = {{ {P}_t = {P}_rot }}\n\t\t\t}}\n"
    s += f"\t\t\telse = {{\n\t\t\t\tif = {{ limit = {{ check_variable = {{ var = mdr_ct_saved_org compare = greater_than_or_equals value = 0 }} check_variable = {{ var = mdr_ct_saved_org compare = less_than value = mdr_ct_n }} }} set_variable = {{ {P}_t = mdr_ct_saved_org }} }}\n\t\t\t}}\n\t\t}}\n"
    # With a target and enough threat, the actions against the organisation.
    s += f"\t\tif = {{ limit = {{ check_variable = {{ {P}_t > -1 }} }}\n\t\t\tset_variable = {{ selected_org = {P}_t }}\n"
    s += f"\t\t\tif = {{ limit = {{ NOT = {{ check_variable = {{ global.active_terror_org_threat_lvl^selected_org < {P}_minthreat }} }} }}\n"
    s += "\t\t\t\tset_temp_variable = { mdr_ct_org_id = global.active_terror_orgs^selected_org }\n"
    ind = "\t\t\t\t"
    # Exploit: free.
    s += f"{ind}if = {{ limit = {{ has_country_flag = {flag('exploit')} check_variable = {{ ct_mass_gather_store_var^selected_org > 0 }} NOT = {{ check_variable = {{ ct_mass_gather_store_var^selected_org < {P}_store }} }} }}\n{ind}\tct_ai_exploit_intel = yes\n{ind}\tset_variable = {{ {P}_last = 11 }}\n{ind}\tadd_to_variable = {{ {P}_total = 1 }}\n{ind}}}\n"
    # Gather.
    s += f"{ind}if = {{ limit = {{ has_country_flag = {flag('gather')} {LEFT} NOT = {{ has_country_flag = recent_ct_intel_op }} OR = {{ NOT = {{ has_country_flag = {flag('pause')} }} NOT = {{ has_idea = CT_internet_monitoring }} }} }}\n"
    s += need(100, ind + "\t") + f"{ind}\tif = {{ limit = {{ {PP_OK} }}\n{ind}\t\tct_ai_mass_gathering = yes\n" + done(1, ind + "\t\t") + f"{ind}\t}}\n{ind}}}\n"
    # Infiltrate.
    s += f"{ind}if = {{ limit = {{ has_country_flag = {flag('infiltrate')} {LEFT} NOT = {{ check_variable = {{ ct_infiltrated_org_arr^mdr_ct_org_id > 0 }} }} NOT = {{ check_variable = {{ ct_failed_infil_org_arr^mdr_ct_org_id > 0 }} }} }}\n"
    s += f"{ind}\tset_temp_variable = {{ mdr_ct_succ = {{ value = international_terror_org_intel^selected_org add = ct_intel_agency_value }} }}\n"
    s += need(50, ind + "\t") + f"{ind}\tif = {{ limit = {{ {PP_OK} NOT = {{ check_variable = {{ mdr_ct_succ < {P}_infil }} }} }}\n{ind}\t\tct_ai_infiltrate_agent = yes\n" + done(2, ind + "\t\t") + f"{ind}\t}}\n{ind}}}\n"
    # Arrest.
    s += f"{ind}if = {{ limit = {{ has_country_flag = {flag('arrest')} {LEFT} check_variable = {{ global.active_terror_org_threat_lvl^selected_org > {P}_arrestthr }} check_variable = {{ international_terror_org_intel^selected_org > 15 }} OR = {{ NOT = {{ has_country_flag = {flag('pause')} }} NOT = {{ has_idea = CT_protesting_arrests }} }} }}\n"
    s += f"{ind}\tset_temp_variable = {{ mdr_ct_risk = {{ value = 100 subtract = international_terror_org_intel^selected_org subtract = ct_intel_agency_value }} }}\n"
    s += need(100, ind + "\t") + f"{ind}\tif = {{ limit = {{ {PP_OK} NOT = {{ check_variable = {{ mdr_ct_risk > {P}_risk }} }} }}\n{ind}\t\tct_ai_arrest_sympathizers = yes\n" + done(3, ind + "\t\t") + f"{ind}\t}}\n{ind}}}\n"
    # Seize.
    s += f"{ind}if = {{ limit = {{ has_country_flag = {flag('seize')} {LEFT} NOT = {{ has_country_flag = recent_ct_asset_seizure }} check_variable = {{ global.active_terror_org_threat_lvl^selected_org > {P}_arrestthr }} check_variable = {{ international_terror_org_intel^selected_org > 40 }} }}\n"
    s += need(100, ind + "\t") + f"{ind}\tif = {{ limit = {{ {PP_OK} }}\n{ind}\t\tct_ai_seize_assets = yes\n" + done(4, ind + "\t\t") + f"{ind}\t}}\n{ind}}}\n"
    # Analyst focus.
    s += f"{ind}if = {{ limit = {{ has_country_flag = {flag('analyst')} {LEFT} check_variable = {{ international_terror_org_specific_intel^selected_org < 0.10 }} }}\n"
    s += need(50, ind + "\t") + f"{ind}\tif = {{ limit = {{ {PP_OK} }}\n{ind}\t\tct_ai_analyst_focus = yes\n" + done(5, ind + "\t\t") + f"{ind}\t}}\n{ind}}}\n"
    # Drones: the country hosting the headquarters, once, if it is not of our faction.
    s += f"{ind}if = {{ limit = {{ has_country_flag = {flag('drones')} NOT = {{ has_country_flag = {P}_cd_drones }} check_variable = {{ international_terror_org_intel^selected_org > 24 }} }}\n"
    s += f"{ind}\tset_temp_variable = {{ mdr_ct_hq = global.active_terror_hq_country^selected_org }}\n" + need(100, ind + "\t")
    s += f"{ind}\tif = {{ limit = {{ {PP_OK} var:mdr_ct_hq = {{ exists = yes NOT = {{ tag = ROOT }} NOT = {{ is_in_faction_with = ROOT }} NOT = {{ has_country_flag = ct_drone_op_prepared_by@ROOT }} }} }}\n"
    s += f"{ind}\t\tadd_political_power = -100\n{ind}\t\tvar:mdr_ct_hq = {{ set_country_flag = ct_drone_op_prepared_by@ROOT }}\n{ind}\t\tset_country_flag = {{ flag = {P}_cd_drones days = 90 value = 1 }}\n" + done(10, ind + "\t\t") + f"{ind}\t}}\n{ind}}}\n"
    s += "\t\t\t}\n\t\t}\n"
    # National security: defence kept at the targets (it does not need a target organisation).
    s += "\t\tif = { limit = { has_country_flag = " + flag("funding") + f" check_variable = {{ ct_home_defense_var < {P}_fund }} }}\n" + need(50, "\t\t\t")
    s += f"\t\t\tif = {{ limit = {{ {PP_OK} }}\n\t\t\t\tct_ai_increase_funding = yes\n\t\t\t\tset_variable = {{ {P}_last = 6 }}\n\t\t\t\tadd_to_variable = {{ {P}_total = 1 }}\n\t\t\t\tadd_to_temp_variable = {{ mdr_ct_acts = 1 }}\n\t\t\t}}\n\t\t}}\n"
    s += "\t\tif = { limit = { has_country_flag = " + flag("domestic") + f" check_variable = {{ ct_home_defense_var < {P}_dom }} OR = {{ NOT = {{ has_country_flag = {flag('pause')} }} NOT = {{ has_idea = CT_internet_monitoring }} }} }}\n" + need(100, "\t\t\t")
    s += f"\t\t\tif = {{ limit = {{ {PP_OK} }}\n\t\t\t\tmdr_ct_auto_domestic_security = yes\n\t\t\t\tset_variable = {{ {P}_last = 7 }}\n\t\t\t\tadd_to_variable = {{ {P}_total = 1 }}\n\t\t\t\tadd_to_temp_variable = {{ mdr_ct_acts = 1 }}\n\t\t\t}}\n\t\t}}\n"
    # International: a member of our faction, every 60 days.
    for key, event, last in (("training", "MD_terror.11", 8), ("advisors", "MD_terror.13", 9)):
        extra = "NOT = { has_country_flag = has_recent_joint_exercise@ROOT } NOT = { has_country_flag = refused_joint_exercises@ROOT }" if key == "training" else "NOT = { has_country_flag = has_ct_advisor_from@ROOT } NOT = { has_country_flag = refused_ct_advisors_from@ROOT }"
        lim = f"exists = yes is_valid_ct_nation_target = yes is_in_faction_with = ROOT no_jihadist_government = yes {extra}"
        s += f"\t\tif = {{ limit = {{ has_country_flag = {flag(key)} NOT = {{ has_country_flag = {P}_cd_{key} }} any_country = {{ {lim} }} }}\n"
        s += need(100, "\t\t\t") + f"\t\t\tif = {{ limit = {{ {PP_OK} }}\n\t\t\t\tadd_political_power = -100\n\t\t\t\trandom_country = {{ limit = {{ {lim} }} country_event = {event} }}\n"
        s += f"\t\t\t\tset_country_flag = {{ flag = {P}_cd_{key} days = 60 value = 1 }}\n\t\t\t\tset_variable = {{ {P}_last = {last} }}\n\t\t\t\tadd_to_variable = {{ {P}_total = 1 }}\n\t\t\t\tadd_to_temp_variable = {{ mdr_ct_acts = 1 }}\n\t\t\t}}\n\t\t}}\n"
    s += "\t\tset_variable = { selected_org = mdr_ct_saved_org }\n\t\tif = { limit = { check_variable = { mdr_ct_acts > 0 } } international_systems_update = yes }\n"
    s += f"\t\tadd_to_variable = {{ {P}_dirty = 1 }}\n\t}}\n}}\n\n"
    # Domestic security: the button of the menu (the AI has none).
    s += "# Domestic security, as the menu button does it: -100 political power, -2% party popularity, +1 defence and detection, protests if the coalition is weak.\nmdr_ct_auto_domestic_security = {\n\tadd_political_power = -100\n"
    s += "\tset_temp_variable = { party_popularity_increase = -0.02 }\n\tchange_relative_party_popularity = yes\n\tadd_to_variable = { ct_home_defense_var = 1 }\n\tadd_to_variable = { ct_global_base_detect_var = 1 }\n"
    s += "\tset_temp_variable = { mdr_ct_fail = { value = 100 subtract = { value = government_coalition_strength multiply = 100 } } }\n\trandom = { chance = mdr_ct_fail country_event = MD_terror.9 }\n}\n"
    with open("common/scripted_effects/mdr_ct_auto.txt", "wb") as f:
        f.write(s.encode("utf-8"))


# ---- Window.
def check(name, x, y, key, tip, width=190):
    s = ""
    for state, sprite in (("off", "GFX_generic_checkbox_open"), ("on", "GFX_generic_checkbox_checked")):
        s += f'{T * 2}buttonType = {{ name = "{name}_{state}" position = {{ x = {x} y = {y} }} spriteType = "{sprite}" clicksound = click_checkbox pdx_tooltip = "{tip}" }}\n'
    return s + sa.text(name + "_label", x + 30, y + 4, width, key, tip=tip)


def row(name, x, y, key, tip):
    # a label with a stepper on its right
    return sa.text(name + "_label", x + 30, y + 4, 190, key, tip=tip)


def gui():
    g = "# Generated by herramientas/ct_auto.py.\nguiTypes = {\n"
    g += f'{T}containerWindowType = {{\n{T * 2}name = "mdr_ct_auto_panel"\n{T * 2}position = {{ x = 551 y = 2 }}\n{T * 2}size = {{ width = 710 height = 560 }}\n{T * 2}clipping = no\n{T * 2}show_sound = open_sub_window\n\n'
    g += f'{T * 2}background = {{\n{T * 3}name = "background"\n{T * 3}quadTextureSprite = "GFX_MD_tiled_window1_close"\n{T * 2}}}\n'
    g += sa.text("mdr_ct_title", 20, 14, 350, "AUTOMATION_SETTINGS_TITLE", "hoi_24header")
    g += f'{T * 2}instantTextboxType = {{ name = "mdr_ct_desc" position = {{ x = 20 y = 48 }} font = "hoi_16mbs" borderSize = {{ x = 0 y = 0 }} text = "MDR_CT_AUTO_DESC" maxWidth = 650 maxHeight = 40 fixedsize = yes format = left alwaystransparent = yes }}\n'
    g += f'{T * 2}buttonType = {{ name = "mdr_ct_close" position = {{ x = -38 y = 10 }} quadTextureSprite = "GFX_closebutton" scale = 0.9 shortcut = "ESCAPE" Orientation = "UPPER_RIGHT" clicksound = click_close pdx_tooltip = "CLOSE" }}\n'

    def stepper_row(key, x, y):
        # label (checkbox keys use their own text) and the stepper at x + 226
        return sa.stepper(f"mdr_ct_{key}", x + 226, y, f"MDR_CT_AUTO_{key.upper()}_V", f"MDR_CT_AUTO_{key.upper()}_TT")

    def vlabel(key, x, y):
        return sa.text(f"mdr_ct_{key}_label", x + 30, y + 4, 190, f"MDR_CT_AUTO_{key.upper()}", tip=f"MDR_CT_AUTO_{key.upper()}_TT")

    def opt(o, x, y):
        return check(f"mdr_ct_{o}", x, y, f"MDR_CT_AUTO_{o.upper()}", f"MDR_CT_AUTO_{o.upper()}_TT")

    L, R = 20, 360
    # Left: control and intelligence.
    g += sa.text("mdr_ct_head_control", L, 96, 330, "MDR_CT_AUTO_HEAD_CONTROL", "hoi_20b")
    g += check("mdr_ct_master", L, 124, "MDR_CT_AUTO_MASTER", "MDR_CT_AUTO_MASTER_TT", 300)
    g += sa.text("mdr_ct_mode_label", L + 30, 158, 100, "MDR_CT_AUTO_MODE", tip="MDR_CT_AUTO_MODE_TT")
    g += f'{T * 2}buttonType = {{ name = "mdr_ct_mode" position = {{ x = {L + 130} y = 152 }} quadTextureSprite = "GFX_mdr_auto_small_btn" buttonFont = "hoi_16mbs" buttonText = "MDR_CT_AUTO_MODE_V" clicksound = click_default pdx_tooltip = "MDR_CT_AUTO_MODE_TT" }}\n'
    y = 184
    for key in ("reserve", "acts", "minthreat"):
        g += vlabel(key, L, y) + stepper_row(key, L, y)
        y += 28
    g += opt("pause", L, y)
    y += 40
    g += sa.text("mdr_ct_head_intel", L, y, 330, "MDR_CT_AUTO_HEAD_INTEL", "hoi_20b")
    y += 28
    g += opt("gather", L, y)
    y += 28
    g += opt("exploit", L, y) + stepper_row("store", L, y)
    y += 28
    g += opt("infiltrate", L, y) + stepper_row("infil", L, y)
    y += 28
    g += opt("analyst", L, y)
    # Right: hard measures, national security, international.
    g += sa.text("mdr_ct_head_hard", R, 96, 330, "MDR_CT_AUTO_HEAD_HARD", "hoi_20b")
    g += opt("arrest", R, 124) + stepper_row("arrestthr", R, 124)
    g += vlabel("risk", R, 152) + stepper_row("risk", R, 152)
    g += opt("seize", R, 180)
    g += sa.text("mdr_ct_head_home", R, 224, 330, "MDR_CT_AUTO_HEAD_HOME", "hoi_20b")
    g += opt("funding", R, 252) + stepper_row("fund", R, 252)
    g += opt("domestic", R, 280) + stepper_row("dom", R, 280)
    g += sa.text("mdr_ct_head_intl", R, 324, 330, "MDR_CT_AUTO_HEAD_INTL", "hoi_20b")
    g += opt("training", R, 352) + opt("advisors", R, 380) + opt("drones", R, 408)
    g += f'{T * 2}instantTextboxType = {{ name = "mdr_ct_state" position = {{ x = 20 y = 462 }} font = "hoi_16mbs" borderSize = {{ x = 0 y = 0 }} text = "MDR_CT_AUTO_STATE" maxWidth = 670 maxHeight = 22 fixedsize = yes format = left alwaystransparent = yes }}\n'
    g += f'{T * 2}instantTextboxType = {{ name = "mdr_ct_last" position = {{ x = 20 y = 486 }} font = "hoi_16mbs" borderSize = {{ x = 0 y = 0 }} text = "MDR_CT_AUTO_LAST" maxWidth = 670 maxHeight = 22 fixedsize = yes format = left alwaystransparent = yes }}\n'
    for i, (page, key) in enumerate(sa.PAGES):
        g += f'{T * 2}buttonType = {{ name = "mdr_ct_page_{page}" position = {{ x = {20 + i * sa.PAGE_STEP} y = 518 }} quadTextureSprite = "GFX_mdr_auto_page_btn" buttonFont = "hoi_16mbs" buttonText = "{key}" clicksound = click_default }}\n'
    # The button that leads here lives inside MD's four pages (space_auto.copy_md_window).
    g += f"{T}}}\n}}\n"
    with open("interface/mdr_ct_auto.gui", "wb") as f:
        f.write(g.encode("utf-8"))


def scripted_gui():
    open_ = "is_ai = no has_country_flag = MD_automation_settings_open"
    redraw = f"{T * 4}add_to_variable = {{ {P}_dirty = 1 }}\n"
    g = "# Generated by herramientas/ct_auto.py.\nscripted_gui = {\n"
    g += f'{T}mdr_ct_auto_gui = {{\n{T * 2}context_type = player_context\n{T * 2}window_name = "mdr_ct_auto_panel"\n{T * 2}parent_window_token = politics_tab\n{T * 2}dirty = {P}_dirty\n\n'
    g += f'{T * 2}visible = {{ {open_} check_variable = {{ automation_settings_page = 6 }} }}\n\n{T * 2}effects = {{\n'
    g += f"{T * 3}mdr_ct_close_click = {{\n{T * 4}clr_country_flag = MD_automation_settings_open\n{T * 3}}}\n"
    for page, _ in sa.PAGES[:5]:
        extra = f"{T * 4}space_auto_preview = yes\n" if page == 2 else f"{T * 4}mdr_space_auto_defaults = yes\n" if page == 5 else ""
        g += f"{T * 3}mdr_ct_page_{page}_click = {{\n{T * 4}set_variable = {{ automation_settings_page = {page} }}\n{extra}{T * 3}}}\n"
    switches = [("master", MASTER[0])] + [(o, flag(o)) for o in OPTIONS]
    for name, fl in switches:
        g += f"{T * 3}mdr_ct_{name}_off_click = {{\n{T * 4}set_country_flag = {fl}\n{redraw}{T * 3}}}\n{T * 3}mdr_ct_{name}_on_click = {{\n{T * 4}clr_country_flag = {fl}\n{redraw}{T * 3}}}\n"
    for name, (var, step, big, low, high, _, _t) in VALUES.items():
        for sign, side in ((-1, "minus"), (1, "plus")):
            for suffix, amount in (("", step), ("_shift", big)):
                g += f"{T * 3}mdr_ct_{name}_{side}{suffix}_click = {{\n{T * 4}add_to_variable = {{ {var} = {sign * amount} }}\n"
                g += f"{T * 4}if = {{ limit = {{ check_variable = {{ {var} < {low} }} }} set_variable = {{ {var} = {low} }} }}\n{T * 4}if = {{ limit = {{ check_variable = {{ {var} > {high} }} }} set_variable = {{ {var} = {high} }} }}\n{redraw}{T * 3}}}\n"
    g += f"{T * 3}mdr_ct_mode_click = {{\n{T * 4}add_to_variable = {{ {P}_mode = 1 }}\n{T * 4}if = {{ limit = {{ check_variable = {{ {P}_mode > 2 }} }} set_variable = {{ {P}_mode = 0 }} }}\n{redraw}{T * 3}}}\n"
    g += f"{T * 2}}}\n\n{T * 2}triggers = {{\n{T * 3}mdr_ct_page_6_click_enabled = {{ always = no }}\n"
    for name, fl in switches:
        g += f"{T * 3}mdr_ct_{name}_on_visible = {{ has_country_flag = {fl} }}\n{T * 3}mdr_ct_{name}_off_visible = {{ NOT = {{ has_country_flag = {fl} }} }}\n"
    g += f"{T * 2}}}\n\n{T * 2}ai_enabled = {{ always = no }}\n{T}}}\n}}\n"
    with open("common/scripted_guis/mdr_ct_auto_gui.txt", "wb") as f:
        f.write(g.encode("utf-8"))


def loc():
    d = "# Generated by herramientas/ct_auto.py.\ndefined_text = {\n\tname = mdr_ct_auto_mode_name\n"
    for i in range(3):
        d += f"\ttext = {{\n\t\ttrigger = {{ check_variable = {{ {P}_mode = {i} }} }}\n\t\tlocalization_key = MDR_CT_AUTO_MODE_{i}\n\t}}\n"
    d += "}\n\ndefined_text = {\n\tname = mdr_ct_auto_last_name\n"
    for i, k in enumerate(LAST):
        d += f"\ttext = {{\n\t\ttrigger = {{ check_variable = {{ {P}_last = {i} }} }}\n\t\tlocalization_key = MDR_CT_AUTO_LAST_{i}\n\t}}\n"
    d += "}\n\ndefined_text = {\n\tname = mdr_ct_auto_state\n"
    d += f"\ttext = {{\n\t\ttrigger = {{ NOT = {{ has_country_flag = {P} }} }}\n\t\tlocalization_key = MDR_CT_AUTO_STATE_OFF\n\t}}\n"
    d += f"\ttext = {{\n\t\ttrigger = {{ NOT = {{ check_variable = {{ var = political_power_var compare = greater_than value = {P}_reserve }} }} }}\n\t\tlocalization_key = MDR_CT_AUTO_STATE_SHORT\n\t}}\n"
    d += "\ttext = {\n\t\tlocalization_key = MDR_CT_AUTO_STATE_ON\n\t}\n}\n"
    with open("common/scripted_localisation/mdr_ct_auto_loc.txt", "wb") as f:
        f.write(d.encode("utf-8"))
    words = {
        "MDR_CT_AUTO_PAGE": ("Contraterror", "Counter-Terror"),
        "MDR_CT_AUTO_TAB_TT": ("Automatizar el antiterrorismo: inteligencia, arrestos, confiscaciones, defensa nacional y cooperación internacional.", "Automate counter-terrorism: intelligence, arrests, seizures, national defence and international cooperation."),
        "MDR_CT_AUTO_DESC": ("El antiterrorismo puede manejarse solo cada semana contra la organización que elijas. Usa las mismas acciones, costos y eventos que los botones del menú.", "Counter-terrorism can run itself every week against the organisation you choose. It uses the same actions, costs and events as the menu's buttons."),
        "MDR_CT_AUTO_HEAD_CONTROL": ("Control", "Control"), "MDR_CT_AUTO_HEAD_INTEL": ("Inteligencia", "Intelligence"),
        "MDR_CT_AUTO_HEAD_HARD": ("Medidas duras", "Hard measures"), "MDR_CT_AUTO_HEAD_HOME": ("Seguridad nacional", "National security"),
        "MDR_CT_AUTO_HEAD_INTL": ("Internacional", "International"),
        "MDR_CT_AUTO_MASTER": (MASTER[1], MASTER[2]), "MDR_CT_AUTO_MASTER_TT": (MASTER[3], MASTER[4]),
        "MDR_CT_AUTO_MODE": ("Objetivo", "Target"), "MDR_CT_AUTO_MODE_V": ("[mdr_ct_auto_mode_name]", "[mdr_ct_auto_mode_name]"),
        "MDR_CT_AUTO_MODE_TT": ("Contra qué organización actúa cada semana. Clic para cambiar. Rotar va pasando por todas, una por semana.", "Which organisation it acts against each week. Click to change. Rotate goes through all of them, one a week."),
        "MDR_CT_AUTO_STATE": ("[mdr_ct_auto_state]", "[mdr_ct_auto_state]"),
        "MDR_CT_AUTO_STATE_OFF": ("§YModo automático apagado.§! Solo pasa lo que hagas con los botones del menú.", "§YAutomatic mode off.§! Only what you do with the menu's buttons happens."),
        "MDR_CT_AUTO_STATE_SHORT": ("§RPoder político por debajo de la reserva:§! no hace nada hasta que suba.", "§RPolitical power below the reserve:§! it does nothing until it rises."),
        "MDR_CT_AUTO_STATE_ON": ("§GModo automático encendido.§! Cada semana revisa todo lo marcado.", "§GAutomatic mode on.§! Every week it checks everything ticked."),
        "MDR_CT_AUTO_LAST": ("Última acción: §Y[mdr_ct_auto_last_name]§!. Acciones hechas: §Y[?mdr_ct_auto_total|0]§!.", "Last action: §Y[mdr_ct_auto_last_name]§!. Actions taken: §Y[?mdr_ct_auto_total|0]§!."),
    }
    for i in range(3):
        words[f"MDR_CT_AUTO_MODE_{i}"] = (MODES[0][i], MODES[1][i])
    for i in range(len(LAST)):
        words[f"MDR_CT_AUTO_LAST_{i}"] = (LAST_ES[i], LAST_EN[i])
    for o, v in OPTIONS.items():
        words[f"MDR_CT_AUTO_{o.upper()}"] = (v[0], v[1])
        words[f"MDR_CT_AUTO_{o.upper()}_TT"] = (v[2], v[3])
    for k, v in VALUE_LABELS.items():
        if v[0]:
            words[f"MDR_CT_AUTO_{k.upper()}"] = (v[0], v[1])
        words[f"MDR_CT_AUTO_{k.upper()}_TT"] = (v[2], EN_TIP[k])
        words[f"MDR_CT_AUTO_{k.upper()}_V"] = (VALUES[k][6], VALUES[k][6])
    for idx, lang in enumerate(("spanish", "english")):
        y = f"l_{lang}:\n" + "".join(f' {k}: "{v[idx]}"\n' for k, v in words.items())
        with open(f"localisation/{lang}/mdr_ct_auto_l_{lang}.yml", "wb") as f:
            f.write(b"\xef\xbb\xbf" + y.encode("utf-8"))


def write_all():
    effects()
    gui()
    scripted_gui()
    loc()


if __name__ == "__main__":
    write_all()
    print("ok")

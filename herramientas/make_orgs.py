"""Regional organisations: one button for everybody, arrows between them and the six new pages. Run from the mod folder:

    python herramientas/make_orgs.py                 everything
    python herramientas/make_orgs.py brics asean     only those (the shared files are always written)
    python herramientas/make_orgs.py --fondos        only the windows' art (org_fondos.py), without the law lists
    python herramientas/make_orgs.py --sin-arte      without images, a few seconds

After it: anotar_eventos.py and then make_diag_opciones.py.
Tables: orgs_data.py (pages and which opens first) and <org>_data.py. Engine: org_base.py. The European Union (Millennium Dawn's) and MERCOSUR
(make_mercosur.py) keep their own windows: here they only get the arrows.
"""
import importlib
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import org_base as B
from mdr_gen import ROOT, Mod, fmt
from orgs_data import DEFAULT, PAGES

MODS_ = {k: f"{k}_data" for _n, k, _t in PAGES[2:]}
EU, MER = 1, 2


def shared(orgs):
    m = Mod("mdr_org", "make_orgs.py")
    last = PAGES[-1][0]
    have = [n for n, k, _t in PAGES if n < 3 or any(o.D.PAGE == n for o in orgs)]
    name = {n: B.two(t) for n, _k, t in PAGES}
    file = {n: k for n, k, _t in PAGES}
    # ---- which page opens first
    t = "# Page a country opens by default (orgs_data.py): the first condition that holds.\n"
    for i, (n, c) in enumerate(DEFAULT):
        cond = c if "=" in c else B.tag_or(c)
        t += f"mdr_org_home_{i} = {{ {cond} }}\n"
    t += "mdr_org_eu_on = { NOT = { has_global_flag = GAME_RULE_eu_disabled } }\nmdr_org_any_open = { OR = { has_country_flag = mdr_org_open has_country_flag = mdr_mer_open has_country_flag = new_EU_open } }\n"
    m.write("common/scripted_triggers/mdr_orgs_triggers.txt", t)

    pick = "".join(f"{'if' if i == 0 else 'else_if'} = {{ limit = {{ mdr_org_home_{i} = yes }} set_variable = {{ mdr_org_page = {n} }} }}\n" for i, (n, _c) in enumerate(DEFAULT))
    call = lambda s: "\n".join(f"{o.K}_{s} = yes" for o in orgs)
    e = f"""
    # ---- window ----
    mdr_org_touch = {{
        add_to_variable = {{ global.mdr_org_dirty = 1 }}
        if = {{ limit = {{ check_variable = {{ global.mdr_org_dirty > 9999 }} }} set_variable = {{ global.mdr_org_dirty = 1 }} }}
    }}
    mdr_org_close = {{
        clr_country_flag = new_EU_open
        clr_country_flag = mdr_mer_open
        clr_country_flag = mdr_mer_leave_ask
        clr_country_flag = mdr_org_open
        clr_country_flag = mdr_org_leave_ask
    }}
    # Player scope: opens its own organisation.
    mdr_org_open_home = {{
        {pick}
        else = {{ set_variable = {{ mdr_org_page = {EU} }} }}
        if = {{ limit = {{ check_variable = {{ mdr_org_page = {EU} }} NOT = {{ mdr_org_eu_on = yes }} }} set_variable = {{ mdr_org_page = {MER} }} }}
        mdr_org_show = yes
    }}
    # Shows the page mdr_org_page. The European Union opens as with Millennium Dawn's own button.
    mdr_org_show = {{
        mdr_orgs_start = yes        # a game saved before these pages existed: they start now and not at the end of the month
        mdr_org_close = yes
        if = {{ limit = {{ NOT = {{ check_variable = {{ mdr_org_tab > 0 }} }} }} set_variable = {{ mdr_org_tab = 1 }} }}
        if = {{ limit = {{ check_variable = {{ mdr_org_page = {EU} }} }}
            eu_screen_selection = yes
            set_country_flag = new_EU_open
            set_country_flag = show_offices_screen
            update_eu_dirty_variable = yes
        }}
        else_if = {{ limit = {{ check_variable = {{ mdr_org_page = {MER} }} }} mdr_mer_show = yes }}
        else = {{ set_country_flag = mdr_org_open }}
        {" ".join(f"if = {{ limit = {{ check_variable = {{ mdr_org_page = {o.D.PAGE} }} }} if = {{ limit = {{ {o.K}_on = yes }} {o.K}_shares = yes }} {o.K}_odds_calc = yes {o.K}_touch = yes }}" for o in orgs)}
        mdr_org_touch = yes
    }}
    mdr_org_next = {{
        add_to_variable = {{ mdr_org_page = 1 }}
        if = {{ limit = {{ check_variable = {{ mdr_org_page > {last} }} }} set_variable = {{ mdr_org_page = 1 }} }}
        if = {{ limit = {{ check_variable = {{ mdr_org_page = {EU} }} NOT = {{ mdr_org_eu_on = yes }} }} set_variable = {{ mdr_org_page = {MER} }} }}
        mdr_org_show = yes
    }}
    mdr_org_prev = {{
        subtract_from_variable = {{ mdr_org_page = 1 }}
        if = {{ limit = {{ check_variable = {{ mdr_org_page = {EU} }} NOT = {{ mdr_org_eu_on = yes }} }} set_variable = {{ mdr_org_page = 0 }} }}
        if = {{ limit = {{ check_variable = {{ mdr_org_page < 1 }} }} set_variable = {{ mdr_org_page = {last} }} }}
        mdr_org_show = yes
    }}

    # Country scope, input treasury_change in billions: 3.1% of the GDP at most, up or down.
    mdr_org_money = {{
        set_temp_variable = {{ mdr_org_cap = {{ value = gdp_total multiply = 0.031 }} }}
        if = {{ limit = {{ check_variable = {{ treasury_change > mdr_org_cap }} }} set_temp_variable = {{ treasury_change = mdr_org_cap }} }}
        set_temp_variable = {{ mdr_org_cap = {{ value = gdp_total multiply = -0.031 }} }}
        if = {{ limit = {{ check_variable = {{ treasury_change < mdr_org_cap }} }} set_temp_variable = {{ treasury_change = mdr_org_cap }} }}
        modify_treasury_effect = yes
    }}

    # ---- calendar (mdr_on_actions.txt and mdr_2020_past.txt) ----
    mdr_orgs_start = {{ {call('start')} }}
    mdr_orgs_monthly_world = {{ {call('monthly_world')}
        # The AI votes through the European Union's window, that now hangs from ours: this shows whether it still does.
        if = {{ limit = {{ mdr_diag_on = yes }} log = "MDR DIAG INFO Organizaciones: UE con [?global.EU_member^num|0] miembros y [?global.EU_passed_votes^num|0] normas aprobadas [GetDateText]" }}
    }}
    mdr_orgs_2020 = {{ {call('2020')} }}
    mdr_orgs_2020_check = {{
        set_variable = {{ global.mdr_org_bad = 0 }}
        {call('2020_check')}
        log = "[GetDateText]: MDR 2020 ORG FIN: [?global.mdr_org_bad|0] fallas"
    }}

    # ---- diagnostics: forced test of the 2000 start, days 236 and 237 (after the eight countries, before the wars) ----
    mdr_orgs_diag_1 = {{ set_variable = {{ global.mdr_org_bad = 0 }}
        every_country = {{ limit = {{ is_ai = no }}
            mdr_org_open_home = yes
            if = {{ limit = {{ mdr_org_any_open = yes }} log = "MDR DIAG OK Organizaciones: el boton abre la pagina [?mdr_org_page|0] [GetDateText]" }} else = {{ add_to_variable = {{ global.mdr_org_bad = 1 }} log = "MDR DIAG FALLA Organizaciones: el boton no abre nada [GetDateText]" }}
            set_variable = {{ mdr_org_page0 = mdr_org_page }}
            for_loop_effect = {{ start = 0 end = {last - 1} value = mdr_org_i mdr_org_next = yes }}
            for_loop_effect = {{ start = 0 end = {last - 1} value = mdr_org_i mdr_org_prev = yes }}
            if = {{ limit = {{ check_variable = {{ mdr_org_page = mdr_org_page0 }} }} log = "MDR DIAG OK Organizaciones: las flechas van y vuelven [GetDateText]" }} else = {{ add_to_variable = {{ global.mdr_org_bad = 1 }} log = "MDR DIAG FALLA Organizaciones: las flechas no vuelven a la pagina de inicio ([?mdr_org_page|0]) [GetDateText]" }}
            clear_variable = mdr_org_page0
            mdr_org_close = yes
        }}
        {call('diag_1')} }}
    mdr_orgs_diag_2 = {{ {call('diag_2')}
        if = {{ limit = {{ NOT = {{ check_variable = {{ global.mdr_org_bad > 0 }} }} }} log = "MDR DIAG ORGANIZACIONES FIN: 0 fallas [GetDateText]" }} else = {{ log = "MDR DIAG ORGANIZACIONES FIN: [?global.mdr_org_bad|0] fallas [GetDateText]" }} }}
    """
    m.write("common/scripted_effects/mdr_orgs.txt", e)
    m.write("common/on_actions/mdr_orgs_on_actions.txt", """on_actions = { on_daily_USA = { effect = {
        if = { limit = { mdr_diag_on = yes }
            if = { limit = { mdr_start_2020 = yes check_variable = { global.mdr_diag_days = 2 } } mdr_orgs_2020_check = yes }
            else_if = { limit = { NOT = { mdr_start_2020 = yes } check_variable = { global.mdr_diag_days = 236 } } mdr_orgs_diag_1 = yes }
            else_if = { limit = { NOT = { mdr_start_2020 = yes } check_variable = { global.mdr_diag_days = 237 } } mdr_orgs_diag_2 = yes } }
    } } }""", "# Diagnostic rule only. The monthly pass and the start hang from mdr_on_actions.txt.\n")
    m.write("common/opinion_modifiers/mdr_orgs_opinion.txt", """opinion_modifiers = {
        mdr_org_partner = { value = 13 decay = 0.13 }
        mdr_org_grateful = { value = 21 decay = 0.17 }
        mdr_org_insulted = { value = -23 decay = 0.19 }
        mdr_org_vetoed = { value = -7 decay = 0.27 }
        }""")

    # ---- dynamic texts
    # The button shows the organisation on screen while the menu is open, and the country's own one when it is closed (what a click would open).
    sprite = lambda n: "GFX_EU_help_button_custom" if n == EU else f"GFX_mdr_{'mer' if n == MER else 'org_' + file[n]}_button"
    s = "defined_text = { name = MdrOrgButton " + " ".join(f"text = {{ trigger = {{ mdr_org_any_open = yes check_variable = {{ mdr_org_page = {n} }} }} localization_key = {sprite(n)} }}" for n in have) + " " + " ".join(f"text = {{ trigger = {{ mdr_org_home_{i} = yes }} localization_key = GFX_mdr_{'mer' if n == MER else 'org_' + file[n]}_button }}" for i, (n, _c) in enumerate(DEFAULT))
    s += " text = { trigger = { mdr_org_eu_on = yes } localization_key = GFX_EU_help_button_custom } text = { localization_key = GFX_mdr_mer_button } }\n"
    s += "defined_text = { name = MdrOrgHome " + " ".join(f"text = {{ trigger = {{ mdr_org_home_{i} = yes }} localization_key = MDR_ORG_P{n} }}" for i, (n, _c) in enumerate(DEFAULT)) + f" text = {{ trigger = {{ mdr_org_eu_on = yes }} localization_key = MDR_ORG_P{EU} }} text = {{ localization_key = MDR_ORG_P{MER} }} }}\n"
    page = lambda n: f"trigger = {{ check_variable = {{ mdr_org_page = {n} }} }}"
    s += "defined_text = { name = MdrOrgBg " + f"text = {{ {page(EU)} localization_key = GFX_euro_background_new }} " + " ".join(f"text = {{ {page(o.D.PAGE)} localization_key = GFX_mdr_org_{o.D.FILE}_background }}" for o in orgs) + " text = { localization_key = GFX_mdr_mer_background } }\n"
    nxt = lambda n: n % last + 1
    s += "defined_text = { name = MdrOrgNext " + f"text = {{ trigger = {{ check_variable = {{ mdr_org_page = {last} }} NOT = {{ mdr_org_eu_on = yes }} }} localization_key = MDR_ORG_P{MER} }} " + " ".join(f"text = {{ {page(n)} localization_key = MDR_ORG_P{nxt(n)} }}" for n in range(1, last + 1)) + " }\n"
    s += "defined_text = { name = MdrOrgPrev " + f"text = {{ trigger = {{ check_variable = {{ mdr_org_page = {MER} }} NOT = {{ mdr_org_eu_on = yes }} }} localization_key = MDR_ORG_P{last} }} " + " ".join(f"text = {{ {page(n)} localization_key = MDR_ORG_P{(n - 2) % last + 1} }}" for n in range(1, last + 1)) + " }\n"
    m.write("common/scripted_localisation/mdr_orgs_loc.txt", s)
    for g in sorted(set(__import__("re").findall(r"localization_key = (GFX_\w+)", s))):
        m.loc(g, g, g)          # the text of an "image" property is the name of the sprite
    for n in name:
        m.loc(f"MDR_ORG_P{n}", *name[n])

    # ---- windows: the button, the shared frame and the arrows of the three windows
    flag = {"eu": "has_country_flag = new_EU_open", "org": "OR = { has_country_flag = mdr_org_open has_country_flag = mdr_mer_open }"}
    arrows = lambda k, parent: f"""mdr_org_arrows_{k}_gui = {{ context_type = player_context window_name = mdr_org_arrows_{k} parent_scripted_gui = {parent} dirty = global.mdr_org_dirty
        visible = {{ is_ai = no {flag[k]} }} ai_enabled = {{ always = no }}
        effects = {{ mdr_org_prev_{k}_click = {{ mdr_org_prev = yes }} mdr_org_next_{k}_click = {{ mdr_org_next = yes }} }} }}"""
    g = f"""scripted_gui = {{
    # One button for every player, where Millennium Dawn's European Union one is (that one is hidden in our copy of 01_european_union_guis.txt).
    mdr_org_button_gui = {{ context_type = player_context window_name = mdr_org_button_window dirty = global.mdr_org_dirty
        visible = {{ is_ai = no }} ai_enabled = {{ always = no }}
        effects = {{ mdr_org_button_click = {{ if = {{ limit = {{ mdr_org_any_open = yes }} mdr_org_close = yes mdr_org_touch = yes }} else = {{ mdr_org_open_home = yes }} }} }}
        properties = {{ mdr_org_button = {{ x = global.var_missiles_button_x image = "[MdrOrgButton]" }} }}
    }}
    # The frame of every page is in 00_mdr_orgs_frame_gui.txt.
    {arrows("eu", "european_union_gui")}
    {arrows("org", "mdr_org_gui")}
    }}"""
    m.write("common/scripted_guis/mdr_orgs_gui.txt", g)
    # The game reads the files in alphabetical order and a parent_scripted_gui has to exist already ("Parent window ... is not found": the page is drawn in the
    # corner of the screen). So the frame goes first, also before 01_european_union_guis.txt.
    m.write("common/scripted_guis/00_mdr_orgs_frame_gui.txt", f"""scripted_gui = {{
    # The only window that can be dragged: every page hangs from it (European Union, MERCOSUR and mdr_*_gui.txt), so they all stay in the same place.
    # It stays "visible" for the AI because Millennium Dawn's European Union pages, that the AI uses to vote, hang from it. The AI has nothing to do here.
    mdr_org_gui = {{ context_type = player_context window_name = mdr_org_window dirty = global.mdr_org_dirty
        visible = {{ OR = {{ is_ai = yes mdr_org_any_open = yes }} }} ai_enabled = {{ always = no }}
        effects = {{ mdr_org_close_btn_click = {{ mdr_org_close = yes mdr_org_touch = yes }} }}
        properties = {{ mdr_org_bg = {{ image = "[MdrOrgBg]" }} }}
    }}
    }}""")
    # The frame needs a real background under its picture (mdr_org_bg changes with the page and lets the mouse through): without one it cannot be dragged.
    w = ['''containerWindowType = { name = "mdr_org_button_window" position = { x = 738 y = 35 }
        buttonType = { name = "mdr_org_button" spriteType = "GFX_EU_help_button_custom" position = { x = 0 y = 0 } shortcut = "shift+i" pdx_tooltip = "MDR_ORG_BTN_TT" pdx_tooltip_delayed = "MDR_ORG_BTN_DTT" scale = 0.9 } }''',
         f'''containerWindowType = {{ name = "mdr_org_window" size = {{ width = 659 height = 665 }} position = {{ x = 215 y = 0 }} clipping = no orientation = center origo = center moveable = yes
        background = {{ name = "Background" quadTextureSprite = "GFX_mdr_mer_background" }}
        iconType = {{ name = "mdr_org_bg" position = {{ x = 0 y = 0 }} quadTextureSprite = "GFX_mdr_mer_background" alwaystransparent = yes }}
        {B.btn("mdr_org_close_btn", 610, 15, "", "MDR_ORG_CLOSE_TT", "GFX_closebutton", extra='shortcut = "ESCAPE"')} }}''']
    for k in ("eu", "org"):
        w.append(B.win(f"mdr_org_arrows_{k}", B.btn(f"mdr_org_prev_{k}", 0, 0, "", "MDR_ORG_PREV_TT", "GFX_mdr_org_arrow_left") + B.btn(f"mdr_org_next_{k}", 330, 0, "", "MDR_ORG_NEXT_TT", "GFX_mdr_org_arrow_right"), 149, 41, 362, 32))
    eu_window()
    m.write("interface/mdr_orgs.gui", "guiTypes = { " + "\n".join(w) + " }")
    sp = [("arrow_left", "arrow_left", 1), ("arrow_right", "arrow_right", 1)] + [(f"{o.D.FILE}_{x}", f"{o.D.FILE}_{x}", 0) for o in orgs for x in ("button", "background")]
    m.write("interface/mdr_orgs.gfx", "spriteTypes = { " + " ".join(f'spriteType = {{ name = "GFX_mdr_org_{n}" texturefile = "gfx/interface/mdr/orgs/{f}.dds"' + (' effectFile = "gfx/FX/buttonstate.lua"' if fx else "") + (" legacy_lazy_load = no" if "button" in n else "") + " }" for n, f, fx in sp) + " }")

    for k, v in {
        "BTN_TT": "§YOrganizaciones regionales§! (Mayús + I)|§YRegional organisations§! (Shift + I)",
        "BTN_DTT": "Abre §Y[MdrOrgHome]§!. Con las flechas se pasa a las demás: UE, MERCOSUR, BRICS, Unión Africana, Golfo, OCS, ASEAN y Liga Árabe. Quien no es miembro puede mirar, pero no votar.|Opens §Y[MdrOrgHome]§!. The arrows lead to the others: EU, MERCOSUR, BRICS, African Union, Gulf, SCO, ASEAN and Arab League. Non-members may look but not vote.",
        "PREV_TT": "Anterior: §Y[MdrOrgPrev]§!|Previous: §Y[MdrOrgPrev]§!", "NEXT_TT": "Siguiente: §Y[MdrOrgNext]§!|Next: §Y[MdrOrgNext]§!",
        "MAP_DTT": "Abre el diagrama en el navegador del juego: requisitos, categorías y exclusiones.|Opens the diagram in the game's browser: requirements, categories and exclusions.", "LIST_EN": "EN|EN", "LIST_EN_TT": "Lista en inglés|List in English",
        "CLOSE_TT": "Cerrar|Close", "VACANT": "§gVacante§!|§gVacant§!", "RETIRE": "Dejar el cargo|Leave office", "RETIRE_TT": "Renunciamos al cargo que tenemos (11 de poder político). No podremos postularnos por 180 días.|We resign the office we hold (11 political power). We cannot run again for 180 days.",
        "LEAVE": "Salir|Leave", "LEAVE2": "¿Seguro? Firmar|Sure? Sign",
        "BACK_ASK": "Pedir el reingreso|Ask to come back",
        "BACK_ASK_TT": "Pedir a los miembros que nos dejen volver. Cuesta 75 de poder político y se vota durante 30 días; los miembros ofendidos pueden decir que no.|Ask the members to let us back in. Costs 75 political power and the vote lasts 30 days; offended members may say no.",
        "H_COUNTRY": "País|Country", "H_POP": "Población|Population", "H_SHARE": "% del total|% of total", "H_C": "Comp.|Comm.", "H_B": "Incump.|Breaches",
        "H_C_TT": "Compromiso, de 0 a 100: cuánto cree cada gobierno en la organización. Decide los votos de la IA.|Commitment, 0 to 100: how much each government believes in the organisation. It decides the AI's votes.",
        "H_B_TT": "Incumplimientos, de 0 a 12. Con 5 se puede pedir la suspensión; con 7 un país ya no propone nada. El buen comportamiento los baja.|Breaches, 0 to 12. At 5 a suspension can be requested; at 7 a country can no longer table anything. Good conduct lowers them.",
        "MOOD_5": "§Gconvencido§!|§Gbeliever§!", "MOOD_4": "§Gcomprometido§!|§Gcommitted§!", "MOOD_3": "§Ypragmático§!|§Ypragmatic§!", "MOOD_2": "§Odesconfiado§!|§Owary§!", "MOOD_1": "§Rdistante§!|§Rdistant§!",
        "ST_MEMBER": "§Gmiembro§!|§Gmember§!", "ST_SUSP": "§Rsuspendido§!|§Rsuspended§!", "ST_OUT": "§gno es miembro§!|§gnot a member§!",
        "C_HP": "A favor (país)|For (country)", "C_HM": "En contra (país)|Against (country)", "C_BP": "A favor (todos)|For (everyone)", "C_BM": "En contra (todos)|Against (everyone)",
        "C_HP_TT": "Campaña a favor en nuestro país: entre 3 y 8 puntos más de compromiso. Cuesta 31 de poder político; una cada 120 días.|Campaign in favour at home: 3 to 8 points more commitment. Costs 31 political power; one every 120 days.",
        "C_HM_TT": "Campaña en contra en nuestro país: entre 3 y 8 puntos menos de compromiso. Cuesta 31 de poder político; una cada 120 días.|Campaign against at home: 3 to 8 points less commitment. Costs 31 political power; one every 120 days.",
        "VOTE_T": "En votación|On the table", "PROP_T": "Proponer (75 de poder político; 25 si presidimos)|Table a decision (75 political power; 25 in the chair)",
        "MY_YES": "§Ga favor§!|§Gin favour§!", "MY_NO": "§Ren contra§!|§Ragainst§!", "MY_ABS": "§gabstención§!|§gabstention§!", "B_YES": "A favor|In favour", "B_NO": "En contra|Against", "B_ABS": "Abstenerse|Abstain",
        "RULE_CONSENSUS": "Regla: §Yconsenso§!, un solo «no» la frena; abstenerse, no.|Rule: §Yconsensus§!, a single no stops it; an abstention does not.",
        "RULE_MINUS2": "Regla: §Yconsenso flexible§!, hacen falta tres «no» para frenarla.|Rule: §Yflexible consensus§!, it takes three noes to stop it.",
        "RULE_TWO_THIRDS": "Regla: §Ydos tercios§! de los votos emitidos.|Rule: §Ytwo thirds§! of the votes cast.", "RULE_MAJORITY": "Regla: §Ymayoría simple§! de los votos emitidos.|Rule: §Ysimple majority§! of the votes cast.",
        "BL": "Pedir crédito|Take a loan", "BR": "Cancelar deuda|Pay off debt", "BD": "No pagar más|Stop paying",
        "BR_TT": "Pagamos todo lo que debemos.|We pay everything we owe.", "BD_TT": "§RBorramos la deuda.§! Menos compromiso, socios ofendidos y nunca más un crédito.|§RWe wipe the debt.§! Less commitment, offended members and never another loan.",
    }.items():
        m.loc("MDR_ORG_" + k, *B.two(v))
    for k, v in {
        "back_cd_tt": "No salimos ni pedimos volver en los últimos 180 días.|We have not left or asked to return in the last 180 days.",
        "back_cause_tt": "Ya no rige la causa de la suspensión.|The cause of the suspension is over.",
        "no_vote_tt": "No hay otra votación en curso.|No other vote is under way.", "wait_tt": "No propusimos nada en los últimos 120 días.|We have not tabled anything in the last 120 days.", "breach_tt": "Tenemos menos de 7 incumplimientos.|We have fewer than 7 breaches.",
        "repeal_dep_tt": "Ninguna norma vigente depende de esta.|No decision in force depends on this one.", "decl_ok_tt": "Si la mitad de los miembros la apoya, se aplica en el acto.|If half the members back it, it applies at once.",
        "office_free_tt": "El cargo está vacante.|The office is vacant.", "office_law_tt": "La norma que lo crea está vigente.|The decision that creates it is in force.", "office_one_tt": "No tenemos otro cargo electivo de la organización.|We hold no other elected office of the organisation.", "office_cd_tt": "No perdimos ni dejamos un cargo en los últimos 180 días.|We have not lost or left an office in the last 180 days.",
        "flip_side_tt": "Votó distinto que nosotros y es un gobierno de la IA.|It voted against us and is run by the AI.", "flip_once_tt": "Todavía no convencimos a nadie en esta votación.|We have not persuaded anyone in this vote yet.", "act_cd_tt": "Pasó el plazo desde la última vez.|Enough time has passed since the last one.",
        "partner": "Socios en una organización regional|Partners in a regional organisation", "grateful": "Un buen gesto entre socios|A good gesture among partners", "insulted": "Agravio en una organización regional|Slighted in a regional organisation", "vetoed": "Voto en contra|Vote against us",
    }.items():
        m.loc("mdr_org_" + k, *B.two(v))
    m.write_loc("mdr_orgs")
    m.check_sprites(["GFX_EU_help_button_custom", "GFX_closebutton", "GFX_mdr_mer_background", "GFX_mdr_mer_button"])


def eu_window():
    """Millennium Dawn's eu.gui with its main window turned into a page of the shared frame: no position, background nor dragging of its own."""
    s = (B.MD / "interface/eu.gui").read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    old = """		position = { x = 215 y = 0 }
		clipping = no
		orientation = center
		origo = center
		moveable = yes

		background = {
			name = "EU_main_background_window_screen"
			quadTextureSprite = "GFX_euro_background_new"
		}
"""
    assert s.count(old) == 1, "eu.gui of Millennium Dawn changed"
    s = s.replace(old, "\t\tposition = { x = 0 y = 0 }\n\t\tclipping = no\n\t\t# Realpolitik: background and dragging are those of mdr_org_window (make_orgs.py)\n")
    (ROOT / "interface/eu.gui").write_text(s, encoding="utf-8", newline="\n")
    # Our copy of the scripted GUI (its other changes are in COMPATIBILIDAD.md) hangs it from the frame.
    p = ROOT / "common/scripted_guis/01_european_union_guis.txt"
    b = p.read_bytes().decode("utf-8")
    a = 'window_name = "EU_main_background_window"'
    assert b.count(a) == 1
    if "parent_scripted_gui = mdr_org_gui" not in b:
        p.write_bytes(b.replace(a, a + ("\r\n" if "\r\n" in b else "\n") + "\t\tparent_scripted_gui = mdr_org_gui # Realpolitik").encode("utf-8"))
    # Its own closing cross has to refresh the shared frame and the button, that only change with global.mdr_org_dirty.
    b = p.read_bytes().decode("utf-8")
    m = re.search(r"euro_close_button_click = \{[^}]*?clr_country_flag = new_EU_open", b)
    assert m, "euro_close_button_click of Millennium Dawn changed"
    if "mdr_org_touch" not in b[m.end():m.end() + 60]:
        p.write_bytes((b[:m.end()] + " mdr_org_touch = yes # Realpolitik" + b[m.end():]).encode("utf-8"))


def arrow_art():
    """Gold triangle on Millennium Dawn's small round plate, redrawn at a comfortable size."""
    from PIL import Image, ImageDraw
    s, k = 32, 8
    im = Image.new("RGBA", (s * k, s * k), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([k, k, (s - 1) * k, (s - 1) * k], fill=(20, 18, 15, 255), outline=(150, 118, 66, 255), width=int(1.8 * k))
    d.ellipse([4 * k, 3.4 * k, (s - 4) * k, 17 * k], fill=(52, 46, 38, 255))
    d.ellipse([3.6 * k, 7 * k, (s - 3.6) * k, (s - 3.6) * k], fill=(30, 27, 23, 255))
    d.polygon([(12.2 * k, 8.4 * k), (23.4 * k, 16 * k), (12.2 * k, 23.6 * k)], fill=(222, 182, 104, 255), outline=(94, 70, 34, 255))
    r = im.resize((s, s), Image.LANCZOS)
    out = ROOT / "gfx/interface/mdr/orgs"
    B.save_dds(r, out / "arrow_right.dds")
    B.save_dds(r.transpose(Image.FLIP_LEFT_RIGHT), out / "arrow_left.dds")


if __name__ == "__main__":
    # The images take a while (search of the law list): without names each organisation is built in its own process, at the same time.
    want = [a for a in sys.argv[1:] if not a.startswith("--")]
    ready = [k for k in MODS_ if (ROOT / f"herramientas/{MODS_[k]}.py").exists()]
    orgs = [B.Org(importlib.import_module(MODS_[k])) for k in ready]
    if "--una" not in sys.argv:
        shared(orgs)
        arrow_art()
    if "--fondos" in sys.argv:
        for o in orgs:
            o.art(lists=False)
    elif want or "--sin-arte" in sys.argv:
        for o in orgs:
            if not want or o.D.FILE in want:
                o.build("--sin-arte" not in sys.argv)
    else:
        jobs = [subprocess.Popen([sys.executable, __file__, "--una", k]) for k in ready]
        sys.exit(max(j.wait() for j in jobs))

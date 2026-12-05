"""Multinationals tab (Realpolitik) inside Millennium Dawn's International Systems window.

Same pattern as the treaties tab (interface/mdr_treaties.gui, common/scripted_guis/mdr_treaties_gui.txt): a button in
the title row, left of the treaties button, and a panel that shows while no Millennium Dawn tab is open. One row per
company, six pages by sector. Conditions and effects come from make_mnc.py, so the tab and the decisions never differ.

Writes:
  interface/mdr_mnc.gui                       tab button and panel
  interface/mdr_mnc_tab.gfx                   button sprites
  common/scripted_guis/mdr_mnc_gui.txt        visibility, enabled conditions and click effects
  localisation/{spanish,english}/mdr_mnc_tab_l_*.yml
Run from the mod folder after make_mnc.py:  python herramientas/make_mnc_tab.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_mnc as M

ROOT = M.ROOT
# page id, Spanish, English, sectors
PAGES = [
    (1, "Petróleo", "Oil", ["oil"]),
    (2, "Minerales", "Minerals", ["mining", "uranium", "rare"]),
    (3, "Alimentos", "Food", ["agro", "retail"]),
    (4, "Industria", "Industry", ["industry", "shipping"]),
    (5, "Tecnología", "Tech", ["tech"]),
    (6, "Farmacia", "Pharma", ["pharma"]),
]
ROW_Y0, ROW_STEP = 168, 40
# stock decision icons by sector (own art replaces them when the sheets are cut)
SEC_ICON = {"oil": "oil", "mining": "steel", "uranium": "tungsten", "rare": "chromium", "agro": "cargo_crate",
            "retail": "cargo_crate", "industry": "industry", "shipping": "cargo_crate", "tech": "aluminium",
            "pharma": "attract_foreign_investor"}


def page_of(sec):
    return next(p[0] for p in PAGES if sec in p[3])


def rows():
    """[(company tuple, page, row index)]"""
    cnt = {p[0]: 0 for p in PAGES}
    out = []
    for c in M.COMPANIES:
        pg = page_of(c[3])
        out.append((c, pg, cnt[pg]))
        cnt[pg] += 1
    assert max(cnt.values()) * ROW_STEP + ROW_Y0 < 690, cnt
    return out


sec_of = {c[0]: c[3] for c in M.COMPANIES}


def gen_gui():
    o = ["guiTypes = {",
         "\t# Multinationals tab button, in the title row of Millennium Dawn's International Systems window, left of the treaties button.",
         "\tcontainerWindowType = {", '\t\tname = "mdr_mnc_tab_window"', "\t\tposition = { x = 408 y = 10 }",
         "\t\tsize = { width = 44 height = 30 }", ""]
    for st in ("off", "on"):
        o += ["\t\tbuttonType = {", f'\t\t\tname = "mdr_mnc_tab_{st}"', "\t\t\tposition = { x = 0 y = 0 }",
              f'\t\t\tspriteType = "GFX_mdr_mnc_tab_{st}"', '\t\t\tpdx_tooltip = "MDR_MNC_TAB_TT"',
              '\t\t\tpdx_tooltip_delayed = "MDR_MNC_TAB_TT_DELAYED"']
        if st == "off":
            o += ["\t\t\tclicksound = click_checkbox"]
        o += ["\t\t}", ""]
    o += ["\t}", "", "\tcontainerWindowType = {", '\t\tname = "mdr_mnc_window"', "\t\tposition = { x = 20 y = 100 }",
          "\t\tsize = { width = 510 height = 690 }", "",
          "\t\tinstantTextboxType = {", '\t\t\tname = "mdr_mnc_title"', "\t\t\tposition = { x = 0 y = 0 }",
          '\t\t\tfont = "hoi_20b"', '\t\t\ttext = "MDR_MNC_PANEL_TITLE"', "\t\t\tmaxWidth = 510", "\t\t\tmaxHeight = 26",
          "\t\t\tformat = centre", "\t\t}", "",
          "\t\tinstantTextboxType = {", '\t\t\tname = "mdr_mnc_intro"', "\t\t\tposition = { x = 0 y = 30 }",
          '\t\t\tfont = "hoi_16mbs"', '\t\t\ttext = "MDR_MNC_PANEL_INTRO"', "\t\t\tmaxWidth = 505", "\t\t\tmaxHeight = 64",
          "\t\t\tfixedsize = yes", "\t\t\tformat = left", "\t\t}", ""]
    # page buttons: 6 across 510 px
    for pid, _es, _en, _s in PAGES:
        x = 4 + ((pid - 1) % 3) * 168
        y = 96 + ((pid - 1) // 3) * 34
        for sel in ("", "_sel"):
            o += ["\t\tbuttonType = {", f'\t\t\tname = "mdr_mn_pg_{pid}{sel}"', f"\t\t\tposition = {{ x = {x} y = {y} }}",
                  '\t\t\tquadTextureSprite = "GFX_button_123x34"', "\t\t\tsize = { width = 162 height = 30 }",
                  '\t\t\tbuttonFont = "hoi_16mbs"', f'\t\t\tbuttonText = "MDR_MNC_PG_{pid}{sel.upper()}"',
                  "\t\t\tclicksound = click_default", "\t\t}", ""]
    # decoration icons (sheet cut by mnc_deco_desde_png.py): one per page button, handshake and income beside the title
    for pid, *_ in PAGES:
        o += ["		iconType = {", f'			name = "mdr_mn_pgicon_{pid}"', f'			spriteType = "GFX_mdr_mnc_deco_{pid}"',
              f"			position = {{ x = {4 + ((pid - 1) % 3) * 168 + 6} y = {96 + ((pid - 1) // 3) * 34 + 1} }}",
              "			scale = 0.45", "		}", ""]
    for nm, k, x in (("l", 7, 70), ("r", 8, 404)):
        o += ["		iconType = {", f'			name = "mdr_mn_title_{nm}"', f'			spriteType = "GFX_mdr_mnc_deco_{k}"',
              f"			position = {{ x = {x} y = -4 }}", "			scale = 0.5", "		}", ""]
    for (cid, _n, _hq, _sec, _p, _h), pg, i in rows():
        y = ROW_Y0 + i * ROW_STEP
        o += ["\t\ticonType = {", f'\t\t\tname = "mdr_mn_div_{cid}"', '\t\t\tspriteType = "GFX_divider"',
              f"\t\t\tposition = {{ x = 4 y = {y + 36} }}", "\t\t\tscale = 0.9", "\t\t}", ""]
        o += ["		iconType = {", f'			name = "mdr_mn_icon_{cid}"', f'			spriteType = "{M.icon_for(cid, "GFX_decision_" + SEC_ICON[sec_of[cid]])}"',
              f"			position = {{ x = 6 y = {y + 3} }}", "			scale = 0.5", "		}", ""]
        for nm, key, x, w in ((f"mdr_mn_name_{cid}", f"MDR_MNC_NAME_{cid}", 46, 190),
                              (f"mdr_mn_op_{cid}", f"MDR_MNC_OP_{cid}", 236, 130),
                              (f"mdr_mn_frz_{cid}", "MDR_MNC_ST_FRZ", 236, 130),
                              (f"mdr_mn_natst_{cid}", "MDR_MNC_ST_NAT", 236, 130),
                              (f"mdr_mn_out_{cid}", "MDR_MNC_ST_OUT", 236, 130)):
            o += ["\t\tinstantTextboxType = {", f'\t\t\tname = "{nm}"', f"\t\t\tposition = {{ x = {x} y = {y + 8} }}",
                  '\t\t\tfont = "hoi_16mbs"', f'\t\t\ttext = "{key}"', f"\t\t\tmaxWidth = {w}", "\t\t\tmaxHeight = 22",
                  "\t\t\tformat = left", "\t\t}", ""]
        for kind, txt in (("nat", "MDR_MNC_BTN_NAT"), ("inv", "MDR_MNC_BTN_INV")):
            o += ["\t\tbuttonType = {", f'\t\t\tname = "mdr_mn_{kind}_{cid}"', f"\t\t\tposition = {{ x = 370 y = {y + 3} }}",
                  "			size = { width = 104 height = 30 }",
                  '\t\t\tquadTextureSprite = "GFX_button_123x34"', '\t\t\tbuttonFont = "hoi_16mbs"',
                  f'\t\t\tbuttonText = "{txt}"', f'\t\t\tpdx_tooltip = "mdr_mnc_{kind}_{cid}"',
                  f'\t\t\tpdx_tooltip_delayed = "mdr_mnc_{kind}_{cid}_desc"', "\t\t\tclicksound = click_default", "\t\t}", ""]
    o += ["\t}", "}", ""]
    return "\n".join(o)


def gen_gfx():
    return "\n".join(["spriteTypes = {"] + [
        f'\tspriteType = {{ name = "GFX_mdr_mnc_tab_{s}" textureFile = "gfx/interface/mdr/mdr_mnc_tab_{s}.dds" }}'
        for s in ("off", "on")] + ["}", ""])


def gen_scripted():
    o = ["# Generated by herramientas/make_mnc_tab.py. Do not edit by hand.",
         "# Multinationals tab inside Millennium Dawn's International Systems window (see common/scripted_guis/mdr_treaties_gui.txt).",
         "scripted_gui = {", "\tmdr_mnc_tab_gui = {", "\t\twindow_name = mdr_mnc_tab_window", "\t\tcontext_type = player_context",
         "\t\tparent_window_name = MD_countrymissilesview", "", "\t\tdirty = global.international_systems_updated", "",
         "\t\tvisible = {", "\t\t\thas_country_flag = open_MD_countrymissilesview", "\t\t}", "",
         "\t\teffects = {", "\t\t\tmdr_mnc_tab_off_click = {",
         "\t\t\t\tset_variable = { var_open_mdr_mnc_gui = 2 }",
         "\t\t\t\tclear_variable = var_open_mdr_treaties_gui",
         "\t\t\t\tclear_variable = var_open_MD_space_gui", "\t\t\t\tclear_variable = var_open_MD_CT_gui",
         "\t\t\t\tclear_variable = var_open_MD_PMC_gui", "\t\t\t\tclear_variable = var_open_MD_UN_gui",
         "\t\t\t\tclear_variable = var_open_MD_cyber_gui", "\t\t\t\tclear_variable = var_open_MD_antarctica_gui",
         "\t\t\t\tif = { limit = { NOT = { check_variable = { mdr_mnc_page > 0 } } } set_variable = { mdr_mnc_page = 1 } }",
         "\t\t\t\tinternational_systems_update = yes", "\t\t\t}", "\t\t}", "",
         "\t\ttriggers = {", "\t\t\tmdr_mnc_tab_on_visible = { mdr_mnc_tab_open = yes }",
         "\t\t\tmdr_mnc_tab_off_visible = { NOT = { mdr_mnc_tab_open = yes } }", "\t\t}", "\t}", "",
         "\tmdr_mnc_panel_gui = {", "\t\twindow_name = mdr_mnc_window", "\t\tcontext_type = player_context",
         "\t\tparent_window_name = MD_countrymissilesview", "", "\t\tdirty = global.international_systems_updated", "",
         "\t\tvisible = {", "\t\t\thas_country_flag = open_MD_countrymissilesview", "\t\t\tmdr_mnc_tab_open = yes", "\t\t}", "",
         "\t\teffects = {"]
    for pid, *_ in PAGES:
        o += [f"\t\t\tmdr_mn_pg_{pid}_click = {{ set_variable = {{ mdr_mnc_page = {pid} }} international_systems_update = yes }}"]
    for (cid, _n, hq, sec, _p, _h), pg, i in rows():
        o += [f"\t\t\tmdr_mn_nat_{cid}_click = {{",
              f'\t\t\t\tlog = "[GetDateText]: [Root.GetName]: MNC tab nationalize {cid}"',
              "\t\t\t\tadd_political_power = -50"] + M.nat_effect(cid, hq, "\t\t\t\t") + [
              "\t\t\t\tinternational_systems_update = yes", "\t\t\t}",
              f"\t\t\tmdr_mn_inv_{cid}_click = {{",
              f'\t\t\t\tlog = "[GetDateText]: [Root.GetName]: MNC tab invite {cid}"',
              "\t\t\t\tadd_political_power = -25"] + M.inv_effect(cid, "\t\t\t\t") + [
              "\t\t\t\tinternational_systems_update = yes", "\t\t\t}"]
    o += ["\t\t}", "", "\t\ttriggers = {"]
    for pid, *_ in PAGES:
        o += [f"\t\t\tmdr_mn_pg_{pid}_visible = {{ NOT = {{ check_variable = {{ mdr_mnc_page = {pid} }} }} }}",
              f"\t\t\tmdr_mn_pg_{pid}_sel_visible = {{ check_variable = {{ mdr_mnc_page = {pid} }} }}"]
    for (cid, _n, hq, sec, _p, _h), pg, i in rows():
        pgc = f"check_variable = {{ mdr_mnc_page = {pg} }}"
        lv = f"check_variable = {{ mdr_mnc_{cid} > 0 }}"
        no_lv = f"NOT = {{ check_variable = {{ mdr_mnc_{cid} > 0 }} }}"
        frz = f"check_variable = {{ mdr_mnc_{cid}_frz > 0 }}"
        nat = f"check_variable = {{ mdr_mnc_{cid}_nat > 0 }}"
        vis, avail = M.inv_conds(cid, hq, sec, "\t\t\t\t")
        o += [f"			mdr_mn_icon_{cid}_visible = {{ {pgc} }}",
              f"\t\t\tmdr_mn_div_{cid}_visible = {{ {pgc} }}",
              f"\t\t\tmdr_mn_name_{cid}_visible = {{ {pgc} }}",
              f"\t\t\tmdr_mn_op_{cid}_visible = {{ {pgc} {lv} NOT = {{ {frz} }} }}",
              f"\t\t\tmdr_mn_frz_{cid}_visible = {{ {pgc} {lv} {frz} }}",
              f"\t\t\tmdr_mn_natst_{cid}_visible = {{ {pgc} {no_lv} {nat} }}",
              f"\t\t\tmdr_mn_out_{cid}_visible = {{ {pgc} {no_lv} NOT = {{ {nat} }} }}",
              f"\t\t\tmdr_mn_nat_{cid}_visible = {{ {pgc} {lv} }}",
              f"\t\t\tmdr_mn_nat_{cid}_click_enabled = {{", "\t\t\t\thas_political_power > 49"]
        o += M.nat_avail(hq, sec, "\t\t\t\t") + ["\t\t\t}",
              f"\t\t\tmdr_mn_inv_{cid}_visible = {{", f"\t\t\t\t{pgc}"] + vis + ["\t\t\t}",
              f"\t\t\tmdr_mn_inv_{cid}_click_enabled = {{", "\t\t\t\thas_political_power > 24"] + avail + ["\t\t\t}"]
    o += ["\t\t}", "\t}", "}", ""]
    return "\n".join(o)


def gen_loc(lang):
    es = lang == "spanish"
    t = {
        "TAB_TT": ("Empresas multinacionales", "Multinational companies"),
        "TAB_TT_DELAYED": ("Mira qué empresas extranjeras operan aquí, nacionaliza las que quieras e invita a otras.",
                           "See which foreign companies operate here, nationalize some and invite others."),
        "PANEL_TITLE": ("EMPRESAS MULTINACIONALES", "MULTINATIONAL COMPANIES"),
        "PANEL_INTRO": (
            "Las empresas extranjeras que operan aquí pagan regalías e impuestos y traen tecnología. Niveles: §Y[?ROOT.mdr_mnc_prod_lv|0]§!. Ingreso: §G[?ROOT.mdr_mnc_income_m|1]§! millones por semana. Congeladas por guerra, embargo o sanciones, se van a los seis meses.",
            "Foreign companies here pay royalties and taxes and bring technology. Levels: §Y[?ROOT.mdr_mnc_prod_lv|0]§!. Income: §G[?ROOT.mdr_mnc_income_m|1]§! million per week. Frozen by war, embargo or sanctions, they leave after six months."),
        "BTN_NAT": ("§RNacionalizar§!", "§RNationalize§!"), "BTN_INV": ("§GInvitar§!", "§GInvite§!"),
        "ST_FRZ": ("§RCongelada§!", "§RFrozen§!"), "ST_NAT": ("§YNacionalizada§!", "§YNationalized§!"),
        "ST_OUT": ("§gNo opera aquí§!", "§gNot here§!"),
    }
    out = [f"l_{lang}:"]
    for k, (a, b) in t.items():
        out.append(f' MDR_MNC_{k}: "{a if es else b}"')
    for pid, pes, pen, _s in PAGES:
        n = pes if es else pen
        out += [f' MDR_MNC_PG_{pid}: "{n}"', f' MDR_MNC_PG_{pid}_SEL: "§Y{n}§!"']
    for cid, name, hq, sec, _p, _h in M.COMPANIES:
        out += [f' MDR_MNC_NAME_{cid}: "{name}"',
                f' MDR_MNC_OP_{cid}: "{"§GNivel" if es else "§GLevel"}§! §Y[?ROOT.mdr_mnc_{cid}|0]§! {"de" if es else "of"} 5"']
    return "\n".join(out) + "\n"


def main():
    (ROOT / "interface/mdr_mnc.gui").write_text(gen_gui(), encoding="utf-8", newline="\n")
    (ROOT / "interface/mdr_mnc_tab.gfx").write_text(gen_gfx(), encoding="utf-8", newline="\n")
    (ROOT / "common/scripted_guis/mdr_mnc_gui.txt").write_text(gen_scripted(), encoding="utf-8", newline="\n")
    for lang in ("spanish", "english"):
        (ROOT / f"localisation/{lang}/mdr_mnc_tab_l_{lang}.yml").write_text(gen_loc(lang), encoding="utf-8-sig", newline="\n")
    pages = {}
    for (c, pg, i) in rows():
        pages[pg] = pages.get(pg, 0) + 1
    print("rows per page", pages)


if __name__ == "__main__":
    main()

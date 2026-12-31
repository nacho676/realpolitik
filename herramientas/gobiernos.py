"""Who governs in the eight countries with their own focus tree: party slot, leader and portrait of every government a tree names.

The trees only moved popularity, so the president on screen stayed whoever Millennium Dawn had, or a random one (MD has no leader
list for several slots, e.g. ARG 6 and 16, MEX 5). One row here per government: the focuses that install it (apply(), called by
each make_<country>.py) and the events (mdr_gov_<key> = yes written in the event sources). Writes
  common/scripted_effects/mdr_gov_gen.txt     one effect per government, the vote hold and the after-vote repair
  common/on_actions/mdr_gov_on_actions.txt    hooks of the elections
  events/mdr_gov_events.txt                   the two hidden events of the elections
  localisation/{spanish,english}/mdr_gov_l_*.yml
  gfx/leaders/<TAG>/                          copies of the portraits Millennium Dawn keeps in resources/ unused
Run from the mod folder:  python herramientas/gobiernos.py
(run it too after changing a row; the trees only need regenerating if the focuses of a row change)
"""
import re
import shutil
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT.parent / "Millennium-Dawn-2.0.3"

SLOTS = """Western_Autocracy conservatism liberalism socialism communist_state anarchist_communism Conservative Autocracy Mod_Vilayat_e_Faqih
Vilayat_e_Faqih Kingdom Caliphate Neutral_Muslim_Brotherhood Neutral_Autocracy Neutral_conservatism oligarchism Neutral_Libertarian Neutral_green
neutral_Social Neutral_Communism Nat_Populism Nat_Fascism Nat_Autocracy Monarchist""".split()


def trait(slot):
    g = "western" if slot < 4 else "emerging" if slot < 10 else "salafist" if slot < 12 else "neutrality" if slot < 20 else "nationalist"
    return f"{g}_{SLOTS[slot]}"


# Generic portraits of Millennium Dawn, for people it has no picture of (to be replaced by a real one).
GEN = "gfx/leaders/generic_politicians/{}.dds"

ROWS = []


def G(key, slot, name, pic, on="", ev=(), since=None, until=None, vote=True, past=None, not_if=None, only_if=None):
    """One government. `on`: focus ids without mdr_xxx_. `since`/`until`: the real government's dates (vote to next vote); only
    real ones have them, and they also repair the leader after an election. `vote` False: no elections (junta, party state).
    `not_if`/`only_if`: extra trigger. `past`: it ended before August 2020, so the 2020 start must never install it (default:
    taken from `until`)."""
    ROWS.append(dict(key=key, tag=key.split("_")[0].upper(), slot=slot, name=name, pic=pic, on=on.split(), ev=list(ev), since=since,
                     until=until, vote=vote, past=past, not_if=not_if, only_if=only_if))


def d(s):
    return tuple(int(x) for x in s.split("."))


# ---------- Argentina ----------
G("arg_puerta", 13, "Ramón Puerta", "gfx/leaders/ARG/ramon_puerta.dds", ev=["mdr_arg.1.a"], only_if="date < 2002.6.1")
G("arg_saa", 0, "Adolfo Rodríguez Saá", "gfx/leaders/ARG/adolfo_saa.dds", "P7 P11E", until="2015.10.1", only_if="NOT = { has_completed_focus = mdr_arg_P8 }")
G("arg_duhalde", 13, "Eduardo Duhalde", "gfx/leaders/ARG/eduardo_duhalde.dds", "P8 P12M", since="2002.1.1", until="2003.4.1")
G("arg_junta", 22, "General Staff of the Argentine Armed Forces", "gfx/leaders/ARG/argentinian_armed_forces.dds", "P7M", vote=False, past=True)
G("arg_nestor", 6, "Néstor Kirchner", "gfx/leaders/ARG/nestor_kirchner.dds", "P11A P16B", since="2003.4.1", until="2007.10.1")
G("arg_cristina", 6, "Cristina Fernández de Kirchner", "gfx/leaders/ARG/ARG_Cristina_Fernandez_de_Kirchner.dds", "P16", since="2007.10.1", until="2015.10.1")
G("arg_menem", 13, "Carlos Menem", "gfx/leaders/ARG/carlos_menem_2003.dds", "P11B P74", past=True)
G("arg_murphy", 1, "Ricardo López Murphy", "gfx/leaders/ARG/ricardo_lopez_murphy.dds", "P11C P84", past=True)
G("arg_carrio", 2, "Elisa Carrió", "gfx/leaders/ARG/elisa_carrio.dds", "P11D", past=True)
G("arg_macri", 1, "Mauricio Macri", "dump:ARG/ARG_Mauricio_Macri.dds", "P25A P31B", ev=["mdr_arg.9.a", "mdr_arg.9.b"], since="2015.10.1", until="2019.10.1")
G("arg_scioli", 6, "Daniel Scioli", "gfx/leaders/ARG/daniel_scioli.dds", "P25B", past=True)
G("arg_massa15", 13, "Sergio Massa", "gfx/leaders/ARG/ARG_Sergio_Massa.dds", "P25C", past=True)
G("arg_delcano", 19, "Nicolás del Caño", "gfx/leaders/ARG/ARG_Nicolas_del_Cano.dds", "P25E", past=True)
G("arg_alberto", 6, "Alberto Fernández", "gfx/leaders/ARG/Alberto_Fernandez.dds", "P31A", since="2019.10.1", until="2023.10.1", past=True)
G("arg_milei", 16, "Javier Milei", "dump:ARG/javier_milei.dds", "P35A", ev=["mdr_arg.10.a", "mdr_arg.10.b"], since="2023.10.1", until="2027.10.1")
G("arg_massa23", 6, "Sergio Massa", "gfx/leaders/ARG/ARG_Sergio_Massa.dds", "P35B")
G("arg_bullrich", 1, "Patricia Bullrich", "gfx/leaders/ARG/patricia_bullrich.dds", "P35C")
G("arg_schiaretti", 13, "Juan Schiaretti", "gfx/leaders/ARG/juan_schiaretti.dds", "P35D")
G("arg_bregman", 19, "Myriam Bregman", "gfx/leaders/ARG/myriam_bregman.dds", "P35E")

# ---------- Mexico ----------
G("mex_fox", 1, "Vicente Fox", "gfx/leaders/MEX/vicente_fox.dds", "P2 P3", since="2000.6.1", until="2006.6.1")
G("mex_labastida", 2, "Francisco Labastida", "gfx/leaders/MEX/francisco_labastida.dds", "P2B", past=True)
G("mex_cardenas", 3, "Cuauhtémoc Cárdenas", "gfx/leaders/MEX/cuauhtemoc_cardenas.dds", "P2C", past=True)
G("mex_calderon", 1, "Felipe Calderón", "gfx/leaders/MEX/felipe_calderon.dds", "P9", since="2006.6.1", until="2012.6.1", not_if="has_country_flag = mdr_mex_recount_left")
G("mex_amlo06", 5, "Andrés Manuel López Obrador", "gfx/leaders/MEX/Andres_Manuel_Lopez_Obrador.dds", "P9B", past=True)
G("mex_pena", 2, "Enrique Peña Nieto", "gfx/leaders/MEX/Enrique_Pena_Nieto.dds", "P15", since="2012.6.1", until="2018.6.1")
G("mex_vazquez", 1, "Josefina Vázquez Mota", "gfx/leaders/MEX/josefina_vazquez_mota.dds", "P15B", past=True)
G("mex_amlo12", 5, "Andrés Manuel López Obrador", "gfx/leaders/MEX/Andres_Manuel_Lopez_Obrador.dds", "P15C", past=True)
G("mex_amlo", 5, "Andrés Manuel López Obrador", "gfx/leaders/MEX/Andres_Manuel_Lopez_Obrador.dds", "P23", since="2018.6.1", until="2024.6.1", past=True)
G("mex_sheinbaum", 5, "Claudia Sheinbaum", "gfx/leaders/MEX/Claudia_Sheinbaum.dds", "P42B", since="2024.6.1", until="2030.6.1")
G("mex_pri_back", 2, "Alejandro Moreno", "gfx/leaders/MEX/alejandro_moreno.dds", "P33C")   # the PRI's leader from 2019
G("mex_vega", 22, "Gen. Gerardo Clemente Vega", "gfx/leaders/MEX/clemente_vega_garcia.dds", "A21", vote=False)
G("mex_emperor", 23, "Count Maximilian von Götzen-Iturbide", "gfx/leaders/MEX/Maximiliano_von_gotzen.dds", "A28", vote=False)
G("mex_revolution", 4, "Pável Blanco Cabrera", "gfx/leaders/MEX/pavel_blanco.dds", "A23", vote=False)

# ---------- Pakistan ----------
G("pak_jamali", 22, "Zafarullah Khan Jamali", "gfx/leaders/PAK/zafarullah_jamali.dds", "P95")
G("pak_benazir", 3, "Benazir Bhutto", "gfx/leaders/PAK/Benazir_Bhutto.dds", ev=["mdr_pakx.2.a", "mdr_pakx.2.b"])
G("pak_zardari", 3, "Asif Ali Zardari", "gfx/leaders/PAK/asif_ali_zardari.dds", "P15A P16A P44", since="2008.1.1", until="2013.5.1",
  not_if="has_country_flag = mdr_pak_benazir_alive")
G("pak_nawaz", 6, "Nawaz Sharif", "gfx/leaders/PAK/Nawaz_Sharif.dds", "P19A P52", since="2013.5.1", until="2018.5.1")
G("pak_imran", 20, "Imran Khan", "gfx/leaders/PAK/PAK_Imran_Khan.dds", "P19B P62", since="2018.1.1", until="2022.4.1")
G("pak_shehbaz", 6, "Shehbaz Sharif", "gfx/leaders/PAK/Shehbaz_Sharif.dds", "P21A P55 P56 P107", since="2022.4.1", until="2029.1.1")
G("pak_imran_back", 20, "Imran Khan", "gfx/leaders/PAK/PAK_Imran_Khan.dds", "P108")
G("pak_kayani", 22, "Gen. Ashfaq Parvez Kayani", "gfx/leaders/PAK/ashfaq_kayani.dds", "P15C", vote=False, only_if="date > 2007.11.1")

# ---------- Mongolia ----------
G("mon_enkhbayar", 4, "Nambaryn Enkhbayar", "gfx/leaders/MON/nambaryn_enkhbayar.dds", "P2 P17", ev=["mdr_mon.5.a", "mdr_mon.5.b", "mdr_mon.8.a"],
  only_if="date < 2009.5.1")
G("mon_elbegdorj_pm", 2, "Tsakhiagiin Elbegdorj", "gfx/leaders/MON/Tsakhiagiin_Elbegdorj.dds", ev=["mdr_mon.7.a"])
G("mon_elbegdorj", 2, "Tsakhiagiin Elbegdorj", "gfx/leaders/MON/Tsakhiagiin_Elbegdorj.dds", ev=["mdr_mon.9.a"])
G("mon_khurelsukh", 4, "Ukhnaagiin Khurelsukh", "gfx/leaders/MON/ukhnaagiin_khurelsukh.dds", ev=["mdr_mon.16.a", "mdr_mon.16.b"])

# ---------- Taiwan ----------
_CHEN, _MA, _TSAI = ("Chen Shui-bian", "gfx/leaders/TAI/Chen_Shui-bian.dds"), ("Ma Ying-jeou", "gfx/leaders/TAI/Ma_Ying-jeou.dds"), ("Tsai Ing-wen", "gfx/leaders/TAI/Tsai_Ing-wen.dds")
G("tai_chen", 2, *_CHEN, "P100A", since="2000.3.1", until="2008.3.1")
G("tai_chen2", 2, *_CHEN, "P101A", past=True, not_if="has_country_leader = { name = \"Annette Lu\" ruling_only = yes }")
G("tai_lien", 1, "Lien Chan", "gfx/leaders/TAI/Lien_Chan.dds", "P100B P101B", past=True)
G("tai_lu", 2, "Annette Lu", "gfx/leaders/TAI/annette_lu.dds", "P56", ev=["mdr_twnx.3.a", "mdr_twnx.3.b"], past=True)
G("tai_ma", 1, *_MA, "P102A P103A", since="2008.3.1", until="2016.3.1")
G("tai_hsieh", 2, "Frank Hsieh", "gfx/leaders/TAI/frank_hsieh.dds", "P102B", past=True)
G("tai_tsai12", 2, *_TSAI, "P103B", past=True)
G("tai_tsai", 2, *_TSAI, "P104A P105A", since="2016.3.1", until="2024.3.1")
G("tai_chu", 1, "Eric Chu", "gfx/leaders/TAI/eric_chu.dds", "P104B", past=True)
G("tai_han", 1, "Han Kuo-yu", "dump:TAI/Han_Kuo_yu.dds", "P105B", past=True)
G("tai_lai", 2, "Lai Ching-te", "gfx/leaders/TAI/Lai_Ching-te.dds", "P106A", since="2024.3.1", until="2028.3.1")
G("tai_hou", 1, "Hou Yu-ih", "gfx/leaders/TAI/hou_yu_ih.dds", "P106B")

G("tai_chiang", 1, "John Chiang", GEN.format("eastasian_001"), "K2", vote=False)
# Under the single party (focus K2) no election year brings anybody else.
for _r in ROWS:
    if _r["tag"] == "TAI" and _r["key"] != "tai_chiang":
        _n = "has_country_flag = mdr_twn_one_party"
        _r["not_if"] = f"OR = {{ {_n} {_r['not_if']} }}" if _r["not_if"] else _n

# ---------- South Africa ----------
G("saf_mbeki", 5, "Thabo Mbeki", "gfx/leaders/SAF/thabo_mbeki.dds", "P14D P15C", past=True)
G("saf_motlanthe", 5, "Kgalema Motlanthe", "gfx/leaders/SAF/kgalema_motlanthe.dds", "P13A P59", past=True)
G("saf_zuma", 5, "Jacob Zuma", "gfx/leaders/SAF/Jacob_Zuma.dds", "P15A", since="2009.4.1", until="2018.2.1")
G("saf_ramaphosa", 5, "Cyril Ramaphosa", "dump:SAF/cyril_ramaphosa.dds", "P22R", ev=["mdr_saf.13.a", "mdr_saf.13.b"], since="2018.2.1", until="2029.5.1")
G("saf_dlamini", 5, "Nkosazana Dlamini-Zuma", "dump:SAF/Nkosazana_Dlamini-Zuma.dds", "P23Z")
G("saf_steenhuisen", 2, "John Steenhuisen", "gfx/leaders/SAF/john_steenhuisen.dds", "P31D")

# ---------- Vietnam (the general secretary of the Party, as Millennium Dawn's own lists) ----------
G("vie_phieu", 19, "Le Kha Phieu", "dump:VIE/le_kha_phieu.dds", "P25", vote=False, past=True)
G("vie_manh", 19, "Nong Duc Manh", "gfx/leaders/VIE/nong_duc_manh.dds", "P1 P24", ev=["mdr_vnm.10.a", "mdr_vnm.10.b"], vote=False, past=True,
  not_if="has_completed_focus = mdr_vnm_P25")
G("vie_trong", 19, "Nguyen Phu Trong", "gfx/leaders/VIE/Nguyen_Phu_Trong.dds", "P10 P22 P23", ev=["mdr_vnm.11.a", "mdr_vnm.11.b"], vote=False,
  not_if="OR = { has_completed_focus = mdr_vnm_P36 has_completed_focus = mdr_vnm_PB8 has_completed_focus = mdr_vnm_PB8B }")
G("vie_dung", 19, "Nguyen Tan Dung", "gfx/leaders/VIE/nguyen_tan_dung.dds", "P36", vote=False, past=True)
G("vie_tolam", 19, "To Lam", "gfx/leaders/VIE/to_lam.dds", "PB8", vote=False)
G("vie_army", 19, "Gen. Phan Van Giang", "gfx/leaders/VIE/Portrait_Phan_Van_Giang.dds", "PB8B", vote=False)

# ---------- Philippines ----------
G("phi_arroyo", 1, "Gloria Macapagal Arroyo", "gfx/leaders/PHI/gloria_macapagal_arroyo.dds", "P2A P5", since="2001.1.1", until="2010.5.1")
G("phi_poe", 13, "Fernando Poe Jr.", "gfx/leaders/PHI/fernando_poe_jr.dds", "P56 P57", past=True)
G("phi_noli", 1, "Noli de Castro", "gfx/leaders/PHI/noli_de_castro.dds", "P58", ev=["mdr_phi.2.b"], past=True)
G("phi_noynoy", 2, "Benigno 'Noynoy' Aquino III", "gfx/leaders/PHI/benigno_aquino_III.dds", "P12", since="2010.5.1", until="2016.5.1")
G("phi_duterte", 5, "Rodrigo Duterte", "gfx/leaders/PHI/rodrigo_duterte.dds", "P25A", since="2016.5.1", until="2022.5.1", past=True)
G("phi_roxas", 2, "Manuel 'Mar' Roxas II", "gfx/leaders/PHI/mar_roxas.dds", "P25B", past=True)
G("phi_grace", 1, "Grace Poe", "gfx/leaders/PHI/grace_poe.dds", "P63", past=True)
G("phi_marcos", 0, "Ferdinand 'Bongbong' Marcos Jr.", "gfx/leaders/PHI/bongbong_marcos.dds", "P35A", since="2022.5.1", until="2028.5.1")
G("phi_robredo", 2, "Maria Leonor 'Leni' Robredo", "gfx/leaders/PHI/leni_robredo.dds", "P35B")

# Focuses that end a military government without naming who follows: the most voted civilian party takes over.
CIVIL_RETURN = {"mdr_mex_A40": "MEX"}

BY_KEY = {r["key"]: r for r in ROWS}


def fx(key):
    """Effect line that installs a government (for event sources)."""
    assert key in BY_KEY, key
    return f"mdr_gov_{key} = yes"


def apply(F, tag):
    """Append the government of each focus of a tree. F: the generator's focus list (dicts with id and eff)."""
    pfx = F[0]["id"].rsplit("_", 1)[0] + "_"
    by = {x["id"]: x for x in F}
    for r in ROWS:
        if r["tag"] != tag:
            continue
        for i in r["on"]:
            assert pfx + i in by, (r["key"], "focus not in the tree", i)
            x = by[pfx + i]
            line = f"mdr_gov_{r['key']} = yes"
            if line not in x["eff"]:
                x["eff"] = list(x["eff"]) + [line]
    for fid, t in CIVIL_RETURN.items():
        if t == tag:
            by[fid]["eff"] = list(by[fid]["eff"]) + ["mdr_gov_civil_return = yes"]


# ---------------------------------------------------------------- generation
def _norm(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def picture(r):
    """Path used by create_country_leader; copies Millennium Dawn's unused portraits into the mod."""
    pic, tag = r["pic"], r["tag"]
    if pic.startswith("dump:"):
        src = MD / "resources/portrait_dump" / pic[5:]
        assert src.is_file(), src
        out = f"gfx/leaders/{tag}/{src.name}"
        (ROOT / out).parent.mkdir(parents=True, exist_ok=True)
        if not (ROOT / out).is_file():
            shutil.copyfile(src, ROOT / out)
        return out
    assert (ROOT / pic).is_file() or (MD / pic).is_file(), (r["key"], "portrait missing", pic)
    return pic


def install(r, pic):
    """Body that changes party and leader (country scope)."""
    s = r["slot"]
    return ["set_temp_variable = { change_leader_temp = 0 }", f"set_temp_variable = {{ rul_party_temp = {s} }}", f"set_temp_variable = {{ disable_elections = {0 if r['vote'] else 1} }}",
            "change_ruling_party_effect = yes", "kill_country_leader = yes",
            f"create_country_leader = {{ name = \"{r['name']}\" picture = \"{pic}\" ideology = {SLOTS[s]} traits = {{ {trait(s)} }} }}"]


def gen_effects(pics):
    out = ["# Generated by herramientas/gobiernos.py. Do not edit by hand.",
           "# A government named by a focus or an event of the eight trees: ruling party, leader and portrait. The vote of the following",
           "# year goes to that party (mdr_gov_recent), so an election does not undo it at once."]
    hist = []
    for n, r in enumerate(ROWS, 1):
        past = r["past"] if r["past"] is not None else bool(r["until"] and d(r["until"]) < (2020, 8, 17))
        lim = [f"original_tag = {r['tag']}", f"NOT = {{ has_country_leader = {{ name = \"{r['name']}\" ruling_only = yes }} }}",
               "NOT = { has_idea = mdr_uld_imposed }",
               "OR = { NOT = { has_start_date > 2020.1.1 } date > 2020.8.18 }"]   # never while the 2020 histories load
        if past:
            lim.append("NOT = { has_start_date > 2020.1.1 }")
        if r["until"]:
            lim.append(f"OR = {{ is_ai = no date < {r['until']} }}")   # an AI that reaches the focus late changes nothing
        if r["since"]:
            lim.append(f"OR = {{ is_ai = no date > {r['since']} }}")
        for t, k in ((r["only_if"], "only_if"), (r["not_if"], "not_if")):
            if t:
                lim.append(t if k == "only_if" else f"NOT = {{ {t} }}")
        alt = f"set_variable = {{ mdr_gov_alt = {r['slot']} }}" if not r["since"] else "clear_variable = mdr_gov_alt"
        remember = f"set_variable = {{ mdr_gov_slot = {r['slot']} }}"
        out += [f"mdr_gov_{r['key']} = {{", "\tif = {", "\t\tlimit = {"] + [f"\t\t\t{x}" for x in lim] + ["\t\t}",
                f"\t\tcustom_effect_tooltip = mdr_gov_tt_{r['key']}", "\t\thidden_effect = {",
                f"\t\t\tmdr_gov_do_{r['key']} = yes",
                "\t\t\tset_country_flag = { flag = mdr_gov_recent value = 1 days = 365 }", f"\t\t\t{remember}",
                f"\t\t\tset_variable = {{ mdr_gov_id = {n} }}", f"\t\t\t{alt}",
                "\t\t}", "\t}", "}", f"mdr_gov_do_{r['key']} = {{"] + [f"\t{x}" for x in install(r, pics[r["key"]])] + ["}"]
        if r["since"]:
            hist.append(r)
    # The vote of the year after a tree government: same count as the AI's (mdr_election_force), for that party.
    out += ["", "# Country scope: the vote held within a year of a tree government goes to its party.", "mdr_gov_hold_vote = {",
            "\tif = {", "\t\tlimit = { has_country_flag = mdr_gov_recent check_variable = { ruling_party = mdr_gov_slot } }",
            "\t\tset_temp_variable = { mdr_target_party = ruling_party }",
            "\t\t# Not over a player's disinformation campaign that left its party ahead (mdr_dsi.txt).", "\t\tmdr_dsi_history_check = yes",
            "\t\tif = { limit = { OR = { check_variable = { mdr_dsi_skip = 0 } check_variable = { mdr_target_party = mdr_dsi_helped } } } mdr_election_force = yes }", "\t}", "}"]
    # After the count: the leader MD chose (term limits change him) goes back to the tree's, or to the real one of that date.
    out += ["", "# Country scope, 16 days after the campaign starts: MD's lists bring the wrong person or a random one.", "mdr_gov_after_vote = {"]
    for n, r in enumerate(ROWS, 1):
        out.append(f"\tif = {{ limit = {{ original_tag = {r['tag']} has_country_flag = mdr_gov_recent check_variable = {{ mdr_gov_id = {n} }} "
                   f"check_variable = {{ ruling_party = {r['slot']} }} NOT = {{ has_country_leader = {{ name = \"{r['name']}\" ruling_only = yes }} }} }} mdr_gov_do_{r['key']} = yes }}")
    out.append("\t# Real winners, 2000 start only (the 2020 start has its own, mdr_2020_successors).")
    for r in hist:
        lim = [f"original_tag = {r['tag']}", "NOT = { mdr_start_2020 = yes }", "NOT = { has_country_flag = mdr_gov_recent }",
               "NOT = { has_idea = mdr_uld_imposed }", f"date > {r['since']}", f"date < {r['until']}",
               f"check_variable = {{ ruling_party = {r['slot']} }}", "NOT = { AND = { has_variable = mdr_gov_alt check_variable = { mdr_gov_alt = ruling_party } } }",
               f"NOT = {{ has_country_leader = {{ name = \"{r['name']}\" ruling_only = yes }} }}"]
        if r["not_if"]:
            lim.append(f"NOT = {{ {r['not_if']} }}")
        out.append(f"\tif = {{ limit = {{ {' '.join(lim)} }} mdr_gov_do_{r['key']} = yes }}")
    out.append("}")
    # Military governments that end without a named successor.
    out += ["", "# Country scope: elections return and the most voted civilian party (slots 0 to 19) governs.", "mdr_gov_civil_return = {",
            "\thidden_effect = {", "\t\tset_temp_variable = { mdr_gov_best = 13 }"]
    out += [f"\t\tif = {{ limit = {{ check_variable = {{ party_pop_array^{i} > party_pop_array^mdr_gov_best }} }} set_temp_variable = {{ mdr_gov_best = {i} }} }}" for i in range(20)]
    out += ["\t\tset_temp_variable = { rul_party_temp = mdr_gov_best }", "\t\tset_temp_variable = { disable_elections = 0 }",
            "\t\tchange_ruling_party_effect = yes", "\t}", "}", ""]
    return "\n".join(out)


TAGS = sorted({r["tag"] for r in ROWS})
ON_ACTIONS = f"""# Generated by herramientas/gobiernos.py. Do not edit by hand.
on_actions = {{
	on_new_term_election = {{
		effect = {{
			if = {{
				limit = {{ OR = {{ {' '.join(f'original_tag = {t}' for t in TAGS)} }} }}
				# Before MD counts the vote (14 days), and after it.
				if = {{ limit = {{ has_country_flag = mdr_gov_recent }} country_event = {{ id = mdr_gov.1 days = 12 }} }}
				country_event = {{ id = mdr_gov.2 days = 17 }}
				country_event = {{ id = mdr_gov.2 days = 48 }}
			}}
		}}
	}}
}}
"""
EVENTS = """# Generated by herramientas/gobiernos.py. Do not edit by hand.
add_namespace = mdr_gov

# The vote after a government named by a tree.
country_event = {
	id = mdr_gov.1
	hidden = yes
	is_triggered_only = yes
	immediate = {
		log = "[GetDateText]: [This.GetName]: mdr_gov.1 executed"
		mdr_gov_hold_vote = yes
	}
}

# After the count: the right person for the winning party.
country_event = {
	id = mdr_gov.2
	hidden = yes
	is_triggered_only = yes
	immediate = {
		log = "[GetDateText]: [This.GetName]: mdr_gov.2 executed"
		mdr_gov_after_vote = yes
	}
}
"""


def loc(lang):
    head = "Pasa a gobernar" if lang == "spanish" else "Takes office"
    return "\n".join([f"l_{lang}:"] + [f' mdr_gov_tt_{r["key"]}: "{head}: §Y{r["name"]}§!"' for r in ROWS]) + "\n"


def write():
    keys = [r["key"] for r in ROWS]
    assert len(keys) == len(set(keys)), "duplicate key"
    pics = {r["key"]: picture(r) for r in ROWS}
    def put(rel, text, enc="utf-8"):
        (ROOT / rel).write_text(text, encoding=enc, newline="\n")
    put("common/scripted_effects/mdr_gov_gen.txt", gen_effects(pics))
    put("common/on_actions/mdr_gov_on_actions.txt", ON_ACTIONS)
    put("events/mdr_gov_events.txt", EVENTS)
    for lang in ("spanish", "english"):
        put(f"localisation/{lang}/mdr_gov_l_{lang}.yml", loc(lang), "utf-8-sig")
    generic = [r["name"] for r in ROWS if "generic_politicians" in r["pic"]]
    print(f"{len(ROWS)} governments; generic portrait: {', '.join(dict.fromkeys(generic))}")


if __name__ == "__main__":
    write()

# Structure of the tree (runs last): forks, joins, shortcuts, dead ends with a price and the ties with the MERCOSUR window.
# The other files say what each focus is; this one says how they connect.
#   R(id, pre="A|B & C", ...)  rewires a focus: "|" are alternatives, "&" joins (every group is needed)
#   drop(id, into)             removes a focus repeated in another branch; whoever needed it now needs `into`
# Prerequisites only link focuses of the same branch, so no line crosses the tree; ties between branches go in `available`.
import re as _re

BY = {x["id"][8:]: x for x in F}


def _pre(s):
    return [["mdr_arg_" + p.strip() for p in g.split("|")] for g in s.split("&")] if s else []


def R(i, pre=None, avail=None, bypass=None, add=(), eff=None, ai=None, mutex=None, es=None, en=None, des=None, den=None, icon=None):
    x = BY[i]
    if pre is not None:
        x["pre"] = _pre(pre)
    if avail is not None:
        x["avail"] = avail
    if eff is not None:
        x["eff"] = list(eff)
    x["eff"] = list(x["eff"]) + list(add)
    for k, v in (("bypass", bypass), ("ai", ai), ("es", es), ("en", en), ("des", des), ("den", den), ("icon", icon)):
        if v is not None:
            x[k] = v
    if mutex is not None:
        mx(i, *mutex)


def mx(*ids):
    """Mutually exclusive among themselves."""
    for a in ids:
        s = set(BY[a]["mutex"]) | {"mdr_arg_" + b for b in ids if b != a}
        BY[a]["mutex"] = sorted(s)


def drop(i, into=None):
    x = BY.pop(i)
    F.remove(x)
    for y in F:
        y["mutex"] = [m for m in y["mutex"] if m != x["id"]]
        y["pre"] = [g2 for g2 in ([p for p in ((("mdr_arg_" + into) if (into and p == x["id"]) else p) for p in g) if p != x["id"]] for g in y["pre"]) if g2]


def N_(i, pre, icon, filt, eff, es, en, des, den, cost=10, avail=None, ai=20, bypass=None):
    f(i, [], cost, icon, filt, eff, es, en, des, den, avail=avail, ai=ai, bypass=bypass)
    BY[i] = F[-1]
    BY[i]["pre"] = _pre(pre)


def tt(key, trigger, es, en):
    """Condition with its own text."""
    txt("mdr_arg_tt_" + key, es, en)
    return f"custom_trigger_tooltip = {{ tooltip = mdr_arg_tt_{key} {trigger} }}"


def note(key, es, en, hidden):
    """Hidden effect explained by one line of text."""
    txt("mdr_arg_tt_" + key, es, en)
    return f"custom_effect_tooltip = mdr_arg_tt_{key}\n\t\t\thidden_effect = {{ {hidden} }}"


def done(*ids):
    s = " ".join(f"has_completed_focus = mdr_arg_{i}" for i in ids)
    return s if len(ids) == 1 else f"OR = {{ {s} }}"


def law(n):
    return f"is_in_array = {{ global.mdr_mer_laws = {n} }}"


def table(n, es, en):
    """Puts a MERCOSUR law to the vote without paying; if it cannot be voted now, integrationism rises."""
    return note(f"law{n}", f"Llevamos §Y{es}§! a votación en el MERCOSUR sin gastar poder político. Si hoy no se puede votar, sube 5 puntos nuestro integracionismo.",
                f"We put §Y{en}§! to the vote in MERCOSUR at no political power. If it cannot be voted today, our integrationism rises by 5.",
                f"if = {{ limit = {{ mdr_mer_member = yes mdr_mer_can_{n} = yes NOT = {{ mdr_mer_vote_running = yes }} }} set_temp_variable = {{ mdr_mer_id = {n} }} mdr_mer_open_vote = yes }} "
                f"else = {{ set_temp_variable = {{ mdr_mer_add = 5 }} mdr_mer_integ_add = yes }}")


def integ(v):
    s = f"{v:+d}"
    return note("integ" + str(v).replace("-", "m"), f"Integracionismo en el MERCOSUR: §Y{s}§!", f"Integrationism in MERCOSUR: §Y{s}§!", f"set_temp_variable = {{ mdr_mer_add = {v} }} mdr_mer_integ_add = yes")


def breaches(v):
    s = f"{v:+d}"
    return note("breach" + str(v).replace("-", "m"), f"Incumplimientos en el MERCOSUR: §Y{s}§!", f"Breaches in MERCOSUR: §Y{s}§!", f"set_temp_variable = {{ mdr_mer_add = {v} }} mdr_mer_breach_add = yes")


ALT = aim(1, (0, BLK))
CRISIS = tt("crisis", "OR = { has_idea = recession has_idea = depression has_active_mission = bankruptcy_incoming_collapse check_variable = { treasury < 0 } check_variable = { interest_rate > 13 } }",
            "Estamos en crisis: recesión, depresión, tesoro en rojo o una tasa de interés mayor a 13%.", "We are in crisis: recession, depression, a treasury in the red or an interest rate above 13%.")
DEBT = tt("debt", "check_variable = { debt_ratio > 0.57 }", "La deuda supera el 57% del PIB.", "Debt is above 57% of GDP.")
CALM = tt("calm", "NOT = { has_idea = recession } NOT = { has_idea = depression } check_variable = { treasury > 0 }", "La economía no está en recesión y el tesoro tiene fondos.", "The economy is not in recession and the treasury has funds.")
MEM = tt("member", "mdr_mer_member = yes", "Somos socios plenos del MERCOSUR.", "We are a full member of MERCOSUR.")

# ================================================================ repeated focuses
drop("P25D", "P25C")   # Massa 2015, twice
for _i in ("P85", "P95", "P105"):
    drop(_i, "P76")    # four copies of the end of the cycle: one is enough
drop("P44", "P42")     # Gualeguaychú convention, also P62
drop("I30")            # media law, also P17
drop("I35", "I10")     # Nisman, also P22
drop("I26", "I24")     # Tecnópolis, also N28
drop("I33", "I32")     # que se vayan todos, also P6
drop("I14", "I13")     # wine route, also A30
drop("I13")            # Malbec, also A21
drop("X36")            # Pope Francis, also I7
drop("S35", "S34")     # AFJP, also E16
drop("S37", "S36")     # 2017 pension reform, also P28A
drop("S21", "S20")     # lockdown, also P32A
drop("S15", "S14")     # Ministry of Science, also N26

# ================================================================ P: politics
R("P1", ai=60)
N_("P2B", "P1", "BLR_Anti_Corruption", [POL, COR], [corr_down(), party(P_FRE, 0.05), pp(-37)],
   "Investigar las coimas", "Investigate the Bribes", "Echar a dos ministros y al jefe de la SIDE para que el vicepresidente se quede. Los senadores toman nota.",
   "Sack two ministers and the head of intelligence so the vice president stays. The senators take note.", avail="date > 2000.8.1", ai=ALT)
mx("P2", "P2B")
R("P2", avail="date > 2000.4.1", ai=60)
R("P3", ai=60)
N_("P3B", "P2B", "focus_generic_commission", [POL, STA], [idea("mdr_arg_alianza_unida"), party(P_FRE, 0.05), stab(0.03)],
   "Chacho se queda", "Chacho Stays", "La Alianza llega entera a 2001. Los mercados preguntan cuánto cuesta la decencia por mes.",
   "The Alliance reaches 2001 in one piece. The markets ask what decency costs per month.", ai=ALT)
idea_def("mdr_arg_alianza_unida", "national_unity", {"stability_factor": 0.05, "political_power_gain": 0.05},
         "La Alianza, contra todo pronóstico", "The Alliance, Against All Odds", "Radicales y frepasistas siguen sentados a la misma mesa. Nadie levanta la voz por miedo a que se note.",
         "Radicals and Frepasistas still sit at the same table. Nobody raises their voice in case it shows.")
R("P4", pre="P3|P3B", ai=60)
N_("P4B", "P3B", "Generic_Religious_Unity", [POL, ECO], [party(P_PJ, 0.05), stab(0.03), money(1.7), pp(-29)],
   "Gobierno de unidad con el peronismo", "Unity Government with the Peronists", "Los gobernadores del PJ entran al gabinete antes de que haga falta llamarlos de noche.",
   "Peronist governors join the cabinet before anyone has to phone them at night.", avail="date > 2001.3.1", ai=ALT)
mx("P4", "P4B")
R("P5", pre="P4|P4B", ai=60)
R("P6", ai=90)
N_("P6B", "P5", "Election", [POL, STA], [stab(0.07), pp(57), "country_event = { id = mdr_argx.1 }"],
   "La Alianza llega a 2003", "The Alliance Reaches 2003", "Por primera vez un presidente radical entrega la banda el día que corresponde.",
   "For the first time a Radical president hands over the sash on the right day.",
   avail="date > 2002.6.1 has_idea = mdr_arg_alianza_unida " + tt("salida", done("E6B"), "Salimos de la paridad en orden (rama de Economía).", "We left the peg in good order (Economy branch).") + " " + CALM, ai=ALT)
mx("P6", "P6B")
R("P7", ai=90)
R("P8", ai=90)
R("P9", pre="P8", ai=30)
R("P41", pre="P8", avail="date > 2002.1.15", ai=45)
mx("P9", "P41")
R("P10", pre="P9|P41", ai=90)
N_("P10H", "P10|P6B", "elections_01", [POL], [pp(11)],
   "27 de abril de 2003", "27 April 2003", "Cinco candidatos arriba del 14% y ninguno llega al 25. Nunca tan pocos votos valieron una presidencia.",
   "Five candidates above 14% and none reaches 25. Never were so few votes worth a presidency.", cost=5, avail="date > 2003.3.1", ai=90)
for _i in ("P11A", "P11B", "P11C", "P11D", "P11E"):
    R(_i, pre="P10H")
R("P11A", ai=aim(30, (4, rp(6)), (0.9, BLK)))
R("P12", ai=80)
N_("P14B", "P12", "Generic_Corporatism", [POL], [party(P_PJ, 0.07), pp(37), corr_up()],
   "Pactar con el aparato", "A Pact with the Machine", "Los intendentes del conurbano no preguntan por la ideología, preguntan por el asfalto.",
   "The mayors of Greater Buenos Aires do not ask about ideology; they ask about asphalt.", ai=6)
mx("P14", "P14B")
R("P15", pre="P14|P14B", ai=55)
R("P13", ai=45)
R("P16", pre="P15 & P13", ai=85)
N_("P16B", "P15 & P13", "election3", [POL], [party(P_FPV, 0.05), pp(43), idea("mdr_arg_nestor_dos")],
   "Néstor busca la reelección", "Néstor Runs Again", "El pingüino no afloja el bastón. La pingüina se queda en el Senado, y la interna en la cocina.",
   "The penguin will not let go of the baton. His wife stays in the Senate, and the feud stays in the kitchen.", avail="date > 2007.12.9", ai=ALT)
idea_def("mdr_arg_nestor_dos", "chavez_id_ea_populism", {"political_power_gain": 0.09, "stability_factor": 0.02, "tax_gain_multiplier_modifier": 0.02},
         "Néstor, segunda parte", "Néstor, Part Two", "Dos superávits anotados en un cuaderno Gloria y un corazón que los médicos miran de reojo.",
         "Two surpluses written down in a school notebook and a heart the doctors keep an eye on.")
mx("P16", "P16B")
R("P17", pre="P16|P16B", ai=40)
R("P18", pre="P16|P16B", ai=55)
R("P46", pre="P16|P16B")
R("P19", pre="P18", ai=65)
R("P20", pre="P19", ai=75)
R("P24", pre="P20")
N_("P21B", "P20", "focus_generic_conference", [POL, STA], [stab(0.04), pp(-17), rmidea("mdr_arg_la_grieta"), party(P_UCR, 0.03)],
   "Una mesa con la oposición", "A Table with the Opposition", "Cadena nacional los lunes, café con los jefes de bloque los jueves. La grieta pierde un poco de público.",
   "National broadcasts on Mondays, coffee with party leaders on Thursdays. The rift loses some of its audience.", avail="date > 2013.4.1", ai=ALT)
mx("P21", "P21B")
R("P21", ai=55)
R("P22", pre="P21|P21B", ai=75)
# The junta: a short cut to order that costs the world. It can go home or stay and rot.
R("P7M", add=[breaches(7)], des="Las Fuerzas Armadas aprovechan el vacío de diciembre de 2001 y toman la Casa Rosada. El MERCOSUR tiene una cláusula escrita para este día.",
  den="The armed forces exploit the vacuum of December 2001 and take the Casa Rosada. MERCOSUR has a clause written for this very day.")
R("P9M", pre="P7M")
R("P10M", pre="P8M|P9M")
R("P11M", pre="P8M & P9M")
N_("P11N", "P10M", "secret_police", [POL, STA], [idea("mdr_arg_junta_eterna"), breaches(3), opin("USA", "mdr_arg_rel_neg_50"), opin("BRA", "mdr_arg_rel_neg_50"), pp(97)],
   "Quedarse", "Stay", "Las urnas están bien guardadas. El mundo también guarda: los créditos, los repuestos y el saludo.",
   "The ballot boxes are safely stored. So are the world's loans, spare parts and handshakes.", ai=ALT)
idea_def("mdr_arg_junta_eterna", "generic_military_junta", {"stability_factor": -0.07, "political_power_factor": 0.17, "receiving_investment_cost_modifier": 0.17, "tax_gain_multiplier_modifier": -0.05},
         "La Junta se queda", "The Junta Stays", "Orden en la calle y silencio en los bancos. Este camino no lleva a ningún lado; solo dura.",
         "Order in the streets and silence at the banks. This road leads nowhere; it merely goes on.")
mx("P11M", "P11N")
R("P12M", add=[rmidea("mdr_arg_junta_salvacion"), breaches(-7), integ(7)])
# 2015: every road of 2003 reaches it.
R("P76", pre="P75|P84|P94|P104")
N_("P25H", "P22|P76|P12M", "Election_graphics", [POL], [pp(11), stab(0.01)],
   "El primer balotaje de la historia", "The First Runoff in History", "El 22 de noviembre de 2015 la Constitución de 1994 estrena un artículo que nadie había usado hasta el final.",
   "On 22 November 2015 the 1994 Constitution tries out an article nobody had ever used to the end.", cost=5, avail="date > 2015.10.25", ai=90)
_e15 = "P25H"
for _i in ("P25A", "P25B", "P25C", "P25E"):
    R(_i, pre=_e15)
R("P25A", ai=aim(4, (24, rp(1))), add=["if = { limit = { has_completed_focus = mdr_arg_P62 } add_political_power = 23 add_stability = 0.02 }"])
N_("P26B", "P25B|P25C", "Generic_Factionalism", [POL, ECO], [idea("mdr_arg_peronismo_moderado"), party(P_PJ, 0.05), pp(23)],
   "Gobernar sin Cristina en el despacho", "Governing without Cristina in the Office", "Un peronismo que saluda a los empresarios por el nombre. En La Cámpora cuentan los días.",
   "A Peronism that greets businessmen by name. La Cámpora is counting the days.", ai=ALT)
idea_def("mdr_arg_peronismo_moderado", "generic_partnership", {"stability_factor": 0.03, "political_power_gain": 0.03, "receiving_investment_cost_modifier": -0.03},
         "Peronismo de traje", "Peronism in a Suit", "Ni grieta ni épica: planillas, gobernadores y un dólar que no salga en la tapa.", "No rift, no epic: spreadsheets, governors and a dollar that stays off the front page.")
N_("P26E", "P25E", "Leftist_Stuff_V", [POL, ECO], [idea("mdr_arg_deuda_auditada"), party(P_LEFT, 0.07), opin("USA", "mdr_arg_rel_neg_25"), money(3.1)],
   "Auditar la deuda, peso por peso", "Audit the Debt, Peso by Peso", "Se deja de pagar hasta saber a quién. Alcanza para escuelas este año; el que viene nadie presta.",
   "Payments stop until we know who gets them. It covers schools this year; next year nobody lends.", ai=ALT)
idea_def("mdr_arg_deuda_auditada", "debt", {"interest_rate_multiplier_modifier": 2.7, "receiving_investment_cost_modifier": 0.13, "political_power_gain": 0.05},
         "Deuda en revisión", "Debt under Review", "Los acreedores esperan en Nueva York con un reloj y tres estudios de abogados.", "The creditors wait in New York with a clock and three law firms.")
R("P23", pre="P26A|P26B")
R("P27A", pre="P26A", ai=45)
R("P28A", pre="P26A", ai=45)
R("P29A", pre="P27A", ai=25)
R("P47", pre="P27A")
R("P30A", pre="P28A & P27A", ai=60)
R("P31A", pre="P30A|P26B|P26E", ai=aim(4, (24, rp(6)), (24, rp(3))))
R("P31B", pre="P30A|P26B|P26E")
R("P32A", pre="P31A|P31B", ai=60)
R("P33A", ai=55)
R("P34A", pre="P32A", avail="date > 2022.9.1 " + done("P31A"))
for _i in ("P35A", "P35B", "P35C", "P35E"):
    R(_i, pre="P33A")
R("P35D", pre="P33A")
R("P35A", ai=aim(4, (24, rp(16)), (24, rp(1))))
N_("P36B", "P35A", "focus_ARG_the_buenos_aires_conference", [POL, EXP], [stab(0.03), pp(-23), idea("mdr_arg_motosierra_corta"), party(P_AR_PRO, 0.05)],
   "Motosierra con repuestos", "A Chainsaw with Spare Parts", "Se recorta, pero con los gobernadores en la sala. Sale más lento y sangra menos.",
   "Cuts go ahead, but with the governors in the room. Slower, and with less bleeding.", ai=ALT)
idea_def("mdr_arg_motosierra_corta", "generic_partnership", {"stability_factor": 0.01, "tax_gain_multiplier_modifier": 0.03, "political_power_gain": 0.03},
         "Ajuste negociado", "Negotiated Austerity", "Cada recorte viene con una firma provincial al pie.", "Every cut comes with a provincial signature at the bottom.")
mx("P36A", "P36B")
R("P36A", ai=80)
R("P48", pre="P36A|P36B", ai=45)
R("P49", pre="P36A|P36B")
R("P37A", pre="P36A|P36B", ai=60)
R("P38A", pre="P36A|P36B", ai=45)
R("P50", pre="P38A")
R("P39A", pre="P37A & P38A", ai=55)
N_("P36C", "P35B|P35C|P35D|P35E", "Generic_Religious_Unity", [POL, STA], [stab(0.05), pp(43), corr_down(), idea("mdr_arg_moncloa")],
   "La Moncloa criolla", "A Moncloa of Our Own", "Sindicatos, empresarios, gobernadores y tres expresidentes que no se hablaban firman diez años de reglas. Alguien trajo facturas.",
   "Unions, business, governors and three former presidents not on speaking terms sign ten years of rules. Someone brought pastries.", ai=ALT)
idea_def("mdr_arg_moncloa", "national_unity", {"stability_factor": 0.05, "tax_gain_multiplier_modifier": 0.03, "receiving_investment_cost_modifier": -0.05},
         "Pacto a diez años", "Ten-Year Pact", "Las reglas duran más que el que las firmó. Es una novedad.", "The rules outlast the people who signed them. That is new.")
R("P62", pre="P61|P45")
R("P60", pre="P43|P42", avail="date > 2008.7.17")
R("P43", pre="P42")
R("P63", pre="P45|P42")
R("P65", pre="P62|P64")

# ================================================================ E: economy
R("E1", ai=60)
R("E2", ai=60)
N_("E2B", "E1", "focus_generic_currency_reforms", [ECO], [idea("mdr_arg_flotacion"), stab(-0.05), money(-1.9), pp(-37)],
   "Salir de la paridad a tiempo", "Leave the Peg in Time", "Devaluar en 2000 con reservas en el banco: se pierde la elección del domingo y se salva la década.",
   "Devalue in 2000, with reserves in the bank: lose Sunday's election and save the decade.", avail="date > 2000.2.1 date < 2001.10.1", ai=ALT)
idea_def("mdr_arg_flotacion", "generic_economic_crisis_aus", {"productivity_growth_modifier": 0.004, "resource_export_multiplier_modifier": 0.05, "stability_factor": -0.02},
         "Flotación administrada", "Managed Float", "El dólar vale lo que vale. La clase media aprende geografía: ya no veranea en Miami.", "The dollar is worth what it is worth. The middle class relearns geography: no more summers in Miami.")
mx("E2", "E2B")
R("E3", ai=55)
R("E4", pre="E2", ai=50)
R("E5", pre="E3|E4", ai=85)
R("E6", ai=85)
N_("E6B", "E2B", "Generic_Loadsamoney", [ECO], [money(2.3), stab(0.03), rmidea("mdr_arg_ajuste")],
   "Reestructurar antes de caer", "Restructure before the Fall", "Se sienta a los acreedores cuando todavía hay café para convidarles. Aceptan plazos; no aceptan medialunas.",
   "Creditors are seated while there is still coffee to offer. They accept longer terms; they decline the croissants.", avail="date > 2001.3.1", ai=ALT)
R("E7A", ai=85)
R("E8", ai=60)
R("E9", pre="E8|E6B", ai=65)
R("E10", ai=60)
N_("E11B", "E10", "Generic_Ripping_Papers", [ECO, DIP], [pp(43), ws(0.03), idea("mdr_arg_default_eterno"), money(1.3)],
   "Vivir en default", "Living in Default", "No pagar también es una política. Barata al principio.", "Not paying is a policy too. Cheap at first.", avail="date > 2005.3.1", ai=ALT)
idea_def("mdr_arg_default_eterno", "debt", {"interest_rate_multiplier_modifier": 3.1, "receiving_investment_cost_modifier": 0.11, "political_power_gain": 0.03},
         "Fuera del crédito", "Shut Out of Credit", "El mundo cobra al contado.", "The world charges us cash.")
mx("E11", "E11B")
R("E11", ai=65)
R("E12", pre="E11", ai=55)
N_("E12B", "E11", "focus_generic_commission", [ECO, DIP], [money(1.1), opin("USA", "mdr_arg_rel_15"), stab(0.01)],
   "Seguir con el FMI, pero en cuotas", "Stay with the IMF, in Instalments", "Las misiones siguen viniendo dos veces por año, con el mismo traje gris y distinta planilla.",
   "The missions keep coming twice a year, in the same grey suit with a different spreadsheet.", avail="date > 2006.1.3", ai=ALT)
mx("E12", "E12B")
N_("E14B", "E10", "Generic_African_Soldier", [ECO, COR], [idea("mdr_arg_fondo_anticiclico"), pp(-19), corr_down()],
   "Guardar en las vacas gordas", "Save in the Fat Years", "Un fondo anticíclico como el de Chile. Nadie corta cintas para inaugurar un ahorro.",
   "A counter-cyclical fund like Chile's. Nobody cuts ribbons to open a savings account.", avail="date > 2006.6.1", ai=ALT)
idea_def("mdr_arg_fondo_anticiclico", "ARG_social_welfare_fund_ns", {"interest_rate_multiplier_modifier": -0.37, "productivity_growth_modifier": 0.004, "political_power_gain": -0.02},
         "Fondo anticíclico", "Counter-Cyclical Fund", "La soja paga hoy los sueldos de la próxima sequía.", "Soy pays today for the wages of the next drought.")
mx("E14", "E14B")
R("E15", pre="E12|E12B")
R("E16", pre="E12|E12B", ai=45)
R("E17", pre="E16|E11B", ai=45, add=[rmidea("mdr_arg_default_eterno")])
R("E18", pre="E16")
R("E19", pre="E17|E18")
R("E52", pre="E14|E14B")
R("E20", pre="E19", ai=45)
R("E20B", pre="E19")
R("E21", pre="E20")
R("E23", pre="E43", avail="date > 2004.6.1")
R("E22", pre="E20|E20B")
R("E24A", pre="E22", ai=aim(4, (20, rp(1))))
R("E25", pre="E24A|E20B", ai=45)
R("E28", pre="E25")
R("E29", pre="E26 & E27", ai=45)
R("E26", ai=40)
R("E27", ai=40)
R("E30", avail="date > 2018.6.20", ai=60)
N_("E30B", "E29", "Generic_Ripping_Papers", [ECO], [stab(-0.05), money(2.7), opin("USA", "mdr_arg_rel_neg_25"), pp(19)],
   "Aguantar la corrida sin el Fondo", "Ride Out the Run without the Fund", "Se queman reservas, muebles y ministros. Si sale bien, nadie va a creer que estuvo tan cerca.",
   "Reserves, furniture and ministers all go into the fire. If it works, nobody will believe how close it was.", avail="date > 2018.6.20 " + CRISIS, ai=ALT)
mx("E30", "E30B")
R("E31", pre="E30|E30B|E24B", ai=45)
R("E34", pre="E32 & E33", ai=55)
R("E32", ai=45)
R("E33", ai=45)
N_("E34B", "E32", "Generic_Liberty_Calling", [ECO, DIP], [pp(47), ws(0.03), stab(-0.03), idea("mdr_arg_default_eterno")],
   "Romper con el Fondo", "Break with the Fund", "Una carta de una carilla. En Washington la leen dos veces buscando la segunda.", "A one-page letter. In Washington they read it twice, looking for the second page.",
   avail="date > 2022.3.25 " + DEBT, ai=ALT)
mx("E34", "E34B")
R("E35", pre="E34|E34B", ai=45)
R("E36A", ai=aim(4, (20, rp(16))))
R("E36B", pre="E35", add=[idea("mdr_arg_dolar_pleno"), flag("mdr_arg_dolarizada"), "country_event = { id = mdr_argx.3 days = 730 }"])
# Dollarization is a real road now: from 2002 (E7B) or from 2023 (E36B).
N_("E55", "E7B", "focus_generic_american_investments", [ECO, DIP], [idea("mdr_arg_dolar_pleno"), opin("USA", "mdr_arg_rel_25"), note("dolar20", "La dolarización regional gana un voto: el nuestro.", "Regional dollarization gains one vote: ours.", "set_temp_variable = { mdr_mer_add = -7 } mdr_mer_integ_add = yes set_country_flag = mdr_arg_dolarizada")],
   "Washington en el bolsillo", "Washington in Our Pocket", "Se funden las últimas monedas de un peso. El Banco Central queda abierto como museo, de martes a domingo.",
   "The last one-peso coins are melted down. The Central Bank stays open as a museum, Tuesday to Sunday.", ai=ALT)
idea_def("mdr_arg_dolar_pleno", "international_bankers", {"interest_rate_multiplier_modifier": -1.7, "receiving_investment_cost_modifier": -0.07, "political_power_factor": -0.05, "resource_export_multiplier_modifier": -0.03},
         "Dolarización plena", "Full Dollarization", "Precios quietos y manos atadas: cuando el mundo tose, acá no hay remedio que imprimir.", "Still prices and tied hands: when the world coughs, there is no medicine to print here.")
N_("E56", "E55", "asian_bank", [ECO], [build(PAMPAS, "offices"), money(1.9), growth()],
   "Plaza financiera del sur", "Financial Hub of the South", "Bancos de medio continente alquilan pisos en Catalinas. Preguntan poco y pagan a tiempo.",
   "Banks from half a continent rent floors in Catalinas. They ask few questions and pay on time.", avail=CALM, ai=ALT)
N_("E57", "E55", "Generic_Enough", [ECO, STA], ["country_event = { id = mdr_argx.3 }"],
   "Sin prestamista de última instancia", "No Lender of Last Resort", "Llegó la crisis y no hay a quién llamar. Se puede aguantar o volver al peso, pagando la vuelta.",
   "The crisis is here and there is nobody to call. We can hold on, or return to the peso and pay the fare.", avail=CRISIS, ai=ALT)
N_("E59", "E36C", "Generic_African_Soldier", [ECO], [stab(-0.04), money(-1.3), corr_down(), rmidea("mdr_arg_default_eterno")],
   "La estabilización que nadie prometió", "The Stabilization Nobody Promised", "La plata del plan platita se fue por la caja del súper. Ahora toca la parte sin aplausos.",
   "The handout money left through the supermarket till. Now comes the part without applause.", ai=ALT)
R("E37", pre="E36A|E59", ai=45)
R("E38", ai=45)
R("E39", avail="date > 2025.10.1")
R("E48", pre="E36A")
# Industry: protect it or let it compete.
N_("E40B", "E9", "ExpandTrade", [ECO, DIP], [idea("mdr_arg_competir"), pp(-13), integ(-3)],
   "Competir o cerrar", "Compete or Close", "Se bajan los aranceles y cada fábrica descubre si era una industria o un favor.", "Tariffs come down and each factory finds out whether it was an industry or a favour.", ai=aim(4, (0.2, rp(6))))
idea_def("mdr_arg_competir", "generic_economic_crisis_aus", {"productivity_growth_modifier": 0.007, "production_speed_industrial_complex_factor": -0.05, "stability_factor": -0.01},
         "Industria a la intemperie", "Industry out in the Cold", "Las que quedan son buenas. Las que cerraron también tenían gente.", "Those left are good. Those that closed had people in them too.")
mx("E40", "E40B")
R("E41", pre="E40|E40B")
R("E42", pre="E40")
R("E43", pre="E41|E42")
R("E44", pre="E23 & E43")
R("E45", pre="E40|E40B")
R("E46", pre="E45 & E47")
R("E51", pre="E50")
R("E54", pre="E53")

# ================================================================ A: farmland
R("A4", ai=55)
R("A5", ai=45)
R("A6", ai=60)
N_("A6B", "A5", "focus_generic_conference", [ECO, POL], [pp(-13), stab(0.03), money(0.9), idea("mdr_arg_pacto_agro")],
   "Un pacto antes del conflicto", "A Pact before the Conflict", "Retenciones fijas por cinco años y un teléfono que alguien atiende. Los tractores se quedan en el galpón.",
   "Fixed export duties for five years and a phone somebody answers. The tractors stay in the shed.", avail="date > 2008.3.1", ai=ALT)
idea_def("mdr_arg_pacto_agro", "agriculture", {"stability_factor": 0.02, "tax_gain_multiplier_modifier": 0.02, "productivity_growth_modifier": 0.003},
         "Pacto con el campo", "Pact with the Farmers", "Nadie está contento y todos siembran.", "Nobody is happy and everybody sows.")
mx("A6", "A6B")
R("A16", pre="A7A|A7B|A6B")
R("A17", pre="A7A|A7B|A6B")
R("A19", pre="A18|A16")
R("A20", pre="A19 & A18")
R("A15", pre="A14|A13")
R("A35", pre="A16|A15")
R("A33", pre="A9|A10")
R("A32", pre="A2")
R("A8", pre="A2")
R("A10", pre="A3 & A32")
R("A28", pre="A3|A5")
R("A34", pre="A12")
R("A29", pre="A22 & A23")
R("A31", pre="A24|A25")
R("A30", pre="A21")
R("A21", pre="A1")
R("A26", pre="A1")
N_("A36", "A33 & A35", "farming_sector", [ECO, DIP], [money(1.1), opin("BRA", "mdr_arg_rel_25"), opin("PAR", "mdr_arg_rel_15"), integ(5), "if = { limit = { country_exists = BRA } set_temp_variable = { percent_change = 3.7 } set_temp_variable = { tag_index = ARG.id } set_temp_variable = { influence_target = BRA.id } change_influence_percentage = yes }"],
   "El precio de la soja se pone acá", "The Price of Soy Is Set Here", "Argentina, Brasil y Paraguay juntan más de la mitad de la soja del mundo. Chicago se entera por el diario.",
   "Argentina, Brazil and Paraguay together hold more than half the world's soy. Chicago finds out from the papers.", avail=MEM, ai=15)

# ================================================================ N: energy
R("N5", pre="N1")
N_("N44", "N2", "Generic_Enough", [ECO, STA], [stab(0.03), pp(17), idea("mdr_arg_tarifa_congelada")],
   "Congelar las tarifas", "Freeze the Tariffs", "La luz cuesta menos que un café. El café, en cambio, aumenta.", "Electricity costs less than a coffee. The coffee, however, goes up.", avail="date > 2004.4.1", ai=45)
idea_def("mdr_arg_tarifa_congelada", "electric_grid", {"stability_factor": 0.02, "energy_gain_multiplier": -0.05, "energy_use_multiplier": 0.05},
         "Tarifas congeladas", "Frozen Tariffs", "Boletas de juguete e inversiones de adorno.", "Toy bills and ornamental investment.")
N_("N45", "N2", "bul_energy", [ECO], [stab(-0.03), idea("mdr_arg_tarifa_real"), money(0.7)],
   "Pagar lo que vale", "Pay What It Costs", "Aumento con tarifa social. La primera boleta la abren entre todos.", "A rise with a social tariff. The whole family opens the first bill together.", avail="date > 2004.4.1", ai=4)
idea_def("mdr_arg_tarifa_real", "electric_grid", {"energy_gain_multiplier": 0.07, "stability_factor": -0.01, "tax_gain_multiplier_modifier": 0.01},
         "Tarifas reales", "Real Tariffs", "Vuelve la inversión y se apagan las luces del pasillo.", "Investment returns and the hallway lights go off.")
mx("N44", "N45")
R("N3", pre="N2")
R("N4", pre="N44|N45")
R("N6", pre="N5 & N4")
R("N7", pre="N6", ai=45)
R("N12", pre="N10")
R("N13", pre="N11 & N12")
R("N43", pre="N9")
R("N42", pre="N4")
R("N18", pre="N15 & N22")
R("N19", pre="N15")
R("N20", pre="N15", avail="date > 2014.7.18 " + tt("china", done("X25"), "Tenemos la asociación estratégica con China (rama Mundo).", "We have the strategic partnership with China (World branch)."))
R("N25", pre="N24 & N23")
R("N29", pre="N27")
R("N17", pre="N16")
R("N34", pre="N33")
N_("N46", "N33", "integrated_economies", [ECO, DIP], [note("litio", "Invitamos a §YBolivia§! y a §YChile§! a coordinar precio y tecnología del litio. Cada uno puede aceptar o negarse.", "We invite §YBolivia§! and §YChile§! to coordinate lithium prices and technology. Each may accept or refuse.",
                                                             "if = { limit = { country_exists = BOL } BOL = { country_event = { id = mdr_argx.4 days = 3 } } } if = { limit = { country_exists = CHL } CHL = { country_event = { id = mdr_argx.4 days = 4 } } }"), integ(3)],
   "El triángulo del litio", "The Lithium Triangle", "Uyuni, Atacama y el Hombre Muerto: tres salares con más de la mitad del litio del mundo y ningún teléfono en común.",
   "Uyuni, Atacama and Hombre Muerto: three salt flats with more than half the world's lithium and no phone line between them.", avail="date > 2011.1.1", ai=20)
R("N35", pre="N33", ai=30)
mx("N46", "N35")
N_("N47", "N46", "Generic_Loadsamoney", [ECO, DIP], [idea("mdr_arg_opep_litio"), money(1.7), opin("CHI", "mdr_arg_rel_neg_15"), opin("USA", "mdr_arg_rel_neg_15"), table(37, "la Alianza del litio", "the Lithium Alliance")],
   "La OPEP blanca", "The White OPEC", "Tres países publican el mismo precio el mismo martes. En Shenzhen y en Nevada suenan los mismos teléfonos.",
   "Three countries post the same price on the same Tuesday. In Shenzhen and Nevada the same phones ring.", avail=tt("litio2", "OR = { has_country_flag = mdr_arg_lit_bol has_country_flag = mdr_arg_lit_chl }", "Bolivia o Chile aceptó el triángulo del litio.", "Bolivia or Chile accepted the lithium triangle."), ai=25)
idea_def("mdr_arg_opep_litio", "generic_partnership", {"resource_export_multiplier_modifier": 0.07, "foreign_influence_modifier": 0.03, "receiving_investment_cost_modifier": 0.03},
         "Precio común del litio", "Common Lithium Price", "El que quiera baterías, que haga la cola del salar.", "Anyone who wants batteries can queue at the salt flat.")
R("N34", pre="N35|N46")
R("N41", pre="N40|N38")
R("N37", pre="N36")
R("N39", pre="N38")

# ================================================================ M: armed forces
R("M7", pre="M4")
R("M8", pre="M7")
R("M6", pre="M5", add=[table(28, "la fuerza de paz Cruz del Sur", "the Southern Cross peace force")])
R("M5", ai=45)
R("M10", pre="M9")
N_("M12B", "M11", "CHI_fighter_focus" if False else "Generic_Pilots", [MIL, DIP], [exp(7), opin("CHI", "mdr_arg_rel_25"), opin("USA", "mdr_arg_rel_neg_25"), money(-0.9), idea("mdr_arg_jf17")],
   "Cazas chinos JF-17", "Chinese JF-17 Fighters", "No llevan una sola pieza británica. Sí un manual en mandarín y una llamada de Washington.",
   "Not a single British part in them. There is, however, a manual in Mandarin and a phone call from Washington.",
   avail="date > 2021.9.1 " + tt("china", done("X25"), "Tenemos la asociación estratégica con China (rama Mundo).", "We have the strategic partnership with China (World branch)."), ai=ALT)
idea_def("mdr_arg_jf17", "generic_air_focus" if False else "generic_partnership", {"experience_gain_air": 0.11, "foreign_influence_modifier": -0.02},
         "Alas de Chengdú", "Wings from Chengdu", "Los mecánicos de Tandil aprenden caracteres.", "The mechanics at Tandil are learning characters.")
mx("M12", "M12B")
R("M28", pre="M12|M12B|M10")
R("M15", pre="M14")
R("M16", pre="M13")
R("M25", pre="M8")
R("M22", pre="M21")
R("M29", pre="M14 & M20", avail="date > 2010.1.1 " + tt("carem", done("N15", "N18"), "Avanzó el plan nuclear (rama Energía).", "The nuclear plan has advanced (Energy branch)."))

# ================================================================ F: Malvinas, three roads
N_("F4B", "F3", "Generic_Naval_Treaty", [DIP], [note("sur", "Si el Parlasur ya respaldó el reclamo, sumamos 23 de poder político y la opinión de los socios.", "If Parlasur has already backed the claim, we gain 23 political power and the partners' goodwill.",
                                                                    "if = { limit = { has_country_flag = mdr_mer_malvinas_backed } add_political_power = 23 for_each_scope_loop = { array = global.mercosur_member_state if = { limit = { NOT = { tag = ARG } } add_opinion_modifier = { target = ARG modifier = mdr_mer_partner } } } }"), pp(11)],
   "Llevar Malvinas al Parlasur", "Take the Malvinas to Parlasur", "Montevideo, un martes a la tarde. El orador uruguayo improvisa; el paraguayo recita de memoria; el brasileño pide que conste.",
   "Montevideo, a Tuesday afternoon. The Uruguayan speaker improvises, the Paraguayan recites from memory, the Brazilian asks for it to be put on record.",
   avail=tt("parlasur", law(3), "Existe el Parlasur (ventana del MERCOSUR).", "Parlasur exists (MERCOSUR window)."), ai=25)
R("F4", pre="F3", ai=40)
N_("F40", "F4 & F4B", "focus_ARG_chilean_ultimatum", [DIP, ECO], [idea("mdr_arg_bloqueo_regional"), opin("ENG", "mdr_arg_rel_neg_50"), integ(3), "if = { limit = { country_exists = ENG } ENG = { country_event = { id = mdr_argx.10 days = 3 } } }"],
   "El bloqueo regional", "The Regional Blockade", "Ni Montevideo, ni Punta Arenas, ni Río Grande: ningún puerto y ningún vuelo para las islas. La fruta fresca llega una vez por mes, desde Ascensión.",
   "Not Montevideo, not Punta Arenas, not Rio Grande: no port and no flight for the islands. Fresh fruit arrives once a month, from Ascension.",
   avail="date > 2011.12.20 " + MEM + " " + tt("vecinos", "has_country_flag = mdr_mer_malvinas_backed", "El Parlasur aprobó una declaración por Malvinas (pestaña Parlasur).", "Parlasur has passed a Malvinas declaration (Parlasur tab).") + " BRA = { has_opinion = { target = ARG value > 24 } } CHL = { has_opinion = { target = ARG value > 24 } } URG = { has_opinion = { target = ARG value > 9 } }", ai=aim(3, (0, BLK)))
idea_def("mdr_arg_bloqueo_regional", "ARG_rapid_militarization", {"foreign_influence_modifier": 0.05, "political_power_gain": 0.05, "tax_gain_multiplier_modifier": -0.02, "trade_opinion_factor": -0.05},
         "Atlántico cerrado", "A Closed Atlantic", "La región entera dejó de atender el teléfono de Stanley.", "The whole region has stopped answering calls from Stanley.")
N_("F41", "F40", "Generic_Secret_Meeting" if False else "focus_ARG_envoy_to_london", [DIP], ["country_event = { id = mdr_argx.12 days = 2 }"],
   "Las islas piden hablar", "The Islands Ask to Talk", "Dos años sin tomates cambian una asamblea. Llega una carta de Stanley, sin membrete.", "Two years without tomatoes will change an assembly. A letter arrives from Stanley, without letterhead.",
   avail=tt("dos", "has_country_flag = { flag = mdr_arg_bloqueo_dia days > 700 }", "El bloqueo lleva más de 700 días.", "The blockade has lasted more than 700 days."), ai=aim(3, (0, BLK)))
N_("F42", "F41|F20", "focus_ARG_reclaim_the_malvinas" if False else "focus_ARG_argentine_island_sovereignty", [DIP, STA], [note("condominio", "Si el Reino Unido acepta, las islas pasan a tener soberanía compartida: ganamos influencia sobre Londres, poder político y estabilidad.", "If the United Kingdom accepts, the islands go under shared sovereignty: we gain influence over London, political power and stability.",
                                                                                      "if = { limit = { country_exists = ENG } ENG = { country_event = { id = mdr_argx.13 days = 5 } } }")],
   "Dos banderas en el mismo mástil", "Two Flags on One Pole", "Cincuenta años de administración compartida y después, que decidan los nietos.", "Fifty years of shared administration, and then let the grandchildren decide.",
   avail="date > 2013.4.1", ai=aim(3, (0, BLK)))
mx("F40", "F18")
R("F18", pre="F2")
R("F7", pre="F6|F4", ai=35)
R("F30", pre="F7")
mx("F30", "F41")
R("F24", pre="F6")
R("F9", pre="F8")
R("F9B", pre="F8")
R("F8", pre="F7", des="El 92% de los isleños vota y el 99,8% elige seguir siendo británico: hubo tres votos en contra.", den="92% of islanders vote and 99.8% choose to remain British: there were three votes against.")
R("F16", pre="F10|F9B")
R("F25", pre="F9")
R("F19", pre="F18")
R("F11", pre="F4")
R("F21", pre="F2")
R("F27", pre="F22")
R("F28", pre="F13 & F26")
R("F26", pre="F12")
R("F23", pre="F12")
R("F33", add=[breaches(3)])

# ================================================================ T: Patagonia and Antarctica
R("T9", pre="T7")
N_("T31", "T9 & T21", "focus_ARG_pan_american_cooperation", [DIP, MIL], [note("antar", "Proponemos a §YChile§! un comando antártico conjunto y una sola voz ante el Tratado. Puede negarse.", "We propose to §YChile§! a joint Antarctic command and a single voice before the Treaty. It may refuse.",
                                                                                            "if = { limit = { country_exists = CHL } CHL = { country_event = { id = mdr_argx.6 days = 3 } } }"), exp(3)],
   "Comando antártico con Chile", "Antarctic Command with Chile", "Dos reclamos que se pisan y una misma tormenta. La patrulla conjunta ya existe desde 1998; falta el sello.",
   "Two overlapping claims and one storm. The joint patrol has existed since 1998; only the stamp is missing.", ai=18)
N_("T32", "T22", "Generic_Maritime", [ECO, DIP], [idea("mdr_arg_ushuaia_sola"), build(TDF, "infrastructure"), opin("CHL", "mdr_arg_rel_neg_15"), money(-0.4)],
   "Ganarle a Punta Arenas", "Beat Punta Arenas", "Muelle, pista larga y rompehielos con descuento. Los cruceros que iban a Chile preguntan por el parque.",
   "A pier, a long runway and discounted icebreakers. The cruise ships bound for Chile ask about the national park.", ai=18)
idea_def("mdr_arg_ushuaia_sola", "generic_partnership", {"tax_gain_multiplier_modifier": 0.013, "foreign_influence_modifier": 0.013},
         "Ushuaia, última puerta", "Ushuaia, the Last Door", "El que va a la Antártida pasa por nuestro muelle.", "Whoever goes to Antarctica goes through our pier.")
mx("T31", "T32")
N_("T33", "T31 & T27", "Generic_Command_Power", [DIP], [idea("mdr_arg_reclamo_unico"), pp(37), integ(3), opin("ENG", "mdr_arg_rel_neg_25")],
   "Una Antártida sudamericana", "A South American Antarctica", "Argentina, Chile y Uruguay presentan un solo mapa. En Londres alguien pide lupa.",
   "Argentina, Chile and Uruguay submit a single map. In London someone asks for a magnifying glass.", avail=tt("chl", "has_country_flag = mdr_arg_antar_chl", "Chile aceptó el comando conjunto.", "Chile accepted the joint command."), ai=20)
idea_def("mdr_arg_reclamo_unico", "national_unity", {"foreign_influence_modifier": 0.05, "political_power_gain": 0.03, "research_speed_factor": 0.013},
         "Reclamo antártico común", "Common Antarctic Claim", "Tres banderas y un solo termómetro.", "Three flags and a single thermometer.")
N_("T34", "T23", "Generic_Intelligence_Gathering", [RES, STA], ["country_event = { id = mdr_argx.8 }"],
   "Cien años en Orcadas", "A Hundred Years at Orcadas", "El 22 de febrero de 1904 un puñado de hombres se quedó a pasar el invierno. Desde entonces siempre hubo alguien.",
   "On 22 February 1904 a handful of men stayed for the winter. There has been somebody there ever since.", avail="date > 2004.2.21", ai=25)
R("T24", pre="T21")
R("T27", pre="T26")
R("T29", pre="T22")
R("T8", pre="T7", add=[table(36, "el corredor bioceánico", "the bioceanic corridor")])
R("T16", pre="T3|T10")
R("T14", pre="T13")
R("T15", pre="T4")
R("T6", pre="T5")

# ================================================================ X: the world
R("X1", add=[integ(3)], ai=60)
R("X2", ai=45)
N_("X2B", "X1", "ExpandTrade", [DIP, ECO], [integ(-9), money(1.3), opin("BRA", "mdr_arg_rel_neg_15"), opin("USA", "mdr_arg_rel_15")],
   "Un Mercosur a la carta", "Mercosur à la Carte", "Zona de libre comercio y nada más: sin arancel común, sin parlamento y sin fotos de familia.",
   "A free trade area and nothing more: no common tariff, no parliament and no family photos.", avail="date > 2000.6.1", ai=ALT)
mx("X2", "X2B")
R("X3", pre="X2", bypass=law(1), add=[table(1, "el Protocolo de Olivos", "the Olivos Protocol")], ai=40)
R("X4", pre="X3", ai=45, add=[integ(5)])
R("X5", pre="X4|X2B", ai=aim(45, (0.2, rp(1))), bypass="has_idea = mdr_alca_south_first", add=[integ(3)])
R("X5B", pre="X4|X2B", bypass="has_idea = mdr_alca_member",
  add=[note("alca", "Si el ALCA está sobre la mesa (cumbre de Mar del Plata, 2005), entramos por 10 años; debilita el MERCOSUR.", "If the FTAA is on the table (Mar del Plata summit, 2005), we join for 10 years; it weakens MERCOSUR.",
            "if = { limit = { has_global_flag = mdr_alca_done NOT = { has_idea = mdr_alca_member } country_exists = USA } mdr_alca_accept = yes } set_temp_variable = { mdr_mer_add = -11 } mdr_mer_integ_add = yes")])
N_("X46", "X5B", "focus_generic_american_investments", [DIP, ECO], [build(PAMPAS, "industrial_complex"), idea("mdr_arg_maquila"), money(1.1)],
   "Maquilas en el conurbano", "Maquilas in Greater Buenos Aires", "Llegan máquinas usadas y contratos nuevos. Se arma, se embala y se despacha; el diseño viene en un correo.",
   "Used machines and new contracts arrive. We assemble, pack and ship; the design comes by email.", ai=ALT)
idea_def("mdr_arg_maquila", "generic_economic_crisis_aus", {"production_speed_industrial_complex_factor": 0.07, "research_speed_factor": -0.02, "tax_gain_multiplier_modifier": 0.02},
         "País ensamblador", "Assembly Country", "Trabajo para muchos, patente para otros.", "Work for many, patents for others.")
R("X6", pre="X7", bypass="VEN = { mdr_mer_member = yes }", add=[table(39, "el Protocolo de Adhesión Plena", "the Protocol of Full Accession")])
N_("X6B", "X7", "Generic_Pawns", [DIP, POL], [opin("VEN", "mdr_arg_rel_neg_25"), opin("PAR", "mdr_arg_rel_25"), pp(13), table(4, "Ushuaia II", "Ushuaia II")],
   "Las reglas primero", "Rules First", "Antes de abrirle la puerta a Caracas, que cuente los votos con testigos.", "Before opening the door to Caracas, let it count its votes in front of witnesses.", avail="date > 2011.12.20", ai=aim(3, (5, rp(1)), (0.1, rp(6))))
mx("X6", "X6B")
R("X8", pre="X7", bypass=law(17), add=[table(17, "el Banco del Sur", "the Bank of the South")])
N_("X45", "X8 & X6|X6B", "focus_ARG_the_buenos_aires_conference", [DIP, POL], [table(5, "la elección directa del Parlasur", "direct elections to Parlasur"), pp(23)],
   "Votar un parlamento del sur", "Voting for a Parliament of the South", "Una boleta más en el cuarto oscuro. Casi nadie sabe para qué es; en 1853 pasó lo mismo.",
   "One more ballot in the booth. Hardly anyone knows what it is for; in 1853 it was the same.", avail="date > 2015.3.1 " + MEM, ai=25)
R("X16", pre="X45|X8", bypass=law(19), add=[table(19, "la moneda común", "the common currency"), integ(4)])
R("X17", pre="X5|X5B", ai=40, add=[table(12, "el Acuerdo con la Unión Europea", "the European Union agreement")])
R("X10", pre="X9", ai=30)
R("X11", pre="X9")
N_("X48", "X11|X10", "hydroelectric", [DIP, ENV], [table(35, "el Acuerdo del Acuífero Guaraní", "the Guaraní Aquifer Agreement"), idea("mdr_arg_guarani")],
   "El agua de abajo", "The Water Below", "El Acuífero Guaraní guarda más agua que todos los ríos del bloque. Se manda a medirlo antes de que lo mida otro.",
   "The Guaraní Aquifer holds more water than all the bloc's rivers. We send people to measure it before somebody else does.", avail="date > 2004.1.1", ai=25)
idea_def("mdr_arg_guarani", "mercosur_member", {"stability_factor": 0.011, "foreign_influence_modifier": 0.011}, "Guardianes del acuífero", "Guardians of the Aquifer",
         "Cuatro países cuidan un mar dulce que nadie vio.", "Four countries look after a freshwater sea nobody has seen.")
R("X12", pre="X9")
R("X13", pre="X1", add=[integ(-5)])
mx("X13", "X14")
R("X14", pre="X1", bypass=law(10), add=[table(10, "la Política automotriz común", "the Common Automotive Policy")], ai=40)
R("X44", pre="X13|X15")
R("X20", ai=35)
R("X21", pre="X22|X37")
R("X37", pre="X20")
R("X23", pre="X21", ai=aim(4, (20, rp(16)), (3, rp(1))))
R("X25", ai=aim(40, (0.6, rp(1)), (0.6, rp(16))))
R("X28", pre="X26 & X27")
mx("X28", "X23")
N_("X50", "X28", "Generic_Maritime", [DIP, MIL], [money(3.7), idea("mdr_arg_puerto_chino"), opin("USA", "mdr_arg_rel_neg_50"), opin("CHL", "mdr_arg_rel_neg_15"), "if = { limit = { country_exists = CHI } set_temp_variable = { percent_change = 7.3 } set_temp_variable = { tag_index = CHI.id } set_temp_variable = { influence_target = ARG.id } change_influence_percentage = yes }"],
   "Un muelle chino en el Canal de Beagle", "A Chinese Pier on the Beagle Channel", "Astillero, combustible y una antena que «es meteorológica». Pagan por adelantado. Siempre es lo más caro.",
   "A shipyard, fuel and an antenna that is said to be for the weather. They pay up front. That is always the most expensive way.", avail="date > 2022.6.1 " + CRISIS, ai=ALT)
idea_def("mdr_arg_puerto_chino", "generic_oppression", {"foreign_influence_defense_modifier": -0.11, "production_speed_dockyard_factor": 0.07, "political_power_factor": -0.03},
         "Muelle concesionado", "Leased Pier", "La bandera es nuestra; la grúa, no.", "The flag is ours; the crane is not.")
R("X29A", pre="X28|X26")
R("X29B", pre="X28|X26")
R("X24", pre="X23|X46")
R("X33", pre="X32A|X32B")
R("X34", pre="X23")
R("X41", pre="X40")
R("X39", pre="X20")
R("X43", pre="X35")
R("X38", pre="X17")

# ================================================================ S: society
R("S8", pre="S7")
N_("S8B", "S7", "Generic_Factionalism", [POL, EXP], [party(P_PJ, 0.05), corr_up(), pp(29), idea("mdr_arg_punteros")],
   "Que lo reparta el puntero", "Let the Ward Boss Hand It Out", "El plan llega igual, pero hay que ir al acto. Sale barato hasta que alguien filma.", "The benefit still arrives, but you have to attend the rally. It is cheap until somebody films it.", avail="date > 2003.1.1", ai=5)
idea_def("mdr_arg_punteros", "generic_oppression", {"political_power_gain": 0.05, "corruption_cost_factor": 0.07, "stability_factor": 0.01},
         "Red de punteros", "Network of Ward Bosses", "Una lista, un colectivo y un choripán.", "A list, a bus and a sausage sandwich.")
mx("S8", "S8B")
R("S9", pre="S8|S8B", ai=45, add=[rmidea("mdr_arg_punteros")])
R("S12", pre="S11|S8")
R("S13", pre="S12")
R("S10", pre="S9")
R("S46", pre="S10|S13", avail="date > 2015.1.1")
R("S47", pre="S46")
N_("S54", "S46", "Generic_Red_Cross", [STA, EXP], [stab(0.04), money(-1.1), idea("mdr_arg_ingreso_base")],
   "Ingreso básico", "Basic Income", "Un depósito por persona, sin filas y sin foto. Discuten los economistas; el almacenero, no.", "One deposit per person, no queue and no photo. Economists argue; the grocer does not.", avail="date > 2023.12.10 " + CALM, ai=ALT)
idea_def("mdr_arg_ingreso_base", "ARG_social_welfare_fund_ns", {"stability_factor": 0.05, "social_cost_multiplier_modifier": 0.15, "total_workforce_modifier": -0.01},
         "Ingreso básico universal", "Universal Basic Income", "Alcanza para la comida. El resto sigue siendo problema de cada uno.", "It covers food. The rest is still everyone's own problem.")
mx("S47", "S54")
R("S48", pre="S47")
N_("S53", "S39", "Generic_Religious_Unity", [STA, INT], [stab(0.03), civil("surveillance", 1), idea("mdr_arg_policia_barrio")],
   "Policía de esquina", "The Policeman on the Corner", "El que patrulla conoce el nombre del perro. Tarda años en dar resultado y un mandato dura cuatro.",
   "The officer on patrol knows the dog's name. It takes years to work, and a term lasts four.", avail="date > 2005.1.1", ai=5)
idea_def("mdr_arg_policia_barrio", "national_unity", {"stability_factor": 0.02, "police_cost_multiplier_modifier": 0.05}, "Policía de proximidad", "Community Policing",
         "Menos sirenas, más saludos.", "Fewer sirens, more greetings.")
mx("S40", "S53")
R("S41", pre="S40|S53")
R("S42", pre="S41")
R("S22", pre="S20", avail="date > 2020.12.29")
R("S16", pre="S17")
R("S26", pre="S24")
R("S25", pre="S24")
R("S27", pre="S25 & S26")
R("S28", pre="S23")
R("S45", pre="S44")
R("S44", add=[table(21, "el Acuerdo de Residencia", "the Residence Agreement")])
R("S36", pre="S34")

# ================================================================ I: identity
R("I12", pre="I9")
R("I11", pre="I10|I12")
R("I31", pre="I29")
R("I34", pre="I32", avail="date > 2002.1.1")
R("I36", pre="I10")
R("I20", pre="I19")
R("I28", pre="I27")

shortcut("ALIANZA", "P6B", "La Alianza que no cayó", "The Alliance That Did Not Fall")
shortcut("BLOQUEO", "F40", "Bloqueo regional a Malvinas", "Regional blockade of the Malvinas")
shortcut("DOLAR", "E55", "Dolarización plena", "Full dollarization")
shortcut("LITIO", "N46", "Triángulo del litio", "Lithium triangle")

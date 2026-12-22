"""Diagnostics decisions that force the systems of 1.2.6: MERCOSUR, Argentina's new roads, the Kremlin, arms traffic and the ultimatum queue.
Writes common/decisions/mdr_diag_crisis2_decisions.txt and its texts. Run: python herramientas/make_diag_crisis2.py"""
from mdr_gen import Mod
m = Mod("x", "make_diag_crisis2.py")
D = []


def d(k, es, en, body, vis=""):
    m.loc("mdr_diag_" + k, "Probar: " + es, "Test: " + en)
    v = f"visible = {{ {vis} }}" if vis else ""
    D.append(f'mdr_diag_{k} = {{ icon = generic_decision fire_only_once = no {v} complete_effect = {{ log = "[GetDateText]: [Root.GetName]: MDR diagnostics {k}" {body} }} ai_will_do = {{ base = 0 }} }}')


ev = lambda n: f"country_event = {{ id = {n} }}"
to = lambda t, n: f"if = {{ limit = {{ country_exists = {t} }} {t} = {{ {ev(n)} }} }}"
MER, LAT = "mdr_mer_member = yes", "mdr_mer_latam = yes"
d("mer_laws", "todas las leyes del MERCOSUR", "all MERCOSUR laws", "mdr_mer_diag_all_laws = yes", LAT)
d("mer_vote", "votación de la residencia libre", "vote on free residence", "set_temp_variable = { mdr_mer_id = 21 } mdr_mer_open_vote = yes", MER + " NOT = { mdr_mer_vote_running = yes }")
d("mer_close", "cerrar ya la votación", "close the vote now", "set_variable = { global.mdr_mer_vote_end = 0 } mdr_mer_resolve = yes", "mdr_mer_vote_running = yes")
d("mer_rotate", "pasar la presidencia pro tempore", "hand over the pro tempore presidency", "mdr_mer_rotate = yes", LAT)
d("mer_bank", "10 mil millones al Banco del Sur", "10 billion for the Bank of the South", "add_to_variable = { global.mdr_mer_bank = 10 } mdr_mer_touch = yes", LAT)
d("mer_suspend", "que nos suspendan", "have us suspended", "mdr_mer_suspend = yes", MER)
d("mer_readmit", "que nos readmitan", "have us readmitted", "mdr_mer_readmit = yes", "has_country_flag = mdr_mer_suspended")
d("mer_paraguay", "juicio político en Paraguay (2012)", "impeachment in Paraguay (2012)", to("PAR", "mdr_mer.50"), LAT)
d("mer_venezuela", "Venezuela pide la presidencia (2016)", "Venezuela claims the presidency (2016)", to("VEN", "mdr_mer.60"), "VEN = { mdr_mer_member = yes }")
for k, n, t, es, en in (("aftosa", 20, "ARG", "aftosa de 2001", "2001 foot-and-mouth"), ("final", 30, "ARG", "final de la Copa Mercosur", "Copa Mercosur final"), ("mill", 40, "URG", "papeleras", "pulp mills"), ("chinafta", 70, "URG", "TLC de Uruguay con China", "Uruguay–China deal"),
                        ("itaipu", 80, "PAR", "Itaipú", "Itaipú"), ("tractors", 110, "FRA", "tractores en París", "tractors in Paris")):
    d("mer_" + k, es, en, to(t, f"mdr_mer.{n}"), LAT)
for k, n, es, en in (("mate", 100, "el mate", "the mate"), ("gaucho", 101, "los billetes del Gaucho", "the Gaucho notes"), ("shed", 102, "el galpón de Ciudad del Este", "the warehouse in Ciudad del Este"), ("contagion", 121, "contagio de la moneda común", "common currency contagion"), ("late", 120, "cuota impaga del banco", "missed bank instalment")):
    d("mer_" + k, es, en, ev(f"mdr_mer.{n}"), MER)
d("arg_block", "habilitar el bloqueo a Malvinas", "enable the Malvinas blockade", "set_country_flag = mdr_mer_malvinas_backed for_each_scope_loop = { array = global.mercosur_potential if = { limit = { exists = yes NOT = { tag = ARG } } add_opinion_modifier = { target = ARG modifier = mdr_arg_rel_50 } } }", "original_tag = ARG")
d("arg_eng", "respuesta británica al bloqueo", "British answer to the blockade", to("ENG", "mdr_argx.10"), "original_tag = ARG")
for k, n, es, en in (("letter", 12, "carta de Stanley", "letter from Stanley"), ("dollar", 3, "crisis dolarizada", "dollarized crisis"), ("orcadas", 8, "centenario de Orcadas", "Orcadas centenary")):
    d("arg_" + k, es, en, ev(f"mdr_argx.{n}"), "original_tag = ARG")
for k, n, es, en in (("lunch", 1, "almuerzo de julio", "July lunch"), ("yukos", 2, "Yukos", "Yukos"), ("tea", 5, "el polonio", "the polonium"), ("march", 9, "marcha de la compañía", "the company's march"), ("coup", 24, "intento de golpe", "coup attempt")):
    d("kr_" + k, "Kremlin, " + es, "Kremlin, " + en, ev(f"mdr_kr.{n}"), "tag = SOV")
d("kr_low", "Kremlin, los tres resentidos", "Kremlin, all three resentful", "set_variable = { mdr_kr_l_sil = 9 } set_variable = { mdr_kr_l_arm = 9 } set_variable = { mdr_kr_l_oli = 9 } clr_country_flag = mdr_kr_trouble_cd clr_country_flag = mdr_kr_coup_cd mdr_kr_refresh = yes", "tag = SOV")
d("tr_stock", "fusiles, vehículos y misiles para vender", "rifles, vehicles and missiles to sell", "add_equipment_to_stockpile = { type = infantry_weapons_1 amount = 20000 } add_equipment_to_stockpile = { type = util_vehicle_1 amount = 2000 } add_equipment_to_stockpile = { type = Anti_tank_1 amount = 1000 } mdr_tr_monthly_world = yes")
d("tr_heat", "sospecha al máximo y control", "suspicion at maximum and check", "set_variable = { mdr_tr_heat = 100 } clr_country_flag = mdr_tr_caught_cd mdr_tr_watch = yes")
for k, n, es, en in (("sugar", 5, "barco del azúcar", "sugar ship"), ("pirates", 6, "piratas", "pirates"), ("dinner", 10, "cena con el intermediario", "dinner with the broker"), ("back", 20, "el fusil que volvió", "the rifle that came back")):
    d("tr_" + k, es, en, ev(f"mdr_tr.{n}"))
d("ult_two", "dos ultimátums a la vez (EE. UU. y Reino Unido)", "two ultimatums at once (US and UK)", """add_to_array = { mdr_ult_q_s = USA.id } add_to_array = { mdr_ult_q_d = 0 } add_to_array = { mdr_ult_q_n = 1 }
    add_to_array = { mdr_ult_q_s = ENG.id } add_to_array = { mdr_ult_q_d = 0 } add_to_array = { mdr_ult_q_n = 1 }
    if = { limit = { NOT = { has_country_flag = mdr_ult_busy } } mdr_ult_next = yes }""", "country_exists = USA country_exists = ENG NOT = { tag = USA } NOT = { tag = ENG }")
m.write("common/decisions/mdr_diag_crisis2_decisions.txt", "mdr_diagnostics_category = { " + " ".join(D) + " }")
m.write_loc("mdr_diag_crisis2")
print(len(D), "decisions")

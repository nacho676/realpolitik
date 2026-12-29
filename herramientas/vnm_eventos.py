# Events of the Vietnam tree (namespace mdr_vnm). Writes events/mdr_vietnam_events.txt and mdr_vietnam_l_<lang>.yml.
# Called by make_vietnam.py. Each event is fired by a focus (country_event) and has two options with a real cost.
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent

def T(n): return f"\t\tadd_stability = {n}"
EV = []

def ev(n, pic, tes, ten, des, den, opts, why):
    EV.append(dict(n=n, pic=pic, tes=tes, ten=ten, des=des, den=den, opts=opts, why=why))

# opts: (text_es, text_en, [effect lines], ai_chance)
ev(1, "GFX_politics_protest", "Vinashin se hunde", "Vinashin Collapses",
   "La mayor empresa naviera del Estado quiebra con más de 4.000 millones de dólares de deuda. La Asamblea pide cuentas y el primer ministro está en la mira.",
   "The biggest state shipbuilder goes bankrupt with more than four billion dollars of debt. The Assembly demands answers and the prime minister is in the line of fire.",
   [("Un proceso público y pagar la deuda con el presupuesto.", "A public trial, and the debt is paid from the budget.",
     ["add_political_power = -17", "add_stability = 0.02", "set_temp_variable = { treasury_change = -0.11 }", "modify_treasury_effect = yes", "decrease_corruption = yes"], 7),
    ("Defender al primer ministro y proteger el aparato.", "Defend the prime minister and protect the apparatus.",
     ["add_political_power = 23", "add_stability = -0.03"], 3)], "P9")
ev(2, "GFX_politics_protest", "Febrero de 2001 en las tierras altas", "February 2001 in the Highlands",
   "Miles de montañeses, sobre todo ede y jarai, se manifiestan en Gia Lai y Dak Lak por la tierra tomada para el café y por sus iglesias sin registro. Hanói habla de 'fuerzas hostiles' y cierra la región a los extranjeros.",
   "Thousands of Montagnards, mostly Ede and Jarai, march in Gia Lai and Dak Lak over land taken for coffee and unregistered house churches. Hanoi speaks of 'hostile forces' and closes the region to foreigners.",
   [("Enviar tropas y arrestar a los líderes.", "Send troops and arrest the leaders.",
     ["add_stability = -0.025", "add_political_power = 13", "army_experience = 7"], 6),
    ("Devolver tierras y registrar las iglesias.", "Return land and register the churches.",
     ["add_stability = 0.02", "add_political_power = -19", "set_temp_variable = { treasury_change = -0.07 }", "modify_treasury_effect = yes"], 4)], "I18")
ev(3, "GFX_Tank_factory", "Bauxita en Tay Nguyen", "Bauxite in the Highlands",
   "El plan de las minas de Tan Rai y Nhan Co, con Chinalco, divide al país. En abril de 2009 el general Vo Nguyen Giap escribe al Partido contra las obras: temen el lodo rojo, a los mineros chinos y a una región entera en manos ajenas.",
   "The plan for the Tan Rai and Nhan Co mines, with Chinalco, divides the country. In April 2009 General Vo Nguyen Giap writes to the Party against it: red mud, Chinese miners and a whole region in foreign hands.",
   [("Seguir adelante: la alúmina vale demasiado.", "Go ahead: alumina is worth too much.",
     ["add_stability = -0.015", "set_temp_variable = { treasury_change = 0.12 }", "modify_treasury_effect = yes", "add_war_support = -0.02"], 6),
    ("Frenar el ritmo y exigir tratamiento de lodos.", "Slow down and demand mud treatment.",
     ["add_stability = 0.015", "add_political_power = 11", "set_temp_variable = { treasury_change = -0.05 }", "modify_treasury_effect = yes"], 4)], "E52")
ev(4, "GFX_CAN_cptpp_trade_agreement", "La 150.ª economía de la OMC", "The 150th Member of the WTO",
   "El 11 de enero de 2007 Vietnam entra en la Organización Mundial del Comercio tras doce años de negociación. Los aranceles bajan, llegan los bancos extranjeros y la bolsa de Ho Chi Minh se dispara.",
   "On 11 January 2007 Vietnam joins the World Trade Organization after twelve years of talks. Tariffs fall, foreign banks arrive and the Ho Chi Minh stock market soars.",
   [("Abrir los sectores con calma.", "Open the sectors at a measured pace.",
     ["add_stability = 0.015", "add_political_power = 17", "set_temp_variable = { treasury_change = 0.09 }", "modify_treasury_effect = yes"], 6),
    ("Abrir todo y dejar que el capital entre.", "Open everything and let capital flow in.",
     ["add_stability = -0.01", "increase_economic_growth = yes", "increase_corruption = yes"], 4)], "E4")
ev(5, "GFX_CHI_event_chinese_ship", "La plataforma HYSY-981", "The HYSY-981 Rig",
   "El 2 de mayo de 2014 China planta la plataforma Haiyang Shiyou 981 a 120 millas de la costa de Vietnam, escoltada por decenas de barcos. Un barco de pesca se hunde. En Binh Duong y Ha Tinh las turbas queman fábricas, muchas taiwanesas y coreanas.",
   "On 2 May 2014 China plants the Haiyang Shiyou 981 rig 120 miles off the Vietnamese coast, escorted by dozens of ships. A fishing boat sinks. In Binh Duong and Ha Tinh mobs burn factories, many of them Taiwanese and Korean.",
   [("Protestar en voz alta y permitir las marchas.", "Protest loudly and allow the marches.",
     ["add_war_support = 0.03", "add_stability = -0.02", "add_political_power = 21", "if = { limit = { country_exists = CHI } CHI = { add_opinion_modifier = { target = ROOT modifier = mdr_vnm_rel_neg_15 } } }"], 4),
    ("Contener a la multitud y negociar en silencio.", "Contain the crowds and negotiate quietly.",
     ["add_stability = 0.01", "add_war_support = -0.025", "add_political_power = -9", "if = { limit = { country_exists = CHI } CHI = { add_opinion_modifier = { target = ROOT modifier = mdr_vnm_rel_15 } } }"], 6)], "D10")
ev(6, "GFX_ENG_prince_charles_environment", "Los peces muertos de Formosa", "The Dead Fish of Formosa",
   "En abril de 2016 aparecen toneladas de peces muertos en cuatro provincias del centro. La acería taiwanesa Formosa Ha Tinh vertía residuos al mar. El gobierno tarda dos meses en hablar y los pescadores salen a la calle.",
   "In April 2016 tonnes of dead fish wash up in four central provinces. The Taiwanese steelworks Formosa Ha Tinh was dumping waste into the sea. The government takes two months to speak and the fishermen take to the streets.",
   [("Cobrar 500 millones de dólares y compensar.", "Charge 500 million dollars and compensate.",
     ["add_stability = 0.015", "add_political_power = -14", "set_temp_variable = { treasury_change = 0.05 }", "modify_treasury_effect = yes", "decrease_corruption = yes"], 7),
    ("Defender la inversión y reprimir las protestas.", "Defend the investment and repress the protests.",
     ["add_stability = -0.025", "add_political_power = 15", "increase_corruption = yes"], 3)], "A40")
ev(7, "GFX_CAN_cptpp_trade_agreement", "El CPTPP entra en vigor", "CPTPP Enters Into Force",
   "El 14 de enero de 2019 el Acuerdo Integral y Progresista de Asociación Transpacífico empieza a regir en Vietnam. Las exportaciones de textiles, calzado y camarón ganan acceso a Canadá, Japón y México, pero los sindicatos independientes aparecen en la ley.",
   "On 14 January 2019 the Comprehensive and Progressive Agreement for Trans-Pacific Partnership takes effect in Vietnam. Textile, footwear and shrimp exports win access to Canada, Japan and Mexico, but independent unions enter the law.",
   [("Aceptar los sindicatos y las normas laborales.", "Accept the unions and the labour rules.",
     ["add_stability = 0.01", "increase_economic_growth = yes", "add_political_power = -11"], 5),
    ("Cumplir lo mínimo y ganar tiempo.", "Do the minimum and buy time.",
     ["add_political_power = 13", "set_temp_variable = { treasury_change = 0.06 }", "modify_treasury_effect = yes"], 5)], "E47")
ev(8, "GFX_SIN_y2018_wm_trump_kim_summit_in_singapore", "Cumbre en Hanói", "Summit in Hanoi",
   "El 27 y 28 de febrero de 2019 Trump y Kim Jong-un se reúnen en el hotel Metropole. La cumbre fracasa, pero Vietnam, el antiguo enemigo de Washington, aparece como un anfitrión neutral que puede sentar a la mesa a todos.",
   "On 27 and 28 February 2019 Trump and Kim Jong-un meet at the Metropole hotel. The summit fails, but Vietnam, once Washington's enemy, shows itself as a neutral host who can seat everyone.",
   [("Aprovechar la imagen y ofrecer Hanói como sede estable.", "Use the image and offer Hanoi as a stable venue.",
     ["add_political_power = 23", "add_stability = 0.015", "if = { limit = { country_exists = USA } USA = { add_opinion_modifier = { target = ROOT modifier = mdr_vnm_rel_15 } } }"], 7),
    ("Mantener bajo perfil y no hablar de política.", "Keep a low profile and stay out of politics.",
     ["add_political_power = 7", "add_stability = 0.01"], 3)], "D39")
ev(9, "GFX_UN_emergency_meeting_event", "El Covid-19 y el éxito inicial", "Covid-19 and Early Success",
   "Hasta abril de 2021 Vietnam tiene menos de 3.000 casos y 35 muertos gracias a cuarentenas, rastreo y cierre de frontera. Después llega la variante Delta, y la ciudad de Ho Chi Minh se encierra desde julio con más de 300.000 casos.",
   "Until April 2021 Vietnam has under 3,000 cases and 35 deaths thanks to quarantine, tracing and border closure. Then Delta arrives and Ho Chi Minh City locks down from July with over 300,000 cases.",
   [("Cierre estricto de la ciudad y ayuda a los barrios.", "Strict city lockdown and aid to the districts.",
     ["add_stability = 0.015", "add_political_power = -13", "set_temp_variable = { treasury_change = -0.14 }", "modify_treasury_effect = yes"], 5),
    ("Reabrir pronto y vivir con el virus.", "Reopen early and live with the virus.",
     ["add_stability = -0.02", "increase_economic_growth = yes", "add_political_power = 11"], 5)], "I37")
ev(10, "GFX_CHI_event_national_congress_started", "El IX Congreso: Nong Duc Manh", "The Ninth Congress: Nong Duc Manh",
   "En abril de 2001 el Partido releva al general Le Kha Phieu, demasiado cerca de los conservadores, y pone al frente a Nong Duc Manh, un presidente de la Asamblea de la etnia tay. Es el primer jefe del Partido de una minoría y de formación universitaria.",
   "In April 2001 the Party removes General Le Kha Phieu, too close to the conservatives, and puts Nong Duc Manh at the helm, an Assembly chairman of the Tay minority. He is the first Party chief from a minority and with a university education.",
   [("Un tecnócrata abre el camino de las reformas.", "A technocrat paves the way for reform.",
     ["mdr_gov_vie_manh = yes", "add_political_power = 21", "add_stability = 0.015", "set_temp_variable = { party_index = 19 }", "set_temp_variable = { party_popularity_increase = 0.02 }", "set_temp_variable = { temp_outlook_increase = 0.02 }", "change_relative_party_popularity = yes"], 7),
    ("Mantener el equilibrio entre alas.", "Keep the balance between wings.",
     ["mdr_gov_vie_manh = yes", "add_political_power = 11", "add_stability = 0.02"], 3)], "P24")
ev(11, "GFX_CHI_event_national_congress_started", "El XII Congreso: gana Trong, cae Dung", "The Twelfth Congress: Trong Wins, Dung Falls",
   "En enero de 2016 el Partido reelige a Nguyen Phu Trong y deja fuera al primer ministro Nguyen Tan Dung, que pretendía ser secretario general. Dung se retira, la balanza va a los guardianes de la ortodoxia y el aparato de seguridad gana peso.",
   "In January 2016 the Party re-elects Nguyen Phu Trong and shuts out Prime Minister Nguyen Tan Dung, who wanted to be general secretary. Dung retires, the balance tips to the guardians of orthodoxy and the security apparatus gains weight.",
   [("Cerrar filas con la ortodoxia.", "Close ranks with orthodoxy.",
     ["mdr_gov_vie_trong = yes", "add_political_power = 27", "add_stability = 0.01", "set_temp_variable = { party_index = 4 }", "set_temp_variable = { party_popularity_increase = 0.025 }", "set_temp_variable = { temp_outlook_increase = 0.025 }", "change_relative_party_popularity = yes"], 6),
    ("Dar espacio a los reformistas del sur.", "Give room to the southern reformers.",
     ["mdr_gov_vie_trong = yes", "add_political_power = 9", "add_stability = 0.01", "set_temp_variable = { party_index = 19 }", "set_temp_variable = { party_popularity_increase = 0.025 }", "set_temp_variable = { temp_outlook_increase = 0.025 }", "change_relative_party_popularity = yes"], 4)], "P22")
ev(12, "GFX_CHI_event_national_congress_started", "El XIII Congreso: un tercer mandato", "The Thirteenth Congress: A Third Term",
   "En enero de 2021 el Partido rompe el límite de edad y de dos mandatos para mantener a Trong, de 76 años, al frente. La señal es clara: en tiempos de pandemia y de rivalidad entre grandes potencias, no se cambia de timonel.",
   "In January 2021 the Party waives its age and two-term limits to keep 76-year-old Trong at the helm. The message is clear: in a pandemic and amid great-power rivalry, you do not change the helmsman.",
   [("Aceptar la excepción y cerrar filas.", "Accept the exception and close ranks.",
     ["add_political_power = 31", "add_stability = 0.02"], 7),
    ("Aprovechar para empujar a una nueva generación.", "Use the chance to push a new generation.",
     ["add_political_power = 7", "add_stability = 0.01", "set_temp_variable = { party_index = 19 }", "set_temp_variable = { party_popularity_increase = 0.02 }", "set_temp_variable = { temp_outlook_increase = 0.02 }", "change_relative_party_popularity = yes"], 3)], "P23")
ev(13, "GFX_african_meeting", "La frontera con Camboya, 2005", "The Cambodian Border, 2005",
   "En octubre de 2005 Hanói y Phnom Penh firman un tratado complementario de fronteras. En Camboya, la oposición de Sam Rainsy acusa a Hun Sen de ceder tierra jemer, y los monjes marchan. En Vietnam se habla de 'amistad entre países hermanos' y de un delta fronterizo en calma.",
   "In October 2005 Hanoi and Phnom Penh sign a supplementary border treaty. In Cambodia the opposition of Sam Rainsy accuses Hun Sen of giving away Khmer land, and monks march. In Vietnam it is called 'friendship between brother countries' and a calm border delta.",
   [("Cumplir el tratado y marcar mojones con prisa.", "Honour the treaty and plant markers in haste.",
     ["add_political_power = 13", "add_stability = 0.01", "if = { limit = { country_exists = CBD } CBD = { add_opinion_modifier = { target = ROOT modifier = mdr_vnm_rel_15 } } }"], 6),
    ("Alargar la demarcación y no encender tensiones.", "Stretch the demarcation and avoid tensions.",
     ["add_political_power = 5", "add_stability = 0.015"], 4)], "R7")
ev(14, "GFX_CHI_pla_navy", "Vanguard Bank, 2019", "Vanguard Bank, 2019",
   "Entre julio y octubre de 2019 el buque de reconocimiento chino Haiyang Dizhi 8 y sus escoltas hacen prospecciones en la zona económica exclusiva de Vietnam, junto al bloque 06-01 y a la plataforma de Rosneft. Hanói envía guardacostas y hace tres meses de pulso en el mar.",
   "Between July and October 2019 the Chinese survey ship Haiyang Dizhi 8 and its escorts survey inside Vietnam's exclusive economic zone, next to block 06-01 and the Rosneft rig. Hanoi sends coast guard vessels and holds a three-month standoff at sea.",
   [("Mantener a los guardacostas y denunciar ante la ONU.", "Keep the coast guard in place and complain to the UN.",
     ["add_war_support = 0.025", "add_political_power = 17", "add_stability = -0.01", "if = { limit = { country_exists = CHI } CHI = { add_opinion_modifier = { target = ROOT modifier = mdr_vnm_rel_neg_15 } } }"], 6),
    ("Retirar la presión para salvar el comercio.", "Withdraw the pressure to save trade.",
     ["add_war_support = -0.02", "add_political_power = -7", "add_stability = 0.01"], 4)], "S9")


def write():
    out = ["add_namespace = mdr_vnm", ""]
    for e in EV:
        out += [f"# Fired by focus mdr_vnm_{e['why']}.", "country_event = {", f"\tid = mdr_vnm.{e['n']}", f"\ttitle = mdr_vnm.{e['n']}.t",
                f"\tdesc = mdr_vnm.{e['n']}.d", f"\tpicture = {e['pic']}", "\tis_triggered_only = yes", ""]
        for i, (_es, _en, eff, ai) in enumerate(e["opts"]):
            k = "ab"[i]
            out += ["\toption = {", f"\t\tname = mdr_vnm.{e['n']}.{k}", f'\t\tlog = "[GetDateText]: [This.GetName]: mdr_vnm.{e["n"]}.{k} executed"']
            out += ["\t\t" + x for x in eff]
            out += [f"\t\tai_chance = {{ base = {ai} }}", "\t}"]
        out += ["}", ""]
    (ROOT / "events" / "mdr_vietnam_events.txt").write_text("\n".join(out), encoding="utf-8", newline="\n")
    mods = {"es": [("rel_15", "Buenas relaciones con Vietnam"), ("rel_25", "Relaciones cercanas con Vietnam"), ("rel_50", "Socio clave de Vietnam"),
                   ("rel_neg_15", "Fricción con Vietnam"), ("rel_neg_25", "Desconfianza hacia Vietnam")],
            "en": [("rel_15", "Good relations with Vietnam"), ("rel_25", "Close relations with Vietnam"), ("rel_50", "Key partner of Vietnam"),
                   ("rel_neg_15", "Friction with Vietnam"), ("rel_neg_25", "Distrust of Vietnam")]}
    for lang, name in (("es", "spanish"), ("en", "english")):
        L = [f"l_{name}:"] + [f' mdr_vnm_{k}: "{v}"' for k, v in mods[lang]]
        for e in EV:
            L.append(f' mdr_vnm.{e["n"]}.t: "{e["t" + lang + ("s" if lang == "es" else "n")[0:0]]}"' if False else "")
        L = [f"l_{name}:"] + [f' mdr_vnm_{k}: "{v}"' for k, v in mods[lang]]
        for e in EV:
            t = e["tes"] if lang == "es" else e["ten"]
            d = e["des"] if lang == "es" else e["den"]
            L.append(f' mdr_vnm.{e["n"]}.t: "{t}"')
            L.append(f' mdr_vnm.{e["n"]}.d: "{d}"')
            for i, o in enumerate(e["opts"]):
                L.append(f' mdr_vnm.{e["n"]}.{"ab"[i]}: "{o[0] if lang == "es" else o[1]}"')
        (ROOT / "localisation" / name / f"mdr_vietnam_l_{name}.yml").write_text("\n".join(L) + "\n", encoding="utf-8-sig", newline="\n")


def check_pictures(md_root):
    have = set()
    for p in list((md_root / "interface").glob("*.gfx")) + list((ROOT / "interface").glob("*.gfx")):
        have |= set(re.findall(r'name\s*=\s*"(GFX_[^"]+)"', p.read_text(encoding="utf-8", errors="ignore")))
    return [e["pic"] for e in EV if e["pic"] not in have]

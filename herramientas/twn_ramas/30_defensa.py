# Defence and the United States: arms packages, the Taiwan Relations Act in practice, Kinmen and Matsu, and the ahistorical Guoguang path.

idea_def("mdr_twn_us_arms_2001", "cold_war", {"army_defence_factor": 0.03, "experience_gain_navy_factor": 0.03},
         "Paquete de armas de 2001", "The 2001 Arms Package", "Destructores Kidd, submarinos, P-3C y helicópteros: la mayor venta desde 1992.", "Kidd destroyers, submarines, P-3Cs and helicopters: the largest sale since 1992.")
idea_def("mdr_twn_pac3", "air_research", {"air_attack_factor": 0.02, "army_defence_factor": 0.03},
         "Patriot PAC-3", "Patriot PAC-3", "Baterías antimisiles para proteger Taipéi y las bases.", "Anti-missile batteries to protect Taipei and the bases.")
idea_def("mdr_twn_f16v", "air_research", {"air_attack_factor": 0.04, "experience_gain_air_factor": 0.03},
         "Modernización F-16V", "F-16V Upgrade", "142 F-16 A/B reciben radar AESA y nueva aviónica.", "142 F-16 A/Bs receive AESA radar and new avionics.")
idea_def("mdr_twn_f16_block70", "air_research", {"air_attack_factor": 0.05, "air_defence_factor": 0.04},
         "F-16 Block 70", "F-16 Block 70", "66 aviones nuevos por unos 8.000 millones de dólares (2019).", "66 new aircraft for about 8 billion dollars (2019).")
idea_def("mdr_twn_abrams", "armor", {"army_attack_factor": 0.04, "army_defence_factor": 0.03},
         "Tanques M1A2T", "M1A2T Tanks", "108 Abrams reemplazan a los M60 y CM-11 oxidados.", "108 Abrams replace the aging M60s and CM-11s.")
idea_def("mdr_twn_himars", "cold_war", {"army_attack_factor": 0.04, "land_reinforce_rate": 0.02},
         "HIMARS y Harpoon costero", "HIMARS and Coastal Harpoon", "Cohetes y misiles antibuque móviles en la costa (2020).", "Mobile rockets and anti-ship missiles on the coast (2020).")
idea_def("mdr_twn_us_trainers", "cold_war", {"experience_gain_army_factor": 0.05, "army_org_factor": 0.02},
         "Instructores de Estados Unidos", "US Trainers", "Cientos de asesores entrenan a brigadas taiwanesas.", "Hundreds of advisers train Taiwanese brigades.")
idea_def("mdr_twn_arms_backlog", "cold_war", {"political_power_gain": -0.03, "army_attack_factor": -0.02},
         "Atrasos en las entregas", "Delivery Backlog", "Más de 20.000 millones en armas pedidas y todavía sin llegar.", "Over 20 billion in ordered arms still undelivered.")
idea_def("mdr_twn_defense_3pct", "defense_industry", {"war_support_factor": 0.03, "army_attack_factor": 0.02, "consumer_goods_factor": 0.01},
         "Defensa con más del 3% del PIB", "Defence Above 3% of GDP", "El gasto sube y el presupuesto especial se discute en la legislatura.", "Spending rises and the special budget is argued in the legislature.")
idea_def("mdr_twn_island_garrisons", "cold_war", {"army_defence_factor": 0.04, "conscription_factor": 0.01},
         "Guarniciones de las islas", "Island Garrisons", "Kinmen y Matsu: pocas tropas, mucho cemento y misiles.", "Kinmen and Matsu: few troops, much concrete and missiles.")
idea_def("mdr_twn_coast_guard", "CHI_republic_of_china_navy", {"experience_gain_navy_factor": 0.04, "political_power_gain": 0.02},
         "Guardia Costera", "Coast Guard Administration", "Una guardia civil que vigila los mares y se enfrenta a la zona gris.", "A civil guard that polices the seas and faces the gray zone.")
idea_def("mdr_twn_guoguang", "war_support_boost", {"war_support_factor": 0.11, "army_attack_factor": 0.05, "stability_factor": -0.04},
         "Plan Guoguang", "Guoguang Plan", "El viejo plan de recuperar el continente, con otra tecnología.", "The old plan to retake the mainland, with new technology.")
idea_def("mdr_twn_defense_pact", "cold_war", {"army_defence_factor": 0.05, "political_power_gain": 0.04},
         "Tratado de defensa mutua", "Mutual Defense Treaty", "Washington vuelve a prometer su ayuda por escrito.", "Washington once again promises help in writing.")

f("D1", [], 5, "F16", [MIL, DIP], [idea("mdr_twn_us_arms_2001"), pop("USA", 25), exp(10)],
  "El paquete de armas de 2001", "The 2001 Arms Package",
  "En abril de 2001 Bush aprueba destructores Kidd, submarinos diésel, P-3C y Patriot, y dice que hará «lo que sea» por defender Taiwán.",
  "In April 2001 Bush approves Kidd destroyers, diesel submarines, P-3Cs and Patriots, and says he will do «whatever it takes» to help defend Taiwan.",
  avail="date > 2001.4.1", ai=40)
f("D2", [["D1"]], 10, "focus_generic_buy_guns", [MIL, EXP], [money(-0.09), pp(-11), flag("mdr_twn_special_budget")],
  "El presupuesto especial", "The Special Arms Budget",
  "Los 610.000 millones de dólares taiwaneses de 2004 se bloquean durante años en el Yuan Legislativo.",
  "The NT$610 billion of 2004 is blocked for years in the Legislative Yuan.", avail="date > 2004.6.1", ai=25)
f("D3", [["D1"]], 10, "Generic_Naval_Helicopter", [MIL, NAV], [nexp(10), tech("CAT_destroyers", 0.15)],
  "Los destructores Kidd", "The Kidd Destroyers",
  "Cuatro destructores de clase Kidd llegan entre 2005 y 2006.", "Four Kidd-class destroyers arrive in 2005 and 2006.", avail="date > 2005.1.1", ai=25)
f("D4", [["D2"]], 10, "sov_air_missile_defence", [MIL], [idea("mdr_twn_pac3"), exp(10)],
  "Patriot PAC-3", "Patriot PAC-3",
  "Con la compra de 2007 y el paquete de 6.500 millones de 2008 llegan las baterías antimisiles modernas.",
  "With the 2007 purchase and the 2008 package of 6.5 billion, modern anti-missile batteries arrive.", avail="date > 2007.1.1", ai=25)
f("D5", [["D4"]], 10, "Generic_Transport_Helicopter", [MIL, DIP], [exp(15), pop("USA", 15), tech("CAT_helicopters", 0.15)],
  "El paquete de 2010", "The 2010 Package",
  "Obama aprueba 6.400 millones: Black Hawk, PAC-3, cazaminas y misiles Harpoon.",
  "Obama approves 6.4 billion: Black Hawks, PAC-3s, minehunters and Harpoon missiles.", avail="date > 2010.1.29", ai=25)
f("D6", [["D5"]], 10, "F16_2", [MIL, AIR], [idea("mdr_twn_f16v"), aexp(15)],
  "Modernizar los F-16", "Upgrading the F-16s",
  "En septiembre de 2011 se acuerda la modernización de 145 cazas por 5.850 millones.",
  "In September 2011 the upgrade of 145 fighters is agreed for 5.85 billion.", avail="date > 2011.9.1", ai=25)
f("D7", [["D6"]], 10, "Generic_Submarine1", [MIL, NAV], [nexp(10), tech("CAT_surface_ships", 0.15)],
  "Fragatas Perry y armas livianas", "Perry Frigates and Light Arms",
  "En diciembre de 2015, 1.830 millones: fragatas Perry, AAV-7, Stinger y TOW.",
  "In December 2015, 1.83 billion: Perry frigates, AAV-7s, Stingers and TOWs.", avail="date > 2015.12.1", ai=22)
f("D8", [["D7"]], 10, "Generic_Republican_Japanese_Diplomacy", [DIP, FOR], [pop("USA", 25), pp(23)],
  "La Ley de Viajes a Taiwán", "The Taiwan Travel Act",
  "En marzo de 2018 Washington permite visitas de altos funcionarios; sigue la Ley de Garantía de 2020.",
  "In March 2018 Washington allows senior official visits; the 2020 Assurance Act follows.", avail="date > 2018.3.1", ai=25)
f("D9", [["D8"]], 10, "F16", [MIL, AIR], [idea("mdr_twn_f16_block70"), aexp(20)],
  "F-16 Block 70", "F-16 Block 70",
  "En agosto de 2019 se aprueban 66 cazas nuevos, la venta de aviones más grande en décadas.",
  "In August 2019 66 new fighters are approved, the biggest aircraft sale in decades.", avail="date > 2019.8.1", ai=25)
f("D10", [["D8"]], 10, "army_tank_industry", [MIL, ARM], [idea("mdr_twn_abrams"), exp(15), tech("CAT_armor", 0.15)],
  "Los Abrams M1A2T", "The M1A2T Abrams",
  "Washington aprueba 108 tanques en julio de 2019; los primeros llegan en diciembre de 2024.",
  "Washington approves 108 tanks in July 2019; the first arrive in December 2024.", avail="date > 2019.7.1", ai=22)
f("D11", [["D9"], ["D10"]], 10, "Generic_MLRS", [MIL], [idea("mdr_twn_himars"), exp(15)],
  "HIMARS y misiles costeros", "HIMARS and Coastal Missiles",
  "En octubre de 2020 se aprueban HIMARS, Harpoon de defensa costera y el dron MQ-9B.",
  "In October 2020 HIMARS, Harpoon coastal defence and the MQ-9B drone are approved.", avail="date > 2020.10.1", ai=25)
f("D12", [["D11"]], 10, "NATO_squad_doctrine", [MIL], [idea("mdr_twn_us_trainers"), exp(20)],
  "Instructores de Estados Unidos", "US Trainers",
  "Desde 2021 se confirma una misión de adiestramiento que llega a unos 500 efectivos.",
  "From 2021 a training mission is confirmed that grows to about 500 personnel.", avail="date > 2021.10.1", ai=22)
f("D13", [["D12"]], 10, "Generic_Outside_Aid", [MIL, EXP], [money(0.11), pop("USA", 15)],
  "Financiación militar extranjera", "Foreign Military Financing",
  "La Ley de Resiliencia de diciembre de 2022 abre ayuda directa y entrega de existencias.",
  "The December 2022 Resilience Act opens direct aid and stockpile drawdowns.", avail="date > 2022.12.1", ai=22)
f("D14", [["D13"]], 10, "Generic_Tear_Paper", [MIL, STA], [idea("mdr_twn_arms_backlog"), pp(-11)],
  "El atraso de las entregas", "The Delivery Backlog",
  "Más de 20.000 millones en pedidos sin llegar: la guerra de Ucrania agota las fábricas.",
  "Over 20 billion in orders undelivered: the war in Ukraine drains the factories.", avail="date > 2023.1.1", ai=20)
f("D15", [["D14"]], 10, "mobilization_plan", [MIL, EXP], [idea("mdr_twn_defense_3pct"), ws(0.03)],
  "Defensa por encima del 3%", "Defence Above 3%",
  "En 2025 Lai promete superar el 3% del PIB en defensa y un presupuesto especial de un billón de dólares taiwaneses.",
  "In 2025 Lai pledges to pass 3% of GDP on defence and a special budget of NT$1 trillion.", avail="date > 2025.3.1", ai=25)
f("D16", [["D8"]], 10, "Generic_Cult_of_Washington", [DIP, POL], [pop("USA", 15), pp(19)],
  "Ambigüedad estratégica", "Strategic Ambiguity",
  "Washington no dice si intervendría; Biden dice cuatro veces que sí (2021–2022).",
  "Washington does not say whether it would intervene; Biden says four times that it would (2021–2022).", avail="date > 2021.8.1", ai=18)
f("D17", [["D16"]], 10, "alliance_JAP_USA", [DIP, MIL], ["if = { limit = { country_exists = USA } USA = { give_guarantee = ROOT } }", pp(29)],
  "Tratado de defensa mutua", "Mutual Defense Treaty",
  "Estados Unidos garantiza por escrito la defensa de Taiwán, como antes de 1979.",
  "The United States guarantees Taiwan's defence in writing, as before 1979.", ai=aim(5, HB))
# Kinmen, Matsu and the outer islands
f("D20", [], 5, "TAI_ground_forces", [MIL], [idea("mdr_twn_island_garrisons"), build(PEN, "bunker")],
  "Kinmen y Matsu", "Kinmen and Matsu",
  "Islas a pocos kilómetros de Xiamen y Fuzhou: un recordatorio de las crisis de 1954 y 1958.",
  "Islands a few kilometres from Xiamen and Fuzhou: a reminder of the 1954 and 1958 crises.", ai=30)
f("D21", [["D20"]], 10, "Generic_Soldiers_Defense", [MIL, EXP], [man(-11), money(0.07), exp(10)],
  "Menos soldados y más misiles", "Fewer Soldiers, More Missiles",
  "La guarnición baja de decenas de miles a unos pocos miles y gana cohetes y radares.",
  "The garrison falls from tens of thousands to a few thousand and gains rockets and radars.", avail="date > 2003.1.1", ai=22)
f("D22", [["D20"]], 10, "CHI_south_chinese_sea", [MIL, DIP], [build(PEN, "coastal_bunker"), pp(17)],
  "Pratas y Taiping", "Pratas and Taiping",
  "Guardacostas y una pista en Itu Aba (Taiping) y las islas Dongsha, en el mar de China Meridional.",
  "Coast guard and a runway on Itu Aba (Taiping) and the Dongsha islands in the South China Sea.", avail="date > 2000.6.1", ai=20)
f("D23", [["D20"]], 10, "Generic_Maritime", [MIL, NAV], [idea("mdr_twn_coast_guard"), nexp(5)],
  "La Guardia Costera", "The Coast Guard Administration",
  "Creada en enero de 2000, separa la vigilancia civil de la marina.", "Created in January 2000, it separates civilian patrols from the navy.", ai=25)
f("D24", [["D22", "D23"]], 10, "anti_submarine", [MIL, STA], [ws(0.03), pp(19), tidea("mdr_twn_gray_zone", 365)],
  "Incidente de Kinmen, 2024", "The 2024 Kinmen Incident",
  "Dos pescadores chinos mueren al huir de la guardia costera taiwanesa y Pekín patrulla las aguas de la isla.",
  "Two Chinese fishermen die fleeing the Taiwanese coast guard and Beijing patrols the island's waters.", avail="date > 2024.2.1", ai=20)
f("D25", [["D21"]], 10, "air_defense", [MIL], [build(TPE, "anti_air_building"), build(KHH, "anti_air_building")],
  "Defensa aérea de las ciudades", "Air Defence of the Cities",
  "Sky Bow y Patriot cubren Taipéi y Kaohsiung contra misiles balísticos.",
  "Sky Bow and Patriot cover Taipei and Kaohsiung against ballistic missiles.", ai=25)
f("D26", [["D25"]], 10, "radar", [MIL], [build(HUA, "radar_station"), build(PEN, "radar_station")],
  "Radares de alerta temprana", "Early-Warning Radars",
  "El radar de Leshan, en el monte Leshan, vigila las salidas de misiles chinos.",
  "The Leshan radar, on Mount Leshan, watches for Chinese missile launches.", ai=25)
# Ahistorical path: retaking the mainland (the AI never takes it before 2030)
f("D40", [["D1"]], 10, "TAI_soldier", [MIL, POL], [idea("mdr_twn_guoguang"), party(P_KMT, 0.05)],
  "El plan Guoguang", "The Guoguang Plan",
  "Se revive el plan de los años sesenta para volver al continente, pero con misiles y drones.",
  "The 1960s plan to return to the mainland is revived, but with missiles and drones.", ai=aim(3, HB))
f("D41", [["D40"]], 10, "Generic_Invasion2", [MIL], [man(31000), exp(25)],
  "Cuerpo anfibio de reconquista", "The Reconquest Amphibious Corps",
  "Marines, transportes y helicópteros para cruzar el Estrecho.", "Marines, transports and helicopters to cross the Strait.", ai=aim(3, HB))
f("D42", [["D41"]], 15, "Generic_Sealion", [MIL, DIP], ["mdr_twn_retake_mainland = yes"],
  "Reconquistar el continente", "Retake the Mainland",
  "Taiwán declara la guerra a Pekín: el sueño de 1949 ya no es un lema.",
  "Taiwan declares war on Beijing: the dream of 1949 is no longer a slogan.", avail="date > 2002.1.1 country_exists = CHI", ai=aim(3, HB))

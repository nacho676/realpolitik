# The Strait: engagement and crises from 2000, then the three status paths (A status quo, B independence, C integration).

idea_def("mdr_twn_mini_links", "generic_diplomatic_pressure", {"consumer_goods_factor": -0.01, "trade_opinion_factor": 0.04},
         "Los mini tres enlaces", "The Mini Three Links", "Barcos entre Kinmen, Matsu, Xiamen y Fuzhou desde 2001.", "Ships between Kinmen, Matsu, Xiamen and Fuzhou since 2001.")
idea_def("mdr_twn_antisecession", "cold_war", {"war_support_factor": 0.05, "conscription_factor": 0.03, "stability_factor": -0.01},
         "Ley antisecesión", "Anti-Secession Law", "Pekín escribe en ley que usará medios no pacíficos si Taiwán se separa.", "Beijing writes into law that it will use non-peaceful means if Taiwan secedes.")
idea_def("mdr_twn_three_links", "democracy", {"trade_opinion_factor": 0.06, "production_factory_efficiency_gain_factor": 0.02},
         "Los tres enlaces", "The Three Links", "Vuelos, barcos y correo directos con el continente desde diciembre de 2008.", "Direct flights, shipping and mail with the mainland since December 2008.")
idea_def("mdr_twn_ecfa", "economy_housing", {"consumer_goods_factor": 0.01, "trade_opinion_factor": 0.05, "political_power_gain": 0.02},
         "ECFA", "ECFA", "El marco económico de 2010 baja aranceles de 539 productos taiwaneses.", "The 2010 economic framework cuts tariffs on 539 Taiwanese products.")
idea_def("mdr_twn_mainland_tourists", "generic_oil", {"consumer_goods_factor": -0.01, "stability_factor": 0.01, "political_power_gain": 0.02},
         "Turistas del continente", "Mainland Tourists", "Millones de visitantes al año llenan hoteles, y también generan quejas.", "Millions of visitors a year fill hotels, and also bring complaints.")
idea_def("mdr_twn_hotline_cut", "generic_diplomatic_pressure", {"political_power_gain": -0.05, "trade_opinion_factor": -0.03},
         "Línea directa cortada", "Hotline Cut", "Pekín suspende los contactos oficiales en 2016 y recorta los turistas.", "Beijing suspends official contacts in 2016 and cuts tourist flows.")
idea_def("mdr_twn_gray_zone", "cold_war", {"war_support_factor": 0.04, "army_org_factor": 0.02, "stability_factor": -0.01},
         "Presión de zona gris", "Gray-Zone Pressure", "Aviones y barcos chinos cruzan la línea media a diario.", "Chinese aircraft and ships cross the median line daily.")
idea_def("mdr_twn_blockade_drills", "cold_war", {"war_support_factor": 0.05, "political_power_gain": -0.03, "consumer_goods_factor": 0.01},
         "Ejercicios de bloqueo", "Blockade Drills", "Misiles sobre la isla y zonas de fuego alrededor, en agosto de 2022.", "Missiles over the island and fire zones around it, in August 2022.")
idea_def("mdr_twn_encirclement", "cold_war", {"war_support_factor": 0.04, "experience_gain_navy_factor": 0.04},
         "Cerco anual", "Yearly Encirclement", "Cada nuevo presidente o visita trae un ejercicio de cerco.", "Every new president or visit brings an encirclement exercise.")
idea_def("mdr_twn_status_quo", "democracy", {"stability_factor": 0.05, "political_power_gain": 0.03},
         "Mantener el statu quo", "Maintaining the Status Quo", "Ni independencia ni unificación: la posición de casi todos los taiwaneses.", "Neither independence nor unification: the view of nearly all Taiwanese.")
idea_def("mdr_twn_taiwan_republic", "freedom", {"stability_factor": -0.02, "war_support_factor": 0.11, "political_power_gain": 0.07},
         "República de Taiwán", "Republic of Taiwan", "El Estado se declara independiente y entra en una crisis permanente.", "The state declares itself independent and enters a permanent crisis.")
idea_def("mdr_twn_new_constitution", "constitutional_changes", {"stability_factor": 0.03, "political_power_gain": 0.04},
         "Constitución nueva", "New Constitution", "Una carta escrita para Taiwán y no para toda China.", "A charter written for Taiwan and not for all of China.")
idea_def("mdr_twn_sar_status", "CHI_the_republic_restored", {"stability_factor": -0.05, "political_power_factor": -0.11, "trade_opinion_factor": 0.07},
         "Región administrativa especial", "Special Administrative Region", "Un país, dos sistemas: autonomía a cambio de la unificación.", "One country, two systems: autonomy in exchange for unification.")
idea_def("mdr_twn_peace_framework", "democracy", {"stability_factor": 0.03, "trade_opinion_factor": 0.04, "war_support_factor": -0.04},
         "Marco de paz", "Peace Framework", "Un acuerdo de paz con Pekín enfría las armas.", "A peace agreement with Beijing cools the guns.")
idea_def("mdr_twn_integrated_market", "economy_housing", {"consumer_goods_factor": 0.02, "production_factory_efficiency_gain_factor": 0.04, "political_power_gain": -0.03},
         "Mercado integrado", "Integrated Market", "Una economía de 1.400 millones de consumidores, y una dependencia total.", "A market of 1.4 billion consumers, and total dependence.")

# ---- trunk ----
f("X1", [], 5, "CHI_TAI_focus", [DIP, ECO], [tidea("mdr_twn_mini_links", 1825), pop("CHI", 15), money(0.05)],
  "Los mini tres enlaces", "The Mini Three Links",
  "Desde el 1 de enero de 2001, Kinmen y Matsu tienen barcos directos con Xiamen y Fuzhou.",
  "From 1 January 2001, Kinmen and Matsu have direct ships to Xiamen and Fuzhou.", avail="date > 2000.12.1", ai=35)
f("X2", [["X1"]], 10, "TAI_flag_burning", [POL, DIP], [flag("mdr_twn_one_each_side"), pop("CHI", -15), party(P_DPP, 0.03), ws(0.03)],
  "Un país en cada lado", "One Country on Each Side",
  "En agosto de 2002 Chen dice que Taiwán y China son países distintos. Pekín y Washington protestan.",
  "In August 2002 Chen says Taiwan and China are separate countries. Beijing and Washington protest.", avail="date > 2002.8.1",
  ai=aim(15, (2.2, GREEN), (0.4, BLUE)))
f("X3", [["X2"]], 10, "focus_generic_election", [POL], [pp(19), flag("mdr_twn_defensive_referendum"), party(P_DPP, 0.03)],
  "Los referendos defensivos", "The Defensive Referendums",
  "En marzo de 2004 se vota sobre misiles y negociación con Pekín; la oposición boicotea y no llega el quórum.",
  "In March 2004 people vote on missiles and talks with Beijing; the opposition boycotts and the quorum fails.", avail="date > 2004.3.1",
  ai=aim(15, (2, GREEN)))
f("X4", [["X1"]], 10, "CHI_no_terms", [DIP, STA], [tidea("mdr_twn_antisecession", 1460), stab(0.02)],
  "La ley antisecesión", "The Anti-Secession Law",
  "El 14 de marzo de 2005 Pekín la aprueba; el 26, un millón de personas marcha en Taipéi.",
  "On 14 March 2005 Beijing passes it; on the 26th a million people march in Taipei.", avail="date > 2005.3.14", ai=35)
f("X5", [["X4"]], 10, "alliance", [POL, DIP], [pop("CHI", 25), party(P_KMT, 0.05), pp(17)],
  "Lien Chan viaja a Pekín", "Lien Chan Goes to Beijing",
  "En abril de 2005 el jefe del Kuomintang habla con Hu Jintao: el primer apretón de manos de partidos desde 1949.",
  "In April 2005 the Kuomintang chairman talks with Hu Jintao: the first party handshake since 1949.", avail="date > 2005.4.26",
  ai=aim(14, (1.5, BLUE)))
f("X6", [["X4"]], 10, "TAI_civilwar_legacy", [POL], [flag("mdr_twn_nuc_ended"), pop("CHI", -25), party(P_DPP, 0.03)],
  "Fin del Consejo de Unificación", "End of the Unification Council",
  "En febrero de 2006 Chen declara que el Consejo y sus Directrices de Unificación dejan de funcionar.",
  "In February 2006 Chen declares that the Unification Council and Guidelines cease to function.", avail="date > 2006.2.1",
  ai=aim(15, (2.2, GREEN), (0.3, BLUE)))
f("X7", [["X1"]], 10, "diplomacy", [POL, DIP], [flag("mdr_twn_three_noes"), pp(29), pop("CHI", 15)],
  "Los tres noes de Ma", "Ma's Three Noes",
  "Ni unificación, ni independencia, ni uso de la fuerza: la fórmula de Ma desde mayo de 2008.",
  "No unification, no independence, no use of force: Ma's formula since May 2008.", avail="date > 2008.5.1",
  ai=aim(25, (1.6, BLUE)))
f("X8", [["X7"]], 10, "CHI_chinese_republic", [POL, DIP], [flag("mdr_twn_1992_consensus"), pop("CHI", 25), pp(17)],
  "El Consenso de 1992", "The 1992 Consensus",
  "Una China, con interpretaciones distintas: la llave que reabre el diálogo con Pekín.",
  "One China, with respective interpretations: the key that reopens dialogue with Beijing.", avail="date > 2008.5.1",
  ai=aim(25, (1.6, BLUE)))
f("X9", [["X8"]], 10, "Generic_Transport_Aircraft", [ECO], [growth(), money(0.05)],
  "Vuelos chárter de fin de semana", "Weekend Charter Flights",
  "Desde julio de 2008, 36 vuelos por semana cruzan el Estrecho por primera vez en 59 años.",
  "From July 2008, 36 flights a week cross the Strait for the first time in 59 years.", avail="date > 2008.7.1", ai=25)
f("X10", [["X9"]], 10, "Generic_Maritime", [ECO, DIP], [tidea("mdr_twn_three_links", 1825), money(0.09), pop("CHI", 15)],
  "Los tres enlaces completos", "The Full Three Links",
  "Chen Yunlin visita Taipéi en noviembre de 2008; el 15 de diciembre empiezan vuelos, barcos y correo directos.",
  "Chen Yunlin visits Taipei in November 2008; on 15 December direct flights, shipping and mail begin.", avail="date > 2008.12.1", ai=25)
f("X11", [["X10"]], 10, "economic_community", [ECO, DIP], [tidea("mdr_twn_ecfa", 3650), growth(), pop("CHI", 15)],
  "El acuerdo ECFA", "The ECFA Agreement",
  "Firmado en Chongqing el 29 de junio de 2010: cosecha temprana de aranceles.",
  "Signed in Chongqing on 29 June 2010: an early harvest on tariffs.", avail="date > 2010.6.1", ai=aim(22, (1.4, BLUE)))
f("X12", [["X10"]], 10, "focus_generic_merchant_fleet", [ECO], [tidea("mdr_twn_mainland_tourists", 1825), money(0.07)],
  "Turistas del continente", "Mainland Tourists",
  "Los grupos llegan en 2008 y los viajeros individuales en 2011.", "Groups arrive in 2008 and individual travellers in 2011.", avail="date > 2008.7.1", ai=20)
f("X13", [["X10"]], 10, "Generic_Pawns", [POL, COR], [stab(0.02), corr_down()],
  "Acuerdos de 2009: crimen, finanzas y normas", "The 2009 Agreements: Crime, Finance, Standards",
  "Cooperación judicial, memorandos financieros y reconocimiento de normas industriales.",
  "Judicial cooperation, financial memoranda and recognition of industrial standards.", avail="date > 2009.4.1", ai=18)
f("X14", [["X11"]], 10, "generic_hospital", [STA, ECO], [stab(0.02), tidea("mdr_twn_ecfa", 1095)],
  "Cooperación médica y sanitaria", "Medical and Health Cooperation",
  "Desde 2010, acuerdos de salud, farmacéuticos y control de epidemias con el continente.",
  "From 2010, health, pharmaceutical and epidemic-control agreements with the mainland.", avail="date > 2010.12.1", ai=15)
f("X15", [["X11"]], 10, "Generic_Public_Works", [ECO], [growth(), money(0.07)],
  "Pacto de comercio de servicios", "The Services Trade Agreement",
  "Firmado el 21 de junio de 2013: abre 80 sectores a Pekín y cierra el camino a la reelección de Ma.",
  "Signed on 21 June 2013: it opens 80 sectors to Beijing and ends Ma's room to manoeuvre.", avail="date > 2013.6.21", ai=aim(20, (1.4, BLUE)))
f("X16", [["X15"]], 10, "Generic_Secret_Meeting", [DIP, POL], [pp(23), pop("CHI", 15)],
  "Reunión de Nankín", "The Nanjing Meeting",
  "En febrero de 2014, los jefes de asuntos del Estrecho de ambos lados se reúnen oficialmente por primera vez.",
  "In February 2014, the two sides' Strait affairs chiefs meet officially for the first time.", avail="date > 2014.2.1", ai=aim(18, (1.4, BLUE)))
f("X17", [["X16"]], 10, "Generic_Imperial_China_Diplomacy", [DIP, POL], [pp(37), stab(0.03), pop("CHI", 25)],
  "Ma y Xi en Singapur", "Ma and Xi in Singapore",
  "El 7 de noviembre de 2015, los dos presidentes se dan la mano: se llaman «señor».",
  "On 7 November 2015, the two leaders shake hands, addressing each other as «Mister».", avail="date > 2015.11.1", ai=aim(20, (1.4, BLUE)))
f("X18", [["X1"]], 10, "DPP", [POL, DIP], [flag("mdr_twn_tsai_formula"), pp(23), pop("CHI", -15)],
  "La fórmula de Tsai", "Tsai's Formula",
  "En mayo de 2016, Tsai respeta la reunión de 1992 como hecho histórico pero no acepta el consenso.",
  "In May 2016, Tsai respects the 1992 meeting as a historical fact but does not accept the consensus.", avail="date > 2016.5.20",
  ai=aim(25, (1.5, GREEN)))
f("X19", [["X18"]], 10, "focus_generic_arms_trade", [DIP, ECO], [tidea("mdr_twn_hotline_cut", 1095), money(-0.07)],
  "Pekín corta la línea", "Beijing Cuts the Line",
  "En junio de 2016 Pekín suspende los contactos oficiales y reduce los grupos de turistas.",
  "In June 2016 Beijing suspends official contacts and cuts tourist groups.", avail="date > 2016.6.1", ai=20)
f("X20", [["X19"]], 10, "CHI_no_terms", [POL, DIP, STA], [stab(0.05), pp(29), ws(0.03), pop("CHI", -25)],
  "Rechazo a «un país, dos sistemas»", "Rejecting «One Country, Two Systems»",
  "El 2 de enero de 2019, ante el discurso de Xi, Tsai dice que Taiwán nunca la aceptará.",
  "On 2 January 2019, answering Xi's speech, Tsai says Taiwan will never accept it.", avail="date > 2019.1.2", ai=30)
f("X21", [["X20"]], 10, "cyber_police", [INT, POL], [stab(0.02), pp(17), flag("mdr_twn_anti_infiltration")],
  "Ley contra la infiltración", "Anti-Infiltration Act",
  "En diciembre de 2019 se castigan los fondos y la propaganda extranjeros en campañas.",
  "In December 2019 foreign funds and propaganda in campaigns become punishable.", avail="date > 2019.12.1", ai=20)
f("X22", [["X20"]], 10, "CHI_south_chinese_sea", [MIL], [tidea("mdr_twn_gray_zone", 3650), exp(10)],
  "La zona gris", "The Gray Zone",
  "Desde 2020 los aviones del EPL cruzan la línea media y entran en la zona de identificación aérea.",
  "From 2020 PLA aircraft cross the median line and enter the air defence identification zone.", avail="date > 2020.1.1", ai=30)
f("X23", [["X22"]], 10, "Generic_Invasion", [MIL, STA], [tidea("mdr_twn_blockade_drills", 365), ws(0.05), exp(15)],
  "La crisis de Pelosi", "The Pelosi Crisis",
  "Tras la visita de agosto de 2022, el EPL dispara misiles sobre la isla y cierra seis zonas marítimas.",
  "After the August 2022 visit the PLA fires missiles over the island and closes six sea zones.", avail="date > 2022.8.1", ai=30)
f("X24", [["X23"]], 10, "Generic_Naval_Treaty", [MIL], [tidea("mdr_twn_encirclement", 1095), nexp(15)],
  "Espada Conjunta y Trueno del Estrecho", "Joint Sword and Strait Thunder",
  "Ejercicios de cerco en abril de 2023, mayo y octubre de 2024 y abril de 2025.",
  "Encirclement drills in April 2023, May and October 2024 and April 2025.", avail="date > 2023.4.1", ai=25)
f("X25", [["X24"]], 10, "Generic_Policeman", [POL, STA], [pp(23), ws(0.03), flag("mdr_twn_17_measures")],
  "Las 17 medidas de Lai", "Lai's 17 Measures",
  "En marzo de 2025, Lai define a China como «fuerza hostil extranjera» y restituye los tribunales militares.",
  "In March 2025, Lai labels China a «foreign hostile force» and restores military trials.", avail="date > 2025.3.1", ai=25)
f("X26", [["X20"]], 10, "Generic_Red_Cross", [DIP, STA], [man(11), pp(17), stab(0.01)],
  "Refugio para Hong Kong", "Refuge for Hong Kong",
  "Desde 2020, una oficina y visas para quienes huyen de la ley de seguridad nacional.",
  "From 2020, an office and visas for those fleeing the national security law.", avail="date > 2020.7.1", ai=18)
f("X27", [["X22"]], 10, "air_defense", [MIL], [exp(10), tidea("mdr_twn_gray_zone", 730)],
  "Vigilar la línea media", "Watching the Median Line",
  "Radares, patrullas aéreas y alertas diarias sobre la línea trazada por un general estadounidense en 1955.",
  "Radars, air patrols and daily alerts along the line drawn by a US general in 1955.", ai=22)
f("X28", [["X15"]], 10, "Generic_Ripping_Papers", [POL, EXP], [flag("mdr_twn_csta_shelved"), party(P_KMT, -0.03), stab(0.02)],
  "Revisar los pactos con Pekín", "Reviewing the Pacts With Beijing",
  "Una ley de supervisión: cada acuerdo con el continente pasa por el Yuan Legislativo.",
  "An oversight law: every agreement with the mainland goes through the Legislative Yuan.", avail="date > 2014.4.1", ai=aim(15, (2, GREEN)))
# ---- the fork ----
f("X30", [["X1"]], 10, "TAI_forces", [POL, DIP], [pp(17), flag("mdr_twn_status_debate")],
  "¿Qué es Taiwán?", "What Is Taiwan?",
  "República de China, Taiwán o parte de la República Popular: una pregunta que cada partido responde distinto.",
  "Republic of China, Taiwan or part of the People's Republic: a question each party answers differently.", ai=30)
# Path A: the status quo
f("X31A", [["X30"]], 10, "Generic_Liberalism", [POL], [idea("mdr_twn_status_quo"), pp(23)],
  "El statu quo", "The Status Quo",
  "La República de China ya es un Estado soberano que se llama Taiwán: no hace falta declarar nada.",
  "The Republic of China is already a sovereign state called Taiwan: nothing needs declaring.", mutex=("X31B", "X31C"), ai=30)
f("X32A", [["X31A"]], 10, "CHI_chinese_republic", [POL, STA], [stab(0.05), pp(17)],
  "Orden constitucional de la República de China", "The ROC Constitutional Order",
  "Se defiende la Constitución de 1947 con sus enmiendas como base de todas las decisiones.",
  "The 1947 constitution with its amendments is defended as the basis for every decision.")
f("X33A", [["X31A"]], 10, "focus_generic_armed_neutrality", [MIL], [exp(15), ws(0.03)],
  "Diálogo con disuasión", "Dialogue With Deterrence",
  "Hablar con Pekín desde una posición fuerte y sin ceder en seguridad.", "Talk to Beijing from strength and without conceding on security.")
f("X34A", [["X31A"]], 10, "economic_community", [ECO], [growth(), money(0.07)],
  "Economía primero, política después", "Economy First, Politics Later",
  "Se amplía el comercio y la inversión con el continente sin tocar la soberanía.",
  "Trade and investment with the mainland widen without touching sovereignty.", avail="has_completed_focus = mdr_twn_X10", ai=aim(15, (1.5, BLUE)))
f("X35A", [["X31A"]], 10, "DPP", [POL, DIP], [pp(23), pop("USA", 15)],
  "Los cuatro compromisos de Tsai", "Tsai's Four Commitments",
  "Mantener el statu quo, la democracia, la defensa y el compromiso con la paz del Estrecho.",
  "Preserving the status quo, democracy, defence and a commitment to Strait peace.", avail="has_completed_focus = mdr_twn_X18", ai=aim(15, (1.5, GREEN)))
f("X36A", [["X32A"], ["X33A"]], 10, "focus_generic_freedom_council", [POL, STA], [stab(0.05), pp(37)],
  "Estabilidad en el Estrecho", "Stability in the Strait",
  "Dos décadas sin guerra: el statu quo sigue siendo la opción de la mayoría.", "Two decades without war: the status quo remains the majority's choice.")
f("X37A", [["X34A", "X35A"]], 10, "TAI_trifle", [POL, ECO], [stab(0.03), money(0.07)],
  "Diversificar sin romper", "Diversify Without Breaking",
  "Menos dependencia del continente sin cortar el comercio.", "Less dependence on the mainland without cutting trade.")
# Path B: independence (never taken by the AI before 2030)
f("X31B", [["X30"]], 10, "TAI_dpp", [POL], [party(P_DPP, 0.05), party(P_TSU, 0.05), pop("CHI", -25)],
  "Un país normal", "A Normal Country",
  "Taiwán se define como Estado distinto de China y pide un nombre y una constitución propios.",
  "Taiwan defines itself as a state separate from China and asks for a name and constitution of its own.",
  mutex=("X31A", "X31C"), ai=aim(5, HB))
f("X32B", [["X31B"]], 10, "focus_generic_commission", [POL], [idea("mdr_twn_new_constitution"), pp(23)],
  "Una constitución para Taiwán", "A Constitution for Taiwan",
  "Una asamblea escribe una carta que solo cubre Taiwán, Penghu, Kinmen y Matsu.",
  "An assembly writes a charter covering only Taiwan, Penghu, Kinmen and Matsu.", ai=aim(5, HB))
f("X33B", [["X31B"]], 10, "TAI_fruits", [POL, STA], [stab(-0.02), pop("CHI", -25), pp(19)],
  "Rectificar los nombres", "Name Rectification",
  "Correos, petróleo y embajadas pasan a llamarse «Taiwán»; las cartas de China se retiran.",
  "Post, oil and offices are renamed «Taiwan»; China-named charters are withdrawn.", ai=aim(5, HB))
f("X34B", [["X32B", "X33B"]], 10, "focus_generic_election", [POL], [flag("mdr_twn_independence_referendum"), party(P_DPP, 0.05)],
  "Referendo de independencia", "Independence Referendum",
  "Los votantes deciden entre mantener la República de China o fundar la República de Taiwán.",
  "Voters choose between keeping the Republic of China and founding the Republic of Taiwan.", ai=aim(5, HB))
f("X35B", [["X31B"]], 10, "mobilization_plan", [MIL, STA], [man(23000), ws(0.07), exp(20)],
  "Defensa de la nueva república", "Defending the New Republic",
  "Reservistas, defensa civil y escuelas listas para el día en que Pekín conteste.",
  "Reservists, civil defence and schools ready for the day Beijing answers.", ai=aim(5, HB))
f("X36B", [["X34B"], ["X35B"]], 15, "TAI_flag_burning", [POL, DIP], ["mdr_twn_declare_independence = yes"],
  "Declarar la independencia", "Declare Independence",
  "Nace la República de Taiwán. Pekín recibe un casus belli y el mundo tiene que elegir.",
  "The Republic of Taiwan is born. Beijing gets a casus belli and the world must choose.",
  avail="date > 2002.1.1", ai=aim(3, HB))
f("X37B", [["X36B"]], 10, "align_to_united_nations", [DIP], [pop("USA", 25), pop("JAP", 25), pp(29)],
  "Reconocimiento internacional", "International Recognition",
  "Una campaña para que las democracias reconozcan la nueva república.",
  "A campaign for democracies to recognise the new republic.", ai=aim(3, HB))
# Path C: integration (never taken by the AI before 2030)
f("X31C", [["X30"]], 10, "alliance", [POL, DIP], [party(P_KMT, 0.05), pop("CHI", 25), pp(17)],
  "Convergencia con el continente", "Convergence With the Mainland",
  "Una sola nación china, dos gobiernos hoy y uno mañana: la corriente azul más cercana a Pekín.",
  "One Chinese nation, two governments today and one tomorrow: the Blue current closest to Beijing.",
  mutex=("X31A", "X31B"), ai=aim(5, HB))
f("X32C", [["X31C"]], 10, "Generic_Secret_Meeting", [POL, DIP], [idea("mdr_twn_peace_framework"), pop("CHI", 25)],
  "Acuerdo de paz con Pekín", "A Peace Accord With Beijing",
  "Pekín retira misiles de la costa a cambio de reconocimiento de la Una China.",
  "Beijing pulls missiles from the coast in exchange for recognising One China.", ai=aim(5, HB))
f("X33C", [["X31C"]], 10, "economic_community", [ECO], [idea("mdr_twn_integrated_market"), growth()],
  "Mercado común del Estrecho", "A Strait Common Market",
  "Aranceles cero, moneda de liquidación común y una cadena industrial única.",
  "Zero tariffs, a common settlement currency and a single industrial chain.", ai=aim(5, HB))
f("X34C", [["X32C"], ["X33C"]], 10, "Generic_Imperial_China_Diplomacy", [POL, DIP], [pp(37), pop("CHI", 25), stab(-0.03)],
  "Un país, dos sistemas para Taiwán", "One Country, Two Systems for Taiwan",
  "Negociar el estatuto de región administrativa especial con Pekín.",
  "Negotiate special administrative region status with Beijing.", ai=aim(3, HB))
f("X35C", [["X34C"]], 15, "CHI_chinese_republic", [POL, DIP], ["mdr_twn_cross_strait_accord = yes"],
  "El acuerdo de reunificación pacífica", "The Peaceful Reunification Accord",
  "Taiwán ofrece a Pekín un trato: autonomía especial a cambio de la unificación. Pekín decide.",
  "Taiwan offers Beijing a deal: special autonomy in exchange for unification. Beijing decides.",
  avail="country_exists = CHI NOT = { has_war_with = CHI }", ai=aim(3, HB))

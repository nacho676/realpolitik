# Sea branch: the South China Sea (West Philippine Sea), the 2016 arbitration, Scarborough, Malampaya, fisheries and the coast guard.
# MD already runs the Chinese side of the dispute from China's own tree (events china_scs.*, ideas CHI_scs_*); this branch is the
# Philippine side. State 802 is the Eastern Spratlys (Kalayaan), 943 the Macclesfield Bank / Scarborough Shoal state, 740 Palawan.
# The strait system (mdr_straits.txt) is tied in through the global flags mdr_strait_4_closed (Malacca) and mdr_strait_7_closed (Hormuz).
CLOSED_STRAIT = "OR = { has_global_flag = mdr_strait_4_closed has_global_flag = mdr_strait_7_closed }"

idea_def("sierra_madre", "navy_strengthened", {"army_defence_factor": 0.02, "stability_factor": 0.01, "political_power_gain": 0.02},
         "El Sierra Madre en Second Thomas", "The Sierra Madre at Second Thomas", "Un viejo buque varado en 1999 sostiene la reclamación sobre el arrecife.", "An old ship grounded in 1999 holds up the claim on the shoal.")
idea_def("doc_2002", "international_treaty2", {"political_power_gain": 0.02, "stability_factor": 0.01},
         "Declaración de Conducta (2002)", "Declaration on Conduct (2002)", "Un texto no vinculante entre ASEAN y China; todos prometen no ocupar más arrecifes.", "A non-binding text between ASEAN and China; all promise not to occupy more reefs.")
idea_def("malampaya", "oil_profits", {"tax_gain_multiplier_modifier": 0.03, "political_power_gain": 0.02},
         "Gas de Malampaya", "Malampaya Gas", "Un yacimiento marino en Palawan abastece un tercio de la electricidad de Luzón.", "A Palawan offshore field supplies a third of Luzon's electricity.")
idea_def("jmsu", "ties_with_china_and_usa", {"political_power_gain": 0.02, "tax_gain_multiplier_modifier": 0.01, "stability_factor": -0.01},
         "Estudio sísmico conjunto", "Joint Seismic Study", "Un pacto con China y Vietnam en 2005 que luego se juzgó inconstitucional.", "A 2005 pact with China and Vietnam later judged unconstitutional.")
idea_def("baselines_act", "international_treaty", {"political_power_gain": 0.02, "stability_factor": 0.01},
         "Ley de líneas de base archipelágicas", "Archipelagic Baselines Act", "La ley de 2009 ajusta las aguas a la Convención del Mar y reclama Kalayaan y Scarborough como régimen de islas.", "The 2009 law aligns waters with the Law of the Sea and claims Kalayaan and Scarborough as islands regimes.")
idea_def("wps_naming", "navy_dominant", {"war_support_factor": 0.03, "political_power_gain": 0.02},
         "Mar de Filipinas Occidental", "West Philippine Sea", "La Orden Administrativa 29 de 2012 le da nombre propio a las aguas del oeste.", "Administrative Order 29 of 2012 gives a name of its own to the western waters.")
idea_def("arbitral_award", "international_treaty2", {"political_power_gain": 0.05, "stability_factor": 0.03},
         "El laudo de 2016", "The 2016 Award", "El tribunal de La Haya rechazó la línea de nueve puntos de China el 12 de julio de 2016.", "The Hague tribunal rejected China's nine-dash line on 12 July 2016.")
idea_def("duterte_pivot", "ties_with_china_and_usa", {"tax_gain_multiplier_modifier": 0.03, "political_power_gain": 0.03, "army_defence_factor": -0.02},
         "El giro a Pekín", "The Pivot to Beijing", "Duterte pone el laudo en pausa a cambio de inversión que llega solo en parte.", "Duterte shelves the award in exchange for investment that arrives only in part.")
idea_def("assertive_wps", "navy_dominant", {"war_support_factor": 0.04, "political_power_gain": 0.03},
         "Transparencia asertiva", "Assertive Transparency", "El gobierno publica videos y fotos de cada incidente con los barcos chinos.", "The government publishes video and photos of every incident with Chinese ships.")
idea_def("edca", "usa_cia", {"army_defence_factor": 0.04, "political_power_gain": 0.03},
         "Acuerdo de cooperación de defensa mejorada", "Enhanced Defence Cooperation Agreement", "Bases filipinas con presencia rotatoria de tropas estadounidenses.", "Philippine bases with rotating US troop presence.")
idea_def("fisherfolk", "dutch_agriculture_idea", {"consumer_goods_factor": -0.01, "stability_factor": 0.02},
         "Apoyo a los pescadores", "Fisherfolk Support", "Barcos, hielo y créditos para pescadores de arrecifes que ahora temen salir.", "Boats, ice and credit for reef fishermen who now fear leaving port.")
idea_def("coast_guard", "navy_strengthened", {"army_defence_factor": 0.02, "political_power_gain": 0.02},
         "Guardia costera reforzada", "Strengthened Coast Guard", "Diez lanchas de 97 metros de Japón y presencia permanente en las islas.", "Ten 97-metre vessels from Japan and permanent presence in the islands.")
idea_def("maritime_militia_threat", "army_problems", {"stability_factor": -0.01, "consumer_goods_factor": 0.01},
         "Milicias marítimas de China", "Chinese Maritime Militia", "Cientos de barcos 'de pesca' rodean Pag-asa y Sabina.", "Hundreds of fishing boats surround Pag-asa and Sabina.")
idea_def("kalayaan_garrison", "volunteer_defenders", {"army_defence_factor": 0.03, "stability_factor": 0.01},
         "Guarnición de Kalayaan", "Kalayaan Garrison", "Pag-asa tiene soldados, pistas y 200 civiles.", "Pag-asa has soldiers, a runway and 200 civilians.")
idea_def("maritime_zones_act", "international_treaty", {"political_power_gain": 0.03, "stability_factor": 0.02},
         "Ley de zonas marítimas", "Maritime Zones Act", "Firmada en noviembre de 2024: define el territorio marítimo con el laudo de 2016 como base.", "Signed in November 2024: defines maritime territory with the 2016 award as its base.")
idea_def("blue_economy", "oil_profits", {"tax_gain_multiplier_modifier": 0.02, "mdr_fishing_food": 3},
         "Economía azul", "Blue Economy", "Pesca, algas, energía marina y turismo costero bajo un solo plan.", "Fishing, seaweed, marine energy and coastal tourism under one plan.")
idea_def("sealane_contingency", "tourism", {"stability_factor": 0.02, "consumer_goods_factor": -0.01},
         "Plan de rutas alternas", "Alternative Sea-Lane Plan", "Reservas de combustible y rutas por el Pacífico si se cierran Malaca u Ormuz.", "Fuel reserves and Pacific routes if Malacca or Hormuz close.")

# ---- Trunk ----
f("C1", [], "focus_PHI_thats_not_an_island", [DIP, FOR], [pp(29), idea("mdr_phi_sierra_madre")],
  "Una isla que no es una isla", "An Island That Is Not an Island",
  "El Sierra Madre, un transporte de la Segunda Guerra, quedó varado en 1999 en el arrecife Ayungin para impedir la expansión china.",
  "The Sierra Madre, a World War II transport, was grounded in 1999 on Second Thomas Shoal to stop Chinese expansion.", ai=35)
f("C2", [["C1"]], "Generic_Naval_Treaty", [DIP, FOR], [idea("mdr_phi_doc_2002"), opin("CHI", "mdr_phi_rel_15"), pp(17)],
  "La Declaración de Conducta", "The Declaration on Conduct",
  "En noviembre de 2002 ASEAN y China firman un texto para evitar incidentes: sin sanciones y sin código vinculante.",
  "In November 2002 ASEAN and China sign a text to avoid incidents: no sanctions and no binding code.", avail="date > 2002.11.1", ai=30)
f("C3", [["C2"]], "focus_generic_offshore_oil_rig", [ECO, DIP], [idea("mdr_phi_malampaya"), res(PALAWAN, "oil", 5)],
  "Gas de Malampaya", "Malampaya Gas",
  "El campo marino de Malampaya entra en producción en 2001 y alimenta tres centrales de Luzón.",
  "The Malampaya offshore field starts production in 2001 and feeds three Luzon power plants.", avail="date > 2001.10.1", ai=35)
f("C4", [["C2"]], "Generic_Secret_Meeting", [DIP, ECO], ["country_event = { id = mdr_phi.4 days = 1 }"],
  "El estudio sísmico conjunto", "The Joint Seismic Study",
  "En 2005 la petrolera estatal firma con China y Vietnam un estudio de 143.000 kilómetros cuadrados en aguas disputadas.",
  "In 2005 the state oil company signs with China and Vietnam a study of 143,000 square kilometres in disputed waters.", avail="date > 2005.3.1")
f("C5", [["C3"]], "Generic_Maritime", [NAV, ECO], [build(PALAWAN, "mdr_fishing_port"), idea("mdr_phi_fisherfolk")],
  "Pescadores de arrecifes", "Reef Fishermen",
  "Pescar en Scarborough es una tradición que Pekín empieza a prohibir.", "Fishing at Scarborough is a tradition Beijing begins to prohibit.")
f("C6", [["C4"]], "Generic_Redraw_Borders", [DIP, FOR], [idea("mdr_phi_baselines_act"), claim(SPRATLY), pp(19)],
  "Ley de líneas de base", "Baselines Act",
  "La ley de 2009 define el archipiélago y declara Kalayaan y Scarborough 'régimen de islas'. Pekín y Hanói protestan.",
  "The 2009 law defines the archipelago and declares Kalayaan and Scarborough an 'islands regime'. Beijing and Hanoi protest.", avail="date > 2009.3.1")
f("C7", [["C6"]], "focus_PHI_gunboat_diplomacy", [NAV, FOR], [nexp(10), idea("mdr_phi_wps_naming")],
  "Reed Bank y el Mar de Filipinas Occidental", "Reed Bank and the West Philippine Sea",
  "En 2011 barcos chinos expulsan a un buque de exploración en Reed Bank; Manila empieza a hablar del Mar de Filipinas Occidental.",
  "In 2011 Chinese vessels force a survey ship out of Reed Bank; Manila begins to speak of the West Philippine Sea.", avail="date > 2011.3.1")
f("C8", [["C7"]], "Generic_Barricade", [DIP, NAV], ["country_event = { id = mdr_phi.9 days = 1 }"],
  "El bloqueo de Scarborough", "The Scarborough Standoff",
  "Abril de 2012: guardacostas chinos impiden al buque Gregorio del Pilar detener pescadores en el arrecife; Pekín termina controlándolo.",
  "April 2012: Chinese coast guard prevents the Gregorio del Pilar from detaining fishermen at the shoal; Beijing ends up controlling it.", avail="date > 2012.4.1")
f("C9", [["C8"]], "focus_generic_court", [DIP, FOR], [idea("mdr_phi_arbitral_award"), pp(31), opin("USA", "mdr_phi_rel_15")],
  "Arbitraje en La Haya", "Arbitration at The Hague",
  "En enero de 2013 Manila lleva a China ante el tribunal de la Convención del Mar: un caso sin precedente.",
  "In January 2013 Manila takes China to the Law of the Sea tribunal: a case without precedent.", avail="date > 2013.1.1", ai=aim(30))
f("C10", [["C9"]], "Generic_Liberty_Calling", [DIP, FOR], [pp(41), stab(0.03), opin("USA", "mdr_phi_rel_25"), opin("CHI", "mdr_phi_rel_neg_25")],
  "El laudo del 12 de julio de 2016", "The Award of 12 July 2016",
  "El tribunal rechaza los derechos históricos de China, afirma que ninguna formación de los Spratly es isla y que China violó los derechos filipinos.",
  "The tribunal rejects China's historic rights, holds that no Spratly feature is an island and that China violated Philippine rights.", avail="date > 2016.7.12", ai=aim(40))

# ---- fork 2016: hold China to the award or park it (exclusive) ----
f("C11A", [["C10"]], "focus_PHI_beach_defense_strategy", [DIP, FOR], [idea("mdr_phi_assertive_wps"), ws(0.04), pp(29)],
  "Hacer cumplir el laudo", "Enforce the Award",
  "Manila publica cada incidente, presenta protestas diplomáticas y busca que el laudo sea la base de cualquier trato.",
  "Manila publishes every incident, files diplomatic protests and seeks to make the award the base of any deal.",
  mutex=("C11B",), ai=aim(8, (6, "date > 2022.6.30")))
f("C11B", [["C10"]], "Generic_Austria_Friend", [DIP, FOR], [idea("mdr_phi_duterte_pivot"), opin("CHI", "mdr_phi_rel_50"), money(0.17)],
  "Dejar el laudo en suspenso", "Park the Award",
  "Duterte viaja a Pekín en octubre de 2016 y 'se separa' de Estados Unidos; llegan promesas de 24.000 millones de dólares, pero casi nada se concreta.",
  "Duterte visits Beijing in October 2016 and 'separates' from the United States; promises of 24 billion dollars arrive, but little materialises.",
  mutex=("C11A",), ai=aim(30, (0.1, "date > 2022.6.30")))
f("C12A", [["C11A"]], "focus_generic_conference", [DIP, FOR], [pp(23), opin("JAP", "mdr_phi_rel_25"), opin("AST", "mdr_phi_rel_15")],
  "Declaraciones conjuntas con aliados", "Joint Statements with Allies",
  "Japón, Australia, la UE y otros 40 países respaldan el laudo.", "Japan, Australia, the EU and some 40 other countries back the award.")
f("C13A", [["C12A"]], "focus_generic_sway_navy", [NAV, FOR], [idea("mdr_phi_coast_guard"), nexp(10), opin("JAP", "mdr_phi_rel_25")],
  "Guardia costera con Japón", "Coast Guard with Japan",
  "Diez lanchas patrulleras de 97 metros financiadas por Tokio refuerzan la guardia costera.", "Ten 97-metre patrol vessels funded by Tokyo reinforce the coast guard.")
f("C14A", [["C12A"]], "Generic_Sealion", [NAV, FOR], [idea("mdr_phi_kalayaan_garrison"), exp(10)],
  "Pag-asa y las islas Kalayaan", "Pag-asa and the Kalayaan Islands",
  "Pista, muelle y soldados en la mayor isla filipina del Spratly.", "Runway, pier and soldiers on the largest Philippine island in the Spratlys.")
f("C15A", [["C13A", "C14A"]], "Generic_Maritime", [NAV, FOR], [pp(31), ws(0.03)],
  "Patrullas conjuntas", "Joint Patrols",
  "Estados Unidos, Japón y Australia navegan juntos por las aguas disputadas.", "The United States, Japan and Australia sail together through the disputed waters.", avail="date > 2023.6.1")
f("C16A", [["C15A"]], "Generic_Barricade", [DIP, NAV], [pp(37), stab(-0.02), opin("CHI", "mdr_phi_rel_neg_25")],
  "Cañones de agua y láseres", "Water Cannon and Lasers",
  "Los incidentes con guardacostas chinos se vuelven rutina en Sabina y Second Thomas entre 2023 y 2025.",
  "Incidents with Chinese coast guards become routine at Sabina and Second Thomas between 2023 and 2025.", avail="date > 2023.2.1")
f("C17A", [["C15A"]], "Generic_Naval_Treaty", [DIP, FOR], [idea("mdr_phi_maritime_zones_act"), pp(23)],
  "Ley de zonas marítimas", "Maritime Zones Act",
  "Noviembre de 2024: Marcos Jr. promulga la ley que fija las aguas filipinas según el laudo; China responde con una ley propia sobre Scarborough.",
  "November 2024: Marcos Jr. signs the law fixing Philippine waters according to the award; China answers with its own Scarborough law.", avail="date > 2024.11.1")
f("C12B", [["C11B"]], "ExpandTrade", [DIP, ECO], [opin("CHI", "mdr_phi_rel_25"), money(0.11)],
  "Inversión china anunciada", "Announced Chinese Investment",
  "Promesas de trenes, represas y puertos que llegan con retraso: los créditos son más rápidos que las obras.",
  "Promises of railways, dams and ports that arrive late: the credits are faster than the works.")
f("C13B", [["C12B"]], "Generic_Imperial_China_Diplomacy", [DIP, FOR], [pp(23), opin("CHI", "mdr_phi_rel_25")],
  "Desarrollo conjunto de petróleo y gas", "Joint Oil and Gas Development",
  "Un acuerdo marco de 2018 propone explorar Reed Bank en común; la constitución limita lo que se puede firmar.",
  "A 2018 framework proposes exploring Reed Bank jointly; the constitution limits what can be signed.", avail="date > 2018.6.1")
f("C14B", [["C12B"]], "Generic_Colonial_Army", [MIL, FOR], [exp(5), opin("CHI", "mdr_phi_rel_15"), pp(11)],
  "Armas chinas baratas", "Cheap Chinese Weapons",
  "Fusiles y lanchas chinas, donados y a crédito, llegan a las fuerzas armadas.", "Chinese rifles and boats, donated and on credit, reach the armed forces.")
f("C15B", [["C13B"]], "Generic_Public_Works", [ECO], [growth(), money(-0.06)],
  "Cooperación en pesca", "Fishing Cooperation",
  "Pescadores filipinos vuelven a Scarborough bajo supervisión china: se pesca, pero sin soberanía.",
  "Filipino fishermen return to Scarborough under Chinese supervision: fishing, but without sovereignty.")
f("C16B", [["C13B", "C14B"]], "Generic_Secret_Meeting", [DIP], [pp(19), opin("USA", "mdr_phi_rel_neg_15"), ws(-0.03)],
  "Estados Unidos, la 'separación'", "The 'Separation' from the US",
  "Duterte amenaza con cancelar el Acuerdo de Fuerzas Visitantes y retira a Filipinas de algunos ejercicios.",
  "Duterte threatens to cancel the Visiting Forces Agreement and pulls the Philippines out of some exercises.", avail="date > 2020.1.1", ai=aim(20))
f("C18", [["C16B"], ["C17A"]], "Generic_Liberty_Calling", [DIP, FOR], [pp(23), idea("mdr_phi_edca")],
  "El giro de Marcos: EDCA ampliado", "The Marcos Turn: EDCA Expanded",
  "En 2023 se aprueban cuatro nuevas bases del EDCA, tres de ellas en Luzón mirando hacia Taiwán.",
  "In 2023 four new EDCA sites are approved, three of them in Luzon facing Taiwan.", avail="date > 2023.2.1", ai=aim(40))
f("C19", [["C18"]], "Generic_Jungle_Insurgency", [DIP, FOR], [opin("TAI", "mdr_phi_rel_25"), pp(19), opin("USA", "mdr_phi_rel_15")],
  "Batanes y el Estrecho de Luzón", "Batanes and the Luzon Strait",
  "El norte extremo de Filipinas está a 190 kilómetros de Taiwán: una crisis allí arrastraría a Manila.",
  "The country's far north lies 190 kilometres from Taiwan: a crisis there would drag Manila in.", avail="date > 2023.2.1")

# ---- resources of the sea and straits ----
f("C20", [["C5"]], "Generic_Maritime", [ECO, RSC], [idea("mdr_phi_blue_economy"), build(PALAWAN, "mdr_fishing_port")],
  "Economía azul", "Blue Economy",
  "Pesca, algas, energía marina y turismo costero bajo un solo plan nacional.", "Fishing, seaweed, marine energy and coastal tourism under one national plan.")
f("C21", [["C20"]], "focus_generic_merchant_fleet", [ECO, NAV], [build(VISAYAS, "dockyard"), money(0.06)],
  "Astilleros de Subic", "Subic Shipyards",
  "Hanjin construye un astillero de 300 hectáreas en la antigua base naval; el primero de Asia fuera de Corea.",
  "Hanjin builds a 300-hectare shipyard at the former naval base: Korea's first outside Korea.", avail="date > 2006.1.1")
f("C22", [["C3"]], "focus_generic_resource_extraction", [ECO, RSC], [res(PALAWAN, "oil", 3), money(0.07)],
  "Nuevas perforaciones en Palawan", "New Drilling off Palawan",
  "Campos pequeños que sostienen la oferta cuando Malampaya declina.", "Small fields that sustain supply as Malampaya declines.", avail="date > 2010.1.1")
f("C23", [["C7"]], "generic_convoy", [ECO, DIP], [money(0.03), pp(13)],
  "Rutas marítimas seguras", "Safe Sea Lanes",
  "Un tercio del comercio mundial pasa por el Mar de China Meridional: Manila apoya el libre tránsito.", "A third of world trade passes through the South China Sea: Manila backs freedom of navigation.")
f("C24", [["C23"]], "generic_convoy", [ECO, DIP], ["if = { limit = { " + CLOSED_STRAIT + " } add_stability = 0.03 set_temp_variable = { treasury_change = 0.17 } modify_treasury_effect = yes } else = { add_ideas = mdr_phi_sealane_contingency }"],
  "Plan ante un cierre de Malaca u Ormuz", "Plan for a Malacca or Hormuz Closure",
  "Reservas de combustible y rutas por el Pacífico. Si el estrecho ya está cerrado, el plan rinde de inmediato.",
  "Fuel reserves and Pacific routes. If the strait is already closed, the plan pays off immediately.", ai=aim(8, (6, CLOSED_STRAIT)))
f("C25", [["C24"]], "focus_generic_stockpile_currency", [ECO], [money(0.05), stab(0.02)],
  "Reserva estratégica de petróleo", "Strategic Oil Reserve",
  "Una reserva de combustible para 30 días, almacenada en Batangas.", "A 30-day fuel reserve, stored in Batangas.")
f("C26", [["C14A"]], "Generic_Jungle_Ghost", [MIL, NAV], [exp(10), nexp(10)],
  "Vigilancia con drones marítimos", "Maritime Drone Surveillance",
  "Drones y radares costeros siguen a los barcos chinos en tiempo real.", "Drones and coastal radars track Chinese ships in real time.", avail="date > 2020.1.1")
f("C27", [["C17A"]], "focus_generic_conference", [DIP, FOR], [opin("VIE", "mdr_phi_rel_25"), opin("MAY", "mdr_phi_rel_15"), pp(19)],
  "Código de Conducta con ASEAN", "ASEAN Code of Conduct",
  "Manila presiona para que el código sea vinculante y reconozca el laudo; Pekín lo demora.",
  "Manila pushes for a binding code that recognises the award; Beijing delays it.", avail="date > 2023.6.1")
f("C28", [["C16A"]], "Generic_Invasion2", [DIP, MIL], [claim(943), wargoal(943), ws(0.07), pp(-37)],
  "Recuperar Scarborough por la fuerza", "Retake Scarborough by Force",
  "El gobierno decide echar a los guardacostas chinos del arrecife. Un camino que la historia no ha tomado.",
  "The government decides to expel the Chinese coast guard from the shoal. A road history has not taken.", ai=aim(3, (0, HIST)))
f("C29", [["C28"]], "Generic_Invasion", [MIL], [exp(25), man(15000)],
  "Defensa de Palawan", "Defence of Palawan",
  "Si hay guerra, Palawan y Luzón del norte serían el frente.", "In a war, Palawan and northern Luzon would be the front.")

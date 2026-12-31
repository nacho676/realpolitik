# Diplomacy branch: the United States (VFA, Iraq, EDCA), Japan, ASEAN, Australia, Korea, the EU, China's economic ties, the Gulf and Taiwan.
idea_def("vfa", "usa_cia", {"army_defence_factor": 0.03, "political_power_gain": 0.02},
         "Acuerdo de Fuerzas Visitantes", "Visiting Forces Agreement", "Ratificado en 1999: soldados de EE. UU. entrenan y pasan por Filipinas.", "Ratified in 1999: US troops train and transit through the Philippines.")
idea_def("major_non_nato_ally", "international_treaty2", {"army_defence_factor": 0.02, "political_power_gain": 0.02, "tax_gain_multiplier_modifier": 0.01},
         "Aliado principal no OTAN", "Major Non-NATO Ally", "El título de 2003 abre ventas de armas y créditos militares.", "The 2003 title opens arms sales and military credits.")
idea_def("iraq_withdrawal", "unrest_kab", {"stability_factor": -0.02, "political_power_gain": 0.02},
         "Retirada de Irak", "Iraq Withdrawal", "Un camionero secuestrado en 2004 hizo retirar a la misión filipina antes de tiempo.", "A truck driver kidnapped in 2004 made the Philippine mission leave early.")
idea_def("asean_chair", "ASEAN_Member", {"political_power_gain": 0.03, "stability_factor": 0.02},
         "Presidencia de la ASEAN", "ASEAN Chairmanship", "Manila presidió la ASEAN en 2007 y 2017.", "Manila chaired ASEAN in 2007 and 2017.")
idea_def("japan_partnership", "international_treaty", {"tax_gain_multiplier_modifier": 0.03, "political_power_gain": 0.02},
         "Asociación estratégica con Japón", "Strategic Partnership with Japan", "Ayuda, préstamos y astilleros de Tokio.", "Aid, loans and shipbuilding from Tokyo.")
idea_def("independent_foreign_policy", "ties_with_china_and_usa", {"political_power_gain": 0.04, "army_defence_factor": -0.01},
         "Política exterior independiente", "Independent Foreign Policy", "Duterte ofrece amistad a todos y alianza con ninguno.", "Duterte offers friendship to all and alliance to none.")
idea_def("gulf_workers", "migration_open_borders", {"consumer_goods_factor": 0.0, "stability_factor": 0.02, "tax_gain_multiplier_modifier": 0.02},
         "Trabajadores en el Golfo", "Workers in the Gulf", "Más de un millón de filipinos en Arabia Saudita y los Emiratos envían remesas.", "Over a million Filipinos in Saudi Arabia and the Emirates send remittances.")
idea_def("eu_gsp_plus", "European_Commission", {"tax_gain_multiplier_modifier": 0.02, "stability_factor": 0.01},
         "SGP+ de la Unión Europea", "EU GSP+", "Aranceles bajos a cambio de cumplir 27 convenios de derechos.", "Low tariffs in exchange for compliance with 27 rights conventions.")
idea_def("quad_plus", "faction_monroe_alliance", {"army_defence_factor": 0.03, "war_support_factor": 0.02},
         "Coordinación indopacífica", "Indo-Pacific Coordination", "Ejercicios con Estados Unidos, Japón y Australia en el mar de Filipinas.", "Exercises with the United States, Japan and Australia in the Philippine Sea.")

f("X1", [], "ExpandTrade", [DIP, FOR], [opin("USA", "mdr_phi_rel_25"), pp(23), idea("mdr_phi_vfa")],
  "Acuerdo de Fuerzas Visitantes", "Visiting Forces Agreement",
  "El Senado ratificó el VFA en 1999 tras la salida de las bases de Subic y Clark: Estados Unidos vuelve a ejercitarse en Filipinas.",
  "The Senate ratified the VFA in 1999 after the Subic and Clark bases closed: the United States exercises in the Philippines again.", ai=35)
f("X2", [["X1"]], "Generic_American_Soldier2", [DIP, MIL], [opin("USA", "mdr_phi_rel_25"), idea("mdr_phi_major_non_nato_ally"), exp(10)],
  "Aliado principal no OTAN", "Major Non-NATO Ally",
  "En 2003 Bush declara a Filipinas aliado principal fuera de la OTAN, con créditos y venta de armas.",
  "In 2003 Bush names the Philippines a major non-NATO ally, with credits and arms sales.", avail="date > 2003.5.1", ai=35)
f("X3", [["X1"]], "Generic_Intelligence_Gathering", [DIP, MIL], [exp(10), opin("USA", "mdr_phi_rel_15"), pp(13)],
  "Guerra contra el terror", "The War on Terror",
  "Filipinas es el 'segundo frente' del terrorismo: ayuda militar, inteligencia y drones.",
  "The Philippines is the 'second front' of terrorism: military aid, intelligence and drones.", avail="date > 2001.9.12", ai=30)
f("X4", [["X2"]], "coalition_army", [DIP, MIL], ["country_event = { id = mdr_phi.10 days = 1 }"],
  "La misión en Irak", "The Iraq Mission",
  "Filipinas envía una pequeña unidad humanitaria a Irak en 2003 y la retira cuando secuestran a Angelo de la Cruz en 2004.",
  "The Philippines sends a small humanitarian unit to Iraq in 2003 and withdraws it when Angelo de la Cruz is kidnapped in 2004.", avail="date > 2003.7.1")
f("X5", [["X1"]], "Generic_Republican_Japanese_Diplomacy", [DIP, ECO], [opin("JAP", "mdr_phi_rel_25"), idea("mdr_phi_japan_partnership")],
  "Asociación económica con Japón", "Japan Economic Partnership",
  "El JPEPA de 2006 permite enviar enfermeras y cuidadores a Japón y baja aranceles; el Senado lo ratifica en 2008.",
  "The 2006 JPEPA lets nurses and caregivers go to Japan and cuts tariffs; the Senate ratifies it in 2008.", avail="date > 2006.9.1", ai=30)
f("X6", [["X1"]], "Generic_Naval_Treaty", [DIP, FOR], [idea("mdr_phi_asean_chair"), pp(23), opin("SIN", "mdr_phi_rel_15"), opin("MAY", "mdr_phi_rel_15")],
  "Presidir la ASEAN", "Chairing ASEAN",
  "Filipinas presidió la ASEAN en 2007 y firmó la Carta; volverá en 2017 y 2026.",
  "The Philippines chaired ASEAN in 2007 and signed the Charter; it returns in 2017 and 2026.", avail="date > 2006.12.1", ai=30)
f("X7", [["X6"]], "focus_generic_conference", [DIP, FOR], [opin("VIE", "mdr_phi_rel_15"), opin("IND", "mdr_phi_rel_15"), pp(13)],
  "Centralidad de la ASEAN", "ASEAN Centrality",
  "La región mantiene a las grandes potencias a distancia con foros propios.", "The region keeps great powers at arm's length with its own forums.")
f("X8", [["X5"]], "Generic_Hammer_Star", [ECO, DIP], [build(CLUZON, "industrial_complex"), money(0.07)],
  "Zona económica de Subic y Clark", "Subic and Clark Economic Zones",
  "Las antiguas bases americanas son zonas francas con astilleros, aeropuertos y fábricas.", "The former US bases are free zones with shipyards, airports and factories.", avail="date > 2000.1.1")
f("X9", [["X1"]], "ExpandTrade", [DIP, ECO], [opin("AST", "mdr_phi_rel_25"), exp(5)],
  "Acuerdo de visitas con Australia", "Status of Visiting Forces with Australia",
  "El SOVFA de 2007 permite ejercicios australianos y entrenamiento conjunto.", "The 2007 SOVFA allows Australian exercises and joint training.", avail="date > 2007.5.1")
f("X10", [["X6"]], "Generic_Imperial_China_Diplomacy", [DIP, ECO], [opin("KOR", "mdr_phi_rel_25"), money(0.06)],
  "Corea, socio comercial", "Korea, a Trading Partner",
  "Turismo, inversión y trabajadores coreanos; la comunidad coreana es la mayor extranjera.", "Tourism, investment and Korean workers; the Korean community is the largest foreign one.")
f("X11", [["X6"]], "ExpandTrade", [DIP, ECO], [opin("CHI", "mdr_phi_rel_15"), money(0.07)],
  "Comercio con China", "Trade with China",
  "China se convierte en el principal socio comercial de Filipinas hacia 2010.", "China becomes the Philippines' main trading partner around 2010.", avail="date > 2007.1.1")
f("X12", [["X11"]], "Generic_Spy_Sabotage", [DIP, COR], [corr(6), opin("CHI", "mdr_phi_rel_15"), pp(-11)],
  "El escándalo ZTE-NBN", "The ZTE-NBN Scandal",
  "Un contrato de banda ancha de 329 millones con una empresa china huele a sobornos y termina cancelado en 2007.",
  "A 329-million broadband contract with a Chinese firm smells of bribes and is cancelled in 2007.", avail="date > 2007.9.1")
f("X13", [["X6"]], "European_Society", [DIP, ECO], [idea("mdr_phi_eu_gsp_plus"), pp(13)],
  "SGP+ europeo", "European GSP+",
  "En 2014 la UE concede preferencias comerciales a cambio de cumplir convenios internacionales.", "In 2014 the EU grants trade preferences in return for complying with international conventions.", avail="date > 2014.1.1")
f("X14", [["X1"]], "Generic_Arabia", [DIP, ECO], [idea("mdr_phi_gulf_workers"), money(0.05)],
  "Trabajadores del Golfo", "Gulf Workers",
  "Arabia Saudita, Emiratos y Kuwait emplean a más de dos millones de filipinos.", "Saudi Arabia, the UAE and Kuwait employ over two million Filipinos.", ai=30)
f("X15", [["X14"]], "Generic_Red_Cross", [DIP, STA], [stab(0.03), pp(13)],
  "Protección de trabajadores en el extranjero", "Protecting Workers Abroad",
  "Consulados con refugios y fondos de repatriación tras abusos en el Golfo.", "Consulates with shelters and repatriation funds after abuses in the Gulf.")
f("X16", [["X10"]], "Generic_Working_Women", [DIP, STA], [stab(0.02), pp(13)],
  "Casos de Corea y Taiwán", "Cases in Korea and Taiwan",
  "Una política de 'una sola China' con vínculos laborales con Taiwán.", "A 'one China' policy with labour ties to Taiwan.")

# alignment fork (exclusive); AI follows history by date
f("X20A", [["X2", "X3"]], "Generic_Liberty_Calling", [DIP, MIL], [idea("mdr_phi_quad_plus"), opin("USA", "mdr_phi_rel_25"), opin("JAP", "mdr_phi_rel_15"), opin("AST", "mdr_phi_rel_15")],
  "Alineamiento indopacífico", "Indo-Pacific Alignment",
  "Estados Unidos, Japón y Australia: ejercicios cada vez mayores y una red de acuerdos.", "The United States, Japan and Australia: ever larger exercises and a network of agreements.",
  mutex=("X20B",), avail="date > 2011.1.1", ai=aim(12, (4, "date > 2022.6.30"), (0.3, "date > 2016.6.30 date < 2022.6.30")))
f("X20B", [["X2", "X3"]], "Generic_Austria_Friend", [DIP, FOR], [idea("mdr_phi_independent_foreign_policy"), opin("CHI", "mdr_phi_rel_25"), opin("USA", "mdr_phi_rel_neg_15")],
  "Política exterior independiente", "Independent Foreign Policy",
  "Duterte pide 'independencia' de Washington y mejora el trato con Pekín y Moscú.", "Duterte asks for 'independence' from Washington and improves ties with Beijing and Moscow.",
  mutex=("X20A",), avail="date > 2011.1.1", ai=aim(8, (4, "date > 2016.6.30 date < 2022.6.30"), (0.2, "date > 2022.6.30")))
f("X21A", [["X20A"]], "Generic_Soldiers_Defense", [DIP, MIL], [exp(15), opin("USA", "mdr_phi_rel_25"), pp(19)],
  "Acuerdo de acceso recíproco con Japón", "Reciprocal Access Agreement with Japan",
  "El acuerdo de 2024 permite a tropas japonesas y filipinas entrenar en el territorio del otro.", "The 2024 agreement lets Japanese and Philippine troops train on each other's soil.", avail="date > 2023.1.1")
f("X22A", [["X20A"]], "Generic_Secret_Meeting", [DIP, MIL], [pp(23), opin("KOR", "mdr_phi_rel_15"), opin("TAI", "mdr_phi_rel_15")],
  "Red de acuerdos de visita", "Network of Visiting-Forces Agreements",
  "Nuevos pactos con Nueva Zelanda, Francia, Canadá y otros socios.", "New pacts with New Zealand, France, Canada and other partners.", avail="date > 2023.1.1")
f("X21B", [["X20B"]], "Generic_Imperial_China_Diplomacy", [DIP], [opin("SOV", "mdr_phi_rel_25"), pp(13)],
  "Acercamiento a Rusia", "Closer to Russia",
  "Duterte visita Moscú en 2017 y compra algunos helicópteros rusos; el Congreso objeta.", "Duterte visits Moscow in 2017 and buys some Russian helicopters; Congress objects.", avail="date > 2017.1.1")
f("X22B", [["X20B"]], "Generic_Colonial_Army", [DIP, MIL], [opin("CHI", "mdr_phi_rel_15"), opin("USA", "mdr_phi_rel_neg_15"), ws(-0.02)],
  "Cancelar el VFA", "Cancelling the VFA",
  "En febrero de 2020 se notifica la terminación del VFA; luego queda suspendida y finalmente revertida.", "In February 2020 termination of the VFA is notified; it is then suspended and finally reversed.", avail="date > 2020.2.1", ai=aim(10))
f("X23", [["X21A"], ["X22B"]], "focus_generic_conference", [DIP], [pp(23)],
  "El equilibrio filipino", "A Balanced Foreign Policy",
  "Sea cual sea el rumbo, Manila busca no quedar sola frente a Pekín.", "Whatever the course, Manila seeks not to be left alone before Beijing.")
f("X24", [["X20A"]], "Generic_Intelligence_Gathering", [DIP, MIL], [opin("TAI", "mdr_phi_rel_25"), pp(19)],
  "La crisis de Taiwán", "The Taiwan Crisis",
  "Una guerra por Taiwán arrastraría a Manila por geografía, aliados y 150.000 trabajadores en la isla.", "A war over Taiwan would pull in Manila through geography, allies and 150,000 workers on the island.", avail="date > 2023.1.1")
f("X25", [["X23"]], "Generic_Public_Works", [DIP, ECO], [growth(), money(0.07)],
  "RCEP", "RCEP",
  "Filipinas ratifica el Acuerdo Regional Integral en 2023 y se une al mayor bloque comercial.", "The Philippines ratifies the Regional Comprehensive Economic Partnership in 2023 and joins the biggest trade bloc.", avail="date > 2023.1.1")
f("X26", [["X6"]], "focus_generic_democratic_asia", [DIP, STA], [pp(17), stab(0.02)],
  "Conferencia de Mujeres y Niños", "Women's and Children's Forum",
  "Un foro regional contra la trata y el trabajo infantil.", "A regional forum against trafficking and child labour.")
f("X27", [["X5"]], "economic_tech", [ECO, DIP], [money(0.06), res(NMIN, "aluminium", 2)],
  "Níquel y bauxita para Japón", "Nickel and Bauxite for Japan",
  "Filipinas vende níquel (el mayor productor de mineral) y compra tecnología de procesado.", "The Philippines sells nickel (top ore producer) and buys processing technology.")
f("X28", [["X20B"]], "Generic_Imperial_China_Diplomacy", [DIP, ECO], [opin("CHI", "mdr_phi_rel_25"), money(0.09)],
  "Préstamos chinos para Build, Build", "Chinese Loans for Build, Build",
  "Ferrocarriles y puentes con crédito de Pekín, a ritmo más lento que el prometido.", "Railways and bridges with Beijing credit, at a slower pace than promised.", avail="date > 2017.1.1")

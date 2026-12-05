# Reinforcement: extra historical focuses for every branch (second pass).

idea_def("mdr_twn_four_wants", "freedom", {"war_support_factor": 0.03, "political_power_gain": 0.03, "trade_opinion_factor": -0.02},
         "Cuatro quieres y uno sin", "Four Wants, One Without", "Independencia, nombre, constitución y desarrollo: sin ideologías de izquierda ni derecha.", "Independence, name, constitution and development: with no left-right ideology.")
idea_def("mdr_twn_ma_xi", "democracy", {"political_power_gain": 0.03, "trade_opinion_factor": 0.04},
         "Reunión Ma–Xi", "Ma–Xi Meeting", "Un expresidente de Taiwán viaja a Pekín y se reúne con Xi (2024).", "A former Taiwan president goes to Beijing and meets Xi (2024).")
idea_def("mdr_twn_nasams", "cold_war", {"army_defence_factor": 0.03, "air_defence_factor": 0.03},
         "NASAMS y PAC-3 MSE", "NASAMS and PAC-3 MSE", "Defensa por capas contra misiles y aviones.", "Layered defence against missiles and aircraft.")
idea_def("mdr_twn_ammo_stocks", "war_support_boost", {"army_defence_factor": 0.02, "land_reinforce_rate": 0.02, "stability_factor": 0.01},
         "Reservas de municiones", "Ammunition Stocks", "Fábricas propias y existencias para meses de combate.", "Home factories and stocks for months of fighting.")
idea_def("mdr_twn_jet_training", "air_research", {"experience_gain_air_factor": 0.04},
         "Pilotos formados en Arizona", "Pilots Trained in Arizona", "Los pilotos de F-16V se entrenan en Luke AFB.", "F-16V pilots train at Luke AFB.")
idea_def("mdr_twn_ai_servers", "digitalize_idea", {"research_speed_factor": 0.03, "production_factory_efficiency_gain_factor": 0.02},
         "Servidores de IA", "AI Servers", "Taiwán fabrica más del 90% de los servidores de IA del mundo.", "Taiwan makes over 90% of the world's AI servers.")
idea_def("mdr_twn_food_security", "farmers", {"stability_factor": 0.02, "consumer_goods_factor": 0.01},
         "Seguridad alimentaria", "Food Security", "Con 31% de autosuficiencia calórica, se refuerzan reservas y producción local.", "With 31% caloric self-sufficiency, reserves and local production are strengthened.")
idea_def("mdr_twn_net_zero", "energy_efficiency", {"stability_factor": 0.01, "political_power_gain": 0.02, "consumer_goods_factor": 0.01},
         "Cero emisiones netas 2050", "Net Zero 2050", "La ley de cambio climático de 2023 fija el rumbo.", "The 2023 climate law sets the course.")
idea_def("mdr_twn_hualien_quake", "fire", {"stability_factor": -0.02, "production_speed_buildings_factor": -0.03},
         "Terremoto de Hualien", "Hualien Earthquake", "El sismo de 7,4 de abril de 2024 mata a 18 y daña las fábricas de chips solo unas horas.", "The 7.4 quake of April 2024 kills 18 and halts chip fabs only for hours.")
idea_def("mdr_twn_omicron", "health_01", {"stability_factor": -0.02, "consumer_goods_factor": 0.01},
         "Ola de Ómicron", "Omicron Wave", "La reapertura de 2022 trae millones de casos pero pocos muertos.", "The 2022 reopening brings millions of cases but few deaths.")
idea_def("mdr_twn_hanji", "national_unity", {"stability_factor": 0.02, "political_power_gain": 0.01},
         "Patrimonio cultural", "Cultural Heritage", "El Museo del Palacio Nacional y sus sedes del sur guardan tesoros imperiales.", "The National Palace Museum and its southern branch keep imperial treasures.")

# ---- politics ----
f("P40", [["P4"]], 10, "Generic_Ripping_Papers", [POL, COR], [corr_down(), pp(17)],
  "Ley de donaciones políticas", "Political Donations Act",
  "Desde 2004 se limitan y publican las donaciones a campañas.", "From 2004 campaign donations are capped and published.", avail="date > 2004.3.1", ai=18)
f("P41", [["P37"]], 10, "focus_generic_election", [POL], [stab(0.02), party(P_PFP, 0.03)],
  "Votar a los 18", "Voting at 18",
  "La reforma constitucional para bajar la edad de voto se debate desde 2020 y se rechaza en 2022.", "The amendment to lower the voting age is debated from 2020 and fails in 2022.", avail="date > 2020.1.1", ai=15)
f("P42", [["P31"]], 10, "Generic_Barricade", [POL, STA], [stab(0.02), pp(23)],
  "Bluebirds y el Yuan Legislativo", "Bluebirds and the Legislative Yuan",
  "En 2024 los ciudadanos rodean el legislativo contra las leyes de ampliación de poderes.", "In 2024 citizens surround the legislature against the power-expansion bills.", avail="date > 2024.5.20", ai=18)
f("P43", [["P18"]], 10, "TAI_kmt", [POL], [party(P_KMT, 0.03), stab(0.02)],
  "Un Kuomintang renovado", "A Renewed Kuomintang",
  "Después de 2016 el partido elige jefes jóvenes y discute cuánto acercarse a Pekín.", "After 2016 the party chooses younger chiefs and debates how close to get to Beijing.", avail="date > 2016.1.1", ai=18)
f("P44", [["P27"]], 10, "TAI_dpp", [POL], [party(P_DPP, 0.03), pp(19)],
  "El DPP de Lai", "Lai's DPP",
  "Lai Ching-te, vicepresidente de Tsai, hereda un partido con la independencia en el programa pero no en la acción.", "Lai Ching-te, Tsai's vice-president, inherits a party with independence in the platform but not in action.", avail="date > 2023.1.1", ai=18)
# ---- strait ----
f("X29", [["X10"]], 10, "Generic_Secret_Meeting", [DIP], [pp(17), pop("CHI", 15)],
  "Foro Taipéi–Shanghái", "The Taipei–Shanghai Forum",
  "Las dos ciudades hablan de transporte, medio ambiente y cultura desde 2010.", "The two cities discuss transport, the environment and culture since 2010.", avail="date > 2010.1.1", ai=18)
f("X38", [["X6"]], 10, "TAI_flag_burning", [POL, DIP], [idea("mdr_twn_four_wants"), party(P_DPP, 0.03)],
  "Cuatro quieres y uno sin", "Four Wants and One Without",
  "En marzo de 2007 Chen dice que Taiwán quiere independencia, un nombre, una constitución y desarrollo.", "In March 2007 Chen says Taiwan wants independence, a name, a constitution and development.", avail="date > 2007.3.1", ai=aim(15, (2, GREEN), (0.3, BLUE)))
f("X39", [["X20"]], 10, "Generic_Imperial_China_Diplomacy", [POL, DIP], [idea("mdr_twn_ma_xi"), pop("CHI", 15), party(P_KMT, 0.03)],
  "Ma Ying-jeou visita a Xi", "Ma Ying-jeou Visits Xi",
  "En marzo de 2023 viaja a China, y en abril de 2024 se reúne con Xi Jinping en Pekín.", "In March 2023 he travels to China, and in April 2024 meets Xi Jinping in Beijing.", avail="date > 2023.3.1", ai=15)
f("X40", [["X24"]], 10, "alliance_USA_CHI", [DIP, POL], [pop("USA", 25), pp(23)],
  "Los tránsitos de Lai y de Tsai", "The Tsai and Lai Transits",
  "Las escalas en Nueva York, California y Hawái sirven para ver a legisladores y a empresarios.", "Stopovers in New York, California and Hawaii serve to meet legislators and businessmen.", avail="date > 2023.4.1", ai=18)
f("X41", [["X25"]], 10, "TAI_forces", [POL, STA], [pp(23), ws(0.03), flag("mdr_twn_lai_inaugural")],
  "El discurso de Lai", "Lai's Inaugural Speech",
  "El 20 de mayo de 2024: la República de China y la República Popular no se subordinan una a la otra.", "On 20 May 2024: the Republic of China and the People's Republic are not subordinate to each other.", avail="date > 2024.5.20", ai=aim(20, (1.4, GREEN)))
f("X42", [["X18"]], 10, "diplomacy", [POL, DIP], [pp(19), pop("USA", 15)],
  "Los Seis Aseguramientos", "The Six Assurances",
  "Washington no fijará fecha para dejar de vender armas ni consultará a Pekín: una promesa de 1982 que se repite.", "Washington will set no date to end arms sales nor consult Beijing: a 1982 promise repeated.", avail="date > 2017.1.1", ai=18)
# ---- defence ----
f("D27", [["D13"]], 10, "air_defense", [MIL], [idea("mdr_twn_nasams"), exp(15)],
  "NASAMS y PAC-3 MSE", "NASAMS and PAC-3 MSE",
  "En 2024 se aprueba un sistema de defensa de capas por 2.000 millones y otro de 1.000.", "In 2024 a layered defence system is approved for 2 billion and another for 1 billion.", avail="date > 2024.10.1", ai=22)
f("D28", [["D9"]], 10, "Generic_Pilots", [MIL, AIR], [idea("mdr_twn_jet_training"), aexp(15)],
  "Pilotos en Luke AFB", "Pilots at Luke AFB",
  "Los pilotos taiwaneses de F-16V se entrenan en Arizona desde 1997.", "Taiwanese F-16V pilots train in Arizona since 1997.", ai=22)
f("D29", [["D12"]], 10, "Generic_Support_Equipment", [MIL, EXP], [idea("mdr_twn_ammo_stocks"), exp(10)],
  "Municiones y piezas de repuesto", "Ammunition and Spares",
  "Se construyen fábricas y depósitos para meses de combate, como pide Washington.", "Factories and depots are built for months of combat, as Washington asks.", avail="date > 2022.3.1", ai=22)
f("D30", [["D16"]], 10, "Generic_Naval_Treaty", [DIP, MIL], [pp(19), ws(0.02)],
  "Tránsitos del Estrecho", "Taiwan Strait Transits",
  "Barcos de EE. UU., Reino Unido, Canadá, Australia y Francia cruzan el Estrecho con regularidad.", "Ships of the US, UK, Canada, Australia and France cross the Strait regularly.", avail="date > 2018.7.1", ai=20)
f("D31", [["D4"]], 10, "Generic_Intelligence_Gathering", [MIL, INT], [exp(10), pp(11)],
  "Radares de Leshan", "The Leshan Radar",
  "Un radar de 5.000 km para vigilar el Pacífico y alertar a Washington y Tokio.", "A 5,000 km radar to watch the Pacific and alert Washington and Tokyo.", avail="date > 2013.1.1", ai=20)
# ---- armed forces ----
f("M36", [["M10"]], 10, "guided_missile", [MIL], [tech("CAT_cruise_missiles", 0.15), exp(10)],
  "Hsiung Feng II", "Hsiung Feng II",
  "Un misil antibuque subsónico, base de toda la familia posterior.", "A subsonic anti-ship missile, the base of the whole later family.", ai=20)
f("M37", [["M19"]], 10, "Generic_Refit_Tanks", [MIL, ARM], [exp(10), tech("CAT_armor", 0.15)],
  "Modernización del CM-11", "CM-11 Upgrade",
  "Los tanques de los años 90 reciben blindaje reactivo y mejor fuego.", "The 1990s tanks receive reactive armour and better fire control.", ai=20)
f("M38", [["M25"]], 10, "Generic_Soldier_Aiming", [MIL, MLAW], [exp(15), stab(0.01)],
  "Combate urbano y de montaña", "Urban and Mountain Combat",
  "Entrenamiento en ciudades densas, montañas y túneles.", "Training in dense cities, mountains and tunnels.", ai=22)
f("M39", [["M23"]], 10, "construct_factory", [MIL, IND], [build(TXG, "arms_factory"), build(TNN, "arms_factory")],
  "Fábricas de municiones", "Ammunition Factories",
  "Nuevas líneas para proyectiles, misiles y drones fuera de la costa oeste.", "New lines for shells, missiles and drones away from the west coast.", avail="date > 2023.1.1", ai=22)
f("M40", [["M35"]], 10, "Generic_Female_Commander", [MIL], [man(15000), stab(0.02)],
  "Defensa civil voluntaria", "Voluntary Civil Defence",
  "Grupos de voluntarios, bomberos y ONG se vuelven parte de la defensa.", "Voluntary groups, firefighters and NGOs become part of the defence.", ai=18)
# ---- diplomacy ----
f("R32", [["R10"]], 10, "focus_generic_south_america", [DIP], [pop("PAR", 25), pp(17)],
  "Paraguay y Guatemala", "Paraguay and Guatemala",
  "Los dos aliados más grandes reciben presidentes, inversión y apoyo en la ONU.", "The two biggest allies receive presidents, investment and UN support.", avail="date > 2018.1.1", ai=20)
f("R33", [["R26"]], 10, "Generic_Outside_Aid", [DIP], [pop("BLZ", 25), money(-0.05)],
  "Belice, Eswatini y la Santa Sede", "Belize, Eswatini and the Holy See",
  "El último apoyo de Europa, África y el Caribe se cuida con mucho esfuerzo.", "The last support in Europe, Africa and the Caribbean is carefully tended.", ai=18)
f("R34", [["R25"]], 10, "United_States_of_Europe", [DIP], [pp(19), pop("CZE", 15)],
  "Declaraciones del G7", "G7 Statements",
  "Desde 2021, los comunicados del G7 mencionan la «paz y estabilidad» del Estrecho.", "From 2021 G7 communiqués mention the «peace and stability» of the Strait.", avail="date > 2021.4.1", ai=18)
f("R35", [["R11"]], 10, "TAI_new_vietnam", [DIP, ECO], [pp(11), money(0.05)],
  "Indonesia, Tailandia y Malasia", "Indonesia, Thailand and Malaysia",
  "Los países del sudeste asiático acogen fábricas y reciben estudiantes taiwaneses.", "Southeast Asian countries host factories and receive Taiwanese students.", ai=18)
# ---- chips ----
f("C36", [["C11"]], 10, "TAI_umc", [IND, RES], [idea("mdr_twn_ai_servers"), tech("CAT_artificial_intelligence", 0.15)],
  "Servidores para la IA", "Servers for AI",
  "Quanta, Wistron y Foxconn arman casi todos los servidores de IA del mundo.", "Quanta, Wistron and Foxconn assemble nearly all AI servers in the world.", avail="date > 2023.1.1", ai=25)
f("C37", [["C11"]], 10, "TAI_videocards", [IND, RES], [tech("CAT_microchips", 0.15), money(0.07)],
  "2 nanómetros", "2 Nanometres",
  "Producción en masa de chips de 2 nm a partir de 2025.", "Mass production of 2 nm chips from 2025.", avail="date > 2025.1.1", ai=22)
f("C38", [["C16"]], 10, "TAI_auo", [IND, DIP], [pop("USA", 15), money(0.05)],
  "Cláusula de «una generación atrás»", "The «One Generation Behind» Rule",
  "Taipéi exige que las fábricas en el extranjero estén una generación atrás de las propias.", "Taipei requires overseas fabs to stay one generation behind the home ones.", avail="date > 2023.1.1", ai=20)
f("C39", [["C21"]], 10, "TAI_yageo", [IND], [tech("CAT_robotics", 0.15), growth()],
  "Chips de potencia y automotrices", "Power and Automotive Chips",
  "Nuevas líneas para autos eléctricos y cargadores, más allá de los móviles.", "New lines for electric cars and chargers, beyond phones.", ai=20)
# ---- economy ----
f("E32", [["E13"]], 10, "agriculture", [ECO, RSC], [idea("mdr_twn_food_security"), "add_resource = { type = wheat amount = 4 state = 1157 }"],
  "Seguridad alimentaria", "Food Security",
  "Con solo 31% de autosuficiencia calórica, se apoyan el arroz y las reservas.", "With only 31% caloric self-sufficiency, rice and stockpiles are supported.", avail="date > 2021.1.1", ai=22)
f("E33", [["E28"]], 10, "focus_generic_arms_trade", [ECO, DIP], [pop("USA", 15), money(0.07)],
  "Excepción para los chips", "Exemption for Chips",
  "Taipéi negocia que los semiconductores queden fuera de los aranceles a cambio de más fábricas en EE. UU.", "Taipei negotiates for semiconductors to be outside tariffs in exchange for more US fabs.", avail="date > 2025.6.1", ai=20)
f("E34", [["E20"]], 10, "Generic_Corporatism", [ECO], [growth(), stab(0.01)],
  "Impuesto a la riqueza y vivienda", "Wealth and Housing Tax",
  "Contra la burbuja inmobiliaria: impuesto a la especulación en 2011 y 2016.", "Against the housing bubble: a speculation tax in 2011 and 2016.", avail="date > 2011.6.1", ai=18)
f("E35", [["E31"]], 10, "economic_community", [ECO], [growth(), money(0.07)],
  "Economía de alto valor", "A High-Value Economy",
  "Menos horas de fábrica, más diseño, software y servicios.", "Fewer factory hours, more design, software and services.", ai=20)
# ---- society ----
f("S39", [["S4"]], 10, "Generic_Red_Cross", [STA], [tidea("mdr_twn_omicron", 365), stab(-0.01)],
  "La reapertura de 2022", "The 2022 Reopening",
  "Taiwán pasa de casi cero casos a millones con Ómicron, con pocos muertos gracias a las vacunas.", "Taiwan goes from nearly zero cases to millions with Omicron, with few deaths thanks to vaccines.", avail="date > 2022.4.1", ai=25)
f("S40", [["S18"]], 10, "focus_generic_electrification", [STA, ENV], [idea("mdr_twn_net_zero"), stab(0.01)],
  "Cero emisiones netas 2050", "Net Zero 2050",
  "La ley de 2023 fija recortes y un precio al carbono desde 2025.", "The 2023 law sets cuts and a price on carbon from 2025.", avail="date > 2022.3.1", ai=aim(22, (1.4, GREEN)))
f("S41", [["S7"]], 10, "Generic_Underground_Factories", [STA, INT], [tidea("mdr_twn_hualien_quake", 365), pp(11)],
  "El terremoto de Hualien", "The Hualien Earthquake",
  "El 3 de abril de 2024, un sismo de 7,4 deja 18 muertos; las fábricas vuelven en horas.", "On 3 April 2024 a 7.4 quake leaves 18 dead; fabs are back within hours.", avail="date > 2024.4.1", ai=25)
f("S42", [["S32"]], 10, "Generic_Working_Women", [STA, ECO], [man(7000), stab(0.01)],
  "Cuidadores migrantes", "Migrant Carers",
  "Más de 200.000 cuidadoras de Indonesia, Filipinas y Vietnam sostienen a los mayores.", "Over 200,000 carers from Indonesia, the Philippines and Vietnam support the elderly.", ai=20)
# ---- identity ----
f("I25", [["I12"]], 10, "Generic_Public_Works", [STA, DIP], [pp(11), stab(0.01)],
  "El referendo del nombre olímpico", "The Olympic Name Referendum",
  "En noviembre de 2018 los votantes rechazan competir como «Taiwán»; Pekín cancela unos juegos juveniles.", "In November 2018 voters reject competing as «Taiwan»; Beijing cancels a youth games.", avail="date > 2018.11.1", ai=15)
f("I26", [["I8"]], 10, "free_higher_education", [STA, RES], [idea("mdr_twn_hanji"), stab(0.01)],
  "Museo del Palacio Nacional", "The National Palace Museum",
  "Los tesoros de Pekín llegados en 1949 se exhiben también en el sur desde 2015.", "The treasures brought from Beijing in 1949 are also shown in the south since 2015.", avail="date > 2015.12.1", ai=15)

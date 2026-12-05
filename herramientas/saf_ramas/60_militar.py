# South Africa, armed forces branch (M): SANDF integration, the arms deal, Gripen, corvettes and submarines, Denel, border deployments,
# the dismantled nuclear arsenal and the NPT (the rearmament path is ahistorical: an AI cannot take it before 2030).
# Runs inside make_sudafrica.py.

# ---- spirits ----
idea_def("mdr_saf_sandf_integration", "army_planning", {"army_org_factor": 0.02, "stability_factor": 0.02, "experience_gain_army_factor": -0.05},
         "Integración de la SANDF", "SANDF Integration", "Ex guerrilleros de MK y APLA y soldados del viejo régimen en un solo ejército.", "Former MK and APLA guerrillas and soldiers of the old regime in a single army.")
idea_def("mdr_saf_defence_review", "army_good_officer", {"army_morale_factor": 0.03, "max_command_power": 5},
         "Libro blanco de defensa", "Defence White Paper", "Un ejército pequeño, democrático y de propósito defensivo.", "A small, democratic army with a defensive purpose.")
idea_def("mdr_saf_arms_deal", "corrupt_mil", {"stability_factor": -0.02, "political_power_gain": 0.02, "war_support_factor": 0.02},
         "El paquete de armamentos", "The Strategic Defence Package", "Un contrato de 30.000 millones de rands rodeado de sobornos.", "A 30 billion rand contract wrapped in bribes.")
idea_def("mdr_saf_gripen", "air_power_projection_spirit", {"army_morale_factor": 0.02, "experience_gain_air_factor": 0.05},
         "Cazas Gripen", "Gripen Fighters", "Veintiséis aviones suecos que vuelan pocas horas por falta de presupuesto.", "Twenty-six Swedish jets that fly few hours for lack of budget.")
idea_def("mdr_saf_valour_subs", "close_combat_navy_spirit", {"naval_hit_chance": 0.03, "army_morale_factor": 0.01},
         "Corbetas y submarinos", "Corvettes and Submarines", "Cuatro corbetas Valour y tres submarinos Heroine, con poco mantenimiento.", "Four Valour corvettes and three Heroine submarines, lightly maintained.")
idea_def("mdr_saf_equipment_decline", "army_problems", {"army_org_factor": -0.04, "army_morale_factor": -0.03},
         "Equipo envejecido", "Ageing Equipment", "Más de la mitad de los vehículos y aviones no funciona.", "More than half of the vehicles and aircraft are not serviceable.")
idea_def("mdr_saf_denel_decay", "army_corruption", {"war_support_factor": -0.02, "political_power_gain": -0.02},
         "Decadencia de Denel", "Denel's Decay", "Sin pagos y con jefes cuestionados, la empresa de armas pierde ingenieros.", "With unpaid wages and questioned bosses, the arms company loses engineers.")
idea_def("mdr_saf_denel_revival", "defense_industry", {"army_org_factor": 0.02, "research_speed_factor": 0.03},
         "Renacimiento de Denel", "Denel's Revival", "Contratos del Estado, socios extranjeros y un plan de reestructuración.", "State contracts, foreign partners and a restructuring plan.")
idea_def("mdr_saf_border_deploy", "ces_border_reform", {"conscription_factor": 0.01, "stability_factor": 0.01},
         "Operación Corona", "Operation Corona", "Quince compañías en las fronteras del norte y del este.", "Fifteen companies on the northern and eastern borders.")
idea_def("mdr_saf_cyber_command", "air_research", {"research_speed_factor": 0.02, "stability_factor": 0.01},
         "Ciberdefensa", "Cyber Defence", "Una política nacional de ciberseguridad desde 2012.", "A national cybersecurity policy since 2012.")
idea_def("mdr_saf_badger", "army_tank_good", {"army_org_factor": 0.03, "army_morale_factor": 0.01},
         "Vehículo de infantería Badger", "Badger Infantry Vehicle", "El proyecto Hoefyster reemplaza a los Ratel de los años setenta.", "Project Hoefyster replaces the Ratels of the 1970s.")
idea_def("mdr_saf_expeditionary", "coalition_army", {"experience_gain_army_factor": 0.05, "army_org_factor": 0.02, "conscription_factor": -0.01},
         "Fuerza expedicionaria africana", "African Expeditionary Force", "Brigadas listas para misiones de paz y de intervención.", "Brigades ready for peace and intervention missions.")
idea_def("mdr_saf_territorial_defence", "army_good_officer", {"army_morale_factor": 0.03, "conscription_factor": 0.02},
         "Defensa territorial", "Territorial Defence", "Un ejército pensado para proteger las fronteras y las ciudades.", "An army meant to protect the borders and cities.")
idea_def("mdr_saf_reserve_force", "army_cons", {"conscription_factor": 0.02, "army_org_factor": -0.01},
         "Fuerza de reserva", "Reserve Force", "Unos 15.000 reservistas de formación irregular.", "Some 15,000 reservists of uneven training.")
idea_def("mdr_saf_npt_pride", "antinuclear", {"stability_factor": 0.02, "political_power_gain": 0.03},
         "El país que renunció a la bomba", "The Country That Gave Up the Bomb", "En 1991 desmanteló seis artefactos y firmó el Tratado de No Proliferación.", "In 1991 it dismantled six devices and signed the Non-Proliferation Treaty.")
idea_def("mdr_saf_nuclear_ambition", "nuclear_power_def", {"war_support_factor": 0.06, "political_power_gain": 0.03, "stability_factor": -0.03},
         "Ambición nuclear", "Nuclear Ambition", "El programa de Advena y Pelindaba vuelve a buscar la bomba.", "The Advena and Pelindaba programme seeks the bomb again.")
idea_def("mdr_saf_armscor_reform", "defense_industry", {"army_org_factor": 0.02, "stability_factor": 0.01},
         "Armscor reformado", "Reformed Armscor", "Una agencia de compras que paga a tiempo.", "A procurement agency that pays on time.")

# ---- trunk ----
f("M1", [], 5, "SAF_sandf", [MIL], [idea("mdr_saf_sandf_integration"), exp(10)],
  "La integración de la SANDF", "SANDF Integration",
  "En 1994 siete ejércitos se fundieron en uno solo; en 2000 el proceso todavía deja muchas plazas sin cubrir.",
  "In 1994 seven armies were merged into one; in 2000 the process still leaves many posts unfilled.", ai=40)
f("M2", [["M1"]], 10, "chiefs_of_staff_committee", [MIL], [idea("mdr_saf_defence_review"), pp(23)],
  "El libro blanco de defensa", "The Defence White Paper",
  "La Revisión de Defensa de 1998 pide una fuerza pequeña, sin ambiciones ofensivas.",
  "The 1998 Defence Review calls for a small force with no offensive ambitions.", ai=35)
f("M3", [["M2"]], 10, "Generic_Command_Power", [MIL, COR], [idea("mdr_saf_arms_deal"), money(-0.43), corr_up()],
  "El paquete estratégico de armamentos", "The Strategic Defence Package",
  "El contrato de 1999 incluye aviones, corbetas y submarinos con comisiones que años después investigan los fiscales.",
  "The 1999 contract covers jets, corvettes and submarines with commissions prosecutors investigate years later.", ai=35)
f("M4", [["M3"]], 10, "Portuguese_Air_Force", [MIL, AIR], [idea("mdr_saf_gripen"), build(GAU, "air_base")],
  "Los cazas Gripen y los Hawk", "Gripen and Hawk Jets",
  "Entre 2005 y 2008 llegan 26 Gripen y 24 Hawk a la Fuerza Aérea sudafricana.",
  "Between 2005 and 2008 26 Gripens and 24 Hawks reach the South African Air Force.", avail="date > 2005.1.1", ai=35)
f("M5", [["M3"]], 10, "Generic_Maritime", [MIL, NAV], [idea("mdr_saf_valour_subs"), build(WCA, "naval_base")],
  "Corbetas Valour y submarinos", "Valour Corvettes and Submarines",
  "Desde 2006 cuatro corbetas alemanas y tres submarinos 209 llegan a Simon's Town.",
  "From 2006 four German corvettes and three Type 209 submarines arrive at Simon's Town.", avail="date > 2005.12.1", ai=35)
f("M6", [["M3"]], 10, "Generic_Transport_Helicopter", [MIL, AIR], [exp(10), build(GAU, "air_base")],
  "Helicópteros y transporte", "Helicopters and Transport",
  "Los A109, los Oryx y los transportes C-130 sostienen las misiones de paz.",
  "A109s, Oryx and C-130 transports sustain the peacekeeping missions.", ai=30)
f("M7", [["M3"]], 10, "Generic_Infantry_Training", [MIL], [exp(15), man(21000)],
  "Entrenamiento de las tropas", "Training the Troops",
  "Cursos de oficiales y suboficiales con apoyo británico y estadounidense.",
  "Officer and sergeant courses with British and American support.", ai=30)

# ---- Denel and industry ----
f("M10", [["M3"]], 10, "construct_factory", [MIL, IND], [build(GAU, "arms_factory"), build(WCA, "arms_factory")],
  "Denel y la industria de defensa", "Denel and the Defence Industry",
  "Denel fabrica artillería G5 y G6, misiles Umkhonto y A-Darter y blindados Rooikat.",
  "Denel makes G5 and G6 artillery, Umkhonto and A-Darter missiles and Rooikat armoured cars.", ai=35)
f("M11", [["M10"]], 10, "Generic_Transport_Aircraft", [MIL, AIR], [money(-0.21), idea("mdr_saf_equipment_decline")],
  "La cancelación del A400M", "The A400M Cancellation",
  "En 2009 Pretoria deja el programa de transporte europeo con 1.400 millones de dólares pagados.",
  "In 2009 Pretoria leaves the European transport programme with 1.4 billion dollars paid.", avail="date > 2009.11.1", ai=35)
f("M12", [["M11"]], 10, "Generic_Redraw_Borders", [MIL, COR], [idea("mdr_saf_denel_decay"), corr_up()],
  "La caída de Denel", "Denel's Fall",
  "Entre 2012 y 2020 la empresa deja de pagar salarios y su directorio es investigado por captura del Estado.",
  "Between 2012 and 2020 the company stops paying wages and its board is investigated for state capture.", avail="date > 2018.1.1", ai=35)
f("M13", [["M12"]], 10, "army_military_industryy", [MIL, IND], [rmidea("mdr_saf_denel_decay"), idea("mdr_saf_denel_revival"), money(-0.29)],
  "Denel resurge", "Denel Revives",
  "Un plan de rescate, un socio privado y contratos de exportación devuelven la fábrica a su ritmo.",
  "A rescue plan, a private partner and export contracts return the factory to pace.", avail="date > 2021.1.1", ai=35)
f("M14", [["M10"]], 10, "Generic_Tank_through_Wall", [MIL, ARM], [idea("mdr_saf_badger"), exp(10)],
  "Proyecto Hoefyster y el Badger", "Project Hoefyster and the Badger",
  "Un vehículo de infantería de 8 ruedas reemplaza a los Ratel; las entregas empiezan en 2017 y terminan en 2020.",
  "An eight-wheeled infantry vehicle replaces the Ratels; deliveries begin in 2017 and finish in 2020.", avail="date > 2010.1.1", ai=30)
f("M15", [["M10"]], 10, "Generic_Support_Equipment", [MIL, IND], [idea("mdr_saf_armscor_reform"), pp(17)],
  "Reforma de Armscor", "Armscor Reform",
  "La agencia de compras recibe un nuevo directorio y plazos de pago.",
  "The procurement agency gets a new board and payment deadlines.", ai=25)
f("M16", [["M10"]], 10, "SAF_saa", [MIL], [exp(10), build(GAU, "arms_factory")],
  "Artillería G5 y G6 de exportación", "G5 and G6 Artillery Exports",
  "Los obuses autopropulsados se venden a los Emiratos y a Malasia.",
  "The self-propelled howitzers are sold to the Emirates and Malaysia.", ai=25)

# ---- operations ----
f("M20", [["M2"]], 10, "ARM_ssr_border_troops", [MIL], [idea("mdr_saf_border_deploy"), pp(11)],
  "Operación Corona en las fronteras", "Operation Corona on the Borders",
  "Desde 2010 los soldados vigilan la frontera con Zimbabue y Mozambique.",
  "From 2010 soldiers watch the border with Zimbabwe and Mozambique.", avail="date > 2010.1.1", ai=35)
f("M21", [["M5"]], 10, "Generic_Support_Equipment", [MIL, NAV], [exp(10), build(KZN, "naval_base")],
  "Operación Copper contra la piratería", "Operation Copper Against Piracy",
  "Desde 2011 una fragata y aviones patrullan el canal de Mozambique con Tanzania y Mozambique.",
  "From 2011 a frigate and aircraft patrol the Mozambique Channel with Tanzania and Mozambique.", avail="date > 2011.1.1", ai=35)
f("M22", [["M2"]], 10, "cyber_police", [MIL, RES], [idea("mdr_saf_cyber_command"), tidea("mdr_saf_cyber_command", 1460)],
  "Política de ciberseguridad", "Cybersecurity Policy",
  "El gabinete aprueba en 2012 un marco con equipos de respuesta a incidentes.",
  "The cabinet approves a framework with incident response teams in 2012.", avail="date > 2012.3.1", ai=25)
f("M23", [["M7"]], 10, "Generic_Policeman", [MIL, STA], [stab(0.03), pp(11)],
  "Ejército en las calles", "The Army on the Streets",
  "En 2021 y 2023 las fuerzas armadas apoyan a la policía contra saqueos y protestas.",
  "In 2021 and 2023 the armed forces back the police against looting and protests.", avail="date > 2021.7.12", ai=30)
f("M24", [["M20"]], 10, "NKO_border_iniatives", [MIL, INT], [idea("mdr_saf_border_agency"), build(LIM, "infrastructure")],
  "Autoridad de gestión fronteriza", "Border Management Authority",
  "En 2023 empieza un cuerpo civil y armado para los 71 pasos fronterizos.",
  "In 2023 a civil and armed body for the 71 border posts begins.", avail="date > 2023.4.1", ai=30)
f("M25", [["M7"]], 10, "Generic_Female_African_Soldier", [MIL], [idea("mdr_saf_reserve_force"), man(23000)],
  "Fuerza de reserva", "The Reserve Force",
  "Se promueve a los reservistas como segunda línea, con poca instrucción.",
  "Reservists are promoted as a second line, with little instruction.", ai=25)
f("M26", [["M7"]], 10, "Peoples_Liberation_Land_Force", [MIL], [exp(15)],
  "Fuerzas especiales", "Special Forces",
  "Los Recces y el 44º paracaidista alcanzan los estándares de la OTAN.",
  "The Recces and 44 Parachute Brigade reach NATO standards.", ai=25)

# ---- doctrine fork ----
f("M30A", [["M7"]], 10, "coalition_army", [MIL], [idea("mdr_saf_expeditionary"), exp(15)],
  "Fuerza expedicionaria africana", "African Expeditionary Force",
  "Brigadas listas para ir a donde la ONU o la UA lo pidan.",
  "Brigades ready to go wherever the UN or the AU asks.", mutex=("M30B",), ai=30)
f("M31A", [["M30A"]], 10, "african_planes", [MIL, AIR], [exp(10), build(GAU, "air_base")],
  "Transporte aéreo estratégico", "Strategic Airlift",
  "Aviones para llevar tropas y víveres a las misiones africanas.",
  "Aircraft to carry troops and supplies to African missions.", ai=25)
f("M30B", [["M7"]], 10, "Generic_Soldiers_Defense", [MIL], [idea("mdr_saf_territorial_defence"), ws(0.03)],
  "Defensa territorial", "Territorial Defence",
  "Un ejército al servicio de las fronteras y las ciudades propias.",
  "An army at the service of the country's own borders and cities.", mutex=("M30A",), ai=15)
f("M31B", [["M30B"]], 10, "Generic_Infantry_Training", [MIL], [man(31000), exp(10)],
  "Reservistas movilizables", "Mobilisable Reservists",
  "Un registro de reservistas con ejercicios cada año.",
  "A register of reservists with annual exercises.", ai=15)
f("M32", [["M30A", "M30B"]], 10, "construct_factory", [MIL, IND], [build(GAU, "arms_factory"), exp(10)],
  "Fábricas de armas modernas", "Modern Arms Plants",
  "Se renueva el equipamiento con prioridad a repuestos y mantenimiento.",
  "Equipment is renewed with priority on spare parts and maintenance.", ai=25)

# ---- the dismantled arsenal and the NPT ----
f("M40", [["M2"]], 10, "LIB_prohibit_nuclear", [MIL, DIP], [idea("mdr_saf_npt_pride"), pp(31), opin("USA", "mdr_saf_rel_15")],
  "Seis bombas desmanteladas", "Six Bombs Dismantled",
  "El país hizo seis armas de fisión en los años ochenta y las destruyó antes de ingresar al TNP en 1991.",
  "The country built six fission weapons in the 1980s and destroyed them before joining the NPT in 1991.", ai=40)
f("M41", [["M40"]], 10, "AFR_nulify_pelindaba", [MIL, DIP], [pp(23), opin("BRA", "mdr_saf_rel_15")],
  "El tratado de Pelindaba", "The Treaty of Pelindaba",
  "África se declara zona libre de armas nucleares y Pretoria lidera el proceso.",
  "Africa declares itself a nuclear-weapon-free zone and Pretoria leads the process.", avail="date > 2009.7.15", ai=35)
f("M42", [["M41"]], 10, "uranium_processing", [MIL, DIP], [stab(0.02), pp(17)],
  "Inspecciones del OIEA", "IAEA Inspections",
  "Los inspectores confirman que todo el uranio altamente enriquecido está bajo salvaguardias.",
  "Inspectors confirm all highly enriched uranium is under safeguards.", ai=30)
f("M43", [["M42"]], 10, "NKO_nuclear", [MIL], ["set_country_flag = mdr_saf_nuclear_rethink", idea("mdr_saf_nuclear_ambition"), ws(0.03)],
  "Revisar la renuncia nuclear", "Revisiting the Nuclear Renunciation",
  "Un grupo de generales y científicos pide reabrir el programa de Advena como seguro.",
  "A group of generals and scientists asks to reopen the Advena programme as insurance.", ai=ahist(2))
f("M44", [["M43"]], 10, "uranium_production", [MIL, IND], [build(NCA, "mdr_uranium_mine", 1), build(GAU, "industrial_complex"), ws(0.03)],
  "Enriquecer en Pelindaba", "Enriching at Pelindaba",
  "Se restauran las centrifugadoras del viejo programa con uranio propio.",
  "The old programme's centrifuges are restored with homegrown uranium.", ai=ahist(2))
f("M45", [["M44"]], 10, "NKO_nuclear_joy", [MIL, DIP], ["set_country_flag = mdr_saf_npt_exit", pp(-37), stab(-0.05), ws(0.05)],
  "Retirarse del TNP", "Leaving the NPT",
  "Pretoria notifica su retiro y vuelve a ser una potencia umbral.",
  "Pretoria gives notice of withdrawal and becomes a threshold state again.", ai=ahist(1))

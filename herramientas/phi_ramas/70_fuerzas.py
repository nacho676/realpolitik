# Armed forces branch: AFP Modernization (1995, 2012), the pivot from internal security to territorial defence, navy, air force,
# BrahMos coastal missiles, marines, reserves, defence industry.
idea_def("afp_mod_1995", "army_good_officer", {"army_org_factor": 0.02, "army_attack_factor": 0.02},
         "Modernización de las FF. AA. (1995)", "AFP Modernisation (1995)", "Quince años de compras prometidas con financiamiento escaso.", "Fifteen years of promised purchases with scarce funding.")
idea_def("afp_mod_2012", "army_strengthened", {"army_attack_factor": 0.03, "army_defence_factor": 0.03},
         "Modernización revisada (2012)", "Revised AFP Modernisation (2012)", "La Ley 10349 asigna 75.000 millones de pesos a cinco años, con tres horizontes.", "Law 10349 allots 75 billion pesos over five years, in three horizons.")
idea_def("territorial_defense", "navy_dominant", {"army_defence_factor": 0.05, "war_support_factor": 0.03},
         "Defensa archipelágica", "Archipelagic Defence", "El concepto de 2023 (CADC) pasa del frente interno a defender costas y mares.", "The 2023 concept (CADC) moves from the internal front to defending coasts and seas.")
idea_def("counterinsurgency_army", "army_good_officer", {"army_defence_factor": 0.02, "army_org_factor": 0.02, "war_support_factor": 0.02},
         "Ejército contrainsurgente", "Counterinsurgency Army", "Batallones de infantería ligera en el campo: eficaces contra rebeldes, pobres contra un enemigo externo.", "Light infantry battalions in the countryside: effective against rebels, poor against an external enemy.")
idea_def("navy_frigates", "navy_strengthened", {"army_defence_factor": 0.02, "war_support_factor": 0.02},
         "Fragatas Jose Rizal", "Jose Rizal Frigates", "Dos fragatas de Hyundai desde 2020, las primeras construidas para Filipinas.", "Two Hyundai frigates since 2020, the first built for the Philippines.")
idea_def("fa50_force", "air_support", {"army_attack_factor": 0.02, "war_support_factor": 0.02},
         "Cazas FA-50", "FA-50 Fighters", "Doce cazas ligeros coreanos desde 2015: la primera fuerza supersónica en décadas.", "Twelve Korean light fighters since 2015: the first supersonic force in decades.")
idea_def("brahmos", "SPYSAT_system", {"army_defence_factor": 0.04, "war_support_factor": 0.02},
         "Misiles BrahMos", "BrahMos Missiles", "Contratos con la India desde 2022: baterías costeras para los marines.", "Contracts with India since 2022: coastal batteries for the marines.")
idea_def("marines", "volunteer_defenders2", {"army_attack_factor": 0.03, "army_org_factor": 0.02},
         "Cuerpo de infantería de marina", "Marine Corps", "Unidades que cubren las islas del norte y del oeste.", "Units covering the northern and western islands.")
idea_def("reserve_force", "reserve_divisions", {"conscription_factor": 0.03, "stability_factor": -0.005},
         "Fuerza de reserva", "Reserve Force", "La ley de 2019 organiza a 300.000 reservistas.", "A 2019 law organises 300,000 reservists.")
idea_def("rotc", "volunteer_defenders", {"conscription_factor": 0.02, "stability_factor": -0.01},
         "ROTC obligatorio", "Mandatory ROTC", "Entrenamiento militar para estudiantes, un debate recurrente.", "Military training for students, a recurring debate.")
idea_def("defense_industry", "china_factory", {"production_speed_buildings_factor": 0.03, "army_attack_factor": 0.01},
         "Industria de defensa nacional", "National Defence Industry", "La ley de 2013 de postura de defensa autosuficiente da prioridad a la producción local.", "The 2013 Self-Reliant Defence Posture law gives priority to local production.")
idea_def("officer_corps", "army_war_college", {"army_org_factor": 0.02, "political_power_gain": 0.02},
         "Academia militar mejorada", "Improved Military Academy", "La academia de Baguio con cursos de estrategia y derecho del mar.", "The Baguio academy with strategy and law-of-the-sea courses.")
idea_def("coup_proofing", "politicised_army", {"stability_factor": 0.02, "army_org_factor": -0.02},
         "Lealtad por encima de competencia", "Loyalty Above Competence", "Los ascensos premian la lealtad política.", "Promotions reward political loyalty.")
idea_def("intel_network", "spy_intel", {"political_power_gain": 0.02, "army_defence_factor": 0.02},
         "Inteligencia militar moderna", "Modern Military Intelligence", "Centros de fusión y comunicaciones seguras.", "Fusion centres and secure communications.")
idea_def("army_vet_care", "health_care", {"stability_factor": 0.02, "war_support_factor": 0.02},
         "Cuidado de veteranos", "Veteran Care", "Pensiones y hospitales para quienes sirvieron.", "Pensions and hospitals for those who served.")

f("A1", [], "Philippine_Army", [MIL], [idea("mdr_phi_afp_mod_1995"), exp(10)],
  "La modernización de 1995", "The 1995 Modernisation",
  "Una ley prometió reemplazar equipo de los años 50 y 60, pero la crisis de 1997 y los fondos escasos la frenaron.",
  "A law promised to replace 1950s and 1960s equipment, but the 1997 crisis and scarce funds slowed it.", ai=35)
f("A2", [["A1"]], "Generic_Infantry_Training", [MIL, ARM], [exp(15), pp(11)],
  "Entrenamiento con Estados Unidos", "Training with the United States",
  "Ejercicios Balikatan y Salaknib, con asesoría de las Fuerzas Especiales.", "Balikatan and Salaknib exercises, with Special Forces advisory.", ai=30)
f("A3", [["A2"]], "generic_counter_insurgency_icon", [MIL, ARM], [idea("mdr_phi_counterinsurgency_army"), exp(10)],
  "Contrainsurgencia en el campo", "Counterinsurgency in the Field",
  "El ejército despliega 70 batallones de infantería para contener rebeldes del NPA y del Moro.", "The army deploys 70 infantry battalions to contain NPA and Moro rebels.", mutex=("A4",), ai=aim(25, (0.4, "date > 2017.1.1")))
f("A4", [["A2"]], "Generic_Soldier_Aiming", [MIL, ARM], [exp(15), man(8000)],
  "Cambio al frente exterior", "Shift to the External Front",
  "Los soldados vuelven a aprender defensa territorial: tiro de artillería, desembarcos y logística.", "Soldiers relearn territorial defence: artillery fire, landings and logistics.", mutex=("A3",), avail="date > 2011.1.1", ai=aim(8, (4, "date > 2017.1.1")))
f("A5", [["A3"]], "Generic_Jungle_Ghost", [MIL, ARM], [exp(10), npa(-2)],
  "Fuerzas de operaciones especiales", "Special Operations Forces",
  "Los Scout Rangers, Fuerzas Especiales y el Regimiento de Reconocimiento Marino son la punta de lanza.", "The Scout Rangers, Special Forces and Marine Reconnaissance are the spearhead.")
f("A6", [["A3"]], "Generic_Transport_Helicopter", [MIL, AIR], [aexp(10), exp(5)],
  "Helicópteros de ataque", "Attack Helicopters",
  "Helicópteros AW109 y Black Hawk reemplazan los viejos UH-1.", "AW109 and Black Hawk helicopters replace the old UH-1s.", avail="date > 2010.1.1")
f("A7", [["A4"]], "Generic_Artillery_Barrel", [MIL, ARM], [exp(15), pp(11)],
  "Artillería autopropulsada", "Self-Propelled Artillery",
  "Obuses de 155 mm remolcados y un primer batallón de artillería autopropulsada.", "Towed 155-mm howitzers and a first self-propelled artillery battalion.", avail="date > 2018.1.1")
f("A8", [["A4"]], "focus_generic_tankette", [MIL, ARM], [exp(10), build(CLUZON, "arms_factory")],
  "Blindados ligeros Sabrah", "Sabrah Light Tanks",
  "Contratos de 2021 con Israel por tanques ligeros para operaciones anfibias.", "2021 contracts with Israel for light tanks for amphibious operations.", avail="date > 2021.1.1")
f("A9", [["A1"]], "focus_PHI_bill_of_rights_for_veterans", [MIL, STA], [idea("mdr_phi_army_vet_care"), stab(0.02)],
  "Derechos de los veteranos", "Veterans' Rights",
  "Pensiones, hospitales y becas para soldados y sus familias.", "Pensions, hospitals and scholarships for soldiers and their families.")
f("A10", [["A1"]], "Generic_Command_Power", [MIL, MLAW], [idea("mdr_phi_officer_corps"), pp(11)],
  "Academia Militar de Filipinas", "Philippine Military Academy",
  "Cursos de estrategia, ley del mar y operaciones conjuntas.", "Courses in strategy, law of the sea and joint operations.")
# revised modernization
f("A11", [["A2"]], "Generic_Military_Equipment", [MIL, MLAW], [idea("mdr_phi_afp_mod_2012"), money(-0.07), exp(10)],
  "Modernización revisada de 2012", "Revised Modernisation Act",
  "La ley 10349 reserva 75.000 millones de pesos y define tres horizontes hasta 2028.", "Law 10349 reserves 75 billion pesos and defines three horizons to 2028.", avail="date > 2012.12.1", ai=aim(30))
f("A12", [["A11"]], "Generic_Military_Equipment", [MIL], [exp(10), build(CLUZON, "arms_factory")],
  "Horizonte 1", "Horizon 1",
  "Entre 2013 y 2017: fragatas, aviones de transporte, helicópteros y radares.", "From 2013 to 2017: frigates, transport aircraft, helicopters and radars.", avail="date > 2013.1.1")
f("A13", [["A12"]], "Generic_Military_Equipment", [MIL], [exp(10), pp(11)],
  "Horizonte 2", "Horizon 2",
  "Entre 2018 y 2022: más fragatas, submarinos en estudio y misiles antibuque.", "From 2018 to 2022: more frigates, submarines under study and anti-ship missiles.", avail="date > 2018.1.1")
f("A14", [["A13"]], "Generic_Military_Equipment", [MIL], [exp(15), pp(13)],
  "Horizonte 3", "Horizon 3",
  "Entre 2023 y 2028: defensa aérea, misiles, drones y una marina de aguas azules.", "From 2023 to 2028: air defence, missiles, drones and a blue-water navy.", avail="date > 2023.1.1")
f("A15", [["A11"]], "construct_factory", [MIL, IND], [idea("mdr_phi_defense_industry"), build(CLUZON, "arms_factory")],
  "Industria de defensa", "Defence Industry",
  "Fábricas de munición y fusiles en Luzón; coproducción con Corea e Israel.", "Ammunition and rifle factories in Luzon; co-production with Korea and Israel.", avail="date > 2013.1.1")
# navy
f("A20", [["A11"]], "Philippine_Navy", [MIL, NAV], [nexp(10), pp(13)],
  "Cúter Hamilton y las naves de segunda mano", "Hamilton Cutters and Second-Hand Ships",
  "El BRP Gregorio del Pilar (2011) y dos hermanos son los mayores buques de Filipinas.", "BRP Gregorio del Pilar (2011) and two sisters are the Philippines' largest ships.", avail="date > 2011.1.1")
f("A21", [["A20"]], "focus_PHI_the_concrete_battleship", [MIL, NAV], [idea("mdr_phi_navy_frigates"), nexp(15)],
  "Fragatas Jose Rizal", "Jose Rizal Frigates",
  "Hyundai entrega el BRP Jose Rizal y el BRP Antonio Luna en 2020 y 2021.", "Hyundai delivers BRP Jose Rizal and BRP Antonio Luna in 2020 and 2021.", avail="date > 2020.1.1", ai=aim(30))
f("A22", [["A21"]], "Generic_Submarine1", [MIL, NAV], [nexp(10), money(-0.07)],
  "Submarinos", "Submarines",
  "Un primer plan de submarinos con Francia y Corea; 2023 propone una flota de al menos dos.", "A first submarine plan with France and Korea; 2023 proposes a fleet of at least two.", avail="date > 2023.1.1")
f("A23", [["A21"]], "Generic_Naval_Helicopter", [MIL, NAV], [nexp(10), aexp(5)],
  "Helicópteros antisubmarinos", "Anti-Submarine Helicopters",
  "Dos AW159 de Leonardo operan desde las fragatas.", "Two Leonardo AW159s operate from the frigates.", avail="date > 2020.1.1")
f("A24", [["A20"]], "Generic_Maritime", [MIL, NAV], [nexp(10), build(WVIS, "dockyard")],
  "Patrulleras Acero", "Acero Patrol Boats",
  "Las lanchas de ataque rápido israelíes entran a la flota.", "Israeli fast attack craft join the fleet.", avail="date > 2019.1.1")
# air force
f("A30", [["A11"]], "Philippine_Air_Force", [MIL, AIR], [aexp(10), idea("mdr_phi_fa50_force")],
  "Cazas FA-50", "FA-50 Fighters",
  "En 2014 se contratan 12 cazas Golden Eagle de Corea por 18.900 millones de pesos; llegan hasta 2017.", "In 2014, 12 Golden Eagle fighters are contracted from Korea for 18.9 billion pesos; they arrive by 2017.", avail="date > 2014.3.1", ai=aim(30))
f("A31", [["A30"]], "Generic_Pilots", [MIL, AIR], [aexp(15), build(CLUZON, "air_base")],
  "Base de Cesar Basa y Clark", "Basa and Clark Air Bases",
  "Pistas ampliadas para recibir cazas, aviones de transporte y rotaciones de aliados.", "Runways extended to receive fighters, transport aircraft and allied rotations.")
f("A32", [["A30"]], "generic_manpads", [MIL, AIR], [aexp(10), pp(11)],
  "Defensa antiaérea", "Air Defence",
  "Radares fijos en Zambales, Palawan y Batanes, y una primera batería de misiles tierra-aire.", "Fixed radars in Zambales, Palawan and Batanes, and a first surface-to-air battery.", avail="date > 2016.1.1")
f("A33", [["A31"]], "Generic_Transport_Aircraft", [MIL, AIR], [aexp(10), man(2000)],
  "Aviones de transporte C-295", "C-295 Transport Aircraft",
  "Aeronaves de carga para islas remotas, desastres y misiones de soberanía.", "Cargo aircraft for remote islands, disasters and sovereignty missions.")
f("A34", [["A32"]], "Generic_Attack_Helicopter", [MIL, AIR], [aexp(15), pp(13)],
  "Cazas multipropósito", "Multirole Fighters",
  "Un concurso para F-16 o Gripen que se aplaza varias veces por costo.", "A contest for F-16s or Gripens repeatedly postponed over cost.", avail="date > 2022.1.1")
# marines, missiles, territorial defence path
f("A40", [["A4"]], "focus_generic_naval_invasion", [MIL, ARM], [idea("mdr_phi_marines"), exp(10)],
  "Infantes de marina", "Marine Corps",
  "Los marines dejan de pelear en Mindanao y se reubican en islas del norte y del oeste.", "The marines stop fighting in Mindanao and relocate to the northern and western islands.", avail="date > 2018.1.1")
f("A41", [["A40"]], "Generic_MLRS", [MIL, ARM], [idea("mdr_phi_brahmos"), money(-0.07), exp(15)],
  "BrahMos para las costas", "BrahMos for the Coasts",
  "En enero de 2022 se firma el contrato de 375 millones de dólares con India; las primeras baterías llegan en 2024.", "In January 2022 a 375-million-dollar contract is signed with India; the first batteries arrive in 2024.", avail="date > 2022.1.1", ai=aim(25))
f("A42", [["A41"]], "generic_atgm", [MIL, ARM], [exp(10), pp(13)],
  "Misiles antibuque de la costa", "Coastal Anti-Ship Missiles",
  "Baterías en Cagayán y Zambales cubren los pasos hacia el estrecho de Luzón.", "Batteries in Cagayan and Zambales cover the approaches to the Luzon Strait.")
f("A43", [["A4"]], "Generic_Command_Power", [MIL, MLAW], [idea("mdr_phi_territorial_defense"), exp(15)],
  "Concepto de defensa archipelágica", "Archipelagic Defence Concept",
  "En 2023 la estrategia militar pasa por completo de la seguridad interna a la defensa externa.", "In 2023 the military strategy shifts entirely from internal security to external defence.", avail="date > 2022.7.1", ai=aim(30))
f("A44", [["A43"]], "Generic_Soldiers_Defense", [MIL, ARM], [exp(15), man(10000)],
  "Defensa de Batanes y Luzón norte", "Defence of Batanes and Northern Luzon",
  "Pistas, puertos y radares en el borde del estrecho de Luzón.", "Runways, ports and radars on the edge of the Luzon Strait.")
f("A45", [["A43"]], "Generic_Submarine_Drone", [MIL, RES], [exp(10), pp(11)],
  "Drones y guerra no tripulada", "Drones and Unmanned Warfare",
  "Plataformas de vigilancia y ataque a bajo costo para vigilar un territorio de islas.", "Low-cost surveillance and attack platforms to watch an archipelago.", avail="date > 2023.1.1")
# reserve, ROTC and politics
f("A50", [["A3"], ["A4"]], "Generic_Volunteer_Corps", [MIL, MLAW], [idea("mdr_phi_reserve_force"), man(12000)],
  "Ley de la Fuerza de Reserva", "Reserve Force Act",
  "La ley de 2019 organiza 300.000 reservistas en 6 regiones.", "A 2019 law organises 300,000 reservists in 6 regions.", avail="date > 2019.1.1")
f("A51", [["A50"]], "focus_generic_full_social_mobilization", [MIL, MLAW], [idea("mdr_phi_rotc"), man(15000), stab(-0.01)],
  "ROTC obligatorio", "Mandatory ROTC",
  "Entrenamiento militar de dos años para estudiantes: aprobado en comités, nunca por completo.", "Two-year military training for students: passed in committees, never in full.", avail="date > 2019.1.1", ai=aim(10))
f("A52", [["A1"]], "Generic_Intelligence_Gathering", [MIL, INT], [idea("mdr_phi_intel_network"), pp(11)],
  "Inteligencia militar", "Military Intelligence",
  "Centros de fusión y comunicaciones seguras con aliados.", "Fusion centres and secure communications with allies.")
f("A53", [["A10"]], "Generic_Political_Purge", [MIL, POL], [idea("mdr_phi_coup_proofing"), stab(0.02)],
  "Lealtad en el cuerpo de oficiales", "Loyalty in the Officer Corps",
  "Los ascensos premian a los leales: reduce la amenaza de golpes y también la competencia.", "Promotions reward the loyal: it reduces coup threats and also competence.", ai=aim(8))
f("A54", [["A53"]], "Generic_Execution", [MIL, POL], [pp(23), corr(4)],
  "Comisión de reforma militar", "Military Reform Commission",
  "Compras con licitación pública y una auditoría anual de armas.", "Public procurement and an annual weapons audit.")

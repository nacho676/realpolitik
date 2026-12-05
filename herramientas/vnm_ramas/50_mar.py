# Sea branch: the South China Sea (East Sea), EEZs, oil blocks, fisheries, coast guard, ports and the navy.
# Ahistorical force paths (taking Spratly features) cannot be chosen by the AI before 2030.

idea_def("mdr_vnm_east_sea_claims", "CHI_bank_of_china", {"political_power_gain": 0.03, "war_support_factor": 0.03},
         "Reclamos en el Mar del Este", "East Sea Claims", "Vietnam reclama las Paracel y las Spratly con documentos históricos.", "Vietnam claims the Paracels and Spratlys with historical documents.")
idea_def("mdr_vnm_law_of_sea", "constitutional_changes", {"political_power_gain": 0.03, "stability_factor": 0.01},
         "Ley del Mar", "Law of the Sea", "La ley de 2012 define aguas, plataforma y zona económica exclusiva.", "The 2012 law defines waters, shelf and exclusive economic zone.")
idea_def("mdr_vnm_oil_blocks", "ALG_Redirecting_Budget_to_Oil", {"tax_gain_multiplier_modifier": 0.03, "political_power_gain": 0.02},
         "Bloques petroleros", "Oil Blocks", "Contratos con Repsol, Rosneft y ONGC en aguas disputadas.", "Contracts with Repsol, Rosneft and ONGC in disputed waters.")
idea_def("mdr_vnm_cable_cut", "ALG_Revolutionary_Protests", {"war_support_factor": 0.04, "stability_factor": -0.02},
         "Cables cortados", "Cut Cables", "Barcos chinos cortan los cables de exploración de Petrovietnam en 2011.", "Chinese boats cut PetroVietnam's survey cables in 2011.")
idea_def("mdr_vnm_fishing_militia", "agriculture", {"mdr_fishing_food": 70, "political_power_gain": 0.02},
         "Milicia pesquera", "Fishing Militia", "Los pescadores reciben barcos más grandes y ayuda para faenar en las Paracel.", "Fishermen get bigger boats and help to fish around the Paracels.")
idea_def("mdr_vnm_coast_guard", "AST_navy", {"army_defence_factor": 0.02, "political_power_gain": 0.02},
         "Guardia Costera", "Coast Guard", "Una ley de 2018 le da armas y poder de arresto.", "A 2018 law gives it weapons and powers of arrest.")
idea_def("mdr_vnm_submarine_arm", "Generic_Submarine_Company", {"army_defence_factor": 0.02, "war_support_factor": 0.03},
         "Flota de submarinos", "Submarine Fleet", "Seis Kilo rusos en Cam Ranh.", "Six Russian Kilos at Cam Ranh.")
idea_def("mdr_vnm_a2ad", "air_power_projection_spirit", {"army_defence_factor": 0.04, "army_org_factor": 0.02},
         "Antiacceso costero", "Coastal Anti-Access", "Misiles antibuque Bastion y Exocet vigilan la costa.", "Bastion and Exocet anti-ship missiles watch the coast.")
idea_def("mdr_vnm_cam_ranh", "gateway_to_asia", {"political_power_gain": 0.03, "receiving_investment_cost_modifier": -0.02},
         "Puerto abierto de Cam Ranh", "Cam Ranh Open Port", "Buques de todas las potencias pueden reparar en la bahía.", "Ships of every power can repair in the bay.")
idea_def("mdr_vnm_island_build", "ETH_navy", {"war_support_factor": 0.04, "political_power_gain": 0.02, "stability_factor": -0.01},
         "Construcción en las Spratly", "Spratly Building", "Se amplían pistas, muelles y puestos en los arrecifes que Vietnam controla.", "Runways, piers and posts are extended on the reefs Vietnam holds.")
idea_def("mdr_vnm_arbitration_win", "wto_icon", {"political_power_gain": 0.04, "stability_factor": 0.02},
         "Derecho internacional", "International Law", "Vietnam apoya el laudo de 2016 y reclama con las reglas de la ONU.", "Vietnam backs the 2016 award and claims under UN rules.")
idea_def("mdr_vnm_maritime_war_economy", "BOT_professional_military", {"war_support_factor": 0.07, "stability_factor": -0.03},
         "Economía de guerra marítima", "Maritime War Economy", "El Estado prioriza barcos, misiles y astilleros.", "The state prioritises ships, missiles and shipyards.")

f("S1", [], 5, "CHI_south_chinese_sea", [DIP, STA], [idea("mdr_vnm_east_sea_claims"), pp(19)],
  "El Mar del Este", "The East Sea", "Para Vietnam es el Mar del Este: las Paracel y las Spratly son parte de su historia.", "For Vietnam it is the East Sea: the Paracels and Spratlys are part of its history.", ai=50)
f("S2", [["S1"]], 10, "ISR_sea_agreement", [DIP], [opin("SIA", "mdr_vnm_rel_15"), pp(17)],
  "Declaración de conducta de 2002", "The 2002 Declaration of Conduct", "ASEAN y China acuerdan no ocupar nuevas islas ni usar la fuerza.", "ASEAN and China agree not to occupy new islands or use force.", avail="date > 2002.10.1", ai=40)
f("S3", [["S2"]], 10, "Generic_Naval_Treaty", [DIP], [pp(19), stab(0.02)],
  "Plataforma continental extendida", "Extended Continental Shelf", "En 2009 Vietnam y Malasia presentan juntos su reclamo a la ONU.", "In 2009 Vietnam and Malaysia jointly file their claim with the UN.", avail="date > 2009.5.1", ai=45)
f("S4", [["S3"]], 10, "MEX_Rewrite_the_constitution", [DIP, POL], [idea("mdr_vnm_law_of_sea"), ws(0.02)],
  "Ley del Mar de 2012", "The 2012 Law of the Sea", "La ley fija aguas territoriales y zona económica exclusiva y reivindica las dos islas.", "The law fixes territorial waters and the exclusive economic zone and asserts both archipelagos.", avail="date > 2012.6.1", ai=45)
f("S5", [["S1"]], 10, "CUBoil", [ECO, RSC], [idea("mdr_vnm_oil_blocks"), res(SGN, "oil", 3)],
  "Bloques petroleros 04, 05 y 06", "Oil Blocks 04, 05 and 06", "Contratos con petroleras extranjeras en la plataforma sur.", "Contracts with foreign oil companies on the southern shelf.", ai=35)
f("S6", [["S5"]], 10, "algeria_riots", [DIP, STA], [tidea("mdr_vnm_cable_cut", 730), opin("CHI", "mdr_vnm_rel_neg_15"), ws(0.03)],
  "Cables cortados", "Cut Cables", "En 2011 barcos chinos cortan los cables del Binh Minh 02 y del Viking II.", "In 2011 Chinese boats cut the cables of Binh Minh 02 and Viking II.", avail="date > 2011.5.1", ai=60)
f("S7", [["S6"]], 10, "Generic_Redraw_Borders", [DIP], [opin("SIA", "mdr_vnm_rel_15"), opin("PHI", "mdr_vnm_rel_25"), pp(17)],
  "Frente común en ASEAN", "A Common Front in ASEAN", "Hanói y Manila coordinan notas diplomáticas.", "Hanoi and Manila coordinate diplomatic notes.", ai=35)
f("S8", [["S5"]], 10, "SOV_gazprom_oil", [ECO, DIP], [res(SGN, "oil", 2), opin("RAJ", "mdr_vnm_rel_15")],
  "Repsol y ONGC frente a China", "Repsol and ONGC Against China", "Perforan en los bloques 07/03 y 128 pese a los avisos de Pekín.", "They drill in blocks 07/03 and 128 despite Beijing's warnings.", avail="date > 2011.1.1", ai=30)
f("S9", [["S8"]], 10, "Efficient_Oil_Production_Focus_Icon_V2", [ECO, DIP], [money(-0.07), opin("CHI", "mdr_vnm_rel_neg_15"), stab(0.02)],
  "Vanguard Bank 2019", "Vanguard Bank 2019", "Un buque de exploración chino acompañado de guardacostas pasa tres meses en el bloque 06.", "A Chinese survey ship escorted by coast guards spends three months in block 06.", avail="date > 2019.7.1", ai=40)
f("S10", [["S9"]], 10, "Generic_Naval_Treaty", [DIP], [idea("mdr_vnm_arbitration_win"), opin("PHI", "mdr_vnm_rel_15"), opin("USA", "mdr_vnm_rel_15")],
  "Apoyar el laudo arbitral", "Back the Arbitration Award", "Hanói cita el laudo de 2016 para rechazar la línea de nueve trazos.", "Hanoi cites the 2016 award to reject the nine-dash line.", avail="date > 2016.7.1", ai=45)
f("S11", [["S1"]], 10, "pacific_islands_focus", [DIP, ECO], [pp(11), opin("IND", "mdr_vnm_rel_15")],
  "Delimitación con Indonesia y Tailandia", "Delimitation with Indonesia and Thailand", "Se pactan fronteras marítimas con vecinos: Tailandia en 1997, Indonesia en 2003 y 2022.", "Maritime borders are agreed with neighbours: Thailand in 1997, Indonesia in 2003 and 2022.", ai=30)
f("S12", [["S11"]], 10, "Generic_Maritime", [DIP], [pp(17), tidea("mdr_vnm_law_of_sea", 1460)],
  "Golfo de Tonkín con China", "Gulf of Tonkin with China", "El tratado de 2000 reparte el golfo y abre pesca común.", "The 2000 treaty splits the gulf and opens joint fishing.", ai=30)

# fisheries and coast guard
f("S13", [["S1"]], 10, "focus_PHI_rally_the_fisherfolk", [STA, ECO], [idea("mdr_vnm_fishing_militia"), pp(11)],
  "Pescadores en las Paracel", "Fishermen at the Paracels", "Créditos para barcos de acero y más alcance.", "Credits for steel boats and more range.", ai=40)
f("S14", [["S13"]], 10, "stop_illegal_fishing", [DIP, STA], [stab(0.02), pp(11)],
  "Tarjeta amarilla de la UE", "The EU Yellow Card", "Bruselas castiga la pesca ilegal en 2017 y Hanói endurece los controles.", "Brussels punishes illegal fishing in 2017 and Hanoi tightens controls.", avail="date > 2017.10.1", ai=30)
f("S15", [["S13"]], 10, "focus_ICE_modernizing_the_coast_guard", [MIL, NAV], [idea("mdr_vnm_coast_guard"), exp(5)],
  "Guardia Costera", "Coast Guard", "La ley de 2018 le da armas y poder de arresto.", "A 2018 law gives it weapons and powers of arrest.", avail="date > 2013.1.1", ai=45)
f("S16", [["S15"]], 10, "Comorean_Coast_Guard_1", [MIL, NAV], [exp(10), opin("JAP", "mdr_vnm_rel_15")],
  "Patrulleras de Japón y EE. UU.", "Patrol Boats from Japan and the US", "Cutters donados refuerzan la vigilancia.", "Donated cutters strengthen surveillance.", avail="date > 2014.1.1", ai=35)
f("S17", [["S15"]], 10, "water_conservation", [STA, ECO], [res(CEN, "steel", 1), pp(13)],
  "Astilleros de Ba Son y Hai Phong", "Ba Son and Hai Phong Shipyards", "Reparar y construir barcos propios.", "Repair and build our own ships.", ai=30)

# navy and bases
f("S18", [["S17"]], 10, "350_ship_navy", [MIL, NAV], [exp(10), tidea("mdr_vnm_a2ad", 1825)],
  "Fragatas Gepard", "Gepard Frigates", "Cuatro fragatas rusas y corbetas Molniya.", "Four Russian frigates and Molniya corvettes.", avail="date > 2011.1.1", ai=40)
f("S19", [["S18"]], 10, "Generic_Submarine2", [MIL, NAV], [idea("mdr_vnm_submarine_arm"), exp(10)],
  "Submarinos Kilo", "Kilo Submarines", "Seis submarinos entre 2013 y 2017 en Cam Ranh.", "Six submarines between 2013 and 2017 at Cam Ranh.", avail="date > 2010.1.1", mutex=("S20",), ai=aim(30, (1.4, "date > 2013.1.1")))
f("S20", [["S18"]], 10, "Generic_Naval_Helicopter", [MIL, NAV], [tidea("mdr_vnm_a2ad", 1095), exp(10)],
  "Flota de superficie moderna", "Modern Surface Fleet", "Corbetas Sigma y barcos de misiles en lugar de submarinos.", "Sigma corvettes and missile boats instead of submarines.", mutex=("S19",), ai=10)
f("S21", [["S19"]], 10, "bsh_transport", [MIL, NAV], [idea("mdr_vnm_a2ad"), exp(5)],
  "Misiles antibuque Bastion", "Bastion Anti-Ship Missiles", "Baterías costeras que cubren la zona entre Da Nang y Cam Ranh.", "Coastal batteries covering the area between Da Nang and Cam Ranh.", avail="date > 2011.1.1", ai=35)
f("S22", [["S18"]], 10, "carriers2", [MIL, NAV], [build(CEN, "air_base"), exp(5)],
  "Aviación naval", "Naval Aviation", "Su-30 y aviones de patrulla marítima.", "Su-30s and maritime patrol aircraft.", ai=30)
f("S23", [["S1"]], 10, "aden_port", [ECO, DIP], [idea("mdr_vnm_cam_ranh"), opin("USA", "mdr_vnm_rel_15"), opin("SOV", "mdr_vnm_rel_15")],
  "Cam Ranh, puerto abierto", "Cam Ranh as an Open Port", "Buques de todas las potencias reparan en la bahía, pero ninguna tiene base.", "Ships of every power repair in the bay, but none has a base.", avail="date > 2010.1.1", ai=35)
f("S24", [["S23"]], 10, "civitavecchia_port", [ECO], [build(CEN, "infrastructure"), money(0.07)],
  "Puerto de Van Phong", "Van Phong Port", "Un puerto de transbordo para competir con Singapur.", "A transshipment port to compete with Singapore.", ai=25)
f("S25", [["S24"]], 10, "Generic_Maritime", [ECO, DIP], [growth(), tidea("mdr_vnm_expressways", 1095)],
  "Rutas alternativas a Malaca", "Routes Beyond Malacca", "Cargas por puertos propios para depender menos del estrecho de Malaca, que puede cerrarse.", "Cargo through our own ports to depend less on the Malacca strait, which can be closed.", ai=25)

# building and standing firm
f("S26", [["S10"], ["S4"]], 10, "Open_Cast_Mining", [MIL, DIP], [idea("mdr_vnm_island_build"), build(SPR, "infrastructure")],
  "Construcción en las Spratly", "Spratly Building", "Vietnam amplía sus puestos mientras China llena de arena siete arrecifes.", "Vietnam extends its posts while China fills seven reefs with sand.", avail="date > 2014.1.1", ai=35)
f("S27", [["S26"]], 10, "coastal_fort", [MIL], [exp(10), ws(0.03)],
  "Defensa de los puestos", "Defending the Outposts", "Misiles y artillería de costa en las islas.", "Missiles and coastal artillery on the islands.", ai=30)
f("S28", [["S26"]], 10, "Generic_Naval_Treaty", [DIP], [pp(19), opin("PHI", "mdr_vnm_rel_15")],
  "Código de conducta", "Code of Conduct", "Las negociaciones con China de 2017 en adelante buscan reglas vinculantes.", "Negotiations with China from 2017 aim at binding rules.", avail="date > 2017.8.1", ai=30)
f("S29", [["S27"]], 10, "Generic_Soldiers_Defense", [MIL], [idea("mdr_vnm_maritime_war_economy"), ws(0.04)],
  "Preparar la defensa del mar", "Prepare Sea Defence", "Reservas de misiles y buques para disuadir.", "Stocks of missiles and ships to deter.", mutex=("S30",), ai=aim(10, (0, "mdr_ai_hist_war_blocked = yes")))
f("S30", [["S27"]], 10, "ISR_sea_agreement", [DIP], [pp(23), stab(0.03)],
  "Negociar con Pekín", "Negotiate with Beijing", "Conversaciones bilaterales sobre lo que sí se puede compartir.", "Bilateral talks on what can be shared.", mutex=("S29",), ai=25)
f("S31", [["S29"]], 10, "blr_territorial_claims", [MIL, DIP], [claim(802), claim(816), claim(526), wargoal(802)],
  "Tomar las Spratly orientales", "Take the Eastern Spratlys", "Una operación para retirar los puestos que otros ocupan en las Spratly.", "An operation to remove the posts others hold in the Spratlys.", avail="mdr_vnm_east_sea_open = yes", ai=aim(1, (0, "mdr_ai_hist_war_blocked = yes")))
f("S32", [["S31"]], 10, "Claim_Budjak", [MIL, DIP], [claim(813), wargoal(813)],
  "Recuperar las Paracel", "Retake the Paracels", "La batalla de 1974 sigue sin olvido.", "The 1974 battle has not been forgotten.", avail="mdr_vnm_east_sea_open = yes", ai=aim(1, (0, "mdr_ai_hist_war_blocked = yes")))
f("S33", [["S28", "S30"]], 10, "focus_DEN_national_unity", [DIP, STA], [pp(29), stab(0.03)],
  "Un mar de paz", "A Sea of Peace", "La disputa se maneja sin guerra y con normas.", "The dispute is handled without war and with rules.", ai=25)

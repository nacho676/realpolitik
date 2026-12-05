# Balochistan, Sindh and the provinces: insurgency, Gwadar, Karachi, federalism, new provinces.
f("B1", [], "focus_RAJ_provincial_autonomy", [POL, STA], [idea("mdr_pak_federal_tension"), pp(11)],
  "La tensión federal", "Federal Tension",
  "Cuatro provincias muy distintas: Punjab tiene más de la mitad de la población y del ejército.",
  "Four very different provinces: Punjab has over half the population and the army.", ai=36, cost=5)
f("B2", [["B1"]], "Generic_Urban_Partisans", [STA, INT], [idea("mdr_pak_baloch_grievance"), stab(-0.02)],
  "El agravio baluche", "The Baloch Grievance",
  "Baluchistán es 44% del territorio y 5% de la población. Su gas alimenta al país, pero los pozos están en tierra pobre.",
  "Balochistan is 44% of the territory and 5% of the population. Its gas fuels the country, yet the wells sit on poor land.", ai=32)
f("B3", [["B2"]], "SER_kosovo_uprising" if False else "border_war", [MIL, INT], [fx("mdr_pak_baloch_2004"), stab(-0.04)],
  "Sui y la insurgencia de 2004", "Sui and the 2004 Insurgency",
  "El caso de Sui, el ataque a Kohlu y la muerte de Akbar Bugti en agosto de 2006 encienden la tercera insurgencia baluche.",
  "The Sui case, the Kohlu attack and Akbar Bugti's death in August 2006 spark the third Baloch insurgency.", avail="date > 2004.12.1", ai=34)
f("B4A", [["B3"]], "focus_RAJ_provincial_autonomy" if False else "focus_generic_welfare", [POL, INT], [fx("mdr_pak_aghaz_haqooq"), idea("mdr_pak_baloch_reconcile"), pp(-11)],
  "Aghaz-e-Haqooq-e-Balochistan", "Aghaz-e-Haqooq-e-Balochistan",
  "Noviembre de 2009: un paquete de empleos, regalías y regreso de exiliados.",
  "November 2009: a package of jobs, royalties and the return of exiles.", mutex=("B4B",), avail="date > 2009.11.24", ai=22)
f("B4B", [["B3"]], "Generic_Soldiers_Defense", [MIL, INT], [exp(15), idea("mdr_pak_baloch_crackdown"), pp(17)],
  "Operaciones en Baluchistán", "Operations in Balochistan",
  "Cuerpo de Fronteras y ejército en todo el territorio: rebeldes y desaparecidos.",
  "Frontier Corps and army across the territory: rebels and the disappeared.", mutex=("B4A",), ai=14)
f("B5", [["B4A", "B4B"]], "Generic_Policeman", [INT, STA], [fx("mdr_pak_levies_merge"), stab(0.02)],
  "Levies a la policía", "Levies into the Police",
  "Las fuerzas tribales de Baluchistán pasan a una policía provincial profesional.",
  "Balochistan's tribal levies merge into a professional provincial police.", avail="date > 2015.1.1", ai=14)
f("B6", [["B3"]], "Generic_Redraw_Borders", [DIP, INT], [fx("mdr_pak_missing_persons"), pp(-7)],
  "La Comisión de Desaparecidos", "The Missing Persons Commission",
  "Desde 2011 una comisión investiga miles de casos de desaparecidos baluches, pastunes y sindíes.",
  "Since 2011 a commission investigates thousands of cases of disappeared Baloch, Pashtuns and Sindhis.", avail="date > 2011.3.1", ai=18)
f("B7", [["B3"]], "Generic_Major_City", [POL], [stab(0.04), fx("mdr_pak_malik_govt")],
  "El gobierno de Malik Baloch", "The Malik Baloch Government",
  "En 2013 un nacionalista moderado de la clase media preside la provincia.", "In 2013 a moderate middle-class nationalist heads the province.", avail="date > 2013.6.7", ai=18)
f("B8", [["B7"]], "Generic_Veggies" if False else "economic_water_supply", [ECO, STA], [build(BAL, "infrastructure"), money(-0.05)],
  "Agua y caminos para Baluchistán", "Water and Roads for Balochistan",
  "Presas pequeñas, pozos y caminos que conectan los valles con Quetta.", "Small dams, wells and roads linking the valleys to Quetta.", avail="date > 2013.9.1", ai=22)
f("B9", [["B8"]], "focus_generic_commission", [POL, ECO], [fx("mdr_pak_gwadar_locals"), stab(0.03)],
  "Regalías y trabajo local en Gwadar", "Royalties and Local Jobs in Gwadar",
  "Un porcentaje de los ingresos del puerto y de Sui se queda en la provincia.", "A share of port and Sui revenue stays in the province.", avail="date > 2015.1.1", ai=20)
f("B10", [["B3"]], "Generic_Hammer_Star", [ECO, RSC], [build(BAL, "industrial_complex"), res("oil", 3, BAL)],
  "Gas de Sui y de Uch", "Sui and Uch Gas",
  "El campo de Sui da gas a medio país desde 1952; Uch lo respalda.", "The Sui field has fuelled half the country since 1952; Uch backs it up.", ai=22)
f("B11", [["B3"]], "attack_pakistan" if False else "Generic_Violent_Coup", [MIL, INT], [fx("mdr_pak_bla_designated"), ws(0.03)],
  "El BLA declarado terrorista", "The BLA Designated Terrorist",
  "En 2006 Islamabad prohíbe el Ejército de Liberación Baluche y Londres y Washington lo siguen años después.",
  "In 2006 Islamabad bans the Balochistan Liberation Army and London and Washington follow years later.", avail="date > 2006.4.1", ai=26)
f("B12", [["B11"]], "Generic_Policeman", [INT, MIL], [fx("mdr_pak_chinese_attacks"), exp(10)],
  "Ataques a chinos", "Attacks on the Chinese",
  "Consulado de Karachi (2018), Universidad de Karachi (2022) y convoyes de Gwadar: el BLA ataca el CPEC.",
  "Karachi consulate (2018), Karachi University (2022) and Gwadar convoys: the BLA targets CPEC.", avail="date > 2018.11.1", ai=26)
f("B13", [["B12"]], "border_conflict_bunker", [MIL, INT], [fx("mdr_pak_jaffar_express"), stab(-0.03), exp(10)],
  "El Jaffar Express", "The Jaffar Express",
  "Marzo de 2025: insurgentes secuestran un tren con 440 pasajeros cerca de Bolan.", "March 2025: insurgents hijack a train with 440 passengers near Bolan.", avail="date > 2025.3.11", ai=28)

# Pashtun Balochistan and Quetta
f("B14", [["B1"]], "Generic_Major_City", [ECO, STA], [build(PBAL, "infrastructure"), stab(0.02)],
  "Quetta, ciudad de montaña", "Quetta, Mountain City",
  "Aeropuerto, hospital y universidad de la capital provincial.", "Airport, hospital and university of the provincial capital.", ai=18)
f("B15", [["B14"]], "Generic_Cotton_Farming" if False else "Wheat_Industry", [ECO], [fx("mdr_pak_cropland_balochistan"), money(0.05)],
  "Manzanas, dátiles y pistachos", "Apples, Dates and Pistachios",
  "Horticultura de montaña con riego por goteo.", "Mountain horticulture with drip irrigation.", ai=14)
f("B16", [["B14"]], "Generic_Hammer_Star" if False else "focus_generic_low_cost_housing", [STA, INT], [stab(0.03), pp(11)],
  "Los hazaras de Quetta", "The Hazaras of Quetta",
  "Protección a la minoría chií, blanco de atentados desde 2003.", "Protection for the Shia minority, a target of attacks since 2003.", avail="date > 2013.1.1", ai=16)

# Sindh and Karachi
f("B20", [["B1"]], "Generic_Major_City", [ECO, STA], [build(SIND, "infrastructure"), idea("mdr_pak_karachi")],
  "Karachi, la capital económica", "Karachi, the Economic Capital",
  "Veinte millones de personas, 25% de los impuestos del país y una ciudad sin planificación.",
  "Twenty million people, 25% of the country's taxes and a city without planning.", ai=28)
f("B21", [["B20"]], "Generic_Urban_Partisans", [INT, STA], [fx("mdr_pak_karachi_violence"), stab(-0.03)],
  "La violencia de Karachi", "Karachi Violence",
  "Entre 2008 y 2013 mueren 8.000 personas en disputas entre partidos y bandas.", "Between 2008 and 2013 8,000 die in feuds between parties and gangs.", avail="date > 2008.5.1", ai=30)
f("B22A", [["B21"]], "Generic_Policeman", [INT, MLAW], [fx("mdr_pak_karachi_operation"), idea("mdr_pak_rangers")],
  "La operación de Karachi", "The Karachi Operation",
  "Los Rangers entran a la ciudad en 2013 y bajan los homicidios 90%.", "The Rangers move into the city in 2013 and homicides drop 90%.", mutex=("B22B",), avail="date > 2013.9.5", ai=22)
f("B22B", [["B21"]], "unite_the_opposition", [POL, STA], [fx("mdr_pak_mqm_pact"), party(P_MQM, 0.05)],
  "Pacto político con el MQM", "Political Deal with the MQM",
  "Se negocia con el partido de la ciudad para parar las huelgas a cambio de cargos.", "A deal with the city's party to stop strikes in exchange for posts.", mutex=("B22A",), ai=10)
f("B23", [["B22A", "B22B"]], "Generic_Railroads", [ECO, IND], [build(SIND, "infrastructure"), build(SIND, "industrial_complex")],
  "Circular de Karachi y Puerto Qasim", "Karachi Circular Railway and Port Qasim",
  "Un tren urbano y una zona industrial portuaria.", "An urban rail and a port industrial zone.", avail="date > 2014.1.1", ai=18)
f("B24", [["B20"]], "Dutch_Rijkwaterstaat" if False else "Dutch_Watermanagement", [ECO, ENV], [fx("mdr_pak_k4_water"), build(SIND, "infrastructure")],
  "Agua para Karachi: K-IV", "Water for Karachi: K-IV",
  "Un acueducto para dar más agua a una ciudad que crece sin freno.", "An aqueduct to give more water to a city growing without brakes.", ai=16)
f("B25", [["B20"]], "focus_generic_nuclear_development" if False else "nuclear_energy", [IND], [build(SIND, "industrial_complex"), pp(7)],
  "Astilleros de Karachi", "Karachi Shipyards",
  "Un astillero civil y militar para barcos de superficie y submarinos.", "A civil and military yard for surface ships and submarines.", ai=18)
f("B26", [["B1"]], "Hydro_sheep" if False else "Generic_Hammer_Star", [ECO, STA], [fx("mdr_pak_thar"), build(SIND, "industrial_complex")],
  "Thar: sequía y carbón", "Thar: Drought and Coal",
  "Agua potable por ósmosis y una mina que cambia a una región pobre.", "Drinking water by osmosis and a mine that changes a poor region.", avail="date > 2010.1.1", ai=18)
f("B27", [["B1"]], "Focus_Liberationist", [POL, STA], [idea("mdr_pak_sindhi_nationalism"), stab(-0.01)],
  "El nacionalismo sindí", "Sindhi Nationalism",
  "Jeay Sindh pide más agua, más regalías y más autonomía.", "Jeay Sindh asks for more water, more royalties and more autonomy.", ai=14)
f("B28", [["B27"]], "focus_generic_welfare", [POL, ECO], [fx("mdr_pak_nfc_sindh"), money(-0.05), stab(0.03)],
  "El Laudo del NFC", "The NFC Award",
  "En 2009 las provincias reciben 57,5% de los ingresos federales, en vez de 46%.", "In 2009 the provinces get 57.5% of federal revenue, instead of 46%.", avail="date > 2009.12.1", ai=24)

# Punjab, KPK and the new provinces
f("B30", [["B1"]], "Generic_Cotton_Farming" if False else "Wheat_Industry", [ECO], [build(CPUN, "infrastructure"), idea("mdr_pak_punjab_dominance")],
  "El peso del Punjab", "The Weight of Punjab",
  "Más de 50% de la población y la mayor parte del ejército y de la agricultura.", "Over 50% of the population and most of the army and agriculture.", ai=22)
f("B31A", [["B30"]], "focus_RAJ_punjab_autonomy", [POL], [fx("mdr_pak_south_punjab"), build(SPUN, "infrastructure")],
  "Una provincia en el Sur de Punjab", "A South Punjab Province",
  "Una provincia nueva para los hablantes de seraiki, con capital en Bahawalpur o Multan.", "A new province for Seraiki speakers, with its capital at Bahawalpur or Multan.", mutex=("B31B",), ai=aim(1.4, NOAI))
f("B31B", [["B30"]], "focus_RAJ_provincial_autonomy", [POL], [stab(0.03), idea("mdr_pak_punjab_united")],
  "Mantener Punjab unido", "Keep Punjab United",
  "Se rechaza dividir a la provincia más grande; el sur recibe una secretaría propia.", "Dividing the biggest province is rejected; the south gets its own secretariat.", mutex=("B31A",), ai=14)
f("B32", [["B30"]], "Generic_Railroads", [ECO], [build(CPUN, "industrial_complex"), money(0.05)],
  "Autopista Lahore–Islamabad", "The Lahore–Islamabad Motorway",
  "La M-2 y la M-1 hacen de Punjab un solo mercado.", "The M-2 and M-1 make Punjab a single market.", ai=18)
f("B33", [["B1"]], "Generic_Redraw_Borders", [POL, STA], [fx("mdr_pak_kpk_rename"), stab(0.03)],
  "Khyber Pakhtunkhwa", "Khyber Pakhtunkhwa",
  "Abril de 2010: la Provincia de la Frontera del Noroeste cambia de nombre.", "April 2010: the North-West Frontier Province changes its name.", avail="date > 2010.4.15", ai=26)
f("B34", [["B33"]], "focus_generic_welfare", [POL, ECO], [build(KPK, "infrastructure"), stab(0.02)],
  "Escuelas y hospitales de Peshawar", "Peshawar Schools and Hospitals",
  "Una provincia con 40 millones y poca inversión.", "A province with 40 million people and little investment.", ai=18)
f("B35", [["B33"]], "Generic_Hammer_Star", [ECO], [build(KPK, "industrial_complex"), tidea("mdr_pak_hydropower_kpk", 1825)],
  "Hidroelectricidad de Khyber Pakhtunkhwa", "Khyber Pakhtunkhwa Hydropower",
  "Tarbela, Warsak y nuevas represas de mediana escala.", "Tarbela, Warsak and new mid-sized dams.", ai=18)
f("B36", [["B33"]], "Generic_Veggies", [ECO, STA], [build(MALA, "infrastructure"), pp(7)],
  "Malakand y Swat", "Malakand and Swat",
  "Reconstrucción y turismo en el valle que sufrió la ocupación talibán de 2009.", "Reconstruction and tourism in the valley that suffered the 2009 Taliban takeover.", avail="date > 2009.8.1", ai=18)
f("B37", [["B35"]], "economic_community", [ECO], [build(GB, "infrastructure"), money(0.07)],
  "Turismo en el norte", "Tourism in the North",
  "K2, Hunza y Skardu: un millón de turistas en 2023.", "K2, Hunza and Skardu: a million tourists in 2023.", ai=14)
f("B38", [["B31A", "B31B"]], "focus_DEN_national_unity", [POL, STA], [stab(0.05), pp(23), idea("mdr_pak_federal_balance")],
  "Un federalismo equilibrado", "A Balanced Federalism",
  "Cada provincia tiene voz en el reparto, las aguas y los recursos.", "Every province has a say in revenue, water and resources.", avail="date > 2015.1.1", ai=12)
f("B39", [["B28", "B9"]], "Generic_Working_Class_Family", [ECO, STA], [stab(0.04), money(0.07)],
  "Un solo mercado nacional", "A Single National Market",
  "Carreteras, puertos y trenes que bajan costos entre provincias.", "Roads, ports and railways that cut costs between provinces.", avail="date > 2016.1.1", ai=12)

# ---- spirits ----
idea_def("mdr_pak_federal_tension", "generic_civil_unrest", {"stability_factor": -0.02, "political_power_gain": -0.03},
         "Tensión federal", "Federal Tension", "Cuatro provincias con intereses distintos.", "Four provinces with different interests.")
idea_def("mdr_pak_baloch_grievance", "generic_civil_unrest", {"stability_factor": -0.02, "political_power_gain": -0.02},
         "Agravio baluche", "Baloch Grievance", "Un territorio con recursos y poca voz.", "A territory with resources and little voice.")
idea_def("mdr_pak_baloch_reconcile", "generic_civil_support", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "Reconciliación en Baluchistán", "Balochistan Reconciliation", "Empleos, regalías y menos operaciones.", "Jobs, royalties and fewer operations.")
idea_def("mdr_pak_baloch_crackdown", "generic_repression", {"stability_factor": 0.02, "army_defence_factor": 0.02, "political_power_gain": -0.04},
         "Mano dura en Baluchistán", "Heavy Hand in Balochistan", "La fuerza reduce los ataques y alimenta los agravios.", "Force cuts attacks and feeds grievances.")
idea_def("mdr_pak_karachi", "generic_civil_unrest", {"stability_factor": -0.02, "tax_gain_multiplier_modifier": 0.03},
         "Karachi", "Karachi", "Una ciudad que paga y se desborda.", "A city that pays and overflows.")
idea_def("mdr_pak_rangers", "generic_intelligence_agency", {"stability_factor": 0.04},
         "Rangers en Karachi", "Rangers in Karachi", "Orden con uniforme en la ciudad.", "Order in uniform in the city.")
idea_def("mdr_pak_sindhi_nationalism", "generic_civil_unrest", {"stability_factor": -0.01, "political_power_gain": -0.02},
         "Nacionalismo sindí", "Sindhi Nationalism", "Reclamos de agua y regalías.", "Claims on water and royalties.")
idea_def("mdr_pak_punjab_dominance", "generic_political_reform", {"political_power_factor": 0.03, "stability_factor": -0.01},
         "Dominio del Punjab", "Punjab Dominance", "El centro político es también el militar y el agrícola.", "The political centre is also the military and farming one.")
idea_def("mdr_pak_punjab_united", "generic_civil_support", {"stability_factor": 0.02},
         "Punjab unido", "United Punjab", "Se evita una partición costosa.", "A costly split is avoided.")
idea_def("mdr_pak_hydropower_kpk", "nuclear_energy", {"productivity_growth_modifier": 0.004},
         "Hidroenergía del norte", "Northern Hydropower", "Electricidad barata de las represas.", "Cheap electricity from the dams.")
idea_def("mdr_pak_federal_balance", "constitutional_changes", {"stability_factor": 0.04, "political_power_gain": 0.03},
         "Federalismo equilibrado", "Balanced Federalism", "Cada provincia con voz.", "Every province with a say.")

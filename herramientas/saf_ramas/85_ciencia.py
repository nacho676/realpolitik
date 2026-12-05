# South Africa, science and technology branch (T): Necsa and isotopes, the PBMR, the Karoo telescopes, space, genomics, platinum and hydrogen, Antarctica.
# Runs inside make_sudafrica.py.

# ---- spirits ----
idea_def("mdr_saf_necsa", "nuclear_energy", {"research_speed_factor": 0.04, "stability_factor": 0.01},
         "Necsa y los isótopos", "Necsa and Isotopes", "El reactor SAFARI-1 produce isótopos médicos para medio mundo.", "The SAFARI-1 reactor makes medical isotopes for half the world.")
idea_def("mdr_saf_pbmr", "nuclear_power", {"research_speed_factor": 0.03, "tax_gain_multiplier_modifier": -0.02},
         "El reactor de lecho de bolas", "The Pebble Bed Reactor", "Un reactor modular de alta temperatura que nunca llegó a construirse.", "A modular high-temperature reactor that never got built.")
idea_def("mdr_saf_ska", "air_research", {"research_speed_factor": 0.06, "political_power_gain": 0.02},
         "Radiotelescopios de la Karoo", "Karoo Radio Telescopes", "MeerKAT y el Square Kilometre Array hacen de la Karoo una capital de la radioastronomía.", "MeerKAT and the Square Kilometre Array make the Karoo a capital of radio astronomy.")
idea_def("mdr_saf_salt", "air_research", {"research_speed_factor": 0.03},
         "Gran Telescopio Sudafricano", "Southern African Large Telescope", "Un telescopio óptico de diez metros en Sutherland.", "A ten-metre optical telescope at Sutherland.")
idea_def("mdr_saf_sansa", "SPYSAT_system", {"research_speed_factor": 0.04, "political_power_gain": 0.02},
         "Agencia espacial SANSA", "SANSA Space Agency", "La agencia creada en 2010 lanza satélites de observación y comunicaciones.", "The agency created in 2010 launches observation and communications satellites.")
idea_def("mdr_saf_chpc", "air_research", {"research_speed_factor": 0.04},
         "Supercomputación", "Supercomputing", "El Centro de Computación de Alto Rendimiento en Ciudad del Cabo.", "The Centre for High Performance Computing in Cape Town.")
idea_def("mdr_saf_genomics", "health_04", {"research_speed_factor": 0.03, "stability_factor": 0.01},
         "Secuenciación genómica", "Genomic Sequencing", "En noviembre de 2021 los laboratorios sudafricanos detectan la variante ómicron.", "In November 2021 South African labs detect the omicron variant.")
idea_def("mdr_saf_hysa", "hydroelectric", {"research_speed_factor": 0.03, "tax_gain_multiplier_modifier": 0.02},
         "Hidrógeno y platino", "Hydrogen and Platinum", "Celdas de combustible que usan el platino del propio país.", "Fuel cells that use the country's own platinum.")
idea_def("mdr_saf_csir", "air_research", {"research_speed_factor": 0.04, "political_power_gain": 0.01},
         "El CSIR", "The CSIR", "El Consejo de Investigación Científica e Industrial fabrica prototipos de todo tipo.", "The Council for Scientific and Industrial Research builds prototypes of all kinds.")
idea_def("mdr_saf_aims", "ukr_our_education", {"research_speed_factor": 0.03},
         "Instituto de Ciencias Matemáticas", "African Institute for Mathematical Sciences", "Un centro de posgrado fundado en Ciudad del Cabo en 2003.", "A postgraduate centre founded in Cape Town in 2003.")
idea_def("mdr_saf_undersea_cables", "economic_boom", {"productivity_growth_modifier": 0.003, "research_speed_factor": 0.02},
         "Cables submarinos", "Undersea Cables", "SEACOM y WACS conectan al país por ambas costas.", "SEACOM and WACS connect the country on both coasts.")
idea_def("mdr_saf_antarctic_base", "antarctic_research", {"research_speed_factor": 0.02, "political_power_gain": 0.02},
         "SANAE IV y Marion", "SANAE IV and Marion Island", "Bases de investigación en la Antártida y en el océano Austral.", "Research bases in Antarctica and the Southern Ocean.")
idea_def("mdr_saf_deep_mining_tech", "economic_motivated_mining", {"research_speed_factor": 0.03, "tax_gain_multiplier_modifier": 0.01},
         "Minería a gran profundidad", "Deep-Level Mining Technology", "Ascensores, refrigeración y robots para trabajar a cuatro kilómetros.", "Lifts, refrigeration and robots to work four kilometres down.")
idea_def("mdr_saf_digital_id", "secret_police", {"productivity_growth_modifier": 0.002, "political_power_gain": 0.02},
         "Identidad digital", "Digital ID", "Una tarjeta inteligente y un registro de huellas para todos los ciudadanos.", "A smart card and fingerprint registry for every citizen.")
idea_def("mdr_saf_innovation_fund", "ukr_our_education", {"research_speed_factor": 0.05, "tax_gain_multiplier_modifier": -0.01},
         "Fondo de innovación", "Innovation Fund", "Subsidios a empresas jóvenes de tecnología.", "Subsidies for young tech firms.")

# ---- nuclear and space ----
f("T1", [], 5, "uranium_processing", [RES], [idea("mdr_saf_necsa"), pp(17)],
  "Necsa y el reactor SAFARI-1", "Necsa and the SAFARI-1 Reactor",
  "Pelindaba produce molibdeno 99 para diagnóstico médico, con 20% del mercado mundial.",
  "Pelindaba produces molybdenum-99 for medical diagnosis, with 20% of the world market.", ai=40)
f("T2", [["T1"]], 10, "Eu_nuclear_power", [RES, IND], [idea("mdr_saf_pbmr"), money(-0.29)],
  "El reactor de lecho de bolas", "The Pebble Bed Reactor",
  "Entre 1999 y 2010 Pretoria gasta más de 9.000 millones de rands en un prototipo en Koeberg que se cancela.",
  "Between 1999 and 2010 Pretoria spends over 9 billion rand on a Koeberg prototype that is cancelled.", ai=30)
f("T3", [["T2"]], 10, "Generic_Public_Works", [RES], [rmidea("mdr_saf_pbmr"), money(0.13), pp(11)],
  "Cancelación del PBMR", "PBMR Cancellation",
  "En 2010 el Tesoro retira los fondos y el equipo se dispersa.",
  "In 2010 the Treasury pulls the funds and the team scatters.", avail="date > 2010.9.1", ai=40)
f("T4", [["T1"]], 10, "modern_refinery_industry", [RES, IND], [build(GAU, "industrial_complex"), tidea("mdr_saf_necsa", 1825)],
  "Isótopos y medicina nuclear", "Isotopes and Nuclear Medicine",
  "NTP Radioisotopes exporta a 60 países.",
  "NTP Radioisotopes exports to 60 countries.", ai=25)
f("T5", [["T1"]], 10, "Generic_Intelligence_Gathering", [RES], [idea("mdr_saf_sansa"), pp(17)],
  "Agencia espacial SANSA", "The SANSA Space Agency",
  "La ley de 2008 y la agencia de 2010 reúnen los programas de satélites y de observación.",
  "The 2008 law and the 2010 agency bring together the satellite and observation programmes.", avail="date > 2010.12.9", ai=30)
f("T6", [["T5"]], 10, "rocketry", [RES, AIR], [pp(17), tidea("mdr_saf_sansa", 1825)],
  "Los satélites Sumbandila y KLEOS", "The Sumbandila and KLEOS Satellites",
  "Un microsatélite de 2009 y los pequeños satélites de órbita baja de empresas sudafricanas.",
  "A 2009 microsatellite and the small low-orbit satellites of South African firms.", avail="date > 2009.9.17", ai=25)

# ---- astronomy and computing ----
f("T10", [["T1"]], 10, "Generic_Cult_of_Reason", [RES], [idea("mdr_saf_salt"), build(NCA, "infrastructure")],
  "El Gran Telescopio Sudafricano", "The Southern African Large Telescope",
  "SALT empieza a operar en 2005 desde Sutherland.",
  "SALT starts operating in 2005 from Sutherland.", avail="date > 2005.11.1", ai=30)
f("T11", [["T10"]], 10, "software_tech_park", [RES], [idea("mdr_saf_ska"), build(NCA, "infrastructure", 2)],
  "El Square Kilometre Array", "The Square Kilometre Array",
  "En 2012 la Karoo es elegida junto a Australia; MeerKAT se completa en 2018.",
  "In 2012 the Karoo is chosen alongside Australia; MeerKAT is completed in 2018.", avail="date > 2012.5.25", ai=40)
f("T12", [["T11"]], 10, "computer", [RES], [idea("mdr_saf_chpc"), tidea("mdr_saf_chpc", 1460)],
  "Supercomputación y datos", "Supercomputing and Data",
  "El CHPC sostiene la astronomía, el clima y la genómica.",
  "The CHPC supports astronomy, climate and genomics.", avail="date > 2007.5.1", ai=30)
f("T13", [["T12"]], 10, "economic_internet", [RES, ECO], [idea("mdr_saf_undersea_cables"), build(GAU, "internet_station")],
  "SEACOM, WACS y la banda ancha", "SEACOM, WACS and Broadband",
  "Dos cables submarinos nuevos bajan el costo del tráfico internacional.",
  "Two new undersea cables cut the cost of international traffic.", avail="date > 2009.7.23", ai=35)
f("T14", [["T12"]], 10, "Internet_party", [RES, POL], [idea("mdr_saf_digital_id"), pp(11)],
  "Identidad digital y gobierno electrónico", "Digital ID and E-Government",
  "Una tarjeta inteligente y trámites en línea para el Ministerio del Interior.",
  "A smart card and online services for the Home Affairs Department.", avail="date > 2013.1.1", ai=25)
f("T15", [["T11"]], 10, "aviation_industry", [RES, IND], [build(GAU, "industrial_complex"), pp(11)],
  "Industria de astronomía y óptica", "Astronomy and Optics Industry",
  "Empresas locales fabrican piezas, receptores y cables para la red de radiotelescopios.",
  "Local firms make parts, receivers and cables for the radio-telescope network.", ai=20)

# ---- health science and industry ----
f("T20", [["T1"]], 10, "mining_research", [RES, IND], [idea("mdr_saf_deep_mining_tech"), pp(11)],
  "Tecnología de minería profunda", "Deep Mining Technology",
  "La investigación aplica robots y refrigeración a las minas de oro de 4.000 metros.",
  "Research applies robots and refrigeration to the 4,000-metre gold mines.", ai=30)
f("T21", [["T20"]], 10, "hydroelectric", [RES, IND], [idea("mdr_saf_hysa"), build(GAU, "industrial_complex")],
  "Platino e hidrógeno", "Platinum and Hydrogen",
  "El programa HySA de 2008 busca usar platino en celdas de combustible y electrolizadores.",
  "The 2008 HySA programme seeks to use platinum in fuel cells and electrolysers.", avail="date > 2008.1.1", ai=30)
f("T22", [["T21"]], 10, "oil_green", [RES, ENV], [build(NCA, "renewable_energy_infra"), pp(11)],
  "Baterías y almacenamiento", "Batteries and Storage",
  "Vanadio del Transvaal para baterías de flujo y sistemas de almacenamiento.",
  "Transvaal vanadium for flow batteries and storage systems.", avail="date > 2020.1.1", ai=25)
f("T23", [["T20"]], 10, "London_Health_Academy", [RES], [idea("mdr_saf_genomics"), pp(11)],
  "Secuenciación y la ómicron", "Sequencing and Omicron",
  "Un laboratorio de Durban y otro del Cabo detectan la variante B.1.1.529 y alertan al mundo.",
  "A Durban lab and a Cape one detect the B.1.1.529 variant and alert the world.", avail="date > 2021.11.25", ai=40)
f("T24", [["T23"]], 10, "NKO_healthcare", [RES], [tidea("mdr_saf_vaccine_hub", 1460), money(0.13)],
  "Investigación de vacunas contra el VIH y la tuberculosis", "HIV and TB Vaccine Research",
  "Ensayos clínicos en Soweto y el Cabo con financiamiento internacional.",
  "Clinical trials in Soweto and the Cape with international funding.", ai=30)
f("T25", [["T20"]], 10, "Generic_Cult_of_Reason", [RES, ECO], [idea("mdr_saf_innovation_fund"), money(-0.13)],
  "Fondo de innovación", "The Innovation Fund",
  "Subsidios a empresas jóvenes de biotecnología, tecnología financiera y minería.",
  "Subsidies for young biotech, fintech and mining firms.", avail="date > 2008.1.1", ai=25)

# ---- institutions and the south ----
f("T30", [["T1"]], 10, "Generic_Cult_of_Reason", [RES], [idea("mdr_saf_csir"), build(GAU, "offices")],
  "El CSIR", "The CSIR",
  "Sus investigadores diseñan desde chalecos antibalas hasta software de tráfico.",
  "Its researchers design everything from bulletproof vests to traffic software.", ai=30)
f("T31", [["T30"]], 10, "BLR_High_quality_education", [RES], [idea("mdr_saf_aims"), pp(11)],
  "Instituto Africano de Ciencias Matemáticas", "African Institute for Mathematical Sciences",
  "El instituto de Muizenberg forma matemáticos de toda África desde 2003.",
  "The Muizenberg institute trains mathematicians from across Africa from 2003.", avail="date > 2003.9.1", ai=25)
f("T32", [["T30"]], 10, "antarctica", [RES], [idea("mdr_saf_antarctic_base"), pp(11)],
  "SANAE IV y la isla Marion", "SANAE IV and Marion Island",
  "Bases científicas en la Antártida y en las islas subantárticas.",
  "Scientific bases in Antarctica and on the sub-Antarctic islands.", ai=25)
f("T33", [["T31", "T32"]], 10, "Generic_Cult_of_Reason", [RES], [tidea("mdr_saf_research_push", 1825), pp(17)],
  "Un sistema de ciencia continental", "A Continental Science System",
  "Las agencias de investigación coordinan con la Unión Africana y los socios del BRICS.",
  "The research agencies coordinate with the African Union and BRICS partners.", ai=25)

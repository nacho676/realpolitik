# Disasters and climate branch: typhoons, earthquakes, volcanoes, floods and the climate agenda. Ties into the disasters system
# (mdr_disasters.txt: buildings mdr_early_warning_center and mdr_coastal_dikes, modifier mdr_disaster_resilience) and the climate system
# (mdr_climate.txt: mdr_pollution_factor, recycling plants). The Philippines gets about 20 typhoons a year and sits on the Ring of Fire.
idea_def("ndrrmc", "mdr_sys_fund_relief", {"mdr_disaster_resilience": 0.07, "stability_factor": 0.02},
         "Consejo nacional de riesgos (NDRRMC)", "National Disaster Council (NDRRMC)", "La ley de 2010 crea un sistema nacional con fondos para cada municipio.", "The 2010 law creates a national system with funds for every municipality.")
idea_def("project_noah", "digitalize_idea", {"mdr_disaster_resilience": 0.05, "research_speed_factor": 0.02},
         "Proyecto NOAH", "Project NOAH", "Mapas de inundación y radares Doppler desde 2012.", "Flood maps and Doppler radars since 2012.")
idea_def("pagasa_modern", "research_bonus", {"mdr_disaster_resilience": 0.04, "political_power_gain": 0.01},
         "PAGASA modernizada", "Modernised PAGASA", "Más radares, estaciones y pronóstico a 3 días.", "More radars, stations and a 3-day forecast.")
idea_def("haiyan_scar", "famine", {"stability_factor": -0.03, "consumer_goods_factor": 0.02},
         "Cicatriz de Haiyan", "Haiyan Scar", "El tifón de 2013 dejó 6.300 muertos y 4 millones sin hogar en Leyte.", "The 2013 typhoon left 6,300 dead and 4 million homeless in Leyte.")
idea_def("build_back_better", "economy_housing", {"production_speed_buildings_factor": 0.04, "mdr_disaster_resilience": 0.04},
         "Reconstruir mejor", "Build Back Better", "Casas con códigos nuevos y refugios en zonas altas.", "Houses under new codes and shelters on high ground.")
idea_def("resettlement", "farmers", {"mdr_disaster_resilience": 0.08, "stability_factor": -0.01},
         "Reubicación de comunidades", "Community Relocation", "Fuera de zonas de riesgo, lejos del trabajo, pero vivas.", "Out of risk zones, far from work, but alive.")
idea_def("sea_defences", "navy_strengthened", {"mdr_disaster_resilience": 0.09, "consumer_goods_factor": 0.01},
         "Defensas costeras duras", "Hard Coastal Defences", "Diques, rompeolas y barreras de mareas para Manila y Tacloban.", "Dikes, breakwaters and tidal barriers for Manila and Tacloban.")
idea_def("climate_commission", "energy_efficiency", {"mdr_pollution_factor": -0.04, "political_power_gain": 0.02},
         "Comisión del cambio climático", "Climate Change Commission", "Un organismo presidido por el presidente desde 2009.", "A body chaired by the president since 2009.")
idea_def("clean_air", "solar_energy", {"mdr_pollution_factor": -0.05, "consumer_goods_factor": 0.01},
         "Ley de aire limpio", "Clean Air Act", "La ley de 1999 limita emisiones de vehículos y fábricas.", "The 1999 law limits emissions from vehicles and factories.")
idea_def("manila_bay", "health_care2", {"stability_factor": 0.02, "mdr_pollution_factor": -0.03},
         "Rescate de la bahía de Manila", "Manila Bay Rescue", "La Corte Suprema ordenó limpiar la bahía en 2008.", "The Supreme Court ordered the bay cleaned in 2008.")
idea_def("plastic_policy", "energy_efficiency", {"mdr_pollution_factor": -0.04, "political_power_gain": 0.01},
         "Ley contra el plástico", "Anti-Plastic Law", "El país es el tercer contaminador marino de plástico.", "The country is the third-largest source of marine plastic.")
idea_def("renewable_act", "solar_energy", {"mdr_pollution_factor": -0.04, "consumer_goods_factor": 0.01},
         "Ley de energías renovables", "Renewable Energy Act", "La ley de 2008 ofrece incentivos para viento, sol, agua y biomasa.", "The 2008 law offers incentives for wind, solar, hydro and biomass.")
idea_def("paris_filipinas", "international_treaty2", {"mdr_pollution_factor": -0.03, "political_power_gain": 0.02},
         "Compromiso de París", "Paris Commitment", "Meta de 75% de reducción condicionada para 2030.", "A conditional 75% reduction target for 2030.")
idea_def("reef_rescue", "dutch_agriculture_idea", {"mdr_fishing_food": 3, "stability_factor": 0.01},
         "Arrecifes protegidos", "Protected Reefs", "Santuarios marinos en Tubbataha y Apo.", "Marine sanctuaries at Tubbataha and Apo.")
idea_def("mangrove", "agriculture", {"mdr_disaster_resilience": 0.04, "mdr_fishing_food": 2},
         "Manglares restaurados", "Restored Mangroves", "Un escudo vivo contra marejadas y fábrica de peces.", "A living shield against storm surge and a fish nursery.")
idea_def("insurance_pool", "tourism", {"mdr_disaster_resilience": 0.04, "tax_gain_multiplier_modifier": 0.01},
         "Fondo de seguros de catástrofe", "Catastrophe Insurance Pool", "Seguros paramétricos para municipios y agricultores.", "Parametric insurance for municipalities and farmers.")

f("D1", [], "Generic_Red_Cross", [STA], [pp(17), stab(0.02), build(MANILA, "mdr_early_warning_center")],
  "País de tifones", "A Typhoon Country",
  "Unos 20 tifones al año, 7 de ellos con tierra. Pinatubo, Mayon y Taal ya enseñaron a convivir con los volcanes.",
  "About 20 typhoons a year, 7 of them landfalling. Pinatubo, Mayon and Taal already taught the country to live with volcanoes.", ai=35)
f("D2", [["D1"]], "Generic_Morale_Bonus_Focus", [STA], [stab(0.02), pp(13)],
  "Simulacros nacionales", "National Drills",
  "Cada trimestre se practican evacuaciones de terremoto, incendio y tsunami.", "Every quarter, earthquake, fire and tsunami evacuations are practised.")
f("D3", [["D1"]], "focus_generic_commission", [STA, INT], [idea("mdr_phi_ndrrmc"), stab(0.02)],
  "Ley de Reducción de Riesgo", "Disaster Risk Reduction Act",
  "La Ley 10121 de 2010 crea el NDRRMC y reserva 5% de los ingresos locales para desastres.", "Law 10121 of 2010 creates the NDRRMC and reserves 5% of local revenue for disasters.", avail="date > 2010.5.1", ai=30)
f("D4", [["D1"]], "Generic_Transport_Helicopter", [STA, MIL], [stab(0.02), exp(5)],
  "El ejército en los desastres", "The Army in Disasters",
  "Helicópteros y camiones se organizan para entregar alimentos y rescatar.", "Helicopters and trucks organise to deliver food and rescue.")
f("D5", [["D3"]], "economic_it", [STA, RES], [idea("mdr_phi_project_noah"), build(SLUZON, "mdr_early_warning_center")],
  "Proyecto NOAH", "Project NOAH",
  "Un proyecto de la Universidad de Filipinas y el DOST pone sensores y mapas en línea para todos los ríos.", "A University of the Philippines and DOST project puts sensors and maps online for every river.", avail="date > 2012.6.1")
f("D6", [["D3"]], "air_defense", [STA, RES], [idea("mdr_phi_pagasa_modern"), build(EVIS, "mdr_early_warning_center")],
  "PAGASA modernizada", "Modernised PAGASA",
  "Radares Doppler por todo el archipiélago y un pronóstico con 72 horas de antelación.", "Doppler radars across the archipelago and a 72-hour forecast.", avail="date > 2012.1.1")
f("D7", [["D4"]], "focus_generic_field_hostpital", [STA], [stab(0.02), man(3000)],
  "Brigadas de socorro", "Relief Brigades",
  "Voluntarios, bomberos y el ejército aprenden a trabajar juntos.", "Volunteers, firefighters and the army learn to work together.")
f("D8", [["D1"]], "Generic_Barricade", [STA], ["country_event = { id = mdr_phi.11 days = 1 }"],
  "El tifón Haiyan", "Typhoon Haiyan",
  "El 8 de noviembre de 2013 el tifón más fuerte registrado en tierra destruye Tacloban.", "On 8 November 2013 the strongest typhoon ever recorded at landfall destroys Tacloban.", avail="date > 2013.11.8")
f("D9", [["D8"]], "focus_generic_low_cost_housing", [STA, ECO], [idea("mdr_phi_build_back_better"), rmidea("mdr_phi_haiyan_scar"), money(-0.07)],
  "Reconstruir mejor", "Build Back Better",
  "Un plan de 170.000 millones de pesos: casas, escuelas y centros de evacuación.", "A 170-billion-peso plan: homes, schools and evacuation centres.")
f("D10A", [["D9"]], "generic_housing", [STA, INT], [idea("mdr_phi_resettlement"), stab(-0.01), build(EVIS, "infrastructure")],
  "Zonas de peligro sin vivienda", "No-Build Danger Zones",
  "Una franja costera queda cerrada para casas: las familias se mudan tierra adentro.", "A coastal strip is closed to housing: families move inland.", mutex=("D10B",), ai=aim(15))
f("D10B", [["D9"]], "focus_generic_land_reclamation", [STA, ECO], [idea("mdr_phi_sea_defences"), money(-0.09), build(EVIS, "infrastructure")],
  "Defensas duras", "Hard Defences",
  "Diques y barreras de marea para Tacloban y la bahía de Manila.", "Dikes and tidal barriers for Tacloban and Manila Bay.", mutex=("D10A",), ai=aim(8))
f("D11", [["D10A", "D10B"]], "Generic_Public_Works", [STA], [stab(0.03), pp(19)],
  "Sistema de alerta temprana comunitario", "Community Early Warning System",
  "Sirenas, altavoces y mensajes SMS en cada barangay.", "Sirens, loudspeakers and SMS alerts in every barangay.")
f("D12", [["D1"]], "focus_generic_mountain_troops", [STA, RES], ["country_event = { id = mdr_phi.12 days = 1 }"],
  "El anillo de fuego", "The Ring of Fire",
  "Terremotos de 1990 en Luzón, 2013 en Bohol, y volcanes activos: Taal, Mayon, Pinatubo.", "Earthquakes of 1990 in Luzon, 2013 in Bohol, and active volcanoes: Taal, Mayon, Pinatubo.", avail="date > 2013.10.15")
f("D13", [["D12"]], "construct_factory", [STA, ECO], [stab(0.02), money(-0.04)],
  "Código de construcción sísmico", "Seismic Building Code",
  "Escuelas y hospitales con normas antisísmicas modernas.", "Schools and hospitals under modern earthquake rules.")
f("D14", [["D12"]], "Generic_Red_Crescent", [STA], [stab(0.02), pp(13)],
  "Vigilancia volcánica (PHIVOLCS)", "Volcano Monitoring (PHIVOLCS)",
  "Evacuaciones oportunas redujeron mucho las muertes por Mayon y Taal.", "Timely evacuations have cut deaths from Mayon and Taal a lot.")
f("D15", [["D3"]], "economic_comitee", [STA, ECO], [idea("mdr_phi_insurance_pool"), money(0.04)],
  "Seguro de catástrofes", "Catastrophe Insurance",
  "Un fondo de riesgo compartido con municipios y agricultores.", "A risk pool shared with municipalities and farmers.", avail="date > 2015.1.1")

# climate agenda
f("D20", [["D1"]], "focus_generic_commission", [ENV, POL], [idea("mdr_phi_climate_commission"), pp(17)],
  "Ley del cambio climático", "Climate Change Act",
  "La ley de 2009 crea una comisión y un plan nacional de adaptación.", "The 2009 law creates a commission and a national adaptation plan.", avail="date > 2009.10.1", ai=30)
f("D21", [["D20"]], "focus_generic_education", [ENV, ECO], [money(0.05), stab(0.02)],
  "Fondo de supervivencia del pueblo", "People's Survival Fund",
  "Dinero para que municipios pobres adapten pueblos y cultivos.", "Money for poor municipalities to adapt towns and crops.", avail="date > 2012.8.1")
f("D22", [["D20"]], "focus_generic_electrification", [ENV, ECO], [idea("mdr_phi_renewable_act"), build(NMIN, "renewable_energy_infra")],
  "Ley de energías renovables", "Renewable Energy Act",
  "La ley de 2008 da tarifas especiales para viento, sol y agua; los proyectos tardan en llegar.", "The 2008 law gives feed-in tariffs for wind, solar and hydro; projects are slow to arrive.", avail="date > 2008.12.1")
f("D23", [["D22"]], "generic_solar", [ENV, ECO], [build(MINDORO, "renewable_energy_infra"), money(-0.04)],
  "Parques solares de Luzón central", "Central Luzon Solar Parks",
  "Cientos de megavatios de energía solar en Tarlac y Nueva Écija.", "Hundreds of megawatts of solar power in Tarlac and Nueva Ecija.", avail="date > 2016.1.1")
f("D24", [["D20"]], "Generic_Naval_Treaty", [ENV, DIP], [idea("mdr_phi_paris_filipinas"), pp(19)],
  "Ratificar el Acuerdo de París", "Ratifying the Paris Agreement",
  "Filipinas ratifica en 2017 con una meta condicional de 75% de reducción para 2030.", "The Philippines ratifies in 2017 with a conditional 75% reduction target for 2030.", avail="date > 2017.3.1", ai=30)
f("D25", [["D24"]], "Generic_Outside_Aid", [ENV, DIP], [money(0.07), pp(13)],
  "Fondos climáticos internacionales", "International Climate Finance",
  "Filipinas lidera el Foro de Vulnerables al Clima y pide pagos por pérdidas y daños.", "The Philippines leads the Climate Vulnerable Forum and asks for loss-and-damage payments.")
f("D26", [["D21"]], "economic_recultivation", [ENV], [idea("mdr_phi_mangrove"), stab(0.01)],
  "Manglares y arrecifes", "Mangroves and Reefs",
  "Se restauran manglares y se protegen arrecifes como defensa natural.", "Mangroves are restored and reefs protected as natural defences.")
f("D27", [["D26"]], "Generic_Maritime", [ENV, ECO], [idea("mdr_phi_reef_rescue"), build(PALAWAN, "mdr_fishing_port")],
  "Tubbataha y Apo", "Tubbataha and Apo",
  "Santuarios marinos que mantienen la pesca y atraen buzos.", "Marine sanctuaries that keep fishing alive and attract divers.")

# pollution
f("D30", [["D1"]], "generic_resource_extr", [ENV, POL], [idea("mdr_phi_clean_air"), stab(0.02)],
  "Ley de aire limpio", "Clean Air Act",
  "La ley de 1999 prohíbe la quema abierta y limita las emisiones de los autos.", "The 1999 law bans open burning and limits car emissions.", ai=30)
f("D31", [["D30"]], "economic_water_supply", [ENV, STA], [idea("mdr_phi_manila_bay"), stab(0.02)],
  "Rescate de la bahía de Manila", "Manila Bay Rescue",
  "En 2008 la Corte ordena limpiar la bahía; 2019 arena blanca artificial en un tramo.", "In 2008 the Court orders the bay cleaned; 2019 artificial white sand on one stretch.", avail="date > 2008.12.1")
f("D32", [["D31"]], "focus_generic_land_reclamation", [ENV, STA], [stab(0.02), build(MANILA, "mdr_recycling_plant")],
  "Río Pasig y laguna de Bay", "The Pasig River and Laguna de Bay",
  "El río más sucio recibe un programa de saneamiento y drenajes.", "The dirtiest river receives a sanitation and drainage programme.")
f("D33", [["D30"]], "focus_generic_land_reclamation", [ENV, ECO], [idea("mdr_phi_plastic_policy"), build(SLUZON, "mdr_recycling_plant")],
  "Ley de residuos y plástico", "Solid Waste and Plastic Law",
  "La ley de 2000 y la de responsabilidad extendida de 2022 obligan a reciclar.", "The 2000 law and the 2022 extended producer responsibility law force recycling.", avail="date > 2000.6.1")

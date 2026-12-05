# South Africa, international standing branch (X): African renaissance, EU and US trade, non-aligned leadership, the UN Security Council, G20,
# IBSA, BRICS and its expansion, China and Russia, Ukraine, Israel at the ICJ, the 2025 G20 presidency and US tariffs.
# Runs inside make_sudafrica.py.

# ---- spirits ----
idea_def("mdr_saf_renaissance", "African_union1", {"political_power_gain": 0.04, "stability_factor": 0.01},
         "Renacimiento africano", "African Renaissance", "La doctrina de Mbeki: un continente que se gobierna y se desarrolla solo.", "Mbeki's doctrine: a continent that governs and develops itself.")
idea_def("mdr_saf_tdca", "export_economy", {"tax_gain_multiplier_modifier": 0.03, "receiving_investment_cost_modifier": -0.03},
         "Acuerdo con la Unión Europea", "EU Trade Agreement", "El acuerdo de comercio y cooperación abre el mercado europeo a 90% de las exportaciones.", "The trade and cooperation agreement opens the European market to 90% of exports.")
idea_def("mdr_saf_agoa", "trade", {"tax_gain_multiplier_modifier": 0.03, "productivity_growth_modifier": 0.002},
         "AGOA", "AGOA", "Acceso preferente al mercado estadounidense para autos, cítricos y textiles.", "Preferential access to the US market for cars, citrus and textiles.")
idea_def("mdr_saf_nam_chair", "African_union2", {"political_power_gain": 0.04, "stability_factor": 0.01},
         "Presidencia de los No Alineados", "Non-Aligned Chair", "De 1998 a 2003 Pretoria preside el movimiento.", "From 1998 to 2003 Pretoria chairs the movement.")
idea_def("mdr_saf_wssd", "greenbook", {"political_power_gain": 0.03, "stability_factor": 0.02},
         "Cumbre de Johannesburgo", "Johannesburg Summit", "En 2002 la ONU reúne a 100 jefes de Estado sobre desarrollo sostenible.", "In 2002 the UN gathers 100 heads of state on sustainable development.")
idea_def("mdr_saf_unsc_seat", "generic_diplomatic_pressure", {"political_power_gain": 0.05, "stability_factor": 0.01},
         "Banca en el Consejo de Seguridad", "UN Security Council Seat", "Pretoria ocupa un escaño no permanente en 2007, 2011 y 2019.", "Pretoria holds a non-permanent seat in 2007, 2011 and 2019.")
idea_def("mdr_saf_ibsa", "central_asian_union_idea", {"political_power_gain": 0.03, "tax_gain_multiplier_modifier": 0.02},
         "IBSA", "IBSA", "India, Brasil y Sudáfrica, tres democracias del sur global.", "India, Brazil and South Africa, three democracies of the global south.")
idea_def("mdr_saf_brics", "bricks_bank", {"political_power_gain": 0.05, "tax_gain_multiplier_modifier": 0.03, "stability_factor": 0.02},
         "Miembro de los BRICS", "BRICS Member", "En 2010 Pretoria se suma a Brasil, Rusia, India y China.", "In 2010 Pretoria joins Brazil, Russia, India and China.")
idea_def("mdr_saf_ndb", "bricks_bank", {"receiving_investment_cost_modifier": -0.05, "tax_gain_multiplier_modifier": 0.02},
         "Nuevo Banco de Desarrollo", "New Development Bank", "El banco de los BRICS financia energía y puertos africanos.", "The BRICS bank funds African power and ports.")
idea_def("mdr_saf_brics_plus", "bricks_bank", {"political_power_gain": 0.05, "stability_factor": 0.02},
         "BRICS ampliado", "BRICS Expansion", "La cumbre de Johannesburgo de 2023 invita a seis países más.", "The 2023 Johannesburg summit invites six more countries.")
idea_def("mdr_saf_china_partner", "china_factory", {"tax_gain_multiplier_modifier": 0.03, "receiving_investment_cost_modifier": -0.04, "political_power_gain": -0.01},
         "Socio principal: China", "Main Partner: China", "Más de 20% de las exportaciones va a China.", "Over 20% of exports go to China.")
idea_def("mdr_saf_russia_ties", "arm_geo_trade_idea", {"political_power_gain": 0.02, "receiving_investment_cost_modifier": 0.02},
         "Lazos con Rusia", "Ties with Russia", "Los viejos aliados de la época del exilio siguen cerca.", "The old allies from the exile years stay close.")
idea_def("mdr_saf_active_neutral", "generic_diplomatic_pressure", {"political_power_gain": 0.04, "stability_factor": 0.02, "receiving_investment_cost_modifier": 0.02},
         "Neutralidad activa", "Active Neutrality", "Ni con Moscú ni con la OTAN: mediar entre los dos.", "Neither with Moscow nor with NATO: mediate between them.")
idea_def("mdr_saf_western_tilt", "european_union_member", {"receiving_investment_cost_modifier": -0.07, "stability_factor": 0.01, "political_power_gain": -0.02},
         "Cercanía a Occidente", "Western Tilt", "Sanciones a Rusia y mayor inversión europea.", "Sanctions on Russia and more European investment.")
idea_def("mdr_saf_east_tilt", "china_factory", {"receiving_investment_cost_modifier": -0.04, "political_power_gain": 0.03, "tax_gain_multiplier_modifier": -0.02},
         "Giro al Este", "Eastern Tilt", "Ejercicios con Rusia y China y créditos de Pekín.", "Exercises with Russia and China and loans from Beijing.")
idea_def("mdr_saf_icj_case", "generic_political_pressure", {"political_power_gain": 0.04, "stability_factor": -0.01, "receiving_investment_cost_modifier": 0.03},
         "Caso ante la Corte Internacional", "ICJ Case", "En diciembre de 2023 Pretoria acusa a Israel de genocidio ante la Corte de La Haya.", "In December 2023 Pretoria accuses Israel of genocide before the Hague court.")
idea_def("mdr_saf_us_tariff", "embargo", {"tax_gain_multiplier_modifier": -0.04, "stability_factor": -0.01},
         "Aranceles de Estados Unidos", "US Tariffs", "Washington impone 30% a los productos sudafricanos en 2025.", "Washington imposes 30% on South African goods in 2025.")
idea_def("mdr_saf_g20_host", "generic_diplomatic_pressure", {"political_power_gain": 0.04, "stability_factor": 0.02},
         "Presidencia del G20", "G20 Presidency", "Primera cumbre del G20 en África, en Johannesburgo, 2025.", "The first G20 summit in Africa, in Johannesburg, 2025.")
idea_def("mdr_saf_commonwealth_active", "commonwealth_member", {"political_power_gain": 0.02, "receiving_investment_cost_modifier": -0.02},
         "Vínculos del Commonwealth", "Commonwealth Ties", "Londres sigue siendo un socio comercial y de inversión.", "London remains a trade and investment partner.")

idea_def("mdr_saf_cuban_doctors", "health_care", {"stability_factor": 0.02, "monthly_population": 0.02},
         "Médicos cubanos", "Cuban Doctors", "Un convenio sanitario con La Habana desde 1996.", "A health agreement with Havana since 1996.")

# ---- trunk ----
f("X1", [], 5, "AFR_unite_africa", [DIP], [idea("mdr_saf_renaissance"), pp(37)],
  "El renacimiento africano", "The African Renaissance",
  "Mbeki llama a un siglo africano: democracia, desarrollo y fin de los golpes.",
  "Mbeki calls for an African century: democracy, development and an end to coups.", ai=40)
f("X2", [["X1"]], 10, "ExpandTrade", [DIP, ECO], [idea("mdr_saf_tdca"), opin("GER", "mdr_saf_rel_15"), opin("FRA", "mdr_saf_rel_15"), opin("ENG", "mdr_saf_rel_15")],
  "El acuerdo con la Unión Europea", "The EU Trade Agreement",
  "El Acuerdo de Comercio, Desarrollo y Cooperación de 1999 entra en vigor en 2000 y la UE es el mayor socio.",
  "The 1999 Trade, Development and Cooperation Agreement enters force in 2000 and the EU is the largest partner.", ai=35)
f("X3", [["X1"]], 10, "SAF_commonwealth_ties", [DIP, ECO], [idea("mdr_saf_agoa"), opin("USA", "mdr_saf_rel_15"), money(0.21)],
  "AGOA con Estados Unidos", "AGOA with the United States",
  "La Ley de Crecimiento y Oportunidad de África (2000) da acceso preferente a autos, cítricos y textiles.",
  "The 2000 African Growth and Opportunity Act gives preferential access for cars, citrus and textiles.", avail="date > 2000.5.18", ai=35)
f("X4", [["X1"]], 10, "African_union_focus", [DIP], [idea("mdr_saf_nam_chair"), pp(31)],
  "Presidencia del Movimiento No Alineado", "Chair of the Non-Aligned Movement",
  "Mbeki sucede a Mandela como cabeza del movimiento desde 1998 hasta 2003.",
  "Mbeki follows Mandela as head of the movement from 1998 to 2003.", ai=30)
f("X5", [["X4"]], 10, "Generic_Intelligence_Gathering", [DIP], [idea("mdr_saf_wssd"), pp(23), stab(0.02)],
  "La cumbre de Johannesburgo", "The Johannesburg Summit",
  "En 2002 la ONU celebra en Johannesburgo la Cumbre Mundial sobre Desarrollo Sostenible.",
  "In 2002 the UN holds the World Summit on Sustainable Development in Johannesburg.", avail="date > 2002.8.26", ai=40)
f("X6", [["X4"]], 10, "ARM_peace_policy", [DIP], [pp(23), opin("RAJ", "mdr_saf_rel_15"), opin("BRA", "mdr_saf_rel_15")],
  "Conferencia de Durban contra el racismo", "Durban Conference Against Racism",
  "La conferencia de 2001 termina en tensión por Oriente Medio y la esclavitud, pero fija la agenda.",
  "The 2001 conference ends in strain over the Middle East and slavery, but sets the agenda.", avail="date > 2001.9.1", ai=25)
f("X7", [["X2"], ["X3"]], 10, "Generic_Intelligence_Gathering", [DIP], [idea("mdr_saf_unsc_seat"), pp(37)],
  "El Consejo de Seguridad", "The Security Council",
  "Sudáfrica ocupa un escaño no permanente en 2007-08, 2011-12 y 2019-20.",
  "South Africa holds a non-permanent seat in 2007-08, 2011-12 and 2019-20.", avail="date > 2006.10.16", ai=35)
f("X8", [["X4"]], 10, "african_investment", [DIP, ECO], [pp(23), opin("RAJ", "mdr_saf_rel_25"), opin("BRA", "mdr_saf_rel_25")],
  "El Grupo de los Veinte", "The G20",
  "Desde 1999 Pretoria se sienta con las veinte mayores economías.",
  "Since 1999 Pretoria sits with the twenty biggest economies.", ai=35)
f("X9", [["X8"]], 10, "FRA_coalition_of_european_kings", [DIP, ECO], [idea("mdr_saf_ibsa"), opin("RAJ", "mdr_saf_rel_25"), opin("BRA", "mdr_saf_rel_25")],
  "IBSA: India, Brasil y Sudáfrica", "IBSA: India, Brazil and South Africa",
  "El foro de 2003 une a las tres mayores democracias del sur.",
  "The 2003 forum joins the three largest democracies of the south.", avail="date > 2003.6.6", ai=35)

# ---- BRICS ----
f("X10", [["X9"], ["X7"]], 10, "ExpandTrade", [DIP, ECO], [idea("mdr_saf_brics"), opin("CHI", "mdr_saf_rel_25"), opin("SOV", "mdr_saf_rel_25"), opin("BRA", "mdr_saf_rel_15"), opin("RAJ", "mdr_saf_rel_15")],
  "Sudáfrica ingresa a los BRICS", "South Africa Joins the BRICS",
  "En diciembre de 2010 China invita a Pretoria; en abril de 2011 asiste a la cumbre de Sanya.",
  "In December 2010 China invites Pretoria; in April 2011 it attends the Sanya summit.", avail="date > 2010.12.24", ai=40)
f("X11", [["X10"]], 10, "IMFC", [DIP, ECO], [idea("mdr_saf_ndb"), money(0.37)],
  "El Nuevo Banco de Desarrollo", "The New Development Bank",
  "La cumbre de Durban 2013 funda el banco con sede en Shanghái y oficina africana en Johannesburgo.",
  "The 2013 Durban summit founds the bank headquartered in Shanghai with an African office in Johannesburg.", avail="date > 2013.3.27", ai=40)
f("X12", [["X11"]], 10, "EU_banking_new", [DIP], [idea("mdr_saf_brics_plus"), pp(37)],
  "El BRICS ampliado", "BRICS Expansion",
  "La cumbre de agosto de 2023 en Johannesburgo invita a Argentina, Egipto, Etiopía, Irán, Arabia Saudí y los Emiratos.",
  "The August 2023 Johannesburg summit invites Argentina, Egypt, Ethiopia, Iran, Saudi Arabia and the Emirates.", avail="date > 2023.8.24", ai=40)
f("X13", [["X10"]], 10, "CHI_russia_china_equal_partners", [DIP, ECO], [idea("mdr_saf_china_partner"), opin("CHI", "mdr_saf_rel_50")],
  "China, socio principal", "China, Main Partner",
  "Desde 2009 China es el primer comprador de hierro, carbón y cromo sudafricanos.",
  "Since 2009 China is the first buyer of South African iron, coal and chrome.", avail="date > 2009.1.1", ai=35)
f("X14", [["X10"]], 10, "SOV_gazprom_oil", [DIP], ["country_event = { id = mdr_saf.15 }", idea("mdr_saf_russia_ties"), opin("SOV", "mdr_saf_rel_25")],
  "Relaciones con Rusia", "Relations with Russia",
  "Moscú fue un aliado del ANC en el exilio y hoy compra armas, minerales y cumbres.",
  "Moscow was an ally of the ANC in exile and now buys weapons, minerals and summits.", ai=30)

# ---- the Ukraine fork (2022) ----
f("X20A", [["X12"]], 10, "NKO_korea_peace", [DIP], [idea("mdr_saf_active_neutral"), pp(37)],
  "Neutralidad activa en Ucrania", "Active Neutrality in Ukraine",
  "Pretoria se abstiene en la ONU, pide diálogo y envía una misión africana de paz a Kiev y Moscú en 2023.",
  "Pretoria abstains at the UN, calls for dialogue and sends an African peace mission to Kyiv and Moscow in 2023.", mutex=("X20B", "X20C"), avail="date > 2022.2.24", ai=40)
f("X21A", [["X20A"]], 10, "ARM_peace_policy", [DIP], [opin("UKR", "mdr_saf_rel_15"), opin("SOV", "mdr_saf_rel_15"), pp(23)],
  "Misión africana de paz", "African Peace Mission",
  "Seis presidentes africanos viajan en junio de 2023 con una propuesta de diez puntos.",
  "Six African presidents travel in June 2023 with a ten-point proposal.", avail="date > 2023.6.1", ai=35)
f("X20B", [["X12"]], 10, "align_to_nato", [DIP], [idea("mdr_saf_western_tilt"), opin("SOV", "mdr_saf_rel_neg_25"), opin("USA", "mdr_saf_rel_25"), opin("GER", "mdr_saf_rel_25")],
  "Sanciones a Rusia", "Sanctions on Russia",
  "Pretoria condena la invasión y se suma a las sanciones de la Unión Europea.",
  "Pretoria condemns the invasion and joins the European Union's sanctions.", mutex=("X20A", "X20C"), avail="date > 2022.2.24", ai=ahist(2))
f("X20C", [["X12"]], 10, "Generic_Army_Focus_Red02", [DIP, MIL], [idea("mdr_saf_east_tilt"), opin("SOV", "mdr_saf_rel_50"), opin("CHI", "mdr_saf_rel_50"), opin("USA", "mdr_saf_rel_neg_25"), exp(10)],
  "Ejercicios con Rusia y China", "Drills with Russia and China",
  "Como en febrero de 2023, la armada maniobra con Rusia y China frente a Durban.",
  "As in February 2023, the navy manoeuvres with Russia and China off Durban.", mutex=("X20A", "X20B"), avail="date > 2022.2.24", ai=ahist(2))

# ---- Israel, G20, tariffs, the old West ----
f("X30", [["X10"]], 10, "ISR_peace_for_iran", [DIP], [opin("PAL", "mdr_saf_rel_50"), opin("ISR", "mdr_saf_rel_neg_25"), pp(17)],
  "Palestina y el ANC", "Palestine and the ANC",
  "Para el ANC la causa palestina recuerda su propia lucha contra el apartheid.",
  "For the ANC the Palestinian cause recalls its own struggle against apartheid.", ai=30)
f("X31", [["X30"]], 10, "ARM_peace_policy", [DIP], [idea("mdr_saf_icj_case"), pp(31), opin("ISR", "mdr_saf_rel_neg_50")],
  "El caso ante la Corte de La Haya", "The Hague Court Case",
  "En diciembre de 2023 Pretoria presenta la demanda por genocidio contra Israel ante la Corte Internacional de Justicia.",
  "In December 2023 Pretoria files the genocide suit against Israel before the International Court of Justice.", avail="date > 2023.12.29", ai=35)
f("X32", [["X3"]], 10, "ExpandTrade", [DIP, ECO], ["country_event = { id = mdr_saf.16 }", idea("mdr_saf_us_tariff"), money(-0.43)],
  "Aranceles de Trump de 2025", "The 2025 Trump Tariffs",
  "Washington sube a 30% los aranceles a Sudáfrica y amenaza con sacarla de AGOA.",
  "Washington raises tariffs on South Africa to 30% and threatens to drop it from AGOA.", avail="date > 2025.4.1", ai=40)
f("X33", [["X8"], ["X32"]], 10, "African_union_focus", [DIP, ECO], [idea("mdr_saf_g20_host"), pp(37)],
  "Presidencia del G20 en 2025", "The 2025 G20 Presidency",
  "La primera cumbre africana del G20 se celebra en Johannesburgo en noviembre de 2025.",
  "The first African G20 summit is held in Johannesburg in November 2025.", avail="date > 2025.1.1", ai=40)
f("X34", [["X2"]], 10, "SAF_commonwealth_ties", [DIP, ECO], [idea("mdr_saf_commonwealth_active"), opin("ENG", "mdr_saf_rel_25")],
  "Commonwealth e inversión británica", "Commonwealth and British Investment",
  "Londres es de los mayores inversores extranjeros y destino de estudiantes sudafricanos.",
  "London is among the largest foreign investors and a destination for South African students.", ai=25)
f("X35", [["X2"]], 10, "Generic_Public_Works", [DIP, ECO], [opin("CUB", "mdr_saf_rel_25"), tidea("mdr_saf_cuban_doctors", 1825)],
  "Médicos cubanos", "Cuban Doctors",
  "Cientos de médicos e ingenieros cubanos trabajan en zonas rurales.",
  "Hundreds of Cuban doctors and engineers work in rural areas.", ai=25)

# Foreign policy branch: the United States, Canada, Latin America, Cuba and Venezuela, the UN, Europe and Asia.
# Runs inside make_mexico.py.

# ---- spirits ----
idea_def("mdr_mex_enchilada", "USA_USAID", {"political_power_gain": 0.03, "tax_gain_multiplier_modifier": 0.02},
         "La enchilada completa", "The Whole Enchilada", "Fox y Bush hablan de acuerdos migratorios, energéticos y de seguridad en un solo paquete.", "Fox and Bush talk of migration, energy and security deals in a single package.")
idea_def("mdr_mex_911", "generic_protest", {"stability_factor": -0.01, "tax_gain_multiplier_modifier": -0.02},
         "Después del 11 de septiembre", "After 9/11", "Washington se olvida de México para concentrarse en la guerra contra el terrorismo.", "Washington forgets Mexico to focus on the war on terror.")
idea_def("mdr_mex_spp", "international_bankers", {"tax_gain_multiplier_modifier": 0.02, "productivity_growth_modifier": 0.002},
         "Alianza para la Seguridad y la Prosperidad", "Security and Prosperity Partnership", "Mexico, Estados Unidos y Canadá coordinan seguridad y reglas comerciales desde 2005.", "Mexico, the United States and Canada coordinate security and trade rules from 2005.")
idea_def("mdr_mex_iraq_no", "democracy", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "No a la guerra de Irak", "No to the Iraq War", "En 2003 México, miembro del Consejo de Seguridad, vota en contra de la resolución estadounidense.", "In 2003 Mexico, a Security Council member, votes against the American resolution.")
idea_def("mdr_mex_trump_visit", "generic_protest", {"stability_factor": -0.02, "political_power_gain": -0.02},
         "La visita de Trump", "The Trump Visit", "La invitación a un candidato que insultó a los mexicanos cuesta caro al presidente.", "The invitation to a candidate who insulted Mexicans costs the president dearly.")
idea_def("mdr_mex_remain_ally", "USA_USAID", {"tax_gain_multiplier_modifier": 0.03, "stability_factor": 0.01},
         "Socio integral de Estados Unidos", "Full Partner of the United States", "Comercio, seguridad e inteligencia, con Estados Unidos como aliado clave.", "Trade, security and intelligence, with the United States as the key ally.")
idea_def("mdr_mex_canada", "canadian_democracy", {"tax_gain_multiplier_modifier": 0.02, "productivity_growth_modifier": 0.001},
         "Alianza con Canadá", "Partnership With Canada", "Un programa de trabajadores agrícolas y minería canadiense en México.", "A farmworker programme and Canadian mining in Mexico.")
idea_def("mdr_mex_celac", "generic_trade", {"political_power_gain": 0.03, "stability_factor": 0.01},
         "Liderazgo en CELAC", "CELAC Leadership", "México preside la Comunidad de Estados Latinoamericanos y Caribeños en 2020.", "Mexico presides over the Community of Latin American and Caribbean States in 2020.")
idea_def("mdr_mex_cuba_ties", "national_unity", {"political_power_gain": 0.02, "stability_factor": 0.01},
         "Relaciones con Cuba", "Relations With Cuba", "México es de los pocos países que nunca rompió con La Habana.", "Mexico is one of the few countries that never broke with Havana.")
idea_def("mdr_mex_cuba_crisis", "generic_protest", {"stability_factor": -0.01, "political_power_gain": -0.01},
         "Comes y te vas", "Comes y te vas", "En 2002 Fox pide a Fidel Castro que se retire de una cumbre antes de llegar Bush.", "In 2002 Fox asks Fidel Castro to leave a summit before Bush arrives.")
idea_def("mdr_mex_venezuela_crisis", "generic_protest", {"stability_factor": -0.01},
         "Roces con Venezuela", "Spats With Venezuela", "Fox y Chávez retiran embajadores en 2005.", "Fox and Chávez recall ambassadors in 2005.")
idea_def("mdr_mex_asylum", "democracy", {"political_power_gain": 0.02, "stability_factor": 0.01},
         "Tradición de asilo", "Asylum Tradition", "México da refugio a Evo Morales y otros políticos expulsados.", "Mexico gives refuge to Evo Morales and other expelled politicians.")
idea_def("mdr_mex_un_seat", "democracy", {"political_power_gain": 0.03},
         "Asiento en el Consejo de Seguridad", "Security Council Seat", "México ocupa un lugar no permanente en 2002-03 y 2009-10.", "Mexico holds a non-permanent seat in 2002-03 and 2009-10.")
idea_def("mdr_mex_g20", "international_bankers", {"political_power_gain": 0.03, "tax_gain_multiplier_modifier": 0.01},
         "Cumbre del G20 en Los Cabos", "G20 Summit at Los Cabos", "México preside el G20 en 2012.", "Mexico presides over the G20 in 2012.")
idea_def("mdr_mex_cop16", "rainforest", {"political_power_gain": 0.02, "stability_factor": 0.01},
         "Cumbre del clima en Cancún", "Climate Summit in Cancún", "La COP16 de 2010 rescata el proceso de la ONU tras el fracaso de Copenhague.", "The 2010 COP16 rescues the UN process after the Copenhagen failure.")
idea_def("mdr_mex_eu_ties", "generic_trade", {"tax_gain_multiplier_modifier": 0.02, "political_power_gain": 0.01},
         "Asociación estratégica con la UE", "EU Strategic Association", "Cumbres y un tratado modernizado con Europa.", "Summits and a modernised treaty with Europe.")
idea_def("mdr_mex_china_ties", "generic_trade", {"tax_gain_multiplier_modifier": 0.02, "stability_factor": -0.005},
         "Dependencia de China", "Dependence on China", "Insumos chinos en las fábricas mexicanas y un déficit comercial creciente.", "Chinese inputs in Mexican factories and a growing trade deficit.")
idea_def("mdr_mex_wto_china", "generic_trade", {"tax_gain_multiplier_modifier": -0.01, "political_power_gain": 0.01},
         "Aranceles a China", "Tariffs on China", "En 2024 México sube aranceles a productos chinos para alinearse con Washington.", "In 2024 Mexico raises tariffs on Chinese goods to align with Washington.")
idea_def("mdr_mex_neutral_ukraine", "national_unity", {"political_power_gain": 0.02, "stability_factor": 0.01},
         "Neutralidad ante Ucrania", "Neutrality Over Ukraine", "México condena la invasión pero no manda armas ni impone sanciones.", "Mexico condemns the invasion but sends no arms and imposes no sanctions.")
idea_def("mdr_mex_rapprochement_us", "USA_USAID", {"political_power_gain": 0.02, "stability_factor": 0.02},
         "Reencuentro con Washington", "Rapprochement With Washington", "Con un nuevo presidente estadounidense, se reabre el diálogo.", "With a new American president, dialogue reopens.")
idea_def("mdr_mex_security_pact", "USA_USAID", {"army_org_factor": 0.02, "stability_factor": 0.01},
         "Acuerdo bicentenario de seguridad", "Bicentennial Security Framework", "Reemplaza a la Iniciativa Mérida con un enfoque de salud pública y menos armas ilegales.", "Replaces the Mérida Initiative with a public-health approach and fewer illegal arms.")
idea_def("mdr_mex_sovereignty", "legacy_of_the_revolution", {"political_power_gain": 0.03, "stability_factor": 0.02},
         "Soberanía nacional", "National Sovereignty", "México defiende su derecho a decidir sin intromisión del vecino.", "Mexico defends its right to decide without the neighbour's meddling.")
idea_def("mdr_mex_latin_union", "generic_trade", {"political_power_gain": 0.03, "tax_gain_multiplier_modifier": 0.02},
         "Unión latinoamericana", "Latin American Union", "Un bloque político y económico de América Latina y el Caribe.", "A political and economic bloc of Latin America and the Caribbean.")
idea_def("mdr_mex_oecd", "international_bankers", {"tax_gain_multiplier_modifier": 0.02, "political_power_gain": 0.01},
         "Miembro de la OCDE", "OECD Member", "Primer país latinoamericano en el club de economías avanzadas, desde 1994.", "First Latin American country in the club of advanced economies, since 1994.")

# ---- United States ----
f("U1", [], 5, "ExpandTrade", [DIP, FOR], [idea("mdr_mex_oecd"), pp(19)],
  "Un vecino y un socio", "A Neighbour and a Partner", "80% de las exportaciones va a Estados Unidos. La relación define casi toda la política exterior.",
  "80% of exports go to the United States. The relationship defines nearly all of foreign policy.", ai=40)
f("U2", [["U1"]], 10, "ExpandTrade", [DIP, FOR], [idea("mdr_mex_enchilada"), opin("USA", "mdr_mex_rel_15")],
  "La enchilada completa", "The Whole Enchilada", "En 2001 Fox y Bush hablan de abrir la frontera, regularizar migrantes y compartir energía.",
  "In 2001 Fox and Bush talk of opening the border, regularising migrants and sharing energy.", avail="date > 2000.12.1", ai=50)
f("U3", [["U2"]], 10, "general_strike", [DIP, FOR], [idea("mdr_mex_911"), opin("USA", "mdr_mex_rel_neg_15")],
  "El 11 de septiembre y el olvido", "9/11 and the Neglect", "Días después de la cumbre, Washington pone la seguridad en el centro y México queda atrás.",
  "Days after the summit, Washington puts security first and Mexico falls behind.", avail="date > 2001.9.11", ai=50)
f("U4", [["U3"]], 10, "Generic_Sun_Tzu", [DIP, FOR], [idea("mdr_mex_iraq_no"), opin("USA", "mdr_mex_rel_neg_25"), pp(29)],
  "El voto contra la guerra de Irak", "The Vote Against the Iraq War", "En marzo de 2003 México niega su voto en el Consejo de Seguridad a la guerra.",
  "In March 2003 Mexico denies the war its vote in the Security Council.", avail="date > 2003.1.1", ai=60)
f("U5", [["U4"]], 10, "diplomatic_treaty", [DIP, FOR], [idea("mdr_mex_spp"), opin("USA", "mdr_mex_rel_25"), opin("CAN", "mdr_mex_rel_15")],
  "Alianza para la Seguridad y la Prosperidad", "Security and Prosperity Partnership", "En 2005 Fox, Bush y Martin firman la ASPAN en Waco, Texas.",
  "In 2005 Fox, Bush and Martin sign the SPP in Waco, Texas.", avail="date > 2005.3.1", ai=50)
f("U6", [["U5"]], 10, "align_to_nato", [DIP, FOR], [opin("USA", "mdr_mex_rel_15"), exp(10)],
  "Cooperación de inteligencia", "Intelligence Cooperation", "Un centro compartido para vigilar tráfico de armas, drogas y dinero.",
  "A shared centre to monitor arms, drug and money flows.", avail="date > 2008.1.1", ai=45)
f("U7", [["U6"]], 10, "focus_generic_american_investments", [DIP, ECO], [opin("USA", "mdr_mex_rel_15"), money(0.07)],
  "Consejo de Alto Nivel con Obama", "High-Level Council With Obama", "Dos presidentes que se reúnen cada año para coordinar comercio y seguridad.",
  "Two presidents who meet each year to coordinate trade and security.", avail="date > 2009.1.20", ai=45)
f("U8", [["U7"]], 10, "Generic_Secret_Meeting", [DIP, FOR], [idea("mdr_mex_trump_visit"), pp(-23)],
  "Trump en Los Pinos, 2016", "Trump at Los Pinos, 2016", "Peña Nieto recibe al candidato que dijo que México manda violadores. Se hunde en las encuestas.",
  "Peña Nieto receives the candidate who said Mexico sends rapists. His polls collapse.", avail="date > 2016.8.1", ai=45)
f("U9", [["U8"]], 10, "Generic_Barricade", [DIP, FOR], [ev(12, 3), opin("USA", "mdr_mex_rel_neg_25"), stab(-0.02), pp(13)],
  "El muro y la renegociación", "The Wall and the Renegotiation", "Trump exige renegociar el TLCAN y que México pague el muro.",
  "Trump demands the renegotiation of NAFTA and that Mexico pay for the wall.", avail="date > 2017.1.20", ai=45)
f("U10", [["U9"]], 10, "Generic_Secret_Meeting", [DIP, FOR], [opin("USA", "mdr_mex_rel_15"), idea("mdr_mex_remain_ally")],
  "Reencuentro tras la elección de 2018", "Reunion After the 2018 Election", "López Obrador y Trump se entienden mejor de lo que se esperaba.",
  "López Obrador and Trump get along better than expected.", avail="date > 2018.12.1", ai=aim(40, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("U11", [["U10"]], 10, "Generic_Naval_Treaty", [DIP, FOR], [idea("mdr_mex_rapprochement_us"), opin("USA", "mdr_mex_rel_15")],
  "Biden y el diálogo de alto nivel", "Biden and the High-Level Dialogue", "Cumbres de líderes y un nuevo marco de seguridad en 2021.",
  "Leaders' summits and a new security framework in 2021.", avail="date > 2021.1.20", ai=45)
f("U12", [["U11"]], 10, "MEX_Reform_police_training", [DIP, FOR], [idea("mdr_mex_security_pact")],
  "Marco Bicentenario", "Bicentennial Framework", "Sustituye a la Iniciativa Mérida con un enfoque de salud pública y control de armas.",
  "Replaces the Mérida Initiative with a public-health approach and arms control.", avail="date > 2021.10.1", ai=40)
f("U13", [["U12"]], 10, "Trade_with_the_east", [DIP, ECO], [money(0.07), opin("USA", "mdr_mex_rel_15")],
  "Reforzar las cadenas de suministro", "Strengthening Supply Chains", "Un plan con Washington para traer fábricas de Asia a Norteamérica.",
  "A plan with Washington to bring factories from Asia to North America.", avail="date > 2022.1.1", ai=40)
f("U14", [["U13"]], 10, "Generic_Redraw_Borders", [DIP, FOR], [ev(16, 3), tidea("mdr_mex_tariff_pressure", 365), stab(-0.02)],
  "Aranceles de 2025", "The 2025 Tariffs", "Estados Unidos impone aranceles generales y México negocia exenciones.",
  "The United States imposes across-the-board tariffs and Mexico negotiates exemptions.", avail="date > 2025.2.1", ai=45)
f("U15", [["U14"]], 10, "Generic_Secret_Meeting", [DIP, FOR], [opin("USA", "mdr_mex_rel_15"), pp(23), money(0.05)],
  "Revisión del T-MEC, 2026", "USMCA Review, 2026", "El tratado se revisa a seis años de su entrada en vigor.",
  "The treaty is reviewed six years after taking effect.", avail="date > 2026.1.1", ai=50)

# ---- Canada, Latin America, Cuba, Venezuela ----
f("U16", [["U1"]], 10, "Generic_Canada", [DIP, ECO], [idea("mdr_mex_canada"), opin("CAN", "mdr_mex_rel_25")],
  "Canadá, el tercer socio", "Canada, the Third Partner", "Trabajadores agrícolas temporales y mineras canadienses en el norte.",
  "Seasonal farmworkers and Canadian mining firms in the north.", ai=35)
f("U17", [["U16"]], 10, "Generic_Public_Works", [DIP, FOR], [opin("CAN", "mdr_mex_rel_15"), money(0.05)],
  "Cumbre de Líderes de América del Norte", "North American Leaders' Summit", "Los tres presidentes se reúnen para coordinar clima, energía y seguridad.",
  "The three presidents meet to coordinate climate, energy and security.", avail="date > 2005.3.1", ai=30)
f("U18", [["U1"]], 10, "focus_ARG_pan_american_cooperation", [DIP, FOR], [opin("COL", "mdr_mex_rel_15"), opin("PRU", "mdr_mex_rel_15"), opin("CHL", "mdr_mex_rel_15")],
  "Grupo de Río y Cumbres Iberoamericanas", "Rio Group and Ibero-American Summits", "México participa en todos los foros latinoamericanos.",
  "Mexico takes part in all Latin American forums.", ai=40)
f("U19", [["U18"]], 10, "Latin_Popular_Union", [DIP, FOR], [idea("mdr_mex_celac"), opin("BRA", "mdr_mex_rel_15"), opin("ARG", "mdr_mex_rel_15")],
  "CELAC", "CELAC", "En 2011 nace la Comunidad de Estados Latinoamericanos y Caribeños; México la preside en 2020.",
  "In 2011 the Community of Latin American and Caribbean States is born; Mexico presides in 2020.", avail="date > 2011.2.1", ai=40)
f("U20", [["U1"]], 10, "MEX_Befriend_Cuba", [DIP, FOR], [idea("mdr_mex_cuba_ties"), opin("CUB", "mdr_mex_rel_15")],
  "Relaciones con Cuba", "Relations With Cuba", "México nunca rompió con La Habana, ni siquiera durante la Guerra Fría.",
  "Mexico never broke with Havana, not even during the Cold War.", ai=35)
f("U21", [["U20"]], 10, "general_strike", [DIP, FOR], [tidea("mdr_mex_cuba_crisis", 1095), opin("CUB", "mdr_mex_rel_neg_15"), opin("USA", "mdr_mex_rel_15")],
  "Comes y te vas", "Comes y te vas", "El incidente de Monterrey de 2002 enfría la relación con Fidel Castro.",
  "The 2002 Monterrey incident cools the relationship with Fidel Castro.", avail="date > 2002.3.1", ai=45)
f("U22", [["U21"]], 10, "Generic_Secret_Meeting", [DIP, FOR], [opin("CUB", "mdr_mex_rel_25"), money(0.05)],
  "Deshielo de Obama y La Habana", "Obama and Havana Thaw", "Después de 2014, México vuelve a ser socio de la isla.",
  "After 2014, Mexico is again a partner of the island.", avail="date > 2014.12.17", ai=35)
f("U23", [["U20"]], 10, "Efficient_Oil_Production_Focus_Icon_V2", [DIP, ECO], [opin("VEN", "mdr_mex_rel_15"), opin("CUB", "mdr_mex_rel_15"), money(0.05)],
  "Petróleo para el Caribe", "Oil for the Caribbean", "Pacto de San José: México y Venezuela surten crudo a Centroamérica y el Caribe.",
  "San José Pact: Mexico and Venezuela supply crude to Central America and the Caribbean.", ai=30)
f("U24", [["U18"]], 10, "Generic_Secret_Meeting", [DIP, FOR], [tidea("mdr_mex_venezuela_crisis", 1095), opin("VEN", "mdr_mex_rel_neg_15")],
  "Fox y Chávez", "Fox and Chávez", "Un intercambio de insultos en 2005 acaba con embajadores retirados.",
  "An exchange of insults in 2005 ends with ambassadors recalled.", avail="date > 2005.11.1", ai=40)
f("U25", [["U19"]], 10, "Generic_Liberty_Calling", [DIP, FOR], [idea("mdr_mex_asylum"), opin("BOL", "mdr_mex_rel_15")],
  "Asilo a Evo Morales", "Asylum for Evo Morales", "En 2019 México da refugio a Evo Morales tras su caída.",
  "In 2019 Mexico gives refuge to Evo Morales after his fall.", avail="date > 2019.11.1", ai=aim(30, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("U26", [["U25"]], 10, "Generic_Naval_Treaty", [DIP, FOR], [opin("PRU", "mdr_mex_rel_neg_15"), pp(-13)],
  "Disputa con Perú por Castillo", "Dispute With Peru Over Castillo", "México acoge a la familia de Castillo y Lima retira a su embajador.",
  "Mexico shelters Castillo's family and Lima recalls its ambassador.", avail="date > 2022.12.1", ai=aim(25, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("U27", [["U26"]], 10, "Generic_Naval_Treaty", [DIP, FOR], [opin("ECU", "mdr_mex_rel_neg_25"), pp(-13)],
  "La embajada en Quito", "The Embassy in Quito", "En 2024 Ecuador irrumpe en la embajada mexicana y se rompen las relaciones.",
  "In 2024 Ecuador storms the Mexican embassy and relations are broken.", avail="date > 2024.4.1", ai=aim(25, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))

# ---- multilateral, Europe, Asia ----
f("U28", [["U1"]], 10, "focus_generic_conference", [DIP, FOR], [idea("mdr_mex_un_seat"), pp(23)],
  "Asiento en el Consejo de Seguridad", "Security Council Seat", "México ocupa un lugar no permanente en 2002-03 y 2009-10.",
  "Mexico holds a non-permanent seat in 2002-03 and 2009-10.", avail="date > 2001.12.1", ai=40)
f("U29", [["U28"]], 10, "BRA_reforest_amazon", [DIP, ENV], [idea("mdr_mex_cop16"), pp(19)],
  "Cumbre del clima en Cancún", "Climate Summit in Cancún", "La COP16 de 2010 salva el proceso climático de la ONU.",
  "The 2010 COP16 saves the UN climate process.", avail="date > 2010.11.1", ai=40)
f("U30", [["U28"]], 10, "focus_generic_conference", [DIP, FOR], [idea("mdr_mex_g20"), pp(23)],
  "G20 en Los Cabos", "G20 at Los Cabos", "México preside el G20 en 2012.",
  "Mexico presides over the G20 in 2012.", avail="date > 2012.6.1", ai=40)
f("U31", [["U1"]], 10, "European_Society", [DIP, ECO], [idea("mdr_mex_eu_ties"), opin("SPR", "mdr_mex_rel_15"), opin("FRA", "mdr_mex_rel_15"), opin("GER", "mdr_mex_rel_15")],
  "Asociación estratégica con Europa", "Strategic Association With Europe", "En 2008 México y la UE firman una asociación con cumbres periódicas.",
  "In 2008 Mexico and the EU sign an association with periodic summits.", avail="date > 2008.1.1", ai=40)
f("U32", [["U31"]], 10, "focus_generic_democratic_europe", [DIP, ECO], [money(0.07), opin("ENG", "mdr_mex_rel_15"), opin("ITA", "mdr_mex_rel_15")],
  "Tratado modernizado UE-México", "Modernised EU-Mexico Treaty", "Un nuevo acuerdo con reglas de origen, servicios y compras públicas.",
  "A new agreement with rules of origin, services and public procurement.", avail="date > 2018.4.1", ai=40)
f("U33", [["U1"]], 10, "Generic_Imperial_China_Diplomacy", [DIP, ECO], [idea("mdr_mex_china_ties"), opin("CHI", "mdr_mex_rel_15")],
  "China, el segundo proveedor", "China, the Second Supplier", "Insumos chinos que alimentan las maquiladoras y un déficit comercial récord.",
  "Chinese inputs that feed the maquiladoras and a record trade deficit.", ai=30)
f("U34", [["U33"]], 10, "Generic_Intelligence_Gathering", [DIP, ECO], [idea("mdr_mex_wto_china"), opin("CHI", "mdr_mex_rel_neg_15"), opin("USA", "mdr_mex_rel_15")],
  "Aranceles a productos chinos", "Tariffs on Chinese Goods", "En 2024 y 2025 México sube aranceles a China para alinearse con Washington.",
  "In 2024 and 2025 Mexico raises tariffs on China to align with Washington.", avail="date > 2024.8.1", ai=40)
f("U35", [["U1"]], 10, "Generic_Republican_Japanese_Diplomacy", [DIP, ECO], [opin("JAP", "mdr_mex_rel_15"), opin("KOR", "mdr_mex_rel_15"), money(0.05)],
  "Japón y Corea del Sur en México", "Japan and South Korea in Mexico", "Autos, partes y electrónica de Asia fabricados en México.",
  "Asian cars, parts and electronics built in Mexico.", ai=35)
f("U36", [["U28"]], 10, "diplomatic_treaty", [DIP, FOR], [idea("mdr_mex_neutral_ukraine"), pp(23)],
  "Neutralidad ante Ucrania", "Neutrality Over Ukraine", "México condena la invasión de 2022, pero no manda armas ni sanciona.",
  "Mexico condemns the 2022 invasion, but sends no arms and imposes no sanctions.", avail="date > 2022.2.24", ai=45)
f("U37", [["U36"]], 10, "Generic_Red_Cross", [DIP, FOR], [pp(19), opin("ISR", "mdr_mex_rel_neg_15")],
  "Postura ante Gaza", "Position on Gaza", "México pide el alto el fuego y reconoce a Palestina como Estado observador.",
  "Mexico calls for a ceasefire and recognises Palestine as an observer state.", avail="date > 2023.10.8", ai=aim(25, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("U38", [["U28", "U19"]], 10, "diplomatic_treaty", [DIP, FOR], [idea("mdr_mex_sovereignty"), pp(29)],
  "Doctrina Estrada y soberanía", "The Estrada Doctrine and Sovereignty", "México no juzga a gobiernos extranjeros: tradición que se defiende ante cualquier injerencia.",
  "Mexico does not judge foreign governments: a tradition defended against any interference.", ai=35)
f("U39", [["U38"]], 15, "Latin_Popular_Union", [DIP, FOR], [idea("mdr_mex_latin_union"), opin("COL", "mdr_mex_rel_25"), opin("BRA", "mdr_mex_rel_25")],
  "Bloque latinoamericano", "A Latin American Bloc", "Cooperación política y económica sin Estados Unidos ni Canadá.",
  "Political and economic cooperation without the United States or Canada.", ai=aim(25, (0.1, "mdr_ai_hist_war_blocked = yes")))

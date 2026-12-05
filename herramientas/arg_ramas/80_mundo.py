# Foreign policy branch (X): Mercosur and Brazil, the neighbours, the United States, China, Russia, Iran and AMIA, the West under Milei.
# Runs inside make_argentina.py.
idea_def("mdr_arg_mercosur_vivo", "mercosur_trade", {"productivity_growth_modifier": 0.004, "tax_gain_multiplier_modifier": 0.02},
         "Mercosur", "Mercosur", "Arancel común y mercado de 250 millones: Brasil es el primer socio.", "Common tariff and a market of 250 million: Brazil is the first partner.")
idea_def("mdr_arg_consenso_ba", "mercosur_people", {"stability_factor": 0.02, "political_power_gain": 0.03},
         "Eje Buenos Aires–Brasilia", "Buenos Aires–Brasília Axis", "Lula y Kirchner coordinan posiciones frente al FMI y los Estados Unidos.", "Lula and Kirchner coordinate positions against the IMF and the United States.")
idea_def("mdr_arg_no_alca", "mercosur_member", {"political_power_gain": 0.03, "receiving_investment_cost_modifier": 0.02},
         "No al ALCA", "No to the FTAA", "El área de libre comercio hemisférica se entierra en Mar del Plata.", "The hemispheric free trade area is buried in Mar del Plata.")
idea_def("mdr_arg_unasur", "mercosur_education", {"political_power_gain": 0.03, "stability_factor": 0.01},
         "Unasur y CELAC", "Unasur and CELAC", "Foros sudamericanos y latinoamericanos sin Estados Unidos ni Canadá.", "South and Latin American forums without the United States or Canada.")
idea_def("mdr_arg_papeleras", "generic_protest", {"stability_factor": -0.02, "political_power_gain": 0.02},
         "Conflicto de las papeleras", "The Pulp Mills Dispute", "Los vecinos de Gualeguaychú cortan el puente con Uruguay por la planta de celulosa.", "Gualeguaychú residents block the bridge with Uruguay over the pulp mill.")
idea_def("mdr_arg_aliado_eeuu", "generic_partnership", {"army_org_factor": 0.02, "receiving_investment_cost_modifier": -0.03},
         "Aliado extra-OTAN", "Major Non-NATO Ally", "Cooperación militar y compras de equipos de origen estadounidense.", "Military cooperation and purchases of US-made equipment.")
idea_def("mdr_arg_china_socio", "chi_chinese_support", {"productivity_growth_modifier": 0.004, "political_power_gain": -0.02},
         "Socio estratégico de China", "Strategic Partner of China", "Soja, litio y una estación espacial a cambio de swaps e inversión.", "Soy, lithium and a space station in exchange for swaps and investment.")
idea_def("mdr_arg_swap_china", "bricks_bank", {"receiving_investment_cost_modifier": -0.03, "stability_factor": 0.02},
         "Swap con el banco central chino", "Chinese Central Bank Swap", "70.000 millones de yuanes para reforzar las reservas.", "70 billion yuan to prop up reserves.")
idea_def("mdr_arg_g20", "generic_partnership", {"political_power_gain": 0.04, "stability_factor": 0.01},
         "Presidencia del G20", "G20 Presidency", "Buenos Aires recibe a los líderes del mundo en 2018.", "Buenos Aires receives world leaders in 2018.")
idea_def("mdr_arg_occidente", "european_union_member", {"receiving_investment_cost_modifier": -0.03, "political_power_gain": 0.03},
         "Alineamiento con Occidente", "Alignment With the West", "Estados Unidos e Israel como socios principales en política exterior.", "The United States and Israel as main foreign-policy partners.")
idea_def("mdr_arg_amia", "generic_corruption", {"stability_factor": -0.02, "political_power_gain": -0.02},
         "La causa AMIA", "The AMIA Case", "El atentado de 1994 a la mutual judía, sin condenas ni respuestas.", "The 1994 bombing of the Jewish community centre, with no convictions or answers.")
idea_def("mdr_arg_bloque_rival", "generic_diplomatic_pressure", {"political_power_gain": 0.02, "stability_factor": -0.01},
         "Rivalidad con Brasil", "Rivalry With Brazil", "Dos gigantes del Cono Sur que compiten por el liderazgo.", "Two Southern Cone giants competing for leadership.")

f("X1", [], 5, "focus_ARG_south_american_unity", [DIP], [idea("mdr_arg_mercosur_vivo"), opin("BRA", "mdr_arg_rel_15")],
  "Mercosur y el Cono Sur", "Mercosur and the Southern Cone", "Desde 1991 el país integra con Brasil, Paraguay y Uruguay el mayor bloque comercial de la región.",
  "Since 1991 the country has integrated with Brazil, Paraguay and Uruguay in the region's biggest trading bloc.", ai=40)
h("X2", [["X1"]], "focus_ARG_the_buenos_aires_conference", [DIP, ECO], [pp(17), opin("BRA", "mdr_arg_rel_15")],
  "El relanzamiento del Mercosur", "The Relaunch of Mercosur", "En 2000 se busca recuperar el comercio tras la devaluación de Brasil de 1999.",
  "In 2000 efforts aim to recover trade after Brazil's 1999 devaluation.", avail="date > 2000.6.1", ai=35)
h("X3", [["X2"]], "Generic_Conquistador", [DIP], [pp(11), stab(0.01)],
  "El Protocolo de Olivos", "The Olivos Protocol", "En 2002 el bloque crea un tribunal permanente de revisión para resolver disputas.",
  "In 2002 the bloc creates a permanent review tribunal to settle disputes.", avail="date > 2002.2.18", ai=30)
h("X4", [["X3"]], "focus_ARG_south_american_unity", [DIP], [idea("mdr_arg_consenso_ba"), opin("BRA", "mdr_arg_rel_25")],
  "El Consenso de Buenos Aires", "The Buenos Aires Consensus", "En octubre de 2003 Lula y Kirchner firman un documento que critica las recetas del FMI.",
  "In October 2003 Lula and Kirchner sign a document criticising IMF recipes.", avail="date > 2003.10.16", ai=35)
h("X5", [["X4"]], "Generic_Liberty_Calling", [DIP, POL], [idea("mdr_arg_no_alca"), pp(29), opin("USA", "mdr_arg_rel_neg_15")],
  "No al ALCA", "No to the FTAA", "En noviembre de 2005 Kirchner, Lula y Chávez frenan el acuerdo en la Cumbre de las Américas de Mar del Plata.",
  "In November 2005 Kirchner, Lula and Chávez stop the deal at the Mar del Plata Summit of the Americas.", mutex=("X5B",), avail="date > 2005.11.4", ai=aim(30, (0.2, rp(1))))
h("X5B", [["X4"]], "Generic_Corporatism", [DIP, ECO], [opin("USA", "mdr_arg_rel_25"), money(1.1)],
  "Aceptar el ALCA", "Accept the FTAA", "El país firma el acuerdo continental con Estados Unidos.",
  "The country signs the continental pact with the United States.", mutex=("X5",), avail="date > 2005.11.4", ai=aim(1, (0, BLK)))
h("X6", [["X5"]], "Latin_Popular_Union", [DIP], [opin("VEN", "mdr_arg_rel_25"), idea("mdr_arg_unasur")],
  "Venezuela en el Mercosur", "Venezuela in Mercosur", "El bloque admite a Caracas en 2012, aprovechando la suspensión de Paraguay.",
  "The bloc admits Caracas in 2012, taking advantage of Paraguay's suspension.", avail="date > 2012.7.31", ai=aim(25, (1.4, rp(6))))
h("X7", [["X5"]], "arabunion", [DIP], [idea("mdr_arg_unasur"), pp(17)],
  "Unasur y CELAC", "Unasur and CELAC", "Foros sudamericanos de 2008 y latinoamericanos de 2011 sin Estados Unidos.",
  "South American forums of 2008 and Latin American ones of 2011 without the United States.", avail="date > 2008.5.23", ai=25)
h("X8", [["X7"]], "asian_bank", [DIP, ECO], [money(0.7), pp(11)],
  "Banco del Sur", "Bank of the South", "Un banco de desarrollo regional propuesto por Chávez en 2007.",
  "A regional development bank proposed by Chávez in 2007.", avail="date > 2007.12.9", ai=20)
h("X9", [["X1"]], "Generic_Cottonmouth", [DIP, ECO], [opin("URG", "mdr_arg_rel_15"), opin("PAR", "mdr_arg_rel_15")],
  "Uruguay y Paraguay: los socios chicos", "Uruguay and Paraguay: The Small Partners", "Reclamos por asimetrías y por trato desigual dentro del bloque.",
  "Complaints about asymmetries and unequal treatment within the bloc.", ai=25)
h("X10", [["X9"]], "Generic_Coup02", [DIP, STA], [idea("mdr_arg_papeleras"), opin("URG", "mdr_arg_rel_neg_15")],
  "Las papeleras y el puente de Gualeguaychú", "The Pulp Mills and the Gualeguaychú Bridge", "Entre 2005 y 2010 la planta Botnia en Fray Bentos paraliza el puente entre los dos países.",
  "Between 2005 and 2010 the Botnia plant at Fray Bentos paralyses the bridge between both countries.", avail="date > 2005.12.1", ai=30)
h("X11", [["X9"]], "Generic_Redraw_Borders", [DIP, ECO], [opin("PAR", "mdr_arg_rel_25"), money(0.7)],
  "Yacyretá y la deuda con Paraguay", "Yacyretá and the Debt to Paraguay", "Se renegocian las tarifas de la binacional más grande del país.",
  "Rates of the country's biggest binational dam are renegotiated.", ai=25)
h("X12", [["X9"]], "integrated_economies", [DIP, ECO], [opin("BOL", "mdr_arg_rel_15"), money(0.7)],
  "El gas de Bolivia", "Bolivian Gas", "Desde 2006 se importa gas del vecino por gasoducto, con precios discutidos.",
  "Since 2006 gas is imported from the neighbour by pipeline, with disputed prices.", avail="date > 2006.5.1", ai=25)
h("X13", [["X1"]], "Generic_East_Vs_West", [DIP], [idea("mdr_arg_bloque_rival"), pp(11)],
  "Rivalidad con Brasil", "Rivalry With Brazil", "El país se opone a que Brasil tenga un asiento en el Consejo de Seguridad.",
  "The country opposes Brazil getting a Security Council seat.", ai=25)
h("X14", [["X1"]], "Generic_Crouched_Soldier", [DIP, ECO], [opin("BRA", "mdr_arg_rel_25"), money(0.9)],
  "El comercio automotor con Brasil", "Auto Trade With Brazil", "El régimen automotor del Mercosur pone cupos y flujos entre las dos industrias.",
  "The Mercosur auto regime sets quotas and flows between the two industries.", ai=30)
h("X15", [["X14"]], "arm_green_energy", [DIP, RES], [opin("BRA", "mdr_arg_rel_25"), exp(1)],
  "ABACC: la salvaguardia nuclear conjunta", "ABACC: The Joint Nuclear Safeguard", "Desde 1991 los dos países se inspeccionan mutuamente en lugar de aceptar una fiscalización externa.",
  "Since 1991 the two countries inspect each other instead of accepting external oversight.", ai=30)
h("X16", [["X4"]], "focus_generic_currency_reforms", [DIP, ECO], [pp(23), opin("BRA", "mdr_arg_rel_15")],
  "La moneda común: el Sur", "The Common Currency: The Sur", "En enero de 2023 Lula y Alberto Fernández anuncian un estudio para una moneda común.",
  "In January 2023 Lula and Alberto Fernández announce a study for a common currency.", avail="date > 2023.1.23", ai=aim(20, (1.4, rp(6))))
h("X17", [["X5"]], "eu_investments", [DIP, ECO], [money(1.3), opin("SPR", "mdr_arg_rel_25")],
  "El acuerdo Mercosur–UE", "The Mercosur–EU Agreement", "En 2019 se cierra el pacto; en 2024 se firma con salvaguardas para el agro europeo.",
  "In 2019 the pact is closed; in 2024 it is signed with safeguards for European agriculture.", avail="date > 2019.6.28", ai=30)
h("X18", [["X17"]], "EU_constitution", [DIP, ECO], [money(0.9), pp(11)],
  "El acuerdo con la EFTA", "The EFTA Agreement", "Suiza, Noruega, Islandia y Liechtenstein firman libre comercio con el bloque.",
  "Switzerland, Norway, Iceland and Liechtenstein sign free trade with the bloc.", avail="date > 2019.8.23", ai=25)
# United States and the West
h("X20", [["X1"]], "american_partnerships", [DIP, MIL], [idea("mdr_arg_aliado_eeuu"), opin("USA", "mdr_arg_rel_25")],
  "Aliado extra-OTAN", "Major Non-NATO Ally", "Desde 1998 el país tiene el estatus de aliado fuera de la OTAN: ejercicios y compras compartidas.",
  "Since 1998 the country has Major Non-NATO Ally status: drills and shared purchases.", ai=30)
h("X21", [["X20"]], "focus_generic_american_investments", [DIP, ECO], [opin("USA", "mdr_arg_rel_15"), money(0.9)],
  "Obama y el reencuentro de 2016", "Obama and the 2016 Reunion", "Washington vuelve al país tras una década de distancia: inversiones y la desclasificación de archivos.",
  "Washington returns after a decade of distance: investments and the release of archives.", avail="date > 2016.3.23", ai=aim(25, (1.4, rp(1))))
h("X22", [["X20"]], "Generic_Intelligence_Gathering" if False else "Generic_Espionage04_placeholder" if False else "Generic_Espionage02" if False else "focus_ARG_american_allyship", [DIP, MIL], [exp(3), opin("USA", "mdr_arg_rel_15")],
  "Cooperación antiterrorista", "Counterterrorism Cooperation", "Intercambio de inteligencia tras AMIA y el 11-S: la Triple Frontera.",
  "Intelligence sharing after AMIA and 9/11: the Tri-Border Area.", ai=25)
h("X23", [["X21"]], "focus_ARG_the_american_push", [DIP, ECO], [opin("USA", "mdr_arg_rel_25"), idea("mdr_arg_occidente")],
  "El giro hacia Occidente", "The Turn Toward the West", "Con Milei el país se alinea con Estados Unidos e Israel y se aleja de China y Rusia.",
  "Under Milei the country aligns with the United States and Israel and drifts from China and Russia.", mutex=("X23B",), avail="date > 2023.12.9", ai=aim(3, (15, rp(16))))
h("X23B", [["X21"]], "focus_ARG_our_own_path", [DIP], [pp(23), opin("BRA", "mdr_arg_rel_15"), opin("CHI", "mdr_arg_rel_15")],
  "Equidistancia", "Equidistance", "El país mantiene lazos abiertos con Washington, Pekín y Brasilia.",
  "The country keeps open ties with Washington, Beijing and Brasília.", mutex=("X23",), avail="date > 2023.12.9", ai=aim(3, (8, rp(6))))
h("X24", [["X23"]], "arm_per_ges", [DIP, ECO], [money(1.9), opin("USA", "mdr_arg_rel_25")],
  "Acuerdo comercial con Estados Unidos", "Trade Deal With the United States", "Un pacto de 2025 abre mercados para carne, aluminio y minerales.",
  "A 2025 pact opens markets for beef, aluminium and minerals.", avail="date > 2025.1.1", ai=30)
# China and Russia
h("X25", [["X1"]], "blr_trade_agreement_china", [DIP, ECO], [idea("mdr_arg_china_socio"), opin("CHI", "mdr_arg_rel_25")],
  "La asociación estratégica con China", "The Strategic Partnership With China", "En 2004 Hu Jintao visita el país y se firman acuerdos de inversión.",
  "In 2004 Hu Jintao visits and investment deals are signed.", avail="date > 2004.11.16", ai=aim(30, (0.6, rp(1)), (0.6, rp(16))))
h("X26", [["X25"]], "asian_investment", [ECO], [idea("mdr_arg_swap_china"), money(2.7)],
  "El swap con el Banco Popular de China", "The People's Bank of China Swap", "Desde 2009 el swap de monedas suma 130.000 millones de yuanes.",
  "Since 2009 the currency swap totals 130 billion yuan.", avail="date > 2009.3.31", ai=30)
h("X27", [["X25"]], "invest_nasa", [DIP, RES], [pp(11), opin("CHI", "mdr_arg_rel_15")],
  "La estación de espacio lejano en Neuquén", "The Deep Space Station in Neuquén", "La estación china de 2015 sigue provocando suspicacias sobre su uso militar.",
  "The 2015 Chinese station keeps raising suspicions about military use.", avail="date > 2015.3.1", ai=25)
h("X28", [["X26"]], "IND_silkroad", [DIP, ECO], [build(PAMPAS, "infrastructure"), opin("CHI", "mdr_arg_rel_25")],
  "La Franja y la Ruta", "The Belt and Road", "En febrero de 2022 el país adhiere formalmente a la iniciativa china.",
  "In February 2022 the country formally joins the Chinese initiative.", avail="date > 2022.2.6", ai=aim(25, (1.4, rp(6))))
h("X29A", [["X25"]], "focus_ARG_a_new_trading_partner", [DIP], [idea("mdr_arg_china_socio"), opin("CHI", "mdr_arg_rel_25"), opin("USA", "mdr_arg_rel_neg_15")],
  "Los BRICS: ingresar", "The BRICS: Join", "En agosto de 2023 el bloque invita al país a unirse desde enero de 2024.",
  "In August 2023 the bloc invites the country to join from January 2024.", mutex=("X29B",), avail="date > 2023.8.24", ai=aim(1, (0, BLK)))
h("X29B", [["X25"]], "Generic_Enough", [DIP], [opin("USA", "mdr_arg_rel_15"), pp(17)],
  "Los BRICS: declinar", "The BRICS: Decline", "En diciembre de 2023 el nuevo gobierno rechaza la invitación.",
  "In December 2023 the new government turns down the invitation.", mutex=("X29A",), avail="date > 2023.8.24", ai=aim(3, (12, rp(16)), (3, rp(1))))
h("X30", [["X1"]], "SOV_russian_per_administration" if False else "align_to_soviet_union2" if False else "expand_the_east_trade_cooperation", [DIP], [opin("SOV", "mdr_arg_rel_15"), pp(11)],
  "Rusia: cooperación energética y nuclear", "Russia: Energy and Nuclear Cooperation", "Acuerdos para turbinas, uranio y la central Atucha III con tecnología rusa.",
  "Deals for turbines, uranium and the Atucha III plant with Russian technology.", avail="date > 2008.1.1", ai=20)
# Iran, Israel, AMIA
h("X31", [["X1"]], "focus_ARG_crackdown_on_corruption", [DIP, POL], [idea("mdr_arg_amia"), pp(-11)],
  "La causa AMIA", "The AMIA Case", "Dieciocho años después del atentado de 1994 la causa sigue sin responsables condenados.",
  "Eighteen years after the 1994 bombing the case has no convicted culprits.", ai=30)
h("X32A", [["X31"]], "TradewithIran", [DIP], [opin("PER", "mdr_arg_rel_25"), opin("ISR", "mdr_arg_rel_neg_25"), pp(-11)],
  "El memorando con Irán", "The Memorandum With Iran", "En enero de 2013 se firma un acuerdo para interrogar a los acusados iraníes en Teherán.",
  "In January 2013 an agreement is signed to question the Iranian suspects in Tehran.", mutex=("X32B",), avail="date > 2013.1.27", ai=aim(20, (1.5, rp(6))))
h("X32B", [["X31"]], "Generic_Pawns", [DIP], [opin("PER", "mdr_arg_rel_neg_25"), opin("ISR", "mdr_arg_rel_25"), pp(11)],
  "Exigir la extradición", "Demand Extradition", "El país mantiene el pedido de captura contra los acusados iraníes y la ruptura.",
  "The country keeps the arrest warrants against the Iranian suspects and the rift.", mutex=("X32A",), avail="date > 2013.1.27", ai=aim(3, (10, rp(1)), (10, rp(16))))
h("X33", [["X32B", "X32A"]], "Generic_Outside_Aid", [DIP], [opin("ISR", "mdr_arg_rel_15"), pp(11)],
  "Relación con Israel", "Relations With Israel", "El atentado de 1992 a la embajada y el de 1994 a la AMIA marcan el vínculo.",
  "The 1992 embassy bombing and the 1994 AMIA attack mark the relationship.", ai=20)
h("X34", [["X23"]], "focus_ARG_help_the_allies", [DIP, STA], [opin("ISR", "mdr_arg_rel_50"), opin("PER", "mdr_arg_rel_neg_25")],
  "Alineamiento con Israel", "Alignment With Israel", "Se promete trasladar la embajada a Jerusalén y se endurece contra Irán.",
  "A pledge to move the embassy to Jerusalem and a harder line on Iran.", avail="date > 2024.1.1", ai=aim(20, (1.5, rp(16))))
# Other diplomacy
h("X35", [["X1"]], "Generic_Crown_Box", [DIP], [opin("SPR", "mdr_arg_rel_25"), pp(11)],
  "Los lazos con España", "Ties With Spain", "Millones de descendientes de españoles y las empresas Repsol, Telefónica y bancos.",
  "Millions of descendants of Spaniards and firms such as Repsol, Telefónica and banks.", ai=20)
h("X36", [["X1"]], "Generic_Piety", [DIP, STA], [pp(17), stab(0.03)],
  "Francisco, el papa argentino", "Francis, the Argentine Pope", "En marzo de 2013 el cardenal Bergoglio es elegido papa.",
  "In March 2013 Cardinal Bergoglio is elected pope.", avail="date > 2013.3.13", ai=30)
h("X37", [["X20"]], "focus_generic_arms_trade", [DIP, ECO], [pp(23), idea("mdr_arg_g20")],
  "La presidencia del G20", "The G20 Presidency", "Buenos Aires organiza la cumbre del 30 de noviembre de 2018.",
  "Buenos Aires hosts the summit of 30 November 2018.", avail="date > 2018.11.30", ai=aim(30, (1.5, rp(1))))
h("X38", [["X17"]], "goal_generic_positive_trade_relations", [DIP, ECO], [money(0.8), pp(11)],
  "La Conferencia de la OMC en Buenos Aires", "The WTO Conference in Buenos Aires", "En diciembre de 2017 el país preside la 11.ª reunión ministerial.",
  "In December 2017 the country chairs the 11th ministerial meeting.", avail="date > 2017.12.10", ai=25)
h("X39", [["X20"]], "Generic_Crown_Kaiser", [DIP], [pp(11), opin("MEX", "mdr_arg_rel_15")],
  "Diplomacia latinoamericana", "Latin American Diplomacy", "Relaciones con México, Colombia y Chile y una voz propia en las cumbres.",
  "Ties with Mexico, Colombia and Chile and a voice of its own at summits.", ai=15)
h("X40", [["X1"]], "asean_mutual_trade", [DIP, ECO], [opin("RAJ", "mdr_arg_rel_25"), money(0.7)],
  "India y Asia", "India and Asia", "Aceite de soja, litio y software hacia Nueva Delhi y el sudeste asiático.",
  "Soy oil, lithium and software towards New Delhi and Southeast Asia.", avail="date > 2005.1.1", ai=20)
h("X41", [["X1"]], "african_investment", [DIP], [pp(11), money(0.4)],
  "La cumbre ASA con África", "The ASA Summit With Africa", "Abuja 2006 y Margarita 2009: foros América del Sur–África.",
  "Abuja 2006 and Margarita 2009: South America–Africa forums.", avail="date > 2006.11.30", ai=15)
h("X42", [["X23"]], "Generic_Political_Purge", [DIP, POL], [pp(17), stab(-0.01)],
  "Retiro de la OMS", "Withdrawal From the WHO", "En febrero de 2025 se anuncia la salida del organismo de salud.",
  "In February 2025 the exit from the health body is announced.", avail="date > 2025.2.5", ai=aim(15, (1.5, rp(16))))
h("X43", [["X1"]], "Generic_Cult_of_Reason", [DIP], [pp(11), stab(0.01)],
  "Candidatura a la OCDE", "OECD Candidacy", "Argentina busca el ingreso al club de los países ricos.",
  "Argentina seeks entry to the rich-country club.", avail="date > 2016.1.1", ai=15)
h("X44", [["X13"]], "focus_ARG_balancing_act", [DIP], [opin("BRA", "mdr_arg_rel_15"), pp(11)],
  "El Consejo de Seguridad: un asiento para América Latina", "The Security Council: A Seat for Latin America", "Una propuesta de asiento rotativo regional en lugar de un lugar permanente para Brasil.",
  "A proposal for a rotating regional seat instead of a permanent one for Brazil.", ai=15)

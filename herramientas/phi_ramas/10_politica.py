# Politics branch: Estrada and EDSA II (2001), the Arroyo years, Aquino III, then the fork of 2016 (Duterte or liberal reform)
# and the 2022 fork (Marcos Jr.). Runs inside make_filipinas.py (f, idea_def, aim, helpers and filters are in scope).
# The party slots are MD's own for the Philippines: Lakas 1, Liberal 2, Akbayan 3, PDP-Laban 5, Federal Party 0, PMP 13.
EDSA = "has_country_flag = PHI_edsa_dos_resolved"
ERAP = "has_country_flag = PHI_edsa_dos_erap_victory"

# ---- spirits ----
idea_def("arroyo_gov", "nationalism", {"political_power_gain": 0.05, "stability_factor": 0.03, "tax_gain_multiplier_modifier": -0.02},
         "Gobierno de Arroyo", "Arroyo Government", "Una presidenta economista, con fama de hábil y de cálculo político.", "An economist president with a reputation for skill and political calculation.")
idea_def("erap_gov", "oligarchs", {"political_power_gain": 0.07, "stability_factor": -0.04, "tax_gain_multiplier_modifier": -0.03},
         "Gobierno de Estrada", "Estrada Government", "El presidente de las masas sobrevivió al juicio político, con una oposición rabiosa.", "The president of the masses survived impeachment, facing a furious opposition.")
idea_def("coalition_politics", "national_unity", {"political_power_gain": 0.03, "stability_factor": 0.02},
         "Política de coaliciones", "Coalition Politics", "Sin partidos fuertes, el Congreso se arma pacto a pacto.", "Without strong parties, Congress is built deal by deal.")
idea_def("oakwood_shadow", "politicised_army", {"army_org_factor": -0.02, "political_power_gain": -0.03},
         "La sombra de Oakwood", "Oakwood Shadow", "Los jóvenes oficiales que se amotinaron en 2003 siguen en el cuartel.", "The young officers who mutinied in 2003 are still in the barracks.")
idea_def("garci_scandal", "unrest_kab", {"stability_factor": -0.05, "political_power_gain": -0.05},
         "Escándalo Hello Garci", "Hello Garci Scandal", "Unas grabaciones sugieren que la elección de 2004 fue manipulada.", "Recordings suggest the 2004 election was rigged.")
idea_def("maguindanao_stain", "unrest_kab", {"stability_factor": -0.04, "political_power_gain": -0.03},
         "La mancha de Maguindanao", "The Maguindanao Stain", "Cincuenta y ocho muertos de una sola emboscada política.", "Fifty-eight dead in a single political ambush.")
idea_def("daang_matuwid", "democracy", {"stability_factor": 0.04, "political_power_gain": 0.04, "tax_gain_multiplier_modifier": 0.03},
         "Daang Matuwid", "The Straight Path", "El lema de Aquino: sin corrupción, no hay pobreza.", "Aquino's slogan: where there is no corruption, there is no poverty.")
idea_def("pork_barrel_reform", "generic_corruption", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "Fin del barril de cerdo", "End of the Pork Barrel", "El fondo discrecional de los congresistas fue declarado inconstitucional en 2013.", "Congressmen's discretionary fund declared unconstitutional in 2013.")
idea_def("federal_republic", "sub_federalism_idea", {"stability_factor": 0.03, "political_power_gain": 0.03},
         "República federal", "Federal Republic", "Regiones con presupuesto y poder propios, y Manila un poco menos poderosa.", "Regions with their own budgets and powers, and a Manila a little less powerful.")
idea_def("parliamentary_system", "democracy", {"political_power_gain": 0.04, "stability_factor": 0.02},
         "Sistema parlamentario", "Parliamentary System", "El primer ministro sale del Congreso y cae con él.", "The prime minister comes from Congress and falls with it.")
idea_def("duterte_pop", "oligarchs", {"stability_factor": 0.04, "war_support_factor": 0.05, "political_power_gain": 0.05},
         "Popularidad de Duterte", "Duterte's Popularity", "Aprobación récord por mano dura, aunque no por métodos.", "Record approval for toughness, though not for methods.")
idea_def("drug_war", "secret_police", {"stability_factor": 0.02, "political_power_gain": 0.04, "conscription_factor": -0.02},
         "La guerra contra las drogas", "The War on Drugs", "Miles de muertos de la policía y de escuadrones anónimos, y condena internacional.", "Thousands dead by police and anonymous squads, and international condemnation.")
idea_def("martial_law_mindanao", "police_04", {"political_power_factor": 0.05, "stability_factor": -0.02, "army_defence_factor": 0.03},
         "Ley marcial en Mindanao", "Martial Law in Mindanao", "Desde 2017, ley marcial en toda la isla tras el asedio de Marawi.", "Since 2017, martial law across the island after the siege of Marawi.")
idea_def("strongman_rule", "goal_generic_military_dictatorship", {"political_power_factor": 0.09, "stability_factor": -0.03, "war_support_factor": 0.04},
         "Mano dura", "Strongman Rule", "Las instituciones giran en torno de un solo hombre.", "Institutions revolve around one man.")
idea_def("abs_cbn_closed", "internet_icon", {"stability_factor": -0.02, "political_power_gain": 0.03},
         "ABS-CBN cerrada", "ABS-CBN Shut Down", "La mayor cadena del país perdió su franquicia en 2020.", "The country's largest network lost its franchise in 2020.")
idea_def("anti_terror_act", "counter_terror_spirit", {"political_power_gain": 0.04, "stability_factor": -0.02},
         "Ley antiterrorismo de 2020", "Anti-Terrorism Act of 2020", "Detención sin orden judicial por 24 días y definiciones amplias.", "Detention without warrant for 24 days and broad definitions.")
idea_def("liberal_revival", "democracy", {"stability_factor": 0.05, "political_power_gain": 0.03, "research_speed_factor": 0.03},
         "Renacer liberal", "Liberal Revival", "Voluntarios, ONG y una campaña de casa en casa.", "Volunteers, NGOs and a house-to-house campaign.")
idea_def("human_rights_commission", "European_Commission", {"stability_factor": 0.03, "receiving_investment_cost_modifier": -0.03},
         "Comisión de derechos humanos fuerte", "Strong Human Rights Commission", "Las denuncias se investigan con independencia.", "Complaints are investigated independently.")
idea_def("uniteam", "national_unity", {"stability_factor": 0.05, "political_power_gain": 0.05, "war_support_factor": 0.02},
         "Uniteam", "Uniteam", "Marcos y Duterte unidos en una sola lista, norte y sur.", "Marcos and Duterte on one ticket, north and south.")
idea_def("bongbong_gov", "oligarchs", {"stability_factor": 0.03, "political_power_gain": 0.05, "tax_gain_multiplier_modifier": 0.02},
         "Gobierno de Marcos Jr.", "Marcos Jr. Government", "El hijo del dictador vuelve a Malacañang con 31 millones de votos.", "The dictator's son returns to Malacañang with 31 million votes.")
idea_def("maharlika", "State_led_economy", {"political_power_gain": 0.03, "tax_gain_multiplier_modifier": 0.03},
         "Fondo Maharlika", "Maharlika Fund", "Un fondo soberano de inversión creado en 2023.", "A sovereign investment fund created in 2023.")
idea_def("dynasty_rule", "oligarchs", {"political_power_gain": 0.07, "stability_factor": -0.02},
         "Dinastías políticas", "Political Dynasties", "Apellidos que se heredan de alcaldía en alcaldía.", "Surnames inherited from mayoralty to mayoralty.")
idea_def("party_list_reform", "national_unity", {"stability_factor": 0.02, "political_power_gain": 0.03},
         "Representación sectorial", "Sectoral Representation", "Los partidos-lista dan voz a campesinos, mujeres y obreros.", "Party-list seats give a voice to peasants, women and workers.")
idea_def("sara_vp", "national_unity", {"stability_factor": 0.02, "political_power_gain": 0.03},
         "Sara Duterte, vicepresidenta", "Sara Duterte, Vice President", "La heredera del sur ocupa la segunda magistratura.", "The heir from the south holds the second office.")
idea_def("senate_reform", "national_unity", {"political_power_gain": 0.03, "stability_factor": 0.02},
         "Senado reformado", "Reformed Senate", "Elección por región y límites a la reelección.", "Election by region and limits on re-election.")

# ---- trunk: 2000 to 2010 ----
f("P1", [], "focus_generic_court", [POL], [pp(37), stab(-0.02)],
  "El juicio político a Estrada", "The Impeachment of Estrada",
  "Un gobernador denuncia pagos de juego ilegal al presidente y el Senado lo juzga. El país entero mira.",
  "A governor accuses the president of illegal gambling payoffs and the Senate tries him. The whole country watches.", ai=40)
f("P2A", [["P1"]], "elections_01", [POL], [idea("mdr_phi_arroyo_gov"), party(P_LAKAS, 0.09), pp(31)],
  "EDSA II: Arroyo presidenta", "EDSA II: Arroyo Takes Office",
  "Cuatro días de multitudes, la Corte Suprema y el ejército retiran su apoyo a Estrada: Gloria Macapagal Arroyo jura el 20 de enero de 2001.",
  "Four days of crowds, the Supreme Court and the army withdraw support from Estrada: Gloria Macapagal Arroyo is sworn in on 20 January 2001.",
  mutex=("P2B",), avail=f"{EDSA} NOT = {{ {ERAP} }}", ai=40)
f("P2B", [["P1"]], "Generic_Political_Purge", [POL], [idea("mdr_phi_erap_gov"), party(P_PMP, 0.07), stab(-0.03)],
  "Estrada resiste", "Estrada Holds On",
  "El presidente sobrevive al juicio y a la calle. Un camino que la historia no tomó.",
  "The president survives the trial and the street. A road history did not take.",
  mutex=("P2A",), avail=f"{EDSA} {ERAP}", ai=aim(30))
f("P3", [["P2A", "P2B"]], "focus_generic_freedom_council", [POL], [idea("mdr_phi_coalition_politics"), pp(23)],
  "Política de coaliciones", "Coalition Politics",
  "Sin partidos con ideología, el gobierno se sostiene negociando con gobernadores, congresistas y alcaldes.",
  "Without parties with real ideology, the government survives by bargaining with governors, congressmen and mayors.")
f("P4", [["P3"]], "Generic_Coup02", [POL, MIL], ["country_event = { id = mdr_phi.1 days = 1 }"],
  "El motín de Oakwood", "The Oakwood Mutiny",
  "El 27 de julio de 2003, 300 soldados toman un hotel de Makati y denuncian corrupción en las fuerzas armadas.",
  "On 27 July 2003, 300 soldiers seize a Makati hotel and denounce corruption in the armed forces.", avail="date > 2003.7.1")
f("P5", [["P3"]], "focus_generic_election", [POL], [party(P_LAKAS, 0.05), pp(29)],
  "Elecciones de 2004", "The 2004 Election",
  "Arroyo vence a Fernando Poe Jr., el actor más querido del país, por un millón de votos.",
  "Arroyo beats Fernando Poe Jr., the country's best-loved actor, by a million votes.", avail="date > 2004.5.1")
f("P6", [["P5"]], "elections_rigged", [POL, COR], ["country_event = { id = mdr_phi.2 days = 1 }"],
  "Hello Garci", "Hello Garci",
  "En junio de 2005 aparecen grabaciones de una llamada entre la presidenta y un comisionado electoral.",
  "In June 2005 recordings appear of a call between the president and an election commissioner.", avail="date > 2005.6.1")
f("P7", [["P6"]], "Generic_Execution", [POL, INT], [pp(41), stab(-0.04), "country_event = { id = mdr_phi.5 days = 1 }"],
  "Proclamación 1017", "Proclamation 1017",
  "En febrero de 2006, estado de emergencia nacional tras un presunto golpe: allanamientos, prohibición de marchas y un diario clausurado.",
  "In February 2006, a state of national emergency after an alleged coup: raids, marches banned and a newspaper shut down.", avail="date > 2006.2.1")
f("P8", [["P3"]], "focus_generic_commission", [POL, COR], [corr(-6), pp(19)],
  "Comisión Presidencial contra la Corrupción", "Presidential Anti-Corruption Commission",
  "Un organismo con mucho nombre y pocos dientes: investiga, pero no condena.",
  "A body with a grand name and few teeth: it investigates but does not convict.")
f("P9", [["P7"]], "Generic_Public_Works", [POL, ECO], [money(0.07), stab(0.02)],
  "Más tiempo en el poder", "More Time in Power",
  "Arroyo se aferra a su agenda de infraestructura y los aliados del Congreso la protegen del juicio político cinco veces.",
  "Arroyo clings to her infrastructure agenda and Congress allies shield her from impeachment five times.")
f("P10", [["P9"]], "focus_generic_election", [POL], [stab(-0.03), "country_event = { id = mdr_phi.3 days = 1 }"],
  "La masacre de Maguindanao", "The Maguindanao Massacre",
  "El 23 de noviembre de 2009, 58 personas, entre ellas 32 periodistas, mueren emboscadas por un clan aliado del gobierno.",
  "On 23 November 2009, 58 people, including 32 journalists, are ambushed and killed by a clan allied with the government.", avail="date > 2009.11.1")
f("P11", [["P5"], ["P8"]], "Generic_Public_Works", [POL, INT], [pp(23), stab(0.02)],
  "Escrutinio automatizado", "Automated Counting",
  "La ley de 2007 manda contar los votos por máquina: la elección de 2010 es la primera automatizada.",
  "The 2007 law orders votes counted by machine: the 2010 election is the first automated one.", avail="date > 2007.1.1")
f("P12", [["P10"], ["P11"]], "Election_graphics", [POL], [party(P_LP, 0.11), pp(23)],
  "Elecciones de 2010: Noynoy", "The 2010 Election: Noynoy",
  "Benigno Aquino III, hijo de Cory y Ninoy, gana con 42% impulsado por el recuerdo de su madre.",
  "Benigno Aquino III, son of Cory and Ninoy, wins with 42% on the memory of his mother.", avail="date > 2010.5.1")
f("P13", [["P12"]], "BLR_Anti_Corruption", [POL, COR], [idea("mdr_phi_daang_matuwid"), corr(-9)],
  "Daang Matuwid", "The Straight Path",
  "El lema del nuevo gobierno: sin corrupción no hay pobreza. Entre sus primeros blancos, la presidenta anterior.",
  "The motto of the new government: where there is no corruption there is no poverty. Among its first targets, the former president.",
  avail="date > 2010.6.30", ai=aim(25, (0.4, "NOT = { has_government = democratic }")))
f("P14", [["P13"]], "focus_generic_court", [POL, COR], [corr(-6), pp(29)],
  "El juicio al presidente de la Corte", "Trial of the Chief Justice",
  "En 2012 el Senado destituye a Renato Corona por no declarar sus bienes: la lucha contra la corrupción llega al tribunal.",
  "In 2012 the Senate removes Renato Corona for failing to declare his assets: the anti-corruption fight reaches the court.", avail="date > 2012.1.1")
f("P15", [["P13"]], "MEX_Political_corruption", [POL, COR], [idea("mdr_phi_pork_barrel_reform"), corr(-8)],
  "El escándalo del PDAF", "The PDAF Scandal",
  "Janet Napoles desvía miles de millones del fondo de los legisladores y la Corte Suprema lo declara inconstitucional en 2013.",
  "Janet Napoles diverts billions from the legislators' fund and the Supreme Court strikes it down in 2013.", avail="date > 2013.6.1")
f("P16", [["P13"]], "focus_generic_improve_the_administration", [POL, ECO], [growth(), pp(23)],
  "Alianza público-privada", "Public-Private Partnerships",
  "Aquino abre las obras públicas a concursos privados: aeropuertos, autopistas y trenes.",
  "Aquino opens public works to private tenders: airports, tollways and railways.")
f("P17", [["P14", "P15"]], "Generic_Cult_of_Reason", [POL], [stab(0.04), pp(31)],
  "Reformas institucionales de Aquino", "Aquino's Institutional Reforms",
  "Ley de Libertad de Información en el ejecutivo, auditorías y una Comisión de Cuentas con poder real.",
  "Executive-branch freedom of information, audits and an Audit Commission with real power.")

# ---- constitutional question (exclusive) ----
f("P18", [["P3"]], "focus_generic_commission", [POL], [pp(31), stab(-0.01)],
  "La cuestión constitucional", "The Constitutional Question",
  "Desde Ramos, cada presidente quiere cambiar la Constitución de 1987: nuevo sistema, nuevos límites, nuevas élites.",
  "Since Ramos, every president wants to rewrite the 1987 Constitution: new system, new limits, new elites.", ai=20)
f("P19A", [["P18"]], "focus_generic_freedom_council", [POL], [idea("mdr_phi_federal_republic"), party(P_PFP, 0.07)],
  "República federal", "Federal Republic",
  "Doce regiones con presupuesto y legislatura. Desde Mindanao, la idea más popular.",
  "Twelve regions with budgets and legislatures. Most popular in Mindanao.", mutex=("P19B", "P19C"), avail="date > 2005.1.1", ai=aim(8, (3, "date > 2017.1.1")))
f("P19B", [["P18"]], "Focus_Parliament_Constitution", [POL], [idea("mdr_phi_parliamentary_system"), party(P_LAKAS, 0.05)],
  "Sistema parlamentario", "Parliamentary System",
  "Un primer ministro desde el Congreso, partidos más fuertes y fin del presidente todopoderoso.",
  "A prime minister from Congress, stronger parties and an end to the all-powerful president.", mutex=("P19A", "P19C"), avail="date > 2005.1.1", ai=aim(6))
f("P19C", [["P18"]], "Generic_Liberty_Calling", [POL], [stab(0.04), pp(31)],
  "Defender la Constitución de 1987", "Defend the 1987 Constitution",
  "El texto nacido de EDSA I se queda: un solo mandato presidencial de seis años, sin reelección.",
  "The text born of EDSA I stays: a single six-year presidential term, no re-election.", mutex=("P19A", "P19B"), ai=aim(25))
f("P20", [["P19A", "P19B"]], "focus_generic_election", [POL, INT], [pp(23), party(P_PFP, 0.03)],
  "Convención constituyente", "Constituent Assembly",
  "Una asamblea elegida redacta el nuevo texto, y un plebiscito lo aprueba o lo rechaza.",
  "An elected assembly drafts the new text, and a plebiscite approves or rejects it.")
f("P21", [["P19A"]], "Generic_Public_Works", [POL, INT], [stab(0.03), money(0.07), build(MORO, "infrastructure")],
  "Regiones con presupuesto", "Fund the Regions",
  "Visayas y Mindanao reciben la parte de impuestos que Manila les debía.", "The Visayas and Mindanao get the tax share Manila owed them.")
f("P22", [["P19B"]], "Generic_Factionalism", [POL], [party(P_AKB, 0.03), party(P_LP, 0.03), pp(19)],
  "Ley de partidos programáticos", "Programmatic Parties Law",
  "Los partidos reciben dinero del Estado a cambio de plataformas escritas.", "Parties receive state money in exchange for written platforms.")
f("P23", [["P19C"]], "Generic_Policeman", [POL, COR], [corr(-4), stab(0.02)],
  "Ley contra las dinastías", "Anti-Dynasty Law",
  "Se prohíbe que parientes cercanos ocupen cargos simultáneos o sucesivos en la misma provincia.",
  "Close relatives are barred from holding simultaneous or consecutive posts in the same province.", avail="date > 2010.6.30")

# ---- the fork of 2016 ----
f("P24", [["P17"], ["P16"]], "focus_generic_election", [POL], [pp(37), stab(0.02)],
  "La elección de 2016", "The 2016 Election",
  "Un alcalde de Davao sin partido grande, con la promesa de limpiar el país en seis meses, conquista la presidencia.",
  "A Davao mayor with no big party, promising to clean up the country in six months, wins the presidency.", avail="date > 2016.5.1")
f("P25A", [["P24"]], "Generic_Fascist_Guy", [POL], [idea("mdr_phi_duterte_pop"), party(P_PDP, 0.15), pp(37)],
  "La presidencia de Duterte", "The Duterte Presidency",
  "Rodrigo Duterte jura el 30 de junio de 2016: mano dura, lenguaje soez y promesa de cambio.",
  "Rodrigo Duterte is sworn in on 30 June 2016: a firm hand, foul language and a promise of change.",
  mutex=("P25B",), avail="date > 2016.6.1", ai=aim(40))
f("P25B", [["P24"]], "Generic_Liberalism", [POL], [idea("mdr_phi_liberal_revival"), party(P_LP, 0.09), stab(0.04)],
  "Alternativa liberal y reformista", "A Liberal, Reformist Alternative",
  "Otra elección posible: la candidata de la continuidad reformista llega a Malacañang.",
  "Another possible election: the candidate of reformist continuity reaches Malacañang.",
  mutex=("P25A",), avail="date > 2016.6.1", ai=aim(4))

# path A: Duterte
f("P26A", [["P25A"]], "secret_police", [POL, INT], [idea("mdr_phi_drug_war"), npa(3), pp(29)],
  "La guerra contra las drogas", "The War on Drugs",
  "Operaciones policiales contra vendedores y adictos; las cifras oficiales hablan de miles, las de la ONU, de muchos más.",
  "Police operations against dealers and users; official figures speak of thousands, UN estimates of many more.", ai=aim(30))
f("P27A", [["P26A"]], "generic_one_party", [POL], [pp(37), party(P_PDP, 0.05)],
  "Alianza supermayoritaria", "Supermajority Alliance",
  "Casi todo el Congreso se pasa al partido del presidente, y los alcaldes también.",
  "Almost all of Congress moves to the president's party, and the mayors with it.")
f("P28A", [["P25A"]], "focus_generic_court", [POL, INT], [pp(23), stab(-0.02)],
  "Corte Penal Internacional: la salida", "Leaving the ICC",
  "En 2018 Filipinas se retira del Estatuto de Roma tras el examen preliminar de la fiscalía.",
  "In 2018 the Philippines withdraws from the Rome Statute after the prosecutor's preliminary examination.", avail="date > 2018.3.1", ai=aim(20))
f("P29A", [["P27A"]], "Generic_Political_Killing", [POL, COR], [pp(37), "country_event = { id = mdr_phi.6 days = 1 }"],
  "La presión sobre Leila de Lima y los críticos", "Pressure on Leila de Lima and the Critics",
  "La senadora que investigó las muertes va presa en 2017: la oposición aprende el precio de hablar.",
  "The senator who investigated the killings is jailed in 2017: the opposition learns the price of speaking.", avail="date > 2017.2.1")
f("P30A", [["P27A"]], "generic_controlled_press", [POL], ["mdr_phi_media_step_up = yes", "mdr_phi_ngo_step_up = yes", idea("mdr_phi_abs_cbn_closed")],
  "El cierre de ABS-CBN", "The ABS-CBN Shutdown",
  "En 2020 el Congreso no renueva la franquicia de la mayor cadena del país, y Rappler enfrenta juicios.",
  "In 2020 Congress does not renew the franchise of the country's largest network, and Rappler faces trials.", avail="date > 2020.5.1")
f("P31A", [["P27A"]], "generic_counter_insurgency_icon", [POL, INT], [idea("mdr_phi_anti_terror_act"), "mdr_phi_surveillance_step_up = yes", pp(29)],
  "Ley antiterrorismo", "Anti-Terrorism Act",
  "La ley de julio de 2020 reemplaza a la de seguridad humana con definiciones amplias y detención de 24 días.",
  "The July 2020 law replaces the Human Security Act with broad definitions and 24-day detention.", avail="date > 2020.6.1", ai=aim(15))
f("P32A", [["P28A", "P29A"]], "Focus_Parliament_Constitution", [POL], [idea("mdr_phi_strongman_rule"), stab(-0.03)],
  "Un solo hombre manda", "Concentrate Power in the Presidency",
  "Los poderes del Estado giran en torno al presidente: una forma de autoritarismo electoral.",
  "State powers revolve around the president: a form of electoral authoritarianism.", ai=aim(6, (0, HIST)))
f("P33A", [["P30A", "P31A"]], "Generic_Cult_of_Reason", [POL], [pp(31), stab(0.02)],
  "Elección del sucesor", "Choosing the Successor",
  "En 2021 la hija del presidente, Sara, surge como candidata, pero acaba como vicepresidenta de otro.",
  "In 2021 the president's daughter, Sara, emerges as a candidate but ends up as someone else's running mate.", avail="date > 2021.9.1")

# path B: reform
f("P26B", [["P25B"]], "focus_generic_commission", [POL, COR], [idea("mdr_phi_human_rights_commission"), corr(-6), pp(19), "mdr_phi_ngo_step_down = yes", "mdr_phi_surveillance_step_down = yes"],
  "Comisión de derechos humanos fuerte", "A Strong Human Rights Commission",
  "Fiscales independientes y protección para periodistas y activistas.", "Independent prosecutors and protection for journalists and activists.")
f("P27B", [["P26B"]], "Generic_Working_Class_Family", [POL, ECO], [stab(0.03), money(-0.05), pp(23)],
  "Angat Buhay: pobreza cero en los pueblos", "Angat Buhay: Rural Poverty Programmes",
  "Un programa de voluntarios y ONG para pueblos pobres, inspirado en el trabajo de la vicepresidenta.",
  "A programme of volunteers and NGOs for poor towns, inspired by the vice president's work.")
f("P28B", [["P26B"]], "Generic_Liberty_Calling", [POL, INT], [stab(0.03), pop("democratic", 0.03), "mdr_phi_assembly_step_down = yes"],
  "Libertad de prensa garantizada", "Press Freedom Guaranteed",
  "Se renuevan las licencias de las cadenas y los reporteros ya no son procesados por difamación.",
  "Network licences are renewed and reporters are no longer prosecuted for libel.")
f("P29B", [["P27B", "P28B"]], "focus_generic_education", [POL, STA], [idea("mdr_phi_party_list_reform"), pp(23)],
  "Participación ciudadana", "Citizen Participation",
  "Los consejos barriales (barangays) deciden parte del gasto local.", "Neighbourhood councils (barangays) decide part of local spending.")
f("P30B", [["P29B"]], "Generic_Public_Works", [POL, COR], [corr(-7), stab(0.02)],
  "Contrataciones públicas transparentes", "Transparent Public Procurement",
  "Todas las licitaciones en línea, con auditoría ciudadana y precios comparados.", "All tenders online, with citizen audits and price comparisons.")

# ---- the fork of 2022 (needs the Duterte path) ----
f("P34", [["P33A"]], "focus_generic_election", [POL], [pp(37), stab(0.02)],
  "La elección de 2022", "The 2022 Election",
  "El presidente no puede reelegirse; las dos familias más poderosas de la política se juntan en una sola lista.",
  "The president cannot run again; the two most powerful political families join on one ticket.", avail="date > 2022.5.1")
f("P35A", [["P34"]], "Generic_Cult_of_Washington", [POL], [idea("mdr_phi_bongbong_gov"), idea("mdr_phi_uniteam"), party(P_PFP, 0.14), pp(37)],
  "Marcos Jr. y el Uniteam", "Marcos Jr. and Uniteam",
  "Ferdinand 'Bongbong' Marcos Jr. gana con 59% y Sara Duterte, la vicepresidenta, es su compañera de lista.",
  "Ferdinand 'Bongbong' Marcos Jr. wins 59%, with Sara Duterte, the vice president, as running mate.",
  mutex=("P35B",), avail="date > 2022.6.1", ai=aim(40))
f("P35B", [["P34"]], "Generic_Liberalism", [POL], [pp(31), party(P_LP, 0.07)],
  "Una oposición que gana", "An Opposition Victory",
  "Otra elección posible: el campo reformista rompe la maquinaria. La historia no fue así.",
  "Another possible election: the reformist camp breaks the machine. History did not go that way.",
  mutex=("P35A",), avail="date > 2022.6.1", ai=aim(4))
f("P36A", [["P35A"]], "economic_nationalisation", [POL, ECO], [idea("mdr_phi_maharlika"), money(0.11)],
  "Fondo de inversión Maharlika", "Maharlika Investment Fund",
  "Un fondo soberano con capital de bancos estatales y dinero de los reservas: discutido pero aprobado.",
  "A sovereign fund with capital from state banks and reserves: debated but approved.", avail="date > 2023.1.1")
f("P37A", [["P35A"]], "Generic_Public_Works", [POL, ECO], [growth(), pp(31)],
  "Bagong Pilipinas", "Bagong Pilipinas",
  "El eslogan de la nueva administración: infraestructura y digitalización con inversión extranjera.",
  "The new administration's slogan: infrastructure and digitalisation with foreign investment.")
f("P38A", [["P35A"]], "focus_generic_commission", [POL], [party(P_PDP, -0.05), stab(-0.02), pp(29)],
  "La ruptura de las dos familias", "The Marcos-Duterte Split",
  "Marcos y Duterte pelean por la Cámara, la Corte Penal y las lealtades regionales; la alianza se quiebra.",
  "Marcos and Duterte fight over the House, the Criminal Court and regional loyalties; the alliance breaks.", avail="date > 2024.1.1")
f("P39A", [["P36A", "P37A"]], "Generic_Cult_of_Reason", [POL], [stab(0.03), pp(31)],
  "Fin de la transición Marcos", "End of the Marcos Transition",
  "Cuarenta años después de EDSA, el apellido vuelve y las instituciones lo toleran.",
  "Forty years after EDSA, the surname returns and the institutions tolerate it.")
f("P36B", [["P35B"]], "Generic_Working_Class_Family", [POL, ECO], [stab(0.03), money(-0.04)],
  "Un gobierno de coalición amplia", "A Broad-Coalition Government",
  "Liberales, Akbayan y la sociedad civil gobiernan juntos; el desafío es mantener la unidad.",
  "Liberals, Akbayan and civil society govern together; the challenge is keeping unity.")

# ---- extra political trunk ----
f("P40", [["P3"]], "Generic_Woman", [POL], [stab(0.02), pp(19)],
  "Ley de las Mujeres Magna Carta", "Magna Carta of Women",
  "La ley de 2009 prohíbe la discriminación y asegura cuotas en puestos del Estado.",
  "The 2009 law bans discrimination and secures quotas in government posts.", avail="date > 2009.1.1")
f("P41", [["P40"]], "focus_generic_education", [POL, STA], [stab(0.02), pp(17)],
  "Ley de divorcio, un debate perpetuo", "Divorce Law, a Perpetual Debate",
  "Filipinas y el Vaticano son los dos únicos Estados sin divorcio civil; el Congreso no se decide.",
  "The Philippines and the Vatican are the only two states without civil divorce; Congress cannot decide.")
f("P42", [["P4"]], "generic_counter_insurgency_icon", [POL, MIL], [idea("mdr_phi_oakwood_shadow"), pp(17)],
  "Comisión Feliciano", "The Feliciano Commission",
  "Un panel investiga el motín y recomienda reformar las compras militares.", "A panel investigates the mutiny and recommends reforming military procurement.", avail="date > 2003.9.1")
f("P43", [["P6"]], "Generic_Ripping_Papers", [POL, COR], [idea("mdr_phi_garci_scandal"), corr(7)],
  "El juicio político frustrado", "The Failed Impeachment",
  "La Cámara rechaza cinco veces la acusación; la presidenta sobrevive, pero con la legitimidad herida.",
  "The House rejects the charge five times; the president survives, but her legitimacy is wounded.")
f("P44", [["P10"]], "Generic_Execute_Dissidents02", [POL, INT], [idea("mdr_phi_maguindanao_stain"), pp(11)],
  "Justicia para Maguindanao", "Justice for Maguindanao",
  "El juicio contra el clan Ampatuan dura una década hasta la condena de 2019.",
  "The trial of the Ampatuan clan lasts a decade until the 2019 conviction.")
f("P45", [["P12"]], "generic_healthcare", [POL, STA], [stab(0.03), pp(19)],
  "PhilHealth universal", "Universal PhilHealth",
  "Seguro de salud para todos los pobres, financiado con impuestos al tabaco y al alcohol.",
  "Health insurance for all the poor, financed by tobacco and alcohol taxes.", avail="date > 2012.1.1")
f("P46", [["P12"]], "focus_generic_commission", [POL, INT], [pp(23), corr(-4)],
  "Presupuesto con base cero", "Zero-Based Budgeting",
  "Cada peso debe justificarse cada año: reduce los gastos ocultos.", "Every peso must be justified each year: it trims hidden spending.")
f("P47", [["P45"], ["P46"]], "Generic_Working_Class_Family", [POL, EXP], [stab(0.03), money(-0.03)],
  "Transferencias condicionadas (4Ps)", "Conditional Cash Transfers (4Ps)",
  "Pantawid Pamilya paga a las familias pobres si los niños van a la escuela y al médico.",
  "Pantawid Pamilya pays poor families if the children attend school and the clinic.")
f("P48A", [["P26A"]], "Generic_Policeman", [POL, INT], [pp(23), stab(0.01)],
  "El número 911 y el 8888", "Hotlines 911 and 8888",
  "Un número de emergencias y una línea de quejas que el presidente atiende en televisión.",
  "An emergency number and a complaints line the president answers on television.")
f("P49A", [["P27A"]], "Generic_Public_Works", [POL, ECO], [money(0.09), growth()],
  "Build, Build, Build", "Build, Build, Build",
  "Un programa de 180 obras públicas: metro de Manila, puentes, aeropuertos y trenes.",
  "A programme of 180 public works: Manila metro, bridges, airports and railways.", avail="date > 2017.1.1")
f("P50A", [["P49A"]], "focus_generic_railroad", [POL, ECO], [build(SLUZON, "infrastructure", 2), build(MANILA, "infrastructure")],
  "Metro de Manila y tren a Clark", "Manila Metro and the Clark Railway",
  "El primer metro subterráneo del país y un tren de pasajeros hacia el norte.",
  "The country's first underground metro and a passenger train to the north.", avail="date > 2019.1.1")
f("P51B", [["P27B"]], "Generic_Working_Women", [POL, STA], [stab(0.02), pp(17)],
  "Lucha contra el hambre", "The Fight Against Hunger",
  "Comedores escolares y mercados baratos para erradicar el hambre infantil.", "School canteens and cheap markets to end childhood hunger.")

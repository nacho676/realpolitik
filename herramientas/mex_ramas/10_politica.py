# Politics branch: the end of PRI rule, alternation, the 2006 dispute, the PRI's return, and three exclusive paths after 2018.
# Runs inside make_mexico.py (f, idea_def, aim, ahist, helpers and filters are in scope).
# History drives the AI: the dates match common/scripted_effects/mdr_ai_elections.txt (PAN 2000-12, PRI 2012-18, Morena 2018-).

# ---- spirits ----
idea_def("mdr_mex_alternancia", "democracy", {"stability_factor": 0.03, "political_power_gain": 0.03},
         "Alternancia democrática", "Democratic Alternation", "Por primera vez en 71 años, el presidente no es del PRI.", "For the first time in 71 years, the president is not from the PRI.")
idea_def("mdr_mex_divided_government", "generic_protest", {"stability_factor": -0.02, "political_power_gain": -0.03},
         "Gobierno sin mayoría", "Divided Government", "El presidente propone y el Congreso bloquea.", "The president proposes and Congress blocks.")
idea_def("mdr_mex_ife_reform", "democracy", {"stability_factor": 0.02, "corruption_cost_factor": -0.04},
         "Elecciones más limpias", "Cleaner Elections", "Tiempos del Estado en radio y televisión, sin spots pagados.", "State airtime on radio and television, with no paid spots.")
idea_def("mdr_mex_oral_trials", "police_02", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "Juicios orales", "Oral Trials", "Un sistema penal acusatorio, con jueces que se ven la cara con el acusado.", "An adversarial penal system, with judges who face the accused.")
idea_def("mdr_mex_pacto", "national_unity", {"political_power_gain": 0.06, "stability_factor": 0.03},
         "Pacto por México", "Pact for Mexico", "Los tres grandes partidos firman reformas en conjunto.", "The three big parties sign reforms together.")
idea_def("mdr_mex_ine", "democracy", {"stability_factor": 0.02, "corruption_cost_factor": -0.05},
         "Instituto Nacional Electoral", "National Electoral Institute", "Un árbitro único para las elecciones locales y nacionales.", "A single referee for local and national elections.")
idea_def("mdr_mex_anticorruption_system", "public_service_investment_idea", {"corruption_cost_factor": -0.08, "political_power_gain": 0.02},
         "Sistema Nacional Anticorrupción", "National Anti-Corruption System", "Una fiscalía, un tribunal y un comité ciudadano.", "A prosecutor, a court and a citizens' committee.")
idea_def("mdr_mex_ayotzinapa", "generic_protest", {"stability_factor": -0.06, "political_power_gain": -0.04},
         "La herida de Ayotzinapa", "The Ayotzinapa Wound", "43 estudiantes desaparecidos y un Estado que no da respuestas.", "43 missing students and a state with no answers.")
idea_def("mdr_mex_casa_blanca", "army_corruption", {"corruption_cost_factor": 0.07, "stability_factor": -0.02},
         "Escándalo de la Casa Blanca", "White House Scandal", "Contratistas, mansiones y un gobierno bajo sospecha.", "Contractors, mansions and a government under suspicion.")
idea_def("mdr_mex_institutions", "KOR_democracy", {"stability_factor": 0.05, "political_power_gain": 0.03, "corruption_cost_factor": -0.05},
         "Defensa de las instituciones", "Defence of Institutions", "Organismos autónomos, tribunales y árbitros electorales, a salvo del gobierno.", "Autonomous bodies, courts and electoral referees, safe from the government.")
idea_def("mdr_mex_coalition", "national_unity", {"stability_factor": 0.03, "political_power_gain": 0.04},
         "Gobierno de coalición", "Coalition Government", "Un gabinete con varios partidos y un acuerdo escrito.", "A cabinet with several parties and a written agreement.")
idea_def("mdr_mex_fourth_transformation", "legacy_of_the_revolution", {"political_power_gain": 0.07, "stability_factor": 0.03, "war_support_factor": 0.03},
         "Cuarta Transformación", "Fourth Transformation", "El proyecto de un gobierno que se ve a sí mismo como el cuarto cambio de régimen de la historia.", "The project of a government that sees itself as the fourth regime change in history.")
idea_def("mdr_mex_mananera", "national_unity", {"political_power_gain": 0.06, "stability_factor": 0.01},
         "La mañanera", "The Morning Briefing", "Una conferencia diaria que marca la agenda del país.", "A daily conference that sets the country's agenda.")
idea_def("mdr_mex_austerity", "public_service_investment_idea", {"corruption_cost_factor": -0.06, "productivity_growth_modifier": -0.002},
         "Austeridad republicana", "Republican Austerity", "Sueldos más bajos arriba y menos contratos a dedo.", "Lower pay at the top and fewer no-bid contracts.")
idea_def("mdr_mex_social_programs", "Labor_Reform", {"stability_factor": 0.05, "tax_gain_multiplier_modifier": -0.02},
         "Programas sociales directos", "Direct Social Programmes", "Pensiones y becas que llegan sin intermediarios.", "Pensions and scholarships that arrive without middlemen.")
idea_def("mdr_mex_plan_c", "legacy_of_the_revolution", {"political_power_gain": 0.09, "stability_factor": -0.02},
         "Plan C", "Plan C", "Mayoría calificada para reformar la Constitución sin pedir permiso a nadie.", "A supermajority to amend the Constitution without asking anyone.")
idea_def("mdr_mex_elected_judges", "generic_protest", {"political_power_gain": 0.07, "stability_factor": -0.03},
         "Jueces elegidos por voto", "Judges Elected by Vote", "Los ministros de la Corte pasan por las urnas.", "Supreme Court justices go through the ballot box.")
idea_def("mdr_mex_party_state", "army_corruption", {"political_power_gain": 0.08, "stability_factor": -0.02, "corruption_cost_factor": 0.06},
         "Partido de Estado", "Party State", "El partido y el gobierno vuelven a ser lo mismo.", "The party and the government are the same thing again.")
idea_def("mdr_mex_corporatism", "Labor_Reform", {"stability_factor": 0.03, "political_power_gain": 0.04},
         "Corporativismo", "Corporatism", "Sindicatos, campesinos y sector popular, todos dentro del partido.", "Unions, peasants and the popular sector, all inside the party.")
idea_def("mdr_mex_metaconstitutional", "generic_military_junta", {"political_power_factor": 0.10, "stability_factor": -0.02},
         "Poderes metaconstitucionales", "Meta-Constitutional Powers", "El presidente decide quién será gobernador y quién su sucesor.", "The president decides who will be governor and who will succeed him.")
idea_def("mdr_mex_chayote", "army_corruption", {"political_power_gain": 0.05, "stability_factor": 0.01, "corruption_cost_factor": 0.04},
         "Prensa subvencionada", "Subsidised Press", "Publicidad oficial para los medios amigos.", "Official advertising for friendly media.")
idea_def("mdr_mex_no_reelection", "democracy", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "No reelección", "No Re-election", "La regla más vieja del sistema político, hecha constitución.", "The oldest rule of the political system, made constitutional.")
idea_def("mdr_mex_gender_parity", "well_balanced", {"stability_factor": 0.02, "research_speed_factor": 0.02},
         "Paridad de género", "Gender Parity", "Mitad hombres y mitad mujeres en las listas y en el gabinete.", "Half men and half women on the lists and in the cabinet.")
idea_def("mdr_mex_cdmx_constitution", "democracy", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "Constitución de la Ciudad de México", "Mexico City Constitution", "La capital deja de ser Distrito Federal y se vuelve entidad federativa.", "The capital stops being a Federal District and becomes a federal entity.")
idea_def("mdr_mex_expat_vote", "national_unity", {"political_power_gain": 0.03, "stability_factor": 0.01},
         "Voto en el extranjero", "Overseas Vote", "Los migrantes votan por presidente desde donde viven.", "Migrants vote for president from where they live.")
idea_def("mdr_mex_civil_service", "public_service_investment_idea", {"corruption_cost_factor": -0.05, "productivity_growth_modifier": 0.002},
         "Servicio profesional de carrera", "Professional Civil Service", "Concursos y no compadrazgos para los puestos medios.", "Competitions rather than cronyism for mid-level posts.")
idea_def("mdr_mex_transparency", "democracy", {"corruption_cost_factor": -0.05, "stability_factor": 0.01},
         "Instituto de Acceso a la Información", "Access to Information Institute", "Cualquier ciudadano puede pedir cuentas por internet.", "Any citizen can demand accounts online.")

# ---- trunk 2000-2012 ----
f("P1", [], 5, "MEX_Condemn_the_PRI", [POL], [stab(0.05), pp(43)],
  "Fin de 71 años del PRI", "The End of 71 Years of the PRI",
  "Desde 1929 el mismo partido gobierna. Las encuestas dicen que el año 2000 puede ser distinto.",
  "The same party has governed since 1929. The polls say the year 2000 could be different.", ai=40)
f("P2", [["P1"]], 10, "focus_generic_election", [POL], [ev(5, 3), party(P_PAN, 0.09), party(P_PRI, -0.05)],
  "El 2 de julio de 2000", "2 July 2000",
  "Vicente Fox gana con el 42% de los votos. El PRI reconoce la derrota esa misma noche.",
  "Vicente Fox wins with 42% of the vote. The PRI concedes defeat that very night.", avail="date > 2000.6.1", mutex=("P2B", "P2C"), ai=60)
f("P3", [["P2"]], 10, "MEX_Federal_government_of_Mexico", [POL, STA], [idea("mdr_mex_alternancia"), pp(37)],
  "La alternancia", "Alternation", "El 1 de diciembre de 2000 se entrega la banda presidencial a un presidente de otro partido.",
  "On 1 December 2000 the presidential sash passes to a president from another party.", avail="date > 2000.11.30", ai=60)
f("P4", [["P3"]], 10, "BLR_Anti_Corruption", [POL, COR], [idea("mdr_mex_transparency"), corr_down()],
  "Ley de transparencia y IFAI", "Transparency Law and IFAI", "La ley de acceso a la información de 2002 abre los archivos del gobierno.",
  "The 2002 access to information law opens the government's files.", avail="date > 2002.6.1", ai=35)
f("P5", [["P3"]], 10, "MEX_Purge_corrupt_judges", [POL, STA], [stab(0.03), pp(19)],
  "Fiscalía para los crímenes del pasado", "Prosecutor for the Crimes of the Past",
  "Una fiscalía especial investiga 1968, 1971 y la guerra sucia. Casi nadie acaba preso.",
  "A special prosecutor investigates 1968, 1971 and the dirty war. Almost nobody ends up in jail.", avail="date > 2002.1.1", ai=25)
f("P6", [["P3"]], 10, "general_strike", [POL], [tidea("mdr_mex_divided_government", 1095)],
  "Un gobierno sin mayoría", "A Government Without a Majority",
  "Fox no tiene mayoría en ninguna de las dos cámaras, y en 2003 el PRI recupera terreno.",
  "Fox has no majority in either chamber, and in 2003 the PRI regains ground.", avail="date > 2003.7.1", ai=30)
f("P7", [["P4"]], 10, "Generic_Ripping_Papers", [POL, COR], [idea("mdr_mex_civil_service")],
  "Servicio profesional de carrera", "Professional Civil Service", "La ley de 2003 crea concursos para los cargos de carrera de la administración federal.",
  "The 2003 law creates competitions for the federal administration's career posts.", avail="date > 2003.4.1", ai=25)
f("P8", [["P6"]], 10, "MEX_Defy_the_constitution", [POL], [ev(6, 3), party(P_PRD, 0.05), stab(-0.02)],
  "El desafuero de López Obrador", "The Removal of López Obrador's Immunity",
  "En 2005 el Congreso le quita el fuero al jefe de gobierno de la capital. Su popularidad sube.",
  "In 2005 Congress strips the capital's mayor of his immunity. His popularity rises.", avail="date > 2005.4.1", ai=30)
f("P9", [["P8"]], 15, "MEX_Allign_the_government", [POL], [ev(1)],
  "Elección de 2006: 0,56% de diferencia", "Election of 2006: A 0.56% Margin",
  "Calderón le gana a López Obrador por medio punto. La izquierda no acepta el resultado.",
  "Calderón beats López Obrador by half a point. The left refuses to accept the result.", avail="date > 2006.7.2", mutex=("P9B",), ai=60)
f("P10", [["P9"]], 10, "Generic_Political_Killing", [POL, STA], [party(P_PRD, 0.04), tidea("mdr_mex_divided_government", 540)],
  "Plantón de Reforma", "The Reforma Sit-In", "Dos meses de campamento en el centro de la capital y un presidente que toma posesión rodeado.",
  "Two months of encampment in the capital's centre and a president sworn in under siege.", avail="date > 2006.9.1", ai=25)
f("P11", [["P9"]], 10, "MEX_Repeal_the_1977_reform", [POL, COR], [idea("mdr_mex_ife_reform")],
  "Reforma electoral de 2007", "The 2007 Electoral Reform", "Los partidos ya no compran spots: solo el IFE reparte tiempo en radio y televisión.",
  "Parties no longer buy spots: only the IFE hands out radio and television time.", avail="date > 2007.9.1", ai=35)
f("P12", [["P11"]], 10, "Generic_Policeman", [POL, INT], [idea("mdr_mex_oral_trials"), pp(17)],
  "Reforma penal de 2008", "The 2008 Penal Reform", "Juicios orales y presunción de inocencia, con ocho años para aplicarlos.",
  "Oral trials and presumption of innocence, with eight years to implement them.", avail="date > 2008.6.1", ai=30)
f("P13", [["P12"]], 10, "politics_human_rights", [POL, STA], [stab(0.04), pp(17)],
  "Reforma de derechos humanos de 2011", "The 2011 Human Rights Reform", "Los tratados internacionales de derechos humanos valen como la Constitución.",
  "International human rights treaties carry the weight of the Constitution.", avail="date > 2011.6.1", ai=25)
f("P14", [["P5"]], 10, "judiciary_reform", [POL], [stab(0.02), pp(23)],
  "Reforma judicial de 2008", "The 2008 Judicial Review", "La Suprema Corte gana peso como tribunal constitucional.",
  "The Supreme Court gains weight as a constitutional tribunal.", avail="date > 2007.1.1", ai=20)
f("P15", [["P9"]], 10, "Generic_Corporatism", [POL], [party(P_PRI, 0.07), pp(23)],
  "El regreso del PRI", "The Return of the PRI", "Peña Nieto gana en 2012 con el 38% y el PRI vuelve a Los Pinos.",
  "Peña Nieto wins in 2012 with 38% and the PRI returns to Los Pinos.", avail="date > 2012.7.1", mutex=("P15B", "P15C"), ai=60)
f("P16", [["P15"]], 10, "national_unity", [POL], [idea("mdr_mex_pacto"), pp(37)],
  "Pacto por México", "Pact for Mexico", "PRI, PAN y PRD firman en el Castillo de Chapultepec una agenda de reformas.",
  "PRI, PAN and PRD sign a reform agenda at Chapultepec Castle.", avail="date > 2012.12.1", ai=60)
f("P17", [["P16"]], 10, "MEX_Economic_reform", [POL, ECO], [pp(19), growth()],
  "Reforma de telecomunicaciones", "Telecommunications Reform", "Un regulador independiente, dos nuevas cadenas de televisión y menos poder para Telmex.",
  "An independent regulator, two new television networks and less power for Telmex.", avail="date > 2013.3.1", ai=50)
f("P18", [["P16"]], 10, "MEX_Begin_major_state_reforms", [POL], [idea("mdr_mex_ine"), corr_down()],
  "Reforma político-electoral de 2014", "The 2014 Political-Electoral Reform", "El IFE se vuelve INE, y se permite la reelección de legisladores y alcaldes.",
  "The IFE becomes the INE, and re-election of legislators and mayors is allowed.", avail="date > 2014.1.1", ai=50)
f("P19", [["P15"]], 10, "MEX_Political_corruption", [POL, STA], [tidea("mdr_mex_ayotzinapa", 1825), ev(2, 3), pp(-17)],
  "Ayotzinapa", "Ayotzinapa", "En septiembre de 2014 desaparecen 43 estudiantes normalistas en Iguala. La versión oficial no convence.",
  "In September 2014, 43 trainee teachers disappear in Iguala. The official version convinces nobody.", avail="date > 2014.9.20", ai=45)
f("P20", [["P19"]], 10, "MEX_Corrupt_government", [POL, COR], [tidea("mdr_mex_casa_blanca", 1460)],
  "La Casa Blanca", "The White House", "Un reportaje revela la mansión de la esposa del presidente, comprada a un contratista del gobierno.",
  "A report reveals the president's wife's mansion, bought from a government contractor.", avail="date > 2014.11.1", ai=40)
f("P21", [["P18"]], 10, "BLR_Democratic_clean", [POL, COR], [idea("mdr_mex_anticorruption_system")],
  "Sistema Nacional Anticorrupción", "National Anti-Corruption System", "La reforma de 2015 y las leyes de 2016 crean la fiscalía y el tribunal anticorrupción.",
  "The 2015 reform and the 2016 laws create the anti-corruption prosecutor and tribunal.", avail="date > 2015.6.1", ai=45)
f("P22", [["P18"]], 10, "MEX_Rewrite_the_constitution", [POL], [idea("mdr_mex_cdmx_constitution"), pp(13)],
  "Constitución de la Ciudad de México", "Mexico City Constitution", "En 2016 el Distrito Federal pasa a ser una entidad con constitución propia.",
  "In 2016 the Federal District becomes an entity with its own constitution.", avail="date > 2016.1.1", ai=30)
f("P23", [["P20", "P21"]], 15, "MEX_La_cuarta_transformacion", [POL], [party(P_MOR, 0.09), party(P_PRI, -0.06), pp(37)],
  "Elecciones de 2018", "The 2018 Elections", "López Obrador gana con el 53%: la mayor votación desde 1982, a la cabeza de un partido de cuatro años.",
  "López Obrador wins with 53%: the biggest vote since 1982, leading a four-year-old party.", avail="date > 2018.7.1", ai=60)

# ---- side trunk ----
f("P24", [["P6"]], 10, "diaspora_influence", [POL, DIP], [idea("mdr_mex_expat_vote"), opin("USA", "mdr_mex_rel_15")],
  "Voto de los mexicanos en el extranjero", "Overseas Voting", "Millones de migrantes pueden votar por correo desde 2005; muy pocos lo hacen.",
  "Millions of migrants can vote by mail from 2005; very few do.", avail="date > 2005.6.1", ai=20)
f("P25", [["P18"]], 10, "Generic_Public_Works", [POL, INT], [pp(17), stab(0.02)],
  "Paridad de género", "Gender Parity", "Desde 2014 los partidos postulan 50% de mujeres; en 2019 se hace regla para todo el gabinete.",
  "From 2014 parties field 50% women; in 2019 it becomes a rule for the whole cabinet.", avail="date > 2014.1.1", ai=20)
f("P26", [["P25"]], 10, "focus_PER_women_vote", [POL, STA], [idea("mdr_mex_gender_parity")],
  "Gabinete paritario", "Parity Cabinet", "Mujeres en la mitad de las secretarías y en la Corte.",
  "Women in half of the ministries and on the Court.", avail="date > 2018.12.1", ai=20)
f("P27", [["P3"]], 10, "focus_generic_improve_the_administration", [POL, INT], [pp(13), stab(0.02)],
  "Federalismo: gobernadores y municipios", "Federalism: Governors and Municipalities", "Con la alternancia, los gobernadores dejan de rendir cuentas al presidente.",
  "With alternation, governors stop answering to the president.", ai=20)
f("P28", [["P27"]], 10, "MEX_The_three_powers", [POL, EXP], [money(0.05), pp(11)],
  "Conferencia Nacional de Gobernadores", "National Governors' Conference", "Los gobernadores forman un bloque que pelea por más participaciones federales.",
  "Governors form a bloc that fights for more federal transfers.", avail="date > 2002.6.1", ai=20)
f("P29", [["P28"]], 10, "focus_generic_commission", [POL, EXP], [money(0.05), stab(0.02)],
  "Pacto fiscal federal", "Federal Fiscal Pact", "Se renegocia la fórmula de reparto del dinero entre federación, estados y municipios.",
  "The formula for sharing money between federation, states and municipalities is renegotiated.", ai=15)
f("P30", [["P27"]], 10, "Generic_Major_City", [POL, INT], [pp(13), build(JAL, "infrastructure")],
  "Áreas metropolitanas", "Metropolitan Areas", "Coordinar transporte, agua y seguridad entre municipios vecinos.",
  "Coordinate transport, water and security among neighbouring municipalities.", ai=15)
f("P31", [["P11"]], 10, "Generic_Ripping_Papers", [POL, COR], [corr_down(), pp(11)],
  "Fiscalización superior de la federación", "Federal Audit Office", "La auditoría pública puede revisar el gasto de estados y municipios.",
  "The public audit office can review state and municipal spending.", avail="date > 2008.1.1", ai=20)
f("P32", [["P13"]], 10, "MEX_Social_investments", [POL, STA], [stab(0.03), pp(19)],
  "Ley de víctimas", "Victims' Law", "La reforma de 2013 crea una comisión de atención a víctimas del crimen y del Estado.",
  "The 2013 reform creates a commission to assist victims of crime and of the state.", avail="date > 2013.1.1", ai=20)

# ---- path A: institutional democracy ----
f("P33A", [["P23"]], 10, "MEX_Defend_the_constitution", [POL], [idea("mdr_mex_institutions"), pp(43)],
  "Defender las instituciones", "Defend the Institutions", "El INE, la Corte, los órganos autónomos y los tribunales son el contrapeso que importa.",
  "The INE, the Court, the autonomous bodies and the tribunals are the counterweight that matters.", mutex=("P33B", "P33C"), ai=aim(5, (2, "has_government = democratic")))
f("P34A", [["P33A"]], 10, "BRA_democracy_triumphant", [POL], [party(P_PAN, 0.04), party(P_PRI, 0.03), stab(0.04)],
  "Partidos de oposición unidos", "United Opposition Parties", "PAN, PRI y PRD forman un frente electoral que no se veía desde 1988.",
  "PAN, PRI and PRD form an electoral front unseen since 1988.", ai=5)
f("P35A", [["P34A"]], 10, "Generic_Corporatism", [POL], [idea("mdr_mex_coalition"), pp(37)],
  "Gobierno de coalición", "Coalition Government", "Un gabinete de varios partidos, con un acuerdo de gobierno publicado.",
  "A multi-party cabinet, with a published governing agreement.", ai=5)
f("P36A", [["P33A"]], 10, "judiciary", [POL, INT], [stab(0.04), pp(23)],
  "Una Corte independiente", "An Independent Court", "Los ministros se eligen con mayoría calificada y duran quince años.",
  "Justices are chosen by supermajority and serve fifteen years.", ai=5)
f("P37A", [["P36A"]], 10, "MEX_War_on_corruption", [POL, COR], [corr_down(), corr_down()],
  "Fiscalía autónoma de verdad", "A Truly Autonomous Prosecutor", "Un fiscal que no se puede quitar por decreto.",
  "A prosecutor who cannot be removed by decree.", ai=5)
f("P38A", [["P33A"]], 10, "focus_generic_commission", [POL, EXP], [money(0.05), stab(0.03)],
  "Federalismo fiscal moderno", "Modern Fiscal Federalism", "Los estados cobran parte de lo que recaudan y rinden cuentas.",
  "States collect part of what they raise and report on it.", ai=5)
f("P39A", [["P35A", "P37A", "P38A"]], 15, "focus_DEN_national_unity", [POL, STA], [stab(0.06), pp(43), growth()],
  "Democracia consolidada", "Consolidated Democracy", "Alternancia, contrapesos y un Estado de derecho que ya no depende de una sola persona.",
  "Alternation, checks and balances and a rule of law that no longer depends on one person.", ai=5)

# ---- path B: Fourth Transformation ----
f("P33B", [["P23"]], 10, "MEX_La_cuarta_transformacion", [POL], [idea("mdr_mex_fourth_transformation"), pp(61)],
  "La Cuarta Transformación", "The Fourth Transformation", "Independencia, Reforma, Revolución, y ahora un cuarto cambio de régimen. Esa es la tesis del gobierno.",
  "Independence, Reform, Revolution, and now a fourth regime change. That is the government's thesis.", mutex=("P33A", "P33C"), ai=aim(40, (0.1, "NOT = { has_government = communism }")))
f("P34B", [["P33B"]], 10, "MEX_Propagandistic_media", [POL], [idea("mdr_mex_mananera")],
  "La mañanera", "The Morning Briefing", "Todas las mañanas, a las 7, el presidente da su conferencia. Ahí se decide qué es noticia.",
  "Every morning at 7, the president gives his conference. That is where news is decided.", ai=40)
f("P35B", [["P33B"]], 10, "money", [POL, EXP], [idea("mdr_mex_austerity"), corr_down()],
  "Austeridad republicana", "Republican Austerity", "El avión presidencial se vende, los sueldos altos bajan y los fideicomisos desaparecen.",
  "The presidential plane is sold, high salaries drop and trusts disappear.", avail="date > 2018.12.1", ai=40)
f("P36B", [["P33B"]], 10, "MEX_Social_investments", [POL, STA, EXP], [idea("mdr_mex_social_programs"), money(-0.07)],
  "Programas del bienestar", "Welfare Programmes", "Pensión para adultos mayores, becas para estudiantes y Jóvenes Construyendo el Futuro.",
  "Pensions for the elderly, scholarships for students and Youth Building the Future.", avail="date > 2018.12.1", ai=40)
f("P37B", [["P34B"]], 10, "focus_generic_election", [POL], [pp(37), stab(0.02)],
  "Consultas y revocación de mandato", "Referendums and Recall", "Se consulta al pueblo sobre el aeropuerto, y desde 2022 el presidente se somete a revocación.",
  "The people are consulted on the airport, and from 2022 the president submits to recall.", avail="date > 2019.1.1", ai=35)
f("P38B", [["P35B"]], 10, "MEX_Bribe_the_judiciary", [POL], [ev(14, 3), pp(23), party(P_MOR, 0.03)],
  "Reformas en el Congreso", "Reforms in Congress", "Las reformas de 2019 a 2023 amplían la prisión preventiva y recortan el poder de los reguladores.",
  "The 2019 to 2023 reforms extend pretrial detention and cut the regulators' power.", avail="date > 2024.9.1", ai=35)
f("P39B", [["P37B"]], 10, "MEX_Allign_the_government", [POL], [ev(15, 3), idea("mdr_mex_plan_c"), party(P_MOR, 0.05)],
  "Plan C", "Plan C", "En 2024 el oficialismo gana dos tercios del Congreso y puede reformar la Constitución solo.",
  "In 2024 the ruling bloc wins two thirds of Congress and can amend the Constitution alone.", avail="date > 2024.6.1", ai=35)
f("P40B", [["P39B"]], 10, "MEX_Purge_corrupt_judges", [POL], [idea("mdr_mex_elected_judges"), pp(29)],
  "Reforma judicial: jueces por voto", "Judicial Reform: Judges by Vote", "En 2024 se aprueba que jueces y ministros sean elegidos por voto popular.",
  "In 2024 the election of judges and justices by popular vote is approved.", avail="date > 2024.9.1", ai=35)
f("P41B", [["P39B"]], 10, "MEX_Defy_the_constitution", [POL, INT], [pp(23), corr_up()],
  "Desaparecen los organismos autónomos", "Autonomous Bodies Disappear", "El INAI, el IFT, la Cofece y otros se integran a las secretarías del gobierno.",
  "INAI, IFT, Cofece and others are folded into government ministries.", avail="date > 2024.9.1", ai=30)
f("P42B", [["P40B", "P41B"]], 15, "MEX_El_nuevo_Cardenismo", [POL, STA], [stab(0.04), pp(43), party(P_MOR, 0.05)],
  "La continuidad con coraje", "Continuity With Courage", "Una presidenta del mismo movimiento, y un régimen que ya no tiene contrapesos fuertes.",
  "A president from the same movement, and a regime with no strong checks left.", avail="date > 2024.10.1", ai=40)

# ---- path C: PRI-style party state (ahistorical, the AI cannot take it before 2030) ----
f("P33C", [["P23"]], 10, "Generic_Corporatism", [POL], [idea("mdr_mex_party_state"), pp(61)],
  "El partido de Estado, otra vez", "The Party State, Again", "Si el sistema funcionó 71 años, ¿por qué no volver a ponerlo a funcionar?",
  "If the system worked for 71 years, why not make it work again?", mutex=("P33A", "P33B"), ai=ahist(8))
f("P34C", [["P33C"]], 10, "Generic_Working_Class_Family", [POL], [idea("mdr_mex_corporatism")],
  "CTM, CNC y CNOP", "CTM, CNC and CNOP", "Los tres sectores del partido vuelven a ordenar el apoyo: obreros, campesinos y clase media.",
  "The party's three sectors line up support again: workers, peasants and the middle class.", ai=ahist(8))
f("P35C", [["P33C"]], 10, "MEX_Corruption_deal", [POL], [idea("mdr_mex_metaconstitutional")],
  "Presidencialismo metaconstitucional", "Meta-Constitutional Presidentialism", "El presidente elige candidatos, gobernadores y sucesor.",
  "The president picks candidates, governors and successor.", ai=ahist(8))
f("P36C", [["P34C"]], 10, "MEX_Propagandistic_media", [POL], [idea("mdr_mex_chayote"), pp(23)],
  "Prensa a la medida", "Tailored Press", "El Estado reparte la publicidad y el papel; la crítica se queda sin los dos.",
  "The state hands out advertising and newsprint; critics are left with neither.", ai=ahist(6))
f("P37C", [["P35C"]], 10, "MEX_Allign_the_government", [POL], [party(P_PRI, 0.09), stab(0.03)],
  "Elecciones de Estado", "State Elections", "Las elecciones se organizan desde el gobierno; el tigre vuelve a ganar.",
  "Elections are run from the government; the tiger wins again.", ai=ahist(6))
f("P38C", [["P36C", "P37C"]], 10, "MEX_Bribe_the_judiciary", [POL, COR], [corr_up(), pp(29)],
  "Una justicia dócil", "A Docile Judiciary", "Los jueces aprenden pronto a mirar para otro lado.",
  "Judges soon learn to look the other way.", ai=ahist(6))
f("P39C", [["P38C"]], 15, "Generic_Political_Killing", [POL, STA], [stab(0.05), pp(43)],
  "El sexenio sin fin", "The Endless Sexenio", "La regla de no reelección se respeta en el papel y se rodea en la práctica.",
  "The no re-election rule is respected on paper and bypassed in practice.", ai=ahist(6))

# Politics branch: the Party-state, the congresses of the CPV, and four exclusive paths after the 2011 Congress:
# A pragmatic rule-of-law reform, B the "blazing furnace" (historical), C the security state, D democratic transition (human only).
# Runs inside make_vietnam.py (f, idea_def, aim, helpers and filters are in scope).

# ---- spirits ----
idea_def("mdr_vnm_one_stop_shop", "bureau_03", {"productivity_growth_modifier": 0.003, "political_power_gain": 0.03},
         "Ventanilla única", "One-Stop Shop", "Un solo mostrador para trámites que antes pasaban por diez oficinas.", "A single counter for paperwork that used to cross ten offices.")
idea_def("mdr_vnm_grassroots_democracy", "democracy", {"stability_factor": 0.03, "political_power_factor": 0.03},
         "Democracia de base", "Grassroots Democracy", "Los vecinos opinan sobre obras y presupuestos de su comuna.", "Neighbours have a say on works and budgets in their commune.")
idea_def("mdr_vnm_cadre_academy", "communist_cadres", {"political_power_gain": 0.05, "research_speed_factor": 0.02},
         "Academia de cuadros", "Cadre Academy", "La Academia Ho Chi Minh forma funcionarios con títulos técnicos y no solo políticos.", "The Ho Chi Minh Academy trains officials with technical degrees, not only political ones.")
idea_def("mdr_vnm_televised_assembly", "European_Parliament", {"stability_factor": 0.02, "political_power_gain": 0.04},
         "Asamblea en directo", "Live Assembly", "Los ministros responden preguntas ante las cámaras de la televisión.", "Ministers answer questions in front of the television cameras.")
idea_def("mdr_vnm_rule_of_law", "BRA_1988_democratic_constitution", {"stability_factor": 0.03, "receiving_investment_cost_modifier": -0.05},
         "Estado de derecho socialista", "Socialist Rule of Law", "Los contratos y los jueces dan más seguridad a quien invierte.", "Contracts and judges give investors more security.")
idea_def("mdr_vnm_open_information", "internet_icon", {"political_power_gain": 0.03, "stability_factor": 0.02},
         "Acceso a la información", "Access to Information", "Los ciudadanos pueden pedir documentos públicos.", "Citizens can request public documents.")
idea_def("mdr_vnm_inner_party_democracy", "KOR_democracy", {"stability_factor": 0.03, "political_power_factor": -0.02},
         "Democracia dentro del Partido", "Inner-Party Democracy", "Varios candidatos para los cargos del Comité Central.", "Several candidates for Central Committee posts.")
idea_def("mdr_vnm_blazing_furnace", "blr_nazbol_anticorrupt", {"political_power_gain": 0.06, "stability_factor": 0.02, "productivity_growth_modifier": -0.002},
         "El horno ardiente", "The Blazing Furnace", "Ministros, generales y gobernadores caen por corrupción; la burocracia teme firmar.", "Ministers, generals and governors fall for corruption; bureaucrats fear to sign.")
idea_def("mdr_vnm_cadre_fear", "bureau_01", {"productivity_growth_modifier": -0.004, "political_power_gain": 0.02},
         "Miedo a decidir", "Fear of Deciding", "Nadie quiere aprobar un proyecto que luego lo lleve a la cárcel.", "Nobody wants to approve a project that may land them in jail.")
idea_def("mdr_vnm_asset_declaration", "dutch_GL_transparent_government_idea", {"stability_factor": 0.02, "tax_gain_multiplier_modifier": 0.02},
         "Declaración de bienes", "Asset Declarations", "Todo cargo público declara casas, cuentas y terrenos.", "Every public official declares homes, accounts and land.")
idea_def("mdr_vnm_security_state", "secret_police", {"political_power_factor": 0.08, "stability_factor": 0.03, "receiving_investment_cost_modifier": 0.03},
         "Estado de seguridad", "Security State", "La policía manda en la política y vigila todo lo que puede.", "The police rule politics and watch everything they can.")
idea_def("mdr_vnm_cyber_law", "blr_internet_cencorship_economic", {"political_power_gain": 0.04, "stability_factor": 0.02},
         "Ley de ciberseguridad", "Cybersecurity Law", "Los datos de los usuarios deben quedarse en el país.", "User data must stay in the country.")
idea_def("mdr_vnm_gun_fear", "police_04", {"political_power_factor": 0.06, "stability_factor": 0.02, "war_support_factor": -0.02},
         "Policía popular", "People's Police", "Agentes en cada barrio, también de civil.", "Agents in every neighbourhood, plainclothes too.")
idea_def("mdr_vnm_red_junta", "goal_generic_military_dictatorship", {"political_power_factor": 0.09, "stability_factor": -0.02, "army_org_factor": 0.04},
         "Gobierno del Ejército", "Army Rule", "Los generales manejan el Estado y el Partido.", "The generals run the state and the Party.")
idea_def("mdr_vnm_dialogue_table", "democracy", {"stability_factor": 0.02, "political_power_gain": 0.03},
         "Mesa de diálogo", "Dialogue Table", "El Partido se sienta con disidentes, católicos y budistas.", "The Party sits down with dissidents, Catholics and Buddhists.")
idea_def("mdr_vnm_multiparty", "Parliamentary_republic_idea", {"stability_factor": 0.05, "political_power_factor": -0.03, "receiving_investment_cost_modifier": -0.07},
         "Pluripartidismo", "Multiparty System", "Varios partidos compiten por los escaños de la Asamblea.", "Several parties compete for Assembly seats.")
idea_def("mdr_vnm_constituent", "constitutional_changes", {"stability_factor": 0.04, "political_power_gain": 0.04},
         "Constitución nueva", "New Constitution", "Una asamblea constituyente redacta la ley fundamental.", "A constituent assembly drafts the basic law.")
idea_def("mdr_vnm_provincial_merger", "decentralization_government_idea", {"productivity_growth_modifier": 0.003, "tax_gain_multiplier_modifier": 0.02},
         "Provincias fusionadas", "Merged Provinces", "De 63 provincias a 34: menos oficinas y más escala.", "From 63 provinces to 34: fewer offices and more scale.")
idea_def("mdr_vnm_digital_government", "digitalize_idea", {"productivity_growth_modifier": 0.004, "political_power_gain": 0.02},
         "Gobierno digital", "Digital Government", "Trámites, impuestos y documentos por internet.", "Paperwork, taxes and documents online.")
idea_def("mdr_vnm_vinashin", "bul_nationalized_industry", {"tax_gain_multiplier_modifier": -0.02, "stability_factor": -0.02},
         "Herida de Vinashin", "Vinashin Wound", "El mayor astillero estatal quebró con 4.500 millones de dólares de deuda.", "The biggest state shipyard went bust with 4.5 billion dollars of debt.")

# ---- trunk ----
f("P1", [], 5, "Generic_Socialist_Industry", [POL], [pp(41), stab(0.03), party(P_REF, 0.03)],
  "El IX Congreso del Partido", "The Ninth Party Congress",
  "En abril de 2001 Nong Duc Manh releva a Le Kha Phieu como secretario general: más mercado, menos ideología.",
  "In April 2001 Nong Duc Manh replaces Le Kha Phieu as general secretary: more market, less ideology.", avail="date > 2001.3.15", ai=60)
f("P2", [["P1"]], 10, "MEX_Defend_the_constitution", [POL], [stab(0.03), pp(23), tidea("mdr_vnm_rule_of_law", 1095)],
  "Enmienda constitucional de 2001", "The 2001 Constitutional Amendment",
  "Se reconoce la economía de mercado de orientación socialista y la propiedad privada.",
  "The market economy of socialist orientation and private property are written into the constitution.", avail="date > 2001.6.1", ai=40)
f("P3", [["P2"]], 10, "BRA_electoral_reforms", [POL, INT], [idea("mdr_vnm_one_stop_shop"), corr_down()],
  "Ventanilla única", "One-Stop Shop", "El Proyecto 30 simplifica 5.000 trámites en toda la administración.",
  "Project 30 simplifies 5,000 procedures across the administration.", avail="date > 2002.1.1", ai=25)
f("P4", [["P3"]], 10, "BLR_Anti_Corruption", [POL, COR], [corr_down(), pp(19)],
  "Ley contra la Corrupción", "Anti-Corruption Law", "La ley de 2005 obliga a declarar bienes, pero sin un órgano independiente.",
  "The 2005 law requires asset declarations, but without an independent body.", avail="date > 2005.6.1", ai=30)
f("P5", [["P4"]], 10, "Generic_Public_Works", [POL], [stab(0.03), party(P_REF, 0.05), pp(29)],
  "El X Congreso y el gobierno de Dung", "The Tenth Congress and the Dung Government",
  "En 2006 Manh sigue y Nguyen Tan Dung, un primer ministro de mercado, empuja la apertura.",
  "In 2006 Manh stays and Nguyen Tan Dung, a market-minded prime minister, pushes the opening.", avail="date > 2006.3.1", ai=40)
f("P6", [["P2"]], 10, "Election_graphics", [POL], [idea("mdr_vnm_televised_assembly"), pp(17)],
  "Preguntas en directo", "Live Question Time", "Desde 2007 la televisión transmite el interrogatorio a los ministros.",
  "From 2007 television broadcasts the grilling of ministers.", avail="date > 2006.12.1", ai=20)
f("P7", [["P2"]], 10, "Generic_Factionalism", [POL, INT], [idea("mdr_vnm_grassroots_democracy"), stab(0.02)],
  "Decreto de democracia de base", "Grassroots Democracy Decree", "El decreto de 2007 da voz a los vecinos en obras y presupuestos comunales.",
  "The 2007 decree gives neighbours a voice on commune works and budgets.", avail="date > 2006.12.1", ai=20)
f("P8", [["P3"]], 10, "Generic_Ripping_Papers", [POL, INT], [idea("mdr_vnm_cadre_academy"), man(5000)],
  "Academia de cuadros", "The Cadre Academy", "Los futuros dirigentes estudian economía, derecho e idiomas.",
  "Future leaders study economics, law and languages.", ai=20)
f("P9", [["P5", "P6"]], 10, "focus_PER_stage_mass_protests", [POL, STA], [tidea("mdr_vnm_vinashin", 1095), corr_up(), "country_event = { id = mdr_vnm.1 }"],
  "Vinashin quiebra", "Vinashin Collapses", "La mayor naviera estatal queda en bancarrota en 2010 y la crítica llega al primer ministro.",
  "The biggest state shipbuilder goes bankrupt in 2010 and criticism reaches the prime minister.", avail="date > 2010.1.1", ai=50)
f("P10", [["P9"]], 10, "SOV_unity_party", [POL], [stab(0.03), pp(37), party(P_HARD, 0.03)],
  "El XI Congreso", "The Eleventh Congress", "En 2011 Nguyen Phu Trong, un teórico del Partido, se convierte en secretario general.",
  "In 2011 Nguyen Phu Trong, a Party theorist, becomes general secretary.", avail="date > 2011.1.1", ai=60)
f("P11", [["P10"]], 10, "Communist_Education", [POL, INT], [pp(23)],
  "Cuatro pilares", "The Four Pillars", "Secretario general, presidente, primer ministro y presidente de la Asamblea se reparten el poder.",
  "General secretary, president, prime minister and assembly chair share power.", ai=30)

# ---- four exclusive paths after the 2011 Congress ----
ALL = ("PA1", "PB1", "PC1", "PD1")
f("PA1", [["P10"]], 10, "focus_generic_court", [POL], [stab(0.03), party(P_REF, 0.07), pp(31)],
  "Reforma del Estado de derecho", "Rule-of-Law Reform", "El ala de Dung y los juristas piden tribunales y contratos que funcionen de verdad.",
  "Dung's wing and the jurists ask for courts and contracts that really work.", mutex=("PB1", "PC1", "PD1"), ai=aim(8, (1.4, "has_government = democratic")))
f("PA2", [["PA1"]], 10, "MEX_Rewrite_the_constitution", [POL], [idea("mdr_vnm_rule_of_law"), stab(0.03)],
  "Constitución de 2013", "The 2013 Constitution", "El nuevo texto incluye un capítulo de derechos humanos y propiedad de la tierra con cuentas.",
  "The new text includes a chapter on human rights and accountable land tenure.", avail="date > 2013.1.1")
f("PA3", [["PA2"]], 10, "examine_foreign_laws", [POL], [stab(0.03), corr_down(), pp(19)],
  "Tribunales con más independencia", "More Independent Courts", "Los jueces de primera instancia dejan de depender de las provincias.",
  "First-instance judges stop depending on the provinces.")
f("PA4", [["PA3"]], 10, "focus_generic_conference", [POL], [idea("mdr_vnm_open_information"), media_step(-1)],
  "Ley de acceso a la información", "Access to Information Law", "Los ciudadanos pueden pedir cuentas y la prensa gana un poco de aire.",
  "Citizens may demand records and the press gains a little air.", avail="date > 2015.1.1")
f("PA5", [["PA3"]], 10, "Generic_Liberalism", [POL, INT], [civil("ngo", 2), civil("assembly", 2), party(P_FRONT, 0.03)],
  "Ley de asociaciones", "Law on Associations", "Las ONG pueden registrarse con reglas claras.", "NGOs can register under clear rules.", avail="date > 2013.6.1")
f("PA6", [["PA4"]], 10, "Generic_Cult_of_Reason", [POL], [idea("mdr_vnm_inner_party_democracy"), party(P_REF, 0.05)],
  "Elecciones internas con varios candidatos", "Contested Inner-Party Elections", "Los delegados eligen entre más candidatos que cargos.",
  "Delegates choose among more candidates than posts.")
f("PA7", [["PA5"]], 10, "Generic_Working_Class_Family", [POL, ECO], [civil("union", 2), stab(0.02), opin("USA", "mdr_vnm_rel_15")],
  "Sindicatos independientes de la empresa", "Independent Enterprise Unions", "Los acuerdos comerciales obligan a permitir sindicatos fuera de la central oficial.",
  "Trade agreements force the state to allow unions outside the official federation.", avail="date > 2016.1.1")
f("PA8", [["PA6"], ["PA7"]], 10, "BRA_democracy_triumphant", [POL], [stab(0.05), party(P_LIB, 0.03), pp(27)],
  "Consejos con voto de confianza", "Councils with Confidence Votes", "La Asamblea puede retirar la confianza a ministros con más facilidad.",
  "The Assembly can withdraw confidence from ministers more easily.")
f("PA9", [["PA8"]], 10, "congress_dominion", [POL, STA], [stab(0.05), pp(37)],
  "Un Estado de derecho a la vietnamita", "A Vietnamese Rule-of-Law State", "El Partido gobierna por reglas escritas, y esas reglas también lo atan.",
  "The Party rules by written rules, and those rules bind it too.")

f("PB1", [["P10"]], 10, "communist_purge", [POL, COR], [idea("mdr_vnm_blazing_furnace"), corr_down(), pp(43)],
  "El horno ardiente", "The Blazing Furnace", "Trong crea el comité de lucha contra la corrupción: arde la lista de ministros, generales y secretarios provinciales.",
  "Trong sets up the anti-corruption steering committee: ministers, generals and provincial secretaries burn.", mutex=("PA1", "PC1", "PD1"), avail="date > 2012.9.1", ai=70)
f("PB2", [["PB1"]], 10, "restructuring_of_anticorruption_committee", [POL, COR], [corr_down(), tidea("mdr_vnm_cadre_fear", 1825)],
  "Disciplina de cuadros", "Cadre Discipline", "Cientos de funcionarios son sancionados y la burocracia se paraliza por miedo.",
  "Hundreds of officials are punished and the bureaucracy freezes in fear.", ai=45)
f("PB3", [["PB2"]], 10, "NKO_anti_corruption", [POL, COR], [idea("mdr_vnm_asset_declaration"), corr_down()],
  "Declaración de bienes", "Asset Declarations", "Los cargos del Partido declaran patrimonio y los fiscales revisan.",
  "Party posts declare wealth and prosecutors check.", ai=30)
f("PB4", [["PB2"]], 10, "secret_police", [POL, INT], [opin("GER", "mdr_vnm_rel_neg_15"), pp(37), corr_down()],
  "El caso Trinh Xuan Thanh", "The Trinh Xuan Thanh Case", "En 2017 un exdirigente huye a Berlín y es llevado de vuelta; Alemania expulsa a un diplomático.",
  "In 2017 an ex-official flees to Berlin and is taken back; Germany expels a diplomat.", avail="date > 2017.7.1", ai=30)
f("PB5", [["PB3"]], 10, "military_purge", [POL, MIL], [pp(29), exp(10), corr_down()],
  "Generales caen", "Generals Fall", "Almirantes y generales del Ejército pierden el cargo por contratos y terrenos.",
  "Admirals and army generals lose their posts over contracts and land.", avail="date > 2017.1.1", ai=25)
f("PB6", [["PB3", "PB4"]], 10, "SOV_unity_party", [POL], [stab(0.03), party(P_HARD, 0.03)],
  "Tercer mandato de Trong", "Trong's Third Term", "En 2021 Trong rompe el límite de edad y de mandatos para seguir al frente.",
  "In 2021 Trong breaks the age and term limits to stay in charge.", avail="date > 2021.1.1", ai=50)
f("PB7", [["PB6"]], 10, "Generic_Political_Purge", [POL], [pp(31), corr_down(), stab(-0.02)],
  "Caída de presidentes", "Presidents Resign", "Entre 2023 y 2024 dos presidentes dimiten por faltas de sus subordinados.",
  "Between 2023 and 2024 two presidents resign over their subordinates' failings.", avail="date > 2023.1.1", ai=35)
f("PB8", [["PB7"]], 10, "blr_referendum_belarus_2004", [POL], [stab(0.03), pp(43), tidea("mdr_vnm_blazing_furnace", 1095)],
  "To Lam, secretario general", "To Lam, General Secretary", "En agosto de 2024 muere Trong y el jefe de la policía toma el Partido.",
  "In August 2024 Trong dies and the police chief takes the Party.", avail="date > 2024.7.20", ai=60)
f("PB9", [["PB8"]], 10, "Great_northern_railway", [POL, ECO], [idea("mdr_vnm_provincial_merger"), tidea("mdr_vnm_digital_government", 1825)],
  "Fusión de provincias", "Provincial Mergers", "Las 63 provincias pasan a 34 y se recortan miles de cargos en 2025.",
  "The 63 provinces become 34 and thousands of posts are cut in 2025.", avail="date > 2025.1.1", ai=50)
f("PB10", [["PB9"]], 10, "Communist_Education", [POL, STA], [stab(0.05), pp(37), growth()],
  "Una era de ascenso nacional", "An Era of National Rising", "El XIV Congreso fija la meta de país de ingreso alto para 2045.",
  "The Fourteenth Congress sets the goal of a high-income country by 2045.", avail="date > 2025.9.1", ai=50)

f("PC1", [["P10"]], 10, "secret_police", [POL, INT], [idea("mdr_vnm_security_state"), party(P_HARD, 0.07), pp(31)],
  "El Estado de seguridad", "The Security State", "La policía y el aparato de seguridad pasan al centro del sistema.",
  "The police and security apparatus move to the centre of the system.", mutex=("PA1", "PB1", "PD1"), ai=aim(6, (3, "has_government = communism")))
f("PC2", [["PC1"]], 10, "cyberspace_protection", [POL, INT], [idea("mdr_vnm_cyber_law"), media_step(1)],
  "Ley de ciberseguridad", "Cybersecurity Law", "La ley de 2018 obliga a guardar datos en el país y a retirar contenido.",
  "The 2018 law forces data to stay in the country and content to be removed.", avail="date > 2017.6.1")
f("PC3", [["PC1"]], 10, "Generic_Spy_Communist", [POL, INT], [civil("surveillance", 3), pp(29)],
  "Vigilancia masiva", "Mass Surveillance", "Cámaras con reconocimiento facial en Hanói y Ciudad Ho Chi Minh.",
  "Facial-recognition cameras in Hanoi and Ho Chi Minh City.", avail="date > 2010.1.1")
f("PC4", [["PC2"]], 10, "political_arrests", [POL, INT], [media_step(1), civil("assembly", 3), stab(0.02)],
  "Bloggers presos", "Jailed Bloggers", "Los periodistas independientes y los bloggers van a la cárcel.",
  "Independent journalists and bloggers go to prison.")
f("PC5", [["PC3"]], 10, "Generic_Policeman", [POL, INT], [idea("mdr_vnm_gun_fear"), man(6000)],
  "Policía popular", "People's Police", "Agentes en cada manzana y brigadas de vecinos.", "Agents on every block and neighbourhood brigades.")
f("PC6", [["PC4", "PC5"]], 10, "arm_police_troops", [POL], [stab(0.05), party(P_HARD, 0.07)],
  "El culto a la estabilidad", "The Cult of Stability", "Cualquier crítica se presenta como amenaza al desarrollo y a la unidad.",
  "Any criticism is cast as a threat to development and unity.")
f("PC7", [["PC6"]], 10, "focus_generic_military_dictatorship", [POL, MIL], [ruling(P_JUNTA, False), idea("mdr_vnm_red_junta"), ws(0.05)],
  "El Ejército toma el Estado", "The Army Takes the State", "Las Fuerzas Armadas del Pueblo desplazan al aparato civil del Partido.",
  "The People's Armed Forces push aside the Party's civil apparatus.", ai=aim(1, (0, "mdr_ai_hist_war_blocked = yes")))
f("PC8", [["PC6"]], 10, "Generic_Red_Atomic", [POL, ECO], [growth(), pp(23), tidea("mdr_vnm_security_state", 1095)],
  "Empresas del Ejército y la policía", "Army and Police Companies", "Viettel y las empresas de seguridad crecen con contratos del Estado.",
  "Viettel and security firms grow on state contracts.")

f("PD1", [["P10"]], 10, "meeting", [POL], [idea("mdr_vnm_dialogue_table"), party(P_LIB, 0.05), pp(-19)],
  "Mesa de diálogo", "Dialogue Table", "El Partido escucha a disidentes, iglesias y exiliados en vez de encarcelarlos.",
  "The Party listens to dissidents, churches and exiles rather than jailing them.", mutex=("PA1", "PB1", "PC1"),
  ai=aim(1, (0, "mdr_ai_hist_war_blocked = yes")))
f("PD2", [["PD1"]], 10, "Generic_Liberalism", [POL], [party(P_LIB, 0.07), civil("assembly", 2), media_step(-1)],
  "Libertad de reunión", "Freedom of Assembly", "Las manifestaciones pacíficas dejan de ser delito.", "Peaceful demonstrations stop being a crime.",
  ai=aim(1, (0, "mdr_ai_hist_war_blocked = yes")))
f("PD3", [["PD2"]], 10, "liberal_press", [POL, INT], [media(1), party(P_LIB, 0.05)],
  "Prensa libre", "Free Press", "Se abre la prensa privada y se suprimen los censores.", "Private press opens and the censors go.",
  ai=aim(1, (0, "mdr_ai_hist_war_blocked = yes")))
f("PD4", [["PD2"]], 10, "Generic_Woman", [POL, INT], [civil("ngo", 1), civil("union", 1), stab(0.03)],
  "Sociedad civil y sindicatos libres", "Free Civil Society and Unions", "Las asociaciones y los sindicatos dejan de depender del Frente de la Patria.",
  "Associations and unions stop depending on the Fatherland Front.", ai=aim(1, (0, "mdr_ai_hist_war_blocked = yes")))
f("PD5", [["PD3", "PD4"]], 10, "focus_AFG_parliamentary_democracy", [POL], [ruling(P_LIB, True), idea("mdr_vnm_multiparty"), pp(37)],
  "Elecciones con varios partidos", "Multiparty Elections", "Se legalizan los partidos y se convocan elecciones competitivas.",
  "Parties are legalised and competitive elections are called.", ai=aim(1, (0, "mdr_ai_hist_war_blocked = yes")))
f("PD6", [["PD5"]], 10, "MEX_Rewrite_the_constitution", [POL], [idea("mdr_vnm_constituent"), stab(0.04)],
  "Asamblea constituyente", "Constituent Assembly", "Una nueva constitución fija poderes, derechos y un tribunal supremo.",
  "A new constitution sets powers, rights and a supreme court.", ai=aim(1, (0, "mdr_ai_hist_war_blocked = yes")))
f("PD7", [["PD6"]], 10, "Internet_party", [POL, STA], [stab(0.05), pp(43), corr_down()],
  "La Tercera República", "The Third Republic", "Vietnam cierra el viejo sistema del partido único.", "Vietnam closes the old one-party system.",
  ai=aim(1, (0, "mdr_ai_hist_war_blocked = yes")))

# ---- state capacity (all paths) ----
f("P12", [["P8"]], 10, "Generic_Major_City", [POL, INT], [tidea("mdr_vnm_digital_government", 1460), pp(19)],
  "Gobierno electrónico", "E-Government", "Portales de trámites, firma digital y pagos de impuestos por internet.",
  "Paperwork portals, digital signature and online tax payments.", avail="date > 2013.1.1", ai=25)
f("P13", [["P12"]], 10, "computer", [POL, ECO], [growth(), pp(17)],
  "Identidad digital nacional", "National Digital ID", "Un documento único para trámites, banca y salud (Proyecto 06).",
  "A single document for paperwork, banking and health (Project 06).", avail="date > 2021.6.1", ai=20)
f("P14", [["P11"]], 10, "GEO_Industrialize_the_Countryside", [POL, INT], [stab(0.03), tidea("mdr_vnm_grassroots_democracy", 1460)],
  "Nueva ruralidad", "New Countryside", "Un programa nacional de comunas modelo en todas las provincias.",
  "A national programme of model communes in every province.", avail="date > 2010.1.1", ai=20)
f("P15", [["P14"]], 10, "Generic_Religious_Unity", [POL, STA], [stab(0.03), pp(17), party(P_FRONT, 0.03)],
  "Diálogo con las religiones", "Dialogue with the Religions", "Budistas, católicos, caodaístas y Hoa Hao reciben reglas claras de registro.",
  "Buddhists, Catholics, Cao Dai and Hoa Hao receive clear registration rules.", ai=20)
f("P16", [["P11"]], 10, "Generic_Working_Women", [POL, STA], [stab(0.02), pp(15), party(P_FRONT, 0.03)],
  "El Frente de la Patria", "The Fatherland Front", "El Frente reúne sindicatos, mujeres y veteranos bajo la guía del Partido.",
  "The Front gathers unions, women and veterans under Party guidance.", ai=20)
f("P17", [["P5"]], 10, "zaibatsu", [POL, ECO], [money(0.07), corr_up()],
  "Las empresas estatales como grupos", "State Firms as Conglomerates", "Vinashin, Vinatex y PetroVietnam crecen como grandes grupos con poca vigilancia.",
  "Vinashin, Vinatex and PetroVietnam grow as big groups with little oversight.", ai=15)
f("P18", [["P10"]], 10, "election2", [POL], [corr_down(), pp(19), stab(0.02)],
  "Una Asamblea menos sumisa", "A Less Docile Assembly", "La Asamblea Nacional rechaza proyectos grandes, como el tren de alta velocidad en 2010.",
  "The National Assembly rejects big projects, like the high-speed rail in 2010.", avail="date > 2010.6.1", ai=15)
f("P19", [["P16"], ["P15"]], 10, "arm_free_market", [POL, STA], [stab(0.05), pp(23)],
  "Unidad nacional", "National Unity", "El Partido presenta el país como una sola familia de 54 etnias.",
  "The Party presents the country as one family of 54 ethnic groups.", ai=20)
f("P20", [["PA9", "PB10", "PC8"]], 10, "congress_ironman", [POL, STA], [stab(0.05), pp(41), growth()],
  "Camino a 2045", "Road to 2045", "Cien años después de la independencia, el país fija su rumbo político.",
  "A century after independence, the country fixes its political course.", avail="date > 2025.1.1", ai=30)

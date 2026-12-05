# Diplomacy branch: bamboo diplomacy, China, the United States, Russia, India, Japan, Korea, EU, ASEAN and the UN.
# Three exclusive alignments after the 2011 base work: bamboo (historical), Beijing tilt, Washington-Tokyo tilt.

idea_def("mdr_vnm_asean_member", "ASEAN_Member", {"receiving_investment_cost_modifier": -0.03, "stability_factor": 0.01},
         "Miembro de ASEAN", "ASEAN Member", "Vietnam está en ASEAN desde 1995 y la usa como escudo diplomático.", "Vietnam has been in ASEAN since 1995 and uses it as a diplomatic shield.")
idea_def("mdr_vnm_four_nos", "democracy", {"stability_factor": 0.02, "political_power_gain": 0.03},
         "Cuatro noes", "Four Noes", "Sin alianzas, sin bases extranjeras, sin aliarse con uno contra otro y sin amenazar con la fuerza.", "No alliances, no foreign bases, no siding with one against another, no threat of force.")
idea_def("mdr_vnm_bamboo", "gateway_to_asia", {"political_power_gain": 0.04, "receiving_investment_cost_modifier": -0.04},
         "Diplomacia de bambú", "Bamboo Diplomacy", "Raíces firmes, tronco flexible: tratar con todas las potencias sin atarse a ninguna.", "Firm roots, flexible trunk: deal with every power and bind to none.")
idea_def("mdr_vnm_beijing_tilt", "nko_china_invest_idea", {"tax_gain_multiplier_modifier": 0.03, "political_power_factor": 0.04, "stability_factor": -0.01},
         "Cerca de Pekín", "Close to Beijing", "Inversión y trenes chinos a cambio de callar en el Mar de China Meridional.", "Chinese investment and trains in return for silence on the South China Sea.")
idea_def("mdr_vnm_us_tilt", "USA_USAID", {"receiving_investment_cost_modifier": -0.06, "army_org_factor": 0.02, "stability_factor": -0.01},
         "Cerca de Washington y Tokio", "Close to Washington and Tokyo", "Entrenamiento, armas y préstamos occidentales, con la ira de China.", "Western training, arms and loans, with China's anger.")
idea_def("mdr_vnm_russia_ties", "sov_invest_ben", {"army_defence_factor": 0.03, "political_power_gain": 0.02},
         "Lazos con Rusia", "Ties with Russia", "Armas, petróleo y formación militar desde la era soviética.", "Arms, oil and military training since the Soviet era.")
idea_def("mdr_vnm_japan_oda", "dutch_aid_idea", {"productivity_growth_modifier": 0.003, "receiving_investment_cost_modifier": -0.03},
         "Ayuda japonesa", "Japanese Aid", "Japón es el mayor donante de ayuda al desarrollo.", "Japan is the biggest development aid donor.")
idea_def("mdr_vnm_unsc_seat", "wto_icon", {"political_power_gain": 0.05, "stability_factor": 0.01},
         "Asiento en el Consejo de Seguridad", "Security Council Seat", "Miembro no permanente en 2008-2009 y 2020-2021.", "Non-permanent member in 2008-2009 and 2020-2021.")
idea_def("mdr_vnm_asean_chair", "ASEAN_Member", {"political_power_gain": 0.04, "stability_factor": 0.01},
         "Presidencia de ASEAN", "ASEAN Chairmanship", "Hanói preside el bloque en 2010 y en 2020.", "Hanoi chairs the bloc in 2010 and in 2020.")
idea_def("mdr_vnm_oil_rig_riots", "BRA_nationalism_rise", {"stability_factor": -0.03, "war_support_factor": 0.04},
         "Disturbios por la plataforma", "Oil-Rig Riots", "En mayo de 2014 turbas queman fábricas con capital chino.", "In May 2014 mobs burn factories with Chinese capital.")
idea_def("mdr_vnm_eu_partner", "EU_Roundel", {"receiving_investment_cost_modifier": -0.03, "tax_gain_multiplier_modifier": 0.02},
         "Socio de la Unión Europea", "EU Partner", "Acuerdo de asociación y comercio con Bruselas.", "Partnership and trade agreement with Brussels.")
idea_def("mdr_vnm_india_ties", "india1", {"army_defence_factor": 0.02, "political_power_gain": 0.02},
         "Amistad con la India", "Friendship with India", "Asociación estratégica y venta de misiles.", "Strategic partnership and missile sales.")

f("D1", [], 5, "align_to_asean", [DIP], [idea("mdr_vnm_asean_member"), pp(23)],
  "ASEAN primero", "ASEAN First", "Vietnam entró en 1995; el bloque es la base de su política exterior.", "Vietnam joined in 1995; the bloc is the base of its foreign policy.", ai=50)
f("D2", [["D1"]], 10, "Generic_Secret_Meeting", [DIP], [idea("mdr_vnm_four_nos"), pp(19)],
  "Los cuatro noes", "The Four Noes", "El libro blanco de defensa fija la neutralidad activa.", "The defence white paper sets active neutrality.", ai=40)
f("D3", [["D2"]], 10, "Trade_with_the_east", [DIP], [idea("mdr_vnm_bamboo"), opin("USA", "mdr_vnm_rel_15"), opin("CHI", "mdr_vnm_rel_15"), opin("SOV", "mdr_vnm_rel_15")],
  "Diplomacia de bambú", "Bamboo Diplomacy", "Amistad con todos: China, Estados Unidos, Rusia, India, Japón y la UE.",
  "Friendship with everyone: China, the United States, Russia, India, Japan and the EU.", mutex=("D4", "D5"), ai=60)
f("D4", [["D2"]], 10, "CHI_pro_china_nko", [DIP], [idea("mdr_vnm_beijing_tilt"), opin("CHI", "mdr_vnm_rel_50"), opin("USA", "mdr_vnm_rel_neg_15"), build(NOR, "infrastructure")],
  "Acercarse a Pekín", "Closer to Beijing", "Los dos partidos hermanos pactan: inversión a cambio de silencio.", "The two sister parties strike a deal: investment in return for silence.",
  mutex=("D3", "D5"), ai=aim(5, (0, "mdr_ai_hist_war_blocked = yes")))
f("D5", [["D2"]], 10, "alliance_USA_CHI", [DIP, MIL], [idea("mdr_vnm_us_tilt"), opin("USA", "mdr_vnm_rel_50"), opin("JAP", "mdr_vnm_rel_25"), opin("CHI", "mdr_vnm_rel_neg_25")],
  "Hacia Washington y Tokio", "Towards Washington and Tokyo", "Una asociación de seguridad abierta con las democracias del Pacífico.", "An open security partnership with the Pacific democracies.",
  mutex=("D3", "D4"), ai=aim(4, (0, "mdr_ai_hist_war_blocked = yes")))

# China
f("D6", [["D1"]], 10, "CHI_cpc_party", [DIP], [opin("CHI", "mdr_vnm_rel_15"), pp(17)],
  "Diálogo entre partidos hermanos", "Sister Party Dialogue", "Los secretarios generales se visitan cada año; los partidos hablan antes que los gobiernos.", "The general secretaries visit every year; the parties talk before the governments.", ai=40)
f("D7", [["D6"]], 10, "focus_CHI_g2_summit", [DIP], [opin("CHI", "mdr_vnm_rel_15"), money(0.05)],
  "Tratado de frontera terrestre", "Land Border Treaty", "El tratado de 1999 y la demarcación de 2008 cierran 1.300 km de frontera y el Golfo de Tonkín.", "The 1999 treaty and the 2008 demarcation close 1,300 km of border and the Gulf of Tonkin.", avail="date > 2008.1.1", ai=40)
f("D8", [["D6"]], 10, "Generic_Imperial_China_Diplomacy", [DIP, ECO], [opin("CHI", "mdr_vnm_rel_15"), money(0.07)],
  "Comercio fronterizo con China", "Border Trade with China", "Lang Son y Lao Cai se llenan de camiones.", "Lang Son and Lao Cai fill with trucks.", ai=30)
f("D9", [["D8"]], 10, "IND_silkroad", [DIP, ECO], [build(NOR, "infrastructure"), idea("mdr_vnm_expressways")],
  "Corredor Hanói-Kunming", "Hanoi-Kunming Corridor", "Trenes y autopistas que unen Yunnan con el puerto de Hai Phong.", "Trains and expressways linking Yunnan with Hai Phong port.", avail="date > 2004.1.1", ai=20)
f("D10", [["D7"]], 10, "algeria_riots", [DIP, STA], [idea("mdr_vnm_oil_rig_riots"), opin("CHI", "mdr_vnm_rel_neg_25"), ws(0.05)],
  "La plataforma HYSY-981", "The HYSY-981 Oil Rig", "En mayo de 2014 China planta una plataforma frente a las Paracel y estallan los disturbios.", "In May 2014 China parks a rig off the Paracels and riots break out.", avail="date > 2014.5.1", ai=70)
f("D11", [["D10"]], 10, "Generic_Redraw_Borders", [DIP], [rmidea("mdr_vnm_oil_rig_riots"), opin("CHI", "mdr_vnm_rel_15"), stab(0.02)],
  "Calmar con Pekín", "Calming Beijing", "Se retira la plataforma y los dos partidos vuelven a hablar.", "The rig leaves and the two parties talk again.", ai=40)
f("D12", [["D11"]], 10, "CHI_russia_china_equal_partners", [DIP, ECO], [opin("CHI", "mdr_vnm_rel_25"), money(0.11)],
  "Comunidad de destino compartido", "Community of Shared Future", "En 2023 Xi Jinping visita Hanói y firma la comunidad de destino.", "In 2023 Xi Jinping visits Hanoi and signs the community of shared future.", avail="date > 2023.12.1", ai=35)

# United States
f("D13", [["D3"], ["E2"]], 10, "american_partnerships", [DIP], [opin("USA", "mdr_vnm_rel_15"), pp(19)],
  "Normalizar con EE. UU.", "Normalising with the US", "Desde 1995 hay relaciones; en 2000 Clinton visita Hanói.", "Relations date from 1995; in 2000 Clinton visits Hanoi.", ai=40)
f("D14", [["D13"]], 10, "Generic_Secret_Meeting", [DIP, MIL], [opin("USA", "mdr_vnm_rel_15"), exp(5)],
  "Visitas de la Armada de EE. UU.", "US Navy Visits", "Un portaaviones en Da Nang en 2018.", "A carrier at Da Nang in 2018.", avail="date > 2003.1.1", ai=30)
f("D15", [["D13"]], 10, "intelligence_exchange", [DIP], [opin("USA", "mdr_vnm_rel_15"), tidea("mdr_vnm_japan_oda", 730)],
  "Asociación integral con EE. UU.", "Comprehensive Partnership with the US", "El acuerdo de 2013 abre el diálogo político, comercio y cultura.", "The 2013 agreement opens political, trade and cultural dialogue.", avail="date > 2013.7.1", ai=40)
f("D16", [["D15"]], 10, "ISR_viet_gun", [DIP, MIL], [opin("USA", "mdr_vnm_rel_25"), exp(10)],
  "Fin del embargo de armas", "End of the Arms Embargo", "Obama lo levanta en mayo de 2016 en Hanói.", "Obama lifts it in May 2016 in Hanoi.", avail="date > 2016.5.1", ai=45)
f("D17", [["D16"]], 10, "alliance_with_asia", [DIP, ECO], [opin("USA", "mdr_vnm_rel_50"), pp(29)],
  "Asociación estratégica integral", "Comprehensive Strategic Partnership", "En septiembre de 2023 Biden y Trong elevan el vínculo al nivel más alto de Vietnam.", "In September 2023 Biden and Trong raise the tie to Vietnam's top level.", avail="date > 2023.9.1", ai=50)

# Russia and India
f("D18", [["D1"]], 10, "SOV_asian_ambitions1", [DIP], [idea("mdr_vnm_russia_ties"), opin("SOV", "mdr_vnm_rel_15")],
  "Asociación estratégica con Rusia", "Strategic Partnership with Russia", "Firmada en 2001; Moscú sigue siendo el proveedor principal de armas.", "Signed in 2001; Moscow remains the main arms supplier.", avail="date > 2001.3.1", ai=35)
f("D19", [["D18"]], 10, "Focus_Red_Army", [DIP, MIL], [opin("SOV", "mdr_vnm_rel_15"), exp(10)],
  "Cazas Su-30 y submarinos Kilo", "Su-30 Fighters and Kilo Submarines", "Seis submarinos y decenas de Su-30MK2.", "Six submarines and dozens of Su-30MK2s.", avail="date > 2005.1.1", ai=40)
f("D20", [["D18"]], 10, "EU_banking_new", [DIP, ECO], [opin("SOV", "mdr_vnm_rel_15"), money(0.07)],
  "Gazprom y Rosneft en el Mar de China", "Gazprom and Rosneft in the South China Sea", "Rusia explora gas en los bloques que China reclama.", "Russia explores gas in blocks that China claims.", avail="date > 2008.1.1", ai=25)
f("D21", [["D18"]], 10, "align_to_russia", [DIP, MIL], [opin("SOV", "mdr_vnm_rel_25"), pp(17)],
  "Asociación integral con Rusia", "Comprehensive Strategic Partnership with Russia", "La visita de Putin en 2012 sube el nivel de la relación.", "Putin's 2012 visit raises the relationship.", avail="date > 2012.1.1", ai=30)
f("D22", [["D1"]], 10, "Influence_South_Asia", [DIP], [idea("mdr_vnm_india_ties"), opin("RAJ", "mdr_vnm_rel_15")],
  "Asociación estratégica con la India", "Strategic Partnership with India", "Firmada en 2007; la India vende petróleo y misiles.", "Signed in 2007; India sells oil and missiles.", avail="date > 2007.1.1", ai=30)
f("D23", [["D22"]], 10, "IND_expander", [DIP, ECO], [opin("RAJ", "mdr_vnm_rel_15"), res(SGN, "oil", 2)],
  "ONGC en el bloque 128", "ONGC in Block 128", "Una petrolera india perfora en aguas que China reclama.", "An Indian oil company drills in waters China claims.", ai=25)
f("D24", [["D23"]], 10, "SIA_missiles", [DIP, MIL], [opin("RAJ", "mdr_vnm_rel_25"), exp(10)],
  "BrahMos para Vietnam", "BrahMos for Vietnam", "Las conversaciones sobre misiles antibuque avanzan por años.", "Talks on anti-ship missiles go on for years.", avail="date > 2016.1.1", ai=25)

# Japan, Korea, EU, UN
f("D25", [["D3"], ["E4"]], 10, "Generic_Republican_Japanese_Diplomacy", [DIP, ECO], [idea("mdr_vnm_japan_oda"), opin("JAP", "mdr_vnm_rel_25")],
  "Asociación estratégica con Japón", "Strategic Partnership with Japan", "La ayuda japonesa financia puentes, aeropuertos y el metro.", "Japanese aid finances bridges, airports and the metro.", avail="date > 2006.10.1", ai=45)
f("D26", [["D25"]], 10, "JAP_russian_diplomacy", [DIP, MIL], [opin("JAP", "mdr_vnm_rel_25"), exp(5)],
  "Barcos patrulla japoneses", "Japanese Patrol Boats", "Seis guardacostas gratis y entrenamiento marítimo (2014-2023).", "Six free coast guard vessels and maritime training (2014-2023).", avail="date > 2014.1.1", ai=35)
f("D27", [["D25"]], 10, "NKO_korea_peace", [DIP, ECO], [opin("KOR", "mdr_vnm_rel_25"), money(0.07)],
  "Corea del Sur", "South Korea", "Los chaebol y los matrimonios mixtos acercan los dos países.", "The chaebol and mixed marriages bring the two countries closer.", ai=35)
f("D28", [["D27"]], 10, "EU_2013", [DIP, ECO], [idea("mdr_vnm_eu_partner"), opin("GER", "mdr_vnm_rel_15"), opin("FRA", "mdr_vnm_rel_15")],
  "Acuerdo de asociación con la UE", "EU Partnership Agreement", "Vigente desde 2016, abre la vía al acuerdo comercial.", "In force since 2016, it opens the way to the trade deal.", avail="date > 2012.6.1", ai=40)
f("D29", [["D1"]], 10, "focus_AST_torres_strait_batallion", [DIP], [opin("AST", "mdr_vnm_rel_15"), opin("CAN", "mdr_vnm_rel_15")],
  "Australia y Canadá", "Australia and Canada", "Socios comerciales y de educación; muchos estudiantes viajan allí.", "Trade and education partners; many students travel there.", ai=20)
f("D30", [["D1"]], 10, "arm_sport", [DIP], [idea("mdr_vnm_asean_chair"), pp(17)],
  "Presidencia de ASEAN", "ASEAN Chair", "Hanói preside en 2010 y 2020.", "Hanoi chairs in 2010 and 2020.", avail="date > 2009.6.1", ai=40)
f("D31", [["D30"]], 10, "EU_UNSC", [DIP], [idea("mdr_vnm_unsc_seat"), pp(23)],
  "Consejo de Seguridad", "Security Council", "Dos mandatos no permanentes para sentarse con los grandes.", "Two non-permanent terms to sit with the great powers.", avail="date > 2007.10.1", ai=35)
f("D32", [["D31"]], 10, "ARM_peacekeepers", [DIP, MIL], [exp(10), pp(11)],
  "Cascos azules", "Blue Helmets", "Hospitales de campaña y policías en Sudán del Sur y la República Centroafricana.", "Field hospitals and police in South Sudan and the Central African Republic.", avail="date > 2014.1.1", ai=25)
f("D33", [["D2"]], 10, "Generic_Intelligence_Gathering", [DIP], [pp(17), stab(0.02)],
  "Libro blanco de defensa", "Defence White Paper", "Explica al mundo que Vietnam no se alía con nadie.", "Tells the world that Vietnam allies with nobody.", avail="date > 2009.1.1", ai=20)
f("D34", [["D3", "D4", "D5"]], 10, "FRA_Internationale_Congress", [DIP], [pp(29), stab(0.03)],
  "Amigo de todos", "Friend to All", "La política exterior de 2030 busca equilibrio entre las grandes potencias.", "The foreign policy of 2030 seeks balance among the great powers.", ai=30)
f("D35", [["D34"]], 10, "asian_investment", [DIP, ECO], [money(0.07), tidea("mdr_vnm_bamboo", 1825)],
  "Diplomacia económica", "Economic Diplomacy", "Los embajadores se ocupan de captar inversión y vender productos.", "Ambassadors work on drawing investment and selling products.", ai=25)
f("D36", [["D5"]], 10, "NATO_squad_doctrine", [DIP, MIL], [exp(15), opin("AST", "mdr_vnm_rel_25")],
  "Ejercicios con el Quad", "Exercises with the Quad", "Maniobras con Estados Unidos, Japón, India y Australia.", "Manoeuvres with the United States, Japan, India and Australia.", ai=aim(4, (0, "mdr_ai_hist_war_blocked = yes")))
f("D37", [["D4"]], 10, "CHI_pro_china_russia", [DIP, ECO], [build(NEA, "infrastructure"), money(0.13)],
  "Ferrocarriles con China", "Railways with China", "Líneas de trocha estándar hacia Yunnan y Guangxi.", "Standard-gauge lines towards Yunnan and Guangxi.", ai=aim(3, (0, "mdr_ai_hist_war_blocked = yes")))

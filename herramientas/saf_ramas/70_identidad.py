# South Africa, identity branch (I): the rainbow nation, the TRC, languages, rugby and the World Cup, Mandela, decolonisation, and two ahistorical roads
# (Afrikaner autonomy and Africanist nationalism, which an AI cannot take before 2030).
# Runs inside make_sudafrica.py.

# ---- spirits ----
idea_def("mdr_saf_rainbow_nation", "national_unity", {"stability_factor": 0.04, "political_power_gain": 0.02, "war_support_factor": 0.02},
         "La nación arcoíris", "The Rainbow Nation", "Una promesa de convivencia entre todos los colores y credos.", "A promise of coexistence among all colours and creeds.")
idea_def("mdr_saf_trc", "prisoners", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "Verdad y reconciliación", "Truth and Reconciliation", "La Comisión escuchó a 21.000 víctimas y concedió amnistías a quienes confesaron.", "The Commission heard 21,000 victims and granted amnesties to those who confessed.")
idea_def("mdr_saf_languages", "african_tribalism", {"stability_factor": 0.02, "research_speed_factor": 0.01},
         "Once idiomas oficiales", "Eleven Official Languages", "Zulú, xhosa, afrikáans, inglés y siete más con derechos iguales.", "Zulu, Xhosa, Afrikaans, English and seven more with equal rights.")
idea_def("mdr_saf_rugby_unity", "arm_sport", {"stability_factor": 0.03, "war_support_factor": 0.02},
         "Springboks unidos", "United Springboks", "El título de 1995 y los de 2007, 2019 y 2023 unen a un país entero.", "The 1995 title and those of 2007, 2019 and 2023 unite a whole country.")
idea_def("mdr_saf_world_cup", "tourism", {"stability_factor": 0.03, "tax_gain_multiplier_modifier": 0.03, "production_speed_buildings_factor": 0.03},
         "Mundial de 2010", "2010 World Cup", "Diez estadios, un tren rápido y cuatro semanas de orgullo.", "Ten stadiums, a fast train and four weeks of pride.")
idea_def("mdr_saf_mandela_legacy", "national_unity", {"stability_factor": 0.04, "political_power_gain": 0.03},
         "Legado de Mandela", "Mandela's Legacy", "Su muerte en 2013 recuerda al país lo que logró.", "His death in 2013 reminds the country of what it achieved.")
idea_def("mdr_saf_decolonisation", "youth_radicalization", {"research_speed_factor": 0.01, "political_power_gain": 0.03, "stability_factor": -0.02},
         "Descolonización", "Decolonisation", "Estatuas retiradas y currículos revisados desde 2015.", "Statues removed and curricula revised from 2015.")
idea_def("mdr_saf_shared_heritage", "national_unity", {"stability_factor": 0.03, "tax_gain_multiplier_modifier": 0.01},
         "Patrimonio compartido", "Shared Heritage", "Monumentos y museos cuentan varias historias a la vez.", "Monuments and museums tell several stories at once.")
idea_def("mdr_saf_ubuntu", "national_unity", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "Ubuntu", "Ubuntu", "\"Soy porque somos\": una ética comunitaria en la política.", "\"I am because we are\": a communal ethic in politics.")
idea_def("mdr_saf_khoisan", "african_tribalism", {"stability_factor": 0.02},
         "Reconocimiento khoisan", "Khoisan Recognition", "La ley de 2019 reconoce a los líderes khoi y san.", "The 2019 law recognises Khoi and San leaders.")
idea_def("mdr_saf_social_cohesion", "national_unity", {"stability_factor": 0.03, "political_power_gain": 0.01},
         "Cohesión social", "Social Cohesion", "Cumbres y programas para romper las barreras entre comunidades.", "Summits and programmes to break the barriers between communities.")
idea_def("mdr_saf_afrikaner_autonomy", "landowners", {"political_power_gain": 0.04, "stability_factor": -0.03, "war_support_factor": 0.02},
         "Autonomía afrikáner", "Afrikaner Autonomy", "Orania y otras comunidades piden gobernarse solas.", "Orania and other communities ask to govern themselves.")
idea_def("mdr_saf_africanist", "african_tribalism", {"political_power_gain": 0.05, "stability_factor": -0.03, "receiving_investment_cost_modifier": 0.04},
         "Africanismo militante", "Militant Africanism", "Un nacionalismo negro que rechaza el pacto de 1994.", "A black nationalism that rejects the 1994 settlement.")
idea_def("mdr_saf_robben", "tourism", {"tax_gain_multiplier_modifier": 0.02, "stability_factor": 0.01},
         "Robben Island y la Cuna de la Humanidad", "Robben Island and the Cradle of Humankind", "Dos sitios de la UNESCO atraen visitantes.", "Two UNESCO sites draw visitors.")
idea_def("mdr_saf_culture_export", "economic_boom", {"tax_gain_multiplier_modifier": 0.01, "stability_factor": 0.02},
         "Música, cine y letras", "Music, Film and Letters", "Del kwaito al amapiano, de Coetzee a Trevor Noah.", "From kwaito to amapiano, from Coetzee to Trevor Noah.")

# ---- trunk ----
f("I1", [], 5, "focus_DEN_national_unity", [STA], [idea("mdr_saf_rainbow_nation"), pp(31)],
  "La nación arcoíris", "The Rainbow Nation",
  "Desmond Tutu bautizó así al país nuevo: una convivencia posible, aunque difícil.",
  "Desmond Tutu gave the new country this name: a coexistence that is possible, though hard.", ai=40)
f("I2", [["I1"]], 10, "ITA_Focus_Prisoners_Rights", [STA, POL], [idea("mdr_saf_trc"), stab(0.03)],
  "La Comisión de la Verdad y la Reconciliación", "The Truth and Reconciliation Commission",
  "El informe final de 2003 enumera crímenes de ambos lados y recomienda reparaciones que se pagan poco.",
  "The 2003 final report lists crimes on both sides and recommends reparations that are paid little.", ai=30)
f("I3", [["I1"]], 10, "Generic_Religious_Unity", [STA], [idea("mdr_saf_languages"), stab(0.02)],
  "Once idiomas oficiales", "Eleven Official Languages",
  "La Junta Panafricana de Lenguas protege el zulú, el xhosa, el afrikáans y los demás.",
  "The Pan South African Language Board protects Zulu, Xhosa, Afrikaans and the rest.", ai=30)
f("I4", [["I1"]], 10, "arm_sport", [STA], [idea("mdr_saf_rugby_unity"), stab(0.02)],
  "El rugby de 1995 y de 2007", "Rugby of 1995 and 2007",
  "El Springbok pasa de símbolo del apartheid a un equipo del país entero que gana en 2007.",
  "The Springbok goes from apartheid symbol to a whole-country team that wins in 2007.", avail="date > 2007.10.20", ai=30)
f("I5", [["I1"]], 10, "Generic_Major_City", [STA], [stab(0.02), pp(11)],
  "Nuevos nombres para las ciudades", "New Names for the Cities",
  "Pretoria se vuelve Tshwane en 2005 y Port Elizabeth, Gqeberha en 2021.",
  "Pretoria becomes Tshwane in 2005 and Port Elizabeth becomes Gqeberha in 2021.", avail="date > 2005.2.1", ai=20)
f("I6", [["I4"]], 10, "SIN_expand_changi_airport_area_phase1", [STA, ECO], ["mdr_saf_world_cup_start = yes"],
  "El Mundial de 2010", "The 2010 World Cup",
  "África recibe por primera vez la Copa: diez estadios, trenes y un país en fiesta.",
  "Africa hosts the Cup for the first time: ten stadiums, trains and a country in celebration.", avail="date > 2010.6.1", ai=40)
f("I7", [["I6"]], 10, "Generic_Public_Works", [STA, ECO], [idea("mdr_saf_world_cup"), build(GAU, "infrastructure"), build(WCA, "infrastructure")],
  "El legado de los estadios", "The Stadium Legacy",
  "Soccer City, Moses Mabhida y el estadio de Ciudad del Cabo quedan en uso, aunque con costos altos.",
  "Soccer City, Moses Mabhida and Cape Town stadium stay in use, though at high cost.", avail="date > 2010.7.15", ai=30)
f("I8", [["I2"]], 10, "Generic_Religious_Unity", [STA], [idea("mdr_saf_ubuntu"), pp(17)],
  "Ubuntu como política", "Ubuntu as Policy",
  "La ética comunitaria guía los consejos de barrio y la mediación.",
  "A communal ethic guides ward councils and mediation.", ai=25)
f("I9", [["I3"]], 10, "film_industry", [STA, ECO], [idea("mdr_saf_culture_export"), money(0.13)],
  "Música, cine y letras", "Music, Film and Letters",
  "Coetzee gana el Nobel en 2003, el kwaito y el amapiano llenan pistas y el cine de Ciudad del Cabo crece.",
  "Coetzee wins the Nobel in 2003, kwaito and amapiano fill dance floors and Cape Town film grows.", ai=25)
f("I10", [["I1"]], 10, "Generic_Religious_Unity", [STA], [stab(0.03), pp(11)],
  "Iglesias y religiones", "Churches and Faiths",
  "La Iglesia Cristiana de Sión, las iglesias reformadas, el islam del Cabo y el hinduismo de Durban conviven.",
  "The Zion Christian Church, the reformed churches, Cape Islam and Durban Hinduism live side by side.", ai=20)
f("I11", [["I1"]], 10, "Zulu_Nat", [STA, INT], [stab(0.03), party(P_IFP, 0.03)],
  "El reino zulú", "The Zulu Kingdom",
  "El rey Goodwill Zwelithini y KwaZulu-Natal siguen siendo un poder cultural y político.",
  "King Goodwill Zwelithini and KwaZulu-Natal remain a cultural and political power.", ai=20)
f("I12", [["I8"]], 10, "Generic_Religious_Unity", [STA, POL], [idea("mdr_saf_khoisan"), pp(11)],
  "Los khoi y los san", "The Khoi and the San",
  "La ley de 2019 reconoce a los pueblos originarios del sur.",
  "The 2019 law recognises the original peoples of the south.", avail="date > 2019.1.1", ai=20)
f("I13", [["I2"]], 10, "focus_DEN_national_unity", [STA], [idea("mdr_saf_social_cohesion"), stab(0.02)],
  "Cumbre de cohesión social", "Social Cohesion Summit",
  "En 2012 el gobierno reúne a iglesias, sindicatos y empresas para la cohesión social.",
  "In 2012 the government gathers churches, unions and firms for social cohesion.", avail="date > 2012.7.1", ai=25)
f("I14", [["I3"]], 10, "Generic_Cult_of_Reason", [STA], [stab(0.02), pp(11)],
  "Lenguaje de señas, idioma 12", "Sign Language, Language 12",
  "La reforma de 2023 hace oficial el lenguaje de señas.",
  "The 2023 reform makes sign language official.", avail="date > 2023.4.1", ai=20)
f("I15", [["I1"]], 10, "SAF_commonwealth_ties", [STA, ECO], [idea("mdr_saf_robben"), build(WCA, "infrastructure")],
  "Robben Island y el patrimonio mundial", "Robben Island and World Heritage",
  "La prisión de Mandela y la Cuna de la Humanidad se vuelven sitios de la UNESCO.",
  "Mandela's prison and the Cradle of Humankind become UNESCO sites.", ai=25)

# ---- Mandela and the 2015 fork ----
f("I20", [["I8"]], 10, "Generic_Religious_Unity", [STA], [idea("mdr_saf_mandela_legacy"), stab(0.03)],
  "La muerte de Mandela", "Mandela's Death",
  "El 5 de diciembre de 2013 muere Nelson Mandela; diez días de duelo con jefes de Estado de todo el mundo.",
  "On 5 December 2013 Nelson Mandela dies; ten days of mourning with heads of state from everywhere.", avail="date > 2013.12.5", ai=40)
f("I21", [["I20"]], 10, "BRA_rio_statue", [STA, POL], [idea("mdr_saf_decolonisation"), pp(-11)],
  "Rhodes debe caer", "Rhodes Must Fall",
  "En marzo de 2015 estudiantes retiran la estatua de Cecil Rhodes en la Universidad de Ciudad del Cabo.",
  "In March 2015 students take down the statue of Cecil Rhodes at the University of Cape Town.", avail="date > 2015.3.1", ai=40)
f("I22A", [["I21"]], 10, "Generic_Redraw_Borders", [STA, RES], [idea("mdr_saf_decolonisation"), pp(23)],
  "Descolonizar el currículo", "Decolonise the Curriculum",
  "Las universidades sacan autores, cambian planes y priorizan el conocimiento africano.",
  "Universities drop authors, change syllabi and prioritise African knowledge.", mutex=("I22B",), ai=25)
f("I22B", [["I21"]], 10, "Generic_Religious_Unity", [STA], [idea("mdr_saf_shared_heritage"), stab(0.03)],
  "Patrimonio compartido", "Shared Heritage",
  "Las estatuas se explican con placas y se agregan nuevos monumentos.",
  "Statues are explained with plaques and new monuments are added.", mutex=("I22A",), ai=20)

# ---- two ahistorical roads ----
f("I30", [["I13"]], 10, "SAF_VF_focus", [STA, POL], [idea("mdr_saf_afrikaner_autonomy"), party(P_FFP, 0.07)],
  "Orania y la autonomía afrikáner", "Orania and Afrikaner Autonomy",
  "Un pueblo del Cabo Norte y el Frente de la Libertad piden un territorio gobernado por afrikáners.",
  "A town in the Northern Cape and the Freedom Front ask for a territory ruled by Afrikaners.", mutex=("I31",), ai=ahist(2))
f("I30B", [["I30"]], 10, "Generic_Redraw_Borders", [STA, POL], [party(P_FFP, 0.07), stab(-0.04), pp(-23)],
  "Cantón afrikáner", "An Afrikaner Canton",
  "El Cabo Norte recibe autonomía cultural y fiscal y la unión del país se pone a prueba.",
  "The Northern Cape receives cultural and fiscal autonomy and the unity of the country is tested.", ai=ahist(2))
f("I31", [["I13"]], 10, "SAF_EFF_focus", [STA, POL], [idea("mdr_saf_africanist"), party(P_EFF, 0.07)],
  "Africanismo militante", "Militant Africanism",
  "La nación solo es de quienes sufrieron el apartheid: es el programa del EFF y de la Liga Juvenil.",
  "The nation belongs only to those who suffered apartheid: the programme of the EFF and the Youth League.", mutex=("I30",), ai=ahist(2))
f("I31B", [["I31"]], 10, "SAF_ANC_focus", [STA, POL], [party(P_EFF, 0.07), party(P_PAC, 0.05), stab(-0.04)],
  "Cuotas raciales plenas", "Full Racial Quotas",
  "Todas las empresas deben reflejar el censo en propiedad y dirección.",
  "All companies must mirror the census in ownership and management.", ai=ahist(2))
f("I32", [["I22A", "I22B", "I15"]], 10, "African_union_focus", [STA], [stab(0.03), pp(17)],
  "Treinta años de democracia", "Thirty Years of Democracy",
  "El país evalúa lo logrado y lo pendiente en 2024.",
  "The country takes stock of what has been achieved and what is pending in 2024.", avail="date > 2024.4.27", ai=25)

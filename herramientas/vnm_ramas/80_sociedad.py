# Identity and society branch: media and civil laws, education, health, demography, ethnic minorities, religion, culture, youth.

def retire(lvl):
    return civil("retirement", lvl) + "\n\t\t\tmdr_retirement_raised = yes"


idea_def("mdr_vnm_ho_chi_minh_thought", "communist_cadres", {"stability_factor": 0.03, "political_power_gain": 0.03},
         "Pensamiento de Ho Chi Minh", "Ho Chi Minh Thought", "El tío Ho como guía moral: sencillez, patriotismo y servicio.", "Uncle Ho as moral guide: simplicity, patriotism and service.")
idea_def("mdr_vnm_press_party", "generic_trade", {"political_power_gain": 0.04, "stability_factor": 0.02},
         "Prensa del Partido", "Party Press", "Toda la prensa depende de un órgano del Partido o del Estado.", "All press belongs to a Party or state organ.")
idea_def("mdr_vnm_facebook_nation", "internet_icon", {"political_power_gain": -0.02, "research_speed_factor": 0.02},
         "Nación de Facebook", "Facebook Nation", "Más de 60 millones de vietnamitas discuten en línea.", "More than 60 million Vietnamese argue online.")
idea_def("mdr_vnm_education_push", "dutch_economic_education", {"research_speed_factor": 0.03, "productivity_growth_modifier": 0.002},
         "Empuje educativo", "Education Push", "Vietnam supera a países ricos en las pruebas PISA.", "Vietnam outscores richer countries on PISA tests.")
idea_def("mdr_vnm_overseas_students", "generic_trade", {"research_speed_factor": 0.03, "tax_gain_multiplier_modifier": 0.01},
         "Estudiantes en el exterior", "Students Abroad", "Cien mil jóvenes estudian en el extranjero y vuelven con títulos.", "A hundred thousand young people study abroad and come back with degrees.")
idea_def("mdr_vnm_universal_health", "fully_nationalized_healthcare", {"stability_factor": 0.03, "monthly_population": 0.01},
         "Seguro de salud universal", "Universal Health Insurance", "El seguro cubre a más del 90% de la población.", "The insurance covers more than 90% of the population.")
idea_def("mdr_vnm_two_child", "agriculture", {"monthly_population": -0.02, "productivity_growth_modifier": 0.001},
         "Política de dos hijos", "Two-Child Policy", "La orden de 1988 limita a dos hijos a las familias del Partido.", "The 1988 order limits Party families to two children.")
idea_def("mdr_vnm_family_freedom", "pluralist_religion_idea", {"monthly_population": 0.03, "stability_factor": 0.01},
         "Libertad de familia", "Family Freedom", "En 2020 se levanta el límite de dos hijos.", "In 2020 the two-child limit is lifted.")
idea_def("mdr_vnm_ageing", "generic_infrastructure", {"productivity_growth_modifier": -0.003, "stability_factor": -0.01},
         "Envejecimiento", "Ageing", "La población en edad de trabajar dejará de crecer en 2040.", "The working-age population will stop growing by 2040.")
idea_def("mdr_vnm_highland_unrest", "generic_infrastructure", {"stability_factor": -0.02, "political_power_gain": -0.02},
         "Descontento en las tierras altas", "Highlands Unrest", "En 2001 y 2004 hay protestas por tierras e iglesias en el altiplano.", "In 2001 and 2004 there are protests over land and churches in the highlands.")
idea_def("mdr_vnm_minority_programs", "pluralist_religion_idea", {"stability_factor": 0.03, "political_power_gain": 0.01},
         "Programas para minorías", "Minority Programmes", "Escuelas, créditos y carreteras para las 53 minorías.", "Schools, credit and roads for the 53 minorities.")
idea_def("mdr_vnm_religion_law", "pluralist_religion_idea", {"stability_factor": 0.02, "political_power_gain": 0.01},
         "Ley de creencias y religión", "Law on Belief and Religion", "La ley de 2016 reconoce la libertad de creencia dentro de reglas del Estado.", "The 2016 law recognises freedom of belief within state rules.")
idea_def("mdr_vnm_football_pride", "generic_partnership", {"stability_factor": 0.02, "war_support_factor": 0.02},
         "Orgullo del fútbol", "Football Pride", "Los títulos de la Copa AFF unen al país.", "AFF Cup titles unite the country.")
idea_def("mdr_vnm_heritage", "generic_tourism", {"tax_gain_multiplier_modifier": 0.015, "stability_factor": 0.01},
         "Patrimonio de la humanidad", "World Heritage", "Hue, Hoi An, My Son y Ha Long figuran en la lista de la UNESCO.", "Hue, Hoi An, My Son and Ha Long are on UNESCO's list.")
idea_def("mdr_vnm_labour_code", "farmers", {"stability_factor": 0.02, "productivity_growth_modifier": 0.002},
         "Código laboral", "Labour Code", "El código de 2019 permite sindicatos de empresa y fija un tope de horas extras.", "The 2019 code allows enterprise unions and caps overtime.")
idea_def("mdr_vnm_women_union", "farmers", {"stability_factor": 0.02, "research_speed_factor": 0.01},
         "Unión de Mujeres", "Women's Union", "Una organización nacional que reúne a diez millones de mujeres.", "A national organisation with ten million women.")
idea_def("mdr_vnm_youth_union", "national_unity", {"political_power_gain": 0.04, "war_support_factor": 0.02},
         "Unión de Jóvenes", "Youth Union", "La Unión Ho Chi Minh organiza campañas de voluntariado.", "The Ho Chi Minh Union organises volunteering campaigns.")
idea_def("mdr_vnm_social_housing", "generic_infrastructure", {"stability_factor": 0.02, "productivity_growth_modifier": 0.001},
         "Vivienda social", "Social Housing", "Casas baratas para obreros de los parques industriales.", "Cheap homes for workers of the industrial parks.")

f("I1", [], 5, "Communist_Education", [STA], [idea("mdr_vnm_ho_chi_minh_thought"), pp(17)],
  "El pensamiento de Ho Chi Minh", "Ho Chi Minh Thought", "La campaña de 2006 pide seguir el ejemplo moral del tío Ho.", "The 2006 campaign asks all to follow Uncle Ho's moral example.", ai=45)
f("I2", [["I1"]], 10, "Generic_Communist_Propaganda02", [POL, INT], [idea("mdr_vnm_press_party"), media(3)],
  "Prensa del Partido", "Party Press", "Todos los diarios dependen de un órgano estatal.", "All dailies depend on a state organ.", mutex=("I3",), ai=aim(25, (1.3, "has_government = communism")))
f("I3", [["I1"]], 10, "Focus_Socialist_Propaganda", [POL, INT], [media(2), pp(11)],
  "Prensa más abierta", "A More Open Press", "Los periódicos pueden criticar a funcionarios locales y a empresas.", "Newspapers may criticise local officials and companies.", mutex=("I2",), ai=aim(12, (1.3, "has_government = democratic")))
f("I4", [["I2", "I3"]], 10, "internet", [STA, INT], [idea("mdr_vnm_facebook_nation"), pp(11)],
  "La nación de Facebook", "Facebook Nation", "Más de la mitad de la población usa redes sociales y debate sin permiso.", "More than half the population uses social media and debates without permission.", avail="date > 2010.1.1", ai=25)
f("I5", [["I4"]], 10, "ARM_social_media_propafanda", [POL, INT], [media_step(1), civil("surveillance", 3)],
  "Fuerza 47 y control de redes", "Force 47 and Social Media Control", "Brigadas de opinión y presión a Facebook para bajar contenido.", "Opinion brigades and pressure on Facebook to remove content.", avail="date > 2013.1.1", ai=aim(15, (1.3, "has_government = communism")))
f("I6", [["I4"]], 10, "free_internet", [INT, STA], [media_step(-1), civil("ngo", 2)],
  "Internet más libre", "A Freer Internet", "Se tolera la crítica en redes y se regula solo el contenido violento.", "Criticism on networks is tolerated and only violent content is regulated.", ai=aim(8, (1.4, "has_government = democratic")))
f("I7", [["I1"]], 10, "blr_free_education", [STA, RES], [idea("mdr_vnm_education_push"), pp(11)],
  "Escuelas para todos", "Schools for All", "Secundaria casi universal y una nota alta en las pruebas PISA de 2012.", "Near-universal secondary school and a high PISA score in 2012.", ai=45)
f("I8", [["I7"]], 10, "bombay_university", [RES, STA], [tidea("mdr_vnm_education_push", 1825), pp(13)],
  "Reforma universitaria", "University Reform", "Autonomía a las universidades y puestos por mérito.", "Autonomy for universities and posts by merit.", avail="date > 2005.1.1", ai=30)
f("I9", [["I8"]], 10, "blr_european_university_connections", [RES, ECO], [idea("mdr_vnm_overseas_students"), opin("USA", "mdr_vnm_rel_15")],
  "Estudiantes en el exterior", "Students Abroad", "Cien mil jóvenes en EE. UU., Australia, Japón y Corea.", "A hundred thousand young people in the US, Australia, Japan and Korea.", ai=25)
f("I10", [["I7"]], 10, "literacy_rate_improvment", [STA], [stab(0.02), man(8000)],
  "Alfabetización de adultos", "Adult Literacy", "Campañas para las minorías y las zonas remotas.", "Campaigns for the minorities and remote areas.", ai=25)
f("I11", [["I1"]], 10, "generic_healthcare", [STA, EXP], [idea("mdr_vnm_universal_health"), money(-0.07)],
  "Seguro de salud universal", "Universal Health Insurance", "La ley de 2008 lleva el seguro a más del 90% de la población.", "The 2008 law brings insurance to more than 90% of the population.", avail="date > 2008.6.1", ai=40)
f("I12", [["I11"]], 10, "medicine2", [STA], [stab(0.03), man(6000)],
  "Hospitales de distrito", "District Hospitals", "Un hospital en cada distrito.", "A hospital in every district.", ai=30)
f("I13", [["I12"]], 10, "ukr_health_prevention", [STA, RES], [stab(0.02), pp(13)],
  "Vacunación y salud pública", "Vaccination and Public Health", "Programas ampliados de inmunización.", "Expanded immunisation programmes.", ai=25)
f("I14", [["I1"]], 10, "afg_family_icon", [STA], [idea("mdr_vnm_two_child"), pp(11)],
  "Dos hijos por familia", "Two Children per Family", "La política demográfica limita la natalidad.", "Population policy limits births.", mutex=("I15",), ai=aim(8, (1.4, "date < 2015.1.1")))
f("I15", [["I1"]], 10, "focus_generic_population_growth", [STA], [idea("mdr_vnm_family_freedom"), man(15000)],
  "Libertad para formar familias", "Freedom to Raise a Family", "Se levanta el límite en 2020 por la baja natalidad.", "The limit is lifted in 2020 because of low birth rates.", mutex=("I14",), avail="date > 2020.1.1", ai=aim(30, (1.5, "date > 2020.6.1")))
f("I16", [["I14", "I15"]], 10, "pensions_increase", [STA, EXP], [idea("mdr_vnm_ageing"), retire(3)],
  "Envejecimiento y jubilación", "Ageing and Retirement", "El Código Laboral de 2019 sube de a poco la edad de jubilación.", "The 2019 Labour Code raises the retirement age step by step.", avail="date > 2019.11.1", ai=40)
f("I17", [["I16"]], 10, "ukr_pension_reform", [STA, EXP], [rmidea("mdr_vnm_ageing"), stab(0.02), money(0.05)],
  "Pensiones sostenibles", "Sustainable Pensions", "Un sistema de tres pilares para los que cotizan.", "A three-pillar system for those who contribute.", ai=25)
f("I18", [["I1"]], 10, "mobilize_the_ethnic_minorities", [STA], [idea("mdr_vnm_highland_unrest"), build(HIG, "infrastructure"), stab(-0.01)],
  "Tierras altas, 2001 y 2004", "Highlands, 2001 and 2004", "Protestas de montañeses por tierras y por iglesias.", "Mountain-people protests over land and churches.", avail="date > 2001.1.1", ai=50)
f("I19", [["I18"]], 10, "UKR_minority_rights", [STA], [rmidea("mdr_vnm_highland_unrest"), idea("mdr_vnm_minority_programs")],
  "Programas para las minorías", "Minority Programmes", "Programas 135 y 30a: caminos, escuelas y créditos para las zonas pobres.", "Programmes 135 and 30a: roads, schools and credit for poor areas.", ai=40)
f("I20", [["I19"]], 10, "Generic_Religious_Unity", [STA], [stab(0.03), pp(13)],
  "Lenguas de las minorías", "Minority Languages", "Escuelas bilingües para jemeres, chams y montañeses.", "Bilingual schools for Khmers, Chams and mountain peoples.", ai=25)
f("I21", [["I1"]], 10, "Church_icon", [STA], [idea("mdr_vnm_religion_law"), stab(0.02)],
  "Ley de creencia y religión", "Law on Belief and Religion", "En 2016 se reconoce la libertad de culto dentro de las reglas del Estado.", "In 2016 freedom of worship is recognised within state rules.", avail="date > 2016.1.1", ai=30)
f("I22", [["I21"]], 10, "buddhism", [STA, DIP], [pp(13), stab(0.01)],
  "Budismo y catolicismo", "Buddhism and Catholicism", "Relaciones con la Santa Sede desde 2009 y aperturas a las iglesias.", "Relations with the Holy See from 2009 and openings to the churches.", avail="date > 2009.1.1", ai=20)
f("I23", [["I1"]], 10, "ban_football", [STA], [idea("mdr_vnm_football_pride"), stab(0.02)],
  "El fútbol vietnamita", "Vietnamese Football", "Las victorias en la Copa AFF de 2008, 2018 y 2024 llenan las calles.", "Victories in the AFF Cup of 2008, 2018 and 2024 fill the streets.", avail="date > 2008.1.1", ai=20)
f("I24", [["I1"]], 10, "olympics", [STA, DIP], [pp(11), stab(0.02)],
  "Juegos del Sudeste Asiático 2003", "2003 Southeast Asian Games", "Hanói organiza los juegos por primera vez.", "Hanoi hosts the games for the first time.", avail="date > 2003.6.1", ai=20)
f("I25", [["I1"]], 10, "Tourism_is_our_oil", [STA, ECO], [idea("mdr_vnm_heritage"), money(0.03)],
  "Patrimonio de la UNESCO", "UNESCO Heritage", "Hue, Hoi An, My Son y Ha Long entran en la lista.", "Hue, Hoi An, My Son and Ha Long enter the list.", ai=30)
f("I26", [["I1"]], 10, "Generic_Working_Class_Family", [STA, ECO], [idea("mdr_vnm_labour_code"), civil("union", 2)],
  "Código laboral", "Labour Code", "Sindicatos de empresa y límites de horas extras desde 2019.", "Enterprise unions and overtime limits from 2019.", avail="date > 2019.1.1", ai=35)
f("I27", [["I26"]], 10, "Generic_Woman", [STA], [idea("mdr_vnm_women_union"), stab(0.01)],
  "Unión de Mujeres", "Women's Union", "Cuotas y cargos para mujeres en cada nivel.", "Quotas and posts for women at every level.", ai=25)
f("I28", [["I1"]], 10, "national_unity", [STA, POL], [idea("mdr_vnm_youth_union"), man(5000)],
  "Unión de Jóvenes Ho Chi Minh", "Ho Chi Minh Youth Union", "Campañas de verano y voluntariado.", "Summer campaigns and volunteering.", ai=25)
f("I29", [["I26"]], 10, "focus_generic_childcare", [STA, ECO], [idea("mdr_vnm_social_housing"), build(SGN, "infrastructure")],
  "Vivienda social para obreros", "Social Housing for Workers", "Barrios con guarderías cerca de los parques industriales.", "Neighbourhoods with nurseries near the industrial parks.", ai=25)
f("I30", [["I11"]], 10, "NKO_healthcare", [STA], [stab(0.02), pp(11)],
  "Medicina tradicional", "Traditional Medicine", "Hierbas y acupuntura se integran a los hospitales.", "Herbs and acupuncture are integrated into hospitals.", ai=15)
f("I31", [["I9"]], 10, "Generic_Digital_Agriculture", [RES], [tidea("mdr_vnm_overseas_students", 1460), pp(11)],
  "Científicos de la diáspora", "Diaspora Scientists", "Redes de científicos vietnamitas fuera del país.", "Networks of Vietnamese scientists abroad.", ai=20)
f("I32", [["I8"]], 10, "scientific_exchange", [RES], [pp(11), opin("JAP", "mdr_vnm_rel_15")],
  "Universidad Vietnamita-Japonesa", "Vietnamese-Japanese University", "Un campus de investigación con Japón.", "A research campus with Japan.", avail="date > 2010.1.1", ai=20)
f("I33", [["I2"]], 10, "SOV_tv_propaganda", [POL], [stab(0.02), pp(11)],
  "Televisión del Estado", "State Television", "La VTV llega a todos los hogares.", "VTV reaches every home.", ai=25)
f("I34", [["I3"]], 10, "free_internet", [POL], [civil("assembly", 2), stab(0.02)],
  "Manifestaciones reguladas", "Regulated Demonstrations", "Protestas autorizadas por barrios.", "Neighbourhood protests with permits.", ai=aim(8, (1.4, "has_government = democratic")))
f("I35", [["I12", "I20", "I27"]], 10, "focus_DEN_national_unity", [STA], [stab(0.05), pp(23)],
  "La sociedad de 2030", "Society of 2030", "Educación, salud, familia y minorías llegan a la década con mejoras claras.", "Education, health, family and minorities reach the decade with clear improvements.", avail="date > 2020.1.1", ai=25)

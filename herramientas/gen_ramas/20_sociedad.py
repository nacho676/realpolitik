# Branch H: health, housing, work and pensions.
shortcut("sociedad", "H1", "Salud y sociedad", "Health and Society")
idea_def("sal_publica", "fully_nationalized_healthcare", {"stability_factor": 0.02, "health_cost_multiplier_modifier": 0.07, "monthly_population": 0.02}, "Hospital de todos", "Everyone's Hospital",
         "Se entra sin tarjeta y se espera con paciencia.", "One walks in without a card and waits with patience.")
idea_def("sal_seguro", "health_care2", {"stability_factor": 0.01, "health_cost_multiplier_modifier": -0.05, "tax_gain_multiplier_modifier": -0.01, "productivity_growth_modifier": 0.002}, "Seguro obligatorio", "Compulsory Insurance",
         "Paga el que trabaja, atiende el que cobra y el Estado hace de árbitro.", "Those who work pay, those who are paid treat, and the state is the referee.")
idea_def("sal_privada", "fully_privatized_healthcare", {"health_cost_multiplier_modifier": -0.15, "stability_factor": -0.03, "receiving_investment_cost_modifier": -0.04}, "Clínicas privadas", "Private Clinics",
         "La mejor medicina de la región, para el que llegue con ella en el bolsillo.", "The best medicine in the region, for whoever arrives with it in their pocket.")
idea_def("genericos", "health_care", {"health_cost_multiplier_modifier": -0.07, "mdr_pandemic_resilience": 0.03}, "Remedios sin marca", "Medicine without a Brand",
         "La misma molécula en una caja más fea.", "The same molecule in an uglier box.")
idea_def("vacunas", "generic_research", {"mdr_pandemic_resilience": 0.09, "health_cost_multiplier_modifier": 0.02}, "Vacunas propias", "Our Own Vaccines",
         "Un laboratorio, cuatro mil huevos por semana y una heladera con generador.", "A laboratory, four thousand eggs a week and a refrigerator with its own generator.")
idea_def("bloques", "economy_housing", {"stability_factor": 0.02, "social_cost_multiplier_modifier": 0.05, "consumer_goods_factor": 0.01}, "Bloques del Estado", "State Housing",
         "Doce pisos iguales. Las cortinas son distintas.", "Twelve identical floors. The curtains are different.")
idea_def("hipotecas", "house_SWI", {"tax_gain_multiplier_modifier": 0.03, "productivity_growth_modifier": 0.004, "interest_rate_multiplier_modifier": 0.3}, "Fiebre de hipotecas", "Mortgage Fever",
         "El banco presta el 110% de la casa. El 10% es para los muebles.", "The bank lends 110% of the house. The 10% is for the furniture.")
idea_def("titulos", "house_idea", {"stability_factor": 0.01, "tax_gain_multiplier_modifier": 0.01}, "Papeles de la casa", "Papers for the House",
         "La casa es la misma. Ahora existe.", "The house is the same. Now it exists.")
idea_def("despido", "industrial_concern", {"receiving_investment_cost_modifier": -0.07, "productivity_growth_modifier": 0.003, "stability_factor": -0.02}, "Despido libre", "Free Dismissal",
         "Contratar es más fácil porque despedir también.", "Hiring is easier because firing is too.")
idea_def("mujeres", "Labor_Reform", {"total_workforce_modifier": 0.02, "productivity_growth_modifier": 0.002, "monthly_population": -0.01}, "Mujeres en la nómina", "Women on the Payroll",
         "Trabajaban desde siempre. La novedad es el sueldo.", "They had always worked. The news is the wage.")
idea_def("contrato", "national_unity", {"stability_factor": 0.03, "political_power_gain": 0.05, "social_cost_multiplier_modifier": 0.03}, "Contrato social", "Social Contract",
         "Nadie quedó del todo contento, que es la señal de que se firmó entre todos.", "Nobody is entirely happy, which is the sign that everybody signed it.")

N("H1", "", "health_care_reform", [STA, INT], [pp(29), stab(0.01)], "Lo que la gente espera", "What People Wait For",
  "Una encuesta pregunta qué hace falta. Las primeras cinco respuestas son un turno.", "A survey asks what people need. The first five answers are an appointment.",
  avail=gen("satisfy_the_middle_class", "public_service_announcement", "cabinet_reform"), ai=aim(1, (1.9, "check_variable = { mdr_hdi < 0.6 }")))
N("H2", "H1", "generic_hospital2_magnifying_glass", [STA, EXP], [money(-0.02), pp(-7), corr_down()], "Inventario de hospitales", "An Inventory of Hospitals",
  "En los papeles hay noventa y un hospitales. Seis son la misma foto.", "On paper there are ninety-one hospitals. Six of them are the same photograph.")
N("H3", "H2", "generic_hospital", [STA, EXP], ["increase_healthcare_budget = yes", idea("sal_publica"), gov(0.013)], "El hospital es de todos", "The Hospital Is Everyone's",
  "Un solo sistema, una sola ventanilla y una sola fila, que a veces da la vuelta a la manzana.", "One system, one window and one queue, which sometimes goes round the block.",
  ai=aim(1, (3.1, LEFT), (1.5, POOR), (0.4, BROKE)))
N("H4", "H2", "NHS", [STA, ECO], [idea("sal_seguro"), money(-0.06), fac("small_medium_business_owners", -3)], "Seguro obligatorio", "Compulsory Insurance",
  "Cada recibo de sueldo trae una línea nueva. Cada fractura, un yeso pago.", "Every payslip has a new line. Every fracture, a paid plaster.", ai=aim(1, (2.7, MID)))
N("H5", "H2", "pharma_drugs", [ECO, STA], ["decrease_healthcare_budget = yes", idea("sal_privada"), money(0.21), fac("international_bankers", 5), fire(7, 380)], "Que elija el paciente", "Let the Patient Choose",
  "Competencia, eficiencia y una sala de espera con peces. El paciente elige entre lo que puede pagar.", "Competition, efficiency and a waiting room with fish. The patient chooses among what the patient can afford.",
  ai=aim(1, (1.9, BROKE), (0.2, LEFT), (1.5, RICH)))
N("H6", "H3|H4", "medicine", [STA, INT], [money(-0.11), fac("farmers", 7), unrest(-3), stab(0.01)], "Médicos en el último pueblo", "Doctors in the Last Village",
  "Casa, sueldo doble y un burro o una camioneta, según el camino. Se presentan ciento doce. Se quedan setenta.", "A house, double pay and a donkey or a pickup, depending on the road. A hundred and twelve apply. Seventy stay.",
  ai=aim(1, (2.1, POOR)))
N("H7", "H3|H5", "medicine2", [STA, DIP], [money(-0.04), opin("CUB", "good_30"), opin("USA", "bad_15"), sway("CUB", 1.7), stab(0.02)], "Llegan los médicos cubanos", "The Cuban Doctors Arrive",
  "Bajan del avión con guardapolvo y maletín, y van adonde los nuestros no quisieron. El colegio médico protesta desde la capital.",
  "They step off the plane with white coats and bags and go where ours would not. The medical association protests, from the capital.",
  avail="country_exists = CUB", ai=aim(1, (2.7, LEFT), (0.2, WEST), (1.7, POOR), (0, "tag = CUB")))
N("H8", "H4|H6|H7", "Astrazenaca", [RES, STA], [idea("vacunas"), money(-0.13), bonus("CAT_genetics", 0.23)], "Vacunas propias", "Our Own Vaccines",
  "Comprar es más barato, hasta el día en que nadie vende.", "Buying is cheaper, until the day nobody is selling.",
  ai=aim(1, (3.1, "mdr_pandemic_active_any = yes"), (1.5, MID)))
N("H9", "H8", "generic_healthcare", [STA, INT], [money(-0.07), stab(0.01), "if = { limit = { mdr_pandemic_active_any = yes } " + stab(0.02) + " " + pp(19) + " }"], "El depósito que nadie mira", "The Storeroom Nobody Looks At",
  "Barbijos, suero y respiradores en un galpón. Cada año alguien propone venderlos. Cada diez, alguien pregunta dónde están.",
  "Masks, serum and ventilators in a shed. Every year somebody proposes selling them. Every ten, somebody asks where they are.")
N("H10", "H8", "farmak", [ECO, DIP], [idea("genericos"), opin("USA", "bad_15"), opin("SWI", "bad_15"), fire(8, 130)], "Romper la patente", "Break the Patent",
  "La pastilla cuesta cuarenta centavos y se vende a sesenta y dos dólares. Un decreto borra la diferencia y despierta a tres estudios de abogados.",
  "The pill costs forty cents and sells for sixty-two dollars. A decree erases the difference and wakes three law firms.", ai=aim(1, (2.3, POOR), (0.2, RICH), (1.7, LEFT)))
N("H11", "H8", "accept_treaty", [ECO, DIP], [money(-0.05), opin("USA", "good_15"), opin("SWI", "good_15"), fac("international_bankers", 5), bonus("CAT_genetics", 0.17)], "Pagar la patente", "Pay for the Patent",
  "El ministro firma con una lapicera que le regaló el laboratorio.", "The minister signs with a pen the laboratory gave him.", ai=aim(1, (2.1, RICH)))
N("H12", "H1", "generic_housing", [STA, ECO], [pp(-9), protest(-3)], "La lista de espera", "The Waiting List",
  "Doscientas mil familias esperan casa. El expediente número uno es de una señora que ya tiene bisnietos.", "Two hundred thousand families are waiting for a home. File number one belongs to a lady who now has great-grandchildren.")
N("H13", "H12", "focus_generic_low_cost_housing", [STA, IND], [idea("bloques"), money(-0.31), works("infrastructure"), fac("labour_unions", 5)], "Bloques del Estado", "State Housing Blocks",
  "Hormigón, ascensor en los pares y un árbol por manzana.", "Concrete, lifts on the even floors and one tree per block.", ai=aim(1, (2.7, LEFT), (0.4, BROKE)))
N("H14", "H12", "housing_secured", [ECO, STA], [idea("hipotecas"), growth(), fac("international_bankers", 7), fire(9, 800)], "Una hipoteca para cada uno", "A Mortgage for Everyone",
  "El crédito llega a quien nunca tuvo crédito. En la vidriera del banco hay una casa de cartón con luces.", "Credit reaches those who never had any. In the bank window there is a cardboard house with lights.",
  ai=aim(1, (2.3, RICH), (0.2, LEFT)))
N("H15", "H12", "northern_citizenship_question", [STA, POL], [idea("titulos"), gov(0.017), fac("landowners", -9), pp(-13)], "Títulos para la villa", "Deeds for the Shanty Town",
  "Treinta años después de levantar la pared, don Aurelio firma que es suya. El dueño del terreno se entera por la radio.",
  "Thirty years after putting up the wall, Don Aurelio signs that it is his. The owner of the land hears about it on the radio.", ai=aim(1, (2.9, POOR), (0.2, RICH)))
N("H16", "H13|H14|H15", "examine_foreign_science", [RES, STA], [money(-0.08), bonus("CAT_industry", 0.23), stab(0.01)], "Escuela de oficios", "Trade School",
  "Faltan soldadores y sobran abogados. Se abre un taller y se cierra una facultad que nadie había abierto.", "Welders are short and lawyers are plentiful. A workshop opens, and a faculty nobody had opened closes.",
  avail=gen("build_primary_schools"))
N("H17", "H16", "pensions_increase", [EXP, STA], ["mdr_retirement_raised = yes", "set_temp_variable = { mdr_civil_target = mdr_retire_level } add_to_temp_variable = { mdr_civil_target = 1 } mdr_retirement_set = yes", gov(-0.019)],
  "Trabajar un poco más", "Work a Little Longer",
  "La población envejece y la caja no. El ministro muestra un gráfico; la plaza muestra otra cosa.", "The population is ageing and the fund is not. The minister shows a chart; the square shows something else.",
  avail=tt("retire_up", "has_variable = mdr_retire_level check_variable = { mdr_retire_level < 5 }", "La edad de jubilación todavía puede subir.", "The retirement age can still go up."), ai=aim(1, (2.3, INDEBTED), (1.7, "OR = { has_idea = mdr_aging_2 has_idea = mdr_aging_3 }"), (0.4, SHAKY)))
N("H18", "H16", "focus_generic_welfare", [EXP, STA], ["set_temp_variable = { mdr_civil_target = mdr_retire_level } subtract_from_temp_variable = { mdr_civil_target = 1 } mdr_retirement_set = yes", stab(0.02), gov(0.021), fac("labour_unions", 7)],
  "Jubilarse a tiempo", "Retire in Time",
  "Dos años menos para el que levantó ladrillos. La cuenta la pagarán los que ahora aplauden.", "Two years less for those who carried bricks. The bill will be paid by the ones now applauding.",
  avail=tt("retire_dn", "has_variable = mdr_retire_level check_variable = { mdr_retire_level > 1 }", "La edad de jubilación todavía puede bajar.", "The retirement age can still come down."), ai=aim(1, (2.3, LEFT), (0.2, INDEBTED)))
N("H19", "H1", "labor_unions", [STA, FCT], [civil("union", 2), fac("labour_unions", 11), fac("industrial_conglomerates", -5), protest(-6), stab(0.01)], "Los sindicatos en la mesa", "The Unions at the Table",
  "Tres sillas: gobierno, patronal y sindicato. La reunión dura hasta las cuatro y nadie se levanta primero.", "Three chairs: government, employers and unions. The meeting lasts until four and nobody gets up first.", ai=aim(1, (2.1, LEFT), (1.5, VOTES)))
N("H20", "H1", "Generic_Corporatism", [ECO, FCT], [idea("despido"), fac("labour_unions", -11), fac("small_medium_business_owners", 9), fire(10, 170)], "Despido libre", "Free Dismissal",
  "El contrato entra en una página. La página se puede cortar por la mitad.", "The contract fits on one page. The page can be torn in half.", ai=aim(1, (1.9, "has_idea = recession"), (0.2, LEFT)))
N("H21", "H19|H20", "women_in_the_economy", [STA, ECO], [idea("mujeres"), fac("the_clergy", -5), fac("the_ulema", -7), money(-0.05)], "Mujeres en la nómina", "Women on the Payroll",
  "Guarderías, licencias y un artículo que prohíbe preguntar por los hijos en la entrevista.", "Nurseries, leave and an article that forbids asking about children at the interview.",
  ai=aim(1, (0.1, "has_government = fascism"), (1.7, WEST)))
N("H22", "H17|H18 & H9|H10|H11", "union_negotiations", [STA, POL], [idea("contrato"), pp(31), unrest(-9)], "Un contrato entre todos", "A Contract among Everybody",
  "Lo firman empresarios, obreros, médicos y jubilados. La lapicera se queda sin tinta en el cuarto y se la presta el quinto.",
  "Employers, workers, doctors and pensioners all sign. The pen runs dry at the fourth and the fifth lends his.", cost=9)
mx("H3", "H4", "H5")
mx("H10", "H11")
mx("H13", "H14", "H15")
mx("H17", "H18")
mx("H19", "H20")
mx("H6", "H7")

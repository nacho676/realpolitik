# Branch F: land, water, food and the environment.
shortcut("comida", "F1", "Comida y ambiente", "Food and Environment")
idea_def("parcelas", "agricultural_reforms", {"mdr_food_production_factor": -0.03, "stability_factor": 0.02, "monthly_population": 0.01}, "La tierra repartida", "Land Shared Out",
         "Cuarenta mil dueños nuevos y siete mil tractores para todos.", "Forty thousand new owners and seven thousand tractors between them.")
idea_def("estancias", "agriculture", {"mdr_food_production_factor": 0.06, "resource_export_multiplier_modifier": 0.02, "stability_factor": -0.02}, "Grandes fincas", "Great Estates",
         "Una cosechadora hace el trabajo de cien hombres. Los cien viven ahora en la ciudad.", "One combine does the work of a hundred men. The hundred now live in the city.")
idea_def("coop", "farmers", {"mdr_food_production_factor": 0.02, "stability_factor": 0.01, "mdr_food_storage_factor": 0.05}, "Cooperativas", "Cooperatives",
         "El tractor es de todos. Los domingos es de Ramírez.", "The tractor belongs to everyone. On Sundays it belongs to Ramírez.")
idea_def("transgenica", "arm_farmercracy", {"mdr_food_production_factor": 0.07, "mdr_pollution_factor": 0.02}, "Semilla de laboratorio", "Laboratory Seed",
         "Resiste a la sequía, a la oruga y a ser guardada para el año que viene.", "It resists drought, caterpillars and being kept for next year.")
idea_def("criolla", "agricultural_investments_idea", {"mdr_food_production_factor": 0.02, "mdr_food_storage_factor": 0.09, "stability_factor": 0.01}, "Banco de semillas", "Seed Bank",
         "Doscientas variedades de maíz en frascos con letra de maestra.", "Two hundred kinds of maize in jars, labelled in a schoolteacher's hand.")
idea_def("represa", "hydroelectric", {"renewable_energy_gain_multiplier": 0.07, "mdr_food_production_factor": 0.03}, "La gran presa", "The Great Dam",
         "Bajo el agua hay una iglesia. En los años secos asoma la cruz.", "There is a church under the water. In dry years the cross shows.")
idea_def("pozos", "water_conservation", {"mdr_food_production_factor": 0.03, "mdr_disaster_resilience": 0.03}, "Mil pozos", "A Thousand Wells",
         "Una bomba solar, una llave y un cuaderno con los turnos.", "A solar pump, a key and a notebook with the turns.")
idea_def("silos", "generic_civil_support", {"mdr_food_storage_factor": 0.17, "stability_factor": 0.01}, "Silos llenos", "Full Silos",
         "Grano para cinco meses y gatos para siempre.", "Grain for five months and cats for ever.")
idea_def("pesca", "coastal_navy", {"mdr_food_production_factor": 0.03, "stability_factor": 0.01}, "Flota propia", "A Fleet of Our Own",
         "Barcos chicos con nombres de hijas.", "Small boats named after daughters.")
idea_def("sin_peces", "famine", {"mdr_food_production_factor": -0.03, "stability_factor": -0.02}, "Redes vacías", "Empty Nets",
         "El mar sigue ahí. Lo de adentro se lo llevaron.", "The sea is still there. What was in it has been taken.")
idea_def("humo", "eco_factories", {"mdr_pollution_factor": -0.07, "tax_gain_multiplier_modifier": 0.02, "productivity_growth_modifier": -0.002}, "Impuesto al humo", "Smoke Tax",
         "Cada chimenea tiene un medidor. Cada medidor tiene un primo.", "Every chimney has a meter. Every meter has a cousin.")
idea_def("crecer", "industrial_focus", {"mdr_pollution_factor": 0.09, "productivity_growth_modifier": 0.004}, "Primero crecer", "Growth First",
         "El río cambia de color según el día. Los martes es azul de fábrica.", "The river changes colour with the day. On Tuesdays it is factory blue.")
idea_def("bosque", "ukr_forestry_sm", {"mdr_pollution_factor": -0.04, "mdr_disaster_resilience": 0.03, "tax_gain_multiplier_modifier": 0.01}, "Bosque en pie", "The Forest Stands",
         "Una empresa noruega nos paga por no tocarlo. Es el trabajo que mejor nos sale.", "A Norwegian company pays us not to touch it. It is the job we do best.")
idea_def("prevision", "generic_civil_unrest", {"mdr_disaster_resilience": 0.09}, "Mapa de riesgos", "Hazard Map",
         "Cada escuela sabe a qué loma correr.", "Every school knows which hill to run to.")
idea_def("mesa_puesta", "economic_prosperity", {"mdr_food_production_factor": 0.04, "stability_factor": 0.02, "mdr_food_storage_factor": 0.05}, "La mesa puesta", "The Table Is Laid",
         "Nadie habla del pan. Es la mejor noticia que puede dar el pan.", "Nobody talks about bread. That is the best news bread can give.")

FIELD = tt("arable", "any_owned_state = { mdr_arable_land > 0 }", "Tenemos tierra cultivable.", "We have arable land.")
N("F1", "", "wheat_field", [IND, STA], [pp(23), fac("farmers", 3)], "El plato y el pozo", "The Plate and the Well",
  "Un país se come tres veces por día. Conviene saber quién lo siembra.", "A country is eaten three times a day. It is worth knowing who sows it.",
  avail=gen("agricultural_district_subsidization", "satisfy_the_middle_class", "build_roads"), ai=aim(1, (2.9, HUNGRY)))
N("F2", "F1", "land_mine_issue", [IND, POL], [money(-0.02), pp(-9), corr_down()], "¿De quién es el campo?", "Whose Field Is It?",
  "El catastro descubre que el valle tiene tres veces más tierra en los títulos que en el valle.", "The land registry finds that the valley has three times more land in its deeds than in the valley.")
N("F3", "F2", "Focus_Socialist_Worker", [POL, FCT], [idea("parcelas"), fac("landowners", -17), fac("farmers", 13), gov(0.023), fire(17, 500)], "Reforma agraria", "Land Reform",
  "Se reparte el latifundio con una cinta métrica y un cura de testigo.", "The great estate is divided with a tape measure and a priest as witness.",
  avail=FIELD, ai=aim(1, (3.3, LEFT), (1.7, POOR), (0.2, "has_idea = landowners")))
N("F4", "F2", "mechanized_agriculture", [IND, FCT], [idea("estancias"), fac("landowners", 11), fac("farmers", -7), unrest(4), money(0.09), fire(18, 450)], "Grandes fincas", "Great Estates",
  "Hectáreas por miles, satélite y dos empleados. El rinde sube y la escuela rural cierra por falta de chicos.", "Thousands of hectares, a satellite and two employees. Yields go up and the village school closes for lack of children.",
  avail=FIELD, ai=aim(1, (2.1, MID), (1.9, "has_idea = landowners"), (0.2, LEFT)))
N("F5", "F2", "agriculture2", [IND, STA], [idea("coop"), fac("farmers", 9), fac("landowners", -3), money(-0.06)], "Cooperativas", "Cooperatives",
  "Diez vecinos compran un tractor. La asamblea para elegir el color dura dos noches.", "Ten neighbours buy a tractor. The assembly to choose the colour lasts two nights.", ai=aim(1, (1.6, VOTES)))
N("F6", "F3|F4|F5", "Generic_Digital_Agriculture", [RES, IND], [idea("transgenica"), bonus("CAT_agriculture", 0.29), opin("USA", "good_15"), money(-0.05), fire(22, 900)], "Semilla de laboratorio", "Laboratory Seed",
  "Viene en bolsas selladas con un contrato de ocho páginas. La planta no lo leyó.", "It comes in sealed bags with an eight-page contract. The plant has not read it.", ai=aim(1, (2.1, HUNGRY), (1.5, "has_completed_focus = mdr_gen_F4")))
N("F7", "F3|F4|F5", "Generic_Veggies", [IND, ENV], [idea("criolla"), fac("farmers", 7), stab(0.01)], "Guardar la semilla", "Keep the Seed",
  "Las abuelas la guardaban en latas de galletas. Ahora también, pero a menos dieciocho grados.", "The grandmothers kept it in biscuit tins. So do we, but at minus eighteen degrees.", ai=aim(1, (1.6, "has_completed_focus = mdr_gen_F3")))
N("F8", "F2", "focus_generic_agricultural_subsidies", [IND, RSC], [build("mdr_cropland", "mdr_arable_land > 0"), build("mdr_cropland", "mdr_arable_land > 0"), money(-0.21)], "Abrir surcos", "Break New Ground",
  "Canales, alambrado y un ingeniero que por fin usa las botas.", "Canals, fences and an engineer who at last wears his boots.", avail=FIELD, ai=aim(1, (3.1, HUNGRY)))
N("F9", "F8", "water_dam", [IND, ENV], [idea("represa"), works("renewable_energy_infra"), money(-0.47), near("bad_15"), fire(19, 180)], "La gran presa", "The Great Dam",
  "Ciento cuatro metros de hormigón, dos turbinas y un valle con los días contados.", "A hundred and four metres of concrete, two turbines and a valley with its days numbered.", ai=aim(1, (1.7, "has_an_energy_deficit = yes"), (0.3, BROKE)), cost=10)
N("F10", "F8", "economic_water_supply", [IND, ENV], [idea("pozos"), money(-0.12), fac("farmers", 5)], "Mil pozos chicos", "A Thousand Small Wells",
  "No se inaugura ninguno: son demasiados para cortar tantas cintas.", "None of them is inaugurated: there are too many ribbons to cut.", ai=aim(1, (1.7, POOR)))
N("F11", "F9|F10", "mineral_waters", [IND, ENV], [build("mdr_desalination_plant", "is_coastal = yes"), money(-0.29)], "Beberse el mar", "Drink the Sea",
  "Entra agua salada, sale agua dulce y una factura de luz muy salada.", "Salt water goes in; fresh water comes out, with a very salty electricity bill.", avail=COAST, ai=aim(1, (1.9, HUNGRY), (0.4, POOR)))
N("F12", "F6|F7", "breadbasket_of_the_union", [IND, STA], [idea("silos"), law("agr", 3), money(-0.13), "if = { limit = { has_variable = mdr_food_stock } add_to_variable = { mdr_food_stock = 130 } }"], "Los siete años flacos", "The Seven Lean Years",
  "La idea es vieja: la tuvo un intérprete de sueños en Egipto. Los silos son nuevos.", "The idea is old: a reader of dreams had it in Egypt. The silos are new.", ai=aim(1, (2.3, HUNGRY)))
N("F13", "F6|F7", "generic_convoy", [ECO, IND], [law("agr", 1), money(0.18), growth(), fac("landowners", 5), fire(23, 270)], "Vender la cosecha", "Sell the Harvest",
  "En el puerto pagan en dólares. En la panadería, no.", "At the port they pay in dollars. At the bakery they do not.", ai=aim(1, (1.7, BROKE), (0.2, HUNGRY)))
N("F14", "F1", "Ban_River_Fish", [IND, STA], [idea("pesca"), money(-0.09), fac("maritime_industry", 5)], "Barcos con nombre de hija", "Boats Named after Daughters",
  "Crédito blando para motores y hielo. El radar viene después, cuando haya que mirar a los otros.", "Soft loans for engines and ice. The radar comes later, when the others have to be watched.", avail=COAST, ai=aim(1, (1.7, HUNGRY)))
N("F15", "F1", "Canned_Fish", [ECO, DIP], [money(0.24), opin("CHI", "good_15"), opin("SPR", "good_15"), corr_up(), fire(20, 600)], "Alquilar el mar", "Rent Out the Sea",
  "Cien arrastreros de bandera ajena pagan por adelantado. De noche, desde la playa, parecen otra ciudad.", "A hundred trawlers under other flags pay in advance. At night, from the beach, they look like another city.",
  avail=COAST, ai=aim(1, (2.1, BROKE), (1.7, CROOKED), (0.3, RICH)))
N("F16", "F1", "green_world", [ENV, INT], [pp(-11), stab(0.01)], "Ministerio del Ambiente", "Ministry of the Environment",
  "Nueve empleados, una planta en maceta y la misión de discutir con todos los demás ministerios.", "Nine employees, one potted plant and the task of arguing with every other ministry.")
N("F17", "F16", "enviroment_tax", [ENV, ECO], [idea("humo"), law("cli", 3), fac("fossil_fuel_industry", -9), fac("industrial_conglomerates", -5), opin("GER", "good_15")], "Impuesto al humo", "Tax the Smoke",
  "Se paga por tonelada. Es la primera vez que alguien pesa el aire.", "It is paid by the tonne. It is the first time anyone has weighed the air.", ai=aim(1, (3.1, "check_variable = { gdp_per_capita > 23 } " + WEST), (0.2, POOR), (0.3, "has_idea = recession")))
N("F18", "F16", "factory_complex", [ECO, ENV], [idea("crecer"), law("cli", 1), growth(), fac("fossil_fuel_industry", 7), unrest(2)], "Primero crecer", "Growth First",
  "Los que ya crecieron nos piden que lo hagamos sin humo. Preguntamos cómo lo hicieron ellos y cambian de tema.", "Those who have already grown ask us to do it without smoke. We ask how they did it, and they change the subject.", ai=aim(1, (2.7, POOR), (0.4, RICH)))
N("F19", "F17|F18", "tree_focus", [ENV, DIP], [idea("bosque"), money(0.07), opin("NRY", "good_15"), opin("GER", "good_15"), fac("landowners", -5)], "Cobrar por no talar", "Paid Not to Fell",
  "Se venden bonos por los árboles que siguen parados. Un satélite los cuenta para que nadie los venda dos veces.", "Credits are sold for the trees still standing. A satellite counts them so that nobody sells them twice.", ai=aim(1, (1.7, "has_completed_focus = mdr_gen_F17")))
N("F20", "F17|F18", "economic_lumber", [IND, ENV], [build("mdr_cropland", "mdr_arable_land > 0"), money(0.11), opin("NRY", "bad_15"), opin("GER", "bad_15"), unrest(3), fire(21, 330)], "Correr el alambrado", "Move the Fence",
  "Primero entra la motosierra, después la vaca y al final el abogado.", "First comes the chainsaw, then the cow and at last the lawyer.", avail=FIELD, ai=aim(1, (1.7, "has_completed_focus = mdr_gen_F18"), (1.7, HUNGRY)))
N("F21", "F16", "immediate_response2008", [STA, INT], [build("mdr_early_warning_center"), money(-0.09), stab(0.01)], "La sirena", "The Siren",
  "Sensores en el río, en la falla y en la costa. La sirena se prueba los lunes; el primer lunes corren todos.", "Sensors in the river, on the fault and along the coast. The siren is tested on Mondays; on the first Monday everybody runs.", ai=aim(1.4))
N("F22", "F21", "fire_kangaroo", [STA, EXP], [idea("prevision"), money(-0.12), pp(9)], "Plata para el día malo", "Money for the Bad Day",
  "El fondo solo se toca con agua hasta la rodilla o tierra que se mueve. Ya hubo tres propuestas para redefinir «rodilla».", "The fund may be touched only with water up to the knee or the ground moving. There have been three proposals to redefine «knee».")
N("F23", "F19|F20", "green_biomass_plant", [ENV, IND], [build("mdr_recycling_plant"), money(-0.15), unrest(-3)], "Cerrar el basural", "Close the Dump",
  "Humea desde 1974. Las familias que viven de él piden ser las primeras contratadas, y tienen razón: conocen la materia prima.", "It has been smoking since 1974. The families who live off it ask to be hired first, and they are right: they know the raw material.")
N("F24", "F12|F13 & F9|F10", "tasty_food", [STA, IND], [idea("mesa_puesta"), rmidea("sin_peces"), pp(29), fac("farmers", 9)], "La mesa puesta", "The Table Is Laid",
  "Por primera vez, el ministro de Agricultura es el más aburrido del gabinete.", "For the first time, the minister of agriculture is the dullest in the cabinet.",
  avail=tt("fed", "check_variable = { mdr_food_self_sufficiency > 61 }", "Producimos más del 61% de lo que comemos.", "We grow more than 61% of what we eat."), cost=9)
mx("F3", "F4", "F5")
mx("F6", "F7")
mx("F9", "F10")
mx("F12", "F13")
mx("F14", "F15")
mx("F17", "F18")
mx("F19", "F20")

# Branch M: what is under the ground, and who keeps it.
shortcut("mineria", "M1", "Minería y recursos", "Mining and Resources")
idea_def("mina_abierta", "economic_motivated_mining", {"receiving_investment_cost_modifier": -0.06, "resource_export_multiplier_modifier": 0.03, "foreign_influence_defense_modifier": -0.05}, "Puertas abiertas", "Open Doors",
         "Entra quien traiga taladro.", "Anyone with a drill may enter.")
idea_def("mina_socia", "generic_partnership", {"resource_export_multiplier_modifier": 0.05, "corruption_cost_factor": 0.05}, "Socio del subsuelo", "Partner Underground",
         "La mitad del directorio habla nuestro idioma. La otra mitad lee los balances.", "Half the board speaks our language. The other half reads the accounts.")
idea_def("mina_estado", "bul_nationalized_industry", {"resource_export_multiplier_modifier": 0.08, "receiving_investment_cost_modifier": 0.09, "bureaucracy_cost_multiplier_modifier": 0.05}, "El subsuelo es nuestro", "The Subsoil Is Ours",
         "En la entrada de la mina hay una bandera, un busto y una computadora sin contraseña.", "At the mine gate there is a flag, a bust and a computer without a password.")
idea_def("fondo", "positive_gold", {"interest_rate_multiplier_modifier": -0.7, "corruption_cost_factor": -0.05, "political_power_gain": -0.03}, "Fondo para después", "A Fund for Later",
         "El dinero que no se gastó sale en los diarios una vez por año.", "The money that was not spent is in the papers once a year.")
idea_def("bonanza", "tiger_economy", {"stability_factor": 0.02, "political_power_gain": 0.05, "productivity_growth_modifier": -0.002}, "Años de bonanza", "The Fat Years",
         "Hay subsidio para el gas, para el tren y para la fiesta del subsidio.", "There is a subsidy for gas, for trains and for the subsidy party.")
idea_def("resaca", "great_depression", {"stability_factor": -0.04, "tax_gain_multiplier_modifier": -0.03}, "Resaca de la bonanza", "The Morning After the Boom",
         "El precio bajó. Los gastos no se enteraron.", "The price fell. The expenses were not told.")
idea_def("cascos", "worker_reforms", {"local_resources_factor": -0.02, "stability_factor": 0.01, "productivity_growth_modifier": 0.002}, "Cascos y ventilación", "Helmets and Ventilation",
         "El túnel tiene dos salidas. Antes tenía una y media.", "The tunnel has two ways out. It used to have one and a half.")
idea_def("a_destajo", "strip_mining", {"local_resources_factor": 0.07, "stability_factor": -0.02}, "Producir a cualquier precio", "Output at Any Price",
         "Tres turnos y ningún simulacro.", "Three shifts and no drills.")
idea_def("tajo", "mining_smear_campaign", {"local_resources_factor": 0.05, "mdr_pollution_factor": 0.07}, "El gran tajo", "The Great Pit",
         "Se ve desde el espacio. Desde el pueblo ya no se ve el pueblo.", "It can be seen from space. From the village the village can no longer be seen.")
idea_def("cartel", "entrepot_trade", {"resource_export_multiplier_modifier": 0.06, "trade_opinion_factor": -0.03}, "Club de productores", "Producers' Club",
         "Se reúnen dos veces por año en un hotel con palmeras y discuten cuánto no vender.", "They meet twice a year in a hotel with palm trees and discuss how much not to sell.")
idea_def("tierra_sana", "sustainable_development", {"mdr_pollution_factor": -0.05, "stability_factor": 0.01}, "La tierra que queda", "The Land That Remains",
         "Donde estaba la escombrera pastan ovejas. Las analizan cada mes.", "Sheep graze where the slag heap was. They are tested every month.")

N("M1", "", "mining_research", [RSC, ECO], [money(-0.02), pp(17)], "El mapa del subsuelo", "The Map Underground",
  "El último mapa geológico lo hizo una expedición extranjera que se llevó el original.", "The last geological map was drawn by a foreign expedition, which took the original home.",
  avail=gen("build_roads", "increase_resource_production"), ai=aim(1, (2.3, deposit("oil", "iron", "aluminium", "tungsten"))))
N("M2", "M1", "dangerous_laws", [RSC, POL], [pp(-13), stab(0.01)], "Un código minero", "A Mining Code",
  "La ley vigente habla de mulas. La nueva habla de porcentajes.", "The law in force speaks of mules. The new one speaks of percentages.")
N("M3", "M2", "economic_privatisation", [RSC, ECO], [law("inv", 1), law("res", 1), idea("mina_abierta"), money(0.23), opin("CAN", "good_15"), opin("AST", "good_15"), fire(13, 420)], "Puertas abiertas", "Open Doors",
  "Regalías del 2% y estabilidad fiscal por treinta años. En la conferencia de Toronto hay fila.", "Royalties of 2% and fiscal stability for thirty years. At the Toronto conference there is a queue.",
  ai=aim(1, (2.1, POOR), (0.2, LEFT), (1.7, BROKE)))
N("M4", "M2", "embrace_economic_partnership", [RSC, ECO], [law("res", 3), idea("mina_socia"), money(0.07)], "Mitad y mitad", "Half and Half",
  "Ellos ponen las máquinas, nosotros la montaña. El desacuerdo es sobre cuál de las dos cosas vale la mitad.", "They bring the machines and we bring the mountain. The disagreement is over which of the two is worth half.")
N("M5", "M2", "economic_nationalisation", [RSC, POL], [law("res", 4), idea("mina_estado"), gov(0.027), ws(0.02), opin("USA", "bad_15"), opin("CAN", "bad_15"), fire(12, 330)], "El subsuelo es nuestro", "The Subsoil Is Ours",
  "El decreto se firma en la boca de la mina, con casco y banda. A los accionistas se les avisa por la misma transmisión.",
  "The decree is signed at the mouth of the mine, in helmet and sash. The shareholders are informed by the same broadcast.", ai=aim(1, (3.7, LEFT), (2.1, "has_government = nationalist"), (0.3, WEST)))
N("M6", "M3|M4|M5", "focus_generic_offshore_oil_rig", [RSC, IND], [build("mdr_oil_well", "mdr_oil_deposit > 0"), money(-0.17), fac("fossil_fuel_industry", 5)], "Pozos nuevos", "New Wells",
  "El petróleo estaba ahí. Lo que faltaba era un caño más largo.", "The oil was there. What was missing was a longer pipe.",
  avail=tt("oil", deposit("oil"), "Tenemos un yacimiento de petróleo.", "We have an oil field."), ai=aim(2))
N("M7", "M3|M4|M5", "focus_generic_mineral_prospecting", [RSC, IND],
  [f"if = {{ limit = {{ {deposit('iron')} }} {build('mdr_iron_mine', 'mdr_iron_deposit > 0')} }}\n\t\telse_if = {{ limit = {{ {deposit('aluminium')} }} {build('mdr_aluminium_mine', 'mdr_aluminium_deposit > 0')} }}\n\t\telse = {{ {build('mdr_tungsten_mine', 'mdr_tungsten_deposit > 0')} }}", money(-0.13)],
  "La veta principal", "The Main Seam",
  "Hierro si hay hierro, aluminio si hay aluminio, tungsteno si no queda otra. El tren pregunta poco.", "Iron if there is iron, aluminium if there is aluminium, tungsten if nothing else is left. The train asks few questions.",
  avail=tt("metal", deposit("iron", "aluminium", "tungsten"), "Tenemos hierro, aluminio o tungsteno.", "We have iron, aluminium or tungsten."), ai=aim(2))
N("M8", "M10", "uranium_production", [RSC, DIP], [build("mdr_uranium_mine", "", 1, "mdr_uranium_grant_tech = yes"), money(-0.11), opin("FRA", "good_15"), opin("CHI", "good_15")], "Torta amarilla para vender", "Yellowcake for Sale",
  "Se vende a quien firme que es para luz. Todos firman.", "It is sold to whoever signs that it is for electricity. Everybody signs.",
  avail=tt("uran", "any_owned_state = { mdr_uranium_mine > 0 }", "Ya tenemos una mina de uranio (o la perforadora encontró una).", "We already have a uranium mine (or the drill found one)."), ai=aim(1.5))
N("M9", "M10", "uranium_processing", [RSC, RES], [build("mdr_uranium_mine", "", 1, "mdr_uranium_grant_tech = yes"), money(-0.19), bonus("CAT_nuclear_reactors", 0.29), opin("USA", "bad_15"), home(2.3)], "Uranio para nosotros", "Uranium for Ourselves",
  "El ingeniero jura que es para una central. Lo jura demasiado rápido.", "The engineer swears it is for a power plant. He swears it too quickly.",
  avail=tt("uran", "any_owned_state = { mdr_uranium_mine > 0 }", "Ya tenemos una mina de uranio (o la perforadora encontró una).", "We already have a uranium mine (or the drill found one)."), ai=aim(1, (2.3, "has_nuclear_reactors = yes"), (1.7, "has_government = nationalist")))
N("M10", "M1", "mining_truck", [RSC, RES], [money(-0.07), fire(11, 120)], "La perforadora", "The Drill",
  "Mil doscientos metros por un tubo del ancho de un plato. Abajo puede haber cualquier cosa, y casi siempre hay nada.",
  "Twelve hundred metres through a pipe as wide as a plate. There may be anything down there, and there is nearly always nothing.", ai=aim(1.3))
N("M11", "M10", "randallite_mining", [RSC, IND], [build("mdr_rare_earth_complex", "", 1, "mdr_rare_grant_tech = yes"), money(-0.27), bonus("CAT_microchips", 0.23), opin("CHI", "bad_15")], "Separar acá las tierras raras", "Refine the Rare Earths Here",
  "Diecisiete metales que viajan juntos y se odian. Separarlos lleva ácido, paciencia y un estanque que nadie quiere cerca.",
  "Seventeen metals that travel together and hate each other. Parting them takes acid, patience and a pond nobody wants nearby.",
  avail="date > 2005.1.1 " + gen("microchip_research_and_development", "heavy_industry_investments"), ai=aim(1, (2.1, MID)))
N("M12", "M10", "mining", [RSC, DIP], [money(0.19), opin("CHI", "good_30"), sway("CHI", 3.1)], "Vender la roca como sale", "Sell the Rock As It Comes",
  "El barco se lleva la piedra y vuelve con teléfonos.", "The ship takes the stone away and comes back with telephones.",
  avail="date > 2005.1.1 country_exists = CHI", ai=aim(1, (2.3, POOR), (0.3, "tag = CHI")))
N("M13", "M6|M7|M8|M9", "economic_un_money", [ECO, STA], [idea("fondo"), "set_temp_variable = { int_investment_change = { value = gdp_total multiply = 0.0041 } } modify_international_investment_effect = yes", money(-0.29), pp(-19), gov(-0.007)], "Un fondo para los nietos", "A Fund for the Grandchildren",
  "Se guarda la mitad de lo que entra. La oposición propone repartirlo; el gobierno anterior también.", "Half of what comes in is put away. The opposition proposes handing it out; so did the last government.",
  ai=aim(1, (2.7, MID), (0.4, CROOKED)))
N("M14", "M6|M7|M8|M9", "american_dream", [ECO, STA], [idea("bonanza"), money(0.29), gov(0.031), fire(16, 780)], "Gastar mientras dure", "Spend While It Lasts",
  "Aumentos, autopistas y un canal de televisión. El precio internacional es de los que nunca bajan.", "Pay rises, motorways and a television channel. The world price is one of those that never fall.",
  ai=aim(1, (2.3, POOR), (1.7, CROOKED), (0.2, INDEBTED)))
N("M15", "M2", "scotland_mines", [STA, IND], [idea("cascos"), fac("labour_unions", 7), money(-0.05)], "Cascos y ventilación", "Helmets and Ventilation",
  "Un canario cuesta poco. Un detector cuesta un poco más y no se muere.", "A canary costs little. A detector costs a little more and does not die.", ai=aim(1, (1.9, VOTES)))
N("M16", "M2", "coal_mining", [RSC, IND], [idea("a_destajo"), money(0.09), fac("labour_unions", -7), fire(14, 260)], "Más toneladas", "More Tonnes",
  "La meta está pintada en la pared del túnel. La pared tiene una grieta que pasa por el cero.", "The target is painted on the tunnel wall. The wall has a crack that runs through the zero.", ai=aim(1, (2.1, NOVOTES), (1.7, BROKE)))
N("M17", "M15|M16", "land_mine_issue", [STA, ENV], [stab(0.02), unrest(-6), fac("farmers", 5), pp(-13), money(-0.04)], "Preguntarle al pueblo", "Ask the Village",
  "La consulta es obligatoria y previa. En el primer pueblo gana el no por once votos, y la empresa descubre otro cerro.",
  "The consultation is compulsory and comes first. In the first village the no wins by eleven votes, and the company discovers another hill.", ai=aim(1, (1.9, VOTES)))
N("M18", "M15|M16", "cubmining", [RSC, ENV], [idea("tajo"), money(0.13), unrest(4), fire(15, 200)], "Abrir el gran tajo", "Dig the Great Pit",
  "Primero se quita el cerro. Después se ve qué había abajo.", "First the hill is taken away. Then one sees what was under it.", ai=aim(1, (1.7, NOVOTES), (1.5, BROKE)))
N("M19", "M7", "steel_production2", [IND, RSC], [works("industrial_complex"), money(-0.41), fac("industrial_conglomerates", 7)], "Fundir en casa", "Smelt It at Home",
  "Exportar piedra e importar cuchillos era un negocio, pero de otros.", "Exporting stone and importing knives was a business, but someone else's.", ai=aim(1, (1.7, MID)), cost=9)
N("M20", "M13|M14", "eurasian_economic_forum", [DIP, RSC], [idea("cartel"), opin("USA", "bad_15"), pp(13)], "Club de productores", "The Producers' Club",
  "Los que venden lo mismo cenan juntos. Los que compran lo llaman de otra manera.", "Those who sell the same thing dine together. Those who buy it have another word for it.", ai=aim(1, (0.4, WEST)))
N("M21", "M17|M18 & M19|M20", "economic_recultivation", [ENV, STA], [idea("tierra_sana"), rmidea("tajo"), rmidea("a_destajo"), money(-0.15), unrest(-5)], "La tierra que queda", "The Land That Remains",
  "Tapar el pozo cuesta más que abrirlo. Se tapa igual, con dos generaciones de atraso.", "Filling the hole costs more than digging it. It is filled anyway, two generations late.", cost=9)
mx("M3", "M4", "M5")
mx("M8", "M9")
mx("M11", "M12")
mx("M13", "M14")
mx("M15", "M16")
mx("M17", "M18")

# Farm branch (A): soy, export duties, the 2008 conflict, beef, grain ports, regional crops. Ties into the Realpolitik food system
# (cropland, fertiliser grain bonus through mdr_arg_wheat_plus). Runs inside make_argentina.py.
def wheat(flagname): return f"if = {{ limit = {{ NOT = {{ has_country_flag = {flagname} }} }} set_country_flag = {flagname} mdr_fertilizer_wheat = yes }}"

idea_def("mdr_arg_soja_boom", "agricultural_investments_idea", {"tax_gain_multiplier_modifier": 0.06, "productivity_growth_modifier": 0.004},
         "El boom de la soja", "The Soy Boom", "La soja transgénica y la siembra directa multiplican la cosecha y los dólares del campo.", "GM soy and no-till farming multiply the harvest and the farm sector's dollars.")
idea_def("mdr_arg_retenciones", "farmers", {"tax_gain_multiplier_modifier": 0.07, "stability_factor": -0.02},
         "Retenciones a las exportaciones", "Export Duties", "Una parte de cada tonelada exportada va al Estado: caja fiscal, pero conflicto con el campo.", "Part of every exported ton goes to the state: fiscal cash, but conflict with the farm sector.")
idea_def("mdr_arg_conflicto_campo", "generic_protest", {"stability_factor": -0.06, "political_power_gain": -0.04},
         "El conflicto del campo", "The Farm Conflict", "Cortes de ruta y desabastecimiento durante 129 días en 2008.", "Road blockades and shortages for 129 days in 2008.")
idea_def("mdr_arg_mesa_enlace", "farmers", {"political_power_factor": -0.04, "stability_factor": -0.01},
         "Mesa de Enlace", "The Liaison Committee", "Las cuatro entidades rurales hablan con una sola voz y vetan políticas.", "The four farm bodies speak with one voice and veto policies.")
idea_def("mdr_arg_carne_cupo", "agriculture", {"stability_factor": 0.01, "tax_gain_multiplier_modifier": -0.02},
         "Cupos a la carne", "Beef Export Quotas", "Restricciones de exportación para bajar el precio del asado en el mercado interno.", "Export restrictions to lower the price of barbecue beef at home.")
idea_def("mdr_arg_sequia", "great_depression3", {"stability_factor": -0.04, "tax_gain_multiplier_modifier": -0.06},
         "La sequía histórica", "The Historic Drought", "La peor sequía en sesenta años se come una cuarta parte de la cosecha.", "The worst drought in sixty years eats a quarter of the harvest.")
idea_def("mdr_arg_hidrovia", "generic_trade", {"productivity_growth_modifier": 0.004, "tax_gain_multiplier_modifier": 0.03},
         "Hidrovía Paraná–Paraguay", "Paraná–Paraguay Waterway", "Dragado y balizamiento para sacar el 80% de las exportaciones de granos.", "Dredging and buoys to ship 80% of grain exports.")
idea_def("mdr_arg_biocombustibles", "agricultural_reforms", {"productivity_growth_modifier": 0.003, "stability_factor": 0.01},
         "Biocombustibles", "Biofuels", "Biodiésel de soja y bioetanol de caña sumados a los combustibles fósiles.", "Soy biodiesel and cane ethanol blended into fossil fuels.")
idea_def("mdr_arg_malbec", "dutch_agriculture_idea", {"tax_gain_multiplier_modifier": 0.03, "stability_factor": 0.01},
         "El Malbec", "Malbec", "El vino de Mendoza conquista mercados y turismo.", "Mendoza's wine conquers markets and tourism.")
idea_def("mdr_arg_hb4", "blr_agro_culture_idea", {"productivity_growth_modifier": 0.004, "research_speed_factor": 0.02},
         "Trigo HB4", "HB4 Wheat", "El trigo resistente a la sequía de Bioceres, aprobado primero en el país.", "Bioceres' drought-tolerant wheat, approved first here.")
idea_def("mdr_arg_agtech", "generic_research", {"research_speed_factor": 0.03, "tax_gain_multiplier_modifier": 0.02},
         "Agtech", "Agtech", "Semillas, drones y software para el campo, con exportación de servicios.", "Seeds, drones and farm software, with services exported.")
idea_def("mdr_arg_frontera", "agriculture", {"productivity_growth_modifier": 0.003, "monthly_population": -0.01},
         "La frontera agropecuaria", "The Agricultural Frontier", "El monte chaqueño cede ante el cultivo; el ambiente paga.", "The Chaco forest yields to crops; the environment pays.")
idea_def("mdr_arg_pyme_rural", "farmers", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "Agricultura familiar", "Family Farming", "Apoyo a pequeños productores y a las ferias francas.", "Support for small producers and farmers' markets.")
idea_def("mdr_arg_dolar_soja", "generic_trade", {"tax_gain_multiplier_modifier": 0.03, "inflation_cost_multiplier_modifier": 0.02},
         "Dólar soja", "Soy Dollar", "Un tipo de cambio especial por unas semanas para atraer divisas del campo.", "A special exchange rate for a few weeks to draw in farm dollars.")

f("A1", [], 5, "farming_sector", [ECO], [crop(PAMPAS), pp(23)],
  "El granero del mundo", "Breadbasket of the World", "La Pampa húmeda es una de las tierras más fértiles del planeta y el país exporta más de 60 millones de toneladas de granos.",
  "The humid Pampa is among the planet's most fertile lands and the country exports over 60 million tons of grain.", ai=40)
h("A2", [["A1"]], "agriculture", [ECO], [wheat("mdr_arg_f_siembra"), money(0.5)],
  "La siembra directa", "No-Till Farming", "Sembrar sin arar protege el suelo y reduce costos: más de 90% de la superficie cae en pocos años.",
  "Sowing without ploughing protects soil and cuts costs: over 90% of the area follows within a few years.", ai=35)
h("A3", [["A2"]], "corn", [ECO], [idea("mdr_arg_soja_boom"), crop(CORD)],
  "La soja transgénica", "GM Soy", "Desde 1996 la soja resistente al glifosato pasa de 6 a casi 20 millones de hectáreas.",
  "From 1996 glyphosate-resistant soy goes from 6 to nearly 20 million hectares.", ai=40)
h("A4", [["A1"]], "focus_generic_agricultural_subsidies", [ECO, EXP], [idea("mdr_arg_retenciones"), money(1.1)],
  "Las retenciones de 2002", "The 2002 Export Duties", "Duhalde grava las exportaciones agrícolas para financiar el gasto social tras la devaluación.",
  "Duhalde taxes farm exports to fund social spending after the devaluation.", avail="date > 2002.3.1", ai=35)
h("A5", [["A4"]], "Farmers_strike", [ECO], [idea("mdr_arg_mesa_enlace"), pp(-11)],
  "La Mesa de Enlace", "The Liaison Committee", "La Sociedad Rural, CRA, FAA y Coninagro se unen para negociar con el gobierno.",
  "The Rural Society, CRA, FAA and Coninagro unite to negotiate with the government.", avail="date > 2006.3.1", ai=30)
h("A6", [["A5"]], "Farm_national_movement", [ECO, POL], ["country_event = { id = mdr_arg.3 }", tidea("mdr_arg_conflicto_campo", 270)],
  "La Resolución 125", "Resolution 125", "En marzo de 2008 las retenciones móviles suben el impuesto cuando sube el precio de la soja: estalla el conflicto.",
  "In March 2008 sliding export duties rise with the soy price: the conflict erupts.", avail="date > 2008.3.11", ai=35)
h("A7A", [["A6"]], "Generic_Enough", [ECO, POL], [rmidea("mdr_arg_conflicto_campo"), pp(-29), party(P_AR_PRO, 0.05)],
  "El voto no positivo", "The Casting Vote", "El 17 de julio de 2008 el vicepresidente Cobos desempata contra su propio gobierno y la 125 cae.",
  "On 17 July 2008 Vice President Cobos breaks the tie against his own government and the 125 falls.", mutex=("A7B",), avail="date > 2008.7.16",
  ai=aim(30, (0.1, BLK)))
h("A7B", [["A6"]], "Generic_Political_Purge", [ECO, POL], [pp(37), stab(-0.04), tidea("mdr_arg_conflicto_campo", 180)],
  "Insistir con la 125", "Insist on the 125", "El gobierno no retrocede y gobierna por decreto las retenciones móviles.",
  "The government does not back down and rules sliding duties by decree.", mutex=("A7A",), avail="date > 2008.7.16", ai=aim(1, (0, BLK)))
h("A8", [["A2"]], "economic_fertiliser", [ECO], [wheat("mdr_arg_f_profertil"), build(PAMPAS, "industrial_complex")],
  "Profertil y la urea", "Profertil and Urea", "La planta de Bahía Blanca abastece de fertilizantes nitrogenados al agro.",
  "The Bahía Blanca plant supplies nitrogen fertiliser to farms.", ai=25)
h("A9", [["A4"]], "Generic_Maritime", [ECO, EXP], [idea("mdr_arg_hidrovia"), build(PAMPAS, "infrastructure")],
  "Hidrovía y puertos del Gran Rosario", "Waterway and Greater Rosario Ports", "El Up-River exporta casi la mitad de la harina y el aceite de soja del mundo.",
  "The Up-River exports nearly half of the world's soy meal and oil.", ai=30)
h("A10", [["A3"]], "Generic_Digital_Agriculture", [ECO, RES], [idea("mdr_arg_agtech"), money(0.7)],
  "La agricultura de precisión", "Precision Farming", "Maquinaria con GPS y drones aumenta los rindes por hectárea.",
  "GPS machinery and drones raise yields per hectare.", avail="date > 2005.1.1", ai=25)
h("A11", [["A3"]], "economic_recultivation", [ECO, ENV], [idea("mdr_arg_frontera"), crop(CHACO)],
  "El avance sobre el Chaco", "The Advance on the Chaco", "La soja trepa hacia el norte y el monte nativo pierde millones de hectáreas.",
  "Soy climbs north and native forest loses millions of hectares.", ai=25)
h("A12", [["A11"]], "Generic_British_Soldiers03", [ENV, STA], [stab(0.02), money(-0.4)],
  "La Ley de Bosques", "The Forest Law", "En 2007 la ley de presupuestos mínimos ordena el territorio de los bosques nativos.",
  "In 2007 the minimum-budgets law zones the native forests.", avail="date > 2007.11.1", ai=20)
h("A13", [["A5"]], "focus_ARG_capitalize_the_beef_industry", [ECO], [idea("mdr_arg_carne_cupo"), stab(0.02)],
  "Cupos a la exportación de carne", "Beef Export Quotas", "En 2006 se suspenden exportaciones de carne para bajar el precio interno.",
  "In 2006 beef exports are suspended to lower the domestic price.", mutex=("A14",), avail="date > 2006.3.1", ai=aim(25, (1.4, rp(6))))
h("A14", [["A5"]], "focus_generic_sheep", [ECO], [money(0.9), tidea("mdr_arg_soja_boom", 730)],
  "Ganadería de exportación libre", "Free Livestock Exports", "Sin cupos ni precios máximos el stock de vacas se recupera y vuelve la carne a China.",
  "Without quotas or price caps the herd recovers and beef returns to China.", mutex=("A13",), avail="date > 2006.3.1", ai=aim(3, (12, rp(1))))
h("A15", [["A14", "A13"]], "Dairy_Industry", [ECO], [money(0.6), stab(0.01)],
  "Feedlots y carne para China", "Feedlots and Beef for China", "Desde 2018 China compra más de la mitad de la carne exportada.",
  "From 2018 China buys over half the beef exported.", avail="date > 2017.1.1", ai=25)
h("A16", [["A7A", "A7B"]], "Wheat_Industry", [ECO], [rmidea("mdr_arg_retenciones"), money(1.9)],
  "Fin de las retenciones", "End of Export Duties", "En diciembre de 2015 se eliminan las retenciones al trigo, maíz, carne y economías regionales y se baja la soja.",
  "In December 2015 duties on wheat, corn, beef and regional crops are scrapped and soy is lowered.", mutex=("A17",), avail="date > 2015.12.14", ai=aim(2, (20, rp(1))))
h("A17", [["A7A", "A7B"]], "Generic_Socialist_Industry", [ECO], [tidea("mdr_arg_retenciones", 2190), pp(23)],
  "Mantener las retenciones", "Keep the Duties", "El Estado conserva la renta agraria para financiar el gasto social.",
  "The state keeps the farm rent to fund social spending.", mutex=("A16",), avail="date > 2015.12.14", ai=aim(1, (0, BLK)))
h("A18", [["A16", "A17"]], "economic_prosperity", [ECO], [idea("mdr_arg_dolar_soja"), money(2.1)],
  "El dólar soja", "The Soy Dollar", "En septiembre de 2022 un tipo de cambio especial atrae 5.000 millones de dólares del campo.",
  "In September 2022 a special rate draws 5 billion dollars from the farm sector.", avail="date > 2022.9.1", ai=30)
h("A19", [["A18"]], "economic_collapse_plain", [ECO, STA], [tidea("mdr_arg_sequia", 540), stab(-0.04)],
  "La sequía de 2023", "The 2023 Drought", "La campaña pierde 20.000 millones de dólares: la mayor sequía en seis décadas.",
  "The harvest loses 20 billion dollars: the biggest drought in six decades.", avail="date > 2023.1.1", ai=35)
h("A20", [["A19"]], "focus_generic_agricultural_subsidies", [ECO], [money(1.3), growth()],
  "Baja de retenciones de Milei", "Milei's Duty Cuts", "Se reducen los derechos de exportación de soja y granos con un calendario de baja.",
  "Soy and grain export duties are cut on a schedule.", avail="date > 2025.1.1", ai=aim(20, (1.5, rp(16))))
h("A21", [["A3"]], "economic_wine", [ECO], [idea("mdr_arg_malbec"), crop(CUYO)],
  "El Malbec de Mendoza", "Mendoza Malbec", "El vino de altura pasa de bebida local a exportación de lujo.",
  "High-altitude wine goes from local drink to luxury export.", ai=25)
h("A22", [["A1"]], "Generic_Tea_Farming", [ECO], [crop(MESO), money(0.3)],
  "Yerba mate y té de Misiones", "Misiones Yerba Mate and Tea", "El país produce el 60% de la yerba mate del mundo.",
  "The country grows 60% of the world's yerba mate.", ai=20)
h("A23", [["A1"]], "Generic_Cotton_Farming", [ECO], [crop(CHACO), money(0.4)],
  "Algodón y azúcar del norte", "Northern Cotton and Sugar", "Chaco, Santiago del Estero y Tucumán, con trabajo estacional.",
  "Chaco, Santiago del Estero and Tucumán, with seasonal labour.", ai=20)
h("A24", [["A1"]], "focus_CHL_focus_on_cattle_and_wool", [ECO], [build(PATA, "infrastructure"), money(0.4)],
  "Lana patagónica", "Patagonian Wool", "Millones de ovejas en las estancias del sur, en declive desde los años noventa.",
  "Millions of sheep on the southern estancias, declining since the 1990s.", ai=15)
h("A25", [["A1"]], "focus_generic_land_reclamation", [ECO], [crop(PATA), money(0.5)],
  "Peras y manzanas del Alto Valle", "Alto Valle Pears and Apples", "Río Negro y Neuquén exportan fruta a Europa y Brasil.",
  "Río Negro and Neuquén export fruit to Europe and Brazil.", ai=20)
h("A26", [["A1"]], "Canned_Fish", [ECO], [money(0.5), build(PATA, "infrastructure")],
  "Langostino y merluza", "Prawn and Hake", "La pesca se concentra en Mar del Plata y Puerto Madryn; el langostino se vende a España y China.",
  "Fishing concentrates in Mar del Plata and Puerto Madryn; prawns go to Spain and China.", ai=25)
h("A27", [["A10"]], "economic_sciencer", [ECO, RES], [idea("mdr_arg_hb4"), wheat("mdr_arg_f_hb4")],
  "El trigo HB4", "HB4 Wheat", "Argentina aprueba en 2020 el primer trigo transgénico del mundo, resistente a la sequía.",
  "Argentina approves in 2020 the world's first GM wheat, drought-tolerant.", avail="date > 2020.1.1", ai=25)
h("A28", [["A5"]], "agriculture", [ECO, POL], [idea("mdr_arg_biocombustibles"), money(0.4)],
  "Ley de biocombustibles", "Biofuels Law", "La ley de 2006 manda mezclar biodiésel y etanol con el combustible fósil.",
  "The 2006 law requires blending biodiesel and ethanol with fossil fuel.", avail="date > 2006.5.1", ai=25)
h("A29", [["A22", "A23"]], "focus_generic_workers_and_farmers_rise", [ECO, INT], [idea("mdr_arg_pyme_rural"), stab(0.02)],
  "Ley de agricultura familiar", "Family Farming Law", "La ley de 2014 declara de interés público a los pequeños productores.",
  "The 2014 law declares small producers a public interest.", avail="date > 2014.1.1", ai=20)
h("A30", [["A21"]], "economic_tourism", [ECO], [money(0.5), stab(0.01)],
  "Ruta del vino y turismo rural", "Wine Route and Rural Tourism", "Estancias, bodegas y gauchos como atracción para visitantes.",
  "Estancias, wineries and gauchos as an attraction for visitors.", ai=20)
h("A31", [["A9"]], "economic_water_supply", [ECO], [crop(CUYO), build(CUYO, "infrastructure")],
  "Riego en Cuyo y el Alto Valle", "Irrigation in Cuyo and the Alto Valle", "Canales y diques para ampliar el desierto cultivado.",
  "Canals and dams to widen the cultivated desert.", ai=20)
h("A32", [["A8"]], "industry_civilian", [ECO, IND], [build(PAMPAS, "industrial_complex"), money(0.5)],
  "Maquinaria agrícola nacional", "Domestic Farm Machinery", "Cosechadoras y sembradoras de Santa Fe y Córdoba, con tecnología propia.",
  "Combines and seed drills from Santa Fe and Córdoba, with home-grown technology.", ai=20)
h("A33", [["A18"]], "Generic_Public_Works", [ECO], [build(PAMPAS, "infrastructure"), money(0.4)],
  "Silobolsas y almacenamiento", "Silo Bags and Storage", "El grano se guarda en bolsas plásticas en el campo: reservas baratas.",
  "Grain is stored in plastic bags in the field: cheap reserves.", ai=20)
h("A34", [["A12"]], "economic_lumber", [ECO, ENV], [stab(0.01), money(0.3)],
  "Bosques cultivados de Entre Ríos", "Planted Forests of Entre Ríos", "Eucaliptos y pinos para celulosa y madera.",
  "Eucalyptus and pine for pulp and timber.", ai=15)
h("A35", [["A16"]], "export_economy", [ECO, DIP], [money(1.1), opin("BRA", "mdr_arg_rel_15")],
  "El acuerdo Mercosur–UE y el agro", "The Mercosur–EU Deal and Farming", "El campo espera abrir el mercado europeo de carne y granos.",
  "Farmers hope to open the European beef and grain market.", avail="date > 2019.6.28", ai=25)

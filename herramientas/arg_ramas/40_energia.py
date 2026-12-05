# Energy, mining and science branch (N): oil and gas, Vaca Muerta, nuclear, INVAP and satellites, lithium, dams, renewables. Runs inside make_argentina.py.
def oil(state, n): return f"add_resource = {{ type = oil amount = {n} state = {state} }}"

idea_def("mdr_arg_ypf_estatal", "ARG_resource_extration_focus", {"political_power_gain": 0.05, "tax_gain_multiplier_modifier": 0.02, "receiving_investment_cost_modifier": 0.04},
         "YPF estatal", "State-Owned YPF", "El Estado vuelve a controlar el 51% de la petrolera de bandera.", "The state again controls 51% of the flag oil company.")
idea_def("mdr_arg_vaca_muerta", "generic_oil", {"productivity_growth_modifier": 0.005, "tax_gain_multiplier_modifier": 0.04},
         "Vaca Muerta", "Vaca Muerta", "La segunda mayor reserva de gas no convencional del mundo y la cuarta de petróleo.", "The world's second-largest unconventional gas reserve and fourth-largest oil reserve.")
idea_def("mdr_arg_crisis_energetica", "energy_preferred_fossils_idea", {"stability_factor": -0.04, "productivity_growth_modifier": -0.004},
         "Crisis energética", "Energy Crisis", "Cortes de gas a industrias y exportaciones suspendidas a Chile en los inviernos fríos.", "Gas cuts to industry and exports suspended to Chile in cold winters.")
idea_def("mdr_arg_nuclear_civil", "nuclear_power", {"research_speed_factor": 0.04, "stability_factor": 0.01},
         "Programa nuclear civil", "Civil Nuclear Programme", "Atucha, Embalse y el CAREM: medio siglo de know-how propio.", "Atucha, Embalse and the CAREM: half a century of home-grown know-how.")
idea_def("mdr_arg_invap", "ARG_citefa", {"research_speed_factor": 0.05, "tax_gain_multiplier_modifier": 0.02},
         "INVAP", "INVAP", "Una empresa estatal de Bariloche exporta reactores, radares y satélites.", "A state firm from Bariloche exports reactors, radars and satellites.")
idea_def("mdr_arg_arsat", "satellite_treaties_icon", {"research_speed_factor": 0.03, "political_power_gain": 0.03},
         "Satélites ARSAT", "ARSAT Satellites", "Argentina diseña y fabrica sus propios satélites geoestacionarios.", "Argentina designs and builds its own geostationary satellites.")
idea_def("mdr_arg_conae", "aerospace_defence_focus", {"research_speed_factor": 0.04, "war_support_factor": 0.01},
         "Programa espacial CONAE", "CONAE Space Programme", "SAOCOM, el Tronador y la estación de Malargüe.", "SAOCOM, the Tronador and the Malargüe station.")
idea_def("mdr_arg_litio", "agricultural_investments_idea", {"tax_gain_multiplier_modifier": 0.05, "productivity_growth_modifier": 0.003},
         "El triángulo del litio", "The Lithium Triangle", "Salares de Jujuy, Salta y Catamarca con el 20% de las reservas mundiales.", "Salt flats in Jujuy, Salta and Catamarca with 20% of world reserves.")
idea_def("mdr_arg_renovables", "energy_preferred_renewable_idea", {"productivity_growth_modifier": 0.003, "stability_factor": 0.02},
         "Energías renovables", "Renewables", "Parques eólicos en la Patagonia y solares en la Puna.", "Wind farms in Patagonia and solar parks on the Puna.")
idea_def("mdr_arg_ciencia", "research_minstry", {"research_speed_factor": 0.05, "stability_factor": 0.01},
         "Ministerio de Ciencia", "Science Ministry", "Un ministerio propio, un nuevo CONICET y retorno de científicos.", "A ministry of its own, a renewed CONICET and returning scientists.")
idea_def("mdr_arg_fuga_cerebros", "generic_research", {"research_speed_factor": -0.04, "political_power_gain": -0.02},
         "Fuga de cerebros", "Brain Drain", "Los investigadores se van cuando el presupuesto de ciencia se recorta.", "Researchers leave when the science budget is cut.")
idea_def("mdr_arg_gas_chile", "energy_preferred_fossils_idea", {"stability_factor": 0.01, "political_power_gain": -0.02},
         "Restricción de gas a Chile", "Gas Curbs on Chile", "Se frenan las exportaciones de gas a Chile: tensión diplomática.", "Gas exports to Chile are curbed: diplomatic tension.")
idea_def("mdr_arg_mineria", "agriculture", {"tax_gain_multiplier_modifier": 0.04, "stability_factor": -0.01},
         "Megaminería", "Large-Scale Mining", "Oro, plata y cobre en la cordillera con conflictos de agua.", "Gold, silver and copper in the Andes with water conflicts.")

f("N1", [], 5, "increase_oil_prod", [ECO, RSC], [oil(PATA, 4), pp(23)],
  "Petróleo y gas de la cuenca neuquina", "Oil and Gas of the Neuquén Basin", "Después de la privatización de YPF por Repsol, el país exporta energía pero las reservas bajan.",
  "After Repsol's takeover of YPF, the country exports energy but reserves are falling.", ai=35)
h("N2", [["N1"]], "generic_gas", [ECO], [idea("mdr_arg_crisis_energetica"), stab(-0.02)],
  "La crisis del gas de 2004", "The 2004 Gas Crisis", "Con tarifas congeladas desde 2002 la inversión cae y faltan 20 millones de metros cúbicos diarios.",
  "With rates frozen since 2002 investment falls and 20 million cubic metres a day go missing.", avail="date > 2004.3.1", ai=30)
h("N3", [["N2"]], "bul_energy", [ECO, DIP], [idea("mdr_arg_gas_chile"), opin("CHL", "mdr_arg_rel_neg_15")],
  "Corte de gas a Chile", "Gas Cut to Chile", "En 2004 se restringen las exportaciones de gas a Chile para abastecer el mercado interno.",
  "In 2004 gas exports to Chile are curbed to supply the home market.", avail="date > 2004.3.20", ai=25)
h("N4", [["N2"]], "economic_npz", [ECO], [pp(17), money(0.5)],
  "Enarsa", "Enarsa", "La empresa estatal de energía de 2004 busca petróleo en el mar y gestiona gas importado.",
  "The 2004 state energy company drills offshore and manages imported gas.", avail="date > 2004.11.1", ai=25)
h("N5", [["N4"]], "focus_generic_offshore_oil_rig", [ECO, RSC], [oil(PATA, 3), money(0.4)],
  "Petróleo en el Golfo San Jorge", "Oil in the San Jorge Gulf", "Chubut y Santa Cruz producen una tercera parte del crudo.",
  "Chubut and Santa Cruz produce a third of the crude.", ai=25)
h("N6", [["N5"]], "modern_refinery_industry", [ECO, IND], [build(PAMPAS, "synthetic_refinery"), money(0.6)],
  "Refinación y petroquímica", "Refining and Petrochemicals", "La Plata, Campana y Bahía Blanca abastecen el consumo del país.",
  "La Plata, Campana and Bahía Blanca supply the country's consumption.", ai=25)
h("N7", [["N6"]], "focus_generic_mineral_prospecting", [ECO, RSC], [stab(-0.01), money(1.1), idea("mdr_arg_vaca_muerta")],
  "El hallazgo de Vaca Muerta", "The Vaca Muerta Discovery", "En 2010 Repsol-YPF anuncia petróleo no convencional en la formación de Neuquén.",
  "In 2010 Repsol-YPF announces unconventional oil in the Neuquén formation.", avail="date > 2010.11.1", ai=40)
h("N8", [["N7"]], "complete_nationalization", [ECO, POL], [idea("mdr_arg_ypf_estatal"), money(-1.9), opin("SPR", "mdr_arg_rel_neg_25")],
  "La expropiación de YPF", "The YPF Expropriation", "El 16 de abril de 2012 el Congreso toma el 51% que tenía Repsol.",
  "On 16 April 2012 Congress seizes the 51% Repsol held.", mutex=("N8B",), avail="date > 2012.4.16", ai=aim(30, (1.4, rp(6))))
h("N8B", [["N7"]], "economic_privatisation", [ECO], [opin("SPR", "mdr_arg_rel_25"), money(0.9)],
  "Acuerdo con Repsol", "Deal with Repsol", "Repsol mantiene la gestión a cambio de inversión en Vaca Muerta.",
  "Repsol keeps control in exchange for investment in Vaca Muerta.", mutex=("N8",), avail="date > 2012.4.16", ai=aim(2, (0, BLK)))
h("N9", [["N8", "N8B"]], "focus_generic_american_investments", [ECO, DIP], [money(1.3), opin("USA", "mdr_arg_rel_15")],
  "El acuerdo con Chevron", "The Chevron Agreement", "En 2013 YPF y Chevron se asocian en Loma Campana, el primer gran desarrollo de shale.",
  "In 2013 YPF and Chevron partner at Loma Campana, the first big shale development.", avail="date > 2013.7.1", ai=35)
h("N10", [["N9"]], "increase_oil_prod", [ECO, RSC], [oil(PATA, 9), growth()],
  "La explosión del shale", "The Shale Boom", "Neuquén pasa a producir más de la mitad del petróleo y el gas del país.",
  "Neuquén comes to produce over half the country's oil and gas.", avail="date > 2015.1.1", ai=35)
h("N11", [["N10"]], "generic_gas", [ECO, EXP], [build(PATA, "infrastructure", 2), money(1.1)],
  "El gasoducto Néstor Kirchner", "The Néstor Kirchner Gas Pipeline", "Inaugurado en 2023, une Vaca Muerta con Buenos Aires y sustituye importaciones de gas.",
  "Opened in 2023, it links Vaca Muerta with Buenos Aires and replaces gas imports.", avail="date > 2023.7.9", ai=30)
h("N12", [["N10"]], "economic_roads_new", [ECO], [build(PATA, "industrial_complex"), build(PATA, "air_base")],
  "Infraestructura de Vaca Muerta", "Vaca Muerta Infrastructure", "Rutas, arena, agua y trenes para llegar a los pozos.",
  "Roads, sand, water and trains to reach the wells.", ai=25)
h("N13", [["N11"]], "focus_generic_industry_investment", [ECO, DIP], [money(1.7), opin("BRA", "mdr_arg_rel_15")],
  "Exportar gas a Brasil", "Exporting Gas to Brazil", "Se proyecta enviar gas de Vaca Muerta a Brasil y a Chile por gasoducto.",
  "Plans are made to ship Vaca Muerta gas to Brazil and Chile by pipeline.", avail="date > 2024.1.1", ai=30)
h("N14", [["N1"]], "focus_generic_nuclear_development", [ECO, RES], [idea("mdr_arg_nuclear_civil"), pp(23)],
  "El plan nuclear argentino", "The Argentine Nuclear Plan", "En 2006 el país relanza el plan nuclear con Atucha II, el CAREM y el enriquecimiento.",
  "In 2006 the country relaunches its nuclear plan with Atucha II, the CAREM and enrichment.", avail="date > 2006.8.23", ai=35)
h("N15", [["N14"]], "Eu_nuclear_power", [ECO], [build(PAMPAS, "nuclear_reactor"), money(-0.7)],
  "Atucha II", "Atucha II", "Una central de 745 MW que alcanza criticidad en 2014.",
  "A 745 MW plant that reaches criticality in 2014.", avail="date > 2011.1.1", ai=30)
h("N16", [["N14"]], "uranium_production", [ECO, RSC], [build(CUYO, "mdr_uranium_mine")],
  "Reabrir Sierra Pintada", "Reopening Sierra Pintada", "El yacimiento de San Rafael, cerrado en 1997, vuelve a evaluarse como fuente de uranio propio.",
  "The San Rafael deposit, closed in 1997, is re-evaluated as a source of home-grown uranium.", avail="date > 2008.1.1", ai=25)
h("N17", [["N16"]], "uranium_processing", [ECO, RSC], [build(PATA, "mdr_uranium_mine"), pp(17)],
  "Cerro Solo, en Chubut", "Cerro Solo, Chubut", "Un depósito en la meseta patagónica con un proyecto de minería de uranio.",
  "A deposit on the Patagonian plateau with a uranium mining project.", ai=20)
h("N18", [["N15"]], "economic_robots", [ECO, RES], [exp(1), idea("mdr_arg_invap"), pp(17)],
  "El CAREM", "The CAREM", "Un reactor modular de 32 MW de diseño propio: el primero de este tipo en construir.",
  "A home-designed 32 MW modular reactor, among the first of its type to be built.", avail="date > 2014.2.8", ai=25)
h("N19", [["N15"]], "Eu_nuclear_power", [ECO], [build(CORD, "nuclear_reactor"), money(-0.5)],
  "La extensión de vida de Embalse", "Embalse Life Extension", "Cuatro años de obras permiten operar la central cordobesa otros 30 años (2019).",
  "Four years of works let the Córdoba plant run another 30 years (2019).", avail="date > 2019.1.1", ai=25)
h("N20", [["N15"]], "focus_generic_industry_investment", [ECO, DIP], [opin("CHI", "mdr_arg_rel_25"), money(-0.5)],
  "Atucha III y el acuerdo con China", "Atucha III and the Chinese Deal", "Un acuerdo de 2014 para una cuarta central con financiamiento y tecnología chinos.",
  "A 2014 deal for a fourth plant with Chinese financing and technology.", avail="date > 2014.7.18", ai=25)
h("N21", [["N14"]], "arm_energy", [ECO, RES], [money(0.6), pp(17)],
  "La planta de enriquecimiento de Pilcaniyeu", "The Pilcaniyeu Enrichment Plant", "En 2010 se reactiva la difusión gaseosa en Río Negro, que se abandonó en los noventa.",
  "In 2010 gaseous diffusion in Río Negro is reactivated, abandoned in the nineties.", avail="date > 2010.7.1", ai=25)
h("N22", [["N14"]], "generic_university", [RES], [idea("mdr_arg_invap"), build(PATA, "mdr_regional_university")],
  "INVAP y el Instituto Balseiro", "INVAP and the Balseiro Institute", "Bariloche forma físicos e ingenieros y exporta reactores a Australia, Egipto y Holanda.",
  "Bariloche trains physicists and engineers and exports reactors to Australia, Egypt and the Netherlands.", ai=30)
h("N23", [["N22"]], "generic_space", [RES], [idea("mdr_arg_arsat"), exp(1)],
  "ARSAT-1 y ARSAT-2", "ARSAT-1 and ARSAT-2", "Los satélites de telecomunicaciones de 2014 y 2015 se fabrican en el país.",
  "The 2014 and 2015 telecom satellites are built in the country.", avail="date > 2014.10.16", ai=30)
h("N24", [["N22"]], "focus_rocketry", [RES, MIL], [idea("mdr_arg_conae"), pp(17)],
  "CONAE y SAOCOM", "CONAE and SAOCOM", "La agencia espacial lanza satélites de observación con radar en 2018 y 2020.",
  "The space agency launches radar observation satellites in 2018 and 2020.", avail="date > 2008.1.1", ai=30)
h("N25", [["N24"]], "indian_rocket", [RES, MIL], [exp(2), pp(23)],
  "El lanzador Tronador", "The Tronador Launcher", "Un cohete propio para poner satélites en órbita baja, heredero del proyecto Cóndor.",
  "A home-built rocket to put satellites into low orbit, successor to the Cóndor project.", avail="date > 2010.1.1", ai=20)
h("N26", [["N22"]], "economic_sciencer", [RES], [idea("mdr_arg_ciencia"), pp(23)],
  "El Ministerio de Ciencia", "The Science Ministry", "Creado en 2007, jerarquiza la investigación con el CONICET como columna.",
  "Created in 2007, it raises research's rank with CONICET as its backbone.", avail="date > 2007.12.10", ai=30)
h("N27", [["N26"]], "brain_power", [RES], [stab(0.02), pp(17)],
  "Raíces: el regreso de científicos", "Raíces: Scientists Come Home", "Cientos de investigadores del exterior regresan con becas.",
  "Hundreds of overseas researchers return with grants.", avail="date > 2008.1.1", ai=25)
h("N28", [["N26"]], "computer", [RES, IND], [build(PAMPAS, "mdr_regional_university"), money(0.5)],
  "Tecnópolis y la ciencia popular", "Tecnópolis and Popular Science", "Una gran muestra pública de ciencia y tecnología en 2011.",
  "A large public showcase of science and technology in 2011.", avail="date > 2011.7.1", ai=20)
h("N29", [["N27"]], "ind_medicines", [RES], [stab(0.02), money(0.4)],
  "Biotecnología y vacunas", "Biotech and Vaccines", "Laboratorios argentinos envasan vacunas contra el COVID y desarrollan terapias propias.",
  "Argentine labs fill COVID vaccines and develop therapies of their own.", avail="date > 2020.8.1", ai=25)
h("N30", [["N26"]], "fusion_science", [RES], [idea("mdr_arg_fuga_cerebros"), money(0.6)],
  "El recorte a la ciencia", "The Science Cuts", "En 2024 el presupuesto de ciencia y de las universidades se congela.",
  "In 2024 the science and university budgets are frozen.", mutex=("N30B",), avail="date > 2024.1.1", ai=aim(15, (1.6, rp(16))))
h("N30B", [["N26"]], "continuous_research", [RES, EXP], [pp(11), stab(0.02), money(-0.6)],
  "Blindar el presupuesto científico", "Ring-Fencing Science", "Una ley de financiamiento atada al PIB protege a CONICET y universidades.",
  "A funding law tied to GDP protects CONICET and the universities.", mutex=("N30",), avail="date > 2024.1.1", ai=aim(3, (0, BLK)))
h("N31", [["N1"]], "focus_generic_expand_gold_mining", [ECO, RSC], [idea("mdr_arg_mineria"), money(0.7)],
  "Minería de oro y plata", "Gold and Silver Mining", "Veladero, Cerro Vanguardia y Alumbrera hacen de la minería metálica un nuevo sector.",
  "Veladero, Cerro Vanguardia and Alumbrera make metal mining a new sector.", avail="date > 2003.1.1", ai=25)
h("N32", [["N31"]], "Mountain_Top_Mining", [ECO, ENV], [stab(0.02), money(-0.5)],
  "La Ley de Glaciares", "The Glaciers Law", "En 2010 una ley protege los glaciares y limita proyectos como Pascua Lama.",
  "In 2010 a law protects glaciers and limits projects such as Pascua-Lama.", avail="date > 2010.10.1", ai=20)
h("N33", [["N31"]], "arm_ml_mining", [ECO, RSC], [build(NOA, "industrial_complex"), idea("mdr_arg_litio")],
  "El litio del noroeste", "The Northwest's Lithium", "Fénix, Olaroz y Cauchari extraen litio de los salares de Catamarca y Jujuy.",
  "Fénix, Olaroz and Cauchari extract lithium from the salt flats of Catamarca and Jujuy.", avail="date > 2010.1.1", ai=30)
h("N34", [["N33"]], "economic_machina_tools_factory", [ECO, IND], [build(NOA, "industrial_complex"), money(0.9)],
  "Baterías de litio propias", "Home-Made Lithium Batteries", "Una planta pública en Jujuy produce celdas de ion-litio.",
  "A public plant in Jujuy makes lithium-ion cells.", avail="date > 2015.1.1", ai=20)
h("N35", [["N33"]], "economic_prosperity", [ECO, DIP], [money(1.5), opin("CHI", "mdr_arg_rel_15")],
  "Cauchari–Olaroz y los inversores chinos", "Cauchari–Olaroz and Chinese Investors", "Capital asiático financia la mayor planta de litio de la región.",
  "Asian capital finances the largest lithium plant in the region.", avail="date > 2018.1.1", ai=25)
h("N36", [["N1"]], "hydroelectric", [ECO], [build(MESO, "dam"), money(-0.4)],
  "Yacyretá a cota plena", "Yacyretá at Full Level", "La represa binacional con Paraguay llega a 83 metros en 2011.",
  "The binational dam with Paraguay reaches 83 metres in 2011.", avail="date > 2008.1.1", ai=25)
h("N37", [["N36"]], "focus_generic_hydroelectric_energy", [ECO], [build(PATA, "dam"), money(-0.5)],
  "Las represas del río Santa Cruz", "The Santa Cruz River Dams", "Cóndor Cliff y La Barrancosa, con financiamiento chino, se licitan en 2013.",
  "Cóndor Cliff and La Barrancosa, with Chinese financing, are tendered in 2013.", avail="date > 2013.1.1", ai=20)
h("N38", [["N1"]], "windmills", [ECO, ENV], [build(PATA, "renewable_energy_infra"), idea("mdr_arg_renovables")],
  "Parques eólicos de la Patagonia", "Patagonian Wind Farms", "El viento del sur da factores de capacidad de más del 50%.",
  "The southern wind gives capacity factors above 50%.", avail="date > 2009.1.1", ai=30)
h("N39", [["N38"]], "generic_solar", [ECO, ENV], [build(NOA, "renewable_energy_infra"), money(0.4)],
  "Cauchari, el parque solar de la Puna", "Cauchari, the Puna Solar Park", "300 MW a 4.000 metros de altura, a partir de 2019.",
  "300 MW at 4,000 metres, from 2019.", avail="date > 2019.1.1", ai=25)
h("N40", [["N38"]], "arm_green_energy", [ECO, ENV], [stab(0.02), money(0.5)],
  "RenovAr", "RenovAr", "Las licitaciones de 2016 atraen miles de millones para renovables.",
  "The 2016 tenders draw billions for renewables.", avail="date > 2016.5.1", ai=25)
h("N41", [["N40"]], "bul_energy", [ECO, ENV], [build(PATA, "renewable_energy_infra"), money(0.8)],
  "Hidrógeno verde en Río Negro", "Green Hydrogen in Río Negro", "Un proyecto para exportar hidrógeno con viento patagónico.",
  "A project to export hydrogen using Patagonian wind.", avail="date > 2022.1.1", ai=20)
h("N42", [["N7"]], "generic_gas", [ECO], [build(PATA, "fossil_powerplant"), money(0.7)],
  "Centrales de ciclo combinado", "Combined-Cycle Plants", "Nuevas turbinas a gas alimentan el sistema eléctrico.",
  "New gas turbines feed the power system.", ai=20)
h("N43", [["N12"]], "economic_tech", [ECO, RES], [money(0.8), growth()],
  "Servicios petroleros", "Oilfield Services", "Empresas locales venden arena, tuberías y mano de obra al shale.",
  "Local firms sell sand, pipes and labour to shale.", ai=20)

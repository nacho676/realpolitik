# South Africa, energy branch (N): Eskom, load shedding, Medupi and Kusile, renewables, Sasol, gas, water, the just transition.
# Runs inside make_sudafrica.py.

# ---- spirits ----
idea_def("mdr_saf_eskom_surplus", "electric_grid", {"energy_gain_multiplier": 0.04, "political_power_gain": 0.01},
         "Excedente de Eskom", "Eskom Surplus", "Hasta 2007 sobraba capacidad y la electricidad era de las más baratas del mundo.", "Until 2007 there was spare capacity and power was among the cheapest in the world.")
idea_def("mdr_saf_electricity_reform", "energy_efficiency", {"stability_factor": 0.01, "receiving_investment_cost_modifier": -0.03},
         "Ley de regulación eléctrica", "Electricity Regulation Act", "La ley de 2006 crea un regulador y abre la puerta a productores privados.", "The 2006 law creates a regulator and opens the door to private producers.")
idea_def("mdr_saf_load_shedding", "lack_of_fuel", {"energy_gain_multiplier": -0.07, "productivity_growth_modifier": -0.004, "stability_factor": -0.03},
         "Apagones programados", "Load Shedding", "Desde enero de 2008 la red corta zonas enteras por horas.", "Since January 2008 the grid cuts whole areas for hours.")
idea_def("mdr_saf_medupi_kusile", "coal", {"fossil_pp_energy_generation_modifier": 0.10, "tax_gain_multiplier_modifier": -0.02},
         "Medupi y Kusile", "Medupi and Kusile", "Dos de las mayores centrales de carbón del mundo, años tarde y mucho más caras.", "Two of the world's largest coal plants, years late and far over budget.")
idea_def("mdr_saf_reipppp", "solar_energy", {"renewable_energy_gain_multiplier": 0.15, "receiving_investment_cost_modifier": -0.03},
         "Programa de productores independientes", "Independent Power Producer Programme", "Subastas de energía solar y eólica desde 2011 con precios en caída.", "Solar and wind auctions since 2011 with falling prices.")
idea_def("mdr_saf_tariff_hikes", "economic_motivated_mining", {"energy_gain_multiplier": 0.03, "stability_factor": -0.02},
         "Tarifas en alza", "Rising Tariffs", "Eskom sube las tarifas más de 12% por año para pagar sus obras.", "Eskom raises tariffs by more than 12% a year to pay for its works.")
idea_def("mdr_saf_irp", "greenbook", {"energy_use_multiplier": -0.03, "stability_factor": 0.01},
         "Plan de Recursos Integrado", "Integrated Resource Plan", "Una hoja de ruta que mezcla carbón, gas, solar, viento y nuclear.", "A roadmap mixing coal, gas, solar, wind and nuclear.")
idea_def("mdr_saf_sasol_synfuel", "fossil_fuel_industry", {"tax_gain_multiplier_modifier": 0.02, "stability_factor": 0.01},
         "Combustibles sintéticos de Sasol", "Sasol Synfuels", "Secunda convierte carbón en cerca de un tercio del combustible del país.", "Secunda turns coal into about a third of the country's fuel.")
idea_def("mdr_saf_emergency_power", "generic_stockpile_fuel", {"energy_gain_multiplier": 0.04, "tax_gain_multiplier_modifier": -0.02},
         "Energía de emergencia", "Emergency Power", "Barcos-central turcos y contratos rápidos de generación.", "Turkish powerships and fast generation contracts.")
idea_def("mdr_saf_jetp", "eco_currency_icon", {"renewable_energy_gain_multiplier": 0.10, "receiving_investment_cost_modifier": -0.04},
         "Asociación para la transición energética", "Just Energy Transition Partnership", "Estados Unidos, la UE y el Reino Unido ofrecen 8.500 millones de dólares para cerrar carbón.", "The US, EU and UK offer 8.5 billion dollars to retire coal.")
idea_def("mdr_saf_unbundling", "energy_efficiency", {"energy_use_multiplier": -0.04, "productivity_growth_modifier": 0.002},
         "Eskom dividida", "Unbundled Eskom", "Generación, transmisión y distribución en tres empresas.", "Generation, transmission and distribution in three companies.")
idea_def("mdr_saf_wheeling", "energy_preferred_renewable_idea", {"renewable_energy_gain_multiplier": 0.08, "stability_factor": 0.01},
         "Venta directa de energía", "Private Power Wheeling", "Sin tope de potencia, las empresas generan y venden por la red pública.", "With the cap removed, firms generate and sell over the public grid.")
idea_def("mdr_saf_green_hydrogen", "hydroelectric", {"renewable_energy_gain_multiplier": 0.06, "tax_gain_multiplier_modifier": 0.02},
         "Hidrógeno verde", "Green Hydrogen", "Sol y viento del Cabo Norte para exportar combustible limpio.", "Northern Cape sun and wind to export clean fuel.")
idea_def("mdr_saf_day_zero", "water_crisis", {"stability_factor": -0.02, "productivity_growth_modifier": -0.002},
         "Día Cero del Cabo", "Cape Town Day Zero", "La sequía de 2018 casi seca los embalses de la ciudad.", "The 2018 drought nearly empties the city's reservoirs.")
idea_def("mdr_saf_coal_first", "fossil_fuel_industry", {"fossil_pp_energy_generation_modifier": 0.15, "stability_factor": 0.01, "receiving_investment_cost_modifier": 0.05},
         "Carbón primero", "Coal First", "Las centrales viejas siguen hasta 2040 con reparaciones.", "The old plants run to 2040 with repairs.")
idea_def("mdr_saf_rooftop_boom", "solar_energy", {"energy_use_multiplier": -0.04, "renewable_energy_gain_multiplier": 0.06},
         "Auge de techos solares", "Rooftop Solar Boom", "Hogares y empresas instalan paneles para escapar de los apagones.", "Homes and firms install panels to escape the blackouts.")

idea_def("mdr_saf_rosatom_deal", "nuclear_energy", {"political_power_gain": 0.03, "stability_factor": -0.01},
         "Pacto con Rosatom", "Rosatom Pact", "Un acuerdo opaco para nueve reactores rusos.", "An opaque agreement for nine Russian reactors.")

# ---- trunk ----
f("N1", [], 5, "SAF_eskom", [IND], [idea("mdr_saf_eskom_surplus"), build(MPU, "fossil_powerplant")],
  "Eskom y la energía barata", "Eskom and Cheap Power",
  "Cerca de 90% de la electricidad sale de carbón de Mpumalanga y Limpopo a precios que atraen aluminio y acero.",
  "About 90% of power comes from Mpumalanga and Limpopo coal at prices that attract aluminium and steel.", ai=40)
f("N2", [["N1"]], 10, "Generic_Public_Works", [IND, ECO], [idea("mdr_saf_electricity_reform"), pp(17)],
  "Reestructurar el sector eléctrico", "Restructuring the Power Sector",
  "El plan de 2001 busca vender parte de Eskom; el proyecto se frena y solo queda la ley reguladora de 2006.",
  "The 2001 plan aims to sell part of Eskom; the project stalls and only the 2006 regulatory law remains.", avail="date > 2001.1.1", ai=30)
f("N3", [["N2"]], 10, "Coal_Power_Plant", [IND, ENV], ["mdr_saf_load_shedding_start = yes"],
  "Los apagones de 2008", "The 2008 Blackouts",
  "Sin centrales nuevas desde 1990 y con carbón húmedo, Eskom corta la luz por primera vez en enero de 2008.",
  "With no new plants since 1990 and wet coal, Eskom cuts power for the first time in January 2008.", avail="date > 2008.1.1", ai=40)
f("N4", [["N3"]], 10, "Coal_Power_Plant", [IND], [idea("mdr_saf_medupi_kusile"), build(LIM, "fossil_powerplant", 2), build(MPU, "fossil_powerplant", 2), money(-0.43)],
  "Medupi y Kusile", "Medupi and Kusile",
  "Se empiezan en 2007 dos centrales de 4.800 MW cada una; los costos se triplican y los retrasos pasan de una década.",
  "Two 4,800 MW plants are begun in 2007; costs triple and delays pass a decade.", avail="date > 2008.1.1", ai=40)
f("N5", [["N3"]], 10, "oil_green", [IND, ENV], [idea("mdr_saf_reipppp"), build(NCA, "renewable_energy_infra", 2), build(ECA, "renewable_energy_infra", 1)],
  "Productores independientes de energía", "Independent Power Producers",
  "La subasta de 2011 trae parques solares en el Cabo Norte y eólicos en el Cabo Oriental.",
  "The 2011 auction brings solar parks to the Northern Cape and wind farms to the Eastern Cape.", avail="date > 2011.1.1", ai=35)
f("N6", [["N3"]], 10, "economic_banks", [ECO, IND], [idea("mdr_saf_tariff_hikes"), money(0.37)],
  "Alzas de tarifa", "Tariff Hikes",
  "El regulador aprueba aumentos de 25% anuales entre 2008 y 2010 para financiar la expansión.",
  "The regulator approves 25% annual increases from 2008 to 2010 to fund expansion.", ai=30)
f("N7", [["N5"]], 10, "Efficient_Oil_Production_Focus_Icon_V2", [IND], [idea("mdr_saf_irp"), pp(17)],
  "Plan de Recursos Integrado", "Integrated Resource Plan",
  "Los planes de 2010 y 2019 fijan cuánto carbón, gas, nuclear y renovables entra a la red.",
  "The 2010 and 2019 plans set how much coal, gas, nuclear and renewables enter the grid.", avail="date > 2010.3.1", ai=30)
f("N8", [["N1"]], 10, "SAF_sasol", [IND], [idea("mdr_saf_sasol_synfuel"), build(MPU, "synthetic_refinery")],
  "Sasol y el carbón líquido", "Sasol and Liquid Coal",
  "Desde los años cincuenta Sasol convierte carbón en gasolina, diésel y químicos en Secunda.",
  "Since the 1950s Sasol has turned coal into petrol, diesel and chemicals at Secunda.", ai=30)
f("N9", [["N7"]], 10, "generic_gas", [IND], [build(MPU, "fossil_powerplant"), res("oil", 3, KZN)],
  "Gas del Rovuma y de Mozambique", "Rovuma and Mozambique Gas",
  "El gasoducto de Pande a Secunda y el gas licuado de Richards Bay reducen la dependencia del carbón.",
  "The Pande-to-Secunda pipeline and Richards Bay LNG reduce dependence on coal.", ai=25)
f("N10", [["N9"]], 10, "focus_generic_offshore_oil_rig", [IND], [res("oil", 2, ECA), pp(11)],
  "Gas de esquisto de la Karoo", "Karoo Shale Gas",
  "La fractura hidráulica promete gas propio pero amenaza el agua de una región seca.",
  "Fracking promises home-grown gas but threatens the water of a dry region.", avail="date > 2012.9.1", ai=15)
f("N11", [["N6"]], 10, "Generic_Railroads", [IND], [idea("mdr_saf_emergency_power"), build(KZN, "fossil_powerplant")],
  "Energía de emergencia", "Emergency Power",
  "Las subastas de 2020 y los barcos-central de Karpowership llegan a Richards Bay y Saldanha.",
  "The 2020 auctions and Karpowership's powerships arrive at Richards Bay and Saldanha.", avail="date > 2020.3.1", ai=30)
f("N12", [["N4"], ["N5"]], 10, "increase_oil_prod", [IND], [pp(23), growth()],
  "Estado de desastre energético", "State of Energy Disaster",
  "En febrero de 2023, con apagones de hasta 12 horas, el gobierno acelera permisos y compras.",
  "In February 2023, with blackouts up to 12 hours, the government speeds up permits and purchases.", avail="date > 2023.2.1", ai=40)
f("N13", [["N12"]], 10, "oil_green", [IND, ENV], [idea("mdr_saf_wheeling"), build(WCA, "renewable_energy_infra")],
  "Venta directa de energía", "Private Power Wheeling",
  "Desde 2022 se quita el tope de 100 MW y las empresas pueden generar y usar su propia energía.",
  "From 2022 the 100 MW cap is removed and companies may generate and use their own power.", avail="date > 2022.6.1", ai=35)
f("N14", [["N12"]], 10, "oil_green", [IND], [idea("mdr_saf_rooftop_boom"), money(0.21)],
  "Techos solares", "Rooftop Solar",
  "Hogares y comercios instalan más de cuatro gigavatios de paneles entre 2022 y 2024.",
  "Homes and shops install more than four gigawatts of panels between 2022 and 2024.", avail="date > 2022.9.1", ai=30)

# ---- the transition fork (2021) ----
f("N15A", [["N7"]], 10, "oil_green", [IND, ENV, ECO], [idea("mdr_saf_jetp"), money(0.57), pp(23)],
  "La transición energética justa", "The Just Energy Transition",
  "En la COP26 de 2021 los donantes ofrecen 8.500 millones de dólares para retirar centrales de carbón.",
  "At COP26 in 2021 donors offer 8.5 billion dollars to retire coal plants.", mutex=("N15B",), avail="date > 2021.11.1", ai=40)
f("N16A", [["N15A"]], 10, "carbon_neutral", [IND, ENV], [build(NCA, "renewable_energy_infra", 2), "add_stability = 0.02"],
  "Cierre de la central de Komati", "Closing the Komati Plant",
  "En 2022 se apaga la primera central de carbón y se convierte en solar, baterías y capacitación.",
  "In 2022 the first coal plant shuts down and is converted into solar, batteries and training.", avail="date > 2022.10.1", ai=35)
f("N17A", [["N15A"]], 10, "oil_green", [IND, ECO], [idea("mdr_saf_green_hydrogen"), build(NCA, "renewable_energy_infra", 1)],
  "Hidrógeno verde del Cabo Norte", "Northern Cape Green Hydrogen",
  "Un puerto nuevo en Boegoebaai y un valle de hidrógeno con sol y viento.",
  "A new port at Boegoebaai and a hydrogen valley with sun and wind.", avail="date > 2022.1.1", ai=30)
f("N15B", [["N7"]], 10, "coal_mining_2", [IND], [idea("mdr_saf_coal_first"), pp(19)],
  "Carbón primero", "Coal First",
  "Sin cierres: reparar las centrales viejas y estirar su vida hasta 2040.",
  "No closures: repair the old plants and stretch their life to 2040.", mutex=("N15A",), ai=aim(8, (0.5, "date > 2021.11.1")))
f("N16B", [["N15B"]], 10, "Coal_Power_Plant", [IND], [build(MPU, "fossil_powerplant", 2), money(-0.29)],
  "Repotenciar las centrales viejas", "Refurbishing the Old Plants",
  "Equipos nuevos para Camden, Grootvlei y Hendrina.",
  "New equipment for Camden, Grootvlei and Hendrina.", ai=aim(8, (0.5, "date > 2021.11.1")))
f("N18", [["N12"], ["N15A", "N15B"]], 10, "generic_gas", [IND, ECO], [idea("mdr_saf_unbundling"), growth()],
  "Dividir Eskom", "Unbundling Eskom",
  "Desde 2019 la empresa se separa en generación, transmisión y distribución; la red pasa a una filial.",
  "From 2019 the company splits into generation, transmission and distribution; the grid moves to a subsidiary.", avail="date > 2019.10.1", ai=35)
f("N19", [["N18"]], 10, "Generic_Public_Works", [IND], [build(GAU, "infrastructure"), "add_stability = 0.01"],
  "Programa de transmisión independiente", "Independent Transmission Programme",
  "Se abre la construcción de líneas a privados para llevar el sol del norte al sur.",
  "Line building is opened to private firms to carry northern sun to the south.", avail="date > 2023.6.1", ai=30)

# ---- water ----
f("N20", [["N1"]], 10, "Efficient_Oil_Production_Focus_Icon_V2", [IND, ENV], [build(GAU, "infrastructure"), pp(11)],
  "Proyecto de agua de las Tierras Altas de Lesoto", "Lesotho Highlands Water Project",
  "La presa de Katse envía agua a Gauteng; la fase II empieza en 2014.",
  "Katse Dam sends water to Gauteng; phase II starts in 2014.", ai=25)
f("N21", [["N20"]], 10, "generic_gas", [ENV, STA], ["mdr_saf_day_zero_start = yes"],
  "Día Cero en Ciudad del Cabo", "Day Zero in Cape Town",
  "La sequía de 2015 a 2018 casi seca los embalses y la ciudad racionaliza 50 litros por persona.",
  "The 2015 to 2018 drought nearly empties the dams and the city rations 50 litres per person.", avail="date > 2018.1.1", ai=40)
f("N22", [["N21"]], 10, "Efficient_Oil_Production_Focus_Icon_V2", [ENV, IND], [build(WCA, "mdr_desalination_plant"), stab(0.02)],
  "Desalinizar el agua del Atlántico", "Desalinating the Atlantic",
  "Plantas de ósmosis inversa en Ciudad del Cabo y la costa oeste.",
  "Reverse-osmosis plants in Cape Town and the west coast.", ai=30)

# ---- continent-scale power and the nuclear fleet ----
f("N23", [["N2"]], 10, "oil_green", [IND, DIP], [opin("DRC", "mdr_saf_rel_15"), pp(23)],
  "El tratado de Gran Inga", "The Grand Inga Treaty",
  "En 2013 Pretoria firma con Kinshasa la compra de 2.500 MW de la presa en el río Congo.",
  "In 2013 Pretoria signs with Kinshasa to buy 2,500 MW from the dam on the Congo river.", avail="date > 2013.5.1", ai=20)
f("N24", [["N6"]], 10, "Generic_Public_Works", [IND, ECO], [build(GAU, "mdr_smart_grid_center"), money(0.21)],
  "Red inteligente y eficiencia", "Smart Grid and Efficiency",
  "Medidores inteligentes y bombillas eficientes bajan la punta de la tarde.",
  "Smart meters and efficient bulbs trim the evening peak.", ai=25)
f("N25", [["N7"]], 10, "Eu_nuclear_power", [IND], ["mdr_saf_koeberg_life = yes", pp(17)],
  "Koeberg: vida extendida", "Koeberg Life Extension",
  "La única central nuclear de África, con dos reactores franceses de 1984, recibe permiso para operar hasta 2045.",
  "Africa's only nuclear plant, two French reactors from 1984, is licensed to operate until 2045.", avail="date > 2022.1.1", ai=40)
f("N26", [["N7"]], 10, "uranium_processing", [IND, DIP], [pp(23), opin("SOV", "mdr_saf_rel_15"), tidea("mdr_saf_rosatom_deal", 1095)],
  "El acuerdo nuclear con Rusia", "The Russian Nuclear Deal",
  "En 2014 Zuma firma una cooperación con Rosatom para 9.600 MW; en 2017 un tribunal la anula.",
  "In 2014 Zuma signs a cooperation with Rosatom for 9,600 MW; in 2017 a court voids it.", avail="date > 2014.9.1", ai=15)
f("N27", [["N26"]], 10, "ING_bank", [IND, POL], [rmidea("mdr_saf_rosatom_deal"), stab(0.02), money(0.29)],
  "El tribunal anula el pacto nuclear", "The Court Voids the Nuclear Pact",
  "El Tribunal Superior del Cabo Occidental dice que el acuerdo fue ilegal y la compra se archiva.",
  "The Western Cape High Court rules the deal unlawful and the purchase is shelved.", avail="date > 2017.4.26", ai=40)

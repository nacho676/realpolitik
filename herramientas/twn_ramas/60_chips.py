# Chips and technology: Hsinchu, TSMC, the foundry model, rare earths and recycling (ties into the microchip plant and rare-earth systems).

idea_def("mdr_twn_hsinchu", "digitalize_idea", {"research_speed_factor": 0.03, "production_speed_microchip_plant_factor": 0.04},
         "Parque Científico de Hsinchu", "Hsinchu Science Park", "Un valle del silicio donde viven los ingenieros que fabrican la mayoría de los chips avanzados.", "A silicon valley where the engineers live who make most advanced chips.")
idea_def("mdr_twn_foundry_model", "industrial_concern", {"production_speed_microchip_plant_factor": 0.05, "industry_chip_consumption_modifier": -0.02},
         "El modelo de fundición", "The Foundry Model", "TSMC y UMC fabrican chips de otros: nadie compite con sus clientes.", "TSMC and UMC make other people's chips: nobody competes with its customers.")
idea_def("mdr_twn_silicon_shield", "great_power", {"stability_factor": 0.03, "war_support_factor": 0.02, "trade_opinion_factor": 0.05},
         "Escudo de silicio", "Silicon Shield", "El mundo necesita los chips de Taiwán, y eso disuade a muchos.", "The world needs Taiwan's chips, and that deters many.")
idea_def("mdr_twn_odm_empire", "production_bonus", {"production_factory_efficiency_gain_factor": 0.03, "production_factory_max_efficiency_factor": 0.03, "consumer_goods_factor": -0.01},
         "Imperio de manufactura por contrato", "Contract-Manufacturing Empire", "Acer, Asus, Quanta, Compal y Foxconn hacen casi todos los portátiles del mundo.", "Acer, Asus, Quanta, Compal and Foxconn make nearly all the world's laptops.")
idea_def("mdr_twn_panels", "production_bonus", {"production_factory_efficiency_gain_factor": 0.02, "industrial_capacity_factory": 0.02},
         "Pantallas planas", "Flat Panels", "AUO, Chimei e Innolux se vuelven potencias de pantallas LCD.", "AUO, Chimei and Innolux become LCD display powers.")
idea_def("mdr_twn_advanced_nodes", "research_bonus", {"research_speed_factor": 0.03, "production_speed_microchip_plant_factor": 0.04},
         "Nodos avanzados", "Advanced Nodes", "De 28 a 3 nanómetros: la delantera técnica de TSMC.", "From 28 to 3 nanometres: TSMC's technical lead.", )
idea_def("mdr_twn_chips_act", "digitalize_idea", {"production_speed_microchip_plant_factor": 0.03, "political_power_gain": 0.02, "research_speed_factor": 0.02},
         "Ley de chips", "Chips Act", "Un crédito fiscal de 25% a quien invierte en I+D de chips.", "A 25% tax credit for chip R&D investment.")
idea_def("mdr_twn_ree_supply", "generic_oil", {"industry_chip_consumption_modifier": -0.03, "consumer_goods_factor": 0.01},
         "Suministro de tierras raras", "Rare-Earth Supply", "Contratos con Vietnam, Australia y Japón para no depender de China.", "Contracts with Vietnam, Australia and Japan to avoid dependence on China.")
idea_def("mdr_twn_ree_stockpile", "generic_oil", {"industry_chip_consumption_modifier": -0.04, "stability_factor": 0.01},
         "Reserva de minerales críticos", "Critical-Mineral Stockpile", "Meses de tierras raras, galio y germanio en depósitos.", "Months of rare earths, gallium and germanium in stores.")
idea_def("mdr_twn_talent_gap", "generic_research", {"research_speed_factor": -0.02, "production_speed_microchip_plant_factor": -0.02},
         "Escasez de ingenieros", "Engineer Shortage", "Las fábricas nuevas no encuentran ingenieros suficientes.", "New fabs cannot find enough engineers.")
idea_def("mdr_twn_water_stress", "generic_environment", {"production_speed_microchip_plant_factor": -0.02, "stability_factor": -0.01},
         "Estrés hídrico", "Water Stress", "En 2021 la peor sequía en 56 años obliga a recortar el agua de agricultores para las fábricas.", "In 2021 the worst drought in 56 years forces water cuts to farmers for the fabs.")
idea_def("mdr_twn_itri", "research_bonus", {"research_speed_factor": 0.03, "political_power_gain": 0.01},
         "Instituto ITRI", "ITRI Institute", "El laboratorio del Estado que dio a luz a UMC y TSMC.", "The state lab that spawned UMC and TSMC.")
idea_def("mdr_twn_export_controls", "generic_diplomatic_pressure", {"trade_opinion_factor": 0.03, "political_power_gain": 0.02, "consumer_goods_factor": -0.01},
         "Cumplimiento de controles", "Export-Control Compliance", "Taiwán sigue los controles de Washington sobre Huawei y SMIC.", "Taiwan follows Washington's controls on Huawei and SMIC.")

f("C1", [], 5, "TAI_tsmc", [IND, RES], [idea("mdr_twn_hsinchu"), build(HSZ, "microchip_plant"), tech("CAT_microchips", 0.15)],
  "El Parque Científico de Hsinchu", "Hsinchu Science Park",
  "Fundado en 1980, en 2000 ya concentra el 10% de la producción industrial del país.",
  "Founded in 1980, by 2000 it already holds 10% of the country's industrial output.", ai=40)
f("C2", [["C1"]], 10, "TAI_umc", [IND, RES], [idea("mdr_twn_foundry_model"), tech("CAT_microchips", 0.15)],
  "El modelo de fundición", "The Foundry Model",
  "TSMC (1987) y UMC fabrican para otras empresas: nace una nueva industria.", "TSMC (1987) and UMC build for other firms: a new industry is born.", ai=35)
f("C3", [["C1"]], 10, "focus_chips", [IND], [idea("mdr_twn_itri"), tech("CAT_industry", 0.15)],
  "El Instituto ITRI", "The ITRI Institute",
  "El laboratorio estatal de 1973 sigue dando personal y patentes a las empresas privadas.", "The 1973 state lab still lends staff and patents to private firms.", ai=30)
f("C4", [["C2"]], 10, "microschip_production", [IND], [build(TXG, "microchip_plant"), build(TNN, "microchip_plant")],
  "Parques de Taichung y Tainan", "The Taichung and Tainan Parks",
  "Los parques centrales y del sur se inauguran en 2002 y 2003 para sacar los chips de Hsinchu.",
  "The central and southern parks open in 2002 and 2003 to take chips beyond Hsinchu.", avail="date > 2002.6.1", ai=30)
f("C5", [["C2"]], 10, "TAI_videocards", [IND, RES], [tech("CAT_microchips", 0.15), money(0.05)],
  "Obleas de 300 mm", "300 mm Wafers",
  "Desde 2002 las fábricas nuevas usan obleas grandes: más chips por oblea, menos costo por chip.",
  "From 2002 new fabs use big wafers: more chips per wafer, lower cost per chip.", avail="date > 2002.1.1", ai=28)
f("C6", [["C1"]], 10, "TAI_asus", [IND], [idea("mdr_twn_odm_empire"), money(0.05)],
  "Acer, Asus y los portátiles", "Acer, Asus and Laptops",
  "A mediados de los 2000, Taiwán produce más de 80% de los portátiles del mundo.", "In the mid-2000s Taiwan makes over 80% of the world's laptops.", avail="date > 2003.1.1", ai=28)
f("C7", [["C6"]], 10, "TAI_auo", [IND], [idea("mdr_twn_panels"), tech("CAT_industry", 0.15)],
  "Pantallas LCD", "LCD Panels",
  "AUO y Chimei invierten miles de millones en fábricas de pantallas de generación 6 a 8.", "AUO and Chimei invest billions in generation 6 to 8 panel fabs.", avail="date > 2002.1.1", ai=25)
f("C8", [["C6"]], 10, "TAI_htc", [IND, RES], [tech("CAT_information_technology", 0.15), pp(11)],
  "HTC y los teléfonos", "HTC and Smartphones",
  "En 2008 sale el primer teléfono Android de la historia, el HTC Dream.", "In 2008 the first Android phone in history, the HTC Dream, is released.", avail="date > 2008.1.1", ai=22)
f("C9", [["C5"]], 10, "TAI_yageo", [IND, RES], [idea("mdr_twn_advanced_nodes"), tech("CAT_microchips", 0.15)],
  "De 28 a 16 nanómetros", "From 28 to 16 Nanometres",
  "TSMC produce en masa a 28 nm en 2011 y a 16 nm en 2015, con ventaja sobre sus rivales.",
  "TSMC mass-produces at 28 nm in 2011 and 16 nm in 2015, ahead of its rivals.", avail="date > 2011.1.1", ai=28)
f("C10", [["C9"]], 10, "TAI_zyxel", [IND, RES], [tech("CAT_microchips", 0.15), money(0.05)],
  "7 nanómetros", "7 Nanometres",
  "En 2018 TSMC fabrica los chips de teléfonos y servidores de Apple, AMD y Nvidia.", "In 2018 TSMC builds the phone and server chips of Apple, AMD and Nvidia.", avail="date > 2018.1.1", ai=28)
f("C11", [["C10"]], 10, "TAI_dlink", [IND, RES], [tech("CAT_microchips", 0.15), tech("CAT_artificial_intelligence", 0.15)],
  "5 y 3 nanómetros", "5 and 3 Nanometres",
  "Los nodos de 2020 y 2022 hacen de Taiwán el único productor de chips de vanguardia a gran escala.", "The 2020 and 2022 nodes make Taiwan the only large-scale maker of leading-edge chips.", avail="date > 2020.1.1", ai=28)
f("C12", [["C4"]], 10, "buy_microchips_taiwan", [IND, ECO], [tech("CAT_microchips", 0.15), money(0.07)],
  "Empaquetado avanzado", "Advanced Packaging",
  "ASE y TSMC dominan el empaquetado: la fase final que une varios chips en uno.", "ASE and TSMC dominate packaging: the final step that joins several chips into one.", avail="date > 2012.1.1", ai=22)
f("C13", [["C11"]], 10, "USA_CHI_research_treaty", [DIP, IND], [pop("USA", 25), money(-0.11), build(TXG, "microchip_plant")],
  "TSMC en Arizona", "TSMC in Arizona",
  "En mayo de 2020 TSMC anuncia una fábrica de 12.000 millones en Arizona, que luego crece a 65.000.", "In May 2020 TSMC announces a 12-billion fab in Arizona, later grown to 65 billion.", avail="date > 2020.5.1", ai=25)
f("C14", [["C11"]], 10, "JAP_game_tech", [DIP, IND], [pop("JAP", 25), money(-0.05)],
  "TSMC en Kumamoto", "TSMC in Kumamoto",
  "Una fábrica en Japón abre en 2024 con Sony y Denso como socios.", "A fab in Japan opens in 2024 with Sony and Denso as partners.", avail="date > 2021.10.1", ai=22)
f("C15", [["C13"], ["C14"]], 10, "EU_policies", [DIP, IND], [pop("USA", 15), money(-0.05)],
  "Fábricas en el extranjero", "Fabs Abroad",
  "Dresde y más fábricas en el exterior reparten el riesgo, pero preocupan a Taipéi: ¿se va el escudo?", "Dresden and more fabs abroad spread the risk, but worry Taipei: is the shield leaving?", avail="date > 2023.8.1", ai=18)
f("C16", [["C11"]], 10, "TAI_tires", [DIP, STA], [idea("mdr_twn_silicon_shield"), stab(0.02)],
  "El escudo de silicio", "The Silicon Shield",
  "Sin Taiwán no hay teléfonos, servidores ni misiles guiados: una razón más para que nadie ataque.", "Without Taiwan there are no phones, servers or guided missiles: one more reason for nobody to attack.", ai=25)
f("C17", [["C2"]], 10, "focus_generic_mineral_prospecting", [IND, RSC], [idea("mdr_twn_ree_supply"), "add_resource = { type = rare_earths amount = 3 state = 1155 }"],
  "Tierras raras importadas", "Imported Rare Earths",
  "Contratos con Vietnam, Australia (Lynas) y Japón para no depender solo de China.", "Contracts with Vietnam, Australia (Lynas) and Japan to avoid relying on China alone.", ai=30)
f("C18", [["C17"]], 10, "Generic_Underground_Factories", [IND, RSC, ENV], [build(HSZ, "mdr_recycling_plant"), "add_resource = { type = rare_earths amount = 2 state = 1155 }"],
  "Reciclaje de tierras raras", "Rare-Earth Recycling",
  "Se recuperan metales de los desechos electrónicos de las fábricas, que bajan la demanda de minas.", "Metals are recovered from the fabs' electronic waste, easing demand for mines.", ai=28)
f("C19", [["C17"]], 10, "Generic_Support_Equipment", [IND, RSC], [idea("mdr_twn_ree_stockpile"), money(-0.05)],
  "Reserva de minerales críticos", "Critical-Mineral Stockpile",
  "Depósitos con meses de galio, germanio y tierras raras, por si Pekín cierra sus ventas.", "Stores with months of gallium, germanium and rare earths in case Beijing shuts its sales.", avail="date > 2010.9.1", ai=25)
f("C20", [["C18"], ["C19"]], 10, "focus_generic_industrial_experts", [IND, RSC], ["add_resource = { type = rare_earths amount = 3 state = 1156 }", tech("CAT_industry", 0.15)],
  "Independencia de materiales", "Materials Independence",
  "Proveedores propios de productos químicos y gases para los chips, y menos importaciones críticas.", "Home suppliers of chemicals and gases for chips, and fewer critical imports.", ai=22)
f("C21", [["C11"]], 10, "focus_generic_national_security", [POL, IND], [idea("mdr_twn_chips_act"), growth()],
  "La Ley de Chips", "The Chips Act",
  "Un crédito fiscal de 25% a la I+D y al equipo, aprobado en 2023.", "A 25% tax credit on R&D and equipment, passed in 2023.", avail="date > 2023.1.1", ai=25)
f("C22", [["C2"]], 10, "construct_factory", [IND, ENV], [tidea("mdr_twn_water_stress", 730), pp(-11)],
  "La sequía de 2021", "The 2021 Drought",
  "Los embalses de Hsinchu y Taichung caen a 5%: agua cortada a arroceros para salvar las fábricas.", "The Hsinchu and Taichung reservoirs fall to 5%: farmers' water cut to save the fabs.", avail="date > 2021.3.1", ai=22)
f("C23", [["C22"]], 10, "economic_water_supply", [IND, ENV], [build(HSZ, "mdr_desalination_plant"), stab(0.02)],
  "Desalar y reciclar", "Desalinate and Recycle",
  "Plantas de agua reciclada y de desalación para las fábricas y la agricultura.", "Recycled-water and desalination plants for the fabs and farming.", ai=25)
f("C24", [["C2"]], 10, "generic_university", [RES, STA], [idea("mdr_twn_talent_gap"), tech("CAT_microchips", 0.15)],
  "Escasez de talento", "The Talent Shortage",
  "Cada fábrica nueva necesita miles de ingenieros más de los que gradúan las universidades.", "Every new fab needs thousands of engineers more than universities graduate.", avail="date > 2015.1.1", ai=22)
f("C25", [["C24"]], 10, "free_higher_education", [RES, STA], [rmidea("mdr_twn_talent_gap"), tech("CAT_information_technology", 0.15)],
  "Escuelas de chips", "Chip Schools",
  "Un acuerdo con universidades para formar miles de ingenieros de semiconductores al año.", "A deal with universities to train thousands of semiconductor engineers a year.", ai=25)
f("C26", [["C11"]], 10, "focus_generic_national_security", [INT, RES], [flag("mdr_twn_poaching_ban"), pp(17), stab(0.02)],
  "Protección contra el espionaje industrial", "Protection Against Industrial Espionage",
  "Desde 2022 se castiga el robo de tecnología y el reclutamiento ilegal de ingenieros por China.", "From 2022, theft of technology and illegal poaching of engineers by China are punished.", avail="date > 2022.1.1", ai=25)
f("C27", [["C11"]], 10, "Generic_Spy_Sabotage", [DIP, IND], [idea("mdr_twn_export_controls"), pop("USA", 25)],
  "Controles de exportación", "Export Controls",
  "En septiembre de 2020 TSMC deja de vender chips a Huawei, y en 2022 a SMIC.", "In September 2020 TSMC stops selling chips to Huawei, and in 2022 to SMIC.", avail="date > 2020.9.1", ai=25)
f("C28", [["C21"], ["C26"]], 10, "cyber_police", [INT, RES], [tech("CAT_internet", 0.15), flag("mdr_twn_cable_security")],
  "Cables submarinos", "Undersea Cables",
  "En febrero de 2023 dos cables a Matsu son cortados por barcos chinos: la red se vuelve asunto militar.", "In February 2023 two cables to Matsu are cut by Chinese ships: the network becomes a military matter.", avail="date > 2023.2.1", ai=22)
f("C29", [["C11"]], 10, "focus_generic_education", [RES], [tech("CAT_artificial_intelligence", 0.15), growth()],
  "Plan de inteligencia artificial", "AI Action Plan",
  "En 2018, el gobierno financia laboratorios de IA y chips para servidores, en un país que ya fabrica los servidores.", "In 2018 the government funds AI labs and server chips, in a country that already makes the servers.", avail="date > 2018.1.1", ai=22)
f("C30", [["C6"]], 10, "electric_car", [IND, ECO], [tech("CAT_industry", 0.15), money(0.05)],
  "Foxconn y los vehículos eléctricos", "Foxconn and Electric Vehicles",
  "El proyecto MIH de 2020 ofrece plataformas abiertas para marcas de autos eléctricos.", "The 2020 MIH project offers open platforms for electric-car brands.", avail="date > 2020.10.1", ai=20)
f("C31", [["C6"]], 10, "TAI_trifle", [IND], [tech("CAT_robotics", 0.15), money(0.05)],
  "Máquinas herramienta y robots", "Machine Tools and Robots",
  "Taichung es una de las mayores zonas de máquinas herramienta, y se vuelca a la automatización.", "Taichung is one of the biggest machine-tool zones, turning to automation.", avail="date > 2005.1.1", ai=22)
f("C32", [["C3"]], 10, "medicine2", [RES, STA], [tech("CAT_genetics", 0.15), stab(0.01)],
  "Biotecnología y vacunas", "Biotech and Vaccines",
  "Medigen y otras firmas desarrollan vacunas y tratamientos con investigación local.", "Medigen and other firms develop vaccines and treatments from local research.", avail="date > 2020.1.1", ai=20)
f("C33", [["C3"]], 10, "JAP_sattelite", [RES], [tech("CAT_satellites", 0.15), pp(11)],
  "Programa espacial de Formosat", "The Formosat Space Programme",
  "Formosat-2 (2004), Formosat-5 (2017) y Formosat-7 (2019) observan el clima y la Tierra desde órbita.", "Formosat-2 (2004), Formosat-5 (2017) and Formosat-7 (2019) watch the weather and Earth from orbit.", avail="date > 2004.5.1", ai=22)
f("C34", [["C15", "C16"]], 10, "Generic_Corporatism", [IND, DIP], [pop("USA", 25), pop("JAP", 25), growth()],
  "Cadena de suministro de confianza", "Trusted Supply Chain",
  "Washington, Tokio y Taipéi acuerdan priorizar entregas a los aliados democráticos.", "Washington, Tokyo and Taipei agree to prioritise deliveries to democratic allies.", ai=22)
f("C35", [["C20"], ["C34"]], 10, "focus_generic_industrial_experts", [IND, RES], [growth(), idea("mdr_twn_silicon_shield")],
  "La isla de silicio", "Silicon Island",
  "Chips, paneles, ordenadores y robots: el 15% del PIB sale de la electrónica.", "Chips, panels, computers and robots: 15% of GDP comes from electronics.")

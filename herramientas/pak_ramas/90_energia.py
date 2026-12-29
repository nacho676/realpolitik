# Branch E: energy, water and agriculture (the Indus, the dams, the grid, the harvest).

event(17, "GFX_generic_factory", "El apagón de 2012", "The 2012 Blackout",
      "Entre 2008 y 2015 Pakistán sufre cortes de luz de 12 a 18 horas por día en verano; el 'circular debt' de las distribuidoras llega a más de 400.000 millones de rupias. Las fábricas de Faisalabad cierran y hay disturbios en Lahore.",
      "Between 2008 and 2015 Pakistan suffers 12 to 18 hours of daily power cuts in summer; the distributors' circular debt tops 400 billion rupees. Faisalabad's mills close and riots hit Lahore.",
      [dict(es="Pagar la deuda circular con un préstamo.", en="Clear the circular debt with a loan.", eff=["add_stability = 0.02", "add_political_power = -9", "set_temp_variable = { treasury_change = -0.16 }\n\t\tmodify_treasury_effect = yes"], ai=6),
       dict(es="Racionar y subir las tarifas.", en="Ration and raise tariffs.", eff=["add_stability = -0.04", "add_political_power = 9", "set_temp_variable = { treasury_change = 0.08 }\n\t\tmodify_treasury_effect = yes"], ai=4)])
event(18, "GFX_report_event_Sicily_Farms", "La plaga de langostas", "The Locust Plague",
      "Entre 2019 y 2020 enjambres de langosta del desierto devoran algodón, trigo y maíz en Punjab, Sindh y Baluchistán; el gobierno declara emergencia nacional en enero de 2020.",
      "Between 2019 and 2020 desert locust swarms devour cotton, wheat and maize in Punjab, Sindh and Balochistan; the government declares a national emergency in January 2020.",
      [dict(es="Fumigar con avionetas y drones.", en="Spray with light planes and drones.", eff=["add_stability = 0.01", "add_political_power = -7", "set_temp_variable = { treasury_change = -0.07 }\n\t\tmodify_treasury_effect = yes"], ai=7),
       dict(es="Dejar el control a las provincias.", en="Leave control to the provinces.", eff=["add_stability = -0.02"], ai=3)])
event(19, "GFX_report_event_Infrastructure_1", "Indo en suspensión", "Indus in Abeyance",
      "El 23 de abril de 2025 India declara en suspensión el Tratado de las Aguas del Indo de 1960 tras el atentado de Pahalgam. Islamabad responde que un desvío del agua será 'un acto de guerra'.",
      "On 23 April 2025 India declares the 1960 Indus Waters Treaty in abeyance after the Pahalgam attack. Islamabad says any diversion of water would be 'an act of war'.",
      [dict(es="Llevar el caso a la Corte de Arbitraje.", en="Take the case to the Court of Arbitration.", eff=["add_stability = 0.01", "add_political_power = -9"], ai=6),
       dict(es="Amenazar con represalias.", en="Threaten retaliation.", eff=["add_war_support = 0.05", "add_stability = -0.02", "add_political_power = 11"], ai=(2, ["factor = 0 mdr_ai_hist_war_blocked = yes"]))])

f("E1", [], "water_dam", [ECO, RSC], [idea("mdr_pak_water_dependence"), pp(11)],
  "El río que alimenta al país", "The River That Feeds the Country",
  "Más de 90% del agua de riego viene del sistema del Indo: 16 millones de hectáreas con 60.000 km de canales. El caudal per cápita cayó de 5.260 m3 en 1951 a unos 1.000 m3 hoy.",
  "Over 90% of irrigation water comes from the Indus system: 16 million hectares with 60,000 km of canals. Per-capita flow fell from 5,260 m3 in 1951 to about 1,000 m3 today.",
  ai=36, cost=5)
f("E2", [["E1"]], "Generic_Public_Works", [ECO], [idea("mdr_pak_wapda"), pp(7)],
  "WAPDA y las represas", "WAPDA and the Dams",
  "La Autoridad de Agua y Energía maneja Tarbela (3.478 MW), Mangla (1.000 MW) y Ghazi Barotha (1.450 MW, 2004): 6.000 MW de agua y 30% de la electricidad.",
  "The Water and Power Development Authority runs Tarbela (3,478 MW), Mangla (1,000 MW) and Ghazi Barotha (1,450 MW, 2004): 6,000 MW of hydro and 30% of electricity.", ai=22)
f("E3", [["E2"]], "focus_focus_generic_build_dam", [ECO, RSC], [build(KPK, "industrial_complex"), build(AJK, "industrial_complex"), money(0.04)],
  "Neelum-Jhelum y Tarbela IV", "Neelum-Jhelum and Tarbela IV",
  "Neelum-Jhelum (969 MW, en servicio desde 2018 tras un túnel de 15 km) y las extensiones de Tarbela 4 y 5 (1.410 y 1.530 MW) suman capacidad antes de los grandes embalses.",
  "Neelum-Jhelum (969 MW, running since 2018 through a 15 km tunnel) and the Tarbela 4 and 5 extensions (1,410 and 1,530 MW) add capacity before the big reservoirs.",
  avail="date > 2013.1.1", ai=14)
f("E4", [["E3"]], "hydroelectric2" if False else "hydroelectric", [ECO, RSC], [fx("mdr_pak_diamer_bhasha"), build(GB, "industrial_complex"), money(-0.09)],
  "Diamer-Bhasha: la represa del siglo", "Diamer-Bhasha: the Dam of the Century",
  "La obra en Gilgit-Baltistán (4.500 MW, 8 millones de acre-pies) arranca en 2020 tras los fondos que juntó la Corte Suprema en 2018 con una colecta nacional; India protesta porque el sitio está en Cachemira.",
  "The Gilgit-Baltistan project (4,500 MW, 8 million acre-feet) starts in 2020 after the Supreme Court's 2018 national fund drive; India protests because the site lies in Kashmir.",
  avail="date > 2020.1.1", ai=14)
f("E5", [["E3"]], "Generic_Public_Works", [ECO], [build(KPK, "industrial_complex"), money(0.04)],
  "Dasu y Mohmand", "Dasu and Mohmand",
  "Dasu (4.320 MW) con el Banco Mundial y Mohmand (800 MW, 2019) en KPK reducen la dependencia del petróleo importado; Dasu sufrió un atentado en 2021 que mató a trabajadores chinos.",
  "Dasu (4,320 MW) with the World Bank and Mohmand (800 MW, 2019) in KPK cut dependence on imported oil; Dasu suffered a 2021 attack that killed Chinese workers.",
  avail="date > 2017.1.1", ai=12)
f("E6", [["E1"]], "Generic_Hammer_Star" if False else "Generic_Underground_Factories" if False else "Generic_Redraw_Borders", [POL, STA], [idea("mdr_pak_kalabagh"), pp(-7), stab(-0.02)],
  "El debate de Kalabagh", "The Kalabagh Debate",
  "Una represa de 3.600 MW en el Indo, en Punjab, que Sindh, KPK y Baluchistán rechazan por temor a quedarse sin agua; en 2008 Musharraf y Zardari dejan el proyecto archivado.",
  "A 3,600 MW dam on the Indus, in Punjab, that Sindh, KPK and Balochistan reject for fear of going short on water; in 2008 Musharraf and Zardari leave the project shelved.",
  mutex=("E7",), ai=aim(4, (0, "mdr_ai_hist_war_blocked = yes")))
f("E7", [["E1"]], "Generic_Refit_Tanks" if False else "Dutch_Watermanagement", [ECO, ENV], [idea("mdr_pak_water_efficiency"), money(-0.05), stab(0.02)],
  "Riego eficiente en lugar de más represas", "Efficient Irrigation Instead of More Dams",
  "Revestir canales, aforar el agua y pasar a riego por goteo ahorra tanto como un embalse: la política nacional del agua de 2018 apunta a ello.",
  "Lining canals, metering water and moving to drip irrigation saves as much as a reservoir: the 2018 National Water Policy aims at it.",
  mutex=("E6",), ai=20)

# ---- power ----
f("E10", [["E2"]], "nuclear_energy", [ECO], [idea("mdr_pak_circular_debt"), pp(-9)],
  "El apagón y la deuda circular", "The Blackout and Circular Debt",
  "La escasez de 5.000 MW y la deuda circular, que los distribuidores arrastran desde 2006, producen los peores cortes de 2007 a 2015.",
  "A shortfall of 5,000 MW and the circular debt the distributors have carried since 2006 produce the worst cuts of 2007-2015.",
  avail="date > 2007.5.1", ai=18)
f("E11", [["E10"]], "Generic_Loadsamoney", [ECO], [ev("mdr_pak.17"), money(-0.06)],
  "Alivio a la deuda circular", "Circular Debt Relief",
  "En 2013 el gobierno de Nawaz Sharif paga 480.000 millones de rupias de un golpe a los productores independientes de energía.",
  "In 2013 Nawaz Sharif's government pays 480 billion rupees in one go to the independent power producers.",
  avail="date > 2013.6.28", ai=14)
f("E12", [["E10"]], "Coal_Power_Plant", [ECO, RSC], [build(SIND, "industrial_complex"), build(SPUN, "industrial_complex")],
  "Thar y el carbón", "Thar and the Coal",
  "El lignito del desierto de Thar (175.000 millones de toneladas, la sexta reserva del mundo) alimenta las centrales de Engro (660 MW, 2019) y Port Qasim (1.320 MW).",
  "Thar desert lignite (175 billion tonnes, the sixth-largest reserve in the world) feeds Engro's plant (660 MW, 2019) and Port Qasim (1,320 MW).",
  avail="date > 2016.1.1", ai=16)
f("E13", [["E10"]], "Generic_Maritime", [ECO, FOR], [fx("mdr_pak_lng"), money(-0.04)],
  "Gas natural licuado de Qatar", "Qatar's Liquefied Natural Gas",
  "El terminal Engro Elengy de Port Qasim recibe en 2015 su primer cargamento y en 2016 firma un contrato de 15 años con Qatar por 3,75 millones de toneladas al año.",
  "Engro Elengy's Port Qasim terminal receives its first cargo in 2015 and in 2016 signs a 15-year contract with Qatar for 3.75 million tonnes a year.",
  avail="date > 2015.3.1", ai=14)
f("E14", [["E10"]], "generic_solar" if False else "solar_bill", [ECO, ENV], [idea("mdr_pak_solar_rush"), build(CPUN, "industrial_complex"), money(0.03)],
  "El boom solar de 2023", "The 2023 Solar Boom",
  "El Parque Solar Quaid-e-Azam (100 MW, 2015) fue un comienzo; en 2024 Pakistán importa 17 GW de paneles, casi tres cuartos de la demanda pico, y los hogares escapan de la red.",
  "The Quaid-e-Azam Solar Park (100 MW, 2015) was a start; in 2024 Pakistan imports 17 GW of panels, nearly three-quarters of peak demand, and households leave the grid.",
  avail="date > 2015.5.1", ai=18)
f("E15", [["E14"]], "Generic_Public_Works", [ECO, POL], [idea("mdr_pak_net_metering"), stab(0.01)],
  "Medición neta y la reforma de 2025", "Net Metering and the 2025 Reform",
  "La medición neta de 2015 paga la energía solar a precio de red; en 2025 el gobierno recorta la tarifa de recompra para frenar la fuga de la red.",
  "The 2015 net-metering rule pays solar at grid price; in 2025 the government cuts the buy-back rate to stop the exodus from the grid.",
  avail="date > 2025.3.1", ai=10)
f("E16", [["E10"]], "Generic_Railroads" if False else "water_dam" if False else "Hydro_sheep" if False else "Eu_nuclear_power", [ECO], [build(CPUN, "industrial_complex"), money(0.05)],
  "Centrales de la CPEC: 8.000 MW", "CPEC Power Plants: 8,000 MW",
  "Sahiwal y Hub (1.320 MW cada una), Port Qasim, Thar y Quaid-e-Azam suman unos 8.000 MW entre 2017 y 2021; Pakistán queda con exceso de capacidad y deuda por pago a los chinos.",
  "Sahiwal and Hub (1,320 MW each), Port Qasim, Thar and Quaid-e-Azam add about 8,000 MW between 2017 and 2021; Pakistan ends up with excess capacity and capacity payments owed to the Chinese.",
  avail="date > 2017.1.1", ai=14)
f("E17", [["E10"]], "Focus_BEL_dam_the_consequences" if False else "Generic_Public_Works", [ECO], [fx("mdr_pak_ipi"), pp(-7)],
  "El gasoducto Irán-Pakistán", "The Iran-Pakistan Pipeline",
  "El acuerdo de 2009 y la obra iraní de 900 km acaban frente a la presión de EE. UU. y las sanciones; Pakistán debe a Irán una multa de 18.000 millones de dólares desde 2024.",
  "The 2009 agreement and Iran's 900 km section stall under US pressure and sanctions; Pakistan faces an 18 billion dollar penalty claim from Iran since 2024.",
  avail="date > 2009.3.1", ai=aim(8, (0, "mdr_ai_hist_war_blocked = yes")))
f("E18A", [["E12", "E16"]], "Coal_Power_Plant", [ECO, RSC], [idea("mdr_pak_coal_led"), build(SIND, "industrial_complex"), money(0.06), stab(-0.01)],
  "Una matriz de carbón y gas", "A Coal and Gas Grid",
  "Más carbón de Thar y más ciclo combinado sostienen la demanda base con costos locales, pero retrasan la meta de 60% de renovables.",
  "More Thar coal and combined cycle keep base demand at local cost, but delay the 60% renewables goal.",
  mutex=("E18B",), ai=14)
f("E18B", [["E14"]], "generic_solar" if False else "sov_nord_wind", [ECO, ENV], [idea("mdr_pak_renewable_grid"), build(SIND, "infrastructure"), stab(0.02), money(-0.05)],
  "El plan de 60% renovable en 2030", "The 60% Renewable Plan for 2030",
  "La política de energía renovable de 2019 apunta a 20% de energía limpia en 2025 y 30% en 2030; las turbinas del corredor de Jhimpir y Gharo suman ya 1.200 MW.",
  "The 2019 renewable policy targets 20% clean energy by 2025 and 30% by 2030; turbines in the Jhimpir and Gharo corridor already add 1,200 MW.",
  mutex=("E18A",), avail="date > 2019.1.1", ai=12)
f("E19", [["E18A", "E18B"]], "Generic_Support_Equipment", [ECO, POL], [fx("mdr_pak_grid_reform"), stab(0.02), pp(11)],
  "Reforma del sector eléctrico", "Power Sector Reform",
  "Las distribuidoras (DISCO) pierden hasta 17% de la energía por robos y fallos; el FMI exige tarifas reales, y K-Electric es la única empresa privada desde 2005.",
  "The distributors (DISCOs) lose up to 17% of energy to theft and faults; the IMF requires cost-reflective tariffs, and K-Electric has been private since 2005.",
  avail="date > 2019.1.1", ai=14)

# ---- oil and gas ----
f("E20", [["E1"]], "Generic_Maritime" if False else "Generic_Public_Works" if False else "Generic_Hammer_Star", [ECO, RSC], [idea("mdr_pak_sui_depletion"), pp(7)],
  "Sui y el gas que se agota", "Sui and the Fading Gas",
  "El campo de Sui, en Dera Bugti, entrega gas desde 1955; en 2000 cubre aún una gran parte de los 3.000 millones de pies cúbicos diarios, pero las reservas bajan 8% al año.",
  "The Sui field in Dera Bugti has delivered gas since 1955; in 2000 it still covers a big part of the 3 billion cubic feet a day, but reserves fall 8% a year.", ai=22)
f("E21", [["E20"]], "Generic_Hammer_Star" if False else "Generic_Veggies" if False else "Generic_Public_Works" if False else "Generic_Veggies", [ECO], [fx("mdr_pak_cng"), stab(0.01)],
  "Del petróleo al CNG", "From Petrol to CNG",
  "Entre 2000 y 2012 la cantidad de automóviles a GNC pasa de menos de 100.000 a más de 3 millones, el mayor parque de este tipo después de Irán; el gas de uso doméstico se pierde en invierno.",
  "Between 2000 and 2012 CNG vehicles grow from under 100,000 to over 3 million, the biggest fleet after Iran; household gas runs short in winter.",
  avail="date > 2005.1.1", ai=12)
f("E22", [["E20"]], "Hydro_sheep" if False else "Generic_Hammer_Star" if False else "Generic_Underground_Factories" if False else "Generic_Public_Works" if False else "focus_generic_steel_mill", [ECO, RSC], [build(BAL, "industrial_complex"), build(SIND, "industrial_complex")],
  "Exploración: Tal y la plataforma", "Exploration: Tal and the Offshore Blocks",
  "Pakistan Petroleum, OGDCL y MOL de Hungría exploran el bloque de Tal y los de aguas profundas en 2025; Karachi y el Indo concentran los hallazgos.",
  "Pakistan Petroleum, OGDCL and Hungary's MOL explore the Tal block and the 2025 deepwater blocks; Karachi and the Indus hold the finds.",
  avail="date > 2012.1.1", ai=12)
f("E23", [["E20"]], "focus_generic_oil" if False else "Generic_Hammer_Star" if False else "Generic_Military_Equipment" if False else "Generic_Underground_Factories", [ECO, IND], [build(SIND, "industrial_complex"), money(0.04)],
  "Refinación: PARCO y Cnergyico", "Refining: PARCO and Cnergyico",
  "Las refinerías de Attock, PARCO y Cnergyico procesan unos 400.000 barriles diarios con tecnología vieja; el plan de 2021 busca elevar el estándar a Euro-5.",
  "The Attock, PARCO and Cnergyico refineries process about 400,000 barrels a day with old technology; the 2021 plan seeks Euro-5 standards.",
  avail="date > 2011.1.1", ai=12)

# ---- agriculture ----
f("E30", [["E1"]], "Wheat_Industry", [ECO], [idea("mdr_pak_agri_base"), pp(7)],
  "El campo: 22% del PIB", "The Farm: 22% of GDP",
  "La agricultura da 22% del PIB y emplea a 37% de la población; el trigo (25 millones de toneladas), el algodón y el arroz basmati sostienen la balanza.",
  "Agriculture gives 22% of GDP and employs 37% of the labour force; wheat (25 million tonnes), cotton and basmati rice hold up the balance of payments.", ai=26)
f("E31", [["E30"]], "focus_generic_agricultural_subsidies", [ECO, POL], [fx("mdr_pak_wheat_support"), money(-0.04), stab(0.02)],
  "El precio de sustentación del trigo", "The Wheat Support Price",
  "Desde 2000 el Estado compra trigo a precio fijo; las compras de PASSCO y las provincias sostienen a campesinos, pero en 2023 el ajuste del FMI lo reduce y provoca protestas.",
  "Since 2000 the state buys wheat at a fixed price; PASSCO and provincial purchases back farmers, though the 2023 IMF adjustment trims it and sparks protests.",
  avail="date > 2000.6.1", ai=16)
f("E32", [["E30"]], "mechanized_agriculture", [ECO], [fx("mdr_pak_cropland_boost"), money(0.03)],
  "Mecanización y semillas", "Mechanisation and Seeds",
  "Los tractores de Millat y Al-Ghazi y las semillas híbridas elevan el trigo de 2 a 3 toneladas por hectárea desde 2000, aún lejos de 6 toneladas de Egipto.",
  "Millat and Al-Ghazi tractors and hybrid seeds raise wheat from 2 to 3 tonnes per hectare since 2000, still far from Egypt's 6 tonnes.",
  avail="date > 2004.1.1", ai=16)
f("E33", [["E30"]], "Generic_Cotton_Farming", [ECO], [tb("mdr_pak_bt_cotton", "genetics", 0.5, 1), money(0.04)],
  "Algodón Bt y el virus de la hoja", "Bt Cotton and the Leaf Curl Virus",
  "El algodón de Punjab y Sindh (10 millones de pacas en 2012) cae a 5 millones en 2022 por el virus del enrollamiento y la mosca blanca; las semillas Bt de Monsanto se usan sin aprobación formal desde 2010.",
  "Punjab and Sindh cotton (10 million bales in 2012) falls to 5 million in 2022 from the leaf-curl virus and whitefly; Monsanto Bt seeds are used without formal approval since 2010.",
  avail="date > 2010.1.1", ai=12)
f("E34", [["E30"]], "Generic_Veggies" if False else "Generic_Tea_Farming", [ECO, FOR], [money(0.05), pp(7)],
  "Arroz basmati y mangos", "Basmati Rice and Mangoes",
  "Pakistán exporta unos 4 millones de toneladas de arroz (la mitad basmati) y 130.000 toneladas de mangos, casi todos a Golfo, Europa y China.",
  "Pakistan exports some 4 million tonnes of rice (half basmati) and 130,000 tonnes of mangoes, mostly to the Gulf, Europe and China.", ai=14)
f("E35", [["E32"]], "Generic_Digital_Agriculture", [ECO, RES], [tb("mdr_pak_agtech", "information_technology", 0.5, 1), money(0.03)],
  "Agricultura de precisión", "Precision Agriculture",
  "Drones, humedad de suelo por satélite y semillas resistentes al calor entran en Punjab desde 2019; la meta es sembrar el trigo con 20% menos de agua.",
  "Drones, satellite soil moisture and heat-resistant seeds enter Punjab from 2019; the goal is to grow wheat with 20% less water.",
  avail="date > 2019.1.1", ai=12)
f("E36", [["E30"]], "Generic_Public_Works" if False else "Generic_Hedonism" if False else "Generic_Transport_Aircraft" if False else "frente_agricultura", [ECO, POL], [ev("mdr_pak.18"), stab(-0.01)],
  "Langostas y emergencia nacional", "Locusts and National Emergency",
  "Pakistán, Irán y la India enfrentan la peor plaga de langosta en 30 años; el país declara emergencia el 1 de febrero de 2020.",
  "Pakistan, Iran and India face the worst locust plague in 30 years; the country declares an emergency on 1 February 2020.",
  avail="date > 2020.2.1", ai=12)
f("E37A", [["E31"]], "Generic_Corporatism", [ECO, POL], [idea("mdr_pak_corporate_farming"), fx("mdr_pak_cropland_boost"), money(0.06), stab(-0.01)],
  "Iniciativa Pakistán Verde", "Green Pakistan Initiative",
  "En 2023 el Estado entrega unas 1.000.000 de hectáreas de tierra pública a granjas corporativas con capital del ejército y del Golfo, con la promesa de duplicar el trigo.",
  "In 2023 the state hands about 1,000,000 hectares of public land to corporate farms with army and Gulf capital, promising to double wheat output.",
  mutex=("E37B",), avail="date > 2023.1.1", ai=12)
f("E37B", [["E31"]], "Generic_Working_Class_Family" if False else "Farm_national_movement", [ECO, POL], [idea("mdr_pak_land_reform"), stab(0.01), money(-0.04), pp(-7)],
  "Reforma agraria", "Land Reform",
  "Los techos de 1959 (500 acres), de 1972 (150 acres de riego) y 1977 (100) nunca se cumplieron: 5% de los terratenientes tiene 64% de la tierra.",
  "The 1959 (500 acres), 1972 (150 irrigated acres) and 1977 (100) ceilings were never met: 5% of landowners hold 64% of the land.",
  mutex=("E37A",), ai=aim(6, (0, "mdr_ai_hist_war_blocked = yes")))

# ---- climate and floods ----
f("E40", [["E1"]], "water_conservation", [ENV, STA], [idea("mdr_pak_climate_exposed"), pp(7)],
  "El país más expuesto al clima", "The Most Climate-Exposed Country",
  "Con 7.200 glaciares (más que cualquier país fuera de los polos) y un monzón impredecible, Pakistán está entre los cinco países más vulnerables del mundo.",
  "With 7,200 glaciers (more than anywhere outside the poles) and an unpredictable monsoon, Pakistan is among the five most vulnerable countries.", ai=24)
f("E41", [["E40"]], "Generic_Red_Crescent", [ENV, STA], [fx("mdr_pak_flood_2010"), stab(-0.02)],
  "Las inundaciones de 2010", "The 2010 Floods",
  "En julio y agosto de 2010 un quinto del país queda bajo el agua: 20 millones de afectados, casi 2.000 muertos y unos 10.000 millones de dólares de daños.",
  "In July and August 2010 a fifth of the country goes under water: 20 million affected, nearly 2,000 dead and about 10 billion dollars in damage.",
  avail="date > 2010.8.1", ai=14)
f("E42", [["E41"]], "Generic_Red_Cross", [ENV, STA], [stab(0.02), pp(9), money(-0.07)],
  "El megaprograma de reconstrucción", "The Reconstruction Mega-Programme",
  "El Banco Mundial y la ONU financian la reconstrucción de 1,6 millones de casas y 6.500 km de diques; las lecciones sirven para 2022.",
  "The World Bank and UN fund rebuilding of 1.6 million houses and 6,500 km of embankments; the lessons serve in 2022.",
  avail="date > 2011.6.1", ai=14)
f("E43", [["E42"]], "Generic_Red_Crescent" if False else "iraq_farming_incentive" if False else "Generic_Public_Works", [ENV, STA], [fx("mdr_pak_flood_2022"), stab(-0.03)],
  "El diluvio de 2022", "The 2022 Deluge",
  "Entre junio y septiembre de 2022 llueve cinco veces el promedio; un tercio del país queda anegado, 33 millones de afectados, 1.739 muertos y 30.000 millones de dólares perdidos.",
  "From June to September 2022 rain falls at five times average; a third of the country is flooded, 33 million affected, 1,739 dead and 30 billion dollars lost.",
  avail="date > 2022.9.1", ai=14)
f("E44", [["E43"]], "Generic_Red_Cross" if False else "Generic_Loadsamoney", [ENV, DIP], [money(0.1), pp(11), stab(0.01)],
  "Pérdidas y daños: Ginebra 2023", "Loss and Damage: Geneva 2023",
  "La conferencia de enero de 2023 en Ginebra, coorganizada con la ONU, reúne promesas de 9.000 millones de dólares; Pakistán lidera la causa del Fondo de Pérdidas y Daños.",
  "The January 2023 Geneva conference, co-hosted with the UN, collects pledges of 9 billion dollars; Pakistan leads the case for the Loss and Damage Fund.",
  avail="date > 2023.1.9", ai=14)
f("E45", [["E1"]], "Generic_Policeman" if False else "focus_generic_democratic_europe" if False else "Generic_Maritime", [POL, DIP], [ev("mdr_pak.19"), pp(-9)],
  "El Indo en suspensión", "The Indus in Abeyance",
  "India declara en suspensión el Tratado de las Aguas del Indo el 23 de abril de 2025: deja de compartir datos de crecidas y planea desviar el Chenab.",
  "India declares the Indus Waters Treaty in abeyance on 23 April 2025: it stops sharing flood data and plans to divert the Chenab.",
  avail="date > 2025.4.23", ai=aim(14, (0, "mdr_ai_hist_war_blocked = yes")))
f("E46", [["E45"]], "Generic_Support_Equipment" if False else "Generic_Public_Works", [ECO, POL], [build(AJK, "industrial_complex"), build(KPK, "industrial_complex"), money(-0.08)],
  "Más embalses en el Chenab y el Jhelum", "More Storage on the Chenab and Jhelum",
  "Mangla (elevada en 2009) y los nuevos Diamer y Mohmand pasan a ser prioridad para almacenar crecidas ante un posible desvío indio.",
  "Mangla (raised in 2009) and the new Diamer and Mohmand dams become a priority to store floods against a possible Indian diversion.",
  avail="date > 2025.4.24", ai=14)

# ---- spirits ----
idea_def("mdr_pak_water_dependence", "generic_civil_unrest", {"stability_factor": -0.01, "political_power_gain": -0.01},
         "Dependencia del Indo", "Dependence on the Indus", "Todo el riego sale de un solo río.", "All irrigation comes from a single river.")
idea_def("mdr_pak_wapda", "nuclear_energy", {"productivity_growth_modifier": 0.003},
         "WAPDA", "WAPDA", "Hidroenergía heredada de los años 60.", "Hydropower inherited from the 1960s.")
idea_def("mdr_pak_kalabagh", "generic_civil_unrest", {"stability_factor": -0.02},
         "Controversia de Kalabagh", "Kalabagh Controversy", "Cuatro provincias, un embalse.", "Four provinces, one reservoir.")
idea_def("mdr_pak_water_efficiency", "water_conservation", {"stability_factor": 0.01, "productivity_growth_modifier": 0.003},
         "Eficiencia hídrica", "Water Efficiency", "Cada gota cuenta.", "Every drop counts.")
idea_def("mdr_pak_circular_debt", "generic_civil_unrest", {"stability_factor": -0.02, "consumer_goods_factor": 0.02},
         "Deuda circular", "Circular Debt", "El sector eléctrico no paga ni cobra.", "The power sector neither pays nor collects.")
idea_def("mdr_pak_solar_rush", "nuclear_energy", {"productivity_growth_modifier": 0.004},
         "Fiebre solar", "Solar Rush", "Paneles baratos desde China.", "Cheap panels from China.")
idea_def("mdr_pak_net_metering", "nuclear_energy", {"stability_factor": 0.01},
         "Medición neta", "Net Metering", "El hogar vende electricidad a la red.", "Households sell power to the grid.")
idea_def("mdr_pak_coal_led", "nuclear_energy", {"productivity_growth_modifier": 0.004, "stability_factor": -0.01},
         "Matriz de carbón y gas", "Coal and Gas Grid", "Base firme y emisiones.", "Firm base and emissions.")
idea_def("mdr_pak_renewable_grid", "nuclear_energy", {"stability_factor": 0.02, "productivity_growth_modifier": 0.002},
         "Matriz renovable", "Renewable Grid", "Viento, sol y agua.", "Wind, sun and water.")
idea_def("mdr_pak_sui_depletion", "generic_civil_unrest", {"consumer_goods_factor": 0.02},
         "Gas en agotamiento", "Fading Gas", "Cada año menos para las fábricas.", "Less each year for the factories.")
idea_def("mdr_pak_agri_base", "agrarian_economy_idea", {"consumer_goods_factor": -0.02, "stability_factor": 0.01},
         "Economía agraria", "Agrarian Economy", "Un campo que da de comer a 230 millones.", "Farms that feed 230 million.")
idea_def("mdr_pak_corporate_farming", "agrarian_economy_idea", {"productivity_growth_modifier": 0.004, "stability_factor": -0.01},
         "Granjas corporativas", "Corporate Farms", "Grandes empresas en tierras fiscales.", "Big firms on state land.")
idea_def("mdr_pak_land_reform", "agrarian_economy_idea", {"stability_factor": 0.02, "political_power_gain": -0.02},
         "Reforma agraria", "Land Reform", "Más campesinos con tierra propia.", "More farmers on their own land.")
idea_def("mdr_pak_climate_exposed", "generic_civil_unrest", {"stability_factor": -0.01},
         "Vulnerable al clima", "Climate Vulnerable", "Glaciares, monzón e inundaciones.", "Glaciers, monsoon and floods.")

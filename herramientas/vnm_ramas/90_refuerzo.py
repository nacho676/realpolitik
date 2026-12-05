# Extra focuses (event hooks and real-history details). Uses the helpers of make_vietnam.py (exec'd in its namespace).
def ev(n): return f"country_event = {{ id = mdr_vnm.{n} }}"

# --- Politica: tres congresos ---
f("P21", [["P1"]], 10, "congress_01", [POL], [ev(10), pp(11)],
  "El IX Congreso", "The Ninth Congress", "En abril de 2001 el Partido releva a Le Kha Phieu y elige a Nong Duc Manh, primer jefe de una minoría étnica.",
  "In April 2001 the Party removes Le Kha Phieu and elects Nong Duc Manh, the first leader from an ethnic minority.", avail="date > 2001.3.31", ai=60)
f("P22", [["P11"]], 10, "congress_02", [POL], [ev(11)],
  "El XII Congreso", "The Twelfth Congress", "En enero de 2016 Trong es reelegido y Nguyen Tan Dung queda fuera de la cúpula.",
  "In January 2016 Trong is re-elected and Nguyen Tan Dung is shut out of the leadership.", avail="date > 2016.1.1", ai=60)
f("P23", [["P22"]], 10, "Focus_Congress_of_Soviets", [POL], [ev(12)],
  "El XIII Congreso", "The Thirteenth Congress", "En enero de 2021 el Partido deja de lado el límite de edad para mantener a Trong en el cargo.",
  "In January 2021 the Party sets aside the age limit to keep Trong in office.", avail="date > 2021.1.1", ai=60)

# --- Economia ---
f("E52", [["E37"]], 10, "Open_Cast_Mining", [ECO, RSC], [ev(3), res(HIG, "aluminium", 7)],
  "Bauxita y lodo rojo", "Bauxite and Red Mud", "Las minas de Tan Rai y Nhan Co (2008–2013) dan alúmina, pero Giap y los ambientalistas se oponen.",
  "The Tan Rai and Nhan Co mines (2008-2013) yield alumina, but Giap and environmentalists object.", avail="date > 2008.12.31", ai=40)
f("E53", [["E4"]], 10, "Generic_Market_Socialism", [ECO], [ev(4), idea("mdr_vnm_wto_year")],
  "El primer año en la OMC", "The First Year in the WTO", "Tras el ingreso del 11 de enero de 2007 la bolsa de Ho Chi Minh se triplica y llegan bancos extranjeros.",
  "After the 11 January 2007 accession the Ho Chi Minh bourse triples and foreign banks arrive.", avail="date > 2007.1.11", ai=60)
f("E54", [["E47"]], 10, "asian_investmentnew", [ECO], [ev(7)],
  "El CPTPP en vigor", "CPTPP in Force", "El acuerdo rige desde el 14 de enero de 2019 e incluye normas laborales y de propiedad intelectual.",
  "The deal has applied since 14 January 2019 and brings labour and intellectual property rules.", avail="date > 2019.1.14", ai=55)
f("E55", [["E30"]], 10, "dutch_windmill", [ECO, IND], [idea("mdr_vnm_psdviii"), stab(0.01)],
  "Plan de Energía VIII", "Power Development Plan VIII", "Aprobado en mayo de 2023: 30,5 GW de eólica y 12,8 GW de solar en 2030, y carbón sin nuevas centrales.",
  "Approved in May 2023: 30.5 GW of wind and 12.8 GW of solar by 2030, and no new coal plants.", avail="date > 2023.5.14", ai=50)
f("E56", [["E29"]], 10, "Generic_Railroads", [ECO, IND], [pp(11), stab(0.015)],
  "La línea de 500 kV del circuito 3", "The 500 kV Circuit 3", "En 2024 la línea Quang Trach–Pho Noi, de 500 km, se levanta en 330 días para llevar energía del norte al sur.",
  "In 2024 the 500 km Quang Trach-Pho Noi line is raised in 330 days to carry power from north to south.", avail="date > 2024.8.1", ai=45)
f("E57", [["E46"]], 10, "cyberspace_protection", [ECO, RES], [money(0.07), exp(7)],
  "Cables submarinos AAG y APG", "AAG and APG Submarine Cables", "Los cables que unen Vietnam con Hong Kong y Estados Unidos se cortan varias veces entre 2007 y 2023.",
  "The cables linking Vietnam to Hong Kong and the United States are cut several times between 2007 and 2023.", avail="date > 2007.1.1", ai=30)
f("E58", [["E5"]], 10, "commerical_industries_coastal", [ECO], [money(0.06), pp(-11)],
  "Zonas económicas especiales", "Special Economic Zones", "La ley de Van Don, Bac Van Phong y Phu Quoc provoca marchas en junio de 2018 y se aplaza.",
  "The Van Don, Bac Van Phong and Phu Quoc zones law triggers marches in June 2018 and is postponed.", avail="date > 2017.12.31", ai=30)
f("E59", [["E22"]], 10, "BUL_overgas", [ECO, RSC], [idea("mdr_vnm_lng"), money(0.05)],
  "Gas natural licuado de Thi Vai", "Thi Vai LNG", "En 2023 empieza la primera terminal de gas licuado del país, junto a la central de Nhon Trach.",
  "In 2023 the country's first LNG terminal opens, next to the Nhon Trach power plant.", avail="date > 2022.12.31", ai=45)
f("E60", [["E15"]], 10, "asian_bank", [ECO], [money(0.06), stab(0.01)],
  "Vietcombank y BIDV equitizados", "Vietcombank and BIDV Equitised", "Vietcombank sale a bolsa en 2007 y BIDV en 2014, con el Estado como accionista mayor.",
  "Vietcombank lists in 2007 and BIDV in 2014, with the State as the major shareholder.", avail="date > 2007.12.31", ai=40)
f("E61", [["E46"]], 10, "eac_science", [ECO, RES], [idea("mdr_vnm_res57"), pp(11)],
  "Resolución 57", "Resolution 57", "En diciembre de 2024 el Politburó fija la ciencia, la tecnología y la transformación digital como motor de crecimiento.",
  "In December 2024 the Politburo makes science, technology and the digital shift the engine of growth.", avail="date > 2024.12.21", ai=55)
f("E62", [["E17"]], 10, "blr_market_economy", [ECO], [idea("mdr_vnm_res68"), growth()],
  "Resolución 68", "Resolution 68", "En mayo de 2025 el Partido llama al sector privado «la fuerza motriz más importante» de la economía.",
  "In May 2025 the Party calls the private sector the most important driving force of the economy.", avail="date > 2025.5.1", ai=50)
f("E63", [["E48"]], 10, "EU_Banking", [ECO], [money(0.06)],
  "El acuerdo con el Reino Unido", "The UK Free Trade Agreement", "El UKVFTA, en vigor desde mayo de 2021, copia el acuerdo con la UE tras el Brexit.",
  "The UKVFTA, in force since May 2021, mirrors the EU deal after Brexit.", avail="date > 2021.5.1", ai=40)

# --- Agro / clima ---
f("A40", [["A12"]], 10, "Ban_River_Fish", [ECO, ENV], [ev(6), stab(-0.01)],
  "El caso Formosa", "The Formosa Case", "En abril de 2016 Formosa Ha Tinh mata peces en cuatro provincias y paga 500 millones de dólares.",
  "In April 2016 Formosa Ha Tinh kills fish in four provinces and pays 500 million dollars.", avail="date > 2016.4.1", ai=60)
f("A41", [["A18"]], 10, "Focus_BEL_dam_the_consequences", [ECO, ENV], [food(37), idea("mdr_vnm_sluices")],
  "Esclusas de Cai Lon y Cai Be", "Cai Lon and Cai Be Sluices", "Las compuertas, abiertas en 2017 y 2018, frenan la sal en Ca Mau y Bac Lieu.",
  "The sluice gates, opened in 2017 and 2018, hold back salt in Ca Mau and Bac Lieu.", avail="date > 2016.12.31", ai=45)
f("A42", [["A4"]], 10, "agriculture2", [ECO], [food(23), stab(0.01)],
  "Cánh đồng lớn", "The Big Field", "Desde 2010 el modelo del Gran Campo agrupa arroceros del delta bajo contrato con empresas.",
  "From 2010 the Big Field model groups delta rice farmers under company contracts.", avail="date > 2010.1.1", ai=40)
f("A43", [["A14"]], 10, "Ban_River_Fish", [ECO], [food(19), ws(0.01)],
  "Atún de Binh Dinh y Phu Yen", "Tuna from Binh Dinh and Phu Yen", "La pesca de altura con redes de cerco abre mercados en Japón y la UE.",
  "Offshore tuna fishing opens markets in Japan and the EU.", ai=35)
f("A44", [["A1"]], 10, "BRA_reforest_amazon", [ENV], [stab(0.01), pp(9)],
  "Cinco millones de hectáreas", "Five Million Hectares", "El programa 661 (1998–2010) lleva la cobertura de bosque cerca del 40%.",
  "Programme 661 (1998-2010) brings forest cover close to 40%.", ai=45)
f("A45", [["A44"]], 10, "BRA_reforest_amazon", [ENV, INT], [idea("mdr_vnm_parks"), pp(7)],
  "Parques de Phong Nha y Cuc Phuong", "Phong Nha and Cuc Phuong Parks", "Phong Nha-Ke Bang es Patrimonio de la UNESCO desde 2003 y atrae turistas a Quang Binh.",
  "Phong Nha-Ke Bang is a UNESCO site since 2003 and draws tourists to Quang Binh.", avail="date > 2003.7.1", ai=35)
f("A46", [["A26"]], 10, "Dutch_Rivers", [ECO, ENV], [pp(9), food(13)],
  "Ley de Recursos Hídricos", "Water Resources Law", "La ley de 2012 crea cuencas de gestión para el Mekong y el Rio Rojo.",
  "The 2012 law creates basin authorities for the Mekong and the Red River.", avail="date > 2012.1.1", ai=35)

# --- Diplomacia ---
f("D38", [["D10"]], 10, "algeria_protests", [DIP, FOR], [ev(5)],
  "Disturbios antichinos de 2014", "The 2014 Anti-China Riots", "En mayo de 2014 la plataforma HYSY-981 desata disturbios que dañan más de 460 fábricas.",
  "In May 2014 the HYSY-981 rig triggers riots that damage over 460 factories.", avail="date > 2014.5.1", ai=60)
f("D39", [["D15"]], 10, "FRA_Internationale_Congress", [DIP], [ev(8)],
  "La cumbre de Hanói", "The Hanoi Summit", "Trump y Kim se reúnen en el hotel Metropole el 27 y 28 de febrero de 2019.",
  "Trump and Kim meet at the Metropole hotel on 27-28 February 2019.", avail="date > 2019.2.27", ai=60)
f("D40", [["D1"]], 10, "UKR_Convene_Congress", [DIP, FOR], [pp(13), opin("USA", "mdr_vnm_rel_15")],
  "APEC en Hanói y en Da Nang", "APEC in Hanoi and Da Nang", "Hanói acoge la cumbre de 2006 con Bush y Putin, y Da Nang la de 2017 con Trump y Xi.",
  "Hanoi hosts the 2006 summit with Bush and Putin, and Da Nang the 2017 summit with Trump and Xi.", avail="date > 2006.11.1", ai=40)
f("D41", [["D1"]], 10, "cubabankscuba", [DIP], [pp(9), opin("CUB", "mdr_vnm_rel_25")],
  "Cuba y América Latina", "Cuba and Latin America", "Vietnam envía arroz a Cuba y funda la Viettel Peru (Bitel) en 2014.",
  "Vietnam sends rice to Cuba and founds Viettel Peru (Bitel) in 2014.", ai=30)
f("D43", [["D18"]], 10, "SOV_gazprom_oil", [DIP, ECO], [money(0.06), opin("SOV", "mdr_vnm_rel_15")],
  "Libre comercio con la Unión Euroasiática", "Free Trade with the Eurasian Union", "Firmado en 2015 y vigente desde octubre de 2016, es el primer acuerdo de la Unión Económica Euroasiática.",
  "Signed in 2015 and in force since October 2016, it is the first deal of the Eurasian Economic Union.", avail="date > 2016.10.1", ai=45)

# --- Mar ---
f("S34", [["S9"]], 10, "coastal_fort", [DIP, NAV], [ev(14)],
  "El pulso de Vanguard Bank", "The Vanguard Bank Standoff", "El Haiyang Dizhi 8 y sus escoltas entran en la ZEE vietnamita de julio a octubre de 2019.",
  "The Haiyang Dizhi 8 and its escorts enter Vietnam's EEZ from July to October 2019.", avail="date > 2019.7.1", ai=60)
f("S35", [["S15"]], 10, "army_radar", [NAV], [exp(9), idea("mdr_vnm_coastal_watch")],
  "Vigilancia costera", "Coastal Watch", "Radares costeros y la red de la Guardia Costera siguen a los buques en el Mar del Este.",
  "Coastal radars and the Coast Guard network follow ships in the East Sea.", ai=40)
f("S36", [["S16"]], 10, "Comorean_Coast_Guard_1", [NAV], [exp(11), opin("USA", "mdr_vnm_rel_15")],
  "Los cutters Hamilton", "The Hamilton Cutters", "Estados Unidos entrega el Morgenthau en 2017 y el Hamilton en 2021 a la Guardia Costera.",
  "The United States hands over the Morgenthau in 2017 and the Hamilton in 2021 to the Coast Guard.", avail="date > 2017.5.1", ai=45)
f("S37", [["S23"]], 10, "ENG_Embrace_Carriers", [DIP, NAV], [pp(11), opin("USA", "mdr_vnm_rel_25")],
  "El Carl Vinson en Da Nang", "The Carl Vinson at Da Nang", "En marzo de 2018 un portaaviones de EE. UU. visita Vietnam por primera vez desde la guerra.",
  "In March 2018 a US aircraft carrier visits Vietnam for the first time since the war.", avail="date > 2018.3.5", ai=40)

# --- Region ---
f("R20", [["R7"]], 10, "CHI_passport", [DIP], [ev(13)],
  "El tratado fronterizo de 2005", "The 2005 Border Treaty", "En octubre de 2005 Vietnam y Camboya firman un tratado suplementario y colocan mojones.",
  "In October 2005 Vietnam and Cambodia sign a supplementary treaty and plant markers.", avail="date > 2005.9.30", ai=50)
f("R21", [["R5"]], 10, "Generic_Railroads", [ECO, DIP], [money(0.05), opin("LAO", "mdr_vnm_rel_15")],
  "Vung Ang para Laos", "Vung Ang for Laos", "El puerto de Vung Ang da salida al mar a Laos desde 2008 con carreteras hasta Vientiane.",
  "Vung Ang port gives Laos access to the sea from 2008 with roads to Vientiane.", avail="date > 2008.1.1", ai=40)
f("R22", [["R2"]], 10, "SOV_left_patriots", [DIP, STA], [stab(0.01), opin("LAO", "mdr_vnm_rel_15")],
  "Restos de combatientes en Laos", "Remains of Fighters in Laos", "Hanói y Vientiane buscan los restos de miles de voluntarios caídos en 1960–1989.",
  "Hanoi and Vientiane search for the remains of thousands of volunteers who fell in 1960-1989.", ai=35)

# --- Militar ---
f("M27", [["M21"]], 10, "BLR_launch_own_satellite", [RES], [exp(9), idea("mdr_vnm_vnredsat")],
  "El satélite VNREDSat-1", "The VNREDSat-1 Satellite", "El satélite de observación, lanzado en mayo de 2013 con Airbus, sirve a la defensa y a los desastres.",
  "The observation satellite, launched in May 2013 with Airbus, serves defence and disasters.", avail="date > 2013.5.7", ai=35)
f("M28", [["M5"]], 10, "Generic_Infantry_Training", [MLAW], [man(7000), ws(0.01)],
  "La Ley de Servicio Militar de 2015", "The 2015 Military Service Law", "Fija el servicio en 24 meses y baja el reclutamiento anual a unos 80.000 jóvenes.",
  "Sets service at 24 months and holds annual conscription at about 80,000 young men.", avail="date > 2015.1.1", ai=45)
f("M29", [["M5"]], 10, "Generic_Infantry_Training", [MLAW], [exp(7), man(5000)],
  "La Ley de Milicias de 2009", "The 2009 Militia Law", "Pone la milicia y la autodefensa bajo el Ministerio de Defensa en cada comuna.",
  "Puts the militia and self-defence under the Defence Ministry in every commune.", avail="date > 2009.1.1", ai=35)
f("M30", [["M24"]], 10, "Generic_Transport_Helicopter", [STA], [stab(0.015), pp(9)],
  "Desminado del país", "Demining the Country", "Unas 800.000 toneladas de bombas sin explotar siguen en el centro; Quang Tri limpia sus campos.",
  "About 800,000 tonnes of unexploded ordnance remain in the centre; Quang Tri clears its fields.", ai=40)

# --- Sociedad ---
f("I36", [["I18"]], 10, "algeria_riots", [INT, STA], [ev(2)],
  "Febrero de 2001 en las tierras altas", "February 2001 in the Highlands", "Gia Lai y Dak Lak estallan en febrero de 2001 por la tierra y las iglesias.",
  "Gia Lai and Dak Lak erupt in February 2001 over land and churches.", avail="date > 2001.2.1", ai=60)
f("I37", [["I13"]], 10, "NKO_healthcare", [STA], [ev(9)],
  "Covid-19", "Covid-19", "El país contiene el virus en 2020, pero la ola Delta de 2021 lo desborda en Ho Chi Minh.",
  "The country holds the virus in 2020, but the Delta wave of 2021 overwhelms Ho Chi Minh City.", avail="date > 2020.1.23", ai=60)
f("I38", [["I25"]], 10, "FRA_cinema", [INT], [pp(7), stab(0.01)],
  "Cine y turismo cinematográfico", "Film Tourism", "«Kong: La isla calavera» se rueda en 2016 en Ninh Binh y Phong Nha.",
  "Kong: Skull Island is shot in 2016 in Ninh Binh and Phong Nha.", avail="date > 2016.1.1", ai=30)
f("I39", [["I11"]], 10, "american_healthcare", [STA], [stab(0.015), pp(-7)],
  "Víctimas del agente naranja", "Agent Orange Victims", "Unos 3 millones de personas sufren secuelas; el Fondo Vietnam atiende a miles.",
  "About 3 million people suffer after-effects; the Vietnam fund treats thousands.", ai=40)
f("I40", [["I29"]], 10, "PB_ENG_Guaranteed_Housing", [INT], [stab(0.01), money(-0.04)],
  "Ley de Vivienda 2014", "The 2014 Housing Law", "Abre el mercado inmobiliario a extranjeros y crea un fondo para viviendas sociales.",
  "Opens the property market to foreigners and creates a fund for social housing.", avail="date > 2014.7.1", ai=35)
f("I41", [["I12"]], 10, "Generic_Policeman", [INT], [stab(0.01), pp(7)],
  "Contaminación de Hanói", "Hanoi Air Pollution", "El aire de Hanói supera con frecuencia los 150 µg de PM2,5; VinBus pone buses eléctricos desde 2021.",
  "Hanoi air often exceeds 150 ug of PM2.5; VinBus fields electric buses from 2021.", avail="date > 2019.1.1", ai=35)
f("I42", [["I13"]], 10, "aux_medic", [STA], [stab(0.015)],
  "Casco obligatorio de 2007", "The 2007 Helmet Law", "Desde el 15 de diciembre de 2007 el casco es obligatorio en las motos, con muertos por tráfico en baja.",
  "From 15 December 2007 helmets are compulsory on motorbikes, and road deaths fall.", avail="date > 2007.12.14", ai=40)
f("I43", [["I31"]], 10, "amr_tourism_line", [DIP], [money(0.05), pp(7)],
  "Ley de Nacionalidad de 2008", "The 2008 Nationality Law", "Permite la doble nacionalidad a los viet kieu y sube las remesas a más de 10.000 millones.",
  "Allows dual nationality for the viet kieu and lifts remittances above 10 billion dollars.", avail="date > 2008.7.1", ai=40)
f("I44", [["I24"]], 10, "NKO_olympic_unite", [INT], [stab(0.01), ws(0.01)],
  "Oro de Hoang Xuan Vinh", "Hoang Xuan Vinh's Gold", "En Río 2016 gana el primer oro olímpico de Vietnam, en tiro de pistola.",
  "At Rio 2016 he wins Vietnam's first Olympic gold, in pistol shooting.", avail="date > 2016.8.7", ai=30)
f("I45", [["I7"]], 10, "CHI_school", [INT, RES], [exp(5), pp(9)],
  "Ley de Educación de 2019", "The 2019 Education Law", "Reforma el currículo con un solo libro de texto por área y dos años de inglés más.",
  "Reforms the curriculum with a textbook per area and two extra years of English.", avail="date > 2019.6.14", ai=40)

# Spirits for the new focuses
idea_def("mdr_vnm_wto_year", "wto_icon", {"tax_gain_multiplier_modifier": 0.03, "political_power_gain": 0.02},
  "Auge de la bolsa y de la banca", "Bourse and Banking Boom", "La bolsa de Ho Chi Minh y los bancos extranjeros mueven capital nuevo.", "The Ho Chi Minh bourse and foreign banks move new capital.")
idea_def("mdr_vnm_psdviii", "solar_energy", {"stability_factor": 0.015, "productivity_growth_modifier": 0.003},
  "Plan de Energía VIII", "Power Development Plan VIII", "Eólica, solar y gas reemplazan al carbón nuevo.", "Wind, solar and gas replace new coal.")
idea_def("mdr_vnm_lng", "nuclear_energy", {"productivity_growth_modifier": 0.002, "tax_gain_multiplier_modifier": 0.015},
  "Gas licuado importado", "Imported LNG", "La terminal de Thi Vai da gas a Nhon Trach.", "Thi Vai terminal feeds Nhon Trach.")
idea_def("mdr_vnm_res57", "digitalize_idea", {"research_speed_factor": 0.03, "political_power_gain": 0.02},
  "Resolución 57", "Resolution 57", "Ciencia y transformación digital como motor de crecimiento.", "Science and the digital shift as the growth engine.")
idea_def("mdr_vnm_res68", "small_medium_business_owners", {"tax_gain_multiplier_modifier": 0.03, "productivity_growth_modifier": 0.004},
  "Resolución 68", "Resolution 68", "El sector privado como fuerza motriz de la economía.", "The private sector as the driving force of the economy.")
idea_def("mdr_vnm_sluices", "generic_infrastructure", {"stability_factor": 0.01},
  "Esclusas del delta", "Delta Sluices", "Compuertas que frenan la sal de las lluvias secas.", "Gates that hold back the dry-season salt.")
idea_def("mdr_vnm_parks", "AST_green_islands_green", {"stability_factor": 0.01, "political_power_gain": 0.02},
  "Parques nacionales", "National Parks", "Phong Nha y Cuc Phuong dan turismo y bosque.", "Phong Nha and Cuc Phuong bring tourism and forest.")
idea_def("mdr_vnm_coastal_watch", "electric_grid", {"army_defence_factor": 0.04},
  "Vigilancia costera", "Coastal Watch", "Radares y guardacostas vigilan el Mar del Este.", "Radars and coast guards watch the East Sea.")
idea_def("mdr_vnm_vnredsat", "digitalize_idea", {"research_speed_factor": 0.02, "army_attack_factor": 0.02},
  "VNREDSat-1", "VNREDSat-1", "El satélite sirve a la defensa y a los desastres.", "The satellite serves defence and disasters.")

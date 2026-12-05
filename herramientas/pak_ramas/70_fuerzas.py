# Branch M: the armed forces (army, air force, navy, joint command and the defence industry).

f("M1", [], "Pakistani_Army", [MIL, ARM], [idea("mdr_pak_big_army"), exp(15)],
  "Las Fuerzas Armadas en 2000", "The Armed Forces in 2000",
  "Unos 620.000 hombres en servicio activo, nueve cuerpos de ejército, una fuerza aérea de Mirage y F-7, y una armada pequeña frente a la india. Siete décadas de presupuesto militar alto.",
  "About 620,000 active troops, nine army corps, an air force of Mirages and F-7s and a small navy facing India's. Decades of a high military budget.",
  ai=40, cost=5)
f("M2", [["M1"]], "Generic_Command_Power", [MIL, ARM], [exp(11), man(30000)],
  "Nueve cuerpos y dos de ataque", "Nine Corps and Two Strike Corps",
  "Los cuerpos X de Rawalpindi, XI de Peshawar, IV de Lahore, XXX de Gujranwala, XII de Quetta, V de Karachi, XXXI de Bahawalpur y los de ataque I (Mangla) y II (Multan).",
  "Rawalpindi's X, Peshawar's XI, Lahore's IV, Gujranwala's XXX, Quetta's XII, Karachi's V, Bahawalpur's XXXI and the I (Mangla) and II (Multan) strike corps.", ai=24)
f("M3", [["M2"]], "Generic_Refit_Tanks", [MIL, ARM], [exp(15), tb("mdr_pak_al_khalid", "main_battle_tanks", 0.5, 1)],
  "Al-Khalid: el tanque propio", "Al-Khalid: the Home-Built Tank",
  "El MBT-2000 de Heavy Industries Taxila y China Norinco entra en serie en 2001, con motor ucraniano 6TD-2; sigue con el Al-Khalid I en 2008 y unos 600 ejemplares planeados.",
  "Heavy Industries Taxila and China's Norinco bring the MBT-2000 into series in 2001, with a Ukrainian 6TD-2 engine; the Al-Khalid I follows in 2008 with about 600 planned.",
  avail="date > 2001.6.1", ai=20)
f("M4", [["M2"]], "Focus_Examine_Foreign_Tanks", [MIL, ARM], [exp(11)],
  "Los T-80UD de Ucrania", "Ukraine's T-80UDs",
  "Entre 1997 y 1999 llegan 320 T-80UD con el contrato de 1996, en las divisiones blindadas del sur de Punjab: el comprador sin amigos occidentales.",
  "Between 1997 and 1999 320 T-80UDs arrive on the 1996 contract, in the armoured divisions of southern Punjab: a buyer with no Western friends.", ai=14)
f("M5", [["M3"]], "Generic_Tank_through_Wall", [MIL, ARM], [exp(11), build(CPUN, "industrial_complex")],
  "Al-Zarrar y la vieja flota de T-59", "Al-Zarrar and the Old T-59 Fleet",
  "Taxila renueva los T-59 y T-69 con el kit Al-Zarrar (casco soldado, blindaje reactivo, cañón de 125 mm) desde 2005 por una fracción del precio de un tanque nuevo.",
  "Taxila refits T-59 and T-69 hulls with the Al-Zarrar kit (welded turret, reactive armour, 125 mm gun) from 2005 for a fraction of a new tank's price.",
  avail="date > 2005.1.1", ai=14)
f("M6", [["M5"]], "tank_production", [MIL, ARM], [exp(15), tb("mdr_pak_vt4", "main_battle_tanks", 0.5, 1)],
  "Los VT-4 de China", "China's VT-4s",
  "Pakistán recibe los primeros VT-4 de Norinco en 2020 para reemplazar los T-80UD cansados, con compra inicial de 176 a 220 unidades.",
  "Pakistan receives its first Norinco VT-4s in 2020 to replace tired T-80UDs, with an initial order of 176 to 220 units.",
  avail="date > 2020.1.1", ai=12)
f("M7", [["M2"]], "Generic_Artillery_Barrel", [MIL, ARM], [exp(11), tb("mdr_pak_sh15", "artillery", 0.5, 1)],
  "Artillería: M109 y SH-15", "Artillery: M109s and SH-15s",
  "Unos 1.500 obuses remolcados y los M109 de EE. UU.; desde 2020 el SH-15 chino de 155 mm sobre camión y el lanzador A-100 aumentan el alcance de los cuerpos.",
  "About 1,500 towed guns and US M109s; from 2020 China's truck-mounted 155 mm SH-15 and the A-100 launcher stretch the corps' reach.",
  avail="date > 2013.1.1", ai=14)
f("M8", [["M7"]], "Generic_MLRS", [MIL, ARM], [exp(11), tb("mdr_pak_fatah", "artillery", 0.5, 1)],
  "Los cohetes Fatah", "The Fatah Rockets",
  "El Fatah-I (140 km, 2021) y el Fatah-II (400 km, 2023) son cohetes guiados de largo alcance para saturar las defensas indias en el sector punjabí.",
  "The Fatah-I (140 km, 2021) and Fatah-II (400 km, 2023) are long-range guided rockets meant to saturate Indian defences on the Punjab front.",
  avail="date > 2021.1.1", ai=12)
f("M9", [["M2"]], "Generic_Attack_Helicopter", [MIL, ARM], [exp(11), tb("mdr_pak_cobra", "helicopters", 0.5, 1)],
  "Aviación del Ejército: Cobra y Mi-35", "Army Aviation: Cobras and Mi-35s",
  "Los AH-1F Cobra de EE. UU. de los años 80 se complementan con Mi-35M rusos en 2015 y Z-10ME chinos en 2022, la primera vez que el ejército compra helicópteros de ataque modernos.",
  "The 1980s US AH-1F Cobras are joined by Russian Mi-35Ms in 2015 and Chinese Z-10MEs in 2022, the army's first modern attack helicopters.",
  avail="date > 2015.1.1", ai=12)
f("M10A", [["M2"]], "Generic_Soldier_Aiming", [MIL, ARM], [idea("mdr_pak_cold_start_response"), exp(15)],
  "Respuesta a Cold Start", "Answer to Cold Start",
  "Cuando India presenta la doctrina Cold Start en 2004, los cuerpos de ataque se reorganizan en grupos de batalla pequeños que respondan en 48 horas, con el Nasr en la frontera.",
  "When India unveils Cold Start in 2004 the strike corps are reorganised into small battlegroups able to respond within 48 hours, with the Nasr at the border.",
  mutex=("M10B",), avail="date > 2004.4.1", ai=22)
f("M10B", [["M2"]], "Generic_Barricade", [MIL, ARM], [idea("mdr_pak_defense_depth"), exp(11)],
  "Defensa en profundidad", "Defence in Depth",
  "Se aceptan que la India entre en Punjab y Sindh y se la corta con contraofensivas desde las líneas del Indo; el modelo clásico del Estado Mayor desde 1965.",
  "India is allowed into Punjab and Sindh and cut off by counter-offensives from the Indus lines; the General Staff's classic model since 1965.",
  mutex=("M10A",), avail="date > 2004.4.1", ai=12)
f("M11", [["M2"]], "Generic_ENG_SAS", [MIL, ARM], [exp(13), idea("mdr_pak_ssg")],
  "El Grupo de Servicios Especiales", "The Special Services Group",
  "El SSG de Tarbela, fundado en 1956, pasa de tres a siete batallones para operaciones en las zonas tribales y en la frontera de Cachemira.",
  "The SSG at Tarbela, founded in 1956, grows from three to seven battalions for operations in the tribal areas and along the Kashmir border.", ai=18)
f("M12", [["M2"]], "Generic_Soldiers_Defense", [MIL, INT], [exp(11), man(20000)],
  "El Cuerpo de Fronteras", "The Frontier Corps",
  "Unos 80.000 hombres de milicias pastunes y baluches, con oficiales del ejército, vigilan las fronteras de KPK y Baluchistán desde Chitral hasta Gwadar.",
  "About 80,000 men of Pashtun and Baloch militias, with army officers, guard the KPK and Balochistan frontiers from Chitral to Gwadar.", ai=16)

# ---- air force ----
f("M20", [["M1"]], "Pakistani_Air_Force", [AIR, MIL], [idea("mdr_pak_f16_embargo"), "air_experience = 15"],
  "La Fuerza Aérea y el embargo Pressler", "The Air Force and the Pressler Embargo",
  "Las 28 F-16 pagadas en 1989 por 658 millones de dólares siguen retenidas en Estados Unidos por la enmienda Pressler. La PAF vuela Mirage III/5, F-7P y las 32 F-16 de los 80.",
  "The 28 F-16s paid for in 1989 at 658 million dollars stay held in the US under the Pressler amendment. The PAF flies Mirage III/5s, F-7Ps and the 32 F-16s of the 1980s.",
  ai=34, cost=5)
f("M21", [["M20"]], "Jet_Fighters", [AIR, MIL], [tb("mdr_pak_jf17", "light_aircraft", 0.5, 2), "air_experience = 15"],
  "El JF-17 Thunder", "The JF-17 Thunder",
  "Acuerdo de 1999 con China (Chengdu); primer vuelo el 25 de agosto de 2003, entrega desde 2007 en PAC Kamra y Block II en 2013, con Block III y radar AESA KLJ-7A desde 2019.",
  "Agreed with China's Chengdu in 1999; first flight on 25 August 2003, deliveries from 2007 at PAC Kamra and Block II in 2013, with Block III and a KLJ-7A AESA radar from 2019.",
  avail="date > 2003.8.25", ai=24)
f("M22", [["M20"]], "Generic_Pilots", [AIR, MIL, FOR], [tb("mdr_pak_f16c", "medium_aircraft", 0.5, 1), "air_experience = 11"],
  "Los F-16C/D Block 52", "The F-16C/D Block 52s",
  "El embargo se levanta tras el 11-S; en septiembre de 2005 EE. UU. aprueba 36 aviones nuevos y la modernización de los 32 viejos, con entregas desde 2010.",
  "The embargo ends after 9/11; in September 2005 the US approves 36 new aircraft and an upgrade of the 32 old ones, with deliveries from 2010.",
  avail="date > 2005.9.1", ai=18)
f("M23", [["M21"]], "army_radar", [AIR, MIL], [tb("mdr_pak_awacs", "air_modules", 0.5, 1), "air_experience = 11"],
  "Alerta aérea: Erieye y Karakoram Eagle", "Airborne Warning: Erieye and Karakoram Eagle",
  "Cuatro Saab 2000 con radar Erieye de Suecia (2009) y un ZDK-03 de China sobre Y-8 (2011) dan a la PAF su primera cobertura de radar aéreo propia.",
  "Four Saab 2000s with Sweden's Erieye radar (2009) and a Chinese ZDK-03 on a Y-8 (2011) give the PAF its first airborne radar cover.",
  avail="date > 2009.1.1", ai=14)
f("M24", [["M21"]], "Drones", [AIR, MIL], [tb("mdr_pak_burraq", "air_drones", 0.5, 2), "air_experience = 11"],
  "Burraq y Shahpar", "Burraq and Shahpar",
  "El 7 de septiembre de 2015 el Burraq, un dron armado propio, mata a tres militantes en Shawal (Waziristán): Pakistán es el quinto país en una operación con dron armado.",
  "On 7 September 2015 the home-built Burraq armed drone kills three militants in Shawal (Waziristan): Pakistan joins the short list of armed-drone users.",
  avail="date > 2015.9.7", ai=14)
f("M25", [["M21", "M22"]], "focus_generic_cas_aircraft", [AIR, MIL, FOR], [tb("mdr_pak_j10", "medium_aircraft", 0.5, 2), "air_experience = 19"],
  "J-10CE y el misil PL-15", "J-10CE and the PL-15 Missile",
  "Pakistán recibe sus primeros J-10CE de Chengdu en marzo de 2022, con misiles PL-15E de largo alcance; su primer combate real es la jornada aérea del 7 de mayo de 2025.",
  "Pakistan receives its first Chengdu J-10CEs in March 2022 with long-range PL-15E missiles; its first real combat is the air day of 7 May 2025.",
  avail="date > 2022.3.11", ai=16)
f("M26", [["M25"]], "focus_generic_daytime_bombing", [AIR, MIL, FOR], [tb("mdr_pak_j35", "medium_aircraft", 0.5, 2), "air_experience = 21"],
  "La quinta generación: J-35 y KAAN", "The Fifth Generation: J-35 and KAAN",
  "En junio de 2025 Islamabad anuncia 40 Shenyang J-35 con KJ-500 y HQ-19, y mantiene la opción del TF-X (KAAN) turco como segundo camino.",
  "In June 2025 Islamabad announces 40 Shenyang J-35s with KJ-500 AEW and HQ-19 defences, while keeping Turkey's KAAN as a second path.",
  avail="date > 2025.6.1", ai=aim(8, (0, "mdr_ai_hist_war_blocked = yes")))
f("M27", [["M21"]], "air_training", [AIR, MIL], [exp(7), "air_experience = 7"],
  "Entrenamiento: K-8 Karakorum y Super Mushshak", "Training: K-8 Karakorum and Super Mushshak",
  "El K-8 chino-pakistaní y el Super Mushshak de Kamra forman a pilotos de la PAF y de Nigeria, Turquía e Irak.",
  "The Sino-Pakistani K-8 and Kamra's Super Mushshak train PAF pilots and those of Nigeria, Turkey and Iraq.", ai=14)

# ---- navy ----
f("M30", [["M1"]], "Pakistani_Navy", [NAV, MIL], [idea("mdr_pak_small_navy"), "navy_experience = 15"],
  "La Armada y sus Agosta", "The Navy and Its Agostas",
  "Cinco submarinos franceses (Hashmat, tres Agosta 90B y los otros) y unas diez fragatas viejas: lo bastante para amenazar el comercio indio de Mumbai y Kandla.",
  "Five French-designed submarines (Hashmat, Agosta 90B and others) and about ten old frigates: enough to threaten Indian shipping off Mumbai and Kandla.",
  ai=32, cost=5)
f("M31", [["M30"]], "Generic_Submarine1", [NAV, MIL], [tb("mdr_pak_agosta", "submarines", 0.5, 1), "navy_experience = 11"],
  "Los Agosta 90B con propulsión AIP", "The Agosta 90B and AIP Propulsion",
  "El PNS Khalid (1999), el Saad (2002) y el Hamza (2008, con MESMA) forman la clase Khalid, construida en parte en Karachi.",
  "PNS Khalid (1999), Saad (2002) and Hamza (2008, with MESMA AIP) form the Khalid class, partly built in Karachi.", ai=18)
f("M32", [["M30"]], "Generic_CIWS", [NAV, MIL], [tb("mdr_pak_f22p", "surface_ships", 0.5, 1), "navy_experience = 11"],
  "Fragatas F-22P Zulfiquar", "F-22P Zulfiquar Frigates",
  "Cuatro fragatas de diseño chino (tipo 053H3 mejorado), tres de Shanghái y una de Karachi, entran en servicio entre 2009 y 2013.",
  "Four frigates of Chinese design (an improved Type 053H3), three from Shanghai and one from Karachi, enter service between 2009 and 2013.",
  avail="date > 2009.7.1", ai=18)
f("M33", [["M32"]], "Generic_Submarine3", [NAV, MIL], [tb("mdr_pak_hangor", "submarines", 0.5, 2), "navy_experience = 15"],
  "Clase Hangor: ocho submarinos", "Hangor Class: Eight Submarines",
  "El contrato de 2015 con China por ocho submarinos S20 (4 de ellos en Karachi) tiene su primera botadura el 26 de abril de 2022 en Wuhan.",
  "The 2015 contract with China for eight S20 submarines (four built in Karachi) sees its first launch on 26 April 2022 at Wuhan.",
  avail="date > 2022.4.26", ai=14)
f("M34", [["M32"]], "Generic_Maritime", [NAV, MIL], [tb("mdr_pak_type054", "surface_ships", 0.5, 1), "navy_experience = 11"],
  "Las Tipo 054A/P: clase Tughril", "The Type 054A/P: Tughril Class",
  "Cuatro fragatas con misiles HHQ-16 y radar de matriz, entregadas por Hudong-Zhonghua entre 2021 y 2023.",
  "Four frigates with HHQ-16 missiles and phased-array radar, delivered by Hudong-Zhonghua between 2021 and 2023.",
  avail="date > 2021.5.1", ai=14)
f("M35", [["M32"]], "Generic_Naval_Helicopter", [NAV, MIL], [tb("mdr_pak_babur_class", "surface_ships", 0.5, 1), "navy_experience = 11"],
  "Corbetas Babur de Turquía", "Babur-Class Corvettes from Turkey",
  "Cuatro corbetas MILGEM: dos de ASFAT en Estambul y dos de Karachi; el PNS Babur se bota en Estambul en agosto de 2021.",
  "Four MILGEM corvettes: two by ASFAT in Istanbul and two at Karachi; PNS Babur is launched in Istanbul in August 2021.",
  avail="date > 2021.8.1", ai=12)
f("M36", [["M31", "M32"]], "Generic_Naval_Treaty", [NAV, MIL], [fx("mdr_pak_naval_strategic")],
  "Mando de Fuerzas Estratégicas Navales", "Naval Strategic Force Command",
  "En diciembre de 2012 se crea el NSFC: custodia el segundo ataque con misiles Babur-3 lanzados desde submarino (primera prueba en enero de 2017).",
  "In December 2012 the NSFC is created, keeping the second-strike Babur-3 submarine-launched missiles (first test in January 2017).",
  avail="date > 2012.12.1", ai=12)
f("M37", [["M30"]], "focus_generic_naval_invasion", [NAV, MIL], [build(BAL, "infrastructure"), "navy_experience = 11"],
  "Ormara y Gwadar", "Ormara and Gwadar",
  "La base naval Jinnah (Ormara, 2000s) y el puerto de Gwadar mueven las bases lejos de Karachi, que queda a 400 km de la frontera india.",
  "The Jinnah naval base (Ormara, 2000s) and Gwadar port move bases away from Karachi, which sits 400 km from the Indian border.", ai=16)
f("M38", [["M30"]], "Generic_Naval_Helicopter" if False else "Generic_Volunteer_Corps", [NAV, DIP], [idea("mdr_pak_ctf_hunters"), "navy_experience = 15"],
  "La Fuerza de Tarea 150", "Combined Task Force 150",
  "Desde 2004 la Armada comanda la CTF-150 y desde 2009 la CTF-151 contra piratas de Somalia y contrabando en el Golfo de Adén; tiene más mandos que casi todos los países de la zona.",
  "Since 2004 the Navy has commanded CTF-150, and since 2009 CTF-151, against Somali pirates and Gulf of Aden smuggling, more command tours than most regional navies.",
  avail="date > 2008.1.1", ai=16)
f("M39", [["M30"]], "Generic_Support_Equipment", [NAV, STA], [exp(7), "navy_experience = 7"],
  "Infantería de Marina y Agencia Marítima", "Marines and the Maritime Security Agency",
  "Los Marines (reformados en 1990) y la Agencia de Seguridad Marítima (1994) protegen los 1.046 km de costa y las zonas de pesca.",
  "The Marines (revived in 1990) and the Maritime Security Agency (1994) protect the 1,046 km coast and the fishing grounds.", ai=12)

# ---- joint command and doctrine ----
f("M40", [["M1"]], "Generic_Cincinnatus", [MIL, POL], [pp(17), exp(7)],
  "El Estado Mayor Conjunto", "The Joint Staff",
  "El Comité de Jefes de Estado Mayor, creado en 1976, tiene un presidente sin mando directo: el jefe del ejército manda de verdad.",
  "The Joint Chiefs of Staff Committee, created in 1976, has a chairman without direct command: the army chief commands in reality.", ai=22)
f("M41", [["M40"]], "Generic_Military_Equipment", [MIL, POL], [pp(17), stab(0.01)],
  "El Mariscal de Campo", "The Field Marshal",
  "El 20 de mayo de 2025, tras la crisis con India, el gobierno asciende al general Asim Munir a Mariscal de Campo, el segundo en la historia tras Ayub Khan en 1959.",
  "On 20 May 2025, after the crisis with India, the government promotes General Asim Munir to Field Marshal, the second in history after Ayub Khan in 1959.",
  avail="date > 2025.5.20", ai=12)
f("M42", [["M41"]], "Generic_Command_Power", [MIL, POL], [pp(23), idea("mdr_pak_field_marshal"), stab(-0.02)],
  "La enmienda 27 y el Jefe de las Fuerzas de Defensa", "The 27th Amendment and the Chief of Defence Forces",
  "En noviembre de 2025 la enmienda 27 crea el cargo de Jefe de las Fuerzas de Defensa, disuelve la presidencia del Comité de Jefes y da inmunidad vitalicia al Mariscal.",
  "In November 2025 the 27th Amendment creates the post of Chief of Defence Forces, dissolves the Joint Chiefs chairmanship and gives the Field Marshal lifetime immunity.",
  avail="date > 2025.11.13", ai=aim(10, (0, "mdr_ai_hist_war_blocked = yes")))
f("M43", [["M40"]], "Generic_Soldier_Aiming" if False else "Generic_Infantry_Training", [MIL], [exp(11)],
  "Academia de Kakul y la NDU", "Kakul Academy and the NDU",
  "La Academia Militar de Kakul (1947) y la Universidad Nacional de Defensa de Islamabad forman a los oficiales; de allí salen cada año unos 1.000 cadetes.",
  "Kakul Military Academy (1947) and the National Defence University in Islamabad train the officers; about 1,000 cadets graduate each year.", ai=14)
f("M44", [["M40"]], "Generic_Intelligence_Gathering", [MIL, POL], [pp(13), stab(0.01)],
  "ISPR y la guerra de narrativas", "ISPR and the Narrative War",
  "El departamento de relaciones públicas de los servicios, dirigido por un general de brigada, produce películas, canciones y comunicados que moldean la opinión pública.",
  "The services' public-relations department, led by a major general, produces films, songs and statements that shape public opinion.",
  avail="date > 2008.1.1", ai=14)
f("M45", [["M40"]], "Generic_Female_Commander" if False else "Generic_Transport_Aircraft", [MIL, STA], [stab(0.02), pp(11)],
  "Cascos azules: segundo mayor contribuyente", "Blue Helmets: Second-Largest Contributor",
  "Con más de 6.000 efectivos en el Congo, Sudán, Sudán del Sur y la República Centroafricana, Pakistán es uno de los mayores proveedores de tropas de la ONU.",
  "With over 6,000 troops in the Congo, Sudan, South Sudan and the Central African Republic, Pakistan is among the biggest UN troop providers.",
  avail="date > 2002.1.1", ai=16)
f("M46", [["M40"]], "Generic_Crouched_Soldier", [MIL, DIP], [exp(11), stab(0.01)],
  "Ejercicios combinados", "Joint Exercises",
  "Con China los ejercicios Shaheen (aire) y Warrior (tierra), con Turquía Atatürk y con Arabia Saudí Al-Samsaam, más el Aman cada dos años en Karachi con 40 armadas.",
  "With China the Shaheen (air) and Warrior (land) exercises, with Turkey Ataturk and with Saudi Arabia Al-Samsaam, plus Aman every other year in Karachi with 40 navies.",
  avail="date > 2007.2.1", ai=16)

# ---- reform paths ----
f("M50A", [["M2"]], "Generic_Military_Equipment" if False else "Generic_Socialist_Soldier", [MIL, POL], [man(60000), idea("mdr_pak_mass_army"), pp(-11)],
  "Servicio militar obligatorio", "Compulsory Military Service",
  "Pakistán no tiene conscripción y vive de voluntarios; esta rama sería un cambio total: dos años para todo varón de 18 a 25.",
  "Pakistan has no conscription and lives on volunteers; this branch would be a total change: two years for every man aged 18 to 25.",
  mutex=("M50B",), ai=aim(4, (0, "mdr_ai_hist_war_blocked = yes")))
f("M50B", [["M2"]], "focus_generic_buy_guns", [MIL, ARM], [exp(19), idea("mdr_pak_pro_army"), stab(0.02)],
  "Ejército profesional pequeño", "Small Professional Army",
  "Se mantiene el modelo de voluntarios: pagas, tierras agrícolas y la Fundación Fauji.",
  "The volunteer model stays: pay, farm plots and the Fauji Foundation.", mutex=("M50A",), ai=20)

# ---- army rocket command and arms industry ----
f("M60", [["M8", "M36"]], "Generic_Artillery_Barrel", [MIL, ARM], [fx("mdr_pak_arfc"), exp(15)],
  "Comando de la Fuerza de Cohetes del Ejército", "Army Rocket Force Command",
  "El 13 de agosto de 2025 el primer ministro Shehbaz anuncia una nueva fuerza de misiles convencionales bajo el ejército, inspirada en el modelo chino.",
  "On 13 August 2025 Prime Minister Shehbaz announces a new conventional missile force under the army, inspired by the Chinese model.",
  avail="date > 2025.8.13", ai=aim(10, (0, "mdr_ai_hist_war_blocked = yes")))
f("M61", [["M1"]], "Generic_Hammer_Star", [IND, MIL], [build(NPUN, "industrial_complex"), exp(7)],
  "Pakistan Ordnance Factories", "Pakistan Ordnance Factories",
  "El complejo de Wah, en Taxila, fabrica municiones, fusiles G3 y cartuchos para exportación desde 1951.",
  "The Wah complex at Taxila makes ammunition, G3 rifles and export cartridges since 1951.", ai=18)
f("M62", [["M61"]], "Generic_Underground_Factories", [IND, MIL], [build(NPUN, "industrial_complex"), build(SIND, "industrial_complex")],
  "Heavy Industries Taxila y Karachi Shipyard", "Heavy Industries Taxila and Karachi Shipyard",
  "HIT arma tanques y cañones, y el Astillero y Obras de Ingeniería de Karachi (KSEW) construye fragatas y submarinos con casco chino y turco.",
  "HIT builds tanks and guns, and the Karachi Shipyard and Engineering Works (KSEW) builds frigates and submarines on Chinese and Turkish hulls.",
  avail="date > 2005.1.1", ai=18)
f("M63", [["M61", "M21"]], "focus_generic_arms_trade", [IND, ECO, FOR], [money(0.1), pp(11)],
  "Exportación de armas", "Arms Exports",
  "El JF-17 se vende a Myanmar (2018), Nigeria (2021) y Azerbaiyán (2024, unos 1.600 millones de dólares); el Super Mushshak a Turquía, Irak y Nigeria.",
  "The JF-17 sells to Myanmar (2018), Nigeria (2021) and Azerbaijan (2024, about 1.6 billion dollars); the Super Mushshak to Turkey, Iraq and Nigeria.",
  avail="date > 2018.1.1", ai=14)
f("M64", [["M63"]], "Generic_Support_Equipment", [IND, MIL], [exp(11), idea("mdr_pak_gids")],
  "Global Industrial and Defence Solutions", "Global Industrial and Defence Solutions",
  "GIDS, de 2022, reúne firmas de defensa y exportación bajo capital de los servicios.",
  "GIDS, founded in 2022, brings defence and export firms under the services' capital.",
  avail="date > 2022.1.1", ai=10)

# ---- spirits ----
idea_def("mdr_pak_big_army", "army_dominant", {"army_org_factor": 0.02, "conscription": 0.01},
         "El ejército más grande del Islam", "The Largest Army of the Islamic World", "Masa, prestigio y presupuesto.", "Mass, prestige and budget.")
idea_def("mdr_pak_cold_start_response", "army_good_officer", {"army_attack_factor": 0.03, "army_defence_factor": 0.01},
         "Respuesta rápida", "Rapid Response", "Grupos de batalla listos en 48 horas.", "Battlegroups ready within 48 hours.")
idea_def("mdr_pak_defense_depth", "army_good_officer", {"army_defence_factor": 0.04},
         "Defensa en profundidad", "Defence in Depth", "Terreno a cambio de tiempo.", "Ground traded for time.")
idea_def("mdr_pak_ssg", "army_good_officer", {"special_forces_cap": 0.01, "army_org_factor": 0.01},
         "Los Boinas Negras", "The Black Berets", "Tropas de élite entrenadas en Tarbela.", "Elite troops trained at Tarbela.")
idea_def("mdr_pak_f16_embargo", "army_bad_officer", {"air_attack_factor": -0.03},
         "Embargo Pressler", "Pressler Embargo", "Aviones pagados y retenidos.", "Aircraft paid for and held back.")
idea_def("mdr_pak_small_navy", "army_bad_officer", {"naval_morale_factor": -0.02},
         "Una armada pequeña", "A Small Navy", "Pocas unidades para un litoral largo.", "Few ships for a long coast.")
idea_def("mdr_pak_ctf_hunters", "army_good_officer", {"naval_morale_factor": 0.04},
         "Experiencia en el Índico", "Indian Ocean Experience", "Años al mando de fuerzas de tarea.", "Years commanding task forces.")
idea_def("mdr_pak_field_marshal", "army_dominant", {"political_power_gain": 0.05, "stability_factor": -0.01},
         "Un solo jefe", "A Single Chief", "Poder concentrado en el uniforme.", "Power concentrated in the uniform.")
idea_def("mdr_pak_mass_army", "army_dominant", {"conscription": 0.03, "weekly_manpower": 120},
         "Servicio universal", "Universal Service", "Cada hombre en el cuartel.", "Every man in the barracks.")
idea_def("mdr_pak_pro_army", "army_good_officer", {"army_org_factor": 0.02, "training_time_factor": -0.05},
         "Ejército profesional", "Professional Army", "Menos hombres, mejor pagados.", "Fewer men, better paid.")
idea_def("mdr_pak_gids", "generic_civil_support", {"production_speed_buildings_factor": 0.02},
         "Industria de defensa unificada", "Unified Defence Industry", "Una sola cadena de fábricas.", "A single factory chain.")

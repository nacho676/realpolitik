# Richer descriptions (dates, names, places, figures) that replace the first-draft ones. Runs last, inside make_mexico.py.
_BY = {x["id"]: x for x in F}


def D(fid, es, en):
    x = _BY["mdr_mex_" + fid]
    x["des"], x["den"] = es, en


D("P12", "La reforma constitucional de junio de 2008 introduce juicios orales y presunción de inocencia, con ocho años para aplicarla en todo el país. Chihuahua y Nuevo León ya la probaban.",
  "The June 2008 constitutional reform introduces oral trials and presumption of innocence, with eight years to apply it nationwide. Chihuahua and Nuevo León were already testing it.")
D("P14", "Desde la reforma de 1994, la Suprema Corte (11 ministros) resuelve controversias constitucionales y acciones de inconstitucionalidad, y deja de ser una instancia de trámite.",
  "Since the 1994 reform, the Supreme Court (11 justices) rules on constitutional disputes and unconstitutionality actions, and stops being a procedural body.")
D("P26", "La reforma de paridad de 2019 obliga a que mujeres y hombres ocupen la mitad de los cargos. El gabinete de 2018 ya era de paridad y el Congreso de 2021 llegó a 50% de diputadas.",
  "The 2019 parity reform requires women and men to hold half of public posts. The 2018 cabinet was already gender-balanced and the 2021 Congress reached 50% women deputies.")
D("P37A", "Desde 2019 el Fiscal General no depende del presidente: lo propone una terna del Senado y dura nueve años, no seis, para que no coincida con el sexenio.",
  "Since 2019 the Attorney General does not depend on the president: a Senate shortlist proposes the post and the term lasts nine years, not six, so it does not match the presidential term.")
D("E5", "En Jalisco, IBM (desde 1975), Intel (diseño de chips desde 2007), Flextronics y Foxconn forman el llamado Valle del Silicio mexicano. Guadalajara exporta más electrónicos que cualquier ciudad del país.",
  "In Jalisco, IBM (since 1975), Intel (chip design since 2007), Flextronics and Foxconn make up Mexico's so-called Silicon Valley. Guadalajara exports more electronics than any other city in the country.")
D("E8", "La Alianza del Pacífico nace en 2011 con Chile, Colombia y Perú, y se formaliza en 2012 en Cerro Paranal. Elimina aranceles de más del 90% de los productos entre sus miembros.",
  "The Pacific Alliance is born in 2011 with Chile, Colombia and Peru, and is formalised in 2012 at Cerro Paranal. It removes tariffs on over 90% of goods between its members.")
D("E12", "Las remesas pasan de 6.000 millones de dólares en 2000 a un pico de 26.000 en 2007 y a más de 60.000 en 2023, ya mayores que los ingresos por turismo o por petróleo crudo.",
  "Remittances rise from 6 billion dollars in 2000 to a peak of 26 billion in 2007 and over 60 billion in 2023, larger than tourism or crude oil revenue.")
D("E15", "Lázaro Cárdenas, en Michoacán, es el puerto de aguas profundas con la mayor siderúrgica del Pacífico (Las Truchas, hoy ArcelorMittal). Manzanillo, en Colima, mueve más contenedores.",
  "Lázaro Cárdenas, in Michoacán, is the deep-water port with the Pacific's biggest steelworks (Las Truchas, now ArcelorMittal). Manzanillo, in Colima, moves more containers.")
D("E49", "En octubre de 2018 una consulta pública cancela el aeropuerto de Texcoco, con 13 % de avance. El AIFA de Santa Lucía se inaugura el 21 de marzo de 2022 con un costo oficial de unos 100.000 millones de pesos.",
  "In October 2018 a public consultation cancels the Texcoco airport at 13% progress. The AIFA at Santa Lucía opens on 21 March 2022 with an official cost of about 100 billion pesos.")
D("E50", "La guerra comercial de 2018 y 2019 acelera la llegada de plantas asiáticas a Nuevo León y Chihuahua. En 2023 México supera a China como mayor proveedor de bienes de Estados Unidos.",
  "The 2018 and 2019 trade war speeds up the arrival of Asian plants in Nuevo León and Chihuahua. In 2023 Mexico overtakes China as the largest supplier of goods to the United States.")
D("O2", "Cantarell, descubierto en 1976 por el pescador Rudesindo Cantarell, produjo 2,1 millones de barriles diarios en 2004 y cayó a unos 400.000 en 2010. Fue el segundo campo más grande del mundo.",
  "Cantarell, found in 1976 by the fisherman Rudesindo Cantarell, produced 2.1 million barrels a day in 2004 and fell to about 400,000 in 2010. It was the world's second-largest field.")
D("O12", "En 2015 y 2016 las rondas de la Reforma Energética adjudican Zama (Talos Energy, descubierto en 2017 con unos 700 millones de barriles) y Trion (BHP Billiton, asociada a Pemex) en aguas profundas.",
  "In 2015 and 2016 the Energy Reform rounds award Zama (Talos Energy, found in 2017 with about 700 million barrels) and Trion (BHP Billiton, partnered with Pemex) in deep water.")
D("O13", "El gasoducto submarino Sur de Texas–Tuxpan, de 2.600 millones de pies cúbicos diarios, se inaugura en 2019 y duplica el gas importado de Estados Unidos.",
  "The South Texas–Tuxpan undersea pipeline, of 2.6 billion cubic feet a day, opens in 2019 and doubles gas imported from the United States.")
D("O18", "La cascada del Grijalva (Angostura, Chicoasén, Malpaso y Peñitas) aporta miles de MW en Chiapas y Tabasco. Chicoasén II (Manuel Moreno Torres) tiene 2.400 MW.",
  "The Grijalva cascade (Angostura, Chicoasén, Malpaso and Peñitas) contributes thousands of MW in Chiapas and Tabasco. Chicoasén II (Manuel Moreno Torres) has 2,400 MW.")
D("O25", "La refinería Olmeca de Dos Bocas, en Paraíso, Tabasco, se anuncia en 2018 con un presupuesto de 8.000 millones de dólares. Se inaugura en 2022 con meta de 340.000 barriles diarios.",
  "The Olmeca refinery at Dos Bocas, in Paraíso, Tabasco, is announced in 2018 with an 8 billion dollar budget. It opens in 2022 with a target of 340,000 barrels a day.")
D("O32", "Cerro Prieto, en Baja California, tiene unos 720 MW instalados y es una de las mayores plantas geotérmicas del mundo. La CFE la opera desde 1973.",
  "Cerro Prieto, in Baja California, has about 720 MW installed and is one of the biggest geothermal plants in the world. The CFE has run it since 1973.")
D("O36", "Entre el 14 y el 17 de febrero de 2021 una helada deja a 4,5 millones de usuarios sin luz en Texas. México reduce sus importaciones de gas y sufre apagones en el norte.",
  "Between 14 and 17 February 2021 a freeze leaves 4.5 million users without power in Texas. Mexico's gas imports fall and the north suffers blackouts.")
D("O42", "Etileno XXI, de Braskem e Idesa, en Coatzacoalcos, abre en 2016 con una inversión de 5.200 millones de dólares y usa etano importado de Estados Unidos.",
  "Etileno XXI, by Braskem and Idesa in Coatzacoalcos, opens in 2016 with an investment of 5.2 billion dollars and uses ethane imported from the United States.")
D("N11", "El 28 de marzo de 2011 asesinan al hijo del poeta Javier Sicilia en Cuernavaca. Sicilia convoca la Marcha por la Paz de Cuernavaca a la capital, y nace el Movimiento por la Paz con Justicia y Dignidad.",
  "On 28 March 2011 the son of the poet Javier Sicilia is murdered in Cuernavaca. Sicilia calls the Peace March from Cuernavaca to the capital, and the Movement for Peace with Justice and Dignity is born.")
D("N15", "El 19 de enero de 2017, un día antes de la toma de posesión de Trump, Joaquín Guzmán Loera es extraditado a Nueva York. Sus hijos y Ismael Zambada se reparten Sinaloa.",
  "On 19 January 2017, a day before Trump's inauguration, Joaquín Guzmán Loera is extradited to New York. His sons and Ismael Zambada split Sinaloa.")
D("N17", "En febrero de 2013 en Tepalcatepec, Michoacán, limoneros y ganaderos se arman contra los Caballeros Templarios. En seis meses controlan decenas de municipios.",
  "In February 2013 in Tepalcatepec, Michoacán, lime growers and ranchers take up arms against the Knights Templar. Within six months they control dozens of municipalities.")
D("N34", "La Ley General en materia de Desaparición Forzada de 2017 crea la Comisión Nacional de Búsqueda (2018). En mayo de 2022 el registro oficial supera las 100.000 personas desaparecidas.",
  "The 2017 General Law on Forced Disappearance creates the National Search Commission (2018). In May 2022 the official registry passes 100,000 missing persons.")
D("N38", "En noviembre de 2018 la Suprema Corte reitera la jurisprudencia que protege el uso personal del cannabis, y en junio de 2021 declara inconstitucional prohibirlo por completo.",
  "In November 2018 the Supreme Court reiterates the case law that protects personal cannabis use, and in June 2021 it declares an outright ban unconstitutional.")
D("M2", "El Heroico Colegio Militar, fundado en 1823, tiene su sede actual en Tlalpan. Seis cadetes, los Niños Héroes, murieron defendiendo el Castillo de Chapultepec el 13 de septiembre de 1847.",
  "The Heroic Military College, founded in 1823, is now in Tlalpan. Six cadets, the Niños Héroes, died defending Chapultepec Castle on 13 September 1847.")
D("M4", "Todos los jóvenes de 18 años se sortean para el Servicio Militar Nacional, con sábados de instrucción durante un año. Las mujeres pueden inscribirse como voluntarias.",
  "All 18-year-old men draw lots for the National Military Service, with Saturday training for a year. Women may enrol as volunteers.")
D("M29", "La Fuerza Aérea usa unos pocos F-5E Tiger II comprados en 1982, entre los últimos de su tipo, más PC-7 suizos, helicópteros Black Hawk y Mi-17, y aviones de transporte.",
  "The Air Force uses a few F-5E Tiger IIs bought in 1982, among the last of their type, plus Swiss PC-7s, Black Hawk and Mi-17 helicopters, and transport aircraft.")
D("M30", "Los UH-60 Black Hawk de la Iniciativa Mérida y los Mi-17 rusos dan movilidad contra el narco en Sinaloa, Michoacán y Tamaulipas.",
  "The UH-60 Black Hawks of the Mérida Initiative and Russian Mi-17s give mobility against the cartels in Sinaloa, Michoacán and Tamaulipas.")
D("M31", "Los PC-7 suizos, comprados desde 1980, y los T-6C+ Texan II de Estados Unidos son los aviones con que se forman los pilotos de la Fuerza Aérea.",
  "The Swiss PC-7s, bought since 1980, and the US T-6C+ Texan IIs are the aircraft used to train Air Force pilots.")
D("M33", "México compra drones israelíes Hermes 450 y 900 para vigilar la frontera norte, la costa y los campos de enervantes del Triángulo Dorado.",
  "Mexico buys Israeli Hermes 450 and 900 drones to watch the northern border, the coast and the drug-crop fields of the Golden Triangle.")
D("B5", "En 2006 y 2007, Fox y Calderón piden a Washington una reforma migratoria integral. El Senado estadounidense la discute en 2006 y 2013, pero ninguna llega a ser ley.",
  "In 2006 and 2007, Fox and Calderón ask Washington for a comprehensive immigration reform. The US Senate debates it in 2006 and 2013, but neither becomes law.")
D("B9", "En octubre de 2018, unos 7.000 hondureños parten a pie de San Pedro Sula hacia el norte. Otras caravanas llegan en 2019, 2021 y 2022, la mayoría con más de mil personas.",
  "In October 2018, about 7,000 Hondurans set out on foot from San Pedro Sula for the north. More caravans follow in 2019, 2021 and 2022, most with over a thousand people.")
D("B20", "Nuevo Laredo, Tamaulipas, y Laredo, Texas, forman el puerto terrestre más grande de Estados Unidos por valor de comercio. Cada día cruzan miles de camiones.",
  "Nuevo Laredo, Tamaulipas, and Laredo, Texas, form the largest land port in the United States by trade value. Thousands of trucks cross every day.")
D("B21", "Kansas City Southern de México se concesiona en 1997; Ferromex, de Grupo México, es la otra gran concesionaria de carga. En 2023 KCS y Canadian Pacific forman CPKC, con una línea de Canadá a México.",
  "Kansas City Southern de México is granted its concession in 1997; Ferromex, of Grupo México, is the other big freight concessionaire. In 2023 KCS and Canadian Pacific form CPKC, with a line from Canada to Mexico.")
D("B23", "El Tratado de Aguas de 1944 obliga a México a entregar 431,7 millones de m³ anuales del río Bravo y a Estados Unidos 1.850 millones del río Colorado. Los ciclos son de cinco años.",
  "The 1944 Water Treaty requires Mexico to deliver 431.7 million m³ a year from the Rio Grande and the United States to deliver 1.85 billion from the Colorado River. Cycles are five years.")
D("B24", "En septiembre de 2020 los agricultores de Chihuahua toman la presa La Boquilla para frenar entregas a Estados Unidos. La Guardia Nacional interviene y hay un muerto.",
  "In September 2020 Chihuahua farmers occupy the La Boquilla dam to stop deliveries to the United States. The National Guard steps in and one person dies.")
D("B28", "Tapachula, Chiapas, concentra buena parte de las solicitudes de asilo que recibe la COMAR: más de 131.000 en 2021, un récord en la historia del país.",
  "Tapachula, Chiapas, concentrates much of the asylum claims that COMAR receives: over 131,000 in 2021, a record in the country's history.")
D("B30", "La Ley de Migración de mayo de 2011 despenaliza la entrada irregular, crea la visa humanitaria y reconoce derechos a los migrantes sin importar su situación legal.",
  "The May 2011 Migration Law decriminalises irregular entry, creates the humanitarian visa and recognises rights for migrants regardless of legal status.")
D("U9", "En enero de 2017 Trump firma la orden del muro y exige que México lo pague. Peña Nieto cancela su visita a Washington y el peso cae a 22 por dólar.",
  "In January 2017 Trump signs the wall order and demands that Mexico pay for it. Peña Nieto cancels his Washington visit and the peso falls to 22 per dollar.")
D("U10", "López Obrador visita a Trump en la Casa Blanca el 8 de julio de 2020, en su primer viaje al extranjero como presidente, para celebrar la entrada en vigor del T-MEC.",
  "López Obrador visits Trump at the White House on 8 July 2020, his first trip abroad as president, to celebrate the entry into force of the USMCA.")
D("U14", "En febrero de 2025 Trump anuncia aranceles de 25% a México, los suspende un mes tras una llamada con Sheinbaum y los mantiene para bienes fuera del T-MEC.",
  "In February 2025 Trump announces 25% tariffs on Mexico, suspends them for a month after a call with Sheinbaum and keeps them for goods outside the USMCA.")
D("U15", "El T-MEC establece una revisión conjunta el 1 de julio de 2026, a seis años de su entrada en vigor. Cada país decide si renueva por 16 años más.",
  "The USMCA sets a joint review on 1 July 2026, six years after it took force. Each country decides whether to renew for 16 more years.")
D("U20", "En 1964 México es el único país de la OEA que no rompe con La Habana. Desde entonces conserva embajada, vuelos y una relación que Washington tolera.",
  "In 1964 Mexico is the only OAS member that does not break with Havana. Since then it keeps an embassy, flights and a relationship that Washington tolerates.")
D("U32", "El T-MEC se firma el 30 de noviembre de 2018 en Buenos Aires y entra en vigor el 1 de julio de 2020, con reglas de origen para autos más duras y un capítulo laboral.",
  "The USMCA is signed on 30 November 2018 in Buenos Aires and takes force on 1 July 2020, with tougher rules of origin for cars and a labour chapter.")
D("I12", "La reforma de 2013 crea el Servicio Profesional Docente, con evaluaciones obligatorias y concurso para plazas. El SNTE y la CNTE la rechazan; en 2019 se deroga.",
  "The 2013 reform creates the Teaching Professional Service, with mandatory evaluations and competition for posts. The SNTE and CNTE reject it; it is repealed in 2019.")
D("I14", "Las Becas Benito Juárez empiezan en 2019 y llegan a más de 11 millones de becarios desde primaria hasta universidad, con pagos bimestrales de 800 a 1.900 pesos.",
  "The Benito Juárez Scholarships begin in 2019 and reach over 11 million recipients from primary school to university, with bimonthly payments of 800 to 1,900 pesos.")
D("I15", "Jóvenes Construyendo el Futuro (2019) paga 3.600 pesos al mes a aprendices de 18 a 29 años que no estudian ni trabajan. Más de dos millones de jóvenes pasan por él.",
  "Youth Building the Future (2019) pays 3,600 pesos a month to apprentices aged 18 to 29 who neither study nor work. Over two million young people go through it.")
D("I20", "Alfonso Cuarón, Alejandro González Iñárritu y Guillermo del Toro ganan el Oscar a mejor director cuatro veces entre 2014 y 2018, y 'Roma' (2018) gana tres estatuillas.",
  "Alfonso Cuarón, Alejandro González Iñárritu and Guillermo del Toro win the best director Oscar four times between 2014 and 2018, and 'Roma' (2018) takes three statuettes.")
D("I26", "El Infonavit, creado en 1972, financia casas para trabajadores formales con un descuento de 5% del salario. Entre 2000 y 2012 se construyen millones de casas lejos de las ciudades.",
  "The Infonavit, created in 1972, finances homes for formal workers with a 5% payroll deduction. Between 2000 and 2012 millions of homes are built far from the cities.")
D("I29", "El Mecanismo de Protección a Personas Defensoras de Derechos Humanos y Periodistas nace en 2012. Atiende a unas 1.500 personas, pero los asesinatos de reporteros continúan.",
  "The Mechanism to Protect Human Rights Defenders and Journalists is created in 2012. It serves about 1,500 people, but killings of reporters continue.")
D("I33", "La Ley Olimpia, de 2020, nace en Puebla tras el caso de Olimpia Coral Melo. Castiga con hasta seis años de cárcel la difusión de imágenes íntimas sin consentimiento.",
  "The Olimpia Law of 2020, born in Puebla after the case of Olimpia Coral Melo, punishes the spread of intimate images without consent with up to six years in prison.")
D("I37", "Desde octubre de 2020 los alimentos con exceso de calorías, azúcares, grasas o sodio llevan octágonos negros de advertencia. México tiene una de las tasas de obesidad infantil más altas.",
  "Since October 2020 foods with excess calories, sugar, fat or sodium carry black warning octagons. Mexico has one of the world's highest childhood obesity rates.")
D("I39", "La alerta sísmica nace en 1991 tras el terremoto de 1985 y suena en la capital 60 a 90 segundos antes de que llegue la onda. Se amplía a Oaxaca, Guerrero y otras ciudades.",
  "The seismic alert is born in 1991 after the 1985 quake and sounds in the capital 60 to 90 seconds before the wave arrives. It spreads to Oaxaca, Guerrero and other cities.")

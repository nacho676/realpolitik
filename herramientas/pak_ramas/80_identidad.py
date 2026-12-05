# Branch I: identity, religion, minorities, women, education, culture and sport.

event(11, "GFX_generic_labor_crowd", "Karsaz: el regreso de Benazir", "Karsaz: Benazir's Return",
      "El 18 de octubre de 2007 Benazir Bhutto vuelve a Karachi tras ocho años de exilio. Dos bombas en el convoy de Karsaz matan a más de 140 personas, ella sale ilesa. Pide ayuda internacional para investigar.",
      "On 18 October 2007 Benazir Bhutto returns to Karachi after eight years in exile. Two bombs on the Karsaz convoy kill over 140 people; she is unhurt. She asks for an international investigation.",
      [dict(es="Garantizar su seguridad.", en="Guarantee her security.", eff=["add_stability = 0.01", "add_political_power = -7"], ai=6),
       dict(es="Limitarse a la policía local.", en="Leave it to the local police.", eff=["add_stability = -0.03", "add_political_power = 7"], ai=3)])
event(12, "GFX_generic_labor_crowd", "Malala Yousafzai", "Malala Yousafzai",
      "El 9 de octubre de 2012 un pistolero del TTP dispara a una colegiala de 15 años en un autobús de Mingora, Swat, por pedir educación para las niñas. El país se divide entre el repudio y las teorías de conspiración.",
      "On 9 October 2012 a TTP gunman shoots a 15-year-old schoolgirl on a bus in Mingora, Swat, for demanding education for girls. The country splits between outrage and conspiracy theories.",
      [dict(es="Condenar el ataque y reforzar escuelas.", en="Condemn the attack and reinforce schools.", eff=["add_stability = 0.02", "add_political_power = -9", "add_war_support = 0.02"], ai=7),
       dict(es="Restar importancia al caso.", en="Play it down.", eff=["add_stability = -0.03", "add_political_power = 5"], ai=2)])
event(13, "GFX_generic_islamic_rally", "Asia Bibi", "Asia Bibi",
      "El 31 de octubre de 2018 la Corte Suprema absuelve a Asia Bibi, condenada a muerte por blasfemia desde 2010. El TLP bloquea las ciudades y amenaza a los jueces.",
      "On 31 October 2018 the Supreme Court acquits Asia Bibi, sentenced to death for blasphemy since 2010. The TLP blocks the cities and threatens the judges.",
      [dict(es="Sostener el fallo.", en="Stand by the ruling.", eff=["add_stability = -0.04", "add_political_power = 13"], ai=6),
       dict(es="Pactar con el TLP.", en="Strike a deal with the TLP.", eff=["add_stability = 0.01", "add_political_power = -13"], ai=4)])
event(14, "GFX_CAN_terror_in_capital", "Dos mezquitas de Lahore", "Two Mosques in Lahore",
      "El 28 de mayo de 2010 atacantes armados asaltan dos mezquitas ahmadíes en Garhi Shahu y Model Town: 86 muertos. La comunidad ahmadí, declarada no musulmana en 1974, pide protección.",
      "On 28 May 2010 gunmen storm two Ahmadi mosques in Garhi Shahu and Model Town: 86 dead. The Ahmadi community, declared non-Muslim in 1974, asks for protection.",
      [dict(es="Dar custodia a sus templos.", en="Guard their places of worship.", eff=["add_stability = 0.01", "add_political_power = -9"], ai=5),
       dict(es="Dejar el asunto a la provincia.", en="Leave it to the province.", eff=["add_stability = -0.02", "add_political_power = 5"], ai=4)])
event(15, "GFX_CAN_terror_in_capital", "Quetta: la comunidad hazara", "Quetta: the Hazara Community",
      "En enero y febrero de 2013 dos atentados con bombas matan a casi 200 hazaras chiíes en Quetta. Los familiares se niegan a enterrar a sus muertos hasta que el ejército asuma la seguridad.",
      "In January and February of 2013 two bomb attacks kill nearly 200 Shia Hazaras in Quetta. Families refuse to bury their dead until the army takes over security.",
      [dict(es="Entregar la seguridad al ejército.", en="Hand security to the army.", eff=["add_stability = 0.02", "add_political_power = -9", "army_experience = 7"], ai=6),
       dict(es="Mantener a la policía provincial.", en="Keep the provincial police.", eff=["add_stability = -0.03"], ai=3)])
event(16, "GFX_generic_labor_crowd", "El corredor de Kartarpur", "The Kartarpur Corridor",
      "El 9 de noviembre de 2019 se abre el corredor de Kartarpur: los sijes indios cruzan sin visa los cuatro kilómetros hasta el santuario de Guru Nanak.",
      "On 9 November 2019 the Kartarpur Corridor opens: Indian Sikhs cross the four kilometres to Guru Nanak's shrine without a visa.",
      [dict(es="Abrirlo sin condiciones.", en="Open it unconditionally.", eff=["add_stability = 0.02", "add_political_power = 11", "if = { limit = { country_exists = RAJ } RAJ = { add_opinion_modifier = { target = ROOT modifier = mdr_pak_rel_15 } } }"], ai=6),
       dict(es="Exigir una cuota por peregrino.", en="Charge a fee per pilgrim.", eff=["add_political_power = 7"], ai=3)])

f("I1", [], "Generic_Religious_Unity", [POL, STA], [idea("mdr_pak_ideology_state"), pp(11)],
  "La ideología de Pakistán", "The Ideology of Pakistan",
  "Un país hecho en nombre del islam en 1947, con 97% de musulmanes en 2000; el sentido del Estado pasa por la resolución de Objetivos de 1949 y el discurso de Jinnah del 11 de agosto de 1947.",
  "A country made in the name of Islam in 1947, 97% Muslim in 2000; the meaning of the state runs through the 1949 Objectives Resolution and Jinnah's 11 August 1947 speech.",
  ai=36, cost=5)
f("I2", [["I1"]], "Generic_Cult_of_Reason" if False else "Focus_Parliament_Constitution", [POL], [idea("mdr_pak_sharia_courts"), pp(11)],
  "El Tribunal Federal de la Sharía", "The Federal Shariat Court",
  "Creado en 1980 con ocho jueces, puede declarar una ley contraria al islam: el 28 de abril de 2022 decide que el interés bancario es riba, y da hasta 2027 para eliminarlo.",
  "Created in 1980 with eight judges, it can strike a law as un-Islamic: on 28 April 2022 it rules bank interest to be riba, and sets 2027 as the deadline to end it.", ai=18)
f("I3", [["I2"]], "islam_laws", [POL, ECO], [fx("mdr_pak_riba_decision")],
  "El fallo del riba", "The Riba Ruling",
  "La Corte decidió el 28 de abril de 2022 que el sistema de interés es contrario al islam; el gobierno apeló y el Banco Estatal pasa a una hoja de ruta bancaria islámica.",
  "The Court ruled on 28 April 2022 that interest is un-Islamic; the government appealed and the State Bank moves to an Islamic-banking roadmap.",
  avail="date > 2022.4.28", ai=12)
f("I10A", [["I1"]], "Generic_Piety", [POL, INT], [idea("mdr_pak_sharia_state"), party(P_JI, 0.05), stab(-0.02), pp(-11)],
  "Estado islámico confesional", "Confessional Islamic State",
  "La línea de Zia: Hudood, 'islamización' de bancos, justicia y escuela. El camino elegido por la Jamaat-e-Islami y el JUI.",
  "The Zia line: Hudood, Islamised banks, courts and schools. The path favoured by the Jamaat-e-Islami and the JUI.",
  mutex=("I10B", "I10C"), ai=aim(8, (0, "mdr_ai_hist_war_blocked = yes")))
f("I10B", [["I1"]], "Generic_Liberalism" if False else "Generic_Public_Works", [POL, STA], [idea("mdr_pak_enlightened_moderation"), stab(0.03), pp(11)],
  "Moderación ilustrada", "Enlightened Moderation",
  "Musharraf lo plantea en 2004: un islam abierto, mujeres en el parlamento, medios privados y mano dura con los militantes.",
  "Musharraf frames it in 2004: an open Islam, women in parliament, private media and a hard hand on militants.",
  mutex=("I10A", "I10C"), avail="date > 2004.6.1", ai=22)
f("I10C", [["I1"]], "Generic_Liberty_Calling", [POL, STA], [idea("mdr_pak_pluralist_state"), stab(0.02), pp(-11), party(P_PMLN, 0.02), party(P_PPP, 0.02)],
  "Estado civil y pluralista", "Civil Pluralist State",
  "El camino del discurso de Jinnah: ninguna religión se impone a las demás, el Estado no pregunta a nadie por su fe. Sin consenso en el Parlamento ni en el ejército.",
  "The path of Jinnah's speech: no religion is imposed on others, the state asks nobody about faith. No consensus in Parliament or the army.",
  mutex=("I10A", "I10B"), ai=aim(6, (0, "mdr_ai_hist_war_blocked = yes")))
f("I11", [["I10B"]], "Generic_Working_Women", [POL, STA], [fx("mdr_pak_women_seats"), pp(11)],
  "60 bancas para mujeres", "Sixty Seats for Women",
  "El Marco Legal de 2002 reserva 60 bancas de la Asamblea Nacional (17% del total) para mujeres, elegidas por listas de partido, y 33% de los consejos locales.",
  "The 2002 Legal Framework Order reserves 60 National Assembly seats (17% of the total) for women, chosen by party lists, and 33% of local councils.",
  avail="date > 2002.10.1", ai=16)
f("I12", [["I11"]], "Generic_Female_Spies" if False else "focus_generic_childcare", [POL, STA], [stab(0.02), pp(9)],
  "La ley de protección de la mujer", "The Women's Protection Act",
  "En diciembre de 2006 se reforman las leyes Hudood: la violación ya no exige cuatro testigos varones y el adulterio sale del Código Penal.",
  "In December 2006 the Hudood laws are reformed: rape no longer needs four male witnesses and adultery leaves the Penal Code.",
  avail="date > 2006.12.1", ai=14)
f("I13", [["I12"]], "Generic_Execution" if False else "focus_generic_court", [POL, INT], [stab(0.02), pp(9)],
  "Crímenes de honor: ley de 2016", "Honour Crimes: the 2016 Law",
  "En octubre de 2016 el Parlamento cierra la puerta del perdón familiar: el asesinato por honor se castiga con cadena perpetua, aunque la familia perdone. Qandeel Baloch, asesinada ese julio, aceleró el voto.",
  "In October 2016 Parliament shuts the door on family pardon: honour killing carries life in prison even if the family forgives. Qandeel Baloch, killed that July, sped the vote.",
  avail="date > 2016.10.6", ai=14)
f("I14", [["I12"]], "Generic_Woman2" if False else "Generic_Woman", [POL, INT], [stab(0.02), pp(7)],
  "La ley contra el ácido (2011)", "The Acid Crimes Law (2011)",
  "En diciembre de 2011 se endurecen las penas por ataques con ácido, con un mínimo de 14 años y multa; el 90% de las víctimas son mujeres.",
  "In December 2011 penalties for acid attacks are tightened, with a 14-year minimum and a fine; about 90% of victims are women.",
  avail="date > 2011.12.1", ai=12)
f("I15", [["I11"]], "Generic_Transport_Helicopter" if False else "Generic_Child_Soldiers" if False else "focus_generic_university_1", [POL, STA],
  [stab(0.01), pp(9), fx("mdr_pak_transgender_act")],
  "La ley de personas transgénero (2018)", "The Transgender Persons Act (2018)",
  "Pakistán reconoce legalmente la identidad de género autopercibida en mayo de 2018; el Tribunal Federal de la Sharía la discute en 2022 y 2023.",
  "Pakistan legally recognises self-perceived gender identity in May 2018; the Federal Shariat Court takes it up in 2022 and 2023.",
  avail="date > 2018.5.9", ai=10)

# ---- religion and politics ----
f("I20", [["I10A", "I10B", "I10C"]], "Generic_Religious_Unity", [POL, INT], [idea("mdr_pak_sectarian_balance"), pp(11)],
  "Las corrientes del islam pakistaní", "Currents of Pakistani Islam",
  "Barelvis (alrededor de 50%), deobandíes (unos 25%), ahl-e-hadith y chiíes (de 15% a 20%) rezan en las mismas ciudades; el Estado debe elegir a quién escuchar.",
  "Barelvis (about 50%), Deobandis (about 25%), Ahl-e-Hadith and Shias (15 to 20%) pray in the same cities; the state must choose whom to hear.", ai=22)
f("I21", [["I20"]], "Generic_Cult_of_Washington" if False else "islamic_organization", [POL, STA], [idea("mdr_pak_sufi_council"), stab(0.02), pp(7)],
  "El Consejo Sufí Nacional", "The National Sufi Council",
  "En 2005 la PML-Q y Chaudhry Shujaat crean el Consejo Sufí para contrapesar al islam deobandí: santuarios, urs y música qawwali con apoyo estatal.",
  "In 2005 the PML-Q and Chaudhry Shujaat create the Sufi Council to counterweigh Deobandi Islam: shrines, urs and qawwali music with state support.",
  avail="date > 2005.1.1", ai=14)
f("I22", [["I20"]], "Generic_Policeman", [INT, STA], [fx("mdr_pak_muharram_security"), stab(0.02)],
  "Seguridad de Muharram", "Muharram Security",
  "Cada año el ejército y los Rangers protegen las procesiones de Ashura en Karachi, Quetta, Parachinar y Kurram, con cortes de celulares.",
  "Every year the army and the Rangers protect the Ashura processions in Karachi, Quetta, Parachinar and Kurram, with mobile-phone shutdowns.", ai=16)
f("I23", [["I22"]], "Generic_Execution" if False else "Generic_Religious_Unity", [POL, INT], [ev("mdr_pak.15"), stab(0.02), pp(-9)],
  "Hazara: la causa de Quetta", "Hazara: the Quetta Cause",
  "Más de 2.000 hazaras han muerto desde 2001 en Quetta; las ejecuciones de Lashkar-e-Jhangvi y los controles de las avenidas Hazara y Marriabad siguen.",
  "More than 2,000 Hazaras have died in Quetta since 2001; Lashkar-e-Jhangvi hangings and checkpoints on Hazara Town and Marriabad roads continue.",
  avail="date > 2013.2.17", ai=12)
f("I24", [["I20"]], "Generic_Cottonmouth" if False else "Generic_Iconoclasts" if False else "islamic_college", [POL, INT], [stab(-0.01), pp(-7), fx("mdr_pak_ahmadi_law")],
  "La ley de los ahmadíes", "The Ahmadi Laws",
  "La segunda enmienda de 1974 los declara no musulmanes y la Ordenanza XX de 1984 les prohíbe llamarse musulmanes: la ley que más críticas recibe de la ONU.",
  "The 1974 second amendment declares them non-Muslim and Ordinance XX of 1984 forbids them to call themselves Muslim: the law drawing most UN criticism.", ai=10)
f("I25", [["I20"]], "Generic_Intelligence_Gathering" if False else "Generic_Soldiers_Defense" if False else "Generic_Cult_of_Reason" if False else "ban_quran", [POL, INT], [pp(-11), stab(-0.02)],
  "La ley de blasfemia", "The Blasphemy Law",
  "Las secciones 295-B y 295-C del Código Penal (1982 y 1986) prevén cadena perpetua o muerte; más de 1.500 casos desde 1987 y decenas de linchamientos.",
  "Sections 295-B and 295-C of the Penal Code (1982 and 1986) set life or death; more than 1,500 cases since 1987 and dozens of lynchings.", ai=10)
f("I26", [["I25"]], "Generic_Political_Killing" if False else "Generic_Female_Commander", [POL, INT], [ev("mdr_pak.13"), stab(-0.01)],
  "El caso de Asia Bibi", "The Asia Bibi Case",
  "Cristiana de Punjab, condenada a muerte en 2010, absuelta el 31 de octubre de 2018: simboliza el límite entre la ley y la calle.",
  "A Christian from Punjab, sentenced to death in 2010 and acquitted on 31 October 2018: she symbolises the line between law and street.",
  avail="date > 2018.10.31", ai=10)
f("I27", [["I24"]], "Generic_Terrorist_Cell" if False else "Generic_CIWS" if False else "focus_generic_conspiracy", [POL, INT], [ev("mdr_pak.14"), stab(-0.01)],
  "Los templos ahmadíes de Lahore", "The Ahmadi Places in Lahore",
  "El 28 de mayo de 2010 dos mezquitas son asaltadas; el gobierno de Punjab discute con Islamabad quién protege a las minorías.",
  "On 28 May 2010 two mosques are stormed; the Punjab government argues with Islamabad over who protects minorities.",
  avail="date > 2010.5.28", ai=10)
f("I28", [["I20"]], "Generic_Red_Crescent", [POL, STA], [fx("mdr_pak_minorities_commission"), stab(0.02)],
  "Comisión Nacional de Minorías (2020)", "National Commission for Minorities (2020)",
  "Los cristianos (2%), hindúes (1,6%, concentrados en Sindh) y sijes tienen tres cupos de escaños y una comisión propia desde mayo de 2020.",
  "Christians (2%), Hindus (1.6%, mostly in Sindh) and Sikhs hold quota seats and a commission of their own since May 2020.",
  avail="date > 2020.5.1", ai=12)
f("I29", [["I28"]], "Generic_Taj_Mahal", [POL, DIP], [ev("mdr_pak.16"), pp(7)],
  "Kartarpur y los sijes", "Kartarpur and the Sikhs",
  "El santuario de Guru Nanak, a cuatro kilómetros de la frontera india, abre su corredor en noviembre de 2019; Panja Sahib y Nankana Sahib atraen a 100.000 peregrinos al año.",
  "Guru Nanak's shrine, four kilometres from the Indian border, opens its corridor in November 2019; Panja Sahib and Nankana Sahib draw 100,000 pilgrims a year.",
  avail="date > 2019.11.9", ai=12)

# ---- education and economy of the faith ----
f("I30", [["I1"]], "focus_generic_university_2", [RES, STA], [idea("mdr_pak_literacy_gap"), pp(7)],
  "Una escuela que no llega", "A School That Does Not Reach",
  "En 2000 la alfabetización ronda 45% y alrededor de 25 millones de niños están fuera del aula: el gasto en educación es de 2% del PIB.",
  "In 2000 literacy hovers near 45% and some 25 million children are out of the classroom: education spending is 2% of GDP.", ai=24)
f("I31", [["I30"]], "focus_generic_university_3", [RES], [tb("mdr_pak_hec", "information_technology", 0.5, 1), money(-0.05), pp(11)],
  "Comisión de Educación Superior", "Higher Education Commission",
  "En septiembre de 2002 Atta-ur-Rahman funda la HEC; el gasto en universidades se multiplica por 20 en una década y las matrículas pasan de 135.000 a 1,2 millones.",
  "In September 2002 Atta-ur-Rahman founds the HEC; university spending multiplies twentyfold in a decade and enrolment goes from 135,000 to 1.2 million.",
  avail="date > 2002.9.1", ai=18)
f("I32", [["I31"]], "Generic_Digital_Agriculture" if False else "Generic_Socialist_Man" if False else "Generic_Public_Works" if False else "Generic_Working_Class_Family" if False else "focus_generic_university_1", [RES, INT], [tb("mdr_pak_nust", "information_technology", 0.5, 1), pp(9)],
  "NUST y las universidades técnicas", "NUST and the Technical Universities",
  "La Universidad Nacional de Ciencias y Tecnología (Islamabad), GIKI y las ingenierías de Lahore forman a unos 25.000 ingenieros por año.",
  "The National University of Sciences and Technology (Islamabad), GIKI and Lahore's engineering colleges train about 25,000 engineers a year.",
  avail="date > 2005.1.1", ai=14)
f("I33", [["I30"]], "Generic_Public_Works" if False else "Generic_Iconoclasts" if False else "Generic_Soldier_Aiming" if False else "aid_quran", [RES, STA], [fx("mdr_pak_snc"), stab(-0.01)],
  "El Currículo Único Nacional", "The Single National Curriculum",
  "Desde 2020 el gobierno de Imran Khan impone un solo plan para escuelas públicas, privadas y madrasas, con más contenido religioso y Urdu: críticos temen la uniformidad.",
  "From 2020 Imran Khan's government imposes one plan on public, private and madrasa schools, with more religious content and Urdu: critics fear uniformity.",
  avail="date > 2020.8.16", ai=10)
f("I34", [["I30"]], "Generic_Red_Cross", [STA, INT], [stab(0.02), money(-0.04)],
  "Educación de las niñas", "Girls' Education",
  "Más de 13 millones de niñas están fuera de la escuela en 2022; el programa de becas Waseela-e-Taleem paga a las familias que las mantienen en clase.",
  "Over 13 million girls are out of school in 2022; the Waseela-e-Taleem scholarship pays families that keep them in class.",
  avail="date > 2012.10.9", ai=14)
f("I35", [["I30"]], "Generic_Loadsamoney", [ECO, INT], [fx("mdr_pak_islamic_banking"), money(0.04)],
  "Banca islámica: Meezan", "Islamic Banking: Meezan",
  "El Banco Meezan abre en 2002 como primer banco islámico completo y, con el empuje del Banco Estatal, la banca islámica pasa de 0 a más de 20% de los depósitos en dos décadas.",
  "Meezan Bank opens in 2002 as the first full Islamic bank and, with State Bank backing, Islamic banking goes from 0 to over 20% of deposits in two decades.",
  avail="date > 2002.9.1", ai=14)
f("I36", [["I35", "I3"]], "Generic_Piety", [ECO, POL], [money(-0.06), stab(-0.02), idea("mdr_pak_riba_free")],
  "Economía sin interés", "An Interest-Free Economy",
  "El Tribunal exige el fin del riba en 2027: el Estado emite sukuk y convierte la deuda interna, con un costo fiscal grande y riesgo para el programa del FMI.",
  "The Court demands an end to riba by 2027: the state issues sukuk and converts domestic debt, at big fiscal cost and risk to the IMF programme.",
  avail="date > 2022.4.28", ai=aim(6, (0, "mdr_ai_hist_war_blocked = yes")))

# ---- culture, media and sport ----
f("I40", [["I1"]], "Generic_Cincinnatus" if False else "Generic_Hedonism" if False else "Generic_Big_Ben02" if False else "Generic_Liberty_Calling" if False else "Generic_Crown_Box" if False else "Generic_Sun_Tzu" if False else "focus_generic_democratic_asia", [POL, STA], [stab(0.02), pp(7)],
  "Cinco naciones, un idioma nacional", "Five Nations, One National Language",
  "El urdu lo habla como primera lengua menos de 10% de la población, pero cohesiona a 230 millones de punjabíes, pastunes, sindíes, baluches y muhajires.",
  "Urdu is the first language of under 10% of the population, yet it binds 230 million Punjabis, Pashtuns, Sindhis, Baloch and muhajirs.", ai=18)
f("I41", [["I40"]], "Generic_Hedonism" if False else "Generic_Big_Ben02" if False else "Generic_Crown_Box" if False else "Generic_Veggies" if False else "Generic_Female_Commander", [POL, STA], [stab(0.02), pp(7)],
  "Cricket: el deporte nacional", "Cricket: the National Sport",
  "El Mundial de 1992 sigue siendo un acto de identidad nacional; el 3 de marzo de 2009 hombres armados atacan en Lahore el autobús de Sri Lanka y el país queda 10 años sin partidos internacionales de Test.",
  "The 1992 World Cup remains an act of national identity; on 3 March 2009 gunmen attack the Sri Lankan team bus in Lahore and the country goes ten years without home Tests.",
  avail="date > 2009.3.3", ai=14)
f("I42", [["I41"]], "Generic_Hedonism" if False else "Generic_Pyramid" if False else "Generic_Sun_Tzu" if False else "focus_generic_democratic_asia" if False else "Generic_Crown_Kaiser", [POL, ECO], [stab(0.02), money(0.04)],
  "La Pakistan Super League", "The Pakistan Super League",
  "Desde febrero de 2016 la PSL, jugada primero en Dubái y desde 2017 en Lahore y Karachi, devuelve a los grandes jugadores del mundo; el país es sede de la Copa de Campeones de 2025.",
  "Since February 2016 the PSL, played first in Dubai and from 2017 in Lahore and Karachi, brings back the world's stars; the country hosts the 2025 Champions Trophy.",
  avail="date > 2016.2.4", ai=14)
f("I43", [["I40"]], "Generic_Veggies" if False else "Generic_Female_Spies" if False else "television" if False else "Generic_Communist_Propaganda02" if False else "Generic_Socialist_Propaganda" if False else "Focus_Generic_Consumer_Goods", [POL, STA], [pp(7), stab(0.01)],
  "Dramas y Coke Studio", "Dramas and Coke Studio",
  "Los seriales de la tarde y Coke Studio (2008) exportan la música y la lengua a India, Medio Oriente y la diáspora; Khuda Kay Liye (2007) y Bol (2011) reabren el cine.",
  "Evening serials and Coke Studio (2008) export music and language to India, the Middle East and the diaspora; Khuda Kay Liye (2007) and Bol (2011) reopen cinema.",
  avail="date > 2008.6.1", ai=12)
f("I44", [["I40"]], "Generic_Public_Works", [ECO, INT], [money(0.06), stab(0.02), build(GB, "infrastructure")],
  "Turismo en el Karakórum", "Tourism in the Karakoram",
  "K2, Hunza, Skardu y los valles de Swat: 1,9 millones de visitantes extranjeros en 2018 antes de la visa electrónica para 175 países.",
  "K2, Hunza, Skardu and the Swat valleys: 1.9 million foreign visitors in 2018 before the e-visa for 175 countries.",
  avail="date > 2018.4.1", ai=14)
f("I45", [["I40"]], "Generic_Hammer_Star" if False else "focus_generic_democratic_asia", [POL, STA], [pp(9), stab(0.02), ev("mdr_pak.11")],
  "El regreso de Benazir", "Benazir Returns",
  "Octubre de 2007: Benazir vuelve del exilio tras negociar con Musharraf un perdón de causas (NRO) y paga el precio en Karsaz.",
  "October 2007: Benazir returns from exile after negotiating a case pardon (NRO) with Musharraf, and pays the price at Karsaz.",
  avail="date > 2007.10.18", ai=12)
f("I46", [["I34"]], "Generic_Woman" if False else "Generic_Female_Spies" if False else "Generic_Working_Women", [STA, POL], [ev("mdr_pak.12"), stab(0.01)],
  "El caso Malala", "The Malala Case",
  "Malala Yousafzai gana el Nobel de la Paz en 2014, a los 17 años, la persona más joven en recibirlo; en su país el debate continúa.",
  "Malala Yousafzai wins the Nobel Peace Prize in 2014 at 17, the youngest recipient; at home the debate continues.",
  avail="date > 2012.10.9", ai=10)

# ---- spirits ----
idea_def("mdr_pak_ideology_state", "generic_civil_support", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "Estado ideológico", "Ideological State", "El islam como pegamento nacional.", "Islam as national glue.")
idea_def("mdr_pak_sharia_courts", "generic_repression", {"political_power_gain": 0.02, "stability_factor": -0.01},
         "Tribunales islámicos", "Islamic Courts", "Doble sistema de leyes.", "A double system of laws.")
idea_def("mdr_pak_sharia_state", "generic_repression", {"political_power_gain": -0.03, "stability_factor": -0.02, "war_support_factor": 0.04},
         "Estado confesional", "Confessional State", "La ley islámica en todo el sistema.", "Islamic law across the system.")
idea_def("mdr_pak_enlightened_moderation", "generic_civil_support", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "Moderación ilustrada", "Enlightened Moderation", "Una religión abierta al mundo.", "A religion open to the world.")
idea_def("mdr_pak_pluralist_state", "generic_civil_support", {"stability_factor": 0.02, "political_power_gain": -0.01},
         "Estado pluralista", "Pluralist State", "Todas las religiones por igual.", "All religions equal.")
idea_def("mdr_pak_sectarian_balance", "generic_civil_unrest", {"stability_factor": -0.02},
         "Equilibrio sectario", "Sectarian Balance", "Un Estado entre cinco corrientes.", "A state between five currents.")
idea_def("mdr_pak_sufi_council", "generic_civil_support", {"stability_factor": 0.02},
         "Consejo Sufí", "Sufi Council", "Santuarios como contrapeso.", "Shrines as a counterweight.")
idea_def("mdr_pak_literacy_gap", "generic_civil_unrest", {"political_power_gain": -0.02, "research_speed_factor": -0.03},
         "Brecha de alfabetización", "Literacy Gap", "Mitad de la población sin escuela.", "Half the population out of school.")
idea_def("mdr_pak_riba_free", "generic_civil_unrest", {"stability_factor": -0.01, "consumer_goods_factor": -0.02},
         "Economía sin interés", "Interest-Free Economy", "Finanzas bajo la sharía.", "Finance under Sharia.")

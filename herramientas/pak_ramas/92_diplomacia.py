# Branch D: foreign policy and the diaspora (the US, China, the Gulf, Iran, Turkey, Russia, the UN and the 8 million abroad).

event(20, "GFX_generic_soldiers", "Salala: veinticuatro soldados", "Salala: Twenty-Four Soldiers",
      "En la noche del 26 de noviembre de 2011 aviones de la OTAN matan a 24 soldados pakistaníes en el puesto de Salala, en la frontera con Afganistán. El país rompe con Washington.",
      "On the night of 26 November 2011 NATO aircraft kill 24 Pakistani soldiers at the Salala post on the Afghan border. The country breaks with Washington.",
      [dict(es="Cerrar las rutas de abastecimiento de la OTAN.", en="Close NATO's supply routes.", eff=["add_war_support = 0.04", "add_stability = 0.01", "add_political_power = 9", "if = { limit = { country_exists = USA } USA = { add_opinion_modifier = { target = ROOT modifier = mdr_pak_rel_neg_15 } } }"], ai=7),
       dict(es="Aceptar disculpas y reabrir.", en="Accept an apology and reopen.", eff=["add_political_power = -9", "add_stability = -0.01", "if = { limit = { country_exists = USA } USA = { add_opinion_modifier = { target = ROOT modifier = mdr_pak_rel_15 } } }"], ai=3)])
event(21, "GFX_generic_labor_crowd", "Yemen: el voto del Parlamento", "Yemen: the Parliament Vote",
      "En marzo de 2015 Arabia Saudí pide tropas, aviones y barcos para la campaña de Yemen. La sesión conjunta del Parlamento decide el 10 de abril.",
      "In March 2015 Saudi Arabia asks for troops, aircraft and ships for the Yemen campaign. Parliament's joint session decides on 10 April.",
      [dict(es="Votar por la neutralidad.", en="Vote for neutrality.", eff=["add_stability = 0.02", "add_political_power = -7", "if = { limit = { country_exists = SAU } SAU = { add_opinion_modifier = { target = ROOT modifier = mdr_pak_rel_neg_15 } } }"], ai=7),
       dict(es="Enviar fuerzas a la frontera saudí.", en="Send forces to the Saudi border.", eff=["add_war_support = 0.02", "add_stability = -0.03", "add_political_power = 7", "if = { limit = { country_exists = SAU } SAU = { add_opinion_modifier = { target = ROOT modifier = mdr_pak_rel_25 } } }"], ai=(1, ["factor = 0 mdr_ai_hist_war_blocked = yes"]))])
event(22, "GFX_generic_soldiers", "Moscú, 24 de febrero de 2022", "Moscow, 24 February 2022",
      "Imran Khan aterriza en Moscú el mismo día en que Rusia invade Ucrania: es la primera visita de un jefe de gobierno pakistaní en 23 años. La prensa occidental ve un error de cálculo.",
      "Imran Khan lands in Moscow on the day Russia invades Ukraine: the first visit by a Pakistani head of government in 23 years. Western press sees a miscalculation.",
      [dict(es="Mantener la visita y el comercio.", en="Keep the visit and the trade.", eff=["add_political_power = 7", "add_stability = -0.01", "if = { limit = { country_exists = RUS } RUS = { add_opinion_modifier = { target = ROOT modifier = mdr_pak_rel_15 } } }"], ai=5),
       dict(es="Cancelar los contratos.", en="Cancel the contracts.", eff=["add_political_power = -7", "if = { limit = { country_exists = USA } USA = { add_opinion_modifier = { target = ROOT modifier = mdr_pak_rel_15 } } }"], ai=3)])
event(23, "GFX_generic_soldiers", "Operación Marg Bar Sarmachar", "Operation Marg Bar Sarmachar",
      "El 16 de enero de 2024 Irán bombardea posiciones de Jaish al-Adl en Panjgur, Baluchistán, y mata a dos niños. Dos días después Pakistán responde en Saravan, Sistán-Baluchistán.",
      "On 16 January 2024 Iran strikes Jaish al-Adl positions in Panjgur, Balochistan, killing two children. Two days later Pakistan answers in Saravan, Sistan-Baluchestan.",
      [dict(es="Responder y cerrar la frontera un tiempo.", en="Answer and close the border for a while.", eff=["add_war_support = 0.04", "add_political_power = 9", "if = { limit = { country_exists = PER } PER = { add_opinion_modifier = { target = ROOT modifier = mdr_pak_rel_neg_15 } } }"], ai=5),
       dict(es="Solo protesta diplomática.", en="A diplomatic protest only.", eff=["add_political_power = -5", "add_stability = 0.01"], ai=3)])
event(24, "GFX_generic_labor_crowd", "El pacto de defensa con Arabia Saudí", "The Saudi Defence Pact",
      "El 17 de septiembre de 2025 Riad e Islamabad firman un Acuerdo Estratégico de Defensa Mutua: una agresión contra uno se considera agresión contra ambos.",
      "On 17 September 2025 Riyadh and Islamabad sign a Strategic Mutual Defence Agreement: aggression against one is treated as aggression against both.",
      [dict(es="Firmarlo.", en="Sign it.", eff=["add_stability = 0.02", "add_political_power = 11", "if = { limit = { country_exists = SAU } SAU = { add_opinion_modifier = { target = ROOT modifier = mdr_pak_rel_50 } } }"], ai=7),
       dict(es="Posponerlo.", en="Delay it.", eff=["add_political_power = -5"], ai=2)])

f("D1", [], "Generic_East_Vs_West" if False else "Generic_Secret_Meeting", [DIP, POL], [idea("mdr_pak_isolation_2000"), pp(11)],
  "Un Estado aislado en 2000", "An Isolated State in 2000",
  "Tras las pruebas de 1998 y el golpe de octubre de 1999 la Commonwealth suspende a Pakistán, EE. UU. aplica sanciones y la deuda externa pasa de los 38.000 millones de dólares.",
  "After the 1998 tests and the October 1999 coup the Commonwealth suspends Pakistan, the US applies sanctions and external debt tops 38 billion dollars.",
  ai=36, cost=5)
f("D2", [["D1"]], "focus_generic_approach_the_west", [DIP], [fx("mdr_pak_rejoin_commonwealth"), pp(9)],
  "El regreso a la Commonwealth", "Return to the Commonwealth",
  "Suspendido en octubre de 1999, readmitido en mayo de 2004, suspendido otra vez durante la emergencia de noviembre de 2007 y readmitido en mayo de 2008.",
  "Suspended in October 1999, readmitted in May 2004, suspended again during the November 2007 emergency and readmitted in May 2008.",
  avail="date > 2004.5.22", ai=14)
f("D3", [["D1"]], "Generic_Outside_Aid", [DIP, ECO], [fx("mdr_pak_mnna"), money(0.1), pp(11)],
  "Aliado principal no OTAN", "Major Non-NATO Ally",
  "Después del 11-S el Congreso levanta sanciones y en junio de 2004 Washington declara a Pakistán aliado principal no OTAN: acceso a ayuda y a equipo militar.",
  "After 9/11 Congress lifts sanctions and in June 2004 Washington names Pakistan a Major Non-NATO Ally: access to aid and military equipment.",
  avail="date > 2004.6.1", ai=22)
f("D4", [["D3"]], "Generic_Loadsamoney", [DIP, ECO], [money(0.11), stab(0.01)],
  "El Fondo de Apoyo a la Coalición", "The Coalition Support Fund",
  "Entre 2002 y 2017 EE. UU. paga a Pakistán 14.500 millones de dólares por sus gastos militares contra Al Qaeda y los talibanes.",
  "Between 2002 and 2017 the US pays Pakistan 14.5 billion dollars for its military costs against al-Qaeda and the Taliban.",
  avail="date > 2005.1.1", ai=16)
f("D5", [["D4"]], "Generic_Political_Killing" if False else "Generic_Submarine_Drone" if False else "Generic_Intelligence_Gathering", [DIP, POL], [pp(-9), stab(-0.01)],
  "Kerry-Lugar-Berman", "Kerry-Lugar-Berman",
  "En octubre de 2009 el Congreso aprueba 7.500 millones de dólares en cinco años con condiciones sobre el control civil del ejército; los generales protestan por la intromisión.",
  "In October 2009 Congress approves 7.5 billion dollars over five years with conditions on civilian control of the military; the generals protest the interference.",
  avail="date > 2009.10.15", ai=12)
f("D6", [["D5"]], "Generic_Soldiers_Defense", [DIP], [ev("mdr_pak.20"), pp(-5)],
  "Salala y las rutas de la OTAN", "Salala and the NATO Routes",
  "Los 24 soldados muertos en Salala (26 de noviembre de 2011) cierran la ruta de suministro a Afganistán siete meses, hasta el 3 de julio de 2012.",
  "The 24 soldiers killed at Salala (26 November 2011) close the supply route into Afghanistan for seven months, until 3 July 2012.",
  avail="date > 2011.11.26", ai=10)
f("D7", [["D6"]], "Generic_Cottonmouth" if False else "Generic_Redraw_Borders", [DIP], [pp(-11), money(-0.06), stab(-0.01)],
  "Trump y el fin de la ayuda", "Trump and the End of Aid",
  "El 1 de enero de 2018 el presidente Trump tuitea que EE. UU. dio 33.000 millones en 15 años y recibió 'mentiras y engaños'; la ayuda de seguridad se suspende.",
  "On 1 January 2018 President Trump tweets that the US gave 33 billion in 15 years and got 'lies and deceit'; security aid is suspended.",
  avail="date > 2018.1.1", ai=10)
f("D8", [["D7"]], "Generic_Intelligence_Gathering" if False else "Generic_Secret_Meeting", [DIP], [pp(9), stab(0.01), money(0.06)],
  "Doha, Biden y la nueva relación", "Doha, Biden and the New Relationship",
  "Imran Khan visita a Trump el 22 de julio de 2019 tras el acuerdo de Doha; con Biden la relación se enfría, aunque en septiembre de 2022 EE. UU. aprueba 450 millones para los F-16.",
  "Imran Khan visits Trump on 22 July 2019 after the Doha deal; under Biden relations cool, though in September 2022 the US approves 450 million for F-16 support.",
  avail="date > 2019.7.22", ai=12)
f("D9", [["D8"]], "Generic_Loadsamoney", [DIP, ECO], [money(0.12), pp(13)],
  "Minerales críticos y aranceles", "Critical Minerals and Tariffs",
  "En julio de 2025 los aranceles estadounidenses a Pakistán bajan de 29% a 19%; el 18 de junio el general Munir almuerza con Trump y se firma un acuerdo de minerales críticos por 500 millones de dólares.",
  "In July 2025 US tariffs on Pakistan fall from 29% to 19%; on 18 June General Munir lunches with Trump and a 500 million dollar critical-minerals deal is signed.",
  avail="date > 2025.7.31", ai=aim(12, (0, "mdr_ai_hist_war_blocked = yes")))
f("D10A", [["D3"]], "focus_generic_democratic_europe", [DIP], [idea("mdr_pak_us_alignment"), money(0.08), pp(-9)],
  "Alianza con Estados Unidos", "Alliance with the United States",
  "La alianza que Ayub firmó en 1954 con SEATO y CENTO: armas, entrenamiento y préstamos de Washington.",
  "The alliance Ayub signed in 1954 with SEATO and CENTO: weapons, training and loans from Washington.",
  mutex=("D10B", "D10C"), ai=aim(12, (0, "date > 2018.1.1")))
f("D10B", [["D1"]], "CHI_pro_china_nko" if False else "CHI_russia_china_equal_partners" if False else "CHI_focus_j10", [DIP], [idea("mdr_pak_china_alignment"), fx("mdr_pak_china_strategic")],
  "Alianza estratégica con China", "Strategic Alliance with China",
  "Desde el tratado de 1963 con Mao: 'más alto que las montañas y más profundo que el océano'. 80% de las importaciones de armas desde 2015.",
  "Since the 1963 treaty with Mao: 'higher than the mountains and deeper than the ocean'. 80% of arms imports since 2015.",
  mutex=("D10A", "D10C"), ai=aim(22, (0, "date < 2012.1.1")))
f("D10C", [["D1"]], "Generic_Cincinnatus" if False else "focus_generic_armed_neutrality", [DIP], [idea("mdr_pak_non_aligned"), stab(0.01), pp(11)],
  "No alineamiento activo", "Active Non-Alignment",
  "Mantener lazos con todos: un pie en Pekín, otro en Washington, y mediación en Teherán y Riad.",
  "Keep ties with everyone: one foot in Beijing, one in Washington, mediation in Tehran and Riyadh.",
  mutex=("D10A", "D10B"), ai=10)

# ---- China ----
f("D11", [["D10B"]], "Generic_Imperial_China_Diplomacy" if False else "CHI_south_chinese_sea", [DIP, ECO], [money(0.07), build(GB, "infrastructure")],
  "La Carretera del Karakórum", "The Karakoram Highway",
  "La carretera de 1.300 km, abierta en 1978, se reconstruye tras el lago de Attabad (2010): une Kashgar con Hasan Abdal y es la artería de la CPEC.",
  "The 1,300 km road, opened in 1978, is rebuilt after the Attabad lake (2010): it joins Kashgar with Hasan Abdal and is the CPEC's artery.",
  avail="date > 2010.6.1", ai=16)
f("D12", [["D11"]], "CHI_xinjiang", [DIP, POL], [pp(11), idea("mdr_pak_uyghur_silence")],
  "Silencio sobre Xinjiang", "Silence on Xinjiang",
  "Pakistán no critica la política de China con los uigures y ha votado en la ONU contra las resoluciones sobre derechos humanos de Pekín.",
  "Pakistan does not criticise China's Uyghur policy and has voted at the UN against human-rights resolutions on Beijing.",
  avail="date > 2017.1.1", ai=12)
f("D13", [["D11"]], "Generic_Support_Equipment", [DIP, MIL], [pp(9), exp(7)],
  "Seguridad de los chinos en Pakistán", "Security for Chinese in Pakistan",
  "En 2016 Pakistán crea la 34.ª División y la 44.ª para custodiar la CPEC; los ataques de 2018, 2021, 2024 (Besham) y el de Karachi en 2022 tensan la relación.",
  "In 2016 Pakistan raises the 34th and 44th Light Divisions to guard the CPEC; the attacks of 2018, 2021, 2024 (Besham) and Karachi in 2022 strain the relationship.",
  avail="date > 2016.1.1", ai=14)
f("D14", [["D12"]], "CHI_pro_china_russia" if False else "Generic_Imperial_China_Diplomacy" if False else "Generic_Naval_Treaty", [DIP], [pp(11)],
  "La OCS: miembro pleno en 2017", "The SCO: Full Member in 2017",
  "Pakistán entra a la Organización de Cooperación de Shanghái en la cumbre de Astaná del 8 de junio de 2017, junto con India, y anfitrió la reunión de jefes de gobierno en octubre de 2024.",
  "Pakistan joins the Shanghai Cooperation Organisation at the Astana summit of 8 June 2017, alongside India, and hosts the heads-of-government meeting in October 2024.",
  avail="date > 2017.6.8", ai=14)

# ---- Gulf, Iran and Turkey ----
f("D20", [["D1"]], "Generic_Arabia", [DIP, ECO], [fx("mdr_pak_saudi_deposit"), money(0.1)],
  "El hermano mayor saudí", "The Saudi Elder Brother",
  "Riad deposita 3.000 millones de dólares en el Banco Estatal en 2018 y otro paquete de 6.200 millones en 2019 (financiamiento de petróleo diferido); 2,6 millones de pakistaníes trabajan allí.",
  "Riyadh deposits 3 billion dollars at the State Bank in 2018 and a 6.2 billion package in 2019 (deferred oil financing); 2.6 million Pakistanis work there.",
  avail="date > 2018.10.1", ai=22)
f("D21", [["D20"]], "Generic_Soldiers_Defense" if False else "Generic_Colonial_Soldier", [DIP, MIL], [exp(9), pp(7)],
  "La coalición islámica contra el terror", "The Islamic Counter-Terrorism Coalition",
  "En enero de 2017 el ex-jefe del ejército Raheel Sharif asume el mando de la coalición de 41 países que lidera Riad; Islamabad aclara que no es una alianza contra Irán.",
  "In January 2017 ex-army chief Raheel Sharif takes command of the 41-country coalition led by Riyadh; Islamabad says it is not an alliance against Iran.",
  avail="date > 2017.1.1", ai=12)
f("D22A", [["D20"]], "Generic_Neutral_Blank" if False else "focus_generic_armed_neutrality", [DIP, POL], [ev("mdr_pak.21"), stab(0.01)],
  "Neutralidad en Yemen", "Neutrality in Yemen",
  "La sesión conjunta del 10 de abril de 2015 pide neutralidad: 'Pakistán no se unirá a una guerra entre musulmanes'. Riad lo recuerda en Abu Dabi y Dubái.",
  "The joint session of 10 April 2015 calls for neutrality: 'Pakistan will not join a war between Muslims'. Riyadh remembers it in Abu Dhabi and Dubai.",
  mutex=("D22B",), avail="date > 2015.4.10", ai=18)
f("D22B", [["D20"]], "Generic_Invasion", [DIP, MIL], [exp(15), idea("mdr_pak_yemen_front"), war_support_up() if False else "add_war_support = 0.03", stab(-0.03)],
  "Tropas a la frontera saudí", "Troops to the Saudi Border",
  "Un contingente de 15.000 hombres guarda el sur de Arabia Saudí frente a Yemen; el ejército discute el costo de entrar en una guerra ajena.",
  "A contingent of 15,000 guards southern Saudi Arabia facing Yemen; the army debates the cost of entering a war that is not its own.",
  mutex=("D22A",), ai=aim(2, (0, "mdr_ai_hist_war_blocked = yes")))
f("D23", [["D20"]], "Generic_Defense_Pact" if False else "Generic_Naval_Treaty" if False else "Generic_Soldier_Aiming", [DIP, MIL], [ev("mdr_pak.24"), pp(9)],
  "El pacto de defensa mutua con Riad", "The Mutual Defence Pact with Riyadh",
  "El 17 de septiembre de 2025 se firma en Riad: ataques a uno son ataques a ambos. India y Washington leen una cláusula implícita sobre la capacidad nuclear.",
  "Signed in Riyadh on 17 September 2025: attacks on one are attacks on both. India and Washington read an implicit clause on nuclear capacity.",
  avail="date > 2025.9.17", ai=aim(14, (0, "mdr_ai_hist_war_blocked = yes")))
f("D24", [["D1"]], "Generic_Taj_Mahal" if False else "Generic_Religious_Unity", [DIP, INT], [fx("mdr_pak_iran_border"), pp(5)],
  "El vecino persa", "The Persian Neighbour",
  "Frontera de 900 km, comercio con Irán por Taftan, peregrinos iraníes a Qom y unos 20% de chiíes pakistaníes; un vecino con el que no se elige.",
  "A 900 km border, trade with Iran through Taftan, pilgrims to Qom and roughly 20% of Pakistanis Shia; a neighbour one does not choose.", ai=22)
f("D25", [["D24"]], "Generic_Soldiers_Defense", [DIP, MIL], [ev("mdr_pak.23"), pp(5)],
  "Marg Bar Sarmachar", "Marg Bar Sarmachar",
  "El 16 y el 18 de enero de 2024 Irán y Pakistán se atacan en la frontera de Baluchistán; en una semana se restablecen los embajadores.",
  "On 16 and 18 January 2024 Iran and Pakistan strike each other on the Balochistan border; within a week ambassadors are restored.",
  avail="date > 2024.1.18", ai=aim(8, (0, "mdr_ai_hist_war_blocked = yes")))
f("D26", [["D1"]], "Generic_Imperial_Eagle" if False else "Generic_Colonial_Army" if False else "Generic_Hammer_Star" if False else "Generic_Crown_Kaiser" if False else "focus_generic_befriend_greece" if False else "focus_generic_conference", [DIP], [fx("mdr_pak_turkey_link"), pp(9)],
  "Turquía y Azerbaiyán: tres hermanos", "Turkey and Azerbaijan: Three Brothers",
  "El Consejo de Cooperación Estratégica de Alto Nivel (2009) y las cumbres trilaterales con Azerbaiyán; Erdoğan habla ante el Parlamento en febrero de 2020 y apoya a Pakistán en Cachemira.",
  "The High-Level Strategic Cooperation Council (2009) and trilateral summits with Azerbaijan; Erdogan addresses Parliament in February 2020 and backs Pakistan on Kashmir.",
  avail="date > 2009.1.1", ai=16)
f("D27", [["D26"]], "Generic_Support_Equipment", [DIP, MIL], [exp(9)],
  "Corbetas, drones y el KAAN", "Corvettes, Drones and the KAAN",
  "Aselsan, Baykar y ASFAT venden a Pakistán corbetas, drones y radares, y Ankara invita a Islamabad a sumar al caza TF-X/KAAN.",
  "Aselsan, Baykar and ASFAT sell Pakistan corvettes, drones and radars, and Ankara invites Islamabad to join the TF-X/KAAN fighter.",
  avail="date > 2018.1.1", ai=12)
f("D28", [["D20", "D26"]], "Generic_Crouched_Soldier" if False else "Generic_Female_Spies" if False else "Generic_Secret_Meeting", [DIP, ECO], [money(0.07), pp(9)],
  "Los Emiratos y Qatar", "The Emirates and Qatar",
  "1,6 millones de pakistaníes viven en los EAU y 150.000 en Qatar; los depósitos emiratíes (2.000 millones) se renuevan cada año y Doha firma el LNG.",
  "1.6 million Pakistanis live in the UAE and 150,000 in Qatar; Emirati deposits (2 billion) roll over every year and Doha signs the LNG deal.",
  avail="date > 2008.1.1", ai=16)

# ---- Russia, the UN, the EU and Bangladesh ----
f("D30", [["D1"]], "Generic_Russian_Partisan" if False else "focus_generic_conference", [DIP, MIL], [fx("mdr_pak_russia_ties")],
  "Rusia: el regreso de Moscú", "Russia: Moscow Returns",
  "El primer viaje de un ministro de defensa ruso a Pakistán en 2014 abre el camino a los 4 Mi-35 (2015), el gasoducto 'Pakistan Stream' (1.100 km) y los ejercicios Druzhba.",
  "The first trip of a Russian defence minister to Pakistan in 2014 opens the way to four Mi-35s (2015), the 1,100 km 'Pakistan Stream' gas pipeline and Druzhba exercises.",
  avail="date > 2014.11.20", ai=14)
f("D31", [["D30"]], "Generic_Soldier_Aiming" if False else "Generic_Intelligence_Gathering" if False else "Generic_Secret_Meeting", [DIP], [ev("mdr_pak.22"), pp(-5)],
  "Imran Khan en Moscú", "Imran Khan in Moscow",
  "El 24 de febrero de 2022 Imran Khan pisa Moscú en el primer día de la invasión de Ucrania, y el cable diplomático de Washington es la 'carta' que él cita cuando cae.",
  "On 24 February 2022 Imran Khan lands in Moscow on the first day of the invasion of Ukraine; the diplomatic cable from Washington becomes the 'cipher' he cites when he falls.",
  avail="date > 2022.2.24", ai=8)
f("D32", [["D1"]], "Generic_Cult_of_Reason" if False else "Generic_Red_Cross", [DIP], [fx("mdr_pak_unsc_seat"), pp(11)],
  "El Consejo de Seguridad", "The Security Council",
  "Miembro no permanente en 2003-04, 2012-13 y 2025-26; Islamabad preside el Consejo en julio de 2025 con un debate sobre 'arreglo pacífico de disputas'.",
  "Non-permanent member in 2003-04, 2012-13 and 2025-26; Islamabad chairs the Council in July 2025 with a debate on 'peaceful settlement of disputes'.",
  avail="date > 2003.1.1", ai=16)
f("D33", [["D32"]], "Generic_Cottonmouth" if False else "islamic_organization", [DIP, POL], [pp(9)],
  "La OCI: la voz de Cachemira", "The OIC: the Voice for Kashmir",
  "Islamabad usa la Organización de Cooperación Islámica para mantener Cachemira en la agenda; la reunión de cancilleres de marzo de 2022 reúne a 40 delegaciones.",
  "Islamabad uses the Organisation of Islamic Cooperation to keep Kashmir on the agenda; the March 2022 foreign ministers' meeting brings 40 delegations.",
  avail="date > 2008.1.1", ai=14)
f("D34", [["D1"]], "focus_generic_democratic_europe" if False else "Generic_Austria_Friend" if False else "Generic_Czech_Friend" if False else "Generic_Maritime" if False else "focus_generic_approach_the_west" if False else "EU_TUR", [DIP, ECO], [money(0.08), pp(7)],
  "SPG+ de la Unión Europea", "The EU's GSP+",
  "Desde el 1 de enero de 2014 las exportaciones textiles pakistaníes entran libres de aranceles en la UE (SPG+), que representa 25% de las ventas externas; la renovación depende de 27 convenios.",
  "From 1 January 2014 Pakistani textile exports enter the EU duty-free under GSP+, which is 25% of external sales; renewal depends on 27 conventions.",
  avail="date > 2014.1.1", ai=14)
f("D35", [["D1"]], "Generic_Redraw_Borders" if False else "Generic_Arabia" if False else "Generic_Female_Spies" if False else "Generic_Outside_Aid", [DIP, POL], [fx("mdr_pak_bangladesh_thaw"), pp(7)],
  "Bangladés: la reconciliación", "Bangladesh: the Reconciliation",
  "Tras la caída de Sheikh Hasina el 5 de agosto de 2024 se abre el comercio marítimo directo (noviembre) y el ministro Dar visita Dhaka en abril de 2025, 53 años después de 1971.",
  "After Sheikh Hasina falls on 5 August 2024 direct sea trade opens (November) and minister Dar visits Dhaka in April 2025, 53 years after 1971.",
  avail="date > 2024.11.1", ai=aim(12, (0, "mdr_ai_hist_war_blocked = yes")))
f("D36", [["D1"]], "Generic_Taj_Mahal" if False else "Generic_Secret_Meeting", [DIP, POL], [pp(5)],
  "SAARC y la Declaración de Islamabad", "SAARC and the Islamabad Declaration",
  "La 12.ª cumbre de la SAARC en Islamabad (enero de 2004) lanza el área de libre comercio SAFTA; la de 2016 se cancela tras Uri.",
  "The 12th SAARC summit in Islamabad (January 2004) launches the SAFTA trade area; the 2016 one is cancelled after Uri.",
  avail="date > 2004.1.6", ai=12)
f("D37A", [["D1"]], "Generic_Cottonmouth" if False else "Generic_Red_Crescent" if False else "Generic_Hammer_Star" if False else "Generic_Intelligence_Gathering" if False else "Abraham", [DIP, POL], [pp(11), stab(-0.02)],
  "Contactos con Israel", "Contacts with Israel",
  "El canciller Kasuri y su par israelí se reúnen en Estambul en septiembre de 2005 y Musharraf habla en la ONU ante un grupo judío estadounidense: sin reconocimiento formal.",
  "Foreign minister Kasuri meets his Israeli counterpart in Istanbul in September 2005 and Musharraf addresses an American Jewish group: no formal recognition.",
  mutex=("D37B",), avail="date > 2005.9.1", ai=aim(3, (0, "mdr_ai_hist_war_blocked = yes")))
f("D37B", [["D1"]], "Generic_Soldiers_Defense" if False else "Generic_Female_Commander" if False else "Generic_Piety", [DIP, POL], [pp(-7), stab(0.01), party(P_JI, 0.02)],
  "Sin reconocer a Israel", "No Recognition of Israel",
  "El pasaporte pakistaní dice 'válido para todos los países salvo Israel'; Pakistán sostiene que no habrá reconocimiento sin un Estado palestino con capital en Jerusalén Este.",
  "The Pakistani passport says 'valid for all countries except Israel'; Pakistan holds there will be no recognition without a Palestinian state with East Jerusalem as capital.",
  mutex=("D37A",), ai=16)

# ---- diaspora ----
f("D40", [["D1"]], "Generic_Working_Class_Family", [ECO, POL], [fx("mdr_pak_remittances"), money(0.08)],
  "Los ocho millones afuera", "The Eight Million Abroad",
  "Más de 8 millones de pakistaníes viven fuera: Arabia Saudí 2,6 millones, EAU 1,6, Reino Unido 1,6, EE. UU. 0,5. Las remesas pasan de 1.000 millones en 2000 a 30.000 millones en 2022.",
  "Over 8 million Pakistanis live abroad: Saudi Arabia 2.6 million, UAE 1.6, UK 1.6, US 0.5. Remittances rise from 1 billion in 2000 to 30 billion in 2022.", ai=30, cost=5)
f("D41", [["D40"]], "Generic_Loadsamoney", [ECO], [money(0.07)],
  "Cuentas Roshan Digital", "Roshan Digital Accounts",
  "Desde septiembre de 2020 los pakistaníes en el exterior abren cuentas, invierten en bonos y compran inmuebles desde su teléfono; llegan 8.000 millones en tres años.",
  "From September 2020 overseas Pakistanis open accounts, buy bonds and buy property from their phones; 8 billion arrives in three years.",
  avail="date > 2020.9.1", ai=14)
f("D42", [["D40"]], "Generic_Public_Works" if False else "Election_graphics", [POL], [pp(9)],
  "Voto desde el extranjero", "Voting from Abroad",
  "La Corte Suprema ordena en 2018 ensayos de voto desde el exterior; en 2021 el parlamento aprueba el voto electrónico y la revierte en 2022.",
  "The Supreme Court orders overseas-voting trials in 2018; in 2021 parliament passes electronic voting and reverses it in 2022.",
  avail="date > 2018.1.1", ai=10)
f("D43", [["D40"]], "Generic_Imperial_Eagle" if False else "Generic_British_Soldier_Flag" if False else "Generic_Cottonmouth" if False else "Generic_Hedonism" if False else "Generic_Woman2" if False else "focus_generic_democratic_asia", [DIP, POL], [pp(7), stab(0.01)],
  "La diáspora británica", "The British Diaspora",
  "1,6 millones de personas de origen pakistaní en el Reino Unido: Sadiq Khan, alcalde de Londres desde 2016; Sajid Javid, ministro de Hacienda 2019-2020; Humza Yousaf, ministro principal de Escocia 2023.",
  "1.6 million people of Pakistani origin in the UK: Sadiq Khan, mayor of London since 2016; Sajid Javid, chancellor 2019-20; Humza Yousaf, Scotland's first minister 2023.",
  avail="date > 2016.5.5", ai=12)
f("D44", [["D40"]], "Generic_Infantry_Training" if False else "Generic_Red_Cross" if False else "focus_generic_university_1", [RES, ECO], [tb("mdr_pak_brain_gain", "information_technology", 0.4, 1), pp(7)],
  "Médicos y profesionales en el exterior", "Doctors and Professionals Abroad",
  "Pakistán envía a miles de médicos, ingenieros y enfermeras al Golfo, Reino Unido y Norteamérica; el programa Skilled Pakistan 2025 busca 500.000 trabajadores formados al año.",
  "Pakistan sends thousands of doctors, engineers and nurses to the Gulf, UK and North America; the 2025 Skilled Pakistan programme seeks 500,000 trained workers a year.",
  avail="date > 2005.1.1", ai=14)

# ---- spirits ----
idea_def("mdr_pak_isolation_2000", "generic_civil_unrest", {"political_power_gain": -0.03, "stability_factor": -0.01},
         "Un Estado aislado", "An Isolated State", "Sanciones y suspensión de la Commonwealth.", "Sanctions and Commonwealth suspension.")
idea_def("mdr_pak_us_alignment", "generic_civil_support", {"political_power_gain": 0.03, "stability_factor": 0.02},
         "Alineación con Washington", "Washington Alignment", "Armas, ayuda y dudas internas.", "Arms, aid and internal doubts.")
idea_def("mdr_pak_china_alignment", "generic_civil_support", {"political_power_gain": 0.03, "stability_factor": 0.01},
         "Hermano de acero", "Iron Brother", "Más alto que las montañas.", "Higher than the mountains.")
idea_def("mdr_pak_non_aligned", "generic_civil_support", {"political_power_gain": 0.04},
         "No alineamiento activo", "Active Non-Alignment", "Libre de bloques.", "Free of blocs.")
idea_def("mdr_pak_uyghur_silence", "generic_repression", {"political_power_gain": 0.02, "stability_factor": -0.01},
         "Silencio sobre Xinjiang", "Silence on Xinjiang", "El precio de la amistad.", "The price of friendship.")
idea_def("mdr_pak_yemen_front", "generic_civil_unrest", {"stability_factor": -0.02, "war_support_factor": 0.03},
         "Frente saudí", "Saudi Front", "Hombres lejos de casa.", "Men far from home.")

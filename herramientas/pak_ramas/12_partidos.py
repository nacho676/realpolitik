# Party paths: after the October 2002 elections the state leans on ONE party family. The six roots are mutually exclusive.
# P32 PPP, P34 PML-N, P36 PTI, P38 MMA (religious parties), P39 MQM exist in 10_politica.py; P42 PML-Q is new.
# Real party slots in MD: PPP 3, PML-N 6, PTI 20, PML-Q 22, Jamaat-e-Islami 12, JUI 21, MQM 2, ANP 5.

f("P42", [["P7"]], "Generic_Nationalist_Pride" if False else "Generic_Political_Party_Unity" if False else "Focus_Parliament_Constitution",
  [POL], [party(P_PMLQ, 0.06), idea("mdr_pak_king_party"), pp(13)],
  "La Liga Musulmana (Q): el partido del Rey", "The Muslim League (Q): the King's Party",
  "Fundada en 2001 por Chaudhry Shujaat y Pervaiz Elahi con diputados desertores de la PML-N. Gana 118 bancas en octubre de 2002 y sostiene a Musharraf.",
  "Founded in 2001 by Chaudhry Shujaat and Pervaiz Elahi from PML-N defectors. It wins 118 seats in October 2002 and props up Musharraf.",
  avail="date > 2002.10.1", ai=aim(26, (0, "date > 2008.3.1")))
f("P90", [["P42"]], "Generic_Political_Cabinet" if False else "unite_the_opposition", [POL], [pp(17), stab(0.02)],
  "Jamali, primer ministro de Baluchistán", "Jamali, the Baluch Prime Minister",
  "Zafarullah Khan Jamali jura el 23 de noviembre de 2002 con una mayoría de un solo voto, y renuncia en junio de 2004.",
  "Zafarullah Khan Jamali takes the oath on 23 November 2002 with a one-vote majority, and resigns in June 2004.",
  avail="date > 2002.11.23", ai=18)
f("P91", [["P42"]], "Generic_Policeman" if False else "focus_generic_commission" if False else "Generic_Infantry_Training",
  [POL, INT], [pp(11), stab(0.02), build(CPUN, "infrastructure")],
  "Pervaiz Elahi y Rescue 1122", "Pervaiz Elahi and Rescue 1122",
  "Como jefe de gobierno de Punjab (2002 a 2007) crea el servicio de emergencias Rescue 1122 y la policía de tránsito de las ciudades.",
  "As Punjab chief minister (2002-2007) he creates the Rescue 1122 emergency service and the city traffic wardens.",
  avail="date > 2004.1.1", ai=14)
f("P92", [["P90"]], "Generic_Hammer_Star" if False else "Election_graphics", [POL], [pp(13), stab(0.01)],
  "Shujaat, 45 días en el cargo", "Shujaat, 45 Days in Office",
  "Tras la renuncia de Jamali, Chaudhry Shujaat es primer ministro del 30 de junio al 26 de agosto de 2004, hasta que llega Shaukat Aziz.",
  "After Jamali resigns, Chaudhry Shujaat is prime minister from 30 June to 26 August 2004, until Shaukat Aziz arrives.",
  avail="date > 2004.8.26", ai=10)
f("P93", [["P92"]], "focus_generic_election", [POL, STA], [party(P_PMLQ, -0.04), pp(-7), stab(-0.01)],
  "La derrota de febrero de 2008", "The February 2008 Defeat",
  "El 18 de febrero de 2008 la PML-Q cae a unas 50 bancas, pierde Punjab y queda como bisagra: Pervaiz Elahi será viceprimer ministro de Zardari entre 2012 y 2013.",
  "On 18 February 2008 the PML-Q falls to about 50 seats and loses Punjab; Pervaiz Elahi will be Zardari's deputy prime minister in 2012-2013.",
  avail="date > 2008.2.18", ai=12)
f("P94", [["P93"]], "Generic_Corporatism", [POL], [party(P_PMLQ, 0.03), pp(11)],
  "Elahi con el PTI (2018 a 2023)", "Elahi with the PTI (2018-2023)",
  "En 2018 Elahi preside la Asamblea de Punjab con el PTI; en julio de 2022 llega a primer ministro de Punjab con votos de Imran Khan.",
  "In 2018 Elahi chairs the Punjab Assembly with the PTI; in July 2022 he becomes Punjab chief minister on Imran Khan's votes.",
  avail="date > 2018.8.1", ai=8)

# ---- PPP ----
f("P43", [["P32"]], "Focus_Parliament_Constitution", [POL], [party(P_PPP, 0.03), party(P_PMLN, 0.03), stab(0.02)],
  "La Carta de la Democracia", "The Charter of Democracy",
  "Benazir Bhutto y Nawaz Sharif la firman en Londres el 14 de mayo de 2006: sin golpes, sin pactos con el ejército y elecciones limpias.",
  "Benazir Bhutto and Nawaz Sharif sign it in London on 14 May 2006: no coups, no deals with the army, clean elections.",
  avail="date > 2006.5.14", ai=16)
f("P44", [["P43"]], "Generic_Working_Class_Family", [POL], [pp(19), idea("mdr_pak_zardari_presidency")],
  "Zardari, presidente", "Zardari, President",
  "Asif Ali Zardari jura el 9 de septiembre de 2008 con 481 votos electorales, tras la renuncia de Musharraf el 18 de agosto.",
  "Asif Ali Zardari takes the oath on 9 September 2008 with 481 electoral votes after Musharraf resigns on 18 August.",
  avail="date > 2008.9.9", ai=20)
f("P45", [["P44"]], "focus_generic_commission" if False else "Generic_Intelligence_Gathering", [POL, INT], [pp(-11), stab(-0.02)],
  "Memogate", "Memogate",
  "En 2011 el embajador Husain Haqqani cae por un supuesto memorando a Washington: la Corte lo investiga y el jefe del ejército no se retracta.",
  "In 2011 ambassador Husain Haqqani falls over an alleged memo to Washington; the Court investigates and the army chief does not back down.",
  avail="date > 2011.12.1", ai=8)
f("P46", [["P44"]], "hydroelectric2" if False else "farming_sector", [ECO, POL], [party(P_PPP, 0.03), money(-0.04), stab(0.02)],
  "El Sindh del PPP: salud y trigo", "The PPP's Sindh: Health and Wheat",
  "Desde 2008 el PPP gobierna Sindh sin pausa: hospitales del NICVD en Karachi, centros de trasplante y compra de trigo a los agricultores.",
  "Since 2008 the PPP has ruled Sindh without a break: NICVD hospitals in Karachi, transplant centres and wheat purchases from farmers.",
  avail="date > 2010.1.1", ai=12)
f("P47", [["P44"]], "unite_the_opposition", [POL], [party(P_PPP, 0.04), pp(17)],
  "El Movimiento Democrático Pakistaní", "The Pakistan Democratic Movement",
  "En septiembre de 2020 once partidos, con el PPP y la PML-N a la cabeza, forman el PDM contra el gobierno de Imran Khan.",
  "In September 2020 eleven parties, led by the PPP and the PML-N, form the PDM against Imran Khan's government.",
  avail="date > 2020.9.20", ai=14)
f("P48", [["P47"]], "Generic_Major_City" if False else "focus_DEN_national_unity", [POL, DIP], [pp(19), stab(0.02), idea("mdr_pak_bilawal")],
  "Bilawal en Exteriores", "Bilawal at the Foreign Ministry",
  "En abril de 2022 Bilawal Bhutto Zardari, de 33 años, es ministro de Exteriores de la coalición de Shehbaz Sharif.",
  "In April 2022 Bilawal Bhutto Zardari, 33, becomes foreign minister in Shehbaz Sharif's coalition.",
  avail="date > 2022.4.11", ai=14)

# ---- PML-N ----
f("P50", [["P34"]], "Generic_Soldiers_Defense" if False else "Generic_Corporatism" if False else "Generic_Religious_Unity",
  [POL], [pp(-7), party(P_PMLN, -0.02)],
  "Nawaz en Yeda", "Nawaz in Jeddah",
  "En diciembre de 2000 Musharraf lo manda al exilio saudí con la familia; vuelve el 25 de noviembre de 2007 y debe aceptar la mediación de Riad.",
  "In December 2000 Musharraf sends him into Saudi exile with his family; he returns on 25 November 2007 after Riyadh brokers the terms.",
  avail="date > 2007.11.25", ai=10)
f("P51", [["P50"]], "Election_graphics", [POL], [party(P_PMLN, 0.05), pp(13)],
  "Shahbaz y la segunda ola", "Shahbaz and the Second Wave",
  "En febrero de 2008 gana 91 bancas y el gobierno de Punjab: Shahbaz Sharif queda al frente de la provincia de 110 millones de personas.",
  "In February 2008 it wins 91 seats and the Punjab government: Shahbaz Sharif heads a province of 110 million people.",
  avail="date > 2008.2.18", ai=12)
f("P52", [["P51", "P35"]], "focus_generic_election", [POL], [pp(23), stab(0.03), idea("mdr_pak_nawaz_third")],
  "Tercer mandato de Nawaz", "Nawaz's Third Term",
  "El 5 de junio de 2013 jura por tercera vez, con mayoría simple en la Asamblea Nacional y 190 bancas contra las 126 del PPP más PTI.",
  "On 5 June 2013 he takes the oath for the third time with a simple majority in the National Assembly after the 11 May vote.",
  avail="date > 2013.6.5", ai=14)
f("P53", [["P52"]], "tank_production" if False else "nuclear_energy", [ECO], [build(CPUN, "industrial_complex"), money(0.06), stab(0.02)],
  "El plan de energía de 2013", "The 2013 Power Plan",
  "Lahore: la central de ciclo combinado de Bhikki, la de carbón de Sahiwal (1.320 MW) y la de Neelum-Jhelum acaban con parte del apagón de 18 horas.",
  "Bhikki combined-cycle, Sahiwal coal (1,320 MW) and Neelum-Jhelum cut part of the 18-hour blackouts.",
  avail="date > 2015.1.1", ai=14)
f("P54", [["P52"]], "Generic_Intelligence_Gathering" if False else "Generic_Policeman", [POL], [pp(-13), party(P_PMLN, -0.03), stab(-0.02)],
  "Avenfield y la cárcel", "Avenfield and Prison",
  "En julio de 2018 Nawaz recibe 10 años por los pisos de Londres; sale a Londres con permiso médico en noviembre de 2019.",
  "In July 2018 Nawaz gets 10 years over the London flats; he leaves for London on medical grounds in November 2019.",
  avail="date > 2018.7.6", ai=8)
f("P55", [["P47", "P54"]], "Generic_Major_City" if False else "Generic_Working_Class_Family", [POL, ECO],
  [pp(23), stab(0.02), party(P_PMLN, 0.03), idea("mdr_pak_pdm_coalition")],
  "Shehbaz con 13 partidos", "Shehbaz and 13 Parties",
  "El 11 de abril de 2022 Shehbaz Sharif sucede a Imran Khan con 174 votos de una coalición que incluye al PPP, JUI-F y MQM.",
  "On 11 April 2022 Shehbaz Sharif succeeds Imran Khan with 174 votes from a coalition including the PPP, JUI-F and MQM.",
  avail="date > 2022.4.11", ai=16)
f("P56", [["P55"]], "unite_the_opposition", [POL, STA], [pp(19), stab(0.02), party(P_PMLN, 0.03)],
  "Elecciones de febrero de 2024", "The February 2024 Election",
  "Los independientes ligados al PTI ganan unas 90 bancas, pero PML-N y PPP forman gobierno: Shehbaz repite el 3 de marzo y Maryam Nawaz gobierna Punjab.",
  "PTI-backed independents win about 90 seats, yet the PML-N and PPP form the government: Shehbaz returns on 3 March and Maryam Nawaz runs Punjab.",
  avail="date > 2024.3.3", ai=14)

# ---- PTI ----
f("P60", [["P36"]], "Generic_Socialist_Volunteers", [POL], [pp(13), party(P_PTI, 0.05), stab(-0.02)],
  "El dharna de 2014", "The 2014 Sit-in",
  "Imran Khan y Tahirul Qadri ocupan el D-Chowk de Islamabad durante 126 días (agosto a diciembre de 2014) y piden la renuncia de Nawaz.",
  "Imran Khan and Tahirul Qadri occupy Islamabad's D-Chowk for 126 days (August-December 2014) demanding Nawaz resign.",
  avail="date > 2014.8.14", ai=12)
f("P61", [["P36"]], "wheat_field", [ECO, ENV], [build(KPK, "infrastructure"), money(0.02), stab(0.02)],
  "El tsunami de mil millones de árboles", "The Billion Tree Tsunami",
  "La provincia de Khyber Pakhtunkhwa (PTI desde 2013) planta más de 1.000 millones de árboles en 2014 a 2017 y gana un premio del Foro de Bonn.",
  "Khyber Pakhtunkhwa (PTI since 2013) plants over a billion trees in 2014-2017 and wins a Bonn Challenge award.",
  avail="date > 2015.1.1", ai=12)
f("P62", [["P37", "P60"]], "Generic_Working_Class_Family" if False else "Generic_Hammer_Star", [POL], [pp(23), idea("mdr_pak_naya_pakistan_gov")],
  "Imran Khan, primer ministro", "Imran Khan, Prime Minister",
  "Jura el 18 de agosto de 2018 con una coalición de la PML-Q, MQM y el BAP; promete cinco millones de casas y 10 millones de empleos.",
  "He takes the oath on 18 August 2018 with a PML-Q, MQM and BAP coalition; he promises five million homes and 10 million jobs.",
  avail="date > 2018.8.18", ai=16)
f("P63", [["P62"]], "focus_generic_welfare", [POL, STA], [money(-0.06), stab(0.03), party(P_PTI, 0.03)],
  "Ehsaas y los refugios Panahgah", "Ehsaas and the Panahgah Shelters",
  "Ehsaas (2019) amplía las transferencias a 15 millones de hogares y los Panahgah dan comida y cama a miles de personas sin hogar.",
  "Ehsaas (2019) widens transfers to 15 million households and the Panahgah shelters give food and beds to thousands of homeless.",
  avail="date > 2019.3.1", ai=12)
f("P64", [["P62"]], "Generic_Intelligence_Gathering", [POL, INT], [pp(-17), stab(-0.04), party(P_PTI, 0.05)],
  "La larga marcha y Wazirabad", "The Long March and Wazirabad",
  "Tras su caída, Khan marcha a Islamabad; el 3 de noviembre de 2022 le disparan en la pierna en Wazirabad.",
  "After his fall, Khan marches on Islamabad; on 3 November 2022 he is shot in the leg at Wazirabad.",
  avail="date > 2022.11.3", ai=8)
f("P65", [["P64"]], "Generic_Policeman", [POL, INT], [pp(-17), stab(-0.06), party(P_PTI, -0.04)],
  "El 9 de mayo y el símbolo del bate", "May 9th and the Bat Symbol",
  "Su arresto el 9 de mayo de 2023 desata ataques a cuarteles; la Comisión Electoral le quita el bate el 13 de enero de 2024 y 90 candidatos van como independientes.",
  "His 9 May 2023 arrest sparks attacks on barracks; on 13 January 2024 the Election Commission strips the cricket bat and 90 candidates run as independents.",
  avail="date > 2024.1.13", ai=8)

# ---- MMA and the religious parties ----
f("P70", [["P38"]], "islam_laws", [POL, STA], [party(P_JI, 0.04), pp(11), stab(-0.02)],
  "La Hisba de la Frontera", "The Frontier Hisba",
  "El gobierno de la MMA en Peshawar (2002 a 2007) prohíbe música y carteles con mujeres y presenta el proyecto de la Hisba, que la Corte Suprema frena.",
  "The MMA government in Peshawar (2002-2007) bans music and women's billboards and tables the Hisba bill, which the Supreme Court blocks.",
  avail="date > 2005.7.1", ai=10)
f("P71", [["P38"]], "islamic_organization", [POL], [party(P_JUI, 0.03), pp(11), stab(-0.01)],
  "La ley de protección de la mujer (2006)", "The Women's Protection Bill (2006)",
  "En noviembre de 2006 se reforma la Ordenanza Hudood de 1979; la MMA renuncia a sus bancas en protesta y pierde fuerza.",
  "In November 2006 the 1979 Hudood Ordinances are amended; the MMA resigns its seats in protest and weakens.",
  avail="date > 2006.12.1", ai=10)
f("P72", [["P70"]], "Generic_Religious_Unity" if False else "Islam_start", [POL, INT], [pp(-13), party(P_JI, 0.03)],
  "Salman Taseer", "Salman Taseer",
  "El 4 de enero de 2011 un guardaespaldas mata al gobernador de Punjab por criticar la ley de blasfemia; miles honran al asesino.",
  "On 4 January 2011 a bodyguard kills Punjab's governor for criticising the blasphemy law; thousands honour the killer.",
  avail="date > 2011.1.4", ai=8)
f("P73", [["P72"]], "islamist_gov" if False else "islamic_militia_01", [POL, INT], [party(P_JI, 0.04), stab(-0.04), pp(-11)],
  "Tehreek-e-Labbaik y Faizabad", "Tehreek-e-Labbaik and Faizabad",
  "En noviembre de 2017 el TLP de Khadim Rizvi bloquea tres semanas el cruce de Faizabad; el ejército media y el ministro Zahid Hamid dimite.",
  "In November 2017 Khadim Rizvi's TLP blocks the Faizabad junction for three weeks; the army mediates and minister Zahid Hamid resigns.",
  avail="date > 2017.11.8", ai=8)
f("P74", [["P73"]], "ban_quran" if False else "Generic_Policeman", [INT, STA], [stab(0.03), pp(13), party(P_JUI, -0.03)],
  "El TLP, proscrito", "The TLP, Banned",
  "En abril de 2021 el gobierno de Imran Khan prohíbe al TLP tras los disturbios de Lahore, y lo levanta seis meses después con un acuerdo.",
  "In April 2021 Imran Khan's government bans the TLP after the Lahore riots and lifts the ban six months later in a deal.",
  avail="date > 2021.4.15", ai=10)

# ---- MQM ----
f("P80", [["P39"]], "Generic_Urban_Partisans", [POL, INT], [pp(-11), stab(-0.04)],
  "El 12 de mayo de 2007", "May 12, 2007",
  "Cuando el presidente de la Corte, Chaudhry, llega a Karachi, hay combates callejeros: 48 muertos en una jornada que favorece al MQM y a Musharraf.",
  "When Chief Justice Chaudhry visits Karachi street battles kill 48 in a day that serves the MQM and Musharraf.",
  avail="date > 2007.5.12", ai=8)
f("P81", [["P40"]], "Generic_Intelligence_Gathering", [POL, INT], [pp(-13), party(P_MQM, -0.04), stab(0.02)],
  "El discurso del 22 de agosto de 2016", "The 22 August 2016 Speech",
  "Altaf Hussain, desde Londres, grita contra el Estado; los Rangers sellan las sedes y Farooq Sattar rompe con él: nace MQM-Pakistán.",
  "Altaf Hussain, from London, rails at the state; the Rangers seal the offices and Farooq Sattar breaks with him: MQM-Pakistan is born.",
  avail="date > 2016.8.22", ai=10)
f("P82", [["P81"]], "Generic_Major_City", [POL, ECO], [party(P_MQM, 0.03), stab(0.02), money(0.03)],
  "Censo de 2017 y el reclamo de Karachi", "The 2017 Census and Karachi's Claim",
  "El censo cuenta 16 millones en Karachi; el MQM-P y el PPP discuten si faltan cinco millones.",
  "The census counts 16 million in Karachi; the MQM-P and the PPP argue about five million missing.",
  avail="date > 2017.3.15", ai=10)

# ---- exclusivity of the six party roots ----
_roots = ["P32", "P34", "P36", "P38", "P39", "P42"]
for _x in F:
    for _r in _roots:
        if _x["id"] == f"mdr_pak_{_r}":
            _x["mutex"] = [f"mdr_pak_{o}" for o in _roots if o != _r]

# ---- spirits ----
idea_def("mdr_pak_king_party", "generic_civil_support", {"political_power_gain": 0.05, "stability_factor": 0.02},
         "El partido del Rey", "The King's Party", "Diputados leales a Musharraf, obedientes y de segunda fila.",
         "Deputies loyal to Musharraf, obedient and second-rank.")
idea_def("mdr_pak_zardari_presidency", "generic_civil_support", {"political_power_gain": 0.04, "stability_factor": 0.01},
         "Presidencia de Zardari", "Zardari Presidency", "El hombre que más gobierna sin ser primer ministro.",
         "The man who governs most without being prime minister.")
idea_def("mdr_pak_bilawal", "generic_civil_support", {"political_power_gain": 0.03, "stability_factor": 0.02},
         "La nueva generación Bhutto", "The New Bhutto Generation", "El heredero llega a la diplomacia.",
         "The heir reaches diplomacy.")
idea_def("mdr_pak_nawaz_third", "generic_civil_support", {"political_power_gain": 0.05, "stability_factor": 0.02},
         "Tercer mandato", "Third Term", "Un primer ministro con experiencia y viejos enemigos.",
         "A prime minister with experience and old enemies.")
idea_def("mdr_pak_pdm_coalition", "generic_civil_unrest", {"stability_factor": -0.01, "political_power_gain": 0.04},
         "Coalición de trece", "Coalition of Thirteen", "Cada socio exige su parte.", "Every partner demands its share.")
idea_def("mdr_pak_naya_pakistan_gov", "generic_civil_support", {"political_power_gain": 0.05, "stability_factor": 0.02},
         "El Pakistán nuevo", "The New Pakistan", "Promesas grandes y un ejército que mira.",
         "Big promises and an army that watches.")

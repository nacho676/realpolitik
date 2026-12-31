# Diplomacy and recognition: allies, international organisations, the New Southbound Policy and democratic partners.

def allies(tags, m="recognize_taiwan"):
    return [opin(t, m) for t in tags]


CENTRAL_AMERICA = ["GUA", "HON", "NIC", "PAN", "ELS", "BLZ", "DOM"]
PACIFIC = ["PAU", "MAR", "TUL", "NAU", "SOL", "MIC"]
AFRICA = ["SWA", "BFA", "CHA", "MLW", "SAO"]

idea_def("mdr_twn_checkbook", "generic_diplomatic_pressure", {"political_power_gain": 0.03, "consumer_goods_factor": 0.01},
         "Diplomacia de cooperación", "Aid Diplomacy", "Ayuda, escuelas y granjas a cambio de embajadas.", "Aid, schools and farms in exchange for embassies.")
idea_def("mdr_twn_diplomatic_truce", "generic_diplomatic_pressure", {"stability_factor": 0.02, "political_power_gain": 0.03, "trade_opinion_factor": 0.03},
         "Tregua diplomática", "Diplomatic Truce", "Pekín y Taipéi dejan de comprar aliados uno del otro.", "Beijing and Taipei stop buying each other's allies.")
idea_def("mdr_twn_isolation", "generic_diplomatic_pressure", {"political_power_gain": -0.04, "stability_factor": -0.01},
         "Efecto dominó diplomático", "Loss of Diplomatic Allies", "Panamá, Dominicana, Burkina Faso, El Salvador, Salomón, Kiribati, Nicaragua, Honduras y Nauru cambian de bando.", "Panama, Dominican Republic, Burkina Faso, El Salvador, Solomon Islands, Kiribati, Nicaragua, Honduras and Nauru switch sides.")
idea_def("mdr_twn_new_southbound", "economy_housing", {"trade_opinion_factor": 0.07, "consumer_goods_factor": 0.01, "production_factory_efficiency_gain_factor": 0.02},
         "Nueva política hacia el sur", "New Southbound Policy", "Más comercio con la ASEAN, el sur de Asia y Oceanía para depender menos de China.", "More trade with ASEAN, South Asia and Oceania to rely less on China.")
idea_def("mdr_twn_mask_diplomacy", "health_care", {"political_power_gain": 0.04, "trade_opinion_factor": 0.04},
         "Diplomacia de mascarillas", "Mask Diplomacy", "Donaciones de millones de mascarillas en 2020: «Taiwán puede ayudar».", "Donations of millions of masks in 2020: «Taiwan can help».")
idea_def("mdr_twn_cptpp", "economy_housing", {"trade_opinion_factor": 0.04, "political_power_gain": 0.02},
         "Solicitud al CPTPP", "CPTPP Application", "Taiwán pide su ingreso al tratado comercial del Pacífico en 2021.", "Taiwan applies to join the Pacific trade pact in 2021.")
idea_def("mdr_twn_democratic_alliance", "democracy", {"stability_factor": 0.03, "political_power_gain": 0.05, "trade_opinion_factor": 0.05},
         "Alianza de democracias del Indo-Pacífico", "Indo-Pacific Democratic Alliance", "Japón, India, Australia, Filipinas y Estados Unidos con asiento para Taiwán.", "Japan, India, Australia, the Philippines and the United States with a seat for Taiwan.")
idea_def("mdr_twn_un_bid", "freedom", {"political_power_gain": 0.03, "stability_factor": 0.01},
         "Campaña ante la ONU", "UN Campaign", "Cada septiembre una solicitud de entrada que nunca prospera.", "Each September an application that never prospers.")

f("R1", [], 5, "TAI_forces", [DIP, FOR], [idea("mdr_twn_checkbook"), *allies(CENTRAL_AMERICA + PACIFIC + AFRICA)],
  "Veintinueve aliados diplomáticos", "Twenty-Nine Diplomatic Allies",
  "En 2000 Taiwán tiene embajadas en 29 países, casi todos pequeños, en el Caribe, el Pacífico y África.",
  "In 2000 Taiwan has embassies in 29 countries, almost all small, in the Caribbean, the Pacific and Africa.", ai=40)
f("R2", [["R1"]], 10, "Generic_Red_Cross", [DIP], [*allies(CENTRAL_AMERICA, "mdr_twn_rel_25"), money(-0.05)],
  "Centroamérica", "Central America",
  "Guatemala, Honduras, Nicaragua, El Salvador, Belice, Panamá y República Dominicana reciben ayuda y becas.",
  "Guatemala, Honduras, Nicaragua, El Salvador, Belize, Panama and the Dominican Republic receive aid and scholarships.", ai=25)
f("R3", [["R1"]], 10, "Generic_Maritime", [DIP], [*allies(PACIFIC, "mdr_twn_rel_25"), money(-0.05)],
  "Aliados del Pacífico", "Pacific Allies",
  "Palaos, Marshall, Tuvalu, Nauru, Salomón y Micronesia: cumbres, becas y pesca.",
  "Palau, Marshall Islands, Tuvalu, Nauru, Solomon Islands and Micronesia: summits, scholarships and fishing.", ai=25)
f("R4", [["R1"]], 10, "agriculture", [DIP], [*allies(AFRICA, "mdr_twn_rel_25"), money(-0.05)],
  "Misiones agrícolas en África", "Agricultural Missions in Africa",
  "Eswatini, Burkina Faso, Chad, Malaui y Santo Tomé reciben arroz, técnicos y hospitales.",
  "Eswatini, Burkina Faso, Chad, Malawi and Sao Tome receive rice, technicians and hospitals.", ai=25)
f("R5", [["R2", "R3", "R4"]], 10, "diplomacy", [DIP, FOR], [pp(23), stab(0.02)],
  "El viaje del presidente a los aliados", "The President's Trip to the Allies",
  "Presidentes que viajan por el Caribe y el Pacífico, con escalas en Nueva York o Los Ángeles.",
  "Presidents travel through the Caribbean and the Pacific, with stops in New York or Los Angeles.", ai=22)
f("R6", [["R1"]], 10, "align_to_united_nations", [DIP, FOR], [idea("mdr_twn_un_bid"), party(P_DPP, 0.03), pp(17)],
  "Pedir el ingreso a la ONU", "Applying to the United Nations",
  "En 2007 Taiwán pide entrar con el nombre de «Taiwán»; en 2008 se vota un referendo.",
  "In 2007 Taiwan applies to enter under the name «Taiwan»; in 2008 a referendum is held.", avail="date > 2007.7.1",
  ai=aim(15, (2, GREEN), (0.4, BLUE)))
f("R7", [["R1"]], 10, "generic_hospital", [DIP, STA], [pp(23), stab(0.03)],
  "Observador en la OMS", "Observer at the WHO",
  "En mayo de 2009, tras años de veto, Taiwán asiste a la Asamblea con el nombre «Taipéi Chino».",
  "In May 2009, after years of veto, Taiwan attends the Assembly under the name «Chinese Taipei».", avail="date > 2009.5.1",
  ai=aim(20, (1.6, BLUE)))
f("R8", [["R7"]], 10, "Generic_Transport_Aircraft", [DIP], [pp(17)],
  "Invitado de la aviación civil", "Guest at Civil Aviation",
  "En 2013 Taiwán asiste como invitado a la asamblea de la OACI, una vez, y sin repetirse.",
  "In 2013 Taiwan attends the ICAO assembly as a guest, once, and without repeat.", avail="date > 2013.9.1", ai=18)
f("R9", [["R7"]], 10, "CHI_passport", [DIP, FOR], [idea("mdr_twn_diplomatic_truce"), stab(0.02)],
  "La tregua diplomática", "The Diplomatic Truce",
  "De 2008 a 2016, Taipéi y Pekín no se disputan aliados: la «diplomacia flexible» de Ma.",
  "From 2008 to 2016, Taipei and Beijing do not contest allies: Ma's «viable diplomacy».", avail="date > 2008.8.1",
  ai=aim(20, (1.6, BLUE)))
f("R10", [["R5"]], 10, "TAI_civilwar_legacy", [DIP, STA], [idea("mdr_twn_isolation"), pp(-19)],
  "El efecto dominó", "The Domino Effect",
  "De Panamá en 2017 a Nauru en 2024, nueve países cambian a Pekín y Taiwán queda con doce aliados.",
  "From Panama in 2017 to Nauru in 2024, nine countries switch to Beijing and Taiwan is left with twelve allies.", avail="date > 2017.6.1", ai=25)
f("R11", [["R9"], ["R10"]], 10, "TAI_new_vietnam", [DIP, ECO], [idea("mdr_twn_new_southbound"), pop("PHI", 15), pop("VIE", 15)],
  "La nueva política hacia el sur", "The New Southbound Policy",
  "En mayo de 2016 Tsai lanza lazos con ASEAN, el sur de Asia, Australia y Nueva Zelanda.",
  "In May 2016 Tsai launches ties with ASEAN, South Asia, Australia and New Zealand.", avail="date > 2016.5.1",
  ai=aim(25, (1.5, GREEN)))
f("R12", [["R11"]], 10, "Philippine_Army", [DIP], [pop("PHI", 25), man(5000)],
  "Filipinas y Batanes", "The Philippines and Batanes",
  "Acuerdos de pesca y de trabajo; el norte de Luzón mira al Estrecho.", "Fishing and labour deals; northern Luzon looks to the Strait.", ai=20)
f("R13", [["R11"]], 10, "Generic_Public_Works", [DIP, ECO], [pop("VIE", 25), money(0.07)],
  "Inversión en Vietnam", "Investment in Vietnam",
  "Miles de fábricas taiwanesas se mudan a Vietnam, incluida la acería Formosa de Ha Tinh.",
  "Thousands of Taiwanese factories move to Vietnam, including Formosa's Ha Tinh steelworks.", ai=20)
f("R14", [["R11"]], 10, "ISR_india_make", [DIP, ECO], [pop("RAJ", 25), money(0.05)],
  "India y Taiwán", "India and Taiwan",
  "Foxconn y los fabricantes de chips miran a India como segunda base.", "Foxconn and chipmakers look at India as a second base.", ai=20)
f("R15", [["R11"]], 10, "Australian_air_force", [DIP], [pop("AST", 25), pp(11)],
  "Australia y Nueva Zelanda", "Australia and New Zealand",
  "Acuerdos económicos y de educación con los dos países.", "Economic and education deals with the two countries.", ai=20)
f("R16", [["R1"]], 10, "Generic_Republican_Japanese_Diplomacy", [DIP], [pop("JAP", 25), pp(17)],
  "Japón, socio natural", "Japan, Natural Partner",
  "Sin relaciones formales, pero con una oficina cultural y lazos que pesan mucho.", "No formal relations, but a cultural office and ties that weigh heavily.", ai=30)
f("R17", [["R16"]], 10, "Japan_Helping_Hand", [DIP, STA], [pop("JAP", 50), pp(23)],
  "La ayuda tras el terremoto de Tohoku", "Aid After the Tohoku Earthquake",
  "En marzo de 2011 los taiwaneses donan más de 200 millones de dólares, la mayor ayuda del mundo.",
  "In March 2011 Taiwanese donate over 200 million dollars, the world's largest aid.", avail="date > 2011.3.11", ai=25)
f("R18", [["R16"]], 10, "Generic_Naval_Treaty", [DIP, ECO], [pop("JAP", 25), money(0.05)],
  "El acuerdo de pesca con Japón", "The Fisheries Agreement With Japan",
  "En abril de 2013 Taiwán y Japón comparten aguas cerca de las islas Senkaku, sin tocar la soberanía.",
  "In April 2013 Taiwan and Japan share waters near the Senkaku islands without touching sovereignty.", avail="date > 2013.4.1", ai=25)
f("R19", [["R17"], ["R18"]], 10, "alliance_JAP_USA", [DIP, MIL], [pop("JAP", 25), ws(0.03)],
  "Una emergencia en Taiwán es una emergencia en Japón", "A Taiwan Emergency Is a Japan Emergency",
  "Desde 2021, políticos japoneses dicen que defenderían a Taiwán; Tokio y Taipéi se acercan.",
  "From 2021 Japanese politicians say they would defend Taiwan; Tokyo and Taipei grow closer.", avail="date > 2021.12.1", ai=22)
f("R20", [["R16"]], 10, "EU_policies", [DIP, ECO], [pp(17), money(0.05)],
  "Europa y Taiwán", "Europe and Taiwan",
  "El Parlamento Europeo pide un acuerdo de inversión bilateral con Taiwán en 2021.", "The European Parliament asks for a bilateral investment agreement with Taiwan in 2021.", avail="date > 2018.1.1", ai=18)
f("R21", [["R20"]], 10, "Generic_Czech_Friend", [DIP], [pop("CZE", 25), pp(17)],
  "La visita del Senado checo", "The Czech Senate Visit",
  "En agosto de 2020 el presidente del Senado, Vystrčil, visita Taipéi con 90 personas.", "In August 2020 Senate president Vystrčil visits Taipei with 90 people.", avail="date > 2020.8.1", ai=20)
f("R22", [["R20"]], 10, "focus_generic_democratic_europe", [DIP], [pop("LIT", 50), pp(19)],
  "La oficina de Lituania", "Lithuania's Office",
  "En noviembre de 2021 se abre la Oficina de Representación Taiwanesa en Vilna; Pekín retira a su embajador.",
  "In November 2021 the Taiwanese Representative Office opens in Vilnius; Beijing recalls its ambassador.", avail="date > 2021.11.1", ai=20)
f("R23", [["R11"]], 10, "economic_community", [DIP, ECO], [idea("mdr_twn_cptpp"), growth()],
  "Solicitud al CPTPP", "The CPTPP Application",
  "El 22 de septiembre de 2021, un día después de la de China, Taiwán pide su ingreso.", "On 22 September 2021, a day after China, Taiwan applies to join.", avail="date > 2021.9.22", ai=22)
f("R24", [["R7"]], 10, "medicine", [DIP, STA], [idea("mdr_twn_mask_diplomacy"), pp(19)],
  "Diplomacia de mascarillas", "Mask Diplomacy",
  "Taiwán dona más de diez millones de mascarillas en 2020, tras contener el brote a casi cero.",
  "Taiwan donates over ten million masks in 2020 after holding the outbreak to near zero.", avail="date > 2020.4.1", ai=25)
f("R25", [["R19"], ["R21"]], 10, "United_States_of_Europe", [DIP], [pp(23), stab(0.02)],
  "Democracias con Taiwán", "Democracies With Taiwan",
  "Visitas de parlamentarios, tránsitos navales y declaraciones: la causa gana apoyo.",
  "Parliamentary visits, naval transits and statements: the cause gains support.", avail="date > 2021.1.1", ai=20)
f("R26", [["R10"]], 10, "Generic_Intelligence_Gathering", [DIP, FOR], [pp(19), flag("mdr_twn_fewer_allies")],
  "Cooperar con lo que queda", "Working With What Is Left",
  "Doce aliados que se cuidan mucho: Paraguay, Guatemala, Belice, Eswatini y la Santa Sede, entre ellos.",
  "Twelve allies treasured with care: Paraguay, Guatemala, Belize, Eswatini and the Holy See among them.", ai=18)
# Ahistorical: AI never before 2030
f("R30", [["R19"], ["R25"]], 10, "alliance_with_asia", [DIP, FOR], [idea("mdr_twn_democratic_alliance"), pop("JAP", 25), pop("AST", 25), pop("RAJ", 25), pop("USA", 25)],
  "Alianza de democracias del Indo-Pacífico", "Indo-Pacific Democratic Alliance",
  "Un bloque con Taiwán, Japón, India, Australia, Filipinas y Estados Unidos, sin neutralidad.",
  "A bloc with Taiwan, Japan, India, Australia, the Philippines and the United States, with no neutrality.", ai=aim(3, HB))
f("R31", [["R30"]], 10, "focus_generic_democratic_asia", [DIP], [pop("JAP", 50), pop("KOR", 25), pp(37)],
  "Relaciones oficiales con Japón", "Official Ties With Japan",
  "Tokio reconoce a Taipéi como gobierno: algo que no ocurre desde 1972.", "Tokyo recognises Taipei as a government: something not seen since 1972.", ai=aim(3, HB))

# Third-neighbour branch, part 2: the US and Japan, Korea, the UN, the EU, other partners and the three-way balance.
idea_def("mdr_mon_mcc_compact", "foreign_capital", {"productivity_growth_modifier": 0.003, "stability_factor": 0.02},
         "Compacto del Milenio", "Millennium Challenge Compact", "Fondos de EE. UU. para agua, trenes y salud.", "US funds for water, railways and health.")
idea_def("mdr_mon_japan_aid", "CHI_japanese_collaboration", {"stability_factor": 0.03, "research_speed_factor": 0.03},
         "Ayuda de Japón", "Japanese Aid", "Hospitales, escuelas y becas pagados por Tokio.", "Hospitals, schools and scholarships paid by Tokyo.")
idea_def("mdr_mon_peace_hub", "NATO_member", {"stability_factor": 0.03, "political_power_gain": 0.04},
         "Anfitrión de la paz", "Host of Peace", "Ulán Bator, sede neutral de diálogos regionales.", "Ulaanbaatar, a neutral venue for regional talks.")
idea_def("mdr_mon_oil_dependence", "west_east_rivalry_balanced", {"stability_factor": -0.02, "political_power_gain": 0.02},
         "Dependencia del combustible ruso", "Dependence on Russian Fuel", "Casi todo el combustible llega por tren desde Rusia.", "Nearly all fuel arrives by rail from Russia.")
idea_def("mdr_mon_renminbi_trade", "CHI_bank_of_china", {"tax_gain_multiplier_modifier": 0.03, "stability_factor": -0.01},
         "Comercio en yuanes", "Renminbi Trade", "Contratos con China pagados en su moneda.", "Contracts with China paid in its currency.")

f("X16", [["X4"]], 10, "Generic_Public_Works", [FOR, ECO], [idea("mdr_mon_mcc_compact"), opin("USA", "mdr_mon_rel_15")],
  "Compacto del Milenio", "Millennium Challenge Compact", "Cuatro años de fondos para agua, energía, salud y ferrocarril.", "Four years of funds for water, energy, health and railways.", avail="date > 2007.1.1")
f("X17", [["X4"]], 10, "focus_generic_financial_agreement", [FOR, ECO], [money(0.07), opin("USA", "mdr_mon_rel_15")],
  "Acuerdo marco de comercio e inversión", "Trade and Investment Framework", "Un marco para comerciar con los Estados Unidos.", "A framework to trade with the United States.", avail="date > 2004.1.1")
f("X18", [["X4"]], 10, "Generic_Volunteer_Corps", [FOR, INT], [stab(0.02), pp(13)],
  "Voluntarios del Cuerpo de Paz", "Peace Corps Volunteers", "Profesores de inglés en cada aimag.", "English teachers in every aimag.")
f("X19", [["X5"]], 10, "focus_generic_industrialists", [FOR, ECO], [idea("mdr_mon_japan_aid")],
  "Ayuda oficial de Japón", "Japanese Official Aid", "Tokio es el mayor donante.", "Tokyo is the largest donor.")
f("X20", [["X19"]], 10, "economic_prosperity", [FOR, ECO], [growth(), opin("JAP", "mdr_mon_rel_25")],
  "Acuerdo de asociación económica con Japón", "Economic Partnership with Japan", "Aranceles bajos para carne, cachemira y minerales.", "Low tariffs for meat, cashmere and minerals.", avail="date > 2015.1.1")
f("X21", [["X20"]], 10, "focus_generic_university_1", [FOR, RES], [pp(17), stab(0.02)],
  "Becas japonesas", "Japanese Scholarships", "Ingenieros mongoles que estudian en Tokio.", "Mongolian engineers studying in Tokyo.")
f("X22", [["X6"]], 10, "focus_generic_worker_expansion", [FOR, ECO], [money(0.05), stab(0.02)],
  "Trabajadores en Corea del Sur", "Workers in South Korea", "Las remesas de los mongoles en Seúl llegan a casa.", "Remittances from Mongols in Seoul reach home.")
f("X23", [["X6"]], 10, "focus_generic_democratic_asia", [FOR, ECO], [money(0.05), opin("KOR", "mdr_mon_rel_15")],
  "Inversión coreana", "Korean Investment", "Supermercados, bancos y construcción de Seúl.", "Supermarkets, banks and construction from Seoul.")
f("X24", [["X15"]], 10, "focus_generic_league_of_nations", [FOR], [pp(29), stab(0.02)],
  "Neutralidad activa en la ONU", "Active Neutrality at the UN", "Votamos según el caso, no según el vecino.", "We vote case by case, not by neighbour.")
f("X25", [["X15"]], 10, "focus_generic_democratic_europe", [FOR, POL], [pp(23), stab(0.02)],
  "Presidencia de la Comunidad de Democracias", "Presiding the Community of Democracies", "Mongolia dirige el foro de 2011 a 2013.", "Mongolia chairs the forum from 2011 to 2013.", avail="date > 2011.1.1")
f("X26", [["X25"]], 10, "Generic_Liberty_Calling", [FOR, POL], [stab(0.03), pp(17)],
  "Cumbre de democracias", "Democracies Summit", "Gobiernos de cuatro continentes visitan Ulán Bator.", "Governments from four continents visit Ulaanbaatar.")
f("X27", [["X3"]], 10, "focus_generic_conference", [FOR], [idea("mdr_mon_peace_hub")],
  "Mediación entre Pyongyang y Tokio", "Mediating Between Pyongyang and Tokyo", "Ulán Bator reúne a dos gobiernos que no se hablan.", "Ulaanbaatar gathers two governments that do not talk.", avail="date > 2012.1.1")
f("X28", [["X2"]], 10, "Generic_Naval_Treaty", [FOR, MLAW], [stab(0.03), pp(23)],
  "Garantías de las potencias nucleares", "Nuclear Powers' Guarantees", "Las cinco potencias firman una declaración sobre la seguridad de Mongolia.", "The five powers sign a declaration on Mongolia's security.", avail="date > 2012.1.1")
f("X29", [["X8"]], 10, "European_Society", [FOR, ECO], [money(0.07), opin("GER", "mdr_mon_rel_15")],
  "Acuerdo de asociación con la UE", "EU Partnership Agreement", "Diálogo político, comercio y cooperación.", "Political dialogue, trade and cooperation.", avail="date > 2016.1.1")
f("X30", [["X8"]], 10, "Generic_Austria_Friend", [FOR, RES], [pp(13), stab(0.02)],
  "Alemania, socio de universidades", "Germany as University Partner", "Una universidad alemana en Ulán Bator y becas para ingenieros.", "A German university in Ulaanbaatar and scholarships for engineers.")
f("X31", [["X1"]], 10, "Generic_Arabia", [FOR], [opin("TUR", "mdr_mon_rel_15"), pp(11)],
  "Hermandad túrquica", "Turkic Brotherhood", "Turquía construye escuelas, mezquitas y becas.", "Turkey builds schools, mosques and scholarships.")
f("X32", [["X31"]], 10, "focus_generic_befriend_philippines", [FOR, INT], [opin("KAZ", "mdr_mon_rel_15"), stab(0.02)],
  "Kazajistán y los kazajos de Bayan-Ölgii", "Kazakhstan and the Kazakhs of Bayan-Ölgii", "Dos millones de kazajos y cien mil de ellos en nuestro oeste.", "Millions of Kazakhs, and over a hundred thousand of them in our west.")
f("X33", [["X1"]], 10, "Generic_Taj_Mahal", [FOR, ECO], [opin("IND", "mdr_mon_rel_15"), money(0.05)],
  "India, socio espiritual y estratégico", "India, a Spiritual and Strategic Partner", "Una línea de crédito de mil millones de dólares para infraestructura.", "A billion-dollar credit line for infrastructure.", avail="date > 2015.1.1")
f("X34", [["X1"]], 10, "focus_generic_communist_asia", [FOR], [pp(17), stab(0.01)],
  "Vietnam, Cuba y los viejos amigos", "Vietnam, Cuba and Old Friends", "Los lazos de la época socialista siguen vivos.", "The ties of the socialist era are still alive.")
f("X35", [["X9A"]], 10, "Generic_Redraw_Borders", [FOR, POL], [stab(0.03), pp(29)],
  "Ley de política exterior", "Foreign Policy Law", "El principio de tercer vecino queda escrito en la ley.", "The third-neighbour principle is written into law.")
f("X36", [["X9B"]], 10, "economic_un_money", [FOR, ECO], [idea("mdr_mon_renminbi_trade")],
  "Comercio en yuanes", "Trade in Renminbi", "Contratos con China pagados en su moneda.", "Contracts with China paid in its currency.")
f("X37", [["X9B"]], 10, "Generic_Imperial_China_Diplomacy", [FOR, ECO], [money(0.11), opin("CHI", "mdr_mon_rel_15")],
  "Préstamos del Banco de Desarrollo de China", "China Development Bank Loans", "Un crédito para minas y caminos, con condiciones.", "A loan for mines and roads, with conditions.")
f("X38", [["X9C"]], 10, "energy_ukraine", [FOR, ECO], [idea("mdr_mon_oil_dependence"), opin("SOV", "mdr_mon_rel_15")],
  "Combustible ruso", "Russian Fuel", "Un acuerdo de suministro por tren.", "A supply agreement by rail.")
f("X39", [["X9C"]], 10, "focus_generic_supply_line", [FOR, ECO], [money(0.11), opin("SOV", "mdr_mon_rel_15")],
  "Gasoducto Fuerza de Siberia 2", "Power of Siberia 2 Pipeline", "Un gasoducto ruso hacia China cruza Mongolia.", "A Russian gas pipeline to China crosses Mongolia.", avail="date > 2020.1.1")
f("X40", [["X9A"]], 10, "focus_generic_armed_neutrality", [FOR], [stab(0.03), ws(0.02)],
  "Equilibrio activo", "Active Balance", "Visitas a Moscú y Pekín en el mismo mes.", "Visits to Moscow and Beijing in the same month.")
f("X41", [["X13"]], 10, "Generic_Pyramid", [FOR], [pp(31), stab(0.03)],
  "Neutralidad reconocida", "Recognised Neutrality", "Un estatus único, aceptado por la ONU.", "A unique status, accepted by the UN.")
f("X42", [["X41", "X27"]], 10, "Generic_Secret_Meeting", [FOR], [pp(23), stab(0.02)],
  "El Diálogo de Ulán Bator", "The Ulaanbaatar Dialogue", "Un foro anual para seguridad en el Noreste de Asia.", "An annual forum on Northeast Asian security.")
f("X43", [["X29", "X20", "X16", "X23"]], 10, "focus_generic_approach_the_west", [FOR, ECO], [growth(), stab(0.03)],
  "Una red de socios", "A Network of Partners", "Ninguno de los socios pesa más que los otros.", "No partner weighs more than the others.")
f("X44", [["X42", "X43"]], 10, "Generic_Imperial_China", [FOR, STA], [pp(41), stab(0.05)],
  "La diplomacia de la estepa", "Steppe Diplomacy", "Un país pequeño que se hace oír.", "A small country that gets heard.")
f("X45", [["X8"]], 10, "focus_generic_conference", [FOR], [pp(17), stab(0.02)],
  "Socio de la OSCE", "OSCE Partner", "Mongolia ingresa a la OSCE en 2012.", "Mongolia joins the OSCE in 2012.", avail="date > 2012.1.1")
f("X46", [["X4"]], 10, "Generic_Austria_Friend", [FOR, ECO], [money(0.05), opin("USA", "mdr_mon_rel_15")],
  "Candidatura a APEC", "APEC Candidacy", "Entrar al foro económico del Pacífico.", "Joining the Pacific economic forum.")

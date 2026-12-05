# Politics branch, part 2: trunk before 2008 and the depth of the three paths (A democracy, B party state, C strongman).
# Runs inside make_mongolia.py (f, idea_def, aim, helpers and filters are in scope).

# ---- spirits ----
idea_def("mdr_mon_land_privatization", "farmers", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "Tierra privatizada", "Privatised Land", "Cada familia puede ser dueña del terreno de su ger.", "Every family can own the plot under its ger.")
idea_def("mdr_mon_child_money", "ARG_social_welfare_fund_ns", {"stability_factor": 0.04, "political_power_gain": -0.02},
         "Dinero para los niños", "Child Money", "Un pago mensual por cada hijo, pagado con la renta minera.", "A monthly payment for every child, paid from mining rents.")
idea_def("mdr_mon_independent_judiciary", "European_Commission", {"stability_factor": 0.03, "receiving_investment_cost_modifier": -0.03},
         "Justicia independiente", "Independent Judiciary", "Los jueces ya no responden al gobierno de turno.", "Judges no longer answer to the government of the day.")
idea_def("mdr_mon_women_quota", "well_balanced", {"stability_factor": 0.02, "research_speed_factor": 0.03},
         "Cuota de mujeres", "Women's Quota", "Un tercio de las listas es de mujeres.", "A third of the candidate lists are women.")
idea_def("mdr_mon_deliberation", "KOR_democracy", {"stability_factor": 0.03, "political_power_gain": 0.03},
         "Democracia deliberativa", "Deliberative Democracy", "Los ciudadanos sorteados discuten las reformas antes de votarlas.", "Citizens chosen by lot debate reforms before they are voted on.")
idea_def("mdr_mon_party_youth", "national_unity", {"political_power_gain": 0.07, "war_support_factor": 0.03},
         "Juventud del partido", "Party Youth", "Una cantera de cuadros fieles desde la escuela.", "A nursery of loyal cadres from school age.")
idea_def("mdr_mon_nomenklatura", "CZE_reform_of_the_ministries_idea", {"political_power_factor": 0.07, "stability_factor": -0.02},
         "Nomenklatura", "Nomenklatura", "Los cargos se reparten desde la cúpula del partido.", "Posts are handed out from the top of the party.")
idea_def("mdr_mon_state_fiefs", "bul_nationalized_industry", {"political_power_gain": 0.05, "productivity_growth_modifier": -0.003},
         "Empresas estatales como feudos", "State Firms as Fiefdoms", "Cada empresa pública tiene un jefe de partido.", "Every state company has a party boss.")
idea_def("mdr_mon_emergency_rule", "goal_generic_military_dictatorship", {"political_power_factor": 0.11, "stability_factor": -0.04},
         "Estado de emergencia", "State of Emergency", "Toque de queda y decretos en lugar de leyes.", "Curfews and decrees instead of laws.")
idea_def("mdr_mon_judicial_purge", "parliament_burn", {"political_power_factor": 0.09, "stability_factor": -0.03},
         "Jueces purgados", "Purged Courts", "Los jueces díscolos fueron reemplazados.", "Defiant judges have been replaced.")
idea_def("mdr_mon_leader_cult", "temujin_heir", {"war_support_factor": 0.07, "political_power_gain": 0.05, "stability_factor": -0.02},
         "Culto al líder", "Cult of the Leader", "Estatuas, canciones y un nuevo Gengis.", "Statues, songs and a new Chinggis.")
idea_def("mdr_mon_cronies", "mining_smear_campaign", {"tax_gain_multiplier_modifier": -0.03, "political_power_gain": 0.04},
         "Mineros amigos del líder", "The Leader's Mining Friends", "Las licencias van a quien le debe un favor.", "Licences go to whoever owes a favour.")

# ---- trunk before 2008 ----
f("P13", [["P2"]], 10, "Generic_Public_Works", [POL, ECO], [idea("mdr_mon_land_privatization"), pp(23)],
  "Privatización de la tierra", "Land Privatisation",
  "La ley de 2003 entrega el terreno de cada ger a su familia, empezando por Ulán Bator.",
  "The 2003 law gives every family the plot under its ger, starting in Ulaanbaatar.", avail="date > 2002.6.1")
f("P14", [["P13"]], 10, "Generic_Working_Class_Family", [POL, EXP], [idea("mdr_mon_child_money"), money(-0.05)],
  "Dinero para los niños", "Child Money", "Un pago mensual por hijo, financiado por la renta del cobre y el oro.",
  "A monthly payment per child, funded by copper and gold rents.", avail="date > 2005.1.1")
f("P15", [["P4"]], 10, "Generic_Ripping_Papers", [POL, COR, ECO], [corr_down(), money(0.07)],
  "Ingreso a la EITI", "Joining the EITI", "Publicar lo que pagan las mineras es la condición para que los socios confíen.",
  "Publishing what the mining companies pay is the condition for partners to trust us.", avail="date > 2006.6.1")
f("P16", [["P3"]], 10, "Generic_Factionalism", [POL], [party(P_DP, 0.05), stab(0.03)],
  "Ley de partidos", "Law on Political Parties", "Reglas claras para inscribir partidos y financiarlos.",
  "Clear rules for registering and funding parties.")
f("P17", [["P5"]], 10, "Election_graphics", [POL], [party(P_MPP, 0.05), pp(29)],
  "El presidente Enkhbayar", "President Enkhbayar", "El exprimer ministro gana la presidencia en 2005 y el partido controla ambos cargos.",
  "The former prime minister wins the presidency in 2005 and the party holds both posts.", avail="date > 2005.6.1")

# ---- path A: democracy ----
f("P14A", [["P7A"]], 10, "Generic_Liberalism", [POL], [stab(0.03), pp(19)],
  "Voto electrónico y comisión electoral", "E-Voting and an Electoral Commission",
  "Las máquinas de 2012 aceleran el conteo y una comisión vigila el proceso.",
  "The 2012 machines speed up the count and a commission watches the process.", avail="date > 2011.6.1")
f("P15A", [["P14A"]], 10, "Generic_Public_Works", [POL], [party(P_DP, 0.05), stab(0.03)],
  "Sistema electoral mixto", "Mixed Electoral System", "Parte de los escaños va por distrito y parte por lista de partido.",
  "Some seats go by district and some by party list.")
f("P16A", [["P15A"]], 10, "Generic_Woman", [POL], [idea("mdr_mon_women_quota")],
  "Cuota de mujeres", "Women's Quota", "Una cuota en las listas para llegar al Gran Jural.", "A quota on the lists to reach the Great Khural.")
f("P17A", [["P14A"]], 10, "Generic_Cult_of_Reason", [POL], [idea("mdr_mon_deliberation")],
  "Sondeos deliberativos", "Deliberative Polling", "Ciudadanos elegidos al azar debaten la reforma constitucional con expertos.",
  "Randomly chosen citizens debate constitutional reform with experts.", avail="date > 2015.1.1")
f("P12A", [["P8A"]], 10, "Generic_Barricade", [POL, INT], [idea("mdr_mon_independent_judiciary"), pp(17)],
  "Consejo judicial independiente", "Independent Judicial Council", "Los jueces se eligen entre ellos, no los nombra el presidente.",
  "Judges are picked by their peers, not named by the president.")
f("P13A", [["P12A"]], 10, "Generic_Policeman", [POL, COR], [corr_down(), pp(13)],
  "Fiscales anticorrupción", "Anti-Corruption Prosecutors", "Una fiscalía propia para los delitos de funcionarios.", "A prosecutor's office of its own for official crime.")
f("P20A", [["P12A"]], 10, "Generic_Red_Cross", [POL, INT], [stab(0.03), "mdr_mon_ngo_free = yes"],
  "Defensor del Pueblo", "Human Rights Ombudsman", "Una comisión de derechos humanos que cualquiera puede llamar.",
  "A human rights commission that anyone can call on.")
f("P18A", [["P7A"]], 10, "Generic_Ripping_Papers", [POL, INT], ["mdr_mon_media_step_down = yes", stab(0.02)],
  "Ley de acceso a la información", "Freedom of Information Law", "Los documentos del Estado, abiertos a periodistas y ciudadanos.",
  "State documents open to journalists and citizens.")
f("P19A", [["P18A"]], 10, "Generic_Liberty_Calling", [POL, INT], ["mdr_mon_media_step_down = yes", pp(17)],
  "Radiotelevisión pública independiente", "Independent Public Broadcaster", "Un directorio elegido por el Gran Jural, sin comisarios del gobierno.",
  "A board chosen by the Great Khural, without government commissars.")
f("P21A", [["P13A"], ["P16A"], ["P17A"]], 10, "Generic_Iconoclasts", [POL, STA], [stab(0.07), pp(31)],
  "Una isla de democracia", "An Island of Democracy", "Entre Rusia y China, Mongolia es el país libre de la estepa.",
  "Between Russia and China, Mongolia is the free country of the steppe.", ai=aim(15, (1.7, "has_government = democratic")))

# ---- path B: party state ----
f("P12B", [["P7B"]], 10, "Generic_Workers_Democracy", [POL], ["mdr_mon_union_state = yes", pp(23)],
  "Sindicatos del partido", "Party Unions", "La central sindical vuelve a ser correa de transmisión.", "The union federation becomes a transmission belt again.")
f("P13B", [["P12B"]], 10, "Generic_Socialist_Volunteers", [POL], [idea("mdr_mon_party_youth")],
  "Juventud del partido", "Party Youth", "Una cantera de cuadros fieles desde la escuela.", "A nursery of loyal cadres from school age.")
f("P14B", [["P7B"]], 10, "Generic_Secret_Meeting", [POL], [idea("mdr_mon_nomenklatura")],
  "Candidatos desde arriba", "Candidates from Above", "El comité central elige a los candidatos de cada distrito.", "The central committee picks the candidate in every district.")
f("P17B", [["P14B"]], 10, "Generic_Political_Purge", [POL, INT], [stab(0.03), pp(29)],
  "Tribunales de lealtad", "Loyalty Courts", "Los jueces aprenden a leer el humor del comité.", "Judges learn to read the committee's mood.")
f("P18B", [["P14B"]], 10, "Generic_Pawns", [POL], [party(P_DP, -0.09), party(P_MPP, 0.07)],
  "Oposición domesticada", "A Tamed Opposition", "Parte de la oposición acepta cargos a cambio de silencio.", "Part of the opposition accepts posts in exchange for silence.")
f("P19B", [["P18B"]], 10, "Generic_Factionalism", [POL], [pp(19), party(P_NAT, -0.03)],
  "Umbral electoral", "Electoral Threshold", "Los partidos chicos desaparecen del Gran Jural.", "Small parties vanish from the Great Khural.")
f("P15B", [["P9B"]], 10, "Generic_State_Socialism", [POL, ECO], [idea("mdr_mon_state_fiefs")],
  "Empresas estatales como feudos", "State Firms as Fiefdoms", "Cada empresa pública tiene su jefe de partido.", "Every state company has its party boss.")
f("P16B", [["P15B"]], 10, "Generic_Loadsamoney", [POL, ECO], [growth(), money(0.09)],
  "Banco de desarrollo", "Development Bank", "El banco estatal presta a las empresas que el partido elige.", "The state bank lends to the firms the party picks.")
f("P20B", [["P13B"]], 10, "Generic_Socialist_Man", [POL], [stab(0.05), ws(0.05)],
  "Socialismo con rasgos mongoles", "Socialism with Mongol Features", "Una ideología oficial que mezcla a Sükhbaatar con la estepa.",
  "An official ideology mixing Sükhbaatar with the steppe.")
f("P21B", [["P16B"], ["P17B"], ["P20B"]], 10, "Generic_Hammer_Star", [POL, STA], [stab(0.05), pp(37)],
  "El Estado-partido", "The Party State", "Las instituciones ya no son del Estado: son del partido.", "The institutions no longer belong to the state: they belong to the party.",
  ai=aim(12, (1.5, "has_government = communism")))

# ---- path C: the strongman ----
f("P12C", [["P7C"]], 10, "Generic_Coup02", [POL], [idea("mdr_mon_emergency_rule"), pp(31)],
  "Estado de emergencia permanente", "Permanent Emergency", "El decreto de 2008 nunca se levanta.", "The 2008 decree is never lifted.")
f("P13C", [["P12C"]], 10, "Generic_Intelligence_Gathering", [POL, INT], [pp(23), "mdr_mon_assembly_restricted = yes"],
  "Consejo de Seguridad Nacional", "National Security Council", "Un solo organismo decide quién es una amenaza.", "A single body decides who is a threat.")
f("P14C", [["P12C"]], 10, "Generic_Political_Purge", [POL, INT], [idea("mdr_mon_judicial_purge")],
  "Purga de jueces", "Purge of the Judges", "Los jueces díscolos pasan a ser inspectores de provincia.", "Defiant judges become provincial inspectors.")
f("P15C", [["P8C"]], 10, "Generic_Execute_Dissidents02", [POL, INT], ["mdr_mon_media_step_up = yes", pp(19)],
  "Prensa amordazada", "A Gagged Press", "Los diarios independientes cierran por deudas con el fisco.", "Independent papers close over tax debts.")
f("P16C", [["P13C"]], 10, "Generic_Cincinnatus", [POL], [idea("mdr_mon_leader_cult")],
  "Culto al líder", "Cult of the Leader", "Estatuas, canciones y un nuevo Gengis.", "Statues, songs and a new Chinggis.")
f("P17C", [["P9C"]], 10, "Generic_Command_Power", [POL, MIL], [exp(15), ws(0.05)],
  "Guardia presidencial", "Presidential Guard", "Un cuerpo de élite que responde solo al líder.", "An elite corps that answers only to the leader.")
f("P18C", [["P10C"]], 10, "Generic_Pawns", [POL, ECO], [idea("mdr_mon_cronies"), corr_up()],
  "Mineros amigos del líder", "The Leader's Mining Friends", "Las licencias van a quien le debe un favor.", "Licences go to whoever owes a favour.")
f("P19C", [["P11C"]], 10, "Generic_Ripping_Papers", [POL], [pp(37), stab(-0.02)],
  "Elecciones sin opción", "Elections Without Choice", "Se vota, pero la lista ya estaba escrita.", "People vote, but the list was already written.")
f("P20C", [["P13C"]], 10, "Generic_Policeman", [POL, INT], ["mdr_mon_surveillance_step_up = yes", pp(19)],
  "Agencia de seguridad", "Security Agency", "Una policía política con presupuesto propio.", "A political police with a budget of its own.")
f("P21C", [["P16C"], ["P19C"], ["P20C"]], 10, "Generic_Divine_Right", [POL, STA], [pp(57), stab(-0.02)],
  "El régimen del líder", "The Leader's Regime", "Todo el poder, de verdad, en una sola mano.", "All power, in earnest, in a single hand.",
  ai=aim(2, (3, "has_government = fascism"), (2, "has_government = neutrality")))

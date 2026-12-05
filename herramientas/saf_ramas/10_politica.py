# South Africa, politics branch (P): the Mbeki years, Polokwane, Zuma, Nasrec, Ramaphosa, the 2024 government of national unity.
# Runs inside make_sudafrica.py (f, idea_def, aim, ahist and the helpers are in scope).
# The AI follows history: ANC rule throughout (mdr_ai_elections.txt fixes SAF on party 5), Zuma from 2007, Ramaphosa from 2017, the GNU in 2024.

# ---- spirits ----
idea_def("mdr_saf_rainbow_constitution", "constitutional_changes", {"stability_factor": 0.04, "political_power_gain": 0.03},
         "Constitución arcoíris", "Rainbow Constitution", "La Carta de Derechos de 1996 es de las más amplias del mundo.", "The 1996 Bill of Rights is one of the broadest in the world.")
idea_def("mdr_saf_tripartite", "labour_unions", {"political_power_gain": 0.06, "stability_factor": 0.02, "productivity_growth_modifier": -0.002},
         "La alianza tripartita", "The Tripartite Alliance", "El ANC, el Partido Comunista y la central COSATU gobiernan juntos.", "The ANC, the Communist Party and the COSATU federation govern together.")
idea_def("mdr_saf_batho_pele", "dutch_GL_transparent_government_idea", {"political_power_factor": 0.05, "stability_factor": 0.02},
         "Batho Pele", "Batho Pele", "\"La gente primero\": normas de servicio para cada oficina pública.", "\"People first\": service standards for every public office.")
idea_def("mdr_saf_scorpions", "police_03", {"stability_factor": 0.02, "political_power_gain": 0.03},
         "Los Escorpiones", "The Scorpions", "Una unidad de fiscales e investigadores de élite contra el crimen y la corrupción.", "An elite unit of prosecutors and investigators against crime and corruption.")
idea_def("mdr_saf_floor_crossing", "generic_political_pressure", {"political_power_gain": 0.05, "stability_factor": -0.02},
         "Cruce de piso", "Floor-Crossing", "Los diputados pueden cambiar de partido sin perder el escaño; el ANC se queda con los que se van.", "MPs may switch parties without losing their seats; the ANC takes the defectors.")
idea_def("mdr_saf_scorpions_closed", "corruption_5", {"political_power_gain": 0.04, "stability_factor": -0.02},
         "Escorpiones disueltos", "Scorpions Disbanded", "Sin fiscales independientes, los poderosos respiran.", "Without independent prosecutors, the powerful breathe easier.")
idea_def("mdr_saf_zuma_faction", "african_tribalism", {"political_power_gain": 0.07, "stability_factor": -0.02},
         "La facción de Zuma", "The Zuma Faction", "Sindicatos, comunistas y la Liga Juvenil, unidos contra Mbeki.", "Unions, communists and the Youth League, united against Mbeki.")
idea_def("mdr_saf_technocrats", "corruption_1", {"stability_factor": 0.03, "productivity_growth_modifier": 0.002, "political_power_gain": -0.03},
         "Tecnócratas de Mbeki", "Mbeki's Technocrats", "Un gabinete económico que privilegia el déficit bajo y la inflación estable.", "An economic cabinet that prizes low deficits and stable inflation.")
idea_def("mdr_saf_nkandla", "corruption_6", {"political_power_gain": -0.03, "stability_factor": -0.03},
         "Escándalo de Nkandla", "Nkandla Scandal", "Más de 200 millones de rands en la casa privada del presidente.", "Over 200 million rand spent on the president's private home.")
idea_def("mdr_saf_state_capture", "corruption_9", {"tax_gain_multiplier_modifier": -0.05, "stability_factor": -0.04, "political_power_gain": 0.04, "productivity_growth_modifier": -0.003},
         "Captura del Estado", "State Capture", "Los Gupta eligen ministros y reparten contratos de las empresas públicas.", "The Guptas pick ministers and share out state-company contracts.")
idea_def("mdr_saf_ret_faction", "landowners", {"political_power_gain": 0.07, "receiving_investment_cost_modifier": 0.07},
         "Transformación económica radical", "Radical Economic Transformation", "La retórica que asusta a los inversionistas.", "A rhetoric that frightens investors.")
idea_def("mdr_saf_new_dawn", "corruption_2", {"stability_factor": 0.04, "political_power_gain": 0.03, "receiving_investment_cost_modifier": -0.05},
         "Nuevo amanecer", "New Dawn", "Un presidente empresario y una promesa de limpiar el Estado.", "A businessman president and a promise to clean up the state.")
idea_def("mdr_saf_zondo", "ukr_region_anti_corruption", {"political_power_gain": 0.04, "stability_factor": 0.02},
         "Comisión Zondo", "Zondo Commission", "Cuatro años de testimonios públicos sobre la captura del Estado.", "Four years of public testimony on state capture.")
idea_def("mdr_saf_batohi_npa", "police_01", {"stability_factor": 0.03, "political_power_factor": 0.03},
         "Fiscalía renovada", "A Renewed Prosecution Service", "Una fiscal general que sí procesa a poderosos.", "A national prosecutor who does prosecute the powerful.")
idea_def("mdr_saf_gnu", "coalition_army", {"stability_factor": 0.05, "receiving_investment_cost_modifier": -0.07, "political_power_gain": -0.02},
         "Gobierno de unidad nacional", "Government of National Unity", "El ANC gobierna con la Alianza Democrática, la IFP y otros siete partidos.", "The ANC governs with the DA, the IFP and seven other parties.")
idea_def("mdr_saf_cape_model", "decentralization_government_idea", {"stability_factor": 0.02, "tax_gain_multiplier_modifier": 0.03},
         "Modelo de Ciudad del Cabo", "Cape Town Model", "Auditorías limpias y servicios que funcionan: la vitrina de la oposición.", "Clean audits and services that work: the opposition's showcase.")
idea_def("mdr_saf_secrecy_law", "political_censorship", {"political_power_gain": 0.06, "stability_factor": -0.02},
         "Ley de secreto", "Secrecy Law", "Amenaza con cárcel a quien publique información clasificada.", "Threatens prison for publishing classified information.")
idea_def("mdr_saf_traditional_leaders", "BOT_house_of_chiefs", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "Líderes tradicionales", "Traditional Leaders", "Reyes y jefes con un lugar en la ley y en los consejos locales.", "Kings and chiefs with a place in law and in local councils.")
idea_def("mdr_saf_multiparty_charter", "Parliamentary_republic_idea", {"stability_factor": 0.02, "political_power_gain": 0.03},
         "Carta multipartidaria", "Multi-Party Charter", "Siete partidos prometen gobernar juntos si le quitan la mayoría al ANC.", "Seven parties promise to govern together if they strip the ANC of its majority.")
idea_def("mdr_saf_minority_rule", "ukr_congress_idea", {"political_power_gain": -0.05, "stability_factor": -0.03},
         "Gobierno minoritario", "Minority Government", "Cada ley se negocia votos a voto.", "Every law is negotiated vote by vote.")

# ---- trunk (1996-2007) ----
f("P1", [], 5, "constitution", [POL], [stab(0.06), idea("mdr_saf_rainbow_constitution"), pp(43)],
  "La Constitución de 1996", "The 1996 Constitution",
  "Una Constitución negociada que crea un Estado unitario con nueve provincias y un tribunal constitucional con poder real.",
  "A negotiated constitution creating a unitary state with nine provinces and a constitutional court with real power.", ai=45)
f("P2", [["P1"]], 10, "SAF_ANC_focus", [POL], [party(P_ANC, 0.07), pp(31)],
  "La presidencia de Mbeki", "The Mbeki Presidency",
  "Thabo Mbeki sucede a Mandela en junio de 1999 y concentra el poder en la presidencia.",
  "Thabo Mbeki succeeds Mandela in June 1999 and concentrates power in the presidency.", ai=40)
f("P3", [["P2"]], 10, "Generic_Workers_Democracy", [POL, STA], [idea("mdr_saf_tripartite"), party(P_SACP, 0.03)],
  "La alianza tripartita", "The Tripartite Alliance",
  "El ANC mantiene el pacto con el Partido Comunista y COSATU, a costa de frenar las reformas de mercado.",
  "The ANC keeps its pact with the Communist Party and COSATU, at the price of slowing market reforms.", ai=30)
f("P4", [["P2"]], 10, "BRA_electoral_reforms", [POL, INT], [idea("mdr_saf_batho_pele"), corr_down()],
  "Batho Pele y el servicio público", "Batho Pele and the Public Service",
  "Normas de atención, concursos de cargos y una escala salarial común para los funcionarios.",
  "Service norms, open competition for posts and a common pay scale for public servants.", ai=30)
f("P5", [["P2"]], 10, "SAF_DA_focus", [POL], [party(P_DA, 0.05), stab(0.02)],
  "Nace la Alianza Democrática", "The Democratic Alliance is Born",
  "El Partido Demócrata y el Nuevo Partido Nacional se unen en 2000: la oposición liberal gana un rostro.",
  "The Democratic Party and the New National Party merge in 2000: the liberal opposition gains a face.", avail="date > 2000.6.1", ai=25)
f("P6", [["P4"]], 10, "Generic_Policeman", [POL, COR], [idea("mdr_saf_scorpions"), corr_down()],
  "Los Escorpiones", "The Scorpions",
  "La Dirección de Operaciones Especiales de Fiscales (2001) investiga a ministros, jefes de policía y empresarios.",
  "The Directorate of Special Operations (2001) investigates ministers, police chiefs and businessmen.", avail="date > 2001.1.1", ai=25)
f("P7", [["P5"]], 10, "elections_rigged", [POL], [idea("mdr_saf_floor_crossing"), party(P_ANC, 0.05), party(P_DA, -0.03)],
  "La ley de cruce de piso", "The Floor-Crossing Law",
  "Entre 2002 y 2007 los diputados cambian de partido en dos ventanas; el ANC y los partidos chicos ganan.",
  "From 2002 to 2007 MPs switch parties in two windows; the ANC and small parties gain.", avail="date > 2002.9.1", ai=20)
f("P8", [["P3"], ["P7"]], 10, "elections_01", [POL], [party(P_ANC, 0.07), stab(0.05), pp(41)],
  "Las elecciones de 2004", "The 2004 Elections",
  "El ANC gana el 69,7% y más de dos tercios del Parlamento, con la oposición dividida.",
  "The ANC wins 69.7% and more than two thirds of Parliament, with the opposition divided.", avail="date > 2004.4.1", ai=40)
f("P9", [["P6"]], 10, "Generic_Ripping_Papers", [POL, COR], ["country_event = { id = mdr_saf.7 }", pp(-17), corr_up()],
  "El caso Schabir Shaik", "The Schabir Shaik Case",
  "El asesor financiero de Jacob Zuma es condenado por corrupción en 2005 y el presidente destituye a su vice.",
  "Jacob Zuma's financial adviser is convicted of corruption in 2005 and the president dismisses his deputy.", avail="date > 2005.6.1", ai=30)
f("P10", [["P4"]], 10, "Decentralization", [POL, INT], [stab(0.03), build(GAU, "infrastructure")],
  "Gobierno local y metrópolis", "Local Government and the Metros",
  "La ley de 2000 crea municipios únicos y fusiona las ciudades en grandes metrópolis.",
  "The 2000 law creates single municipalities and merges the cities into big metros.", avail="date > 2000.3.1", ai=22)
f("P11", [["P8"], ["P9"]], 10, "Election", [POL], ["country_event = { id = mdr_saf.8 }", pp(37), party(P_ANC, 0.03)],
  "El congreso de Polokwane", "The Polokwane Conference",
  "En diciembre de 2007 las bases del ANC deben elegir entre Mbeki y Jacob Zuma.",
  "In December 2007 the ANC rank and file must choose between Mbeki and Jacob Zuma.", avail="date > 2007.11.1", ai=40)

# ---- path A: Zuma (historical) ----
f("P12A", [["P11"]], 10, "SAF_ANC_focus", [POL], [idea("mdr_saf_zuma_faction"), party(P_ANC, 0.03), party(P_SACP, 0.05)],
  "El triunfo de Zuma", "Zuma Triumphs",
  "Zuma derrota a Mbeki con el 60% de los delegados y el ANC cambia de dueño.",
  "Zuma beats Mbeki with 60% of delegates and the ANC changes hands.", mutex=("P12B",), ai=40)
f("P13A", [["P12A"]], 10, "Generic_Redraw_Borders", [POL, STA], ["mdr_saf_cope_split = yes"],
  "La caída de Mbeki y el COPE", "Mbeki's Fall and COPE",
  "Mbeki es llamado a renunciar en septiembre de 2008 y sus aliados fundan el Congreso del Pueblo.",
  "Mbeki is recalled in September 2008 and his allies found the Congress of the People.", avail="date > 2008.9.1", ai=40)
f("P14A", [["P13A"]], 10, "Generic_Spy_Sabotage", [POL, COR], [corr_up(), tidea("mdr_saf_scorpions_closed", 1825)],
  "Disolución de los Escorpiones", "Disbanding the Scorpions",
  "En 2009 la unidad pasa a la policía como los Halcones, sin independencia.",
  "In 2009 the unit moves into the police as the Hawks, without independence.", avail="date > 2009.1.1", ai=35)
f("P15A", [["P13A"]], 10, "SAF_ANC_focus", [POL], [pp(47), stab(0.03), party(P_ANC, 0.05)],
  "La presidencia de Zuma", "The Zuma Presidency",
  "Tras las elecciones de abril de 2009 Jacob Zuma asume con 65,9% de los votos.",
  "After the April 2009 election Jacob Zuma takes office with 65.9% of the vote.", avail="date > 2009.4.1", ai=40)
f("P16A", [["P15A"]], 10, "corruption_in_egy_military", [POL, COR], ["country_event = { id = mdr_saf.10 }", idea("mdr_saf_nkandla"), corr_up()],
  "El escándalo de Nkandla", "The Nkandla Scandal",
  "La Protectora Pública halla que el presidente se benefició de obras de lujo pagadas por el Estado.",
  "The Public Protector finds the president benefited from luxury works paid for by the state.", avail="date > 2013.1.1", ai=35)
f("P17A", [["P15A"]], 10, "African_union_focus", [POL, ECO, COR], [idea("mdr_saf_state_capture"), corr_up(), money(-0.37)],
  "Los Gupta y la captura del Estado", "The Guptas and State Capture",
  "Una familia de empresarios indios ofrece ministerios, contratos de Eskom y Transnet y licencias de minas.",
  "A family of Indian businessmen offers ministries, Eskom and Transnet contracts and mining licences.", avail="date > 2010.1.1", ai=30)
f("P18A", [["P17A"]], 10, "money", [ECO, POL], ["country_event = { id = mdr_saf.2 }"],
  "Nenegate", "Nenegate",
  "En diciembre de 2015 Zuma cambia tres veces de ministro de Finanzas en cuatro días y el rand se hunde.",
  "In December 2015 Zuma changes finance ministers three times in four days and the rand collapses.", avail="date > 2015.12.1", ai=35)
f("P19A", [["P17A"]], 10, "judiciary", [POL, COR], [pp(-23), stab(0.03), party(P_DA, 0.03)],
  "\"La captura del Estado\", el informe", "The \"State of Capture\" Report",
  "La Protectora Pública Thuli Madonsela publica en 2016 su informe sobre los Gupta.",
  "Public Protector Thuli Madonsela publishes her report on the Guptas in 2016.", avail="date > 2016.10.1", ai=30)
f("P20A", [["P18A"]], 10, "Farmers_strike", [POL, ECO], [idea("mdr_saf_ret_faction"), party(P_ANC, 0.03), party(P_EFF, 0.03)],
  "Transformación económica radical", "Radical Economic Transformation",
  "Zuma y sus aliados prometen cambiar la propiedad de la tierra y la banca.",
  "Zuma and his allies promise to change land and bank ownership.", avail="date > 2016.1.1", ai=25)

# ---- path B: Mbeki stays (ahistorical) ----
f("P12B", [["P11"]], 10, "SAF_SANAC", [POL], [idea("mdr_saf_technocrats"), stab(0.05)],
  "Mbeki sigue al frente del ANC", "Mbeki Stays at the Head of the ANC",
  "El presidente conserva el partido y su equipo económico, pero la base sindical queda resentida.",
  "The president keeps the party and his economic team, but the union base stays resentful.", mutex=("P12A",), ai=ahist(3))
f("P13B", [["P12B"]], 10, "focus_generic_expand_gold_mining", [POL, ECO], [growth(), tidea("mdr_saf_technocrats", 1460)],
  "El equipo económico de Trevor Manuel", "Trevor Manuel's Economic Team",
  "Déficit de 1%, metas de inflación y una agencia de recaudación que cobra.",
  "A 1% deficit, inflation targets and a revenue service that collects.", ai=ahist(3))
f("P14B", [["P13B"]], 10, "Generic_Woman", [POL], [pp(31), stab(0.03)],
  "Una sucesión ordenada", "An Orderly Succession",
  "El partido elige al sucesor de Mbeki por consenso, sin pasar por una guerra de facciones.",
  "The party picks Mbeki's successor by consensus, with no factional war.", ai=ahist(3))
f("P15B", [["P14B"]], 10, "examine_foreign_laws", [POL, ECO], [party(P_ANC, 0.03), tidea("mdr_saf_cape_model", 1825)],
  "Reformar el ANC desde adentro", "Reforming the ANC from Within",
  "Elecciones primarias abiertas para las listas y un tribunal de ética del partido.",
  "Open primaries for the lists and a party ethics tribunal.", ai=ahist(3))

# ---- Nasrec and the two roads ----
f("P21", [["P20A", "P19A", "P15B"]], 10, "Election_graphics", [POL], ["country_event = { id = mdr_saf.12 }", pp(37)],
  "El congreso de Nasrec", "The Nasrec Conference",
  "En diciembre de 2017 el ANC elige entre Cyril Ramaphosa y Nkosazana Dlamini-Zuma.",
  "In December 2017 the ANC chooses between Cyril Ramaphosa and Nkosazana Dlamini-Zuma.", avail="date > 2017.11.1", ai=40)
f("P22R", [["P21"]], 10, "SAF_ANC_focus", [POL], ["country_event = { id = mdr_saf.13 }", idea("mdr_saf_new_dawn"), stab(0.05), party(P_ANC, 0.03)],
  "El nuevo amanecer de Ramaphosa", "Ramaphosa's New Dawn",
  "Ramaphosa gana por 179 votos. En febrero de 2018 Zuma renuncia y el vicepresidente jura como presidente.",
  "Ramaphosa wins by 179 votes. In February 2018 Zuma resigns and the deputy president is sworn in.", mutex=("P22Z",), avail="date > 2018.2.1", ai=40)
f("P23R", [["P22R"]], 10, "judiciary_reform", [POL, COR], [idea("mdr_saf_zondo"), corr_down()],
  "La Comisión Zondo", "The Zondo Commission",
  "El juez Raymond Zondo oye a ministros, empresarios y directores de empresas públicas.",
  "Judge Raymond Zondo hears ministers, businessmen and state-company bosses.", ai=40)
f("P24R", [["P22R"]], 10, "anti_corruption", [POL, COR], ["country_event = { id = mdr_saf.14 }", idea("mdr_saf_batohi_npa"), corr_down()],
  "Una fiscalía que procesa", "A Prosecution Service That Acts",
  "Shamila Batohi y la nueva unidad de investigación van tras los casos de la captura.",
  "Shamila Batohi and the new investigating directorate go after the capture cases.", avail="date > 2019.2.1", ai=35)
f("P25R", [["P22R"]], 10, "Generic_Public_Works", [ECO], [growth(), money(0.43)],
  "Plan de reconstrucción económica", "Economic Reconstruction Plan",
  "El plan de 2020 promete infraestructura, energía y empleo juvenil tras el golpe del COVID.",
  "The 2020 plan promises infrastructure, energy and youth jobs after the COVID blow.", avail="date > 2020.9.1", ai=30)
f("P26R", [["P23R"], ["P24R"]], 10, "elections4", [POL], [pp(29), stab(0.02), party(P_ANC, 0.03)],
  "La reelección de 2022", "The 2022 Re-election",
  "A pesar del caso Phala Phala, Ramaphosa gana otro mandato como líder del partido.",
  "Despite the Phala Phala affair, Ramaphosa wins another term as party leader.", avail="date > 2022.12.1", ai=35)
f("P22Z", [["P21"]], 10, "SAF_ANC_focus", [POL], [idea("mdr_saf_ret_faction"), pp(61), stab(-0.05)],
  "Gana la facción de Zuma", "The Zuma Faction Wins",
  "Dlamini-Zuma gana Nasrec y el partido va hacia la expropiación acelerada.",
  "Dlamini-Zuma wins Nasrec and the party heads toward accelerated expropriation.", mutex=("P22R",), ai=ahist(3))
f("P23Z", [["P22Z"]], 10, "SAF_EFF_focus", [POL], [party(P_EFF, 0.07), party(P_ANC, 0.03), pp(23)],
  "Pacto ANC-EFF", "The ANC-EFF Pact",
  "Los Luchadores por la Libertad Económica apoyan al gobierno a cambio de la nacionalización del Banco Central.",
  "The Economic Freedom Fighters back the government in exchange for nationalising the Reserve Bank.", ai=ahist(3))
f("P24Z", [["P23Z"]], 10, "Generic_Socialist_Industry", [POL, ECO], [money(-0.57), growth()],
  "Nacionalizar el Banco Central", "Nationalise the Reserve Bank",
  "El Estado se queda con el 100% del Banco de la Reserva y con él la política monetaria.",
  "The state takes 100% of the Reserve Bank and with it monetary policy.", ai=ahist(2))

# ---- 2024: the ANC loses its majority ----
f("P30", [["P26R"], ["P24Z"]], 10, "elections_01", [POL], ["country_event = { id = mdr_saf.5 }"],
  "Las elecciones de 2024", "The 2024 Elections",
  "El ANC cae a 40,2%: por primera vez desde 1994 no tiene mayoría y tiene que formar coalición.",
  "The ANC falls to 40.2%: for the first time since 1994 it has no majority and must build a coalition.", avail="date > 2024.5.29", ai=40)
f("P31A", [["P30"]], 10, "FRA_coalition_of_european_kings", [POL], [idea("mdr_saf_gnu"), party(P_DA, 0.05), party(P_IFP, 0.03), stab(0.05)],
  "Gobierno de unidad nacional", "Government of National Unity",
  "El ANC, la DA, la IFP y otros siete partidos reparten ministerios en junio de 2024.",
  "The ANC, DA, IFP and seven other parties share ministries in June 2024.", mutex=("P31B", "P31C"), ai=40)
f("P32A", [["P31A"]], 10, "SAF_DA_focus", [POL, ECO], [pp(31), money(0.37)],
  "Acuerdo de reformas con la DA", "Reform Agreement with the DA",
  "Ministros de la DA en Agricultura, Comunicaciones y Educación pactan reformas de mercado.",
  "DA ministers in Agriculture, Communications and Education agree on market reforms.", ai=35)
f("P33A", [["P32A"]], 10, "SAF_IFP_focus", [POL], [party(P_IFP, 0.05), stab(0.03)],
  "KwaZulu-Natal en el pacto", "KwaZulu-Natal in the Pact",
  "La IFP gobierna la provincia junto al ANC y la DA para frenar a la facción de Zuma.",
  "The IFP runs the province alongside the ANC and DA to hold back Zuma's faction.", ai=30)
f("P31B", [["P30"]], 10, "elections_01", [POL], [idea("mdr_saf_minority_rule"), pp(-23)],
  "Gobierno minoritario", "Minority Government",
  "El ANC gobierna sin pacto formal y negocia cada ley con quien quiera votarla.",
  "The ANC governs without a formal pact and bargains each law with whoever will vote for it.", mutex=("P31A", "P31C"), ai=ahist(2))
f("P31C", [["P30"]], 10, "SAF_EFF_focus", [POL, ECO], [party(P_EFF, 0.09), party(P_ANC, 0.03), stab(-0.05), pp(41)],
  "Pacto progresista", "Progressive Pact",
  "El ANC se alía con el EFF y con el partido de Zuma, y rechaza a la DA.",
  "The ANC allies with the EFF and Zuma's party, and rejects the DA.", mutex=("P31A", "P31B"), ai=ahist(2))

# ---- opposition, local government and the institutions ----
f("P40", [["P5"]], 10, "decentralized_economy", [POL, ECO], [idea("mdr_saf_cape_model"), party(P_DA, 0.03)],
  "El modelo de Ciudad del Cabo", "The Cape Town Model",
  "En 2006 la Alianza Democrática gobierna la ciudad y aprende a gestionar.",
  "In 2006 the Democratic Alliance runs the city and learns to govern.", avail="date > 2006.3.1", ai=20)
f("P41", [["P40"]], 10, "Generic_Factionalism", [POL], [party(P_DA, 0.05), stab(-0.02)],
  "Coaliciones en las metrópolis", "Metro Coalitions",
  "En 2016 la DA y el EFF toman Johannesburgo, Pretoria y Port Elizabeth, y los pactos duran poco.",
  "In 2016 the DA and EFF take Johannesburg, Pretoria and Port Elizabeth, and the pacts do not last.", avail="date > 2016.8.1", ai=25)
f("P42", [["P8"]], 10, "SAF_EFF_focus", [POL], [party(P_EFF, 0.09), stab(-0.02)],
  "El ascenso del EFF", "The Rise of the EFF",
  "Julius Malema funda en 2013 un partido de boinas rojas y se vuelve tercera fuerza en 2014.",
  "Julius Malema founds a party of red berets in 2013 and becomes the third force in 2014.", avail="date > 2013.7.1", ai=25)
f("P43", [["P41"]], 10, "parliament_box", [POL], [idea("mdr_saf_multiparty_charter"), party(P_DA, 0.03)],
  "Carta multipartidaria", "Multi-Party Charter",
  "Siete partidos de oposición firman en 2023 un pacto para sacar al ANC de la presidencia.",
  "Seven opposition parties sign a pact in 2023 to remove the ANC from the presidency.", avail="date > 2022.8.1", ai=20)
f("P44", [["P41"]], 10, "election2", [POL, INT], [stab(0.03), party(P_DA, 0.02)],
  "Reforma electoral de 2023", "The 2023 Electoral Reform",
  "Se permiten candidatos independientes a escaños nacionales y provinciales.",
  "Independent candidates are allowed for national and provincial seats.", avail="date > 2022.12.1", ai=25)
f("P45A", [["P8"]], 10, "elections_banned", [POL], ["mdr_saf_media_up = yes", idea("mdr_saf_secrecy_law")],
  "La ley de secreto", "The Secrecy Bill",
  "La Ley de Protección de la Información del Estado (2013) castiga con hasta 25 años la filtración.",
  "The Protection of State Information Bill (2013) punishes leaks with up to 25 years.", mutex=("P45B",), avail="date > 2010.1.1", ai=25)
f("P45B", [["P8"]], 10, "Generic_Liberalism", [POL], ["mdr_saf_media_down = yes", stab(0.03)],
  "Ley de acceso a la información", "Access to Information Act",
  "Se amplía la ley de 2000: ciudadanos y periodistas pueden pedir cualquier documento público.",
  "The 2000 act is widened: citizens and journalists can request any public document.", mutex=("P45A",), ai=10)
f("P46", [["P4"]], 10, "judiciary", [POL], [stab(0.03), pp(23)],
  "Instituciones del Capítulo 9", "The Chapter 9 Institutions",
  "La Protectora Pública, la Comisión de Derechos Humanos y el Auditor General reciben presupuesto propio.",
  "The Public Protector, the Human Rights Commission and the Auditor-General get their own budgets.", ai=25)
f("P47", [["P10"]], 10, "Zulu_Res", [POL, INT], [idea("mdr_saf_traditional_leaders"), party(P_IFP, 0.03)],
  "Líderes tradicionales", "Traditional Leaders",
  "La ley de 2003 reconoce a los reyes y jefes zulúes, xhosas y tswanas dentro del gobierno local.",
  "The 2003 law recognises Zulu, Xhosa and Tswana kings and chiefs inside local government.", avail="date > 2003.6.1", ai=20)
f("P48", [["P47"]], 10, "SAF_IFP_focus", [POL], [party(P_IFP, 0.05), stab(0.04)],
  "Paz con la IFP en KwaZulu-Natal", "Peace with the IFP in KwaZulu-Natal",
  "El ANC y la IFP comparten el gobierno de la provincia y bajan la violencia política.",
  "The ANC and the IFP share the provincial government and political violence falls.", ai=25)
f("P49", [["P46"]], 10, "anti_corruption", [POL, COR], [corr_down(), pp(17)],
  "El Auditor General", "The Auditor-General",
  "Las auditorías pasan de ser consejos a ser sanciones con poder de cobrar.",
  "Audits go from advice to sanctions with the power to recover money.", avail="date > 2018.6.1", ai=25)
f("P50", [["P49"], ["P23R"]], 10, "Election", [POL], [stab(0.05), pp(31)],
  "La democracia, treinta años después", "Democracy, Thirty Years On",
  "En 2024 el país cumple tres décadas de sufragio universal y un sistema que ya sobrevivió a una captura.",
  "In 2024 the country marks three decades of universal suffrage and a system that survived a capture.", avail="date > 2024.4.27", ai=20)

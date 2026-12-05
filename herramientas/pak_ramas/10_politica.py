# Politics and state: Musharraf's regime, the judges' crisis, three political paths, the parties, the institutions.
# Historical dates gate the focuses so the AI walks the real road (2008 PPP, 2013 PML-N, 2018 PTI, 2022 PML-N is done
# by mdr_ai_election_hold; here the tree only moves institutions and spirits).
f("P1", [], "focus_generic_military_dictatorship", [POL], [pp(41), idea("mdr_pak_chief_executive")],
  "El Ejecutivo Jefe", "The Chief Executive",
  "El golpe del 12 de octubre de 1999 sacó a Nawaz Sharif. Musharraf gobierna sin Parlamento y promete devolver el poder.",
  "The coup of 12 October 1999 ousted Nawaz Sharif. Musharraf rules without a parliament and promises to hand power back.", ai=40, cost=5)
f("P2", [["P1"]], "Focus_Parliament_Constitution", [POL], [stab(0.05), pp(23)],
  "La Corte valida el golpe", "The Court Validates the Coup",
  "En mayo de 2000 la Corte Suprema da tres años al régimen y le permite cambiar la Constitución.",
  "In May 2000 the Supreme Court gives the regime three years and lets it amend the Constitution.", avail="date > 2000.5.1", ai=30)
f("P3", [["P1"]], "anti_corruption", [POL, COR], [corr_down(), idea("mdr_pak_nab")],
  "Oficina Nacional de Rendición de Cuentas", "National Accountability Bureau",
  "Una oficina militar persigue a políticos corruptos: de paso también a los rivales del régimen.",
  "A military-run bureau hunts corrupt politicians, and the regime's rivals along the way.", ai=26)
f("P4", [["P2"]], "KHM_administration", [POL, INT], [idea("mdr_pak_devolution"), stab(0.02)],
  "Plan de devolución de 2001", "The 2001 Devolution Plan",
  "Nazims elegidos en distritos y tehsils: el poder baja de las provincias a los municipios.",
  "Elected nazims in districts and tehsils: power moves from the provinces down to the municipalities.", avail="date > 2001.8.1", ai=24)
f("P5", [["P2"]], "Election", [POL], [pp(31), fx("mdr_pak_referendum_2002")],
  "El referéndum de abril de 2002", "The April 2002 Referendum",
  "Musharraf pide cinco años más como presidente y dice sacar 98%. La oposición habla de fraude.",
  "Musharraf asks for five more years as president and claims 98%. The opposition cries fraud.", avail="date > 2002.3.1", ai=34)
f("P6", [["P5"]], "constitution", [POL], [pp(23), party(P_PMLQ, 0.05)],
  "Orden Marco Legal de 2002", "The 2002 Legal Framework Order",
  "El presidente puede disolver el Parlamento y se crea un Consejo de Seguridad Nacional: 29 enmiendas por decreto.",
  "The president may dissolve parliament and a National Security Council is created: 29 amendments by decree.", avail="date > 2002.7.1", ai=28)
f("P7", [["P6"]], "Duma_election", [POL], [party(P_PMLQ, 0.07), party(P_JI, 0.05), stab(0.03), rmidea("mdr_pak_chief_executive")],
  "Elecciones de octubre de 2002", "The October 2002 Election",
  "La Liga Musulmana (Q), hecha a medida, gana. La alianza religiosa MMA sube como nunca.",
  "The tailor-made Muslim League (Q) wins. The religious alliance MMA rises like never before.", avail="date > 2002.10.1", ai=30)
f("P8", [["P7"]], "const_reform_geo", [POL], [pp(29), stab(-0.02)],
  "La decimoséptima enmienda", "The Seventeenth Amendment",
  "Diciembre de 2003: el Parlamento aprueba lo que dictó el decreto de 2002 a cambio de que Musharraf deje el uniforme (promesa que no cumple).",
  "December 2003: parliament approves the 2002 decree in exchange for Musharraf dropping the uniform (a promise he breaks).", avail="date > 2003.12.1", ai=24)
f("P9", [["P7"]], "SOV_putin_dictator", [POL], [idea("mdr_pak_technocrat_pm"), growth()],
  "Shaukat Aziz, el banquero primer ministro", "Shaukat Aziz, the Banker Prime Minister",
  "Un ex ejecutivo de Citibank dirige la economía desde 2004: privatizaciones, bolsa y crecimiento de 7%.",
  "A former Citibank executive runs the economy from 2004: privatisations, the stock exchange and 7% growth.", avail="date > 2004.8.1", ai=30)
f("P10", [["P8"]], "focus_junta_militar_arm", [POL, MIL], [idea("mdr_pak_double_hat"), exp(10)],
  "El presidente de uniforme", "The President in Uniform",
  "Musharraf sigue como jefe del ejército y presidente a la vez.",
  "Musharraf stays on as army chief and president at once.", ai=22)
f("P11", [["P3"]], "liberal_press", [POL], [fx("mdr_pak_media_down")],
  "PEMRA y la televisión privada", "PEMRA and Private Television",
  "La ley de 2002 abre el aire a canales privados: Geo, ARY y decenas más rompen el monopolio de PTV.",
  "The 2002 law opens the air to private channels: Geo, ARY and dozens more break PTV's monopoly.", avail="date > 2002.3.1", ai=22)
f("P12", [["P11"]], "television", [POL, STA], [idea("mdr_pak_private_media"), stab(0.02)],
  "Geo TV y los talk shows", "Geo TV and the Talk Shows",
  "Los debates nocturnos cambian la política: el gobierno ya no controla la conversación.",
  "Late-night talk shows change politics: the government no longer controls the conversation.", ai=18)
f("P13", [["P10"], ["P12"]], "Basrah_protests", [POL, STA], [ev("mdr_pak.1")],
  "La crisis de los jueces", "The Judges' Crisis",
  "Marzo de 2007: Musharraf suspende al presidente de la Corte, Iftikhar Chaudhry. Abogados de negro salen a la calle.",
  "March 2007: Musharraf suspends Chief Justice Iftikhar Chaudhry. Lawyers in black take to the streets.", avail="date > 2007.3.1", ai=36)
f("P14", [["P13"]], "Russian_Emergency_Powers", [POL, STA], [rmidea("mdr_pak_double_hat"), ev("mdr_pak.2")],
  "El estado de emergencia", "The State of Emergency",
  "Tres de noviembre de 2007: Musharraf suspende la Constitución, destituye a los jueces y cierra los canales de televisión.",
  "3 November 2007: Musharraf suspends the Constitution, sacks the judges and shuts down the television channels.", avail="date > 2007.11.1", ai=34)

# Path A: back to civilian rule
f("P15A", [["P14"]], "BRA_democracy_triumphant", [POL], [stab(0.09), idea("mdr_pak_civilian_rule"), party(P_PPP, 0.05)],
  "El retorno a la democracia", "The Return to Democracy",
  "La Carta de la Democracia de Bhutto y Sharif se vuelve gobierno. Musharraf se va en agosto de 2008.",
  "The Bhutto–Sharif Charter of Democracy becomes government. Musharraf leaves in August 2008.", mutex=("P15B", "P15C"), ai=30)
f("P16A", [["P15A"]], "KHM_democratic_coalition", [POL], [pp(31), party(P_PPP, 0.05)],
  "El gobierno de Gilani", "The Gilani Government",
  "Una coalición lleva al PPP al poder tras el asesinato de Benazir Bhutto; Zardari es presidente.",
  "A coalition takes the PPP to power after Benazir Bhutto's assassination; Zardari becomes president.", avail="date > 2008.3.25")
f("P17A", [["P16A"]], "ARM_constitution", [POL], [stab(0.07), idea("mdr_pak_18th_amendment")],
  "La decimoctava enmienda", "The Eighteenth Amendment",
  "Abril de 2010: el presidente pierde el poder de disolver el Parlamento y las provincias ganan autonomía.",
  "April 2010: the president loses the power to dissolve parliament and the provinces gain autonomy.", avail="date > 2010.4.1")
f("P18A", [["P17A"]], "BRA_electoral_reforms", [POL], [stab(0.03), pp(19)],
  "Comisión Electoral independiente", "Independent Election Commission",
  "El órgano electoral deja de depender del gobierno de turno.",
  "The election body stops depending on the government of the day.", avail="date > 2010.8.1")
f("P19A", [["P18A"]], "BRA_the_2018_elections", [POL], [stab(0.05), party(P_PMLN, 0.04)],
  "La primera transición civil de 2013", "The First Civilian Handover of 2013",
  "Un gobierno elegido termina su mandato y le entrega el poder a otro: primera vez en la historia del país.",
  "An elected government finishes its term and hands power to another: a first in the country's history.", avail="date > 2013.6.5")
f("P20A", [["P19A"]], "anti_corruption", [POL, COR], [corr_down(), idea("mdr_pak_right_to_information")],
  "Derecho a la información", "Right to Information",
  "La ley de 2017 abre los archivos del Estado a los ciudadanos.",
  "The 2017 law opens state records to citizens.", avail="date > 2016.1.1")
f("P21A", [["P20A"]], "Election", [POL], [fx("mdr_pak_noconfidence"), party(P_PTI, 0.03)],
  "El voto de censura de 2022", "The 2022 No-Confidence Vote",
  "Abril de 2022: por primera vez un primer ministro cae por voto del Parlamento y no por golpe o tribunal.",
  "April 2022: for the first time a prime minister falls by a parliamentary vote, not by coup or court.", avail="date > 2022.4.1")
f("P22A", [["P17A", "P21A"]], "democracy", [POL, STA], [stab(0.07), pp(31), idea("mdr_pak_civil_supremacy")],
  "Supremacía civil", "Civilian Supremacy",
  "El Parlamento fija el presupuesto de defensa y los generales responden ante el primer ministro.",
  "Parliament sets the defence budget and generals answer to the prime minister.", avail="date > 2011.1.1")
f("P23A", [["P22A"]], "reduced_administrative_pressure", [POL, MLAW], [fx("mdr_pak_surveillance_down")],
  "Vigilancia con orden judicial", "Court-Ordered Surveillance",
  "Los servicios necesitan un juez para espiar a ciudadanos.", "The services need a judge to spy on citizens.")
f("P24A", [["P19A"]], "MNT_democracy", [POL, INT], [stab(0.04), pp(17)],
  "Gobiernos locales con presupuesto", "Local Governments with a Budget",
  "Cada provincia fija sus propios impuestos locales.", "Each province sets its own local taxes.", avail="date > 2015.1.1")

# Path B: the Establishment
f("P15B", [["P14"]], "geo_militar_junta", [POL], [pp(47), idea("mdr_pak_hybrid_regime")],
  "El Establishment: en la misma página", "The Establishment: On the Same Page",
  "Los generales gobiernan por detrás de gobiernos civiles dóciles: eso es el 'régimen híbrido'.",
  "Generals rule from behind docile civilian governments: the 'hybrid regime'.", mutex=("P15A", "P15C"), ai=12)
f("P16B", [["P15B"]], "secret_police", [POL, INT], [pp(23), fx("mdr_pak_surveillance_up")],
  "La política del ISI", "ISI Politics",
  "Una sección política del servicio de inteligencia arma coaliciones y desarma partidos.",
  "A political wing of the intelligence service builds coalitions and breaks parties.")
f("P17B", [["P16B"]], "Generic_Policeman", [POL, MLAW], [idea("mdr_pak_military_courts"), pp(17)],
  "Tribunales militares", "Military Courts",
  "La vigésima primera enmienda (enero de 2015) deja que tribunales militares juzguen a civiles acusados de terrorismo.",
  "The twenty-first amendment (January 2015) lets military courts try civilians accused of terrorism.", avail="date > 2015.1.1")
f("P18B", [["P16B"]], "focus_generic_entrenched_patriotism", [POL], [party(P_PTI, 0.09), pp(19)],
  "El proyecto Imran Khan", "The Imran Khan Project",
  "Un campeón de cricket sin pasado de gobierno se prepara para ser la tercera fuerza que desplace a los clanes.",
  "A cricket champion with no record in government is groomed to be the third force that displaces the clans.", avail="date > 2011.10.1")
f("P19B", [["P18B"]], "BRA_the_2018_elections", [POL], [party(P_PTI, 0.07), stab(-0.02)],
  "Elecciones de 2018", "The 2018 Election",
  "El PTI gana entre acusaciones de interferencia de los servicios y fallas en el conteo.",
  "The PTI wins amid claims of interference by the services and failures in the count.", avail="date > 2018.7.25")
f("P20B", [["P19B"]], "Paternal_Autocrat", [POL, MIL], [pp(37), exp(10), flag("mdr_pak_bajwa_extension")],
  "La extensión del jefe del ejército", "The Army Chief's Extension",
  "En 2019 el gobierno prolonga tres años el mando de Bajwa y la Corte exige una ley.",
  "In 2019 the government extends Bajwa's command by three years and the Court demands a law.", avail="date > 2019.8.1")
f("P21B", [["P17B"], ["P20B"]], "press_censorship", [POL], [fx("mdr_pak_media_up"), idea("mdr_pak_red_lines")],
  "Líneas rojas en los medios", "Red Lines for the Media",
  "Se censura a periodistas y canales que critican a los generales: la ley PECA castiga hasta los tuits.",
  "Journalists and channels that criticise generals are censored: the PECA law punishes even tweets.", avail="date > 2016.8.1")
f("P22B", [["P21B"]], "focus_generic_commission", [POL], [pp(31), stab(-0.03)],
  "Comité de coordinación civil-militar", "Civil-Military Coordination Council",
  "Un consejo económico con el jefe del ejército a la cabeza decide inversiones e inversores del Golfo.",
  "An economic council headed by the army chief decides investments and Gulf investors.", avail="date > 2021.1.1")
f("P23B", [["P22B"]], "Generic_Corporatism", [POL, ECO], [money(0.11), idea("mdr_pak_milbus")],
  "El imperio empresarial del ejército", "The Army's Business Empire",
  "Fundaciones militares manejan cemento, fertilizantes, bancos y escuelas: la economía de uniforme.",
  "Military foundations run cement, fertilisers, banks and schools: the economy in uniform.")

# Path C: direct rule
f("P15C", [["P14"]], "militaryjunta_revolut", [POL], [pp(71), idea("mdr_pak_martial_law"), stab(-0.05)],
  "Una nueva ley marcial", "A New Martial Law",
  "Se disuelven asambleas y se prohíben partidos: el modelo de Zia, otra vez.",
  "Assemblies are dissolved and parties banned: Zia's model, once more.", mutex=("P15A", "P15B"), ai=1.4)
f("P16C", [["P15C"]], "Generic_Violent_Coup", [POL, INT], [pp(31), fx("mdr_pak_surveillance_up")],
  "Gobernadores militares", "Military Governors",
  "Cada provincia tiene un general como gobernador.", "Every province gets a general as governor.")
f("P17C", [["P16C"]], "Paternal_Autocrat", [POL], [idea("mdr_pak_nsc_rule"), pp(23)],
  "El Consejo de Seguridad Nacional gobierna", "The National Security Council Governs",
  "El gabinete es un consejo de generales y tecnócratas.", "The cabinet is a council of generals and technocrats.")
f("P18C", [["P17C"]], "national_autocracy", [POL, INT], [fx("mdr_pak_media_up"), fx("mdr_pak_media_up")],
  "Medios bajo control militar", "Media under Military Control",
  "Los canales privados pasan por la oficina de prensa del ejército.",
  "Private channels pass through the army's press office.")
f("P19C", [["P18C"]], "Generic_Political_Killing", [POL], [stab(0.05), idea("mdr_pak_fear")],
  "Desapariciones forzadas", "Enforced Disappearances",
  "Activistas, nacionalistas baluches y periodistas desaparecen sin juicio.",
  "Activists, Baloch nationalists and journalists disappear without trial.")
f("P20C", [["P19C"]], "blr_referendum_belarus_2004", [POL], [tidea("mdr_pak_leader_referendum", 730), pp(41)],
  "Referéndum del Presidente", "The President's Referendum",
  "Un voto de sí o no confirma al jefe en el cargo por diez años.", "A yes-or-no vote confirms the chief in office for ten years.")
f("P25", [["P22A", "P23B", "P20C"]], "focus_DEN_national_unity", [POL, STA], [stab(0.05), pp(29)],
  "La forma del Estado", "The Shape of the State",
  "Veinte años después del golpe, el reparto de poder entre uniforme, partidos y tribunales ya tiene su forma.",
  "Twenty years after the coup, the split of power among uniform, parties and courts has taken its shape.", avail="date > 2018.1.1")

# Judiciary and elections
f("P26", [["P13"]], "MEX_Purge_corrupt_judges", [POL], [stab(0.03), idea("mdr_pak_lawyers_movement")],
  "El movimiento de los abogados", "The Lawyers' Movement",
  "Dos años de marchas devuelven a Chaudhry en marzo de 2009 y cambian la cultura judicial.",
  "Two years of marches restore Chaudhry in March 2009 and change the judicial culture.", avail="date > 2008.9.1", ai=22)
f("P27", [["P26"]], "Focus_Parliament_Constitution", [POL], [pp(19), fx("mdr_pak_judicial_activism")],
  "Activismo judicial: el suo motu", "Judicial Activism: Suo Motu",
  "La Corte abre causas por iniciativa propia: precios, hospitales, y hasta la cabeza del gobierno.",
  "The Court opens cases on its own: prices, hospitals, even the head of government.")
f("P28", [["P27"]], "MEX_Bribe_the_judiciary", [POL, COR], [pp(23), stab(-0.02)],
  "Gilani cae por desacato", "Gilani Falls for Contempt",
  "Junio de 2012: el primer ministro es destituido por la Corte por no reabrir causas de corrupción.",
  "June 2012: the prime minister is removed by the Court for not reopening corruption cases.", avail="date > 2012.6.1")
f("P29", [["P28"]], "unite_the_opposition", [POL], [party(P_PMLN, 0.05), stab(-0.02)],
  "Los Papeles de Panamá", "The Panama Papers",
  "Abril de 2016: la filtración lleva a la Corte a descalificar a Nawaz Sharif en julio de 2017.",
  "April 2016: the leak leads the Court to disqualify Nawaz Sharif in July 2017.", avail="date > 2017.7.1")
f("P30", [["P11"]], "Election_graphics", [POL, COR], [corr_down(), stab(0.02)],
  "Registro de votantes digital", "Digital Voter Rolls",
  "La base de datos NADRA limpia 37 millones de nombres falsos.", "The NADRA database purges 37 million bogus names.", avail="date > 2007.6.1")
f("P31", [["P30"]], "focus_generic_election", [POL], [pp(17), stab(0.02)],
  "Elecciones con cédula biométrica", "Biometric-ID Elections",
  "Voto con huella y papeleta con código en las urnas de 2013.", "Fingerprint voting and coded ballots at the 2013 polls.", avail="date > 2012.1.1")

# Parties
f("P32", [["P7"]], "Generic_Working_Class_Family", [POL], [party(P_PPP, 0.05)],
  "El legado de los Bhutto", "The Bhutto Legacy",
  "El PPP vive de la memoria de Zulfikar y Benazir: tres tumbas, un partido.",
  "The PPP lives off the memory of Zulfikar and Benazir: three graves, one party.", ai=16)
f("P33", [["P32"]], "focus_generic_welfare", [POL, STA], [party(P_PPP, 0.04), money(-0.05), stab(0.02)],
  "Programa Benazir de apoyo al ingreso", "Benazir Income Support Programme",
  "Desde 2008 manda pagos en efectivo a siete millones de mujeres pobres.",
  "From 2008 it sends cash payments to seven million poor women.", avail="date > 2008.7.1")
f("P34", [["P7"]], "Generic_Corporatism", [POL], [party(P_PMLN, 0.05)],
  "Los Sharif de Punjab", "The Sharifs of Punjab",
  "Un clan industrial gobierna Punjab y compite por todo Pakistán.", "An industrial clan rules Punjab and competes for all of Pakistan.", ai=16)
f("P35", [["P34"]], "Generic_Major_City", [POL, ECO], [party(P_PMLN, 0.04), build(CPUN, "infrastructure")],
  "Metro de Lahore y autopistas", "Lahore Metro and Motorways",
  "Obras visibles como bandera de gobierno.", "Visible public works as a government banner.", avail="date > 2013.6.5")
f("P36", [["P7"]], "Generic_Socialist_Volunteers", [POL], [party(P_PTI, 0.04), pp(11)],
  "Tehreek-e-Insaf, un partido nuevo", "Tehreek-e-Insaf, a New Party",
  "Fundado en 1996, el PTI se vuelve el partido de los jóvenes urbanos.", "Founded in 1996, the PTI becomes the party of urban youth.", ai=14)
f("P37", [["P36"]], "focus_generic_commission", [POL, STA], [party(P_PTI, 0.04), stab(0.02)],
  "Un Naya Pakistan", "A Naya Pakistan",
  "La promesa de acabar con la corrupción y construir un Estado de bienestar.",
  "The promise to end corruption and build a welfare state.", avail="date > 2013.6.5")
f("P38", [["P7"]], "Generic_Religious_Unity", [POL], [party(P_JI, 0.05), party(P_JUI, 0.03)],
  "La alianza religiosa MMA", "The Religious Alliance MMA",
  "Seis partidos islamistas gobiernan la Provincia de la Frontera y comparten el de Baluchistán.",
  "Six Islamist parties run the Frontier Province and share Balochistan.", avail="date > 2002.10.1", ai=14)
f("P39", [["P7"]], "Generic_Urban_Partisans", [POL, INT], [party(P_MQM, 0.05), stab(-0.02)],
  "El MQM y Karachi", "The MQM and Karachi",
  "El partido de los muhajires controla Karachi con huelgas, extorsión y votos.",
  "The muhajir party controls Karachi with strikes, extortion and votes.", ai=12)
f("P40", [["P39"]], "Generic_Policeman", [POL, INT], [stab(0.04), pp(13)],
  "Operación en Karachi", "The Karachi Operation",
  "Desde 2013 los Rangers y la policía reducen el control de las bandas y del MQM.",
  "From 2013 the Rangers and the police cut gang control and the MQM's grip.", avail="date > 2013.9.1")
f("P41", [["P36", "P34", "P32"]], "unite_the_opposition", [POL], [pp(23), stab(0.02)],
  "Pacto de gobernabilidad entre partidos", "Inter-Party Governability Pact",
  "Los grandes partidos acuerdan reglas mínimas para no dejarse llamar a golpes.",
  "The big parties agree minimum rules so they are not drawn into coups.", ai=10)

# ---- spirits of the politics branch ----
idea_def("mdr_pak_chief_executive", "generic_military_government", {"political_power_factor": 0.11, "stability_factor": -0.03},
         "Gobierno del Ejecutivo Jefe", "Chief Executive Rule", "Un general gobierna por decreto y promete elecciones en tres años.", "A general rules by decree and promises elections within three years.")
idea_def("mdr_pak_nab", "generic_corruption", {"political_power_gain": 0.07, "stability_factor": 0.02},
         "Oficina de Rendición de Cuentas", "Accountability Bureau", "Un organismo militar que persigue a corruptos, a veces con ojos puestos en la política.", "A military body that hunts the corrupt, sometimes with an eye on politics.")
idea_def("mdr_pak_devolution", "generic_political_reform", {"stability_factor": 0.03, "productivity_growth_modifier": 0.006},
         "Devolución a los distritos", "District Devolution", "Los nazims manejan escuelas, salud y policía local.", "Nazims run local schools, health and police.")
idea_def("mdr_pak_technocrat_pm", "modern_reformist", {"productivity_growth_modifier": 0.011, "receiving_investment_cost_modifier": -0.07},
         "Un tecnócrata en el gobierno", "A Technocrat in Government", "Un banquero maneja la economía con privatizaciones y bolsa.", "A banker runs the economy with privatisations and the stock market.")
idea_def("mdr_pak_double_hat", "generic_military_junta", {"political_power_factor": 0.09, "stability_factor": -0.02, "army_org_factor": 0.03},
         "Dos sombreros", "Two Hats", "El presidente es también jefe del ejército.", "The president is also army chief.")
idea_def("mdr_pak_private_media", "generic_propaganda", {"stability_factor": 0.02, "political_power_factor": -0.03},
         "Medios privados", "Private Media", "Muchos canales: la opinión pública pesa más y el gobierno la controla menos.", "Many channels: public opinion weighs more and the government controls it less.")
idea_def("mdr_pak_lawyers_movement", "generic_civil_support", {"stability_factor": 0.04, "political_power_factor": -0.02},
         "Movimiento de los abogados", "Lawyers' Movement", "Una clase de abogados organizada defiende el Estado de derecho.", "An organised bar defends the rule of law.")
idea_def("mdr_pak_civilian_rule", "democracy", {"stability_factor": 0.05, "political_power_factor": -0.03, "receiving_investment_cost_modifier": -0.04},
         "Gobierno civil", "Civilian Rule", "Los gobiernos salen de las urnas, aunque los generales miren de cerca.", "Governments come from the ballot box, though the generals watch closely.")
idea_def("mdr_pak_18th_amendment", "constitutional_changes", {"stability_factor": 0.04, "political_power_gain": 0.05, "productivity_growth_modifier": 0.005},
         "Decimoctava enmienda", "Eighteenth Amendment", "Más autonomía provincial y un presidente con menos poder.", "More provincial autonomy and a president with less power.")
idea_def("mdr_pak_right_to_information", "generic_political_reform", {"stability_factor": 0.02, "political_power_factor": 0.03},
         "Derecho a la información", "Right to Information", "Los ciudadanos pueden pedir cuentas al Estado.", "Citizens can ask the state for accounts.")
idea_def("mdr_pak_civil_supremacy", "KOR_democracy", {"stability_factor": 0.06, "political_power_factor": 0.04, "army_org_factor": -0.02},
         "Supremacía civil", "Civilian Supremacy", "Los uniformados obedecen a los civiles elegidos.", "The uniformed obey the elected civilians.")
idea_def("mdr_pak_hybrid_regime", "generic_military_junta", {"political_power_factor": 0.11, "stability_factor": 0.0, "army_org_factor": 0.03, "tax_gain_multiplier_modifier": -0.02},
         "Régimen híbrido", "Hybrid Regime", "Los generales gobiernan detrás de un gabinete civil.", "The generals rule behind a civilian cabinet.")
idea_def("mdr_pak_military_courts", "political_repression", {"stability_factor": 0.04, "political_power_gain": 0.05},
         "Tribunales militares", "Military Courts", "Civiles juzgados por uniformados: rápido, severo y sin apelación.", "Civilians tried by the uniformed: fast, harsh and without appeal.")
idea_def("mdr_pak_red_lines", "political_censorship", {"political_power_factor": 0.07, "stability_factor": -0.02},
         "Líneas rojas", "Red Lines", "Hay temas que los periodistas no pueden tocar.", "Some topics journalists may not touch.")
idea_def("mdr_pak_milbus", "army_corruption", {"tax_gain_multiplier_modifier": 0.03, "productivity_growth_modifier": -0.008, "army_org_factor": 0.02},
         "Milbus", "Milbus", "Las empresas militares dominan sectores enteros de la economía.", "Military-run firms dominate whole sectors of the economy.")
idea_def("mdr_pak_martial_law", "generic_military_junta", {"political_power_factor": 0.17, "stability_factor": -0.04, "war_support_factor": 0.04},
         "Ley marcial", "Martial Law", "Todo el poder pasa a los comandantes.", "All power goes to the commanders.")
idea_def("mdr_pak_nsc_rule", "generic_military_government", {"political_power_factor": 0.09, "army_org_factor": 0.03},
         "Gobierno del Consejo de Seguridad", "Security Council Government", "Generales y tecnócratas deciden por consejo.", "Generals and technocrats decide by council.")
idea_def("mdr_pak_fear", "generic_repression", {"stability_factor": 0.04, "political_power_gain": -0.04, "productivity_growth_modifier": -0.006},
         "Miedo en la calle", "Fear in the Street", "Las desapariciones callan a la oposición, pero también espantan a los inversores.", "Disappearances silence the opposition and scare off investors too.")
idea_def("mdr_pak_leader_referendum", "generic_civil_support", {"stability_factor": 0.09},
         "El plebiscito del jefe", "The Chief's Plebiscite", "Un sí confirmado por las urnas, por ahora.", "A yes confirmed at the ballot box, for now.")
idea_def("mdr_pak_emergency_2007", "generic_civil_unrest", {"stability_factor": -0.07, "political_power_factor": 0.07},
         "Estado de emergencia", "State of Emergency", "La Constitución está suspendida y los canales privados, apagados.", "The Constitution is suspended and private channels are off the air.")
idea_def("mdr_pak_judges_crisis", "generic_civil_unrest", {"stability_factor": -0.05, "political_power_gain": -0.07},
         "Crisis judicial", "Judicial Crisis", "Abogados en la calle y un presidente de la Corte suspendido.", "Lawyers on the streets and a suspended Chief Justice.")

# Afghanistan, the Taliban and the war on terror: strategic depth, 9/11, Waziristan, Swat, Abbottabad, Zarb-e-Azb, Kabul 2021.
f("A1", [], "align_to_afghanistan", [DIP, MIL], [idea("mdr_pak_strategic_depth"), pp(17)],
  "Profundidad estratégica", "Strategic Depth",
  "La doctrina del ejército: un Afganistán amigo protege la espalda frente a India.",
  "The army's doctrine: a friendly Afghanistan protects the rear against India.", ai=38, cost=5)
f("A2", [["A1"]], "align_to_taliban", [DIP], [idea("mdr_pak_taliban_ties"), opin("AFG", "mdr_pak_rel_25")],
  "El Emirato Islámico y Pakistán", "The Islamic Emirate and Pakistan",
  "Islamabad fue uno de tres países que reconoció a los talibanes en 1996. Sus mandos se formaron en madrasas pakistaníes.",
  "Islamabad was one of three countries that recognised the Taliban in 1996. Their commanders were trained in Pakistani madrasas.", ai=22)
f("A3", [["A1"]], "Jihadi_Fighters", [MIL, INT], [idea("mdr_pak_jihadi_legacy"), exp(10)],
  "La red de grupos armados", "The Network of Armed Groups",
  "Desde los años ochenta el ISI entrena grupos para Afganistán y Cachemira.",
  "Since the 1980s the ISI has trained groups for Afghanistan and Kashmir.", ai=18)

# 9/11: the choice
f("A4A", [["A1"]], "align_to_america", [DIP, FOR], [fx("mdr_pak_wot_ally"), opin("USA", "mdr_pak_rel_50"), pp(31)],
  "Con Estados Unidos: el giro de septiembre de 2001", "With the United States: the September 2001 U-Turn",
  "Powell llama a Musharraf: 'con nosotros o contra nosotros'. Pakistán abandona a los talibanes y abre su territorio a la coalición.",
  "Powell calls Musharraf: 'with us or against us'. Pakistan drops the Taliban and opens its territory to the coalition.",
  mutex=("A4B",), avail="date > 2001.9.12", ai=34)
f("A4B", [["A1"]], "attack_taliban" if False else "align_to_taliban", [DIP, FOR], [fx("mdr_pak_wot_defiance"), opin("USA", "mdr_pak_rel_neg_50"), ws(0.07)],
  "Con los talibanes", "With the Taliban",
  "Pakistán rechaza el ultimátum y protege a sus aliados afganos, con sanciones y riesgo de ataque estadounidense.",
  "Pakistan rejects the ultimatum and protects its Afghan allies, with sanctions and a risk of American attack.",
  mutex=("A4A",), avail="date > 2001.9.12", ai=aim(0.7, NOAI))
f("A5", [["A4A"]], "air_industry", [DIP, MIL], [fx("mdr_pak_us_bases"), pp(17)],
  "Bases y corredores logísticos", "Bases and Logistics Corridors",
  "Jacobabad, Shamsi y la ruta de Karachi a Torkham dan combustible y municiones a la guerra de Afganistán.",
  "Jacobabad, Shamsi and the Karachi–Torkham route feed the Afghan war with fuel and ammunition.", ai=30)
f("A6", [["A4A"]], "ExpandTrade", [ECO, DIP], [money(0.29), idea("mdr_pak_coalition_fund")],
  "Fondo de Apoyo de la Coalición", "Coalition Support Fund",
  "Washington reembolsa miles de millones de dólares por las operaciones en la frontera.",
  "Washington reimburses billions of dollars for operations on the border.", ai=30)
f("A7", [["A5"]], "ISA_Afghanistan", [DIP, MIL], [opin("USA", "mdr_pak_rel_25"), exp(10), idea("mdr_pak_major_ally")],
  "Aliado principal fuera de la OTAN", "Major Non-NATO Ally",
  "Junio de 2004: Pakistán recibe el estatus y compra aviones F-16.",
  "June 2004: Pakistan receives the status and buys F-16 aircraft.", avail="date > 2004.6.1", ai=28)
f("A8", [["A5"]], "border_patrol_increase", [MIL], [exp(15), idea("mdr_pak_tribal_ops")],
  "Operación en Waziristán del Sur", "South Waziristan Operation",
  "En 2004 el ejército entra en zonas tribales por primera vez desde 1947, con 800 muertos en dos años.",
  "In 2004 the army enters the tribal areas for the first time since 1947, with 800 dead in two years.", avail="date > 2004.3.1", ai=28)
f("A9", [["A8"]], "treaty2", [DIP, MIL], [fx("mdr_pak_waziristan_accord")],
  "El acuerdo de Waziristán Norte", "The North Waziristan Accord",
  "Septiembre de 2006: un pacto con las tribus a cambio de que no dejen cruzar a los combatientes. Los talibanes se rearman.",
  "September 2006: a pact with the tribes so they stop fighters crossing. The Taliban rearm.", avail="date > 2006.9.5", ai=22)
f("A10", [["A9"]], "Generic_Urban_Partisans", [MIL, INT], [ev("mdr_pak.4")],
  "La Mezquita Roja", "The Red Mosque",
  "Julio de 2007: el cerco a una mezquita de Islamabad deja más de cien muertos y desata una ola de atentados.",
  "July 2007: the siege of an Islamabad mosque leaves over a hundred dead and unleashes a wave of bombings.", avail="date > 2007.7.3", ai=32)
f("A11", [["A10"]], "chechen_jihad", [INT, STA], [fx("mdr_pak_ttp_rises"), stab(-0.04)],
  "Nace el Tehrik-e-Taliban Pakistán", "The Tehrik-e-Taliban Pakistan Is Born",
  "Diciembre de 2007: trece grupos se unen contra el Estado. Empieza una guerra interna que dura hasta hoy.",
  "December 2007: thirteen groups unite against the state. An internal war begins that lasts to this day.", avail="date > 2007.12.14", ai=30)
f("A12", [["A11"]], "afghan_na_offensive", [MIL], [exp(20), ws(0.05)],
  "Operación Rah-e-Rast: Swat", "Operation Rah-e-Rast: Swat",
  "En 2009 el ejército recupera el valle de Swat y más de dos millones de personas huyen.",
  "In 2009 the army retakes the Swat valley and over two million people flee.", avail="date > 2009.5.1", ai=30)
f("A13", [["A12"]], "attack_taliban", [MIL], [exp(20), idea("mdr_pak_counterinsurgency")],
  "Rah-e-Nijat: Waziristán del Sur", "Rah-e-Nijat: South Waziristan",
  "Octubre de 2009: 30.000 soldados entran al bastión del TTP.", "October 2009: 30,000 soldiers enter the TTP stronghold.", avail="date > 2009.10.1", ai=28)
f("A14A", [["A7"]], "drone", [MIL, DIP], [fx("mdr_pak_drone_tolerance")],
  "Tolerar los drones estadounidenses", "Tolerate American Drones",
  "Los ataques de la CIA continúan con consentimiento secreto y quejas públicas.",
  "CIA strikes go on with secret consent and public complaints.", mutex=("A14B",), ai=18)
f("A14B", [["A7"]], "army_antiair", [MIL, DIP], [opin("USA", "mdr_pak_rel_neg_25"), ws(0.05), fx("mdr_pak_drone_refusal")],
  "Rechazar los drones", "Refuse the Drones",
  "El gobierno exige que cesen y no autoriza más ataques desde territorio propio.",
  "The government demands they stop and authorises no more strikes from its territory.", mutex=("A14A",), ai=aim(5, (0, "date < 2011.1.1")))
f("A15", [["A13"]], "news_event" if False else "SOV_anti_isis" if False else "counter", [MIL, DIP], [ev("mdr_pak.8")],
  "Abbottabad", "Abbottabad",
  "Mayo de 2011: comandos estadounidenses matan a Bin Laden en una casa a un kilómetro de la academia militar.",
  "May 2011: US commandos kill bin Laden in a house a kilometre from the military academy.", avail="date > 2011.5.2", ai=36)
f("A16", [["A15"]], "refuse_treaty", [DIP, ECO], [fx("mdr_pak_nato_route_closed"), ws(0.05)],
  "Salala y el cierre de las rutas de la OTAN", "Salala and the Closure of the NATO Routes",
  "Veintiocho soldados mueren por fuego aliado en noviembre de 2011. Pakistán cierra las rutas de abastecimiento siete meses.",
  "Twenty-eight soldiers die from allied fire in November 2011. Pakistan closes the supply routes for seven months.", avail="date > 2011.11.26", ai=28)
f("A17", [["A16"]], "accept_treaty", [DIP, ECO], [fx("mdr_pak_nato_route_reopened"), money(0.11)],
  "Reabrir las rutas", "Reopen the Routes",
  "Julio de 2012: se reabren a cambio de pago por tránsito y una disculpa verbal.",
  "July 2012: they reopen in exchange for transit fees and a verbal apology.", avail="date > 2012.7.3", ai=26)
f("A18", [["A13"]], "border_war", [MIL], [exp(25), ws(0.05), idea("mdr_pak_zarb_e_azb")],
  "Zarb-e-Azb", "Zarb-e-Azb",
  "Junio de 2014: una operación a gran escala limpia Waziristán Norte, con casi un millón de desplazados.",
  "June 2014: a large-scale operation clears North Waziristan, with nearly a million displaced.", avail="date > 2014.6.15", ai=34)
f("A19", [["A18"]], "SSNP_Militias_skull", [INT, STA], [ev("mdr_pak.9")],
  "Peshawar y el Plan de Acción Nacional", "Peshawar and the National Action Plan",
  "El 16 de diciembre de 2014 siete atacantes matan a 149 personas, casi todas niños, en una escuela del ejército.",
  "On 16 December 2014 seven attackers kill 149 people, mostly children, at an army school.", avail="date > 2014.12.16", ai=36)
f("A20", [["A19"]], "bul_special_forces", [MIL, INT], [exp(15), idea("mdr_pak_radd_ul_fasaad")],
  "Radd-ul-Fasaad", "Radd-ul-Fasaad",
  "Febrero de 2017: operación en todo el país, con rangers y policía contra células urbanas.",
  "February 2017: a nationwide operation, with rangers and police against urban cells.", avail="date > 2017.2.22", ai=26)

# Afghan frontier and diplomacy
f("A21", [["A18"]], "focus_AFG_border_guards", [MIL, INT], [fx("mdr_pak_durand_fence"), idea("mdr_pak_border_fence")],
  "La cerca de la Línea Durand", "The Durand Line Fence",
  "A partir de 2017 se levanta una valla de 2.600 km con 1.000 fuertes. Kabul nunca reconoció esa frontera.",
  "From 2017 a 2,600 km fence with 1,000 forts goes up. Kabul never recognised that border.", avail="date > 2017.3.1", ai=28)
f("A22", [["A21"]], "focus_generic_improve_the_administration", [POL, INT], [fx("mdr_pak_fata_merger"), stab(0.03)],
  "La fusión de las áreas tribales", "The Tribal Areas Merger",
  "En mayo de 2018 las FATA dejan de ser territorio especial y se integran a Khyber Pajtunjuá.",
  "In May 2018 the FATA stop being a special territory and merge into Khyber Pakhtunkhwa.", avail="date > 2018.5.31", ai=28)
f("A23", [["A22"]], "Generic_Redraw_Borders", [ECO, INT], [build(FATA, "infrastructure"), build(TRIB, "infrastructure"), money(-0.07)],
  "Plan de desarrollo tribal", "Tribal Development Plan",
  "Diez años de dinero federal para escuelas, caminos y hospitales en los distritos fusionados.",
  "Ten years of federal money for schools, roads and hospitals in the merged districts.", avail="date > 2018.9.1", ai=24)
f("A24", [["A6"]], "Generic_Railroads", [ECO, DIP], [build(KPK, "infrastructure"), fx("mdr_pak_transit_trade")],
  "Comercio de tránsito con Afganistán", "Afghan Transit Trade",
  "Un acuerdo de 2010 deja a Kabul usar Karachi y Torkham para su comercio exterior.",
  "A 2010 deal lets Kabul use Karachi and Torkham for its foreign trade.", avail="date > 2010.10.1", ai=24)
f("A25", [["A24"]], "Great_northern_railway", [ECO], [build(KPK, "infrastructure"), build(BAL, "infrastructure"), pp(11)],
  "Corredor a Asia Central", "Corridor to Central Asia",
  "Carreteras y trenes hacia Uzbekistán, Turkmenistán y Tayikistán por territorio afgano.",
  "Roads and rail towards Uzbekistan, Turkmenistan and Tajikistan across Afghan territory.", avail="date > 2012.1.1", ai=20)
f("A26", [["A24"]], "economic_water_supply" if False else "oil_pipeline" if False else "Generic_Hammer_Star", [ECO, DIP], [build(BAL, "industrial_complex"), opin("AFG", "mdr_pak_rel_15")],
  "El gasoducto TAPI", "The TAPI Pipeline",
  "Turkmenistán, Afganistán, Pakistán e India: un gasoducto de 1.800 km que Pakistán empieza a construir por su lado.",
  "Turkmenistan, Afghanistan, Pakistan and India: an 1,800 km pipeline that Pakistan starts building on its side.", avail="date > 2015.12.1", ai=20)
f("A27", [["A7"]], "focus_AFG_education_reform", [DIP, STA], [opin("AFG", "mdr_pak_rel_15"), pp(11)],
  "Becas para estudiantes afganos", "Scholarships for Afghan Students",
  "Miles de afganos estudian en universidades pakistaníes: capital político para el futuro.",
  "Thousands of Afghans study in Pakistani universities: political capital for the future.", ai=16)
f("A28", [["A22"]], "Generic_Policeman", [INT, POL], [fx("mdr_pak_nacta"), pp(13)],
  "NACTA", "NACTA",
  "La autoridad nacional antiterrorista, creada en 2009, recibe poder real tras el plan de acción.",
  "The national counter-terrorism authority, created in 2009, gets real power after the action plan.", avail="date > 2014.12.20", ai=22)
f("A29", [["A19"]], "ban_islamic_schools", [INT, STA], [fx("mdr_pak_madrasa_registration"), stab(0.02)],
  "Registro de madrasas", "Madrasa Registration",
  "Las 30.000 escuelas religiosas deben registrarse y publicar sus cuentas y sus planes de estudio.",
  "The 30,000 religious schools must register and publish their accounts and curricula.", avail="date > 2015.1.1", ai=22)
f("A30", [["A28"]], "Generic_Political_Purge", [INT, ECO], [fx("mdr_pak_fatf_greylist"), pp(-11)],
  "La lista gris del GAFI", "The FATF Grey List",
  "En 2018 el organismo contra el lavado de dinero pone a Pakistán en la lista gris por falta de control del financiamiento terrorista.",
  "In 2018 the anti-money-laundering watchdog puts Pakistan on the grey list for weak terror-financing controls.", avail="date > 2018.6.1", ai=26)
f("A31", [["A30"]], "Generic_Working_Class_Family" if False else "focus_RAJ_clamp_down_on_corruption", [INT, ECO], [fx("mdr_pak_fatf_exit"), money(0.11)],
  "Salir de la lista gris", "Exit the Grey List",
  "Octubre de 2022: después de 34 reformas, Pakistán sale de la lista y vuelve el crédito.",
  "October 2022: after 34 reforms, Pakistan leaves the list and credit returns.", avail="date > 2022.10.21", ai=26)

# Afghanistan after 2021
f("A32", [["A22"]], "afghan_war_ends", [DIP, POL], [fx("mdr_pak_doha_mediation"), pp(17)],
  "Mediar entre Washington y los talibanes", "Mediate between Washington and the Taliban",
  "Pakistán ayuda a sentar a las partes en Doha, acuerdo firmado en febrero de 2020.",
  "Pakistan helps seat the parties in Doha, deal signed in February 2020.", avail="date > 2018.9.1", ai=24)
f("A33", [["A32"]], "Afghan_on_the_world_stage", [DIP], [ev("mdr_pak.10")],
  "Kabul, agosto de 2021", "Kabul, August 2021",
  "Los talibanes entran a Kabul. El jefe del ISI visita la capital: algunos ven una victoria, otros una amenaza.",
  "The Taliban enter Kabul. The ISI chief visits the capital: some see a victory, others a threat.", avail="date > 2021.8.15", ai=34)
f("A34", [["A33"]], "attack_taliban", [MIL, INT], [fx("mdr_pak_ttp_surge"), stab(-0.03)],
  "El regreso del TTP", "The TTP Returns",
  "Noviembre de 2022: el alto el fuego con el TTP se rompe y los ataques se triplican en tres años.",
  "November 2022: the ceasefire with the TTP breaks down and attacks triple in three years.", avail="date > 2022.11.28", ai=32)
f("A35", [["A34"]], "border_conflict_bunker", [MIL, DIP], [exp(15), fx("mdr_pak_refugee_return")],
  "Repatriación de refugiados afganos", "Repatriation of Afghan Refugees",
  "Desde 2023 más de un millón y medio de afganos son devueltos a su país.",
  "From 2023 over one and a half million Afghans are sent back to their country.", avail="date > 2023.10.1", ai=28)
f("A36", [["A34"]], "afghan_forces", [MIL], [exp(25), idea("mdr_pak_azm_istehkam")],
  "Operación Azm-e-Istehkam", "Operation Azm-e-Istehkam",
  "Junio de 2024: una campaña integral contra el TTP en Jáiber Pajtunjuá y Baluchistán.",
  "June 2024: a comprehensive campaign against the TTP in Khyber Pakhtunkhwa and Balochistan.", avail="date > 2024.6.22", ai=30)
f("A37", [["A35"]], "border_war", [MIL, DIP], [ws(0.05), exp(15), fx("mdr_pak_afghan_clashes")],
  "Choques en la frontera con Afganistán", "Clashes on the Afghan Border",
  "Octubre de 2025: ataques aéreos pakistaníes en Kabul y combates en el paso de Torkham.",
  "October 2025: Pakistani air strikes on Kabul and fighting at the Torkham crossing.", avail="date > 2025.10.9", ai=26)
f("A38", [["A36", "A37"]], "treaty", [DIP], [opin("AFG", "mdr_pak_rel_15"), stab(0.03), pp(17)],
  "Mediación de Qatar y Turquía", "Qatari and Turkish Mediation",
  "Doha y Estambul sientan a los dos vecinos para acordar un alto el fuego.",
  "Doha and Istanbul seat the two neighbours to agree a ceasefire.", avail="date > 2025.10.19", ai=24)

# Counter-terror institutions
f("A40", [["A11"]], "Generic_Policeman", [INT, MIL], [idea("mdr_pak_elite_force"), exp(10)],
  "Fuerza de Reacción Rápida", "Rapid Reaction Force",
  "Unidades especiales de policía entrenadas por el ejército para la ciudad.",
  "Special police units trained by the army for the city.", ai=22)
f("A41", [["A40"]], "border_guard_nss", [INT, MLAW], [fx("mdr_pak_surveillance_up"), stab(0.02)],
  "Registro de tarjetas SIM y huellas", "SIM and Fingerprint Registry",
  "Desde 2015 los móviles se vinculan a la huella digital de su dueño.",
  "From 2015 mobiles are linked to their owner's fingerprint.", avail="date > 2015.1.1", ai=18)
f("A42", [["A40"]], "counter", [INT], [stab(0.03), tidea("mdr_pak_ctd", 1825)],
  "Departamentos antiterroristas provinciales", "Provincial Counter-Terrorism Departments",
  "Cada provincia crea su unidad de investigación contra el terror.",
  "Each province creates its own counter-terror investigation unit.", ai=18)
f("A43", [["A29"]], "generic_political_reform" if False else "focus_generic_commission", [INT, STA], [stab(0.03), pp(11)],
  "Educación común y madrasas", "Common Education and Madrasas",
  "Plan de estudios nacional único que incluye matemáticas, ciencia e idiomas.",
  "A single national curriculum that includes maths, science and languages.", avail="date > 2019.1.1", ai=16)

# Ahistorical: war with Afghanistan; the AI cannot before 2030.
f("A50", [["A37"]], "attack_taliban", [MIL, DIP], [claim(1154), wargoal(1154), ws(0.07)],
  "Guerra contra el Emirato", "War on the Emirate",
  "Pakistán lanza una ofensiva para derribar el gobierno de Kabul o abrirse una zona de seguridad.",
  "Pakistan launches an offensive to topple Kabul's government or carve out a security zone.", ai=aim(0.7, NOAI))
f("A51", [["A50"]], "focus_AFG_confederation_with_pakistan", [POL, DIP], [fx("mdr_pak_afghan_protectorate")],
  "Un Afganistán aliado por la fuerza", "An Afghanistan Allied by Force",
  "Un gobierno afgano que depende de Islamabad: la profundidad estratégica de por fin.",
  "An Afghan government that depends on Islamabad: strategic depth at last.", avail="has_war = no", ai=aim(0.7, NOAI))

# ---- spirits ----
idea_def("mdr_pak_strategic_depth", "afghan_defence" if False else "generic_military_junta", {"army_defence_factor": 0.02, "stability_factor": -0.01, "political_power_gain": 0.03},
         "Profundidad estratégica", "Strategic Depth", "Una doctrina que ata el destino de Pakistán al de Afganistán.", "A doctrine that ties Pakistan's fate to Afghanistan's.")
idea_def("mdr_pak_taliban_ties", "foreign_jihadis", {"receiving_investment_cost_modifier": 0.06, "stability_factor": -0.02, "army_org_factor": 0.02},
         "Vínculos con los talibanes", "Ties with the Taliban", "Los aliados de ayer pueden ser los enemigos de mañana.", "Yesterday's allies may be tomorrow's enemies.")
idea_def("mdr_pak_jihadi_legacy", "islamist_media", {"stability_factor": -0.03, "political_power_gain": -0.04, "war_support_factor": 0.02},
         "Legado yihadista", "Jihadi Legacy", "Grupos que el Estado creó y que no siempre obedecen.", "Groups the state created and that do not always obey.")
idea_def("mdr_pak_coalition_fund", "generic_diplomatic_pressure", {"tax_gain_multiplier_modifier": 0.03, "political_power_factor": 0.03},
         "Fondo de Apoyo de la Coalición", "Coalition Support Fund", "Dólares estadounidenses que sostienen el presupuesto militar.", "American dollars that prop up the military budget.")
idea_def("mdr_pak_major_ally", "generic_diplomatic_pressure", {"army_attack_factor": 0.02, "army_org_factor": 0.03, "receiving_investment_cost_modifier": -0.05},
         "Aliado principal", "Major Ally", "Acceso a armas y créditos estadounidenses.", "Access to American arms and credit.")
idea_def("mdr_pak_tribal_ops", "army_good_officer", {"experience_gain_army": 0.05, "stability_factor": -0.02},
         "Operaciones tribales", "Tribal Operations", "Combates en montañas que cobran un precio político.", "Mountain fighting that takes a political toll.")
idea_def("mdr_pak_counterinsurgency", "army_good_officer", {"army_defence_factor": 0.03, "experience_gain_army": 0.04},
         "Contrainsurgencia", "Counterinsurgency", "Un ejército que aprendió a pelear contra guerrillas.", "An army that learned to fight guerrillas.")
idea_def("mdr_pak_zarb_e_azb", "army_strengthened", {"army_org_factor": 0.04, "war_support_factor": 0.04, "stability_factor": 0.02},
         "Zarb-e-Azb", "Zarb-e-Azb", "Una victoria costosa que devuelve el control del norte.", "A costly victory that restores control of the north.")
idea_def("mdr_pak_radd_ul_fasaad", "generic_intelligence_agency", {"stability_factor": 0.03, "political_power_gain": 0.03},
         "Radd-ul-Fasaad", "Radd-ul-Fasaad", "Operaciones urbanas a escala nacional.", "Urban operations at national scale.")
idea_def("mdr_pak_border_fence", "border_guard" if False else "generic_military_industry", {"army_defence_factor": 0.03, "stability_factor": 0.02, "tax_gain_multiplier_modifier": -0.01},
         "La cerca fronteriza", "The Border Fence", "Una valla que controla cruces y divide familias.", "A fence that controls crossings and splits families.")
idea_def("mdr_pak_azm_istehkam", "army_strengthened", {"army_org_factor": 0.03, "army_defence_factor": 0.03},
         "Azm-e-Istehkam", "Azm-e-Istehkam", "Una campaña larga de contrainsurgencia.", "A long counterinsurgency campaign.")
idea_def("mdr_pak_elite_force", "generic_intelligence_agency", {"stability_factor": 0.02, "army_org_factor": 0.02},
         "Fuerza de élite", "Elite Force", "Policías de choque para atentados urbanos.", "Shock police for urban attacks.")
idea_def("mdr_pak_ctd", "generic_intelligence_agency", {"stability_factor": 0.03},
         "Policía antiterrorista", "Counter-Terrorism Police", "Investigación especializada en cada provincia.", "Specialised investigation in each province.")
idea_def("mdr_pak_ttp_insurgency", "generic_civil_unrest", {"stability_factor": -0.05, "political_power_gain": -0.05, "monthly_population": -0.02},
         "Insurgencia del TTP", "TTP Insurgency", "Atentados contra la policía, el ejército y las escuelas.", "Attacks on police, army and schools.")
idea_def("mdr_pak_nato_route_closed", "generic_diplomatic_pressure", {"tax_gain_multiplier_modifier": -0.03, "war_support_factor": 0.03},
         "Rutas cerradas", "Routes Closed", "Un pulso con Washington que cuesta dinero.", "A standoff with Washington that costs money.")
idea_def("mdr_pak_refugee_burden", "generic_civil_unrest", {"stability_factor": -0.02, "productivity_growth_modifier": -0.004},
         "Carga de refugiados", "Refugee Burden", "Millones de afganos en Pakistán desde hace cuarenta años.", "Millions of Afghans in Pakistan for forty years.")
idea_def("mdr_pak_fatf_grey", "generic_diplomatic_pressure", {"tax_gain_multiplier_modifier": -0.03, "receiving_investment_cost_modifier": 0.07},
         "Lista gris del GAFI", "FATF Grey List", "Los bancos extranjeros desconfían y el crédito es más caro.", "Foreign banks distrust and credit gets dearer.")

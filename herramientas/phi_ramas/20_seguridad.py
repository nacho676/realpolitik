# Internal security branch: the Moro conflict (MILF, Abu Sayyaf, Bangsamoro), the communist insurgency (NPA), the police and
# counter-terrorism. Hooks into MD's own mechanics: milf() / npa() move PHI_strength_of_milf / PHI_strength_of_npa (0-100),
# and the flags PHI_permanent_ceasefire / PHI_milf_defeated / PHI_ended_the_communist_insurgency end each insurgency.

idea_def("all_out_war", "army_strengthened", {"war_support_factor": 0.04, "stability_factor": -0.03, "army_attack_factor": 0.03},
         "Guerra total en Mindanao", "All-Out War in Mindanao", "Estrada ordena tomar los campamentos del MILF; cientos de miles de desplazados.", "Estrada orders the MILF camps taken; hundreds of thousands displaced.")
idea_def("tripoli_ceasefire", "island_autonomy", {"stability_factor": 0.03, "political_power_gain": 0.03},
         "Tregua de Trípoli", "Tripoli Truce", "Alto el fuego con mediación de Libia y después de Malasia.", "A ceasefire mediated by Libya and later Malaysia.")
idea_def("balikatan", "AST_usnavy", {"army_defence_factor": 0.03, "political_power_gain": 0.02},
         "Balikatan", "Balikatan", "Ejercicios y asesores estadounidenses contra Abu Sayyaf, desde 2002.", "US exercises and advisers against Abu Sayyaf, since 2002.")
idea_def("malaysia_monitors", "ASEAN_Member", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "Observadores de Malasia", "Malaysian Monitors", "El Equipo Internacional de Monitoreo vigila la tregua.", "The International Monitoring Team watches the truce.")
idea_def("moa_ad_collapse", "unrest_kab", {"stability_factor": -0.04, "political_power_gain": -0.03},
         "Tras el MOA-AD", "After the MOA-AD", "La Corte Suprema anula el acuerdo de 2008 y los comandantes del MILF atacan pueblos.", "The Supreme Court voids the 2008 deal and MILF commanders attack towns.")
idea_def("bangsamoro_framework", "Autonomy3", {"stability_factor": 0.04, "political_power_gain": 0.03},
         "Acuerdo Marco del Bangsamoro", "Bangsamoro Framework Agreement", "Una entidad política nueva, con parlamento propio.", "A new political entity with its own parliament.")
idea_def("mamasapano", "army_bad_officer", {"stability_factor": -0.04, "political_power_gain": -0.04, "army_org_factor": -0.02},
         "Tras Mamasapano", "After Mamasapano", "Cuarenta y cuatro policías de élite muertos en una operación mal coordinada.", "Forty-four elite police dead in a badly coordinated operation.")
idea_def("barmm", "Autonomy4", {"stability_factor": 0.05, "political_power_gain": 0.04, "monthly_population": 0.01},
         "Región Autónoma Bangsamoro", "Bangsamoro Autonomous Region", "BARMM nace en 2019 con ministros propios y 63.000 millones de pesos al año.", "BARMM is born in 2019 with its own ministers and 63 billion pesos a year.")
idea_def("marawi_rubble", "famine", {"stability_factor": -0.03, "consumer_goods_factor": 0.02},
         "Marawi destruida", "Marawi in Ruins", "Cinco meses de combates dejaron una ciudad en escombros y cuatrocientos mil desplazados.", "Five months of fighting left a city in rubble and four hundred thousand displaced.")
idea_def("marawi_rebuild", "economy_housing", {"stability_factor": 0.03, "production_speed_buildings_factor": 0.03},
         "Reconstrucción de Marawi", "Rebuilding Marawi", "Una agencia federal construye casas y mezquitas.", "A federal agency builds houses and mosques.")
idea_def("deradicalization", "joint_anti_terror", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "Desradicalización", "Deradicalisation", "Programas para excombatientes y escuelas islámicas.", "Programmes for ex-combatants and Islamic schools.")
idea_def("npa_talks", "international_treaty", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "Conversaciones con el Frente Democrático", "Talks with the National Democratic Front", "Oslo y La Haya como sedes de unas negociaciones lentas.", "Oslo and The Hague as venues for slow negotiations.")
idea_def("ntf_elcac", "counter_terror_spirit", {"army_defence_factor": 0.03, "political_power_gain": 0.03, "stability_factor": -0.01},
         "Fuerza de tarea contra el comunismo", "Task Force Against Communism", "Un enfoque de todo el gobierno desde 2018.", "A whole-of-government approach since 2018.")
idea_def("red_tagging", "unrest_kab", {"stability_factor": -0.02, "political_power_gain": 0.02},
         "Etiquetado rojo", "Red-Tagging", "Acusar de comunista a activistas y periodistas.", "Branding activists and journalists as communists.")
idea_def("peace_development", "farmers", {"stability_factor": 0.02, "consumer_goods_factor": -0.01},
         "Equipos de paz y desarrollo", "Peace and Development Teams", "Soldados que construyen escuelas y caminos en zonas rebeldes.", "Soldiers who build schools and roads in rebel areas.")
idea_def("pnp_modern", "police_04", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "Policía moderna", "Modern Police", "Cámaras corporales, reclutamiento civil y un código de conducta.", "Body cameras, civilian recruitment and a conduct code.")
idea_def("anti_kidnapping", "police_03", {"stability_factor": 0.02, "tax_gain_multiplier_modifier": 0.01},
         "Fuerza contra el secuestro", "Anti-Kidnapping Force", "Equipos especiales contra los secuestros de extranjeros y empresarios.", "Special teams against the kidnapping of foreigners and businesspeople.")
idea_def("maritime_law_enforcement", "navy_strengthened", {"stability_factor": 0.01, "army_defence_factor": 0.02},
         "Patrullas del mar de Sulu", "Sulu Sea Patrols", "Los tres países del Sulu patrullan juntos contra piratas y secuestradores.", "The three Sulu Sea countries patrol together against pirates and kidnappers.")
idea_def("vigilantism", "secret_police", {"stability_factor": -0.03, "political_power_gain": 0.03},
         "Justicieros", "Vigilantes", "Escuadrones anónimos de la muerte protegen su barrio, dicen.", "Anonymous death squads protect their neighbourhood, they say.")
idea_def("rehab_centers", "health_care", {"stability_factor": 0.03, "political_power_gain": -0.01},
         "Rehabilitación de adictos", "Addict Rehabilitation", "Tratamiento comunitario en lugar de cárcel.", "Community treatment instead of prison.")
idea_def("jail_reform", "police_02", {"stability_factor": 0.02},
         "Reforma de cárceles", "Prison Reform", "Menos hacinamiento y justicia más rápida.", "Less overcrowding and faster justice.")

# ---- Moro conflict ----
f("S1", [], "Generic_Jungle_Insurgency", [MIL, INT], [idea("mdr_phi_all_out_war"), milf(-5), exp(15)],
  "La ofensiva de 2000 contra el MILF", "The 2000 Offensive Against the MILF",
  "El ejército toma Camp Abubakar y otros 46 campamentos del MILF; Estrada celebra con una fiesta de cerdo asado.",
  "The army takes Camp Abubakar and 46 other MILF camps; Estrada celebrates with a roast pig feast.", ai=40)
f("S2", [["S1"]], "peace", [INT, POL], [rmidea("mdr_phi_all_out_war"), idea("mdr_phi_tripoli_ceasefire"), milf(-4), stab(0.04)],
  "La tregua de Trípoli", "The Tripoli Truce",
  "En 2001 el gobierno de Arroyo y el MILF firman un acuerdo de paz bajo mediación de Libia: cese del fuego y agenda de tres temas.",
  "In 2001 the Arroyo government and the MILF sign a peace deal mediated by Libya: ceasefire and a three-item agenda.", avail="date > 2001.6.1", ai=30)
f("S3", [["S2"]], "Generic_Intelligence_Gathering", [MIL, INT], [idea("mdr_phi_malaysia_monitors"), opin("MAY", "mdr_phi_rel_15")],
  "Mediación de Malasia", "Malaysian Mediation",
  "Kuala Lumpur reemplaza a Trípoli como sede de las conversaciones; Malasia envía observadores.",
  "Kuala Lumpur replaces Tripoli as the talks' venue; Malaysia sends monitors.", avail="date > 2001.9.1")
f("S4", [["S1"]], "generic_counter_insurgency_icon", [MIL], [idea("mdr_phi_balikatan"), exp(10), opin("USA", "mdr_phi_rel_25")],
  "Balikatan 2002 en Basilan", "Balikatan 2002 in Basilan",
  "Unos 1.300 soldados de Estados Unidos entrenan y asesoran a las tropas contra Abu Sayyaf, sin combatir.",
  "About 1,300 US troops train and advise the armed forces against Abu Sayyaf, without fighting.", avail="date > 2002.1.1", ai=35)
f("S5", [["S4"]], "Generic_Spy_Sabotage", [MIL, INT], [milf(-3), npa(-1), exp(10)],
  "Golpe a Abu Sayyaf", "A Blow to Abu Sayyaf",
  "Los líderes originales caen: Janjalani en 1998 y 2006, y la banda se reduce a secuestradores.",
  "The original leaders fall: Janjalani in 1998 and 2006, and the band shrinks to kidnappers.", avail="date > 2006.1.1")
f("S6", [["S3"]], "focus_generic_conference", [POL, INT], [pp(19), milf(-2)],
  "Dominio ancestral: el MOA-AD", "Ancestral Domain: the MOA-AD",
  "En 2008 se firma un memorándum que entregaría un territorio ancestral al MILF; la Corte Suprema lo anula antes de la firma.",
  "In 2008 a memorandum is drafted that would hand the MILF an ancestral domain; the Supreme Court voids it before signing.", avail="date > 2008.7.1")
f("S7", [["S6"]], "Generic_Barricade", [MIL, INT], [idea("mdr_phi_moa_ad_collapse"), milf(8), stab(-0.03)],
  "El colapso del MOA-AD", "Collapse of the MOA-AD",
  "Tres comandantes atacan pueblos de Mindanao; 750.000 personas huyen de la guerra de 2008.",
  "Three commanders attack Mindanao towns; 750,000 people flee the 2008 war.", avail="date > 2008.8.1")
f("S8", [["S7"]], "peace", [POL, INT], [rmidea("mdr_phi_moa_ad_collapse"), milf(-5), pp(23)],
  "Reanudar las conversaciones", "Resuming the Talks",
  "Aquino III y el MILF se reúnen en Tokio en 2011: el primer paso hacia un acuerdo marco.",
  "Aquino III and the MILF meet in Tokyo in 2011: the first step towards a framework deal.", avail="date > 2010.7.1", ai=30)
f("S9", [["S8"]], "Generic_Public_Works", [POL, INT], [idea("mdr_phi_bangsamoro_framework"), milf(-8), stab(0.03)],
  "Acuerdo Marco del Bangsamoro", "Framework Agreement on the Bangsamoro",
  "Octubre de 2012: se acuerda crear una entidad política nueva que reemplace a la región autónoma de Mindanao Musulmán.",
  "October 2012: agreement to create a new political entity replacing the Autonomous Region in Muslim Mindanao.", avail="date > 2012.10.1", ai=40)
f("S10", [["S9"]], "focus_generic_commission", [POL, INT], [milf(-6), pp(29), opin("MAY", "mdr_phi_rel_15")],
  "Acuerdo Integral sobre el Bangsamoro", "Comprehensive Agreement on the Bangsamoro",
  "Marzo de 2014: el gobierno y el MILF firman el acuerdo final, con reparto del poder y de la riqueza.",
  "March 2014: the government and the MILF sign the final deal, with power- and wealth-sharing.", avail="date > 2014.3.1", ai=40)
f("S11", [["S10"]], "Generic_Execute_Dissidents02", [MIL, INT], ["country_event = { id = mdr_phi.7 days = 1 }"],
  "Mamasapano", "Mamasapano",
  "El 25 de enero de 2015, 44 comandos de la policía mueren en una redada contra un terrorista; el proceso de paz se detiene.",
  "On 25 January 2015, 44 police commandos die in a raid against a terrorist; the peace process stalls.", avail="date > 2015.1.25")
f("S12", [["S11"]], "peace", [POL, INT], [rmidea("mdr_phi_mamasapano"), pp(29), stab(0.03)],
  "Reconstruir la confianza", "Rebuilding Trust",
  "Comisiones de investigación, reparaciones y un nuevo diálogo para salvar la ley del Bangsamoro.",
  "Commissions of inquiry, reparations and a new dialogue to rescue the Bangsamoro law.")

# fork: the Organic Law or the iron fist (exclusive)
f("S13A", [["S12"]], "Generic_Public_Works", [POL, INT], [idea("mdr_phi_barmm"), flag("PHI_permanent_ceasefire"), milf(-12), money(-0.06)],
  "Ley Orgánica del Bangsamoro", "Bangsamoro Organic Law",
  "Firmada en julio de 2018 y ratificada por plebiscito en enero de 2019: nace la Región Autónoma del Bangsamoro.",
  "Signed July 2018 and ratified by plebiscite in January 2019: the Bangsamoro Autonomous Region is born.",
  mutex=("S13B",), avail="date > 2018.7.1", ai=aim(35))
f("S13B", [["S12"]], "Generic_Execution", [MIL, INT], [flag("PHI_milf_defeated"), milf(-30), ws(0.05), stab(-0.04)],
  "Aplastar a todos los insurgentes", "Crush All the Insurgents",
  "Se descarta la autonomía y se busca la victoria militar. Un camino que los hechos no tomaron.",
  "Autonomy is dropped and a military victory sought. A road events did not take.", mutex=("S13A",), ai=aim(5, (0, HIST)))
f("S14A", [["S13A"]], "Generic_Political_Purge", [POL, INT], [pp(23), stab(0.03), milf(-5)],
  "El parlamento bangsamoro", "The Bangsamoro Parliament",
  "Un parlamento transitorio con ministros ex-MILF gobierna la región; las primeras elecciones se aplazan varias veces.",
  "A transitional parliament with ex-MILF ministers governs the region; the first elections are postponed several times.")
f("S15A", [["S14A"]], "Generic_Soldiers_Defense", [MIL, INT], [exp(10), milf(-5), man(8000)],
  "Decomisionamiento de combatientes", "Combatant Decommissioning",
  "Armas guardadas, 40.000 excombatientes reciben ayuda y entrenamiento.",
  "Weapons stored, 40,000 ex-combatants receive aid and training.", avail="date > 2019.9.1")
f("S16A", [["S14A"]], "focus_generic_education", [STA, INT], [idea("mdr_phi_deradicalization"), stab(0.02)],
  "Escuelas islámicas reguladas", "Regulated Islamic Schools",
  "El madrasa se une al currículo nacional; los ulema participan en el diseño.",
  "Madrasas join the national curriculum; the ulema take part in the design.")
f("S17A", [["S15A", "S16A"]], "peace", [POL, INT], [flag("PHI_permanent_ceasefire"), stab(0.04), pp(31)],
  "Paz duradera en el sur", "Lasting Peace in the South",
  "Una década sin guerra abierta consolida la región autónoma.", "A decade without open war consolidates the autonomous region.", avail="date > 2024.1.1")
f("S18B", [["S13B"]], "Generic_Soldier_Aiming", [MIL], [exp(15), ws(0.04)],
  "Cuerpo de montaña contra insurgentes", "Mountain Corps Against Insurgents",
  "Unidades especializadas persiguen a los combatientes en las ciénagas de Liguasan.",
  "Specialised units pursue fighters in the Liguasan marshes.")
f("S19B", [["S18B"]], "Generic_Barricade", [MIL, INT], [stab(-0.02), man(10000), exp(10)],
  "Cerco de las ciénagas", "Siege of the Marshes",
  "La ofensiva cuesta miles de desplazados, pero reduce a los combatientes.", "The offensive costs thousands of displaced people but reduces the fighters.")

# Marawi and ISIS
f("S20", [["S5"]], "Generic_Jungle_Ghost", [MIL, INT], [exp(10), milf(2)],
  "Isnilon Hapilon y la bandera negra", "Isnilon Hapilon and the Black Flag",
  "En 2014 Hapilon jura lealtad al Estado Islámico y Abu Sayyaf recibe ese título; los Maute se le unen.",
  "In 2014 Hapilon pledges allegiance to Islamic State and Abu Sayyaf takes that label; the Maute join him.", avail="date > 2014.7.1")
f("S21", [["S20"]], "Generic_Barricade", [MIL, INT], ["country_event = { id = mdr_phi.8 days = 1 }"],
  "El asedio de Marawi", "The Siege of Marawi",
  "El 23 de mayo de 2017 cientos de militantes toman la ciudad más islámica del país; la batalla dura cinco meses.",
  "On 23 May 2017 hundreds of militants seize the country's most Islamic city; the battle lasts five months.", avail="date > 2017.5.23", ai=aim(30))
f("S22", [["S21"]], "Generic_Execution", [MIL, INT], [idea("mdr_phi_martial_law_mindanao"), ws(0.05), exp(25)],
  "Ley marcial en Mindanao", "Martial Law in Mindanao",
  "Duterte declara ley marcial en toda la isla, que el Congreso prorroga hasta 2019.",
  "Duterte declares martial law across the island, which Congress extends until 2019.", avail="date > 2017.5.23", ai=aim(25))
f("S23", [["S21"]], "focus_generic_low_cost_housing", [STA, INT], [idea("mdr_phi_marawi_rebuild"), rmidea("mdr_phi_marawi_rubble"), money(-0.07)],
  "Task Force Bangon Marawi", "Task Force Bangon Marawi",
  "Un organismo federal reconstruye la ciudad y paga indemnizaciones a los desplazados.",
  "A federal agency rebuilds the city and pays compensation to the displaced.", avail="date > 2017.11.1")
f("S24", [["S22"]], "Generic_Soldier_Aiming", [MIL], [milf(-6), exp(15), rmidea("mdr_phi_martial_law_mindanao")],
  "Fin de la ley marcial", "End of Martial Law",
  "El 31 de diciembre de 2019 el presidente la levanta: han pasado dos años y medio.", "On 31 December 2019 the president lifts it: two and a half years have passed.", avail="date > 2019.12.31")
f("S25", [["S5"]], "Generic_Policeman", [MIL, INT], [idea("mdr_phi_anti_kidnapping"), stab(0.02)],
  "Fuerza contra los secuestros", "Anti-Kidnapping Force",
  "Dos mil secuestros desde 2000, entre ellos turistas de Dos Palmas y trabajadores del Sipadán.", "Two thousand kidnappings since 2000, among them the Dos Palmas tourists and Sipadan workers.")
f("S26", [["S25"]], "Generic_Maritime", [NAV, INT], [idea("mdr_phi_maritime_law_enforcement"), opin("MAY", "mdr_phi_rel_15"), opin("IND", "mdr_phi_rel_15")],
  "Patrullas trilaterales del mar de Sulu", "Trilateral Sulu Sea Patrols",
  "Filipinas, Malasia e Indonesia patrullan juntas desde 2016 para frenar piratas y secuestros.",
  "The Philippines, Malaysia and Indonesia patrol together since 2016 to curb pirates and kidnappings.", avail="date > 2016.6.1")
f("S27", [["S20"]], "focus_generic_secret_service_agency", [MIL, INT], [exp(10), pp(17), opin("USA", "mdr_phi_rel_15")],
  "Centro de fusión de inteligencia", "Intelligence Fusion Centre",
  "Las agencias de seguridad comparten datos con Estados Unidos, Australia y Singapur.",
  "Security agencies share data with the US, Australia and Singapore.")

# ---- communist insurgency ----
f("S30", [], "Generic_Partisan", [MIL, INT], [npa(-2), exp(10)],
  "La campaña contra el NPA", "The Campaign Against the NPA",
  "El Nuevo Ejército del Pueblo tiene unos 8.000 combatientes en 2000, con presencia en 60 de las 80 provincias.",
  "The New People's Army has about 8,000 fighters in 2000, present in 60 of the 80 provinces.", ai=35)
f("S31", [["S30"]], "peace", [POL, INT], [idea("mdr_phi_npa_talks"), npa(-5), stab(0.02)],
  "Conversaciones de paz con el FDN", "Peace Talks with the NDF",
  "Oslo y los Países Bajos acogen las rondas de negociación entre 2001 y 2004.",
  "Oslo and the Netherlands host rounds of negotiation between 2001 and 2004.", avail="date > 2001.1.1", mutex=("S32",), ai=aim(25, (0.3, "date > 2017.1.1")))
f("S32", [["S30"]], "Generic_Soldiers_Defense", [MIL], [npa(-6), ws(0.03), stab(-0.02)],
  "Ofensiva sostenida (Oplan Bantay Laya)", "Sustained Offensive (Oplan Bantay Laya)",
  "El ejército fija metas por provincia para destruir al NPA y se acusa de ejecuciones.",
  "The army sets targets by province to destroy the NPA and is accused of executions.", mutex=("S31",), avail="date > 2002.1.1", ai=aim(12, (3, "date > 2017.1.1")))
f("S33", [["S31"]], "Generic_Public_Works", [POL, INT], [pp(17), npa(-3)],
  "Garantías de inmunidad", "Safe-Conduct Guarantees",
  "Los negociadores del FDN obtienen salvoconductos, pero los pierden cuando los diálogos se rompen.",
  "NDF negotiators get safe-conducts, but lose them when the talks break down.")
f("S34", [["S32"]], "Generic_Political_Killing", [POL, INT], [pp(23), stab(-0.02)],
  "Terrorista designada: el NPA", "The NPA Designated as Terrorist",
  "Estados Unidos y la Unión Europea incluyen al NPA en listas de terroristas desde 2002.",
  "The United States and the European Union put the NPA on terrorist lists from 2002.")
f("S35", [["S33", "S34"]], "Generic_Spy_Communist", [INT], [npa(-4), pp(17)],
  "Infiltrar a las bases", "Infiltrating the Base Areas",
  "Informantes entre los rebeldes y desertores facilitan capturas.", "Informants among the rebels and defectors ease captures.")
f("S36", [["S35"]], "farming_sector", [POL, INT, STA], [idea("mdr_phi_peace_development"), npa(-6), money(-0.04)],
  "Equipos de paz y desarrollo", "Peace and Development Teams",
  "Soldados y ONG construyen escuelas y caminos en zonas del NPA.", "Soldiers and NGOs build schools and roads in NPA areas.")
f("S37", [["S35"]], "focus_generic_land_redistribution", [POL, ECO, STA], [npa(-6), stab(0.03), money(-0.05)],
  "Reforma agraria real", "Real Land Reform",
  "El CARP y el CARPER reparten tierras, pero los terratenientes frenan la entrega.",
  "CARP and CARPER hand out land, but landlords slow delivery.", avail="date > 2005.1.1")
f("S38", [["S34"]], "Generic_Political_Purge", [POL, INT], [idea("mdr_phi_ntf_elcac"), npa(-8), pp(19)],
  "El Grupo de Trabajo contra el comunismo", "The Task Force Against Communism",
  "La Orden Ejecutiva 70 de 2018 pone a ministerios, alcaldes y policía en una sola estrategia.",
  "Executive Order 70 of 2018 puts ministries, mayors and police under a single strategy.", avail="date > 2018.12.1", ai=aim(25))
f("S39", [["S38"]], "generic_controlled_press", [POL, INT], [idea("mdr_phi_red_tagging"), "mdr_phi_assembly_step_up = yes"],
  "Etiquetado rojo", "Red-Tagging",
  "Acusar de comunista a activistas, estudiantes y periodistas, a veces con consecuencias mortales.",
  "Branding activists, students and journalists as communists, sometimes with deadly consequences.", avail="date > 2018.12.1", ai=aim(8))
f("S40", [["S38"]], "Generic_Soldiers_Defense", [MIL, INT], [flag("PHI_ended_the_communist_insurgency"), npa(-15), exp(15)],
  "Fin del insurgente comunista", "End of the Communist Insurgency",
  "Entre rendiciones, muertes y la edad de los líderes, el NPA llega a unos 1.000 combatientes y se declaran zonas libres de insurgencia.",
  "Between surrenders, deaths and the leaders' age, the NPA falls to about 1,000 fighters and insurgency-free zones are declared.", avail="date > 2022.1.1", ai=aim(30, (0, "has_country_flag = PHI_ended_the_communist_insurgency")))
f("S41", [["S31"]], "Generic_Working_Class_Family", [POL, INT, ECO], [stab(0.03), npa(-4), money(-0.04)],
  "Reformas sociales y económicas (CASER)", "Social and Economic Reforms (CASER)",
  "Uno de los cuatro temas de las conversaciones: salarios, tierra y servicios.",
  "One of the four talk agendas: wages, land and services.")

# ---- police and order ----
f("S50", [], "police_reform", [INT], [idea("mdr_phi_pnp_modern"), stab(0.02), pp(17)],
  "Reforma de la Policía Nacional", "National Police Reform",
  "Un cuerpo civil heredero de la Constabulary, con 150.000 policías mal pagados.",
  "A civilian force heir to the Constabulary, with 150,000 poorly paid officers.", ai=30)
f("S51", [["S50"]], "Generic_Policeman", [INT, COR], [corr(-4), stab(0.02)],
  "Purga de policías corruptos", "Purge of Corrupt Police",
  "La policía asociada con secuestros y protección de narcos pierde a cientos de oficiales.",
  "Police linked to kidnappings and drug protection lose hundreds of officers.")
f("S52", [["S50"]], "Generic_Intelligence_Gathering", [INT], [pp(17), stab(0.02)],
  "Cámaras corporales y base de datos", "Body Cameras and a Database",
  "El uso de cámaras y un registro público de operaciones.", "Use of cameras and a public record of operations.", avail="date > 2018.1.1")
f("S53A", [["S51"]], "focus_generic_education", [INT, STA], [idea("mdr_phi_rehab_centers"), stab(0.03)],
  "Drogas como problema de salud", "Drugs as a Health Problem",
  "Tratamiento y prevención en barrios, con la meta de reducir el consumo sin matar.",
  "Treatment and prevention in neighbourhoods, aiming to reduce use without killing.", mutex=("S53B",), ai=aim(10, (0.2, "has_idea = mdr_phi_drug_war")))
f("S53B", [["S51"]], "secret_police", [INT], [idea("mdr_phi_vigilantism"), pp(23), stab(-0.02)],
  "Mano dura en los barrios", "Hard Line in the Neighbourhoods",
  "Redadas casa por casa con listas de sospechosos; miles de rendidos y muchos muertos.",
  "House-to-house sweeps with lists of suspects; thousands surrender and many die.", mutex=("S53A",), ai=aim(8, (4, "has_idea = mdr_phi_drug_war")))
f("S54", [["S50"]], "Generic_Policeman", [INT], [idea("mdr_phi_jail_reform"), stab(0.02)],
  "Hacinamiento en las cárceles", "Overcrowded Jails",
  "Las cárceles tienen 300% de ocupación: más jueces y tribunales móviles.", "Jails run at 300% occupancy: more judges and mobile courts.")
f("S55", [["S52"], ["S54"]], "Generic_Policeman", [INT], [stab(0.03), pp(19)],
  "Orden en el campo", "Order in the Countryside",
  "Los comandantes de policía responden ante los alcaldes y la sociedad civil.", "Police commanders answer to mayors and civil society.")

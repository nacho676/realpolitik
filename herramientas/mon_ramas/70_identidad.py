# National identity (I) and the Mongol world (G), part 2.
idea_def("mdr_mon_new_textbooks", "CHI_new_culture_movement", {"research_speed_factor": 0.03, "stability_factor": 0.02},
         "Nuevos libros de texto", "New Textbooks", "La historia de los mongoles se enseña desde sus propias fuentes.", "The history of the Mongols is taught from its own sources.")
idea_def("mdr_mon_inclusive_nation", "well_balanced", {"stability_factor": 0.04, "political_power_gain": 0.02},
         "Nación incluyente", "Inclusive Nation", "Kazajos, tuvanos y buriatos son parte de la nación.", "Kazakhs, Tuvans and Buryats are part of the nation.")
idea_def("mdr_mon_ethnic_nation", "kaz_migr", {"war_support_factor": 0.05, "stability_factor": -0.02, "political_power_gain": 0.03},
         "Mongolia para los mongoles", "Mongolia for the Mongols", "Un nacionalismo que ve con recelo a los extranjeros.", "A nationalism wary of foreigners.")
idea_def("mdr_mon_soyombo_unity", "national_unity", {"stability_factor": 0.04, "war_support_factor": 0.03},
         "Unidad del Soyombo", "Soyombo Unity", "Una bandera, un himno y una historia compartida.", "One flag, one anthem and a shared history.")
idea_def("mdr_mon_pan_media", "mining_smear_campaign", {"political_power_gain": 0.04, "stability_factor": 0.02},
         "Medios panmongoles", "Pan-Mongol Media", "Radio y televisión en mongol para todas las regiones.", "Radio and television in Mongolian for every region.")
idea_def("mdr_mon_yassa", "temujin_heir", {"stability_factor": 0.04, "political_power_factor": 0.05},
         "El Gran Yassa", "The Great Yassa", "Un código de leyes que remite a Gengis.", "A legal code that goes back to Chinggis.")
idea_def("mdr_mon_steppe_market", "foreign_capital", {"tax_gain_multiplier_modifier": 0.05, "productivity_growth_modifier": 0.004},
         "Mercado de la estepa", "Steppe Single Market", "Aduanas comunes y moneda común entre los mongoles.", "Common customs and currency between Mongols.")

# ---- identity ----
f("I11", [["I1"]], 10, "Generic_Loadsamoney", [POL], [pp(11), stab(0.02)],
  "El rostro de Gengis en el tugrik", "Chinggis on the Togrog", "Los billetes llevan al fundador desde 1992.", "The banknotes have carried the founder since 1992.")
f("I12", [["I1"]], 10, "education_priv", [INT, RES], [idea("mdr_mon_new_textbooks")],
  "Nuevos libros de texto", "New Textbooks", "La historia de los mongoles se enseña desde sus propias fuentes.", "The history of the Mongols is taught from its own sources.")
f("I13", [["I12"]], 10, "Generic_Ripping_Papers", [INT, RES], [stab(0.02), pp(13)],
  "Historia secreta de los mongoles", "The Secret History of the Mongols", "El texto fundacional vuelve a leerse en escuelas.", "The founding text is read in schools again.")
f("I14", [["I6"]], 10, "Generic_Bell_Tolls", [INT], [stab(0.02), pp(11)],
  "Documentos oficiales en escritura clásica", "Official Documents in Classical Script", "El bichig aparece junto al cirílico en sellos y títulos.", "The bichig appears beside Cyrillic on stamps and titles.")
f("I15", [["I3"]], 10, "Generic_Crown_Box", [INT, ECO], [money(0.05), stab(0.02)],
  "Valle del Orkhon: Patrimonio Mundial", "Orkhon Valley: World Heritage", "Karakórum y Erdene Zuu, inscritos en 2004.", "Karakorum and Erdene Zuu, inscribed in 2004.", avail="date > 2004.1.1")
f("I16", [["I15"]], 10, "Generic_Pyramid", [INT], [stab(0.02), pp(17)],
  "Museo de historia nacional", "National History Museum", "Un museo para las piezas que hoy están en el extranjero.", "A museum for the pieces that are abroad today.")
f("I17", [["I5"]], 10, "Generic_Piety", [INT], [stab(0.03), pp(11)],
  "Monasterio Gandan", "Gandan Monastery", "El mayor monasterio del país vuelve a tener cientos de monjes.", "The country's largest monastery again has hundreds of monks.")
f("I18", [["I17"]], 10, "education_reform", [INT, RES], [stab(0.02), pp(13)],
  "Escuelas budistas", "Buddhist Schools", "Educación religiosa junto a la pública.", "Religious education alongside public schooling.")
f("I19", [["I5"]], 10, "Generic_Religious_Unity", [FOR, INT], [opin("CHI", "mdr_mon_rel_neg_15"), pp(23)],
  "Visitas del Dalai Lama", "Dalai Lama Visits", "Cada visita provoca una protesta de Pekín.", "Every visit provokes a protest from Beijing.", avail="date > 2002.1.1")
f("I20", [["I8"]], 10, "Generic_Working_Class_Family", [INT], [pp(17), stab(0.02)],
  "Ciudadanía para la diáspora", "Citizenship for the Diaspora", "Doble nacionalidad para los mongoles del exterior.", "Dual nationality for Mongols abroad.")
f("I21", [["I20"]], 10, "focus_generic_university_2", [INT, FOR], [pp(13), opin("CHI", "mdr_mon_rel_neg_15")],
  "Becas para Mongolia Interior", "Scholarships for Inner Mongolia", "Estudiantes mongoles de China vienen a Ulán Bator.", "Mongol students from China come to Ulaanbaatar.")
f("I22", [["I21"]], 10, "Generic_Partisan", [INT, FOR], [pp(13), opin("SOV", "mdr_mon_rel_neg_15")],
  "Buriatos y calmucos", "Buryats and Kalmyks", "Lazos con los mongoles de Rusia.", "Ties with the Mongols of Russia.")
f("I23A", [["I8"]], 10, "Generic_Woman2", [POL, INT], [idea("mdr_mon_inclusive_nation")],
  "Nación incluyente", "An Inclusive Nation", "Kazajos, tuvanos y buriatos como parte de la nación.", "Kazakhs, Tuvans and Buryats as part of the nation.",
  mutex=("I23B",), ai=aim(15, (2, "has_government = democratic")))
f("I24A", [["I23A"]], 10, "focus_generic_education", [INT], [stab(0.02), pp(13)],
  "Escuelas en kazajo", "Schools in Kazakh", "Clases en kazajo en Bayan-Ölgii.", "Classes in Kazakh in Bayan-Ölgii.")
f("I23B", [["I8"]], 10, "Generic_Ultranationalist_Government", [POL, INT], [idea("mdr_mon_ethnic_nation"), party(P_NAT, 0.07)],
  "Mongolia para los mongoles", "Mongolia for the Mongols", "Un nacionalismo que ve con recelo a los extranjeros.", "A nationalism wary of foreigners.",
  mutex=("I23A",), ai=aim(6, (2, "has_government = fascism")))
f("I24B", [["I23B"]], 10, "Generic_Iconoclasts", [INT], [pp(17), stab(-0.01)],
  "Cupos para trabajadores extranjeros", "Foreign Worker Quotas", "Los chinos no podrán ser más del 10%.", "Chinese workers may not exceed 10%.")
f("I25", [["I9"]], 10, "Generic_Imperial_China", [INT, FOR], [pp(13), stab(0.02)],
  "Congreso mundial de mongoles", "World Mongol Congress", "Delegados de seis países en Ulán Bator.", "Delegates from six countries in Ulaanbaatar.")
f("I26", [["I8"]], 10, "Generic_Hammer_Star", [INT], [stab(0.02), pp(11)],
  "El emblema del Soyombo", "The Soyombo Emblem", "El símbolo de 1686, en la bandera y la moneda.", "The 1686 symbol, on the flag and the coinage.")
f("I27", [["I26"]], 10, "Generic_Bell_Tolls", [INT], [stab(0.03), pp(13)],
  "Himno y desfile del Estado", "State Anthem and Parade", "Una ceremonia con banda, caballos y banderas.", "A ceremony with band, horses and flags.")
f("I28", [["I27"], ["I24A", "I24B"]], 10, "Generic_Conservatism", [INT, STA], [idea("mdr_mon_soyombo_unity")],
  "Unidad del Soyombo", "Soyombo Unity", "Una bandera, un himno y una historia compartida.", "One flag, one anthem and a shared history.")

# ---- the Mongol world ----
f("G18", [["G2"]], 10, "Generic_Socialist_Propaganda", [POL, INT], [idea("mdr_mon_pan_media")],
  "Medios panmongoles", "Pan-Mongol Media", "Radio y televisión en mongol para todas las regiones.", "Radio and television in Mongolian for every region.")
f("G19", [["G18"]], 10, "focus_generic_university_3", [INT, RES], [pp(13), stab(0.02)],
  "Intercambio de estudiantes", "Student Exchange", "Jóvenes mongoles de Rusia y China estudian en Ulán Bator.", "Young Mongols from Russia and China study in Ulaanbaatar.")
f("G20", [["G18"]], 10, "Generic_Intelligence_Gathering", [INT], [pp(11), stab(0.01)],
  "Radio hacia Tuvá y Buriatia", "Radio to Tuva and Buryatia", "Emisoras en el idioma que nos une.", "Stations in the language that binds us.")
f("G21", [["G2"]], 10, "Generic_Outside_Aid", [FOR, EXP], [money(-0.05), pp(17)],
  "Fondo de ayuda a las minorías", "Minorities Aid Fund", "Becas y escuelas para los mongoles fuera del país.", "Scholarships and schools for the Mongols outside the country.")
f("G22", [["G21"]], 10, "Generic_Female_Spies", [FOR], [pp(17), stab(0.01)],
  "Diplomacia de la diáspora", "Diaspora Diplomacy", "Cada comunidad mongola es una embajada informal.", "Every Mongol community is an informal embassy.")
f("G23", [["G11"]], 10, "focus_generic_central_planning", [POL, INT], [stab(0.03), pp(17)],
  "Autonomía de las regiones integradas", "Autonomy for Integrated Regions", "Un estatuto que respeta los usos locales.", "A statute that respects local customs.")
f("G24", [["G23"]], 10, "Generic_Woman", [POL, INT], [stab(0.02), pp(13)],
  "El mongol como lengua del imperio", "Mongolian as the Imperial Language", "La lengua oficial en todas las regiones.", "The official language in every region.")
f("G25", [["G23"]], 10, "economic_community", [ECO], [money(0.07), growth()],
  "Aduanas comunes", "Common Customs", "Sin aranceles entre las regiones mongolas.", "No tariffs between the Mongol regions.")
f("G26", [["G25"]], 10, "focus_generic_monetary_union", [ECO], [money(0.07), pp(13)],
  "Moneda común", "Common Currency", "Un solo tugrik para todo el imperio.", "A single togrog for the whole empire.")
f("G27", [["G26"]], 10, "economic_prosperity2", [ECO], [idea("mdr_mon_steppe_market")],
  "Mercado único de la estepa", "Steppe Single Market", "Aduanas y moneda comunes entre los mongoles.", "Common customs and currency between the Mongols.")
f("G28", [["G12"]], 10, "focus_generic_court", [POL], [idea("mdr_mon_yassa")],
  "El Gran Yassa", "The Great Yassa", "Un código de leyes que remite a Gengis.", "A legal code that goes back to Chinggis.")
f("G29", [["G28"]], 10, "Generic_Policeman", [POL, INT], [stab(0.03), pp(17)],
  "El tribunal del Kan", "The Khan's Court", "Una corte suprema con sede en Karakórum.", "A supreme court seated at Karakorum.")
f("G30", [["G15"]], 10, "Generic_Crown_Kaiser", [POL], [pp(29), stab(0.03)],
  "Corte imperial en Karakórum", "Imperial Court at Karakorum", "La capital ceremonial vuelve al valle del Orkhon.", "The ceremonial capital returns to the Orkhon Valley.")
f("G31", [["G30"]], 10, "Generic_Imperial_China_Diplomacy", [FOR], [pp(23), stab(0.01)],
  "Embajadores del imperio", "Ambassadors of the Empire", "Una diplomacia propia con credenciales de kan.", "A diplomacy of its own with a khan's credentials.")
f("G32", [["G15"]], 10, "cavalry", [MIL], [man(15000), exp(20)],
  "Los tumenes imperiales", "The Imperial Tumens", "Divisiones de diez mil, como antes.", "Divisions of ten thousand, as before.")
f("G33", [["G32"]], 10, "Generic_Command_Power", [MIL], [exp(20), ws(0.03)],
  "La guardia del kan, renovada", "The Khan's Guard Renewed", "Una élite que lleva el nombre del keshig.", "An elite that carries the name of the keshig.")
f("G34", [["G16"]], 10, "Generic_Secret_Meeting", [FOR], [pp(23), stab(0.02)],
  "Un pacto de neutralidad con los vecinos", "A Neutrality Pact with the Neighbours", "Garantías a Rusia, China y Japón de que no hay más ambiciones.", "Assurances to Russia, China and Japan that there are no further ambitions.")
f("G35", [["G17"]], 10, "IND_silkroad", [ECO, FOR], [money(0.09), growth()],
  "La nueva ruta de la seda de la estepa", "The New Steppe Silk Road", "Caravanas modernas por el centro de Eurasia.", "Modern caravans across the centre of Eurasia.")
f("G36", [["G35"]], 10, "Generic_Arabia", [FOR], [pp(17), stab(0.02)],
  "Cumbre de los pueblos de la estepa", "Summit of the Steppe Peoples", "Turcos, kazajos y mongoles en una misma mesa.", "Turks, Kazakhs and Mongols at the same table.")
f("G37", [["G34", "G36"], ["G27"]], 10, "Generic_Pyramid", [STA, FOR], [stab(0.07), pp(41)],
  "El corazón de Eurasia", "The Heart of Eurasia", "El imperio ya no es solo una memoria.", "The empire is no longer only a memory.")

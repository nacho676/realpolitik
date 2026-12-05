# Identity branch (I): football, tango, wine, Pope Francis, Bicentenary, immigrants, indigenous peoples, "la grieta".
# Runs inside make_argentina.py.
idea_def("mdr_arg_futbol", "national_unity", {"stability_factor": 0.02, "war_support_factor": 0.02},
         "Pasión futbolera", "Football Passion", "Boca, River y la selección unen al país más que cualquier partido.", "Boca, River and the national team unite the country more than any party.")
idea_def("mdr_arg_mundial_2022", "nationalism", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "Campeones del mundo", "World Champions", "Lusail, 18 de diciembre de 2022: Messi levanta la tercera Copa y cinco millones salen a la calle.", "Lusail, 18 December 2022: Messi lifts the third cup and five million take to the streets.")
idea_def("mdr_arg_papa_francisco", "religion_sectarianism", {"stability_factor": 0.015, "political_power_gain": 0.02},
         "El primer papa argentino", "The First Argentine Pope", "Jorge Bergoglio es elegido el 13 de marzo de 2013 y toma el nombre de Francisco.", "Jorge Bergoglio is elected on 13 March 2013 and takes the name Francis.")
idea_def("mdr_arg_grieta_cultural", "social_instability", {"stability_factor": -0.025, "political_power_gain": -0.015},
         "La grieta", "The Rift", "Kirchnerismo y antikirchnerismo dividen familias, medios y mesas navideñas.", "Kirchnerism and anti-Kirchnerism split families, media and Christmas tables.")
idea_def("mdr_arg_bicentenario", "national_unity", {"stability_factor": 0.02, "political_power_gain": 0.025},
         "Espíritu del Bicentenario", "Spirit of the Bicentenary", "Dos siglos de la Revolución de Mayo celebrados con un desfile de cuatro horas.", "Two centuries of the May Revolution celebrated with a four-hour parade.")
idea_def("mdr_arg_pueblos_originarios", "generic_autonomy", {"stability_factor": 0.012, "political_power_gain": 0.012},
         "Pueblos originarios", "Indigenous Peoples", "Mapuches, qom, wichís y collas reclaman tierras y consulta previa.", "Mapuche, Qom, Wichí and Colla peoples demand land and prior consultation.")
idea_def("mdr_arg_tango", "generic_tourism", {"tax_gain_multiplier_modifier": 0.015, "political_power_gain": 0.012},
         "Tango, patrimonio de la humanidad", "Tango, Heritage of Humanity", "La Unesco lo declara patrimonio inmaterial en 2009 junto con Uruguay.", "UNESCO declares it intangible heritage in 2009, together with Uruguay.")
idea_def("mdr_arg_cine_y_letras", "generic_political_discourse", {"political_power_gain": 0.025, "research_speed_factor": 0.01},
         "Cine y letras", "Cinema and Letters", "Dos Oscars, cinco Nobel y una tradición editorial de Borges a Piglia.", "Two Oscars, five Nobels and a publishing tradition from Borges to Piglia.")
idea_def("mdr_arg_garca", "generic_economic_decrease", {"stability_factor": -0.012, "political_power_gain": -0.01},
         "Cultura del 'no te metás'", "'Don't Get Involved' Culture", "Desconfianza hacia el Estado y evasión extendida.", "Distrust of the state and widespread evasion.")
idea_def("mdr_arg_crisis_identidad", "generic_corruption", {"stability_factor": -0.015, "tax_gain_multiplier_modifier": -0.015},
         "Cultura del 'que se vayan todos'", "'Throw Them All Out' Culture", "La consigna de diciembre de 2001 vuelve cada vez que la economía se quiebra.", "The December 2001 slogan returns whenever the economy breaks.")

f("I1", [], 5, "ARM_greater_armenia_culture", [STA, POL], [idea("mdr_arg_futbol")],
  "Alma argentina", "Argentine Soul", "Un país de inmigrantes europeos, criollos y pueblos originarios que se piensa a sí mismo entre el tango, el fútbol y el asado.",
  "A country of European immigrants, criollos and indigenous peoples that thinks of itself through tango, football and the asado.", ai=35)
h("I2", [["I1"]], "arm_sport", [STA], [pp(11), stab(0.01)],
  "México 1986 y el Diego", "Mexico 1986 and Diego", "Maradona gana el Mundial de México con la Mano de Dios y el gol del siglo contra Inglaterra.",
  "Maradona wins the Mexico World Cup with the Hand of God and the goal of the century against England.", ai=30)
h("I3", [["I2"]], "NKO_olympic_unite", [STA], [pp(11), stab(0.01)],
  "Atenas 2004: la dorada de Sebastián", "Athens 2004: The Golden Generation", "En Atenas la selección de fútbol y la de básquet de Ginóbili ganan el oro olímpico, la primera en la historia y la segunda sobre Estados Unidos.",
  "In Athens the football team and Ginóbili's basketball team win Olympic gold, the latter beating the United States.", avail="date > 2004.8.28", ai=25)
h("I4", [["I3"]], "dpr_sport", [STA, POL], [pp(11), stab(0.015)],
  "Messi y la generación de oro", "Messi and the Golden Generation", "Tres finales perdidas (2014, 2015 y 2016) antes de la Copa América 2021 en el Maracaná.",
  "Three lost finals (2014, 2015 and 2016) before the 2021 Copa América at the Maracanã.", avail="date > 2021.7.10", ai=aim(25, (1.2, rp(13))))
h("I5", [["I4"]], "arm_sport", [STA, POL], [idea("mdr_arg_mundial_2022"), pp(23)],
  "Lusail 2022", "Lusail 2022", "El 18 de diciembre la selección de Scaloni vence a Francia en penales; Messi, Mac Allister y Di María consagran a la tercera estrella.",
  "On 18 December Scaloni's side beat France on penalties; Messi, Mac Allister and Di María win the third star.", avail="date > 2022.12.18", ai=30)
h("I6", [["I1"]], "Church_icon", [STA, POL], [pp(11), stab(0.01)],
  "La Iglesia y la nación", "The Church and the Nation", "El 76% se declara católico; la Conferencia Episcopal es un actor político desde la dictadura.",
  "76% declare themselves Catholic; the Episcopal Conference has been a political actor since the dictatorship.", ai=25)
h("I7", [["I6"]], "align_to_vatican", [STA, DIP], [idea("mdr_arg_papa_francisco"), opin("ITA", "mdr_arg_rel_15")],
  "Habemus papam: Francisco", "Habemus Papam: Francis", "El arzobispo de Buenos Aires gana el cónclave del 13 de marzo de 2013 y el país se llena de banderas del Vaticano.",
  "The archbishop of Buenos Aires wins the conclave on 13 March 2013 and the country fills with Vatican flags.", avail="date > 2013.3.13", ai=30)
h("I8", [["I7"]], "accord_with_pope", [STA, DIP], [pp(17), stab(0.015)],
  "El papa y los curas villeros", "The Pope and the Slum Priests", "Francisco impulsa a los curas de las villas y critica a los gobiernos sin visitar nunca su país.",
  "Francis backs the slum priests and criticises governments without ever visiting his country.", avail="date > 2013.7.1", ai=20)
h("I9", [["I1"]], "ARM_social_media_propafanda", [POL, STA], [pp(11)],
  "La grieta", "The Rift", "Desde la resolución 125 de 2008 el país se parte entre kirchneristas y antikirchneristas.",
  "Since resolution 125 in 2008 the country splits between Kirchnerists and anti-Kirchnerists.", avail="date > 2008.3.11", ai=25)
h("I10", [["I9"]], "Generic_Anti_German_Propaganda", [POL, STA], [idea("mdr_arg_grieta_cultural"), pp(-11)],
  "Clarín contra el Gobierno", "Clarín Against the Government", "Una guerra de lecturas: 6, 7, 8 por un lado y Majul por el otro.",
  "A war of readings: 6, 7, 8 on one side and Majul on the other.", avail="date > 2009.10.10", ai=aim(25, (1.3, rp(6))))
h("I11", [["I10"]], "Socialist_Radio", [POL, STA], [pp(17), stab(0.012)],
  "Diálogo y puentes", "Dialogue and Bridges", "Intentos de acercar a las dos mitades: Diálogo Argentino, el Consejo de Mayo.",
  "Attempts to bring the two halves together: Argentine Dialogue, the Consejo de Mayo.", avail="date > 2012.1.1", ai=20)
h("I12", [["I9"]], "focus_ARG_argentine_nationalism", [POL, STA], [pp(17), stab(0.01)],
  "El 17 de octubre y el 25 de mayo", "17 October and 25 May", "Dos fechas fundacionales: la lealtad peronista y la Revolución de Mayo.",
  "Two founding dates: Peronist loyalty and the May Revolution.", ai=25)
h("I13", [["I1"]], "GEO_wine", [ECO, STA], [money(1.1), pp(11)],
  "Mendoza y el Malbec", "Mendoza and Malbec", "El vino pasa de mercado interno a 700 millones de dólares de exportación a mediados de los 2000.",
  "Wine goes from a domestic market to 700 million dollars of exports by the mid-2000s.", avail="date > 2000.6.1", ai=30)
h("I14", [["I13"]], "agriculture", [ECO], [pp(11), money(1.1)],
  "Ruta del vino y turismo", "Wine Route and Tourism", "Bodegas de Luján de Cuyo y Valle de Uco reciben un millón de visitantes al año.",
  "Wineries in Luján de Cuyo and Valle de Uco receive a million visitors a year.", ai=25)
h("I15", [["I1"]], "Generic_Working_Class_Family", [STA, POL], [idea("mdr_arg_tango"), pp(11)],
  "Tango, milonga y rock nacional", "Tango, Milonga and Rock Nacional", "De Gardel y Piazzolla a Charly García y Spinetta: el idioma sonoro del país.",
  "From Gardel and Piazzolla to Charly García and Spinetta: the country's sonic language.", ai=25)
h("I16", [["I15"]], "algeria_culture", [STA, POL], [pp(11), stab(0.01)],
  "La Unesco y el tango", "UNESCO and the Tango", "Argentina y Uruguay obtienen en septiembre de 2009 el reconocimiento de patrimonio inmaterial.",
  "Argentina and Uruguay win intangible heritage recognition in September 2009.", avail="date > 2009.9.30", ai=20)
h("I17", [["I15"]], "GEO_Promoting_Georgian_Culture", [STA, POL], [idea("mdr_arg_cine_y_letras"), pp(11)],
  "Cine y literatura", "Cinema and Literature", "Los Oscar de 'La historia oficial' (1986) y 'El secreto de sus ojos' (2010), Borges, Cortázar y Sábato.",
  "The Oscars for 'The Official Story' (1986) and 'The Secret in Their Eyes' (2010), Borges, Cortázar and Sábato.", avail="date > 2010.3.7", ai=20)
h("I18", [["I1"]], "colonial_immigration", [STA, POL], [pp(11), stab(0.01)],
  "Un país de inmigrantes", "A Country of Immigrants", "Entre 1880 y 1930 llegaron seis millones de italianos, españoles y otros europeos.",
  "Between 1880 and 1930 six million Italians, Spaniards and other Europeans arrived.", ai=25)
h("I19", [["I18"]], "european_union_integration", [STA, DIP], [opin("ITA", "mdr_arg_rel_15"), opin("SPR", "mdr_arg_rel_15")],
  "La doble ciudadanía", "Dual Citizenship", "Millones de argentinos tramitan el pasaporte italiano o español tras la crisis de 2001.",
  "Millions of Argentines apply for an Italian or Spanish passport after the 2001 crisis.", avail="date > 2002.1.1", ai=20)
h("I20", [["I18"]], "Generic_French_Helmet", [STA, POL], [pp(11), stab(0.01)],
  "Judíos, árabes y armenios", "Jews, Arabs and Armenians", "La mayor comunidad judía de América Latina y una gran colectividad siriolibanesa.",
  "Latin America's largest Jewish community and a large Syrian-Lebanese one.", ai=20)
h("I21", [["I1"]], "generic_autonomy" if False else "Second_church_icon", [STA, POL], [idea("mdr_arg_pueblos_originarios"), pp(11)],
  "Pueblos originarios", "Indigenous Peoples", "El censo de 2010 cuenta 955.000 personas que se reconocen indígenas.",
  "The 2010 census counts 955,000 people who identify as indigenous.", ai=25)
h("I22", [["I21"]], "BRA_protect_the_amazon", [STA, POL], [civil("ngo", 1), pp(11)],
  "Ley de comunidades indígenas", "Indigenous Communities Law", "La ley 26.160 de 2006 frena los desalojos y ordena relevar las tierras.",
  "Law 26,160 of 2006 halts evictions and orders a land survey.", avail="date > 2006.11.23", ai=aim(20, (1.4, rp(6))))
h("I23", [["I22"]], "Generic_French_Republic", [STA, POL], [pp(-11), stab(-0.015)],
  "Santiago Maldonado y Rafael Nahuel", "Santiago Maldonado and Rafael Nahuel", "En 2017 la desaparición de un activista y la muerte de un joven mapuche reabren el conflicto en el Sur.",
  "In 2017 the disappearance of an activist and the death of a young Mapuche reopen the conflict in the South.", avail="date > 2017.8.1", ai=aim(20, (1.4, rp(2))))
h("I24", [["I1"]], "Generic_Liberty_Calling", [POL, STA], [idea("mdr_arg_bicentenario"), pp(17)],
  "Camino al Bicentenario", "Road to the Bicentenary", "En 2010 se cumplen 200 años de la Revolución de Mayo y se reabre la Casa de Gobierno.",
  "In 2010 the May Revolution turns 200 and the government palace is reopened.", avail="date > 2010.5.1", ai=aim(30, (1.3, rp(6))))
h("I25", [["I24"]], "focus_ARG_the_second_argentine_republic", [POL, STA], [pp(23), stab(0.02)],
  "El desfile de Fabián Quintero", "The Parade", "El 25 de mayo de 2010 seis millones de personas ven en el Paseo del Bicentenario una historia del país en carrozas.",
  "On 25 May 2010 six million people watch a history of the country on floats along the Bicentenary Walk.", avail="date > 2010.5.25", ai=25)
h("I26", [["I25"]], "focus_ARG_peronism", [POL], [pp(17), stab(0.01)],
  "Tecnópolis", "Tecnópolis", "Un parque de ciencia y tecnología en Villa Martelli recibe 4 millones de visitantes en 2011.",
  "A science and technology park in Villa Martelli receives 4 million visitors in 2011.", avail="date > 2011.7.14", ai=aim(20, (1.4, rp(6))))
h("I27", [["I1"]], "Generic_French_Tanks", [STA, POL], [pp(11), stab(0.012)],
  "Ni una menos", "Not One Less", "El 3 de junio de 2015 cientos de miles marchan contra los femicidios.",
  "On 3 June 2015 hundreds of thousands march against femicides.", avail="date > 2015.6.3", ai=aim(25, (1.3, rp(13)), (1.2, rp(6))))
h("I28", [["I27"]], "Generic_George_Washington", [STA, POL], [civil("ngo", 1), pp(11)],
  "Marea verde", "Green Wave", "Los pañuelos verdes se vuelven símbolo del movimiento por el derecho al aborto.",
  "Green scarves become the symbol of the abortion-rights movement.", avail="date > 2018.6.13", ai=aim(20, (1.4, rp(13))))
h("I29", [["I1"]], "BRA_media_tatics", [POL, INT], [media(2), pp(11)],
  "Los medios y la palabra", "The Media and the Word", "Clarín, La Nación, Página/12 y Perfil mantienen un mapa mediático muy polarizado.",
  "Clarín, La Nación, Página/12 and Perfil keep a highly polarised media map.", ai=25)
h("I30", [["I29"]], "BRA_seize_globo", [POL, INT], [media(3), pp(17), stab(-0.01)],
  "Ley de Servicios de Comunicación Audiovisual", "Audiovisual Communication Services Law", "La ley de 2009 limita las licencias por empresa y fuerza a Clarín a desprenderse de canales.",
  "The 2009 law limits licences per company and forces Clarín to sell channels.", mutex=("I31",), avail="date > 2009.10.10", ai=aim(20, (1.7, rp(6))))
h("I31", [["I29"]], "BRA_globo_question", [POL, INT], [media(1), pp(17)],
  "Decreto de necesidad y urgencia de medios", "Media Emergency Decree", "En diciembre de 2015 Macri deroga artículos de la ley por decreto y crea el Enacom.",
  "In December 2015 Macri repeals parts of the law by decree and creates Enacom.", mutex=("I30",), avail="date > 2015.12.10", ai=aim(20, (1.7, rp(2))))
h("I32", [["I1"]], "Generic_Digital_Agriculture", [INT, STA], [pp(11), stab(0.01)],
  "Los argentinos en el mundo", "Argentines Abroad", "Los exiliados de 1976 y los emigrados de 2001 forman una diáspora de un millón de personas.",
  "The exiles of 1976 and the emigrants of 2001 form a diaspora of a million people.", ai=20)
h("I33", [["I32"]], "Generic_Hammer_Star", [INT, STA], [idea("mdr_arg_crisis_identidad"), pp(-11)],
  "Que se vayan todos", "Throw Them All Out", "Las asambleas barriales y el cacerolazo del 19 y 20 de diciembre de 2001 derriban a De la Rúa.",
  "The neighbourhood assemblies and the cacerolazo of 19 and 20 December 2001 topple De la Rúa.", avail="date > 2001.12.19", ai=30)
h("I34", [["I33"]], "generic_commission" if False else "focus_generic_commission", [POL, STA], [civil("assembly", 1), pp(17)],
  "Fábricas recuperadas", "Recovered Factories", "Cientos de empresas quebradas pasan a manos de sus obreros, como el hotel Bauen y Zanón.",
  "Hundreds of bankrupt firms pass into their workers' hands, such as the Bauen hotel and Zanón.", avail="date > 2002.1.1", ai=20)
h("I35", [["I10"]], "Generic_Iconoclasts", [POL, STA], [pp(-17), stab(-0.02)],
  "La muerte de Nisman", "The Death of Nisman", "El 18 de enero de 2015 el fiscal del caso AMIA aparece muerto cuatro días después de denunciar a la presidenta.",
  "On 18 January 2015 the AMIA prosecutor is found dead four days after denouncing the president.", avail="date > 2015.1.18", ai=25)
h("I36", [["I35"]], "Generic_Imperial_China", [POL], [pp(11), stab(0.01)],
  "Causas judiciales y la 'lawfare'", "Court Cases and 'Lawfare'", "Los Cuadernos y Vialidad dividen a la opinión pública: justicia o persecución.",
  "The Cuadernos and Vialidad cases split public opinion: justice or persecution.", avail="date > 2018.8.1", ai=20)

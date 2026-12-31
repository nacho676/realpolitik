# Identity and culture: Taiwanisation, memory of 1947, indigenous peoples and Hakka, equality and press freedom.

idea_def("mdr_twn_taiwanization", "CHI_taiwanese_collaboration", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "Identidad taiwanesa", "Taiwanese Identity", "Cada vez más gente se dice «taiwanesa» y no «china».", "More and more people call themselves «Taiwanese», not «Chinese».")
idea_def("mdr_twn_228_memory", "freedom", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "Memoria del 28 de febrero", "Memory of 28 February", "La matanza de 1947 pasa de tabú a feriado y a museo.", "The 1947 massacre goes from taboo to a holiday and a museum.")
idea_def("mdr_twn_indigenous", "national_unity", {"stability_factor": 0.02, "monthly_population": 0.01},
         "Pueblos indígenas", "Indigenous Peoples", "Dieciséis pueblos austronesios con derechos reconocidos desde 2005.", "Sixteen Austronesian peoples with recognised rights since 2005.")
idea_def("mdr_twn_hakka", "national_unity", {"stability_factor": 0.02, "political_power_gain": 0.01},
         "Cultura hakka", "Hakka Culture", "Un canal de televisión, un consejo y una lengua protegidos desde 2001.", "A TV channel, a council and a language protected since 2001.")
idea_def("mdr_twn_transitional_justice", "freedom", {"stability_factor": 0.02, "political_power_gain": 0.03},
         "Justicia transicional", "Transitional Justice", "Se abren archivos de la ley marcial, se anulan condenas y se quitan monumentos.", "Martial-law files are opened, convictions voided and monuments removed.")
idea_def("mdr_twn_marriage_equality", "democratic_drift_bonus", {"stability_factor": 0.02, "political_power_gain": 0.03},
         "Matrimonio igualitario", "Marriage Equality", "Primer país de Asia en legalizarlo, en mayo de 2019.", "First country in Asia to legalise it, in May 2019.")
idea_def("mdr_twn_pop_culture", "digitalize_idea", {"political_power_gain": 0.02, "trade_opinion_factor": 0.03, "stability_factor": 0.01},
         "Cultura pop", "Pop Culture", "Cine, series, mandopop y té con perlas conquistan Asia.", "Cinema, series, mandopop and bubble tea conquer Asia.")
idea_def("mdr_twn_disinfo", "generic_political_pressure", {"stability_factor": -0.02, "political_power_gain": -0.02},
         "Desinformación", "Disinformation", "Cuentas falsas y granjas de contenido con origen en el continente.", "Fake accounts and content farms originating on the mainland.")
idea_def("mdr_twn_fact_check", "freedom", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "Sociedad que verifica", "Fact-Checking Society", "Verificadores ciudadanos y plataformas como Cofacts frenan el rumor.", "Citizen checkers and platforms like Cofacts curb rumour.")
idea_def("mdr_twn_press_freedom", "freedom", {"stability_factor": 0.02, "political_power_gain": 0.03},
         "Prensa libre", "Free Press", "Taiwán es de los países con más libertad de prensa en Asia.", "Taiwan is among the freest-press countries in Asia.")
idea_def("mdr_twn_mandarin_first", "CHI_the_republic_restored", {"political_power_gain": 0.02, "stability_factor": 0.01},
         "Mandarín en la escuela", "Mandarin in Schools", "El idioma común une, pero deja de lado las lenguas locales.", "The common language unites but leaves local tongues aside.")
idea_def("mdr_twn_languages_law", "national_unity", {"stability_factor": 0.02, "research_speed_factor": 0.01},
         "Ley de lenguas nacionales", "National Languages Act", "Siete lenguas, incluyendo el taiwanés, hakka y las indígenas, son oficiales desde 2019.", "Seven languages, including Taiwanese, Hakka and indigenous ones, are official since 2019.")
idea_def("mdr_twn_folk_religion", "national_unity", {"stability_factor": 0.03, "political_power_gain": 0.01},
         "Religión popular", "Folk Religion", "Mazu, Buda y los templos barriales: el tejido social del país.", "Mazu, the Buddha and neighbourhood temples: the country's social fabric.")

f("I1", [], 5, "TAI_dpp", [STA], [idea("mdr_twn_taiwanization"), stab(0.03)],
  "Taiwanización", "Taiwanisation",
  "Los libros de texto, la lengua y los mapas ponen a Taiwán en el centro, y no a toda China.", "Textbooks, language and maps put Taiwan at the centre, not all of China.", ai=aim(30, (1.4, GREEN)))
f("I2", [["I1"]], 10, "TAI_civilwar_legacy", [STA], [idea("mdr_twn_228_memory"), stab(0.02)],
  "El 28 de febrero", "28 February",
  "El presidente pide perdón por la matanza de 1947; en 2004, 2 millones forman una cadena humana.", "The president apologises for the 1947 massacre; in 2004, 2 million form a human chain.", ai=30)
f("I3", [["I2"]], 10, "Generic_Barricade", [STA, INT], [stab(0.02), pp(19)],
  "Memorial a la democracia", "Democracy Memorial",
  "En 2007 el memorial de Chiang Kai-shek se renombra «Salón de la Democracia» y las estatuas se retiran.", "In 2007 the Chiang Kai-shek Memorial is renamed «Democracy Hall» and statues are removed.", avail="date > 2007.1.1", ai=aim(18, (1.8, GREEN)))
f("I4", [["I2"]], 10, "Generic_Policeman", [STA, INT], [idea("mdr_twn_transitional_justice"), pp(19)],
  "Comisión de justicia transicional", "Transitional Justice Commission",
  "Desde 2018 se abren archivos de la ley marcial y se anulan miles de condenas políticas.", "From 2018 martial-law files are opened and thousands of political convictions annulled.", avail="date > 2018.5.1", ai=aim(20, (1.6, GREEN)))
f("I5", [["I1"]], 10, "Generic_Religious_Unity", [STA], [idea("mdr_twn_indigenous"), stab(0.02)],
  "Pueblos indígenas", "Indigenous Peoples",
  "Dieciséis pueblos austronesios: el Consejo, la Ley Básica de 2005 y las lenguas originarias.", "Sixteen Austronesian peoples: the Council, the 2005 Basic Law and native languages.", ai=28)
f("I6", [["I5"]], 10, "Generic_Red_Cross", [STA, INT], [pp(23), stab(0.03), flag("mdr_twn_indigenous_apology")],
  "Disculpa a los indígenas", "Apology to the Indigenous Peoples",
  "En agosto de 2016 Tsai pide perdón en nombre del Estado y crea un comité de verdad.", "In August 2016 Tsai apologises on behalf of the state and creates a truth committee.", avail="date > 2016.8.1", ai=aim(20, (1.6, GREEN)))
f("I7", [["I1"]], 10, "Generic_Working_Class_Family", [STA], [idea("mdr_twn_hakka"), stab(0.02)],
  "Cultura hakka", "Hakka Culture",
  "Un consejo (2001), un canal de TV (2003) y un día nacional de la lengua hakka.", "A council (2001), a TV channel (2003) and a national Hakka language day.", avail="date > 2001.6.1", ai=25)
f("I8", [["I5"], ["I7"]], 10, "Generic_Iconoclasts", [STA], [idea("mdr_twn_languages_law"), stab(0.02)],
  "Ley de lenguas nacionales", "National Languages Act",
  "En 2019 siete lenguas son oficiales: mandarín, taiwanés, hakka y cuatro indígenas.", "In 2019 seven languages are official: Mandarin, Taiwanese, Hakka and four indigenous.", avail="date > 2018.12.1", ai=aim(20, (1.4, GREEN)))
f("I9", [["I1"]], 10, "Generic_Liberalism", [STA, INT], [stab(0.01), pp(19)],
  "Matrimonio igualitario: el fallo", "Marriage Equality: The Ruling",
  "El Tribunal Constitucional ordena en mayo de 2017 legalizar la unión en dos años.", "In May 2017 the Constitutional Court orders marriage legalised within two years.", avail="date > 2017.5.24", ai=aim(20, (1.4, GREEN)))
f("I10", [["I9"]], 10, "focus_generic_election", [STA], [idea("mdr_twn_marriage_equality"), stab(0.02), party(P_DPP, 0.03)],
  "El primer país de Asia", "Asia's First",
  "El 24 de mayo de 2019 se aprueba la ley: primer país de Asia que reconoce el matrimonio igualitario.", "On 24 May 2019 the law passes: Asia's first country to recognise same-sex marriage.", avail="date > 2019.5.24", ai=aim(20, (1.4, GREEN)))
f("I11", [["I1"]], 10, "buddhism", [STA], [idea("mdr_twn_folk_religion"), stab(0.03)],
  "Templos y Tzu Chi", "Temples and Tzu Chi",
  "Fo Guang Shan, Tzu Chi y los templos de Mazu: la religión da servicios que el Estado no ofrece.", "Fo Guang Shan, Tzu Chi and Mazu temples: religion provides services the state does not.", ai=22)
f("I12", [["I1"]], 10, "JAP_game_industry", [STA, DIP], [idea("mdr_twn_pop_culture"), pp(17)],
  "Cine, series y mandopop", "Film, TV and Mandopop",
  "Ang Lee, «Cabo No. 7» (2008) y los cantantes de mandopop llegan a Asia entera.", "Ang Lee, «Cape No. 7» (2008) and mandopop singers reach all of Asia.", ai=22)
f("I13", [["I12"]], 10, "Generic_Major_City", [STA], [stab(0.02), money(0.05)],
  "Taipei 101", "Taipei 101",
  "El rascacielos de 509 metros, el más alto del mundo hasta 2010, abre en 2004.", "The 509-metre skyscraper, the world's tallest until 2010, opens in 2004.", avail="date > 2004.12.1", ai=20)
f("I14", [["I12"]], 10, "focus_generic_conference", [STA, DIP], [pp(17), pop("JAP", 15)],
  "Juegos mundiales y deportes", "World Games and Sports",
  "Los Juegos Mundiales de Kaohsiung (2009), la Universiada de Taipéi (2017) y los éxitos olímpicos.", "The Kaohsiung World Games (2009), the Taipei Universiade (2017) and Olympic successes.", avail="date > 2009.7.1", ai=18)
f("I15", [["I1"]], 10, "free_internet", [STA, INT], [tidea("mdr_twn_disinfo", 1095), stab(-0.01)],
  "La ola de desinformación", "The Disinformation Wave",
  "En 2018 y 2020 cuentas falsas y granjas de contenido inundan las campañas.", "In 2018 and 2020 fake accounts and content farms flood the campaigns.", avail="date > 2018.9.1", ai=22)
f("I16", [["I15"]], 10, "cctv", [STA, INT], [idea("mdr_twn_fact_check"), stab(0.02)],
  "Verificación ciudadana", "Citizen Fact-Checking",
  "Cofacts, Taiwan FactCheck Center y los hackers cívicos de g0v frenan la desinformación.", "Cofacts, Taiwan FactCheck Center and the g0v civic hackers curb disinformation.", ai=aim(22, (1.3, GREEN)))
f("I17", [["I1"]], 10, "Generic_Liberty_Calling", [STA, INT], [idea("mdr_twn_press_freedom"), "mdr_twn_media_free = yes" if False else stab(0.02)],
  "Prensa libre", "A Free Press",
  "Una de las prensas más libres de Asia, aunque con propietarios que comercian con China.", "One of Asia's freest presses, though some owners trade with China.", ai=25)
f("I18", [["I17"]], 10, "Generic_Ripping_Papers", [STA, INT], [stab(0.01), pp(-11), party(P_KMT, -0.03)],
  "Contra el monopolio de los medios", "Against Media Monopoly",
  "En 2012 estudiantes protestan por la compra de medios por un empresario con negocios en China.", "In 2012 students protest a media purchase by a businessman with China interests.", avail="date > 2012.11.1", ai=20)
f("I19", [["I1"]], 10, "focus_generic_education", [STA, RES], [stab(0.02), pp(17)],
  "Currículo de 2019", "The 2019 Curriculum",
  "Se enseña más historia de Taiwán y de Asia y menos memorización del continente.", "More Taiwanese and Asian history is taught and less rote learning of the mainland.", avail="date > 2019.8.1", ai=aim(20, (1.4, GREEN)))
f("I20", [["I1"]], 10, "Generic_Woman", [STA], [stab(0.02), pp(17)],
  "Mujeres líderes", "Women Leaders",
  "Tsai Ing-wen, Annette Lu, Hsiao Bi-khim y Audrey Tang cambian el rostro de la política.", "Tsai Ing-wen, Annette Lu, Hsiao Bi-khim and Audrey Tang change the face of politics.", ai=20)
f("I21", [["I8"], ["I10"]], 10, "focus_generic_democratic_asia", [STA, DIP], [stab(0.04), pp(31), pop("USA", 15)],
  "El faro de la democracia en Asia", "Asia's Democratic Beacon",
  "Elecciones libres, prensa libre y derechos: el contraste con Pekín es su mejor argumento.", "Free elections, free press and rights: the contrast with Beijing is its best argument.")
f("I22", [["I3"], ["I4"]], 10, "TAI_np", [STA, INT], [stab(0.03), pp(19)],
  "Pasado asumido", "Confront the Past",
  "La memoria de la ley marcial se enseña y se discute abiertamente.", "Memory of martial law is taught and openly discussed.")
f("I23", [["I16"], ["I17"]], 10, "Generic_Cult_of_Reason", [STA, INT], [stab(0.03), pp(23)],
  "Un espacio público sano", "A Healthy Public Sphere",
  "Medios, verificadores y ciudadanos mantienen una conversación libre bajo presión.", "Media, fact-checkers and citizens keep a free conversation under pressure.")
f("I24", [["I21"], ["I22"], ["I23"]], 10, "TAI_forces", [STA, POL], [stab(0.05), pp(37), party(P_DPP, 0.03)],
  "Una nación democrática", "A Democratic Nation",
  "Una identidad construida sobre el voto y las libertades, no sobre el pasado.", "An identity built on the vote and on liberties, not on the past.")

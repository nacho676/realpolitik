# Politics branch: the alternations (Chen 2000-08, Ma 2008-16, Tsai 2016-24, Lai 2024-), the institutions and the constitutional choice.
# Runs inside make_taiwan.py (f, idea_def, aim, helpers and filters are in scope).

# ---- spirits ----
idea_def("mdr_twn_unity_cabinet", "national_unity", {"stability_factor": 0.03, "political_power_gain": 0.03},
         "Gabinete de unidad nacional", "National Unity Cabinet", "Un primer ministro del Kuomintang bajo un presidente del DPP: una cohabitación forzada.", "A Kuomintang premier under a DPP president: a cohabitation by force.")
idea_def("mdr_twn_single_member", "democracy", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "Distritos uninominales", "Single-Member Districts", "113 escaños, un voto por distrito y otro por lista: los partidos chicos sufren.", "113 seats, one vote per district and one for the list: small parties suffer.")
idea_def("mdr_twn_red_shirts", "generic_political_pressure", {"stability_factor": -0.04, "political_power_gain": -0.04},
         "Camisas rojas", "The Red Shirts", "Cientos de miles de personas en la calle piden la renuncia del presidente.", "Hundreds of thousands in the streets demand the president's resignation.")
idea_def("mdr_twn_blue_mandate", "CHI_the_republic_restored", {"political_power_gain": 0.07, "stability_factor": 0.03},
         "Mandato azul", "Blue Mandate", "El Kuomintang controla la presidencia y 81 de 113 escaños.", "The Kuomintang holds the presidency and 81 of 113 seats.")
idea_def("mdr_twn_green_mandate", "democratic_drift_bonus", {"political_power_gain": 0.07, "stability_factor": 0.03},
         "Mandato verde", "Green Mandate", "El DPP gobierna con mayoría propia por primera vez.", "The DPP governs with a majority of its own for the first time.")
idea_def("mdr_twn_sunflower", "generic_political_pressure", {"stability_factor": -0.03, "political_power_gain": -0.03},
         "Movimiento Girasol", "Sunflower Movement", "Estudiantes ocupan el Yuan Legislativo contra el acuerdo de servicios con China.", "Students occupy the Legislative Yuan against the services pact with China.")
idea_def("mdr_twn_digital_democracy", "digitalize_idea", {"stability_factor": 0.02, "research_speed_factor": 0.03, "political_power_gain": 0.03},
         "Democracia digital", "Digital Democracy", "vTaiwan, g0v y un ministro hacker: la participación pasa por la red.", "vTaiwan, g0v and a hacker minister: participation goes through the net.")
idea_def("mdr_twn_hung_parliament", "generic_political_pressure", {"political_power_gain": -0.07, "stability_factor": -0.02},
         "Parlamento dividido", "Hung Parliament", "Un presidente de un partido y un legislativo opositor: todo se negocia.", "A president of one party and an opposition legislature: everything is negotiated.")
idea_def("mdr_twn_parliamentary", "democracy", {"political_power_gain": 0.05, "stability_factor": 0.04, "political_power_factor": -0.04},
         "Sistema parlamentario", "Parliamentary System", "El primer ministro responde ante la legislatura y no ante el presidente.", "The premier answers to the legislature, not to the president.")
idea_def("mdr_twn_strong_presidency", "CHI_constitution", {"political_power_gain": 0.08, "stability_factor": -0.02},
         "Presidencia fuerte", "Strong Presidency", "El presidente nombra al premier sin consultar a la legislatura.", "The president names the premier without consulting the legislature.")
idea_def("mdr_twn_agency_against_corruption", "freedom", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "Agencia contra la corrupción", "Agency Against Corruption", "Una agencia propia para investigar a funcionarios (2011).", "An agency of its own to investigate officials (2011).")
idea_def("mdr_twn_referendum_age", "democracy", {"stability_factor": 0.02, "political_power_gain": 0.04},
         "Era de los referendos", "Age of Referendums", "Los umbrales bajan y cualquier tema puede ir a las urnas.", "Thresholds drop and any topic can go to the ballot.")

# ---- trunk: the Chen years ----
f("P1", [], 5, "TAI_dpp", [POL], [stab(0.05), pp(41), party(P_DPP, 0.03)],
  "La alternancia de 2000", "The 2000 Alternation",
  "Chen Shui-bian gana con 39% de los votos y el Kuomintang pierde el poder por primera vez en 51 años.",
  "Chen Shui-bian wins with 39% of the vote and the Kuomintang loses power for the first time in 51 years.", ai=40)
f("P2", [["P1"]], 10, "TAI_kmt", [POL], [idea("mdr_twn_unity_cabinet"), party(P_KMT, 0.03)],
  "El gabinete de unidad nacional", "The National Unity Cabinet",
  "Chen nombra primer ministro a Tang Fei, un general del Kuomintang, para gobernar sin mayoría.",
  "Chen names Tang Fei, a Kuomintang general, as premier to govern without a majority.", ai=30)
f("P3", [["P1"]], 10, "CHI_TAI_focus", [POL, DIP], [flag("mdr_twn_five_noes"), pp(17), pop("CHI", 15)],
  "Los Cinco Noes", "The Five Noes",
  "En su discurso de asunción (20 de mayo de 2000): ni declarar la independencia, ni cambiar el nombre, ni consultar sobre unificación.",
  "In the inaugural speech (20 May 2000): no declaring independence, no changing the name, no referendum on unification.", ai=35)
f("P4", [["P2"]], 10, "Election_graphics", [POL], [party(P_DPP, 0.05), pp(23)],
  "Elecciones legislativas de 2001", "The 2001 Legislative Election",
  "El DPP se convierte en el primer partido del Yuan Legislativo, aunque sin mayoría.",
  "The DPP becomes the largest party in the Legislative Yuan, though without a majority.", avail="date > 2001.11.1")
f("P5", [["P4"]], 10, "TAI_np", [POL], [party(P_TSU, 0.07), party(P_KMT, -0.03)],
  "La Unión por la Solidaridad de Taiwán", "The Taiwan Solidarity Union",
  "Los seguidores de Lee Teng-hui fundan su partido en 2001 y empujan al DPP hacia la independencia.",
  "Lee Teng-hui's followers found their own party in 2001 and push the DPP towards independence.", ai=18)
f("P6", [["P4"]], 10, "Generic_Factionalism", [POL], [party(P_KMT, 0.05), party(P_PFP, 0.03), stab(0.02)],
  "La alianza azul", "The Pan-Blue Alliance",
  "El Kuomintang y el Partido Primero el Pueblo presentan un solo equipo (Lien–Soong) para 2004.",
  "The Kuomintang and the People First Party field a single ticket (Lien–Soong) for 2004.", avail="date > 2003.1.1")
f("P7", [["P5"]], 10, "focus_generic_election", [POL], [idea("mdr_twn_referendum_age"), flag("mdr_twn_referendum_act")],
  "La ley de referendos", "The Referendum Act",
  "En noviembre de 2003 se aprueba una ley que permite consultas populares, con umbrales altos.",
  "In November 2003 a law allows popular referendums, with high thresholds.", avail="date > 2003.10.1")
f("P8", [["P7"], ["P6"]], 10, "TAI_flag_burning", [POL, STA], [ev(1)],
  "El disparo del 19 de marzo de 2004", "The 19 March 2004 Shooting",
  "Chen y Lu son heridos el día antes de la elección y ganan por 0,2%. La oposición no acepta el resultado.",
  "Chen and Lu are wounded the day before the vote and win by 0.2%. The opposition rejects the result.",
  avail="date > 2004.2.1", ai=30)
f("P9", [["P8"]], 10, "BRA_electoral_reforms", [POL], [idea("mdr_twn_single_member"), party(P_KMT, 0.03), party(P_DPP, 0.03)],
  "La reforma constitucional de 2005", "The 2005 Constitutional Amendment",
  "La Asamblea Nacional se disuelve, el legislativo se reduce a la mitad y se elige por distritos uninominales.",
  "The National Assembly dissolves, the legislature is halved and elected by single-member districts.", avail="date > 2005.5.1", ai=25)
f("P10", [["P9"]], 10, "generic_controlled_press", [POL, STA], [tidea("mdr_twn_red_shirts", 365), party(P_DPP, -0.05)],
  "El Ejército de Camisas Rojas", "The Red Shirt Army",
  "Shih Ming-teh, antiguo aliado de Chen, lidera en 2006 la campaña para derribarlo.",
  "Shih Ming-teh, once Chen's ally, leads the 2006 campaign to bring him down.", avail="date > 2006.8.1", ai=20)
f("P11", [["P10"]], 10, "Generic_Ripping_Papers", [POL, COR], [corr_up(), party(P_DPP, -0.07), pp(-17)],
  "El escándalo de la familia presidencial", "The First Family Scandal",
  "El fondo de asuntos de Estado y las cuentas de la familia de Chen destrozan al DPP.",
  "The State Affairs Fund and the Chen family's accounts wreck the DPP.", avail="date > 2006.11.1", ai=20)
f("P12", [["P11"]], 10, "Generic_Conservatism", [POL], [idea("mdr_twn_blue_mandate"), party(P_KMT, 0.09), pp(37)],
  "Ma Ying-jeou, 2008", "Ma Ying-jeou, 2008",
  "El Kuomintang gana 81 de 113 escaños en enero y la presidencia en marzo con 58%.",
  "The Kuomintang wins 81 of 113 seats in January and the presidency in March with 58%.", avail="date > 2008.3.1",
  ai=aim(25, (1.4, BLUE)))
# ---- Ma years ----
f("P13", [["P12"]], 10, "Generic_Policeman", [POL, COR], [corr_down(), stab(0.03)],
  "Chen Shui-bian ante la justicia", "Chen Shui-bian on Trial",
  "El expresidente es detenido en noviembre de 2008 y condenado a cadena perpetua en 2009.",
  "The former president is detained in November 2008 and sentenced to life in 2009.", avail="date > 2008.11.1", ai=22)
f("P14", [["P12"]], 10, "Generic_Major_City", [POL, INT], [build(KHH, "infrastructure"), build(TNN, "infrastructure"), pp(19)],
  "Cinco municipios especiales", "Five Special Municipalities",
  "En diciembre de 2010 Kaohsiung absorbe a su condado y Taichung y Tainan se fusionan con los suyos.",
  "In December 2010 Kaohsiung absorbs its county while Taichung and Tainan merge with theirs.", avail="date > 2010.12.1", ai=20)
f("P15", [["P12"]], 10, "TAI_forces", [STA], [stab(0.05), pp(19)],
  "Centenario de la República", "Centenary of the Republic",
  "El 10 de octubre de 2011 la República de China cumple cien años.", "On 10 October 2011 the Republic of China turns one hundred.",
  avail="date > 2011.1.1", ai=18)
f("P16", [["P15"]], 10, "Generic_Public_Works", [POL, EXP], [growth(), money(0.07)],
  "Reforma del Yuan Ejecutivo", "Executive Yuan Reorganisation",
  "De 37 ministerios y agencias a 14: menos duplicación y menos puestos políticos.",
  "From 37 ministries and agencies down to 14: less duplication and fewer political posts.", avail="date > 2011.12.1", ai=15)
f("P17", [["P15"]], 10, "Generic_Policeman", [POL, COR], [idea("mdr_twn_agency_against_corruption"), corr_down()],
  "La Agencia contra la Corrupción", "The Agency Against Corruption",
  "Nace en julio de 2011 para vigilar a los funcionarios con independencia de la fiscalía.",
  "Founded in July 2011 to watch officials independently of the prosecutors.", avail="date > 2011.6.1", ai=20)
f("P18", [["P16"]], 10, "Election", [POL], [party(P_KMT, 0.05), pp(29)],
  "La reelección de Ma, 2012", "Ma's Re-election, 2012",
  "Ma gana con 51,6% frente a Tsai Ing-wen, que consolida al DPP como alternativa.",
  "Ma wins with 51.6% against Tsai Ing-wen, who consolidates the DPP as the alternative.", avail="date > 2012.1.1", ai=aim(25, (1.3, BLUE)))
f("P19", [["P18"]], 10, "Generic_Political_Purge", [POL, STA], [pp(-17), party(P_KMT, -0.05), stab(-0.02)],
  "El caso Wang Jin-pyng", "The Wang Jin-pyng Affair",
  "En septiembre de 2013 Ma intenta expulsar del partido al presidente del legislativo, y pierde la pelea.",
  "In September 2013 Ma tries to expel the legislative speaker from the party, and loses the fight.", avail="date > 2013.9.1", ai=15)
f("P20", [["P19"], ["X15"]], 10, "generic_controlled_press", [POL, STA], [ev(2)],
  "El Movimiento Girasol", "The Sunflower Movement",
  "Del 18 de marzo al 10 de abril de 2014, los estudiantes ocupan el Yuan Legislativo.",
  "From 18 March to 10 April 2014, students occupy the Legislative Yuan.", avail="date > 2014.3.1", ai=30)
f("P21", [["P20"]], 10, "Election_graphics", [POL], [party(P_KMT, -0.09), party(P_DPP, 0.07), party(P_PFP, 0.03)],
  "Elecciones locales de 2014", "The 2014 Local Elections",
  "El Kuomintang se hunde y Ko Wen-je, un médico independiente, gana Taipéi.",
  "The Kuomintang collapses and Ko Wen-je, an independent doctor, wins Taipei.", avail="date > 2014.11.1", ai=25)
# ---- Tsai years ----
f("P22", [["P21"]], 10, "DPP", [POL], [idea("mdr_twn_green_mandate"), party(P_DPP, 0.11), pp(43)],
  "Tsai Ing-wen, 2016", "Tsai Ing-wen, 2016",
  "Primera presidenta de Taiwán, con 56% de los votos y una mayoría de 68 escaños del DPP.",
  "Taiwan's first woman president, with 56% of the vote and a 68-seat DPP majority.", avail="date > 2016.1.1",
  ai=aim(25, (1.4, GREEN)))
f("P23", [["P22"]], 10, "Generic_Ripping_Papers", [POL, EXP], [party(P_KMT, -0.05), money(0.11)],
  "Ley de activos partidarios", "Party Assets Act",
  "En 2016 se crea un comité que recupera para el Estado los bienes que el Kuomintang adquirió durante la ley marcial.",
  "In 2016 a committee takes back for the state the assets the Kuomintang acquired under martial law.", avail="date > 2016.7.1", ai=18)
f("P24", [["P22"]], 10, "focus_generic_court", [POL, COR], [corr_down(), stab(0.03)],
  "Conferencia nacional de reforma judicial", "National Judicial Reform Conference",
  "En 2017, jueces, fiscales y abogados acuerdan juicios con jurado popular y mayor transparencia.",
  "In 2017, judges, prosecutors and lawyers agree on lay participation and more transparency.", avail="date > 2017.6.1", ai=15)
f("P25", [["P23"], ["P24"]], 10, "Election_graphics", [POL, STA], [party(P_KMT, 0.07), stab(-0.02)],
  "El vuelco de 2018", "The 2018 Swing",
  "En las locales de noviembre, el Kuomintang vuelve con Han Kuo-yu en Kaohsiung.",
  "In the November locals, the Kuomintang returns with Han Kuo-yu in Kaohsiung.", avail="date > 2018.11.1", ai=22)
f("P26", [["P25"]], 10, "free_internet", [POL], [party(P_PFP, 0.05), tidea("mdr_twn_digital_democracy", 3650)],
  "Partido Popular de Taiwán", "Taiwan People's Party",
  "Ko Wen-je funda en 2019 una tercera fuerza que busca votantes jóvenes y urbanos.",
  "In 2019 Ko Wen-je founds a third force that courts young, urban voters.", avail="date > 2019.8.1", ai=18)
f("P27", [["P25"]], 10, "Election_graphics", [POL], [party(P_DPP, 0.07), pp(37)],
  "La reelección de Tsai, 2020", "Tsai's Re-election, 2020",
  "Con 57% y el récord de 8,2 millones de votos, aprovecha el rechazo a Pekín tras Hong Kong.",
  "With 57% and a record 8.2 million votes, she rides the backlash against Beijing after Hong Kong.", avail="date > 2020.1.1",
  ai=aim(25, (1.3, GREEN)))
f("P28", [["P27"]], 10, "Election_graphics", [POL], [party(P_KMT, 0.07), party(P_DPP, -0.05)],
  "Elecciones locales de 2022", "The 2022 Local Elections",
  "El Kuomintang gana 13 de 22 gobiernos locales y Tsai deja la presidencia del partido.",
  "The Kuomintang wins 13 of 22 local governments and Tsai steps down as party chair.", avail="date > 2022.11.1", ai=22)
f("P29", [["P28"]], 10, "DPP", [POL], [party(P_DPP, 0.05), stab(-0.02), pp(29)],
  "Lai Ching-te, 2024", "Lai Ching-te, 2024",
  "Un tercer mandato seguido del DPP con 40% de los votos y el legislativo en manos de la oposición.",
  "A third straight DPP term with 40% of the vote and the legislature in opposition hands.", avail="date > 2024.1.1",
  ai=aim(25, (1.3, GREEN)))
f("P30", [["P29"]], 10, "Generic_Barricade", [POL, STA], [idea("mdr_twn_hung_parliament"), pp(-19)],
  "El parlamento dividido", "The Hung Parliament",
  "Kuomintang y Partido Popular suman mayoría y aprueban leyes que amplían los poderes del legislativo.",
  "The Kuomintang and the People's Party hold a majority and pass laws widening legislative powers.", avail="date > 2024.5.1", ai=20)
f("P31", [["P30"]], 10, "Election_graphics", [POL], [party(P_DPP, -0.03), stab(0.02), pp(23)],
  "La gran destitución de 2025", "The Great Recall of 2025",
  "En julio y agosto de 2025 los votantes rechazan destituir a 24 legisladores del Kuomintang.",
  "In July and August 2025 voters reject recalling 24 Kuomintang legislators.", avail="date > 2025.7.1", ai=20)
# ---- institutional choice: the shape of the state ----
f("P32", [["P9"]], 10, "focus_generic_commission", [POL], [flag("mdr_twn_constitution_talks"), pp(23)],
  "Comisión de reforma constitucional", "Constitutional Reform Commission",
  "Cinco yuanes, un presidente y un premier: una estructura que nadie diseñó entera.",
  "Five yuans, a president and a premier: a structure nobody designed as a whole.", ai=25)
f("P33A", [["P32"]], 10, "democracy", [POL], [idea("mdr_twn_parliamentary"), stab(0.03)],
  "Hacia un sistema parlamentario", "Towards a Parliamentary System",
  "El premier responde ante la legislatura, como proponen los partidos chicos.",
  "The premier answers to the legislature, as the small parties propose.", mutex=("P33B",), ai=aim(5, (3, "has_government = democratic NOT = { has_idea = mdr_twn_strong_presidency }")))
f("P33B", [["P32"]], 10, "Generic_Command_Power", [POL], [idea("mdr_twn_strong_presidency"), pp(29)],
  "Presidencia semipresidencial fuerte", "A Strong Semi-Presidency",
  "Se confirma el sistema actual: el presidente elegido por el pueblo nombra al premier.",
  "The current system is confirmed: the directly elected president names the premier.", mutex=("P33A",), ai=15)
f("P34A", [["P33A"]], 10, "Generic_Public_Works", [POL, EXP], [growth(), stab(0.03)],
  "Gabinete con confianza parlamentaria", "A Cabinet of Confidence",
  "El gabinete necesita el voto de la legislatura y los ministros rinden cuentas.",
  "The cabinet needs the legislature's vote and ministers answer to it.")
f("P34B", [["P33B"]], 10, "Generic_Command_Power", [POL], [pp(31), corr_up()],
  "Premier a dedo", "A Hand-Picked Premier",
  "El presidente elige sin consultar y gobierna a través de su gabinete.",
  "The president chooses without consulting and rules through the cabinet.")
f("P35", [["P34A", "P34B"]], 10, "focus_generic_court", [POL, INT], [stab(0.03), corr_down()],
  "Tribunal Constitucional con dientes", "A Constitutional Court With Teeth",
  "Las leyes se revisan antes de aplicarse; el tribunal falla sobre referendos y poderes.",
  "Laws are reviewed before they apply; the court rules on referendums and powers.")
f("P36", [["P35"]], 10, "free_internet", [POL], [pp(23), tidea("mdr_twn_digital_democracy", 1825)],
  "Ministerio de Asuntos Digitales", "Ministry of Digital Affairs",
  "Audrey Tang pasa de ministra sin cartera a ministra de un ministerio nuevo en 2022.",
  "Audrey Tang goes from minister without portfolio to head of a new ministry in 2022.", avail="date > 2015.6.1", ai=20)
f("P37", [["P9"]], 10, "focus_generic_election", [POL], [idea("mdr_twn_referendum_age"), stab(0.02)],
  "Rebajar el umbral de los referendos", "Lowering the Referendum Threshold",
  "En 2017 se baja el requisito de firmas y votos; se consulta sobre energía, cerdo y matrimonio.",
  "In 2017 the signature and vote requirements fall; people vote on energy, pork and marriage.", avail="date > 2016.6.1", ai=15)
f("P38", [["P37"]], 10, "Generic_Woman", [POL], [stab(0.02), party(P_DPP, 0.03)],
  "Cuotas para las mujeres", "Quotas for Women",
  "Un cuarto de las listas por partido para las mujeres: Taiwán llega al 40% de legisladoras.",
  "A quarter of party lists for women: Taiwan reaches 40% women legislators.", ai=15)
f("P39", [["P36"], ["P38"]], 10, "focus_generic_freedom_council", [POL, STA], [stab(0.05), pp(37)],
  "Democracia madura", "A Mature Democracy",
  "Tres alternancias, un voto sin fraude y una ciudadanía que fiscaliza: el sistema ya es de todos.",
  "Three alternations, a fraud-free vote and a watchful citizenry: the system belongs to everyone.")

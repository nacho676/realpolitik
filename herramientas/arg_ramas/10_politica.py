# Politics branch (P): from the Alliance government of 2000 to the Milei years. Runs inside make_argentina.py.
# Historical chain with real dates. Exclusive pairs are the real forks (who wins in 2003, 2015, 2019, 2023); the AI picks the
# party that really governed (rp(n) reads ruling_party, which mdr_ai_elections.txt keeps true). Ahistorical forks get factor 0
# for the AI before 2030 (BLK), a human player can take anything.

# ---- spirits ----
idea_def("mdr_arg_alianza", "national_unity", {"stability_factor": 0.03, "political_power_gain": 0.04},
         "La Alianza", "The Alliance", "Radicales y frepasistas gobiernan juntos con la promesa de limpiar la política.", "Radicals and Frepasistas govern together on a promise to clean up politics.")
idea_def("mdr_arg_ajuste", "debt", {"stability_factor": -0.04, "political_power_gain": -0.03, "tax_gain_multiplier_modifier": 0.03},
         "Ajuste y recesión", "Austerity and Recession", "Recortes de sueldos y jubilaciones para sostener la paridad con el dólar.", "Wage and pension cuts to keep the dollar peg.")
idea_def("mdr_arg_crisis_2001", "financial_crisis", {"stability_factor": -0.09, "political_power_gain": -0.07, "productivity_growth_modifier": -0.011},
         "La crisis de 2001", "The 2001 Crisis", "Corralito, cacerolazos y cinco presidentes en doce días.", "The corralito, pot-banging protests and five presidents in twelve days.")
idea_def("mdr_arg_emergencia", "generic_economic_crisis_aus", {"political_power_gain": 0.05, "stability_factor": -0.03},
         "Gobierno de la emergencia", "Emergency Government", "Un presidente elegido por el Congreso para salir del abismo.", "A president chosen by Congress to climb out of the abyss.")
idea_def("mdr_arg_que_se_vayan_todos", "generic_protest", {"stability_factor": -0.05, "political_power_factor": -0.07},
         "Que se vayan todos", "Que se vayan todos", "La calle desconfía de toda la clase política.", "The street distrusts the whole political class.")
idea_def("mdr_arg_nueva_corte", "European_Commission", {"stability_factor": 0.03, "political_power_gain": 0.03},
         "Corte Suprema renovada", "A Renewed Supreme Court", "Jueces de prestigio, sin el apoyo automático de la Casa Rosada.", "Judges of standing, no longer an automatic vote for the Casa Rosada.")
idea_def("mdr_arg_modelo_k", "ARG_social_welfare_fund_ns", {"stability_factor": 0.04, "political_power_gain": 0.05, "productivity_growth_modifier": -0.002},
         "El modelo productivo", "The Productive Model", "Dólar alto, superávit gemelo y consumo interno como motor.", "A high dollar, twin surpluses and domestic consumption as the engine.")
idea_def("mdr_arg_cristinismo", "chavez_id_ea_populism", {"political_power_gain": 0.07, "stability_factor": -0.02},
         "Cristinismo", "Cristinismo", "Un liderazgo que ordena al peronismo y divide al país.", "A leadership that orders Peronism and splits the country.")
idea_def("mdr_arg_ley_medios", "generic_propaganda", {"political_power_gain": 0.04, "stability_factor": -0.01},
         "Ley de Medios", "Media Law", "Se limita a los grupos con muchas licencias; Clarín va a juicio.", "Groups with many licences are capped; Clarín goes to court.")
idea_def("mdr_arg_duelo_nestor", "well_balanced", {"stability_factor": 0.04, "war_support_factor": 0.02},
         "Duelo por Néstor", "Mourning Néstor", "La muerte de Kirchner unifica a su gente detrás de la viuda.", "Kirchner's death unites his people behind the widow.")
idea_def("mdr_arg_la_grieta", "generic_oppression", {"stability_factor": -0.04, "political_power_gain": 0.03},
         "La grieta", "The Rift", "Kirchneristas y antikirchneristas ya no comparten ni la mesa de Navidad.", "Kirchneristas and anti-Kirchneristas no longer share even the Christmas table.")
idea_def("mdr_arg_gradualismo", "generic_partnership", {"stability_factor": 0.03, "receiving_investment_cost_modifier": -0.04},
         "Gradualismo", "Gradualism", "Corregir los precios de a poco para no pagar el costo político.", "Fix prices little by little to dodge the political cost.")
idea_def("mdr_arg_cambiemos", "european_union_member", {"political_power_gain": 0.05, "tax_gain_multiplier_modifier": 0.02},
         "Cambiemos", "Cambiemos", "Una coalición de PRO, radicales y la Coalición Cívica en el gobierno.", "A coalition of PRO, Radicals and the Civic Coalition in office.")
idea_def("mdr_arg_frente_de_todos", "mercosur_people", {"stability_factor": 0.03, "political_power_gain": 0.04},
         "Frente de Todos", "Front of All", "Alberto y Cristina: un peronismo que vuelve a sumar a todos sus sectores.", "Alberto and Cristina: a Peronism that unites all its wings again.")
idea_def("mdr_arg_pandemia_larga", "generic_economic_crisis_aus", {"stability_factor": -0.04, "productivity_growth_modifier": -0.008},
         "La cuarentena más larga", "The Longest Lockdown", "Meses de aislamiento obligatorio: la economía y el ánimo pagan.", "Months of compulsory lockdown: the economy and the mood pay.")
idea_def("mdr_arg_motosierra", "bul_nationalized_industry", {"stability_factor": -0.03, "tax_gain_multiplier_modifier": 0.05, "political_power_gain": 0.07},
         "La motosierra", "The Chainsaw", "Recortes drásticos del gasto: el ajuste más grande de la historia reciente.", "Drastic spending cuts: the biggest adjustment in recent memory.")
idea_def("mdr_arg_ley_bases", "constitutional_changes", {"political_power_gain": 0.05, "receiving_investment_cost_modifier": -0.05},
         "Ley Bases y RIGI", "Ley Bases and RIGI", "Incentivos de largo plazo para grandes inversiones y delegación de facultades.", "Long-term incentives for big investments and delegated powers.")
idea_def("mdr_arg_junta_salvacion", "generic_military_junta", {"political_power_factor": 0.13, "stability_factor": -0.05, "war_support_factor": 0.04},
         "Junta de Salvación Nacional", "National Salvation Junta", "Las Fuerzas Armadas vuelven a gobernar: orden primero, instituciones después.", "The armed forces rule again: order first, institutions after.")
idea_def("mdr_arg_coparticipacion", "decentralization_government_idea", {"stability_factor": 0.03, "political_power_gain": 0.03},
         "Pacto fiscal federal", "Federal Fiscal Pact", "Nación y provincias reparten ingresos con reglas más claras.", "The nation and provinces share revenue under clearer rules.")
idea_def("mdr_arg_voto_16", "KOR_democracy", {"stability_factor": 0.02, "political_power_gain": 0.03},
         "Voto joven", "Youth Vote", "Los adolescentes de 16 años votan: la política busca nuevos públicos.", "Sixteen-year-olds vote: politics courts new audiences.")

# ---- trunk 2000-2003: the Alliance and the collapse ----
f("P1", [], 5, "focus_generic_election", [POL], [pp(43), party(P_UCR, 0.03), idea("mdr_arg_alianza")],
  "El gobierno de la Alianza", "The Government of the Alliance",
  "De la Rúa llegó con el 48% y la promesa de cambiar el estilo de Menem sin tocar la convertibilidad.",
  "De la Rúa won 48% promising to change Menem's style without touching the peg.", ai=40)
h("P2", [["P1"]], "champagne_bribes", [POL, COR], [corr_up(), party(P_FRE, -0.03), pp(19)],
  "Las coimas del Senado", "The Senate Bribes", "La ley de reforma laboral de 2000 se aprobó entre denuncias de sobornos a senadores.",
  "The 2000 labour reform passed amid claims of bribes to senators.", avail="date > 2000.4.1", ai=25)
h("P3", [["P2"]], "Generic_Enough", [POL], [party(P_FRE, -0.07), stab(-0.03)],
  "La renuncia de Chacho Álvarez", "Chacho Álvarez Resigns", "El vicepresidente se va en octubre de 2000 y la Alianza queda herida.",
  "The vice president quits in October 2000 and the Alliance is wounded.", avail="date > 2000.10.1", ai=25)
h("P4", [["P3"]], "focus_generic_commission", [POL, ECO], [idea("mdr_arg_ajuste"), pp(23)],
  "Machinea, López Murphy y Cavallo", "Machinea, López Murphy and Cavallo", "Tres ministros de Economía en tres semanas y el regreso del padre de la convertibilidad (marzo de 2001).",
  "Three economy ministers in three weeks, and the return of the father of the peg (March 2001).", avail="date > 2001.3.1", ai=25)
h("P5", [["P4"]], "Election_graphics", [POL], [party(P_PJ, 0.07), party(P_UCR, -0.07), stab(-0.02)],
  "El voto bronca de 2001", "The Angry Vote of 2001", "En octubre más de un cuarto de los votantes anula o vota en blanco.",
  "In October over a quarter of voters spoil or leave blank ballots.", avail="date > 2001.10.14", ai=25)
h("P6", [["P5"]], "FRA_riot", [POL, STA], ["country_event = { id = mdr_arg.1 }", tidea("mdr_arg_crisis_2001", 540)],
  "Corralito y cacerolazos", "The Corralito and the Cacerolazos", "El 1 de diciembre se limitan los retiros de los bancos; el 19 hay estado de sitio y un país en la calle.",
  "On 1 December bank withdrawals are capped; on the 19th there is a state of siege and a country in the street.", avail="date > 2001.12.1", ai=40)
h("P7", [["P6"]], "focus_generic_court", [POL], [pp(-29), party(P_PJ, 0.05), flag("mdr_arg_asamblea_legislativa")],
  "La Asamblea Legislativa", "The Legislative Assembly", "Rodríguez Saá dura una semana y declara el default; el Congreso busca otro presidente.",
  "Rodríguez Saá lasts a week and declares the default; Congress looks for another president.", mutex=("P7M",), avail="date > 2001.12.20", ai=40)
h("P8", [["P7"]], "Generic_Public_Works", [POL], [idea("mdr_arg_emergencia"), pp(43), rmidea("mdr_arg_crisis_2001")],
  "Duhalde, el presidente de la emergencia", "Duhalde, the Emergency President", "El 2 de enero de 2002 asume el senador bonaerense con la tarea de evitar la disolución del país.",
  "On 2 January 2002 the Buenos Aires senator takes office charged with keeping the country from dissolving.", avail="date > 2002.1.1", ai=40)
h("P9", [["P8"]], "Generic_Religious_Unity", [POL, STA], [stab(0.05), idea("mdr_arg_que_se_vayan_todos")],
  "El Diálogo Argentino", "The Argentine Dialogue", "La Iglesia y la ONU sientan a los sectores en una mesa para evitar el estallido.",
  "The Church and the UN seat the sectors at one table to avoid an explosion.", avail="date > 2002.1.15", ai=25)
h("P10", [["P8"]], "Generic_Barricade", [POL, STA], [stab(-0.03), pp(29), flag("mdr_arg_early_election")],
  "Avellaneda y elecciones anticipadas", "Avellaneda and Early Elections", "Dos piqueteros muertos en el puente Pueyrredón (26 de junio de 2002) obligan a adelantar las urnas.",
  "Two picketers killed on the Pueyrredón bridge (26 June 2002) force the vote forward.", avail="date > 2002.6.26", ai=30)
# 2003: who wins the PJ (real fork)
h("P11A", [["P10"]], "focus_ARG_juan_peron_elected", [POL], [party(P_FPV, 0.11), party(P_PJ, -0.05)],
  "Néstor Kirchner, el candidato de Duhalde", "Néstor Kirchner, Duhalde's Candidate", "El gobernador de Santa Cruz pasa al balotaje cuando Menem renuncia a competir.",
  "The Santa Cruz governor reaches the runoff when Menem withdraws from the race.", mutex=("P11B", "P11C", "P11D", "P11E"), avail="date > 2003.4.1",
  ai=aim(8, (6, rp(6)), (0.5, BLK)))
h("P11B", [["P10"]], "Generic_Political_Killing", [POL], [party(P_PJ, 0.11), idea("mdr_arg_menem_vuelve"), pp(-17)],
  "El regreso de Menem", "Menem Returns", "Menem no se retira del balotaje y el riojano vuelve a la Casa Rosada.",
  "Menem stays in the runoff and the man from La Rioja returns to the Casa Rosada.", mutex=("P11A", "P11C", "P11D", "P11E"), avail="date > 2003.4.1",
  ai=aim(2, (0, BLK)))
h("P11C", [["P10"]], "focus_generic_commission", [POL, ECO], [party(P_AR_PRO, 0.11), tidea("mdr_arg_ajuste", 730)],
  "López Murphy y el ajuste", "López Murphy and the Cutbacks", "Un economista liberal que pide recortar el gasto gana el tercer puesto y la presidencia.",
  "A liberal economist who wants spending cut wins the presidency.", mutex=("P11A", "P11B", "P11D", "P11E"), avail="date > 2003.4.1",
  ai=aim(2, (0, BLK)))
h("P12", [["P11A"]], "focus_generic_improve_the_administration", [POL], [pp(57), stab(0.05)],
  "El 25 de mayo de 2003", "25 May 2003", "Un presidente con el 22% de los votos y el desafío de construir poder desde cero.",
  "A president with 22% of the vote and the task of building power from scratch.", avail="date > 2003.5.24", ai=40)
h("P13", [["P12"]], "judiciary_reform", [POL, COR], [corr_down(), idea("mdr_arg_nueva_corte")],
  "La renovación de la Corte", "Renewing the Court", "Juicio político a jueces menemistas y nuevos ministros por decreto de autolimitación.",
  "Impeachment of Menemist judges and new justices under a self-limiting decree.", avail="date > 2003.6.1", ai=30)
h("P14", [["P12"]], "Generic_Factionalism", [POL], [party(P_FPV, 0.05), pp(23)],
  "La transversalidad", "Transversality", "Kirchner busca aliados fuera del aparato del PJ: radicales K, piqueteros, intendentes.",
  "Kirchner seeks allies beyond the Peronist machine: K Radicals, picketer leaders, mayors.", ai=25)
h("P15", [["P14"]], "Election", [POL], [party(P_FPV, 0.07), party(P_PJ, -0.05), stab(0.02)],
  "Las legislativas de 2005", "The 2005 Midterms", "Cristina vence a Chiche Duhalde en Buenos Aires y el kirchnerismo se impone al duhaldismo.",
  "Cristina beats Chiche Duhalde in Buenos Aires and Kirchnerism overtakes Duhaldism.", avail="date > 2005.10.23", ai=30)
h("P16", [["P15", "P13"]], "focus_ARG_the_second_argentine_republic", [POL], [party(P_FPV, 0.05), pp(43), idea("mdr_arg_cristinismo")],
  "Cristina Fernández de Kirchner", "Cristina Fernández de Kirchner", "La senadora gana con el 45% en octubre de 2007 y asume el 10 de diciembre.",
  "The senator wins with 45% in October 2007 and takes office on 10 December.", avail="date > 2007.12.9", ai=35)
h("P17", [["P16"]], "SOV_tv_propaganda", [POL], [idea("mdr_arg_ley_medios"), pp(23)],
  "Ley de Servicios de Comunicación Audiovisual", "Audiovisual Communication Services Law", "La ley de 2009 limita las licencias y abre el frente con el Grupo Clarín.",
  "The 2009 law caps licences and opens a front with the Clarín Group.", avail="date > 2009.10.9", ai=25)
h("P18", [["P16"]], "Election_graphics", [POL], [party(P_FPV, -0.05), party(P_AR_PRO, 0.05), pp(-17), idea("mdr_arg_la_grieta")],
  "La derrota de 2009", "The 2009 Defeat", "Néstor pierde en Buenos Aires con De Narváez y el oficialismo ya no tiene mayoría propia.",
  "Néstor loses in Buenos Aires to De Narváez and the ruling bloc loses its own majority.", avail="date > 2009.6.28", ai=25)
h("P19", [["P18"]], "Generic_Bell_Tolls", [POL, STA], ["country_event = { id = mdr_arg.4 }"],
  "La muerte de Néstor Kirchner", "The Death of Néstor Kirchner", "El 27 de octubre de 2010 un infarto lo mata; miles de jóvenes llenan la Plaza de Mayo.",
  "On 27 October 2010 a heart attack kills him; thousands of young people fill the Plaza de Mayo.", avail="date > 2010.10.27", ai=35)
h("P20", [["P19"]], "election2", [POL], [party(P_FPV, 0.11), pp(57), stab(0.03)],
  "Cristina reelecta con el 54%", "Cristina Re-elected with 54%", "La mayor diferencia de la democracia: 37 puntos sobre el segundo.",
  "The widest margin of the democratic era: 37 points over the runner-up.", avail="date > 2011.10.23", ai=35)
h("P21", [["P20"]], "judiciary", [POL], [pp(23), corr_up(), stab(-0.02)],
  "Democratizar la Justicia", "Democratising the Judiciary", "En 2013 la reforma judicial elige consejeros por voto popular; la Corte la declara inconstitucional.",
  "The 2013 reform makes councillors elected by popular vote; the Court strikes it down.", avail="date > 2013.4.1", ai=20)
h("P22", [["P21"]], "Generic_Espionage04", [POL, STA], ["country_event = { id = mdr_arg.5 }"],
  "La muerte del fiscal Nisman", "The Death of Prosecutor Nisman", "El 18 de enero de 2015 aparece muerto horas antes de denunciar a la presidenta por el caso AMIA.",
  "On 18 January 2015 he is found dead hours before accusing the president over the AMIA case.", avail="date > 2015.1.18", ai=35)
h("P23", [["P20"]], "focus_generic_commission", [POL, COR], [corr_down(), stab(0.02)],
  "Acceso a la información pública", "Access to Public Information", "La ley de 2016 obliga a publicar datos del Estado y los sueldos de los funcionarios.",
  "The 2016 law forces the state to publish its data and officials' salaries.", avail="date > 2016.9.1", ai=15)
h("P24", [["P20"]], "Election", [POL], [idea("mdr_arg_voto_16"), pp(17)],
  "Voto a los 16 y las PASO", "Voting at 16 and the PASO Primaries", "Voto optativo desde los 16 años (2012) y primarias abiertas para todos los partidos (2009).",
  "Optional voting from age 16 (2012) and open primaries for every party (2009).", avail="date > 2012.10.31", ai=15)

# 2015: real fork (Macri / Scioli / Massa)
h("P25A", [["P22", "P76", "P85", "P95", "P105"]], "focus_ARG_the_clean_election", [POL], [party(P_AR_PRO, 0.11), idea("mdr_arg_cambiemos"), pp(57)],
  "Mauricio Macri y Cambiemos", "Mauricio Macri and Cambiemos", "Gana el balotaje de noviembre de 2015 con el 51,3% y termina con doce años de kirchnerismo.",
  "Wins the November 2015 runoff with 51.3% and ends twelve years of Kirchnerism.", mutex=("P25B", "P25C", "P25D", "P25E"), avail="date > 2015.12.9",
  ai=aim(2, (20, rp(1))))
h("P25B", [["P22", "P76", "P85", "P95", "P105"]], "focus_ARG_peronism", [POL], [party(P_FPV, 0.11), pp(43), stab(0.03)],
  "Daniel Scioli y la continuidad", "Daniel Scioli and Continuity", "El gobernador bonaerense gana el balotaje y el modelo sigue, con más diálogo con los mercados.",
  "The Buenos Aires governor wins the runoff and the model continues, with more dialogue with the markets.", mutex=("P25A", "P25C", "P25D", "P25E"), avail="date > 2015.12.9",
  ai=aim(1, (0, BLK)))
h("P25C", [["P22", "P76", "P85", "P95", "P105"]], "Generic_Conservatism", [POL], [party(P_PJ, 0.11), pp(37)],
  "Sergio Massa y el peronismo renovado", "Sergio Massa and Renewed Peronism", "Un peronismo de centro, sin Cristina, gana la presidencia.",
  "A centrist Peronism, without Cristina, wins the presidency.", mutex=("P25A", "P25B", "P25D", "P25E"), avail="date > 2015.12.9",
  ai=aim(1, (0, BLK)))
# Macri path
h("P26A", [["P25A"]], "Generic_Liberalism", [POL, ECO], [idea("mdr_arg_gradualismo"), corr_down()],
  "Gradualismo", "Gradualism", "Se corrige el déficit sin shock: más deuda externa, menos subsidios y tarifas en aumento.",
  "The deficit is fixed without shock: more foreign debt, fewer subsidies and rising utility rates.", ai=30)
h("P27A", [["P26A"]], "Generic_African_Soldier", [POL, COR], [corr_down(), stab(0.02)],
  "El INDEC vuelve a medir", "INDEC Measures Again", "Se declara la emergencia estadística y la inflación vuelve a tener un número creíble.",
  "A statistics emergency is declared and inflation regains a credible number.", avail="date > 2016.1.1", ai=25)
h("P28A", [["P26A"]], "FRA_riot", [POL, STA], ["country_event = { id = mdr_arg.6 }"],
  "La reforma previsional de 2017", "The 2017 Pension Reform", "Diciembre de 2017: piedras frente al Congreso y una ley que cambia la movilidad de las jubilaciones.",
  "December 2017: stones outside Congress and a law that changes how pensions adjust.", avail="date > 2017.12.14", ai=20)
h("P29A", [["P27A"]], "Generic_Public_Works", [POL, EXP], [idea("mdr_arg_coparticipacion"), money(0.6)],
  "Pacto fiscal con las provincias", "Fiscal Pact with the Provinces", "Los gobernadores aceptan recortes de impuestos provinciales a cambio de fondos.",
  "Governors accept cuts to provincial taxes in exchange for funds.", avail="date > 2017.11.16", ai=20)
h("P30A", [["P28A"]], "Election_graphics", [POL], [party(P_AR_PRO, -0.07), party(P_FPV, 0.07), stab(-0.03)],
  "Las PASO de 2019", "The 2019 PASO", "El 11 de agosto Alberto Fernández gana por 15 puntos y el peso pierde una cuarta parte de su valor en un día.",
  "On 11 August Alberto Fernández wins by 15 points and the peso loses a quarter of its value in a day.", avail="date > 2019.8.11", ai=25)
# 2019: real fork
h("P31A", [["P22", "P30A"]], "focus_ARG_argentina_for_all", [POL], [party(P_FPV, 0.11), idea("mdr_arg_frente_de_todos"), pp(57)],
  "Alberto y Cristina: el Frente de Todos", "Alberto and Cristina: Front of All", "El peronismo unido vuelve al gobierno el 10 de diciembre de 2019 con Alberto como presidente.",
  "United Peronism returns to government on 10 December 2019 with Alberto as president.", mutex=("P31B",), avail="date > 2019.12.9",
  ai=aim(2, (20, rp(6))))
h("P31B", [["P22", "P30A"]], "Generic_Liberalism", [POL], [party(P_AR_PRO, 0.11), pp(43)],
  "La reelección de Macri", "Macri Re-elected", "Juntos por el Cambio logra la reelección en el balotaje.",
  "Together for Change wins re-election in the runoff.", mutex=("P31A",), avail="date > 2019.12.9",
  ai=aim(1, (0, BLK)))
h("P32A", [["P31A"]], "Generic_Red_Cross", [POL, STA], [idea("mdr_arg_pandemia_larga"), pp(37)],
  "Aislamiento social obligatorio", "Compulsory Social Isolation", "El 20 de marzo de 2020 empieza una de las cuarentenas más largas del mundo.",
  "On 20 March 2020 one of the world's longest lockdowns begins.", avail="date > 2020.3.19", ai=35)
h("P33A", [["P32A"]], "Generic_American_Soldier2", [POL, COR], [party(P_FPV, -0.07), stab(-0.03)],
  "La fiesta de Olivos y la derrota de 2021", "The Olivos Party and the 2021 Defeat", "La foto del cumpleaños en la quinta presidencial, en plena cuarentena, hunde al oficialismo en noviembre.",
  "The birthday photo at the presidential residence, in the middle of lockdown, sinks the ruling bloc in November.", avail="date > 2021.11.14", ai=25)
h("P34A", [["P33A"]], "Generic_Gunslinger", [POL, STA], ["country_event = { id = mdr_arg.7 }"],
  "El atentado contra Cristina", "The Attack on Cristina", "El 1 de septiembre de 2022 un arma falla a centímetros de su cara.",
  "On 1 September 2022 a gun misfires inches from her face.", avail="date > 2022.9.1", ai=30)
# 2023: real fork (Milei / Massa / Bullrich)
h("P35A", [["P33A", "P31B"]], "focus_ARG_argentina_first", [POL], [party(P_LLA, 0.17), pp(57), stab(0.02)],
  "Javier Milei y La Libertad Avanza", "Javier Milei and La Libertad Avanza", "El economista libertario gana el balotaje de noviembre de 2023 con el 55,7% y asume el 10 de diciembre.",
  "The libertarian economist wins the November 2023 runoff with 55.7% and takes office on 10 December.", mutex=("P35B", "P35C", "P35D", "P35E"), avail="date > 2023.12.9",
  ai=aim(2, (25, rp(16))))
h("P35B", [["P33A", "P31B"]], "focus_ARG_our_own_path", [POL], [party(P_FPV, 0.11), pp(43)],
  "Massa y Unión por la Patria", "Massa and Union for the Homeland", "El ministro de Economía logra la remontada y el peronismo sigue en el gobierno.",
  "The economy minister pulls off a comeback and Peronism stays in government.", mutex=("P35A", "P35C", "P35D", "P35E"), avail="date > 2023.12.9",
  ai=aim(1, (0, BLK)))
h("P35C", [["P33A", "P31B"]], "focus_ARG_consolidating_power", [POL], [party(P_AR_PRO, 0.11), pp(43)],
  "Bullrich y Juntos por el Cambio", "Bullrich and Together for Change", "La ex ministra de Seguridad llega a la Casa Rosada con una agenda de orden y reformas.",
  "The former security minister reaches the Casa Rosada with an agenda of order and reforms.", mutex=("P35A", "P35B", "P35D", "P35E"), avail="date > 2023.12.9",
  ai=aim(1, (0, BLK)))
# Milei path
h("P36A", [["P35A"]], "Generic_Liberalism", [POL, ECO], [idea("mdr_arg_motosierra"), pp(37)],
  "El DNU 70/2023", "Decree 70/2023", "Un decreto de necesidad y urgencia deroga cientos de normas económicas en la primera semana.",
  "An emergency decree repeals hundreds of economic rules in the first week.", avail="date > 2023.12.19", ai=40)
h("P37A", [["P36A"]], "constitution", [POL], [idea("mdr_arg_ley_bases"), pp(29)],
  "La Ley Bases", "The Ley Bases", "El Senado aprueba en junio de 2024 una ley ómnibus achicada con el RIGI incluido.",
  "In June 2024 the Senate passes a slimmed-down omnibus law with the RIGI included.", avail="date > 2024.6.27", ai=35)
h("P38A", [["P36A"]], "focus_ARG_the_buenos_aires_conference", [POL], [stab(0.02), party(P_AR_PRO, 0.03), party(P_LLA, 0.03)],
  "El Pacto de Mayo", "The May Pact", "Diez principios firmados con gobernadores en Tucumán el 9 de julio de 2024.",
  "Ten principles signed with governors in Tucumán on 9 July 2024.", avail="date > 2024.7.9", ai=25)
h("P39A", [["P37A"]], "Election", [POL], [party(P_LLA, 0.11), pp(43)],
  "Las legislativas de 2025", "The 2025 Midterms", "En octubre La Libertad Avanza gana con el 41% y ocupa el centro del Congreso.",
  "In October La Libertad Avanza wins with 41% and takes the centre of Congress.", avail="date > 2025.10.26", ai=30)
h("P40A", [["P39A"]], "Generic_Arabia", [POL, ECO], [corr_down(), money(0.5)],
  "La reforma laboral y tributaria", "Labour and Tax Reform", "Una reforma de 2025-26 flexibiliza contratos y baja impuestos con apoyo de gobernadores.",
  "A 2025-26 reform loosens contracts and cuts taxes with the governors' backing.", avail="date > 2025.11.1", ai=30)
# Ahistorical: the junta in 2001 and the left alternative
h("P7M", [["P6"]], "militaryjunta_revolut", [POL], [pp(77), idea("mdr_arg_junta_salvacion"), party(P_UCR, -0.07)],
  "La Junta de Salvación Nacional", "The National Salvation Junta", "Las Fuerzas Armadas aprovechan el vacío de poder de diciembre de 2001 y toman la Casa Rosada.",
  "The armed forces exploit the power vacuum of December 2001 and take the Casa Rosada.", mutex=("P7",), avail="date > 2001.12.20",
  ai=aim(1, (0, BLK)))
h("P8M", [["P7M"]], "secret_police", [POL, INT], [civil("surveillance", 3), civil("assembly", 3)],
  "Estado de sitio permanente", "Permanent State of Siege", "Se prohíben las manifestaciones y se vigila a sindicatos y partidos.",
  "Demonstrations are banned and unions and parties are watched.", ai=aim(1, (0, BLK)))
h("P9M", [["P8M"]], "CIS_military_army", [POL, MIL], [ws(0.07), pp(37), civil("union", 3)],
  "Sindicatos intervenidos", "Unions Under Trusteeship", "La CGT y la CTA quedan bajo intervención del Ministerio de Trabajo.",
  "The CGT and CTA are placed under Labour Ministry trusteeship.", ai=aim(1, (0, BLK)))
h("P10M", [["P9M"]], "focus_generic_military_dictatorship", [POL], [media(4), idea("mdr_arg_junta_salvacion")],
  "Censura de prensa", "Press Censorship", "Los medios son avisados de lo que no se puede publicar.",
  "The media are told what may not be published.", ai=aim(1, (0, BLK)))
h("P11M", [["P10M"]], "Generic_Political_Killing", [POL], [stab(0.03), pp(43)],
  "Plan de normalización", "Normalisation Plan", "La Junta promete elecciones, pero fija el calendario.",
  "The Junta promises elections but fixes the calendar.", ai=aim(1, (0, BLK)))
h("P12M", [["P11M"]], "focus_generic_election", [POL], [stab(0.05), pp(29)],
  "El regreso a los cuarteles", "Return to the Barracks", "Los militares entregan el poder a un presidente civil elegido en una votación vigilada.",
  "The military hands power to a civilian president chosen in a watched vote.", ai=aim(1, (0, BLK)))
# Peronism internal and the radical memory
h("P41", [["P10"]], "Generic_Factionalism", [POL], [party(P_PJ, 0.05), pp(23)],
  "El PJ de Duhalde", "Duhalde's Justicialist Party", "El aparato bonaerense decide candidatos y gabinetes mientras dura la emergencia.",
  "The Buenos Aires machine picks candidates and cabinets while the emergency lasts.", ai=20)
h("P42", [["P1"]], "Generic_Religious_Unity", [POL], [party(P_UCR, 0.05), stab(0.02)],
  "El regreso del radicalismo a las provincias", "Radicalism Returns to the Provinces", "La UCR gobierna Mendoza, Chaco, Corrientes y Jujuy: la raíz del partido sigue viva.",
  "The UCR governs Mendoza, Chaco, Corrientes and Jujuy: the party's roots are alive.", ai=15)
h("P43", [["P42"]], "Generic_Political_Killing", [POL], [party(P_UCR, 0.03), stab(0.02)],
  "La muerte de Raúl Alfonsín", "The Death of Raúl Alfonsín", "El 31 de marzo de 2009 muere el presidente de la transición democrática.",
  "On 31 March 2009 the president of the democratic transition dies.", avail="date > 2009.3.31", ai=20)
h("P44", [["P42"]], "focus_ARG_strengthening_the_concordancia", [POL], [party(P_AR_PRO, 0.05), party(P_UCR, -0.03)],
  "La Convención de Gualeguaychú", "The Gualeguaychú Convention", "En marzo de 2015 la UCR decide ir con el PRO y la Coalición Cívica.",
  "In March 2015 the UCR decides to run with PRO and the Civic Coalition.", avail="date > 2015.3.14", ai=20)
h("P45", [["P42"]], "Generic_Army_Focus_Red02", [POL], [party(P_FRE, 0.07), pp(13)],
  "La Coalición Cívica de Carrió", "Carrió's Civic Coalition", "Una fuerza republicana y anticorrupción, segunda en 2007.",
  "A republican, anti-corruption force, second in 2007.", avail="date > 2007.10.1", ai=15)
h("P46", [["P16"]], "Generic_Factionalism", [POL, EXP], [party(P_FPV, 0.03), pp(23), flag("mdr_arg_la_campora")],
  "La Cámpora", "La Cámpora", "Jóvenes kirchneristas ocupan cargos clave en el Estado y en las empresas públicas.",
  "Young Kirchneristas take key posts in the state and public companies.", avail="date > 2009.1.1", ai=20)
h("P47", [["P25A"]], "Generic_Artillery_Barrel", [POL, COR], [corr_down(), stab(0.02)],
  "Los cuadernos de la corrupción", "The Corruption Notebooks", "En 2018 los cuadernos de un chofer abren una causa contra empresarios y funcionarios.",
  "In 2018 a driver's notebooks open a case against businessmen and officials.", avail="date > 2018.8.1", ai=20)
h("P48", [["P35A"]], "Generic_Attack_Helicopter", [POL], [corr_down(), pp(23)],
  "Superávit fiscal", "Fiscal Surplus", "El gobierno logra superávit primario y financiero ya en 2024.",
  "The government reaches primary and financial surplus as early as 2024.", avail="date > 2024.6.1", ai=30)
h("P49", [["P36A"]], "focus_ARG_balancing_act", [POL], [pp(19), party(P_LLA, 0.05)],
  "La alianza con el PRO", "The Alliance with PRO", "Macri vuelve a la presidencia de su partido y se acerca a Milei.",
  "Macri returns to his party's leadership and moves closer to Milei.", avail="date > 2024.3.1", ai=20)
h("P50", [["P48"]], "election3", [POL, EXP], [stab(0.03), pp(37)],
  "El apoyo de las provincias", "Provincial Support", "Los gobernadores negocian fondos y obras por votos en el Congreso.",
  "Governors trade votes in Congress for funds and public works.", ai=20)

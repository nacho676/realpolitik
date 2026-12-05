# Society branch (S): unions, piqueteros, social plans, rights laws, human rights trials, pensions, security, migration, health, education.
# Runs inside make_argentina.py.
idea_def("mdr_arg_cgt", "labour_unions", {"stability_factor": 0.02, "productivity_growth_modifier": -0.002},
         "Poder sindical de la CGT", "CGT Union Power", "La central obrera negocia salarios y paros con cada gobierno.", "The labour confederation bargains over wages and strikes with every government.")
idea_def("mdr_arg_piqueteros", "generic_civil_unrest", {"stability_factor": -0.025, "political_power_gain": -0.02},
         "Cortes de ruta piqueteros", "Piquetero Road Blockades", "Desocupados organizados cortan rutas y puentes para pedir planes sociales.", "Organised unemployed block roads and bridges to demand social plans.")
idea_def("mdr_arg_plan_jefes", "social_democracy", {"stability_factor": 0.025, "productivity_growth_modifier": -0.002},
         "Plan Jefes y Jefas de Hogar", "Heads of Household Plan", "Subsidio de 150 pesos a los desocupados con contraprestación.", "A 150-peso subsidy to the unemployed in exchange for work.")
idea_def("mdr_arg_auh", "family_supports", {"stability_factor": 0.02, "monthly_population": 0.03},
         "Asignación Universal por Hijo", "Universal Child Allowance", "Transferencia a las familias sin empleo formal, atada a vacunas y escuela.", "Transfers to families without formal jobs, tied to vaccination and school.")
idea_def("mdr_arg_ddhh", "generic_political_reform", {"stability_factor": 0.015, "political_power_gain": 0.03},
         "Política de derechos humanos", "Human Rights Policy", "Memoria, verdad y justicia como política de Estado.", "Memory, truth and justice as state policy.")
idea_def("mdr_arg_moratoria", "generic_economy_increase", {"stability_factor": 0.02, "tax_gain_multiplier_modifier": -0.02},
         "Moratoria previsional", "Pension Moratorium", "Millones de personas sin aportes completos acceden a la jubilación.", "Millions without full contributions gain access to a pension.")
idea_def("mdr_arg_inseguridad", "police_badge", {"stability_factor": -0.02, "political_power_gain": -0.02},
         "Ola de inseguridad", "Crime Wave", "Secuestros y robos instalan la mano dura en la agenda.", "Kidnappings and robberies put tough-on-crime policies on the agenda.")
idea_def("mdr_arg_narco_rosario", "drug_trade_afg", {"stability_factor": -0.03, "productivity_growth_modifier": -0.002},
         "Narcotráfico en Rosario", "Rosario Drug Violence", "Bandas disputan el puerto y los barrios con balaceras y amenazas.", "Gangs fight over the port and the neighbourhoods with shootings and threats.")
idea_def("mdr_arg_inmigracion", "generic_foreign_influence", {"monthly_population": 0.04, "productivity_growth_modifier": 0.002},
         "Inmigración latinoamericana", "Latin American Immigration", "Paraguayos, bolivianos y peruanos llegan a trabajar y a estudiar.", "Paraguayans, Bolivians and Peruvians arrive to work and study.")
idea_def("mdr_arg_salud_publica", "health_care", {"stability_factor": 0.02, "monthly_population": 0.02},
         "Hospitales y salud pública", "Public Hospitals and Health", "Una red gratuita que atiende a todo el que llega, argentino o extranjero.", "A free network that treats anyone who arrives, Argentine or foreign.")
idea_def("mdr_arg_universidad_gratuita", "generic_research", {"research_speed_factor": 0.03, "political_power_gain": -0.01},
         "Universidad pública y gratuita", "Free Public University", "Una tradición de la Reforma de 1918 que sostiene la ciencia y las carreras.", "A tradition of the 1918 Reform that sustains science and careers.")
idea_def("mdr_arg_conicet", "generic_research", {"research_speed_factor": 0.025, "political_power_gain": 0.01},
         "CONICET y la ciencia nacional", "CONICET and National Science", "Investigadores, institutos y premios Nobel formados con dinero público.", "Researchers, institutes and Nobel laureates trained with public money.")
idea_def("mdr_arg_motosierra_social", "generic_economic_decrease", {"stability_factor": -0.02, "tax_gain_multiplier_modifier": 0.03},
         "Recorte del gasto social", "Social Spending Cuts", "Se cierran ministerios y se congelan jubilaciones para llegar al déficit cero.", "Ministries close and pensions freeze to reach zero deficit.")
idea_def("mdr_arg_covid", "social_instability", {"stability_factor": -0.02, "productivity_growth_modifier": -0.004},
         "La cuarentena más larga", "The Longest Quarantine", "Meses de aislamiento obligatorio con escuelas y comercios cerrados.", "Months of mandatory lockdown with schools and shops shut.")
idea_def("mdr_arg_pobreza", "generic_economic_crisis_aus", {"stability_factor": -0.02, "political_power_gain": -0.015},
         "Pobreza estructural", "Structural Poverty", "Cuatro de cada diez argentinos viven bajo la línea de pobreza.", "Four out of ten Argentines live below the poverty line.")
idea_def("mdr_arg_ollas", "generic_civil_support", {"stability_factor": 0.012, "political_power_gain": 0.01},
         "Ollas populares y comedores", "Soup Kitchens", "Organizaciones barriales dan de comer a millones de personas.", "Neighbourhood groups feed millions of people.")

f("S1", [], 5, "Generic_Working_Class_Family", [STA], [idea("mdr_arg_cgt")],
  "Cuestión social", "The Social Question", "En 2000 el país tiene 15% de desempleo, una CGT dividida y la clase media empobrecida por la recesión.",
  "In 2000 the country has 15% unemployment, a divided CGT and a middle class impoverished by recession.", ai=40)
h("S2", [["S1"]], "christian_trade_unions", [STA, POL], [civil("union", 2), pp(11)],
  "Sindicalismo de masas", "Mass Unionism", "Los gremios del transporte y del Estado mantienen una enorme capacidad de paro.",
  "Transport and state unions retain an enormous capacity to strike.", ai=30)
h("S3", [["S2"]], "BRA_labor_laws", [STA, ECO], [idea("mdr_arg_cgt"), stab(0.015)],
  "Paritarias y convenios", "Collective Bargaining", "Se renuevan los convenios por rama bajo arbitraje del Ministerio de Trabajo.",
  "Sector agreements are renewed under Labour Ministry arbitration.", ai=25)
h("S4", [["S1"]], "Generic_Policeman", [STA, POL], [idea("mdr_arg_pobreza"), pp(11)],
  "Los nuevos pobres", "The New Poor", "Entre 2000 y 2002 la pobreza pasa de 36% a 58% de la población.",
  "Between 2000 and 2002 poverty goes from 36% to 58% of the population.", avail="date > 2001.6.1", ai=30)
h("S5", [["S4"]], "Basrah_protests", [STA, POL], [idea("mdr_arg_piqueteros"), civil("assembly", 1)],
  "Los piqueteros", "The Piqueteros", "Desde Cutral Co y Mosconi en 1996 los cortes de ruta se vuelven un método de lucha.",
  "Since Cutral Co and Mosconi in 1996, road blockades become a method of struggle.", avail="date > 2001.8.1", ai=30)
h("S6", [["S5"]], "Drug_Fueled", [STA, POL], [pp(17), stab(-0.02)],
  "Kosteki y Santillán", "Kosteki and Santillán", "En junio de 2002 la policía mata a dos piqueteros en el puente Pueyrredón y Duhalde adelanta las elecciones.",
  "In June 2002 police kill two piqueteros on Pueyrredón bridge and Duhalde brings elections forward.", avail="date > 2002.6.26", ai=25)
h("S7", [["S4"]], "Focus_Socialist_Worker", [STA, ECO], [idea("mdr_arg_plan_jefes"), money(-1.1)],
  "Plan Jefes y Jefas de Hogar", "Heads of Household Plan", "Duhalde crea en 2002 un subsidio para dos millones de familias.",
  "In 2002 Duhalde creates a subsidy for two million families.", avail="date > 2002.4.1", ai=aim(30, (0.6, rp(5))))
h("S8", [["S7"]], "Generic_Working_Women", [STA], [pp(11), stab(0.015)],
  "Cooperativas de trabajo", "Work Cooperatives", "Los planes se vuelcan en obra pública barrial con cooperativas, un modelo que dura veinte años.",
  "Plans are put into neighbourhood public works with cooperatives, a model that lasts twenty years.", avail="date > 2003.6.1", ai=25)
h("S9", [["S8"]], "BRA_bolsa_familia", [STA, ECO], [idea("mdr_arg_auh"), money(-1.2)],
  "Asignación Universal por Hijo", "Universal Child Allowance", "Cristina Kirchner la decreta en octubre de 2009 para 3,5 millones de chicos.",
  "Cristina Kirchner decrees it in October 2009 for 3.5 million children.", avail="date > 2009.10.29", ai=aim(30, (0.5, rp(6))))
h("S10", [["S9"]], "BRA_fome_zero_focus", [STA], [pp(17), stab(0.015)],
  "Plan Argentina contra el Hambre", "Argentina Against Hunger Plan", "Una tarjeta alimentaria complementa los comedores y las ollas populares.",
  "A food card complements the canteens and soup kitchens.", avail="date > 2020.1.1", ai=aim(25, (1.5, rp(13))))
h("S11", [["S5"]], "arm_police_troops", [STA], [idea("mdr_arg_ollas"), stab(0.015)],
  "Ollas populares y comedores", "Soup Kitchens", "Las organizaciones sociales gestionan comedores que sostienen a millones.",
  "Social organisations run canteens that sustain millions.", ai=25)
h("S12", [["S11"]], "Generic_Socialist_Propaganda", [STA, POL], [civil("ngo", 1), pp(11)],
  "Movimientos sociales organizados", "Organised Social Movements", "Organizaciones barriales, de desocupados y campesinas se federan y negocian con el Estado.",
  "Neighbourhood, unemployed and peasant organisations federate and negotiate with the state.", avail="date > 2008.1.1", ai=25)
h("S13", [["S12"]], "Focus_Socialist_Propaganda", [STA, POL], [pp(11), stab(-0.01)],
  "La economía popular", "The Popular Economy", "Los trabajadores informales logran un salario social complementario.",
  "Informal workers win a complementary social wage.", avail="date > 2019.6.1", ai=aim(20, (1.4, rp(13))))
h("S14", [["S1"]], "focus_ARG_universidad_de_buenos_aires", [INT, STA], [idea("mdr_arg_universidad_gratuita"), pp(11)],
  "La universidad pública", "The Public University", "La UBA, La Plata y Córdoba forman a la clase media desde 1918.",
  "UBA, La Plata and Córdoba have trained the middle class since 1918.", ai=30)
h("S15", [["S14"]], "CHI_school", [INT, STA], [idea("mdr_arg_conicet"), pp(11)],
  "CONICET y el Ministerio de Ciencia", "CONICET and the Science Ministry", "En 2007 se crea el Ministerio de Ciencia, Tecnología e Innovación.",
  "In 2007 the Ministry of Science, Technology and Innovation is created.", avail="date > 2007.12.10", ai=25)
h("S16", [["S15"]], "Generic_Digital_Agriculture", [INT, STA], [pp(11)],
  "Plan Conectar Igualdad", "Connect Equality Plan", "Tres millones de netbooks para alumnos del secundario desde 2010.",
  "Three million netbooks for secondary pupils from 2010.", avail="date > 2010.4.6", ai=aim(25, (1.4, rp(6))))
h("S17", [["S14"]], "Generic_Cult_of_Washington", [INT, STA], [stab(0.01), pp(11)],
  "Ley de Financiamiento Educativo", "Education Funding Law", "En 2005 se fija el 6% del PBI para educación.",
  "In 2005 education is set at 6% of GDP.", avail="date > 2005.12.21", ai=25)
h("S18", [["S1"]], "ARM_free_healthcare", [STA], [idea("mdr_arg_salud_publica"), pp(11)],
  "Salud pública y obras sociales", "Public Health and Social Insurance", "Hospitales públicos, obras sociales sindicales y prepagas conviven sin integrarse.",
  "Public hospitals, union social insurance and private plans coexist without integration.", ai=30)
h("S19", [["S18"]], "american_healthcare", [STA], [pp(11), stab(0.01)],
  "Remediar y los medicamentos genéricos", "Remediar and Generic Drugs", "La ley de genéricos de 2002 y el programa Remediar llevan remedios a los centros de salud.",
  "The 2002 generics law and the Remediar programme bring medicines to health centres.", avail="date > 2002.8.1", ai=25)
h("S20", [["S19"]], "NKO_healthcare", [STA], [pp(11), stab(0.01)],
  "Vacunación y salud materno-infantil", "Vaccination and Mother-Child Health", "El calendario nacional de vacunas se amplía de 7 a 20 vacunas.",
  "The national vaccine schedule grows from 7 to 20 vaccines.", avail="date > 2008.1.1", ai=20)
h("S21", [["S20"]], "London_Health_Academy", [STA, INT], [idea("mdr_arg_covid"), pp(-11)],
  "La pandemia y el aislamiento", "The Pandemic and Lockdown", "El 20 de marzo de 2020 se decreta el aislamiento social, preventivo y obligatorio.",
  "On 20 March 2020 mandatory preventive social isolation is decreed.", avail="date > 2020.3.20", ai=aim(30, (1.5, rp(13))))
h("S22", [["S21"]], "Generic_Transport_Helicopter", [STA, INT], [stab(0.02), pp(17)],
  "Plan de vacunación Sputnik y AstraZeneca", "Sputnik and AstraZeneca Vaccination Plan", "El país compra vacunas rusas y fabrica la de Oxford con México.",
  "The country buys Russian vaccines and produces Oxford's with Mexico.", avail="date > 2020.12.29", ai=aim(30, (1.5, rp(13))))
h("S23", [["S1"]], "ITA_Focus_Church", [INT, POL], [idea("mdr_arg_ddhh"), pp(11)],
  "El pasado reciente", "The Recent Past", "Las leyes de Punto Final y Obediencia Debida de 1986 y 1987 y los indultos de 1990 cierran las causas.",
  "The 1986 and 1987 Full Stop and Due Obedience laws and the 1990 pardons close the cases.", ai=30)
h("S24", [["S23"]], "Generic_Czech_Friend", [POL, INT], [idea("mdr_arg_ddhh"), pp(17), stab(0.01)],
  "Nulidad de las leyes de impunidad", "Annulment of the Impunity Laws", "En 2003 el Congreso anula Punto Final y Obediencia Debida y en 2005 la Corte las declara inconstitucionales.",
  "In 2003 Congress annuls Full Stop and Due Obedience and in 2005 the Court declares them unconstitutional.", avail="date > 2003.8.21", ai=aim(30, (1.7, rp(6))))
h("S25", [["S24"]], "Generic_Disguise", [POL, INT], [pp(17), stab(0.015)],
  "Juicios por delitos de lesa humanidad", "Crimes Against Humanity Trials", "Cientos de represores son condenados en los tribunales federales desde 2006.",
  "Hundreds of repressors are convicted in federal courts from 2006.", avail="date > 2006.9.1", ai=aim(25, (1.6, rp(6))))
h("S26", [["S25"]], "focus_ARG_the_clean_election", [POL, INT], [pp(11), stab(0.01)],
  "ESMA, museo de la memoria", "ESMA, Museum of Memory", "En 2004 Kirchner manda bajar los cuadros de Videla y Bignone y convierte la ESMA en espacio de memoria.",
  "In 2004 Kirchner has the portraits of Videla and Bignone taken down and turns the ESMA into a memorial site.", avail="date > 2004.3.24", ai=25)
h("S27", [["S25"]], "Generic_Anti_German_Propaganda", [POL], [pp(-11), stab(-0.01)],
  "Los 'dos demonios' y el debate abierto", "The 'Two Demons' and the Open Debate", "Una parte de la sociedad pide recordar también a las víctimas de la guerrilla.",
  "Part of society asks to remember the victims of the guerrillas too.", avail="date > 2017.5.10", ai=aim(20, (1.5, rp(16)), (1.3, rp(1))))
h("S28", [["S23"]], "Generic_Working_Women", [STA, POL], [pp(11), stab(0.01)],
  "Los 40 años de Abuelas y Madres", "Mothers and Grandmothers", "Las Madres y Abuelas de Plaza de Mayo recuperan más de cien nietos apropiados.",
  "The Mothers and Grandmothers of Plaza de Mayo recover over a hundred stolen grandchildren.", ai=25)
h("S29", [["S1"]], "GFX_defend_our_culture", [STA, POL], [civil("assembly", 1), pp(11)],
  "La agenda de derechos", "The Rights Agenda", "Desde 2005 el Congreso debate matrimonio, identidad y salud sexual.",
  "From 2005 Congress debates marriage, identity and sexual health.", avail="date > 2005.1.1", ai=25)
h("S30", [["S29"]], "Generic_Divine_Right", [POL, STA], [pp(17), stab(0.01)],
  "Matrimonio igualitario", "Equal Marriage", "En julio de 2010 la Argentina es el primer país de América Latina que lo aprueba.",
  "In July 2010 Argentina is the first Latin American country to approve it.", avail="date > 2010.7.15", ai=aim(30, (1.5, rp(6))))
h("S31", [["S30"]], "Generic_ENG_SAS", [POL, STA], [pp(11), stab(0.01)],
  "Ley de identidad de género", "Gender Identity Law", "En 2012 se reconoce la identidad autopercibida sin necesidad de juicio ni diagnóstico.",
  "In 2012 self-perceived identity is recognised without a trial or diagnosis.", avail="date > 2012.5.9", ai=aim(25, (1.5, rp(6))))
h("S32", [["S31"]], "Latin_Popular_Union", [POL, STA], [pp(17), stab(0.015)],
  "El aborto legal", "Legal Abortion", "En diciembre de 2020 el Senado aprueba la interrupción voluntaria del embarazo.",
  "In December 2020 the Senate approves voluntary termination of pregnancy.", mutex=("S32B",), avail="date > 2020.12.30", ai=aim(20, (1.8, rp(13))))
h("S32B", [["S31"]], "ITA_Focus_Church", [POL, STA], [pp(23), stab(0.01), idea("mdr_arg_cgt")],
  "Pañuelo celeste: la vida desde la concepción", "Sky-Blue Scarf: Life From Conception", "El movimiento provida frena la ley y se gana el apoyo de las iglesias.",
  "The pro-life movement stops the law and wins the churches' support.", mutex=("S32",), avail="date > 2018.8.9", ai=aim(15, (1.6, rp(16)), (1.4, rp(1))))
h("S33", [["S1"]], "agriculture2", [STA, ECO], [pp(11)] if False else [pp(11), stab(0.01)],
  "El sistema previsional", "The Pension System", "Desde 1994 conviven reparto y capitalización: las AFJP administran los ahorros de 9 millones de afiliados.",
  "Since 1994 pay-as-you-go and capitalisation coexist: the AFJPs manage the savings of 9 million members.", ai=30)
h("S34", [["S33"]], "Generic_Working_Women", [STA, ECO], [idea("mdr_arg_moratoria"), money(-1.1)],
  "Moratoria previsional", "Pension Moratorium", "Desde 2005 los planes de inclusión previsional suman 2,5 millones de jubilados.",
  "From 2005 pension inclusion plans add 2.5 million retirees.", avail="date > 2005.4.1", ai=aim(30, (1.5, rp(6))))
h("S35", [["S34"]], "focus_ARG_banco_central_de_la_republica_argentina", [STA, ECO], [money(1.3), retire(2)],
  "Estatización de las AFJP", "Nationalisation of the AFJPs", "En 2008 el Estado se queda con 30.000 millones de dólares de los fondos privados.",
  "In 2008 the state takes over 30 billion dollars of private funds.", avail="date > 2008.11.20", ai=aim(25, (1.5, rp(6))))
h("S36", [["S35"]], "Generic_Execute_Dissidents02", [STA, ECO], [pp(11), stab(0.01)],
  "Movilidad jubilatoria", "Pension Indexation", "Una fórmula semestral atada a los salarios y la recaudación ajusta los haberes desde 2009.",
  "A six-month formula tied to wages and revenue adjusts pensions from 2009.", avail="date > 2009.1.1", ai=aim(25, (1.4, rp(6))))
h("S37", [["S36"]], "Generic_Execution", [STA, ECO], [retire(3), money(0.9), stab(-0.02)],
  "La reforma previsional de 2017", "The 2017 Pension Reform", "Macri cambia la fórmula en diciembre de 2017 y los incidentes frente al Congreso son los peores en años.",
  "Macri changes the formula in December 2017 and the clashes outside Congress are the worst in years.", avail="date > 2017.12.18", ai=aim(25, (1.6, rp(2))))
h("S38", [["S1"]], "Generic_Female_African_Soldier", [STA, POL], [idea("mdr_arg_inseguridad"), pp(11)],
  "El problema de la seguridad", "The Security Problem", "Secuestros extorsivos y 'entraderas' ponen la inseguridad primera en las encuestas.",
  "Extortion kidnappings and home raids put insecurity first in polls.", ai=30)
h("S39", [["S38"]], "Dutch_Military_Police", [STA, POL], [civil("surveillance", 2), pp(17), stab(0.015)],
  "Las marchas de Blumberg", "The Blumberg Marches", "En abril de 2004 cien mil personas piden penas más duras tras el secuestro de Axel Blumberg.",
  "In April 2004 a hundred thousand people demand harsher penalties after the kidnapping of Axel Blumberg.", avail="date > 2004.4.1", ai=aim(25, (1.4, rp(1))))
h("S40", [["S39"]], "BRA_funds_to_rj_police", [STA, POL], [pp(11), stab(0.01)],
  "Policía Federal y gendarmería en los barrios", "Federal Police and Gendarmerie in the Barrios", "Se despliegan fuerzas federales en el conurbano y en Rosario.",
  "Federal forces are deployed in greater Buenos Aires and Rosario.", avail="date > 2011.12.1", ai=25)
h("S41", [["S40"]], "MEX_Destroy_the_carteles_unidos", [STA, POL], [idea("mdr_arg_narco_rosario"), pp(11)],
  "Rosario, la ciudad del narco", "Rosario, the Narco City", "Desde 2013 las bandas de Los Monos disputan el control del puerto y la ciudad.",
  "From 2013 the Los Monos gangs fight for the port and the city.", avail="date > 2013.5.1", ai=30)
h("S42", [["S41"]], "MEX_Erradicate_the_cartels", [STA, POL], [pp(17), civil("surveillance", 3), rmidea("mdr_arg_narco_rosario")],
  "Plan Bandera", "Plan Bandera", "En 2024 se despliegan fuerzas federales en Rosario y los homicidios caen a la mitad.",
  "In 2024 federal forces are deployed in Rosario and homicides fall by half.", avail="date > 2024.1.1", ai=aim(25, (1.6, rp(16))))
h("S43", [["S1"]], "anti_immigration1", [STA, POL], [idea("mdr_arg_inmigracion"), pp(11)],
  "La inmigración limítrofe", "Neighbouring Immigration", "Un millón y medio de paraguayos, bolivianos y peruanos viven en el país.",
  "A million and a half Paraguayans, Bolivians and Peruvians live in the country.", ai=25)
h("S44", [["S43"]], "CHI_passport", [STA, POL], [pp(11), stab(0.01)],
  "Ley de Migraciones de 2004", "2004 Migration Law", "Reconoce la migración como derecho humano y regulariza a 1,3 millones en el Patria Grande.",
  "Recognises migration as a human right and regularises 1.3 million under Patria Grande.", avail="date > 2004.1.21", ai=aim(25, (1.4, rp(6))))
h("S45", [["S44"]], "anti_immigration3", [STA, POL], [pp(11), stab(-0.01)],
  "El decreto migratorio de 2025", "The 2025 Migration Decree", "Milei endurece las expulsiones y limita el acceso gratuito a salud y universidad para extranjeros.",
  "Milei toughens deportations and limits free health and university access for foreigners.", avail="date > 2025.5.29", ai=aim(20, (1.7, rp(16))))
h("S46", [["S4"]], "Generic_Female_Spies", [STA, POL], [idea("mdr_arg_motosierra_social")] if False else [pp(11), stab(0.01)],
  "El Estado de bienestar bajo presión", "The Welfare State Under Pressure", "Con la pobreza sobre 40% el Estado sostiene planes, jubilaciones y subsidios con déficit crónico.",
  "With poverty above 40% the state sustains plans, pensions and subsidies with a chronic deficit.", avail="date > 2015.1.1", ai=20)
h("S47", [["S46"]], "Generic_Firebombing", [STA, ECO, POL], [idea("mdr_arg_motosierra_social"), money(1.2), media(2)] if False else [idea("mdr_arg_motosierra_social"), money(1.2)],
  "Ajuste del gasto social", "Social Spending Adjustment", "Desde diciembre de 2023 se congelan jubilaciones, planes y obra pública para lograr el superávit.",
  "From December 2023 pensions, plans and public works are frozen to reach a surplus.", avail="date > 2023.12.10", ai=aim(25, (1.8, rp(16))))
h("S48", [["S47"]], "Generic_Anti_German_Propaganda", [STA, POL], [pp(11), civil("assembly", 3)],
  "Protocolo antipiquetes", "Anti-Picket Protocol", "La ministra Bullrich prohíbe los cortes de calles y manda a la policía despejarlos.",
  "Minister Bullrich bans street blockades and orders police to clear them.", avail="date > 2023.12.14", ai=aim(20, (1.7, rp(16))))

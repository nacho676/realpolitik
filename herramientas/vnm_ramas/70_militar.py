# Armed forces branch: the People's Army, people's war, modernisation, air defence, cyber, defence industry, reserves.

idea_def("mdr_vnm_people_war", "generic_infrastructure", {"army_defence_factor": 0.05, "conscription_factor": 0.04},
         "Guerra del pueblo", "People's War", "Cada comuna sabe defenderse: milicias, túneles y reservas.", "Every commune knows how to defend itself: militias, tunnels and reserves.")
idea_def("mdr_vnm_army_reform", "BOT_professional_military", {"army_org_factor": 0.04, "experience_gain_army": 0.03},
         "Reducción y modernización del Ejército", "Army Downsizing and Modernisation", "Menos hombres, mejor equipados y formados.", "Fewer men, better equipped and trained.")
idea_def("mdr_vnm_professional_corps", "BOT_professional_military", {"army_org_factor": 0.05, "experience_gain_army": 0.04, "conscription_factor": -0.03},
         "Fuerza profesional", "Professional Force", "Menos reclutas y más soldados de carrera.", "Fewer conscripts and more career soldiers.")
idea_def("mdr_vnm_vpa_business", "generic_trade", {"tax_gain_multiplier_modifier": 0.02, "political_power_gain": 0.03},
         "Empresas del Ejército", "Army Business", "Viettel, Hoang Anh y fincas del Ejército dan ingresos al presupuesto militar.", "Viettel and army estates raise income for the military budget.")
idea_def("mdr_vnm_air_defence", "air_power_projection_spirit", {"army_defence_factor": 0.03, "army_org_factor": 0.02},
         "Defensa aérea", "Air Defence", "S-300 y sistemas antiaéreos en las ciudades principales.", "S-300s and anti-air systems around the main cities.")
idea_def("mdr_vnm_cyber_force", "blr_internet_cencorship_economic", {"research_speed_factor": 0.02, "army_org_factor": 0.02},
         "Fuerza 86 de ciberseguridad", "Force 86 Cyber Command", "Unidad militar de ciberdefensa y de control de la información.", "Military unit for cyber defence and information control.")
idea_def("mdr_vnm_missile_force", "air_power_projection_spirit", {"army_defence_factor": 0.03, "war_support_factor": 0.02},
         "Fuerza de misiles", "Missile Force", "Artillería de cohetes y misiles costeros propios.", "Own rocket artillery and coastal missiles.")
idea_def("mdr_vnm_air_force_upgrade", "Generic_Ship_Company", {"army_org_factor": 0.02, "experience_gain_army": 0.02},
         "Fuerza Aérea renovada", "Renewed Air Force", "Su-30MK2 y entrenamiento ruso.", "Su-30MK2s and Russian training.")
idea_def("mdr_vnm_defence_industry", "Israel_Military_Industries_ISR", {"productivity_growth_modifier": 0.002, "army_defence_factor": 0.02},
         "Industria de defensa", "Defence Industry", "Los grupos Z111, Z121 y Viettel fabrican armas ligeras y radares.", "Groups Z111, Z121 and Viettel make small arms and radars.")
idea_def("mdr_vnm_reserve_force", "ETH_army", {"conscription_factor": 0.04, "army_defence_factor": 0.02},
         "Reserva y milicias", "Reserve and Militias", "Cinco millones de reservistas y milicianos.", "Five million reservists and militiamen.")
idea_def("mdr_vnm_border_defence", "generic_infrastructure", {"army_defence_factor": 0.04, "army_speed_factor": -0.01},
         "Defensa de la frontera norte", "Northern Border Defence", "Fortificaciones y brigadas frente a China.", "Fortifications and brigades facing China.")
idea_def("mdr_vnm_expeditionary", "BOT_army_of_peacekeepers", {"experience_gain_army": 0.04, "political_power_gain": 0.02},
         "Fuerza de paz", "Peacekeeping Force", "Tropas pequeñas y entrenadas para misiones de la ONU.", "Small, trained troops for UN missions.")
idea_def("mdr_vnm_war_memory", "BRA_nationalism_rise", {"war_support_factor": 0.04, "army_defence_factor": 0.02},
         "Memoria de la resistencia", "Memory of the Resistance", "Cinco guerras en sesenta años dejaron una tradición militar.", "Five wars in sixty years left a military tradition.")

f("M1", [], 5, "CUB_armyreformsnine", [MIL], [idea("mdr_vnm_war_memory"), pp(17)],
  "La tradición de la resistencia", "The Resistance Tradition", "Francia, Estados Unidos, Camboya y China: el Ejército se forjó en cuatro guerras.", "France, the United States, Cambodia and China: the Army was forged in four wars.", ai=50)
f("M2", [["M1"]], 10, "army_russia_officer_shool", [MIL], [idea("mdr_vnm_army_reform"), exp(10)],
  "Libro blanco de 2004", "The 2004 White Paper", "El Ejército pasa de 500.000 a unos 450.000 soldados con mejor equipo.", "The Army goes from 500,000 to about 450,000 men with better equipment.", avail="date > 2004.1.1", ai=40)
f("M3", [["M1"]], 10, "Generic_Soldiers_Defense", [MIL], [idea("mdr_vnm_people_war"), man(9000)],
  "Defensa popular", "People's Defence", "La doctrina de guerra del pueblo: comunas como fortalezas.", "The people's war doctrine: communes as fortresses.", mutex=("M4",), ai=aim(35, (1.3, "has_government = communism")))
f("M4", [["M1"]], 10, "NATO_squad_doctrine", [MIL], [idea("mdr_vnm_professional_corps"), exp(15)],
  "Fuerza profesional", "Professional Force", "Menos conscriptos, más soldados de carrera.", "Fewer conscripts, more career soldiers.", mutex=("M3",), ai=aim(15, (1.5, "has_government = democratic")))
f("M5", [["M3"]], 10, "bundeswehr_reserve", [MIL], [idea("mdr_vnm_reserve_force"), man(12000)],
  "Reserva y milicias", "Reserve and Militias", "Cada comuna tiene su unidad de milicia.", "Every commune has its militia unit.", ai=30)
f("M6", [["M5"]], 10, "arm_sport", [MIL], [exp(15), tidea("mdr_vnm_people_war", 1095)],
  "Entrenamiento de combate en túneles", "Tunnel Combat Training", "La tradición de Cu Chi llevada a las escuelas.", "The Cu Chi tradition brought to the schools.", ai=20)
f("M7", [["M4"]], 10, "Generic_Infantry_Training", [MIL], [exp(20), man(-3000)],
  "Entrenamiento profesional", "Professional Training", "Escuelas de suboficiales como las del Ejército ruso.", "NCO schools like those of the Russian Army.", ai=25)
f("M8", [["M2"]], 10, "construct_factory", [MIL, IND], [idea("mdr_vnm_defence_industry"), build(HAN, "arms_factory")],
  "Industria de defensa", "Defence Industry", "Los grupos Z111 y Z121 producen fusiles, morteros y radares.", "Groups Z111 and Z121 produce rifles, mortars and radars.", ai=40)
f("M9", [["M8"]], 10, "SIA_missiles", [MIL, IND], [idea("mdr_vnm_missile_force"), exp(5)],
  "Misiles de fabricación propia", "Home-Made Missiles", "Cohetes de artillería y misiles antibuque bajo licencia.", "Artillery rockets and licensed anti-ship missiles.", avail="date > 2008.1.1", ai=30)
f("M10", [["M8"]], 10, "radar", [MIL, RES], [tidea("mdr_vnm_defence_industry", 1460), pp(11)],
  "Radares nacionales", "National Radars", "Viettel fabrica radares de vigilancia.", "Viettel makes surveillance radars.", avail="date > 2010.1.1", ai=25)
f("M11", [["M2"]], 10, "air_defense", [MIL, AIR], [idea("mdr_vnm_air_defence"), build(HAN, "air_base")],
  "Defensa aérea nacional", "National Air Defence", "S-300 y SA-2/SA-3 modernizados en torno a Hanói.", "S-300s and modernised SA-2/SA-3 around Hanoi.", ai=35)
f("M12", [["M11"]], 10, "Korean_Peoples_Airforce_Roundel", [MIL, AIR], [idea("mdr_vnm_air_force_upgrade"), exp(10)],
  "Su-30 para la Fuerza Aérea", "Su-30s for the Air Force", "Doce Su-30MK2 en 2004-2005 y más después.", "Twelve Su-30MK2s in 2004-2005 and more later.", avail="date > 2003.6.1", ai=35)
f("M13", [["M12"]], 10, "Generic_Transport_Aircraft", [MIL, AIR], [exp(10), tidea("mdr_vnm_air_defence", 1095)],
  "Aviación de patrulla", "Patrol Aviation", "Aviones de vigilancia marítima y de control.", "Maritime surveillance and control aircraft.", ai=25)
f("M14", [["M2"]], 10, "cyberspace_protection", [MIL, RES], [idea("mdr_vnm_cyber_force"), pp(11)],
  "Fuerza 86", "Force 86", "El mando de ciberespacio del Ejército, creado en 2017.", "The Army's cyberspace command, created in 2017.", avail="date > 2016.6.1", ai=35)
f("M15", [["M2"]], 10, "Mountain_Top_Mining", [MIL], [exp(10), idea("mdr_vnm_vpa_business")],
  "Empresas del Ejército", "Army Business", "Viettel, tierras y bancos del Ejército aportan al gasto militar.", "Viettel, estates and army banks add to military spending.", ai=25)
f("M16", [["M1"]], 10, "focus_ETH_peacekeeping_forces", [MIL, DIP], [idea("mdr_vnm_expeditionary"), exp(10)],
  "Centro de mantenimiento de paz", "Peacekeeping Centre", "Se forman cascos azules desde 2014.", "Blue helmets are trained from 2014.", avail="date > 2013.1.1", ai=25)
f("M17", [["M3", "M4"]], 10, "border_patrol_increase", [MIL], [idea("mdr_vnm_border_defence"), build(NOR, "infrastructure")],
  "Defensa de la frontera norte", "Northern Border Defence", "Carreteras militares y brigadas en Lang Son y Cao Bang.", "Military roads and brigades in Lang Son and Cao Bang.", ai=30)
f("M18", [["M17"]], 10, "coastal_fort", [MIL], [exp(10), pp(13)],
  "Puestos fortificados", "Fortified Posts", "Líneas de bunkers en los pasos de montaña.", "Bunker lines at mountain passes.", ai=20)
f("M19", [["M2"]], 10, "ARM_ssr_border_troops", [MIL, POL], [stab(0.03), pp(19)],
  "Comisarios políticos", "Political Commissars", "Los comisarios mantienen la lealtad al Partido.", "Commissars keep loyalty to the Party.", ai=25)
f("M20", [["M1"]], 10, "women_army", [MIL, STA], [man(5000), stab(0.01)],
  "Mujeres en el ejército", "Women in the Army", "Más oficiales y especialistas mujeres.", "More women officers and specialists.", avail="date > 2005.1.1", ai=15)
f("M21", [["M9", "M10"]], 10, "Imperial_Research", [MIL, RES], [tidea("mdr_vnm_missile_force", 1460), exp(10)],
  "Investigación militar", "Military Research", "Institutos propios para radares, drones y misiles.", "Own institutes for radars, drones and missiles.", ai=25)
f("M22", [["M14"]], 10, "Generic_Spy_Communist", [MIL, INT], [pp(17), exp(5)],
  "Inteligencia y contrainteligencia", "Intelligence and Counter-Intelligence", "Se refuerzan los servicios militares.", "The military services are strengthened.", ai=25)
f("M23", [["M12", "M7"]], 10, "air_defense", [MIL, AIR], [exp(15), pp(11)],
  "Doctrina aérea", "Air Doctrine", "Entrenamiento con pilotos rusos e indios.", "Training with Russian and Indian pilots.", ai=25)
f("M24", [["M16", "M20"]], 10, "Generic_Red_Cross", [MIL, DIP], [pp(11), opin("USA", "mdr_vnm_rel_15")],
  "Ayuda humanitaria del Ejército", "Army Humanitarian Aid", "Hospitales de campaña y ayuda tras desastres.", "Field hospitals and disaster aid.", ai=20)
f("M25", [["M5", "M7"]], 10, "focus_generic_diverse_army", [MIL], [man(15000), exp(10)],
  "Movilización de reservistas", "Reservist Mobilisation", "Planes de movilización probados en maniobras.", "Mobilisation plans tested in exercises.", ai=20)
f("M26", [["M21", "M23", "M25"]], 10, "focus_DEN_national_unity", [MIL, STA], [ws(0.05), stab(0.02)],
  "Fuerzas armadas del siglo XXI", "Armed Forces of the 21st Century", "El Ejército llega a 2030 renovado.", "The Army arrives at 2030 renewed.", avail="date > 2020.1.1", ai=25)

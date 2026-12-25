# Espiritus nacionales del inicio del 17 de agosto de 2020: que se quita, que se cambia y que se agrega respecto de la historia de 2000.
# No corre sola: la lee politica_2020_gen.py (after). Despues de editarla, python herramientas/make_scenario_2020.py
# Para ver el resultado por pais y los avisos: python herramientas/espiritus_2020_informe.py
#
# Una linea por cambio, dentro del bloque del pais (la etiqueta sola abre el bloque):
#   - viejo | motivo          se quita
#   viejo > nuevo | motivo    se cambia por la etapa de 2020
#   + nuevo | motivo          se agrega
#   ! efecto | motivo         linea de script tal cual (marcas, variables, modificadores dinamicos)
# "TODOS" se aplica a cualquier pais que lo tenga. El generador se detiene si una idea no existe o si el pais no la tiene.

TABLE = '''
TODOS
- asian_crisis | crisis de 1997
- asian_tigers_legacy | MD le pone fin a los 2000 dias
- child_soldiers | se vuelve a dar abajo a quien lo tiene en 2020
SOM
+ child_soldiers | informe de la ONU de 2020
YEM
+ child_soldiers | informe de la ONU de 2020
- hybrid_regime_western | Estado partido por la guerra
HOU
+ child_soldiers | informe de la ONU de 2020
SSU
+ child_soldiers | informe de la ONU de 2020
BRM
+ child_soldiers | informe de la ONU de 2020
- Western_Sanctions | levantadas en 2016; las de 2018 y 2019 son a personas
KAC
+ child_soldiers | informe de la ONU de 2020
KAR
+ child_soldiers | informe de la ONU de 2020
SHN
+ child_soldiers | informe de la ONU de 2020
WAA
+ child_soldiers | informe de la ONU de 2020
AIA
+ child_soldiers | Al-Shabaab, informe de la ONU de 2020
TAL
+ child_soldiers | informe de la ONU de 2020
- anti_taliban_guerrillas | en 2020 la guerrilla son ellos
ROJ
+ child_soldiers | plan de accion firmado con la ONU en 2019, en marcha

BOT
critical_level_of_aids > rising_level_of_aids | antirretrovirales para casi todos
LES
very_high_level_of_aids > high_level_of_aids | 21 % de los adultos, con tratamiento
SWA
very_high_level_of_aids > high_level_of_aids | 27 % de los adultos, con tratamiento
ZIM
very_high_level_of_aids > rising_level_of_aids | 12 % de los adultos, con tratamiento
NAM
rising_level_of_aids > low_level_of_aids | con tratamiento
ZAM
rising_level_of_aids > low_level_of_aids | con tratamiento
MLW
rising_level_of_aids > low_level_of_aids | con tratamiento
RWA
- hutu_tutsi_tensions | el Estado de Kagame prohibio las etnias en 2001
SIE
- blood_diamond_trade | Proceso de Kimberley, 2003
TUN
- hybrid_regime_western | democracia desde 2014

AFG
+ AFG_afghan_morning_taliban_by_night | el Ejercito de dia, los talibanes de noche
+ AFG_saarc_membership | miembro desde 2007
ALG
! set_country_flag = algerian_events_300_fired | las protestas del Hirak fueron en 2019
! set_country_flag = ALG_ghardaia_clashes_happened | choques de 2013
! set_country_flag = ALG_sonatrach_scandal_happened | escandalo de 2013
! set_country_flag = ALG_auto_scandal_happened | escandalo de 2017
! set_country_flag = ALG_hirak_happened | 2019
- ALG_recovering_from_the_civil_war | la reconciliacion es de 2005
ALG_kabylia_unrest > ALG_tamazight_official_language | lengua oficial desde 2016
ALG_destroyed_agriculture > ALG_destroyed_agriculture_two | planes agricolas de Buteflika
+ ALG_transitional_instability | el Hirak y la caida de Buteflika, 2019
ARM
- ARM_echoes_1999 | la muerte de Sargsian y Demirchian ya no divide
- ARM_russia_debt_wait | propiedades por deuda, 2002
- ARM_broken_economy | dos decadas de crecimiento
- ARM_gaz_energy_problems | Gazprom Armenia; mas de 90 % gasificado
- ARM_unistrim_idea_debuf | ArCa funciona desde 2001
ARM_high_emigration_5 > ARM_high_emigration_3 | bajo desde 2010
ARM_armenian_mafia_6 > ARM_armenian_mafia_4 | golpeada tras la revolucion de 2018
ARM_economy_shady_idea > ARM_economy_shady_idea2 | sistema fiscal mas estricto
ARM_outdated_airforce_idea > ARM_outdated_airforce_idea1 | Su-30 entregados en 2019
+ ARM_armenia_pashik_idea | gobierno de Pashinian desde 2018
+ ARM_pashinyan_anti_corrupt_idea | juicios a los gobiernos anteriores
AST
boat_arrivals_ast > boat_arrivals_ast_4 | Fronteras Soberanas, desde 2013
AZE
- AZE_lack_of_gas | exportador desde 2006
AZE_narcotraffic_idea > AZE_controlled_narcotraffic_idea | ruta tolerada por el poder
AZE_black_market > AZE_black_market_controlled | reforma de aduanas de 2017 a 2019
+ AZE_the_aliev_family | Mehriban Alieva, vicepresidenta desde 2017
BHR
al_jazeera_allowed > al_jazeera_banned | cerrada en 2017
UAE
al_jazeera_allowed > al_jazeera_banned | cerrada en 2017
EGY
al_jazeera_allowed > al_jazeera_banned | cerrada en 2013
EGY_broken_economy_idea > EGY_broken_economy_idea_2 | ajuste con el FMI, 2016 a 2019
EGY_outdated_army_idea > EGY_outdated_army_idea_2 | Rafale, Mistral y submarinos alemanes
EGY_military_anger1 > EGY_military_happy | gobierna un mariscal
SAU
al_jazeera_allowed > al_jazeera_banned | cerrada en 2017
SAU_aramco_01 > SAU_aramco_02 | salio a la bolsa en diciembre de 2019
SAU_water_crisis_02 > SAU_water_crisis_01 | desalinizacion y Compania Nacional del Agua
SAU_royal_ulema_alliance_neutral > SAU_royal_ulema_alliance_strained | sin policia religiosa desde 2016
SAU_forces_unmodernized > SAU_forces_reforming | Vision 2030
SAU_eco_labour_bad > SAU_eco_labour_good | ley laboral de 2005 y cupos de saudies
SAU_eco_capital_bad > SAU_eco_capital_good | en los indices MSCI desde 2019
SAU_eco_bureau_bad > SAU_eco_bureau_good | reformas de 2017 a 2019
SAU_eco_industry_bad > SAU_eco_industry_good | ciudades industriales y SABIC
+ SAU_crown_prince_mbs | heredero desde junio de 2017
+ SAU_vision_2030_progress | en marcha desde 2016
HOR
BLR
BLR_outdated_army > BLR_reforming_army1 | reforma lenta con Rusia
BLR_unstable_national_currency4 > BLR_unstable_national_currency | estable tras quitarle cuatro ceros en 2016
- BLR_cheln_trade | la union aduanera de 2010 lo termino
- BLR_old_railways | electrificacion y trenes nuevos con credito chino
+ BLR_batka_weak | la calle desde el 9 de agosto
BOS
! set_country_flag = BOS_mostar_without_government | sin elecciones desde 2008; MD las hace en diciembre de 2020
BOS_SFOR > BOS_EUFOR | relevo de diciembre de 2004
BOS_post_yugoslav_war_state > BOS_land_mines | queda el 2 % del pais minado
+ BOS_brain_drain_1 | la emigracion masiva
+ BOS_diaspora_remittances | 10 % del PIB
BRA
- BRA_idea_oncoming_debt_crisis | deuda con el FMI cancelada en 2005
- BRA_idea_crippled_currency_one | cambio flotante desde 1999, con reservas
- BRA_idea_well_balanced | equilibrio de partidos de Lula
+ BRA_idea_bolsonarismo | gobierna desde 2019
BUL
- BUL_unsatisf_rurk_minority | el partido turco es bisagra desde 2001
CAN
CAN_overburdened_economy > CAN_overburdened_economy2 | superavit de 1997 a 2008
CAN_native_policy_idea > CAN_native_policy_society_idea | Comision de la Verdad, 2015
CHI
! set_variable = { CHI_military_self_sufficiency = 77 } | motores y aviones propios casi todos
CHI_russian_arms_dependency > CHI_russian_arms_dependency_4 | el escalon que da MD con 77 %
! set_variable = { CHI_water_projects_completed = 9 } | trasvase sur-norte, 2013 y 2014
CHI_water_shortage > CHI_water_shortage_3 | el escalon que da MD con 9 obras
CHI_semiconductor_backwardness > CHI_semiconductor_backwardness_2 | SMIC hace 14 nm desde 2019
+ CHI_personal_rule_mandate | sin limite de mandatos desde 2018
! set_variable = { ETK_sinicization_var = 43 } | campos de Xinjiang
! set_variable = { TIB_sinicization_var = 57 } | tren y residencia controlada
! set_variable = { OMG_sinicization_var = 53 } | escuelas en mandarin
! set_variable = { HKG_sinicization_var = 34 } | ley de seguridad nacional, junio de 2020
! set_variable = { MAC_sinicization_var = 79 } | leal
! set_variable = { CHI_taiwan_recognition_count = 15 } | aliados de Taipei en 2020
! set_variable = { CHI_taiwan_strait_tension = 47 } | aviones sobre la linea media
! set_variable = { CHI_TAI_trust = 13 } | sin dialogo desde 2016
COM
- political_power_bonus | mejora del enfoque de 2000
CUB
CUB_cpc_idea1 > CUB_cpc_bad | recambio generacional
CZE
CZE_debt_problem_idea > CZE_debt_problem4_idea | 30 % del PIB en 2019
CZE_divided_society_idea > CZE_divided_society2_idea | sigue, mas leve
- CZE_2000_airforce_program_idea | los Gripen llegaron en 2005
DEN
DEN_last_bastions_of_corruption > DEN_last_bastions_of_corruption_2 | primera del indice de corrupcion
- DEN_in_need_of_banking_reforms_idea | rescates y reformas de 2008 a 2013
LPR
- DPR_bivaluta | solo rublos desde 2017
ENG
ENG_royal_airforce2 > ENG_royal_airforce3 | Typhoon y F-35
EST
EST_widespread_alcoholism > EST_taxed_alc_consumpt | impuestos de 2017
EST_population_decline > EST_pop_stagnation | crece por inmigracion desde 2015
- EST_crippling_unemployment | 5 % en 2019
+ EST_e_democracy | voto por internet desde 2005
ETH
ETH_looming_famine > ETH_idea_stabilized_food_supply | red de seguridad alimentaria desde 2005
GEO
- GEO_chechsns_pankis_idea | operacion de 2002 con ayuda de Estados Unidos
- GEO_police_chaos_idea | policia nueva en 2004
- GEO_gaz_energy_problems_idea | gas de Azerbaiyan desde 2007
- GEO_plague_problem_idea | asunto de 2000
+ GEO_diplomatic_president_zur | Zurabishvili, presidenta desde 2018
GRE
- GRE_homelessness_crisis_idea | plazo de un anio desde 2000
GRE_cold_war_giant_1 > GRE_cold_war_giant_2 | recortes de la crisis
GRE_aircraft_bad_1 > GRE_aircraft_bad_2 | F-16 Block 52+ y modernizacion a Viper
GRE_navy_bad_1 > GRE_navy_bad_2 | submarinos 214
+ GRE_austerity_2 | vigilancia reforzada hasta 2022
+ GRE_migration_cooperation_idea | acuerdo entre la UE y Turquia, 2016
+ GRE_chinese_investment | COSCO en El Pireo desde 2009
HAM
PAL_closing_gates_all_open > PAL_closing_gates_ports_closed | bloqueo desde 2007
HKG
- HKG_idea_railway_development_strategy_2000 | plan terminado
- entry_to_china | plazo de MD vencido
+ HKG_silenced_press | allanamiento del Apple Daily, 10 de agosto de 2020
HOL
- HOL_dutch_army_doctrine_change | la revision de MD es de 2000
HOL_nonselfsufficient_army1 > HOL_nonselfsufficient_army2 | F-35 y compras con Alemania
+ HOL_pro_gay_marriage | desde 2001
IND
! set_country_flag = DIS2 | cierra la serie de desastres inventados de MD (este mod tiene los suyos)
+ IND_finished_disaster | cierra la serie de desastres inventados de MD
- IND_beating_crisis | crisis de 1998 superada
- IND_ethnic_tension | Aceh, Molucas y Poso en paz
+ IND_kpk_e | desde 2002
! 622 = { if = { limit = { has_dynamic_modifier = { modifier = IND_Aceh_insurgency } } remove_dynamic_modifier = { modifier = IND_Aceh_insurgency } } } | paz de Helsinki, 2005
IRQ
- IRQ_recovering_from_the_gulf_war3 | otras guerras encima
IRQ_aftermath_of_war_2 > IRQ_aftermath_of_war_3 | ruinas de Mosul
IRQ_trade_relations_harmed_2 > IRQ_trade_relations_harmed_3 | comercia con casi todos
+ IRQ_parliamentary_idea | constitucion de 2005
+ IRQ_militia_reliance | Fuerzas de Movilizacion Popular
ISR
- security_belt | retirada de mayo de 2000
- legacy_of_yitzhak_rabin | Netanyahu gobierna desde 2009
- alice_miller_v_ministry_of_defence | mujeres piloto desde 2001
+ ISR_nation_state | ley de julio de 2018
+ ISR_war_between_wars_doctrine | ataques en Siria desde 2013
ITA
ITA_inefficient_administration_3 > ITA_inefficient_administration_2 | provincias recortadas en 2014
ITA_judicial_system_1 > ITA_judicial_system_2 | tribunales cerrados en 2012
ITA_tax_evasion_1 > ITA_tax_evasion_2 | factura electronica desde 2019
ITA_unsustainable_pension_system_2 > ITA_unsustainable_pension_system_3 | Cuota 100, 2019 a 2021
ITA_migrants_from_africa > ITA_migrants_from_africa_limited | decretos de Salvini, 2018 y 2019
ITA_tourist_destination_1 > ITA_tourist_destination_2 | 64 millones de visitantes en 2019
+ ITA_citizenship_income_spirit | desde marzo de 2019
! set_variable = { ITA_stability_factor_var = -0.43 } | compensa la estabilidad que MD regala en estas etapas
JAP
! set_country_flag = JAP_hope_party_flag | partido de 2017
! set_country_flag = JAP_constitutional_democratic_party_flag | partido de 2017
! set_country_flag = JAP_democratic_party_for_the_people_flag | partido de 2018
! set_country_flag = JAP_reiwa_shinsengumi_flag | partido de 2019
JAP_nuclear_power_program > JAP_nuclear_strict_examination | nueve reactores vueltos a encender desde Fukushima
JAP_entrenched_demand_shortfall_idea_1 > JAP_entrenched_demand_shortfall_idea_2 | Abenomics
JAP_zombie_companies_1 > JAP_zombie_companies_2 | limpieza de 2002 a 2005
JAP_karoshi_crisis_1 > JAP_karoshi_crisis_2 | tope de horas extra desde 2019
JAP_model_competition_1 > JAP_model_competition_2 | el escalon que da MD por fecha
! set_variable = { JAP_electronics_pressure = 2 } | para que MD no avise de nuevo
KAZ
CES_broken_economy_idea_1 > CES_broken_economy_idea_3 | petroleo de Kashagan y Tengiz
CES_outdated_army_idea > CES_outdated_army_idea_2 | compras a Rusia
KAZ_high_emigration_5 > KAZ_high_emigration_2 | saldo chico desde 2004
KAZ_narcotraffic_1 > KAZ_narcotraffic_2 | mas control de fronteras
+ CES_turkic_council | fundador en 2009
KYR
CES_broken_economy_idea_1 > CES_broken_economy_idea_2 | oro y remesas
CES_outdated_army_idea > CES_outdated_army_idea_1 | ayuda rusa por la base de Kant
KYR_high_emigration_5 > KYR_high_emigration_4 | un millon trabaja en Rusia
- generic_nationalist_boost_idea | plazo de 2000
+ CES_turkic_council | fundador en 2009
UZB
CES_broken_economy_idea_1 > CES_broken_economy_idea_2 | reformas de Mirziyoyev desde 2017
CES_outdated_army_idea > CES_outdated_army_idea_2 | el mayor ejercito de la region
CES_political_instability_idea > CES_political_instability_less_idea | sucesion sin quiebre en 2016
UZB_high_emigration_5 > UZB_high_emigration_4 | dos millones trabajan en Rusia
UZB_narcotraffic_1 > UZB_narcotraffic_2 | frontera afgana minada y vigilada
+ CES_turkic_council | desde 2019
KOR
KOR_joint_us_exercises > KOR_joint_us_exercises2 | Foal Eagle termino en 2019
KOR_conscientious_objectors > KOR_conscientious_objectors1 | servicio alternativo desde 2020
- KOR_national_assembly_deadlocked | plazo de 2000
+ KOR_national_assembly_liberal | 180 bancas en abril de 2020
KOR_politicized_spy_agency > KOR_politicized_spy_agency1 | juicios de 2017 y 2018
- KOR_northern_propaganda_broadcasts | parlantes apagados en abril de 2018
+ KOR_JAP_trade_war | desde julio de 2019
NKO
- NKO_simhwajo_sageon_legacy | purga de 1997 a 2000
- NKO_southern_propaganda_broadcasts | parlantes apagados en abril de 2018
KOS
- KOS_Land_Mines | casi despejado
KOS_Yugoslav_war_state > KOS_Yugoslav_war_state3 | veinte anios despues
+ KOS_kla_legacy2 | Fuerza de Seguridad desde 2009
LBA
LBA_great_man_made_river_phase2 > LBA_great_man_made_river_phase3 | fase de 2007
- international_sanctions | levantadas; queda el embargo de armas
! set_country_flag = LBA_fall_of_gaddafi | octubre de 2011
! set_country_flag = muammar_gaddafi_dead | muerto en Sirte
! set_country_flag = muhammad_muammar_gaddafi_exile | en Oman
! set_country_flag = saif_al_islam_gaddafi_exile | escondido en Zintan
! set_country_flag = al_saadi_gaddafi_exile | preso en Tripoli
! set_country_flag = mutassim_gaddafi_dead | muerto en 2011
! set_country_flag = hannibal_gaddafi_exile | preso en Libano
! set_country_flag = ayesha_gaddafi_exile | en Oman
! set_country_flag = saif_al_arab_gaddafi_dead | muerto en 2011
! set_country_flag = khamis_gaddafi_dead | muerto en 2011
! if = { limit = { has_dynamic_modifier = { modifier = libya_gaddafi_instability_dynamic_modifier } } remove_dynamic_modifier = { modifier = libya_gaddafi_instability_dynamic_modifier } } | la familia ya no gobierna
MNT
MNT_organised_crime > MNT_organised_crime_soften | clanes de Kotor, con juicios
MNT_legacy_of_90 > MNT_legacy_of | sin guerra desde 1999
MNT_dominance_balance > MNT_slight_mnt_dominance | independencia de 2006
MNT_military_dead > MNT_military_established | en la OTAN desde 2017
MNT_tourism_on_the_rise > MNT_tourism_on_the_pros | record de 2019
+ MNT_dominance_dps | en el poder hasta el 30 de agosto de 2020
NIG
+ NIG_amnesty_program_idea | delta del Niger, desde 2009
POL
POL_outdated_army_idea > POL_beginning_of_army_reorganisation_idea | ejercito profesional desde 2009
POL_soviet_era_air_idea > POL_change_of_air_doctrine_idea | F-16 desde 2006, F-35 firmados en 2020
RAJ
RAJ_iri_fake_ns > RAJ_iri_fake_ns2 | compras investigadas
RAJ_re_fake_militar > RAJ_re_fake_militar2 | jefe de Estado Mayor conjunto desde 2020
- RAJ_gujarat_trouble_idea | disturbios de 2002
- generic_western_boost_idea2 | plazo de 2000
+ RAJ_kashmir_unrest | autonomia anulada en agosto de 2019
ROM
- ROM_mineriad_legacy | marchas de los noventa
ROM_corruption_modifier > ROM_anti_corruption_fight | fiscalia DNA
SER
! set_variable = { SER_milosevic_strength = 100 } | cierra la mision de la revolucion de 2000, que a los 300 dias echaria al presidente
! set_country_flag = SER_zover | Milosevic cayo el 5 de octubre de 2000
! set_country_flag = SER_bulldozer_revolution | cayo por la calle
SER_nato_bombings_scars_idea > SER_nato_bombings_scars_idea_1 | reconstruido casi todo
SER_brain_drain_idea_1 > SER_brain_drain_idea_2 | sigue, mas leve
SER_avia > SER_avia1 | MiG-29 rusos, 2017
+ SER_cefta_idea | desde 2007
SIA
! set_global_flag = GLOBAL_preah_vihear_resolved | fallo de La Haya de 2013
! set_country_flag = SIA_two_thailands_done | camisas rojas y amarillas, 2008 a 2014
+ SIA_guided_democracy | constitucion de 2017
+ SIA_deep_south_insurgency_1 | desde 2004, muy baja en 2020
! set_country_flag = SIA_ds_active | la insurgencia sigue abierta
! set_variable = { SIA_insurgency_intensity = 17 } | la violencia mas baja desde 2004
! set_variable = { SIA_ds_grievance = 43 } | agravio de los malayos
! if = { limit = { has_dynamic_modifier = { modifier = SIA_crisis_modifier } } remove_dynamic_modifier = { modifier = SIA_crisis_modifier } } | crisis de 1997
SOV
! set_country_flag = SOV_mission_space_ended | cierra la mision del hangar del Buran, hundido en 2002
SOV_broken_economy_idea_1 > SOV_broken_economy_idea_3 | crecio hasta 2008; estancada desde 2013
SOV_outdated_army_idea_1 > SOV_outdated_army_idea_3 | reforma de Serdiukov, 2008
SOV_russian_airforce_idea_1 > SOV_russian_airforce_idea_4 | Siria y fuerzas aeroespaciales
SOV_the_plundered_russian_navy1 > SOV_the_plundered_russian_navy3 | fragatas y submarinos nuevos, sin portaaviones
- UKR_russian_gas_sov | Ucrania no compra gas ruso desde noviembre de 2015
SOV_idea_semi_presidential_republic > SOV_idea_presidential_republic | reforma de julio de 2020
+ SOV_idea_putinism | veinte anios
+ SOV_state_corporatism_idea | Rostec, Gazprom, Rosneft
+ SOV_private_media_nationalisation_idea2 | NTV en 2001, Gazprom-Media
SPR
! set_country_flag = SPR_prestige_oil_spill | noviembre de 2002
! set_country_flag = SPR_mirgrant_crisis_start | asaltos a Ceuta y Melilla de 2005
! set_country_flag = SPR_border_massacre | 2005
! set_country_flag = SPR_metropol_parsol_project_complete | Sevilla, 2011
- SPR_idea_the_eta_1 | disuelta en mayo de 2018
+ SPR_idea_unsettled_minorities | Cataluna despues de 2017
SYR
! set_country_flag = Syria_Hafez_dead | cierra la sucesion de Hafez al-Asad, junio de 2000
- idea_syrian_kurds_without_citizenships | decreto 49, abril de 2011
syria_agricultural_subsidies > syria_decreased_agricultural_subsidies | la guerra vacio la caja
! if = { limit = { has_dynamic_modifier = { modifier = occupation_of_lebanon_dynamic_modifier } } remove_dynamic_modifier = { modifier = occupation_of_lebanon_dynamic_modifier } } | retirada de abril de 2005
TAJ
! set_country_flag = TAJ_Crisis_hotline | cierra la guerra fria con Uzbekistan, relaciones normales desde 2018
TAJ_military_infancy > TAJ_military_infancy3 | ayuda rusa y china
- TAJ_woes_of_the_civilwar | paz de 1997; el partido islamico prohibido en 2015
TUR
- TUR_PKK_insurgency_ceasefire | la tregua se rompio en julio de 2015 (la etapa activa se cancela sola: en Millennium Dawn Turquia no tiene nucleos kurdos)
- TUR_guards_of_kemalism | purga despues del golpe de 2016
TUR_mafia_active > TUR_mafia_weakened | operaciones desde 2003
! set_variable = { TUR_mafia_influence = 33 } | a tono con el escalon
TUR_turkish_media_unctrolled > TUR_turkish_media_restricted | casi todos los medios en manos afines
liberal_society > moderately_liberal_society | dos decadas de gobierno conservador
! set_variable = { social_conservatism_society = 37 } | a tono con el escalon
+ TUR_no_prime_minister | sistema presidencial desde 2018
+ TUR_refugees_maintained | 3,6 millones de sirios
+ TUR_neo_ottomanism | Siria, Libia y el Mediterraneo
UKR
- UKR_yushenko_premier_idea | gobierno de 1999 a 2001
- UKR_russian_gas | no compra gas ruso desde noviembre de 2015
UKR_idea_government_in_need > UKR_idea_pro_ukraine_reform_3 | reformas desde 2014
UKR_land_reform_idea3 > UKR_land_reform_idea1 | mercado de tierras, ley de marzo de 2020
UKR_west_east_rivalry_balanced > UKR_west_strengthened | asociacion con la UE; la OTAN en la constitucion
+ UKR_civil_war | el Donbas, con tregua desde julio de 2020
+ UKR_nabu | desde 2015
+ UKR_idea_eu_member_associate3 | acuerdo en vigor desde 2017
+ UKR_oup | desde 2010
! set_variable = { UKR_mil_mod_army_attack_factor = -0.17 } | seis anios de guerra
! set_variable = { UKR_mil_mod_army_defence_factor = -0.07 } | seis anios de guerra
! set_variable = { UKR_mil_mod_experience_gain_army_factor = -0.13 } | seis anios de guerra
USA
! set_country_flag = USA_housing_problems_detected | la crisis de 2008 ya paso (sin esto quebraba Lehman en septiembre de 2020)
! set_country_flag = USA_american_recession_over | la recesion de 2008 termino
- USA_fifth_generation_fighter_woes_1 | F-22 y F-35 en servicio
+ USA_homeland_security | departamento de 2002
+ USA_guantanamo_bay | 40 presos
VEN
VEN_FARC_active > VEN_FARC_weak | disidencias y ELN en Apure
- VEN_plan_bolivar_1 | plan de 1999 a 2001
- budding_petrostate | produccion hundida
VIE
- VIE_VPA_Business_Ventures | orden de dejar los negocios, 2018
- mdr_vnm_five_year_plan | 2001 a 2005

FSA
! set_country_flag = FSA_capture_aleppo | cierra las misiones de 2012
! set_country_flag = FSA_capture_ar_raqqah | cierra las misiones de 2012
! set_country_flag = FSA_capture_damascus | cierra las misiones de 2012
! set_country_flag = FSA_capture_deir_ez_zur | cierra las misiones de 2012
! set_country_flag = FSA_capture_hama | cierra las misiones de 2012
! set_country_flag = FSA_capture_homs | cierra las misiones de 2012
! set_country_flag = FSA_capture_latakia | cierra las misiones de 2012
! set_country_flag = FSA_capture_tartus | cierra las misiones de 2012

ARG
- mdr_arg_alianza | gobierno de 1999 a 2001
- mdr_arg_convertibilidad | fin en enero de 2002
- mdr_arg_blindaje | diciembre de 2000
- mdr_arg_distension | enfriada desde 2003
+ mdr_arg_frente_de_todos | gobierna desde diciembre de 2019
+ mdr_arg_la_grieta | desde 2008
+ mdr_arg_cepo | desde septiembre de 2019
+ mdr_arg_vaca_muerta | desde 2013
+ mdr_arg_auh | desde 2009
+ mdr_arg_pandemia_larga | desde el 20 de marzo de 2020
MEX
- mdr_mex_cantarell | en caida desde 2005
- mdr_mex_oportunidades | cancelado en 2019
- mdr_mex_seguro_popular | reemplazado por el INSABI en enero de 2020
- mdr_mex_un_seat | el de 2002; el nuevo empieza en 2021
mdr_mex_nafta > mdr_mex_usmca | T-MEC, 1 de julio de 2020
+ mdr_mex_fourth_transformation | desde diciembre de 2018
+ mdr_mex_insabi | desde enero de 2020
+ mdr_mex_national_guard | desde junio de 2019
+ mdr_mex_pemex_debt | la petrolera mas endeudada
PAK
- mdr_pak_chief_executive | Musharraf renuncio en 2008
- mdr_pak_isolation_2000 | termino en 2001
- mdr_pak_f16_embargo | F-16 entregados desde 2005
- mdr_pak_devolution | plan de 2001
mdr_pak_imf_2000 > mdr_pak_imf_2019 | programa de julio de 2019
+ mdr_pak_naya_pakistan_gov | Imran Khan desde 2018
+ mdr_pak_fatf_grey | desde junio de 2018
+ mdr_pak_18th_amendment | desde 2010
+ mdr_pak_border_fence | desde 2017
+ mdr_pak_china_alignment | corredor desde 2015
PHI
! set_country_flag = PHI_edsa_dos_resolved | cierra la mision de EDSA Dos, enero de 2001
- mdr_phi_arroyo_gov | gobierno de 2001 a 2010
- mdr_phi_all_out_war | guerra de 2000
mdr_phi_afp_mod_1995 > mdr_phi_afp_mod_2012 | ley de 2012
+ mdr_phi_barmm | desde 2019
+ mdr_phi_duterte_pop | gobierna desde 2016
+ mdr_phi_drug_war | desde 2016
+ mdr_phi_abs_cbn_closed | julio de 2020
+ mdr_phi_anti_terror_act | julio de 2020
+ mdr_phi_covid_response | desde marzo de 2020
SAF
- mdr_saf_gear | plan de 1996 a 2005
- mdr_saf_trc | informe final de 2003
- mdr_saf_sandf_integration | terminada en 2002
- mdr_saf_nam_chair | 1998 a 2003
- mdr_saf_renaissance | lema de Mbeki
- mdr_saf_arms_deal | entregas terminadas; siguen los juicios
rising_level_of_aids > low_level_of_aids | 19 % de los adultos, con tratamiento; mdr_saf_aids_epidemic lo cubre
+ mdr_saf_arv_program | el mayor del mundo
+ mdr_saf_load_shedding | peor anio hasta entonces
+ mdr_saf_junk_rating | desde marzo de 2020
+ mdr_saf_new_dawn | Ramaphosa desde 2018
+ mdr_saf_covid_lockdown | desde el 26 de marzo de 2020
+ mdr_saf_brics | desde 2010
TAI
- mdr_twn_us_arms_2001 | paquete de 2001
+ mdr_twn_green_mandate | Tsai, reelegida en enero de 2020
+ mdr_twn_silicon_shield | TSMC
+ mdr_twn_new_southbound | desde 2016
+ mdr_twn_covid_model | sin contagios locales desde abril
+ mdr_twn_hotline_cut | desde junio de 2016
+ mdr_twn_volunteer_force | desde 2018
'''

# Ideas que pueden faltar segun quien arranque o segun reglas: no se exige que el simulador las encuentre.
MAYBE = set('''ARM_high_emigration_3 MNT_organised_crime_soften MNT_dominance_dps RAJ_kashmir_unrest SAU_royal_ulema_alliance_strained GRE_austerity_2'''.split())   # Millennium Dawn los cambia solo en las primeras semanas (visto el 24 de diciembre de 2026)
# Etapas que una recompensa todavia no tomada volveria a poner encima de la de 2020. Una vez por semana se queda solo la mejor (la ultima).
# Se arma sola: cada cadena sale de los cambios de TABLE; aca van las etapas intermedias que TABLE no nombra.
CHAINS = {}

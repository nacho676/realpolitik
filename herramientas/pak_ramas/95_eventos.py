# Events of the Pakistan tree. event(num, picture, es title, en title, es desc, en desc, options)
event(1, "GFX_politics_protest", "La crisis de los jueces", "The Judges' Crisis",
      "El presidente de la Corte Suprema, Iftikhar Chaudhry, fue suspendido por Musharraf. Miles de abogados de traje negro marchan por todo el país. ¿Cómo responde el gobierno?",
      "Chief Justice Iftikhar Chaudhry has been suspended by Musharraf. Thousands of black-suited lawyers march across the country. How does the government respond?",
      [dict(es="Mantener la suspensión.", en="Keep the suspension.", eff=["add_political_power = 19", "add_stability = -0.05", "add_timed_idea = { idea = mdr_pak_judges_crisis days = 240 }"], ai=4),
       dict(es="Dejar que la Corte lo reponga.", en="Let the Court reinstate him.", eff=["add_political_power = -23", "add_stability = 0.03"], ai=6)])
event(2, "GFX_generic_soldiers", "Tres de noviembre", "The Third of November",
      "Con la Corte a punto de fallar contra su reelección, Musharraf puede declarar el estado de emergencia, o aceptar el fallo y convocar a elecciones.",
      "With the Court about to rule against his re-election, Musharraf can declare a state of emergency, or accept the ruling and call elections.",
      [dict(es="Declarar el estado de emergencia.", en="Declare a state of emergency.", eff=["add_political_power = 37", "add_stability = -0.05", "add_timed_idea = { idea = mdr_pak_emergency_2007 days = 150 }"], ai=7),
       dict(es="Aceptar el fallo y convocar elecciones.", en="Accept the ruling and call elections.", eff=["add_political_power = -11", "add_stability = 0.02"], ai=3)])
event(3, "GFX_generic_labor_crowd", "Rawalpindi, 27 de diciembre", "Rawalpindi, 27 December",
      "Benazir Bhutto murió en un atentado al terminar un acto electoral. Las ciudades de Sindh arden y el PPP queda en manos de su viudo y su hijo de 19 años.",
      "Benazir Bhutto was killed in an attack as she left an election rally. Sindh's cities burn and the PPP passes to her widower and her 19-year-old son.",
      [dict(es="Pakistán llora.", en="Pakistan mourns.", eff=["add_stability = -0.07", "set_temp_variable = { party_index = 3 }\n\t\tset_temp_variable = { party_popularity_increase = 0.09 }\n\t\tset_temp_variable = { temp_outlook_increase = 0.09 }\n\t\tchange_relative_party_popularity = yes"], ai=1)])
event(5, "GFX_generic_soldiers", "Parakram: un millón de soldados", "Parakram: a Million Soldiers",
      "Después del ataque al Parlamento indio del 13 de diciembre, India despliega un millón de soldados y Pakistán responde. Washington presiona para que Musharraf prohíba a los grupos armados.",
      "After the 13 December attack on India's Parliament, India deploys a million soldiers and Pakistan answers. Washington presses Musharraf to ban the armed groups.",
      [dict(es="Mantener las tropas y negociar.", en="Keep the troops and bargain.", eff=["add_war_support = 0.03", "add_stability = -0.02", "add_political_power = 11"], ai=3),
       dict(es="Prohibir a los grupos y bajar la tensión.", en="Ban the groups and lower the tension.", eff=["add_political_power = -11", "add_stability = 0.02", "set_country_flag = mdr_pak_groups_banned", "if = { limit = { country_exists = RAJ } RAJ = { add_opinion_modifier = { target = ROOT modifier = mdr_pak_rel_15 } } }"], ai=9),
       dict(es="Subir la apuesta.", en="Raise the stakes.", eff=["add_war_support = 0.07", "add_threat = 5", "add_stability = -0.05"], ai=(1, ["factor = 0 mdr_ai_hist_war_blocked = yes"]))])
event(6, "GFX_CAN_terror_in_capital", "Bombay: la investigación", "Mumbai: the Investigation",
      "India acusa a Lashkar-e-Taiba y a ciudadanos pakistaníes del ataque de Bombay. El mundo espera que Islamabad coopere.",
      "India blames Lashkar-e-Taiba and Pakistani nationals for the Mumbai attack. The world expects Islamabad to cooperate.",
      [dict(es="Cooperar y procesar a los acusados.", en="Cooperate and prosecute the accused.", eff=["add_political_power = -11", "add_stability = -0.02", "set_country_flag = mdr_pak_mumbai_trial", "if = { limit = { country_exists = RAJ } RAJ = { add_opinion_modifier = { target = ROOT modifier = mdr_pak_rel_15 } } }"], ai=6),
       dict(es="Negar toda responsabilidad.", en="Deny all responsibility.", eff=["add_war_support = 0.03", "add_political_power = 7", "if = { limit = { country_exists = RAJ } RAJ = { add_opinion_modifier = { target = ROOT modifier = mdr_pak_rel_neg_15 } } }"], ai=4)])
event(4, "GFX_generic_islamic_rally", "La Mezquita Roja", "The Red Mosque",
      "Los clérigos de Lal Masjid, con cientos de estudiantes armados, exigen la ley islámica en Islamabad y secuestran a policías y a mujeres. El ejército espera la orden.",
      "The clerics of Lal Masjid, with hundreds of armed students, demand Islamic law in Islamabad and kidnap police and women. The army waits for the order.",
      [dict(es="Asaltar la mezquita.", en="Storm the mosque.", eff=["add_political_power = 11", "add_stability = -0.04", "add_war_support = 0.03", "add_timed_idea = { idea = mdr_pak_ttp_insurgency days = 720 }"], ai=8),
       dict(es="Negociar con los clérigos.", en="Negotiate with the clerics.", eff=["add_political_power = -11", "add_stability = -0.02", "set_temp_variable = { party_index = 12 }\n\t\tset_temp_variable = { party_popularity_increase = 0.04 }\n\t\tset_temp_variable = { temp_outlook_increase = 0.04 }\n\t\tchange_relative_party_popularity = yes"], ai=2)])
event(8, "GFX_event_news_binladen", "Operación en Abbottabad", "The Abbottabad Raid",
      "Helicópteros estadounidenses entraron sin aviso y mataron a Bin Laden a un kilómetro de la academia militar de Kakul. El mundo pregunta qué sabía el ISI.",
      "American helicopters flew in without warning and killed bin Laden a kilometre from the Kakul military academy. The world asks what the ISI knew.",
      [dict(es="Protestar por la violación de soberanía.", en="Protest the violation of sovereignty.", eff=["add_war_support = 0.05", "add_political_power = 11", "if = { limit = { country_exists = USA } USA = { add_opinion_modifier = { target = ROOT modifier = mdr_pak_rel_neg_25 } } }"], ai=6),
       dict(es="Callar y subrayar la cooperación.", en="Stay quiet and stress cooperation.", eff=["add_stability = -0.03", "if = { limit = { country_exists = USA } USA = { add_opinion_modifier = { target = ROOT modifier = mdr_pak_rel_15 } } }"], ai=3)])
event(9, "GFX_generic_labor_crowd", "Peshawar: la escuela del ejército", "Peshawar: the Army School",
      "Siete atacantes del TTP mataron a 149 personas, 132 de ellas alumnos. Todo el país está en duelo y los partidos piden un plan común.",
      "Seven TTP attackers killed 149 people, 132 of them pupils. The whole country mourns and the parties call for a joint plan.",
      [dict(es="Levantar la moratoria de la pena de muerte y crear tribunales militares.", en="Lift the death-penalty moratorium and create military courts.", eff=["add_stability = 0.04", "add_war_support = 0.05", "set_country_flag = mdr_pak_nap_adopted", "add_political_power = 17"], ai=8),
       dict(es="Mantener las garantías y actuar con la justicia civil.", en="Keep the safeguards and act through civilian justice.", eff=["add_stability = 0.02", "add_political_power = -7"], ai=2)])
event(10, "GFX_AfghanNewsEventRefugeesBack", "Kabul cae", "Kabul Falls",
      "Los talibanes controlan Afganistán otra vez. En Islamabad unos celebran una victoria de veinte años; otros temen que el TTP se vuelva más fuerte.",
      "The Taliban control Afghanistan again. In Islamabad some celebrate a twenty-year victory; others fear the TTP will grow stronger.",
      [dict(es="Tender la mano al nuevo gobierno.", en="Reach out to the new government.", eff=["add_political_power = 17", "if = { limit = { country_exists = AFG } AFG = { add_opinion_modifier = { target = ROOT modifier = mdr_pak_rel_25 } } }", "add_stability = -0.01"], ai=6),
       dict(es="Esperar con los vecinos.", en="Wait with the neighbours.", eff=["add_stability = 0.01"], ai=4),
       dict(es="Cerrar la frontera y reforzarla.", en="Close and reinforce the border.", eff=["add_war_support = 0.03", "add_political_power = -7", "if = { limit = { country_exists = AFG } AFG = { add_opinion_modifier = { target = ROOT modifier = mdr_pak_rel_neg_15 } } }"], ai=2)])

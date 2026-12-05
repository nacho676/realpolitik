# Region branch: Cambodia and Laos (the CLV triangle), Viettel abroad, border treaties, and an ahistorical Indochina path
# (influence, claims, federation) that the AI cannot take before 2030.
CBD_S = (511, 512, 513, 514)
LAO_S = (515, 516, 517)

idea_def("mdr_vnm_clv_triangle", "ASEAN_partner", {"political_power_gain": 0.03, "stability_factor": 0.01},
         "Triángulo de Desarrollo CLV", "CLV Development Triangle", "Camboya, Laos y Vietnam coordinan caminos, comercio y turismo en la frontera.", "Cambodia, Laos and Vietnam coordinate roads, trade and tourism along the border.")
idea_def("mdr_vnm_viettel_abroad", "digitalize_idea", {"tax_gain_multiplier_modifier": 0.03, "research_speed_factor": 0.02},
         "Viettel en el exterior", "Viettel Abroad", "La telefónica del Ejército opera en Laos, Camboya, Perú y África.", "The Army's telecom operates in Laos, Cambodia, Peru and Africa.")
idea_def("mdr_vnm_lao_special", "nko_russian_friendship_idea", {"army_defence_factor": 0.02, "political_power_gain": 0.03},
         "Relación especial con Laos", "Special Relationship with Laos", "El tratado de 1977 y décadas de asesores unen los dos partidos.", "The 1977 treaty and decades of advisers bind the two parties.")
idea_def("mdr_vnm_lao_hydro", "electric_grid", {"productivity_growth_modifier": 0.003, "tax_gain_multiplier_modifier": 0.01},
         "Hidroeléctricas en Laos", "Hydropower in Laos", "Empresas vietnamitas construyen presas y compran la electricidad.", "Vietnamese companies build dams and buy the electricity.")
idea_def("mdr_vnm_hun_sen_ties", "ASEAN_partner", {"political_power_gain": 0.03, "stability_factor": 0.01},
         "Amistad con Hun Sen", "Friendship with Hun Sen", "El gobierno camboyano debe su origen a Hanói.", "The Cambodian government owes its origin to Hanoi.")
idea_def("mdr_vnm_khmer_krom", "farmers", {"stability_factor": 0.01},
         "Los jemeres del delta", "Khmers of the Delta", "Un millón de jemeres vive en el delta del Mekong y pide más escuelas propias.", "A million Khmers live in the Mekong Delta and ask for schools of their own.")
idea_def("mdr_vnm_border_trade", "generic_trade", {"tax_gain_multiplier_modifier": 0.02},
         "Comercio fronterizo", "Border Trade", "Puertos secos y mercados a lo largo de 2.000 km de frontera.", "Dry ports and markets along 2,000 km of border.")
idea_def("mdr_vnm_indochina_dream", "gateway_to_asia", {"war_support_factor": 0.05, "political_power_gain": 0.03, "stability_factor": -0.02},
         "El sueño de Indochina", "The Indochina Dream", "Una federación bajo el liderazgo de Hanói, como en los años cuarenta.", "A federation under Hanoi's leadership, as in the 1940s.")
idea_def("mdr_vnm_indochina_federation", "india_communism", {"political_power_gain": 0.06, "war_support_factor": 0.05, "stability_factor": 0.02},
         "Federación de Indochina", "Indochina Federation", "Vietnam, Laos y Camboya bajo un mismo Estado.", "Vietnam, Laos and Cambodia under one state.")

f("R1", [], 5, "Indochina_rele", [DIP], [idea("mdr_vnm_clv_triangle"), pp(17)],
  "Triángulo de Desarrollo CLV", "CLV Development Triangle", "En 2004 los tres países coordinan el desarrollo de sus provincias fronterizas.", "In 2004 the three countries coordinate development in their border provinces.", ai=40)
f("R2", [["R1"]], 10, "align_to_laos", [DIP], [idea("mdr_vnm_lao_special"), opin("LAO", "mdr_vnm_rel_25")],
  "Relación especial con Laos", "Special Relationship with Laos", "El tratado de amistad de 1977 sigue vigente: los dos partidos se asesoran.", "The 1977 friendship treaty stays in force: the two parties advise each other.", ai=45)
f("R3", [["R1"]], 10, "align_to_vietnam", [DIP], [idea("mdr_vnm_hun_sen_ties"), opin("CBD", "mdr_vnm_rel_25")],
  "Amistad con Camboya", "Friendship with Cambodia", "Hun Sen fue colocado por Vietnam en 1979 y sigue siendo aliado.", "Hun Sen was placed by Vietnam in 1979 and remains an ally.", ai=45)
f("R4", [["R2"]], 10, "Hydro_sheep", [ECO], [idea("mdr_vnm_lao_hydro"), build(HIG, "infrastructure")],
  "Presas en Laos", "Dams in Laos", "Vietnam compra la electricidad y financia las presas.", "Vietnam buys the electricity and finances the dams.", ai=30)
f("R5", [["R2"]], 10, "Generic_Railroads", [ECO], [build(CEN, "infrastructure"), opin("LAO", "mdr_vnm_rel_15")],
  "Carreteras a Laos", "Roads to Laos", "Corredores que dan a Laos salida al mar por Vung Ang y Da Nang.", "Corridors that give Laos a sea outlet through Vung Ang and Da Nang.", ai=25)
f("R6", [["R2", "R3"]], 10, "border_patrol_increase", [DIP, ECO], [idea("mdr_vnm_border_trade"), pp(11)],
  "Comercio fronterizo", "Border Trade", "Puertos secos y mercados en Lao Bao, Moc Bai y Bo Y.", "Dry ports and markets at Lao Bao, Moc Bai and Bo Y.", ai=30)
f("R7", [["R3"]], 10, "focus_generic_conference", [DIP, MIL], [pp(19), stab(0.02)],
  "Fronteras con Camboya", "Borders with Cambodia", "Los tratados de 1985, 2005 y 2019 completan la frontera de 1.140 km.", "The treaties of 1985, 2005 and 2019 complete the 1,140 km border.", avail="date > 2005.10.1", ai=30)
f("R8", [["R3"]], 10, "Dutch_Agriculture2", [STA, DIP], [idea("mdr_vnm_khmer_krom"), stab(0.02)],
  "Jemeres del delta", "Khmers of the Delta", "Escuelas y pagodas para la minoría jemer de Soc Trang y Tra Vinh.", "Schools and pagodas for the Khmer minority of Soc Trang and Tra Vinh.", ai=20)
f("R9", [["R1"]], 10, "computer", [ECO, RES], [idea("mdr_vnm_viettel_abroad"), money(0.07)],
  "Viettel en Laos y Camboya", "Viettel in Laos and Cambodia", "Unitel y Metfone dan servicio a millones de abonados.", "Unitel and Metfone serve millions of subscribers.", avail="date > 2006.1.1", ai=35)
f("R10", [["R9"]], 10, "asian_investmentnew", [ECO, DIP], [money(0.11), opin("LAO", "mdr_vnm_rel_15"), opin("CBD", "mdr_vnm_rel_15")],
  "Bancos y caucho en el extranjero", "Banks and Rubber Abroad", "Empresas como Hoang Anh Gia Lai invierten en caucho y azúcar.", "Companies like Hoang Anh Gia Lai invest in rubber and sugar.", avail="date > 2008.1.1", ai=25)
f("R11", [["R7"]], 10, "bombers", [MIL], [exp(10), opin("CBD", "mdr_vnm_rel_15")],
  "Cooperación de defensa con Camboya", "Defence Cooperation with Cambodia", "Ejercicios y desminado conjunto.", "Joint exercises and demining.", ai=25)
f("R12", [["R2"]], 10, "Lao_Peoples_Army_1", [MIL], [exp(10), opin("LAO", "mdr_vnm_rel_15")],
  "Entrenar al ejército lao", "Training the Lao Army", "Instructores vietnamitas en las escuelas militares de Vientiane.", "Vietnamese instructors in the military schools of Vientiane.", ai=25)
f("R13", [["R10", "R6"]], 10, "Wheat_Industry", [DIP, ECO], [growth(), pp(19)],
  "El corazón de Indochina", "The Heart of Indochina", "La región es un mercado de 100 millones de personas.", "The region is a market of 100 million people.", ai=25)

# ahistorical path: Indochina federation (human only; AI blocked before 2030)
BLK = lambda b: aim(b, (0, "mdr_ai_hist_war_blocked = yes"))
f("R14", [["R13"]], 10, "CHI_pro_china_nko", [DIP, POL], [idea("mdr_vnm_indochina_dream"), party(P_HARD, 0.03)],
  "Soñar con Indochina", "Dreaming of Indochina", "Los viejos cuadros hablan de la Federación Indochina de Ho Chi Minh.", "The old cadres speak of Ho Chi Minh's Indochinese Federation.", ai=BLK(1))
f("R15", [["R14"]], 10, "Influence_South_Asia", [DIP], [opin("LAO", "mdr_vnm_rel_50"), opin("CBD", "mdr_vnm_rel_50"), pp(-23)],
  "Cargos y consejeros en Vientiane y Phnom Penh", "Advisers in Vientiane and Phnom Penh", "Consejeros vietnamitas en cada ministerio.", "Vietnamese advisers in every ministry.", ai=BLK(1))
f("R16", [["R15"]], 10, "blr_territorial_claims", [DIP], [claim(515), claim(516), claim(517), wargoal(516)],
  "Reclamar Laos", "Claim Laos", "Unir los tres estados laosianos bajo Vietnam.", "Unite the three Lao states under Vietnam.", mutex=("R17",), ai=BLK(1))
f("R17", [["R15"]], 10, "Claim_Budjak", [DIP], [claim(511), claim(512), claim(513), claim(514), wargoal(512)],
  "Reclamar Camboya", "Claim Cambodia", "Unir los cuatro estados camboyanos bajo Vietnam.", "Unite the four Cambodian states under Vietnam.", mutex=("R16",), ai=BLK(1))
f("R18", [["R16", "R17"]], 10, "focus_AFG_integrate_tajik_and_uzbek_republics", [POL], [fx("mdr_vnm_integrate_now")],
  "Integrar los estados indochinos", "Integrate the Indochinese States", "Los estados indochinos que controlemos se vuelven núcleo propio.", "The Indochinese states we control become our own cores.", ai=BLK(1))
f("R19", [["R18"]], 10, "Generic_Redraw_Borders", [POL], [idea("mdr_vnm_indochina_federation"), stab(0.03)],
  "Federación de Indochina", "The Indochina Federation", "Los tres pueblos, un solo Estado.", "Three peoples, one state.", ai=BLK(1))

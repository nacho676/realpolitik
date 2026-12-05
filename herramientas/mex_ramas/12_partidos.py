# Party forks: what if the PRI had held in 2000, if López Obrador had taken office in 2006, or the 2012 vote had gone to the PAN or the left.
# Real MD party slots for MEX: 1 PAN, 2 PRI, 3 PRD, 5 MORENA. All alternative paths use ahist(): the AI cannot take them before 2030.
# Runs inside make_mexico.py.

idea_def("mdr_mex_pri_continuity", "army_corruption", {"political_power_gain": 0.05, "stability_factor": 0.02, "corruption_cost_factor": 0.04},
         "Continuidad del PRI", "PRI Continuity", "Labastida gana en 2000 y el partido de 71 años sigue en Los Pinos.", "Labastida wins in 2000 and the 71-year party stays at Los Pinos.")
idea_def("mdr_mex_cardenas_front", "democracy", {"stability_factor": 0.02, "political_power_gain": 0.04, "tax_gain_multiplier_modifier": -0.01},
         "Frente Cardenista", "Cardenista Front", "Cuauhtémoc Cárdenas llega a la presidencia con una coalición de izquierda.", "Cuauhtémoc Cárdenas reaches the presidency with a left coalition.")
idea_def("mdr_mex_amlo_2006", "revolutionary_army", {"political_power_gain": 0.08, "stability_factor": 0.02, "tax_gain_multiplier_modifier": -0.02},
         "Gobierno de López Obrador (2006)", "López Obrador Government (2006)", "El jefe de gobierno que ganó la capital toma posesión seis años antes de lo que ocurrió.", "The mayor who won the capital takes office twelve years before it happened.")
idea_def("mdr_mex_pan_third", "democracy", {"stability_factor": 0.02, "tax_gain_multiplier_modifier": 0.02, "political_power_gain": 0.02},
         "Tercer sexenio panista", "Third PAN Term", "Josefina Vázquez Mota gana en 2012 y el PAN suma 18 años seguidos.", "Josefina Vázquez Mota wins in 2012 and the PAN reaches 18 straight years.")
idea_def("mdr_mex_amlo_2012", "revolutionary_army", {"political_power_gain": 0.07, "stability_factor": 0.02, "tax_gain_multiplier_modifier": -0.02},
         "Gobierno de López Obrador (2012)", "López Obrador Government (2012)", "Seis años antes de la fecha real, la izquierda gobierna con Morena naciendo desde el poder.", "Six years ahead of the real date, the left governs with Morena born from power.")

# ---- 2000: if the PRI had held ----
f("P2B", [["P1"]], 10, "MEX_Condemn_the_PRI", [POL], [party(P_PRI, 0.07), party(P_PAN, -0.04), idea("mdr_mex_pri_continuity")],
  "Labastida gana en 2000", "Labastida Wins in 2000", "Francisco Labastida, el candidato del PRI, gana con una ventaja de unos 3 puntos y el partido sigue en Los Pinos.",
  "Francisco Labastida, the PRI candidate, wins by about 3 points and the party stays at Los Pinos.", mutex=("P2", "P2C"), avail="date > 2000.6.1", ai=ahist(2))
f("P2B1", [["P2B"]], 10, "Generic_Corporatism", [POL, STA], [pp(31), stab(0.02)],
  "Priismo renovado", "Renewed Priísmo", "Las bases del PRI reconocen que perdieron las elecciones internas de 1999 y aceptan una apertura.",
  "The PRI base admits it lost the 1999 primaries and accepts an opening.", ai=ahist(2))
f("P2B2", [["P2B1"]], 10, "judiciary_reform", [POL, COR], [corr_down(), pp(19)],
  "Pacto con la oposición", "Pact With the Opposition", "Un acuerdo con PAN y PRD para reformar el IFE antes de las elecciones intermedias de 2003.",
  "A deal with PAN and PRD to reform the IFE before the 2003 midterms.", ai=ahist(2))

# ---- 2000: if the left had won ----
f("P2C", [["P1"]], 10, "MEX_Defy_the_constitution", [POL], [party(P_PRD, 0.09), party(P_PRI, -0.05), idea("mdr_mex_cardenas_front")],
  "Cárdenas gana en 2000", "Cárdenas Wins in 2000", "El voto útil de la izquierda llega a Cuauhtémoc Cárdenas, que ya había ganado la capital en 1997.",
  "The left's tactical vote reaches Cuauhtémoc Cárdenas, who had won the capital in 1997.", mutex=("P2", "P2B"), avail="date > 2000.6.1", ai=ahist(2))
f("P2C1", [["P2C"]], 10, "MEX_Economic_reform", [POL, ECO], [pp(31), money(-0.1)],
  "Revisar el TLCAN", "Review NAFTA", "Renegociar el capítulo agrícola y los plazos del maíz y el frijol.",
  "Renegotiate the agriculture chapter and the corn and bean deadlines.", ai=ahist(2))
f("P2C2", [["P2C1"]], 10, "MEX_Rewrite_the_constitution", [POL, STA], [pp(19), party(P_PRD, 0.04)],
  "Reforma social en la Constitución", "Social Reform in the Constitution", "Pensión universal para adultos mayores, a la manera del programa del Distrito Federal desde 2001.",
  "Universal old-age pension, in the style of the Federal District programme from 2001.", ai=ahist(2))

# ---- 2006: López Obrador wins ----
f("P9B", [["P8"]], 15, "MEX_La_cuarta_transformacion", [POL], [party(P_PRD, 0.1), party(P_PAN, -0.06), idea("mdr_mex_amlo_2006")],
  "López Obrador gana por 0,56%", "López Obrador Wins by 0.56%", "El mismo margen estrecho de la historia real, pero con el resultado al revés: la izquierda asume el 1 de diciembre de 2006.",
  "The same narrow margin as in real history, but reversed: the left takes office on 1 December 2006.", mutex=("P9",), avail="date > 2006.7.2", ai=ahist(2))
f("P9B1", [["P9B"]], 10, "MEX_Political_corruption", [POL, COR], [corr_down(), pp(25)],
  "Austeridad desde el primer día", "Austerity From Day One", "Sueldos de funcionarios a la baja, venta del avión presidencial y recortes de viáticos.",
  "Lower official salaries, sale of the presidential plane and cut travel expenses.", ai=ahist(2))
f("P9B2", [["P9B1"]], 10, "MEX_Begin_major_state_reforms", [POL, ECO], [idea("mdr_mex_commune"), growth()],
  "Pensión universal y becas", "Universal Pension and Scholarships", "Se amplía a todo el país el programa del Distrito Federal de pensión a adultos mayores.",
  "The Federal District's old-age pension programme goes nationwide.", ai=ahist(2))

# ---- 2012: PAN again, or the left again ----
f("P15B", [["P9"]], 10, "focus_generic_election", [POL], [party(P_PAN, 0.08), party(P_PRI, -0.06), idea("mdr_mex_pan_third")],
  "Vázquez Mota gana en 2012", "Vázquez Mota Wins in 2012", "La primera presidenta de México gana por una ventaja chica y el PAN suma tres sexenios.",
  "Mexico's first woman president wins by a small margin and the PAN adds a third term.", mutex=("P15", "P15C"), avail="date > 2012.7.1", ai=ahist(2))
f("P15B1", [["P15B"]], 10, "judiciary_reform", [POL, INT], [pp(25), stab(0.02)],
  "Reforma de seguridad con apoyo del PRI", "Security Reform With PRI Support", "Mando único policial y fiscalía autónoma con un Congreso dividido.",
  "Single police command and an autonomous prosecutor with a divided Congress.", ai=ahist(2))
f("P15B2", [["P15B1"]], 10, "MEX_Economic_reform", [POL, ECO], [growth(), pp(19)],
  "Reforma energética del PAN", "The PAN Energy Reform", "Contratos de riesgo en aguas profundas y gas de lutitas, sin el aparato de Pacto por México.",
  "Risk contracts in deep water and shale gas, without the Pact for Mexico machinery.", ai=ahist(2))
f("P15C", [["P9"]], 10, "MEX_Defy_the_constitution", [POL], [party(P_PRD, 0.06), party(P_MOR, 0.05), party(P_PRI, -0.06), idea("mdr_mex_amlo_2012")],
  "López Obrador gana en 2012", "López Obrador Wins in 2012", "Con el Movimiento Regeneración Nacional ya en marcha, la izquierda gana seis años antes de la fecha real.",
  "With the National Regeneration Movement already under way, the left wins six years ahead of the real date.", mutex=("P15", "P15B"), avail="date > 2012.7.1", ai=ahist(2))
f("P15C1", [["P15C"]], 10, "MEX_Political_corruption", [POL, COR], [corr_down(), pp(25)],
  "Combate al huachicol y a la corrupción", "Fight Fuel Theft and Corruption", "Se cierran ductos, se castiga el robo y se revisan contratos de obra pública.",
  "Pipelines are shut, theft is punished and public-works contracts are reviewed.", ai=ahist(2))
f("P15C2", [["P15C1"]], 10, "MEX_Begin_major_state_reforms", [POL, ECO], [idea("mdr_mex_commune"), pp(19)],
  "Programas sociales en 2013", "Social Programmes in 2013", "Pensión para adultos mayores, becas y apoyo a jóvenes llegan cinco años antes.",
  "Pensions for the elderly, scholarships and youth support arrive five years earlier.", ai=ahist(2))

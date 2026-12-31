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
         "Mandato azul", "Kuomintang Mandate", "El Kuomintang controla la presidencia y 81 de 113 escaños.", "The Kuomintang holds the presidency and 81 of 113 seats.")
idea_def("mdr_twn_green_mandate", "democratic_drift_bonus", {"political_power_gain": 0.07, "stability_factor": 0.03},
         "Mandato verde", "DPP Mandate", "El DPP gobierna con mayoría propia por primera vez.", "The DPP governs with a majority of its own for the first time.")
idea_def("mdr_twn_sunflower", "generic_political_pressure", {"stability_factor": -0.03, "political_power_gain": -0.03},
         "Movimiento Girasol", "Sunflower Movement", "Estudiantes ocupan el Yuan Legislativo contra el acuerdo de servicios con China.", "Students occupy the Legislative Yuan against the services pact with China.")
idea_def("mdr_twn_digital_democracy", "digitalize_idea", {"stability_factor": 0.02, "research_speed_factor": 0.03, "political_power_gain": 0.03},
         "Democracia digital", "Digital Democracy", "vTaiwan, g0v y un ministro hacker: la participación pasa por la red.", "vTaiwan, g0v and a hacker minister: participation goes through the net.")
idea_def("mdr_twn_hung_parliament", "generic_political_pressure", {"political_power_gain": -0.07, "stability_factor": -0.02},
         "Parlamento dividido", "Hung Parliament", "Un presidente de un partido y un legislativo opositor: todo se negocia.", "A president of one party and an opposition legislature: everything is negotiated.")
idea_def("mdr_twn_parliamentary", "democracy", {"political_power_gain": 0.05, "stability_factor": 0.04, "political_power_factor": -0.04},
         "Sistema parlamentario", "Parliamentary System", "El primer ministro responde ante la legislatura y no ante el presidente.", "The premier answers to the legislature, not to the president.")
idea_def("mdr_twn_strong_presidency", "cubanconstitutionidea", {"political_power_gain": 0.08, "stability_factor": -0.02},
         "Presidencia fuerte", "Strong Presidency", "El presidente nombra al premier sin consultar a la legislatura.", "The president names the premier without consulting the legislature.")
idea_def("mdr_twn_agency_against_corruption", "freedom", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "Agencia contra la corrupción", "Agency Against Corruption", "Una agencia propia para investigar a funcionarios (2011).", "An agency of its own to investigate officials (2011).")
idea_def("mdr_twn_referendum_age", "democracy", {"stability_factor": 0.02, "political_power_gain": 0.04},
         "Era de los referendos", "Age of Referendums", "Los umbrales bajan y cualquier tema puede ir a las urnas.", "Thresholds drop and any topic can go to the ballot.")

# ---- trunk: the Chen years ----
# P1 moved to events/mdr_taiwan_events.txt
f("P2", [], 10, "TAI_kmt", [POL], [idea("mdr_twn_unity_cabinet"), party(P_KMT, 0.03)],
  "El gabinete de unidad nacional", "The National Unity Cabinet",
  "Chen nombra primer ministro a Tang Fei, un general del Kuomintang, para gobernar sin mayoría.",
  "Chen names Tang Fei, a Kuomintang general, as premier to govern without a majority.", ai=30)
f("P3", [], 10, "CHI_TAI_focus", [POL, DIP], [flag("mdr_twn_five_noes"), pp(17), pop("CHI", 15)],
  "Los Cinco Noes", "The Five Noes",
  "En su discurso de asunción (20 de mayo de 2000): ni declarar la independencia, ni cambiar el nombre, ni consultar sobre unificación.",
  "In the inaugural speech (20 May 2000): no declaring independence, no changing the name, no referendum on unification.", ai=35)
# P4 moved to events/mdr_taiwan_events.txt
f("P5", [['P2']], 10, "TAI_np", [POL], [party(P_TSU, 0.07), party(P_KMT, -0.03)],
  "La Unión por la Solidaridad de Taiwán", "The Taiwan Solidarity Union",
  "Los seguidores de Lee Teng-hui fundan su partido en 2001 y empujan al DPP hacia la independencia.",
  "Lee Teng-hui's followers found their own party in 2001 and push the DPP towards independence.", ai=18)
f("P6", [['P2']], 10, "Generic_Factionalism", [POL], [party(P_KMT, 0.05), party(P_PFP, 0.03), stab(0.02)],
  "La alianza azul", "The Pan-Blue Alliance",
  "El Kuomintang y el Partido Primero el Pueblo presentan un solo equipo (Lien–Soong) para 2004.",
  "The Kuomintang and the People First Party field a single ticket (Lien–Soong) for 2004.", avail="date > 2003.1.1")
f("P7", [["P5"]], 10, "focus_generic_election", [POL], [idea("mdr_twn_referendum_age"), flag("mdr_twn_referendum_act")],
  "La ley de referendos", "The Referendum Act",
  "En noviembre de 2003 se aprueba una ley que permite consultas populares, con umbrales altos.",
  "In November 2003 a law allows popular referendums, with high thresholds.", avail="date > 2003.10.1")
# P8 moved to events/mdr_taiwan_events.txt
f("P9", [['P7'], ['P6']], 10, "BRA_electoral_reforms", [POL], [idea("mdr_twn_single_member"), party(P_KMT, 0.03), party(P_DPP, 0.03)],
  "La reforma constitucional de 2005", "The 2005 Constitutional Amendment",
  "La Asamblea Nacional se disuelve, el legislativo se reduce a la mitad y se elige por distritos uninominales.",
  "The National Assembly dissolves, the legislature is halved and elected by single-member districts.", avail="date > 2005.5.1", ai=25)
# P10 moved to events/mdr_taiwan_events.txt
# P11 moved to events/mdr_taiwan_events.txt
# P12 moved to events/mdr_taiwan_events.txt
# ---- Ma years ----
# P13 moved to events/mdr_taiwan_events.txt
f("P14", [['P9']], 10, "Generic_Major_City", [POL, INT], [build(KHH, "infrastructure"), build(TNN, "infrastructure"), pp(19)],
  "Cinco municipios especiales", "Five Special Municipalities",
  "En diciembre de 2010 Kaohsiung absorbe a su condado y Taichung y Tainan se fusionan con los suyos.",
  "In December 2010 Kaohsiung absorbs its county while Taichung and Tainan merge with theirs.", avail="date > 2010.12.1", ai=20)
f("P15", [['P9']], 10, "TAI_forces", [STA], [stab(0.05), pp(19)],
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
# P18 moved to events/mdr_taiwan_events.txt
# P19 moved to events/mdr_taiwan_events.txt
# P20 moved to events/mdr_taiwan_events.txt
# P21 moved to events/mdr_taiwan_events.txt
# ---- Tsai years ----
# P22 moved to events/mdr_taiwan_events.txt
f("P23", [['P16', 'X15']], 10, "Generic_Ripping_Papers", [POL, EXP], [party(P_KMT, -0.05), money(0.11)],
  "Ley de activos partidarios", "Party Assets Act",
  "En 2016 se crea un comité que recupera para el Estado los bienes que el Kuomintang adquirió durante la ley marcial.",
  "In 2016 a committee takes back for the state the assets the Kuomintang acquired under martial law.", avail="date > 2016.7.1", ai=18)
f("P24", [['P16', 'X15']], 10, "focus_generic_court", [POL, COR], [corr_down(), stab(0.03)],
  "Conferencia nacional de reforma judicial", "National Judicial Reform Conference",
  "En 2017, jueces, fiscales y abogados acuerdan juicios con jurado popular y mayor transparencia.",
  "In 2017, judges, prosecutors and lawyers agree on lay participation and more transparency.", avail="date > 2017.6.1", ai=15)
# P25 moved to events/mdr_taiwan_events.txt
f("P26", [['P23'], ['P24']], 10, "free_internet", [POL], [party(P_PFP, 0.05), tidea("mdr_twn_digital_democracy", 3650)],
  "Partido Popular de Taiwán", "Taiwan People's Party",
  "Ko Wen-je funda en 2019 una tercera fuerza que busca votantes jóvenes y urbanos.",
  "In 2019 Ko Wen-je founds a third force that courts young, urban voters.", avail="date > 2019.8.1", ai=18)
# P27 moved to events/mdr_taiwan_events.txt
# P28 moved to events/mdr_taiwan_events.txt
# P29 moved to events/mdr_taiwan_events.txt
# P30 moved to events/mdr_taiwan_events.txt
# P31 moved to events/mdr_taiwan_events.txt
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
  "Premier a dedo", "A Premier Chosen by the President",
  "El presidente elige sin consultar y gobierna a través de su gabinete.",
  "The president chooses without consulting and rules through the cabinet.")
f("P35", [["P34A", "P34B"]], 10, "focus_generic_court", [POL, INT], [stab(0.03), corr_down()],
  "Tribunal Constitucional con dientes", "Strengthen the Constitutional Court",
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


# Government branches: election events set ruling_party; only the governing party route opens.
TW_ELECTIONS = [
    ("P100", "mdr_twn_evt_2000", 2),
    ("P101", "mdr_twn_evt_2004", 2),
    ("P102", "mdr_twn_evt_2008", 1),
    ("P103", "mdr_twn_evt_2012", 1),
    ("P104", "mdr_twn_evt_2016", 2),
    ("P105", "mdr_twn_evt_2020", 2),
    ("P106", "mdr_twn_evt_2024", 2),
]
TW_DPP_ROOTS = []
TW_KMT_ROOTS = []
for _base, _flag, _winner in TW_ELECTIONS:
    _a, _b = _base + "A", _base + "B"
    _a_idx, _b_idx = _winner, (1 if _winner == 2 else 2)
    _a_party = party(P_DPP, 0.03) if _a_idx == 2 else party(P_KMT, 0.03)
    _b_party = party(P_DPP, 0.03) if _b_idx == 2 else party(P_KMT, 0.03)
    _a_avail = f"AND = {{ has_country_flag = {_flag} check_variable = {{ ruling_party = {_a_idx} }} }}"
    _b_avail = f"AND = {{ has_country_flag = {_flag} check_variable = {{ ruling_party = {_b_idx} }} }}"
    _a_ai = aim(26, (1.4, GREEN if _a_idx == 2 else BLUE)) if _a_idx == _winner else aim(2, (0, "mdr_ai_hist_war_blocked = yes"))
    _b_ai = aim(26, (1.4, GREEN if _b_idx == 2 else BLUE)) if _b_idx == _winner else aim(2, (0, "mdr_ai_hist_war_blocked = yes"))
    f(_a, [], 5, "Election_graphics", [POL], [_a_party, pp(23)],
      "Gobierno del DPP" if _a_idx == 2 else "Gobierno del Kuomintang",
      "DPP Government" if _a_idx == 2 else "Kuomintang Government",
      "El partido gobernante fija prioridades propias y rinde cuentas ante el Yuan Legislativo.",
      "The governing party sets its own priorities and answers to the Legislative Yuan.",
      mutex=(_b,), avail=_a_avail, ai=_a_ai)
    f(_b, [], 5, "Election_graphics", [POL], [_b_party, stab(0.02)],
      "Gobierno del DPP" if _b_idx == 2 else "Gobierno del Kuomintang",
      "DPP Government" if _b_idx == 2 else "Kuomintang Government",
      "El partido gobernante fija prioridades propias y rinde cuentas ante el Yuan Legislativo.",
      "The governing party sets its own priorities and answers to the Legislative Yuan.",
      mutex=(_a,), avail=_b_avail, ai=_b_ai)
    (TW_DPP_ROOTS if _a_idx == 2 else TW_KMT_ROOTS).append(_a)
    (TW_DPP_ROOTS if _b_idx == 2 else TW_KMT_ROOTS).append(_b)

f("P110D", [TW_DPP_ROOTS], 10, "free_internet", [POL, DIP],
  [idea("mdr_twn_digital_democracy"), party(P_DPP, 0.02), pp(19)],
  "Gobernar con participación digital", "Governing Through Digital Participation",
  "El gobierno del DPP convierte la consulta pública en una herramienta estable y mantiene una política de autonomía democrática.",
  "A DPP government makes public consultation a standing tool and maintains a policy of democratic autonomy.",
  avail="check_variable = { ruling_party = 2 }", ai=aim(18, (1.4, GREEN)))
f("P110K", [TW_KMT_ROOTS], 10, "Generic_Maritime", [POL, ECO, DIP],
  [idea("mdr_twn_unity_cabinet"), party(P_KMT, 0.02), pp(19)],
  "Gobernar con acuerdos a través del Estrecho", "Governing Through Cross-Strait Agreements",
  "El gobierno del Kuomintang prioriza el comercio, la distensión y los acuerdos legislativos sin renunciar a la seguridad.",
  "A Kuomintang government prioritises trade, détente and legislative agreements without giving up security.",
  avail="check_variable = { ruling_party = 1 }", ai=aim(18, (1.4, BLUE)))


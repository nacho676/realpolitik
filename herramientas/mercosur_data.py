"""MERCOSUR: the law table (read by make_mercosur.py). One table feeds the laws, the votes, the AI and the law map.

law(id, cat, col, row, short es/en, title es/en, desc es/en, req, excl, hist, lean, hard, mods, on, off)
  req    list of AND groups, each a list of alternatives: [[7], [3, 5]] = law 7 and (law 3 or law 5)
  excl   laws that cannot coexist with it
  hist   "Y.M.D" of the real decision, None if it never happened, "start" if in force in 2000
  lean   (left, right): points the vote of a left or right government moves
  hard   resistance of any government to it
"""
LAWS = {}

CATS = {  # id: (es, en, colour of the box)
    "INS": ("Instituciones", "Institutions", (92, 70, 128)),
    "COM": ("Comercio", "Trade", (44, 84, 130)),
    "FIN": ("Moneda y finanzas", "Money and finance", (142, 108, 34)),
    "CIU": ("Ciudadanía", "Citizenship", (48, 112, 66)),
    "DEF": ("Defensa", "Defence", (132, 50, 46)),
    "INF": ("Energía e infraestructura", "Energy and infrastructure", (150, 84, 34)),
}

MODS = {  # modifier: (es, en, True if percentage)
    "political_power_factor": ("Poder político", "Political power", True),
    "stability_factor": ("Estabilidad", "Stability", True),
    "productivity_growth_modifier": ("Crecimiento de la productividad", "Productivity growth", True),
    "tax_gain_multiplier_modifier": ("Recaudación", "Tax income", True),
    "foreign_influence_modifier": ("Influencia exterior", "Foreign influence", True),
    "interest_rate_multiplier_modifier": ("Tasa de interés", "Interest rate", False),
    "total_workforce_modifier": ("Fuerza laboral", "Workforce", True),
    "research_speed_factor": ("Investigación", "Research speed", True),
    "corruption_cost_factor": ("Costo de combatir la corrupción", "Cost of fighting corruption", True),
    "resource_export_multiplier_modifier": ("Ingreso por exportar recursos", "Resource export income", True),
    "drift_defence_factor": ("Defensa de la ideología", "Ideology drift defence", True),
    "bureaucracy_cost_multiplier_modifier": ("Costo de la burocracia", "Bureaucracy cost", True),
    "police_cost_multiplier_modifier": ("Costo de la seguridad interna", "Internal security cost", True),
    "social_cost_multiplier_modifier": ("Costo del bienestar", "Welfare cost", True),
    "production_speed_infrastructure_factor": ("Construcción de infraestructura", "Infrastructure construction", True),
    "production_speed_industrial_complex_factor": ("Construcción de fábricas civiles", "Civilian factory construction", True),
    "receiving_investment_cost_modifier": ("Costo de recibir inversiones", "Cost of receiving investment", True),
    "energy_gain_multiplier": ("Energía producida", "Energy produced", True),
    "energy_use_multiplier": ("Consumo de energía", "Energy use", True),
    "army_defence_factor": ("Defensa del ejército", "Army defence", True),
    "industrial_capacity_factory": ("Producción militar", "Military output", True),
    "trade_opinion_factor": ("Opinión comercial", "Trade opinion", True),
    "migration_rate_value_factor": ("Atracción de migrantes", "Migration attraction", True),
}


def law(i, cat, col, row, short, title, desc, req=(), excl=(), hist=None, lean=(0, 0), hard=0, mods=None, on="", off="", integ=0):
    assert i not in LAWS
    LAWS[i] = dict(id=i, cat=cat, col=col, row=row, short=short, title=title, desc=desc, req=[list(g) for g in req],
                   excl=list(excl), hist=hist, lean=lean, hard=hard, mods=mods or {}, on=on, off=off, integ=integ)


# ---------------------------------------------------------------- institutions (columns 0 and 1)
law(1, "INS", 0, 0, ("Protocolo de Olivos", "Olivos Protocol"), ("Protocolo de Olivos", "The Olivos Protocol"),
    ("Los socios dejan de arreglar los pleitos por teléfono: habrá árbitros, plazos y un tribunal de revisión en Asunción.",
     "The partners stop settling disputes by telephone: there will be arbitrators, deadlines and a review court in Asunción."),
    hist="2002.2.18", mods={"stability_factor": 0.007, "political_power_factor": 0.011})
law(2, "INS", 0, 1, ("Secretaría y CRPM", "Secretariat and CRPM"), ("Secretaría técnica y Comisión de Representantes", "Technical Secretariat and Committee of Representatives"),
    ("El viejo Parque Hotel de Montevideo se llena de técnicos y embajadores permanentes. El bloque ya tiene quien atienda el teléfono.",
     "The old Parque Hotel in Montevideo fills with staff and permanent ambassadors. The bloc finally has someone to answer the phone."),
    req=[[1]], hist="2003.10.6", mods={"political_power_factor": 0.013, "bureaucracy_cost_multiplier_modifier": 0.05}, integ=1)
law(3, "INS", 0, 2, ("Parlasur", "Parlasur"), ("Parlamento del MERCOSUR", "Parliament of MERCOSUR"),
    ("Dieciocho legisladores por país, sesiones en Montevideo y ningún poder de veto. Es poco, pero es un parlamento.",
     "Eighteen legislators per country, sessions in Montevideo and no veto power. It is not much, but it is a parliament."),
    req=[[2]], hist="2005.12.9", lean=(7, -5), mods={"stability_factor": 0.009}, integ=2)
law(5, "INS", 0, 3, ("Voto directo", "Direct vote"), ("Elección directa del Parlasur", "Direct Election of Parlasur"),
    ("Los ciudadanos eligen a sus parlamentarios regionales y las bancas pasan a depender de la población. Paraguay ya lo hizo en 2008.",
     "Citizens choose their regional members and seats come to depend on population. Paraguay already did it in 2008."),
    req=[[3]], hist="2015.10.25", lean=(9, -11), hard=5, mods={"stability_factor": 0.008, "political_power_factor": 0.009}, integ=3)
law(6, "INS", 0, 4, ("Voto por mayoría", "Majority vote"), ("Fin del consenso: voto por mayoría", "End of Consensus: Majority Vote"),
    ("Se acaba el veto de uno solo: alcanza con dos tercios de los socios. Los chicos temen que los grandes los pasen por arriba.",
     "The single-country veto is over: two thirds of the partners are enough. The small ones fear being run over by the big ones."),
    req=[[5], [40]], lean=(3, -7), hard=31, mods={"political_power_factor": 0.027}, integ=5)

law(40, "INS", 1, 0, ("Ushuaia I", "Ushuaia I"), ("Protocolo de Ushuaia (cláusula democrática)", "Ushuaia Protocol (Democratic Clause)"),
    ("Sin democracia no hay MERCOSUR. Firmado en 1998, después del intento de golpe de Lino Oviedo en Paraguay.",
     "No democracy, no MERCOSUR. Signed in 1998, after Lino Oviedo's coup attempt in Paraguay."),
    hist="start", mods={"drift_defence_factor": 0.07})
law(38, "INS", 1, 1, ("Estados asociados", "Associate states"), ("Ampliación a Estados Asociados", "Opening to Associate States"),
    ("La mesa se agranda: los países andinos pueden pedir asiento, aunque todavía sin voto. Habilita las invitaciones de asociados.",
     "The table gets bigger: the Andean countries may ask for a seat, though with no vote yet. Enables associate invitations."),
    req=[[1]], hist="2003.12.16", lean=(3, 3), mods={"foreign_influence_modifier": 0.017, "trade_opinion_factor": 0.03},
    on="set_global_flag = MER_mercosur_requests_enabled")
law(39, "INS", 1, 2, ("Adhesión plena", "Full accession"), ("Protocolo de Adhesión Plena", "Protocol of Full Accession"),
    ("Cualquier asociado democrático puede convertirse en socio con voto. Cada parlamento tendrá la última palabra, y ahí se traban las cosas.",
     "Any democratic associate may become a voting partner. Every parliament has the last word, and that is where things get stuck."),
    req=[[38], [40]], hist="2006.7.4", lean=(9, -7), hard=7, mods={"foreign_influence_modifier": 0.019, "political_power_factor": -0.007},
    on="set_global_flag = MER_mercosur_requests_enabled set_global_flag = MER_mercosur_full_membership_enabled")
law(4, "INS", 1, 3, ("Ushuaia II", "Ushuaia II"), ("Ushuaia II: cierre de fronteras a los golpistas", "Ushuaia II: Closed Borders for Coup Leaders"),
    ("Contra un quiebre democrático ya no alcanza una nota de protesta: se pueden cerrar fronteras, cortar el comercio y la luz.",
     "A note of protest is no longer enough against a democratic breakdown: borders, trade and even power can be cut."),
    req=[[40], [3]], hist="2011.12.20", lean=(11, -13), hard=7, mods={"drift_defence_factor": 0.11, "stability_factor": 0.009})

# ---------------------------------------------------------------- trade (columns 2 and 3)
law(7, "COM", 2, 0, ("Arancel común", "Common tariff"), ("Arancel externo común", "Common External Tariff"),
    ("Desde 1995 los cuatro cobran casi lo mismo a lo que viene de afuera. Casi: la lista de excepciones es larga como un tango.",
     "Since 1995 the four charge almost the same on goods from outside. Almost: the list of exceptions is as long as a tango."),
    hist="start", mods={"tax_gain_multiplier_modifier": 0.007, "productivity_growth_modifier": 0.002})
law(8, "COM", 2, 1, ("Apertura externa", "Opening up"), ("Apertura: tratados con terceros", "Opening: Treaties with Third Parties"),
    ("El bloque sale a buscar acuerdos: Israel, Egipto, la SACU africana. La industria mira la puerta abierta con desconfianza.",
     "The bloc goes looking for deals: Israel, Egypt, Africa's SACU. Industry looks at the open door with suspicion."),
    req=[[7]], excl=[9], hist="2007.12.18", lean=(-5, 13), hard=5,
    mods={"resource_export_multiplier_modifier": 0.017, "receiving_investment_cost_modifier": -0.02, "trade_opinion_factor": 0.05})
law(9, "COM", 3, 1, ("Escudo industrial", "Industrial shield"), ("Escudo industrial (proteccionismo)", "Industrial Shield (Protectionism)"),
    ("Se sube el arancel a autos, textiles y juguetes. Las fábricas de San Pablo y Córdoba respiran; los importadores, no.",
     "Tariffs rise on cars, textiles and toys. Factories in São Paulo and Córdoba can breathe; importers cannot."),
    req=[[7]], excl=[8], lean=(13, -17), hard=9,
    mods={"production_speed_industrial_complex_factor": 0.07, "tax_gain_multiplier_modifier": 0.013, "trade_opinion_factor": -0.07, "receiving_investment_cost_modifier": 0.03})
law(10, "COM", 3, 0, ("Régimen automotor", "Car regime"), ("Política automotriz común", "Common Automotive Policy"),
    ("Un auto se hace a los dos lados de la frontera: motor de Betim, carrocería de Córdoba. El flex pone un límite a quién vende más.",
     "A car is built on both sides of the border: engine from Betim, body from Córdoba. The flex rule caps who sells more."),
    req=[[7]], hist="2000.12.14", mods={"production_speed_industrial_complex_factor": 0.03})
law(11, "COM", 3, 2, ("Código aduanero", "Customs code"), ("Código Aduanero del MERCOSUR", "MERCOSUR Customs Code"),
    ("Un contenedor paga una sola vez, entre por Santos o por Buenos Aires. San Juan, agosto de 2010: seis años de borradores.",
     "A container pays only once, whether it lands in Santos or Buenos Aires. San Juan, August 2010: six years of drafts."),
    req=[[7], [1]], hist="2010.8.3", hard=5, mods={"tax_gain_multiplier_modifier": 0.013, "productivity_growth_modifier": 0.003}, integ=2)
law(12, "COM", 2, 3, ("Acuerdo con la UE", "EU agreement"), ("Acuerdo de Asociación con la Unión Europea", "Association Agreement with the European Union"),
    ("Veinticinco años de reuniones para cambiar carne y soja por autos y quesos. Un mercado de 700 millones, y un ejército de tractores en contra.",
     "Twenty-five years of meetings to trade beef and soy for cars and cheese. A market of 700 million, and an army of tractors against it."),
    req=[[8], [11, 3]], hist="2026.1.17", lean=(-3, 17), hard=11,
    mods={"resource_export_multiplier_modifier": 0.037, "productivity_growth_modifier": 0.006, "receiving_investment_cost_modifier": -0.03},
    on="if = { limit = { country_exists = FRA } FRA = { country_event = { id = mdr_mer.110 days = 9 } } }")
law(13, "COM", 2, 4, ("TLC con China", "China FTA"), ("Tratado de libre comercio con China", "Free Trade Agreement with China"),
    ("El primer comprador de soja, carne y hierro quiere entrar por la puerta grande. Lo que pide a cambio es vender de todo.",
     "The first buyer of soy, beef and iron wants to come in through the front door. In return it asks to sell everything."),
    req=[[8]], lean=(3, 5), hard=23,
    mods={"resource_export_multiplier_modifier": 0.047, "production_speed_industrial_complex_factor": -0.05},
    on="""if = { limit = { country_exists = CHI } for_each_scope_loop = { array = global.mercosur_member_state
        add_opinion_modifier = { target = CHI modifier = mdr_mer_partner } reverse_add_opinion_modifier = { target = CHI modifier = mdr_mer_partner }
        set_temp_variable = { percent_change = 3.7 } set_temp_variable = { tag_index = CHI.id } set_temp_variable = { influence_target = THIS.id } change_influence_percentage = yes } }""")
law(14, "COM", 3, 4, ("Sustituir juntos", "Substitute together"), ("Sustitución regional de importaciones", "Regional Import Substitution"),
    ("Lo que no se fabrica en un país se fabrica en el de al lado. Prebisch sonríe desde alguna biblioteca de la CEPAL.",
     "What one country does not make, the next one does. Prebisch smiles from some ECLAC library."),
    req=[[9], [11]], lean=(15, -19), hard=13,
    mods={"production_speed_industrial_complex_factor": 0.09, "industrial_capacity_factory": 0.03, "research_speed_factor": 0.011, "resource_export_multiplier_modifier": -0.03}, integ=2)

# ---------------------------------------------------------------- money and finance (column 4)
law(16, "FIN", 4, 0, ("FOCEM", "FOCEM"), ("Fondo de convergencia estructural (FOCEM)", "Structural Convergence Fund (FOCEM)"),
    ("Brasil pone siete de cada diez dólares y Paraguay recibe casi la mitad. Con eso se tiende la línea de alta tensión hasta Asunción.",
     "Brazil puts in seven of every ten dollars and Paraguay gets almost half. That pays for the power line to Asunción."),
    req=[[1]], hist="2004.12.16", lean=(9, -3), mods={"production_speed_infrastructure_factor": 0.05}, integ=2)
law(15, "FIN", 4, 1, ("Pago en moneda local", "Local currency payments"), ("Sistema de pagos en moneda local", "Local Currency Payment System"),
    ("Un zapatero de Novo Hamburgo cobra en reales lo que vende en Rosario en pesos. El dólar mira desde afuera.",
     "A shoemaker in Novo Hamburgo is paid in reais for what he sells in Rosario in pesos. The dollar watches from outside."),
    req=[[7]], hist="2008.10.3", lean=(7, -3), mods={"interest_rate_multiplier_modifier": -0.07, "productivity_growth_modifier": 0.002})
law(17, "FIN", 4, 2, ("Banco del Sur", "Bank of the South"), ("Banco del Sur", "Bank of the South"),
    ("Un banco propio para no pedirle permiso al Fondo. Habilita la pestaña Banco: aportes, créditos y deudas entre vecinos.",
     "Our own bank, to stop asking the Fund for permission. Enables the Bank tab: contributions, loans and debts among neighbours."),
    req=[[16]], hist="2007.12.9", lean=(17, -15), hard=5, mods={"interest_rate_multiplier_modifier": -0.09}, integ=1,
    on="add_to_variable = { global.mdr_mer_bank = 3.7 }")
law(18, "FIN", 4, 3, ("SUCRE", "SUCRE"), ("SUCRE: unidad de cuenta regional", "SUCRE: Regional Unit of Account"),
    ("Una moneda que no se puede tocar, para saldar cuentas sin dólares. Cada país decide si la usa en la pestaña Banco.",
     "A currency nobody can touch, to settle accounts without dollars. Each country decides whether to use it in the Bank tab."),
    req=[[15], [17]], excl=[20], lean=(15, -21), hard=11, mods={"foreign_influence_modifier": 0.013}, integ=1)
law(19, "FIN", 4, 4, ("Moneda común", "Common currency"), ("El Sur: moneda común", "The Sur: a Common Currency"),
    ("En 1987 Alfonsín y Sarney la llamaron Gaucho. Nunca circuló. Ahora habría un banco central, una sola tasa y nadie a quien echarle la culpa.",
     "In 1987 Alfonsín and Sarney called it the Gaucho. It never circulated. Now there would be one central bank, one rate and nobody else to blame."),
    req=[[18, 15], [11], [6]], excl=[20], lean=(7, -9), hard=29, mods={"productivity_growth_modifier": 0.004, "political_power_factor": -0.011}, integ=5)
law(20, "FIN", 4, 5, ("Dolarización", "Dollarization"), ("Dolarización regional", "Regional Dollarization"),
    ("Si la gente ya ahorra en dólares debajo del colchón, que el colchón sea oficial. Washington no opina; tampoco presta la imprenta.",
     "If people already save dollars under the mattress, make the mattress official. Washington has no comment, and will not lend its press."),
    req=[[8]], excl=[18, 19, 41], lean=(-29, 11), hard=27, mods={"interest_rate_multiplier_modifier": -0.37, "political_power_factor": -0.027, "foreign_influence_modifier": -0.03}, integ=-2,
    on="""if = { limit = { country_exists = USA } for_each_scope_loop = { array = global.mercosur_member_state
        set_temp_variable = { percent_change = 4.3 } set_temp_variable = { tag_index = USA.id } set_temp_variable = { influence_target = THIS.id } change_influence_percentage = yes } }""")

# ---------------------------------------------------------------- citizenship (column 5)
law(21, "CIU", 5, 0, ("Residencia libre", "Free residence"), ("Acuerdo de Residencia (libre circulación)", "Residence Agreement (Free Movement)"),
    ("Con el documento de tu país podés vivir y trabajar en el de al lado. Medio Paraguay ya lo hacía sin papeles.",
     "With your own ID you may live and work next door. Half of Paraguay was already doing it without papers."),
    hist="2002.12.6", lean=(9, -7), mods={"total_workforce_modifier": 0.007, "migration_rate_value_factor": 0.07}, integ=2)
law(25, "CIU", 5, 1, ("Jubilación común", "Shared pensions"), ("Acuerdo de Seguridad Social", "Social Security Agreement"),
    ("Los años trabajados en una obra de San Pablo cuentan para jubilarse en Rivera.",
     "The years worked on a São Paulo building site count towards a pension in Rivera."),
    req=[[21]], hist="2005.6.1", lean=(9, -3), mods={"stability_factor": 0.007, "social_cost_multiplier_modifier": 0.05}, integ=1)
law(23, "CIU", 5, 2, ("Títulos y UNILA", "Degrees and UNILA"), ("Reconocimiento de títulos y UNILA", "Degree Recognition and UNILA"),
    ("Una universidad bilingüe en Foz do Iguaçu, a la vista de tres países, y un médico que ya no rinde todo de nuevo al cruzar el puente.",
     "A bilingual university in Foz do Iguaçu, in sight of three countries, and doctors who need not sit every exam again after the bridge."),
    req=[[21]], hist="2010.1.12", lean=(5, 0), mods={"research_speed_factor": 0.017}, integ=1)
law(22, "CIU", 5, 3, ("Patente común", "Common plates"), ("Patente y documentos MERCOSUR", "MERCOSUR Plates and Documents"),
    ("La misma chapa blanca y azul para todos los autos. Los de siempre ya preguntan cuánto sale una trucha.",
     "The same white and blue plate for every car. The usual people are already asking the price of a fake one."),
    req=[[21]], hist="2014.10.8", mods={"police_cost_multiplier_modifier": -0.05, "corruption_cost_factor": -0.03}, integ=1)
law(24, "CIU", 5, 4, ("Ciudadanía", "Citizenship"), ("Estatuto de la Ciudadanía", "Statute of Citizenship"),
    ("Treinta años después del Tratado de Asunción, ser del MERCOSUR quiere decir algo en una ventanilla.",
     "Thirty years after the Treaty of Asunción, being from MERCOSUR means something at a counter."),
    req=[[22], [23], [3]], hist="2021.3.26", lean=(7, -3), mods={"stability_factor": 0.013, "total_workforce_modifier": 0.007, "migration_rate_value_factor": 0.05}, integ=3)
law(41, "CIU", 5, 5, ("Carta social", "Social charter"), ("Carta social y piso salarial", "Social Charter and Wage Floor"),
    ("Un piso de salario y derechos sindicales para que nadie gane un contrato pagando menos que el vecino.",
     "A wage floor and union rights, so nobody wins a contract by paying less than the neighbour."),
    req=[[24], [25]], excl=[20], lean=(19, -27), hard=15, mods={"stability_factor": 0.017, "social_cost_multiplier_modifier": 0.05, "productivity_growth_modifier": -0.003}, integ=2)

# ---------------------------------------------------------------- defence (column 6)
law(26, "DEF", 6, 0, ("Zona de paz", "Zone of peace"), ("Zona de paz sin armas de destrucción masiva", "Zone of Peace without Weapons of Mass Destruction"),
    ("Argentina y Brasil cambiaron la carrera nuclear por inspectores mutuos. Es el vecindario más tranquilo del mundo, y casi nadie lo cuenta.",
     "Argentina and Brazil swapped a nuclear race for mutual inspectors. It is the quietest neighbourhood in the world, and hardly anyone says so."),
    hist="start", mods={"stability_factor": 0.007})
law(27, "DEF", 6, 1, ("Triple Frontera", "Tri-Border"), ("Comando de la Triple Frontera", "Tri-Border Command"),
    ("Policías de tres países en una sola oficina frente al Puente de la Amistad, por donde pasa de todo menos el recibo.",
     "Police from three countries in one office by the Friendship Bridge, where everything crosses except a receipt."),
    req=[[1]], hist="2002.12.5", lean=(-3, 9), mods={"police_cost_multiplier_modifier": -0.05, "corruption_cost_factor": -0.04})
law(28, "DEF", 6, 2, ("Cruz del Sur", "Southern Cross"), ("Fuerza de paz Cruz del Sur", "Southern Cross Peace Force"),
    ("Una brigada conjunta de cascos azules. Habilita desplegarla en Haití desde la pestaña Consejo.",
     "A joint brigade of blue helmets. Lets you deploy it to Haiti from the Council tab."),
    req=[[26]], hist="2004.6.1", lean=(3, 3), mods={"political_power_factor": 0.007, "army_defence_factor": 0.011}, integ=1)
law(29, "DEF", 6, 3, ("Industria de defensa", "Defence industry"), ("Consejo e industria de defensa comunes", "Joint Defence Council and Industry"),
    ("Un avión de carga con piezas de cinco países y un manual en dos idiomas. Los ministros de Defensa por fin tienen de qué hablar.",
     "A cargo plane with parts from five countries and a manual in two languages. Defence ministers finally have something to talk about."),
    req=[[28]], hist="2008.12.16", lean=(9, -5), mods={"industrial_capacity_factory": 0.03, "research_speed_factor": 0.007}, integ=1)
law(30, "DEF", 6, 4, ("Defensa mutua", "Mutual defence"), ("Pacto de defensa mutua", "Mutual Defence Pact"),
    ("Tocar a uno es tocar a todos: cada socio garantiza la independencia de los demás. Londres pregunta si eso incluye ciertas islas.",
     "Touch one and you touch all: every partner guarantees the others' independence. London asks whether that includes certain islands."),
    req=[[29], [6]], excl=[31], lean=(5, -9), hard=27, mods={"army_defence_factor": 0.05}, integ=4,
    on="mdr_mer_guarantees_on = yes", off="mdr_mer_guarantees_off = yes")
law(31, "DEF", 6, 5, ("Comando Sur", "Southern Command"), ("Cooperación con el Comando Sur", "Cooperation with Southern Command"),
    ("Radares, entrenamiento y combustible de Estados Unidos. A cambio, alguna pista larga a la que nadie quiere llamar base.",
     "Radars, training and fuel from the United States. In exchange, a long runway nobody wants to call a base."),
    req=[[27]], excl=[30], lean=(-31, 13), hard=21, mods={"army_defence_factor": 0.03, "police_cost_multiplier_modifier": -0.05, "foreign_influence_modifier": -0.02}, integ=-1,
    on="""if = { limit = { country_exists = USA } for_each_scope_loop = { array = global.mercosur_member_state
        add_opinion_modifier = { target = USA modifier = mdr_mer_partner } reverse_add_opinion_modifier = { target = USA modifier = mdr_mer_partner } } }""")

# ---------------------------------------------------------------- energy and infrastructure (column 7)
law(32, "INF", 7, 0, ("Corredores IIRSA", "IIRSA corridors"), ("Corredores de integración (IIRSA)", "Integration Corridors (IIRSA)"),
    ("En Brasilia, agosto de 2000, doce presidentes dibujan rutas sobre un mapa que hasta ahora daba la espalda al centro.",
     "In Brasília, August 2000, twelve presidents draw roads on a map that until now turned its back on its own centre."),
    hist="2000.9.1", mods={"production_speed_infrastructure_factor": 0.07})
law(33, "INF", 7, 1, ("Anillo energético", "Energy ring"), ("Interconexión eléctrica y gasífera", "Power and Gas Interconnection"),
    ("Cuando a uno le falta agua en las represas, otro enciende las térmicas. Funciona hasta que hace frío en todos lados a la vez.",
     "When one runs out of water behind its dams, another fires up its gas plants. It works until it is cold everywhere at once."),
    req=[[32]], hist="2005.12.9", mods={"energy_gain_multiplier": 0.03}, integ=1)
law(34, "INF", 7, 2, ("Gasoducto del Sur", "Pipeline of the South"), ("Gran Gasoducto del Sur", "Great Pipeline of the South"),
    ("Ocho mil kilómetros de caño desde el Orinoco hasta el Plata, por el medio de la Amazonia. En el mapa es una línea de lápiz.",
     "Eight thousand kilometres of pipe from the Orinoco to the River Plate, right through the Amazon. On the map it is a pencil line."),
    req=[[33], [17]], excl=[37], lean=(17, -19), hard=19, mods={"energy_gain_multiplier": 0.07, "tax_gain_multiplier_modifier": -0.013}, integ=2)
law(35, "INF", 7, 3, ("Acuífero Guaraní", "Guaraní Aquifer"), ("Acuerdo del Acuífero Guaraní", "Guaraní Aquifer Agreement"),
    ("Debajo de cuatro países hay agua para siglos. Se firma que es de los cuatro, antes de que alguien pregunte el precio.",
     "Beneath four countries lies water for centuries. They sign that it belongs to the four, before anyone asks the price."),
    req=[[1]], hist="2010.8.2", lean=(5, 0), mods={"stability_factor": 0.008, "foreign_influence_modifier": 0.011}, integ=1)
law(36, "INF", 7, 4, ("Corredor bioceánico", "Bioceanic corridor"), ("Corredor bioceánico Santos–Antofagasta", "Santos–Antofagasta Bioceanic Corridor"),
    ("Del Atlántico al Pacífico por el Chaco. La soja ahorra dos semanas de barco y Carmelo Peralta estrena puente.",
     "From the Atlantic to the Pacific across the Chaco. Soy saves two weeks at sea and Carmelo Peralta gets a new bridge."),
    req=[[32]], hist="2017.12.21", mods={"resource_export_multiplier_modifier": 0.023, "production_speed_infrastructure_factor": 0.03}, integ=1)
law(37, "INF", 7, 5, ("Litio e hidrógeno", "Lithium and hydrogen"), ("Alianza del litio y el hidrógeno verde", "Lithium and Green Hydrogen Alliance"),
    ("Un precio común para el litio del salar y viento patagónico convertido en combustible. Los compradores preferían negociar de a uno.",
     "A common price for salt-flat lithium, and Patagonian wind turned into fuel. Buyers preferred to deal with us one by one."),
    req=[[33]], excl=[34], lean=(7, 3), hard=9, mods={"resource_export_multiplier_modifier": 0.019, "energy_gain_multiplier": 0.03, "research_speed_factor": 0.009}, integ=1)

# ---------------------------------------------------------------- offices of the first tab
# id: (icon idea picture, es, en, text es, text en, law that opens it or 0, first real holder, modifiers)
OFFICES = {
    1: ("mercosur_member", "Presidencia pro tempore", "Pro Tempore Presidency",
        "Rota cada seis meses por orden alfabético: enero y julio. Quien la tiene fija la agenda y propone leyes por 25 de poder político en vez de 75.",
        "Rotates every six months in alphabetical order: January and July. The holder sets the agenda and proposes laws for 25 political power instead of 75.",
        0, None, {"political_power_factor": 0.03}),
    2: ("mercosur_education", "Secretaría", "Secretariat", "Dirige a los técnicos de Montevideo. El que redacta el acta decide qué se dijo en la reunión.",
        "Runs the staff in Montevideo. Whoever writes the minutes decides what was said at the meeting.", 2, "BRA", {"research_speed_factor": 0.013, "corruption_cost_factor": -0.03}),
    3: ("mercosur_people", "Alto Representante", "High Representative", "La cara del bloque ante el mundo: viaja, saluda y consigue inversiones.",
        "The face of the bloc abroad: travels, shakes hands and brings investment.", 39, "BRA", {"foreign_influence_modifier": 0.05}),
    4: ("mercosur_people", "Presidencia del Parlasur", "Presidency of Parlasur", "Ordena las sesiones y los oradores. Suma 7 puntos a nuestras declaraciones.",
        "Orders sessions and speakers. Adds 7 points to our declarations.", 3, "PAR", {"stability_factor": 0.011}),
    5: ("bricks_bank", "Banco del Sur", "Bank of the South", "Firma los créditos. Nuestros préstamos salen por el doble.",
        "Signs the loans. Our own loans are twice as large.", 17, "ECU", {"interest_rate_multiplier_modifier": -0.13}),
    6: ("mercosur_member", "Tribunal de Revisión", "Review Court", "La casona de Asunción donde terminan las peleas entre socios.",
        "The Asunción mansion where fights between partners end up.", 1, "PAR", {"stability_factor": 0.007, "drift_defence_factor": 0.07}),
    7: ("mercosur_member", "Comisión de Representantes", "Representatives Committee", "Expresidentes con agenda propia y buen teléfono. Abarata un tercio las campañas de integración.",
        "Former presidents with their own agenda and a good phone book. Integration campaigns cost a third less.", 2, "ARG", {"political_power_factor": 0.017}),
    8: ("mercosur_trade", "Coordinación del FOCEM", "FOCEM Coordination", "Elige qué puente se hace primero.",
        "Chooses which bridge gets built first.", 16, "URG", {"production_speed_infrastructure_factor": 0.05}),
    9: ("un_member", "Mando de la Cruz del Sur", "Southern Cross Command", "Un general propio al frente de los cascos azules del bloque.",
        "One of our generals leads the bloc's blue helmets.", 28, "BRA", {"army_org_factor": 0.021, "experience_gain_army": 0.05}),
}

# Declarations of Parlasur: id, icon, title, text, effect in the scope of the country that moves it (after the vote passes)
DECLARATIONS = {
    1: ("La cuestión Malvinas", "The Malvinas Question",
        "El plenario respalda el reclamo argentino y pide cerrar los puertos a los barcos con bandera de las islas.",
        "The plenary backs the Argentine claim and asks to close the ports to ships flying the islands' flag."),
    2: ("Fuera bases extranjeras", "No Foreign Bases",
        "El Parlasur rechaza toda base militar de fuera de la región. Washington toma nota con nombre y apellido.",
        "Parlasur rejects any military base from outside the region. Washington takes note, with names."),
    3: ("Misión de derechos humanos", "Human Rights Mission",
        "Una comisión viaja a los países con incumplimientos, entra a las cárceles y vuelve con un informe que nadie quería leer.",
        "A commission travels to the countries in breach, enters the prisons and returns with a report nobody wanted to read."),
    4: ("Amazonia y Pantanal", "Amazon and Pantanal",
        "Un compromiso contra las quemas. Los gobernadores ganaderos lo llaman intromisión; los bomberos, media tarde de alivio.",
        "A pledge against the burnings. Cattle-state governors call it meddling; the firefighters, half an afternoon of relief."),
}

# Branch D: debt, taxes and crisis. Uses the debt system of the mod (make_debt.py) for the Fund, the swap and the default.
shortcut("deuda", "D1", "Deuda y crisis", "Debt and Crisis")
idea_def("cumplidor", "gold_standard_back", {"interest_rate_multiplier_modifier": -0.9, "stability_factor": -0.01, "receiving_investment_cost_modifier": -0.03}, "Buen pagador", "A Good Payer",
         "Los acreedores nos mandan tarjetas en Navidad.", "The creditors send us Christmas cards.")
idea_def("tijera", "financial_crisis", {"social_cost_multiplier_modifier": -0.09, "bureaucracy_cost_multiplier_modifier": -0.07, "stability_factor": -0.03, "productivity_growth_modifier": -0.002}, "La tijera", "The Scissors",
         "Se recorta todo menos la comisión de recortes.", "Everything is cut except the committee on cuts.")
idea_def("obra", "GENERIC_public_works", {"productivity_growth_modifier": 0.005, "consumer_goods_factor": 0.02, "stability_factor": 0.01}, "Gastar para salir", "Spend to Get Out",
         "En cada pueblo hay un pozo, un cartel y quince hombres con pala. El pozo es lo de menos.", "In every town there is a hole, a sign and fifteen men with shovels. The hole is beside the point.")
idea_def("yates", "high_society", {"tax_gain_multiplier_modifier": 0.05, "receiving_investment_cost_modifier": 0.04, "stability_factor": 0.01}, "Impuesto a la riqueza", "Wealth Tax",
         "Alcanza a cuatrocientas familias. Trescientas ya tienen contador en otro país.", "It touches four hundred families. Three hundred already have an accountant abroad.")
idea_def("iva", "tax_clearance", {"tax_gain_multiplier_modifier": 0.06, "stability_factor": -0.02}, "Impuesto parejo", "A Flat Levy",
         "La leche y el caviar pagan lo mismo.", "Milk and caviar pay the same.")
idea_def("paraiso", "generic_corruption", {"tax_gain_multiplier_modifier": 0.07, "corruption_cost_factor": 0.07, "receiving_investment_cost_modifier": -0.07, "trade_opinion_factor": -0.03}, "Ventanilla discreta", "A Discreet Counter",
         "En un edificio de tres pisos tienen domicilio once mil empresas y un gato.", "Eleven thousand companies and one cat are domiciled in a three-storey building.")
idea_def("lista_negra", "embargo", {"receiving_investment_cost_modifier": 0.11, "trade_opinion_factor": -0.05}, "En la lista gris", "On the Grey List",
         "Los bancos de afuera preguntan dos veces de dónde viene cada giro.", "Foreign banks ask twice where each transfer comes from.")
idea_def("banco_libre", "international_bankers", {"interest_rate_multiplier_modifier": -0.6, "inflation_cost_multiplier_modifier": -0.05, "political_power_gain": -0.03}, "Banco Central independiente", "Independent Central Bank",
         "El presidente del banco no atiende el teléfono en año electoral.", "The bank's governor does not answer the telephone in an election year.")
idea_def("ceros", "inflation", {"inflation_cost_multiplier_modifier": 0.09, "stability_factor": -0.04, "consumer_goods_factor": 0.02}, "Demasiados ceros", "Too Many Zeros",
         "El menú del bar está escrito con tiza.", "The menu at the bar is written in chalk.")
idea_def("vendido", "market_liberalism", {"receiving_investment_cost_modifier": -0.05, "productivity_growth_modifier": 0.003, "stability_factor": -0.02}, "Empresas vendidas", "Companies Sold",
         "El tren llega a horario. A menos lugares.", "The train is on time. It goes to fewer places.")
idea_def("empresa_estado", "central_management", {"stability_factor": 0.01, "bureaucracy_cost_multiplier_modifier": 0.05, "corruption_cost_factor": 0.03, "tax_gain_multiplier_modifier": 0.02}, "Empresas del Estado", "State Companies",
         "Pierden dinero en trescientos pueblos y en trescientos pueblos hay luz.", "They lose money in three hundred towns, and in three hundred towns there is light.")
idea_def("compras", "digitalize_idea", {"corruption_cost_factor": -0.11, "bureaucracy_cost_multiplier_modifier": -0.03}, "Compras a la vista", "Purchases in Plain View",
         "Cualquiera puede ver cuánto pagó el Estado por cada silla. El sitio se cae seguido.", "Anyone can see what the state paid for each chair. The site is often down.")
idea_def("grado", "economic_increase", {"interest_rate_multiplier_modifier": -1.1, "receiving_investment_cost_modifier": -0.05, "political_power_gain": 0.03}, "Grado de inversión", "Investment Grade",
         "Tres letras que costaron diez años.", "Three letters that took ten years.")

NOTSUNK = "NOT = { has_active_mission = debt_default_main_mission }"
N("D1", "", "GENERIC_austerity_measures", [ECO, EXP], [pp(19), stab(-0.01)], "La verdad de las cuentas", "The Truth about the Accounts",
  "El ministro nuevo abre el cajón del ministro viejo. Encuentra facturas.", "The new minister opens the old minister's drawer. He finds invoices.",
  avail=f"OR = {{ has_completed_focus = GENERIC_ease_of_business_reforms has_completed_focus = GENERIC_debt_refactoring {CRISIS} }}", ai=aim(1, (3.1, INDEBTED), (1.7, "has_idea = recession")), cost=5)
N("D2", "D1", "Generic_Ripping_Papers", [ECO, COR], [pp(-17), corr_down(), fac("international_bankers", -3), fire(24, 80)], "Auditar la deuda", "Audit the Debt",
  "Cada bono tiene un número, una firma y una historia. Algunas historias son mejores que otras.", "Every bond has a number, a signature and a story. Some stories are better than others.", ai=aim(1, (1.7, INDEBTED)))
N("D3", "D2", "gold_standard", [ECO, STA], [idea("cumplidor"), money(-1.3), debt(-1.9), fac("international_bankers", 9), gov(-0.011)], "Pagar hasta el último centavo", "Pay to the Last Cent",
  "El honor de la Nación cuesta el 1,3% del producto. Se vende a los acreedores con descuento.", "The honour of the nation costs 1.3% of output. The creditors get it at a discount.",
  avail="check_variable = { treasury > 0 }", ai=aim(1, (2.7, "check_variable = { debt_ratio < 0.47 }"), (0.2, INDEBTED)))
N("D4", "D2", "imf", [ECO, DIP], ["mdr_debt_imf = yes", opin("USA", "good_15"), pp(-23)], "Sentarse con el Fondo", "Sit Down with the Fund",
  "Llegan cinco economistas con la misma valija. La carta de intención ya está escrita; falta la intención.", "Five economists arrive with the same suitcase. The letter of intent is already written; only the intent is missing.",
  avail=f"{DEBT} {NOTSUNK} NOT = {{ has_country_flag = mdr_debt_program }}", ai=aim(1, (2.3, INDEBTED), (0.3, LEFT)))
N("D5", "D2", "treaty3", [ECO, DIP], ["mdr_debt_swap = yes", pp(-31)], "Canje a la buena", "A Friendly Swap",
  "Bonos viejos por bonos nuevos que valen menos y vencen cuando gobierne otro.", "Old bonds for new ones that are worth less and fall due under someone else's government.",
  avail=f"{DEBT} {NOTSUNK} is_subject = no NOT = {{ has_country_flag = mdr_debt_swapped }}", ai=aim(1, (2.1, INDEBTED)))
N("D6", "D2", "Generic_Enough", [ECO, POL], ["mdr_debt_stop_paying = yes", ws(0.03), home(3.7)], "No pagar", "Do Not Pay",
  "El Congreso aplaude de pie durante siete minutos. Los cajeros automáticos dejan de funcionar en el octavo.", "Congress applauds on its feet for seven minutes. The cash machines stop working in the eighth.",
  avail=tt("sunk", "check_variable = { debt_ratio > 0.83 }", "La deuda supera el 83% del PIB.", "Debt is above 83% of GDP.") + f" {NOTSUNK}", ai=aim(0.2, (2.7, "check_variable = { interest_rate > 17 }"), (0, "check_variable = { interest_rate < 11 }")))
N("D7", "D3|D4|D5|D6", "focus_generic_reduce_unneccessary_expenditure", [EXP, ECO], [tidea("tijera", 1100), money(0.31), debt(-1.1), fac("labour_unions", -11), protest(8), fire(30, 140)], "La tijera", "The Scissors",
  "Menos ministerios, menos becas, menos focos. La luz del pasillo del Tesoro queda en uno de cada tres.", "Fewer ministries, fewer grants, fewer bulbs. The Treasury corridor is lit one lamp in three.", ai=aim(1, (2.3, BROKE), (0.3, LEFT), (0.3, SHAKY)))
N("D8", "D3|D4|D5|D6", "kaynesian_economy", [EXP, ECO], [tidea("obra", 1100), debt(2.7), works("infrastructure", "infrastructure"), growth(), fac("labour_unions", 7), fire(28, 500)], "Gastar para salir", "Spend to Get Out",
  "Si nadie compra, compra el Estado. Si nadie construye, construye el Estado. Si nadie paga, ya se verá.", "If nobody buys, the state buys. If nobody builds, the state builds. If nobody pays, we shall see.",
  ai=aim(1, (2.7, "OR = { has_idea = recession has_idea = depression }"), (1.6, LEFT), (0.2, INDEBTED)))
N("D9", "D1", "reducing_influence_of_oligarchs", [ECO, FCT], [idea("yates"), fac("oligarchs", -13), fac("international_bankers", -5), fac("labour_unions", 7), gov(0.019), fire(25, 150)], "Que paguen los yates", "Let the Yachts Pay",
  "Alcanza a cuatrocientas familias, que ese viernes salen todas de viaje.", "It reaches four hundred families, all of whom travel that Friday.", ai=aim(1, (2.7, LEFT), (0.3, CROOKED), (1.5, VOTES)))
N("D10", "D1", "radical_tax_reform", [ECO, EXP], [idea("iva"), unrest(6), protest(4), gov(-0.017)], "Que pague el pan", "Let the Bread Pay",
  "Es el impuesto más fácil de cobrar: no hay que perseguir a nadie, alcanza con esperar en la caja.", "It is the easiest tax to collect: there is nobody to chase; one just waits at the till.", ai=aim(1, (2.1, BROKE), (0.4, LEFT), (0.4, SHAKY)))
N("D11", "D1", "spanish_tax_haven", [ECO, DIP], [idea("paraiso"), money(0.27), corr_up(), opin("USA", "bad_15"), opin("GER", "bad_15"), opin("FRA", "bad_15"), fire(26, 540)], "Ventanilla discreta", "A Discreet Counter",
  "Cuentas numeradas, sociedades de una hora y un secreto bancario que figura en la Constitución.", "Numbered accounts, one-hour companies and a banking secrecy written into the constitution.",
  avail=tt("tiny", "check_variable = { population_total_m < 7 }", "Tenemos menos de 7 millones de habitantes.", "We have fewer than 7 million inhabitants."), ai=aim(1, (2.7, "check_variable = { population_total_m < 1.3 }"), (0.4, WEST)))
N("D12", "D2", "generic_banks", [ECO, POL], [idea("banco_libre"), fac("international_bankers", 9), pp(-19)], "Un banco que diga que no", "A Bank That Says No",
  "El directorio dura siete años y no renuncia por teléfono.", "The board serves seven years and does not resign by telephone.", ai=aim(1, (2.7, WEST), (0.3, NOVOTES), (0.2, "has_idea = euro")), avail="NOT = { has_idea = euro }")
N("D13", "D2", "better_money_on_fire", [ECO, EXP], [money(1.7), "if = { limit = { check_variable = { currency_strength > 0 } } multiply_variable = { currency_strength = 0.89 } clamp_variable = { var = currency_strength min = 0.15 max = 2.0 } }", fire(27, 240)], "La maquinita", "The Little Machine",
  "La imprenta trabaja de noche. Se compra tinta por barco.", "The printing press works nights. Ink is bought by the shipload.",
  avail="NOT = { has_idea = euro }", ai=aim(1, (3.3, "check_variable = { treasury < 0 }"), (1.7, CROOKED), (0.2, WEST)))
N("D14", "D12|D13", "focus_generic_stockpile_currency", [ECO, STA], [money(-0.37), "set_temp_variable = { int_investment_change = { value = gdp_total multiply = 0.0033 } } modify_international_investment_effect = yes", stab(0.02), fac("international_bankers", 3)], "Reservas en el sótano", "Reserves in the Basement",
  "Lingotes, bonos ajenos y un guardia que nunca vio lo que cuida.", "Bars, other people's bonds and a guard who has never seen what he guards.", ai=aim(1, (0.3, BROKE)))
N("D15", "D7|D8", "economic_banks", [ECO, IND], [idea("vendido"), money(1.9), fac("labour_unions", -9), fac("industrial_conglomerates", 9), sway("USA", 1.3), fire(29, 620)], "Vender las joyas", "Sell the Jewels",
  "Teléfonos, agua y trenes, en ese orden. El folleto lo diseñó el comprador.", "Telephones, water and trains, in that order. The brochure was designed by the buyer.", ai=aim(1, (2.1, BROKE), (0.2, LEFT)))
N("D16", "D7|D8", "central_planned_economy", [ECO, IND], [idea("empresa_estado"), money(-0.33), fac("labour_unions", 7), home(1.9)], "Una empresa de todos", "Everyone's Company",
  "Pierde dinero en los pueblos adonde nadie más quiere ir. De eso se trataba.", "It loses money in the towns where nobody else will go. That was the point.", ai=aim(1, (2.7, LEFT), (1.7, "has_government = nationalist"), (0.3, BROKE)))
N("D17", "D9|D10|D11", "dollars_money", [ECO, STA], [money(-0.09), fac("small_medium_business_owners", 11), unrest(-4), growth()], "Prestarle a la modista", "Lend to the Seamstress",
  "Ciento veinte dólares para una máquina de coser. Devuelve el 97%, que es más de lo que devuelve el país.", "A hundred and twenty dollars for a sewing machine. Ninety-seven per cent is repaid, which is more than the country manages.", ai=aim(1, (2.1, POOR)))
N("D18", "D9|D10|D11", "computerisationukr", [COR, INT], [idea("compras"), corr_down(), money(-0.05), fac("oligarchs", -5)], "Compras a la vista", "Purchases in Plain View",
  "Resulta que un ventilador costaba lo que un auto. El proveedor alega que era silencioso.", "It turns out that a fan cost as much as a car. The supplier pleads that it was a quiet one.", ai=aim(1, (2.1, VOTES), (0.4, CROOKED)))
N("D19", "D9|D10|D11", "economic_black_market", [ECO, COR], [money(1.1), corr_up(), gov(-0.009), fac("oligarchs", 9)], "Perdonar los colchones", "Forgive the Mattresses",
  "Quien traiga lo que escondió paga el 5% y nadie pregunta. Es la cuarta vez que es la última.", "Whoever brings what they hid pays 5% and nobody asks. It is the fourth time that it is the last.", ai=aim(1, (2.3, BROKE), (1.7, CROOKED), (0.4, WEST)))
N("D20", "D15|D16 & D18|D19", "economic_prosperity2", [ECO, DIP], [idea("grado"), pp(37), fac("international_bankers", 11)], "Grado de inversión", "Investment Grade",
  "Una oficina de Nueva York nos cambia una letra. En el ministerio descorchan algo nacional.", "An office in New York changes one of our letters. At the ministry something domestic is uncorked.",
  avail=f"{CALM} " + tt("lowdebt", "check_variable = { debt_ratio < 0.61 }", "La deuda es menor al 61% del PIB.", "Debt is below 61% of GDP."), cost=9)
mx("D3", "D4", "D5", "D6")
mx("D7", "D8")
mx("D9", "D10", "D11")
mx("D12", "D13")
mx("D15", "D16")
mx("D18", "D19")

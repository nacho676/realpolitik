# Economy branch (E): convertibility, the 2001 collapse, debt and the IMF, cepo, Macri, Fernandez, Milei. Runs inside make_argentina.py.
idea_def("mdr_arg_convertibilidad", "currency_bitcoin", {"inflation_cost_multiplier_modifier": -0.07, "productivity_growth_modifier": -0.004, "stability_factor": 0.02},
         "La convertibilidad", "The Convertibility Peg", "Un peso igual a un dólar por ley: inflación baja, pero sin política cambiaria.", "One peso equals one dollar by law: low inflation, but no exchange-rate policy.")
idea_def("mdr_arg_blindaje", "egy_imf_idea", {"receiving_investment_cost_modifier": -0.03, "stability_factor": 0.02},
         "Blindaje financiero", "Financial Shield", "Un paquete de 40.000 millones de dólares de organismos internacionales compra tiempo.", "A 40 billion dollar package from international lenders buys time.")
idea_def("mdr_arg_corralito", "financial_crisis", {"stability_factor": -0.08, "tax_gain_multiplier_modifier": -0.05, "productivity_growth_modifier": -0.01},
         "El corralito", "The Corralito", "Los depósitos están atrapados en los bancos: la gente sale a la calle.", "Deposits are trapped in the banks: people take to the streets.")
idea_def("mdr_arg_default", "debt", {"receiving_investment_cost_modifier": 0.07, "interest_rate_multiplier_modifier": 0.07, "political_power_gain": -0.03},
         "Default de la deuda", "Debt Default", "La mayor cesación de pagos de la historia: los mercados cierran la puerta.", "The largest sovereign default in history: markets shut the door.")
idea_def("mdr_arg_pesificacion", "blr_unstable_national_currency", {"inflation_cost_multiplier_modifier": 0.07, "tax_gain_multiplier_modifier": 0.03},
         "Pesificación", "Pesification", "Dólares y deudas se convierten a pesos por decreto.", "Dollars and debts are converted to pesos by decree.")
idea_def("mdr_arg_dolar_alto", "export_economy", {"productivity_growth_modifier": 0.006, "tax_gain_multiplier_modifier": 0.04, "inflation_cost_multiplier_modifier": 0.03},
         "Dólar alto y superávit gemelo", "High Dollar and Twin Surpluses", "Un tipo de cambio competitivo premia a exportadores y a la industria.", "A competitive exchange rate rewards exporters and industry.")
idea_def("mdr_arg_desendeudamiento", "ARG_social_welfare_fund_ns", {"interest_rate_multiplier_modifier": -0.06, "political_power_gain": 0.05, "stability_factor": 0.02},
         "Desendeudamiento", "Debt Reduction", "Se paga al FMI en efectivo y la deuda baja de peso en el PIB.", "The IMF is paid in cash and debt shrinks as a share of GDP.")
idea_def("mdr_arg_indec", "generic_corruption", {"stability_factor": -0.02, "receiving_investment_cost_modifier": 0.04},
         "Estadísticas intervenidas", "Tampered Statistics", "Nadie cree el índice de precios oficial.", "Nobody believes the official price index.")
idea_def("mdr_arg_anses", "bul_nationalized_industry", {"political_power_gain": 0.06, "tax_gain_multiplier_modifier": 0.02, "receiving_investment_cost_modifier": 0.03},
         "Fondo de Garantía de Sustentabilidad", "Sustainability Guarantee Fund", "Los fondos de las AFJP pasan al Estado para financiar jubilaciones y obras.", "Private pension funds pass to the state to finance pensions and works.")
idea_def("mdr_arg_aerolineas", "generic_trade", {"political_power_gain": 0.03, "tax_gain_multiplier_modifier": -0.02},
         "Aerolíneas estatal", "State-Owned Aerolíneas", "La aerolínea de bandera vuelve al Estado: conectividad cara de sostener.", "The flag carrier returns to the state: connectivity that is costly to sustain.")
idea_def("mdr_arg_cepo", "generic_oppression", {"stability_factor": -0.04, "receiving_investment_cost_modifier": 0.06, "inflation_cost_multiplier_modifier": 0.05},
         "Cepo cambiario", "Currency Controls", "Comprar dólares requiere permiso: nace el dólar blue.", "Buying dollars needs a permit: the blue dollar is born.")
idea_def("mdr_arg_precios_cuidados", "generic_trade", {"inflation_cost_multiplier_modifier": -0.03, "productivity_growth_modifier": -0.003, "stability_factor": 0.02},
         "Precios Cuidados", "Care Prices", "Precios máximos acordados para una canasta de productos.", "Agreed price ceilings on a basket of goods.")
idea_def("mdr_arg_holdouts", "gre_debt_to_the_ifc", {"receiving_investment_cost_modifier": 0.07, "stability_factor": -0.02},
         "Fondos buitre", "Vulture Funds", "Un juez de Nueva York bloquea los pagos mientras haya acreedores sin acuerdo.", "A New York judge blocks payments while holdout creditors remain.")
idea_def("mdr_arg_tarifazo", "great_depression3", {"stability_factor": -0.03, "tax_gain_multiplier_modifier": 0.04},
         "Tarifazo", "Tariff Hikes", "Luz, gas y agua suben para cerrar la brecha de subsidios.", "Electricity, gas and water rise to close the subsidy gap.")
idea_def("mdr_arg_fmi_2018", "egy_imf_idea", {"receiving_investment_cost_modifier": -0.03, "stability_factor": -0.03, "political_power_gain": -0.03},
         "Acuerdo con el FMI de 2018", "The 2018 IMF Agreement", "El mayor préstamo de la historia del Fondo: 57.000 millones de dólares y metas de déficit.", "The Fund's largest ever loan: 57 billion dollars and deficit targets.")
idea_def("mdr_arg_reestructuracion", "debt", {"interest_rate_multiplier_modifier": -0.04, "receiving_investment_cost_modifier": -0.02},
         "Deuda reestructurada", "Restructured Debt", "Canje con quita de intereses y plazos largos: el bono de 2020.", "A swap with interest haircuts and long maturities: the 2020 bonds.")
idea_def("mdr_arg_brecha", "great_depression2", {"stability_factor": -0.04, "inflation_cost_multiplier_modifier": 0.07},
         "Brecha cambiaria", "Exchange-Rate Gap", "El dólar blue vale el doble del oficial y los precios lo siguen.", "The blue dollar is worth double the official rate and prices follow it.")
idea_def("mdr_arg_superavit", "fra_market_dynamism", {"interest_rate_multiplier_modifier": -0.05, "receiving_investment_cost_modifier": -0.04, "stability_factor": 0.02},
         "Superávit fiscal", "Fiscal Surplus", "Cuentas ordenadas y menos inflación: los mercados vuelven a mirar.", "Orderly accounts and lower inflation: markets look again.")
idea_def("mdr_arg_dolarizacion", "currency_bitcoin", {"inflation_cost_multiplier_modifier": -0.1, "political_power_gain": -0.04, "stability_factor": -0.02},
         "Dolarización", "Dollarisation", "El dólar sustituye al peso: sin emisión, sin banco central propio.", "The dollar replaces the peso: no money printing, no central bank of our own.")
idea_def("mdr_arg_swap_eeuu", "globalized_trade_economy", {"receiving_investment_cost_modifier": -0.04, "stability_factor": 0.02},
         "Swap con el Tesoro de EE. UU.", "US Treasury Swap", "Una línea de 20.000 millones de dólares calma el mercado antes de las elecciones.", "A 20 billion dollar line calms the market before the elections.")
idea_def("mdr_arg_conocimiento", "generic_research", {"research_speed_factor": 0.04, "tax_gain_multiplier_modifier": 0.02},
         "Economía del conocimiento", "Knowledge Economy", "Software, biotecnología y servicios exportables con beneficios fiscales.", "Software, biotech and exportable services with tax breaks.")
idea_def("mdr_arg_cuevas", "cartels", {"tax_gain_multiplier_modifier": -0.04, "stability_factor": -0.02},
         "Las cuevas financieras", "The Financial Caves", "Un mercado paralelo de divisas absorbe parte de la economía.", "A parallel foreign-exchange market absorbs part of the economy.")


# ---- 2000-2003: peg, collapse, default ----
f("E1", [], 5, "focus_generic_currency_reforms", [ECO], [idea("mdr_arg_convertibilidad"), money(0.9)],
  "La convertibilidad", "The Convertibility Peg", "Desde 1991 un peso vale un dólar; con esa ancla el país entra en su cuarto año de recesión.",
  "Since 1991 one peso equals one dollar; on that anchor the country enters its fourth year of recession.", ai=40)
h("E2", [["E1"]], "imf", [ECO], [idea("mdr_arg_blindaje"), money(3.9)],
  "El blindaje financiero", "The Financial Shield", "En diciembre de 2000 el FMI, el Banco Mundial y España ofrecen 39.700 millones de dólares.",
  "In December 2000 the IMF, the World Bank and Spain offer 39.7 billion dollars.", avail="date > 2000.11.1", ai=35)
h("E3", [["E2"]], "focus_generic_financial_agreement", [ECO], [money(1.3), tidea("mdr_arg_ajuste", 365)],
  "El megacanje", "The Mega-Swap", "En junio de 2001 se cambian bonos por otros más largos y más caros: se gana tiempo y se pierde plata.",
  "In June 2001 bonds are swapped for longer, costlier ones: time is bought and money lost.", avail="date > 2001.6.1", ai=30)
h("E4", [["E3"]], "GENERIC_austerity_measures", [ECO, EXP], [stab(-0.03), money(0.7)],
  "Déficit cero", "Zero Deficit", "La ley de julio de 2001 recorta sueldos estatales y jubilaciones un 13% para igualar gastos e ingresos.",
  "The July 2001 law cuts public wages and pensions by 13% to match spending to revenue.", avail="date > 2001.7.1", ai=30)
h("E5", [["E4"]], "economic_collapse_plain", [ECO, STA], [tidea("mdr_arg_corralito", 540), stab(-0.04)],
  "El corralito", "The Corralito", "El 1 de diciembre de 2001 se limita a 250 pesos semanales el retiro de efectivo.",
  "On 1 December 2001 cash withdrawals are capped at 250 pesos a week.", avail="date > 2001.12.1", ai=40)
h("E6", [["E5"]], "economic_crisis", [ECO], [idea("mdr_arg_default"), money(1.7)],
  "El default", "The Default", "Rodríguez Saá anuncia la cesación de pagos sobre unos 95.000 millones de dólares de deuda pública.",
  "Rodríguez Saá announces the suspension of payments on about 95 billion dollars of public debt.", avail="date > 2001.12.22", ai=40)
h("E7A", [["E6"]], "focus_generic_stockpile_currency", [ECO], [rmidea("mdr_arg_convertibilidad"), idea("mdr_arg_pesificacion")],
  "El fin de la convertibilidad", "The End of Convertibility", "La Ley de Emergencia Pública de enero de 2002 termina con diez años de paridad: el peso flota.",
  "The January 2002 Public Emergency Law ends ten years of parity: the peso floats.", mutex=("E7B",), avail="date > 2002.1.5", ai=aim(30, (0.2, "has_government = fascism")))
h("E7B", [["E6"]], "dollars_money", [ECO], [rmidea("mdr_arg_convertibilidad"), idea("mdr_arg_dolarizacion"), pp(-23)],
  "La dolarización", "Dollarisation", "En lugar de devaluar, el país adopta el dólar de manera oficial como pedía parte del establishment.",
  "Instead of devaluing, the country officially adopts the dollar as part of the establishment demanded.", mutex=("E7A",), avail="date > 2002.1.5",
  ai=aim(1, (0, BLK)))
h("E8", [["E7A"]], "economic_banks", [ECO], [money(-1.1), stab(0.03)],
  "Pesificación asimétrica", "Asymmetric Pesification", "Los depósitos se pesifican a 1,40 por dólar y las deudas a 1: el Estado compensa a los bancos.",
  "Deposits convert at 1.40 pesos per dollar and debts at 1: the state compensates the banks.", avail="date > 2002.2.3", ai=30)
h("E9", [["E8"]], "economic_comitee", [ECO], [growth(), idea("mdr_arg_dolar_alto")],
  "Lavagna, el ministro de la recuperación", "Lavagna, Minister of Recovery", "Desde abril de 2002 un tipo de cambio alto, retenciones y superávit llevan el PIB a crecer a tasas chinas.",
  "From April 2002 a high exchange rate, export duties and surpluses drive GDP growth at near-Chinese rates.", avail="date > 2002.4.27", ai=40)
h("E10", [["E9"]], "economic_prosperity", [ECO, STA], [growth(), stab(0.04)],
  "La salida de la crisis", "The Way Out of the Crisis", "Cuatro años seguidos de crecimiento del 8% al 9% anual hasta 2007.",
  "Four straight years of 8-9% annual growth up to 2007.", avail="date > 2003.6.1", ai=35)
h("E11", [["E10"]], "focus_generic_financial_agreement", [ECO], [rmidea("mdr_arg_default"), money(2.3), idea("mdr_arg_reestructuracion")],
  "El canje de deuda de 2005", "The 2005 Debt Swap", "Con una quita de cerca del 65% el 76% de los acreedores acepta los nuevos bonos.",
  "With a haircut of about 65%, 76% of creditors accept the new bonds.", avail="date > 2005.3.1", ai=40)
h("E12", [["E11"]], "IMFC", [ECO], [idea("mdr_arg_desendeudamiento"), money(-3.1), pp(43)],
  "Cancelación de la deuda con el FMI", "Paying Off the IMF", "En enero de 2006 se pagan de una vez 9.800 millones de dólares y se rompe con el Fondo.",
  "In January 2006 9.8 billion dollars are paid in one go and the country breaks with the Fund.", avail="date > 2006.1.3", ai=35)
h("E13", [["E11"]], "Trade_with_the_east", [ECO, DIP], [money(1.9), opin("VEN", "mdr_arg_rel_25")],
  "Bonos para Venezuela", "Bonds for Venezuela", "Con los mercados cerrados, Chávez compra bonos argentinos por unos 7.000 millones de dólares.",
  "With markets closed, Chávez buys Argentine bonds worth about 7 billion dollars.", avail="date > 2005.6.1", ai=30)
h("E14", [["E10"]], "generic_bank", [ECO], [idea("mdr_arg_indec"), money(0.5), corr_up()],
  "La intervención del INDEC", "The INDEC Intervention", "Desde febrero de 2007 el índice de precios se acomoda para pagar menos deuda indexada.",
  "From February 2007 the price index is massaged to pay less on inflation-linked debt.", avail="date > 2007.2.1", ai=25)
h("E15", [["E12"]], "economic_nationalisation", [ECO, POL], [idea("mdr_arg_aerolineas"), pp(23)],
  "Aerolíneas Argentinas estatizada", "Aerolíneas Argentinas Nationalised", "En 2008 el Congreso aprueba la expropiación de la empresa española Marsans.",
  "In 2008 Congress approves expropriating the company from Spain's Marsans.", avail="date > 2008.7.1", ai=30)
h("E16", [["E12"]], "complete_nationalization", [ECO, POL], [idea("mdr_arg_anses"), money(4.1), party(P_FPV, 0.03)],
  "Estatización de las AFJP", "Nationalising the Pension Funds", "En noviembre de 2008 unos 30.000 millones de dólares de ahorros jubilatorios pasan a la ANSES.",
  "In November 2008 about 30 billion dollars of pension savings pass to the ANSES.", avail="date > 2008.11.20", ai=35)
h("E17", [["E16"]], "focus_generic_financial_agreement", [ECO], [money(1.5), growth()],
  "El canje de 2010", "The 2010 Swap", "Se reabre la oferta de bonos y se llega al 93% de adhesión a los canjes.",
  "The bond offer is reopened and 93% participation in the swaps is reached.", avail="date > 2010.6.1", ai=30)
h("E18", [["E17"]], "better_money", [ECO], [money(2.1), stab(0.02)],
  "Fondo del Bicentenario", "Bicentennial Fund", "Las reservas del Banco Central pagan deuda y financian el gasto: Redrado se va en 2010.",
  "Central bank reserves pay debt and fund spending: Redrado leaves in 2010.", avail="date > 2010.1.1", ai=25)
h("E19", [["E17"]], "economic_banks", [ECO, POL], [pp(23), corr_up()],
  "La nueva carta del Banco Central", "The New Central Bank Charter", "En 2012 la reforma permite al Banco Central financiar al Tesoro.",
  "The 2012 reform lets the central bank finance the Treasury.", avail="date > 2012.3.22", ai=25)
h("E20", [["E19"]], "black_market", [ECO, STA], [idea("mdr_arg_cepo"), idea("mdr_arg_cuevas")],
  "El cepo cambiario", "The Currency Controls", "Desde octubre de 2011 comprar dólares requiere autorización de la AFIP y nace el dólar blue.",
  "From October 2011 buying dollars needs AFIP approval and the blue dollar is born.", mutex=("E20B",), avail="date > 2011.10.28",
  ai=aim(25, (1.5, rp(6))))
h("E20B", [["E17"]], "classic_liberal_economy", [ECO], [pp(11), tidea("mdr_arg_dolar_alto", 730)],
  "Sin controles de cambio", "No Currency Controls", "Se mantiene el mercado libre de dólares pese a la presión sobre las reservas.",
  "The free dollar market is kept despite pressure on reserves.", mutex=("E20",), avail="date > 2011.10.28", ai=aim(3, (0, BLK)))
h("E21", [["E20"]], "economic_blue_print", [ECO], [idea("mdr_arg_precios_cuidados"), pp(17)],
  "Precios Cuidados", "Precios Cuidados", "El programa de 2014 fija precios máximos de unos cien productos de supermercado.",
  "The 2014 programme fixes price ceilings on about a hundred supermarket products.", avail="date > 2014.1.1", ai=30)
h("E22", [["E20"]], "federal_reserve", [ECO], [idea("mdr_arg_holdouts"), stab(-0.02)],
  "El fallo Griesa y los holdouts", "The Griesa Ruling and the Holdouts", "En 2014 un juez de Nueva York ordena pagar a los fondos que no entraron al canje y el país queda en default selectivo.",
  "In 2014 a New York judge orders payment to funds that stayed out of the swap and the country falls into selective default.", avail="date > 2014.6.16", ai=30)
h("E23", [["E21"]], "free_economic_zone", [ECO, EXP], [money(0.9), idea("mdr_arg_conocimiento")],
  "Ley de promoción del software", "Software Promotion Law", "Exenciones impositivas para exportadores de servicios del conocimiento.",
  "Tax exemptions for exporters of knowledge services.", avail="date > 2004.6.1", ai=20)
# 2015 fork: free the peso or keep control
h("E24A", [["E22"]], "arm_free_market", [ECO], [rmidea("mdr_arg_cepo"), rmidea("mdr_arg_holdouts"), money(2.7), stab(-0.03)],
  "Salida del cepo", "Lifting the Controls", "El 16 de diciembre de 2015 el peso se devalúa un 30% y se libera la compra de dólares.",
  "On 16 December 2015 the peso devalues 30% and dollar purchases are freed.", mutex=("E24B",), avail="date > 2015.12.15",
  ai=aim(2, (20, rp(1))))
h("E24B", [["E22"]], "central_planned_economy", [ECO], [pp(23), tidea("mdr_arg_cepo", 1460)],
  "Sostener el cepo", "Keeping the Controls", "Se prolonga el control de cambios con licencias de importación y un dólar oficial atrasado.",
  "Currency controls continue with import licences and a lagging official dollar.", mutex=("E24A",), avail="date > 2015.12.15",
  ai=aim(1, (0, BLK)))
h("E25", [["E24A"]], "Generic_Bakuninist_Collectivism", [ECO], [money(5.1), rmidea("mdr_arg_holdouts")],
  "El pago a los holdouts", "Paying the Holdouts", "En abril de 2016 se pagan 9.300 millones de dólares y se vuelve a los mercados.",
  "In April 2016 9.3 billion dollars are paid and the country returns to the markets.", avail="date > 2016.4.1", ai=40)
h("E26", [["E25"]], "ExpandTrade", [ECO], [money(2.8), growth()],
  "El bono a cien años", "The Hundred-Year Bond", "En 2017 el país coloca un título a 100 años con un rendimiento del 7,9%.",
  "In 2017 the country places a 100-year bond yielding 7.9%.", avail="date > 2017.6.1", ai=30)
h("E27", [["E25"]], "enviroment_tax", [ECO], [idea("mdr_arg_tarifazo"), money(1.3)],
  "El tarifazo", "The Tariff Hikes", "Se recortan subsidios a luz, gas y transporte con aumentos de varios cientos por ciento.",
  "Subsidies to power, gas and transport are cut with increases of several hundred percent.", avail="date > 2016.2.1", ai=30)
h("E28", [["E26"]], "delerlict_property_tax", [ECO], [money(0.8), corr_down()],
  "El blanqueo de capitales", "The Capital Amnesty", "La ley de 2016 hace aflorar 117.000 millones de dólares no declarados.",
  "The 2016 law brings out 117 billion dollars in undeclared funds.", avail="date > 2016.10.1", ai=25)
h("E29", [["E26", "E27"]], "economic_crisis", [ECO, STA], [stab(-0.05), money(-1.5)],
  "La corrida cambiaria de 2018", "The 2018 Currency Run", "Tras la sequía y el aumento de tasas en EE. UU. el peso pierde la mitad de su valor.",
  "After the drought and rising US rates the peso loses half its value.", avail="date > 2018.4.27", ai=30)
h("E30", [["E29"]], "IMFC", [ECO], [idea("mdr_arg_fmi_2018"), money(6.1)],
  "El acuerdo con el FMI de 2018", "The 2018 IMF Agreement", "Un Stand-By de 57.000 millones de dólares, el mayor de la historia del Fondo.",
  "A 57 billion dollar Stand-By, the largest in the Fund's history.", avail="date > 2018.6.20", ai=40)
h("E31", [["E30"]], "black_market", [ECO], [stab(-0.03), tidea("mdr_arg_cepo", 720)],
  "El reperfilamiento y el nuevo cepo", "Reprofiling and the New Controls", "Después de las PASO, en agosto de 2019 se alargan plazos de bonos y el 1 de septiembre vuelven los controles de cambio.",
  "After the PASO, in August 2019 bond maturities are stretched and on 1 September currency controls return.", avail="date > 2019.8.28", ai=30)
# 2020s
h("E32", [["E31"]], "Generic_Big_Ben02", [ECO], [rmidea("mdr_arg_default"), idea("mdr_arg_reestructuracion"), money(2.2)],
  "La reestructuración de Guzmán", "Guzmán's Restructuring", "En agosto de 2020 el canje de 65.000 millones de dólares evita un nuevo default.",
  "In August 2020 a 65 billion dollar swap avoids a new default.", avail="date > 2020.8.4", ai=40)
h("E33", [["E31"]], "Generic_Loadsamoney", [ECO, STA], [money(-2.9), stab(0.04)],
  "IFE y ATP", "IFE and ATP", "Subsidios de emergencia a familias y pagos de sueldos de empresas durante la pandemia.",
  "Emergency family stipends and company payroll support during the pandemic.", avail="date > 2020.4.1", ai=35)
h("E34", [["E32"]], "federal_reserve", [ECO], [money(2.7), pp(-17)],
  "El acuerdo de 2022 con el FMI", "The 2022 IMF Agreement", "Un programa de facilidades extendidas por 44.000 millones refinancia la deuda de 2018.",
  "An extended facilities programme of 44 billion refinances the 2018 debt.", avail="date > 2022.3.25", ai=35)
h("E35", [["E34"]], "economic_crisis", [ECO, STA], [idea("mdr_arg_brecha"), stab(-0.03)],
  "El dólar blue a mil", "The Blue Dollar at a Thousand", "Con sequía histórica y reservas vacías la brecha cambiaria llega al 200% en 2023.",
  "With a historic drought and empty reserves the exchange-rate gap hits 200% in 2023.", avail="date > 2023.1.1", ai=30)
# 2023 fork
h("E36A", [["E35"]], "Generic_British_Soldier_Flag", [ECO], [rmidea("mdr_arg_brecha"), idea("mdr_arg_motosierra"), stab(-0.02), money(1.9)],
  "Devaluación y ajuste de Milei", "Milei's Devaluation and Adjustment", "El 12 de diciembre de 2023 el peso pierde 54% y se recorta el gasto público un 30%.",
  "On 12 December 2023 the peso loses 54% and public spending is cut by 30%.", mutex=("E36B", "E36C"), avail="date > 2023.12.11",
  ai=aim(2, (25, rp(16))))
h("E36B", [["E35"]], "dollars_money", [ECO], [idea("mdr_arg_dolarizacion"), rmidea("mdr_arg_brecha")],
  "Dolarizar la economía", "Dollarise the Economy", "La promesa de campaña se cumple: se cierra el Banco Central.",
  "The campaign promise is kept: the central bank is closed.", mutex=("E36A", "E36C"), avail="date > 2023.12.11", ai=aim(1, (0, BLK)))
h("E36C", [["E35"]], "Generic_Loadsamoney", [ECO], [money(-1.7), stab(0.03)],
  "Plan platita", "The Cash-Handout Plan", "Bonos y devoluciones del IVA para sostener el consumo en el año electoral.",
  "Bonuses and VAT refunds to sustain consumption in the election year.", mutex=("E36A", "E36B"), avail="date > 2023.12.11", ai=aim(1, (0, BLK)))
h("E37", [["E36A"]], "classic_liberal_economy", [ECO], [idea("mdr_arg_superavit"), money(1.9)],
  "Déficit cero y baja de inflación", "Zero Deficit and Falling Inflation", "En 2024 se logra superávit financiero y la inflación mensual cae de 25% a 3%.",
  "In 2024 a financial surplus is reached and monthly inflation falls from 25% to 3%.", avail="date > 2024.6.1", ai=40)
h("E38", [["E37"]], "free_economic_zones", [ECO], [rmidea("mdr_arg_cepo"), growth()],
  "El fin del cepo para las personas", "The End of Controls for Individuals", "El 14 de abril de 2025 se libera la compra de dólares con bandas de flotación.",
  "On 14 April 2025 dollar purchases are freed with floating bands.", avail="date > 2025.4.14", ai=40)
h("E39", [["E38"]], "ExpandTrade", [ECO, DIP], [idea("mdr_arg_swap_eeuu"), opin("USA", "mdr_arg_rel_25")],
  "El swap con el Tesoro de EE. UU.", "The US Treasury Swap", "En octubre de 2025 Washington ofrece una línea de 20.000 millones de dólares antes de las legislativas.",
  "In October 2025 Washington offers a 20 billion dollar line before the midterms.", avail="date > 2025.10.1", ai=35)
# Structural policy
h("E40", [["E9"]], "focus_generic_industry_investment", [ECO, IND], [build(PAMPAS, "industrial_complex"), build(CORD, "industrial_complex")],
  "Sustitución de importaciones", "Import Substitution", "La devaluación vuelve competitivas a la industria metalmecánica y textil.",
  "The devaluation makes metalworking and textiles competitive again.", ai=30)
h("E41", [["E40"]], "industrialization", [ECO, IND], [build(CORD, "arms_factory"), money(0.9)],
  "El polo automotor de Córdoba", "The Córdoba Auto Cluster", "Renault, Fiat y Volkswagen producen para Brasil y el Mercosur.",
  "Renault, Fiat and Volkswagen build for Brazil and Mercosur.", ai=25)
h("E42", [["E40"]], "industry_civilian", [ECO, IND], [build(PAMPAS, "industrial_complex", 2)],
  "Zárate y el cinturón del Gran Buenos Aires", "Zárate and the Greater Buenos Aires Belt", "Toyota, Ford y plantas de autopartes en el corredor industrial del Paraná.",
  "Toyota, Ford and parts plants along the Paraná industrial corridor.", ai=25)
h("E43", [["E41"]], "economic_tech", [ECO, RES], [idea("mdr_arg_conocimiento"), build(PAMPAS, "mdr_regional_university")],
  "Polo tecnológico", "Technology Hub", "Software, biotecnología y servicios para exportar desde Buenos Aires y Córdoba.",
  "Software, biotech and services to export from Buenos Aires and Córdoba.", avail="date > 2005.1.1", ai=25)
h("E44", [["E43"]], "economic_it", [ECO, RES], [build(PAMPAS, "mdr_data_center"), growth()],
  "Unicornios argentinos", "Argentine Unicorns", "Mercado Libre, Globant y otras compañías llegan a cotizar en Nueva York.",
  "Mercado Libre, Globant and others list in New York.", avail="date > 2010.1.1", ai=20)
h("E45", [["E40"]], "economic_roads_new", [ECO, EXP], [build(PAMPAS, "infrastructure"), build(CUYO, "infrastructure")],
  "Autopistas y corredores", "Motorways and Corridors", "Rutas 5, 7 y 14 más anchas para mover granos y personas.",
  "Wider Routes 5, 7 and 14 to move grain and people.", ai=25)
h("E46", [["E45"]], "economic_railroads", [ECO, EXP], [build(PAMPAS, "infrastructure"), build(NOA, "infrastructure")],
  "Trenes de carga y Belgrano Cargas", "Freight Trains and Belgrano Cargas", "Se rehacen 1.500 km de vía hacia los puertos del Gran Rosario.",
  "1,500 km of track are rebuilt toward the Greater Rosario ports.", avail="date > 2013.1.1", ai=25)
h("E47", [["E40"]], "economic_nationalisation", [ECO, POL], [pp(17), money(-0.7)],
  "Los trenes vuelven al Estado", "Trains Return to the State", "Tras la tragedia de Once en 2012 se rescinden las concesiones de ferrocarriles.",
  "After the 2012 Once tragedy the railway concessions are cancelled.", avail="date > 2012.2.22", ai=20)
h("E48", [["E36A"]], "economic_privatisation", [ECO], [money(1.7), corr_down()],
  "Privatizaciones y desregulación", "Privatisations and Deregulation", "Empresas públicas en venta y cientos de regulaciones derogadas.",
  "Public companies for sale and hundreds of regulations repealed.", avail="date > 2024.1.1", ai=35)
h("E49", [["E48"]], "free_economic_zone", [ECO, ENV], [build(PATA, "industrial_complex"), money(1.1)],
  "El RIGI", "The RIGI", "El Régimen de Incentivo para Grandes Inversiones da estabilidad fiscal por 30 años.",
  "The Large Investment Incentive Regime gives 30 years of fiscal stability.", avail="date > 2024.7.1", ai=35)
h("E50", [["E10"]], "expand_finance_ministry", [ECO], [corr_down(), money(0.6)],
  "Reforma del sistema tributario", "Tax System Reform", "Mejor recaudación con más fiscalización de la AFIP.",
  "Better collection with stronger AFIP enforcement.", ai=25)
h("E51", [["E50"]], "integrated_economies", [ECO, EXP], [money(1.1), idea("mdr_arg_coparticipacion")],
  "Coparticipación federal", "Federal Revenue Sharing", "Se renegocia con las provincias el reparto de impuestos nacionales.",
  "The split of national taxes with the provinces is renegotiated.", avail="date > 2008.1.1", ai=20)
h("E52", [["E14"]], "anarchist_economy", [ECO], [stab(-0.02), pp(29)],
  "Impuesto a la riqueza", "Wealth Tax", "El aporte solidario de 2020 grava fortunas de más de 200 millones de pesos.",
  "The 2020 solidarity contribution taxes fortunes above 200 million pesos.", avail="date > 2020.12.1", ai=20)
h("E53", [["E1"]], "arm_shadow_economy", [ECO, POL], [corr_up(), pp(-11)],
  "Economía en negro", "The Informal Economy", "Cuatro de cada diez trabajadores no aportan al sistema.",
  "Four in ten workers pay nothing into the system.", ai=15)
h("E54", [["E53"]], "focus_generic_industrialists", [ECO, STA], [stab(0.02), corr_down()],
  "Monotributo y formalización", "Monotax and Formalisation", "Un régimen simple para pequeños contribuyentes que los saca de la informalidad.",
  "A simple regime for small taxpayers that brings them out of informality.", ai=20)

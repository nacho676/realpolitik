# Economy branch: NAFTA/USMCA, the maquiladoras, the Bajio industrial belt, free trade treaties, remittances, tourism, farming, mining.
# Runs inside make_mexico.py.

# ---- spirits ----
idea_def("mdr_mex_nafta", "generic_trade", {"tax_gain_multiplier_modifier": 0.04, "productivity_growth_modifier": 0.002},
         "Madurez del TLCAN", "NAFTA Maturity", "Seis años de libre comercio con Estados Unidos y Canadá: 80% de las exportaciones van al norte.", "Six years of free trade with the United States and Canada: 80% of exports go north.")
idea_def("mdr_mex_maquila", "construct_factory", {"tax_gain_multiplier_modifier": 0.04, "productivity_growth_modifier": 0.003, "stability_factor": -0.01},
         "Maquiladoras del norte", "Northern Maquiladoras", "Ensambladoras en Ciudad Juárez, Tijuana y Monterrey, con salarios bajos y poco valor agregado.", "Assembly plants in Ciudad Juárez, Tijuana and Monterrey, with low wages and little added value.")
idea_def("mdr_mex_auto_belt", "construct_factory", {"productivity_growth_modifier": 0.004, "research_speed_factor": 0.02},
         "Cinturón automotor del Bajío", "Bajío Automotive Belt", "Nissan, GM, Honda, Mazda y Audi hacen coches para el mercado de Estados Unidos.", "Nissan, GM, Honda, Mazda and Audi build cars for the United States market.")
idea_def("mdr_mex_aerospace", "agricultural_investments_idea", {"research_speed_factor": 0.03, "productivity_growth_modifier": 0.002},
         "Clúster aeroespacial de Querétaro", "Querétaro Aerospace Cluster", "Fuselajes, turbinas y arneses para Bombardier, Safran y GE.", "Fuselages, turbines and harnesses for Bombardier, Safran and GE.")
idea_def("mdr_mex_electronics", "construct_factory", {"research_speed_factor": 0.03, "tax_gain_multiplier_modifier": 0.02},
         "Valle del Silicio mexicano", "Mexican Silicon Valley", "Guadalajara fabrica computadoras y celulares para medio mundo.", "Guadalajara builds computers and phones for half the world.")
idea_def("mdr_mex_remittances", "entrepot_trade", {"stability_factor": 0.03, "tax_gain_multiplier_modifier": 0.02},
         "Remesas de los migrantes", "Migrant Remittances", "Más de 20.000 millones de dólares al año llegan de los mexicanos que viven en el norte.", "More than 20 billion dollars a year arrive from Mexicans living in the north.")
idea_def("mdr_mex_tourism", "generic_tourism", {"tax_gain_multiplier_modifier": 0.03, "stability_factor": 0.01},
         "Turismo de sol y playa", "Sun and Beach Tourism", "Cancún, Los Cabos y Puerto Vallarta reciben a millones de visitantes.", "Cancún, Los Cabos and Puerto Vallarta receive millions of visitors.")
idea_def("mdr_mex_pacific_alliance", "generic_trade", {"tax_gain_multiplier_modifier": 0.02, "productivity_growth_modifier": 0.002},
         "Alianza del Pacífico", "Pacific Alliance", "Mercado común con Chile, Colombia y Perú.", "A common market with Chile, Colombia and Peru.")
idea_def("mdr_mex_usmca", "generic_trade", {"tax_gain_multiplier_modifier": 0.05, "productivity_growth_modifier": 0.003, "stability_factor": 0.02},
         "T-MEC", "USMCA", "Nuevas reglas de origen, salarios mínimos en el sector automotor y revisión cada seis años.", "New rules of origin, minimum wages in the auto sector and a review every six years.")
idea_def("mdr_mex_nearshoring", "construct_factory", {"tax_gain_multiplier_modifier": 0.05, "productivity_growth_modifier": 0.004},
         "Nearshoring", "Nearshoring", "Las empresas que salen de China buscan fábricas a un día de camión de Texas.", "Companies leaving China look for factories a day's truck ride from Texas.")
idea_def("mdr_mex_corn_crisis", "farmers", {"stability_factor": -0.02, "tax_gain_multiplier_modifier": -0.01},
         "Crisis del maíz", "Corn Crisis", "El maíz de Iowa llega más barato que el de Sinaloa y los campesinos pierden el mercado.", "Iowa corn arrives cheaper than Sinaloa's and farmers lose the market.")
idea_def("mdr_mex_agri_exports", "agricultural_investments_idea", {"tax_gain_multiplier_modifier": 0.03, "productivity_growth_modifier": 0.002},
         "Hortalizas y aguacates", "Vegetables and Avocados", "Tomate, berries y aguacate de Michoacán, listos para el supermercado norteamericano.", "Tomatoes, berries and Michoacán avocados, ready for the North American supermarket.")
idea_def("mdr_mex_telmex", "international_bankers", {"tax_gain_multiplier_modifier": -0.01, "political_power_gain": -0.01},
         "El poder de Telmex y Televisa", "Telmex and Televisa Power", "Dos grupos que controlan teléfono, internet y televisión.", "Two groups that control phone, internet and television.")
idea_def("mdr_mex_competition", "democracy", {"productivity_growth_modifier": 0.003, "tax_gain_multiplier_modifier": 0.02},
         "Competencia económica", "Economic Competition", "Un regulador con dientes y menos monopolios.", "A regulator with teeth and fewer monopolies.")
idea_def("mdr_mex_afore", "international_bankers", {"tax_gain_multiplier_modifier": 0.02, "stability_factor": 0.01},
         "Fondos de pensiones privados", "Private Pension Funds", "Los trabajadores ahorran en cuentas individuales administradas por las Afores.", "Workers save in individual accounts run by the Afores.")
idea_def("mdr_mex_fobaproa", "international_bankers", {"tax_gain_multiplier_modifier": -0.02, "stability_factor": -0.01},
         "La carga del Fobaproa", "The Fobaproa Burden", "La deuda del rescate bancario de 1995 sigue pesando en el presupuesto.", "The debt of the 1995 bank bailout still weighs on the budget.")
idea_def("mdr_mex_hacienda", "public_service_investment_idea", {"tax_gain_multiplier_modifier": 0.04},
         "Mejor recaudación", "Better Tax Collection", "El SAT recauda más con facturación electrónica y menos evasión.", "The SAT collects more with electronic invoicing and less evasion.")
idea_def("mdr_mex_minimum_wage", "Labor_Reform", {"stability_factor": 0.04, "tax_gain_multiplier_modifier": -0.01},
         "Salario mínimo en alza", "Rising Minimum Wage", "El mínimo sube más del doble en siete años.", "The minimum wage more than doubles in seven years.")
idea_def("mdr_mex_outsourcing_ban", "Labor_Reform", {"stability_factor": 0.03, "productivity_growth_modifier": -0.001},
         "Fin de la subcontratación", "End of Outsourcing", "Los trabajadores pasan a la nómina de la empresa que los usa y reparten utilidades.", "Workers move onto the payroll of the firm that uses them and share profits.")
idea_def("mdr_mex_lithium", "generic_exploit_mines_edit", {"tax_gain_multiplier_modifier": 0.02, "political_power_gain": 0.02},
         "Litio de la nación", "Lithium of the Nation", "El litio queda reservado para el Estado desde 2022.", "Lithium is reserved for the state from 2022.")
idea_def("mdr_mex_mining", "generic_exploit_mines_edit", {"tax_gain_multiplier_modifier": 0.03, "productivity_growth_modifier": 0.002},
         "Primer productor mundial de plata", "World's Top Silver Producer", "Zacatecas, Chihuahua y Sonora sacan plata, cobre y oro.", "Zacatecas, Chihuahua and Sonora yield silver, copper and gold.")
idea_def("mdr_mex_interoceanic", "construct_factory", {"productivity_growth_modifier": 0.003, "tax_gain_multiplier_modifier": 0.02},
         "Corredor Interoceánico", "Interoceanic Corridor", "Un tren y diez parques industriales en el Istmo de Tehuantepec.", "A railway and ten industrial parks across the Isthmus of Tehuantepec.")
idea_def("mdr_mex_train_maya", "generic_tourism", {"tax_gain_multiplier_modifier": 0.02, "stability_factor": 0.01},
         "Tren Maya", "Maya Train", "1.500 km de vías por la península de Yucatán.", "1,500 km of track across the Yucatán peninsula.")
idea_def("mdr_mex_nafta_shock", "generic_protest", {"stability_factor": -0.03, "tax_gain_multiplier_modifier": -0.03},
         "Aranceles de Estados Unidos", "United States Tariffs", "Washington sube los aranceles y exige renegociar.", "Washington raises tariffs and demands a renegotiation.")
idea_def("mdr_mex_diversified", "agricultural_investments_idea", {"tax_gain_multiplier_modifier": 0.04, "productivity_growth_modifier": 0.004},
         "Economía diversificada", "Diversified Economy", "Menos dependencia de un solo cliente y de un solo producto.", "Less reliance on a single customer and a single product.")
idea_def("mdr_mex_informal", "Labor_Reform", {"stability_factor": 0.03, "tax_gain_multiplier_modifier": 0.02},
         "Formalización del empleo", "Job Formalisation", "Menos trabajo informal y más afiliados al seguro social.", "Less informal work and more members of social security.")
idea_def("mdr_mex_fintech", "international_bankers", {"productivity_growth_modifier": 0.003, "research_speed_factor": 0.02},
         "Tecnofinanzas", "Fintech", "Pagos por celular y bancos digitales para quienes nunca tuvieron cuenta.", "Mobile payments and digital banks for people who never had an account.")
idea_def("mdr_mex_cnbv_stable", "international_bankers", {"tax_gain_multiplier_modifier": 0.03, "stability_factor": 0.02},
         "Peso estable", "A Stable Peso", "Metas de inflación, banco central autónomo y reservas altas.", "Inflation targeting, an autonomous central bank and high reserves.")

# ---- trunk ----
f("E1", [], 5, "MEX_Economic_reform", [ECO], [idea("mdr_mex_nafta"), pp(23)],
  "El TLCAN, seis años después", "NAFTA, Six Years On", "Desde 1994 el comercio con Estados Unidos y Canadá crece cada año. México es ya su tercer socio comercial.",
  "Since 1994 trade with the United States and Canada has grown every year. Mexico is already its third trading partner.", ai=40)
f("E2", [["E1"]], 10, "MEX_Industrialize_the_north", [ECO, IND], [idea("mdr_mex_maquila"), build(CHI, "industrial_complex")],
  "Maquiladoras del norte", "Northern Maquiladoras", "Ciudad Juárez, Tijuana y Monterrey se llenan de ensambladoras con insumos importados.",
  "Ciudad Juárez, Tijuana and Monterrey fill with assembly plants running on imported inputs.", ai=35)
f("E3", [["E1"]], 10, "construct_factory", [ECO, IND], [idea("mdr_mex_auto_belt"), build(GTO, "industrial_complex")],
  "El cinturón automotor del Bajío", "The Bajío Auto Belt", "Guanajuato, Querétaro y Aguascalientes se vuelven una de las zonas de coches más grandes del continente.",
  "Guanajuato, Querétaro and Aguascalientes become one of the continent's biggest car regions.", ai=35)
f("E4", [["E3"]], 10, "economic_machina_tools_factory", [ECO, RES], [idea("mdr_mex_aerospace"), build(GTO, "industrial_complex")],
  "Clúster aeroespacial de Querétaro", "Querétaro Aerospace Cluster", "En 2005 llega Bombardier, y después Safran, GE y Airbus Helicopters.",
  "In 2005 Bombardier arrives, followed by Safran, GE and Airbus Helicopters.", avail="date > 2005.1.1", ai=30)
f("E5", [["E2"]], 10, "economic_it", [ECO, RES], [idea("mdr_mex_electronics"), build(JAL, "industrial_complex")],
  "Guadalajara, el valle del silicio", "Guadalajara, the Silicon Valley", "IBM, Intel, Flextronics y Foxconn instalan plantas en Jalisco.",
  "IBM, Intel, Flextronics and Foxconn set up plants in Jalisco.", ai=30)
f("E6", [["E1"]], 10, "European_Society", [ECO, DIP], [opin("FRA", "mdr_mex_rel_15"), opin("GER", "mdr_mex_rel_15"), opin("SPR", "mdr_mex_rel_15"), growth()],
  "Tratado con la Unión Europea", "Treaty with the European Union", "El acuerdo de 2000 abre el mercado europeo para autos, tequila y electrónica.",
  "The 2000 agreement opens the European market to cars, tequila and electronics.", avail="date > 2000.7.1", ai=45)
f("E7", [["E6"]], 10, "Generic_Republican_Japanese_Diplomacy", [ECO, DIP], [opin("JAP", "mdr_mex_rel_25"), money(0.07)],
  "Acuerdo de Asociación con Japón", "Partnership Agreement with Japan", "En 2005 entra en vigor un acuerdo que trae a Toyota, Mazda y Honda.",
  "In 2005 an agreement takes effect that brings Toyota, Mazda and Honda.", avail="date > 2005.4.1", ai=40)
f("E8", [["E7"]], 10, "align_to_pacific_alliance", [ECO, DIP], [idea("mdr_mex_pacific_alliance"), opin("CHL", "mdr_mex_rel_15"), opin("COL", "mdr_mex_rel_15"), opin("PRU", "mdr_mex_rel_15")],
  "Alianza del Pacífico", "Pacific Alliance", "Con Chile, Colombia y Perú, un bloque abierto al Pacífico.",
  "With Chile, Colombia and Peru, a bloc open to the Pacific.", avail="date > 2011.6.1", ai=40)
f("E9", [["E8"]], 10, "IND_silkroad", [ECO, DIP], [opin("JAP", "mdr_mex_rel_15"), opin("AST", "mdr_mex_rel_15"), money(0.09)],
  "Tratado Transpacífico (CPTPP)", "Trans-Pacific Partnership (CPTPP)", "En 2018 México firma con 10 países del Pacífico, aun cuando Estados Unidos se retira.",
  "In 2018 Mexico signs with 10 Pacific countries even as the United States withdraws.", avail="date > 2018.3.1", ai=35)
f("E10", [["E9", "E6"]], 15, "MEX_5_Year_plan", [ECO], [idea("mdr_mex_usmca"), opin("USA", "mdr_mex_rel_15"), opin("CAN", "mdr_mex_rel_15"), growth()],
  "El T-MEC", "The USMCA", "Entra en vigor en 2020 con reglas de origen más duras y salarios mínimos para el sector automotor.",
  "It takes effect in 2020 with tougher rules of origin and wage floors for the auto sector.", avail="date > 2018.10.1", ai=50)

# ---- industry ----
f("E11", [["E2"]], 10, "Generic_Loadsamoney", [ECO], [money(0.07), flag("mdr_mex_remesas")],
  "Remesas de los migrantes", "Migrant Remittances", "Los mexicanos del norte mandan a casa más dinero que el petróleo o el turismo.",
  "Mexicans in the north send home more money than oil or tourism.", ai=35)
f("E12", [["E11"]], 10, "economic_banks", [ECO], [idea("mdr_mex_remittances"), stab(0.02)],
  "Banco para el migrante", "Bank for the Migrant", "Giros baratos y cuentas en dólares para las familias de los migrantes.",
  "Cheap transfers and dollar accounts for migrants' families.", avail="date > 2003.1.1", ai=25)
f("E13", [["E3"]], 10, "construct_factory", [ECO, IND], [build(NLE, "industrial_complex"), build(COA, "industrial_complex")],
  "Cadenas de proveedores", "Supplier Chains", "Autopartes, acero y plástico, a cien kilómetros de las ensambladoras.",
  "Auto parts, steel and plastic within a hundred kilometres of the assembly plants.", ai=25)
f("E14", [["E13"]], 10, "Generic_Hammer_Star", [ECO, IND], [build(NLE, "arms_factory"), money(0.05)],
  "Industria pesada de Monterrey", "Monterrey Heavy Industry", "Cemex, Vitro, Alfa y Ternium compiten ya en mercados del mundo.",
  "Cemex, Vitro, Alfa and Ternium already compete in markets worldwide.", ai=25)
f("E15", [["E14"]], 10, "steel_production", [ECO, IND], [build(SIN, "industrial_complex"), money(0.05)],
  "Acero de Lázaro Cárdenas", "Lázaro Cárdenas Steel", "El puerto del Pacífico se vuelve la salida de acero y minerales.",
  "The Pacific port becomes the outlet for steel and minerals.", ai=20)
f("E16", [["E5"]], 10, "economic_internet", [ECO, RES], [build(JAL, "internet_station"), pp(13)],
  "Red nacional de fibra óptica", "National Fibre Network", "La Comisión Federal de Electricidad tiende fibra por todo el país.",
  "The Federal Electricity Commission lays fibre across the country.", avail="date > 2009.1.1", ai=25)
f("E17", [["E5"]], 10, "focus_generic_conference", [ECO, RES], [pp(11), money(0.05)],
  "Centros de diseño electrónico", "Electronics Design Centres", "De ensamblar a diseñar: ingenieros mexicanos hacen chips y software.",
  "From assembling to designing: Mexican engineers make chips and software.", avail="date > 2008.1.1", ai=20)
f("E18", [["E4"]], 10, "Generic_Transport_Aircraft", [ECO, AIR], [build(GTO, "air_base"), money(0.05)],
  "Aeropuerto del Bajío", "Bajío Airport", "Una terminal de carga para sacar las exportaciones por avión.",
  "A cargo terminal to ship exports by air.", ai=15)

# ---- finance and trade policy ----
f("E19", [["E1"]], 10, "economic_banks", [ECO], [idea("mdr_mex_fobaproa"), corr_up()],
  "El rescate bancario: Fobaproa", "The Bank Bailout: Fobaproa", "La deuda del rescate de 1995 se vuelve deuda pública. Hay que pagarla durante décadas.",
  "The 1995 bailout debt becomes public debt. It has to be paid for decades.", ai=25)
f("E20", [["E19"]], 10, "focus_generic_currency_reforms", [ECO], [idea("mdr_mex_cnbv_stable")],
  "Banco central autónomo y metas de inflación", "Autonomous Central Bank and Inflation Targets", "Banxico fija el objetivo en 3% y deja flotar el peso.",
  "Banxico sets the target at 3% and lets the peso float.", avail="date > 2001.1.1", ai=40)
f("E21", [["E20"]], 10, "IMF_Bailout_Focus_Icon", [ECO], [money(0.11), flag("mdr_mex_flexible_credit_line")],
  "Línea de crédito flexible del FMI", "IMF Flexible Credit Line", "En 2009 México es el primer país con acceso preventivo a la línea de crédito flexible.",
  "In 2009 Mexico is the first country with precautionary access to the flexible credit line.", avail="date > 2009.4.1", ai=30)
f("E22", [["E19"]], 10, "economic_blue_print", [ECO], [idea("mdr_mex_afore"), money(0.05)],
  "Afores: pensiones individuales", "Afores: Individual Pensions", "El sistema de pensiones privadas, nacido en 1997, ya tiene millones de afiliados.",
  "The private pension system, born in 1997, already has millions of members.", ai=25)
f("E23", [["E20"]], 10, "MEX_Economic_reform", [ECO, COR], [idea("mdr_mex_hacienda"), corr_down()],
  "Reforma hacendaria de 2013", "The 2013 Tax Reform", "Impuesto sobre la renta más alto a los ricos y fin de los regímenes especiales.",
  "A higher income tax on the rich and the end of special regimes.", avail="date > 2013.9.1", ai=40)
f("E24", [["E23"]], 10, "economic_it", [ECO], [idea("mdr_mex_fintech")],
  "Ley Fintech de 2018", "The 2018 Fintech Law", "Reglas para pagos digitales, criptomonedas y bancos sin sucursales.",
  "Rules for digital payments, cryptocurrencies and branchless banks.", avail="date > 2018.3.1", ai=25)
f("E25", [["E6"]], 10, "ExpandTrade", [ECO, DIP], [opin("BRA", "mdr_mex_rel_15"), opin("ARG", "mdr_mex_rel_15"), money(0.05)],
  "Acuerdos con Mercosur", "Agreements with Mercosur", "Tratados parciales de complementación con Brasil y Argentina.",
  "Partial complementation agreements with Brazil and Argentina.", ai=25)
f("E26", [["E7"]], 10, "Trade_with_the_east", [ECO, DIP], [opin("KOR", "mdr_mex_rel_15"), opin("CHI", "mdr_mex_rel_15")],
  "Corea y China como socios", "Korea and China as Partners", "Kia, Hyundai y Samsung abren plantas en el norte; China es el segundo proveedor de importaciones.",
  "Kia, Hyundai and Samsung open plants in the north; China becomes the second source of imports.", avail="date > 2008.1.1", ai=25)

# ---- competition and labor ----
f("E27", [["E6"]], 10, "MEX_Capitalismo_opresor", [ECO, COR], [idea("mdr_mex_telmex")],
  "El poder de Telmex y Televisa", "Telmex and Televisa Power", "Dos grupos concentran la telefonía, el internet y la televisión abierta.",
  "Two groups concentrate telephony, internet and broadcast television.", ai=15)
f("E28", [["E27"], ["P17"]], 10, "focus_generic_commission", [ECO, COR], [rmidea("mdr_mex_telmex"), idea("mdr_mex_competition")],
  "Competencia con dientes", "Competition With Teeth", "Un regulador puede obligar a las dominantes a dar acceso a sus rivales.",
  "A regulator can force dominant firms to give access to their rivals.", avail="date > 2013.6.1", ai=40)
f("E29", [["E10"]], 10, "labor_unions", [ECO, STA], [idea("mdr_mex_outsourcing_ban"), stab(0.03)],
  "Reforma laboral de 2019", "The 2019 Labour Reform", "Votos secretos en los contratos colectivos y un nuevo centro de conciliación.",
  "Secret ballots on collective contracts and a new conciliation centre.", avail="date > 2019.4.1", ai=35)
f("E30", [["E29"]], 10, "Generic_Working_Class_Family", [ECO, STA], [idea("mdr_mex_minimum_wage"), stab(0.03)],
  "El salario mínimo se duplica", "The Minimum Wage Doubles", "De 88 pesos al día en 2018 a más de 200 en 2024.",
  "From 88 pesos a day in 2018 to over 200 in 2024.", avail="date > 2019.1.1", ai=35)
f("E31", [["E29"]], 10, "focus_generic_low_cost_housing", [ECO, STA], [money(-0.05), stab(0.03)],
  "Fin de la subcontratación", "End of Outsourcing", "La reforma de 2021 prohíbe subcontratar personal; las plantillas se reparten utilidades.",
  "The 2021 reform bans subcontracting personnel; staff share in profits.", avail="date > 2021.4.1", ai=30)
f("E32", [["E30"]], 10, "focus_generic_full_employment", [ECO, STA], [stab(0.03), pp(19)],
  "Jornada de 40 horas", "The 40-Hour Week", "De seis días de 8 horas a una jornada gradual de 40 horas.",
  "From six days of 8 hours to a gradual 40-hour week.", avail="date > 2024.10.1", ai=25)
f("E33", [["E22"]], 10, "Generic_Workers_Democracy", [ECO, STA], [idea("mdr_mex_informal")],
  "Formalizar el empleo", "Formalising Employment", "Casi 55% del empleo es informal. Cada trabajador que cotiza paga impuestos y se jubila.",
  "Almost 55% of employment is informal. Every worker who contributes pays taxes and retires.", avail="date > 2004.1.1", ai=20)

# ---- farming ----
f("E34", [["E1"]], 10, "MEX_Socialism_in_rural_areas", [ECO, STA], [idea("mdr_mex_corn_crisis"), stab(-0.02)],
  "El maíz bajo el TLCAN", "Corn Under NAFTA", "En 2008 se liberaliza el maíz y el frijol: los campesinos pierden el mercado.",
  "In 2008 corn and beans are liberalised: farmers lose the market.", avail="date > 2007.12.1", ai=30)
f("E35", [["E34"]], 10, "agriculture", [ECO, STA], [money(0.05), tidea("mdr_mex_agri_exports", 1825)],
  "Hortalizas, berries y aguacate", "Vegetables, Berries and Avocados", "Sinaloa, Baja California y Michoacán exportan fresas, tomate y aguacate por miles de millones.",
  "Sinaloa, Baja California and Michoacán export strawberries, tomatoes and avocados by the billions.", ai=35)
f("E36", [["E35"]], 10, "focus_SIA_irrigation", [ECO], [build(SIN, "infrastructure"), money(0.05)],
  "Riego en Sinaloa y Sonora", "Irrigation in Sinaloa and Sonora", "Presas y canales para cultivar donde casi no llueve.",
  "Dams and canals to grow crops where it hardly rains.", ai=20)
f("E37", [["E35"]], 10, "focus_generic_agricultural_subsidies", [ECO, STA], [stab(0.03), money(-0.05)],
  "Procampo y apoyos al campo", "Procampo and Farm Support", "Pagos por hectárea para pequeños productores.",
  "Per-hectare payments for small producers.", ai=25)
f("E38", [["E34"]], 10, "MEX_Social_investments", [ECO, STA], [stab(0.03), pp(11)],
  "Precios de garantía", "Guaranteed Prices", "El Estado compra maíz, frijol y leche a precio fijo a los pequeños productores.",
  "The state buys corn, beans and milk at fixed prices from small producers.", avail="date > 2018.12.1", ai=30)
f("E39", [["E36"]], 10, "water_conservation", [ECO, ENV], [stab(0.02), money(0.05)],
  "Agua para la agricultura del norte", "Water for Northern Farming", "El tratado de 1944 con Estados Unidos obliga a entregar agua del río Bravo.",
  "The 1944 treaty with the United States obliges deliveries of Rio Grande water.", ai=20)

# ---- tourism, mining, infrastructure ----
f("E40", [["E1"]], 10, "Tourism_is_our_oil", [ECO], [idea("mdr_mex_tourism"), build(YUC, "infrastructure")],
  "Cancún y la Riviera Maya", "Cancún and the Riviera Maya", "Visitantes de todo el mundo en los resorts del Caribe y del Pacífico.",
  "Visitors from around the world fill Caribbean and Pacific resorts.", ai=35)
f("E41", [["E40"]], 10, "economic_tourism", [ECO], [money(0.07)],
  "Pueblos Mágicos", "Magical Towns", "Un programa que promueve ciudades coloniales y pueblos con identidad.",
  "A programme promoting colonial cities and towns with identity.", avail="date > 2001.9.1", ai=25)
f("E42", [["E41"]], 10, "arm_tourism", [ECO], [money(0.05), stab(0.01)],
  "Turismo médico y de negocios", "Medical and Business Tourism", "Dentistas, hospitales y congresos para los vecinos del norte.",
  "Dentists, hospitals and conferences for the northern neighbours.", ai=15)
f("E43", [["E1"]], 10, "focus_generic_expand_gold_mining", [ECO, RSC], [idea("mdr_mex_mining"), build(CHI, "infrastructure")],
  "Plata, cobre y oro", "Silver, Copper and Gold", "México es el primer productor mundial de plata. Grupo México y Peñoles dominan el negocio.",
  "Mexico is the world's top silver producer. Grupo México and Peñoles dominate the business.", ai=30)
f("E44", [["E43"]], 10, "economic_water_supply", [ECO, ENV], [stab(0.02), corr_down()],
  "Regular las concesiones mineras", "Regulating Mining Concessions", "Cuando se derrumba una mina en Coahuila, el país descubre que no se inspeccionaba.",
  "When a Coahuila mine collapses, the country finds out inspections were not being done.", avail="date > 2006.2.1", ai=20)
f("E45", [["E43"]], 10, "focus_generic_expand_gold_mining", [ECO, RSC], [build(SON, "industrial_complex"), money(0.05)],
  "El cobre de Cananea", "Cananea Copper", "La mina más grande del país vuelve a producir tras la huelga larga.",
  "The country's biggest mine produces again after the long strike.", ai=20)
f("E46", [["E43"]], 10, "focus_generic_aluminum", [ECO, RSC], [idea("mdr_mex_lithium"), flag("mdr_mex_lithium_nationalised")],
  "El litio, de la nación", "Lithium, of the Nation", "En 2022 se reserva el litio para el Estado: LitioMx.",
  "In 2022 lithium is reserved for the state: LitioMx.", avail="date > 2022.4.1", ai=25)
f("E47", [["E10"]], 10, "MEX_El_tren_maya", [ECO, IND], [idea("mdr_mex_train_maya"), build(YUC, "infrastructure", 2)],
  "Tren Maya", "The Maya Train", "1.554 kilómetros de vía entre Palenque y Cancún.",
  "1,554 kilometres of track between Palenque and Cancún.", avail="date > 2019.1.1", ai=aim(30, (0.2, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("E48", [["E47"]], 10, "Generic_Railroads", [ECO, IND], [idea("mdr_mex_interoceanic"), build(GRO, "infrastructure", 2)],
  "Corredor Interoceánico del Istmo", "Isthmus Interoceanic Corridor", "Un tren de carga entre Coatzacoalcos y Salina Cruz y diez polos de desarrollo.",
  "A freight train between Coatzacoalcos and Salina Cruz and ten development hubs.", avail="date > 2020.1.1", ai=aim(30, (0.2, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("E49", [["E10"]], 10, "MEX_AIFA", [ECO, IND], [build(CDMX, "air_base"), money(-0.05)],
  "Aeropuerto Felipe Ángeles (AIFA)", "Felipe Ángeles Airport (AIFA)", "Cancelado el aeropuerto de Texcoco, se construye otro en Santa Lucía.",
  "With Texcoco cancelled, a different airport is built at Santa Lucía.", avail="date > 2019.1.1", ai=aim(25, (0.2, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("E50", [["E10"]], 10, "construct_factory", [ECO, IND], [idea("mdr_mex_nearshoring"), build(NLE, "industrial_complex", 2)],
  "Nearshoring", "Nearshoring", "La guerra comercial con China manda fábricas hacia Nuevo León y Chihuahua.",
  "The trade war with China sends factories to Nuevo León and Chihuahua.", avail="date > 2020.6.1", ai=45)
f("E51", [["E50"]], 10, "factory_complex", [ECO, IND], [build(COA, "industrial_complex"), build(SON, "industrial_complex")],
  "Parques industriales del norte", "Northern Industrial Parks", "Agua, electricidad y suelo para recibir las nuevas plantas.",
  "Water, electricity and land to receive the new plants.", avail="date > 2021.1.1", ai=35)
f("E52", [["E50"]], 10, "economic_it", [ECO, RES], [build(CHI, "industrial_complex"), pp(19)],
  "Semiconductores del Plan México", "Semiconductors of Plan México", "Se busca atraer ensambladoras de chips y laboratorios de diseño.",
  "The aim is to attract chip assembly and design labs.", avail="date > 2023.1.1", ai=35)
f("E53", [["E51", "E52", "E14"]], 15, "economic_community", [ECO], [growth(), idea("mdr_mex_diversified")],
  "Una economía con muchos pies", "An Economy With Many Feet", "Autos, aviones, chips, acero y turismo: México deja de depender de una sola industria.",
  "Cars, planes, chips, steel and tourism: Mexico stops depending on a single industry.", avail="date > 2022.1.1", ai=30)
f("E54", [["E10"]], 10, "Generic_Public_Works", [ECO, EXP], [money(-0.09), build(CDMX, "infrastructure")],
  "Plan Nacional de Infraestructura", "National Infrastructure Plan", "Carreteras, puertos y trenes con presupuesto plurianual.",
  "Highways, ports and trains with a multi-year budget.", ai=30)
f("E55", [["E9"]], 10, "Generic_Support_Equipment", [ECO, DIP], [build(SIN, "dockyard"), money(0.05)],
  "Manzanillo y Lázaro Cárdenas", "Manzanillo and Lázaro Cárdenas", "Los puertos del Pacífico reciben la carga de Asia con destino a Estados Unidos.",
  "Pacific ports receive Asian cargo bound for the United States.", ai=25)

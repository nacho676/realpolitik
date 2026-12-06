# Alternative 2003 outcomes (P branch): Menem, Lopez Murphy, Carrio and Rodriguez Saa each get their own short government branch
# instead of inheriting Kirchner's agenda. All four are ahistorical: factor 0 for the AI before 2030 (BLK); a human has no limit.
# Each branch ends in a "fin de ciclo" focus that joins the common 2015 fork (P25A..P25E take it as an alternative prerequisite).
# Kirchner's own chain (P12..P24) now requires P11A only.

# ---- spirits ----
idea_def("mdr_arg_menem_vuelve", "national_unity", {"political_power_gain": 0.04, "stability_factor": -0.01},
         "El regreso del riojano", "The Return of the Riojan", "Menem vuelve a la Casa Rosada con la bandera de la estabilidad de los años noventa y el recuerdo de los indultos y la corrupción.",
         "Menem returns to the Casa Rosada on the banner of 1990s stability, with the memory of the pardons and the corruption.")
idea_def("mdr_arg_menem_dolar", "debt", {"consumer_goods_factor": -0.02, "tax_gain_multiplier_modifier": 0.03, "stability_factor": 0.02},
         "Dolarización", "Dollarisation", "El peso deja de existir o vuelve a atarse al dólar uno a uno, como entre 1991 y 2001: precios estables, pero sin moneda propia para amortiguar un shock.",
         "The peso disappears or is tied back to the dollar one to one, as between 1991 and 2001: stable prices, but no currency of its own to absorb a shock.")
idea_def("mdr_arg_menem_mano_dura", "generic_protest", {"stability_factor": 0.03, "political_power_gain": -0.02},
         "Mano dura", "Hard Line on Crime", "Más policías, penas más largas y menos garantías, con el reclamo de seguridad de las marchas de 2004 como respaldo.",
         "More police, longer sentences and fewer safeguards, backed by the demand for security of the 2004 marches.")
idea_def("mdr_arg_lm_deficit_cero", "debt", {"stability_factor": -0.03, "tax_gain_multiplier_modifier": 0.05, "political_power_gain": -0.03},
         "Déficit cero", "Zero Deficit", "Recortes de sueldos y jubilaciones para cerrar la cuenta fiscal, como en el intento de marzo de 2001 que le costó el cargo al economista.",
         "Cuts to wages and pensions to close the fiscal account, as in the March 2001 attempt that cost the economist his post.")
idea_def("mdr_arg_lm_apertura", "generic_economic_crisis_aus", {"productivity_growth_modifier": 0.012, "consumer_goods_factor": -0.02, "stability_factor": -0.01},
         "Apertura comercial", "Trade Opening", "Aranceles más bajos y menos subsidios: la industria protegida sufre y los exportadores ganan.",
         "Lower tariffs and fewer subsidies: protected industry suffers and exporters gain.")
idea_def("mdr_arg_carrio_etica", "national_unity", {"political_power_gain": 0.05, "stability_factor": 0.02},
         "Pacto de ética pública", "Public Ethics Pact", "Declaraciones juradas, concursos para cargos y un ejecutivo que acepta ser controlado: el discurso anticorrupción como programa de gobierno.",
         "Sworn asset declarations, competitive hiring for posts and an executive that accepts oversight: the anti-corruption pitch as a government programme.")
idea_def("mdr_arg_rsaa_argentino", "financial_crisis", {"stability_factor": -0.02, "tax_gain_multiplier_modifier": 0.02, "political_power_gain": 0.03},
         "El tercer billete", "The Third Banknote", "Una moneda paralela, el argentino, para pagar sueldos y jubilaciones sin tocar las reservas: un parche que nadie sabe cuánto dura.",
         "A parallel currency, the argentino, to pay wages and pensions without touching reserves: a patch nobody knows how long will last.")
idea_def("mdr_arg_rsaa_san_luis", "national_unity", {"political_power_gain": 0.03, "stability_factor": 0.02},
         "El modelo San Luis", "The San Luis Model", "Autopistas, promoción industrial y obra pública copiadas de la provincia: un feudo eficiente que busca ser un país.",
         "Motorways, industrial promotion and public works copied from the province: an efficient fiefdom trying to be a country.")

# ---- Menem (P11B) ----
h("P70", [["P11B"]], "Generic_Loadsamoney", [POL, ECO], [idea("mdr_arg_menem_dolar"), party(P_PJ, 0.03), pp(23)],
  "Dolarizar o volver a la paridad", "Dollarise or Return to the Peg", "En 2003 Menem habla de dolarizar o de volver al 1 a 1 que él mismo creó en 1991; en este camino el gobierno lo intenta y convoca a los economistas de los noventa.",
  "In 2003 Menem talks of dollarising or returning to the 1-to-1 peg he created in 1991; on this path the government tries it and calls back the economists of the nineties.",
  avail="date > 2003.5.24", ai=aim(1, (0, BLK)))
h("P71", [["P70"]], "Generic_Policeman", [POL, STA], [idea("mdr_arg_menem_mano_dura"), civil("surveillance", 2), stab(0.02)],
  "La agenda de seguridad", "The Security Agenda", "El secuestro y asesinato de Axel Blumberg llevó 150.000 personas a la plaza el 1 de abril de 2004; en este camino el gobierno responde con penas más duras y más policía.",
  "The kidnapping and murder of Axel Blumberg brought 150,000 people to the square on 1 April 2004; on this path the government answers with harsher sentences and more police.",
  avail="date > 2004.4.1", ai=aim(1, (0, BLK)))
h("P72", [["P70"]], "Generic_Public_Works", [POL, ECO], [growth(), money(0.5), party(P_PJ, 0.03)],
  "Obra pública y reactivación", "Public Works and Recovery", "La economía rebotó 8,8% en 2003 después de la devaluación; el gobierno invierte ese margen en rutas, vivienda y energía.",
  "The economy rebounded 8.8% in 2003 after the devaluation; the government spends that margin on roads, housing and energy.",
  avail="date > 2004.6.1", ai=aim(1, (0, BLK)))
h("P73", [["P71", "P72"]], "Election_graphics", [POL], [party(P_PJ, 0.05), party(P_FPV, -0.03), stab(0.02)],
  "Las legislativas de 2005", "The 2005 Midterms", "El 23 de octubre de 2005 se renueva la mitad de Diputados y un tercio del Senado; en este camino el menemismo gobierna contra un peronismo dividido con Duhalde.",
  "On 23 October 2005 half the Chamber and a third of the Senate are renewed; on this path Menemism governs against a Peronism split with Duhalde.",
  avail="date > 2005.10.23", ai=aim(1, (0, BLK)))
h("P74", [["P73"]], "election2", [POL], [party(P_PJ, 0.07), pp(43), stab(0.03)],
  "La reelección de 2007", "The 2007 Re-election", "La Constitución de 1994, que Menem negoció con Alfonsín en el Pacto de Olivos, permite un segundo mandato seguido; en este camino se presenta y renueva.",
  "The 1994 Constitution, which Menem negotiated with Alfonsín in the Olivos Pact, allows a second consecutive term; on this path he runs and renews.",
  avail="date > 2007.10.28", ai=aim(1, (0, BLK)))
h("P75", [["P74"]], "Generic_Factionalism", [POL], [party(P_PJ, -0.04), pp(-17), stab(-0.02)],
  "La sucesión de 2011", "The 2011 Succession", "La Constitución impide un tercer mandato seguido; el peronismo menemista tiene que elegir sucesor sin perder las provincias.",
  "The Constitution bars a third consecutive term; Menemist Peronism has to choose a successor without losing the provinces.",
  avail="date > 2011.10.23", ai=aim(1, (0, BLK)))
h("P76", [["P75"]], "Generic_Ripping_Papers", [POL, STA], [stab(-0.03), pp(23)],
  "El fin del ciclo", "The End of the Cycle", "En las PASO del 9 de agosto de 2015 el oficialismo llega desgastado y la oposición se ordena detrás de dos candidatos: el ciclo menemista se agota.",
  "In the 9 August 2015 primaries the ruling camp arrives worn out and the opposition lines up behind two candidates: the Menemist cycle runs out.",
  avail="date > 2015.8.9", ai=aim(1, (0, BLK)))

# ---- Lopez Murphy (P11C) ----
h("P80", [["P11C"]], "focus_generic_commission", [POL, ECO], [idea("mdr_arg_lm_deficit_cero"), money(1.2), pp(23)],
  "Déficit cero", "Zero Deficit", "El economista que renunció en marzo de 2001 tras anunciar recortes en educación llega a presidente; en este camino recorta el gasto un 6% del presupuesto federal.",
  "The economist who quit in March 2001 after announcing education cuts becomes president; on this path he cuts about 6% of the federal budget.",
  avail="date > 2003.5.24", ai=aim(1, (0, BLK)))
h("P81", [["P80"]], "Generic_Maritime", [POL, ECO], [idea("mdr_arg_lm_apertura"), party(P_AR_PRO, 0.03)],
  "Baja de aranceles", "Tariff Cuts", "Los aranceles bajan y los subsidios a la industria se recortan; los exportadores de soja ganan, el cinturón industrial del Gran Buenos Aires pierde empleos.",
  "Tariffs fall and industry subsidies are cut; soy exporters gain, the industrial belt of Greater Buenos Aires loses jobs.",
  avail="date > 2003.9.1", ai=aim(1, (0, BLK)))
h("P82", [["P80"]], "judiciary_reform", [POL, COR], [corr_down(), pp(29), stab(0.02)],
  "Reforma del Estado", "State Reform", "Concursos para ministros de la Corte, menos cargos políticos y una agencia de compras públicas: el programa de Recrear en el gobierno.",
  "Competitions for Supreme Court justices, fewer political posts and a public procurement agency: the Recrear programme in government.",
  avail="date > 2004.3.1", ai=aim(1, (0, BLK)))
h("P83", [["P81", "P82"]], "elections_01", [POL], [party(P_AR_PRO, 0.07), party(P_PJ, -0.04), pp(23)],
  "Las legislativas de 2005 y el PRO", "The 2005 Midterms and PRO", "En 2005 Recrear y el espacio de Macri se unen en el PRO; en este camino el partido de gobierno sale ampliado.",
  "In 2005 Recrear and Macri's group merge into PRO; on this path the ruling party comes out stronger.",
  avail="date > 2005.10.23", ai=aim(1, (0, BLK)))
h("P84", [["P83"]], "elections_banned", [POL], [party(P_AR_PRO, 0.05), pp(43), stab(0.02)],
  "Reelección en 2007", "Re-election in 2007", "El 28 de octubre de 2007 el oficialismo renueva con una coalición liberal frente a un peronismo fragmentado.",
  "On 28 October 2007 the ruling camp renews with a liberal coalition against a fragmented Peronism.",
  avail="date > 2007.10.28", ai=aim(1, (0, BLK)))
h("P85", [["P84"]], "focus_generic_conference", [POL, STA], [stab(-0.03), pp(23)],
  "El fin del ciclo", "The End of the Cycle", "Tras dos mandatos la alternancia vuelve: en las PASO del 9 de agosto de 2015 el oficialismo ya no ordena a su base.",
  "After two terms alternation returns: in the 9 August 2015 primaries the ruling camp no longer holds its base together.",
  avail="date > 2015.8.9", ai=aim(1, (0, BLK)))

# ---- Carrio (P11D) ----
h("P90", [["P11D"]], "BLR_Anti_Corruption", [POL, COR], [idea("mdr_arg_carrio_etica"), corr_down(), pp(23)],
  "Pacto de ética pública", "Public Ethics Pact", "La ley de ética pública de 1999 nunca se cumplió; en este camino la presidenta la aplica a su propio gabinete y publica los patrimonios.",
  "The 1999 public ethics law was never enforced; on this path the president applies it to her own cabinet and publishes officials' assets.",
  avail="date > 2003.5.24", ai=aim(1, (0, BLK)))
h("P91", [["P90"]], "judiciary", [POL], [corr_down(), pp(29), stab(0.02)],
  "Reforma de la Justicia", "Judicial Reform", "Se reforma el Consejo de la Magistratura y se abren concursos públicos para jueces y fiscales.",
  "The Judicial Council is reformed and open competitions are held for judges and prosecutors.",
  avail="date > 2004.3.1", ai=aim(1, (0, BLK)))
h("P92", [["P90"]], "Generic_Political_Killing", [POL, STA], [party(P_PJ, -0.05), stab(-0.02), pp(17)],
  "Gobernar sin aparato", "Governing Without a Machine", "Sin gobernadores propios ni sindicatos aliados, el gobierno depende de acuerdos caso por caso en el Congreso.",
  "With no governors of its own and no allied unions, the government depends on case-by-case deals in Congress.",
  avail="date > 2004.6.1", ai=aim(1, (0, BLK)))
h("P93", [["P91", "P92"]], "elections_bos", [POL], [party(P_UCR, 0.05), party(P_PJ, -0.03), stab(0.02)],
  "Las legislativas de 2005", "The 2005 Midterms", "El 23 de octubre de 2005 se renueva la mitad de la Cámara; en este camino el espacio anticorrupción logra bloque propio y negocia con los radicales.",
  "On 23 October 2005 half the Chamber is renewed; on this path the anti-corruption camp wins a bloc of its own and bargains with the Radicals.",
  avail="date > 2005.10.23", ai=aim(1, (0, BLK)))
h("P94", [["P93"]], "Leftist_Stuff_IV", [POL], [party(P_UCR, 0.07), pp(37), stab(0.02)],
  "La coalición de 2007", "The 2007 Coalition", "Radicales, socialistas y el espacio de gobierno se unen en una coalición para la elección del 28 de octubre de 2007.",
  "Radicals, Socialists and the government camp join in a coalition for the 28 October 2007 election.",
  avail="date > 2007.10.28", ai=aim(1, (0, BLK)))
h("P95", [["P94"]], "Generic_Secret_Meeting", [POL, STA], [stab(-0.02), pp(23)],
  "El fin del ciclo", "The End of the Cycle", "Dos mandatos después, en las PASO del 9 de agosto de 2015 la coalición se parte entre quienes quieren aliarse con el PRO y quienes no.",
  "Two terms later, in the 9 August 2015 primaries the coalition splits between those who want an alliance with PRO and those who do not.",
  avail="date > 2015.8.9", ai=aim(1, (0, BLK)))

# ---- Rodriguez Saa (P11E) ----
h("P100", [["P11E"]], "Generic_Loadsamoney", [POL, ECO], [idea("mdr_arg_rsaa_argentino"), pp(29), money(0.5)],
  "El argentino", "The Argentino", "En 2001 anunció una tercera moneda, el argentino, para pagar sueldos sin tocar las reservas; en este camino la emite desde la Casa Rosada.",
  "In 2001 he announced a third currency, the argentino, to pay wages without touching reserves; on this path it is issued from the Casa Rosada.",
  avail="date > 2003.5.24", ai=aim(1, (0, BLK)))
h("P101", [["P100"]], "Generic_Public_Works", [POL, ECO], [idea("mdr_arg_rsaa_san_luis"), growth(), pp(17)],
  "Autopistas y promoción industrial", "Motorways and Industrial Promotion", "San Luis se llenó de autopistas y fábricas con exenciones impositivas; el gobierno copia el modelo a escala nacional.",
  "San Luis filled with motorways and factories on tax exemptions; the government copies the model nationwide.",
  avail="date > 2004.3.1", ai=aim(1, (0, BLK)))
h("P102", [["P100"]], "Generic_Factionalism", [POL], [party(P_PJ, 0.04), pp(23), stab(-0.02)],
  "El peronismo federal", "Federal Peronism", "Un presidente puntano sin red en Buenos Aires necesita gobernadores peronistas del interior para mantener el Congreso.",
  "A president from San Luis with no network in Buenos Aires needs Peronist governors from the interior to hold Congress.",
  avail="date > 2004.6.1", ai=aim(1, (0, BLK)))
h("P103", [["P101", "P102"]], "elections_rigged", [POL], [party(P_PJ, 0.05), party(P_FPV, -0.03), stab(0.02)],
  "Las legislativas de 2005", "The 2005 Midterms", "El 23 de octubre de 2005 se renueva la mitad de la Cámara; en este camino el oficialismo se impone en las provincias del interior.",
  "On 23 October 2005 half the Chamber is renewed; on this path the ruling camp wins in the interior provinces.",
  avail="date > 2005.10.23", ai=aim(1, (0, BLK)))
h("P104", [["P103"]], "Generic_Political_Killing", [POL], [party(P_PJ, 0.07), pp(37), stab(0.02)],
  "Reelección en 2007", "Re-election in 2007", "El 28 de octubre de 2007 el oficialismo renueva con un discurso federal frente a la capital.",
  "On 28 October 2007 the ruling camp renews on a federal platform against the capital.",
  avail="date > 2007.10.28", ai=aim(1, (0, BLK)))
h("P105", [["P104"]], "Generic_Red_Cross", [POL, STA], [stab(-0.03), pp(23)],
  "El fin del ciclo", "The End of the Cycle", "En las PASO del 9 de agosto de 2015 el interior federal apoya a su propio candidato y el oficialismo pierde Buenos Aires.",
  "In the 9 August 2015 primaries the federal interior backs its own candidate and the ruling camp loses Buenos Aires.",
  avail="date > 2015.8.9", ai=aim(1, (0, BLK)))

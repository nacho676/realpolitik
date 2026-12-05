# Reinforcement, second pass: extra historical focuses.
f("P45", [["P40"]], 10, "Generic_Ripping_Papers", [POL, COR], [corr_down(), stab(0.01)],
  "Ley de lobby", "Lobbying Act",
  "Desde 2007 se exige registro de los grupos de presión, aunque con poca fiscalización.", "From 2007 lobbyists must register, though oversight is thin.", avail="date > 2007.8.1", ai=16)
f("P46", [["P44"]], 10, "focus_generic_election", [POL], [pp(17), party(P_DPP, 0.03)],
  "Primarias abiertas", "Open Primaries",
  "Los dos grandes partidos eligen candidatos con encuestas y votos de militantes.", "The two big parties choose candidates by polls and member votes.", avail="date > 2008.1.1", ai=15)
f("X43", [["X29"]], 10, "Generic_Secret_Meeting", [DIP], [pop("CHI", 15), money(0.05)],
  "Vuelos directos y turismo", "Direct Flights and Tourism",
  "Desde 2008 hay vuelos directos diarios y turistas del continente.", "From 2008 daily direct flights and mainland tourists arrive.", avail="date > 2008.7.1", ai=18)
f("X44", [["X43"]], 10, "Generic_Barricade", [DIP, POL], [pp(17), stab(-0.01)],
  "Cierre del turismo en 2016", "Tourism Curbs of 2016",
  "Tras la victoria de Tsai, Pekín reduce los grupos de turistas a la isla.", "After Tsai's win Beijing cuts tour groups to the island.", avail="date > 2016.5.20", ai=20)
f("D32", [["D27"]], 10, "air_defense", [MIL], [exp(10), ws(0.02)],
  "Defensa antiaérea Tien Kung", "Tien Kung Air Defence",
  "El Tien Kung III escalona la defensa contra misiles balísticos del continente.", "Tien Kung III layers the defence against mainland ballistic missiles.", avail="date > 2012.1.1", ai=22)
f("D33", [["D28"]], 10, "Generic_Pilots", [MIL, AIR], [aexp(10), pp(11)],
  "Dispersión de pistas aéreas", "Air Base Dispersal",
  "Aeropuertos de Hualien, Chiashan y carreteras para despegar bajo ataque.", "Hualien and Chiashan bases and highway strips to take off under attack.", ai=22)
f("M41", [["M36"]], 10, "guided_missile", [MIL], [tech("CAT_cruise_missiles", 0.15), exp(10)],
  "Hsiung Feng III supersónico", "Supersonic Hsiung Feng III",
  "El misil antibuque supersónico entra en servicio en 2007 y se monta en corbetas.", "The supersonic anti-ship missile enters service in 2007 and is mounted on corvettes.", avail="date > 2007.1.1", ai=22)
f("M42", [["M38"]], 10, "Generic_Soldier_Aiming", [MIL, MLAW], [man(9000), exp(10)],
  "Reservistas movilizados", "Mobilised Reservists",
  "Las prácticas de reservistas se extienden de 5 a 14 días en 2022.", "Reservist drills stretch from 5 to 14 days in 2022.", avail="date > 2022.1.1", ai=22)
f("R36", [["R34"]], 10, "diplomacy", [DIP], [pp(19), pop("USA", 15)],
  "Ley de viajes a Taiwán", "Taiwan Travel Act",
  "En 2018 Washington permite visitas de altos cargos en ambos sentidos.", "In 2018 Washington allows senior official visits in both directions.", avail="date > 2018.3.1", ai=20)
f("C40", [["C37"]], 10, "TAI_umc", [IND, RES], [growth(), tech("CAT_microchips", 0.15)],
  "Empaquetado avanzado", "Advanced Packaging",
  "Las líneas de empaquetado apilan chips y se vuelven el nuevo cuello de botella de la IA.", "Packaging lines stack chips and become the new AI bottleneck.", avail="date > 2023.6.1", ai=22)
f("E36", [["E32"]], 10, "agriculture", [ECO], [money(0.05), stab(0.01)],
  "Reservas de energía y de gas", "Energy and Gas Reserves",
  "El gas natural licuado cubre casi la mitad de la electricidad y alcanza solo 11 días de reserva.", "LNG covers nearly half of electricity and stocks last only 11 days.", avail="date > 2022.1.1", ai=22)
f("S43", [["S40"]], 10, "focus_generic_electrification", [STA, ENV], [stab(0.01), pp(11)],
  "Energía eólica marina", "Offshore Wind Power",
  "Los parques del estrecho de Taiwán aportan los primeros gigavatios desde 2019.", "Farms in the Taiwan Strait supply the first gigawatts from 2019.", avail="date > 2019.1.1", ai=aim(20, (1.4, GREEN)))
f("S44", [["S39"]], 10, "Generic_Red_Cross", [STA], [stab(0.01), man(5000)],
  "Seguro de salud universal", "Universal Health Insurance",
  "Desde 1995, el seguro nacional cubre a casi toda la población con cuotas bajas.", "Since 1995 national insurance covers nearly everyone at low premiums.", avail="date > 2000.6.1", ai=18)
f("I27", [["I25"]], 10, "free_higher_education", [STA, RES], [stab(0.01), pp(11)],
  "Nuevos planes de historia", "New History Curricula",
  "Los libros escolares tratan primero la historia de Taiwán, y luego la de China.", "School books treat Taiwan's history first, and then China's.", avail="date > 2019.8.1", ai=aim(16, (1.4, GREEN)))

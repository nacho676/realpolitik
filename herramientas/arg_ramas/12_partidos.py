# Party paths (P branch): extra exclusive forks in 2003, 2015 and 2023, plus radicalismo, the left and dissident Peronism.
# Ahistorical winners stay at factor 0 for the AI before 2030 (BLK); a human has no limit.
h("P11D", [["P10"]], "elections_01", [POL], [party(P_UCR, 0.11), pp(23)],
  "Carrió y el ARI", "Carrió and the ARI", "Elisa Carrió saca 14,1% en abril de 2003 con un discurso anticorrupción; en este camino pasa al balotaje y gana.",
  "Elisa Carrió takes 14.1% in April 2003 with an anti-corruption platform; on this path she reaches the runoff and wins.",
  mutex=("P11A", "P11B", "P11C", "P11E"), avail="date > 2003.4.1", ai=aim(1, (0, BLK)))
h("P11E", [["P10"]], "election2", [POL], [party(P_PJ, 0.11), pp(29), idea("mdr_arg_ajuste")] if False else [party(P_PJ, 0.11), pp(29)],
  "Rodríguez Saá, el presidente de una semana", "Rodríguez Saá, the One-Week President", "El gobernador de San Luis había declarado el default el 23 de diciembre de 2001; en 2003 saca 14,1% y en este camino vuelve al poder.",
  "The San Luis governor had declared default on 23 December 2001; in 2003 he takes 14.1% and on this path returns to power.",
  mutex=("P11A", "P11B", "P11C", "P11D"), avail="date > 2003.4.1", ai=aim(1, (0, BLK)))
h("P25D", [["P22", "P76", "P85", "P95", "P105"]], "elections_banned", [POL], [party(P_PJ, 0.11), pp(37)],
  "Massa y el Frente Renovador", "Massa and the Frente Renovador", "El intendente de Tigre rompió con el kirchnerismo en 2013 y saca 21,3% en 2015; en este camino gana el balotaje.",
  "The Tigre mayor broke with Kirchnerism in 2013 and takes 21.3% in 2015; on this path he wins the runoff.",
  mutex=("P25A", "P25B", "P25C", "P25E"), avail="date > 2015.12.9", ai=aim(1, (0, BLK)))
h("P25E", [["P22", "P76", "P85", "P95", "P105"]], "Leftist_Stuff_IV", [POL], [party(P_LEFT, 0.11), pp(23), civil("union", 1)],
  "Del Caño y el Frente de Izquierda", "Del Caño and the Left Front", "El FIT saca 3,3% en las PASO de 2015; en este camino la izquierda trotskista llega a la Casa Rosada.",
  "The FIT takes 3.3% in the 2015 primaries; on this path the Trotskyist left reaches the Casa Rosada.",
  mutex=("P25A", "P25B", "P25C", "P25D"), avail="date > 2015.12.9", ai=aim(1, (0, BLK)))
h("P35D", [["P33A", "P31B"]], "elections_rigged", [POL], [party(P_PJ, 0.11), pp(29)],
  "Schiaretti y el cordobesismo", "Schiaretti and Cordobesismo", "El gobernador de Córdoba, por Hacemos por Nuestro País, saca 6,8% en octubre de 2023; en este camino llega al sillón.",
  "The Córdoba governor, for Hacemos por Nuestro País, takes 6.8% in October 2023; on this path he reaches the presidency.",
  mutex=("P35A", "P35B", "P35C", "P35E"), avail="date > 2023.12.9", ai=aim(1, (0, BLK)))
h("P35E", [["P33A", "P31B"]], "Leftist_Stuff_VII", [POL], [party(P_LEFT, 0.11), pp(23)],
  "Bregman y la izquierda", "Bregman and the Left", "La candidata del FIT-U saca 2,7% en las PASO de 2023; en este camino gobierna la izquierda.",
  "The FIT-U candidate takes 2.7% in the 2023 primaries; on this path the left governs.",
  mutex=("P35A", "P35B", "P35C", "P35D"), avail="date > 2023.12.9", ai=aim(1, (0, BLK)))
h("P60", [["P12"]], "BRA_psdb_funding", [POL], [party(P_UCR, 0.05), pp(11)],
  "Cobos y el voto no positivo", "Cobos and the Non-Positive Vote", "El 17 de julio de 2008 el vicepresidente radical desempata en el Senado contra las retenciones y rompe con el oficialismo.",
  "On 17 July 2008 the Radical vice president breaks the Senate tie against the export duties and splits from the government.",
  avail="date > 2008.7.17", ai=aim(25, (1.3, rp(3))))
h("P61", [["P60"]], "Generic_Attack_Helicopter_Upgrade", [POL], [party(P_UCR, 0.05), pp(17)],
  "Alfonsín hijo, segundo en 2011", "Alfonsín's Son, Runner-Up in 2011", "Ricardo Alfonsín saca 11,1% con la UCR: el peor resultado de la historia del partido y, aun así, segundo.",
  "Ricardo Alfonsín takes 11.1% with the UCR: the worst result in the party's history and yet second.",
  avail="date > 2011.10.23", ai=25)
h("P62", [["P61"]], "left_Propaganda", [POL, DIP], [party(P_UCR, 0.04), pp(17)],
  "La Convención de Gualeguaychú", "The Gualeguaychú Convention", "El 14 de marzo de 2015 la UCR vota aliarse con el PRO y Carrió y arma Cambiemos.",
  "On 14 March 2015 the UCR votes to ally with PRO and Carrió and forms Cambiemos.",
  avail="date > 2015.3.14", ai=aim(25, (1.4, rp(2))))
h("P63", [["P12", "P76", "P85", "P95", "P105"]], "Leftist_Stuff_II", [POL], [party(P_LEFT, 0.05), civil("assembly", 1)],
  "El Frente de Izquierda y de los Trabajadores", "The Left and Workers' Front", "En 2011 el PO, el PTS e IS firman la alianza que dos años después gana bancas en Diputados.",
  "In 2011 PO, PTS and IS sign the alliance that two years later wins seats in the Chamber.",
  avail="date > 2011.7.1", ai=20)
h("P64", [["P63"]], "Leftist_Stuff_V", [POL], [party(P_LEFT, 0.04), pp(11)],
  "Bancas en el Congreso", "Seats in Congress", "En 2013 Pitrola, Del Caño y Ramal ocupan bancas y entre 2019 y 2021 el FIT-U supera 5% de los votos.",
  "In 2013 Pitrola, Del Caño and Ramal take seats and between 2019 and 2021 the FIT-U tops 5% of the vote.",
  avail="date > 2013.10.27", ai=20)
h("P65", [["P12", "P76", "P85", "P95", "P105"]], "elections_bos", [POL], [party(P_PJ, 0.05), pp(17)],
  "Alternativa Federal", "Federal Alternative", "En 2019 Pichetto, Urtubey, Massa y Schiaretti buscan una tercera vía peronista; se disuelve antes de las PASO.",
  "In 2019 Pichetto, Urtubey, Massa and Schiaretti seek a Peronist third way; it dissolves before the primaries.",
  avail="date > 2019.5.1", ai=20)

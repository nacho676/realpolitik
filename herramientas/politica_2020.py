# Tabla politica del inicio del 17 de agosto de 2020. La lee make_scenario_2020.py (la logica esta en politica_2020_gen.py).
# No corre sola: despues de editarla, python herramientas/make_scenario_2020.py
#
# Una linea por pais:
#   ETIQUETA | gobernante | casillero en el poder | socios | popularidad por casillero (suma 100) | elecciones | meses | limite/mandato actual | marcas | categoria
# - Casilleros de MD: 0 autocracia occidental, 1 conservador, 2 liberal, 3 socialdemocrata, 4 comunista, 5 izquierda radical, 6 reaccionario,
#   7 autocracia, 8 y 9 chiismo, 10 reino, 11 califato, 12 Hermanos Musulmanes, 13 autocracia neutral, 14 conservador neutral, 15 oligarquia,
#   16 libertario, 17 verde, 18 social neutral, 19 comunismo neutral, 20 populista, 21 fascista, 22 junta militar, 23 monarquia.
# - Elecciones: fecha:ganador real, en orden. La primera es la proxima (last_election = esa fecha menos los meses). "-" = sin elecciones reales.
#   La IA sigue esos ganadores hasta 2030 (nunca se fuerza a un jugador). Las posteriores a 2020 solo valen en este inicio.
# - Marcas: marcas de pais de MD que dan a un partido su nombre de 2020.
# - Categoria: S superpotencia, P potencia, R regional, M menor, X milicia o territorio. "+" = venia combatiendo. Fija los recursos iniciales.
# Popularidades: resultado de la ultima eleccion o encuestas de agosto de 2020, repartidas en los casilleros que MD da a cada partido.
# Son aproximadas; en paises sin elecciones libres, y donde MD no tiene casillero para el partido real, son una estimacion.

COUNTRIES = '''
# ---------------- Europa
ADO|Xavier Espot Zamora|1|2|1:36 2:21 3:31 14:4 17:3 18:5|2023.4.2:1|48|-||M
ALB|Edi Rama|3|-|1:34 3:47 14:3 17:1 18:12 20:3|2021.4.25:3 2025.5.11:3|48|-||M
AUS|Sebastian Kurz|1|17|1:43 2:8 3:20 4:1 17:15 20:13|2024.9.29:1|60|-||R
BEL|Sophie Wilmès|2|1|1:13 2:19 3:16 4:10 14:18 17:13 20:11|2024.6.9:1|60|-||R
BLR|Alexander Lukashenko|6|-|1:3 2:31 3:4 4:3 6:52 15:3 20:2 22:2|2025.1.26:6|60|-||R
BOS|Šefik Džaferović|1|18,20|1:27 2:4 3:13 14:12 16:3 18:27 20:12 21:2|2022.10.2:1|48|-|BOS_sda BOS_snsd BOS_sds|M
BUL|Boyko Borissov|0|21|0:27 1:7 2:3 3:23 7:2 12:11 14:14 17:2 20:4 21:5 23:2|2021.4.4:0 2021.11.14:2 2022.10.2:0|48|-|BUL_ndsv_renamed BUL_green_movement_renamed BUL_pbk_renamed|R
CRO|Andrej Plenković|1|2,17|1:41 2:5 3:25 5:2 6:2 14:7 17:4 18:3 20:11|2024.4.17:1|48|-||R
CYP|Nicos Anastasiades|1|-|0:14 1:33 2:2 3:9 4:26 17:5 18:4 21:7|2023.2.5:1|60|2/2||M
CZE|Andrej Babiš|13|3|0:8 1:15 2:6 3:7 4:6 13:30 14:5 16:15 20:7 21:1|2021.10.8:1 2025.10.3:13|48|-|CZE_us_deu_dissolved CZE_spr_rsc_dissolved CZE_spd_founded|R
DEN|Mette Frederiksen|3|16,18,5|1:8 2:21 3:33 5:7 14:4 16:8 17:3 18:8 20:7 21:1|2022.11.1:3|41|-|DEN_socialdemokraterne_name DEN_centrum_demokraterne_dissolved DEN_stram_kurs_founded|R
ENG|Boris Johnson|1|-|1:43 2:7 3:38 17:5 18:4 20:3|2024.7.4:3|55|-||P
EST|Jüri Ratas|15|1,21|1:8 2:31 3:9 14:1 15:23 16:6 17:3 21:19|2023.3.5:2|48|-|EST_estonian_united_left_forms EST_ekre_has_formed|M
FAO|Bárður á Steig Nielsen|1|14|1:21 2:5 3:23 14:26 18:25|2022.12.8:3|48|-||X
FIN|Sanna Marin|3|14,17,18,15|1:4 2:18 3:22 14:12 15:4 17:11 18:8 20:20 21:1|2023.4.2:2|48|-||R
FRA|Emmanuel Macron|2|-|1:16 2:27 3:9 4:2 5:2 14:5 17:10 18:10 20:19|2022.4.10:2 2027.4.11:2|60|2/1||P
FYR|Oliver Spasovski|3|1|1:12 2:4 3:37 14:9 18:4 20:34|2024.5.8:20|46|-||M
GER|Angela Merkel|1|3|1:37 3:16 5:8 14:3 16:6 17:19 20:10 21:1|2021.9.26:3 2025.2.23:1|48|-|GER_die_linke_formed GER_afd_formed GER_dvu_merged_into_npd|P
GRE|Kyriakos Mitsotakis|1|-|1:42 2:1 3:8 4:6 5:29 14:2 17:1 18:4 20:4 21:3|2023.5.21:1|48|-||R
HLS|Pope Francis|0|-|0:93 1:4 18:3|-|60|-||X
HOL|Mark Rutte|2|1,18,14|1:9 2:28 3:9 14:9 17:9 18:9 19:7 20:20|2021.3.17:2 2023.11.22:20|48|-|HOL_wilders_party_created|R
HUN|Viktor Orbán|14|-|2:9 3:11 6:12 14:51 17:4 18:5 20:3 22:2 23:3|2022.4.3:14 2026.4.12:2|48|-||R
ICE|Katrín Jakobsdóttir|18|1,15|1:24 2:11 3:15 15:9 16:14 18:15 20:12|2021.9.25:18 2024.11.30:3|48|-||M
IRE|Micheál Martin|1|14,17|1:19 2:3 3:5 5:25 14:35 17:7 18:6|2024.11.29:1|57|-||M
ITA|Giuseppe Conte|5|3,18|1:7 2:5 3:21 5:16 6:25 14:1 16:3 17:2 18:4 19:1 20:15|2022.9.25:20|55|-||P
KOS|Avdullah Hoti|1|2,20|1:26 2:12 14:21 18:35 20:6|2021.2.14:18|40|-||M
LAT|Krišjānis Kariņš|1|0,2,14,20|0:8 1:12 2:12 3:7 6:4 14:11 16:3 17:9 18:23 20:11|2022.10.1:1|48|-||M
LIC|Adrian Hasler|1|2|1:41 2:35 17:12 20:12|2021.2.7:2 2025.2.9:2|48|-||M
LIT|Saulius Skvernelis|17|18|1:4 2:4 3:12 14:24 16:8 17:21 18:9 19:3 20:11 21:4|2020.10.11:14 2024.10.13:3|48|-||M
LUX|Xavier Bettel|2|3,17|1:8 2:17 3:18 4:2 14:28 17:16 18:6 23:5|2023.10.8:14|60|-||M
MLT|Robert Abela|3|-|1:41 2:1 3:55 17:1 20:2|2022.3.26:3|57|-||M
MLV|Ion Chicu|5|3|1:5 2:23 3:12 4:4 5:33 14:9 18:4 20:6 21:4|2021.7.11:2 2025.9.28:2|48|-||M
MNC|Serge Telle|3|-|0:17 1:24 2:2 3:55 15:2|2023.2.5:3|60|-||X
MNT|Milo Dukanović|15|3|1:13 2:4 3:5 14:14 15:37 18:9 20:18|2020.8.30:14 2023.6.11:14|46|2/1||M
NRY|Erna Solberg|1|2,14|1:23 2:3 3:26 5:5 14:4 15:15 17:5 18:7 20:12|2021.9.13:3 2025.9.8:3|48|-||R
POL|Mateusz Morawiecki|1|-|1:42 2:29 3:7 14:4 15:7 17:1 18:3 20:7|2023.10.15:2|48|-||R
POR|António Costa|3|-|1:27 3:38 5:7 14:3 16:2 17:4 18:9 20:8 21:2|2022.1.30:3 2024.3.10:1|48|-||R
ROM|Klaus Iohannis|2|-|0:12 1:3 2:33 3:25 14:8 16:5 18:7 20:6 21:1|2024.11.24:2|60|2/2||R
SER|Aleksandar Vučić|13|18|0:3 1:6 2:8 3:4 5:3 12:3 13:51 14:4 17:3 18:9 20:3 21:3|2022.4.3:13 2023.12.17:13|48|-|SER_radical_divided|R
SLO|Igor Matovič|1|16,20|1:28 2:9 3:28 4:1 14:4 16:8 17:2 20:9 21:11|2023.9.30:3|43|-||M
SLV|Janez Janša|14|0,13|0:5 1:4 2:19 3:14 5:12 13:9 14:27 15:4 17:2 20:4|2022.4.24:2|48|-|SLV_Modern_Centre_Party SLV_List_of_Marjan SLV_The_Left|M
SMA|Luca Beccari|1|2,17|1:33 2:17 3:9 4:16 5:7 17:18|2024.6.9:1|54|-||X
SPR|Pedro Sánchez|3|18|1:24 2:9 3:31 4:1 5:2 14:2 16:1 17:3 18:11 20:16|2023.7.23:3|44|-|SPR_cidudanos_forms SPR_unidas_podemos_forms SPR_vox_forms|P
SWE|Stefan Löfven|3|17,15,2|1:19 2:4 3:27 5:10 14:7 15:8 17:4 18:1 20:20|2022.9.11:1|48|-||R
SWI|Simonetta Sommaruga|3|20,16,14|1:2 2:8 3:17 5:2 14:12 16:16 17:14 19:2 20:27|2023.10.22:20|48|-||R
UKR|Volodymyr Zelenskyy|16|-|0:4 1:17 2:3 3:9 6:17 7:4 13:2 14:4 15:4 16:33 20:2 21:1|2024.3.31:16|60|2/1||R+
PMR|Vadim Krasnoselsky|7|-|3:6 4:14 5:3 6:4 7:67 18:4 20:2|2021.12.12:7 2026.12.13:7|60|2/1||X
DPR|Denis Pushilin|7|-|4:8 5:19 7:70 20:3|-|60|-||X+
LPR|Leonid Pasechnik|7|-|4:5 7:74 18:19 22:2|-|60|-||X+

# ---------------- Rusia, Caucaso y Asia central
SOV|Vladimir Putin|6|-|1:2 2:8 4:14 5:8 6:51 13:2 16:2 18:2 19:2 20:9|2024.3.17:6|72|-|SOV_united_russia SOV_parnas|S+
GEO|Giorgi Gakharia|2|-|0:28 1:7 2:47 3:4 14:2 16:3 18:2 20:7|2020.10.31:2 2024.10.26:2|48|-|GEO_unm_founded GEO_georgian_dream_founded GEO_new_rights_founded GEO_new_rights_merged GEO_democratic_movement_founded GEO_girchi_founded GEO_alliance_of_patriots_founded|R
ARM|Nikol Pashinyan|16|-|1:3 2:2 3:8 5:4 6:6 14:2 15:12 16:55 17:2 20:3 21:2 22:1|2021.6.20:16 2026.6.7:16|60|-|ARM_fashinyan_priskokal ARM_kocheryshka_ukral|R+
AZE|Ilham Aliyev|13|-|1:5 2:5 3:2 6:2 13:74 14:3 18:4 19:1 20:3 21:1|2024.2.7:13|84|-||R+
ABK|Aslan Bzhania|7|-|3:7 4:4 6:26 7:52 14:11|2025.2.15:7|60|2/1||X
SOO|Anatoly Bibilov|6|7|4:9 5:23 6:37 7:12 20:19|2022.4.10:5 2027.4.11:5|60|2/1||X
NKR|Arayik Harutyunyan|6|-|1:13 2:4 3:16 4:2 6:56 20:7 21:2|2025.3.30:6|60|2/1||X+
KAZ|Kassym-Jomart Tokayev|7|-|2:8 3:4 4:7 7:72 17:3 18:6|2022.11.20:7|84|-||R
KYR|Sooronbay Jeenbekov|6|14|1:16 2:4 3:9 4:4 5:7 6:29 14:11 18:7 20:13|2020.10.4:14 2027.1.24:14|72|1/1||M
TAJ|Emomali Rahmon|6|-|3:1 4:3 6:82 11:3 12:4 18:5 20:2|-|84|-||M
TRK|Gurbanguly Berdimuhamedow|13|-|13:91 14:4 18:5|-|60|-||M
UZB|Shavkat Mirziyoyev|13|-|2:2 13:73 14:12 15:6 17:2 18:5|-|60|-||R

# ---------------- Medio Oriente
AFG|Ashraf Ghani|1|0|0:14 1:24 2:6 6:7 8:4 10:3 11:17 12:16 13:3 14:2 20:2 22:2|2024.9.28:1|60|2/2||R+
TAL|Hibatullah Akhundzada|11|21|10:8 11:81 21:11|-|60|-||X+
PER|Sayyid Ali Hosseini Khamenei|8|-|0:4 1:4 2:3 3:3 5:1 6:13 8:27 9:36 14:3 16:2 18:1 22:1 23:2|2021.6.18:9 2024.6.28:8|48|-||P+
IRQ|Mustafa Al-Kadhimi|14|20,9,6|2:6 3:3 6:15 8:7 9:21 11:3 12:9 14:14 19:2 20:19 21:1|2021.10.10:6 2025.11.11:6|48|-||R+
KUR|Nechirvan Barzani|1|7|1:44 2:11 5:3 7:21 11:1 12:7 14:7 15:3 18:3|2024.10.20:1|73|-||X+
SYR|Bashar al-Assad|7|20|1:5 2:7 3:3 4:3 5:2 7:52 8:3 9:4 11:5 12:7 13:2 16:1 18:2 20:4|2021.5.26:7|84|-||R+
ROJ|Mazloum Abdi|18|-|1:13 3:9 5:7 18:63 22:8|-|48|-||X+
NUS|Abu Mohammad al-Julani|11|-|11:91 12:9|-|60|-||X+
FSA|Abdurrahman Mustafa|12|-|2:4 3:7 11:13 12:71 20:5|-|60|-||X+
LEB|Hassan Diab|14|8,9|1:14 2:18 3:8 4:3 7:2 8:14 9:15 12:3 14:16 16:3 18:2 20:2|2022.5.15:14|48|-||M
JOR|Abdullah II|0|-|0:58 1:12 6:4 11:3 12:14 20:5 23:4|-|48|-||R
ISR|Benjamin Netanyahu|1|2,6,13,3|0:9 1:29 2:19 3:3 4:7 5:3 6:8 7:3 12:4 13:6 15:5 18:4|2021.3.23:2 2022.11.1:1|48|-|ISR_bluewhite|P+
PAL|Mahmoud Abbas|18|-|3:6 4:7 8:2 9:5 11:1 12:33 13:3 18:42 20:1|-|60|-||X+
HAM|Ismail Haniyeh|12|9|0:14 4:6 9:11 11:4 12:55 18:10|-|60|-||X+
HEZ|Hassan Nasrallah|9|-|9:100|-|60|-||X+
SAU|Salman bin Abdulaziz Al-Saud|10|-|0:2 8:8 9:1 10:76 11:3 12:8 17:1 21:1|-|48|-||P+
YEM|Abd Rabbuh Mansur Hadi|0|12|0:37 3:5 7:1 9:16 10:4 11:5 12:20 14:3 18:7 22:2|-|84|-||R+
HOU|Abdul-Malik al-Houthi|9|-|1:3 9:71 11:4 13:13 22:9|-|60|-||X+
OMA|Haitham bin Tariq|13|-|3:1 6:1 12:3 13:95|-|48|-||M
UAE|Khalifa bin Zayed Al Nahyan|0|-|0:87 4:1 8:1 11:1 12:9 21:1|-|48|-||R+
QAT|Tamim bin Hamad Al-Thani|13|-|1:1 7:1 10:3 11:1 12:9 13:84 20:1|-|48|-||M
KUW|Sabah Al-Ahmad Al-Jaber Al-Sabah|0|-|0:42 2:6 3:3 8:9 9:3 10:9 11:1 12:9 18:6 20:12|-|48|-||M
BHR|Hamad bin Isa Al Khalifa|0|-|0:44 6:24 8:8 10:7 11:1 12:9 18:3 20:4|-|48|-||M
TUR|Recep Tayyip Erdoğan|12|20|1:26 2:8 4:1 6:3 12:41 17:11 20:10|2023.5.14:12|60|2/1|Turkey_FP_banned Kurds_phase1 Kurds_phase2 Kurds_phase3 Kurds_phase4|P+
NCY|Mustafa Akıncı|18|-|1:37 2:9 3:23 7:7 14:7 18:17|2020.10.11:1 2025.10.19:3|60|2/1||X
EGY|Abdel Fattah el-Sisi|0|-|0:61 1:4 2:6 3:3 4:1 5:1 10:4 11:3 12:9 14:3 22:5|2023.12.10:0|69|-|EGY_sinai_province_formed|P+

# ---------------- Asia meridional y oriental
RAJ|Narendra Modi|14|21|0:2 1:2 2:4 3:21 4:1 6:3 12:1 13:5 14:43 18:7 19:2 20:4 21:5|2024.4.19:14|60|-||P+
PAK|Imran Khan|20|2|1:2 2:4 3:14 5:3 6:25 8:1 11:4 12:4 20:35 21:4 22:4|2024.2.8:6|67|-||P+
BAN|Sheikh Hasina|6|1|1:7 2:3 3:2 4:1 5:1 6:58 12:5 19:1 20:22|2024.1.7:6 2026.2.12:20|60|-||R
SRI|Gotabaya Rajapaksa|18|-|2:1 4:5 14:3 18:61 20:26 23:4|2024.9.21:4|58|2/1||R
NEP|Khadga Prasad Sharma Oli|4|19|3:30 4:31 5:1 14:4 17:1 18:10 19:18 23:5|2022.11.20:4 2026.3.5:3|60|-||M
BHU|Lotay Tshering|18|-|1:3 13:20 14:32 18:41 23:4|2023.11.30:13|60|-||M
MLD|Ibrahim Mohamed Solih|2|20|1:33 2:49 11:2 12:3 14:4 20:9|2023.9.9:1|60|2/1||M
CHI|Xi Jinping|4|-|1:3 2:4 3:9 4:76 5:3 7:2 18:2 22:1|-|48|-|CHI_etip_renamed|S
HKG|Carrie Lam|6|5,15|1:21 2:13 3:8 5:7 6:22 7:6 14:3 15:7 20:13|2022.5.8:6|60|2/1||X
MAC|Ho Iat Seng|6|-|1:6 2:12 3:4 5:21 6:55 20:2|2024.10.13:6|60|2/1||X
TAI|Tsai Ing-wen|2|-|1:33 2:42 3:7 6:1 14:3 17:2 18:11 20:1|2024.1.13:2|48|2/2||R
MON|Ukhnaagiin Khurelsukh|4|-|1:3 2:31 3:4 4:45 5:8 17:3 18:4 20:2|2021.6.9:4 2027.6.9:4|72|1/1||M
NKO|Kim Jong-un|4|-|4:95 5:2 7:2 22:1|-|48|-||R
KOR|Moon Jae-in|3|-|1:35 2:5 3:43 5:1 17:1 18:7 20:6 22:2|2022.3.9:1 2025.6.3:3|60|1/1||P
JAP|Shinzo Abe|1|3|1:42 2:17 3:13 14:4 16:9 18:2 19:9 23:4|2021.10.31:1 2024.10.27:1|48|-|JAP_constitutional_democratic_party_flag JAP_reiwa_shinsengumi_flag JAP_democratic_party_for_the_people_flag JAP_innovation_party_flag|P
VIE|Nguyen Phu Trong|19|-|2:5 3:4 4:9 19:82|-|60|-||R
LAO|Bounnhang Vorachith|4|-|4:97 19:3|-|60|-||M
CBD|Hun Sen|7|-|1:5 7:73 14:2 16:15 18:5|2023.7.23:7|60|-||M
SIA|Prayut Chan-o-cha|22|1,14|1:18 2:3 3:21 14:4 18:25 22:27 23:2|2023.5.14:18|50|-|SIA_peoples_power_founded SIA_pheu_thai_founded SIA_bhumjaithai_founded|R
BRM|Aung San Suu Kyi|16|-|1:3 3:2 14:9 16:60 18:2 20:14 21:4 22:6|2020.11.8:16|60|-|BRM_usdp_formed BRM_anp_formed|R+
MAY|Muhyiddin Yassin|20|12|3:27 12:17 14:3 18:18 20:35|2022.11.19:3|54|-||R
SIN|Lee Hsien Loong|1|-|1:46 2:5 3:12 7:7 13:8 14:3 16:10 18:4 19:2 20:3|2025.5.3:1|58|-|formation_of_reform_party|R
IND|Joko Widodo|5|1,6,12,21|1:10 2:7 3:1 5:22 6:14 7:9 11:2 12:5 13:9 14:8 21:13|2024.2.14:6|58|2/2||P
PHI|Rodrigo Duterte|5|1,20|0:6 1:9 2:9 3:4 4:4 5:33 11:1 13:4 15:5 16:9 18:3 20:11 21:2|2022.5.9:0|72|1/1||R+
BRU|Hassanal Bolkiah|12|-|12:100|-|48|-||M
TIM|Taur Matan Ruak|18|-|1:3 2:8 3:35 4:1 5:3 14:3 18:45 20:2|2023.5.21:3|60|-||M
KAC|N'Ban La|13|-|13:100|-|48|-||X+
KAR|Mutu Say Poe|13|-|13:87 14:13|-|48|-||X
SHN|Yawd Serk|13|-|13:100|-|48|-||X
WAA|Bao Youxiang|4|-|4:100|-|48|-||X

# ---------------- Oceania
AST|Scott Morrison|1|14|1:35 2:1 3:36 6:1 14:6 15:2 16:1 17:12 20:5 21:1|2022.5.21:3 2025.5.3:3|36|-||P
NZL|Jacinda Ardern|3|20,17|1:29 2:1 3:52 14:1 16:6 17:6 18:2 20:3|2020.10.17:3 2023.10.14:1|36|-||R
PAP|James Marape|3|14|2:13 3:36 5:15 14:27 18:9|2022.7.4:3|60|-||M
FIJ|Frank Bainimarama|2|-|1:39 2:49 3:2 18:8 20:2|2022.12.14:1|48|-|FIJ_parties_decree_2013|M
SOL|Manasseh Sogavare|5|-|2:19 3:14 5:33 14:9 16:8 18:15 20:2|2024.4.17:5|60|-||M
VAN|Bob Loughman|3|14|1:18 2:19 3:37 14:26|2022.10.13:14 2025.1.16:3|48|-||M
SAM|Tuilaepa Malielegaoi|1|-|1:61 18:37 23:2|2021.4.9:18 2025.8.29:18|60|-||M
TON|Tupou VI|0|-|0:51 14:15 18:29 23:5|2021.11.18:0|48|-||M
KIR|Taneti Maamau|3|-|2:9 3:57 6:21 18:13|2024.8.14:3|48|-||M
TUL|Kausea Natano|2|-|2:62 3:23 18:15|2024.1.26:2|48|-||M
NAU|Lionel Aingimea|2|-|2:54 3:25 7:8 15:13|2022.9.24:2|36|-||M
MAR|David Kabua|1|-|1:49 2:14 3:29 18:8|2023.11.20:3|48|-||M
MIC|David Panuelo|2|-|1:17 2:57 3:7 6:6 14:7 16:6|2023.3.7:2|48|-||M
PAU|Thomas Remengesau Jr.|3|-|1:44 2:9 3:39 18:8|2020.11.3:1 2024.11.5:1|48|2/2||M

# ---------------- America
USA|Donald Trump|1|20|1:35 2:46 3:5 4:1 5:1 14:2 16:2 17:1 18:3 20:4|2020.11.3:2 2024.11.5:1|48|2/1||S+
CAN|Justin Trudeau|2|-|1:31 2:36 3:17 17:6 18:7 20:3|2021.9.20:2 2025.4.28:2|48|-|CAN_conservative_party_formed CAN_ccce_renamed CAN_business_council_renamed|P
MEX|Andrés Manuel López Obrador|5|19|1:20 2:18 3:5 5:43 17:4 18:6 19:4|2024.6.2:5|72|1/1||R+
GUA|Alejandro Giammattei|14|16|1:7 2:3 3:26 4:5 5:7 6:5 14:21 16:9 17:3 18:5 19:5 20:4|2023.6.25:18|48|1/1||M
BLZ|Dean Barrow|1|-|1:39 2:2 3:56 17:1 18:2|2020.11.11:3 2025.3.12:3|60|-||M
HON|Juan Orlando Hernandez|20|-|2:20 3:32 4:1 5:3 14:4 20:40|2021.11.28:3 2025.11.30:20|48|2/2||M
ELS|Nayib Bukele|1|-|1:68 2:2 3:2 5:11 6:1 13:3 14:12 18:1|2024.2.4:1|60|1/1||M
NIC|Daniel Ortega|5|-|1:7 2:14 4:2 5:60 6:13 17:2 19:2|2021.11.7:5|60|-||M
COS|Carlos Alvarado Quesada|3|1|1:14 2:24 3:19 5:8 14:13 16:5 17:2 18:5 20:10|2022.2.6:2 2026.2.1:20|48|1/1||M
PAN|Laurentino Cortizo|3|2|1:31 2:6 3:35 5:4 14:5 20:19|2024.5.5:1|60|1/1||M
CUB|Miguel Díaz-Canel|4|-|0:2 1:4 2:3 3:4 4:77 14:2 18:2 19:5 22:1|-|60|-||R
DOM|Luis Abinader|18|-|1:3 2:38 3:3 17:1 18:52 20:3|2024.5.19:18|48|2/1||M
HAI|Jovenel Moïse|2|-|1:11 2:33 3:19 5:9 14:8 17:3 18:12 20:3 21:2|2021.9.19:2|60|1/1||M
JAM|Andrew Holness|1|-|1:55 2:1 14:1 18:43|2020.9.3:1 2025.9.3:1|60|-||M
BAH|Hubert Minnis|1|-|1:47 2:45 14:1 16:4 20:3|2021.9.16:2|60|-||M
TRI|Keith Rowley|2|-|2:49 15:2 18:47 20:2|2025.4.28:18|56|-||M
BAR|Mia Mottley|3|-|2:22 3:71 5:3 16:3 18:1|2022.1.19:3|48|-||M
GRA|Keith Mitchell|1|-|1:57 2:42 4:1|2022.6.23:2|60|-||M
STL|Allen Chastanet|1|-|1:49 2:2 3:49|2021.7.26:3 2025.12.1:3|60|-||M
STV|Ralph Gonsalves|18|-|2:1 14:47 17:2 18:50|2020.11.5:18 2025.11.27:14|60|-||M
STK|Timothy Harris|1|14|1:34 2:7 14:20 18:39|2022.8.5:18|60|-||M
ANT|Gaston Browne|18|-|2:3 3:39 18:58|2023.1.18:18|60|-||M
DMI|Roosevelt Skerrit|18|-|1:1 14:41 18:58|2022.12.6:18|60|-||M
GUY|Irfaan Ali|5|-|1:1 2:9 3:39 5:50 18:1|2025.9.1:5|60|2/1||M
SUR|Chan Santokhi|18|14|1:27 14:12 18:59 20:2|2025.5.25:1|60|-||M
VEN|Nicolás Maduro|5|4|2:26 3:11 4:4 5:33 14:13 15:2 18:11|2024.7.28:5|72|-||R+
COL|Iván Duque|20|1,18|1:12 2:14 3:17 4:3 5:18 14:3 17:10 18:7 20:16|2022.5.29:5 2026.5.31:20|48|1/1||R+
ECU|Lenin Moreno|2|14|1:17 2:8 3:11 5:32 14:15 18:14 20:3|2021.2.7:14 2025.2.9:14|48|1/1||R
PRU|Martín Vizcarra|2|1|1:12 2:19 3:8 4:5 5:4 14:9 16:3 17:7 18:11 20:16 21:6|2021.4.11:4 2026.4.12:20|60|1/1||R
BOL|Jeanine Áñez|14|3|1:6 2:23 3:9 5:37 14:12 18:3 20:10|2020.10.18:5 2025.8.17:1|60|-||R
PAR|Mario Abdo Benítez|14|-|2:33 3:5 4:2 5:8 6:3 14:46 18:3|2023.4.30:14|60|1/1||M
CHL|Sebastián Piñera|2|1|1:18 2:19 3:9 4:8 5:5 14:12 16:3 17:3 18:18 19:5|2021.11.21:18 2025.11.16:1|48|1/1||R
ARG|Alberto Fernández|6|13|1:25 2:6 3:11 4:1 6:30 13:18 16:3 18:2 19:3 20:1|2023.10.22:16|48|2/1||R
URG|Luis Alberto Lacalle Pou|1|2,20|1:29 2:12 4:3 5:36 16:1 17:2 18:4 20:11 22:2|2024.10.27:5|60|1/1||M
BRA|Jair Bolsonaro|20|1|1:12 2:11 3:9 4:3 5:22 14:3 15:9 16:4 17:3 18:3 19:1 20:20|2022.10.2:5|48|2/1|BRA_democrats_party_formed BRA_phs_joined_podemos BRA_mdb_renamed BRA_cidadania_renamed|P
GRN|Kim Kielsen|3|2|1:5 2:20 3:28 18:26 20:17 22:1 23:3|2021.4.6:18 2025.3.11:2|48|-||X

# ---------------- Africa
MOR|Saadeddine Othmani|12|1,13,16,3|0:9 1:18 2:5 3:9 5:3 12:25 13:7 14:11 15:12 16:1|2021.9.8:1|60|-||R
ALG|Abdelmajid Tebboune|7|2|1:3 2:15 3:3 6:3 7:43 11:1 12:15 13:3 14:3 16:4 18:4 19:3|2024.9.7:7|57|2/1||R
TUN|Kais Saied|14|12,3|0:9 1:6 2:14 3:9 11:1 12:21 14:28 19:3 20:9|2024.10.6:14|60|2/1||R
LBA|Fayez al-Sarraj|13|12|1:7 2:9 3:4 7:12 11:6 12:21 13:29 14:4 18:5 23:3|-|48|-|LBA_fall_of_gaddafi LBA_democratic_reform|R+
HOR|Khalifa Haftar|22|6|6:22 7:14 10:15 22:49|-|48|-||X+
SHA|Brahim Ghali|7|-|7:95 13:5|-|60|-||X
MAU|Mohamed Ould Ghazouani|20|14|0:4 4:3 5:8 6:4 11:1 12:17 14:8 20:52 22:3|2024.6.29:20|60|2/1||M
MAL|Ibrahim Boubacar Keita|3|18|1:7 2:24 3:27 4:3 5:2 11:9 12:7 14:3 18:14 22:4|2023.7.30:3|60|2/2||R+
NGR|Mahamadou Issoufou|3|2|1:22 2:12 3:39 5:12 11:4 12:4 14:7|2020.12.27:3|60|2/2||M+
CHA|Idriss Déby|13|7|0:4 2:7 3:14 7:9 13:61 18:5|2021.4.11:13|60|-||R+
SUD|Abdel Fattah al-Burhan|22|18|1:11 4:6 7:9 11:7 12:15 13:7 14:16 18:12 22:17|-|60|-||R+
SSU|Salva Kiir Mayardit|13|20|2:2 5:4 13:56 14:3 20:9 22:26|-|60|-||M+
ERI|Isaias Afewerki|5|-|5:84 11:6 18:10|-|48|-||M
ETH|Abiy Ahmed|5|-|1:4 2:16 5:62 14:9 18:7 23:2|2021.6.21:5 2026.6.1:5|60|-||R+
DJI|Ismail Omar Guelleh|18|-|1:9 2:6 11:3 12:5 14:4 18:73|2021.4.9:18|60|-||M
SOM|Mohamed Abdullahi Mohamed|2|-|0:6 2:29 6:11 11:18 13:5 14:12 16:19|2022.5.15:16|60|-||M+
AIA|Ahmad Umar|11|-|11:93 12:7|-|48|-||X+
PUN|Said Abdullahi Deni|13|-|13:81 14:19|2024.1.8:13|60|2/1||X+
SML|Muse Bihi Abdi|17|-|2:40 3:5 17:55|2024.11.13:2|84|2/1||X
KEN|Uhuru Kenyatta|20|14|1:6 2:4 5:2 11:1 13:6 14:4 16:3 18:26 20:48|2022.8.9:20|60|2/2||R+
UGA|Yoweri Museveni|13|-|2:27 13:61 14:4 18:7 23:1|2021.1.14:13 2026.1.15:13|60|-||R+
RWA|Paul Kagame|20|-|1:3 3:4 17:2 20:89 22:2|2024.7.15:20|84|-||M+
BUR|Évariste Ndayishimiye|14|-|2:3 14:68 18:25 20:4|2027.5.20:14|84|2/1||M
TNZ|John Magufuli|18|-|1:25 2:7 3:2 5:1 17:7 18:58|2020.10.28:18 2025.10.29:18|60|2/1||R
DRC|Félix Tshisekedi|3|18|2:21 3:26 5:9 14:11 18:33|2023.12.20:3|60|2/1|DRC_kabila_dead|R+
CNG|Denis Sassou Nguesso|5|-|1:5 2:9 5:68 14:11 18:7|2021.3.21:5 2026.3.15:5|60|-||M
GAB|Ali Bongo Ondimba|1|-|1:58 3:21 14:7 18:6 19:8|2023.8.26:1|84|-||M
EGU|Teodoro Obiang Nguema Mbasogo|13|-|1:3 3:3 13:92 14:2|-|72|-||M
CAM|Paul Biya|0|-|0:67 2:4 3:7 4:2 7:4 11:2 18:14|2025.10.12:0|84|-||R+
CAR|Faustin-Archange Touadéra|6|-|2:19 3:20 6:35 13:9 14:9 17:2 18:6|2020.12.27:6 2025.12.28:6|60|2/1||M+
NIG|Muhammadu Buhari|3|-|1:4 3:49 5:2 11:3 12:2 14:37 18:2 20:1|2023.2.25:3|48|2/2||P+
BEN|Patrice Talon|0|1|0:39 1:28 2:6 13:15 16:7 17:1 18:4|2021.4.11:0 2026.4.12:0|60|2/1||M
TOG|Faure Gnassingbe|13|-|3:5 5:3 13:67 14:3 17:18 18:4|2024.4.29:13|60|-||M
GAH|Nana Akufo-Addo|1|-|1:50 2:2 3:45 4:1 16:1 19:1|2020.12.7:1 2024.12.7:3|48|2/1||R
BFA|Roch Marc Christian Kaboré|18|-|2:7 4:6 5:3 11:2 16:23 18:44 22:15|2020.11.22:18|60|2/1||M+
CDI|Alassane Ouattara|16|-|3:2 5:22 14:6 16:46 18:19 20:5|2020.10.31:16 2025.10.25:16|60|-||R
LIB|George Weah|18|21|2:29 3:3 5:4 14:4 18:42 20:9 21:9|2023.10.10:2|72|2/1||M
SIE|Julius Maada Bio|2|-|1:3 2:47 5:42 16:4 18:4|2023.6.24:2|63|2/1||M
GUI|Alpha Condé|18|-|0:7 2:32 13:4 18:53 20:4|2020.10.18:18|60|-||M
GUB|Umaro Sissoco Embaló|18|3|3:21 4:3 5:34 16:9 18:30 22:3|2025.11.23:18|60|2/1||M
GAM|Adama Barrow|2|-|1:7 2:41 3:29 14:9 18:4 20:10|2021.12.4:2 2026.12.5:2|60|-||M
SEN|Macky Sall|14|18|0:2 1:15 2:13 3:5 5:16 14:41 18:8|2024.3.24:5|60|2/2||R
VER|Jorge Carlos Fonseca|2|-|1:7 2:51 3:38 14:2 16:2|2021.10.17:3|60|2/2||M
SAO|Jorge Bom Jesus|5|2|2:10 5:43 14:44 16:3|2022.9.25:14|48|-||M
AGL|João Lourenço|5|-|1:28 2:3 4:7 5:52 14:2 18:5 22:3|2022.8.24:5|60|2/1||R
ZAM|Edgar Lungu|18|-|1:1 2:48 3:2 5:1 14:2 17:1 18:45|2021.8.12:2 2026.8.13:2|60|2/2||M
ZIM|Emmerson Mnangagwa|5|-|2:3 3:42 5:51 18:2 22:2|2023.8.23:5|60|2/1||R
MLW|Lazarus Chakwera|14|2|1:4 2:10 14:49 18:37|2025.9.16:18|63|2/1||M
MOZ|Filipe Nyusi|5|-|1:23 5:67 11:3 14:5 18:2|2024.10.9:5|60|2/2||R+
BOT|Mokgweetsi Masisi|14|-|2:5 14:52 16:5 18:38|2024.10.30:18|60|2/1|BOT_alliance_for_progressives_formed BDP_split UDC_formed BOT_business_botswana_formed|M
NAM|Hage Geingob|5|-|1:18 3:3 4:5 5:58 16:6 18:4 20:6|2024.11.27:5|60|2/2||M
SAF|Cyril Ramaphosa|5|-|1:3 2:20 3:1 5:55 14:4 17:1 18:1 19:11 20:4|2024.5.29:5|60|2/1|SAF_democratic_alliance_founded SAF_al_jamaah_founded SAF_economic_freedom_fighters_founded SAF_freedom_front_plus_founded|R
LES|Moeketsi Majoro|5|3|1:7 2:9 3:28 5:39 14:3 18:14|2022.10.7:2|60|-||M
SWA|Ambrose Dlamini|1|0|0:23 1:28 2:6 3:14 5:4 23:25|2023.9.29:1|60|-||M
MAD|Andry Rajoelina|14|-|1:29 2:7 3:12 5:5 14:47|2023.11.16:14|60|2/1||M
MRT|Pravind Jugnauth|14|20|3:29 6:6 14:41 16:3 18:18 20:3|2024.11.10:3|60|-||M
COM|Azali Assoumani|3|-|1:14 2:9 3:58 18:17 19:2|2024.1.14:3|58|2/1||M
SEY|Danny Faure|5|-|1:51 4:2 5:42 13:2 18:3|2020.10.22:1 2025.9.25:5|60|2/1||M
'''

# Gobernantes que Millennium Dawn no crea en ningun archivo: retrato (None = generico, a reemplazar) y rasgos ademas del de su ideologia.
# Un retrato sin carpeta se busca en gfx/leaders/<ETIQUETA>/.
NEW = {
	'Vladimir Putin': ('Vladimir_Putin_older.dds', 'spy geopolitical_thinker political_dancer likeable sly rational'),   # MD da la foto de 2000
	'Xavier Espot Zamora': ('xavier_zamora.dds', 'lawyer'), 'Ahmad Umar': ('gfx/leaders/SHB/Ahmad_Umar.dds', 'ruthless'),
	'Alberto Fernández': ('gfx/leaders/ARG/Alberto_Fernandez.dds', 'lawyer career_politician'), 'Scott Morrison': ('white_011', 'career_politician'),
	'Sebastian Kurz': ('Sebastian_Kurz.dds', 'career_politician polished'), 'Hubert Minnis': ('black_005', 'doctor'),
	'Mia Mottley': ('gfx/leaders/BAR/Mia_Mottley.dds', 'lawyer capable'), 'Sophie Wilmès': ('Sophie_Wilmes.dds', 'economist'),
	'Patrice Talon': ('black_009', 'businessman'), 'Dean Barrow': ('black_014', 'lawyer'),
	'Šefik Džaferović': ('sefik_Dzaferovicpng.dds', 'lawyer'), 'Évariste Ndayishimiye': ('gfx/leaders/BUR/Evariste_Ndayishimiye.dds', 'military_career'),
	'Justin Trudeau': ('Justin_Trudeau.dds', 'teacher likeable'), 'Faustin-Archange Touadéra': ('black_020', 'scientist pro_russia'),
	'Sebastián Piñera': ('gfx/leaders/CHL/Sebastian_Pinera.dds', 'businessman economist'), 'Iván Duque': ('gfx/leaders/COL/Ivan_Duque.dds', 'lawyer pro_american'),
	'Carlos Alvarado Quesada': ('gfx/leaders/COS/Carlos_Alvarado_Quesada.dds', 'writer'), 'Miguel Díaz-Canel': ('miguel_diaz_canel.dds', 'career_politician'),
	'Nicos Anastasiades': ('CYP_Nicos_Anastasiades.dds', 'lawyer'), 'Roosevelt Skerrit': ('gfx/leaders/DMI/Roosevelt_Skerrit.dds', 'teacher'),
	'Denis Pushilin': ('gfx/leaders/DPR/Penis_Dushilin.dds', 'pro_russia'), 'Félix Tshisekedi': ('gfx/leaders/DRC/Felix_Tshisekedi.dds', 'career_politician'),
	'Abdel Fattah el-Sisi': ('EGY_Abdel_Fattah_el-Sisi.dds', 'military_career ruthless'), 'Nayib Bukele': ('gfx/leaders/ELS/Nayib_Bukele.dds', 'businessman populist'),
	'Jüri Ratas': ('gfx/leaders/USoE/juri_ratas.dds', 'economist'), 'Abiy Ahmed': ('gfx/leaders/ETH/Abiy_Ahmed.dds', 'military_career'),
	'Bárður á Steig Nielsen': ('gfx/leaders/FAO/Barur_a_Steig_Nielsen.dds', ''), 'Frank Bainimarama': ('Frank_Bainimarama_Leader.dds', 'military_career'),
	'Abdurrahman Mustafa': ('gfx/leaders/FSA/Abdurrahman_Mustafa.dds', ''), 'Oliver Spasovski': ('gfx/leaders/FYR/Oliver_Spasovski.dds', 'lawyer'),
	'Adama Barrow': ('gfx/leaders/GAM/Adama_Barrow.dds', 'businessman'), 'Giorgi Gakharia': ('gfx/leaders/GEO/Giorgi_Gakharia.dds', ''),
	'Umaro Sissoco Embaló': ('gfx/leaders/GUB/Umaro_Sissoco_Embalo.dds', 'military_career'), 'Jovenel Moïse': ('black_038', 'businessman'),
	'Ismail Haniyeh': ('gfx/leaders/PAL/ismail_haniyeh.dds', 'anti_zionist'), 'Pope Francis': ('white_023', 'cleric humble'),
	'Khalifa Haftar': ('gfx/leaders/CYR/Khalifa_Haftar.dds', 'military_career ruthless'),
	'Abdul-Malik al-Houthi': ('gfx/leaders/YEM/abdul_malik_al_houthi.dds', 'cleric pro_iranian anti_zionist'),
	'Joko Widodo': ('southeastasian_004', 'businessman humble'), 'Mustafa Al-Kadhimi': ('gfx/leaders/IRQ/Mustafa_Al_Kadhimi.dds', 'journalist spy'),
	'Andrew Holness': ('black_041', 'career_politician'), 'Kassym-Jomart Tokayev': ('kasym_jomart_tokayev.dds', 'career_politician polished'),
	'Uhuru Kenyatta': ('black_044', 'businessman'), 'Avdullah Hoti': ('gfx/leaders/KOS/Avdullah_Hoti.dds', 'economist'),
	'Nechirvan Barzani': ('gfx/leaders/KUR/Nechirvan_Barzani.dds', 'career_politician'),
	'Sabah Al-Ahmad Al-Jaber Al-Sabah': ('Sabah_Al-Ahmad_Al-Jaber_Al-Sabah.dds', 'king'),
	'Sooronbay Jeenbekov': ('sooronbay_jeenbekov.dds', 'career_politician'), 'Bounnhang Vorachith': ('southeastasian_007', 'military_career'),
	'Krišjānis Kariņš': ('Arturs_Krisjanis_Karins.dds', 'businessman'), 'Fayez al-Sarraj': ('gfx/leaders/GNA/Fayez_al_Sarraj.dds', 'ex_engineer'),
	'Hassan Diab': ('gfx/leaders/LEB/Hassan_Diab.dds', 'educator'), 'Moeketsi Majoro': ('gfx/leaders/LES/Moeketsi_Majoro.dds', 'economist'), 'George Weah': ('black_003', 'likeable'),
	'Adrian Hasler': ('white_029', 'economist'), 'Saulius Skvernelis': ('white_032', ''), 'Leonid Pasechnik': ('gfx/leaders/LPR/Leonid_Pasechnik.dds', 'spy pro_russia'),
	'Xavier Bettel': ('Xavier_Bettel.dds', 'lawyer'), 'Ho Iat Seng': ('ho_lat_seng.dds', 'pro_china businessman'),
	'Andry Rajoelina': ('gfx/leaders/MAD/Andry_Rajoelina.dds', 'businessman populist'), 'David Kabua': ('gfx/leaders/MAR/David_Kabua.dds', ''),
	'Mohamed Ould Ghazouani': ('gfx/leaders/MAU/Mohamed_Ould_Ghazouani.dds', 'military_career'), 'Muhyiddin Yassin': ('gfx/leaders/MAY/Muhyiddin_Yassin.dds', 'career_politician'),
	'David Panuelo': ('gfx/leaders/MIC/David_Panuelo.dds', 'pro_american'), 'Ibrahim Mohamed Solih': ('gfx/leaders/MLD/Ibrahim_Mohamed_Solih.dds', 'career_politician'),
	'Robert Abela': ('gfx/leaders/MLT/Robert_Abela.dds', 'lawyer'), 'Ion Chicu': ('white_041', 'economist'), 'Lazarus Chakwera': ('black_008', 'cleric'),
	'Serge Telle': ('white_044', ''), 'Filipe Nyusi': ('black_011', 'ex_engineer'), 'Pravind Jugnauth': ('gfx/leaders/MRT/Pravind_Jugnauth.dds', 'lawyer'),
	'Lionel Aingimea': ('gfx/leaders/NAU/Lionel_Aingimea.dds', 'lawyer'), 'Mahamadou Issoufou': ('black_015', 'ex_engineer'),
	'Arayik Harutyunyan': ('white_047', 'businessman'), 'Haitham bin Tariq': ('Haitham_bin_Tariq_al_Said.dds', 'king'),
	'Mahmoud Abbas': ('mahmoud_abbas.dds', 'career_politician'), 'Laurentino Cortizo': ('gfx/leaders/PAN/Laurentino_Cortizo.dds', 'businessman'),
	'James Marape': ('gfx/leaders/PAP/James_Marape.dds', ''), 'Mario Abdo Benítez': ('gfx/leaders/PAR/Mario_Abdo_Benitez.dds', 'career_politician'),
	'Vadim Krasnoselsky': ('vadim_krasnoselskyi.dds', 'pro_russia'), 'Martín Vizcarra': ('gfx/leaders/PRU/Martin_Vizcarra.dds', 'ex_engineer'),
	'Said Abdullahi Deni': ('gfx/leaders/PUN/Said_Abdullahi_Deni.dds', 'businessman'), 'Narendra Modi': ('narendra_modi.dds', 'populist polished political_dancer'),
	'Mazloum Abdi': ('Mazloum_Abdi.dds', 'military_career guerrilla_leader'), 'Cyril Ramaphosa': ('black_024', 'businessman lawyer'),
	'Jorge Bom Jesus': ('gfx/leaders/SAO/Jorge_Bom_Jesus.dds', 'teacher'), 'Macky Sall': ('black_030', 'ex_engineer'), 'Danny Faure': ('black_033', 'career_politician'),
	'Julius Maada Bio': ('gfx/leaders/SIE/Julius_Maada_Bio.dds', 'military_career'), 'Luca Beccari': ('gfx/leaders/SMA/Luca_Beccari.dds', ''), 'Muse Bihi Abdi': ('black_039', 'military_career'),
	'Manasseh Sogavare': ('manasseh_sogavare.dds', 'pro_china'), 'Mohamed Abdullahi Mohamed': ('gfx/leaders/SOM/Mohamed_Abdullahi_Mohamed.dds', 'career_politician'),
	'Gotabaya Rajapaksa': ('gfx/leaders/SRI/Gotabaya_Rajapaksa.dds', 'military_career'), 'Abdel Fattah al-Burhan': ('Abdel_Fattah_al_Burhan.dds', 'military_career'),
	'Chan Santokhi': ('gfx/leaders/SUR/Chan_Santokhi.dds', ''), 'Ambrose Dlamini': ('gfx/leaders/SWA/Ambrose_Dlamini.dds', 'businessman'), 'Simonetta Sommaruga': ('gfx/leaders/SWI/Simonetta_Sommaruga.dds', ''),
	'Emomali Rahmon': ('Emomali_Rahmon.dds', 'career_politician ruthless'), 'Hibatullah Akhundzada': ('salafi_002', 'cleric'),
	'John Magufuli': ('black_004', 'scientist stubborn'), 'Gurbanguly Berdimuhamedow': ('middleeast_019', 'doctor'),
	'Kausea Natano': ('gfx/leaders/TUL/Kausea_Natano.dds', ''), 'Kais Saied': ('gfx/leaders/TUN/Kais_Saied.dds', 'lawyer educator'),
	'Khalifa bin Zayed Al Nahyan': ('khalifa_bin_zayed_al_nahyan.dds', 'king'), 'Shavkat Mirziyoyev': ('shavkat_mirziyoyev.dds', 'ex_engineer'),
	'Bob Loughman': ('gfx/leaders/VAN/Bob_Loughman.dds', ''), 'Nicolás Maduro': ('Nicolas_Maduro.dds', 'pro_russia stubborn'),
	'Jorge Carlos Fonseca': ('black_010', 'lawyer writer'), 'Edgar Lungu': ('Portrait_Edgar_Lungu.dds', 'lawyer'),
	'Emmerson Mnangagwa': ('gfx/leaders/ZIM/Emmerson_Mnangagwa.dds', 'guerrilla_leader ruthless'),
	'Ralph Gonsalves': ('Ralph_Gonsalves.dds', 'career_politician lawyer'),
	# Sucesores
	'Olaf Scholz': ('gfx/leaders/GER/Olaf_Scholz.dds', 'lawyer'), 'Friedrich Merz': ('gfx/leaders/GER/Friedrich_Merz.dds', 'lawyer businessman'), 'Anthony Albanese': ('gfx/leaders/AST/Anthony_Albanese.dds', 'career_politician'),
	'Luis Arce': ('gfx/leaders/BOL/Luis_Arce.dds', 'economist'), 'Gabriel Boric': ('gfx/leaders/CHL/Gabriel_Boric.dds', ''), 'Gustavo Petro': ('gfx/leaders/COL/Gustavo_Petro.dds', 'economist'),
	'Claudia Sheinbaum': ('gfx/leaders/MEX/Claudia_Sheinbaum.dds', 'scientist'), 'John Briceño': ('gfx/leaders/BLZ/John_Briceno.dds', 'businessman'), 'Pedro Castillo': ('gfx/leaders/PRU/Pedro_Castillo.dds', 'teacher'),
	'Yamandú Orsi': ('gfx/leaders/URG/Yamandu_Orsi.dds', 'teacher'), 'Javier Milei': ('latin_014', 'economist populist'), 'Guillermo Lasso': ('latin_017', 'businessman'),
	'Xiomara Castro': ('gfx/leaders/HON/Xiomara_Castro.dds', ''), 'Giorgia Meloni': ('giorgia_meloni.dds', 'career_politician'),
	'Naftali Bennett': ('naftali_bennett.dds', 'businessman military_career'), 'Prabowo Subianto': ('prabowo_subianto.dds', 'military_career'),
	'Bongbong Marcos': ('bongbong_marcos.dds', 'career_politician'), 'Christopher Luxon': ('gfx/leaders/NZL/Christopher_Luxon.dds', 'businessman'),
	'Shehbaz Sharif': ('gfx/leaders/PAK/Shehbaz_Sharif.dds', 'businessman'), 'Anura Kumara Dissanayake': ('gfx/leaders/SRI/Anura_Kumara_Dissanayake.dds', ''), 'William Ruto': ('gfx/leaders/KEN/William_Ruto.dds', 'businessman'),
	'Bola Tinubu': ('gfx/leaders/NIG/Bola_Tinubu.dds', 'businessman'), 'Mohamed Bazoum': ('gfx/leaders/NGR/Mohamed_Bazoum.dds', 'teacher'), 'Bassirou Diomaye Faye': ('gfx/leaders/SEN/Bassirou_Diomaye_Faye.dds', ''),
	'Robert Golob': ('gfx/leaders/SLV/Robert_Golob.dds', 'businessman'), 'Sadyr Japarov': ('sadyr_zhaparov.dds', 'populist'), 'Ersin Tatar': ('gfx/leaders/NCY/Ersin_Tatar.dds', 'economist'),
	'Zdravko Krivokapić': ('gfx/leaders/MNT/Zdravko_Krivokapic.dds', 'educator'), 'Natalia Gavrilița': ('gfx/leaders/MLV/Natalia_Gavrilita.dds', 'economist'), 'Wavel Ramkalawan': ('gfx/leaders/SEY/Wavel_Ramkalawan.dds', 'cleric'),
	'Fiamē Naomi Mataʻafa': ('gfx/leaders/SAM/Fiame_Naomi_Mataafa.dds', 'career_politician'), 'Dickon Mitchell': ('gfx/leaders/GRA/Dickon_Mitchell.dds', 'lawyer'), 'Philip J. Pierre': ('black_031', 'economist'),
	'Terrance Drew': ('gfx/leaders/STK/Terrance_Drew.dds', 'doctor'), 'Ebrahim Raisi': (None, ''), 'Alain Gagloev': ('gfx/leaders/SOO/alan_gagloev.dds', ''), 'Samia Suluhu Hassan': ('black_female_004', 'career_politician'), 'Surangel Whipps Jr.': ('gfx/leaders/PAU/Surangel_Whipps_Jr.dds', 'businessman'),
	'Daniel Risch': ('gfx/leaders/LIC/Daniel_Risch.dds', ''), 'Rodrigo Chaves': ('gfx/leaders/COS/Rodrigo_Chaves.dds', 'economist'), 'Ingrida Šimonytė': ('gfx/leaders/LIT/Ingrida_Simonyte.dds', 'economist'),
	'Dick Schoof': ('gfx/leaders/HOL/Dick_Schoof.dds', 'spy'), 'Mark Carney': ('Mark_Carney.dds', 'economist'), 'José Raúl Mulino': ('gfx/leaders/PAN/Jose_Raul_Mulino.dds', 'lawyer'),
	'Mohamed Muizzu': ('gfx/leaders/MLD/Mohamed_Muizzu.dds', 'ex_engineer'), 'Sitiveni Rabuka': ('sitiveni_rabuka.dds', 'military_career'), 'Maia Sandu': ('white_female_012', 'economist'),
	'Anwar Ibrahim': ('gfx/leaders/MAY/Anwar_Ibrahim.dds', 'career_politician'), 'Bernardo Arévalo': ('gfx/leaders/GUA/Bernardo_Arevalo.dds', 'educator'), 'Luiz Inácio Lula da Silva': ('luiz_inacio_lula_da_silva.dds', 'likeable'),
	'Edi Rama': ('ALB-edi-rama.dds', 'writer'), 'Lai Ching-te': ('white_001', 'doctor'),
}
NEW.pop('Ebrahim Raisi'); NEW.pop('Edi Rama'); NEW.pop('Lai Ching-te'); NEW.pop('Maia Sandu')

# Retratos que MD tiene guardados sin usar en resources/portrait_dump (esa carpeta no la carga el juego): el generador los copia a gfx/leaders/.
DUMP = {
	('AST', 'Scott Morrison'): 'AST/Scott_Morrison.dds',
	('BAH', 'Hubert Minnis'): 'BAH/hubert_minnis.dds',
	('BEN', 'Patrice Talon'): 'BEN/patrice_talon.dds',
	('BLZ', 'Dean Barrow'): 'BLZ/BLZ_Dean_Barrow.dds',
	('CAR', 'Faustin-Archange Touadéra'): 'CAR/faustin_archange_touadera.dds',
	('HAI', 'Jovenel Moïse'): 'HAI/jovenel_moise.dds',
	('HLS', 'Pope Francis'): 'HLS/jorge_mario_bergoglio.dds',
	('IND', 'Joko Widodo'): 'IND/Joko_Widodo.dds',
	('JAM', 'Andrew Holness'): 'JAM/andrew_holness.dds',
	('KEN', 'Uhuru Kenyatta'): 'KEN/Uhuru_Kenyatta.dds',
	('LAO', 'Bounnhang Vorachith'): 'LAO/Bounnhang_Vorachith.dds',
	('LIB', 'George Weah'): 'LIB/george_weah.dds',
	('LIC', 'Adrian Hasler'): 'LIC/adrian_hasler.dds',
	('LIT', 'Saulius Skvernelis'): 'LIT/saulius_skvernelis.dds',
	('MLV', 'Ion Chicu'): 'MLV/Ion_Chicu.dds',
	('MLW', 'Lazarus Chakwera'): 'MLW/lazarus_chakwera.dds',
	('MNC', 'Serge Telle'): 'MNC/serge_telle.dds',
	('MOZ', 'Filipe Nyusi'): 'MOZ/Filipe_Nyusi.dds',
	('NGR', 'Mahamadou Issoufou'): 'NGR/Mahamadou_Issoufou.dds',
	('NKR', 'Arayik Harutyunyan'): 'NKR/araik_harutyunian.dds',
	('SAF', 'Cyril Ramaphosa'): 'SAF/cyril_ramaphosa.dds',
	('SEN', 'Macky Sall'): 'SEN/Macky_Sall.dds',
	('SEY', 'Danny Faure'): 'SEY/Danny_Faure.dds',
	('SIA', 'Prayut Chan-o-cha'): 'SIA/Portrait_Prayut_Chan_ocha.dds',
	('SML', 'Muse Bihi Abdi'): 'SML/muse_bihi_abdi.dds',
	('STK', 'Timothy Harris'): 'STK/Timothy_Harris.dds',
	('TAL', 'Hibatullah Akhundzada'): 'TAL/Hibatullah_Akhundzada.dds',
	('TNZ', 'John Magufuli'): 'TNZ/John_Magufuli.dds',
	('TRK', 'Gurbanguly Berdimuhamedow'): 'TRK/Gurbanguly_Berdimuhamedow.dds',
	('VER', 'Jorge Carlos Fonseca'): 'VER/CAV_Jorge_Carlos_Fonseca.dds',
	('ARG', 'Javier Milei'): 'ARG/javier_milei.dds',
	('ECU', 'Guillermo Lasso'): 'ECU/guillermo_lasso.dds',
	('STL', 'Philip J. Pierre'): 'STL/philip_pierre.dds',
	('TNZ', 'Samia Suluhu Hassan'): 'TNZ/samia_suluhu.dds',
}

# Ganador real de una eleccion que la lista de lideres de MD no tiene (o tiene con otro): etiqueta, desde que fecha, casillero, nombre.
# Se crea despues del recuento solo si ese partido gobierna de verdad, tambien si lo logro un jugador.
SUCCESSORS = [
	('MNT', '2020.8.30', 14, 'Zdravko Krivokapić'), ('KYR', '2020.10.4', 14, 'Sadyr Japarov'), ('NCY', '2020.10.11', 1, 'Ersin Tatar'),
	('LIT', '2020.10.11', 14, 'Ingrida Šimonytė'), ('BOL', '2020.10.18', 5, 'Luis Arce'), ('SEY', '2020.10.22', 1, 'Wavel Ramkalawan'),
	('PAU', '2020.11.3', 1, 'Surangel Whipps Jr.'), ('BLZ', '2020.11.11', 3, 'John Briceño'), ('NGR', '2020.12.27', 3, 'Mohamed Bazoum'),
	('LIC', '2021.2.7', 2, 'Daniel Risch'), ('ECU', '2021.2.7', 14, 'Guillermo Lasso'), ('ISR', '2021.3.23', 2, 'Naftali Bennett'),
	('SAM', '2021.4.9', 18, 'Fiamē Naomi Mataʻafa'), ('PRU', '2021.4.11', 4, 'Pedro Castillo'), ('MLV', '2021.7.11', 2, 'Natalia Gavrilița'),
	('STL', '2021.7.26', 3, 'Philip J. Pierre'), ('GER', '2021.9.26', 3, 'Olaf Scholz'), ('CHL', '2021.11.21', 18, 'Gabriel Boric'),
	('HON', '2021.11.28', 3, 'Xiomara Castro'), ('COS', '2022.2.6', 2, 'Rodrigo Chaves'), ('SOO', '2022.4.10', 5, 'Alain Gagloev'),
	('SLV', '2022.4.24', 2, 'Robert Golob'), ('PHI', '2022.5.9', 0, 'Bongbong Marcos'), ('AST', '2022.5.21', 3, 'Anthony Albanese'),
	('COL', '2022.5.29', 5, 'Gustavo Petro'), ('GRA', '2022.6.23', 2, 'Dickon Mitchell'), ('STK', '2022.8.5', 18, 'Terrance Drew'),
	('KEN', '2022.8.9', 20, 'William Ruto'), ('ITA', '2022.9.25', 20, 'Giorgia Meloni'), ('BRA', '2022.10.2', 5, 'Luiz Inácio Lula da Silva'),
	('MAY', '2022.11.19', 3, 'Anwar Ibrahim'), ('FIJ', '2022.12.14', 1, 'Sitiveni Rabuka'), ('NIG', '2023.2.25', 3, 'Bola Tinubu'),
	('GUA', '2023.6.25', 18, 'Bernardo Arévalo'), ('MLD', '2023.9.9', 1, 'Mohamed Muizzu'), ('NZL', '2023.10.14', 1, 'Christopher Luxon'),
	('ARG', '2023.10.22', 16, 'Javier Milei'), ('HOL', '2023.11.22', 20, 'Dick Schoof'), ('PAK', '2024.2.8', 6, 'Shehbaz Sharif'),
	('IND', '2024.2.14', 6, 'Prabowo Subianto'), ('SEN', '2024.3.24', 5, 'Bassirou Diomaye Faye'), ('PAN', '2024.5.5', 1, 'José Raúl Mulino'),
	('MEX', '2024.6.2', 5, 'Claudia Sheinbaum'), ('SRI', '2024.9.21', 4, 'Anura Kumara Dissanayake'), ('URG', '2024.10.27', 5, 'Yamandú Orsi'),
	('GER', '2025.2.23', 1, 'Friedrich Merz'), ('CAN', '2025.4.28', 2, 'Mark Carney'), ('TNZ', '2025.10.29', 18, 'Samia Suluhu Hassan'),
]

# Proximo lider que MD tiene que traer en un partido cuya lista, sin fechas, volveria a empezar en 2000. None = la lista solo tiene
# lideres de 2000 (muertos o retirados): se da por agotada y el juego genera uno.
NEXT = {
	'CZE': {1: 'Petr Fiala', 2: 'Markéta Pekarová Adamová', 3: 'Jan Hamáček', 4: 'Vojtěch Filip', 14: 'Pavel Bělobrádek', 16: 'Ivan Bartoš'},
	'FIN': {1: 'Sari Essayah', 2: 'Petteri Orpo', 7: 'Ano Turtiainen', 14: 'Juha Sipilä', 15: 'Anna-Maja Henriksson', 17: 'Ville Niinistö', 18: 'Li Andersson', 20: 'Jussi Halla-aho'},
	'ISR': {3: 'Avi Gabbay'}, 'KOR': {1: 'Yoon Suk-Yeol'}, 'AST': {3: 'Bill Shorten'}, 'AUS': {1: 'Reinhold Mitterlehner'},
	'MOR': {1: 'Aziz Akhannouch', 2: 'Nabil Benabdallah', 3: 'Driss Lachgar', 5: 'Nabila Mounib', 14: 'Nizar Baraka', 15: 'Abdellatif Ouahbi', 16: 'Mohammed Sajid'},
	'UKR': {0: 'Ihor Smeshko', 1: 'Petro Poroshenko', 2: 'Sviatoslav Vakarchuk', 6: 'Viktor Medvedchuk', 7: 'Anatoliy Shariy', 12: 'Refat Chubarov', 13: 'Oleh Liashko',
		14: 'Borys Filatov', 15: 'Ihor Palytsia', 18: 'Serhiy Kaplin', 20: 'Oleh Tyahnybok', 21: 'Andriy Biletskyi', 22: 'Ruslan Khomchak'},
	'VEN': {2: 'Juan Guaidó'}, 'LBA': {7: 'Saif al-Islam Gaddafi'}, 'TOG': {2: 'Edem Kodjo'}, 'POR': {1: 'Rui Rio'},
	'ADO': {2: None}, 'ARG': {1: None}, 'HUN': {20: None}, 'IRQ': {11: None}, 'KEN': {3: None}, 'KYR': {7: None}, 'PRU': {3: None, 18: None, 14: None},
	'SIE': {1: None}, 'NAM': {1: None}, 'MLV': {3: None}, 'TRI': {2: None}, 'VAN': {2: None}, 'KIR': {2: None}, 'NAU': {2: None}, 'BAH': {6: None}, 'GRA': {4: None},
	'BLZ': {1: None}, 'ROM': {1: None, 3: 'Marcel Ciolacu', 14: 'Eugen Tomac', 20: None}, 'SLO': {14: None}, 'BUL': {18: None},
}

# Enfoques ya hechos, sin el prefijo del arbol. El generador exige que existan, que tengan sus requisitos, que no se excluyan y que su
# recompensa no toque lideres, guerras, eventos, territorio ni dinero. AST, FIN, KAZ, KYR, UZB, DPR y LPR no tienen ninguno que lo cumpla.
FOCUS = {
	'ABK': 'Corruption_economic army internal_state associated_state jd_abk_russia',
	'AFG': 'civil_war civil_war_recovery islamic_democracy the_islamic_republic un_troops infrastructure_equal_war',
	'ALG': 'edu_and_social_policy al_quwwat_al_musallaha_al_jazaeriya expand_primary_education basic_healthcare_access al_jaysh_al_watani_al_shaabi al_quwwat_al_jawwiya_al_jazaeriya',
	'ARM': 'economy_lavash army defence in_between_empires economy_tourism economy_wto relations_with_russia vazgen_academy police inner_troops',
	'AZE': 'aze_anew_aliev',
	'BHR': 'foreign_affairs socio_economic_affairs political_affairs military_affairs diversify_the_economy equipment_modernizations',
	'KUW': 'foreign_affairs socio_economic_affairs political_affairs military_affairs equipment_modernizations foreign_procurement',
	'OMA': 'foreign_affairs socio_economic_affairs political_affairs military_affairs absolute_monarchy diversify_the_economy',
	'QAT': 'foreign_affairs socio_economic_affairs political_affairs military_affairs absolute_monarchy diversify_the_economy support_the_aviation_sector equipment_modernizations foreign_procurement',
	'UAE': 'foreign_affairs socio_economic_affairs political_affairs military_affairs absolute_monarchy diversify_the_economy support_the_aviation_sector equipment_modernizations foreign_procurement',
	'BLR': 'Increase_funding_Police riot_finance MVD assembly_shop_of_europe USSR_Legacy china_friendship Chinese_Modernization_Railway Bel_G2',
	'BOL': 'new_millenium economic_reforms foreign_policy fuerzas_armadas_de_bolivia ejercito_de_bolivia light_of_the_wiphala bolivias_first_indigenous_president indigenismo eastern_relations trip_to_beijing',
	'BOS': 'politicized_army land_doctrine rifle_advancements',
	'BOT': 'political_effort meet_with_chiefs found_NBB military_reevaluation invest_in_debswana introduce_school_fees support_ditec found_BIUST',
	'BRA': '2002_elections lula social_programs_agenda_lula lula_foreign_policy nosso_exercito nossa_economia global_diplomacy marinha_do_brasil brazilian_space_program non_aligned',
	'BRM': 'address_the_democracy_question pave_the_way_for_civilian_rule focus_on_the_tatmadaw outward_orientation revisit_the_rohingya_issue the_path_of_intolerance',
	'BUL': 'inter_defence generic_army_effort global_diplomacy align_to_nato special_police_troops dans',
	'CAN': 'Focus_On_Political_Spectrum Canadian_Armed_Forces rcaf navy the_infantry international_wargames',
	'CHI': 'Form_the_SCO northeast_revitalization_plan central_china_development western_energy_strategy west_east_gas_pipeline Chinese_Diplomacy Soft_Power_Projection The_South_China_Sea SAR_one_china_framework HKG_greater_bay_area ETK_corridor_investment open_the_august_1st_building project_921 yangtze_logistics_corridor',
	'COM': 'kickstart_economy army the_tourism_industry agricultural_developments',
	'CUB': 'economic army_reorganisation allow_foreign_inv tourism_projects2 hotels legalize_dollar new_model_economy oil cooperation_with_ven',
	'CZE': '2002_political_rotation 2006_elections_result 2010_elections_result 2013_elections_result 2017_elections_result motorization_industry army_of_the_new_century foreign_training 2000_airforce_army_procurement',
	'DEN': 'a_modern_military the_governance_of_denmark international_diplomacy the_status_of_the_amts army royal_navy air_force private_industry energy_initiatives vestas',
	'EGY': 'egyptian_economy buy_arms lessons army telecom_egypt gas_exports tourism_sector find_oil exp_fleet air',
	'ENG': 'strategic_defence_review royal_army royal_navy royal_airforce_modernisation defence_industrial_policy the_queens_family national_productivity_commission research_excellence_awards infrastructure_for_productivty',
	'EST': 'armed_forces professional_army air_defence joint_drills subsidize_defence',
	'ETH': 'the_future_of_ethiopia international_diplomacy invite_foreign_investors defense_of_ethiopia expand_the_endf african_economic_relationships secure_the_eritrean_border invite_lifan_industry',
	'FIJ': 'the_1999_general_election the_2000_debacle post_coup_cleanup assessing_the_national_situation rebuild_suva_initiative',
	'FRA': 'economic_policy francosphere french_armed_forces the_french_army french_navy the_french_air_force tourism_industry energy_sector luxury_goods intervention_in_africa total_sa',
	'SYR': 'death_of_hafez_al_assad economic_improvements technological_investments legalise_private_banking',
	'GEO': 'geopolice bring_back_order internal_affairs',
	'GER': 'the_constitution_of_germany german_politics CDU_rises Reform_bundeswehr deutschland_industrie agenda_2010 unemployment_crisis alt_energy Restructure_Infrastructure relax_conscription',
	'GRE': 'turn_century foreign_relations unemployed targeted_pension_reforms regional_diplomacy',
	'GRN': 'Thawing_The_Economy The_Great_Ice_Island Battle_For_Independence The_People Greenlandic_Economy Infrastructure_Projects',
	'HEZ': 'Party_of_God Armed_forces International_Hezbollah Religion_in_Focus Al-Manar The_Council_of_12 Hezbollah_in_the_Middle_east The_Army_We_Know Taabia',
	'HKG': 'tourism_board_revival disney_hong_kong loyal_puppet film_industry_renaissance cantopop_revival west_kowloon_cultural_district',
	'HOL': 'dutch_legends commissariaat_militaire_productie dutch_economic_landscape trade_infrastructure rijkswaterstaat maasvlakte2 dutch_water_sector commando_landstrijdkrachten koninklijke_luchtmacht defensie_helikopter_commando',
	'IND': 'help_aceh political_agenda our_policies send_aid_package party_of_struggle',
	'IRQ': 'the_constitution iraqi_armed_forces iraqi_ground_forces iraqi_airforce the_national_recovery industrial_recovery coastal_defense_force umm_qasr_naval_base reopening_trade_relations',
	'ISR': 'speak_to_government speak_to_cabinet speak_to_staff camp_david_2000 economy_branch_focus discover_gas tamar leviathan focus_air focus_ground_forces focus_navy infrastructure_focus',
	'ITA': 'economic_policies industrial_focus social_policies diplomatic_focus european_relations environmental_policies encourage_renewables ban_nuclear_power citizenship_income modify_article_18 divided_nation',
	'JAP': 'diplomacy economic_sectors defensive_foundations jgsdf maritime_self_defence_force galapagos_syndrome_focus cool_japan_doctrine visit_japan_campaign friendship_asean basic_reconstruction_policy tohoku_infrastructure enhancement_exercises',
	'KOR': 'economics_improvement state_of_the_republic the_rok_armed_forces middle_power_diplomacy samsung hyundai lg posco modernize_the_army korea_aerospace_industries samsung_galaxy_phones the_korean_left',
	'KOS': 'the_dawn_of_the_new_scentenary maintain_un security_troubles pdk kosovan_independence un_government_assistance',
	'LBA': 'end_of_gaddafi libyan_military economy_of_libya',
	'LIC': 'politics prince_regnant the_civilian_sector industry roads health_care',
	'MNT': 'foreign_affairs Economy_baby aremd_forces eyes_on_west join_wto restore_port support_tourism',
	'NIG': 'federal_government_of_nigeria nigerian_industry nigerian_armed_forces nigerian_coastal_forces bankers_of_africa the_army lagos_financial_centre religious_divide nigerian_sects air_components',
	'NKO': 'national_defence_force people_army people_air_force struggle_for_power kim_jong_il_death solve_the_arduous_march promote_songun the_38th_parallel accelerate_testing end_six_party_negotiations',
	'NKR': 'economy_start safe_start safe_army economy_police economy_corruption safe_mvd safe_special_forces economy_selhoz',
	'NRY': 'the_norwegian_economy norwegian_armed_forces norwegian_land_forces norwegian_navy_forces norwegian_air_forces north_sea_oil statoil cyber_defense_force renewable_investments',
	'PER': 'state_of_the_revolution veins_of_the_revolution way_of_the_imam ministry_of_war_and_armed_forces_logistics whispers_of_power mastering_the_atom vezarate_niru bushehr_nuclear_power_plant future_of_the_artesh artesh_ground_forces',
	'PMR': 'economy mvd vs_pmr denomination sheriff_starting sheriff_phones ground',
	'POL': 'economy_initial_idea sily_zbrojne_rzeczypospolitej_polskiej foreign_friends pravda_i_spravedlivost infrastructure_policy polish_german_highway',
	'RAJ': 'indian_minist_of_foreign_affairs ident_of_india hindu_nationalism_sabh forces_of_india indian_air_force looking_west eastern_affiars stratpar_russi stratpar_soaf stratpar_braz BRICS_integer act_east_policy indian_navy_ind indian_special_forces',
	'ROM': 'political_scene economy armed_forces political_parties national_liberal_party foundation_of_the_romanian_it_sector army air_force navy natural_resources issue_of_corruption',
	'SAU': 'the_house_that_rules_the_kingdom the_house_of_al_saud the_gulf_cooperation_council saudi_foreign_policy saudi_internal_affairs saudi_economic_focus_tree saudi_aramco tadawul_the_saudi_stock_exchange sabic_industrialization msci_emerging_markets_inclusion',
	'SER': 'free_elections_again serbian_armed_forces army genshtab market_oriented_reforms mvd police jandarmi',
	'SIA': 'ministry_of_defence armed_forces_modernization sufficiency_and_the_crown asean_centrality industrial_estates ptt_energy_champion cp_agribusiness_giant asean_customs_window',
	'SIN': 'the_republic singapore_armed_forces total_defence world_diplomacy_effort singapore_south_east_asia economic_planning st_kinetics_investments expand_trade_with_india reform_singapore_urban_redevelopment_authority',
	'SMA': 'economy policy_development army_san_marino foreign_investment democracy tourism_support',
	'SOO': 'foreign_relations subsidise_the_Farmers Boost_the_local_flour_production',
	'SOV': 'economic_russian safe_russia inner_army groznyy_offensive finish_1998_reforms outer found_rosatom economic_reform_gazprom economic_rjd economic_rjd_sochi economic_glonass economic_aeroflot economic_rao_ues russian_resistance_economy expansion_of_importozamesheniye',
	'SPR': 'the_political_sphere faith_in_the_constitution economia_espanola industria_espanola ejercito_de_tierra ejercito_del_aire armada_espanola begin_army_reforms expand_the_high_speed_rail_network energia_espanola sector_servicios_espanol',
	'SWE': 'the_New_army internal_politics old_traditions socialdemokraterna Navy_reforms Airforce_structure Armestaben',
	'SWI': 'suisse_politique politica_estera_svizzera research_and_development the_cern_project airforce_modernization mil_industry_expansion digitalisation general_staff',
	'TAJ': 'the_peoples_party minbari_khalq',
	'TUR': 'our_society turkish_relations western_alignment turkish_intervention intervene_syrian_civilwar tubitak turkish_agriculture turkish_mining disaster_relief mit',
	'UKR': 'kuchma_second_terms security_start ukraine_elections legacy_of_the_ukr_ind naftogaz sbu_start air_improvements border_guard hur invest_in_ministry_of_infrastructure',
	'USA': 'focus_2004_republicans focus_2008_democrats focus_2012_democrats focus_2016_republican_victory focus_the_afghanistan_question focus_iraq_leadership_problems focus_the_arab_spring focus_foreign_policy_plan continue_space_efforts new_millennia_new_media focus_the_2000_joint_exercises',
	'VEN': 'national_army venezuelan_industry reap_the_fruits military_reforms the_airforce venezuela_national_militia economic_reforms the_oil_issue combat_aircraft',
	# Arboles propios del mod
	'ARG': 'P1 P2 P3 E1 E2 E3 E4 E5 F1 F2 F12 N1 N14 S1 I1',
	'MEX': 'P1 E1 E6 E3 S1 S12 S13 N1 N2 U1 U28 M1 O1 O2',
	'MON': 'E1 E3 E4 I1 I3 K1 K3 N1 N2 X1 X4 X33 M1 M2 M4',
	'PAK': 'P1 P2 P4 P5 P6 D1 D2 C1 C30 N1 N3 M1 M20 B1 E1',
	'PHI': 'P1 P2A E1 E4 E12 C1 C2 D1 D3 S0 S1 A1 X1',
	'SAF': 'P1 P2 E1 E3 I1 I2 I4 I6 M1 M2 M3 R1 R3 S1 X1 X4 X8',
	'TAI': 'P0 P100A E1 E2 C1 C2 R1 D0 D1 S1 S2 M1 M2 I1 X1',
	'VIE': 'E1 E2 E3 D1 D2 D3 D13 D30 I1 I2 I7 A1 A2 M1 M2',
}
# Unicos cuya recompensa si manda sucesos: fundan la OCS y los BRICS. Si quedaran sin hacer, la IA los fundaria otra vez en 2020.
# Lo peor que puede pasar es que el aviso de la fundacion aparezca al empezar.
FOCUS_EVENTS_OK = 'CHI_Form_the_SCO RAJ_BRICS_integer'
# Arbol generico: por tipo de pais. Medidas corrientes de cualquier gobierno entre 2000 y 2020.
GENERIC = {
	'rich5': 'political_reform cabinet_reform international_diplomacy build_primary_schools assure_access_to_education strengthen_government build_roads build_railways build_highways light_industry_investments our_place diplomatic_positions network_infrastructure trade_with_the_neighbors',
	'rich3': 'political_reform international_diplomacy build_primary_schools cabinet_reform our_place diplomatic_positions build_roads network_infrastructure assure_access_to_education trade_with_the_neighbors',
	'poor5': 'build_roads build_primary_schools light_industry_investments international_diplomacy army_reform political_reform strengthen_government our_place diplomatic_positions build_railways trade_with_the_neighbors military_exercises network_infrastructure',
	'poor3': 'build_roads build_primary_schools international_diplomacy political_reform our_place trade_with_the_neighbors',
	'gulf3': 'political_reform international_diplomacy army_reform cabinet_reform strengthen_government build_roads our_place network_infrastructure light_industry_investments',
	'war3': 'military_emergency army_reform build_roads political_reform international_diplomacy strengthen_government our_place',
}
GENERIC_OF = {
	'rich5': 'AUS BEL CHL CRO HUN IRE NZL POR SLO SLV',
	'rich3': 'ADO BAH BAR CYP FAO HLS ICE LAT LIT LUX MAC MLT MNC URG',
	'poor5': 'BAN CAM CDI COL ECU GAH JOR KEN MAY MOR NIC PRU SEN SRI TNZ TUN ZAM ZIM AGL UGA PAN',
	'war3': 'YEM SOM SSU SUD MAL DRC CAR CHA',
	'gulf3': 'BRU TRK EGU GAB',
	'poor3': '''ALB ANT BEN BFA BHU BLZ BUR CBD CNG COS DJI DMI DOM ELS ERI FYR GAM GRA GUA GUB GUI GUY HAI HON JAM KIR LAO LEB LES LIB MAD MAR MAU
		MIC MLD MLV MLW MOZ MRT NAM NAU NCY NEP NGR PAP PAR PAU RWA SAM SAO SEY SIE SML SOL STK STL STV SUR SWA TIM TOG TON TRI TUL VAN VER''',
}
NO_FOCUS = 'AST FIN KAZ KYR UZB DPR LPR FSA NUS TAL AIA HOR HOU HAM PAL KAC KAR SHN WAA SHA PUN ROJ KUR'

# Espiritus de 2000 que en 2020 son falsos y que ningun otro sistema de MD usa como condicion de arranque.
# (viejo, nuevo): si hay reemplazo de MD se cambia uno por otro.
# Espiritus con plazo que si corresponde dejar aunque los de un enfoque ya hecho (hoy ninguno: todos son de otra epoca).
TIMED_KEEP = ''

SPIRITS = {
	'JAP': [('idea_JAP_emperor_akihito', 'idea_JAP_emperor_naruhito')], 'PER': [('PER_khatami_idea', 'PER_rouhani_idea')],
	'SAU': [('SAU_ailing_king', None), ('SAU_succession_instability', None)], 'GRE': [('GRE_the_drachma_idea', None)],
	'IND': [('IND_aceh_in_turmoil', None), ('IND_rupiah_crisis', None), ('IND_asian_crisis', None)],
	'IRQ': [('IRQ_bastion_of_baathism', None), ('IRQ_international_sanctions', None), ('IRQ_recovering_from_the_gulf_war', None), ('IRQ_MEK_bases', None)],
	'LBA': [('LBA_general_peoples_congress', None), ('LBA_revolutionary_guard_corps', None)],
	'HOL': [('HOL_beatrix', 'HOL_willem_alexander')], 'TRK': [('TRK_ruhnama', None)], 'SER': [('SER_International_Isolation', None), ('SER_special_unit_idea', None)],
	'SIE': [('kamajors', None)], 'BOL': [('BOL_cochabamba_crisis', None)], 'NIG': [('NIG_bakassi_occupation_idea', None)],
	'GER': [('GER_idea_unemployment_crisis', None), ('GER_neuer_markt_idea', None), ('GER_idea_Sickman', None), ('GER_idea_war_reparations', None)],
	'AFG': [('AFG_idea_factional_infighting', None), ('AFG_headquarters_taloqan', None), ('AFG_iranian_airbridge', None)],
	'SIA': [('SIA_ninth_reign_barami', 'SIA_tenth_reign_barami'), ('SIA_thaksin_ascendant', None)], 'TUR': [('TUR_rise_of_fp', None), ('TUR_party_rumours', None)],
	'CZE': [('CZE_ctyrkoalice_idea', None)], 'COM': [('COM_anjouan_idea', None)], 'KUW': [('legacy_of_the_gulf_war', None)],
	'NEP': [('NEP_National_Unity_Campaign', None)], 'SOV': [('SOV_yukos_idea', None)], 'ALG': [('ALG_black_decade', None), ('ALG_corruption_network', None)],
}

# Elecciones con sistema propio de MD, que se deja como esta: AST, BOT, PER, ROM y SIN (la IA vota ahi sin nuestra ayuda).
# Marcas y variables que hay que dar por cumplidas para que MD no vuelva a contar algo viejo (sucesion saudi: se revisa cada mes por fecha).
STATE = {
	'SAU': ['set_country_flag = SAU_succession_jitters_done', 'set_country_flag = SAU_fahd_dead', 'set_country_flag = SAU_abdullah_dead', 'set_country_flag = SAU_black_february',
		'set_country_flag = SAU_oil_crash_2008', 'set_country_flag = SAU_officers_stood_down', 'set_country_flag = SAU_crown_prince_named', 'set_variable = { SAU_current_king = 2 }',
		'set_variable = { SAU_crown_prince = 5 }', 'set_variable = { SAU_salman_health = 61 }', 'SAU_salman_health_set_tier = yes'],
	# MD carga el arbol de Howard (1996-2007); el ultimo que trae es el de Turnbull (2015-2018), con las ramas comunes de economia y defensa.
	'AST': ['load_focus_tree = turnbullgov_focus'],
	'SIA': ['set_variable = { SIA_last_ruling_party = 22 }', 'clr_country_flag = generic_election_killswitch'],
	# MD apaga aca la eleccion generica a la espera de un suceso propio de los primeros anios 2000: sin esto no volverian a votar nunca.
	'BRA': ['clr_country_flag = generic_election_killswitch'], 'HAI': ['clr_country_flag = generic_election_killswitch'], 'SAO': ['clr_country_flag = generic_election_killswitch'],
	'SOM': ['clr_country_flag = generic_election_killswitch'], 'SPR': ['clr_country_flag = generic_election_killswitch', 'clr_country_flag = SPR_initial_election_flag'],
}

# Leyes propias: nivel de la ley de medios en 2020 (1 prensa libre, 5 control total; Freedom House y Reporteros sin Fronteras de 2020).
MEDIA = {
	1: 'NRY FIN DEN SWE HOL SWI NZL POR BEL IRE ICE EST GER JAM COS URG LUX AUS CAN LIC LIT',
	2: 'USA ENG FRA SPR ITA JAP KOR AST TAI CZE SLO SLV LAT ROM CHL ARG SAF GAH NAM BOT VER TUN GEO ARM CYP MLT GRE CRO MON TRI SUR BAR BAH SEN BFA PAN DOM GUY TIM ECU PRU FYR POL ISR BLZ',
	3: 'HUN BUL SER MNT ALB KOS BOS MLV UKR BRA COL MEX BOL PAR GUA ELS HON PHI IND MAY NIG KEN TNZ UGA ZAM ZIM MOZ SRI NEP LEB KUW MOR LBA MAL CDI LIB SIE HKG KYR RAJ BRM IRQ AFG ETH SUD KUR DRC GAB CNG ANG',
	4: 'SOV TUR BLR AZE KAZ UZB TAJ VEN NIC PAK BAN SIA SIN JOR ALG OMA QAT UAE BHR EGY RWA BUR DJI SOM CAM CBD PAL HAM YEM CHA MAU GUI TOG',
	5: 'CHI NKO ERI TRK VIE LAO CUB SYR SAU PER EGU HOU TAL NUS AIA HEZ DPR LPR',
}
MEDIA[3] = MEDIA[3].replace(' ANG', ' AGL')
# Leyes civiles que cambiaron de regimen desde 2000: reunion, sociedad civil, sindicatos, vigilancia (1 libre, 4 prohibida o total). 0 = como en 2000.
CIVIL = {
	'HKG': (3, 2, 2, 3), 'MAC': (3, 2, 2, 3), 'SOV': (3, 3, 2, 3), 'TUR': (3, 3, 2, 3), 'VEN': (3, 3, 3, 3), 'NIC': (4, 3, 3, 3), 'EGY': (4, 3, 3, 3), 'BLR': (3, 3, 3, 3),
	'TUN': (1, 1, 1, 2), 'IRQ': (2, 2, 2, 2), 'LBA': (3, 3, 3, 2), 'BRM': (2, 2, 2, 3), 'NEP': (1, 1, 1, 2), 'HUN': (2, 3, 2, 2), 'GEO': (1, 1, 1, 2), 'ARM': (1, 1, 1, 2),
	'SUD': (3, 3, 3, 3), 'AFG': (2, 2, 2, 2), 'SIA': (3, 2, 2, 3), 'CBD': (3, 3, 3, 3), 'BUR': (3, 3, 3, 3), 'ETH': (2, 2, 2, 2), 'CHI': (4, 3, 3, 4), 'PER': (3, 3, 3, 3),
	'MEX': (1, 1, 1, 2), 'GAM': (1, 1, 1, 2), 'IND': (2, 2, 2, 2), 'KYR': (2, 2, 2, 2),
}

# Recursos iniciales por categoria: poder politico, experiencia de tierra, mar y aire, poder de mando. "+" multiplica la experiencia.
RESOURCES = {'S': (287, 173, 146, 168, 143), 'P': (213, 118, 87, 109, 97), 'R': (156, 71, 43, 57, 63), 'M': (103, 33, 17, 21, 37), 'X': (61, 27, 7, 6, 23)}
COMBAT = 1.63
COMMAND_CAP = {'JAP': 41}   # el articulo 9 le deja un tope muy bajo

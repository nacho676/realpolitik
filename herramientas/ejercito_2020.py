# Ejercito de tierra del inicio del 17 de agosto de 2020.
#   history/units/MDR20A_<TAG>_nsb.txt y _nonnsb.txt   plantillas, divisiones, deposito y lineas de produccion terrestres
#   common/scripted_effects/mdr_2020_army.txt          control de diagnostico (MDR 2020 EJE OK / FALLA / FIN)
#   HISTORY = {TAG: [lineas]}                          lo que va en el bloque 2020.8.17 de history/countries (lo conecta make_scenario_2020.py)
# Se detiene sin escribir nada si una provincia, plantilla, batallon, equipo, personaje o etiqueta no existe, o si una provincia no es del pais.
#   python herramientas/ejercito_2020.py            genera
#   python herramientas/ejercito_2020.py informe    ademas imprime efectivos, equipo y avisos de cada pais
# Correrlo despues de actualizar MD, de make_2020_tech.py (usa sus tecnologias) y de cambiar un estado en make_scenario_2020.py.
# Las notas para conectarlo estan en herramientas/notas_2020_ejercito.md.
import glob, json, os, re, shutil, sys
from collections import Counter, OrderedDict, defaultdict

MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(os.path.dirname(MOD), 'Millennium-Dawn-2.0.3')

# =====================================================================================================================================
# TABLAS
# =====================================================================================================================================

# ---- Modelos de 2020 que Millennium Dawn no trae. Se clona uno suyo y cada pieza sube a la mas moderna de su misma familia que la
# tecnologia de 2020 del fabricante permite (solo con No Step Back). pais: nombre < [PAIS:]modelo de MD [> tipo de casco]
DESIGNS = '''
USA: M1A1SA < M1A1AIM
USA: M1A2 SEPv3 < M1A2 SEP
USA: M2A3 Bradley BUSK III < M2A3 Bradley
USA: M1126 Stryker < CAN:Bison APC
USA: M1126 Stryker DVH < CAN:Bison APC
USA: M109A7 Paladin < M109A6 Paladin
USA: M270A1 < M270
USA: M142 HIMARS < M270
USA: AH-64E Guardian < AH-64D Apache Longbow > heavy_tank_chassis_3
USA: AH-1Z Viper < AH-1W SuperCobra > heavy_tank_chassis_2
SOV: T-72B3 < T-72B
SOV: T-72B3M < T-72B obr.1989
SOV: T-80BVM < T-80BV
SOV: T-90M Proryv < T-90A
SOV: BMP-2M Berezhok < BMP-2
SOV: BMD-4M < BMD-3
SOV: BTR-82A < BTR-80A
SOV: 2S19M2 Msta-SM2 < 2S19 Msta-S
SOV: 9K51M Tornado-G < BM-21 Grad
SOV: Pantsir-S1 < 2K22M Tunguska-M
SOV: 9K317M Buk-M3 < 9K37M Buk-M1-2
SOV: 9K332 Tor-M2 < 9K331 Tor-M1
SOV: Ka-52 Alligator < Ka-50N > heavy_tank_chassis_2
CHI: ZTZ-96A < ZTZ-96
CHI: ZTZ-99A < ZTZ-99
CHI: ZTQ-15 < Type-62G > medium_tank_destroyer_chassis_2
CHI: ZBD-04A < ZBD-04
CHI: ZBD-05 < ZBD-03
CHI: ZBL-08 < ZSL92 > medium_tank_flame_chassis_2
CHI: ZSL-10 < ZSL92A > medium_tank_amphibious_chassis_2
CHI: PLZ-05 < PZL-45 > medium_tank_artillery_chassis_2
CHI: PLZ-07 < PZL-89
CHI: PHL-03 < PHZ-89
CHI: PGZ-07 < PGZ-95
CHI: HQ-17 < HQ-7A
CHI: Z-10 < Z-9W > heavy_tank_chassis_2
CHI: Z-19 < Z-9W > heavy_tank_chassis_2
GER: Leopard 2A7 < Leopard 2A6
GER: SPz Puma < Marder 1A3 > medium_tank_flame_chassis_2
GER: GTK Boxer < TPz-1 Fuchs A4 ESB > medium_tank_amphibious_chassis_2
GER: Tiger UHT < USA:AH-64A Apache
FRA: VBCI < AMX-10P > medium_tank_flame_chassis_2
FRA: VBMR Griffon < VAB > medium_tank_amphibious_chassis_2
FRA: Tigre HAD < USA:AH-64A Apache
ENG: Mastiff < Saxon
ENG: Wildcat AH.1 < Lynx AH.9
ITA: Freccia < Dardo
POL: Leopard 2PL < GER:Leopard 2A4
POL: KTO Rosomak < GER:Marder 1A3
POL: AHS Krab < KOR:K9 Thunder
POL: WR-40 Langusta < SOV:BM-21 Grad
UKR: T-64BV obr.2017 < T-64BV
UKR: BM Bulat < T-64U
UKR: BTR-4E Bucephalus < BTR-94
JAP: Type 10 < Type 90 > medium_tank_chassis_2
JAP: Type 16 MCV < Type 87 > medium_tank_destroyer_chassis_2
KOR: K2 Black Panther < K1A1
KOR: K21 < JAP:Type 89 > medium_tank_flame_chassis_2
KOR: K9A1 Thunder < K9 Thunder
KOR: K239 Chunmoo < K-136
TUR: M60TM < USA:M60A3
TUR: T-155 Firtina < KOR:K9 Thunder
TUR: BMC Kirpi < ACV-15 AAPC
TUR: T129 ATAK < ITA:A-129 Mangusta
TUR: T-122 Sakarya < SOV:BM-21 Grad
RAJ: T-90S Bhishma < SOV:T-90A
RAJ: K9 Vajra-T < KOR:K9 Thunder
PAK: Al-Khalid I < Al-Khalid
PER: Karrar < Zulfiqar-1
ISR: Merkava Mk.4M < Merkava Mk.3D
ISR: Namer < Achzarit
SAU: M1A2S < USA:M1A2 SEP
NKO: KN-09 < CHI:PHZ-89
BRA: VBTP-MR Guarani < EE-11 Urutu
TAI: CM-32 Yunpao < CM-21
'''

# ---- Plantillas nuevas: pais: nombre | columnas de batallones | apoyo de regimiento por columna | apoyo de division
SUP = 'combat_service_support_company, communications_company, military_police_attachment'
TPL = {
	'Aviation Brigade 2020': ('attack_helo_bat*2 / L_Air_assault_Bat*3', '', 'helicopter_combat_service_support'),
	'Field Artillery Brigade 2020': ('SP_R_arty_Bat*3 / Arty_Bat*2', '', SUP),
	'Heavy Combined Arms Brigade': ('armor_Bat*4 / Arm_Inf_Bat*3 / Arm_Inf_Bat*3 / SP_Arty_Bat*2', 'armor_Recce_Comp / SP_AA_Battery / Combat_engineer_company', 'H_Engi_Comp, ' + SUP),
	'Medium Combined Arms Brigade': ('Arm_Inf_Bat*3 / Mech_Inf_Bat*4 / Mech_Inf_Bat*4 / SP_Arty_Bat', 'armor_Recce_Comp / SP_AA_Battery / Combat_engineer_company', 'L_Engi_Comp, ' + SUP),
	'Light Combined Arms Brigade': ('Mot_Inf_Bat*4 / Mot_Inf_Bat*4 / Mech_Inf_Bat*3 / Arty_Bat*2', 'Mot_Recce_Comp / SP_AA_Battery / Combat_engineer_company', 'L_Engi_Comp, ' + SUP),
	'Amphibious Combined Arms Brigade': ('L_arm_Bat*2 / Arm_Marine_Bat*3 / Arm_Marine_Bat*3 / SP_Arty_Bat', 'armor_Recce_Comp / SP_AA_Battery / Combat_engineer_company', 'L_Engi_Comp, ' + SUP),
	'Marine Combined Arms Brigade': ('L_Marine_Bat*3 / Mech_Marine_Bat*3 / Arm_Marine_Bat*2 / SP_Arty_Bat', 'L_Recce_Comp / SP_AA_Battery / Combat_engineer_company', 'L_Engi_Comp, ' + SUP),
	'Airborne Combined Arms Brigade': ('L_Air_Inf_Bat*4 / Mot_Air_Inf_Bat*3 / Arm_Air_Inf_Bat*2 / Arty_Bat', 'L_Recce_Comp', 'L_Engi_Comp, combat_service_support_company'),
	'Group Army Artillery Brigade': ('SP_Arty_Bat*3 / SP_R_arty_Bat*2 / Arty_Bat*2', '', SUP),
	'Group Army Air Defence Brigade': ('SP_AA_Bat*3 / Mot_Inf_Bat', '', SUP),
	'Army Aviation Brigade': ('attack_helo_bat*3 / L_Air_assault_Bat*2', '', 'helicopter_combat_service_support'),
	'Air Assault Brigade 2020': ('L_Air_assault_Bat*3 / L_Air_assault_Bat*3 / attack_helo_bat', '', 'helicopter_combat_service_support, combat_service_support_company'),
	'Panzerbrigade 2020': ('armor_Bat*2 / Arm_Inf_Bat*2 / SP_Arty_Bat', 'armor_Recce_Comp', 'H_Engi_Comp, combat_service_support_company, communications_company'),
	'Panzergrenadierbrigade 2020': ('armor_Bat / Arm_Inf_Bat*3 / SP_Arty_Bat', 'armor_Recce_Comp', 'H_Engi_Comp, combat_service_support_company, communications_company'),
	'Brigade interarmes blindee': ('armor_Bat*2 / Arm_Inf_Bat*4 / Mech_Inf_Bat*4 / SP_Arty_Bat', 'Mech_Recce_Comp / Mot_AT_company', 'H_Engi_Comp, ' + SUP),
	'Brigade interarmes legere': ('Mech_Inf_Bat*4 / Mech_Inf_Bat*4 / Mot_Inf_Bat*3 / L_arm_Bat*2 / SP_Arty_Bat', 'Mech_Recce_Comp / Mot_AT_company', 'L_Engi_Comp, ' + SUP),
	'Armoured Infantry Brigade 2020': ('armor_Bat*2 / Arm_Inf_Bat*3 / Mot_Inf_Bat*2 / SP_Arty_Bat', 'armor_Recce_Comp / SP_R_arty_battery', 'H_Engi_Comp, ' + SUP),
	'Infantry Battlegroup': ('Mech_Inf_Bat*2 / armor_Bat', 'armor_Recce_Comp', 'combat_service_support_company'),
	'Japanese Division 2020': ('Mot_Inf_Bat*5 / Mot_Inf_Bat*5 / Mech_Inf_Bat*3 / armor_Bat / Arty_Bat*3', 'Mot_Recce_Comp / SP_AA_Battery / SP_R_arty_battery / armor_Recce_Comp', 'L_Engi_Comp, ' + SUP + ', combat_maintenance_company'),
	'IRGC Provincial Brigade': ('Mot_Militia_Bat*3 / Mot_Inf_Bat / L_Inf_Bat / Arty_Bat', 'Militia_Recce_Comp', 'L_Engi_Comp'),
	'Rapid Deployment Regiment': ('Mech_Inf_Bat*3 / Mot_Inf_Bat*3 / SP_Arty_Bat', 'armor_Recce_Comp', 'L_Engi_Comp, communications_company'),
	'Combined Arms Brigade 2020': ('armor_Bat*2 / Mech_Inf_Bat*4 / SP_Arty_Bat', 'armor_Recce_Comp / SP_AA_Battery', 'H_Engi_Comp, combat_service_support_company'),
	'Desert Border Division': ('L_Inf_Bat*3 / Mot_Inf_Bat*2 / Arty_Bat', 'Mot_Recce_Comp', 'combat_service_support_company'),
	'Territorial Defence Brigade': ('L_Inf_Bat*4 / L_Inf_Bat*2', 'L_Recce_Comp', 'L_Engi_Comp'),
	'Motor Rifle Brigade (Militia)': ('Mot_Inf_Bat*3 / Mech_Inf_Bat*2 / armor_Bat / SP_Arty_Bat', 'Mech_Recce_Comp / SP_AA_Battery / Weapons_company', 'L_Engi_Comp, combat_service_support_company'),
	'Territorial Regiment (Militia)': ('L_Inf_Bat*4', 'Weapons_company', ''),
	'Tank Battalion (Militia)': ('armor_Bat*2 / Mot_Inf_Bat', 'Mech_Recce_Comp', ''),
	'Artillery Brigade (Militia)': ('SP_Arty_Bat*2 / SP_R_arty_Bat / Mot_Inf_Bat', '', 'combat_service_support_company'),
	'Spetsnaz Battalion (Militia)': ('Special_Forces*2', 'L_Recce_Comp', ''),
	'SDF Regiment': ('Militia_Bat*3 / Mot_Militia_Bat*3', 'Militia_Recce_Comp / Weapons_company', ''),
	'SDF Heavy Regiment': ('Mot_Inf_Bat*3 / Mech_Inf_Bat', 'Mot_AT_company / Heavy_mortar_company', 'L_Engi_Comp'),
	'SDF Commando (HAT)': ('Special_Forces*3', 'L_Recce_Comp', ''),
	'Iraqi Infantry Brigade': ('Mot_Inf_Bat*4', 'Mot_Recce_Comp', 'L_Engi_Comp'),
	'Iraqi Mechanized Brigade': ('Mech_Inf_Bat*3 / armor_Bat / Arty_Bat', 'Mech_Recce_Comp', 'L_Engi_Comp'),
	'Iraqi Armored Brigade': ('armor_Bat*3 / Mech_Inf_Bat', 'Mech_Recce_Comp', 'H_Engi_Comp, combat_service_support_company'),
	'Golden Division Brigade': ('Special_Forces*4 / Mot_Inf_Bat', 'L_Recce_Comp', 'combat_service_support_company'),
	'PMU Brigade': ('Mot_Militia_Bat*3 / Militia_Bat*3', 'Weapons_company', ''),
	'ANA Brigade': ('Mot_Inf_Bat*4', 'Weapons_company', 'L_Engi_Comp'),
	'ANA Commando Kandak': ('Special_Forces*2', 'L_Recce_Comp', ''),
	'Taliban Red Unit': ('Special_Forces*2', '', 'L_Ranger_Recce_Comp'),
	'Taliban Province Group': ('Mot_Militia_Bat*2 / Militia_Bat*2', 'Militia_Recce_Comp / Weapons_company', ''),
	'Brigade of Government of Accord': ('Mot_Inf_Bat*2 / Mot_Inf_Bat', 'Mot_Recce_Comp / Arty_Battery', ''),
	'City Militia Brigade': ('Mot_Militia_Bat*3', 'Weapons_company', ''),
	'Houthi Republican Guard Brigade': ('Mot_Inf_Bat*2 / SP_Arty_Bat', 'Mot_Recce_Comp / SP_AA_Battery', ''),
	'Giants Brigade': ('Mot_Militia_Bat*3 / L_Inf_Bat*2', 'Weapons_company', ''),
	'Border Brigade (Yemen)': ('L_Inf_Bat*4 / Mot_Inf_Bat*2', 'Mot_Recce_Comp / Arty_Battery', ''),
	'Peshmerga Brigade': ('L_Inf_Bat*3 / Mot_Inf_Bat*2', 'Arty_Battery / Weapons_company', ''),
	'Serbian Army Brigade': ('Arm_Inf_Bat*2 / Mot_Inf_Bat*3 / armor_Bat / SP_Arty_Bat / Arty_Bat', 'Mech_Recce_Comp / SP_AA_Battery', 'H_Engi_Comp, ' + SUP),
	'Azerbaijani Special Forces Brigade': ('Special_Forces*4', 'L_Recce_Comp', 'combat_service_support_company'),
	'Qassam Brigade': ('Militia_Bat*3 / L_Ranger_Bat', 'Weapons_company', ''),
	'Montenegrin Infantry Battalion': ('Mot_Inf_Bat*2 / L_Inf_Bat', 'L_Recce_Comp', 'L_Engi_Comp'),
	'Turkish Cypriot Security Regiment': ('Mot_Inf_Bat*3', 'Arty_Battery', ''),
	'Combined Arms Battalion (Taiwan)': ('armor_Bat*2 / Mech_Inf_Bat*3 / SP_Arty_Bat', 'armor_Recce_Comp / SP_AA_Battery', 'H_Engi_Comp'),
	'Marine Brigade (Taiwan)': ('L_Marine_Bat*3 / Mech_Marine_Bat*2 / armor_Bat / Arty_Bat', 'L_Recce_Comp', 'L_Engi_Comp'),
}

# ---- Orden de batalla de los paises hechos a mano, de la mejor unidad a la peor (asi se reparte el equipo).
# plantilla ; cantidad ; donde ; experiencia ; nombres
# donde: estados (187), provincias (p1234), f:PAIS = frontera con ese pais, x:PAIS[/estado] = en ese pais (con acceso), md = donde la tenia MD, cap;
#        con *n se repite. Las divisiones van rotando por la lista. nombres: 'patron {n}=1,3-5'; vacio = los de MD.
ORBAT = {
'USA': '''
Special Operations Battalion;3;790 811;.8;
Ranger Battalion;3;792 809;.7;
Special Operations Group;9;790 809 793 804 795 817 805 794 784;.7;
Armored Brigade;8;800*3 784 792 804 x:POL/474 x:KOR/604;.55;{n} Armored Brigade Combat Team=1/1 Cavalry,2/1 Cavalry,3/1 Cavalry,1/1 Infantry,2/3 Infantry,3/4 Infantry,2/1 Infantry,1/1 Armored (Korea rotation)
Armored Infantry Brigade;3;792 804 800;.55;{n} Armored Brigade Combat Team=1/3 Infantry,1/1 Armored,2/1 Armored
Stryker Brigade;5;809*2 800 814 804;.55;{n} Stryker Brigade Combat Team=1/2 Infantry,2/2 Infantry,3/1 Armored,1/25 Infantry,1/4 Infantry
Stryker Brigade;2;x:GER/964 800;.6;{n} Cavalry Regiment=2nd,3rd
Airborne Brigade;5;790*3 x:ITA/78 814;.65;{n} Airborne Brigade Combat Team=1/82,2/82,3/82,173rd,4/25
Air Assault Brigade;3;782;.6;{n} Brigade Combat Team=1/101,2/101,3/101
Infantry Brigade;6;769*2 797 817*2 804;.55;{n} Infantry Brigade Combat Team=1/10 Mountain,2/10 Mountain,3/10 Mountain,2/25,3/25,2/4
Marine Regiment;8;811*4 790*3 827;.6;{n} Marine Regiment=1st,5th,7th,11th,2nd,6th,8th,4th
Marine Expeditionary Unit;7;811*3 790*3 827;.65;{n} Marine Expeditionary Unit=11th,13th,15th,22nd,24th,26th,31st
Aviation Brigade 2020;12;800*2 790 792 782 784 804 809 814 817 x:GER/964 x:KOR/604;.55;{n} Combat Aviation Brigade=1st Cavalry,1st Armored,82nd,3rd,101st,1st Infantry,4th,16th,Alaska,25th,12th,2nd
Field Artillery Brigade 2020;5;799 790 809 800 x:KOR/604;.5;{n} Field Artillery Brigade=75th,18th,17th,41st,210th
Armored Brigade;5;796 795 790 793 808;.35;{n} Armored Brigade Combat Team (National Guard)=155th,1/34,30th,278th,116th
Stryker Brigade;2;771 809;.35;{n} Stryker Brigade Combat Team (National Guard)=56th,81st
Infantry Brigade;20;769 773 775 778 779 781 797 798 799 800 811 795 792 806 771 770 800 776 767 817;.3;{n} Infantry Brigade Combat Team (National Guard)=27th,116th,37th,33rd,32nd,2/34,256th,39th,45th,56th,79th,53rd,48th,158th,2/28,44th,72nd,76th,86th,29th
Marine Regiment;3;811 797 767;.35;{n} Marine Regiment (Reserve)=23rd,25th,14th
Aviation Brigade 2020;6;770 771 775 780 800 803;.35;{n} Combat Aviation Brigade (National Guard)=42nd,28th,38th,34th,36th,40th
''',
'CHI': '''
Special Operations Brigade;14;554 435 549 567 541 537 534 578 586 592 589 547 560 574;.45;
Heavy Combined Arms Brigade;27;554*2 555 552*2 1095 556 434*2 549*2 558 548 435*2 544*2 567*2 541*2 564 570 559*2 1072 560;.4;{n}th Heavy Combined Arms Brigade=2,8,34,35,46,48,58,62,68,69,81,82,112,115,119,127,151,160,179,188,189,190,191,193,195,200,202
Amphibious Combined Arms Brigade;6;537*3 534*2 538;.45;{n}th Amphibious Combined Arms Brigade=1,5,14,72,91,124
Marine Combined Arms Brigade;6;532 531 537 538 435 540;.45;{n}th Marine Brigade=1,2,3,4,5,6
Medium Combined Arms Brigade;18;555 552 554 549 435 567 544 541 538 564 562 574 578*2 586 583 588 592;.4;{n}th Medium Combined Arms Brigade=3,10,12,16,31,37,40,55,56,61,78,85,92,121,131,139,149,178
Light Combined Arms Brigade;27;555 554 567 562 572 582 574*2 578*2 586*2 583 585 588 589*4 591 592*7;.35;{n}th Light Combined Arms Brigade=7,11,17,42,52,53,54,76,80,84,86,90,118,122,123,132,145,154,161,163,182,196,203,204,211,235,236
Airborne Combined Arms Brigade;6;570*4 567*2;.5;{n}th Airborne Brigade=127,128,130,131,133,134
Air Assault Brigade 2020;3;541 534 592;.45;{n}st Air Assault Brigade=121,161,171
Army Aviation Brigade;11;554 555 435 549 567 541 537 534 578 586 592;.4;{n}th Army Aviation Brigade=71,72,73,74,75,76,77,78,79,80,81
Group Army Artillery Brigade;15;554 552 555 435 549 558 567 544 541 537 534 578 586 560 592;.35;{n}th Artillery Brigade=71,72,73,74,75,76,77,78,79,80,81,82,83,84,85
Group Army Air Defence Brigade;14;554 552 555 435 549 558 567 541 537 534 578 586 560 592;.35;{n}th Air Defence Brigade=71,72,73,74,75,76,77,78,79,80,81,82,83,84
Guard Regiment;4;547;.4;
Guard Mechanized Regiment;2;547;.4;
Border Defense Regiment;24;f:RAJ*8 f:NKO*5 f:BRM*3 f:VIE*3 f:KAZ*3 f:MON*2;.3;
Costal Defense Regiment;8;537*3 534*2 531 538 435;.25;
People's Armed Police Regiment;40;md;.25;
Reserve Infantry Regiment;14;md;.15;
''',
'SOV': '''
Special Purpose Detachment;14;1129 667 669 680 687 662 656 1189 1181 652 665 663 685 670;.6;
Guards Tank Regiment;6;1189*4 675*2;.5;
Guards Motor Rifle Regiment (BTR);8;1189 667 672*2 656 665 692 675;.5;
Guards Motor Rifle Regiment (BMP);8;1189 667 672 673 654 1174 1172 656;.5;
Tank Regiment;5;1172 667 1174 692 675;.45;
Guards Motor Rifle Brigade;9;644 1129 660 663 680 684 685 687 x:TAJ;.45;
Motor Rifle Brigade;13;665 667 670 671 643*2 663 686 1070 1069*2 692 1137;.4;
Light Motor Rifle Brigade;3;643 1137 1011;.45;
Motor Rifle Regiment (BTR);8;673 692 x:ARM x:SOO 1187 652 1070 1130;.45;
Motor Rifle Regiment (BMP);6;x:ABK 1168 642 1172 1189 675;.4;
Parachute Regiment;8;1129*2 1188*2 1186*2 667 1181;.6;
VDV Brigade;4;1131 665 686 1140;.55;
Naval Infantry Brigade;4;642 669 692 643;.55;
Naval Infantry Regiment;1;1137;.5;
Coastal Troops Brigade;3;669 642 643;.4;
Guards Artillery Regiment;5;1189 667 672 675 654;.4;
Artillery Regiment;5;673 692 1172 1189 656;.4;
Artillery Regiment (VDV);4;1129 1188 1186 667;.5;
Artillery Brigade;12;649 652 653 670 665 660 680 685 686 687 692 644;.35;
Artillery Brigade (Rocket);4;649 656 680 692;.35;
Machine-Gun Artillery Regiment;2;1168 691;.35;
Helicopters Regiment;9;667 670 669 1129 644 676 680 687 643;.5;
''',
'RAJ': '''
Para Commando Unit;2;md;.6;
Marine Commando Brigade;1;md;.6;
Parachute Brigade;1;440;.55;
Tibetian Spec. Frontier Force;1;1063;.5;
Armored Division;3;429 438 440;.45;
RAPID Division;4;984 429 985 432;.4;
Armored Brigade;8;429*3 984*2 431 987 993;.4;
Mechanized Brigade;4;429 984 993 432;.4;
Infantry Division;17;427*3 429*4 431 984*2 987 444 451 440 452 438 458;.35;
Mountain Division;14;993*2 427*4 428 982*2 475*2 473*2 1063;.4;
Mountain Brigade;2;993 455;.4;
Infantry Brigade;5;427*2 993 429 984;.35;
Amphibious Infantry Brigade;1;479;.4;
Air Assault Brigade;1;md;.45;
Marine Brigade;1;460;.4;
Assam Rifles;4;476 477 478 473;.4;
Rashtriya Rifles;5;427;.45;
''',
'PAK': '''
Armored Division;2;422 563;.45;
Mechanized Division;2;573 426;.4;
Armored Brigade;8;422*4 563 573 426*2;.4;
Mechanized Brigade;2;422 426;.4;
Infantry Division;20;420*4 421*2 422*5 563*2 573*2 426 418 594*2 416;.4;
Infantry Brigade;4;420 1171 594 416;.4;
Marine Brigade;1;426;.45;
''',
'KOR': '''
Special Forces;7;md;.7;
Marine Division;2;md;.6;
Marine Brigade;1;md;.5;
Yeonpyeong Unit;1;1099;.55;
Mechanized Infantry Division;4;604;.5;
Armored Brigade (IFV);3;604;.5;
Armored Brigade;3;604*2 606;.45;
Infantry Division;12;f:NKO;.45;
Reserve Infantry Division;5;604 606 605 607 605;.2;
''',
'NKO': '''
Sniper Brigade;7;md;.5;
Amphibious Sniper Brigade;2;md;.45;
Airborne Sniper Brigade;2;md;.45;
Light Infantry Brigade;12;f:KOR;.4;
Airborne Brigade;3;md;.4;
Armor Division;1;md;.35;
Armor Brigade;12;603*4 1199*3 602*3 1200 601;.3;
Mechanized Brigade;20;603*5 1199*5 602*4 1200*3 601*2 1201;.3;
First Elechon Infantry Division;17;f:KOR;.3;
Motor Infantry Division;5;602 1200 601 603 1199;.25;
Motor Infantry Brigade;4;602 1201 601 1200;.25;
Infantry Division;10;601*2 602*2 1200*2 1201*2 1199 603;.2;
Artillery Division;2;603 1199;.3;
Artillery Brigade;15;603*7 1199*5 602*3;.3;
Artillery Brigade (MLRS);12;603*6 1199*6;.3;
Artillery Brigade (Mixed);9;602*3 1200*2 601*2 1201*2;.25;
Artillery Brigade (Towed);2;601 1201;.2;
''',
'TUR': '''
Commando Brigade;11;157 160 161 1205 163 935*2 162*2 992 158;.6;{n}. Komando Tugayı=1,2,3,4,5,7,17,41,44,48,49
Armored Brigade;7;1244 934 159 992 158 161 935;.45;{n}. Zırhlı Tugayı=1,3,5,8,20,32,95
Armored Brigade;1;x:NCY;.45;{n}. Zırhlı Tugay (Kıbrıs)=14
Mechanized Brigade;11;934*3 1244 1205 992*2 162 163*2 x:NCY;.4;{n}. Mekanize Piyade Tugayı=8,12,16,18,51,52,66,70,172,4,39
Infantry Brigade;8;156*2 1032 163 935 1243 158 x:NCY;.35;{n}. Motorlu Piyade Tugayı=9,11,19,23,25,33,49,28
Marine Brigade;1;156;.5;
''',
'PER': '''
Niru-ye Qods-e Sepah-e Pasdaran;1;405;.65;
Lashkar-e Komando-ye Sepah-e Pasdaran;4;405 401 979 399;.5;
Tip-e Komandoyee;4;400 405 407 401;.5;
Lashkar-e Komandoyee;2;404 400;.4;
Tip-e Chatrbaz;1;400;.45;
Lashkar-e Havabord-e Sepah-e Pasdaran;1;405;.45;
Lashkar-e Zerehi;5;399 1139 405 1147 1148;.35;
Tip-e Zerehi;4;402 1139 399 400;.35;
Lashkar-e Mechanize;2;399 408;.35;
Tip-e Mechanize;4;408 1138 401 979;.35;
Lashkar-e Motorizeh;5;979 407 402 401 400;.3;
Tip-e Piade Nezam;4;407 1145 1151 1150;.3;
Lashkar-e Zerehiye Sepah-e Pasdaran;6;399 405 1144 1139 1148 407;.35;
Lashkar-e Mekanizeh Sepah-e Pasdaran;3;1138 399 408;.35;
IRGC Provincial Brigade;22;399*2 408*2 979*2 407 406*2 976*2 977 400 1146 401*2 402*2 1073 403 1147 1148;.3;
Tofangdarane Daryayee;3;978*2 1146;.45;
Niru-ye Daryayi Sepah-e Pasdaran;2;978 1146;.5;
''',
'ISR': '''
Special Forces Battalion;6;md;.75;
Navy Special Forces Battalion;1;md;.75;
Paratrooper Brigade;1;204;.65;
Armored Brigade;3;587 205 206;.6;{n}th Armored Brigade=7,188,401
Infantry Brigade;4;587 205 207 206;.6;{n} Infantry Brigade=1st Golani,84th Givati,933rd Nahal,900th Kfir
Reserve Paratrooper Brigade;4;204;.4;
Reserve Armored Brigade;6;205*2 206*2 204*2;.35;
Reserve Infantry Brigade;8;205*2 204*3 206*2 207;.3;
Territorial Brigade;4;f:HEZ*2 f:SYR 206;.3;
''',
'SAU': '''
Armoured Brigade;4;933 1081 176 174;.35;
Royal Guard;2;176;.4;
Mechanized Brigade;5;1081*2 178 932 174;.35;
Mechanized Brigade 2;5;176*2 174 177 1081;.35;
Airborne Brigade;2;933 178;.4;
Air Assault Brigade;2;178 932;.4;
Marine Regiment;2;177 174;.4;
Infantry Brigade;9;f:HOU*6 f:YEM*2 1081;.3;
''',
'EGY': '''
Fawj Alquwwat Alkhasa;9;215*3 213*3 214 216 1102;.5;
Liwa Midali;1;215;.5;
Liwa Alhawa Almahmul;2;215 216;.45;
Firqa Moudar'a;4;215 214 216 1102;.35;
Firqa Mushat Mechaniqui;8;214*2 215*2 216 1102 213 577;.35;
Liwa Moudar'a;4;215 214 216 577;.3;
Liwa Mushat Mechaniqui;4;214 213 577 219;.3;
Liwa Mushat;3;577 217 219;.25;
''',
'FRA': '''
Special Forces Regiment;2;60 64;.75;
Special Forces Battalion;2;60 64;.75;
Parachute Brigade;1;61;.65;11e Brigade parachutiste{n}=
Brigade interarmes blindee;2;57 305;.6;{n} Brigade blindée=2e,7e
Light Armored Marine Brigade;1;958;.6;9e Brigade d'infanterie de marine{n}=
Mountain Infantry Brigade;1;857;.6;27e Brigade d'infanterie de montagne{n}=
Brigade interarmes legere;1;963;.6;6e Brigade légère blindée{n}=
Airmobile Brigade;1;57;.6;4e Brigade d'aérocombat{n}=
Franco-German Brigade;1;57;.55;Brigade franco-allemande{n}=
Foreign Legion Regiment;2;67 x:DJI;.6;{n} de la Légion étrangère=3e Régiment étranger d'infanterie,Groupement
Overseas Interarms Regiment;5;x:DJI x:CDI x:GAB x:SEN x:CHA;.55;
Marine Infantry Regiment;4;68 1009 71 66;.45;
''',
'ENG': '''
Special Forces;5;md;.8;
Air Assault Brigade;1;14;.65;16 Air Assault Brigade{n}=
Commando Brigade;1;973;.65;3 Commando Brigade{n}=
Armoured Infantry Brigade 2020;3;15*2 10;.55;{n} Armoured Infantry Brigade=1st,12th,20th
Infantry Battlegroup;1;x:EST;.55;Enhanced Forward Presence Battlegroup Estonia{n}=
Infantry Brigade;3;9 1191 10;.45;{n} Infantry Brigade=4th,7th,51st
Light Infantry Brigade;4;12 16 17 15;.35;{n} Infantry Brigade=11th,38th,160th,1st Artillery
Gurkhas;1;x:BRU;.55;
Over Sea Garrison;3;812 26 19;.45;
''',
'GER': '''
Kommandobataillon;1;42;.75;
Marinekommandobattalion;1;37;.7;
Panzerbrigade 2020;3;38 1079 42;.5;Panzerlehrbrigade {n}=9,41,12
Panzergrenadierbrigade 2020;3;972 43 38;.5;Panzergrenadierbrigade {n}=37,Freistaat Bayern 10,21
Gebirgsbrigade;1;43;.5;Gebirgsjägerbrigade 23{n}=
Luftlandebrigade;1;967;.6;Luftlandebrigade 1{n}=
Luftbewegliche Brigade;1;41;.5;Division Schnelle Kräfte{n}=
Deutsch-Französische Brigade;1;42;.5;
Infantry Battlegroup;1;x:LIT;.5;eFP Battlegroup Litauen{n}=
''',
'POL': '''
Komandosi;2;md;.7;
Airborne Brigade;1;md;.6;
Kawaleria Powietrzna;1;md;.55;
Strzelcy Podhalanscy;1;md;.5;
Dywizja Kawalerii Pancernej;1;625;.45;11 Lubuska Dywizja Kawalerii Pancernej{n}=
Dywizja Zmechanizowana;3;474 116 114;.4;{n} Dywizja Zmechanizowana=12 Szczecińska,16 Pomorska,18 Żelazna
Coastal Brigade;1;113;.4;
Territorial Defence Brigade;6;1014 114 628 116 433 112;.2;{n} Brygada Obrony Terytorialnej=1 Podlaska,2 Lubelska,3 Podkarpacka,4 Warmińsko-Mazurska,5 Mazowiecka,11 Małopolska
''',
'UKR': '''
Bryhada Spetsialnoho Pryznachennia;2;1090 1250;.65;
Okremyi Polk Spetsialnoho Pryznachennia;2;698 1086;.65;
Povitriano-Desantna Bryhada;1;f:DPR;.6;25-та окрема повітрянодесантна бригада{n}=
Aeromobilna Bryhada;4;1249 700 1030 1086;.6;{n}-а окрема десантно-штурмова бригада=95,80,81,79
Bryhada Morskoyi Pikhoty;2;f:DPR 1086;.55;{n}-а окрема бригада морської піхоти=36,35
Okrema Tankova Bryhada;2;697 1087;.5;{n}-а окрема танкова бригада=1,17
Okrema Mekhanizovana Bryhada (na BMP);9;f:DPR*3 f:LPR*3 1089 700 1110;.5;{n}-а окрема механізована бригада=24,28,30,53,54,72,92,93,14
Okrema Mekhanizovana Bryhada (na BTR);4;f:LPR f:DPR 701 335;.45;{n}-а окрема бригада=10-а гірсько-штурмов,56-а мотопіхотн,128-а гірсько-штурмов,58-а мотопіхотн
Mekhanizovanyi Polk (na BTR);6;1088 1091 1087 699 694 695;.4;{n}-а окрема мотопіхотна бригада=57,59,61,62,63,65
Mekhanizovanyi Polk (na BMP);2;695 1249;.35;
Tankovyi Polk (Mekhanizovanoyi Dyviziyi);4;1249 1087 696 1090;.25;{n}-а танкова бригада резерву=3,4,5,14
Artyleriyska Bryhada (Zmishana);6;1030 1111 1249 1087 697 1086;.4;
Artyleriyska Bryhada (Samokhidna);2;1085 696;.4;
Samokhidno-Artyleriyskyi Polk;2;1030 694;.35;
Reaktyvna Artyleriyska Bryhada;2;1088 1090;.4;
Reaktyvnyi Artyleriyskyi Polk;3;1250 1087 694;.4;
Zenitnyi Raketnyi Polk;4;1030 1076 700 1086;.35;
Zenitna Raketna Bryhada;4;698 696 1087 695;.35;
Zenitna Raketna Bryhada (S-300V);1;698;.4;
Okremyi Polk Prezydenta Ukrayiny;1;698;.45;
Okrema Bryhada Okhorony;4;698 1030 1076 696;.4;{n}-а бригада Національної гвардії=1,18,4,22
Okremyi Rozviduvalnyi Batalyon;6;1030 1076 698 700 1087 695;.5;
Prykordonnyi Zahin;10;694 1085*2 1076 696 1088 697 1030 333 1249;.25;
Bryhada Armiyskoyi Aviatsiyi;4;md;.5;
''',
'DPR': '''
Spetsnaz Battalion (Militia);2;693;.55;{n} Spetsnaz Battalion=1st,2nd
Motor Rifle Brigade (Militia);5;f:UKR;.45;{n} Separate Motor Rifle Brigade=1st Slavic,3rd Berkut,5th Oplot,100th Republican Guard,9th Marine Regiment
Tank Battalion (Militia);1;693;.45;Separate Tank Battalion Diesel{n}=
Artillery Brigade (Militia);1;693;.45;Artillery Brigade Kalmius{n}=
Territorial Regiment (Militia);5;f:UKR;.2;{n} Territorial Defence Regiment=1st,2nd,3rd,4th,5th
''',
'LPR': '''
Spetsnaz Battalion (Militia);1;1075;.55;4th Spetsnaz Battalion{n}=
Motor Rifle Brigade (Militia);4;f:UKR;.45;{n} Separate Motor Rifle Brigade=2nd Voroshilov,4th,6th Cossack Regiment,7th Chistyakovo
Tank Battalion (Militia);1;1075;.45;Separate Tank Battalion August{n}=
Artillery Brigade (Militia);1;1075;.4;Separate Artillery Brigade{n}=
Territorial Regiment (Militia);3;f:UKR;.2;{n} Territorial Defence Regiment=11th,12th,13th
''',
'JAP': '''
Kushu Ryodan;1;615;.65;
Rapid Deployment Regiment;5;609*2 610 616 617;.5;{n} Rapid Deployment Regiment=15th,22nd,42nd,3rd,10th
Kikoshidan;1;617;.45;
Japanese Division 2020;8;617 616*2 615 613 612 609*2;.4;Dai-{n} Shidan=2,6,9,1,10,3,4,8
Kikai-ka Ryodan;4;617*2 613 612;.4;
Hohei Ryodan;1;618;.45;
''',
'TAI': '''
Special Warfare Brigade;1;md;.6;
Air Cavalry Brigade;2;1155 1157;.5;
Combined Arms Battalion (Taiwan);4;1155*2 1156 1157;.4;{n} Armored Brigade=542nd,584th,586th,564th
Combined Arms Battalion (Taiwan);3;598*2 599;.4;{n} Mechanized Infantry Brigade=269th,234th,333rd
Marine Brigade (Taiwan);2;599 598;.5;{n} Marine Brigade=99th,66th
Infantry Division;2;598 600;.25;
Territorial Defence Brigade;3;430 1109 1158;.35;{n} Defense Command=Kinmen,Matsu,Penghu
''',
'VIE': '''
Special Forces Brigade;2;md;.5;
Mechanized Division;2;522 519;.4;
Naval Infantry Brigade;2;524 521;.45;
Armored Brigade;6;md;.35;
Infantry Division;22;md;.3;
''',
'BRA': '''
Brig. Operacoes Especiais;1;md;.55;
Brigada Inf. Para-quedista;1;md;.5;
Brigada Inf. Leve (Aeromovel);1;md;.45;
Comando Aviacao Exercito;1;md;.4;
Brig. Cavalaria Blindada;2;md;.35;
Brig. Infantaria Mec.;7;880*2 879*3 954 953;.35;{n} Brigada=15ª Infantaria Mecanizada,3ª Infantaria Mecanizada,1ª Cavalaria Mecanizada,2ª Cavalaria Mecanizada,3ª Cavalaria Mecanizada,4ª Cavalaria Mecanizada,14ª Infantaria Mecanizada
Brigada Inf. Motorizada;7;888 887 885 889 883 884 886;.3;
Brigada de Infantaria de Selva;6;892*2 1023 1021 891 890;.4;
Brigada Inf. Leve;1;md;.35;
''',
'ARG': '''
Special Forces Group;1;md;.5;
Brigada de Paracaidistas;1;md;.45;
Brigada Blindada;2;448 453;.3;
Brigada Mecanizada;2;454 453;.3;
Brigada de Montaña;2;443 454;.35;
Fuerza de Marina;1;md;.4;
''',
'SYR': '''
Republican Guard Armoured Brigade;2;186;.45;
Republican Guard Mechanized Brigade;2;186 f:NUS;.45;
Special Forces Regiment;5;f:NUS*3 186 188;.5;
Airborne Commando Bataillon;1;188;.45;
Naval Commando Force;1;189;.45;
Armoured Brigade;14;f:NUS*7 186 188 184 561 192 566 571;.4;
Mechanized Brigade;8;f:NUS*4 184 192 561 566;.35;
Mechanized Brigade (Light);8;f:NUS*4 185 566 571 189;.3;
Artillery Brigade;3;571 566 189;.35;
''',
'NUS': '''
Special Unit;2;f:SYR;.6;
Militia Division;2;f:SYR;.4;
Jabhat al-Nusra Brigade;6;f:SYR;.45;
Militia Brigade;4;f:SYR;.35;
Self-Defence Brigade;2;190;.2;
''',
'FSA': '''
New Syrian Army Battalion;1;575;.4;
Elite Militia Brigade;3;575;.4;
Free Idlib Army;3;575;.35;
Large Militia Brigade;4;f:ROJ*2 575*2;.3;
Militia Brigade;7;f:ROJ*4 575*3;.3;
Militia Division;2;575;.25;
''',
'ROJ': '''
SDF Commando (HAT);2;193;.65;{n}=Yekîneyên Antî Teror,Hêzên Komando
SDF Heavy Regiment;6;191*2 994 995*2 193;.5;{n} Regiment=Raqqa,Tabqa,Manbij,Deir ez-Zor,Hasakah,Qamishli
SDF Regiment;14;f:TUR*4 f:FSA*2 f:SYR*4 193 191 994 995;.45;
Lîwaya Yekîneyên Parastina Gel;14;191*3 193*5 994*2 995*4;.4;
Lîwaya Mîlîtanên;5;995*3 994*2;.2;
''',
'LBA': '''
Brigade of Government of Accord;4;f:HOR;.4;{n} Brigade=Misrata 301,Tripoli 444,Zintan,Tarhuna Liberation
City Militia Brigade;7;f:HOR*5 391*2;.35;{n}=Halbous Brigade,Mahjoub Brigade,Samoud Brigade,Nawasi Brigade,Tripoli Revolutionaries Brigade,Zawiya Brigade,Bunyan al-Marsous
''',
'HOR': '''
Liwa Mushat Mikaniki;4;f:LBA*3 919;.4;{n} Brigade=Tariq bin Ziyad,106th,73rd,128th
Liwa Mushat;4;f:LBA*3 392;.35;
Liwa al-Milishia;4;f:LBA*2 395 392;.25;
''',
'YEM': '''
Liwa Commando;1;f:HOU;.4;
Firqa Moudar'a;1;f:HOU;.3;
Giants Brigade;5;f:HOU;.35;{n} Giants Brigade=1st,2nd,3rd,4th,5th
Firqa Mechaniqui;2;f:HOU;.3;
Border Brigade (Yemen);6;f:HOU;.25;{n} Infantry Brigade=22nd,35th,141st,143rd,310th,312th
Firqa Mushat;2;199 198;.2;
''',
'HOU': '''
Houthi Republican Guard Brigade;6;f:YEM*4 f:SAU*2;.5;
Revolutionary Armored Brigade;2;f:YEM;.45;
Houthi Infantry Brigade;8;f:YEM*5 f:SAU*3;.45;
Houthi Fighter Brigade;6;f:YEM*3 f:SAU*3;.4;
Militia;4;f:YEM;.25;
''',
'AFG': '''
ANA Commando Kandak;6;414 1207 409 415 410 1208;.5;{n} Kandak-e Commando=1st,2nd,3rd,5th,6th,9th
ANA Brigade;12;f:TAL*6 414*2 410 409 1207 1208;.3;{n} Brigade=1/203 Tandar,2/203 Tandar,1/205 Atal,2/205 Atal,1/215 Maiwand,3/215 Maiwand,1/201 Selab,2/201 Selab,1/209 Shaheen,1/207 Zafar,111th Capital,3/203 Tandar
Northern Alliance Militia;4;411 410 412 409;.25;
''',
'TAL': '''
Taliban Red Unit;4;f:AFG;.6;{n} Sara Kheta=Kandahar,Helmand,Uruzgan,Zabul
Taliban Province Group;8;f:AFG;.45;{n} Mahaz=Kandahar,Helmand,Uruzgan,Zabul,Haqqani,Ghazni,Maiwand,Sangin
Taliban Brigade;6;f:AFG;.4;
''',
'ARM': '''
Hatuk Uzhery Gund;1;md;.55;
Haykakan Banaki Korpus 1;1;f:AZE;.35;
Haykakan Banaki Korpus 2;1;f:AZE;.35;
Haykakan Banaki Korpus 3;1;f:AZE;.35;
Haykakan Banaki Korpus 4;1;f:AZE;.35;
Motohradzgayin Gund;3;709 f:AZE*2;.35;
''',
'AZE': '''
Azerbaijani Special Forces Brigade;3;f:NKR 713 712;.6;{n} Xüsusi Təyinatlı Briqada=1.,2.,Dəniz Piyadaları
Tanklar Briqadasi;2;f:NKR 713;.4;
Motoatici Briqadasi (ÖÖA);16;f:NKR*9 f:ARM*2 711*3 713 712;.4;
Motoatici Briqadasi (A);3;f:NKR*2 1206;.35;
Artilleriya Briqadasi;2;712 1038;.4;
''',
'NKR': '''
Hatuk Uzhery Gund;1;md;.55;
Pashtpanakan shrjanner (Renforced);2;f:AZE;.45;
Pashtpanakan shrjanner;3;f:AZE;.45;
''',
'IRQ': '''
Golden Division Brigade;3;557 166 168;.65;{n} Special Operations Brigade (CTS)=1st,2nd,3rd
Iraqi Armored Brigade;4;557*2 166 171;.4;{n} Armored Brigade=34th,35th,36th,37th
Iraqi Mechanized Brigade;8;168*2 170 171 167 1141 165 557;.35;{n} Mechanized Brigade=18th,19th,20th,33rd,38th,53rd,71st,72nd
Iraqi Infantry Brigade;30;166*6 168*5 165*3 167*3 170*3 557*5 641 171*2 169 1143;.3;{n} Infantry Brigade=
PMU Brigade;16;641*2 166*2 167*3 168*2 170*2 165 557*2 1143 1124;.35;{n} Brigade (Popular Mobilization)=1st,2nd,3rd,4th,5th,8th,9th,10th,12th,13th,14th,24th,30th,33rd,45th,50th
''',
'KUR': '''
Lîwaya Hêzên Taybet;2;164 630;.55;
Lîwaya Tankê;1;164;.4;
Peshmerga Brigade;14;f:IRQ*10 164 633 630 1078;.4;{n} Regional Guard Brigade=
''',
'SER': '''
Specijalna Brigada;1;131;.6;
Serbian Army Brigade;4;130 131 132 131;.45;{n} brigada Kopnene vojske=1.,2.,3.,4.
''',
'MNT': '''
Montenegrin Infantry Battalion;1;cap;.4;Pješadijski bataljon{n}=
''',
'HAM': '''
Qassam Brigade;5;cap;.45;{n} Brigade (Izz ad-Din al-Qassam)=Northern,Gaza,Central,Khan Yunis,Rafah
''',
'NCY': '''
Turkish Cypriot Security Regiment;4;cap;.35;{n}. Güvenlik Kuvvetleri Alayı=1,2,3,4
''',
}

# ---- De que archivo de MD salen las plantillas (por defecto, el que usa su historia).
BASE = {'LBA': 'GNA_2000', 'HOR': 'LBA_LNA_forces', 'HOU': 'HOU_2017_nsb', 'ROJ': 'ROJ_2017', 'SOO': 'SOO_2000_nsb'}

# ---- Material pesado de 2020: modelo de MD o de DESIGNS y cantidad (existencias totales: divisiones mas deposito). PAIS:modelo = hecho afuera.
# art1..3 = artilleria remolcada por generacion, th1..4 = helicopteros de transporte; con @PAIS, el fabricante.
# Lo que no aparece sale de las existencias de 2000 en MD, escaladas a los efectivos de 2020.
INV = {
'USA': 'M1A2 SEPv3 300, M1A2 SEP 1605, M1A1SA 890, M1A1AIM 2800, M2A3 Bradley BUSK III 1300, M2A3 Bradley 1200, M2A2 Bradley 1900, LAV-25 488, M1126 Stryker DVH 1900, M1126 Stryker 1500, AAVP-7A1 1200, M113A3 5000, M3A3 Bradley CFV 900, M3A2 Bradley CFV 330, M109A7 Paladin 260, M109A6 Paladin 900, M109A5 500, M142 HIMARS 440, M270A1 600, AN/TWQ-1 Avenger 700, MIM-104 Patriot 480, art3 1001, art2 1650, AH-64E Guardian 300, AH-64D Apache Longbow 420, AH-1Z Viper 150, th4 1100, UH-60L Black Hawk 1000, CH-47 Chinook 450, CH-53 Sea Stallion 200, MH-47 Chinook 70, MH-60L Black Hawk 120, MH-6 Little Bird 50',
'CHI': 'ZTZ-99A 600, ZTZ-99 640, ZTZ-96A 1500, ZTZ-96 1050, ZTZ-88B 500, Type-59D 1550, ZBD-04A 1100, ZBD-05 750, ZBD-04 500, ZBL-08 1650, ZBD-03 190, ZBD-86A 1200, ZSL-10 700, ZSL92A 1600, ZSD89 1950, WZ523 600, ZTQ-15 250, Type-63A 550, Type-62G 200, PLZ-05 320, PLZ-07 820, PZL-89 700, PZL-83 390, PHL-03 175, PHZ-89 375, Type-81 550, PGZ-07 320, PGZ-95 270, HQ-17 120, HQ-7A 330, art2 1500, art1 5000, Z-10 150, Z-19 120, Z-9W 105, th3 180, Z-8 95, th2@SOV 420',
'SOV': 'T-90M Proryv 10, T-90A 350, T-72B3M 650, T-72B3 1000, T-80BVM 60, T-80U 420, T-80BV 2500, T-72B 3000, T-72A 1500, T-62M 900, BMP-3 540, BMP-2M Berezhok 120, BMP-2 3500, BMD-4M 180, BMD-2 1000, BMP-1P 2500, BTR-82A 1650, BTR-80 1600, BTR-D 750, MT-LB 3700, BTR-70 900, BRM-3K 120, BRDM-2 1200, 2S19M2 Msta-SM2 170, 2S19 Msta-S 650, 2S3M Akatsiya 1000, 2S5 Giatsint-S 900, 2S1 Gvozdika 1500, 2S9 Nona-S 280, 2S7M Malka 290, BM-30 Smerch 150, 9K51M Tornado-G 350, BM-27 Uragan 900, BM-21 Grad 2000, TOS-1 24, Pantsir-S1 100, 9K332 Tor-M2 70, 9K331 Tor-M1 120, 9K317M Buk-M3 40, 9K37M Buk-M1-2 350, 2K22M Tunguska-M 256, 9K33M3 Osa-AKM 400, 9K35M Strela-10M 400, art2 1700, art1 5500, Ka-52 Alligator 120, Mi-28N 100, Mi-35M 60, Mi-24P 300, th4 140, Mil Mi-8MTV 520, Mil Mi-26 45',
'RAJ': 'T-90S Bhishma 1100, Arjun MK1 122, Ajeya MK1 1950, Vijayanta 400, BMP-2 Sarath 2500, SOV:BMP-1 500, CZE:OT-64 330, SOV:BRDM-2 250, K9 Vajra-T 90, M46 Catapult 20, SOV:BM-30 Smerch 42, Pinaka 90, SOV:BM-21 Grad 150, SOV:ZSU-23-4 Shilka 75, SOV:9K33M3 Osa-AKM 80, SOV:9K35M Strela-10M 250, SOV:2K22M Tunguska-M 80, art3@USA 40, art2 700, art1 3000, SOV:Mi-24V 20, USA:AH-64E Guardian 22, th3 120, th2@SOV 230',
'PAK': 'Al-Khalid I 20, Al-Khalid 350, UKR:T-80UD 320, CHI:Type-69-III 400, Al-Zarrar 500, CHI:Type-59-II 1000, Talha 1200, USA:M113A2 1260, CHI:Type-85 120, USA:M109A5 200, USA:M109A3 175, USA:M110A2 60, CHI:PHZ-89 36, SOV:BM-21 Grad 52, USA:M163 40, CHI:PGZ-95 20, art2@CHI 400, art1 1250, USA:AH-1S Cobra 38, SOV:Mi-35M 4, th2@SOV 45, th1@FRA 60',
'KOR': 'K2 Black Panther 106, K1A1 484, K1 1027, SOV:T-80U 80, USA:M48A5 0, M48A5K 597, K21 460, SOV:BMP-3 40, K200 KIFV 1700, USA:M113A2 420, KAAV7 166, K9A1 Thunder 100, K9 Thunder 1000, USA:M109A5 1040, K239 Chunmoo 90, USA:M270 58, K-136 156, K30 Biho 170, KIFV Vulcan SPAAG 160, K31 Cheonma 110, art2 1200, art1 2300, USA:AH-64E Guardian 36, USA:AH-1S Cobra 60, th3 110, UH 0, th2@USA 230, th1@USA 180',
"NKO": "P'okpoong-ho 210, Ch'onma-98 700, Ch'onma-92 900, Ch'onma 800, SOV:T-62 700, SOV:T-55A 1000, M-1992 200, VTT-323 1300, SOV:BTR-60PB 900, SPA IFV 60, PT-85 560, M-1989 Kok'San 200, M-1978 Kok'San 200, M-1985 900, M-1977 1200, M-1974 2100, KN-09 60, M-1985 700, BM-11 1500, SOV:BM-21 Grad 1300, M-1989/M-1992 250, M-1985 200, P'ongae-3 40, art1 4500",
'TUR': 'GER:Leopard 2A4 316, M60TM 170, GER:Leopard 1A5 230, USA:M60A3 750, USA:M48 Patton 900, ACV-15 AIFV 650, BMC Kirpi 1200, ACV-15 AAPC 1950, USA:M113A2 1800, T-155 Firtina 310, M52T 365, USA:M109A3 25, USA:M110A2 200, T-122 Sakarya 80, USA:M270 12, USA:AN/TWQ-1 Avenger 150, USA:M42 Duster 260, art1 1400, T129 ATAK 57, USA:AH-1W SuperCobra 40, th3@USA 40, th2@USA 220, th1@USA 80',
'PER': 'Karrar 20, SOV:T-72B 480, Zulfiqar-1 150, Safir-74 540, SOV:T-62 75, SOV:T-55A 370, USA:M60A1 150, USA:M48 Patton 100, SOV:BMP-2 400, SOV:BMP-1 210, Boragh 140, SOV:BTR-60PB 300, USA:M113 200, Tosan 60, SOV:BRDM-2 40, Raad-2 60, Raad-1 60, USA:M109 180, USA:M110A2 30, Fajr-3 70, Fajr-1 700, SOV:BM-21 Grad 100, SOV:ZSU-23-4 Shilka 100, SOV:9K331 Tor-M1 29, art1 2030, IAIO Toufan I 50, th2@SOV 25, th1@USA 160',
'ISR': 'Merkava Mk.4M 400, Merkava Mk.3D 700, Merkava Mk.2D 580, Merkava Mk.2 200, Namer 290, Achzarit 200, Zelda 1500, Nagmasho\'t 100, USA:M113A2 4500, RAM V-2 300, M109A5 Doher 600, M109A2 Rochev 150, M270 Menatetz 48, LAR-160 60, USA:M163 100, USA:MIM-72 Chaparral 0, art1 300, AH-64A Peten 48, AH-1F Tzefa 0, UH-60 Black Hawk 50, CH-53 Sea Stallion 23',
'SAU': 'M1A2S 240, USA:M1A2 Abrams 200, USA:M60A3 370, FRA:AMX-30B2 90, USA:M2A2 Bradley 400, FRA:AMX-10P 380, USA:LAV-25 700, USA:M113A3 1190, FRA:Panhard AML 90 300, CHI:PZL-45 54, FRA:CAESAR 132, USA:M109A5 224, BRA:Astros II 60, USA:MIM-104 Patriot 120, FRA:Crotale 73, USA:M163 92, art2 400, USA:AH-64E Guardian 35, USA:AH-64D Apache Longbow 12, th3@USA 80, th2@USA 50',
'EGY': 'USA:M1A1 Abrams 1130, USA:M60A3 850, USA:M60A1 300, Ramses II 260, SOV:T-62 500, SOV:T-55A 840, BMP-1S 220, HOL:YPR-765 390, USA:M113A2 2300, Fahd 410, Walid 900, SOV:BTR-60PB 250, SOV:BRDM-2 300, USA:V150 Cadillac Commando 110, USA:M109A5 370, SP 122 124, USA:M270 26, SOV:BM-21 Grad 145, RC-21 100, USA:M163 45, SOV:ZSU-23-4 Shilka 150, USA:MIM-72 Chaparral 90, SOV:2K12 Kub 50, art1 960, USA:AH-64D Apache Longbow 45, th2@SOV 60, th2@USA 25',
'FRA': 'Leclerc S2 222, Leclerc S1 180, VBCI 625, AMX-10P 100, VBMR Griffon 120, VAB T20-13 400, VAB 2500, AMX-10 RC Surblindé 248, AMX-10 RC 90, Panhard ERC 90 110, CAESAR 77, AMX-30 AuF1 32, GER:MARS 13, Mistral ATLAS 60, art2 140, Tigre HAD 67, SA-342 Gazelle 100, th4 45, AS532 Cougar 32, Eurocopter AS330 Puma 60',
'ENG': 'Challenger 2 227, FV510 Warrior 623, Mastiff 850, FV432 770, FV103 Spartan 400, FV107 Scimitar 201, AS-90 89, USA:M270 35, Starstreak SP HVM 62, Rapier 14, art2 126, Apache AH1 50, Wildcat AH.1 34, Lynx AH.9 0, Chinook HC2 60, th2@FRA 23',
'GER': 'Leopard 2A7 50, Leopard 2A6 195, SPz Puma 318, Marder 1A3 280, GTK Boxer 331, Tpz-1A4 Fuchs 550, Fennek 220, PzH 2000 121, MARS 41, LeFlaSys Ozelot 0, art1 20, Tiger UHT 51, th4 75, UH-1D 30, CH 0',
'POL': 'Leopard 2PL 20, GER:Leopard 2A5 105, GER:Leopard 2A4 122, PT-91 232, T-72M1 317, KTO Rosomak 570, BWP-1 1010, OT-64 60, SOV:BRDM-2 340, AHS Krab 72, CZE:ShKH vz. 77 DANA 111, 2S1 Goździk 290, WR-40 Langusta 75, SOV:BM-21 Grad 75, SOV:ZSU-23-4 Shilka 37, SOV:9K33M3 Osa-AKM 64, SOV:2K12 Kub 20, art1 60, SOV:Mi-24V 28, th2 60, th1@SOV 60',
'UKR': 'BM Bulat 12, T-64BV obr.2017 200, T-64BV 520, T-80UD 40, SOV:T-80BV 130, SOV:T-72AV 350, T-64B 500, SOV:BMP-3 4, SOV:BMP-2 900, SOV:BMP-1 1100, SOV:BMD-2 60, SOV:BMD-1 40, BTR-4E Bucephalus 130, BTR-94 60, SOV:BTR-80 700, SOV:BTR-70 340, SOV:BTR-D 60, MT-LB 1600, SOV:BRDM-2 550, 2S1 Gvozdika 290, SOV:2S3M Akatsiya 249, SOV:2S5 Giatsint-S 18, SOV:2S19 Msta-S 35, SOV:2S7 Pion 13, SOV:2S9 Nona-S 40, SOV:BM-30 Smerch 75, SOV:BM-27 Uragan 70, SOV:BM-21 Grad 185, SOV:S-300V 60, SOV:9K37M Buk-M1 72, SOV:9K33M3 Osa-AKM 125, SOV:2K22M Tunguska-M 75, SOV:9K35M Strela-10M 150, art2@SOV 460, art1@SOV 700, SOV:Mi-24P 40, th1@SOV 80, th2@SOV 40',
'DPR': 'SOV:T-72B 90, SOV:T-64BV 0, UKR:T-64BV 130, SOV:BMP-2 90, SOV:BMP-1 120, SOV:BTR-80 180, SOV:MT-LB 110, SOV:BRDM-2 60, SOV:2S1 Gvozdika 80, SOV:2S3M Akatsiya 30, SOV:BM-21 Grad 55, SOV:9K35M Strela-10M 40, art1@SOV 80',
'LPR': 'SOV:T-72B 60, UKR:T-64BV 110, SOV:BMP-2 60, SOV:BMP-1 90, SOV:BTR-80 140, SOV:MT-LB 90, SOV:BRDM-2 50, SOV:2S1 Gvozdika 70, SOV:2S3M Akatsiya 20, SOV:BM-21 Grad 45, SOV:9K35M Strela-10M 35, art1@SOV 60',
'JAP': 'Type 10 103, Type 90 341, Type 74G 137, Type 89 68, Type 96 390, Type 73 230, Type 82 230, Type 16 MCV 110, Type 87 110, Type 99 138, Type 75 0, M110A2 40, USA:M270 99, Type 87 SPAAG 52, Type 93 110, Type 81 60, art2 340, USA:AH-64D Apache Longbow 12, AH-1S Cobra 54, OH-1 Ninja 37, th3 40, th2 170',
'TAI': 'CM-11 450, USA:M60A3 200, CM-12 100, CM-32 Yunpao 660, CM-21 1000, USA:AAVP-7A1 90, M41D 155, USA:M109A5 28, USA:M109 197, USA:M110 60, Kung Feng 90, USA:AN/TWQ-1 Avenger 74, USA:MIM-72 Chaparral 0, USA:MIM-104 Patriot 36, art1 1060, USA:AH-64E Guardian 29, USA:AH-1W SuperCobra 63, th3@USA 30, th1@USA 60',
'VIE': 'SOV:T-90A 64, SOV:T-62 220, SOV:T-55A 850, CHI:Type-59 350, SOV:BMP-2 150, SOV:BMP-1 150, SOV:BTR-60PB 1100, USA:M113 200, SOV:PT-76B 300, CHI:Type-62 320, SOV:BRDM-2 100, SOV:2S3 Akatsiya 30, SOV:2S1 Gvozdika 60, SOV:BM-21 Grad 350, SOV:ZSU-23-4 Shilka 100, art1 2300',
'BRA': 'GER:Leopard 1A5 220, GER:Leopard 1A1 41, USA:M60A3 28, VBTP-MR Guarani 420, EE-11 Urutu 223, USA:M113A2 584, EE-9 Cascavel 408, USA:M109A5 60, USA:M109A3 37, USA:M108 72, Astros II 36, GER:FlakPz Gepard 1A2 34, art1 460, AS550 Esquilo II 35, th2 60',
'ARG': 'TAM 231, AUS:SK-105 Kurassier 107, VCTP 232, USA:M113A2 278, VCTM 20, FRA:Mk F3 0, Pampero 4, art1 170, th1@USA 40',
'SYR': 'SOV:T-90A 30, SOV:T-72B 900, SOV:T-62M 200, SOV:T-62 700, SOV:T-55AMV 900, SOV:BMP-2 100, SOV:BMP-1 2400, SOV:BTR-80 200, SOV:BTR-70 400, SOV:BTR-60PB 400, SOV:BRDM-2 500, SOV:2S3 Akatsiya 60, SOV:2S1 Gvozdika 250, SOV:BM-30 Smerch 10, SOV:BM-21 Grad 280, SOV:Pantsir-S1 40, SOV:9K37M Buk-M1-2 20, SOV:9K33M2 Osa-AK 60, SOV:ZSU-23-4 Shilka 350, SOV:2K12 Kub 100, art1 1000, SOV:Mi-24D 25, th1@SOV 60',
'NUS': 'SOV:T-72B 25, SOV:T-62 25, SOV:T-55A 50, SOV:BMP-1 90, SOV:MT-LB 20, SOV:BRDM-2 8, SOV:2S1 Gvozdika 12, SOV:BM-21 Grad 20, SOV:ZSU-23-4 Shilka 12, art1@SOV 190',
'ROJ': 'SOV:T-55A 25, SOV:MT-LB 30, USA:M113 30, SOV:BMP-1 25, SOV:BRDM-2 20, art1@SOV 40',
'LBA': 'SOV:T-72B 25, SOV:T-55A 60, SOV:BMP-1 40, BMC 0, TUR:BMC Kirpi 90, TUR:ACV-15 AAPC 30, SOV:2S1 Gvozdika 12, SOV:BM-21 Grad 30, SOV:9K35M Strela-10M 10, art1@SOV 60, SOV:Mi-24V 4, th1@SOV 6',
'HOR': 'SOV:T-72B 40, SOV:T-62 60, SOV:T-55A 90, SOV:BMP-1 130, SOV:BMP-2 20, SOV:BTR-60PB 150, SOV:BTR-80 30, SOV:BRDM-2 50, SOV:2S1 Gvozdika 40, SOV:BM-21 Grad 50, SOV:Pantsir-S1 12, SOV:ZSU-23-4 Shilka 25, art1@SOV 70, SOV:Mi-24V 10, th1@SOV 12',
'YEM': 'SOV:T-72B 25, USA:M60A1 60, SOV:T-62 80, SOV:T-55A 200, SOV:BMP-2 60, SOV:BMP-1 90, SOV:BTR-60PB 180, SOV:BTR-80 40, USA:M113 40, SOV:BRDM-2 60, FRA:Panhard AML 90 40, SOV:2S1 Gvozdika 20, SOV:BM-21 Grad 60, SOV:ZSU-23-4 Shilka 25, art1@SOV 140',
'HOU': 'SOV:T-72B 15, SOV:T-62 30, SOV:T-55A 120, SOV:BMP-2 50, SOV:BMP-1 60, SOV:BTR-60PB 80, SOV:BTR-80 30, SOV:BRDM-2 40, SOV:2S1 Gvozdika 120, SOV:BM-21 Grad 90, SOV:ZSU-23-4 Shilka 40, SOV:2K12 Kub 10, art1@SOV 60, SOV:Mi-24V 8',
'AFG': 'SOV:T-62M 24, SOV:T-55A 20, USA:M113A2 170, USA:M1117 0, SOV:BTR-70 20, SOV:BMP-1 20, SOV:BRDM-2 20, SOV:BM-21 Grad 20, art1@SOV 120, th2@SOV 45, th2@USA 40, SOV:Mi-35 4',
'TAL': 'SOV:T-55A 10, SOV:BMP-1 10, SOV:MT-LB 5, USA:M113A2 12, SOV:BRDM-2 5, SOV:BM-21 Grad 8, art1@SOV 30',
'ARM': 'SOV:T-90A 1, SOV:T-72B 110, SOV:T-55A 3, SOV:BMP-2 15, SOV:BMP-1 130, SOV:BRM-1K 12, SOV:BTR-80 20, SOV:BTR-70 20, SOV:BTR-60PB 110, SOV:MT-LB 145, SOV:BRDM-2 120, SOV:2S3 Akatsiya 28, SOV:2S1 Gvozdika 10, SOV:BM-30 Smerch 6, SOV:TOS-1 4, SOV:BM-21 Grad 50, CHI:PHZ-89 4, SOV:9K331 Tor-M1 4, SOV:9K33M3 Osa-AKM 48, SOV:2K12 Kub 20, SOV:ZSU-23-4 Shilka 20, art1@SOV 130, SOV:Mi-24P 7, th1@SOV 14',
'AZE': 'SOV:T-90A 100, SOV:T-72B 370, SOV:T-55A 95, SOV:BMP-3 88, SOV:BMP-2 33, SOV:BMP-1 180, SOV:BTR-82A 76, SOV:BTR-80 70, SOV:BTR-70 132, SOV:MT-LB 336, SOV:BRDM-2 190, SOV:2S19 Msta-S 18, SOV:2S3 Akatsiya 26, SOV:2S1 Gvozdika 60, SOV:2S7 Pion 15, SOV:2S9 Nona-S 25, SOV:TOS-1 36, SOV:BM-30 Smerch 40, SOV:BM-21 Grad 90, TUR:T-122 Sakarya 20, SOV:9K332 Tor-M2 8, SOV:9K37M Buk-M1-2 18, SOV:9K33M3 Osa-AKM 80, SOV:ZSU-23-4 Shilka 40, art1@SOV 230, SOV:Mi-35M 24, SOV:Mi-24V 26, th2@SOV 60',
'NKR': 'SOV:T-72B 190, SOV:T-55A 60, SOV:BMP-2 60, SOV:BMP-1 170, SOV:BTR-70 120, SOV:MT-LB 130, SOV:BRDM-2 60, SOV:2S3 Akatsiya 28, SOV:2S1 Gvozdika 40, SOV:BM-21 Grad 50, SOV:9K33M3 Osa-AKM 50, SOV:9K331 Tor-M1 2, SOV:ZSU-23-4 Shilka 25, art1@SOV 250',
'IRQ': 'USA:M1A1 Abrams 100, SOV:T-90A 73, SOV:T-72B 170, SOV:T-55A 50, SOV:BMP-3 40, SOV:BMP-1 400, UKR:BTR-4E Bucephalus 90, USA:M113A2 1000, SOV:MT-LB 400, SOV:BRDM-2 50, USA:M109A5 30, SOV:TOS-1 10, SOV:BM-21 Grad 40, SOV:Pantsir-S1 24, art1 400, SOV:Mi-28N 15, SOV:Mi-35M 25, th2@SOV 60',
'KUR': 'SOV:T-62 40, SOV:T-55A 95, SOV:BMP-1 30, SOV:MT-LB 60, USA:M113 40, SOV:BRDM-2 20, SOV:BM-21 Grad 20, art1@SOV 190',
'SER': 'M-84A 199, SOV:T-72B 30, BVP M-80 320, M-60/PB 40, BOV 80, SOV:BRDM-2 60, SOV:2S1 Gvozdika 67, Nora B-52 12, M-77 78, SOV:Pantsir-S1 6, SOV:9K35M Strela-10M 18, SOV:2K12 Kub 24, art1 200, SOV:Mi-35M 4, th2@SOV 14, ISR:0 0',
'ITA': 'Ariete 160, GER:Leopard 1A5 0, Freccia 250, Dardo 200, Puma 380, VCC-2 200, B1 Centauro 260, PzH 2000 64, M109L52 30, M270 21, SIDAM 25 50, art1 100, A-129 Mangusta 43, th4 55, th2@USA 16',
'SPR': 'GER:Leopard 2A6 239, GER:Leopard 2A4 88, Pizarro ICV 227, Pegaso BMR 453, USA:M113A2 450, ITA:B1 Centauro 84, Pegaso VEC-M1 180, USA:M109A5 95, art2 220, FRA:Tigre HAD 24, th4@FRA 12, th2@FRA 30',
'GRE': 'GER:Leopard 2A6 170, GER:Leopard 2A4 183, GER:Leopard 1A5 500, USA:M48 Patton 390, SOV:BMP-1 169, Leonidas 2 480, USA:M113A2 1700, GER:PzH 2000 24, USA:M109A5 418, USA:M110A2 145, USA:M270 36, CZE:RM-70 110, SOV:9K331 Tor-M1 25, SOV:9K33M3 Osa-AKM 38, art1 460, USA:AH-64D Apache Longbow 9, USA:AH-64A Apache 19, th2@USA 15, th4@FRA 13, th1@USA 90',
'HOL': 'SWE:CV-9035 117, GER:GTK Boxer 200, YPR-765 pri.50 30, GER:Fennek 196, GER:PzH 2000 18, USA:AH-64D Apache Longbow 28, USA:CH-47 Chinook 17, th4@FRA 12',
'SWE': 'Strv 122 120, CV-9035 0, Strf 9040B 354, Patgb-203 250, Bv 308 150, GER:GTK Boxer 0, Grkpbv 90 20, th3 18, th2 12, art1 0',
'FIN': 'GER:Leopard 2A6 100, GER:Leopard 2A4 100, SWE:CV-9030 102, SOV:BMP-2 110, XA-202 430, XA-200 200, SOV:MT-LB 200, KOR:K9 Thunder 40, SOV:2S1 Gvozdika 74, USA:M270 41, CZE:RM-70 34, art1 680, th4@FRA 20',
'NRY': 'GER:Leopard 2A4 36, SWE:CV-9030 91, FIN:XA-200 75, USA:M113A2 315, USA:M109A3 48, KOR:K9 Thunder 12, art1 0, NASAM 1 24',
'DEN': 'GER:Leopard 2A7 10, GER:Leopard 2A6 34, SWE:CV-9035 44, SWI:MOWAG Piranha III APC 200, USA:M113A2 50, FRA:CAESAR 15',
'BEL': 'SWI:MOWAG Piranha III IFV 90, SWI:MOWAG Piranha III APC 200, FRA:M119 0, art1 14',
'CAN': 'GER:Leopard 2A6 20, GER:Leopard 2A4 62, LAV III 635, USA:M113A3 268, Bison APC 145, Coyote 60, art3@USA 37, art1 98',
'AST': 'USA:M1A1AIM 59, ASLAV 253, USA:M113A3 431, GER:GTK Boxer 25, art3@USA 48, th4@FRA 47, th2@USA 34, USA:CH-47 Chinook 10, FRA:Tigre HAD 22',
'IND': 'GER:Leopard 2A4 103, FRA:AMX-13/105 275, SOV:BMP-3 54, GER:Marder 1A3 50, FRA:VAB 200, USA:M113A2 270, SOV:BRDM-2 150, FRA:CAESAR 54, USA:M109A3 36, BRA:Astros II 63, art1 1060, USA:AH-64E Guardian 8, SOV:Mi-35 6, th2@SOV 18, th1@FRA 60',
'SIN': 'GER:Leopard 2A4 170, Bionix 25 400, Terrex AV-81 145, USA:M113A2 750, Bronco ATTC 400, SSPH-1 Primus 54, USA:M142 HIMARS 18, art1 60, USA:AH-64D Apache Longbow 17, USA:CH-47 Chinook 16, th2 32',
'MAY': 'POL:PT-91 48, HOL:YPR-765 150, TUR:ACV-15 AIFV 200, GER:Condor 300, BEL:SIBMAS 162, BRA:Astros II 36, art1 160, th2 20',
'SIA': 'CHI:ZTZ-96 39, UKR:T-84 49, USA:M60A3 125, M48 Patton 160, UKR:BTR-3 0, UKR:BTR-94 220, CHI:Type-85 450, USA:M113A2 880, USA:M41 0, USA:V150 Cadillac Commando 130, Stingray 100, FRA:CAESAR 6, USA:M109A5 20, CHI:PHZ-89 20, art1 570, USA:AH-1S Cobra 7, th2@USA 40, th1@USA 90',
'ALG': 'SOV:T-90A 450, SOV:T-72B 325, SOV:T-62 290, SOV:T-55A 270, SOV:BMP-3 100, SOV:BMP-2 260, SOV:BMP-1 685, SOV:BTR-80 250, SOV:BTR-60PB 330, GER:Tpz-1 Fuchs 220, SOV:BRDM-2 134, SOV:2S3 Akatsiya 30, SOV:2S1 Gvozdika 140, CHI:PZL-45 50, SOV:BM-30 Smerch 18, SOV:BM-21 Grad 48, SOV:TOS-1 18, SOV:Pantsir-S1 38, SOV:9K33M2 Osa-AK 48, SOV:ZSU-23-4 Shilka 225, art1 390, SOV:Mi-28N 42, SOV:Mi-24D 30, th2@SOV 75',
'MOR': 'USA:M1A1SA 160, CHI:ZTZ-96 50, SOV:T-72B 100, USA:M60A3 420, USA:M48 Patton 200, FRA:AMX-10P 10, HOL:YPR-765 238, USA:M113A3 900, FRA:VAB 320, FRA:AMX-10 RC 112, FRA:Panhard AML 90 190, USA:M109A5 200, USA:M110A2 60, CHI:PHL-03 36, SOV:BM-21 Grad 35, USA:M163 60, USA:MIM-72 Chaparral 37, SOV:2K22M Tunguska-M 12, art1 120, FRA:SA-342 Gazelle 19, th1@USA 47',
'UAE': 'FRA:Leclerc S2 340, FRA:AMX-30B2 45, SOV:BMP-3 405, FIN:XA-202 90, HOL:YPR-765 136, BRA:EE-11 Urutu 100, SOV:BRDM-2 0, FRA:AMX-10 RC 49, FRA:Panhard AML 90 49, SAF:G6 78, USA:M109A3 87, CHI:PHL-03 0, USA:M142 HIMARS 32, SOV:Pantsir-S1 42, art1 90, USA:AH-64D Apache Longbow 28, th3@USA 70, th1@FRA 15',
'QAT': 'GER:Leopard 2A7 62, GER:Leopard 2A6 0, FRA:AMX-10P 40, FRA:VAB 160, SWI:MOWAG Piranha II APC 36, GER:Fennek 32, GER:PzH 2000 24, art1 12, USA:AH-64E Guardian 24, th3@FRA 12',
'KUW': 'USA:M1A2 Abrams 218, YUG:M-84 0, SER:M-84A 75, ENG:FV510 Warrior 236, SOV:BMP-3 120, SOV:BMP-2 76, USA:M113A3 230, CHI:PZL-45 51, USA:M109A3 32, SOV:BM-30 Smerch 27, USA:AH-64D Apache Longbow 16, th2@FRA 13',
'JOR': 'FRA:Leclerc S2 80, ENG:Challenger 1 270, USA:M60A3 182, USA:M2A2 Bradley 0, GER:Marder 1A3 50, HOL:YPR-765 230, USA:M113A2 370, ENG:FV107 Scimitar 100, USA:M109A3 340, USA:M110A2 80, USA:M142 HIMARS 12, SOV:ZSU-23-4 Shilka 40, GER:FlakPz Gepard 1A2 60, art1 90, USA:AH-1S Cobra 12, th2@USA 24',
'OMA': 'ENG:Challenger 2 38, USA:M60A3 79, ENG:FV101 Scorpion 37, SWI:MOWAG Piranha II APC 175, FRA:VAB 12, SAF:G6 24, art1 108, th3 20, th2 16',
'BHR': 'USA:M60A3 180, USA:M113A2 203, HOL:YPR-765 25, FRA:Panhard AML 90 22, USA:M109A5 20, USA:M110A2 13, USA:M270 9, art1 36, USA:AH-1S Cobra 22, th2 6',
'BAN': 'CHI:ZTZ-96 44, CHI:Type-69-III 58, CHI:Type-59-II 174, SOV:BTR-80 545, SOV:MT-LB 135, CHI:Type-62 8, SER:Nora B-52 18, CHI:HQ-7A 8, art1 360, th2@SOV 12',
'SRI': 'SOV:T-55A 62, SOV:BMP-2 23, SOV:BMP-1 39, SOV:BTR-80 146, Unibuffel 53, CZE:RM-70 28, art1 100',
'KAZ': 'SOV:T-72B 350, SOV:BMP-2 280, SOV:BTR-82A 74, SOV:BTR-80 129, SOV:MT-LB 150, SOV:BRDM-2 40, SOV:2S3 Akatsiya 6, SOV:2S1 Gvozdika 60, SOV:TOS-1 3, SOV:BM-30 Smerch 15, SOV:BM-21 Grad 80, art1@SOV 150, SOV:Mi-35M 12, SOV:Mi-24V 20, th2@SOV 40',
'UZB': 'SOV:T-72B 70, SOV:T-64B 0, UKR:T-64B 100, SOV:T-62 170, SOV:BMP-2 270, SOV:BMD-1 129, SOV:BTR-80 210, SOV:BTR-70 70, SOV:BRDM-2 19, SOV:2S3 Akatsiya 17, SOV:2S1 Gvozdika 18, SOV:BM-21 Grad 60, art1@SOV 200, SOV:Mi-35M 12, SOV:Mi-24V 25, th2@SOV 40',
'TRK': 'SOV:T-90A 4, SOV:T-72B 650, SOV:BMP-3 4, SOV:BMP-2 430, SOV:BMP-1 600, SOV:BTR-80 700, SOV:BTR-60PB 170, SOV:BRDM-2 200, SOV:2S3 Akatsiya 16, SOV:2S1 Gvozdika 40, SOV:BM-30 Smerch 6, SOV:BM-27 Uragan 60, SOV:BM-21 Grad 65, SOV:ZSU-23-4 Shilka 48, SOV:9K33M2 Osa-AK 40, art1@SOV 380, SOV:Mi-24V 10, th1@SOV 12',
'BLR': 'SOV:T-72B3 69, SOV:T-72B 460, SOV:BMP-2 930, SOV:BTR-80 190, SOV:MT-LB 60, SOV:BRDM-2 130, SOV:2S19 Msta-S 12, SOV:2S5 Giatsint-S 116, SOV:2S3 Akatsiya 108, SOV:2S1 Gvozdika 125, SOV:BM-30 Smerch 36, SOV:BM-27 Uragan 72, SOV:BM-21 Grad 128, SOV:9K332 Tor-M2 21, SOV:9K37M Buk-M1 12, SOV:9K33M2 Osa-AK 10, SOV:9K35M Strela-10M 70, art2@SOV 132, SOV:Mi-24V 12, th2@SOV 27',
'ROM': "TR-85M1 'Bizonul' 54, TR-85 103, SOV:T-55A 250, MLI-84M 101, MLI-84 23, SWI:MOWAG Piranha III APC 43, TAB-77 69, TAB-71 230, TAB Zimbru 354, MLVM 74, TABC-79 27, Md. 89 18, APR-40 160, GER:FlakPz Gepard 1A2 36, art1 480, th2 24",
'HUN': 'GER:Leopard 2A4 4, CZE:T-72M1 30, SOV:BTR-80A 260, SOV:BTR-80 120, art1 31, SOV:Mi-24V 8, th2@SOV 13',
'BUL': 'CZE:T-72M1 90, BMP-23D 90, SOV:BMP-1 70, SOV:BTR-60PB 24, SOV:MT-LB 100, SOV:2S1 Gvozdika 48, SOV:BM-21 Grad 24, art1 60, SOV:Mi-24V 6, th1@SOV 6, th2@FRA 12',
'CZE': 'T-72M4 30, T-72M1 89, BVP-2 120, BVP-1 100, AUS:Pandur II 127, OT-90 30, ITA:0 0, ShKH vz. 77 DANA 96, SOV:Mi-35 17, th2@SOV 21',
'SLO': 'CZE:T-72M1 30, CZE:BVP-2 91, CZE:BVP-1 148, Tatrapan 101, Zuzana 19, CZE:ShKH vz. 77 DANA 8, CZE:RM-70 30, SOV:2K12 Kub 4, art1 26, th3@USA 9, th2@SOV 6',
'CRO': 'M-84A4 Snajper 75, SER:BVP M-80 101, FIN:XA-202 126, LOV 15, GER:PzH 2000 12, SOV:2S1 Gvozdika 8, SOV:BM-21 Grad 30, Strijela-10CROA1 9, art1 160, OH-58D 0, USA:OH-58D Kiowa Warrior 16, th2@SOV 16',
'AUS': 'GER:Leopard 2A4 56, Ulan 112, Pandur 71, Pandur II 100, SK-105 Kurassier 0, USA:M109A5 48, th2@USA 9, th1@USA 23',
'SWI': 'GER:Leopard 2A4 134, SWE:CV-9030 186, MOWAG Piranha II APC 346, MOWAG Piranha III APC 330, USA:M113A2 238, MOWAG Piranha I FSV 440, USA:M109A3 133',
'POR': 'GER:Leopard 2A6 37, AUS:Pandur II 188, USA:M113A2 240, Bravia Chaimite 0, USA:M109A5 24, art1 60',
'LEB': 'USA:M48 Patton 90, SOV:T-55A 180, USA:M60A3 10, USA:M2A2 Bradley 32, USA:M113A2 1270, FRA:VAB 110, FRA:Panhard AML 90 55, USA:M109A3 12, SOV:BM-21 Grad 11, art1 200, FRA:SA-342 Gazelle 8, th1@USA 36',
'HEZ': 'SOV:T-72B 30, SOV:T-55A 40, SOV:BMP-1 50, USA:M113 50, SOV:BRDM-2 10, SOV:2S1 Gvozdika 20, SOV:BM-21 Grad 100, art1@SOV 60',
'TUN': 'USA:M60A3 84, AUS:SK-105 Kurassier 48, USA:M113A2 140, TUR:BMC Kirpi 71, ENG:Alvis Saladin 40, ITA:0 0, art1 110, USA:OH-58D Kiowa Warrior 24, th1@USA 45',
'ETH': 'UKR:T-72 0, SOV:T-72B 171, SOV:T-62 50, SOV:T-55A 240, SOV:BMP-1 20, CHI:ZSL92A 0, CHI:ZSD89 60, SOV:BTR-60PB 100, SOV:BRDM-2 100, SOV:2S1 Gvozdika 10, SOV:BM-21 Grad 50, SOV:Pantsir-S1 6, SOV:ZSU-23-4 Shilka 20, art1 460, SOV:Mi-24V 8, th1@SOV 12',
'ERI': 'SOV:T-62 10, SOV:T-55A 260, SOV:BMP-1 15, SOV:BTR-60PB 25, SOV:BRDM-2 40, SOV:2S1 Gvozdika 32, SOV:BM-21 Grad 44, SOV:ZSU-23-4 Shilka 20, art1 130',
'SUD': 'CHI:ZTZ-96 70, SOV:T-72B 70, CHI:Type-59-II 60, SOV:T-55A 305, CHI:Type-62 115, SOV:BMP-2 60, SOV:BMP-1 125, SOV:BTR-80 100, CHI:WZ523 0, CHI:ZSL92A 40, SOV:BRDM-2 90, CHI:Type-63 0, SOV:2S1 Gvozdika 56, SOV:BM-21 Grad 90, CHI:PHZ-89 20, art1 120, SOV:Mi-24P 40, th2@SOV 21',
'SSU': 'SOV:T-72B 80, SOV:BMP-1 30, SOV:BTR-60PB 40, SOV:2S1 Gvozdika 12, SOV:BM-21 Grad 10, art1@SOV 70, SOV:Mi-24V 5, th2@SOV 9',
'UGA': 'SOV:T-90A 44, SOV:T-72B 10, SOV:T-55A 185, SOV:BMP-2 37, ENG:FV101 Scorpion 0, SOV:BTR-60PB 20, SAF:Buffel 0, SOV:PT-76B 20, SOV:BRDM-2 100, SOV:BM-21 Grad 6, art1 240, SOV:Mi-24P 10, th2@SOV 10',
'AGL': 'SOV:T-72B 50, SOV:T-62 50, SOV:T-55A 200, SOV:BMP-2 150, SOV:BMP-1 100, SOV:BTR-80 100, SOV:BTR-60PB 150, SOV:BRDM-2 600, SOV:2S3 Akatsiya 4, SOV:2S7 Pion 12, SOV:2S1 Gvozdika 12, SOV:BM-21 Grad 50, CZE:RM-70 40, SOV:ZSU-23-4 Shilka 20, art1@SOV 550, SOV:Mi-24V 34, th2@SOV 60',
'NIG': 'SOV:T-72B 44, CHI:ZTZ-96 0, SOV:T-55A 100, ENG:Vickers MBT Mk 3 172, FRA:Panhard AML 90 130, ENG:FV101 Scorpion 157, SOV:BRDM-2 0, SWI:MOWAG Piranha I APC 140, SOV:BTR-60PB 40, USA:0 0, ITA:Palmaria 39, SOV:BM-21 Grad 25, SOV:ZSU-23-4 Shilka 30, art1 310, SOV:Mi-35M 9, SOV:Mi-24V 11, th2 20',
'SAF': 'Olifant Mark 1B 60, Olifant Mark 1A 107, Ratel-20 534, Rooikat 82, G6 43, Denel Bateleur 25, art1 72, Rooivalk 11, th3 30, th2 8',
'MEX': 'FRA:AMX-VCI 390, HWK-11 80, DN-V Buffalo 150, DN-III 110, FRA:Panhard ERC 90 120, art1 120, th2@USA 24',
'COL': 'BRA:EE-11 Urutu 56, USA:LAV-25 0, CAN:LAV III 32, USA:M113A2 58, BRA:EE-9 Cascavel 121, art1 120, th2@USA 110, th2@SOV 19, th1@USA 30',
'CHL': 'GER:Leopard 2A4 131, GER:Leopard 1A5 115, GER:Marder 1A3 173, HOL:YPR-765 18, USA:M113A2 300, SWI:MOWAG Piranha I APC 180, USA:M109A5 24, USA:M109A3 24, art1 200, th2@FRA 10',
'PRU': 'SOV:T-55A 165, FRA:AMX-13/105 96, USA:M113A2 120, SOV:BTR-60PB 12, ENG:FV101 Scorpion 0, USA:LAV-25 32, FRA:Mk F3 12, USA:M109A3 12, SOV:BM-21 Grad 22, art1 290, SOV:Mi-24D 16, th2@SOV 40',
'VEN': 'SOV:T-72B 92, FRA:AMX-30B2 81, SOV:BMP-3 123, SOV:BTR-80A 114, FRA:AMX-VCI 25, FRA:AMX-13/105 31, ENG:FV101 Scorpion 78, SOV:2S19 Msta-S 48, FRA:Mk F3 12, SOV:BM-30 Smerch 12, SOV:BM-21 Grad 24, SOV:Pantsir-S1 0, art1 92, SOV:Mi-35M 9, th2@SOV 32, SOV:Mil Mi-26 3',
'CUB': 'SOV:T-62 380, SOV:T-55A 520, SOV:BMP-1 50, SOV:BTR-60PB 300, SOV:BRDM-2 200, SOV:PT-76B 50, C-AP Jupiter 20, C-AP BMP-122 40, SOV:BM-21 Grad 175, SOV:ZSU-23-4 Shilka 60, SOV:2K12 Kub 30, art1 500, SOV:Mi-24D 4, th1@SOV 10',
'BRM': 'SOV:T-72B 50, CHI:Type-59D 25, CHI:Type-69-II 0, CHI:Type-69-III 160, SOV:T-55A 10, CHI:Type-63 105, CHI:ZSL92A 0, CHI:Type-85 250, UKR:BTR-94 0, UKR:BTR-4E Bucephalus 0, SOV:MT-LB 26, SOV:BRDM-2 0, CHI:WZ523 90, SER:Nora B-52 30, CHI:PHZ-89 0, SOV:BM-21 Grad 30, art1 400, SOV:Mi-35P 11, th2@SOV 11',
'CBD': 'SOV:T-55A 200, CHI:Type-59-II 50, SOV:BMP-1 70, SOV:BTR-60PB 200, CHI:Type-62 20, SOV:BRDM-2 0, SOV:BM-21 Grad 100, CHI:Type-81 20, art1 400, th1@SOV 8',
'MON': 'SOV:T-72B 50, SOV:T-55A 370, SOV:BMP-1 310, SOV:BTR-80 60, SOV:BTR-60PB 150, SOV:BRDM-2 120, SOV:BM-21 Grad 130, art1@SOV 300, SOV:Mi-24V 6, th1@SOV 11',
}

# ---- Resto del mundo: efectivos del ejercito de tierra (miles) en 2000 y en 2020. La cantidad de divisiones de MD se multiplica por su cociente.
# Un tercer valor = frontera donde poner las divisiones que en 2000 estaban en tierra ajena (por defecto, la capital).
REST = '''
ABK 5 2.5; AGL 90 100; AIA 3 7 f:SOM; ALB 40 3; ALG 105 110; AST 24.2 29.4; AUS 35 13; BAH .7 1; BAN 120 132; BAR .6 .6; BEL 26.4 8.5; BEN 4.5 6.5
BFA 5.6 6.4; BHR 8.5 6; BHU 5 7; BLR 43.4 16.8; BLZ .9 1.5; BOL 25 22.8; BOS 40 10.5; BOT 8.5 8.5; BRM 325 375; BRU 3.9 4.9; BUL 42.4 17; BUR 40 30
CAM 11.5 23.5; CAN 20.9 22.5; CAR 3 9; CBD 90 75; CDI 6.8 23; CHA 25 27.5; CHL 51 46.4; CNG 8 8; COL 121 223; COM .5 .5; CRO 53 11.3; CUB 45 38
CYP 10 12; CZE 25.2 13; DEN 12.9 8; DJI 8 8; DOM 15 28.7; DRC 40 103; ECU 50 24.8; EGU 1.1 1.1; ELS 15 20.5; ERI 200 200; EST 4 3.8; ETH 352 135
FIJ 3.2 3.2; FIN 24 15.3; FYR 15 8; GAB 3.2 3.2; GAH 5 11.5; GAM .8 .8; GEO 12.6 19; GRE 110 93.5; GUA 29.2 15.6; GUB 6.8 4; GUI 8.5 8.5; GUY 1.4 3
HEZ 12 20; HOL 23.1 15.4; HON 5.5 7.2; HUN 23.4 10.5; IND 230 300; IRE 9.3 7.2; ITA 164.9 99; JAM 2.6 3.9; JOR 90 86; KAC 5 10; KAR 5 6; KAZ 46.8 20
KEN 20 20; KOS 3 2.5; KUW 11 11.5; KYR 6.6 8.5; LAO 25 25.6; LAT 2.4 2.3; LEB 65 56.6; LES 2 2; LIB 14 2; LIT 9.3 12; LUX .9 .4
MAD 18 12.5; MAL 7.4 13; MAU 15 15; MAY 80 80; MEX 144 157; MLD 1 2.5; MLT 1.9 1.9; MLV 9.5 3.3; MLW 5 10.7; MON 7.5 8.9; MOR 175 175; MOZ 5 10; MRT 1.9 2.2
NAM 9 9; NEP 50 96.6; NGR 5.2 5.2; NIC 14 10; NIG 62 100; NRY 14.7 8.3; NZL 4.5 4.5; OMA 31.5 25; PAL 35 30; PAP 3.8 3.3; PAR 14.9 7.4
PHI 73 101; PMR 5 7; POR 25.6 14; PRU 75 47.5; PUN 5 4; QAT 8.5 12; ROM 53 35.5; RWA 49 32; SAF 43 40; SAO .6 .5; SEN 8 11.9; SEY .3 .2
SHA 5 5; SHN 6 10; SIA 190 245; SIE 5 8.5; SIN 50 45; SLO 24 6.2; SLV 9.5 6.2; SML 8 8; SOM 10 19 f:AIA; SOO 3 2; SPR 100 71.4; SRI 95 177
SSU 40 100 f:SUD; SUD 90 100 f:SSU; SUR 1.6 1.4; SWA 3 3; SWE 35 6.9; SWI 28 20; TAJ 6 7.3; TIM 1 2.2; TNZ 30 23; TOG 8.5 8.1; TRI 2 3; TRK 14.5 33; TUN 27 27
UAE 59 44; UGA 40 45; URG 17 13.5; UZB 50 24.5; VEN 34 63; VER 1 1; WAA 20 25; ZAM 20 13.5; ZIM 35 25
'''
# Tope y piso del cociente: MD ya sube o baja mucho a algunos ejercitos.
RATIO = (0.3, 2.2)
# Cociente puesto a mano donde el de los efectivos rompe la escala de MD: guerra ya equilibrada, ejercitos de MD demasiado chicos o demasiado grandes.
FORCED = {'SOM': 2, 'AIA': 1, 'SUD': 1, 'SSU': 1.15, 'ETH': 0.8, 'ERI': 0.9, 'KOS': 3, 'RWA': 0.9, 'UGA': 1, 'DRC': 1.4, 'COL': 1, 'HEZ': 1.4, 'NEP': 1.4, 'ALB': 0.35, 'PAL': 0.8, 'JOR': 0.65, 'BRM': 0.8, 'DEN': 0.5}
# Sin ejercito: no tienen fuerzas de tierra propias, o MD no les da ninguna y son simbolicas.
NOARMY = '''ADO ANT COS DMI FAO GRA GRN HAI HKG HLS ICE KIR LIC MAC MAR MIC MNC NAU PAN PAU SAM SMA SOL STK STL STV TON TUL VAN'''.split()

# ---- Lineas de produccion terrestres (fabricas): solo quienes producen en serie en 2020. tipo o modelo y fabricas.
# inf, cnc, util, lat (antitanque portatil), hat (misil antitanque), aa (antiaereo portatil), art, th: el mejor tipo propio con la tecnologia de 2020.
PROD = {
'USA': 'M1A2 SEPv3 4, M1126 Stryker DVH 2, M2A3 Bradley BUSK III 1, M109A7 Paladin 1, M142 HIMARS 1, AH-64E Guardian 2, th 2, inf 3, cnc 3, util 3, lat 2, aa 1',
'CHI': 'ZTZ-99A 2, ZTZ-96A 2, ZTQ-15 1, ZBD-04A 2, ZBL-08 3, ZSL-10 2, PLZ-05 1, PLZ-07 1, PHL-03 1, HQ-17 1, PGZ-07 1, Z-10 1, Z-19 1, th 2, inf 5, cnc 3, util 3, lat 2, hat 2, aa 2, art 2',
'SOV': 'T-72B3M 2, T-90M Proryv 1, T-80BVM 1, BMP-3 1, BTR-82A 2, BMD-4M 1, 2S19M2 Msta-SM2 1, 9K51M Tornado-G 1, 9K332 Tor-M2 1, 9K317M Buk-M3 1, Pantsir-S1 1, Ka-52 Alligator 1, th 1, inf 3, cnc 1, util 2, hat 1, lat 1, aa 1',
'RAJ': 'T-90S Bhishma 2, BMP-2 Sarath 1, K9 Vajra-T 1, Pinaka 1, inf 3, cnc 1, util 2, art 1, hat 1',
'PAK': 'Al-Khalid I 1, Talha 1, inf 2, util 1, lat 1, aa 1',
'KOR': 'K2 Black Panther 1, K21 1, K9A1 Thunder 1, K239 Chunmoo 1, inf 2, cnc 1, util 1, hat 1, aa 1, th 1',
'NKO': "P'okpoong-ho 1, M-1989 Kok'San 1, KN-09 1, inf 3, util 1, lat 1, art 1",
'TUR': 'BMC Kirpi 2, T-155 Firtina 1, T-122 Sakarya 1, T129 ATAK 1, inf 2, cnc 1, util 2, hat 1',
'PER': 'Karrar 1, Boragh 1, Raad-2 1, Fajr-3 1, inf 2, cnc 1, util 1, hat 1, aa 1',
'ISR': 'Merkava Mk.4M 1, Namer 1, inf 1, cnc 1, hat 1',
'EGY': 'Fahd 1, inf 1, util 1',
'FRA': 'VBMR Griffon 2, CAESAR 1, inf 1, cnc 1, util 1, hat 1, th 1',
'ENG': 'Wildcat AH.1 1, inf 1, cnc 1, util 1, lat 1',
'GER': 'SPz Puma 1, GTK Boxer 1, Leopard 2A7 1, inf 2, cnc 1, util 2',
'ITA': 'Freccia 1, inf 1, util 1, th 1',
'SPR': 'Pizarro ICV 1, inf 1, util 1',
'POL': 'KTO Rosomak 1, AHS Krab 1, Leopard 2PL 1, inf 2, util 1',
'UKR': 'T-64BV obr.2017 1, BTR-4E Bucephalus 1, inf 1, util 1, hat 1',
'SWE': 'inf 1, lat 1, aa 1',
'JAP': 'Type 10 1, Type 16 MCV 1, Type 99 1, inf 1, cnc 1, util 1, th 1, aa 1',
'TAI': 'CM-32 Yunpao 1, inf 1, util 1',
'BRA': 'VBTP-MR Guarani 1, Astros II 1, inf 1, util 1',
'SAF': 'inf 1, util 1',
'SER': 'Nora B-52 1, inf 1',
}

# ---- Mandos. recluta = personajes de MD que en 2000 no estaban; retira = retirados, muertos o fuera del cargo en agosto de 2020;
# nuevos = nombre (F mariscal, G general) rasgo, habilidad. Sin retrato propio en MD: uno generico de su region.
GENERALS = {
'USA': ('', 'tommy_franks Bantz_J_Craddock John_P_Abizaid James_L_Jones_Jr Jose_J_Reyes Eric_K_Shinseki John_M_Keane Vincent_K_Brooks Billy_K_Soloman James_C_King Gregory_B_Gardner Glenn_M_Walters John_Nicholson joseph_dunford Leon_J_LaPorte Gary_J_Volesky James_Mattis Jeffrey_L_Bannister David_Petraeus William_J_Lennox_Jr Kevin_P_Byrnes Paul_T_Mikolashek Timothy_Joseph_Maude Joseph_Keith_Kellogg_Jr James_T_Hill Henry_H_Shelton Dan_K_McNeill Joseph_M_Cosumano Victor_S_Perez Emilio_Diaz_Colon Robert_Neller',
	'James C. McConville F inspirational_leader 4; David H. Berger F infantry_leader 4; Michael X. Garrett G infantry_leader 3; Christopher G. Cavoli G organizer 4; Paul J. LaCamera G commando 3; Kenneth F. McKenzie Jr. G career_officer 4; Stephen J. Townsend G infantry_leader 4; Austin S. Miller G commando 4; Robert P. White G panzer_leader 3; Michael E. Kurilla G paratrooper 3'),
'CHI': ('zhao_zongqi wang_jiaocheng', 'cao_gangchuan liang_guanglie tao_bojun xing_shizhong yu_yongbo zhang_wannian zhang_zhijian chen_bingde chen_shijun dong_wanrui du_tiehuan li_qianyuan liu_dongdong liu_lunxian liu_zhenwu pei_huailiang qian_guoliang qian_shugen tang_tianbiao yang_deqing yuan_shoufang zhang_wentai zhao_keming zong_shunliu fu_bingyao qu_quansheng gao_jindian zhang_xingye chen_xitao huang_cisheng huang_xuelu tan_dongsheng chi_haotian li_xinliang',
	'Zhang Youxia F inspirational_leader 4; Li Zuocheng F infantry_leader 4; Han Weiguo F organizer 4; Li Qiaoming G panzer_leader 4; He Weidong G infantry_leader 3; Liu Zhenli G career_officer 3; Wang Haijiang G trait_mountaineer 3; Lin Xiangyang G infantry_leader 3; Wang Chunning G organizer 3; Xu Qiling G fast_planner 3; Wu Yanan G trait_engineer 3'),
'SOV': ('', 'anatoly_kvashnin igor_sergeyev aleksandr_ivanovich_lentsov',
	'Alexander Dvornikov G aggressive_assaulter 4 Portrait_Alexander_Dvornikov; Andrey Serdyukov G paratrooper 4 Portrait_Andrey_Serdyukov; Alexander Zhuravlyov G panzer_leader 4; Gennady Zhidko G infantry_leader 3; Aleksandr Chaiko G fast_planner 3 Portrait_Aleksandr_Chayko; Mikhail Zusko G infantry_leader 3 Gen_Mikhail_Stepanovich_Zusko; Andrey Kartapolov G old_guard 3 Portrait_Andrey_Kartapolov'),
'RAJ': ('', 'surinder_singh d_soni p_srivastava p_hariz praveen_bakshi r_nimborkar sarath_chand',
	'Bipin Rawat F infantry_leader 4; M. M. Naravane F organizer 4; Yogesh Kumar Joshi G trait_mountaineer 4; Anil Chauhan G infantry_leader 3; Satinder Kumar Saini G organizer 3; R. P. Singh G panzer_leader 3; Harinder Singh G trait_mountaineer 3; B. S. Raju G commando 3'),
'PAK': ('', 'aamer_riaz hidayat_rahman ikramul_haq naveed_mukhtar',
	'Qamar Javed Bajwa F infantry_leader 4; Nadeem Raza F panzer_leader 4; Sahir Shamshad Mirza G organizer 3; Azhar Abbas G infantry_leader 3; Faiz Hameed G trickster 3; Nauman Mahmood G trait_mountaineer 3; Asim Munir G infantry_leader 3'),
'KOR': ('', 'chung_kyungseok kim_yeongsik han_giho chun_yunggu na_sangwoong',
	'Park Han-ki F organizer 4; Suh Wook F infantry_leader 4; Choi Byung-hyuk G organizer 3; Nam Yeong-shin G commando 3; Hwang In-kwon G infantry_leader 3; Lee Seung-do G infantry_leader 3'),
'NKO': ('', 'hwang_so ri_su pak_sik', 'Pak Jong Chon F artillery_leader 4; Ri Pyong Chol F career_officer 3; Kim Jong Gwan F organizer 3; Kim Su Gil G old_guard 3; Kwak Chang Sik G infantry_leader 3; Rim Kwang Il G trickster 3'),
'TUR': ('musa_avsever', 'abdullah_recep galip_mendi izzet_cetingoz erdal_ozturk abidin_unal',
	'Yaşar Güler F organizer 4; Ümit Dündar F infantry_leader 4; Metin Gürak G career_officer 3; Sinan Yayla G commando 4; Selçuk Bayraktaroğlu G infantry_leader 3; Şeref Öngay G panzer_leader 3'),
'PER': ('', 'mohammad_jafari qasem_soleimani ataollah_salehi alireza_asgari houshang_samadi',
	'Mohammad Bagheri F organizer 4; Hossein Salami F inspirational_leader 3; Abdolrahim Mousavi F infantry_leader 4; Esmail Qaani G commando 3; Gholam Ali Rashid G career_officer 3'),
'ISR': ('', 'gadi_eizenkot eyal_eizenberg yossi_bachar', 'Aviv Kochavi F organizer 4; Eyal Zamir G panzer_leader 4; Herzi Halevi G paratrooper 4; Yoel Strick G infantry_leader 3; Nadav Padan G commando 3'),
'SAU': ('', 'khalid_saud abdulrahman_banyan mansour_turki', 'Fayyadh Al Ruwaili F organizer 3; Fahd bin Turki Al Saud F paratrooper 3; Fahd Al Mutair G infantry_leader 2; Mutlaq Al Azima G infantry_leader 2'),
'EGY': ('', 'kristyan_al_ronalhdo', 'Mohamed Zaki F paratrooper 3; Mohamed Farid Hegazy F infantry_leader 3; Osama Askar G organizer 3; Ahmed Khaled G infantry_leader 3'),
'FRA': ('', 'bernard_thorette bruno_cuche jean_bosser elrick_irastorza bertrand_madoux jean_kelche herve_bizeul Jean_Louis_Georgelin Henri_Bentegeat Jean_Pierre_Meyer Pierre_Garrigou_Grandchamp Pierre_de_Villiers',
	'Vincent Guionie G infantry_leader 3; Marc Conruyt G commando 3; Éric Bellot des Minières G paratrooper 3; Bernard Barrera G infantry_leader 3'),
'ENG': ('', 'michael_walker timothy_granville_chapman john_reith kevin_odonoghue christopher_deverell peter_wall rupert_smith graeme_lamb jonathon_riley adrian_bradshaw robin_brims richard_cripwell',
	'Nick Carter F organizer 4; Mark Carleton-Smith F commando 4; Ivan Jones G infantry_leader 3; Tim Radford G career_officer 3'),
'GER': ('eberhard_zorn jorg_see', 'Rudiger_Drews klaus_reinhardt Rainer_Schuwirth Gotz_Gliemeroth hans_otto_budde Roland_Kather Heinrich_Fischer Manfred_Dietrich Christian_Trull Kersten_Lahl',
	'Alfons Mais F panzer_leader 4 Portrait_Alfons_Mais; Jörg Vollmer G infantry_leader 4 Portrait_Jörg_Vollmer; Johann Langenegger G infantry_leader 3 Johann_Langenegger; Frank Leidenberger G organizer 3 Frank_leidenberger'),
'POL': ('', 'bronsilaw_kwiatkowski franczisek_gagor leszek_surawski roman_polko janusz_adamczak', 'Rajmund Andrzejczak F panzer_leader 4; Jarosław Mika G infantry_leader 3; Tomasz Piotrowski G organizer 3; Wiesław Kukuła G commando 3; Jarosław Gromadziński G infantry_leader 3'),
'UKR': ('ruslan_khomchak serhii_naiev volodymyr_kravchenko yurii_sodol hryhorii_halahan mykola_balan serhii_deineko kyrylo_budanov serhii_bessarab mykhailo_drapatyi',
	'petro_shuliak mykola_petruk valerii_frolov ivan_svyda hennadii_vorobiov viktor_strelnykov volodymyr_tkachov serhii_chernilevskyi volodymyr_mozharovskyi viacheslav_zabolotnyi mykola_tsytsiurskyi viktor_myshakovskyi ihor_bocharov yurii_boryskin viktor_kaliniuk serhii_onyshchenko anatolii_chapovskyi viktor_muzhenko', ''),
'DPR': ('', 'vladimir_kononov mikhail_tolstykh', 'Denis Sinenkov F infantry_leader 3; Artyom Zhoga G commando 3'),
'LPR': ('', 'aleksey_mozgovoy alexander_bednov pavel_dryomov', 'Yan Leshchenko F infantry_leader 3; Andrey Marochko G career_officer 2'),
'JAP': ('', 'takayuki_onozuka goro_matsumura kiyoshi_ogawa ryoichi_oriki eiji_kimizuka yoshifumi_hibako yuji_fujinawa hajime_massaki', 'Goro Yuasa F infantry_leader 4; Toshikazu Yamane G organizer 3; Yuichi Togashi G infantry_leader 3'),
'TAI': ('', 'xie_jian_dong chen_zhen_xiang huo_shou_ye tang_yao_ming zhu_kai_sheng hu_zhen_pu wang_xing_li wang_xin_long chen_guo_xiang', 'Chen Pao-yu F infantry_leader 3; Hsu Yen-pu G organizer 3; Liu Chih-pin G trait_engineer 3'),
'VIE': ('', '', 'Phan Văn Giang F infantry_leader 4; Nguyễn Tân Cương G infantry_leader 3; Trịnh Văn Quyết G organizer 3'),
'BRA': ('', 'gleuber_vieira francisco_roberto_de_albuquerque enzo_peri', 'Edson Leal Pujol F infantry_leader 3; Paulo Sérgio Nogueira G organizer 3; Marco Antônio Freire Gomes G commando 3'),
'ARG': ('', '', 'Agustín Humberto Cejas F career_officer 3; Juan Martín Paleo G infantry_leader 3; Justo Francisco Treviranus G organizer 2'),
'SYR': ('suheil_hassan ghassan_jaoudat_ismail', 'ali_aslan dawoud_rajiha fahd_frej', 'Salim Harba G infantry_leader 3; Zaid Saleh G panzer_leader 3'),
'LBA': ('GNA_mohammad_ali_al_haddad GNA_osama_al_juwaili GNA_belgasim_al_abaj', 'abu_bakr_yunis_jabr hasan_al_kabir_al_gaddafi ahmed_oun abdul_fatah_younis', ''),
'YEM': ('', '', 'Sagheer Hamoud bin Aziz F infantry_leader 3; Abu Zaraa al-Mahrami G desert_fox 3'),
'HOU': ('abu_ali_abdullah_al_hakem_al_houthi abdul_karim_al_houthi abdullah_al_ruzami saleh_mesfer_alshaer', '', 'Yousef al-Madani G ambusher 3'),
'AFG': ('murad_ali_murad farid_ahmadi abdul_rashid_dostum_2017', 'ahmed_shah_massoud mohammad_daud_daud', 'Yasin Zia F career_officer 3; Haibatullah Alizai G commando 3'),
'TAL': ('Sirajuddin_Haqqani Yahya_Haqqani Abdul_Aziz_Haqqani Mohammad_Yaqoob Qari_Fasihuddin Hamdullah_Mukhlis', 'Jalaluddin_Haqqani Mullah_Dadullah', ''),
'ARM': ('', 'movses_hakobyan gurgen_dalibaltyan manvel_grigoryan arkady_ter_tadevosyan mikael_harutyunyan', 'Onik Gasparyan F infantry_leader 3; Tiran Khachatryan G commando 4; Grigory Khachaturov G hill_fighter 3'),
'AZE': ('', '', 'Hikmat Mirzayev G commando 4; Mais Barkhudarov G infantry_leader 4; Karam Mustafayev G panzer_leader 3'),
'NKR': ('', 'movses_hakobyan yuri_khatchaturov seyran_ohanyan', 'Jalal Harutyunyan F hill_fighter 4; Mikael Arzumanyan G infantry_leader 3'),
'IRQ': ('', 'izzat_ibrahim_al_douri sultan_hashim_ahmad_al_tai maher_abd_al_rashid ali_hassan_al_majid', 'Abdul Amir Yarallah F infantry_leader 4; Abdul-Wahab al-Saadi G commando 4; Abdul Amir al-Shammari G organizer 3'),
'KUR': ('sirwan_barzani', '', 'Jamal Mohammed Eminki F career_officer 3'),
'SER': ('milan_mojsilovic', 'nebojsa_pavkovic dragan_paskas zeljko_raznatovic', 'Milosav Simović G infantry_leader 3'),
'AST': ('', 'david_hurley peter_cosgrove peter_leahy kenneth_gillespie jim_molan', 'Angus Campbell F commando 4; Rick Burr G infantry_leader 3; Greg Bilton G organizer 3'),
'CAN': ('', 'alain_guimond', 'Jonathan Vance F infantry_leader 3; Wayne Eyre G infantry_leader 3'),
'ITA': ('', 'cosimo_darrigo giovanni_ridinò', 'Enzo Vecciarelli F organizer 3; Salvatore Farina G infantry_leader 3'),
'GRE': ('charalampos_lalousis', 'georgios_antonakopoulos', 'Konstantinos Floros F career_officer 4'),
'FIN': ('', 'seppo_toivonen jarmo_lindberg', ''),
'NRY': ('', 'harald_sunde', 'Eirik Kristoffersen F commando 4'),
'SWE': ('micael_byden michael_claesson', 'sverker_goransson', ''),
'IND': ('', 'ryamizard_ryacudu tubagus_hasanuddin', 'Andika Perkasa F commando 4; Eko Margiyono G commando 3'),
'SIA': ('', 'surayud_chulanont sonthi_boonyaratglin', ''),
'LEB': ('joseph_aoun', 'michel_suleiman francois_al_hajj mustafa_hamdan', ''),
'HEZ': ('', 'qasem_soleimani imad_mugniyeh mustafa_badreddine mohammad_jafari', ''),
'ETH': ('', 'tsadkan_gebretensay', 'Adem Mohammed F career_officer 3; Birhanu Jula G infantry_leader 3; Abebaw Tadesse G infantry_leader 3'),
}
REGION = {'europe': 'FRA ENG GER POL ITA GRE NRY USA CAN AST SER'.split(), 'russia': 'SOV UKR DPR LPR ARM NKR AZE'.split(), 'india': 'RAJ PAK'.split(), 'japan': ['JAP'], 'asia': 'CHI KOR NKO TAI VIE IND'.split(),
	'latin_america': 'BRA ARG'.split(), 'africa': ['ETH'], 'middle_east': 'TUR PER ISR SAU EGY SYR YEM HOU AFG IRQ KUR LBA'.split()}

# ---- Equilibrio de los frentes que ya andaban (efectivos equipados de las dos partes con MDR_2020_*, en miles): el cociente no se puede mover mas de un 25 %.
FRONTS = [('AFG', 'TAL', 19.0, 10.2), ('SOM', 'AIA', 2.4, 1.65), ('LBA', 'HOR', 6.6, 6.8), ('YEM', 'HOU', 24.0, 7.4)]
FRONT_TOL = 0.25
# Acceso militar que falta en MD para los despliegues (duenio del territorio, quien entra). El resto ya lo tiene, o es aliado o subdito.
ACCESS = [('EST', 'ENG'), ('LIT', 'GER'), ('POL', 'USA'), ('GER', 'USA'), ('ITA', 'USA')]
# Reserva de material liviano del deposito, como parte de lo que usan las divisiones. Donde MD tenia mas en 2000, queda lo de MD escalado.
RESERVE = 0.4
# Fusiles viejos de mas: en la primera hora la guarnicion de Badajshan se lleva los 3.580 de Tayikistan y una division de Guinea-Bisau completa
# los suyos con los 434 del deposito (visto en el guardado del 1 de septiembre de 2020): sin esto el deposito arranca en 0.
OLD_GUNS = {'TAJ': 13700, 'GUB': 670}    # TAJ: con 4130 seguia en 0 (partida del 24 de diciembre, 17:57)
# Hombres de mas para la reserva nacional: con sus aviones y divisiones pasaban lo reclutable y el juego disolvia el ejercito en la primera noche
# (0 divisiones desde el dia 1 en las tres partidas de 2020; en Luxemburgo pesan los 16 AWACS de la OTAN).
MEN = {'QAT': 23000, 'LUX': 3700}
RESERVE_BY = {'NKO': 0.8, 'ISR': 0.8, 'SOV': 1.0, 'UKR': 0.7, 'FIN': 3.0, 'SWI': 2.0, 'SIN': 1.5, 'TAL': 0.2, 'HOU': 0.3, 'NUS': 0.3, 'ROJ': 0.3}

# =====================================================================================================================================
# LECTURA DE MILLENNIUM DAWN Y DEL MOD
# =====================================================================================================================================
err, warn = [], []
def raw_text(f): return open(f, encoding='utf-8-sig', errors='replace').read()
def clean(s): return re.sub(r'#[^\n]*', '', s)
def parse(s):
	tk = re.findall(r'"(?:\\.|[^"\\])*"|[{}=<>]|[^\s{}=<>"]+', clean(s)); i = 0
	def blk():
		nonlocal i
		out = []
		while i < len(tk) and tk[i] != '}':
			k = tk[i]; i += 1
			if i < len(tk) and tk[i] in '=<>':
				i += 1
				if tk[i] == '{': i += 1; v = blk(); i += 1
				else: v = tk[i]; i += 1
				out.append((k, v))
			elif k == '{': v = blk(); i += 1; out.append((None, v))
			else: out.append((k, None))
		return out
	return blk()
def q(s): return s[1:-1] if s and len(s) > 1 and s[0] == s[-1] == '"' else s or ''   # inner \" stay escaped
def walk(b, key, ctx=()):
	for k, v in b:
		if k == key: yield v, ctx
		elif isinstance(v, list): yield from walk(v, key, ctx + (k,))
def files(rel):
	"""Our copy of a file wins over Millennium Dawn's, as in the game."""
	out = {os.path.basename(f): f for f in glob.glob(f'{MD}/{rel}/*.txt')}
	out.update({os.path.basename(f): f for f in glob.glob(f'{MOD}/{rel}/*.txt')})
	return list(out.values())

if not os.path.isdir(MD): sys.exit('No encuentro Millennium Dawn en ' + MD)
TAGS = {t for f in files('common/country_tags') for t in re.findall(r'^\s*(\w{3})\s*=', clean(raw_text(f)), re.M)}

# States with their owner on 17 August 2020 (our dated blocks come last in the file).
OWNER, STATE_PROVS, STATE_VP, STATE_POP, PROV = {}, {}, {}, {}, {}
SEA = set()
for l in open(MOD + '/map/definition.csv', encoding='latin-1'):
	c = l.split(';')
	if c[0].isdigit() and c[4] != 'land': SEA.add(int(c[0]))
for f in files('history/states'):
	if not re.match(r'\d', os.path.basename(f)): continue
	t = clean(raw_text(f)); i = int(re.search(r'\bid\s*=\s*(\d+)', t)[1]); o = re.findall(r'(?<!\w)owner\s*=\s*(\w+)', t)
	provs = [int(p) for p in re.search(r'\bprovinces\s*=\s*\{([^}]*)\}', t)[1].split()]
	if not o: continue
	OWNER[i] = o[-1]; STATE_PROVS[i] = [p for p in provs if p not in SEA]
	STATE_VP[i] = [p for v, p in sorted(((float(b), int(a)) for a, b in re.findall(r'victory_points\s*=\s*\{\s*(\d+)\s+([\d.]+)', t)), reverse=True) if p in STATE_PROVS[i]]
	STATE_POP[i] = float((re.search(r'\bmanpower\s*=\s*([\d.]+)', t) or [0, 0])[1])
	for p in STATE_PROVS[i]: PROV[p] = i
WORLD = sorted(set(OWNER.values()))
def owner_of(p): return OWNER.get(PROV.get(p))

HIST = {}
for f in files('history/countries'): HIST[os.path.basename(f)[:3]] = f
from fuera_2020 import alive
HTEXT = {t: clean(alive(raw_text(HIST[t]))) for t in WORLD}
def capital(t):
	c = re.findall(r'(?:set_capital\s*=\s*\{\s*state\s*=\s*|(?<!\w)capital\s*=\s*)(\d+)', HTEXT[t]); return int(c[-1])
def state_spots(i): return STATE_VP[i] or STATE_PROVS[i][:1]

# Provinces that touch a foreign country, from the map image.
_touch = None
def front(t, enemy):
	global _touch
	if _touch is None:
		import numpy as np
		from PIL import Image
		Image.MAX_IMAGE_PIXELS = None
		lut = np.zeros(1 << 24, np.int32)
		for l in open(MOD + '/map/definition.csv', encoding='latin-1'):
			c = l.split(';')
			if c[0].isdigit() and int(c[0]) in PROV: lut[int(c[1]) << 16 | int(c[2]) << 8 | int(c[3])] = int(c[0])
		im = np.asarray(Image.open(MOD + '/map/provinces.bmp').convert('RGB')).astype(np.int32)
		ids = lut[im[..., 0] << 16 | im[..., 1] << 8 | im[..., 2]]; del im
		_touch = defaultdict(set)
		for x, y in ((ids[:-1], ids[1:]), (ids[:, :-1], ids[:, 1:])):
			m = (x != y) & (x > 0) & (y > 0)
			for a, b in np.unique(np.stack([x[m], y[m]], 1), axis=0).tolist():
				_touch[owner_of(a), owner_of(b)].add(a); _touch[owner_of(b), owner_of(a)].add(b)
	return sorted(_touch[t, enemy])

# Battalions and companies.
UNIT = {}
for f in files('common/units'):
	for k, v in parse(raw_text(f)):
		if k != 'sub_units': continue
		for n, b in v:
			if isinstance(b, list): d = dict(b); UNIT[n] = dict(mp=float(d.get('manpower') or 0), need={a: int(float(c)) for a, c in d.get('need') or []}, group=d.get('group'))
NAME_GROUPS = {g for f in files('common/units/names_divisions') for g in re.findall(r'^(\w+)\s*=\s*\{', clean(raw_text(f)), re.M)}

# Equipment types, what enables them, and the modules of each technology.
EQUIP = {}   # type -> archetype
for f in files('common/units/equipment'):
	for k, v in parse(raw_text(f)):
		if k != 'equipments': continue
		for n, b in v:
			if isinstance(b, list): EQUIP[n] = q(dict(b).get('archetype'))
ENABLE = defaultdict(set)
for f in files('common/technologies'):
	for k, v in parse(raw_text(f)):
		if k != 'technologies': continue
		for n, b in v:
			if not isinstance(b, list): continue
			for key in ('enable_equipments', 'enable_equipment_modules'):
				for l, _ in walk(b, key):
					for x, _ in l: ENABLE[x].add(n)
TECH = json.load(open(MOD + '/herramientas/historia_2020_tech.json', encoding='utf-8'))
HAVE = {}
def techs(t):
	if t not in HAVE:
		txt = (HTEXT[t] if t in HTEXT else '') + TECH.get(t, '')
		HAVE[t] = set(re.findall(r'(\w+)\s*=\s*1\b', ' '.join(re.findall(r'set_technology\s*=\s*\{([^}]*)\}', txt))))
	return HAVE[t]
def can_make(t, x): return bool(ENABLE.get(x, set()) & techs(t))
MODULE = {}
for f in files('common/units/equipment/modules'):
	for k, v in parse(raw_text(f)):
		if k != 'equipment_modules': continue
		for n, b in v:
			if isinstance(b, list): MODULE[n] = dict((a, c) for a, c in b)

# ---- Designs that already exist: tag -> name -> (type, modules, whole block). Only the ones of No Step Back.
ARCH = {'medium_tank_chassis': 'MBT', 'medium_tank_flame_chassis': 'IFV', 'medium_tank_amphibious_chassis': 'APC', 'medium_tank_destroyer_chassis': 'REC', 'medium_tank_artillery_chassis': 'SPG',
	'medium_tank_rocket_chassis': 'MLR', 'medium_tank_aa_chassis': 'SPAA', 'heavy_tank_chassis': 'AH', 'heavy_tank_amphibious_chassis': 'TH'}
def arch(ty):
	if ty.startswith('transport_helicopter_'): return 'heavy_tank_amphibious_chassis'
	m = re.fullmatch(r'(\w+_chassis)_\d+', ty)
	if m and m[1] in ARCH: return m[1]
	return EQUIP.get(ty)
VAR = defaultdict(dict)
usa_fx = {}
for f in glob.glob(MD + '/common/scripted_effects/99_USA_main*.txt'):
	for k, v in parse(raw_text(f)):
		if isinstance(v, list) and k and k.endswith('_variants'): usa_fx[k] = [x for x, _ in walk(v, 'create_equipment_variant')]
for t in WORLD:
	p = parse(raw_text(glob.glob(f'{MD}/history/countries/{t} - *.txt')[0])); found = [x for x, _ in walk(p, 'create_equipment_variant')]
	if t == 'USA': found += usa_fx['USA_create_nsb_land_variants']
	for v in found:
		d = dict(v); n = q(d['name'])
		if (re.search(r'_chassis_\d+$', d['type']) or d['type'].startswith('transport_helicopter_')) and n not in VAR[t]: VAR[t][n] = (d['type'], OrderedDict(d['modules']) if d.get('modules') else None, v)

_fam = {}
def family(m): return _fam.get(m) or _fam.setdefault(m, _family(m))
def _family(m): return re.sub(r'\d+', '#', m)
def gen(m): return tuple(int(x) for x in re.findall(r'\d+', m))
def upgrade(tag, m):
	"""Newest module of the same family, category and restrictions the maker can build in 2020."""
	if m not in MODULE: return m
	a, best = MODULE[m], m
	for x, b in MODULE.items():
		if family(x) == family(m) and gen(x) > gen(best) and b.get('category') == a.get('category') and can_make(tag, x) and all(b.get(k) == a.get(k) for k in ('forbid_equipment_type', 'allowed_module_categories', 'forbid_module_categories')): best = x
	return best
def buildable(tag, m):
	"""NERA armour and auxiliary engines need a special project: without it, the best composite armour of the country, or an empty slot."""
	if m == 'empty' or m not in ENABLE or can_make(tag, m): return m
	if m.startswith('nera_armor'): return next((x for x in (f'tank_composite_armor_gen{g}' for g in range(6, 0, -1)) if can_make(tag, x)), m)
	return 'empty' if m.startswith('tank_aux_engine') else m
DESIGN_LINES = defaultdict(list); NEW_DESIGN = set()
for l in DESIGNS.strip().split('\n'):
	m = re.fullmatch(r'(\w{3}): (.+?) < (?:([A-Z]{3}):)?(.+?)(?: > (\w+))?', l)
	if not m: err.append('DESIGNS mal escrito: ' + l); continue
	t, name, pt, parent, ty = m.groups(); pt = pt or t
	if parent not in VAR[pt]: err.append(f'DESIGNS {t} {name}: {pt} no tiene {parent}'); continue
	if name in VAR[t]: err.append(f'DESIGNS {t} {name}: ya existe en Millennium Dawn'); continue
	oty, mods, blk = VAR[pt][parent]; ty = ty or oty; d = dict(blk)
	if arch(ty) != arch(oty) or ty not in EQUIP: err.append(f'DESIGNS {t} {name}: casco {ty} incompatible')
	if not can_make(t, ty): err.append(f'DESIGNS {t} {name}: sin tecnologia para {ty}')
	up = OrderedDict((s, buildable(t, upgrade(t, x))) for s, x in mods.items())
	for x in up.values():
		if x != 'empty' and x not in MODULE: err.append(f'DESIGNS {t} {name}: pieza {x} no existe')
	ups = d.get('upgrades') if isinstance(d.get('upgrades'), list) else []
	ln = ['create_equipment_variant = {', f'\tname = "{name}"', f'\ttype = {ty}', '\tmodules = {'] + [f'\t\t{s} = {x}' for s, x in up.items()] + ['\t}']
	if ups: ln += ['\tupgrades = { ' + ' '.join(f'{a} = {b}' for a, b in ups) + ' }']
	for k in ('icon', 'model') + (('design_team',) if pt == t else ()):
		if d.get(k): ln.append(f'\t{k} = {d[k]}')
	DESIGN_LINES[t] += ln + ['}']; VAR[t][name] = (ty, up, None); NEW_DESIGN.add((t, name))

# ---- Without No Step Back the chassis become Millennium Dawn's plain equipment.
FLAT = {'MBT': ('MBT_%d', (1, 3, 4, 5)), 'IFV': ('IFV_%d', (1, 3, 4, 5)), 'APC': ('APC_%d', (1, 3, 4, 5)), 'REC': ('Rec_tank_%d', (0, 1, 2, 3)), 'SPG': ('SP_arty_%d', (0, 1, 2, 2)),
	'MLR': ('SP_R_arty_%d', (0, 1, 2, 2)), 'SPAA': ('SP_Anti_Air_%d', (0, 1, 2, 2)), 'AH': ('attack_helicopter_%d', (1, 2, 2, 4))}
def flat(ty):
	m = re.fullmatch(r'(\w+_chassis)_(\d+)', ty)
	if not m or m[1] not in ARCH or ARCH[m[1]] == 'TH': return ty
	f, g = FLAT[ARCH[m[1]]]; r = f % g[min(int(m[2]), 3)]
	assert r in EQUIP, r
	return r

LIGHT = {'inf': ('infantry_weapons_%d', 'infantry_weapons_type'), 'lat': ('Anti_tank_%d', 'L_AT_Equipment'), 'hat': ('Heavy_Anti_tank_%d', 'H_AT_Equipment'), 'aa': ('Anti_Air_%d', 'AA_Equipment'),
	'cnc': ('cnc_equipment_%d', 'cnc_equipment_type'), 'util': ('util_vehicle_%d', 'util_vehicle_type'), 'hutil': ('heavy_util_vehicle_%d', 'heavy_util_vehicle_type'),
	'art': ('artillery_%d', 'artillery_equipment'), 'th': ('transport_helicopter_%d', 'heavy_tank_amphibious_chassis')}
LIGHT_ARCH = {a: k for k, (_, a) in LIGHT.items() if k not in ('art', 'th')}
def best_level(t, k):
	f = LIGHT[k][0]; l = [n for n in range(13) if f % n in EQUIP and can_make(t, f % n)]
	return max(l) if l else (0 if k == 'aa' else 1)

def model(tag, s):
	"""'T-90A', 'SOV:T-90A' or 'art1@SOV' -> (type, maker, design name or None)."""
	m = re.fullmatch(r'(art|th)(\d)(?:@(\w{3}))?', s)
	if m:
		mk = m[3] or tag; ty = LIGHT[m[1]][0] % int(m[2])
		if ty not in EQUIP: err.append(f'{tag}: equipo {ty} no existe'); return None
		if not can_make(mk, ty) and int(m[2]) > 1: warn.append(f'{tag}: {mk} no tiene en 2020 la tecnologia de {ty} ({s})')
		return ty, mk, None
	m = re.fullmatch(r'(?:([A-Z]{3}):)?(.+)', s); mk, n = m[1] or tag, m[2]
	if mk not in WORLD: err.append(f'{tag}: fabricante {mk} no existe en 2020 ({s})'); return None
	if n not in VAR[mk]: err.append(f'{tag}: {mk} no tiene el modelo {n}'); return None
	return VAR[mk][n][0], mk, n

# ---- Armies of Millennium Dawn.
def close_of(s, i):
	d = 1
	while d:
		c = s[i]
		if c == '#': i = s.index('\n', i); continue
		if c == '"': i = s.index('"', i + 1)
		d += (c == '{') - (c == '}'); i += 1
	return i
def base_name(t):
	if t in BASE: return BASE[t]
	h = clean(raw_text(glob.glob(f'{MD}/history/countries/{t} - *.txt')[0]))
	l = [x for x in re.findall(r'\b(?:set_)?oob\s*=\s*"?(\w+)', h) if os.path.exists(f'{MD}/history/units/{x}.txt')]
	return l[0] if l else None
class Base:
	def __init__(self, name):
		self.tpl, self.raw, self.group, self.div, self.pool = OrderedDict(), OrderedDict(), {}, [], Counter()
		if not name: return
		raw = raw_text(f'{MD}/history/units/{name}.txt').replace('\r\n', '\n')
		for m in re.finditer(r'(?m)^[ \t]*division_template\s*=\s*\{', raw):
			b = raw[m.start():close_of(raw, m.end())]; d = dict(parse(b)[0][1]); n = q(d['name'])
			if n in self.tpl: continue
			self.raw[n] = b.strip(); self.group[n] = d.get('division_names_group')
			self.tpl[n] = [u for s in ('regiments', 'regimental_support', 'support') for u, _ in (d.get(s) if isinstance(d.get(s), list) else [])]
		for k, v in parse(raw):
			if k == 'units':
				for a, b in v:
					if a == 'division' and isinstance(b, list): self.div.append(b)
			for d, _ in walk([(k, v)], 'add_equipment_to_stockpile'):
				d = dict(d)
				if d.get('type'): self.pool[d['type'], q(d.get('producer')), q(d.get('variant_name'))] += float(d.get('amount') or 0)
		for b in self.div:
			for a, v in b:
				if a == 'force_equipment_variants':
					for ty, w in v:
						w = dict(w); self.pool[ty, q(w.get('owner')), q(w.get('version_name'))] += float(w.get('amount') or 0)
# Stock that MD's own 2000 history adds outside the battle file: it is also there in 2020 (only with No Step Back).
def hist_stock(t):
	out = Counter()
	for v, ctx in walk(parse(raw_text(glob.glob(f'{MD}/history/countries/{t} - *.txt')[0])), 'add_equipment_to_stockpile'):
		d = dict(v); n = q(d.get('variant_name')); mk = q(d.get('producer')) or t
		if arch(d['type']) and 'else' not in ctx: out[d['type'], mk, n] += int(float(d['amount']))
	return out

# =====================================================================================================================================
# ARMADO DE CADA PAIS
# =====================================================================================================================================
def ordinal(n): return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"
def template_text(name, spec):
	reg, rs, sup = spec; L = ['division_template = {', f'\tname = "{name}"', '\tregiments = {']; units = []
	def add(u, x, y):
		if u not in UNIT: err.append(f'plantilla {name}: {u} no existe')
		L.append(f'\t\t{u} = {{ x = {x} y = {y} }}'); units.append(u)
	cols = [c for c in reg.split('/')]
	if len(cols) > 5: err.append(f'plantilla {name}: mas de 5 columnas')
	for x, c in enumerate(cols):
		u, _, n = c.strip().partition('*'); n = int(n or 1)
		if n > 5: err.append(f'plantilla {name}: columna de {n}')
		for y in range(n): add(u, x, y)
	L.append('\t}')
	if rs.strip():
		L.append('\tregimental_support = {')
		if len(rs.split('/')) > len(cols): err.append(f'plantilla {name}: apoyo sin regimiento')
		for x, u in enumerate(rs.split('/')): add(u.strip(), x, 0)
		L.append('\t}')
	if sup.strip():
		L.append('\tsupport = {')
		for y, u in enumerate(sup.split(',')): add(u.strip(), 0, y)
		if len(sup.split(',')) > 5: err.append(f'plantilla {name}: mas de 5 apoyos')
		L.append('\t}')
	return '\n'.join(L + ['}']), units
NEWTPL = {n: template_text(n, s) for n, s in TPL.items()}

fac = raw_text(MOD + '/herramientas/facciones_2020.py')
ALLIES = [set((m[1] + ' ' + m[2]).split()) for m in re.finditer(r"\('(\w{3})', 'faction_template_\w+', '([A-Z ]+)'", fac)]
def has_access(t, host):
	if any(t in a and host in a for a in ALLIES) or (host, t) in ACCESS: return True
	if host not in HTEXT: return False
	a, b = HTEXT[t], HTEXT[host]
	return bool(re.search(rf'country\s*=\s*{host}\s+relation\s*=\s*military_access', a) or re.search(rf'give_military_access\s*=\s*{t}\b', b) or re.search(rf'target\s*=\s*{host}\s+autonomy_state', a + b))
for h, t in ACCESS:
	if h not in WORLD or t not in WORLD: err.append(f'ACCESS {h}-{t}: etiqueta inexistente')

def places(t, spec, base_locs):
	out = []
	for tok in spec.split():
		k = 1
		if '*' in tok: tok, k = tok.split('*'); k = int(k)
		if tok == 'md': l = [p for p in base_locs if owner_of(p) == t] or state_spots(capital(t))
		elif tok == 'cap': l = state_spots(capital(t))
		elif tok.startswith('f:'):
			l = front(t, tok[2:])
			if not l: err.append(f'{t}: no toca a {tok[2:]}'); continue
		elif tok.startswith('x:'):
			host, _, s = tok[2:].partition('/')
			if host not in WORLD: err.append(f'{t}: {host} no existe'); continue
			i = int(s) if s else capital(host)
			if OWNER.get(i) != host: err.append(f'{t}: el estado {i} no es de {host}'); continue
			if not has_access(t, host): err.append(f'{t}: sin acceso militar a {host}')
			l = state_spots(i)[:1]
		elif tok.startswith('p'):
			l = [int(tok[1:])]
			if owner_of(l[0]) != t: err.append(f'{t}: la provincia {l[0]} no es suya')
		else:
			if OWNER.get(int(tok)) != t: err.append(f'{t}: el estado {tok} no es suyo (es de {OWNER.get(int(tok))})'); continue
			l = state_spots(int(tok))
		out.append((l, k, tok))
	return out
def spread(pl, n, cnt):
	"""n places, going round the list; a front is walked evenly from end to end."""
	seq = [e for e in pl for _ in range(e[1])] or [([0], 1, '')]; tot = Counter(); res = []
	picks = [seq[i % len(seq)] for i in range(n)]
	for e in picks: tot[e[2]] += 1
	seen = Counter()
	for l, _, tok in picks:
		if tok.startswith('f:'):
			key = tok; i = cnt[key]; cnt[key] += 1; res.append(l[(i * 7 if len(l) % 7 else i * 5) % len(l)])
		else: i = cnt[tok]; cnt[tok] += 1; res.append(l[i % len(l)] if tok != 'md' else l[i % len(l)])
	return res

DEFAULT_MODEL = {'medium_tank_chassis': 'SOV:T-55A', 'medium_tank_flame_chassis': 'SOV:BMP-1', 'medium_tank_amphibious_chassis': 'SOV:BTR-60PB', 'medium_tank_destroyer_chassis': 'SOV:BRDM-2', 'medium_tank_artillery_chassis': 'SOV:2S1 Gvozdika',
	'medium_tank_rocket_chassis': 'SOV:BM-21 Grad', 'medium_tank_aa_chassis': 'SOV:ZSU-23-4 Shilka', 'heavy_tank_chassis': 'SOV:Mi-24D', 'heavy_tank_amphibious_chassis': 'th1@SOV', 'artillery_equipment': 'art1@SOV'}
RATIOS = {}
for e in REST.replace('\n', ';').split(';'):
	e = e.split()
	if not e: continue
	if e[0] in RATIOS or e[0] in ORBAT or e[0] in NOARMY: err.append(f'REST: {e[0]} repetido')
	RATIOS[e[0]] = (FORCED.get(e[0], min(max(float(e[2]) / float(e[1]), RATIO[0]), RATIO[1])), e[3] if len(e) > 3 else 'cap')
for name, l in (('ORBAT', ORBAT), ('REST', RATIOS), ('INV', INV), ('PROD', PROD), ('GENERALS', GENERALS), ('NOARMY', NOARMY), ('FORCED', FORCED)):
	err += [f'{name}: {t} no existe en 2020' for t in l if t not in WORLD]
miss = [t for t in WORLD if t not in ORBAT and t not in RATIOS and t not in NOARMY]
if miss: err.append(f'paises de 2020 sin cubrir: {miss}')

class Army: pass
def build(t):
	A = Army(); A.tag = t; b = Base(base_name(t)); A.base = b; A.div = []; used = defaultdict(set); A.new = []
	def need_of(tn):
		c = Counter()
		for u in units[tn]: c.update(UNIT[u]['need'] if u in UNIT else {})
		return c
	units = dict(b.tpl)
	for n, u in b.tpl.items():
		for x in u:
			if x not in UNIT: err.append(f'{t}: la plantilla {n} de MD usa {x}, que no existe')
	def nameof(d, tn):
		if d.get('name'): return ('name', q(d['name']))
		if d.get('division_name'):
			o = dict(d['division_name']).get('name_order')
			if o: return ('order', int(o))
	def fresh(tn):
		g = b.group.get(tn)
		if g:
			n = 1
			while n in used[g]: n += 1
			used[g].add(n); return ('order', n)
		n = 1
		while f'{ordinal(n)} {tn}' in used['names']: n += 1
		used['names'].add(f'{ordinal(n)} {tn}'); return ('name', f'{ordinal(n)} {tn}')
	def take(d, tn):
		x = nameof(d, tn)
		if x and x[0] == 'order' and b.group.get(tn):
			if x[1] in used[b.group[tn]]: return fresh(tn)
			used[b.group[tn]].add(x[1]); return x
		if x and x[0] == 'name' and x[1] not in used['names']: used['names'].add(x[1]); return x
		return fresh(tn)
	def add(tn, loc, exp, name): A.div.append(dict(tpl=tn, loc=loc, exp=exp, name=name, need=need_of(tn), mp=sum(UNIT[u]['mp'] for u in units[tn] if u in UNIT)))
	bydiv = defaultdict(list)
	for d in b.div: d = dict(d); bydiv[q(d.get('division_template'))].append(d)
	alllocs = [int(dict(d)['location']) for d in b.div if str(dict(d).get('location', '')).isdigit()]
	if t in ORBAT:
		cnt = Counter()
		for row in ORBAT[t].strip().split('\n'):
			f = row.split(';')
			if len(f) != 5: err.append(f'{t}: fila mal escrita: {row}'); continue
			tn, n, where, exp, nm = f; n = int(n)
			if tn not in units:
				if tn not in NEWTPL: err.append(f'{t}: la plantilla {tn} no existe'); continue
				units[tn] = NEWTPL[tn][1]; A.new.append(tn)
			old = bydiv.get(tn, []); locs = [int(d['location']) for d in old if str(d.get('location', '')).isdigit()] or alllocs
			pl = places(t, where, locs)
			if not pl: continue
			pat, _, l = nm.partition('='); l = [x for x in l.split(',') if x]
			for i, loc in enumerate(spread(pl, n, cnt)):
				if not nm: name = take(old[i], tn) if i < len(old) else fresh(tn)
				else:
					x = l[i] if i < len(l) else ('' if n == 1 else ordinal(i + 1) if not l else None)
					if x is None: err.append(f'{t}: faltan nombres en {tn}'); x = str(i)
					if x.isdigit() and re.search(r'\{n\}(th|st)\b', pat): s = re.sub(r'\{n\}(th|st)', ordinal(int(x)), pat)
					else: s = pat.replace('{n}', x)
					name = ('name', s.strip())
					if s in used['names']: err.append(f'{t}: nombre repetido {s}')
					used['names'].add(s)
				add(tn, loc, float(exp), name)
	elif t in RATIOS:
		f, spot = RATIOS[t]
		if not b.div: err.append(f'{t}: MD no le da divisiones y no esta en ORBAT ni en NOARMY'); return A
		cnt = {k: len(v) for k, v in bydiv.items()}; total = max(1, round(len(b.div) * f))
		want = {k: v * f for k, v in cnt.items()}; got = {k: int(v) for k, v in want.items()}
		for k in sorted(want, key=lambda k: (got[k] - want[k], k))[:max(0, total - sum(got.values()))]: got[k] += 1
		pl = places(t, spot, alllocs); c2 = Counter()
		for tn, l in bydiv.items():
			if tn not in units: err.append(f'{t}: MD usa la plantilla {tn}, que no define'); continue
			own = [int(d['location']) for d in l if owner_of(int(d['location'])) == t] or [None]
			for i in range(got[tn]):
				d = l[i % len(l)]; loc = int(d['location'])
				if i >= len(l) or owner_of(loc) != t: loc = own[i % len(own)] or spread(pl, 1, c2)[0]
				add(tn, loc, float(d.get('start_experience_factor', .3)), take(d, tn) if i < len(l) else fresh(tn))
	for d in A.div:
		if owner_of(d['loc']) != t and not has_access(t, owner_of(d['loc']) or 'XXX'): err.append(f"{t}: {d['tpl']} en la provincia {d['loc']}, de {owner_of(d['loc'])}")
	A.units = units; A.mp = sum(d['mp'] for d in A.div)

	# ---- equipment: who owns what in 2020
	need = Counter()
	for d in A.div: need.update(d['need'])
	A.need = need; f = RATIOS[t][0] if t in RATIOS else (A.mp / max(1, sum(UNIT[u]['mp'] for d in b.div for u in b.tpl.get(q(dict(d).get('division_template')), []))) if b.div else 1)
	f = min(max(f, .3), 2.2); hist = hist_stock(t) if True else Counter(); A.hist = hist
	inv = defaultdict(list)
	for it in INV.get(t, '').split(', '):
		if not it: continue
		s, n = it.rsplit(' ', 1)
		if n == '0': continue
		m = model(t, s)
		if m: inv[arch(m[0])].append([*m, int(n)])
	pool = Counter(b.pool); pool.update(hist); old = defaultdict(list)
	for (ty, mk, n), k in pool.items():
		a = arch(ty) or EQUIP.get(ty)
		if a and k > 0: old[a].append((ty, mk or t, n, k))
	A.top = []
	def level(ty): return int(re.search(r'(\d+)$', ty)[1])
	for a in list(DEFAULT_MODEL):
		if inv.get(a): continue
		for ty, mk, n, k in sorted(old.get(a, []), key=lambda x: -level(x[0])):
			if mk not in WORLD: mk = t
			if re.search(r'_chassis_\d+$', ty):
				if n not in VAR[mk]:   # design of another maker, or the plain equipment of the other start
					w = next((o for o in [t] + 'SOV USA GER FRA ENG CHI ITA CZE'.split() if n in VAR[o]), None)
					if not w: continue
					mk = w
				if arch(VAR[mk][n][0]) != a: continue   # MD gives that design another chassis
				ty = VAR[mk][n][0]
			elif ty.startswith('transport_helicopter'): n = n if n in VAR[mk] else None
			elif a != 'artillery_equipment': continue
			else: n = None
			k = int(round(k * f))
			if k: inv[a].append([ty, mk, n or None, k])
	for a, nd in need.items():
		if a in LIGHT_ARCH:
			k = LIGHT_ARCH[a]; L = best_level(t, k); lo = 0 if k == 'aa' else 1; makers = Counter()
			for ty, mk, n, c in old.get(a, []): makers[mk if mk in WORLD else t] += c
			mk = t if t in PROD or not makers else makers.most_common(1)[0][0]
			L = min(L, best_level(mk, k)) if mk != t else L
			tot = max(nd * (1 + RESERVE_BY.get(t, RESERVE)), sum(x[3] for x in old.get(a, [])) * f)
			mix = OrderedDict()
			for lv, sh in ((L, .25), (L - 1, .45), (L - 2, .3)): mix[max(lv, lo)] = mix.get(max(lv, lo), 0) + sh
			inv[a] = [[LIGHT[k][0] % lv, mk, None, int(tot * sh) + 1] for lv, sh in mix.items()]
			if k == 'inf' and t in OLD_GUNS: inv[a].append(['infantry_weapons_1', mk, None, OLD_GUNS[t]])
		elif a in DEFAULT_MODEL:
			have = sum(x[3] for x in inv.get(a, []))
			if not have: inv[a] = [[*model(t, DEFAULT_MODEL[a]), 0]]
			if have < nd: A.top.append((a, have, nd))
		else: err.append(f'{t}: no se con que equipar {a}')
	for l in inv.values():
		for x in l:
			if x[0] not in EQUIP: err.append(f'{t}: el equipo {x[0]} no existe')
	# ---- hand it out: one model per division and kind, the best that still has enough
	left = {a: [list(x) for x in l] for a, l in inv.items()}; A.added = Counter()
	for d in A.div:
		d['eq'] = []
		for a, n in d['need'].items():
			l = left.get(a)
			if not l: continue
			x = next((x for x in l if x[3] >= n), None)
			if x: x[3] -= n; d['eq'].append((*x[:3], n)); continue
			seen = set()
			for x in l:   # leftovers of several models, never two of the same type
				k = min(x[3], n)
				if k and x[0] not in seen: seen.add(x[0]); x[3] -= k; n -= k; d['eq'].append((*x[:3], k))
				if not n: break
			if n:
				x = max(inv[a], key=lambda x: x[3]); A.added[a] += n
				hit = next((i for i, e in enumerate(d['eq']) if e[0] == x[0]), None)
				if hit is None: d['eq'].append((*x[:3], n))
				else: e = d['eq'][hit]; d['eq'][hit] = (*e[:3], e[3] + n)
	A.stock = [tuple(x) for l in left.values() for x in l if x[3] > 0]; A.inv = inv
	A.prod = []
	for it in PROD.get(t, '').split(', '):
		if not it: continue
		s, n = it.rsplit(' ', 1)
		if s in LIGHT:
			ty = LIGHT[s][0] % best_level(t, s); m = (ty, t, None)
			if not can_make(t, ty): err.append(f'PROD {t}: sin tecnologia para {ty}')
		else:
			m = model(t, s)
			if not m: continue
			if not can_make(t, m[0]): err.append(f'PROD {t}: sin tecnologia para {m[0]} ({s})')
		A.prod.append((*m, int(n)))
	return A

ARMIES = OrderedDict((t, build(t)) for t in WORLD if t in ORBAT or t in RATIOS)
for a, b, x, y in FRONTS:
	r = (ARMIES[a].mp / ARMIES[b].mp) / (x / y)
	if abs(r - 1) > FRONT_TOL: err.append(f'frente {a}-{b}: {ARMIES[a].mp / 1000:.1f}k contra {ARMIES[b].mp / 1000:.1f}k, el equilibrio cambia un {(r - 1) * 100:+.0f} %')

def oob(A, nsb):
	conv = (lambda e: e) if nsb else (lambda e: (flat(e[0]), e[1], None, e[3]))
	L = ['# GENERATED by herramientas/ejercito_2020.py: edit its tables, not this file.', f'# Land army of {A.tag} on 17 August 2020 ({"with" if nsb else "without"} No Step Back): {len(A.div)} divisions, {A.mp / 1000:.1f} thousand men. Ships and aircraft are in other files.', '']
	for r in A.base.raw.values(): L += [r.replace('\ufffd', ''), '']
	for n in A.new: L += [NEWTPL[n][0], '']
	L.append('units = {')
	for d in A.div:
		L.append('\tdivision = {')
		if d['name'][0] == 'order': L += ['\t\tdivision_name = {', '\t\t\tis_name_ordered = yes', f"\t\t\tname_order = {d['name'][1]}", '\t\t}']
		else: L.append(f"\t\tname = \"{d['name'][1]}\"")
		L += [f"\t\tlocation = {d['loc']}", f"\t\tdivision_template = \"{d['tpl']}\"", f"\t\tstart_experience_factor = {d['exp']:g}", '\t\tstart_equipment_factor = 0.01']
		m = OrderedDict()
		for e in map(conv, d['eq']): m[e[:3]] = m.get(e[:3], 0) + e[3]
		for (ty, mk, n), k in m.items(): L.append(f'\t\tforce_equipment_variants = {{ {ty} = {{ amount = {k} owner = {mk}' + (f' version_name = "{n}"' if n else '') + ' } }')
		L.append('\t}')
	L.append('}')
	st = Counter()
	for e in A.stock: st[conv(e)[:3]] += e[3]
	A.minus = []
	if nsb:   # what MD's own history already puts there
		for k, n in A.hist.items():
			key = (k[0], k[1], k[2] or None)
			if key[2] and key[2] not in VAR[key[1]]: continue
			if st[key] >= n: st[key] -= n
			else: A.minus.append((*key, n - st[key])); st[key] = 0
	if any(v > 0 for v in st.values()) or A.prod or A.tag in MEN:
		L += ['', 'instant_effect = {']
		if A.tag in MEN: L.append(f'\tadd_manpower = {MEN[A.tag]}')
		for (ty, mk, n), k in st.items():
			if k > 0: L.append(f'\tadd_equipment_to_stockpile = {{ type = {ty} amount = {k} producer = {mk}' + (f' variant_name = "{n}"' if n else '') + ' }')
		for e in A.prod:
			ty, mk, n, k = conv(e)
			if not nsb and not can_make(A.tag, ty):   # the newest plain type it can build
				c = [x for x in EQUIP if EQUIP[x] == EQUIP[ty] and '_chassis' not in x and can_make(A.tag, x)]
				if not c: continue
				ty = max(c, key=lambda x: gen(x))
			L += ['\tadd_equipment_production = {', f'\t\tequipment = {{ type = {ty} creator = "{mk}"' + (f' version_name = "{n}"' if n else '') + ' }', f'\t\trequested_factories = {k}', '\t}']
		L.append('}')
	return '\n'.join(L) + '\n'

# ---- commanders
CHARS = {}
for f in files('common/characters'):
	for k, v in parse(raw_text(f)):
		if k == 'characters':
			for i, b in v:
				if isinstance(b, list): d = dict(b); CHARS[i] = (q(d.get('name')), 'corps_commander' in d or 'field_marshal' in d)
TRAITS = {m for f in files('common/unit_leader') for m in re.findall(r'(?m)^\t(\w+)\s*=\s*\{', clean(raw_text(f)))}
names = {n.lower(): i for i, (n, g) in CHARS.items() if g}
politics = raw_text(MOD + '/common/scripted_effects/mdr_2020_politics.txt') if os.path.exists(MOD + '/common/scripted_effects/mdr_2020_politics.txt') else ''
POLITICS = set(re.findall(r'\w+', politics))
copies = {}
def generals(t):
	rec, ret, new = GENERALS[t]; out = []; h = HTEXT[t]; cut = h.rfind('2020.8.17'); old, block = (h[:cut], h[cut:]) if cut > 0 else (h, '')
	have = set(re.findall(r'recruit_character\s*=\s*(\w+)', old))
	for i in ret.split():
		i = f'{t}_{i}'
		if i not in CHARS: err.append(f'GENERALS {t}: el personaje {i} no existe'); continue
		if i not in have: err.append(f'GENERALS {t}: {i} no esta reclutado en 2000'); continue
		if re.search(rf'\b{i}\b', block.replace('retire_character = ' + i, '')) or i in POLITICS: err.append(f'GENERALS {t}: {i} se usa en la politica de 2020'); continue
		out.append(f'retire_character = {i}')
	for i in rec.split():
		i = i if re.match(r'[A-Z]{3}_', i) else f'{t}_{i}'
		if i not in CHARS or not CHARS[i][1]: err.append(f'GENERALS {t}: {i} no existe o no es general'); continue
		if i in have or f'recruit_character = {i}' in re.sub(r'(?s)# MDR20A.*', '', block) and 'MDR20A_' not in block: err.append(f'GENERALS {t}: {i} ya estaba reclutado'); continue
		out.append(f'recruit_character = {i}')
	reg = next((r for r, l in REGION.items() if t in l), None); k = 0
	for g in new.split('; '):
		if not g: continue
		m = re.fullmatch(r'(.+) ([FG]) (\w+) (\d)(?: (\S+))?', g)
		if not m: err.append(f'GENERALS {t}: mal escrito {g}'); continue
		n, role, tr, sk, pic = m.groups(); sk = int(sk)
		if n.lower() in names and names[n.lower()][:3] == t: err.append(f'GENERALS {t}: {n} ya existe como {names[n.lower()]}'); continue
		if tr not in TRAITS: err.append(f'GENERALS {t}: rasgo {tr} no existe')
		if pic:
			src = f'{MD}/resources/portrait_dump/{t}/{pic}.dds'
			if not os.path.exists(src): err.append(f'GENERALS {t}: falta el retrato {src}')
			path = f"gfx/leaders/{t}/MDR20A_{re.sub(r'[^A-Za-z_]', '', pic)}.dds"; copies[path] = src
		else:
			if not reg: err.append(f'GENERALS {t}: sin region para el retrato'); continue
			l = sorted(os.path.basename(x) for x in glob.glob(f'{MD}/gfx/leaders/generic_generals/{reg}/*.dds') if 'female' not in x)
			path = f'gfx/leaders/generic_generals/{reg}/{l[(sum(map(ord, t)) + k) % len(l)]}'; k += 1
		out += [('create_field_marshal' if role == 'F' else 'create_corps_commander') + f' = {{ name = "{n}" portrait_path = "{path}" traits = {{ {tr} }} skill = {sk} attack_skill = {sk} defense_skill = {sk} planning_skill = {max(1, sk - 1)} logistics_skill = {max(1, sk - 1)} }}']
	return out

# ---- manpower: core population x conscription law of 2020 x military spending
CONS = {'volunteer_army': .025, 'partial_draft_army': .035, 'draft_army': .05, 'no_military': 0}
SPEND = dict(zip([f'defence_0{i}' for i in range(10)], (-1, -.95, -.9, -.85, -.775, -.7, -.6, -.5, -.375, 0)))
LAWS = raw_text(MOD + '/common/scripted_effects/mdr_2020_tech.txt')
def recruits(t):
	m = re.search(rf'(?s)mdr_2020_laws_{t} = \{{(.*?)\n\}}', LAWS)
	txt = HTEXT[t] + (m[1] if m else '')
	def last(d): l = re.findall(r'\b(' + '|'.join(d) + r')\b', txt); return d[l[-1]] if l else None
	c, s = last(CONS), last(SPEND)
	return sum(STATE_POP[i] for i, o in OWNER.items() if o == t) * (c if c is not None else .025) * (1 + (s if s is not None else -.7))

HISTORY, WRITE = {}, OrderedDict()
for t in sorted(set(ARMIES) | set(GENERALS) | set(DESIGN_LINES)):
	if t not in WORLD: continue
	L = []; A = ARMIES.get(t)
	if DESIGN_LINES[t]: L += ['if = {', '\tlimit = { has_dlc = "No Step Back" }'] + ['\t' + x for x in DESIGN_LINES[t]] + ['}']
	if A:
		for k in ('nsb', 'nonnsb'): WRITE[f'history/units/MDR20A_{t}_{k}.txt'] = oob(A, k == 'nsb') ; A.keep = A.minus if k == 'nsb' else A.keep
		L += [f'{h} = {{ give_military_access = {t} }}' for h, w in ACCESS if w == t]
		L += ['if = {', '\tlimit = { has_dlc = "No Step Back" }', f'\tset_oob = "MDR20A_{t}_nsb"']
		L += [f'\tadd_equipment_to_stockpile = {{ type = {ty} amount = -{n} producer = {mk}' + (f' variant_name = "{v}"' if v else '') + ' }' for ty, mk, v, n in A.keep]
		L += [f'\telse = {{ set_oob = "MDR20A_{t}_nonnsb" }}', '}']
	if A:   # small countries whose people do not cover the troops they field: reserves to replace losses
		short = int(A.mp * 1.3 - recruits(t))
		if short > 0: A.extra = max(100, short); L.append(f'add_manpower = {A.extra}')
	if t in GENERALS: L += generals(t)
	HISTORY[t] = L

# ---- diagnostic
WARS_2020 = 'TAL AFG AIA SOM PUN LBA HOR YEM HOU SAU'.split()
def effects():
	L = ['# GENERATED by herramientas/ejercito_2020.py: edit its tables, not this file.', '# Diagnostic rule only: divisions of each country against the table of the 17 August 2020 start. Call it with the other checks',
		'# of mdr_scenario_2020 (at the start, one hour later and at 30 days). Countries at war are only checked in the first two days.', '', 'mdr_2020_army_check = {', '\tif = { limit = { mdr_diag_on = yes }', '\t\tset_variable = { global.mdr_2020_army_bad = 0 }']
	B = 'add_to_variable = { global.mdr_2020_army_bad = 1 }'
	for t, A in ARMIES.items():
		n = len(A.div); lo, hi = max(0, int(n * .85) - 1), int(n * 1.15) + 2; e = 'has_global_flag = mdr_2020_building ' if t in WARS_2020 else ''
		L.append(f'\t\tif = {{ limit = {{ {e}country_exists = {t} }}')
		L.append(f'\t\t\tif = {{ limit = {{ {t} = {{ num_divisions > {lo} OR = {{ NOT = {{ has_global_flag = mdr_2020_building }} num_divisions < {hi} }} }} }} log = "[GetDateText]: MDR 2020 EJE OK: {t}, {n} divisiones" }}')
		L.append(f'\t\t\telse = {{ {B} log = "[GetDateText]: MDR 2020 EJE FALLA: {t} no tiene cerca de {n} divisiones (entre {lo + 1} y {hi - 1})" }}')
		L.append('\t\t}')
		if n: L.append(f'\t\tif = {{ limit = {{ {e or "has_global_flag = mdr_2020_building "}country_exists = {t} {t} = {{ NOT = {{ has_equipment = {{ infantry_weapons_type > 0 }} }} }} }} {B} log = "[GetDateText]: MDR 2020 EJE FALLA: {t} sin fusiles en el deposito" }}')
	L += ['\t\tlog = "[GetDateText]: MDR 2020 EJE FIN: [?global.mdr_2020_army_bad] fallas"', '\t}', '}']
	return '\n'.join(L) + '\n'
WRITE['common/scripted_effects/mdr_2020_army.txt'] = effects()
for r, s in WRITE.items():
	b = re.sub(r'"[^"]*"', '', clean(s))
	if b.count('{') != b.count('}'): err.append('llaves: ' + r)
for t, l in HISTORY.items():
	b = re.sub(r'"[^"]*"', '', '\n'.join(l))
	if b.count('{') != b.count('}'): err.append('llaves en HISTORY ' + t)

def report(out=print):
	for t, A in ARMIES.items():
		r = recruits(t); h = {}
		for a, l in A.inv.items(): h[ARCH.get(a, LIGHT_ARCH.get(a, 'art'))] = f"{A.need[a]}/{sum(x[3] for x in l)}"
		b = sum(UNIT[u]['mp'] for d in A.base.div for u in A.base.tpl.get(q(dict(d).get('division_template')), []) if u in UNIT)
		out(f"{t} {len(A.base.div)}->{len(A.div)} div, {b / 1000:.1f}->{A.mp / 1000:.1f}k, reclutables {r / 1000:.0f}k{f' +{A.extra}' if hasattr(A, 'extra') else ''} | " + ' '.join(f'{k} {v}' for k, v in h.items()) + (f' | AGREGADO {dict(A.added)}' if A.added else ''))
	out('avisos:'); [out('  ' + w) for w in sorted(set(warn))]

if __name__ == '__main__':
	sys.stdout.reconfigure(encoding='utf-8')
	if 'informe' in sys.argv: report()
	if err: sys.exit(f'ERROR ({len(err)}), no se escribio nada\n  ' + '\n  '.join(OrderedDict.fromkeys(err)))
	for f in glob.glob(MOD + '/history/units/MDR20A_*.txt'):
		if 'history/units/' + os.path.basename(f) not in WRITE: os.remove(f)
	for r, s in WRITE.items(): open(os.path.join(MOD, r), 'w', encoding='utf-8', newline='\n').write(s)
	for dst, src in copies.items():
		os.makedirs(os.path.dirname(os.path.join(MOD, dst)), exist_ok=True)
		if not os.path.exists(os.path.join(MOD, dst)): shutil.copyfile(src, os.path.join(MOD, dst))
	print(f'{len(ARMIES)} paises con ejercito ({len(ORBAT)} a mano), {len(NOARMY)} sin fuerzas de tierra, {sum(len(A.div) for A in ARMIES.values())} divisiones, {sum(A.mp for A in ARMIES.values()) / 1e6:.2f} millones de efectivos')
	print(f'{len(NEW_DESIGN)} disenios nuevos, {len(copies)} retratos copiados, {len(WRITE)} archivos')
elif err: raise SystemExit('ejercito_2020.py: ' + '; '.join(err[:20]))

# Marina y aviacion del inicio del 17 de agosto de 2020: tablas y generador. Escribe:
#   history/units/MDR20N_<PAIS>.txt                       flotas (set_naval_oob) y produccion de astilleros
#   history/units/MDR20V_<PAIS>_bba.txt / _nonbba.txt     alas aereas, reserva y produccion de aviones, con y sin By Blood Alone
#   common/scripted_effects/mdr_2020_navair.txt           diagnostico MDR 2020 MAR OK / FALLA / FIN
#   herramientas/notas_2020_mar_aire.md                   como conectarlo, datos aproximados y pendientes
# Lo que va en el bloque 2020.8.17 de cada historia (disenios, almirantes, set_naval_oob, set_air_oob) queda en HISTORY = {PAIS: [lineas]}:
#   from mar_aire_2020 import HISTORY        (importarlo no escribe nada)
# Correr desde cualquier carpeta, despues de make_scenario_2020.py (duenios de los estados) y make_2020_tech.py (investigaciones):
#   python herramientas/mar_aire_2020.py
# Se detiene sin escribir si falta un casco, pieza, disenio, icono, estado, provincia, personaje o etiqueta, si una base no es del pais,
# si un barco no tiene base naval, si un pais queda sin cubrir, o si las alas pasan la capacidad de su base o de su cubierta.
import collections, glob, json, os, re, sys

# ================================================================ TABLAS
# Flotas:  == PAIS (de cero)  o  == PAIS + (la de MD en 2000 menos los barcos de la linea "- a; b", mas lo que sigue)
#          > provincia | flota | grupo        Clase: barco, barco      PAIS/Clase si el disenio es de otro pais      Clase#N fija el casco
# ---- cascos nuevos: PAIS | casco | nombre | de donde salen las piezas (V = disenio de MD: pais/nombre; A = plantilla de IA: archivo/id) | icono
SHIP_DESIGNS = r'''
USA|carrier_hull_3|Gerald R. Ford Class|A USA/ford_class|USA/GeraldFord
USA|helicopter_operator_hull_3|America Class|A USA/wasp_class|USA/America
USA|stealth_destroyer_hull_1|Zumwalt Class|A USA/zumwalt_class|
USA|corvette_hull_4|Freedom Class|A USA/Freedom_class|USA/Free
USA|corvette_hull_4|Independence Class|A USA/Freedom_class|USA/Inde
USA|attack_submarine_hull_4|Virginia Class Block III|A USA/virginia_flight_II_class|
USA|helicopter_operator_hull_1|Whidbey Island Class|V USA/Austin Class|USA/AUSTIN
USA|destroyer_hull_1|Kidd Class|A USA/Charles_F._Adams_class|
USA|corvette_hull_3|Ambassador Mk III Class|A KOR/Missile_Escort_1980s|
CHI|cruiser_hull_3|Type 055 Class|A CHI/Type_055_class|CHI/055
CHI|destroyer_hull_3|Type 052D Class|A CHI/Type_052_class|CHI/52D
CHI|destroyer_hull_3|Type 052C Class|A CHI/Type_052_class|CHI/52C
CHI|destroyer_hull_2|Type 052B Class|V CHI/Type 051B Class|CHI/52B
CHI|destroyer_hull_2|Type 051C Class|V CHI/Type 051B Class|CHI/51C
CHI|frigate_hull_3|Type 054 Class|V CHI/Type 053H3 Class|CHI/054
CHI|corvette_hull_4|Type 056 Class|A CHI/Type_056_class|CHI/056
CHI|corvette_hull_4|Type 056A Class|A CHI/Type_056_class|CHI/056A
CHI|corvette_hull_3|Type 022 Class|A KOR/Missile_Escort_1980s|CHI/022
CHI|helicopter_operator_hull_2|Type 071 Class|A CHI/Type_071_class|CHI/071
CHI|carrier_hull_2|Type 001 Liaoning Class|V CHI/Type 001 Liaoning|CHI/01
CHI|missile_submarine_hull_3|Type 094 Class|V FRA/Triomphant Class|CHI/094
CHI|attack_submarine_hull_3|Type 039A Class|A CHI/Type_039A_class|CHI/039A
CHI|frigate_hull_3|Zulfiquar Class|V CHI/Type 053H3 Class|CHI/053H3
CHI|corvette_hull_3|C28A Class|A KOR/Missile_Escort_1980s|
CHI|corvette_hull_3|Azmat Class|A KOR/Missile_Escort_1980s|
CHI|corvette_hull_3|P18N Class|A KOR/Missile_Escort_1980s|
CHI|corvette_hull_4|Keris Class|A CHI/Type_056_class|
CHI|corvette_hull_2|Type 062 Class|V CHI/Type 037 Class|
SOV|frigate_hull_4|Admiral Gorshkov Class|A SOV/yastreb_class|SOV/Gorshkov
SOV|frigate_hull_4|Admiral Grigorovich Class|A SOV/yastreb_class|SOV/Grigorovich
SOV|corvette_hull_4|Steregushchiy Class|A SOV/buyan-m_class|SOV/Stere
SOV|corvette_hull_4|Buyan-M Class|A SOV/buyan-m_class|SOV/Buyan-M
SOV|corvette_hull_4|Karakurt Class|A SOV/buyan-m_class|SOV/Karakurt
SOV|corvette_hull_4|Vasily Bykov Class|A SOV/buyan-m_class|
SOV|corvette_hull_3|Buyan Class|A SOV/abhay_class|SOV/Astrakhan
SOV|corvette_hull_3|Alexandrit Class|A SOV/abhay_class|
SOV|helicopter_operator_hull_1|Ivan Gren Class|V SOV/Ropucha II Class|SOV/IvanGren_A
ENG|helicopter_operator_hull_2|Bay Class|V ENG/Albion Class|ENG/Bay
ENG|corvette_hull_3|River Class|V ENG/River Class|
ENG|corvette_hull_4|Khareef Class|A ENG/qahir_class|
FRA|frigate_hull_4|Aquitaine Class|A FRA/floréal_class|FRA/F3_FREMM
FRA|helicopter_operator_hull_2|Mistral Class|A FRA/foudre_class|FRA/AAC2_Mistral
FRA|corvette_hull_4|Gowind Class|A FRA/gowind_class|
FRA|corvette_hull_4|Baynunah Class|A FRA/gowind_class|
FRA|attack_submarine_hull_3|Scorpène Class|A FRA/scorpène_class|
FRA|frigate_hull_3|Formidable Class|V FRA/La Fayette Class|
FRA|frigate_hull_3|Al Riyadh Class|V FRA/La Fayette Class|
FRA|corvette_hull_3|Um Almaradim Class|V FRA/Flamant Class|
FRA|corvette_hull_3|OPV 58 Class|V FRA/Flamant Class|
ITA|frigate_hull_4|Bergamini Class|A ITA/Imrpoved_Maestrale_class|ITA/Bergamini
ITA|destroyer_hull_3|Andrea Doria Class|A ITA/Durand_de_la_Penne_class|ITA/Doria
ITA|carrier_hull_2|Cavour Class|V ITA/Giuseppe Garibaldi Class|ITA/Cavour
ITA|helicopter_operator_hull_2|Kalaat Béni Abbès Class|V ITA/San Giorgio Class|ITA/SanGiorgio
ITA|corvette_hull_3|Falaj 2 Class|V ITA/Comandanti Class|
ITA|corvette_hull_3|Diciotti Class|V ITA/Sirio Class|
SPR|helicopter_operator_hull_2|Juan Carlos I Class|A SPR/helicopter_operator_2|SPR/AAC2_Juan_Carlos
SPR|frigate_hull_4|Álvaro de Bazán Class|A SPR/frigate_4|SPR/F3
SPR|corvette_hull_4|Meteoro Class|A SPR/corvette_4|SPR/CRV3
SPR|corvette_hull_4|Guaiquerí Class|A SPR/corvette_4|
GER|frigate_hull_3|MEKO A200 Class|V GER/El Radii Class|
GER|attack_submarine_hull_3|Dolphin II Class|V GER/Type 212 Class|
GER|corvette_hull_3|Kedah Class|V GER/Braunschweig Class|
GER|corvette_hull_3|OPV 80 Class|V GER/Braunschweig Class|
GER|corvette_hull_3|Darussalam Class|V GER/Braunschweig Class|
KOR|destroyer_hull_3|Sejong the Great Class|A KOR/Gwanggaeto_class|KOR/DDG3
KOR|destroyer_hull_3|Chungmugong Yi Sun-sin Class|A KOR/Gwanggaeto_class|KOR/DDG2_Chungmugong_Yi_Sunsin
KOR|frigate_hull_4|Incheon Class|A KOR/An_Jea-soon_class|KOR/F4
KOR|frigate_hull_4|Daegu Class|A KOR/An_Jea-soon_class|KOR/F4
KOR|frigate_hull_4|Jose Rizal Class|A KOR/An_Jea-soon_class|KOR/F4_Jose_Rizal
KOR|helicopter_operator_hull_2|Dokdo Class|A KOR/Dokdo_class|KOR/AAC2
KOR|helicopter_operator_hull_2|Makassar Class|A KOR/Dokdo_class|KOR/AAC2_Makassar
KOR|helicopter_operator_hull_2|Cheon Wang Bong Class|A KOR/Dokdo_class|
KOR|attack_submarine_hull_3|Son Won-il Class|A KOR/Type_214_Son_Won-II_class|
KOR|corvette_hull_4|Yoon Youngha Class|A KOR/Chang_class|
JAP|helicopter_operator_hull_2|Izumo Class|A JAP/osumi_class|JAP/AAC2_Izumo
JAP|helicopter_operator_hull_2|Hyūga Class|V JAP/Hyūga class|JAP/LHA3_Hyuga
JAP|destroyer_hull_3|Maya Class|A JAP/kongō_class|JAP/DDG3_Maya
JAP|destroyer_hull_3|Akizuki Class|A JAP/murasame_ASW|JAP/D3_Akizuki
JAP|destroyer_hull_3|Asahi Class|A JAP/murasame_ASW|JAP/DDG3_Asahi
JAP|attack_submarine_hull_3|Sōryū Class|A JAP/soryu_class|JAP/SS3_Soryu
RAJ|destroyer_hull_3|Kolkata Class|A RAJ/Delhi_class|RAJ/DDG3
RAJ|frigate_hull_4|Shivalik Class|A RAJ/Shivalik_class|RAJ/F3_Shivalik
RAJ|corvette_hull_4|Kamorta Class|A RAJ/Kamorta_class|RAJ/CRV3
RAJ|corvette_hull_3|Saryu Class|A RAJ/Arnala_Advanced_class|
RAJ|carrier_hull_2|Vikramaditya Class|A RAJ/Vikrant_class|RAJ/CV3
RAJ|missile_submarine_hull_2|Arihant Class|V FRA/Redoutable Class|
RAJ|attack_submarine_hull_3|Kalvari Class|A RAJ/Kalvari_class|RAJ/SS3
TUR|corvette_hull_4|Ada Class|A TUR/Ada_class|TUR/AdaExport
TUR|helicopter_operator_hull_1|Bayraktar Class|V SOV/Ropucha II Class|TUR/Bayraktar
AST|helicopter_operator_hull_2|Canberra Class|A AST/helicopter_operator_2|AST/AAC2
AST|destroyer_hull_3|Hobart Class|A AST/destroyer_3|AST/DDG3
AST|corvette_hull_3|Armidale Class|A AST/corvette_3|
AST|corvette_hull_3|Huon Class|A AST/corvette_3|
NRY|frigate_hull_4|Fridtjof Nansen Class|A NRY/Frigate_2010|NRY/F3
NRY|corvette_hull_4|Skjold Class|A SWE/Visby_class|NRY/CRV3
SWE|corvette_hull_4|Visby Class|A SWE/Visby_class|SWE/CRV4
SWE|attack_submarine_hull_2|Archer Class|V SWE/Västergötland Class|SWE/S3_Vastergotland
DEN|frigate_hull_3|Absalon Class|V DEN/Absalon Class|DEN/F3_Absalon
DEN|frigate_hull_4|Iver Huitfeldt Class|A DEN/abaslon_class|DEN/F4
DEN|corvette_hull_4|Knud Rasmussen Class|V DEN/Knud Rasmussen Class|DEN/CRV4
HOL|frigate_hull_3|De Zeven Provinciën Class|A HOL/frigate_3|HOL/F3_De_Zeven_Provincieb
HOL|frigate_hull_3|Holland Class|V HOL/Hollandklasse|
HOL|helicopter_operator_hull_2|Johan de Witt Class|V HOL/Rotterdam Class|HOL/LPD2_JohanDeWitt
HOL|helicopter_operator_hull_2|Karel Doorman JSS Class|V HOL/Rotterdam Class|HOL/LPD3_Enforcer11K
HOL|frigate_hull_4|Martadinata Class|A HOL/frigate_4|HOL/F3_Sigma
HOL|corvette_hull_3|Damen OPV Class|A HOL/corvette_3|
CAN|corvette_hull_3|Kingston Class|A CAN/corvette_3|
TAI|corvette_hull_4|Tuo Chiang Class|A TAI/corvette_4|
TAI|corvette_hull_3|Ching Chiang Class|A TAI/corvette_3|
SIN|corvette_hull_4|Independence LMV Class|A KOR/AAW_MR_2000s|
GRE|corvette_hull_2|Roussen Class|V GRE/Roussen Class|
PER|frigate_hull_3|Moudge Class|A PER/frigate_3|PER/F3
PER|attack_submarine_hull_3|Fateh Class|A PER/Fateh_class|PER/SS3
PER|attack_submarine_hull_1|Ghadir Class|V NKO/Sang-O Class|
MEX|corvette_hull_3|Oaxaca Class|A KOR/Missile_Escort_1980s|
MEX|corvette_hull_2|Holzinger Class|A KOR/AAW_Escort_1970s|
BRM|frigate_hull_3|Kyan Sittha Class|A KOR/Frigate_1995|
BRM|corvette_hull_3|Tabinshwehti Class|A KOR/Missile_Escort_1980s|
SIA|corvette_hull_3|Pattani Class|A KOR/Missile_Escort_1980s|
IND|corvette_hull_3|Clurit Class|A KOR/Missile_Escort_1980s|
POL|corvette_hull_4|Ślązak Class|A KOR/AAW_MR_2000s|
POL|corvette_hull_4|Kormoran Class|A KOR/AAW_MR_2000s|
FIN|corvette_hull_4|Katanpää Class|A KOR/AAW_MR_2000s|
IRE|corvette_hull_3|Samuel Beckett Class|A KOR/Missile_Escort_1980s|
POR|corvette_hull_3|Viana do Castelo Class|A KOR/Missile_Escort_1980s|
SOV|corvette_hull_3|Kazakhstan Class|A SOV/abhay_class|
'''

FLEETS = r'''
== USA
> 7386 | U.S. Third Fleet | (CSG-11) - USS Nimitz - NB Kitsap-Bremerton, WA
Nimitz Class RCOH: USS Nimitz (CVN-68)
Ticonderoga Class - Mark 41 VLS Variant: USS Princeton (CG-59)
Arleigh Burke Class Flight I: USS Hopper (DDG-70)
Arleigh Burke Class Flight IIA: USS Sterett (DDG-104), USS Ralph Johnson (DDG-114), USS Gridley (DDG-101), USS Sampson (DDG-102), USS Momsen (DDG-92), USS Kidd (DDG-100), USS McCampbell (DDG-85)
> 1562 | U.S. Third Fleet | (CSG-9) - USS Theodore Roosevelt - NB San Diego, CA
Nimitz Class RCOH: USS Theodore Roosevelt (CVN-71)
Ticonderoga Class - Mark 41 VLS Variant: USS Bunker Hill (CG-52), USS Lake Champlain (CG-57)
Arleigh Burke Class Flight I: USS Russell (DDG-59), USS Paul Hamilton (DDG-60)
Arleigh Burke Class Flight IIA: USS Pinckney (DDG-91), USS Howard (DDG-83), USS John Finn (DDG-113), USS Rafael Peralta (DDG-115)
> 1562 | U.S. Third Fleet | (CSG-3) - USS Abraham Lincoln - NB San Diego, CA
Nimitz Class RCOH: USS Abraham Lincoln (CVN-72)
Ticonderoga Class - Mark 41 VLS Variant: USS Mobile Bay (CG-53), USS Cowpens (CG-63)
Arleigh Burke Class Flight I: USS Fitzgerald (DDG-62), USS John Paul Jones (DDG-53)
Arleigh Burke Class Flight II: USS Decatur (DDG-73), USS Higgins (DDG-76)
Arleigh Burke Class Flight IIA: USS Spruance (DDG-111), USS Stockdale (DDG-106)
> 1562 | U.S. Third Fleet | (CSG-1) - USS Carl Vinson - NB San Diego, CA
Nimitz Class RCOH: USS Carl Vinson (CVN-70)
Ticonderoga Class - Mark 41 VLS Variant: USS Lake Erie (CG-70), USS Cape St. George (CG-71), USS Chosin (CG-65)
Arleigh Burke Class Flight I: USS Stethem (DDG-63)
Arleigh Burke Class Flight IIA: USS Dewey (DDG-105), USS Shoup (DDG-86)
> 4180 | U.S. Third Fleet | (DESRON-31) - NS Pearl Harbor, HI
Ticonderoga Class - Mark 41 VLS Variant: USS Port Royal (CG-73)
Arleigh Burke Class Flight II: USS O'Kane (DDG-77)
Arleigh Burke Class Flight IIA: USS Chafee (DDG-90), USS Chung-Hoon (DDG-93), USS Halsey (DDG-97), USS Preble (DDG-88), USS Wayne E. Meyer (DDG-108), USS William P. Lawrence (DDG-110), USS Michael Murphy (DDG-112)
> 1562 | U.S. Third Fleet | (ESG-3) - NB San Diego, CA
America Class: USS Tripoli (LHA-7)
Wasp Class: USS Essex (LHD-2), USS Boxer (LHD-4), USS Makin Island (LHD-8)
San Antonio Class: USS San Diego (LPD-22), USS Anchorage (LPD-23), USS Somerset (LPD-25), USS John P. Murtha (LPD-26), USS Portland (LPD-27)
Whidbey Island Class: USS Comstock (LSD-45), USS Rushmore (LSD-47), USS Harpers Ferry (LSD-49), USS Pearl Harbor (LSD-52)
> 1562 | U.S. Third Fleet | (LCSRON-1) - NB San Diego, CA
Freedom Class: USS Freedom (LCS-1), USS Fort Worth (LCS-3)
Independence Class: USS Independence (LCS-2), USS Coronado (LCS-4), USS Jackson (LCS-6), USS Montgomery (LCS-8), USS Gabrielle Giffords (LCS-10), USS Omaha (LCS-12), USS Manchester (LCS-14), USS Tulsa (LCS-16), USS Charleston (LCS-18), USS Cincinnati (LCS-20), USS Kansas City (LCS-22)
> 1562 | U.S. Third Fleet | Surface Development Squadron 1 - NB San Diego, CA
Zumwalt Class: USS Zumwalt (DDG-1000), USS Michael Monsoor (DDG-1001)
> 4180 | Submarine Force Pacific | (SUBRON-1) - NS Pearl Harbor, HI
Virginia Class Block I: USS Texas (SSN-775), USS Hawaii (SSN-776), USS North Carolina (SSN-777)
Virginia Class Block III: USS Mississippi (SSN-782), USS Illinois (SSN-786), USS Missouri (SSN-780)
> 4180 | Submarine Force Pacific | (SUBRON-7) - NS Pearl Harbor, HI
Los Angeles Class - Flight II: USS Chicago (SSN-721)
Los Angeles Class - Flight III: USS Jefferson City (SSN-759), USS Springfield (SSN-761), USS Santa Fe (SSN-763), USS Tucson (SSN-770), USS Columbia (SSN-771), USS Cheyenne (SSN-773), USS Charlotte (SSN-766), USS Topeka (SSN-754)
> 7386 | Submarine Force Pacific | (SUBRON-17) - NB Kitsap-Bangor, WA
Ohio Class: USS Henry M. Jackson (SSBN-730), USS Alabama (SSBN-731), USS Nevada (SSBN-733), USS Pennsylvania (SSBN-735), USS Kentucky (SSBN-737), USS Nebraska (SSBN-739), USS Maine (SSBN-741), USS Louisiana (SSBN-743), USS Ohio (SSGN-726), USS Michigan (SSGN-727)
> 7315 | Submarine Force Pacific | (SUBDEVRON-5) - NB Kitsap-Bremerton, WA
Seawolf Class: USS Seawolf (SSN-21), USS Connecticut (SSN-22), USS Jimmy Carter (SSN-23)
> 1562 | Submarine Force Pacific | (SUBRON-11) - NB Point Loma, CA
Los Angeles Class - Flight III: USS Alexandria (SSN-757), USS Scranton (SSN-756), USS Hampton (SSN-767), USS Annapolis (SSN-760), USS Pasadena (SSN-752), USS Greeneville (SSN-772)
> 12140 | Submarine Force Pacific | (SUBRON-15) - NB Guam, Guam
Los Angeles Class - Flight II: USS Key West (SSN-722), USS Oklahoma City (SSN-723)
Los Angeles Class - Flight III: USS Asheville (SSN-758)
> 865 | U.S. Second Fleet | (CSG-8) - USS Harry S. Truman - NS Norfolk, VA
Nimitz Class: USS Harry S. Truman (CVN-75)
Ticonderoga Class - Mark 41 VLS Variant: USS Normandy (CG-60), USS Gettysburg (CG-64)
Arleigh Burke Class Flight I: USS Ramage (DDG-61), USS Cole (DDG-67)
Arleigh Burke Class Flight IIA: USS Winston S. Churchill (DDG-81), USS Forrest Sherman (DDG-98), USS Bulkeley (DDG-84)
> 865 | U.S. Second Fleet | (CSG-10) - USS Dwight D. Eisenhower - NS Norfolk, VA
Nimitz Class RCOH: USS Dwight D. Eisenhower (CVN-69)
Ticonderoga Class - Mark 41 VLS Variant: USS San Jacinto (CG-56), USS Vella Gulf (CG-72)
Arleigh Burke Class Flight I: USS Stout (DDG-55), USS Laboon (DDG-58), USS Mitscher (DDG-57)
Arleigh Burke Class Flight II: USS Mahan (DDG-72)
Arleigh Burke Class Flight IIA: USS James E. Williams (DDG-95), USS Truxtun (DDG-103)
> 865 | U.S. Second Fleet | (CSG-12) - USS Gerald R. Ford - NS Norfolk, VA
Gerald R. Ford Class: USS Gerald R. Ford (CVN-78)
Nimitz Class: USS John C. Stennis (CVN-74)
Ticonderoga Class - Mark 41 VLS Variant: USS Leyte Gulf (CG-55), USS Philippine Sea (CG-58)
Arleigh Burke Class Flight II: USS McFaul (DDG-74)
Arleigh Burke Class Flight IIA: USS Bainbridge (DDG-96), USS Mason (DDG-87), USS Nitze (DDG-94)
> 865 | U.S. Second Fleet | (CSG-2) - USS George H.W. Bush - NS Norfolk, VA
Nimitz Class: USS George H.W. Bush (CVN-77), USS George Washington (CVN-73)
Ticonderoga Class - Mark 41 VLS Variant: USS Monterey (CG-61), USS Anzio (CG-68), USS Vicksburg (CG-69)
Arleigh Burke Class Flight I: USS Arleigh Burke (DDG-51), USS Gonzalez (DDG-66)
Arleigh Burke Class Flight IIA: USS Oscar Austin (DDG-79), USS Gravely (DDG-107)
> 12381 | U.S. Second Fleet | (DESRON-14) - NS Mayport, FL
Ticonderoga Class - Mark 41 VLS Variant: USS Hué City (CG-66)
Arleigh Burke Class Flight I: USS The Sullivans (DDG-68), USS Carney (DDG-64)
Arleigh Burke Class Flight IIA: USS Lassen (DDG-82), USS Farragut (DDG-99), USS Jason Dunham (DDG-109), USS Thomas Hudner (DDG-116), USS Paul Ignatius (DDG-117)
Freedom Class: USS Milwaukee (LCS-5), USS Detroit (LCS-7), USS Little Rock (LCS-9), USS Sioux City (LCS-11), USS Wichita (LCS-13), USS Billings (LCS-15), USS Indianapolis (LCS-17), USS St. Louis (LCS-19)
Cyclone Class: USS Zephyr (PC-8), USS Shamal (PC-13), USS Tornado (PC-14)
> 865 | U.S. Second Fleet | (ESG-2) - NS Norfolk, VA
Wasp Class: USS Wasp (LHD-1), USS Kearsarge (LHD-3), USS Bataan (LHD-5), USS Iwo Jima (LHD-7)
San Antonio Class: USS San Antonio (LPD-17), USS Mesa Verde (LPD-19), USS New York (LPD-21), USS Arlington (LPD-24)
Whidbey Island Class: USS Whidbey Island (LSD-41), USS Fort McHenry (LSD-43), USS Gunston Hall (LSD-44), USS Tortuga (LSD-46), USS Carter Hall (LSD-50), USS Oak Hill (LSD-51)
> 865 | Submarine Force Atlantic | (SUBRON-6) - NS Norfolk, VA
Los Angeles Class - Flight II: USS Helena (SSN-725), USS Newport News (SSN-750)
Los Angeles Class - Flight III: USS Boise (SSN-764), USS Montpelier (SSN-765), USS Albany (SSN-753), USS San Juan (SSN-751), USS Columbus (SSN-762)
Virginia Class Block I: USS New Hampshire (SSN-778)
Virginia Class Block III: USS John Warner (SSN-785), USS Washington (SSN-787)
> 9832 | Submarine Force Atlantic | (SUBRON-4) - NSB New London, CT
Los Angeles Class - Flight II: USS Providence (SSN-719)
Los Angeles Class - Flight III: USS Hartford (SSN-768), USS Toledo (SSN-769)
Virginia Class Block I: USS Virginia (SSN-774)
Virginia Class Block III: USS New Mexico (SSN-779), USS California (SSN-781), USS Minnesota (SSN-783), USS North Dakota (SSN-784), USS Colorado (SSN-788), USS Indiana (SSN-789), USS South Dakota (SSN-790), USS Delaware (SSN-791), USS Vermont (SSN-792)
> 1480 | Submarine Force Atlantic | (SUBRON-20) - NSB Kings Bay, GA
Ohio Class: USS Alaska (SSBN-732), USS Tennessee (SSBN-734), USS West Virginia (SSBN-736), USS Maryland (SSBN-738), USS Rhode Island (SSBN-740), USS Wyoming (SSBN-742), USS Florida (SSGN-728), USS Georgia (SSGN-729)
> 11181 | Fifth Fleet | (SURFRON-5) - NSA Bahrain, Bahrain
Avenger Class: USS Sentry (MCM-3), USS Devastator (MCM-6), USS Gladiator (MCM-11), USS Dextrous (MCM-13)
Cyclone Class: USS Tempest (PC-2), USS Hurricane (PC-3), USS Monsoon (PC-4), USS Typhoon (PC-5), USS Sirocco (PC-6), USS Squall (PC-7), USS Chinook (PC-9), USS Firebolt (PC-10), USS Whirlwind (PC-11), USS Thunderbolt (PC-12)
> 865 | Sixth Fleet | (DESRON-60) - Forward Deployed Naval Forces Europe
Arleigh Burke Class Flight I: USS Ross (DDG-71)
Arleigh Burke Class Flight II: USS Donald Cook (DDG-75), USS Porter (DDG-78)
Arleigh Burke Class Flight IIA: USS Roosevelt (DDG-80)
> 7115 | Seventh Fleet | (CSG-5) - USS Ronald Reagan - Forward Deployed Naval Forces Japan
Nimitz Class: USS Ronald Reagan (CVN-76)
Ticonderoga Class - Mark 41 VLS Variant: USS Antietam (CG-54), USS Chancellorsville (CG-62), USS Shiloh (CG-67)
Arleigh Burke Class Flight I: USS Barry (DDG-52), USS Curtis Wilbur (DDG-54), USS John S. McCain (DDG-56), USS Benfold (DDG-65), USS Milius (DDG-69)
Arleigh Burke Class Flight IIA: USS Mustin (DDG-89)
> 7115 | Seventh Fleet | (ESG-7) - Forward Deployed Naval Forces Japan
America Class: USS America (LHA-6)
San Antonio Class: USS New Orleans (LPD-18), USS Green Bay (LPD-20)
Whidbey Island Class: USS Germantown (LSD-42), USS Ashland (LSD-48)
Avenger Class: USS Patriot (MCM-7), USS Pioneer (MCM-9), USS Warrior (MCM-10), USS Chief (MCM-14)

== CHI
> 10000 | PLAN Northern Theater Fleet | Liaoning Carrier Group
Type 001 Liaoning Class: Liaoning
Type 055 Class: Nanchang
Type 052D Class: Xining, Urumqi, Guiyang, Chengdu
Type 054A: Weifang, Linyi, Rizhao
> 10000 | PLAN Northern Theater Fleet | 1st Destroyer Flotilla
Type 052 Class: Harbin, Qingdao
Type 054A: Yantai, Yancheng
Type 056A Class: Weihai, Fushun, Dongying, Qinhuangdao
> 1150 | PLAN Northern Theater Fleet | 10th Destroyer Flotilla
Type 051C Class: Shenyang, Shijiazhuang
Type 052D Class: Qiqihar
Type 054A: Daqing, Binzhou
Type 053H3 Class: Huludao
Type 056 Class: Datong, Yingkou, Dandong
> 10000 | PLAN Northern Theater Fleet | 5th Landing Ship Flotilla
Type 071 Class: Qilianshan
> 10000 | PLAN Northern Theater Fleet | 1st Submarine Base
Type 091 Class: Changzheng 3, Changzheng 4, Changzheng 5
Type 093 Class: Changzheng 13, Changzheng 14
Type 092 Class: Changzheng 6
> 1150 | PLAN Northern Theater Fleet | 12th Submarine Flotilla
Type 039 Class: Chángchēng-320, Chángchēng-323, Chángchēng-324
Type 039A Class: Chángchēng-334, Chángchēng-335, Chángchēng-341, Chángchēng-342
Type 035G Class: Chángchēng-358, Chángchēng-359, Chángchēng-360, Chángchēng-361
> 9974 | PLAN Eastern Theater Fleet | 3rd Destroyer Flotilla
Type 052C Class: Changchun, Zhengzhou, Jinan, Xi'an
Type 052D Class: Xiamen, Nanjing, Zibo
Type 054A: Zhoushan, Xuzhou, Huanggang, Yangzhou
> 9974 | PLAN Eastern Theater Fleet | 6th Destroyer Flotilla
SOV/Sovremennyy Class: Hangzhou, Fuzhou, Taizhou, Ningbo
Type 052D Class: Taiyuan
Type 054A: Yiyang, Changzhou, Xiangtan, Jingzhou, Anyang
Type 054 Class: Ma'anshan, Wenzhou
Type 053H3 Class: Jiaxing, Lianyungang, Putian, Sanming
> 7071 | PLAN Eastern Theater Fleet | Corvette Flotilla
Type 056 Class: Bengbu, Shangrao, Ji'an, Quanzhou, Baoding, Heze, Tongren, Suqian
Type 056A Class: Ningde, Huai'an, Sanmenxia, Xinyang, Yiwu, Ezhou
Type 022 Class: 2208, 2209, 2210, 2211, 2212, 2213, 2214, 2215
> 12076 | PLAN Eastern Theater Fleet | 5th Landing Ship Flotilla
Type 071 Class: Yimengshan, Longhushan
> 9974 | PLAN Eastern Theater Fleet | 22nd Submarine Flotilla
SOV/Kilo Class: Chángchēng-364, Chángchēng-365
SOV/Improved Kilo Class: Chángchēng-366, Chángchēng-367, Chángchēng-368, Chángchēng-369, Chángchēng-370, Chángchēng-371
> 9974 | PLAN Eastern Theater Fleet | 42nd Submarine Flotilla
Type 039 Class: Chángchēng-314, Chángchēng-315, Chángchēng-316, Chángchēng-317, Chángchēng-318
Type 039A Class: Chángchēng-330, Chángchēng-331, Chángchēng-332, Chángchēng-333, Chángchēng-336, Chángchēng-337, Chángchēng-338, Chángchēng-339, Chángchēng-340
> 994 | PLAN Southern Theater Fleet | Shandong Carrier Group
Type 002 Class: Shandong
Type 052D Class: Kunming, Changsha, Hefei, Yinchuan
Type 054A: Sanya, Hengyang, Yulin
> 11981 | PLAN Southern Theater Fleet | 9th Destroyer Flotilla
Type 052C Class: Lanzhou, Haikou
Type 052B Class: Guangzhou, Wuhan
Type 051B Class: Shenzhen
Type 052D Class: Hohhot
Type 054A: Huangshan, Yuncheng, Hengshui, Liuzhou, Yueyang, Xuchang, Xianning, Zaozhuang
> 11981 | PLAN Southern Theater Fleet | 2nd Destroyer Flotilla
Type 051G Class: Zhanjiang, Zhuhai
Type 053H3 Class: Yichang, Huaihua, Xiangyang, Luoyang, Mianyang
> 11981 | PLAN Southern Theater Fleet | 26th Corvette Flotilla
Type 056 Class: Meizhou, Baise, Jieyang, Qingyuan, Luzhou, Chaozhou, Huizhou, Qinzhou, Yunfu
Type 056A Class: Zhuzhou, Huangshi, Suzhou, Qujing, Liupanshui, Hanzhong, Guangyuan, Suining, Tongliao
Type 022 Class: 2216, 2217, 2218, 2219, 2220, 2221, 2222, 2223
> 994 | PLAN Southern Theater Fleet | 6th Landing Ship Flotilla
Type 071 Class: Kunlunshan, Jinggangshan, Changbaishan, Wuzhishan
> 994 | PLAN Southern Theater Fleet | 2nd Submarine Base
Type 094 Class: Changzheng 9, Changzheng 10, Changzheng 11, Changzheng 12, Changzheng 17, Changzheng 18
Type 093 Class: Changzheng 7, Changzheng 8, Changzheng 15, Changzheng 16
> 994 | PLAN Southern Theater Fleet | 32nd Submarine Flotilla
SOV/Improved Kilo Class: Chángchēng-372, Chángchēng-373, Chángchēng-374, Chángchēng-375
Type 039 Class: Chángchēng-321, Chángchēng-322, Chángchēng-325, Chángchēng-326, Chángchēng-327
> 11981 | PLAN Southern Theater Fleet | 52nd Submarine Flotilla
Type 039A Class: Chángchēng-343, Chángchēng-344, Chángchēng-345, Chángchēng-346
Type 035G Class: Chángchēng-305, Chángchēng-306, Chángchēng-307, Chángchēng-308
Type 035B Class: Chángchēng-309, Chángchēng-310, Chángchēng-311, Chángchēng-312, Chángchēng-313

== SOV
> 3134 | Northern Fleet | 43rd Missile Ship Division
Kuznetsov Class: Admiral Kuznetsov
Improved Kirov Class: Pyotr Velikiy
Slava Class: Marshal Ustinov
Admiral Gorshkov Class: Admiral Gorshkov, Admiral Kasatonov
> 3134 | Northern Fleet | 2nd Anti-Submarine Ship Division
Udaloy Class: Severomorsk, Admiral Levchenko, Vice-Admiral Kulakov
Udaloy II Class: Admiral Chabanenko
> 3134 | Northern Fleet | 7th Coastal Defence Brigade
Grisha V Class: Brest, Yunga, Monchegorsk, Snezhnogorsk
Nanuchka III Class: Aysberg, Rassvet
Sonya Class: Yadrin, Yelnya, Kolomna, Polyarnyy, Solovetskiy Yunga
> 312 | Northern Fleet | 43rd Division of Water Region Patrol Ships
Grisha V Class: Naryan-Mar, Onega
> 11047 | Northern Fleet | 121st Landing Ship Brigade
Ivan Gren Class: Ivan Gren
Ropucha I Class: Aleksandr Otrakovskiy, Olenegorskiy Gornyak, Kondopoga, Georgiy Pobedonosets
> 3134 | Northern Fleet | 31st Submarine Division
Borei Class: K-535 Yuriy Dolgorukiy, K-549 Knyaz Vladimir
Delta IV Class: K-51 Verkhoturye, K-84 Ekaterinburg, K-114 Tula, K-117 Bryansk, K-18 Karelia, K-407 Novomoskovsk
> 312 | Northern Fleet | Belomorsk Naval Base
Typhoon Class: K-208 Dmitriy Donskoy
> 3134 | Northern Fleet | 24th Submarine Division
Akula Class: K-461 Volk, K-328 Leopard, K-154 Tigr, K-157 Vepr, K-335 Gepard, K-317 Pantera
> 3134 | Northern Fleet | 7th and 11th Submarine Divisions
Yasen Class: K-560 Severodvinsk
Sierra Class: B-534 Nizhniy Novgorod, B-336 Pskov
Victor Class: B-138 Obninsk, B-414 Daniil Moskovskiy, B-448 Tambov
Oscar Class: K-119 Voronezh, K-410 Smolensk, K-266 Orel
> 3134 | Northern Fleet | 161st Submarine Brigade
Kilo Class: B-459 Vladikavkaz, B-471 Magnitogorsk, B-177 Lipetsk, B-800 Kaluga, B-808 Yaroslavl
Lada Class: B-585 Sankt-Peterburg
> 3134 | Northern Fleet | Auxiliary Fleet
Dubna: Dubna
Pr. 1559-V 'Morskoy Prostor': Sergey Osipov
Pr. 304: PM-69
> 3468 | Black Sea Fleet | 30th Surface Ship Division
Slava Class: Moskva
Admiral Grigorovich Class: Admiral Grigorovich, Admiral Essen, Admiral Makarov
Krivak I Class: Ladnyy
Krivak II Class: Pytlivyy
> 3468 | Black Sea Fleet | 41st Missile Boat Brigade
Bora Class: Bora, Samum
Nanuchka III Class: Shtil, Mirazh
Tarantul Class: Burya, Shuya, R-109, Naberezhnye Chelny, Ivanovets
Buyan-M Class: Vyshniy Volochyok, Orekhovo-Zuyevo, Ingushetiya
> 3468 | Black Sea Fleet | 68th Coastal Defence Ship Brigade
Grisha I/III Class: Aleksandrovets, Muromets, Suzdalets
Natya Class: Ivan Golubets, Vice-Admiral Zhukov, Turbinist, Kovrovets
Alexandrit Class: Ivan Antonov, Vladimir Yemelyanov
> 11668 | Black Sea Fleet | 184th Novorossiysk Coastal Defence Brigade
Grisha I/III Class: Kasimov, Povorino, Yeysk
Vasily Bykov Class: Vasily Bykov, Dmitriy Rogachev
Natya Class: Zheleznyakov, Valentin Pikul, Vice-Admiral Zakharyin
> 3468 | Black Sea Fleet | 197th Landing Ship Brigade
Alligator I/II Class: Orsk
Alligator IV Class: Nikolay Filchenkov
Alligator III Class: Saratov
Ropucha I Class: Tsezar Kunikov, Novocherkassk, Yamal
Ropucha II Class: Azov
> 11668 | Black Sea Fleet | 4th Independent Submarine Brigade
Improved Kilo Class: B-261 Novorossiysk, B-237 Rostov-na-Donu, B-262 Staryy Oskol, B-265 Krasnodar, B-268 Velikiy Novgorod, B-271 Kolpino
Kilo Class: B-871 Alrosa
> 3468 | Black Sea Fleet | Auxiliary Fleet
Pr. 1559-V 'Morskoy Prostor': Ivan Bubnov
Pr. 304: PM-56, PM-138
> 6332 | Baltic Fleet | 128th Surface Ship Brigade
Sovremennyy Class: Nastoychivyy
Neustrashimyy Class: Neustrashimyy, Yaroslav Mudryy
Steregushchiy Class: Steregushchiy, Soobrazitelnyy, Boykiy, Stoykiy
> 6332 | Baltic Fleet | 36th Missile Ship Brigade
Nanuchka III Class: Zyb, Geyzer, Passat, Liven
Tarantul Class: Kuznetsk, Dimitrovgrad, Morshansk, Zarechnyy, Chuvashiya
Buyan-M Class: Zelenyy Dol, Serpukhov
Karakurt Class: Mytishchi, Sovetsk
> 6332 | Baltic Fleet | 64th Water Region Protection Brigade
Parchim Class: Aleksin, Kabardino-Balkariya, Kalmykiya
Sonya Class: Novocheboksarsk, Aleksey Lebedev, Sergey Kolbasyev, Leonid Sobolev
Alexandrit Class: Aleksandr Obukhov
> 6332 | Baltic Fleet | 71st Landing Ship Brigade
Ropucha I Class: Kaliningrad, Minsk, Aleksandr Shabalin
Ropucha II Class: Korolev
> 3151 | Baltic Fleet | Leningrad Naval Base
Parchim Class: Urengoy, Kazanets, Zelenodolsk
Kilo Class: B-806 Dmitrov
> 957 | Pacific Fleet | 36th Surface Ship Division
Slava Class: Varyag
Sovremennyy Class: Bystryy
> 957 | Pacific Fleet | 44th Anti-Submarine Ship Brigade
Udaloy Class: Marshal Shaposhnikov, Admiral Tributs, Admiral Vinogradov, Admiral Panteleyev
Steregushchiy Class: Sovershennyy, Gromkiy
> 957 | Pacific Fleet | 165th Surface Ship Brigade
Grisha V Class: Koreyets, Sovetskaya Gavan, Metel, Ust-Ilimsk
Tarantul Class: R-14, R-18, R-19, R-20, R-24, R-29, R-79, R-261, R-297, R-298
Sonya Class: BT-100, BT-114, BT-232, BT-245
> 957 | Pacific Fleet | 100th Landing Ship Brigade
Alligator IV Class: Nikolay Vilkov
Ropucha I Class: Oslyabya, Admiral Nevelskoy
Ropucha II Class: Peresvet
> 7878 | Pacific Fleet | 114th Coastal Defence Brigade
Grisha V Class: MPK-82, MPK-107, Kholmsk
Nanuchka III Class: Smerch, Iney, Moroz, Razliv
> 7878 | Pacific Fleet | 25th Submarine Division
Borei Class: K-550 Aleksandr Nevskiy, K-551 Vladimir Monomakh
Delta III Class: K-44 Ryazan
> 7878 | Pacific Fleet | 10th Submarine Division
Oscar Class: K-456 Tver, K-186 Omsk, K-150 Tomsk, K-132 Irkutsk, K-442 Chelyabinsk
Akula Class: K-331 Magadan, K-391 Bratsk, K-419 Kuzbass, K-295 Samara
> 957 | Pacific Fleet | 19th Submarine Brigade
Kilo Class: B-187 Komsomolsk-na-Amure, B-190 Krasnokamensk, B-345 Mogocha, B-394 Nurlat, B-464 Ust-Kamchatsk, B-494 Ust-Bolsheretsk
Improved Kilo Class: B-274 Petropavlovsk-Kamchatskiy
> 957 | Pacific Fleet | Auxiliary Fleet
Dubna: Pechenga, Irkut
Pr. 1559-V 'Morskoy Prostor': Boris Butoma
Pr. 304: PM-59, PM-15
> 3668 | Caspian Flotilla | 106th Water Region Patrol Brigade
Gepard Class: Tatarstan, Dagestan
Buyan Class: Astrakhan, Volgodonsk, Makhachkala
Buyan-M Class: Grad Sviyazhsk, Uglich, Velikiy Ustyug
Tarantul Class: Stupinets

== ENG
> 9458 | Royal Navy Surface Fleet | UK Carrier Strike Group - HMNB Portsmouth
Queen Elizabeth Carrier: HMS Queen Elizabeth (R08), HMS Prince of Wales (R09)
Type 45 Daring Class: HMS Daring (D32), HMS Dauntless (D33), HMS Diamond (D34), HMS Dragon (D35), HMS Defender (D36), HMS Duncan (D37)
> 9458 | Royal Navy Surface Fleet | Portsmouth Flotilla
Type 23 Class: HMS Lancaster (F229), HMS Iron Duke (F234), HMS Westminster (F237), HMS Richmond (F239), HMS Kent (F78), HMS St Albans (F83)
> 540 | Royal Navy Surface Fleet | Devonport Flotilla
Type 23 Class: HMS Argyll (F231), HMS Monmouth (F235), HMS Montrose (F236), HMS Northumberland (F238), HMS Portland (F79), HMS Sutherland (F81), HMS Somerset (F82)
> 540 | Royal Navy Surface Fleet | Littoral Strike Group
Albion Class: HMS Albion (L14), HMS Bulwark (L15)
Bay Class: RFA Lyme Bay (L3007), RFA Mounts Bay (L3008), RFA Cardigan Bay (L3009)
> 9458 | Royal Navy Surface Fleet | 2nd Mine Countermeasures Squadron and Overseas Patrol Squadron
Hunt Class: HMS Ledbury (M30), HMS Cattistock (M31), HMS Brocklesby (M33), HMS Middleton (M34), HMS Chiddingfold (M37), HMS Hurworth (M39)
River Class: HMS Tyne (P281), HMS Severn (P282), HMS Mersey (P283), HMS Medway (P223), HMS Trent (P224)
Archer Class: HMS Express (P163), HMS Explorer (P164), HMS Example (P165), HMS Exploit (P167), HMS Archer (P264), HMS Biter (P270), HMS Smiter (P272), HMS Pursuer (P273), HMS Blazer (P279), HMS Puncher (P291), HMS Charger (P292), HMS Ranger (P293), HMS Trumpeter (P294)
> 4135 | Royal Navy Surface Fleet | Gibraltar Squadron
Archer Class: HMS Dasher (P280)
> 14578 | Royal Navy Surface Fleet | Falkland Islands Patrol - Mare Harbour
River Class: HMS Forth (P222)
> 6395 | Royal Navy Surface Fleet | 1st Mine Countermeasures Squadron - HMNB Clyde
Sandown Class: HMS Penzance (M106), HMS Pembroke (M107), HMS Grimsby (M108), HMS Bangor (M109), HMS Ramsey (M110), HMS Blyth (M111), HMS Shoreham (M112)
Archer Class: HMS Tracker (P274), HMS Raider (P275)
> 6395 | Royal Navy Submarine Service | Faslane Flotilla - HMNB Clyde
Vanguard Class: HMS Vanguard (S28), HMS Victorious (S29), HMS Vigilant (S30), HMS Vengeance (S31)
Astute Class: HMS Astute (S119), HMS Ambush (S120), HMS Artful (S121), HMS Audacious (S122)
> 540 | Royal Navy Submarine Service | Devonport Submarines
Trafalgar Class: HMS Trenchant (S91), HMS Talent (S92), HMS Triumph (S93)

== FRA
> 911 | Force d'action navale | Groupe Aéronaval
Charles de Gaulle Class: Charles de Gaulle (R91)
Horizon Class: Forbin (D620), Chevalier Paul (D621)
Cassard Class: Jean Bart (D615)
Aquitaine Class: Provence (D652), Languedoc (D653), Auvergne (D654)
> 911 | Force d'action navale | Force amphibie
Mistral Class: Mistral (L9013), Tonnerre (L9014), Dixmude (L9015)
> 911 | Force d'action navale | Force d'action navale Méditerranée
La Fayette Class: La Fayette (F710), Surcouf (F711), Courbet (F712), Aconit (F713), Guépratte (F714)
D'Estienne d'Orves Class: Commandant Birot (F796), Commandant Bouan (F797), Commandant Ducuing (F795), Enseigne de vaisseau Jacoubet (F794), Premier-Maître L'Her (F792)
Tripartite Class: Capricorne (M653), Lyre (M648), Orion (M645)
> 3552 | Force d'action navale | Force d'action navale Atlantique
Georges Leygues Class: Latouche-Tréville (D646)
Aquitaine Class: Aquitaine (D650), Bretagne (D655), Normandie (D651)
D'Estienne d'Orves Class: Commandant Blaison (F793)
Tripartite Class: Andromède (M643), Pégase (M644), Croix du Sud (M646), Aigle (M647), Sagittaire (M650), Cassiopée (M642), Céphée (M652)
Flamant Class: Flamant (P676), Cormoran (P677), Pluvier (P678)
Lapérouse Class: Lapérouse (A791), Borda (A792), Laplace (A793)
> 911 | Forces sous-marines | Escadrille des sous-marins nucléaires d'attaque
Rubis Class: Rubis (S601), Casablanca (S603), Émeraude (S604), Améthyste (S605)
> 3552 | Forces sous-marines | Force océanique stratégique
Triomphant Class: Le Triomphant (S616), Le Téméraire (S617), Le Vigilant (S618), Le Terrible (S619)
> 13017 | Zone maritime - Océan Indien | Zone maritime - Océan Indien
Floréal Class: Floréal (F730), Nivôse (F732)
> 12148 | Zone maritime - Polynésie | Zone maritime - Polynésie
Floréal Class: Prairial (F731)
Lapérouse Class: Arago (A794)
> 177 | Zone maritime - Caraïbes | Zone maritime - Caraïbes
Floréal Class: Ventôse (F733), Germinal (F735)
> 12132 | Zone maritime - Pacifique | Zone maritime - Pacifique
Floréal Class: Vendémiaire (F734)
P400 Class: La Glorieuse (P686)

== RAJ
> 1273 | Western Naval Command | Carrier Task Force
Vikramaditya Class: INS Vikramaditya
Kolkata Class: INS Kolkata, INS Kochi, INS Chennai
SOV/Talwar Class - Batch III: INS Teg, INS Tarkash, INS Trikand
> 1349 | Western Naval Command | Western Fleet
Delhi Class: INS Delhi, INS Mysore, INS Mumbai
SOV/Talwar Class - Batch I: INS Talwar, INS Trishul, INS Tabar
Brahmaputra Class: INS Brahmaputra, INS Betwa, INS Beas
Khukri Class: INS Kirpan, INS Karmuk, INS Kuthar
SOV/Tarantul Class: INS Vibhuti, INS Vipul, INS Vinash, INS Vidyut, INS Prabal, INS Pralaya
SOV/Abhay Class: INS Ajay, INS Akshay, INS Agray
Saryu Class: INS Saryu, INS Sunayna, INS Suvarna, INS Trinkand
> 1349 | Western Naval Command | Western Submarine Force
Kalvari Class: INS Kalvari, INS Khanderi
GER/Type 209 Class: INS Shishumar, INS Shankush, INS Shalki, INS Shankul
Sindhughosh Class - Torpedo Variant: INS Sindhughosh, INS Sindhuratna, INS Sindhuraj, INS Sindhukesari
> 10255 | Eastern Naval Command | Eastern Fleet
Rajput Class: INS Rana, INS Rajput, INS Ranvijay, INS Ranvir
Shivalik Class: INS Shivalik, INS Satpura, INS Sahyadri
Kamorta Class: INS Kamorta, INS Kadmatt, INS Kiltan, INS Kavaratti
Khukri Class: INS Khukri, INS Khanjar, INS Kora, INS Kirch, INS Kulish
Saryu Class: INS Sumedha, INS Sumitra, INS Sukanya
USA/Austin Class: INS Jalashwa
> 10255 | Eastern Naval Command | Eastern Submarine Force
Arihant Class: INS Arihant
SOV/Akula Class: INS Chakra
Sindhughosh Class - Torpedo Variant: INS Sindhudhvaj, INS Sindhuvir, INS Sindhukirti
Sindhughosh Class - Mine Warfare Variant: INS Sindhuvijay, INS Sindhurashtra

== JAP
> 9998 | Fleet Escort Force | Escort Flotilla 1
Izumo Class: JS Izumo (DDH-183)
Kongo Class: JS Kirishima (DDG-174)
Maya Class: JS Maya (DDG-179)
Hatakaze Class: JS Shimakaze (DDG-172)
Murasame Class: JS Murasame (DD-101), JS Ikazuchi (DD-107), JS Inazuma (DD-105), JS Samidare (DD-106)
Takanami Class: JS Takanami (DD-110), JS Onami (DD-111)
Akizuki Class: JS Teruzuki (DD-116)
> 1158 | Fleet Escort Force | Escort Flotilla 2
Hyūga Class: JS Ise (DDH-182)
Kongo Class: JS Kongo (DDG-173), JS Chokai (DDG-176)
Atago-class destroyer: JS Ashigara (DDG-178)
Murasame Class: JS Harusame (DD-102), JS Ariake (DD-109), JS Akebono (DD-108)
Takanami Class: JS Suzunami (DD-114)
Akizuki Class: JS Akizuki (DD-115)
Asahi Class: JS Asahi (DD-119)
> 1136 | Fleet Escort Force | Escort Flotilla 3
Hyūga Class: JS Hyuga (DDH-181)
Kongo Class: JS Myoko (DDG-175)
Atago-class destroyer: JS Atago (DDG-177)
Takanami Class: JS Makinami (DD-112)
Akizuki Class: JS Suzutsuki (DD-117), JS Fuyuzuki (DD-118)
Asahi Class: JS Shiranui (DD-120)
Murasame Class: JS Yudachi (DD-103), JS Kirisame (DD-104)
> 1092 | Fleet Escort Force | Escort Flotilla 4
Izumo Class: JS Kaga (DDH-184)
Takanami Class: JS Sazanami (DD-113)
Hatsuyuki Class: JS Matsuyuki (DD-130)
Asagiri Class: JS Umigiri (DD-158)
Abukuma Class: JS Abukuma (DE-229), JS Tone (DE-234)
> 9859 | Fleet Escort Force | Coastal Escort Divisions
Asagiri Class: JS Asagiri (DD-151), JS Yamagiri (DD-152), JS Yugiri (DD-153), JS Amagiri (DD-154), JS Hamagiri (DD-155), JS Setogiri (DD-156), JS Sawagiri (DD-157)
Abukuma Class: JS Jintsu (DE-230), JS Oyodo (DE-231), JS Sendai (DE-232), JS Chikuma (DE-233)
> 1092 | Mine Warfare Force | Landing Ship Squadron 1
Osumi Class: JS Osumi (LST-4001), JS Shimokita (LST-4002), JS Kunisaki (LST-4003)
Uraga Class: JS Uraga (MST-463), JS Bungo (MST-464)
> 9998 | JMSDF Submarine Fleet | Submarine Flotilla 2
Sōryū Class: JS Zuiryu (SS-505), JS Kokuryu (SS-506), JS Seiryu (SS-509), JS Shoryu (SS-510), JS Unryu (SS-502)
Oyashio Class: JS Takashio (SS-597), JS Yaeshio (SS-598), JS Setoshio (SS-599), JS Uzushio (SS-592), JS Narushio (SS-595)
> 1092 | JMSDF Submarine Fleet | Submarine Flotilla 1
Sōryū Class: JS Soryu (SS-501), JS Hakuryu (SS-503), JS Kenryu (SS-504), JS Jinryu (SS-507), JS Sekiryu (SS-508), JS Oryu (SS-511)
Oyashio Class: JS Makishio (SS-593), JS Isoshio (SS-594), JS Kuroshio (SS-596), JS Mochishio (SS-600), JS Michishio (TSS-3609), JS Oyashio (TSS-3608)

== KOR
> 12011 | First Fleet | First Fleet
Gwanggaeto the Great Class: Yang Manchun (DDH-973)
Ulsan Class: Busan (FF-959), Cheongju (FF-961)
Incheon Class: Gangwon (FFG-815), Donghae (FFG-822)
Pohang Class: Sokcho (PCC-778), Andong (PCC-771), Wonju (PCC-769)
Yoon Youngha Class: Park Dong-hyuk, Hwang Do-hyun, Jo Cheon-hyung, Han Sang-guk
> 3308 | Second Fleet | Second Fleet
Gwanggaeto the Great Class: Eulji Mundeok (DDH-972)
Ulsan Class: Jeonnam (FF-957)
Incheon Class: Incheon (FFG-811), Gyeonggi (FFG-812), Jeonbuk (FFG-813), Chungbuk (FFG-816)
Daegu Class: Daegu (FFG-818)
Pohang Class: Seongnam (PCC-775), Gongju (PCC-785), Bucheon (PCC-773), Jecheon (PCC-776)
Yoon Youngha Class: Yoon Youngha, Han Mun-sik, Seo Hu-won, Park Dong-jin
> 10110 | Third Fleet | Third Fleet
Gwanggaeto the Great Class: Gwanggaeto the Great (DDH-971)
Ulsan Class: Jeju (FF-958)
Incheon Class: Gwangju (FFG-817)
Pohang Class: Suncheon (PCC-767), Iksan (PCC-768), Namwon (PCC-781), Gwangmyeong (PCC-782), Sinseong (PCC-783)
Yoon Youngha Class: Hyun Si-hak, Jeong Geung-mo, Ji Deok-chil, Im Byeong-rae, Hong Dae-seon
> 1177 | Maritime Task Flotilla 7 | Maritime Task Flotilla 7
Sejong the Great Class: Sejong the Great (DDG-991), Yulgok Yi I (DDG-992), Seoae Ryu Seong-ryong (DDG-993)
Chungmugong Yi Sun-sin Class: Chungmugong Yi Sun-sin (DDH-975), Munmu the Great (DDH-976), Dae Jo-yeong (DDH-977), Wang Geon (DDH-978), Gang Gam-chan (DDH-979), Choe Yeong (DDH-981)
> 4056 | Amphibious Flotilla 5 | Amphibious Flotilla 5
Dokdo Class: Dokdo (LPH-6111)
Cheon Wang Bong Class: Cheon Wang Bong (LST-686), Cheon Ja Bong (LST-687), Il Chul Bong (LST-688), No Jeok Bong (LST-689)
> 4056 | Submarine Force Command | Submarine Force Command
Jang Bogo Class: Jang Bogo (SS-061), Lee Cheon (SS-062), Choi Museon (SS-063), Park Wi (SS-065), Lee Jongmu (SS-066), Jeong Un (SS-067), Lee Sunsin (SS-068), Na Daeyong (SS-069), Lee Eokgi (SS-071)
Son Won-il Class: Son Won-il (SS-072), Jeong Ji (SS-073), An Jung-geun (SS-075), Kim Jwa-jin (SS-076), Yun Bong-gil (SS-077), Yu Gwan-sun (SS-078), Hong Beom-do (SS-079), Lee Beom-seok (SS-081), Shin Dol-seok (SS-082)

== ITA
> 11837 | Comando dei Sommergibili | Comando dei Sommergibili
Sauro Class: Salvatore Pelosi (S522), Giuliano Prini (S523), Primo Longobardo (S524), Gianfranco Gazzana Priaroggia (S525)
Todaro Class: Salvatore Todaro (S526), Scirè (S527), Pietro Venuti (S528), Romeo Romei (S529)
> 14604 | Prima Divisione Navale | Prima Divisione Navale - La Spezia
Bergamini Class: Virginio Fasan (F591), Carabiniere (F593), Alpino (F594), Luigi Rizzo (F595), Federico Martinengo (F596)
Maestrale Class: Grecale (F571), Libeccio (F572)
Andrea Doria Class: Andrea Doria (D553)
> 11837 | Seconda Divisione Navale | Seconda Divisione Navale - Taranto
Cavour Class: Cavour (C550)
Giuseppe Garibaldi Class: Giuseppe Garibaldi (C551)
Andrea Doria Class: Caio Duilio (D554)
Durand de la Penne Class: Luigi Durand de la Penne (D560), Francesco Mimbelli (D561)
Bergamini Class: Carlo Bergamini (F590), Carlo Margottini (F592), Antonio Marceglia (F597)
Maestrale Class: Zeffiro (F577)
> 9582 | Terza Divisione Navale | Terza Divisione Navale - Brindisi
San Giorgio Class: San Giorgio (L9892), San Marco (L9893), San Giusto (L9894)
> 4014 | Comando Forze da Pattugliamento | Comando Forze da Pattugliamento - Augusta
Cassiopea Class: Cassiopea (P401), Libra (P402), Spica (P403), Vega (P404)
Comandanti Class: Comandante Cigala Fulgosi (P490), Comandante Borsini (P491), Comandante Bettica (P492), Comandante Foscari (P493)
Sirio Class: Sirio (P409), Orione (P410)

== SPR
> 279 | Grupo de Acción Naval 2 | Grupo Anfibio y de Proyección
Juan Carlos I Class: SPS Juan Carlos I (L61)
Galicia Class: SPS Galicia (L51), SPS Castilla (L52)
> 758 | Grupo de Acción Naval 1 | 31. Escuadrilla de Superficie
Álvaro de Bazán Class: SPS Álvaro de Bazán (F101), SPS Almirante Juan de Borbón (F102), SPS Blas de Lezo (F103), SPS Méndez Núñez (F104), SPS Cristóbal Colón (F105)
> 279 | Grupo de Acción Naval 2 | 41. Escuadrilla de Escoltas
Santa María Class - Batch #1: SPS Santa María (F81), SPS Victoria (F82), SPS Numancia (F83), SPS Reina Sofía (F84)
Santa María Class - Batch #2: SPS Navarra (F85), SPS Canarias (F86)
> 13071 | Fuerza de Acción Marítima | Mando Naval de Canarias
Meteoro Class: SPS Meteoro (P41), SPS Rayo (P42), SPS Relámpago (P43), SPS Tornado (P44)
> 6906 | Fuerza de Acción Marítima | Fuerza de Acción Marítima - Cartagena
Meteoro Class: SPS Audaz (P45), SPS Furor (P46)
Descubierta Class - Surface Warfare Batch: SPS Infanta Elena (P76), SPS Infanta Cristina (P77)
Chilreu Patrol Class: SPS Chilreu (P61), SPS Alborán (P62), SPS Arnomendi (P63), SPS Tarifa (P64)
Serviola Patrol Class: SPS Serviola (P71), SPS Centinela (P72), SPS Vigía (P73), SPS Atalaya (P74)
Segura Class: SPS Segura (M31), SPS Sella (M32), SPS Tambre (M33), SPS Turia (M34), SPS Duero (M35), SPS Tajo (M36)
> 6906 | Flotilla de Submarinos | Flotilla de Submarinos
Agosta Class: SPS Tramontana (S74), SPS Galerna (S71)

== GER
> 241 | Einsatzflottille 2 | 2. Fregattengeschwader
Brandenburg Class: Brandenburg (F215), Schleswig-Holstein (F216), Bayern (F217), Mecklenburg-Vorpommern (F218)
Sachsen Class: Sachsen (F219), Hamburg (F220), Hessen (F221)
> 241 | Einsatzflottille 2 | 4. Fregattengeschwader
Baden-Württemberg Class: Baden-Württemberg (F222), Nordrhein-Westfalen (F223)
Bremen Class: Lübeck (F214)
> 321 | Einsatzflottille 1 | 1. Korvettengeschwader
Braunschweig Class: Braunschweig (F260), Magdeburg (F261), Erfurt (F262), Oldenburg (F263), Ludwigshafen am Rhein (F264)
> 6389 | Einsatzflottille 1 | 3. Minensuchgeschwader
Frankenthal Class: Fulda (M1058), Weilheim (M1059), Sulzbach-Rosenberg (M1062), Bad Bevensen (M1063), Grömitz (M1064), Dillingen (M1065), Datteln (M1068), Homburg (M1069), Pegnitz (M1090), Siegburg (M1098)
> 6389 | Einsatzflottille 1 | 1. Ubootgeschwader
Type 212 Class: U-31 (S181), U-32 (S182), U-33 (S183), U-34 (S184), U-35 (S185), U-36 (S186)

== TUR
> 11811 | Kuzey Görev Grubu | Batı Görev Grup Komutanlığı
Gabya Class: TCG Gaziantep (F-490), TCG Giresun (F-491), TCG Gökçeada (F-494), TCG Gediz (F-495)
GER/Yavuz Class: TCG Yavuz (F-240), TCG Fatih (F-242)
Barbaros Class: TCG Barbaros (F-244)
Barbaros Class - Salihreis Subclass: TCG Salihreis (F-246)
Ada Class: TCG Heybeliada (F-511), TCG Büyükada (F-512)
FRA/D'Estienne d'Orves Class: TCG Bozcaada (F-500), TCG Bodrum (F-501), TCG Bartın (F-504)
> 11829 | Kuzey Görev Grubu | Hücumbot Filosu
Kılıç I Class: TCG Kılıç (P-330), TCG Kalkan (P-331), TCG Mızrak (P-332), TCG Tufan (P-333), TCG Meltem (P-334), TCG İmbat (P-335), TCG Zıpkın (P-336), TCG Atak (P-337), TCG Bora (P-338)
Yıldız Class: TCG Yıldız (P-348), TCG Karayel (P-349)
Rüzgar Class: TCG Rüzgar (P-344), TCG Poyraz (P-345), TCG Gurbet (P-346), TCG Fırtına (P-347)
Doğan Class: TCG Doğan (P-340), TCG Martı (P-341), TCG Tayfun (P-342), TCG Volkan (P-343)
> 4112 | Güney Görev Grubu | Güney Görev Grup Komutanlığı
Gabya Class: TCG Gemlik (F-492), TCG Gelibolu (F-493), TCG Gökova (F-496), TCG Göksu (F-497)
GER/Yavuz Class: TCG Turgutreis (F-241), TCG Yıldırım (F-243)
Barbaros Class: TCG Oruçreis (F-245)
Barbaros Class - Salihreis Subclass: TCG Kemalreis (F-247)
Ada Class: TCG Burgazada (F-513), TCG Kınalıada (F-514)
FRA/D'Estienne d'Orves Class: TCG Bandırma (F-502), TCG Beykoz (F-503), TCG Bafra (F-505)
> 4112 | Amfibi Görev Grubu | Çıkarma Filosu
Bayraktar Class: TCG Bayraktar (L-402), TCG Sancaktar (L-403)
> 11811 | Denizaltı Filosu | Denizaltı Filotillası
Type 209 Class - Ay Variant: TCG Batıray (S-349), TCG Yıldıray (S-350), TCG Doğanay (S-351), TCG Dolunay (S-352)
Type 209 Class - Preveze Variant: TCG Preveze (S-353), TCG Sakarya (S-354), TCG 18 Mart (S-355), TCG Anafartalar (S-356), TCG Gür (S-357), TCG Çanakkale (S-358), TCG Burakreis (S-359), TCG Birinci İnönü (S-360)

== PER
> 14619 | The Northern Fleet | Caspian Sea Taskforce
Moudge Class: IRIS Damavand
Sina Class: IRIS Joshan, IRIS Paykan, IRIS Derafsh, IRIS Separ
Hamzeh Class: IRIS Hamzeh
> 7982 | The Southern Fleet | Persian Gulf Taskforce
Alvand Class: IRIS Alvand, IRIS Alborz, IRIS Sabalan
Moudge Class: IRIS Jamaran, IRIS Sahand
Bayandor Class: IRIS Bayandor, IRIS Naghdi
Kaman Class: IRIS Kaman, IRIS Zoubin, IRIS Khadang, IRIS Falakhon, IRIS Shamshir, IRIS Gorz, IRIS Gardouneh, IRIS Khanjar, IRIS Neyzeh, IRIS Tabarzin
Hengam Class: IRIS Hengam, IRIS Larak, IRIS Tonb, IRIS Lavan
> 7982 | The Southern Fleet | Submarine Command
SOV/Kilo Class: IRIS Tareq, IRIS Noor, IRIS Yunes
Fateh Class: IRIS Fateh
Ghadir Class: IRIS Ghadir 942, IRIS Ghadir 943, IRIS Ghadir 944, IRIS Ghadir 945, IRIS Ghadir 946, IRIS Ghadir 947, IRIS Ghadir 948, IRIS Ghadir 949, IRIS Ghadir 950, IRIS Ghadir 951, IRIS Ghadir 952, IRIS Ghadir 953

== ISR
> 1065 | 7th Flotilla | 7th Flotilla
GER/Dolphin Class: INS Dolphin, INS Leviathan, INS Tekumah
GER/Dolphin II Class: INS Tanin, INS Rahav
> 1065 | 3rd Flotilla | 3rd Flotilla
Sa'ar 5 Class: INS Eilat, INS Lahav, INS Hanit
Sa'ar 4.5 Hetz Class: INS Romach, INS Keshet, INS Hetz, INS Kidon, INS Tarshish, INS Yaffo, INS Herev, INS Sufa

== BRA
> 10980 | Marinha do Brasil | Esquadra
ENG/Ocean Class: NAM Atlântico (A-140)
FRA/Foudre Class: NDM Bahia (G-40)
Niterói Class: Defensora (F-41), Constituição (F-42), Liberal (F-43), Independência (F-44), União (F-45)
ENG/Type 22 Class - Broadsword Class: Greenhalgh (F-46), Rademaker (F-49)
Inhaúma Class: Júlio de Noronha (V-32)
Inhaúma Class - Barroso Subclass: Barroso (V-34)
> 10980 | Marinha do Brasil | Força de Submarinos
Type 209 Class: Tupi (S-30), Tamoio (S-31), Timbira (S-32), Tapajó (S-33), Tikuna (S-34)
> 5168 | Marinha do Brasil | Distritos Navais
ENG/River Class: Amazonas (P-120), Apa (P-121), Araguari (P-122)
Bracui Class: Bracuí (P-60), Benevente (P-61), Bocaina (P-62), Babitonga (P-63), Macaé (P-70), Macau (P-71)
Imperial Marinheiro Class: Caboclo (V-19)

== AST
> 12406 | Royal Australian Navy | Fleet Base East
Canberra Class: HMAS Canberra (L02), HMAS Adelaide (L01)
ENG/Bay Class: HMAS Choules (L100)
Hobart Class: HMAS Hobart (D39), HMAS Brisbane (D41), HMAS Sydney (D42)
GER/MEKO Anzac Class: HMAS Parramatta (F154), HMAS Ballarat (F155)
Huon Class: HMAS Huon (M82), HMAS Gascoyne (M85), HMAS Diamantina (M86), HMAS Yarra (M87)
> 8228 | Royal Australian Navy | Fleet Base West
GER/MEKO Anzac Class: HMAS Anzac (F150), HMAS Arunta (F151), HMAS Warramunga (F152), HMAS Stuart (F153), HMAS Toowoomba (F156), HMAS Perth (F157)
> 8228 | Royal Australian Navy | Submarine Force
Collins Class - Standard Package: HMAS Collins (S73), HMAS Farncomb (S74), HMAS Dechaineux (S76), HMAS Sheean (S77), HMAS Rankin (S78)
Collins Class - Mine Warfare Package: HMAS Waller (S75)
> 7669 | Royal Australian Navy | Patrol Force - HMAS Coonawarra
Armidale Class: HMAS Armidale (P83), HMAS Larrakia (P84), HMAS Bathurst (P85), HMAS Albany (P86), HMAS Broome (P90), HMAS Glenelg (P96), HMAS Maryborough (P95)
> 4520 | Royal Australian Navy | Patrol Force - HMAS Cairns
Armidale Class: HMAS Ararat (P89), HMAS Bundaberg (P91), HMAS Wollongong (P92), HMAS Childers (P93), HMAS Launceston (P94)

== TAI
> 14701 | Republic of China Navy | 124th and 146th Attack Squadrons
USA/Kidd Class: ROCS Kee Lung (DDG-1801), ROCS Su Ao (DDG-1802), ROCS Tso Ying (DDG-1803), ROCS Ma Kong (DDG-1805)
Cheng Kung Class: ROCS Cheng Kung (FFG-1101), ROCS Cheng Ho (FFG-1103), ROCS Chi Kuang (FFG-1105), ROCS Yueh Fei (FFG-1106), ROCS Tzu I (FFG-1107), ROCS Pan Chao (FFG-1108), ROCS Chang Chien (FFG-1109), ROCS Tian Dan (FFG-1110)
USA/Oliver Hazard Perry Class: ROCS Ming Chuan (FFG-1112), ROCS Feng Chia (FFG-1115)
> 11914 | Republic of China Navy | 168th Fleet
Kang Ding Class: ROCS Kang Ding (FFG-1202), ROCS Si Ning (FFG-1203), ROCS Kun Ming (FFG-1205), ROCS Di Hua (FFG-1206), ROCS Wu Chang (FFG-1207), ROCS Chen De (FFG-1208)
USA/Knox Class: ROCS Lan Yang (FFG-935), ROCS Hwai Yang (FFG-937), ROCS Ning Yang (FFG-938), ROCS Yi Yang (FFG-939), ROCS Fong Yang (FFG-933), ROCS Fen Yang (FFG-934)
> 4096 | Republic of China Navy | 131st Fleet
Tuo Chiang Class: ROCS Tuo Chiang (PGG-618)
Ching Chiang Class: ROCS Ching Chiang (PG-603), ROCS Tan Chiang (PG-605), ROCS Hsin Chiang (PG-606), ROCS Feng Chiang (PG-607), ROCS Tseng Chiang (PG-608), ROCS Kao Chiang (PG-609), ROCS Jing Chiang (PG-610), ROCS Hsian Chiang (PG-611), ROCS Tze Chiang (PG-612), ROCS Po Chiang (PG-614), ROCS Chang Chiang (PG-615), ROCS Chu Chiang (PG-617)
> 11914 | Republic of China Navy | 256th Submarine Squadron
Hai Lung Class: ROCS Hai Lung (SS-793), ROCS Hai Hu (SS-794)
USA/Hai Shih Class: ROCS Hai Shih (SS-791), ROCS Hai Pao (SS-792)

== CAN
> 7361 | Maritime Forces Atlantic | Canadian Fleet Atlantic
Halifax Class: HMCS Halifax, HMCS Ville de Québec, HMCS Toronto, HMCS Montréal, HMCS Fredericton, HMCS Charlottetown, HMCS St. John's
Victoria Class: HMCS Windsor
Kingston Class: HMCS Kingston, HMCS Glace Bay, HMCS Goose Bay, HMCS Moncton, HMCS Shawinigan, HMCS Summerside
> 7259 | Maritime Forces Pacific | Canadian Fleet Pacific
Halifax Class: HMCS Vancouver, HMCS Regina, HMCS Calgary, HMCS Winnipeg, HMCS Ottawa
Victoria Class: HMCS Victoria, HMCS Chicoutimi, HMCS Corner Brook
Kingston Class: HMCS Nanaimo, HMCS Edmonton, HMCS Whitehorse, HMCS Yellowknife, HMCS Saskatoon, HMCS Brandon

== HOL
> 14945 | Koninklijke Marine | Koninklijke Marine
De Zeven Provinciën Class: HNLMS De Zeven Provinciën (F802), HNLMS Tromp (F803), HNLMS De Ruyter (F804), HNLMS Evertsen (F805)
Karel Doorman Class: HNLMS Van Amstel (F831), HNLMS Van Speijk (F828)
Holland Class: HNLMS Holland (P840), HNLMS Zeeland (P841), HNLMS Friesland (P842), HNLMS Groningen (P843)
Rotterdam Class: HNLMS Rotterdam (L800)
Johan de Witt Class: HNLMS Johan de Witt (L801)
Karel Doorman JSS Class: HNLMS Karel Doorman (A833)
Tripartite Class: Makkum (M857), Schiedam (M860), Urk (M861), Zierikzee (M862), Vlaardingen (M863), Willemstad (M864)
Walrus Class: HNLMS Walrus (S802), HNLMS Zeeleeuw (S803), HNLMS Dolfijn (S808), HNLMS Bruinvis (S810)

== BEL
> 6560 | Belgian Navy | Belgian Navy
HOL/Karel Doorman Class: Leopold I (F930), Louise-Marie (F931)
FRA/Tripartite Class: Bellis (M916), Crocus (M917), Lobelia (M921), Narcis (M923), Primula (M924)
FRA/OPV 58 Class: Castor (P901), Pollux (P902)

== DEN
> 394 | 1. Eskadre | 1. Eskadre - Frederikshavn
Thetis Class: HDMS Thetis (F357), HDMS Triton (F358), HDMS Vædderen (F359), HDMS Hvidbjørnen (F360)
Knud Rasmussen Class: HDMS Knud Rasmussen (P570), HDMS Ejnar Mikkelsen (P571), HDMS Lauge Koch (P572)
> 14542 | 2. Eskadre | 2. Eskadre - Korsør
Absalon Class: HDMS Absalon (L16), HDMS Esbern Snare (L17)
Iver Huitfeldt Class: HDMS Iver Huitfeldt (F361), HDMS Peter Willemoes (F362), HDMS Niels Juel (F363)

== NRY
> 122 | Marinen | Fregattvåpenet
Fridtjof Nansen Class: KNM Fridtjof Nansen (F310), KNM Roald Amundsen (F311), KNM Otto Sverdrup (F312), KNM Thor Heyerdahl (F314)
> 122 | Marinen | Korvettvåpenet
Skjold Class: KNM Skjold (P960), KNM Storm (P961), KNM Skudd (P962), KNM Steil (P963), KNM Glimt (P964), KNM Gnist (P965)
> 122 | Marinen | Ubåtvåpenet
Ula Class: KNM Ula (S300), KNM Utsira (S301), KNM Utstein (S302), KNM Utvær (S303), KNM Uthaug (S304), KNM Uredd (S305)

== SWE
> 11215 | Första ubåtsflottiljen | Första ubåtsflottiljen
Gotland Class: HMS Gotland (Gtd), HMS Halland (Hnd), HMS Uppland (Upd)
Västergötland Class: HMS Södermanland (Söd), HMS Östergötland (Ögd)
> 11215 | Tredje sjöstridsflottiljen | Tredje sjöstridsflottiljen
Visby Class: HMS Visby (K31), HMS Helsingborg (K32), HMS Härnösand (K33), HMS Nyköping (K34), HMS Karlstad (K35)
Landsort Class: HMS Koster (M73), HMS Kullen (M74), HMS Vinga (M75)
Carlskrona Class: HMS Carlskrona (P04)
> 6050 | Fjärde sjöstridsflottiljen | Fjärde sjöstridsflottiljen
Göteborg Class: HMS Gävle (K22), HMS Sundsvall (K24)
Stockholm Class: HMS Stockholm (K11), HMS Malmö (K12)
Landsort Class: HMS Ven (M76), HMS Ulvön (M77)
Styrsö Class: HMS Spårö (M12), HMS Sturkö (M14)

== FIN
> 11105 | Merivoimat | Rannikkolaivasto
Hämeenmaa Class: FNS Hämeenmaa (02), FNS Uusimaa (05)
Hamina Class: FNS Hamina (80), FNS Tornio (81), FNS Hanko (82), FNS Pori (83)
Rauma Class: FNS Rauma (70), FNS Raahe (71), FNS Porvoo (72), FNS Naantali (73)
Katanpää Class: FNS Katanpää (40), FNS Purunpää (41), FNS Vahterpää (42)

== POL
> 362 | 3. Flotylla Okrętów | 3. Flotylla Okrętów
USA/Oliver Hazard Perry Class: ORP Generał Kazimierz Pułaski (272), ORP Generał Tadeusz Kościuszko (273)
ORP Kaszub: ORP Kaszub (240)
Ślązak Class: ORP Ślązak (241)
ORP Grom: ORP Orkan (421), ORP Piorun (422), ORP Grom (423)
SOV/Kilo Class: ORP Orzeł (291)
NRY/Kobben Class: ORP Sęp (295), ORP Bielik (296)
> 362 | 8. Flotylla Obrony Wybrzeża | 8. Flotylla Obrony Wybrzeża
Kormoran Class: ORP Kormoran (601)

== EST
> 3152 | Eesti merevägi | Miinilaevade divisjon
ENG/Sandown Class: EML Admiral Cowan (M313), EML Sakala (M314), EML Ugandi (M315)

== LAT
> 9262 | Latvijas Jūras spēki | Mīnu kuģu eskadra
FRA/Tripartite Class: Imanta (M04), Viesturs (M05), Tālivaldis (M06), Visvaldis (M07), Rūsiņš (M08)

== LIT
> 13258 | Karinės jūrų pajėgos | Karo laivų flotilė
DEN/Flyvefisken Class: Žemaitis (P11), Dzūkas (P12), Aukštaitis (P14), Sėlis (P15)
ENG/Hunt Class: Skalvis (M53), Kuršis (M54)

== IRE
> 7394 | An tSeirbhis Chabhlaigh | An tSeirbhis Chabhlaigh
Samuel Beckett Class: LÉ Samuel Beckett (P61), LÉ James Joyce (P62), LÉ William Butler Yeats (P63), LÉ George Bernard Shaw (P64)
ENG/Roisin Class: LÉ Róisín (P51), LÉ Niamh (P52)
ENG/Peacock Class: LÉ Orla (P41), LÉ Ciara (P42)

== POR
> 11805 | Marinha Portuguesa | Flotilha de Navios
Vasco da Gama Class: NRP Vasco da Gama (F330), NRP Álvares Cabral (F331), NRP Corte-Real (F332)
HOL/Karel Doorman Class: NRP Bartolomeu Dias (F333), NRP D. Francisco de Almeida (F334)
Viana do Castelo Class: NRP Viana do Castelo (P360), NRP Figueira da Foz (P361), NRP Sines (P362), NRP Setúbal (P363)
João Coutinho Class: NRP António Enes (F471)
DEN/Flyvefisken Class: NRP Tejo (P590), NRP Douro (P591), NRP Mondego (P592), NRP Guadiana (P593)
> 11805 | Marinha Portuguesa | Esquadrilha de Submarinos
GER/Type 214 Class: NRP Tridente (S160), NRP Arpão (S161)

== GRE
> 4109 | Hellenic Navy | Frigate Command
GER/MEKO Hydra Class: HS Hydra (F452), HS Spetsai (F453), HS Psara (F454), HS Salamis (F455)
HOL/Elli Class: HS Elli (F450), HS Limnos (F451), HS Adrias (F459), HS Aigaion (F460), HS Navarinon (F461), HS Kountouriotis (F462), HS Kanaris (F464), HS Themistoklis (F465), HS Nikiforos Fokas (F466)
> 4109 | Hellenic Navy | Fast Attack Craft Command
Roussen Class: HS Roussen (P67), HS Daniolos (P68), HS Krystallidis (P69), HS Grigoropoulos (P70), HS Ritsos (P71), HS Karathanasis (P78)
GER/Tiger Class: HS Kavaloudis (P24), HS Degiannis (P26), HS Simitzopoulos (P28), HS Starakis (P29), HS Votsis (P72), HS Pezopoulos (P73), HS Maridakis (P75)
> 12058 | Hellenic Navy | Submarine Command
GER/Type 214 Class: HS Papanikolis (S120), HS Pipinos (S121), HS Matrozos (S122), HS Katsonis (S123)
GER/Glafkos Class: HS Nireus (S111), HS Triton (S112), HS Proteus (S113)
GER/Poseidon Class: HS Poseidon (S116), HS Amphitriti (S117), HS Okeanos (S118), HS Pontos (S119)

== BUL
> 9783 | Voennomorski sili | Division Patrulni Korabi
BEL/Wielingen Class: Drazki (41), Verni (42), Gordi (43)
SOV/Pauk Class: Reshitelni (13), Bodri (14)
SOV/Tarantul Class: Malniya (101)
> 9902 | Voennomorski sili | Division Protivominni Korabi
FRA/Tripartite Class: Tsibar (32)
SOV/Sonya Class: Briz (61), Shkval (62), Priboy (63), Shtorm (64)

== ROM
> 657 | Forțele Navale Române | Flotila de Fregate
ENG/Type 22 Class - Broadsword Class: Regele Ferdinand (F221), Regina Maria (F222)
Marasesti Class: Mărășești (F111)
> 657 | Forțele Navale Române | Divizionul 50 Corvete
Tetal-I Class: Amiral Petre Bărbuneanu (F260), Viceamiral Eugeniu Roșca (F263)
Tetal-II Class: Contraamiral Eustațiu Sebastian (F264), Contraamiral Horia Macellariu (F265)
SOV/Tarantul Class: Zborul (188), Pescărușul (189), Lăstunul (190)

== CRO
> 3924 | Hrvatska ratna mornarica | Flotila HRM
Kralj Class: Kralj Petar Krešimir IV (RTOP-11), Kralj Dmitar Zvonimir (RTOP-12)
FIN/Helsinki Class: Vukovar (RTOP-41), Dubrovnik (RTOP-42)

== SLV
> 599 | Slovenska mornarica | 430. mornariški divizion
SOV/Pauk Class: Triglav (P111)

== MNT
> 9821 | Mornarica Crne Gore | Mornarica Crne Gore
SER/Kotor Class: Kotor (P33), Pula (P34)

== MLT
> 12003 | Armed Forces of Malta | Maritime Squadron
ITA/Diciotti Class: P61

== CYP
> 11984 | Cyprus Navy Command | Cyprus Navy Command
ISR/Sa'ar 4.5 Hetz Class: Ioannides (P61)

== ALG
> 1145 | Algerian National Navy | Surface Force
GER/El Radii Class: Erradii (910), El Moudamir (911)
CHI/C28A Class: Adhafer (920), El Fateh (921), Ezzadjer (922)
SOV/Koni I Class: Mourad Rais (901), Rais Kellik (902), Rais Korfou (903)
SOV/Nanuchka II Class: Rais Hamidou (801), Salah Rais (802), Rais Ali (803)
Djebel Chenoua Class: Djebel Chenoua (351), El Chihab (352), El Kerrar (353), Hassan Barbiar (807)
ITA/Kalaat Béni Abbès Class: Kalaat Béni Abbès (474)
> 7132 | Algerian National Navy | Submarine Force
SOV/Kilo Class: Rais Hadj Mubarek (012), El Hadj Slimane (013)
SOV/Improved Kilo Class: Messali el Hadj (021), Akram Pacha (022), Ouarsenis (031), Hoggar (032)

== MOR
> 7069 | Marine Royale | Marine Royale
FRA/Aquitaine Class: Mohammed VI (701)
Mohammed V Class: Mohammed V (611), Hassan II (612)
HOL/Sigma Class: Tarik Ben Ziyad (613), Sultan Moulay Ismail (614), Allal Ben Abdellah (615)
SPR/Descubierta Class - Surface Warfare Batch: Lieutenant Colonel Errhamani (501)
FRA/OPV 58 Class: Bir Anzarane (341)

== TUN
> 7180 | Marine Nationale Tunisienne | Marine Nationale Tunisienne
HOL/Damen OPV Class: Jugurtha (P610), Syphax (P611), Hannon (P612), Sophonisbe (P613)
GER/Albatros Class: Hamilcar (505), Hannon II (506), Himilcon (507), Hannibal (508), Hasdrubal (509), Giscon (510)
FRA/PR-72P Class: La Galité (501), Tunis (502), Carthage (503)

== LBA
> 1149 | Libyan Navy | Libyan Navy
SOV/Natya Class: Ras al Falluga (117)
FRA/PR-72P Class: Shafak (534)

== HOR
> 11954 | Libyan National Army Navy | Libyan National Army Navy
ENG/Castle Class: Al Karama

== EGY
> 4076 | Northern Fleet | 1st Frigate and Amphibious Group
FRA/Mistral Class: ENS Anwar El Sadat (L1020)
FRA/Aquitaine Class: ENS Tahya Misr (FFG-1001)
FRA/Gowind Class: ENS El Fateh (971)
USA/Oliver Hazard Perry Class: ENS Alexandria (F911), ENS Taba (F916)
CHI/Type 053H Class: ENS Najim Al Zafer (951)
El Suez Class: ENS El Suez (F941)
USA/Ambassador Mk III Class: ENS S. Ezzat (682), ENS F. Zekry (683), ENS M. Fahmy (684), ENS A. Gad (685)
SOV/Tarantul Class: ENS Ahmed Fadel (688)
> 4073 | Southern Fleet | Red Sea Group
FRA/Mistral Class: ENS Gamal Abdel Nasser (L1010)
USA/Oliver Hazard Perry Class: ENS Sharm El-Sheikh (F901), ENS Toushka (F906)
CHI/Type 053H Class: ENS Al Nasser (956)
El Suez Class: ENS Abu Qir (F946)
KOR/Pohang Class: ENS Shabab Misr (1000)
> 4076 | Submarine Brigade | Submarine Brigade
GER/Type 209 Class: S41, S42, S43
SOV/Romeo Class: 849, 852, 855, 858

== SYR
> 10087 | Syrian Navy | Syrian Navy
SOV/Petya Class: Al Hirasa
SOV/Sonya Class: N°532

== SAU
> 12702 | Royal Saudi Navy | Eastern Fleet - Jubail
USA/Badr Class: Badr (612), Al-Yarmook (614), Hitteen (616), Tabuk (618)
USA/Ambassador Mk III Class: As-Siddiq (511), Al-Farouq (513), Abdul Aziz (515), Faisal (517), Khalid (519), Amyr (521), Tariq (523), Oqbah (525), Abu Obaidah (527)
ENG/Sandown Class: Al-Jawf (420), Shaqra (422), Al-Kharj (424)
> 12883 | Royal Saudi Navy | Western Fleet - Jeddah
FRA/Al Riyadh Class: Al Riyadh (812), Makkah (814), Al Dammam (816)
FRA/Al Madinah Class: Al Madinah (702), Hofouf (704), Abha (706), Taif (708)

== UAE
> 3689 | UAE Navy | Main Fleet
FRA/Baynunah Class: Baynunah (P171), Al Hesen (P172), Al Dhafra (P173), Mezyad (P174), Al Jahili (P175), Al Hili (P176)
ITA/Abu Dhabi Class: Abu Dhabi (P191)
ITA/Falaj 2 Class: Ghantoot (P251), Salahah (P252)
GER/CM 65 Class: Muray Jib (P161), Das (P162)

== OMA
> 10760 | Royal Navy of Oman | Royal Navy of Oman
ENG/Khareef Class: Al Shamikh (Q40), Al Rahmani (Q41), Al Rasikh (Q42)
ENG/Qahir Class: Qahir Al Amwaj (Q31), Al Mua'zzar (Q32)
SIN/Fearless Class: Al Seeb (Z20), Al Shinas (Z21), Sadh (Z22), Khassab (Z23)

== QAT
> 3738 | Qatari Emiri Navy | Qatari Emiri Navy
ENG/Vosper Class: Barzan (Q04), Huwar (Q05), Al Udeid (Q06), Al Deebel (Q07)

== KUW
> 8085 | Kuwait Naval Force | Kuwait Naval Force
FRA/Um Almaradim Class: Um Almaradim (P3711), Ouha (P3713), Failaka (P3715), Maskan (P3717), Al-Ahmadi (P3719), Al-Fahaheel (P3721), Al-Yarmouk (P3723), Garoh (P3725)

== BHR
> 13208 | Royal Bahrain Naval Force | Royal Bahrain Naval Force
USA/Oliver Hazard Perry Class: RBNS Sabha (FFG-90)
GER/CM 65 Class: RBNS Al Manama (P50), RBNS Al Muharraq (P51)
USA/Cyclone Class: RBNS Al Zubara (P53)

== IRQ
> 9045 | Iraqi Navy | Iraqi Navy
ITA/Diciotti Class: Fatah (PS701), Nasir (PS702), Majid (PS703), Shmookh (PS704)

== PAK
> 3866 | Pakistan Navy | 25th and 18th Destroyer Squadrons
CHI/Zulfiquar Class: PNS Zulfiquar (F251), PNS Shamsheer (F252), PNS Saif (F253), PNS Aslat (F254)
USA/Oliver Hazard Perry Class: PNS Alamgir (F260)
ENG/Type 21 Class: PNS Tariq (D181), PNS Khaibar (D183), PNS Tippu Sultan (D186), PNS Shah Jahan (D187)
> 3866 | Pakistan Navy | 10th Patrol Craft Squadron
CHI/Azmat Class: PNS Azmat (1013), PNS Dehshat (1014), PNS Himmat (1027), PNS Quwwat (1015)
HOL/Damen OPV Class: PNS Yarmook (F271)
FRA/Tripartite Class: PNS Munsif (M166), PNS Muhafiz (M163), PNS Mujahid (M164)
> 3866 | Pakistan Navy | 5th Submarine Squadron
FRA/Agosta Class: PNS Khalid (S137), PNS Saad (S138), PNS Hamza (S139), PNS Hashmat (S135), PNS Hurmat (S136)

== BAN
> 7179 | Bangladesh Navy | Commodore Commanding BN Flotilla
KOR/Ulsan Class: BNS Bangabandhu (F25)
USA/Hamilton Class: BNS Somudra Joy (F28), BNS Somudra Avijan (F29)
CHI/Type 053H2 Class: BNS Abu Bakr (F15), BNS Ali Haider (F17)
CHI/Type 053H Class: BNS Osman (F18)
CHI/Type 056 Class: BNS Shadhinota (F111), BNS Prottoy (F112), BNS Shongram (F113), BNS Prottasha (F114)
ENG/Castle Class: BNS Dhaleshwari (F36), BNS Bijoy (F35)
CHI/Type 022 Class: BNS Durjoy (P811), BNS Nirmul (P813), BNS Durgam (P814), BNS Nishan (P815)
CHI/Type 035G Class: BNS Nabajatra (S161), BNS Joyjatra (S162)

== SRI
> 7260 | Sri Lanka Navy | Western Fleet
RAJ/Saryu Class: SLNS Sayurala (P623), SLNS Sindurala (P624), SLNS Sayura (P620)
USA/Hamilton Class: SLNS Gajabahu (P626)
CHI/Type 053H2G Class: SLNS Parakramabahu (P625)

== BRM
> 1330 | Myanmar Navy | Frigate Division
Kyan Sittha Class: UMS Kyan Sittha (F12), UMS Sin Phyushin (F14), UMS Aung Zeya (F11)
CHI/Type 053H1 Class: UMS Mahar Bandula (F21), UMS Mahar Thiha Thura (F23)
Tabinshwehti Class: UMS Anawrahta (771), UMS Bayintnaung (772), UMS Tabinshwehti (773)
KOR/Makassar Class: UMS Moattama (1501)
> 12125 | Myanmar Navy | Patrol Division
CHI/Type 037 Hainan Class: Yan Sit Aung, Yan Myat Aung, Yan Nyein Aung, Yan Khwin Aung, Yan Min Aung, Yan Ye Aung

== SIA
> 4433 | Royal Thai Navy | Royal Thai Fleet - Sattahip
SPR/Príncipe de Asturias Class: HTMS Chakri Naruebet (911)
Bhumibol Adulyadej Class: HTMS Bhumibol Adulyadej (471)
CHI/Naresuan Class#3: HTMS Naresuan (421), HTMS Taksin (422)
SIN/Endurance Class: HTMS Angthong (791)
USA/Rattanakosin Class: HTMS Rattanakosin (441), HTMS Sukhothai (442)
> 7236 | Royal Thai Navy | Second Naval Area Command
Makut Rajakumarn Class: HTMS Makut Rajakumarn (433)
Khamronsin Class: HTMS Khamronsin (531), HTMS Thayanchon (532), HTMS Longlom (533)
Tapi Class: HTMS Tapi (431), HTMS Khirirat (432)
> 12230 | Royal Thai Navy | Third Naval Area Command
Chao Phraya Class: HTMS Chao Phraya (455), HTMS Bangpakong (456), HTMS Kraburi (457), HTMS Saiburi (458)
Pattani Class: HTMS Pattani (511), HTMS Narathiwat (512)
ENG/River Class: HTMS Krabi (551), HTMS Prachuap Khiri Khan (552)

== SIN
> 12299 | Republic of Singapore Navy | 1st and 3rd Flotillas
FRA/Formidable Class: RSS Formidable (68), RSS Intrepid (69), RSS Steadfast (70), RSS Tenacious (71), RSS Stalwart (72), RSS Supreme (73)
GER/Victory Class: RSS Victory (88), RSS Valour (89), RSS Vigilance (90), RSS Valiant (91), RSS Vigour (92), RSS Vengeance (93)
Endurance Class: RSS Endurance (207), RSS Resolution (208), RSS Persistence (209), RSS Endeavour (210)
Independence LMV Class: RSS Independence (15), RSS Sovereignty (16), RSS Unity (17), RSS Justice (18), RSS Indomitable (19), RSS Fortitude (20), RSS Dauntless (21), RSS Fearless (22)
> 12299 | Republic of Singapore Navy | 171 Squadron
SWE/Archer Class: RSS Archer, RSS Swordsman
SWE/Sjöormen Class: RSS Conqueror, RSS Chieftain

== IND
> 4608 | Komando Armada II | Komando Armada II - Surabaya
HOL/Martadinata Class: KRI Raden Eddy Martadinata (331), KRI I Gusti Ngurah Rai (332)
HOL/Sigma Class: KRI Diponegoro (365), KRI Sultan Hasanuddin (366), KRI Sultan Iskandar Muda (367), KRI Frans Kaisiepo (368)
ENG/Bung Tomo Class: KRI Bung Tomo (357), KRI John Lie (358), KRI Usman Harun (359)
HOL/Ahmad Yani Class: KRI Ahmad Yani (351), KRI Yos Sudarso (353), KRI Oswald Siahaan (354), KRI Abdul Halim Perdanakusuma (355), KRI Karel Satsuit Tubun (356)
HOL/Fatahillah Class: KRI Fatahillah (361), KRI Malahayati (362), KRI Nala (363)
KOR/Makassar Class: KRI Makassar (590), KRI Surabaya (591), KRI Banjarmasin (592), KRI Banda Aceh (593), KRI Semarang (594)
> 4608 | Komando Armada II | Satuan Kapal Selam
GER/Type 209 Class: KRI Cakra (401), KRI Nanggala (402)
KOR/Jang Bogo Class: KRI Nagapasa (403), KRI Ardadedali (404)
> 7381 | Komando Armada I | Komando Armada I - Jakarta
SOV/Parchim Class: KRI Kapitan Pattimura (371), KRI Untung Suropati (372), KRI Lambung Mangkurat (374), KRI Cut Nyak Dien (375), KRI Sultan Thaha Syaifuddin (376), KRI Sutanto (377), KRI Sutedi Senoputra (378), KRI Wiratno (379), KRI Tjiptadi (381), KRI Hasan Basri (382), KRI Imam Bonjol (383), KRI Pati Unus (384), KRI Teuku Umar (385), KRI Silas Papare (386)
Clurit Class: KRI Clurit (641), KRI Kujang (642), KRI Beladau (643), KRI Alamang (644), KRI Sampari (628), KRI Tombak (629), KRI Halasan (630)
> 4468 | Komando Armada III | Komando Armada III - Sorong
SOV/Parchim Class: KRI Nuku (373)
Clurit Class: KRI Surik (645), KRI Siwar (646), KRI Parang (647), KRI Terapang (648)

== MAY
> 4424 | Royal Malaysian Navy | Western Fleet - Lumut
ENG/Lekiu Class: KD Lekiu (30), KD Jebat (29)
GER/Kasturi Class: KD Kasturi (25), KD Lekir (26)
ITA/Laksamana Class: KD Laksamana Hang Nadim (F134), KD Laksamana Tun Abdul Jamil (F135), KD Laksamana Muhammad Amin (F136), KD Laksamana Tan Pusmah (F137)
> 10212 | Royal Malaysian Navy | Eastern Fleet - Kota Kinabalu
FRA/Scorpène Class: KD Tunku Abdul Rahman, KD Tun Razak
GER/Kedah Class: KD Kedah (F171), KD Pahang (F172), KD Perak (F173), KD Terengganu (F174), KD Kelantan (F175), KD Selangor (F176)
CHI/Keris Class: KD Keris (111)

== PHI
> 10265 | Philippine Navy | Philippine Fleet - Cavite
KOR/Jose Rizal Class: BRP Jose Rizal (FF-150)
USA/Del Pilar Class: BRP Gregorio del Pilar (PS-15), BRP Ramon Alcaraz (PS-16), BRP Andres Bonifacio (PS-17)
KOR/Pohang Class: BRP Conrado Yap (PS-39)
Jacinto Class: BRP Emilio Jacinto (PS-35), BRP Apolinario Mabini (PS-36), BRP Artemio Ricarte (PS-37)
KOR/Makassar Class: BRP Tarlac (LD-601), BRP Davao del Sur (LD-602)
> 1421 | Philippine Navy | Naval Forces Western Mindanao
Malvar Class: BRP Miguel Malvar (PS-19), BRP Magat Salamat (PS-20), BRP Cebu (PS-28), BRP Pangasinan (PS-31)
Rizal Class: BRP Quezon (PS-70), BRP Rizal (PS-74)
USA/Cyclone Class: BRP General Mariano Alvarez (PS-176)

== VIE
> 4401 | Vietnam People's Navy | 4th Naval Region - Cam Ranh
SOV/Gepard 3.9 Class: HQ-011 Đinh Tiên Hoàng, HQ-012 Lý Thái Tổ, HQ-015 Trần Hưng Đạo, HQ-016 Quang Trung
KOR/Pohang Class: HQ-18, HQ-20
SOV/Molniya Class: HQ-375, HQ-376, HQ-377, HQ-378, HQ-379, HQ-380, HQ-381, HQ-382
SOV/Petya Class: HQ-09, HQ-11, HQ-13, HQ-15, HQ-17
> 4401 | Vietnam People's Navy | 189th Submarine Brigade
SOV/Improved Kilo Class: HQ-182 Hà Nội, HQ-183 Hồ Chí Minh, HQ-184 Hải Phòng, HQ-185 Khánh Hòa, HQ-186 Đà Nẵng, HQ-187 Bà Rịa - Vũng Tàu
> 4119 | Vietnam People's Navy | 1st Naval Region - Hai Phong
SOV/Tarantul Class: HQ-371, HQ-372, HQ-373, HQ-374
SOV/Sonya Class: HQ-861, HQ-862, HQ-863, HQ-864

== BRU
> 6034 | Royal Brunei Navy | Royal Brunei Navy
GER/Darussalam Class: KDB Darussalam (06), KDB Darulehsan (07), KDB Darulaman (08), KDB Daruttaqwa (09)

== NKO +
- 531; 631
> 3189 | East Sea Fleet | 1st East Sea Surface Flotilla
Soho Class: 823

== NZL
> 4543 | Royal New Zealand Navy | Naval Combat and Patrol Force
GER/MEKO Anzac Class: HMNZS Te Kaha (F77), HMNZS Te Mana (F111)
HOL/Rotterdam Class: HMNZS Canterbury (L421)
HOL/Damen OPV Class: HMNZS Otago (P148), HMNZS Wellington (P55)

== HKG +

== ARG +
- Santísima Trinidad; Heroína; Drummond; Guerrico; Santa Cruz; San Juan
> 1639 | Flota de Alta Mar | División Patrullado Marítimo
FRA/Gowind Class: Bouchard

== CHL +
> 8222 | Chilean Naval Command | Fuerza de Submarinos y Anfibia
FRA/Scorpène Class: General O'Higgins, General Carrera
FRA/Foudre Class: Sargento Aldea
> 5201 | Chilean Naval Command | Patrulleros Oceánicos
GER/OPV 80 Class: Piloto Pardo, Comandante Toro, Marinero Fuentealba, Cabo Odger
> 8222 | Chilean Naval Command | Escuadra
AST/Adelaide Class: Capitán Prat, Almirante Latorre

== COL
> 12703 | Armada Nacional | Fuerza Naval del Caribe
GER/Almirante Padilla Class: ARC Almirante Padilla (FM-51), ARC Caldas (FM-52), ARC Antioquia (FM-53), ARC Independiente (FM-54)
KOR/Pohang Class: ARC Nariño (CM-55)
GER/OPV 80 Class: ARC 20 de Julio (PZE-46)
> 12703 | Armada Nacional | Fuerza de Submarinos
GER/Type 209 Class: ARC Pijao (SO-28), ARC Tayrona (SO-29)
GER/Type 206 Class: ARC Intrépido (SO-23), ARC Indomable (SO-24)
> 7991 | Armada Nacional | Fuerza Naval del Pacífico
GER/OPV 80 Class: ARC 7 de Agosto (PZE-47), ARC Victoria (PZE-48)

== ECU
> 8252 | Armada del Ecuador | Comando de Operaciones Navales
GER/Type 209 Class: BAE Shyri (S101), BAE Huancavilca (S102)
ENG/Leander Class: BAE Eloy Alfaro (FM01), BAE Morán Valverde (FM02)
ITA/Esmeraldas Class: BAE Esmeraldas (CM11), BAE Manabí (CM12), BAE Los Ríos (CM13), BAE El Oro (CM14), BAE Galápagos (CM15), BAE Loja (CM16)

== PRU
> 12997 | Marina de Guerra del Perú | Fuerza de Superficie
ITA/Lupo Class: BAP Almirante Grau (FM-53), BAP Villavisencio (FM-52), BAP Mariátegui (FM-54), BAP Aguirre (FM-55), BAP Bolognesi (FM-57), BAP Quiñones (FM-58)
FRA/PR-72P Class: BAP Velarde (CM-21), BAP Santillana (CM-22), BAP De los Heros (CM-23), BAP Herrera (CM-24), BAP Larrea (CM-25), BAP Sánchez Carrión (CM-26)
KOR/Pohang Class: BAP Ferré (PM-211), BAP Guise (CC-28)
KOR/Makassar Class: BAP Pisco (AMP-156)
> 12997 | Marina de Guerra del Perú | Fuerza de Submarinos
GER/Type 209 Class: BAP Angamos (SS-31), BAP Antofagasta (SS-32), BAP Pisagua (SS-33), BAP Chipana (SS-34), BAP Islay (SS-35), BAP Arica (SS-36)

== URG
> 10362 | Armada Nacional del Uruguay | Fuerza de Mar
FRA/Commandant Rivière Class: ROU 04 General Artigas, ROU 01 Uruguay

== VEN
> 8113 | Armada Bolivariana | Escuadra
ITA/Lupo Class: General Salom (F-25), Almirante Brión (F-22)
SPR/Guaiquerí Class: Guaiquerí (PC-21), Warao (PC-22), Yekuana (PC-23), Kariña (PC-24)
HOL/Damen OPV Class: Guaicamacuto (GC-21), Yavire (GC-22)
> 8113 | Armada Bolivariana | Escuadrón de Submarinos
GER/Type 209 Class: Caribe (S-32), Sábalo (S-31)

== MEX
> 12810 | Fuerza Naval del Golfo | Fuerza Naval del Golfo
Oaxaca Class: ARM Oaxaca (PO-161), ARM Independencia (PO-163), ARM Chiapas (PO-165), ARM Tabasco (PO-168)
Holzinger Class: ARM Uribe (PO-121), ARM Baranda (PO-124), ARM Bravo (PO-125), ARM Durango (PO-151), ARM Sonora (PO-152), ARM Guanajuato (PO-153)
> 16372 | Fuerza Naval del Pacífico | Fuerza Naval del Pacífico
HOL/Martadinata Class: ARM Reformador (POLA-101)
USA/Knox Class: ARM Mariano Abasolo (F-212), ARM Ignacio Allende (F-211)
Oaxaca Class: ARM Baja California (PO-162), ARM Revolución (PO-164), ARM Hidalgo (PO-166), ARM Jalisco (PO-167)
Holzinger Class: ARM Blanco (PO-126), ARM Azueta (PO-123), ARM Veracruz (PO-154)

== CUB +
- Raul

== TRI
> 3284 | Trinidad and Tobago Coast Guard | Trinidad and Tobago Coast Guard
CHI/Type 037 Class: TTS Nelson II (CG60)

== SAF
> 12589 | South African Navy | Surface Flotilla
GER/MEKO A200 Class: SAS Amatola (F145), SAS Isandlwana (F146), SAS Spioenkop (F147), SAS Mendi (F148)
Warrior Class: SAS Isaac Dyobha (P1565), SAS Makhanda (P1569)
> 12589 | South African Navy | Submarine Flotilla
GER/Type 209 Class: SAS Manthatisi (S101), SAS Charlotte Maxeke (S102), SAS Queen Modjadji (S103)

== NIG
> 2050 | Nigerian Navy | Western Naval Command
USA/Hamilton Class: NNS Thunder (F90), NNS Okpabana (F93)
GER/MEKO 360 Class - 360H1 Variant: NNS Aradu (F89)
CHI/P18N Class: NNS Centenary (F91)
> 8034 | Nigerian Navy | Eastern Naval Command
CHI/P18N Class: NNS Unity (F92)
FRA/PR-72P Class: NNS Siri (P181), NNS Ekun (P182), NNS Ayam (P183)

== GAH
> 10862 | Ghana Navy | Ghana Navy
GER/Albatros Class: GNS Yaa Asantewaa (P32), GNS Naa Gbewaa (P33)
CHI/Type 062 Class: GNS Blika (P34), GNS Garinga (P35), GNS Chemle (P36), GNS Ehwor (P37)

== KEN
> 5210 | Kenya Navy | Kenya Navy
ENG/Vosper Class: KNS Nyayo (P3126), KNS Umoja (P3127)
SPR/Meteoro Class: KNS Jasiri (P3124)

== TNZ
> 2196 | Tanzania Naval Command | Tanzania Naval Command
CHI/Type 062 Class: Mwitongo (P77), Msoga (P78)

== NAM
> 10978 | Namibian Navy | Namibian Navy
CHI/Type 037 Class: NS Elephant (S11), NS Brendan Simbwaye (P11), NS Daures (P12)

== EGU
> 1903 | Armada de Guinea Ecuatorial | Armada de Guinea Ecuatorial
SOV/Parchim Class: Wele Nzas (F073), Bata (OPV88)

== CAM
> 10831 | Marine nationale camerounaise | Marine nationale camerounaise
CHI/Type 062 Class: Le Ntem (P108), La Sanaga (P109)

== SEN
> 4948 | Marine nationale sénégalaise | Marine nationale sénégalaise
FRA/OPV 58 Class: Fouladou (OPV190)

== GAB
> 5139 | Marine nationale gabonaise | Marine nationale gabonaise
FRA/P400 Class: Général d'Armée Ba Oumar (P07), Amiral de la Flotte Bongo (P08), Teniente Colonel Emmanuel Obame Mbina (P09)

== MAU
> 6709 | Marine nationale mauritanienne | Marine nationale mauritanienne
CHI/Type 062 Class: Limam El Hadrami (P621), Timbédra (P631)

== AGL
> 13348 | Marinha de Guerra Angolana | Marinha de Guerra Angolana
HOL/Damen OPV Class: Ngola Kiluange (P01), Nzinga Mbandi (P02)

== MRT
> 13018 | National Coast Guard | National Coast Guard
RAJ/Saryu Class: MCGS Barracuda

== AZE
> 7661 | Azerbaijani Navy | Azerbaijani Navy
SOV/Petya Class: Qusar (G121)
SOV/Sonya Class: M324, M325, M326

== KAZ
> 11701 | Kazakhstan Naval Forces | Kazakhstan Naval Forces
Kazakhstan Class: Kazakhstan (250), Oral (251), Saryarka (252), Mangystau (253)

== TRK
> 7477 | Türkmenistanyň Harby-deňiz güýçleri | Türkmenistanyň Harby-deňiz güýçleri
SOV/Molniya Class: Edermen (831), Gaýratly (832)
'''

# Paises con costa que en 2020 no tenian barcos de la escala de MD (de unas 400 toneladas para arriba): sin flota a proposito.
NO_FLEET = '''AFG ABK ADO AIA ALB ANT BAH BAR BEN BLZ BOS CBD CNG COM COS DJI DMI DOM DPR DRC ELS ERI FAO FIJ FSA GAM GEO GRA GRN GUA GUB GUI GUY HAI HAM HON
HOU ICE JAM JOR KIR LEB LIB LPR MAC MAD MAR MIC MLD MNC MOZ NAU NCY NIC PAL PAN PAP PAU PMR PUN SAM SAO SEY SHA SIE SML SOL SOM STK STL STV SUD SUR
TAJ TIM TOG TON TUL UZB VAN VER YEM CDI SER GRN HEZ'''.split()
KEEP_FLEET = ['UKR']     # Ucrania: su flota en Odesa ya la escribe make_scenario_2020.py

# ---- aviones nuevos: PAIS | fuselaje | nombre | de donde salen las piezas (V = disenio de MD: pais/nombre) | icono
AIR_DESIGNS = r'''
USA|small_plane_strike_airframe_2|F-16V Viper|V USA/F-16C Blk 50/52|USA/F-16V
USA|medium_plane_airframe_2|F-15SA Advanced Eagle|V USA/F-15E Strike Eagle|USA/F-15EX
USA|cv_medium_plane_airframe_2|EA-18G Growler|V USA/F/A-18F Super Hornet|USA/EA-18G
USA|large_plane_maritime_patrol_airframe_2|P-8A Poseidon|V USA/P-3 Orion|USA/P-8A
USA|large_plane_awacs_airframe_2|E-7A Wedgetail|V USA/E-3 Sentry|USA/E-7
USA|large_plane_awacs_airframe_2|RQ-4B Global Hawk|V USA/E-3 Sentry|USA/MQ-4C
USA|small_plane_suicide_airframe_2|MQ-9A Reaper|V USA/RQ-1 Predator|USA/MQ-9
USA|small_plane_suicide_airframe_2|MQ-1C Gray Eagle|V USA/RQ-1 Predator|USA/MQ-1
USA|large_plane_cas_airframe_1|AC-130J Ghostrider|V USA/AC-130U Spooky|USA/AC-130J
USA|cv_medium_plane_scout_airframe_2|E-2D Advanced Hawkeye|V USA/E-2 Hawkeye|USA/E-2D
CHI|medium_plane_fighter_airframe_3|J-20A Mighty Dragon|V USA/F-22A Raptor|CHI/J-20A
CHI|medium_plane_fighter_airframe_2|J-10A Vigorous Dragon|V CHI/J-10A|CHI/J-10A
CHI|medium_plane_fighter_airframe_2|J-10C Vigorous Dragon|V CHI/J-10C|CHI/J-10C
CHI|medium_plane_fighter_airframe_2|J-11B Flanker|V CHI/J-11B|CHI/J-11B
CHI|cv_medium_plane_airframe_2|J-15 Flying Shark|V CHI/J-15 Flying Shark|CHI/J-15
CHI|medium_plane_airframe_2|J-16 Strike Flanker|V CHI/J-16|CHI/J-16
CHI|medium_plane_cas_airframe_2|JH-7A Flying Leopard|V CHI/JH-7A|CHI/JH-7A
CHI|large_plane_airframe_1|H-6K Badger|V CHI/H-6K|CHI/H-6K
CHI|large_plane_air_transport_airframe_2|Y-20A Kunpeng|V SOV/Il-76MD|CHI/Y-20A
CHI|large_plane_air_transport_airframe_2|Y-9|V SPR/Airbus C-295|CHI/Y-9
CHI|large_plane_awacs_airframe_2|KJ-2000|V SOV/Beriev A-50|CHI/KJ-2000
CHI|large_plane_awacs_airframe_2|KJ-200|V SOV/Beriev A-50|CHI/KJ-200
CHI|large_plane_awacs_airframe_2|KJ-500|V SOV/Beriev A-50|CHI/KJ-500
CHI|large_plane_maritime_patrol_airframe_2|KQ-200|V BRA/EMB 145 MP|CHI/KQ-200
CHI|small_plane_suicide_airframe_2|CH-4|V USA/RQ-1 Predator|CHI/CH-4
CHI|small_plane_suicide_airframe_2|GJ-2 Wing Loong II|V USA/RQ-1 Predator|CHI/GJ-2
CHI|small_plane_strike_airframe_2|JL-10|V CHI/Hongdu JL-8|CHI/JL-10H
CHI|small_plane_strike_airframe_2|JF-17 Thunder|V USA/F-16A Blk 20|
SOV|medium_plane_fighter_airframe_2|Su-35S|V SOV/Su-27M|SOV/Su-35
SOV|medium_plane_airframe_2|Su-30SM|V SOV/Su-30MKI|SOV/Su-30SM
SOV|medium_plane_airframe_2|Su-30MK2|V SOV/Su-30|SOV/Su-30M2
SOV|small_plane_strike_airframe_2|MiG-29SMT Fulcrum|V SOV/MiG-29M Fulcrum|SOV/MiG-29SMT
SOV|large_plane_air_transport_airframe_2|Il-76MD-90A|V SOV/Il-76MD|SOV/Il-76MD-90A
SOV|small_plane_suicide_airframe_2|Orion|V USA/RQ-1 Predator|SOV/Orion
ENG|medium_plane_airframe_2|Typhoon Tranche 3|V ENG/Typhoon Tranche 1|ENG/Typhoon-T3
GER|medium_plane_airframe_2|Typhoon Tranche 3|V GER/Typhoon Tranche 1|GER/Typhoon-T3
ITA|medium_plane_airframe_2|Typhoon Tranche 3|V ITA/Typhoon Tranche 1|ITA/MR3
SPR|medium_plane_airframe_2|Typhoon Tranche 3|V SPR/Typhoon Tranche 1|SPR/MR3
SPR|large_plane_air_transport_airframe_2|A400M Atlas|V USA/C-17 Globemaster III|ENG/A-400M
ITA|small_plane_strike_airframe_2|M-346 Master|V CZE/Aero L-159|
SWE|small_plane_strike_airframe_2|JAS 39 Gripen C/D|V SWE/JAS 39 Gripen A/B|SWE/JAS-39C
SWE|large_plane_awacs_airframe_2|Saab 2000 Erieye|V BRA/EMB 145 AEWC|SWE/S-102B
JAP|large_plane_maritime_patrol_airframe_2|Kawasaki P-1|V JAP/P-1|
JAP|large_plane_air_transport_airframe_2|Kawasaki C-2|V USA/C-17 Globemaster III|JAP/C2
KOR|small_plane_strike_airframe_2|FA-50 Fighting Eagle|V KOR/F-16C Blk 30|
KOR|small_plane_strike_airframe_2|T-50 Golden Eagle|V CZE/Aero L-159|
RAJ|small_plane_strike_airframe_2|HAL Tejas|V SWE/JAS 39 Gripen A/B|
RAJ|large_plane_awacs_airframe_2|DRDO Netra|V BRA/EMB 145 AEWC|
TUR|small_plane_suicide_airframe_2|Bayraktar TB2|V USA/RQ-1 Predator|TUR/Bayraktar-TB2_A1
TUR|small_plane_suicide_airframe_2|TAI Anka-S|V USA/RQ-1 Predator|TUR/Anka-S
ISR|small_plane_suicide_airframe_2|Elbit Hermes 900|V USA/RQ-1 Predator|
ISR|small_plane_suicide_airframe_2|IAI Heron|V USA/RQ-1 Predator|GER/Heron
ISR|large_plane_awacs_airframe_2|Gulfstream G550 Eitam|V BRA/EMB 145 AEWC|
PER|small_plane_airframe_1|HESA Saeqeh|V PER/HESA Azarakhsh|PER/Saeqeh
PER|small_plane_airframe_1|HESA Kowsar|V PER/HESA Azarakhsh|PER/Kowsar
PER|small_plane_suicide_airframe_2|Shahed 129|V USA/RQ-1 Predator|PER/Shahed-129
PER|small_plane_suicide_airframe_2|Mohajer-6|V USA/RQ-1 Predator|PER/Mohajer-6
BRA|large_plane_air_transport_airframe_2|Embraer KC-390|V SPR/Airbus C-295|BRA/C-390
'''

# Pais: cantidad modelo, ...  /  detras de "R:" lo que queda en reserva  /  "{barco}" alas embarcadas
AIR_FORCES = r'''
USA: 180 F-22A Raptor, 234 F-35A Lightning II, 230 F-15C Eagle, 218 F-15E Strike Eagle, 780 F-16C Blk 50/52, 281 A-10A Thunderbolt II, 20 B-2A Spirit, 61 B-1B Lancer, 76 B-52H Stratofortress, 31 E-3 Sentry, 33 RQ-4B Global Hawk, 27 U-2S Dragon Lady, 22 Boeing RC-135, 222 C-17 Globemaster III, 52 C-5 Galaxy, 150 C-130 Hercules, 300 C-130J Super Hercules, 32 AC-130J Ghostrider, 280 MQ-9A Reaper, 150 MQ-1C Gray Eagle, 110 F/A-18C Hornet, 70 F/A-18D Hornet, 180 F/A-18E Super Hornet, 130 F/A-18F Super Hornet, 100 EA-18G Growler, 60 F-35B Lightning II, 12 F-35C Lightning II, 85 AV-8B Harrier II, 96 P-8A Poseidon, 30 P-3 Orion, 30 E-2D Advanced Hawkeye {USS Nimitz (CVN-68)} 24 F/A-18E Super Hornet, 12 F/A-18F Super Hornet, 5 EA-18G Growler, 5 E-2 Hawkeye {USS Theodore Roosevelt (CVN-71)} 24 F/A-18E Super Hornet, 12 F/A-18F Super Hornet, 5 EA-18G Growler, 5 E-2D Advanced Hawkeye {USS Ronald Reagan (CVN-76)} 24 F/A-18E Super Hornet, 12 F/A-18F Super Hornet, 5 EA-18G Growler, 5 E-2D Advanced Hawkeye {USS Dwight D. Eisenhower (CVN-69)} 24 F/A-18E Super Hornet, 12 F/A-18F Super Hornet, 5 EA-18G Growler, 5 E-2 Hawkeye {USS Harry S. Truman (CVN-75)} 24 F/A-18E Super Hornet, 12 F/A-18F Super Hornet, 5 EA-18G Growler, 5 E-2D Advanced Hawkeye {USS Abraham Lincoln (CVN-72)} 24 F/A-18E Super Hornet, 12 F/A-18F Super Hornet, 5 EA-18G Growler, 5 E-2D Advanced Hawkeye R: 130 F-16C Blk 40/42, 50 F-15A Eagle, 40 F/A-18A/B Hornet, 17 B-1B Lancer, 12 B-52H Stratofortress
CHI: 36 J-20A Mighty Dragon, 260 J-10A Vigorous Dragon, 180 J-10C Vigorous Dragon, 95 J-11 Yinglong, 200 J-11B Flanker, 130 J-16 Strike Flanker, 24 SOV/Su-35S, 97 Su-30MKK, 32 Su-27S, 230 JH-7A Flying Leopard, 190 J-7E, 200 J-7II, 96 J-8B, 110 Nanchang Q-5II, 100 H-6K Badger, 60 Xian H-6E-F, 4 KJ-2000, 10 KJ-200, 15 KJ-500, 15 KQ-200, 4 Shaanxi Y-8X, 20 Y-20A Kunpeng, 20 Il-76MD, 30 Y-9, 60 Shaanxi Y-8, 50 Shaanxi Y-7, 60 CH-4, 60 GJ-2 Wing Loong II, 170 Hongdu JL-8, 50 JL-10, 4 TU-154M ELINT, 14 J-15 Flying Shark {Liaoning} 20 J-15 Flying Shark R: 200 J-7E, 100 J-7II, 60 J-8B, 80 Nanchang Q-5II, 200 Shaanxi Y-5
SOV: 91 Su-35S, 104 Su-30SM, 20 Su-30, 190 Su-27S, 124 Su-34, 260 Su-24M, 60 Su-24MR, 117 MiG-31 Foxhound, 100 MiG-29S Fulcrum, 44 MiG-29SMT Fulcrum, 190 Su-25SM, 20 Su-25T, 60 Tu-95MS, 60 Tu-22M3, 16 Tu-160, 10 Beriev A-50, 26 Ilyushin Il-22, 105 Il-76MD, 8 Il-76MD-90A, 11 An-124 Ruslan, 7 An-22A Antey, 57 An-12BP, 114 An-26, 25 An-72, 27 Let L-410, 22 Tu-142, 24 Il-38, 5 Be-12, 110 Yak-130, 160 Aero L-39, 24 Orion, 22 MiG-29K Fulcrum-D {Admiral Kuznetsov} 17 Su-33 R: 150 MiG-29 Fulcrum, 100 Su-27S, 100 Su-24M, 130 MiG-31 Foxhound, 100 Su-25, 60 Il-76MD
ENG: 100 Typhoon Tranche 3, 53 Typhoon Tranche 1, 5 F-35B Lightning II, 9 MQ-9A Reaper, 3 E-3 Sentry, 3 P-8A Poseidon, 3 Boeing RC-135, 8 C-17 Globemaster III, 14 C-130J Super Hercules, 17 A400M Atlas, 60 BAE Hawk T1, 28 BAE Systems Hawk, 6 BN-2 Defender {HMS Queen Elizabeth (R08)} 12 F-35B Lightning II R: 12 BAE Hawk T1
FRA: 60 Rafale C, 42 Rafale B, 28 Mirage 2000-5F, 65 Mirage 2000D, 6 Mirage 2000C, 4 E-3 Sentry, 17 A400M Atlas, 27 CASA/IPTN CN-235, 14 C-130 Hercules, 2 C-130J Super Hercules, 12 Transall C-160, 22 Atlantique 2, 60 Dassault Alpha Jet, 6 MQ-9A Reaper, 20 Rafale M {Charles de Gaulle (R91)} 22 Rafale M, 2 E-2 Hawkeye R: 20 Mirage 2000C, 20 Mirage 2000N
GER: 33 Typhoon Tranche 1, 108 Typhoon Tranche 3, 92 Tornado IDS/ECR ASSTA 1, 34 A400M Atlas, 20 Transall C-160, 8 P-3 Orion, 5 ISR/IAI Heron R: 26 Tornado IDS/ECR
ITA: 68 Typhoon Tranche 3, 27 Typhoon Tranche 1, 12 F-35A Lightning II, 56 Panavia Tornado IDS, 40 AMX International, 18 M-346 Master, 50 Aermacchi MB-339, 21 C-130J Super Hercules, 12 Alenia C-27J, 4 Br.1150 Atlantic, 2 Gulfstream G550 Eitam, 6 MQ-9A Reaper, 5 RQ-1 Predator, 3 F-35B Lightning II {Cavour (C550)} 8 AV-8B Harrier II R: 20 AMX International
SPR: 53 Typhoon Tranche 3, 17 Typhoon Tranche 1, 85 F/A-18A/B Hornet, 6 A400M Atlas, 13 Airbus C-295, 18 CASA/IPTN CN-235, 7 C-130 Hercules, 9 C-212 Aviocar, 3 P-3 Orion, 60 CASA C-101, 19 F-5 Freedom Fighter, 2 MQ-9A Reaper, 12 AV-8B Harrier II
JAP: 98 F-15J-MSIP Eagle, 100 F-15J Eagle, 90 F-2 Viper Zero, 18 F-35A Lightning II, 24 F-4EJ Kai Phantom, 4 E-3 Sentry, 13 E-2 Hawkeye, 3 E-2D Advanced Hawkeye, 50 P-3C Orion, 24 Kawasaki P-1, 12 Kawasaki C-2, 14 C-130 Hercules, 9 Kawasaki C-1 R: 20 F-4EJ Kai Phantom
KOR: 59 F-15K Slam Eagle, 133 KF-16C Blk 50/52, 34 F-16C Blk 30, 24 F-35A Lightning II, 60 FA-50 Fighting Eagle, 49 T-50 Golden Eagle, 29 F-4E Phantom II Peace Pheasant, 80 KF-5E Tiger II, 4 E-7A Wedgetail, 16 P-3 Orion, 16 C-130 Hercules, 4 C-130J Super Hercules, 20 CASA/IPTN CN-235, 80 KAI KT-1 Woongbi, 4 RQ-4B Global Hawk R: 60 KF-5E Tiger II
RAJ: 254 Su-30MKI, 5 Rafale C, 66 MiG-29 Fulcrum, 50 Mirage 2000C, 110 Jaguar GR, 110 MiG-21 Bison, 18 HAL Tejas, 3 Beriev A-50, 2 DRDO Netra, 11 C-17 Globemaster III, 11 C-130J Super Hercules, 17 Il-76MD, 104 An-32, 57 Hawker Siddeley HS 748, 90 Dornier 228, 9 P-8A Poseidon, 5 Il-38, 100 BAE Systems Hawk, 60 HAL HJT-16 Kiran, 49 IAI Heron, 75 Pilatus PC-7, 18 MiG-29K Fulcrum-D {INS Vikramaditya} 20 MiG-29K Fulcrum-D R: 60 MiG-21 Bison
AST: 26 F-35A Lightning II, 71 F/A-18A/B Hornet, 24 F/A-18F Super Hornet, 11 EA-18G Growler, 6 E-7A Wedgetail, 12 P-8A Poseidon, 2 P-3 Orion, 8 C-17 Globemaster III, 12 C-130J Super Hercules, 10 Alenia C-27J, 33 BAE Systems Hawk, 49 Pilatus PC-9
CAN: 77 F/A-18CF Hornet, 18 F/A-18A/B Hornet, 14 CP-140 Aurora, 17 C-130J Super Hercules, 12 C-130 Hercules, 5 C-17 Globemaster III, 6 DHC-5 Buffalo, 4 DHC-6 Twin Otter, 4 DHC-8 Dash 8, 17 Hawk 200, 24 Canadair CT-114 Tutor
TUR: 158 F-16C Blk 50/52, 87 F-16C Blk 40/42, 48 F-4E Terminator 2020, 4 E-7A Wedgetail, 9 A400M Atlas, 19 C-130 Hercules, 14 Transall C-160, 50 CASA/IPTN CN-235, 33 F-5 Freedom Fighter, 90 Bayraktar TB2, 22 TAI Anka-S, 38 SIAI-Marchetti SF.260, 40 KOR/KAI KT-1 Woongbi
ISR: 24 F-35A Lightning II, 25 F-15I Ra'am, 16 F-15A Baz, 42 F-15C Baz Meshupar, 98 F-16I Sufa, 76 F-16C Barak II, 2 Gulfstream G550 Eitam, 7 C-130J Super Hercules, 10 C-130 Hercules, 30 ITA/M-346 Master, 24 Elbit Hermes 900, 24 IAI Heron R: 50 F-16A Netz
SAU: 84 USA/F-15SA Advanced Eagle, 68 F-15S Eagle, 81 F-15C Eagle, 71 ENG/Typhoon Tranche 3, 70 Panavia Tornado IDS, 5 E-3 Sentry, 2 Saab 2000 Erieye, 45 C-130 Hercules, 4 CASA/IPTN CN-235, 60 BAE Systems Hawk, 50 Pilatus PC-9, 24 CH-4
UAE: 55 F-16C Blk 50/52, 23 F-16V Viper, 59 Mirage 2000C, 2 Saab 2000 Erieye, 8 C-17 Globemaster III, 6 C-130 Hercules, 7 CASA/IPTN CN-235, 5 Airbus C-295, 20 BAE Systems Hawk, 24 Pilatus PC-7, 24 GJ-2 Wing Loong II
QAT: 9 Mirage 2000-5F, 24 Rafale C, 8 C-17 Globemaster III, 4 C-130J Super Hercules, 24 Pilatus PC-9, 6 Dassault Alpha Jet
KUW: 31 F/A-18C Hornet, 8 F/A-18D Hornet, 2 C-17 Globemaster III, 3 C-130J Super Hercules, 11 BAE Systems Hawk, 16 Embraer EMB-312 Tucano
BHR: 20 F-16C Blk 40/42, 12 F-5E Tiger II, 6 BAE Systems Hawk, 2 C-130J Super Hercules
OMA: 23 F-16C Blk 50/52, 12 ENG/Typhoon Tranche 3, 8 Hawk 200, 8 BAE Systems Hawk, 3 C-130J Super Hercules, 8 Airbus C-295, 12 Pilatus PC-9
JOR: 43 F-16C Blk 40/42, 7 C-130 Hercules, 2 Airbus C-295, 6 CH-4, 10 Pilatus PC-9
IRQ: 34 F-16C Blk 50/52, 19 Su-25, 24 KOR/T-50 Golden Eagle, 10 Aero L-159, 6 C-130J Super Hercules, 3 C-130 Hercules, 6 An-32, 10 CH-4
LEB: 6 Embraer EMB-314 Super Tucano
PER: 41 HESA F-14A Tomcat, 60 F-4E Phantom II, 65 F-5E Tiger II, 24 MiG-29 Fulcrum, 23 Su-24M, 17 J-7II, 10 Mirage F1, 7 HESA Saeqeh, 4 HESA Kowsar, 10 Su-25, 10 Su-17M4, 28 C-130 Hercules, 8 Il-76MD, 10 Fokker F27 Friendship, 11 An-74, 12 Harbin Y-12, 5 P-3 Orion, 35 Pilatus PC-7, 15 Embraer EMB-312 Tucano, 30 Shahed 129, 24 Mohajer-6
SYR: 60 MiG-21bis, 50 MiG-23 ML/MLD, 28 MiG-29 Fulcrum, 34 Su-17M4, 18 Su-24M, 20 MiG-27, 30 Aero L-39, 4 Il-76, 6 An-26
EGY: 168 F-16C Blk 40/42, 40 F-16A Blk 20, 24 Rafale C, 45 MiG-29M Fulcrum, 18 Mirage 2000C, 50 Mirage 5, 7 E-2 Hawkeye, 20 C-130 Hercules, 21 Airbus C-295, 3 Il-76MD, 90 Hongdu JL-8, 30 Dassault Alpha Jet, 20 GJ-2 Wing Loong II R: 30 F-4E Phantom II, 20 J-7II
ALG: 58 Su-30MKA, 24 MiG-29S Fulcrum, 11 MiG-25 Foxbat, 36 Su-24M, 16 Yak-130, 36 Aero L-39, 11 Il-76MD, 15 C-130 Hercules, 2 C-130J Super Hercules, 6 Airbus C-295, 10 CH-4
MOR: 23 F-16C Blk 50/52, 26 Mirage F1, 26 F-5E Tiger II, 19 Dassault Alpha Jet, 24 Pilatus PC-9, 12 C-130 Hercules, 4 Alenia C-27J, 6 CASA/IPTN CN-235, 3 IAI Heron
TUN: 12 F-5E Tiger II, 9 Aero L-159, 2 C-130J Super Hercules, 8 C-130 Hercules, 18 SIAI-Marchetti SF.260
LBA: 8 MiG-23 ML/MLD, 3 Mirage F1, 10 Aero L-39, 6 G-2 Galeb, 1 C-130 Hercules, 1 Il-76, 12 Bayraktar TB2
HOR: 12 MiG-21bis, 8 MiG-23 ML/MLD, 3 Mirage F1, 14 MiG-29S Fulcrum, 4 Su-24M, 6 Il-76, 2 An-26, 8 GJ-2 Wing Loong II
GRE: 115 F-16C Blk 50/52, 38 F-16C Blk 40/42, 33 F-4E Peace Icarus 2000, 24 Mirage 2000-5F, 17 Mirage 2000C, 4 BRA/EMB 145 AEWC, 8 Alenia C-27J, 13 C-130 Hercules, 4 P-3 Orion
POL: 48 F-16C Blk 50/52, 28 MiG-29 Fulcrum, 18 Su-17M4, 16 Airbus C-295, 5 C-130 Hercules, 23 PZL M28 Skytruck, 8 PZL M28B Bryza, 12 M-346 Master
CZE: 14 JAS 39 Gripen C/D, 16 Aero L-159, 8 Aero L-39, 4 Airbus C-295, 4 Let L-410
SLO: 11 MiG-29 Fulcrum, 7 Aero L-39, 2 Alenia C-27J, 5 Let L-410
HUN: 14 JAS 39 Gripen C/D, 4 An-26
ROM: 17 F-16A Blk 20, 20 MiG-21 LanceR C, 5 C-130 Hercules, 7 Alenia C-27J, 20 IAR-99
BUL: 14 MiG-29S Fulcrum, 8 Su-25, 3 Alenia C-27J, 1 An-26, 6 Aero L-39, 1 Let L-410
CRO: 12 MiG-21bis, 17 Pilatus PC-9, 2 An-32V
SLV: 9 Pilatus PC-9, 1 Let L-410
SER: 14 MiG-29 Fulcrum, 17 J-22 Orao, 20 G-4 Super Galeb, 3 MiG-21bis, 2 An-26, 6 CHI/CH-4
BOS: 1 J-21 Jastreb
AUS: 15 ENG/Typhoon Tranche 1, 3 C-130 Hercules, 12 Pilatus PC-7, 12 SWE/Sk-60
SWI: 30 F/A-18C Hornet, 26 F-5E Tiger II, 27 Pilatus PC-7, 9 Pilatus PC-9
HOL: 61 F-16C Blk 40/42, 8 F-35A Lightning II, 4 C-130 Hercules, 13 Pilatus PC-7
BEL: 54 F-16C Blk 40/42, 7 C-130 Hercules, 32 SIAI-Marchetti SF.260
LUX: 16 E-3 Sentry, 1 A400M Atlas
DEN: 44 F-16C Blk 40/42, 4 C-130J Super Hercules, 27 SAAB T-17
NRY: 55 F-16C Blk 40/42, 25 F-35A Lightning II, 6 P-3 Orion, 4 C-130J Super Hercules, 16 Saab MFI-17 Supporter
SWE: 97 JAS 39 Gripen C/D, 5 C-130 Hercules, 2 S-100B Argus, 50 Sk-60
FIN: 55 F/A-18C Hornet, 7 F/A-18D Hornet, 47 BAE Systems Hawk, 3 Airbus C-295
EST: 2 An-2, 2 PZL M28 Skytruck
LAT: 4 An-2
LIT: 3 Alenia C-27J, 1 Aero L-39, 2 Let L-410
IRE: 2 CASA/IPTN CN-235, 8 Pilatus PC-9
POR: 28 F-16A Blk 20, 5 P-3 Orion, 6 C-130 Hercules, 12 Airbus C-295, 7 Socata TB 30 Epsilon
UKR: 34 Su-27S, 37 MiG-29 Fulcrum, 14 Su-24M, 31 Su-25, 9 Su-24MR, 47 Aero L-39, 22 An-26, 7 Il-76MD, 1 An-70, 2 Be-12, 6 Bayraktar TB2 R: 30 MiG-29 Fulcrum, 20 Su-27S, 15 Su-24M
BLR: 38 MiG-29S Fulcrum, 4 Su-30SM, 67 Su-25, 11 Yak-130, 9 Aero L-39, 2 Il-76MD, 5 An-26 R: 20 Su-27S
MLV: 1 An-72, 2 An-2 R: 6 MiG-29S Fulcrum
GEO: 3 Su-25KM Scorpion, 8 Aero L-29, 6 An-2, 1 An-32
ARM: 4 Su-30SM, 13 Su-25, 14 Aero L-39, 3 Il-76, 5 An-2
AZE: 14 MiG-29 Fulcrum, 17 Su-25, 2 Su-24M, 5 MiG-21bis, 12 Aero L-39, 2 Il-76, 12 Bayraktar TB2, 10 Elbit Hermes 900
KAZ: 24 Su-30SM, 12 MiG-29 Fulcrum, 20 Su-27S, 14 Su-25, 20 MiG-31 Foxhound, 17 Aero L-39, 8 Airbus C-295, 8 An-26, 2 GJ-2 Wing Loong II, 12 MiG-27
UZB: 38 MiG-29 Fulcrum, 13 Su-27S, 20 Su-25, 14 Aero L-39, 4 Airbus C-295, 6 An-12BP, 6 Il-76
TRK: 24 MiG-29 Fulcrum, 20 Su-25, 2 Aero L-39, 1 An-26, 2 Alenia C-27J, 3 CH-4
KYR: 4 Aero L-39, 2 An-26
TAJ: 4 Aero L-39
AFG: 23 Embraer EMB-314 Super Tucano, 4 C-130 Hercules, 24 DHC-6 Twin Otter
MON: 2 MiG-29 Fulcrum, 2 An-26, 1 An-24RT
PAK: 76 F-16A Blk 20, 116 JF-17 Thunder, 82 Mirage 5, 75 Mirage III, 136 F-7 Airguard, 5 Saab 2000 Erieye, 4 Shaanxi Y-8X, 16 C-130 Hercules, 4 CASA/IPTN CN-235, 2 Il-76, 7 P-3 Orion, 38 Hongdu JL-8, 60 Saab MFI-17 Supporter, 5 CH-4
BAN: 8 MiG-29 Fulcrum, 36 F-7 Airguard, 14 Yak-130, 15 Hongdu JL-8, 5 C-130J Super Hercules, 3 An-32, 3 Let L-410
SRI: 5 IAI Kfir, 6 F-7 Airguard, 7 Hongdu JL-8, 2 C-130 Hercules, 5 An-32, 8 Harbin Y-12
NEP: 3 Harbin Y-12, 2 PZL M28 Skytruck
BRM: 31 MiG-29 Fulcrum, 6 JF-17 Thunder, 24 F-7 Airguard, 21 A-5, 12 Yak-130, 50 Hongdu JL-8, 5 Shaanxi Y-8, 11 CH-4, 5 Fokker F27 Friendship
SIA: 50 F-16A Blk 20, 11 JAS 39 Gripen C/D, 2 Saab 2000 Erieye, 30 F-5E Tiger II, 12 KOR/T-50 Golden Eagle, 20 Aero L-39, 17 Dassault Alpha Jet, 14 Pilatus PC-9, 12 C-130 Hercules, 6 Dornier 228, 2 P-3 Orion, 2 Airbus C-295
LAO: 4 Yak-130, 4 An-24T, 5 Harbin Y-12
CBD: 5 Aero L-39, 2 Harbin Y-12 R: 9 MiG-21bis
VIE: 11 Su-27S, 35 Su-30MK2, 34 Su-17M4, 25 Aero L-39, 3 Airbus C-295, 6 DHC-6 Twin Otter, 20 An-26
MAY: 18 SOV/Su-30MKI, 8 F/A-18D Hornet, 12 Hawk 200, 4 A400M Atlas, 14 C-130 Hercules, 7 CASA/IPTN CN-235, 17 Pilatus PC-7, 7 Aermacchi MB-339
SIN: 40 F-15E Strike Eagle, 60 F-16C Blk 50/52, 4 Gulfstream G550 Eitam, 9 C-130 Hercules, 5 Fokker F27 Friendship, 12 M-346 Master, 5 IAI Heron, 8 Elbit Hermes 900
IND: 33 F-16C Blk 50/52, 5 Su-27S, 11 Su-30MK2, 23 Hawk 200, 7 BAE Hawk T1, 15 KOR/T-50 Golden Eagle, 13 Embraer EMB-314 Super Tucano, 24 C-130 Hercules, 9 Airbus C-295, 15 CASA/IPTN CN-235, 12 C-212 Aviocar, 4 CH-4
PHI: 12 FA-50 Fighting Eagle, 6 Embraer EMB-314 Super Tucano, 8 OV-10 Bronco, 5 C-130 Hercules, 7 Airbus C-295, 18 SIAI-Marchetti SF.260, 9 Elbit Hermes 900
BRU: 1 CASA/IPTN CN-235, 4 Pilatus PC-7
TAI: 141 F-16A Blk 20, 55 Mirage 2000-5F, 127 F-CK-1 Ching-kuo, 25 F-5E Chung Cheng, 6 E-2 Hawkeye, 12 P-3 Orion, 20 C-130 Hercules, 50 AT-3 R: 40 F-5E Chung Cheng
NKO: 18 MiG-29S Fulcrum, 46 MiG-23 ML/MLD, 26 MiG-21bis, 120 J-7II, 97 J-6, 105 J-5, 34 Su-25, 80 Harbin H-5, 100 An-2, 80 Shaanxi Y-5, 2 Il-76 R: 80 J-6, 18 Su-7BMK, 80 An-2
NZL: 6 P-3 Orion, 5 C-130 Hercules, 11 Pilatus PC-9
PAP: 3 CASA/IPTN CN-235, 3 DHC-6 Twin Otter
BRA: 43 F-5E Tiger II, 43 AMX A-1, 95 Embraer EMB-314 Super Tucano, 80 Embraer EMB-312 Tucano, 5 EMB 145 AEWC, 9 P-3 Orion, 3 Embraer KC-390, 20 C-130 Hercules, 14 Airbus C-295, 50 EMB 110 Bandeirante, 8 EMB 111A Patrulha, 6 A-4 Skyhawk, 2 IAI Heron
ARG: 6 A-4AR Fightinghawk, 20 IA 58 Pucará, 20 IA 63 Pampa, 12 Embraer EMB-312 Tucano, 5 C-130 Hercules, 4 Fokker F27 Friendship, 6 DHC-6 Twin Otter, 5 Super Etendard, 4 S-2 Tracker, 2 P-3 Orion R: 14 A-4AR Fightinghawk, 5 Super Etendard
CHL: 46 F-16C Blk 40/42, 12 F-5E Tiger II, 12 Embraer EMB-314 Super Tucano, 20 CASA C-101, 3 C-130 Hercules, 14 DHC-6 Twin Otter, 3 P-3 Orion, 3 Airbus C-295, 1 Boeing EL/M-2075 Phalcon
PRU: 19 MiG-29 Fulcrum, 12 Mirage 2000C, 12 Su-25, 20 KOR/KAI KT-1 Woongbi, 16 A-37 Dragonfly, 4 Alenia C-27J, 4 An-32V, 3 C-130 Hercules, 12 DHC-6 Twin Otter
COL: 22 IAI Kfir, 24 Embraer EMB-314 Super Tucano, 12 A-37 Dragonfly, 6 AC-47 Spooky, 7 C-130 Hercules, 6 Airbus C-295, 3 CASA/IPTN CN-235, 14 Embraer EMB-312 Tucano, 6 Elbit Hermes 900
ECU: 12 Cheetah, 18 Embraer EMB-314 Super Tucano, 3 C-130 Hercules, 3 Airbus C-295, 3 DHC-6 Twin Otter
VEN: 21 Su-30MK2, 15 F-16A Blk 20, 23 Hongdu JL-8, 8 Shaanxi Y-8, 3 C-130 Hercules, 12 Embraer EMB-312 Tucano, 10 PZL M28 Skytruck
BOL: 6 Hongdu JL-8, 4 C-130 Hercules, 15 Pilatus PC-7, 3 DHC-6 Twin Otter
PAR: 6 Embraer EMB-312 Tucano, 4 C-212 Aviocar
URG: 10 A-37 Dragonfly, 4 IA 58 Pucará, 2 C-130 Hercules, 4 C-212 Aviocar, 5 Pilatus PC-7
MEX: 3 F-5E Tiger II, 60 Pilatus PC-7, 60 Pilatus PC-9, 8 C-130 Hercules, 4 Alenia C-27J, 14 Airbus C-295, 7 CASA/IPTN CN-235, 3 EMB 145 AEWC
CUB: 11 MiG-21bis, 13 MiG-23 ML/MLD, 3 MiG-29 Fulcrum, 20 Aero L-39, 5 An-26, 1 Il-76
DOM: 8 Embraer EMB-314 Super Tucano, 3 C-212 Aviocar
HON: 6 Embraer EMB-312 Tucano, 8 A-37 Dragonfly, 7 F-5E Tiger II, 1 C-130 Hercules
ELS: 14 A-37 Dragonfly, 2 C-47 Skytrain
GUA: 4 Pilatus PC-7, 1 A-37 Dragonfly, 3 C-47 Skytrain
NIC: 2 An-26
PAN: 5 C-212 Aviocar, 3 DHC-6 Twin Otter
SUR: 1 C-212 Aviocar
TRI: 2 DHC-6 Twin Otter
SAF: 26 JAS 39 Gripen C/D, 24 BAE Systems Hawk, 35 Pilatus PC-7, 6 C-130 Hercules, 8 C-47 Skytrain, 5 C-212 Aviocar
AGL: 12 Su-30MK2, 18 Su-27S, 22 MiG-23 ML/MLD, 20 MiG-21bis, 13 Su-17M4, 10 Su-24M, 10 Su-25, 6 Hongdu JL-8, 6 Embraer EMB-314 Super Tucano, 4 Il-76, 10 An-12B, 2 Airbus C-295
NAM: 8 F-7 Airguard, 4 Hongdu JL-8, 2 Harbin Y-12
BOT: 13 F-5 Freedom Fighter, 5 Pilatus PC-7, 3 C-130 Hercules, 4 BN-2 Defender, 2 CASA/IPTN CN-235
ZIM: 9 F-7 Airguard, 10 Hongdu JL-8, 8 C-212 Aviocar, 20 SIAI-Marchetti SF.260
ZAM: 6 JL-10, 15 Hongdu JL-8, 2 Alenia C-27J, 5 Harbin Y-12, 6 SIAI-Marchetti SF.260
MOZ: 8 MiG-21bis, 2 An-26
MAD: 1 CASA/IPTN CN-235, 2 An-26
TNZ: 14 J-7II, 6 Hongdu JL-8, 2 Shaanxi Y-8, 2 Harbin Y-12
KEN: 17 F-5E Tiger II, 10 Embraer EMB-312 Tucano, 3 Alenia C-27J, 3 DHC-8 Dash 8, 8 Harbin Y-12
UGA: 6 Su-30MK2, 5 MiG-21bis, 8 Aero L-39
RWA: 1 DHC-6 Twin Otter
ETH: 17 Su-27S, 9 MiG-23, 3 Su-25, 14 Aero L-39, 6 C-130 Hercules, 2 An-12B, 2 DHC-6 Twin Otter
ERI: 8 MiG-29S Fulcrum, 2 Su-27S, 4 Aermacchi MB-339, 3 Harbin Y-12
DJI: 2 CASA/IPTN CN-235, 2 Harbin Y-12
SUD: 11 MiG-29S Fulcrum, 8 Su-25, 8 Su-24M, 9 A-5, 8 Hongdu JL-8, 3 C-130 Hercules, 6 An-26, 3 CH-4
SSU: 2 DHC-6 Twin Otter
NIG: 9 F-7 Airguard, 12 Dassault Alpha Jet, 9 Aermacchi MB-339, 10 Aero L-39, 4 C-130 Hercules, 3 Aeritalia G.222, 4 Dornier 228, 4 CH-4
GAH: 4 Hongdu JL-8, 2 Aero L-39, 3 Airbus C-295, 1 Harbin Y-12
CDI: 2 An-26
SEN: 4 KOR/KAI KT-1 Woongbi, 2 CASA/IPTN CN-235, 3 Fokker F27 Friendship
MAL: 4 Embraer EMB-314 Super Tucano, 2 Airbus C-295, 1 Harbin Y-12
BFA: 3 Embraer EMB-314 Super Tucano, 1 CASA/IPTN CN-235
NGR: 2 Su-25, 1 C-130 Hercules
CHA: 9 Su-25, 1 MiG-29S Fulcrum, 2 Alenia C-27J, 2 Pilatus PC-7, 1 C-130 Hercules
MAU: 4 Embraer EMB-314 Super Tucano, 2 Harbin Y-12, 1 BN-2 Defender
CAM: 4 Dassault Alpha Jet, 3 C-130 Hercules, 1 CASA/IPTN CN-235, 2 Harbin Y-12
GAB: 6 Mirage F1, 1 CASA/IPTN CN-235, 1 C-130 Hercules
CNG: 2 Mirage F1, 1 An-32
DRC: 4 Su-25, 2 MiG-23, 2 An-26
EGU: 4 Su-25, 2 Aero L-39, 1 An-72P, 2 Airbus C-295
BEN: 1 DHC-6 Twin Otter
TOG: 2 Dassault Alpha Jet, 3 Socata TB 30 Epsilon, 1 DHC-5 Buffalo
GUI: 3 MiG-21bis
YEM: 3 An-26
ABK: 5 Aero L-39, 2 An-2
SEY: 2 Dornier 228
MRT: 3 Dornier 228
MLD: 2 Dornier 228
MLT: 3 BN-2 Defender
BLZ: 1 BN-2 Defender
VER: 1 Dornier 228
ICE: 1 DHC-8 Dash 8
CYP: 1 BN-2 Defender
JAM: 1 BN-2 Defender
BAH: 1 BN-2 Defender
GUY: 1 BN-2 Defender
'''

# Paises sin aviones propios de la escala de MD en 2020.
NO_AIR = '''ADO AIA ALB ANT BAR BHU BUR CAR COM COS DMI DPR FAO FIJ FSA FYR GAM GRA GRN GUB HAI HAM HEZ HKG HLS HOU KAC KAR KIR KOS KUR LES LIB LIC LPR MAC MAR MIC MLW
MNC MNT NAU NCY NKR NPM NUS PAL PAU PMR PUN ROJ SAM SAO SHA SHN SIE SMA SML SOL SOM SOO STK STL STV SWA TAL TIM TON TUL VAN WAA'''.split()

# Astilleros y fabricas de aviones: PAIS: disenio | instalaciones | avance del primero | cantidad
PRODUCTION = r'''
USA: Gerald R. Ford Class | 5 | 0.71 | 2; Arleigh Burke Class Flight IIA | 5 | 0.43 | 9; Virginia Class Block III | 5 | 0.57 | 9; San Antonio Class | 3 | 0.37 | 2; America Class | 3 | 0.29 | 1; Independence Class | 3 | 0.61 | 7; Freedom Class | 3 | 0.53 | 6
USA: F-35A Lightning II | 5 | 0 | 0; F-35B Lightning II | 2 | 0 | 0; F-35C Lightning II | 1 | 0 | 0; F/A-18E Super Hornet | 1 | 0 | 0; P-8A Poseidon | 1 | 0 | 0; C-130J Super Hercules | 1 | 0 | 0; MQ-9A Reaper | 1 | 0 | 0
CHI: Type 055 Class | 5 | 0.67 | 7; Type 052D Class | 5 | 0.59 | 10; Type 056A Class | 3 | 0.71 | 8; Type 071 Class | 3 | 0.77 | 1; Type 039A Class | 3 | 0.41 | 3; Type 094 Class | 2 | 0.33 | 1
CHI: J-20A Mighty Dragon | 3 | 0 | 0; J-16 Strike Flanker | 3 | 0 | 0; J-10C Vigorous Dragon | 3 | 0 | 0; Y-20A Kunpeng | 1 | 0 | 0; H-6K Badger | 1 | 0 | 0; GJ-2 Wing Loong II | 1 | 0 | 0; KJ-500 | 1 | 0 | 0
SOV: Admiral Gorshkov Class | 4 | 0.37 | 6; Steregushchiy Class | 4 | 0.61 | 6; Karakurt Class | 3 | 0.53 | 9; Borei Class | 4 | 0.67 | 5; Yasen Class | 4 | 0.83 | 6; Improved Kilo Class | 3 | 0.79 | 5; Ivan Gren Class | 2 | 0.93 | 3; Lada Class | 1 | 0.57 | 2
SOV: Su-35S | 2 | 0 | 0; Su-34 | 2 | 0 | 0; Su-30SM | 1 | 0 | 0; Il-76MD-90A | 1 | 0 | 0; Orion | 1 | 0 | 0
ENG: Astute Class | 4 | 0.77 | 3; River Class | 1 | 0.89 | 1
ENG: Typhoon Tranche 3 | 1 | 0 | 0
FRA: Aquitaine Class | 3 | 0.73 | 2
FRA: Rafale C | 2 | 0 | 0; Rafale M | 1 | 0 | 0
RAJ: Kalvari Class | 3 | 0.83 | 4; Kolkata Class | 4 | 0.61 | 4; Shivalik Class | 3 | 0.37 | 7; Arihant Class | 2 | 0.71 | 2
RAJ: HAL Tejas | 1 | 0 | 0
JAP: Sōryū Class | 3 | 0.93 | 1; Maya Class | 3 | 0.83 | 1
JAP: Kawasaki P-1 | 1 | 0 | 0; Kawasaki C-2 | 1 | 0 | 0
KOR: Daegu Class | 3 | 0.77 | 7; Dokdo Class | 2 | 0.91 | 1; Cheon Wang Bong Class | 1 | 0.67 | 1
KOR: FA-50 Fighting Eagle | 1 | 0 | 0
ITA: Bergamini Class | 3 | 0.57 | 2
ITA: M-346 Master | 1 | 0 | 0
GER: Baden-Württemberg Class | 2 | 0.87 | 2; Braunschweig Class | 2 | 0.31 | 5
GER: Typhoon Tranche 3 | 1 | 0 | 0
SPR: A400M Atlas | 1 | 0 | 0; Airbus C-295 | 1 | 0 | 0
TUR: Ada Class | 2 | 0.23 | 1
TUR: Bayraktar TB2 | 1 | 0 | 0; TAI Anka-S | 1 | 0 | 0
PER: Moudge Class | 1 | 0.79 | 1; Fateh Class | 1 | 0.47 | 1
PER: Mohajer-6 | 1 | 0 | 0; HESA Kowsar | 1 | 0 | 0

TAI: Tuo Chiang Class | 1 | 0.63 | 3
SWE: JAS 39 Gripen C/D | 1 | 0 | 0
BRA: Embraer KC-390 | 1 | 0 | 0; Embraer EMB-314 Super Tucano | 1 | 0 | 0
ISR: Elbit Hermes 900 | 1 | 0 | 0
'''

# Almirantes: PAIS | region de los retratos | retirados o muertos | de MD que se suman | nuevos (nombre:habilidad)
ADMIRALS = r'''
USA|north_america|John_Richardson William_Moran Michelle_Howard Scott_Swift Nora_Tyson||Michael Gilday:4, John Aquilino:4, Christopher Grady:4, Robert Burke:3, Samuel Paparo:4, William Merz:3
CHI|asia|zhang_dingfa wu_shengli zhang_lianzhong he_linzhong zhao_guojun yao_zhilou||Shen Jinlong:4, Dong Jun:3, Wang Hai:3, Li Yujie:3
SOV|europe|aleksandr_viktorovich_vitko viktor_petrovich_kravchuk||Aleksandr Moiseyev:4, Igor Osipov:3, Sergey Pinchuk:3
ENG|europe|nigel_essenhigh alan_west ian_forbes jonathon_band mark_stanhope james_burnell_nugent john_weale george_zambellas||Jerry Kyd:4, Ben Key:3, Keith Blount:3
FRA|europe|pierre_forissier edouard_guillaud yann_tainguy xavier_magne benoit_chomel_de_jarnieu||Christophe Prazuck:4, Pierre Vandier:4, Jean-Philippe Rolland:3
GER|europe|Hans-Joachim_Stricker Heinz-Eugen_Eberbach|rainer_brinkmann|Andreas Krause:3
ITA|europe|rinaldo_veri flavio_biaggi giuseppe_abbamonte donato_marzano||Giuseppe Cavo Dragone:4, Paolo Treu:3, Enrico Credendino:3
SPR|europe|fernando_garcia_sanchez francisco_jose_cortes_uria||Teodoro López Calderón:3
JAP|japan|tomohisa_takei yutaka_murakawa||Hiroshi Yamamura:4, Hideki Yuasa:3
KOR|asia|moon_byungok park_dongsun park_seongsoo sim_seungseop||Boo Suk-jong:3, Kim Jung-soo:3
RAJ|asia|ashok_kumar g_pabby a_karve||Karambir Singh:4, Ajit Kumar P:3, Atul Kumar Jain:3
TUR|middle_east|hasan_usaklioglu|adnan_ozbal|
PER|middle_east|sajjad_kouchaki||Alireza Tangsiri:3
ISR|middle_east|||Eli Sharvit:4
BRA|latin_america|sergio_gitirana_florencio_chagasteles roberto_de_guimaraes_carvalho julio_soares_de_moura_neto||Ilques Barbosa Junior:3, Alípio Jorge:3
AST|north_america|chris_barrie david_shackleton||Michael Noonan:3, Jonathan Mead:3
TAI|asia|lin_zhen_yi gao_guang_qi dong_xiang_long||Liu Chih-pin:3
HOL|europe|luuk_kroon||Rob Kramer:3
NRY|europe||nils_andreas_stensones|Rune Andersen:3
DEN|europe|finn_hansen|torben_mikkelsen|
SWE|europe|Jorgen_Ericsson Claes_Goran_Hagstrom BO_Rask||Ewa Skoog Haslum:3
GRE|europe|dimitrios_gousis|stylianos_petrakis|
POR|europe|vidal_abreu|henrique_gouveia_e_melo|
POL|europe|||Jarosław Ziemiański:3
CAN|north_america|||Art McDonald:3
IND|asia|agus_suhartono marsetio||Yudo Margono:3
SIA|asia|chumpol_patchusanont sathiraphan_keyanon||Luechai Ruddit:3
SIN|asia|ronnie_tay chew_men_leong|aaron_beng|
PHI|asia|guillermo_wong||Giovanni Carlo Bacordo:3
PAK|asia|||Zafar Mahmood Abbasi:3
CHL|latin_america|jorge_arancibia||Julio Leiva:3
ARG|latin_america|dardo_difalco||Julio Guardia:3
EGY|middle_east|||Ahmed Khaled Hassan:3
SAF|africa|||Mosiwa Hlongwane:3
UKR|europe|mykhailo_yezhel|oleksii_neizhpapa|
MEX|latin_america|||José Rafael Ojeda:3
'''

# ================================================================ GENERADOR
MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(os.path.dirname(MOD), 'Millennium-Dawn-2.0.3')
MARK = '# GENERATED by herramientas/mar_aire_2020.py: do not edit by hand.\n'
AIRBASE = 24          # NAir/NBuildings AIRBASE_CAPACITY_MULT of Millennium Dawn: planes per air base level
DECK = 12             # NAir.CARRIER_SIZE_STAT_INCREMENT: planes per point of carrier_size
errs = []
def bad(x): errs.append(x)
def rd(p): return open(p, encoding='utf-8-sig', errors='replace').read()
TOK = re.compile(r'#[^\n]*|"[^"\n]*"|[{}]|[<>=]=?|[^\s{}=<>"#]+')
def parse(t):
	toks = [x for x in TOK.findall(t) if x[0] != '#']
	def blk(i):
		out = []
		while i < len(toks) and toks[i] != '}':
			k = toks[i]
			if k == '{': v, i = blk(i + 1); out.append((None, v)); i += 1; continue
			if i + 1 < len(toks) and toks[i + 1] in ('=', '<', '>', '<=', '>=', '=='):
				if toks[i + 2] == '{': v, i = blk(i + 3); out.append((k.strip('"'), v)); i += 1
				else: out.append((k.strip('"'), toks[i + 2].strip('"'))); i += 3
			else: out.append((k.strip('"'), None)); i += 1
		return out, i
	return blk(0)[0]
def g(b, k, d=None): return next((v for a, v in b if a == k), d)
def ga(b, k): return [v for a, v in b if a == k]
def walk(b):
	for k, v in b:
		yield k, v
		if isinstance(v, list): yield from walk(v)
def md(p): return sorted(glob.glob(os.path.join(MD, p)))
def both(p):
	"""Files of Millennium Dawn, with ours on top (same name = replaced)."""
	d = {os.path.basename(f): f for f in md(p)}
	d.update({os.path.basename(f): f for f in glob.glob(os.path.join(MOD, p)) if not os.path.basename(f).startswith('MDR20')})
	return [d[k] for k in sorted(d)]

# ---- mapa: duenio de cada estado al 17 de agosto de 2020, bases aereas y puertos
STATE = {}; PROV = {}
for f in both('history/states/*.txt'):
	s = g(parse(rd(f)), 'state')
	if not s: continue
	i = int(g(s, 'id')); h = g(s, 'history'); x = dict(own=None, air=0, port={})
	def apply(b):
		for k, v in b:
			if k == 'owner': x['own'] = v
			elif k == 'buildings':
				for a, y in v:
					if a == 'air_base': x['air'] = int(y)
					elif isinstance(y, list) and g(y, 'naval_base'): x['port'][int(a)] = int(g(y, 'naval_base'))
	apply(h)
	for d, v in sorted(((tuple(map(int, k.split('.')[:3])), v) for k, v in h if k and re.match(r'\d+\.\d+\.\d+', k)), key=lambda q: q[0]):
		if d <= (2020, 8, 17): apply(v)
	STATE[i] = x
	for p, _ in g(s, 'provinces'): PROV[int(p)] = i
OWNERS = {x['own'] for x in STATE.values()} - {None}
SEA = {int(q[0]) for q in (l.split(';') for l in open(MOD + '/map/definition.csv', encoding='latin-1')) if q[0].isdigit() and q[5].strip() == 'true'}
COASTAL = {int(q[0]) for q in (l.split(';') for l in open(MOD + '/map/definition.csv', encoding='latin-1')) if q[0].isdigit() and q[4] == 'land' and q[5].strip() == 'true'}
COAST = {STATE[PROV[p]]['own'] for p in COASTAL if p in PROV} | {x['own'] for x in STATE.values() if x['port']}

# ---- investigaciones de cada pais en 2020, y que tecnologia habilita cada casco o pieza
TECH_2020 = json.load(open(MOD + '/herramientas/historia_2020_tech.json', encoding='utf-8'))
USA_FX = rd(MD + '/common/scripted_effects/99_USA_main_scripted_effects.txt')
import fuera_2020
HIST = {os.path.basename(f)[:3]: fuera_2020.alive(fuera_2020.apply(os.path.basename(f)[:3], rd(f))[0]) for f in md('history/countries/*.txt')}
ENABLES = collections.defaultdict(set)
for f in both('common/technologies/*.txt'):
	for k, v in parse(rd(f)):
		if k == 'technologies':
			for t, b in v:
				for a, y in walk(b if isinstance(b, list) else []):
					if a in ('enable_equipments', 'enable_equipment_modules') and isinstance(y, list):
						for q, _ in y: ENABLES[q].add(t)
def scripts(t): return [HIST[t], TECH_2020.get(t, '')] + ([USA_FX] if t == 'USA' else [])
_tech = {}
def techs(t):
	if t not in _tech: _tech[t] = {a for s in scripts(t) for k, v in walk(parse(s)) if k == 'set_technology' and isinstance(v, list) for a, b in v if b == '1'}
	return _tech[t]
def plain(e): return re.sub(r'(small|medium|large)_plane_[a-z_]+?_airframe', r'\1_plane_airframe', e)   # role airframes are copies of the plain one
def knows(t, e): return not (ENABLES.get(e) or ENABLES.get(plain(e))) or bool((ENABLES.get(e, set()) | ENABLES.get(plain(e), set())) & techs(t))

# ---- cascos, fuselajes y piezas
EQUIP = {}; MODULE = {}
for f in both('common/units/equipment/*.txt'):
	for k, v in parse(rd(f)):
		if k == 'equipments':
			for e, b in v:
				if isinstance(b, list): EQUIP[e] = b
		if k == 'duplicate_archetypes':
			for e, b in v:
				if isinstance(b, list): EQUIP.setdefault(e, b)
for f in both('common/units/equipment/modules/*.txt'):
	for k, v in parse(rd(f)):
		if k == 'equipment_modules':
			for m, b in v:
				if isinstance(b, list): MODULE[m] = b
def slots(kind):
	for e in (kind, plain(kind)):
		seen = 0
		while e in EQUIP and seen < 4:
			s = g(EQUIP[e], 'module_slots')
			if isinstance(s, list): return {a: (g(b, 'allowed_module_categories') if isinstance(b, list) else None, isinstance(b, list) and g(b, 'required') == 'yes') for a, b in s}
			e = g(EQUIP[e], 'archetype') or ''; seen += 1
	return {}
def exists(kind): return kind in EQUIP or plain(kind) in EQUIP

# ---- disenios que ya existen: por pais y nombre
VAR = collections.defaultdict(dict)      # (country, name) -> {type: modules}
def designs(t): return [v for k, v in walk(parse(t)) if k == 'create_equipment_variant']
for t in HIST:
	for s in scripts(t):
		if 'create_equipment_variant' in s:
			for v in designs(s): VAR[t, g(v, 'name')][g(v, 'type')] = v
LATER = collections.defaultdict(list)    # designs of focuses and events: only a source of parts
for f in md('common/national_focus/*.txt') + md('events/*.txt') + md('common/decisions/*.txt'):
	s = rd(f)
	if 'create_equipment_variant' in s:
		for v in designs(s): LATER[g(v, 'name')].append(v)
AI = {}
for f in md('common/ai_equipment/*.txt'):
	c = os.path.basename(f)[:3]
	for _, b in parse(rd(f)):
		for d, x in b if isinstance(b, list) else []:
			if isinstance(x, list) and g(x, 'target_variant'): AI[c, re.sub('^' + c + '_', '', d)] = g(x, 'target_variant')
def family(e): return re.sub(r'_\d+$', '', plain(e or ''))
def one(m):
	while isinstance(m, list): m = g(m, 'module') or (g(m, 'any_of') or [(None, None)])[0][0]
	return m
DESIGN = {}; CHANGED = []
# Seen in error.log: thrust below weight with an engine of generation 2. Lighter pieces; None = empty slot.
LIGHTER = {('CHI', 'J-10C Vigorous Dragon'): {'fixed_main_weapon_slot': 'weap_a2a_hardpoint_2', 'fixed_auxiliary_weapon_slot_1': 'weap_a2a_hardpoint_1', 'special_slot_type_1': None}}
def make(line, kinds):
	t, kind, name, src, icon = [x.strip() for x in line.split('|')]; who = f'{t}: disenio {name}'
	if t not in HIST: bad(f'{who}: etiqueta desconocida'); return
	if not exists(kind): bad(f'{who}: no existe {kind}'); return
	if not knows(t, kind): bad(f'{who}: {t} no tiene investigado {kind}')
	if kind in VAR.get((t, name), {}): bad(f'{who}: ya existe con ese casco')
	how, ref = src.split(' ', 1); c, ref = ref.split('/', 1)
	if how == 'A': cand = [AI[c, ref]] if (c, ref) in AI else []
	else: cand = list(VAR.get((c, ref), {}).values()) + LATER.get(ref, [])
	cand = [v for v in cand if g(v, 'modules') and family(g(v, 'type')) == family(kind)] or [v for v in cand if g(v, 'modules')]
	if not cand: bad(f'{who}: no encuentro la fuente {src}'); return
	cand.sort(key=lambda v: g(v, 'type') != kind)
	allowed = slots(kind); parts = []
	if not allowed: bad(f'{who}: {kind} no tiene ranuras')
	# A piece can open the slot of another one (missile mounts open the ammunition slot): those that open something go first.
	want = [(s, one(m)) for s, m in g(cand[0], 'modules')]; opens = lambda m: g(MODULE.get(m, []), 'allowed_module_categories') or []
	allowed = {s: ([a for a, _ in c] if c is not None else None, n) for s, (c, n) in allowed.items()}
	for slot, m in sorted(want, key=lambda x: not opens(x[1])):
		first = m
		if m in (None, 'empty'): continue
		if slot not in allowed: CHANGED.append(f'{t} {name}: sin `{first}` (el casco no tiene la ranura {slot})'); continue
		while m and not (m in MODULE and knows(t, m)):
			q = re.fullmatch(r'(.*?)(\d+)', m); m = f'{q[1]}{int(q[2]) - 1}' if q and int(q[2]) > 1 else None
		cats = allowed[slot][0]
		ok = m and (cats is None or g(MODULE[m], 'category') in cats)
		if ok:
			parts.append((slot, m))
			for s2, c2 in opens(m):
				if s2 in allowed and isinstance(c2, list) and allowed[s2][0] is not None: allowed[s2] = (allowed[s2][0] + [a for a, _ in c2], allowed[s2][1])
			if m != first: CHANGED.append(f'{t} {name}: `{first}` -> `{m}`')
		elif allowed[slot][1]:
			alt = [x for x in MODULE if g(MODULE[x], 'category') in (cats or []) and ENABLES.get(x) and knows(t, x)]
			if alt: alt.sort(key=lambda x: (x.rstrip('0123456789') != first.rstrip('0123456789'), x)); parts.append((slot, alt[0])); CHANGED.append(f'{t} {name}: `{first}` -> `{alt[0]}`')
			else: bad(f'{who}: la ranura obligatoria {slot} queda sin pieza ({first})')
		else: CHANGED.append(f'{t} {name}: sin `{first}` (no investigado o no entra en el casco)')
	pos = {s: i for i, (s, _) in enumerate(want)}; parts.sort(key=lambda x: pos.get(x[0], 99)); have = dict(parts)
	for s, (cats, need) in allowed.items():
		if need and s not in have:
			alt = sorted(x for x in MODULE if g(MODULE[x], 'category') in (cats or []) and knows(t, x))
			if alt: parts.append((s, alt[0])); CHANGED.append(f'{t} {name}: ranura obligatoria {s} con `{alt[0]}`')
			else: bad(f'{who}: falta la ranura obligatoria {s}')
	parts = [(s, LIGHTER.get((t, name), {}).get(s, m)) for s, m in parts]; parts = [p for p in parts if p[1]]
	b = [('name', name), ('type', kind), ('parent_version', '0'), ('modules', parts)]
	if icon:
		a, n = icon.split('/', 1); path = f'gfx/interface/technologies/{a}/{kinds}/{n}.dds'
		if not (os.path.exists(f'{MD}/{path}') or os.path.exists(f'{MOD}/{path}')): bad(f'{who}: no existe el icono {path}')
		b.append(('icon', path))
	for k in ('role_icon_index',):
		if g(cand[0], k): b.append((k, g(cand[0], k)))
	VAR[t, name][kind] = b; DESIGN.setdefault(t, []).append(('Man the Guns' if kinds == 'NAV' else 'By Blood Alone', b))
def rows(t): return [l.strip() for l in t.split('\n') if l.strip()]
for l in rows(SHIP_DESIGNS): make(l, 'NAV')
for l in rows(AIR_DESIGNS): make(l, 'AIR')
MAKERS = 'SOV USA SPR GER FRA CHI'.split()     # who is meant when several countries have a design with the same name
BYNAME = collections.defaultdict(set)
for t, n in VAR: BYNAME[n].add(t)
def find(t, ref, want, who):
	"""Design used by country t: its own one, 'TAG/name', or the only country that has that name."""
	lvl = None; m = re.fullmatch(r'(.*)#(\d)', ref)
	if m and not any(n == re.sub('^[A-Z]{3}/', '', ref) for _, n in VAR): ref, lvl = m[1], m[2]
	c = None
	if re.match(r'[A-Z]{3}/', ref): c, ref = ref[:3], ref[4:]
	elif (t, ref) in VAR: c = t
	else: c = next((x for x in MAKERS if x in BYNAME[ref]), next(iter(BYNAME[ref])) if len(BYNAME[ref]) == 1 else None)
	kinds = [k for k in VAR.get((c, ref), {}) if k and re.search(want, k) and (not lvl or k.endswith('_' + lvl))]
	if not kinds: bad(f'{who}: no existe el disenio {ref!r}' + (f' de {c}' if c else f' (lo tienen {sorted(BYNAME[ref])})')); return None
	return c, ref, sorted(kinds)[-1]

# ---- escritura
def q(v): return v if re.fullmatch(r'[\w.:-]+', v) else f'"{v}"'
QUOTED = {'name', 'icon', 'version_name', 'variant_name', 'creator', 'owner', 'has_dlc'}
def fmt(b, n):
	s = ''
	for k, v in b:
		if isinstance(v, list): s += '\t' * n + f'{k} = {{\n' + fmt(v, n + 1) + '\t' * n + '}\n'
		else: s += '\t' * n + (f'{k} = ' + (f'"{v}"' if k in QUOTED else q(v)) if v is not None else k) + '\n'
	return s
OUT = {}; HISTORY = {}
def hist(t, *l): HISTORY.setdefault(t, []).extend(l)

# ---- flotas
UNIT = {}        # hull family -> sub-unit used by Millennium Dawn
SHIP_UNIT = {'stealth_destroyer_hull': 'stealth_destroyer', 'carrier_hull': 'carrier'}
NAVAL = {}
for f in md('history/units/*_2000_naval_mtg.txt'):
	t = os.path.basename(f)[:3]; u = parse(rd(f)); NAVAL[t] = u
	for _, x in walk(u):
		if isinstance(x, list) and g(x, 'definition') and g(x, 'equipment'): UNIT.setdefault(family(g(x, 'equipment')[0][0]), collections.Counter())[g(x, 'definition')] += 1
UNIT = {k: v.most_common(1)[0][0] for k, v in UNIT.items()}; UNIT.update(SHIP_UNIT)
UNIT['helicopter_operator_hull'] = 'helicopter_operator'; UNIT['destroyer_hull'] = 'destroyer'
SUBUNITS = {k for f in md('common/units/*.txt') for a, b in parse(rd(f)) if a == 'sub_units' for k, _ in b}
EXP = {'USA': .6, 'ENG': .6, 'FRA': .55, 'JAP': .5, 'AST': .5, 'KOR': .45, 'CHI': .35, 'SOV': .45, 'RAJ': .4, 'ISR': .55, 'ITA': .45, 'GER': .4, 'SPR': .4, 'TUR': .4,
	'CAN': .45, 'HOL': .45, 'NRY': .45, 'DEN': .45, 'SWE': .45, 'SIN': .4, 'TAI': .35, 'GRE': .4}
FLEET = {}       # country -> [(base, fleet, group, [(name, creator, class, hull)])]
cur = None
for l in rows(FLEETS):
	if l.startswith('=='):
		p = l.split(); cur = p[1]
		if cur in FLEET: bad(f'{cur}: flota repetida')
		if cur not in HIST: bad(f'{cur}: etiqueta desconocida'); 
		FLEET[cur] = []
		if len(p) > 2:
			for fl in ga(g(NAVAL[cur], 'units'), 'fleet'):
				for tf in ga(fl, 'task_force'):
					sh = []
					for s in ga(tf, 'ship'):
						h, e = g(s, 'equipment')[0]; sh.append((g(s, 'name').strip(), g(e, 'creator') or cur, g(e, 'version_name'), h))
					FLEET[cur].append([int(g(tf, 'location')), g(fl, 'name'), g(tf, 'name'), sh])
	elif l.startswith('- '):
		for n in [x.strip() for x in l[2:].split(';')]:
			hit = [x for x in FLEET[cur] if any(s[0] == n for s in x[3])]
			if not hit: bad(f'{cur}: el barco {n!r} no esta en la flota de 2000')
			for x in hit: x[3] = [s for s in x[3] if s[0] != n]
	elif l.startswith('>'):
		b, fl, tf = [x.strip() for x in l[1:].split('|')]; FLEET[cur].append([int(b), fl, tf, []])
	else:
		cls, names = l.split(': ', 1); d = find(cur, cls, '_hull_|_ship_', f'{cur} flota')
		if d: FLEET[cur][-1][3] += [(n.strip(), *d) for n in names.split(', ')]
PROD = collections.defaultdict(list)
for l in rows(PRODUCTION):
	t, r = l.split(': ', 1)
	for x in r.split(';'):
		if not x.strip(): continue
		n, fac, prog, am = [y.strip() for y in x.split('|')]; d = find(t, n, '.', f'{t} produccion')
		if not d: continue
		if d[0] != t: bad(f'{t} produccion: {n} es un disenio de {d[0]}')
		if not knows(t, d[2]): bad(f'{t} produccion: no tiene investigado {d[2]}')
		PROD[t].append((d, fac, prog, am))
def production(t, ship):
	s = ''
	for (c, n, k), fac, prog, am in PROD.get(t, []):
		if bool(re.search('_hull_', k)) != ship: continue
		s += fmt([('add_equipment_production', [('equipment', [('type', k), ('creator', c), ('version_name', n)]), ('requested_factories', fac), ('progress', prog), ('efficiency', '100' if ship else '57')] + ([('amount', am)] if am != '0' else []))], 1)
	return s
SHIPS = {}
for t in sorted(OWNERS):
	who = f'{t} flota'
	if t in KEEP_FLEET: continue
	if t not in FLEET:
		if t in COAST and t not in NO_FLEET: bad(f'{t} tiene costa y no esta en FLEETS ni en NO_FLEET')
		if t in NAVAL: FLEET[t] = []          # MD gives it a fleet that no longer exists: an empty file replaces it
		else: continue
	elif t in NO_FLEET and FLEET[t]: bad(f'{t} esta en FLEETS y en NO_FLEET')
	groups = collections.OrderedDict(); names = collections.Counter()
	for b, fl, tf, sh in FLEET[t]:
		if not sh: continue
		if b not in PROV: bad(f'{who}: la provincia {b} no existe'); continue
		st = STATE[PROV[b]]
		if st['own'] != t: bad(f'{who}: la base {b} es de {st["own"]}')
		if b not in st['port']: bad(f'{who}: la provincia {b} no tiene base naval')
		groups.setdefault(fl, []).append((b, tf, sh))
		for n, c, v, h in sh:
			names[n] += 1
			if h not in VAR.get((c, v), {}): bad(f'{who}: {n}: no existe {v} ({h}) de {c}')
			if UNIT.get(family(h)) not in SUBUNITS: bad(f'{who}: {h} sin tipo de unidad')
	for n, k in names.items():
		if k > 1: bad(f'{who}: el barco {n} esta {k} veces')
	SHIPS[t] = {n: (c, v, h) for _, _, _, sh in FLEET[t] for n, c, v, h in sh}
	s = MARK + f'# Navy of {t} on 17 August 2020.\nunits = {{\n'
	for fl, l in groups.items():
		s += f'\tfleet = {{\n\t\tname = "{fl}"\n\t\tnaval_base = {l[0][0]}\n'
		for b, tf, sh in l:
			s += f'\t\ttask_force = {{\n\t\t\tname = "{tf}"\n\t\t\tlocation = {b}\n'
			for n, c, v, h in sh: s += f'\t\t\tship = {{ name = "{n}" definition = {UNIT.get(family(h))} start_experience_factor = {EXP.get(t, .3)} equipment = {{ {h} = {{ amount = 1 owner = {t} creator = {c} version_name = "{v}" }} }} }}\n'
			s += '\t\t}\n'
		s += '\t}\n'
	s += '}\n'
	p = production(t, True)
	if p: s += 'instant_effect = {\n' + p + '}\n'
	OUT[f'history/units/MDR20N_{t}.txt'] = s
for t in FLEET:
	if t not in OWNERS: bad(f'{t} no existe en 2020 (FLEETS)')
for t in NO_FLEET + NO_AIR:
	if t not in HIST: bad(f'{t}: etiqueta desconocida')
for t in KEEP_FLEET:
	if f'set_naval_oob = "MDR_2020_{t}_naval"' not in rd(glob.glob(f'{MOD}/history/countries/{t} - *.txt')[0]) and __name__ == '__main__': print(f'aviso: {t} deberia conservar MDR_2020_{t}_naval y su historia no la nombra')

# ---- aviacion
LIGHT = re.compile('L-29|L-39|L-159|Hawk|Alpha Jet|MB-3|SF.260|PC-7|PC-9|Tucano|JL-8|JL-10|Yak-130|K-60|Sk-60|C-101|Kiran|T-50|FA-50|KT-1|Tutor|Impala|IAR-99|Galeb|AT-3|M-346|S.211|Pucar|Dragonfly|Bronco|Magister|Epsilon|Pampa|T-17')
def legacy(k, n):
	"""Equipment used without By Blood Alone."""
	m = re.match(r'(cv_)?(small|medium|large)_plane_(?:([a-z_]+)_)?airframe_(\d)', k); cv, size, role, l = m[1], m[2], m[3] or '', int(m[4])
	if 'suicide' in role: r = f'Air_UAV{min(l, 4)}'
	elif 'transport' in role: r = {1: 'transport_plane1', 2: 'transport_plane3'}.get(l, 'transport_plane4')
	elif 'maritime' in role: r = {1: 'naval_plane2' if size == 'large' else 'naval_plane1'}.get(l, 'naval_plane3')
	elif 'awacs' in role: r = 'awacs_equipment_1'
	elif 'scout' in role: r = 'cv_awacs_equipment_1'
	elif size == 'large': r = 'cas2' if role == 'cas' else {1: 'strategic_bomber1', 2: 'strategic_bomber3'}.get(l, 'strategic_bomber4')
	elif cv: r = {1: 'CV_MR_Fighter1', 2: 'CV_L_Strike_fighter2' if size == 'small' and 'Harrier' in n else 'CV_MR_Fighter3'}.get(l, 'CV_MR_Fighter5')
	elif LIGHT.search(n): r = f'L_Strike_fighter{min(l + 1, 3)}'
	elif size == 'small': r = {1: 'Strike_fighter1' if role == 'cas' else 'MR_Fighter1', 2: 'cas1' if role == 'cas' else 'MR_Fighter3' if role == 'strike' else 'MR_Fighter2'}.get(l, 'MR_Fighter5')
	elif role == 'fighter': r = {1: 'AS_Fighter2', 2: 'AS_Fighter3'}.get(l, 'AS_Fighter5')
	elif role == 'cas': r = 'cas2' if 'A-10' in n else f'Strike_fighter{min(l + 1, 3)}'
	else: r = {1: 'MR_Fighter2', 2: 'Strike_fighter3'}.get(l, 'MR_Fighter5')
	if r not in EQUIP: bad(f'no existe el equipo {r} ({n})')
	return r
def role(k):
	for r in ('suicide', 'transport', 'maritime', 'awacs', 'scout', 'cas'):
		if r in k: return r
	return 'bomber' if k.startswith('large') else 'fighter'
PLANE = re.compile(r'plane|ighter|bomber|^cas\d|awacs|Air_UAV|^transport\d')
# Nuclear missiles of MD's stock in 2020: deployed warheads on land and sea missiles (SIPRI and FAS yearbooks of 2020, rounded), in the same equipment types.
NUKES = {
	'USA': [('nuclear_missile_equipment_3', 400), ('nuclear_missile_equipment_4', 930)],
	'SOV': [('nuclear_missile_equipment_3', 410), ('nuclear_missile_equipment_4', 430), ('nuclear_missile_equipment_5', 730)],
	'CHI': [('nuclear_missile_equipment_2', 47), ('nuclear_missile_equipment_4', 133), ('nuclear_ballistic_missile_equipment_3', 140)],
	'ENG': [('nuclear_missile_equipment_3', 195)], 'FRA': [('nuclear_missile_equipment_4', 240)],
	'PAK': [('nuclear_ballistic_missile_equipment_2', 67), ('nuclear_ballistic_missile_equipment_3', 57)],
	'RAJ': [('nuclear_ballistic_missile_equipment_2', 53), ('nuclear_ballistic_missile_equipment_3', 37), ('nuclear_missile_equipment_4', 12)],
	'ISR': [('nuclear_missile_equipment_2', 80)],
	'NKO': [('nuclear_ballistic_missile_equipment_2', 25), ('nuclear_missile_equipment_3', 10)],
}
def nukes(t):
	for k, _ in NUKES.get(t, []):
		if k not in EQUIP: bad(f'NUKES {t}: no existe {k}')
		elif not knows(t, k): bad(f'NUKES {t}: no tiene investigado {k}')
	return ''.join(fmt([('add_equipment_to_stockpile', [('type', k), ('amount', str(n))])], 1) for k, n in NUKES.get(t, []))
def leftovers(b):
	"""Missiles and helicopters of MD's file: kept as they are."""
	out = []
	for k, v in b:
		if k in ('add_equipment_to_stockpile', 'add_equipment_production'):
			ty = g(v, 'type') or g(g(v, 'equipment') or [], 'type') or ''
			if not PLANE.search(ty) and not ty.startswith('nuclear_'): out.append((k, v))
		elif k in ('if', 'else', 'else_if'):
			x = leftovers([y for y in v if y[0] != 'limit'])
			if x: out.append((k, [y for y in v if y[0] == 'limit'] + x))
		else: out.append((k, v))
	return out
def items(t, s):
	out = []
	for x in re.split(r',\s*', s.strip()):
		if not x: continue
		m = re.fullmatch(r'(\d+) (.+)', x.strip())
		if not m: bad(f'{t} aviacion: no entiendo {x!r}'); continue
		d = find(t, m[2], 'plane', f'{t} aviacion')
		if d: out.append((int(m[1]), d))
	return out
def carriers(t, ship):
	c, v, h = SHIPS[t][ship]; b = VAR[c, v][h]; n = 0.0
	for _, m in g(b, 'modules', []):
		if m in MODULE: n += sum(float(y) for k, y in walk(MODULE[m]) if k == 'carrier_size')
	return int(n * DECK)
PLANES = {}; REPORT = []
AIR = {}
for l in rows(AIR_FORCES):
	t, r = l.split(':', 1)
	if t in AIR: bad(f'{t}: aviacion repetida')
	AIR[t] = r.strip()
for t in AIR:
	if t not in OWNERS: bad(f'{t} no existe en 2020 (AIR_FORCES)')
	if t in NO_AIR: bad(f'{t} esta en AIR_FORCES y en NO_AIR')
for t in sorted(OWNERS):
	old = {k: next(iter(md(f'history/units/{t}_2000_{k}.txt')), None) for k in ('bba', 'nonbba')}
	if t not in AIR:
		if t not in NO_AIR: bad(f'{t} no esta en AIR_FORCES ni en NO_AIR')
		if not any(old.values()): continue
	body = AIR.get(t, ''); body, _, res = body.partition('R:'); emb = re.findall(r'\{([^}]*)\}([^{]*)', body); body = body.split('{')[0]
	land, stock, decks = items(t, body), items(t, res), [(n.strip(), items(t, x)) for n, x in emb]
	src = parse(rd(old['bba'])) if old['bba'] else []
	# Names of real squadrons and favourite bases, from MD's own file.
	pool = collections.defaultdict(list); fav = collections.Counter(); xp = []
	for b in ga(src, 'air_wings'):
		for s, ws in b:
			last = None
			for k, v in ws if isinstance(ws, list) else []:
				if isinstance(v, list) and g(v, 'amount'):
					last = role(k)
					if s.isdigit() and STATE.get(int(s), {}).get('own') == t: fav[int(s)] += int(float(g(v, 'amount')))
				elif k == 'name' and last and v and v not in pool[last]: pool[last].append(v)
				elif k == 'start_experience_factor': xp.append(float(v))
	xp = round(max(.2, sum(xp) / len(xp)) if xp else .3, 2)
	free = {i: x['air'] * AIRBASE for i, x in STATE.items() if x['own'] == t and x['air']}
	order = sorted(free, key=lambda i: (-(i in fav), -free[i], i)); wings = collections.defaultdict(list); spare = collections.Counter()
	total = sum(n for n, _ in land)
	if total <= sum(free[i] for i in fav if i in free): order = [i for i in order if i in fav]
	size = 48 if total > 1500 else 24
	chunks = []
	for n, d in land:
		while n: k = min(n, size); chunks.append((k, d)); n -= k
	for k, d in chunks:
		while k:
			fit = [i for i in order if free[i] >= k]
			i = max(fit, key=lambda i: (free[i], -order.index(i))) if fit else max(order, key=lambda i: free[i], default=None)
			if i is None or free[i] <= 0: spare[d] += k; break
			n = min(k, free[i]); wings[i].append((n, d)); free[i] -= n; k -= n
	if sum(spare.values()): REPORT.append(f'{t}: {sum(spare.values())} aviones a reserva por falta de bases')
	count = collections.Counter(); al = ''
	def wing(n, d):
		c, v, k = d; r = role(k)
		if pool[r]: name = pool[r].pop(0)
		else: count[r] += 1; name = f'{count[r]}. {v.split(" Class")[0]} Squadron'
		return f'\t\t{k} = {{ owner = "{t}" creator = "{c}" amount = {n} version_name = "{v}" }}\n\t\t\tname = "{name}"\n\t\t\tstart_experience_factor = {xp}\n'
	for i in sorted(wings):
		if sum(n for n, _ in wings[i]) > STATE[i]['air'] * AIRBASE: bad(f'{t}: el estado {i} pasa la capacidad de su base')
		al += f'\t{i} = {{\n' + ''.join(wing(n, d) for n, d in wings[i]) + '\t}\n'
	for ship, l in decks:
		if ship not in SHIPS.get(t, {}): bad(f'{t}: el portaaviones {ship} no esta en su flota'); continue
		cap = carriers(t, ship); used = sum(n for n, _ in l)
		if used > cap: bad(f'{t}: {ship} lleva {used} aviones y su cubierta admite {cap}')
		for n, (c, v, k) in l:
			if not k.startswith('cv_'): bad(f'{t}: {v} no es embarcable ({ship})')
		al += f'\t"{ship}" = {{\n' + ''.join(wing(n, d) for n, d in l) + '\t}\n'
	for n, d in stock: spare[d] += n
	st = ''.join(fmt([('add_equipment_to_stockpile', [('type', k), ('amount', str(n)), ('variant_name', v), ('producer', c)])], 1) for (c, v, k), n in spare.items())
	keep = lambda p: fmt([y for b in ga(p, 'instant_effect') for y in leftovers(b)], 1)
	OUT[f'history/units/MDR20V_{t}_bba.txt'] = MARK + f'# Air force of {t} on 17 August 2020.\ninstant_effect = {{\n' + st + production(t, False) + nukes(t) + keep(src) + '}\nair_wings = {\n' + al + '}\n'
	flat = collections.Counter()
	for n, (c, v, k) in land + stock + [y for _, l in decks for y in l]: flat[legacy(k, v), c] += n
	st = ''.join(fmt([('add_equipment_to_stockpile', [('type', k), ('amount', str(n)), ('producer', c)])], 1) for (k, c), n in sorted(flat.items()))
	pr = ''
	for (c, v, k), fac, _, _ in PROD.get(t, []):
		if 'plane' in k and knows(t, legacy(k, v)): pr += fmt([('add_equipment_production', [('equipment', [('type', legacy(k, v)), ('creator', c)]), ('requested_factories', fac), ('progress', '0'), ('efficiency', '57')])], 1)
	OUT[f'history/units/MDR20V_{t}_nonbba.txt'] = MARK + f'# Air force of {t} on 17 August 2020, without By Blood Alone.\ninstant_effect = {{\n' + st + pr + nukes(t) + keep(parse(rd(old['nonbba'])) if old['nonbba'] else []) + '}\n'
	PLANES[t] = total + sum(n for _, l in decks for n, _ in l) - sum(spare.values()) + sum(n for n, _ in stock)

# ---- almirantes
CHARS = {}
for f in both('common/characters/*.txt'):
	for k, v in parse(rd(f)):
		if k == 'characters':
			for c, b in v:
				if isinstance(b, list): CHARS[c] = b
NEWADM = 0; ADM = {}
for l in rows(ADMIRALS):
	t, area, out, add, new = [x.strip() for x in l.split('|')]; L = []
	have = set(re.findall(r'recruit_character\s*=\s*([\w-]+)', HIST[t]))
	for c in out.split():
		c = f'{t}_{c}'
		if c not in CHARS: bad(f'almirantes: el personaje {c} no existe')
		elif c not in have: bad(f'almirantes: {c} no esta reclutado en 2000')
		if any(g(CHARS.get(c, []), r) for r in ('country_leader',)): bad(f'almirantes: {c} tambien es lider del pais')
		L.append(f'retire_character = {c}')
	for c in add.split():
		c = f'{t}_{c}'
		if c not in CHARS or g(CHARS[c], 'navy_leader') is None: bad(f'almirantes: {c} no existe o no es almirante')
		if c in have: bad(f'almirantes: {c} ya esta reclutado')
		L.append(f'recruit_character = {c}')
	pics = sorted((os.path.basename(f) for f in glob.glob(f'{MD}/gfx/leaders/generic_admirals/{area}/*.dds')), key=lambda f: (len(f), f))
	if new and not pics: bad(f'almirantes: sin retratos en {area}')
	for i, x in enumerate(x.strip() for x in new.split(',') if x.strip()):
		n, sk = x.rsplit(':', 1); s = int(sk); NEWADM += 1
		if pics: L.append(f'create_navy_leader = {{ name = "{n}" portrait_path = "gfx/leaders/generic_admirals/{area}/{pics[(i + NEWADM) % len(pics)]}" traits = {{ }} skill = {s} attack_skill = {s - i % 2} defense_skill = {s} maneuvering_skill = {s - 1} coordination_skill = {s} }}')
	ADM[t] = L

# ---- lineas de cada historia
for t in sorted(OWNERS):
	for dlc in ('Man the Guns', 'By Blood Alone'):
		l = [b for d, b in DESIGN.get(t, []) if d == dlc]
		if l: hist(t, f'if = {{ limit = {{ has_dlc = "{dlc}" }}', *[x for b in l for x in fmt([('create_equipment_variant', b)], 1).rstrip('\n').split('\n')], '}')
	if f'history/units/MDR20N_{t}.txt' in OUT: hist(t, f'set_naval_oob = "MDR20N_{t}"')
	if f'history/units/MDR20V_{t}_bba.txt' in OUT: hist(t, 'if = {', '\tlimit = { has_dlc = "By Blood Alone" }', f'\tset_air_oob = "MDR20V_{t}_bba"', f'\telse = {{ set_air_oob = "MDR20V_{t}_nonbba" }}', '}')
	hist(t, *ADM.get(t, []))
HISTORY = {t: l for t, l in HISTORY.items() if l}

# ---- diagnostico
e = MARK + '''# Diagnosis of the navies and air forces of the 17 August 2020 start: MDR 2020 MAR OK / FALLA per country, then one FIN line with the total.
# Call it once an hour or more after the start (rule "Modo diagnostico"), never in the 2000 start:  mdr_2020_navair_check = yes
mdr_2020_navair_check = {
	set_variable = { global.mdr_2020_mar_bad = 0 }
'''
for t in sorted(set(SHIPS) | set(PLANES)):
	n, a = len(SHIPS.get(t, {})), PLANES.get(t, 0); tests = []
	if n: tests.append(('flota', f'has_navy_size = {{ size > {max(0, int(n * .9) - 1)} }}', ''))
	elif t in SHIPS: tests.append(('barcos de 2000 que no deberia tener', 'NOT = { has_navy_size = { size > 0 } }', ''))
	# A country at war loses planes in combat (Libya was down a quarter by day 30): it only has to keep 40%.
	if a: tests += [('alas aereas', f'has_deployed_air_force_size = {{ size > {max(0, int(a * share) - 1)} }}', f'has_dlc = "By Blood Alone" has_war = {war} NOT = {{ has_global_flag = mdr_2020_building }} ') for war, share in (('no', .9), ('yes', .4))]
	if not tests: continue
	e += f'	if = {{ limit = {{ country_exists = {t} }}\n		{t} = {{\n			set_temp_variable = {{ mdr_mar = 0 }}\n'
	for what, trig, dlc in tests: e += f'			if = {{ limit = {{ {dlc}NOT = {{ {trig} }} }} add_to_temp_variable = {{ mdr_mar = 1 }} log = "[GetDateText]: MDR 2020 MAR FALLA: {t} {what}" }}\n'
	e += f'			if = {{ limit = {{ check_variable = {{ mdr_mar = 0 }} }} log = "[GetDateText]: MDR 2020 MAR OK: {t}" }}\n			add_to_variable = {{ global.mdr_2020_mar_bad = mdr_mar }}\n		}}\n	}}\n'
e += '	log = "[GetDateText]: MDR 2020 MAR FIN: [?global.mdr_2020_mar_bad] fallas"\n}\n'
OUT['common/scripted_effects/mdr_2020_navair.txt'] = e.replace('NOT = { NOT = { has_navy_size = { size > 0 } } }', 'has_navy_size = { size > 0 }')
for r, s in OUT.items():
	x = collections.Counter(TOK.findall(s))
	if x['{'] != x['}']: bad(f'{r}: llaves desparejas')
if errs: sys.exit(f'ERROR: no se escribio nada ({len(errs)})\n  ' + '\n  '.join(dict.fromkeys(errs)))

def notes():
	n = [f"""# Marina y aviación del inicio de 2020: notas

Generado por `herramientas/mar_aire_2020.py` (no editar a mano; las tablas están al principio de ese archivo). **Sin probar en el juego.**
{sum(map(len, SHIPS.values()))} barcos de {sum(bool(x) for x in SHIPS.values())} países, {sum(PLANES.values())} aviones en alas de {sum(bool(x) for x in PLANES.values())} países, {sum(map(len, DESIGN.values()))} diseños nuevos, {NEWADM} almirantes nuevos.

## 1. Cómo conectarlo

1. En `make_scenario_2020.py`, borrar la fila `AIR` entera (LBA, SYR, YEM y UKR: las reemplazan `MDR20V_*`). **Dejar `NAVY` (UKR)**: su flota en Odesa no se toca y este generador no la escribe.
2. En el mismo archivo, antes de escribir las historias y después de las líneas de política:
   ```python
   from mar_aire_2020 import HISTORY as NAVAIR
   for t, l in NAVAIR.items(): c(t, *l)
   ```
   Importarlo no escribe archivos. Lee las historias de MD, `historia_2020_tech.json` y los dueños de los estados de `history/states`: esos dos tienen que estar al día. Las líneas van después de las investigaciones del bloque `2020.8.17`, porque los diseños las necesitan, y reemplazan el `set_naval_oob` y `set_air_oob` del 2000.
3. Orden: `make_scenario_2020.py` (mapa), `make_2020_tech.py`, `python herramientas/mar_aire_2020.py`, y otra vez `make_scenario_2020.py` si cambiaron los diseños o los almirantes.
4. Llamar `mdr_2020_navair_check = yes` con la regla de diagnóstico y `mdr_start_2020`, a la hora y a los 30 días. Hasta entonces `revisar_mod.pl` avisa "Efectos que nadie usa: mdr_2020_navair_check".
5. El ejército (`MDR20A_*`) no lleva barcos ni aviones. Donde siga el `*_2000_nsb` de MD queda su producción de barcos y aviones de 2000 sumada a esta.

## 2. Diagnóstico

`MDR 2020 MAR OK: <PAIS>`, `MDR 2020 MAR FALLA: <PAIS> flota | alas aereas | barcos de 2000 que no deberia tener`, y `MDR 2020 MAR FIN: N fallas`. Pide el 90 % de los barcos y aviones de la tabla. Para `revisar_logs.pl`, después del bloque de 2020:

```perl
if (my @y = grep {{ /MDR 2020 MAR (OK|FALLA|FIN)/ }} @tail) {{
	my @bad = grep {{ /MDR 2020 MAR FALLA/ }} @y; my $ok = grep {{ /MDR 2020 MAR OK/ }} @y; my $runs = grep {{ /MDR 2020 MAR FIN/ }} @y;
	s/^\\[[^\\]]*\\]\\[[^\\]]*\\]:\\s*// for @bad;
	push @out, "== Inicio de 2020, marina y aviacion: $runs controles, $ok paises bien, ".scalar(@bad)." fallas", (map {{ "  $_" }} @bad), '';
}}
```

## 3. Qué probar en el juego

- Con y sin By Blood Alone: que cargue sin cerrarse y que `error.log` no nombre `MDR20N_` ni `MDR20V_`.
- EE. UU., China, Rusia, Reino Unido, Francia, India: flotas en su puerto, nombres y clases; alas en sus portaaviones.
- Ucrania: flota en Odesa. Serbia: sin flota. Montenegro: dos corbetas.
- Diseñador: Type 055, J-20, Izumo y Bayraktar TB2 con sus piezas y sin X roja.
- Almirantes: los retirados no aparecen y los nuevos tienen retrato.
- Un inicio de 2000: todo igual.

## 4. Datos aproximados

- Escrito de memoria, sin consultar fuentes: flotas de mediados de 2020 y cantidades de aviones del orden de World Air Forces 2020 (±10 a 20 %). Los números y nombres de submarinos y corbetas chinas, de drones y de fuerzas en guerra (Libia, Siria, Yemen, Corea del Norte) son los más flojos.
- Barcos dados de baja días después (Zhanjiang y Zhuhai, Lübeck) siguen; el Bonhomme Richard, incendiado en julio, no está. Los submarinos argentinos se reducen al Salta.
- Solo barcos de la escala de MD, desde unas 400 toneladas. Sin flota a propósito: `NO_FLEET`. Sin aviones: `NO_AIR`.
- Bases extranjeras: MD ponía barcos en puertos ajenos (Rota, Yokosuka, Baréin británico, Singapur). Ahora todos están en puertos propios: la Séptima Flota en Okinawa y el grupo de Rota en Norfolk.
- Modelos que MD no tiene usan el más parecido: T-6 es PC-9, MA60 es Y-12, Su-30MKM es Su-30MKI, KAAN y otros prototipos no están. Los países que compraron un barco usan el diseño del que lo fabricó.
- Aviones repartidos primero en las bases que ya usaba MD y después en las más grandes, con tope de 24 por nivel. Lo que no entra va a reserva:
"""]
	n += [f'  - {x}' for x in REPORT]
	n.append("""- Sin By Blood Alone no hay alas (igual que en MD): todo queda en reserva con el equipo viejo equivalente, traducido por tipo (`legacy`).
- Misiles y helicópteros de los archivos aéreos de MD se conservan como en 2000.
- Almirantes nuevos con retrato genérico de su región; habilidades a criterio. Solo armadas principales: las demás conservan los de MD.
- Producción: astilleros y cantidades a criterio, con los barcos que estaban en grada en 2020.

## 5. Diseños nuevos

Copiados de diseños o plantillas de MD del mismo casco. Si el país no tiene investigada una pieza, baja a la anterior de su familia:
""")
	for t, l in sorted(DESIGN.items()): n.append(f'- **{t}**: ' + ', '.join(g(b, 'name') for _, b in l))
	n += ['', 'Piezas cambiadas:', ''] + [f'- {x}' for x in dict.fromkeys(CHANGED)]
	return '\n'.join(n) + '\n'

def main():
	for f in glob.glob(MOD + '/history/units/MDR20[NV]_*.txt'):
		if 'history/units/' + os.path.basename(f) not in OUT: os.remove(f)
	for r, s in OUT.items():
		with open(os.path.join(MOD, r), 'w', encoding='utf-8', newline='\n') as f: f.write(s)
	with open(MOD + '/herramientas/notas_2020_mar_aire.md', 'w', encoding='utf-8', newline='\n') as f: f.write(notes())
	print(f'{sum(map(len, SHIPS.values()))} barcos de {sum(bool(x) for x in SHIPS.values())} paises, {sum(PLANES.values())} aviones en alas de {sum(bool(x) for x in PLANES.values())} paises')
	print(f'{sum(map(len, DESIGN.values()))} disenios nuevos, {NEWADM} almirantes nuevos, {sum("retire" in x for l in ADM.values() for x in l)} retirados; {len(HISTORY)} paises en HISTORY')
	for x in REPORT: print(' ', x)
	if '-v' in sys.argv: print('\n'.join(CHANGED))
if __name__ == '__main__':
	sys.stdout.reconfigure(encoding='utf-8'); main()

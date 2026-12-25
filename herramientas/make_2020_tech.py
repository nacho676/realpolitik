# Niveles de Estado del inicio del 17 de agosto de 2020: investigaciones, doctrinas, agencias de inteligencia, leyes y espacio.
# Escribe:
#   history/countries (bloque 2020.8.17)              tecnologias, doctrinas, disenios y agencias: desde un script el juego las avisa
#   common/scripted_effects/mdr_2020_tech.txt         tecnologias con efecto propio, espacio y diagnostico
#   common/scripted_effects/mdr_2020_intel.txt        corrupcion, gasto militar, reclutamiento, salud, educacion, alfabetizacion
#   common/on_actions/mdr_2020_tech_on_actions.txt    cuando corre todo
#   herramientas/notas_2020_tech.md                   textos para CLAUDE.md y COMPATIBILIDAD.md, proyectos especiales pendientes, tabla
# Solo escribe lo que falta respecto de la historia de cada pais (la nuestra si existe, si no la de MD). Se detiene si algo no existe, si
# falta un requisito o si hay dos tecnologias excluyentes. Correr desde la carpeta del mod, despues de make_scenario_2020.py:
#   python herramientas/make_2020_tech.py
# Correrlo tambien al cambiar una historia (proyectos nuevos, leyes) y despues de cada actualizacion de MD.
import collections, glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proyectos_2020 import PROJECTS_2020, PROJECT_EFFECTS
from fuera_2020 import alive, REMOVE

MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(os.path.dirname(MOD), 'Millennium-Dawn-2.0.3')

# ================================================================ TABLAS
# Area de cada tecnologia: archivo -> [(patron, area)]. Lo que no aparece aqui no se toca.
MIL_AREAS = ['land', 'armor', 'arty', 'aa', 'air', 'airbig', 'helo', 'sea', 'sub']
HEAVY = MIL_AREAS[1:]
CIV_AREAS = ['ind', 'energy', 'agri', 'it']
OTHER_AREAS = ['nano', 'battery', 'sam', 'drone', 'net', 'gen', 'ai', 'green', 'chips', 'comp', 'nucp', 'sat', 'gnss', 'olv', 'kill', 'big', 'lhd', 'cv',
	'ssbn', 'cruise', 'bal', 'icbm', 'nirbm', 'uranium', 'rare']
AREA_IGNORED = {'custom_tech.txt', 'land_doctrine.txt', 'special_project_hidden_techs.txt'}
AREA_RULES = {
	'infantry.txt': [('land_drone', 'drone'), ('exoskeleton|HEZBOLLAH', None), ('', 'land')],
	'anti_tank.txt': [('', 'land')], 'mdr_ammo_techs.txt': [('', 'land')],
	'NSB_armor.txt': [('', 'armor')], 'armor.txt': [('', 'armor')],
	'NSB_artillery.txt': [('', 'arty')], 'artillery.txt': [('', 'arty')],
	'NSB_anti_air.txt': [('', 'aa')], 'anti_air.txt': [('', 'aa')],
	'missile_defense.txt': [('', 'sam')],
	'BBA_aircraft.txt': [('gen_\\d_large|awacs', 'airbig'), ('drone_|suicide_drone', 'drone'), ('', 'air')],
	'fixed_wing.txt': [('Air_', 'drone'), ('', 'air')],
	'bombers.txt': [('cas', 'air'), ('', 'airbig')],
	'helicopter_techs.txt': [('nsb_drone', 'drone'), ('', 'helo')],
	'naval.txt': [('corvette|stealth_corvette|frigate|stealth_frigate|tech_landing', 'sea'), ('destroyer|stealth_destroyer|cruiser', 'big'),
		('aircraft_|helicopter_operator', 'lhd'), ('carrier', 'cv'), ('tech_submarine|attack_sub', 'sub'), ('missile_sub', 'ssbn'), ('', None)],
	'naval_modules.txt': [('', 'sea')],
	'ballistic_missiles.txt': [('ICBM', 'icbm'), ('NIRBM', 'nirbm'), ('', 'bal')],
	'cruise_missiles.txt': [('', 'cruise')],
	'non_got_missiles.txt': [('air_defense|SAM', 'sam'), ('', 'cruise')],
	'engineering.txt': [('artificial|robotics', 'ai'), ('microchip|production_line|improved_building', 'chips'),
		('radar|internet|gprs|edge|umts|hsupa|lte|wimax', 'net'), ('', 'it')],
	'industry.txt': [('nanofibers|printing', 'nano'), ('utility_scale', 'battery'), ('construction|excavation|land_fort|stronghold|railway', 'ind'), ('genetics|crispr', 'gen'),
		('agriculture', 'agri'), ('nuclear_technology|reactor', 'nucp'), ('composite', 'comp'), ('', 'energy')],
	'space.txt': [('GNSS', 'gnss'), ('COMSAT|SPYSAT', 'sat'), ('OLV|part_reusable', 'olv'), ('KILLSAT', 'kill'), ('', None)],
	'mdr_fertilizers.txt': [('', 'agri')], 'mdr_green_techs.txt': [('', 'green')], 'mdr_rare_techs.txt': [('', 'rare')],
	'mdr_uranium_techs.txt': [('', 'uranium')], 'mdr_space.txt': [('', None)],
}
# Sin este proyecto especial el pais no fabrica nada del area: queda como en 2000.
AREA_PROJECT = {'armor': 'sp_armoured_vehicle_project', 'air': 'sp_aircraft_project', 'airbig': 'sp_aircraft_project', 'helo': 'sp_helicopter_project'}
AREA_PROJECT.update({a: 'sp_naval_vessel_project' for a in ('sea', 'big', 'lhd', 'cv', 'sub', 'ssbn')})
AREA_PROJECT.update({a: 'sp_missile_project' for a in ('sam', 'cruise', 'bal', 'icbm', 'nirbm')})
# Proyectos que MD pide en la version con DLC y olvida en la version sin DLC.
EXTRA_GATE = [('(AS|MR)_Fighter5|Strike_fighter5|strategic_bomber4|CV_MR_Fighter5', 'sp_stealth_technology'), ('HSCM_non_got', 'sp_hypersonic_missile')]
# Nunca se dan: excluidas entre si (se elige LTE, el estandar que gano), motores electricos de tanque, acorazados y ramas de un solo pais.
EXCLUDED = {'wimax', 'electric_engine_tech_1', 'electric_engine_tech_2', 'battleship_hull_1', 'battleship_hull_2', 'battleship_hull_3',
	'patrol_boat_hull_1_tech', 'patrol_boat_hull_2_tech', 'solar_engines_1', 'nuclear_engines'}

# Efectos de on_research_complete que hay que correr a mano.
SAFE_COMPLETE = {'add_missile_building_level', 'mdr_fertilizer_wheat', 'mdr_rare_tech_bonus', 'mdr_rare_recycle_steel', 'mdr_rare_recycle_aluminium',
	'mdr_uranium_tech_bonus', 'md_tech_microchip_production_2_effect', 'md_tech_microchip_production_3_effect', 'md_tech_microchip_production_4_effect',
	'md_tech_composite_production_2_effect', 'md_tech_composite_production_3_effect', 'md_tech_composite_production_4_effect'}
COMPLETE = {'mdr_uranium_tech_1': 'mdr_uranium_grant_country = yes', 'mdr_rare_main_1': 'capital_scope = { mdr_rare_grant_tech = yes }'}
GIVES_ITSELF = {'mdr_uranium_tech_1', 'mdr_rare_main_1'}

# Criterio (23 de diciembre de 2026): lo que el pais SABE fabricar en 2020, no lo que tiene desplegado (EE. UU. sin misiles de alcance medio en servicio igual los domina).
# Nivel de cada pais: etiqueta, anio militar, anio civil y excepciones por area (anio de la tecnologia mas nueva).
# Militar: land armor arty aa air airbig helo sea sub. Civil: ind energy agri it. sam, drone, net, gen, ai, green, chips, comp y nucp salen de esos dos.
# big (destructores y cruceros), lhd, cv, ssbn, cruise, bal, icbm, nirbm, gnss, olv, kill, uranium y rare solo suben si se escriben.
LEVELS = '''
# Potencias
USA 2020 2020 sam=2015 chips=2015 comp=2015 nucp=2015 gen=2020 green=2015 sat=2015 gnss=2015 olv=2020 kill=2005 big=2020 lhd=2020 cv=2005 ssbn=2010 cruise=2015 icbm=2015 uranium=2005 rare=2010 bal=2015 nirbm=2015
CHI 2015 2015 airbig=2005 drone=2015 helo=2015 sub=2010 sam=2015 it=2020 ai=2020 ind=2020 net=2020 chips=2015 comp=2015 nucp=2015 gen=2020 green=2015 sat=2015 gnss=2015 olv=2015 kill=2005 big=2015 lhd=2005 cv=2005 ssbn=2010 cruise=2015 bal=2015 icbm=2015 nirbm=2015 uranium=2005 rare=2015 air=2020
SOV 2015 2010 airbig=2005 helo=2015 sea=2015 sub=2010 drone=2015 sam=2015 net=2015 nucp=2015 sat=2015 gnss=2015 olv=2015 kill=2005 big=1990 ssbn=2010 cruise=2015 bal=2015 icbm=2015 nirbm=2015 uranium=2005 rare=1995 air=2020
# Europa occidental, Japon, Corea, Israel, Canada, Australia
ENG 2015 2015 sub=2010 sea=2015 net=2020 gen=2015 ai=2015 comp=2015 sat=2015 big=2005 lhd=2005 cv=2005 cruise=2015 icbm=2015 air=2020 sam=2015 drone=2015 ssbn=2010
FRA 2015 2015 sub=2010 sea=2015 net=2015 gen=2010 nucp=2015 comp=2015 sat=2015 gnss=2015 olv=2015 big=2005 lhd=2005 cv=1985 ssbn=2010 cruise=2015 icbm=2015 air=2020 sam=2015 drone=2015 bal=2005 nirbm=2005 ai=2015
GER 2015 2015 sub=2010 sea=2015 net=2020 gen=2015 ai=2015 comp=2015 sat=2015 gnss=2015 green=2015 cruise=2015 air=2020 sam=2015 drone=2015
ITA 2015 2010 sub=2010 sea=2015 net=2020 comp=2015 sat=2015 gnss=2015 olv=2015 big=2005 lhd=2005 cv=1985 cruise=2015 air=2020 sam=2015 drone=2015
SPR 2010 2010 net=2020 comp=2015 sat=2015 gnss=2005 big=2005 lhd=2005 cruise=2005 drone=2010
JAP 2015 2015 air=2020 drone=2005 sub=2010 sea=2015 ind=2020 energy=2020 net=2020 gen=2015 ai=2020 nucp=2015 comp=2015 sat=2015 gnss=2005 olv=2015 big=2005 lhd=2005 green=2015 sam=2015 cruise=2005 chips=2015
KOR 2015 2015 air=2010 sub=2010 net=2020 ai=2015 chips=2015 gen=2015 nucp=2015 comp=2015 sam=2015 sat=2015 big=2005 lhd=2005 cruise=2015 bal=2015 drone=2015
ISR 2015 2015 sea=2015 sub=1995 drone=2015 sam=2015 net=2015 chips=2015 gen=2015 ai=2015 sat=2015 cruise=2015 bal=2015 icbm=2015 agri=2020 air=2020 olv=1995
CAN 2010 2015 net=2020 gen=2010 nucp=2005 comp=2015 sat=2015 uranium=2005 ai=2015
AST 2010 2015 net=2020 gen=2010 sat=2005 big=2005 lhd=2005 uranium=2005 rare=2010
NZL 2005 2015 net=2020 agri=2020 olv=1975
HOL 2010 2015 net=2020 chips=2015 gen=2010 ai=2010 agri=2020 sat=2005 lhd=2005 nucp=2005
BEL 2010 2015 net=2020 gen=2015 comp=2015
SWE 2015 2015 sub=2010 sea=2015 net=2020 gen=2010 ai=2010 green=2015 sat=2005 cruise=2015 air=2020 sam=2005 drone=2010
NRY 2010 2015 net=2020 sea=2015 green=2015 cruise=2015 sat=2005 sam=2015
DEN 2010 2015 net=2020 gen=2015 green=2015 sea=2010 sat=2005
FIN 2010 2015 net=2020 ai=2010 green=2015
SWI 2010 2015 net=2020 gen=2015 ai=2015 sat=2005
AUS 2010 2015 net=2020
IRE 2005 2015 net=2020 chips=2015 gen=2010
LUX 2005 2015 net=2020
ICE 2000 2015 net=2020
POR 2005 2010
GRE 2005 2010 sub=2010 sam=1995
MLT 2000 2010
CYP 2000 2010
ADO 1985 2010
MNC 1985 2010 net=2020
LIC 1985 2015
SMA 1985 2010
HLS 1985 2005
FAO 1985 2010
GRN 1985 2010
# Europa central y del este
POL 2010 2010 net=2020 sam=2005 cruise=2005 drone=2015
CZE 2010 2010 net=2015
SLO 2005 2010
HUN 2005 2010 net=2020
SLV 2005 2010 net=2020
EST 2005 2015 land=2010
LAT 2005 2010 net=2020
LIT 2005 2010
ROM 2005 2010 net=2020 uranium=1985
BUL 2005 2005
CRO 2005 2010
SER 2005 2005 drone=2005 arty=2010
BOS 2000 2005
MNT 2000 2005
FYR 2000 2005
ALB 2000 2005
KOS 2000 2005
UKR 2005 2005 armor=2015 land=2010 cruise=2015 bal=2005 sam=2005 uranium=2005 comp=2005 drone=2010 olv=1995
BLR 2005 2005 arty=2010 it=2010 bal=1975
MLV 1995 2005
GEO 2000 2005 land=2005
ARM 2000 2005 bal=1945
AZE 2005 2005 drone=2010
# Asia
RAJ 2010 2010 air=2010 airbig=2005 helo=2015 sub=1995 sam=2015 drone=2010 net=2015 nucp=2005 comp=2005 sat=2015 gnss=2005 olv=2015 kill=1985 big=2005 cv=1985 ssbn=1980 cruise=2015 bal=2015 icbm=2015 nirbm=2015 uranium=2005 rare=1985 sea=2015
PAK 2005 2005 drone=2010 sub=1995 sam=2005 nucp=2005 cruise=2015 bal=2015 nirbm=2015 uranium=1985
TUR 2010 2010 air=2005 airbig=2005 helo=2015 sub=1995 drone=2015 sam=2005 comp=2005 sat=2005 cruise=2015 lhd=1985 sea=2015 bal=1985 nucp=1985
PER 2005 2005 land=2005 armor=1995 air=1990 airbig=1980 helo=1995 sub=1995 drone=2015 sam=2015 nucp=2000 sat=2005 cruise=2015 bal=2015 uranium=1985
TAI 2010 2015 air=2005 net=2020 chips=2015 gen=2010 ai=2015 sam=2015 sat=2015 cruise=2015 bal=2015 comp=2005 sub=1995 sea=2015
SIN 2010 2015 net=2015 gen=2015 ai=2015 chips=2005 sat=2005 drone=2010
NKO 1995 1995 arty=2005 air=1980 airbig=1980 sub=1980 sam=2005 it=2005 net=2000 ai=1990 nucp=1990 sat=1985 ssbn=1995 cruise=2005 bal=2015 icbm=2005 nirbm=2005 uranium=1985 drone=1995
VIE 2005 2005 net=2015 sub=1995 sam=2005 rare=1985 sat=1995 cruise=2005
IND 2005 2005 net=2015 sub=1995 lhd=1995
SIA 2005 2005 net=2020 lhd=1995 gen=2005
MAY 2005 2010 rare=1995
PHI 2000 2005 net=2020 lhd=1985
BRM 1995 1995 net=2015 rare=1985 sea=2005
BAN 2000 2000 net=2015
SRI 2000 2005
NEP 1995 2000
BHU 1985 2000
MLD 1985 2005
CBD 1995 2000 net=2015
LAO 1995 2000
MON 2000 2005
KAZ 2005 2005 uranium=2005
UZB 2000 2000 uranium=1985
TRK 2000 2000
KYR 1995 2000
TAJ 1995 1995
BRU 2000 2010
TIM 1985 1995
HKG 1985 2015 net=2020 gen=2010
MAC 1985 2015
AFG 1995 1995 land=2000
TAL 1985 1990
KAC 1985 1990
KAR 1985 1990
SHN 1985 1990
WAA 1995 1995
# Medio Oriente
SAU 2005 2010 net=2020 land=2010 drone=1995
UAE 2010 2015 net=2020 nucp=2005 land=2015 drone=2005
QAT 2005 2015 net=2020 land=2010
KUW 2005 2010 net=2020
BHR 2005 2010 net=2020
OMA 2005 2010
JOR 2005 2005 land=2010 net=2015
EGY 2005 2005 sam=2005 sub=1995 lhd=1995 nucp=1985
IRQ 2000 2000 land=2005
KUR 1995 2000 land=2000
SYR 2000 1995 bal=1985
LEB 2000 2005
HEZ 2000 1995 land=2005 drone=1995 cruise=1995
PAL 1985 2000
HAM 1995 1995 drone=1990
YEM 1995 1995
HOU 1995 1990 drone=2010 cruise=1995 bal=1995 sam=1985 net=2000
ROJ 1985 1990
FSA 1985 1990
NUS 1985 1990
# Caucaso y Mar Negro sin reconocer
NCY 1995 2005
ABK 1995 2000
SOO 1995 2000
NKR 2000 2000
PMR 1995 2000
DPR 2000 2000 land=2005
LPR 2000 2000 land=2005
# America
BRA 2010 2010 air=2005 airbig=2015 sub=2010 lhd=1995 nucp=2005 sam=2005 cruise=2015 sat=2005 agri=2015 gen=2010 uranium=2005 rare=1985
ARG 2000 2010 nucp=2005 agri=2015 gen=2010 sat=2005
CHL 2005 2010 sub=1995
COL 2005 2005 net=2015 sub=1995
PRU 2005 2005 net=2015 sub=1980 lhd=1985
ECU 2000 2005
BOL 2000 2005
PAR 1995 2005
URG 2000 2010 agri=2010
VEN 2000 2000 land=2005
MEX 2005 2010 net=2015
CUB 1995 2000 gen=2005
GUA 1995 2005
HON 1995 2000
ELS 1995 2005
NIC 1995 2000
COS 1985 2010
PAN 1985 2010
DOM 1995 2005
HAI 1985 1995
JAM 1995 2005
TRI 1995 2010
BAH 1985 2010
BAR 1985 2010
BLZ 1985 2005
GUY 1985 2005
SUR 1985 2005
ANT 1985 2005
DMI 1985 2005
GRA 1985 2005
STK 1985 2005
STL 1985 2005
STV 1985 2005
# Africa
SAF 2005 2010 net=2020 drone=2005 cruise=2005 sam=2005 nucp=2000 uranium=2005 gen=2010
ALG 2005 2005 sub=1995 lhd=1995
MOR 2005 2005 net=2015
TUN 2000 2005
LBA 1995 1995 land=2000
HOR 1995 1995
NIG 2000 2000 net=2015
ETH 2000 2000
KEN 2000 2005 net=2015
GAH 1995 2005
SEN 1995 2000
CDI 1995 2000
AGL 2000 2000
BOT 2000 2005
NAM 1995 2005 uranium=1985
RWA 2000 2000 net=2015
UGA 2000 2000
TNZ 1995 2000
SUD 2000 1995
SSU 1985 1990
ERI 1985 1990
DJI 1995 2000
CAM 1995 2000
CHA 1995 1995
MAL 1995 1995
NGR 1995 1995 uranium=1985
BFA 1995 1995
MAU 1995 2000
GUI 1995 1995
GUB 1985 1995
GAM 1985 1995
SIE 1985 1995
LIB 1985 1995
TOG 1995 1995
BEN 1995 2000
GAB 1995 2005
CNG 1995 2000
EGU 1995 2000
CAR 1985 1990
DRC 1995 1995
BUR 1985 1995
ZAM 1995 2000
ZIM 1995 2000
MOZ 1985 1995
MAD 1985 1995
MLW 1985 1995
LES 1985 1995
SWA 1985 2000
COM 1985 1995
SEY 1985 2005
MRT 1985 2010
SAO 1985 1995
VER 1985 2005
SOM 1985 1995
PUN 1985 1995
SML 1985 1995
AIA 1985 1990
SHA 1985 1990
# Oceania
FIJ 1985 2005
PAP 1985 1995
SOL 1985 1995
VAN 1985 1995
SAM 1985 1995
TON 1985 1995
TUL 1985 1995
KIR 1985 1995
NAU 1985 1995
MAR 1985 1995
MIC 1985 1995
PAU 1985 2000
'''
# Excepciones por pais: patron de tecnologia que no se da, y tecnologias sueltas de mas.
NOT_FOR = {
	'USA': ['mbt_tech_3'],                                  # Next tank generation; the Abrams SEPv3 is still the old hull
	'CHI': ['gen_5_light', 'MR_Fighter5', 'Strike_fighter5'],   # J-20 only; the J-31 was a prototype
	'SOV': ['mbt_tech_3', 'nsb_drone_tech_2', 'Air_UAV3'],  # T-14: only prototypes in 2020; the first Orion was delivered in April 2020
}
# El nivel militar da todas las areas a la vez: aca se frena lo que el pais compra y no fabrica (revision_2020_tech.md, 24 de diciembre de 2026).
BLOCK = [
	# Fourth generation fighters and bombers: never designed one
	('AIA ARG AST AUS AZE BOS CAN CZE DEN EGY FAO FIN GEO GRN HLS HOL HOU IND LUX NRY NZL POR ROM SAF SER SIA SIN SWI TNZ TUN TUR UKR',
		['gen_[4-9]_.*', '.*Fighter[4-9]', '.*Strike_fighter[3-9]', 'strategic_bomber[3-9]']),
	# Iran and Poland keep the light airframe: Millennium Dawn's drones use it (Shahed, Warmate), and both have built light jets
	('PER POL', ['gen_4_medium', 'gen_4_large', 'gen_[5-9]_.*', '.*Fighter[4-9]', '.*Strike_fighter[3-9]', 'strategic_bomber[3-9]']),
	# Submarines: bought or none
	('ALG ARG AZE BAN BEL BHR BUL CAN CHL COL CRO DEN ECU EGY FIN IRE LIT MAY MEX MOR NIG NRY NZL OMA PHI POL POR ROM SAF SAU SER SIA SIN SYR UAE UKR URG VEN VIE HKG',
		['attack_submarine_hull_[3-9]']),
	('GER ITA JAP KOR SAF FIN HKG', ['tech_nuclear_power_systems_[1-3]']),     # no nuclear ships
	('ALG AUS AZE BEL BRA BUL CAN CZE DEN EGY EST FIN HOL HUN LAT LIT PAK POR ROM SER SIA SLO VIE', ['SAM[4-9]', 'SAM[3-9]_non_got']),     # long range air defence: bought
	('SER LAT BLR UKR AST', ['microchip_production_[3-9]']),
]
for tags, pats in BLOCK:
	for x in tags.split(): NOT_FOR[x] = NOT_FOR.get(x, []) + pats
for x, (pats, _) in REMOVE.items(): NOT_FOR[x] = NOT_FOR.get(x, []) + pats     # what fuera_2020.py takes away does not come back
ALSO = {t: ['tech_fire_control_3'] for t in ('ENG', 'GER')}   # Type 45 (Sampson) and F125

# Doctrinas: nombre -> (gran doctrina, subdoctrinas en orden, dominio que se suma a cada una; cada recompensa pide 100).
DOCTRINES = {
	'land_usa': ('combined_arms', ['battalion_combat_teams', 'thunder_run', 'counter_insurgency_ops', 'skill_school_focus', 'nco_training_focus', 'high_technology_army'], 270),
	'land_nato': ('mission_command', ['battalion_combat_teams', 'mobile_defense', 'skill_school_focus', 'nco_training_focus', 'officer_training_focus', 'high_technology_army'], 180),
	'land_rus': ('combined_arms', ['battalion_combat_teams', 'deep_battle', 'centralized_supply_theory', 'survival_school_focus', 'officer_training_focus', 'common_technology_army'], 210),
	'land_chi': ('combined_arms', ['battalion_combat_teams', 'mobile_defense', 'centralized_supply_theory', 'skill_school_focus', 'officer_training_focus', 'high_technology_army'], 160),
	'land_isr': ('shock_and_awe', ['decentralized_command', 'thunder_run', 'dedicated_urban_warfare_ops', 'skill_school_focus', 'officer_training_focus', 'high_technology_army'], 240),
	'land_def': ('defence_in_depth', ['centralized_command', 'static_defense', 'dedicated_elastic_defense', 'survival_school_focus', 'officer_training_focus', 'common_technology_army'], 130),
	'land_ukr': ('combined_arms', ['centralized_command'], 90),
	'land_fire': ('battlefield_support', ['centralized_command', 'dedicated_static_defense', 'dedicated_elastic_defense', 'survival_school_focus', 'officer_training_focus', 'low_technology_army'], 110),
	'land_common': ('combined_arms', ['centralized_command', 'counter_insurgency_ops', 'survival_school_focus', 'officer_training_focus', 'common_technology_army'], 70),
	'land_poor': ('defence_in_depth', ['centralized_command', 'counter_insurgency_ops', 'reduced_leadership_standards', 'low_technology_army'], 0),
	'land_guerrilla': ('guerrilla_warfare', ['decentralized_command', 'dedicated_guerrilla_fighters', 'insurgent_operations', 'scavenging_supply_theory', 'reduced_leadership_standards', 'low_technology_army'], 130),
	'air_usa': ('air_supremacy', ['detached_air_commands', 'stealth_aircraft_designs', 'strike_multirole_aircraft', 'air_dominance_multirole', 'stealth_fighter_doctrine', 'bvr_combat_doctrine'], 270),
	'air_nato': ('mixed_role_air_force', ['centralized_air_command', 'multirole_aircraft_designs', 'mixed_multirole_aircraft', 'strike_multirole_aircraft', 'air_dominance_multirole', 'bvr_combat_doctrine'], 160),
	'air_rus': ('integrated_air_warfare', ['centralized_air_command', 'dedicated_aircraft_designs', 'air_superiority_fighters', 'dedicated_interceptor_doctrine', 'cas_aircraft_operations', 'strategic_bomber_command'], 170),
	'air_def': ('local_airspace_defense', ['centralized_air_command', 'dedicated_aircraft_designs', 'light_fighters', 'dedicated_interceptor_doctrine', 'mixed_multirole_aircraft', 'cas_aircraft_operations'], 70),
	'air_drone': ('autonomous_air_operations', ['detached_air_commands', 'drone_designs', 'male_ucav_operations', 'loitering_munitions_doctrine', 'cas_aircraft_operations', 'mixed_multirole_aircraft'], 130),
	'air_common': ('air_battlefield_support', ['centralized_air_command', 'multirole_aircraft_designs'], 0),
	'naval_usa': ('blue_water', ['carrier_operations', 'carrier_escorts', 'fleet_cruisers', 'multirole_frigates', 'hunter_killer_subs', 'naval_supremacy'], 270),
	'naval_blue': ('blue_water', ['carrier_operations', 'carrier_escorts', 'helicopter_landing_ships', 'multirole_frigates', 'hunter_killer_subs', 'naval_supremacy'], 160),
	'naval_green': ('green_water', ['frigate_capitals', 'helicopter_landing_ships', 'multirole_frigates', 'anti_sub_corvette', 'escort_attack_subs', 'coastal_defense'], 120),
	'naval_rus': ('guerre_de_course', ['fleet_cruisers', 'multirole_frigates', 'anti_air_corvette', 'hunter_killer_subs', 'missile_boats', 'raiding_fleets'], 170),
	'naval_coast': ('jeune_ecole', ['anti_sub_corvette', 'anti_air_corvette', 'escort_attack_subs', 'coastal_defense', 'raiding_fleets'], 110),
	'naval_common': ('green_water', ['frigate_capitals', 'coastal_defense'], 0),
}
# Lo que no esta en estas listas: land_common o land_poor segun el nivel militar, y air_common o naval_common si fabrica.
DOCTRINE_OF = {
	'land_usa': 'USA', 'land_rus': 'SOV BLR', 'land_chi': 'CHI', 'land_isr': 'ISR', 'land_ukr': 'UKR',
	'land_nato': 'ENG FRA GER ITA SPR HOL BEL DEN NRY CAN AST NZL POL CZE EST LIT LAT ROM TUR SWE',
	'land_def': 'NKO KOR JAP TAI FIN GRE SWI SIN VIE EGY RAJ PAK PER AUS ARM NKR SAF BRA',
	'land_guerrilla': 'TAL AIA NUS FSA ROJ HEZ HAM HOU SHA KAC KAR SHN WAA',
	'air_usa': 'USA', 'air_rus': 'SOV CHI UKR', 'air_drone': 'PER AZE',
	'air_nato': 'ENG FRA GER ITA SPR SWE NRY DEN HOL CAN AST TUR KOR ISR SIN POL POR',
	'air_def': 'TAI SWI FIN RAJ PAK EGY',
	'naval_usa': 'USA', 'naval_blue': 'ENG FRA CHI RAJ', 'naval_rus': 'SOV',
	'naval_green': 'ITA SPR KOR AST CAN TUR GER HOL BRA GRE',
	'naval_coast': 'SWE PER NKO ISR SIN FIN VIE TAI NRY',
}
NO_DOCTRINE = {'JAP'}   # MD locks Japan's air and naval doctrines behind Article 9

# Disenios de MD para lo que recien se habilita (etiqueta, archivo de MD, nombre, equipo).
FX_USA = 'common/scripted_effects/99_USA_main_scripted_effects.txt'
DESIGNS = [
	('USA', 'events/United States.txt', 'F-35A Lightning II', 'small_plane_strike_airframe_3'),
	('USA', 'events/United States.txt', 'F-35B Lightning II', 'cv_small_plane_strike_airframe_3'),
	('USA', 'events/United States.txt', 'F-35C Lightning II', 'cv_small_plane_strike_airframe_3'),
	('CHI', 'common/national_focus/05_china.txt', 'Type 054A', 'frigate_hull_4'),
	('CHI', 'common/national_focus/05_china.txt', 'Type 002 Class', 'carrier_hull_3'),
	('GER', 'common/national_focus/05_germany.txt', 'Baden-Württemberg Class', 'frigate_hull_4'),
	('GER', 'common/national_focus/05_germany.txt', 'Type 214 Class', 'attack_submarine_hull_4'),
	('ENG', 'common/national_focus/05_united_kingdom.txt', 'Type 45 Daring Class', 'destroyer_hull_3'),
	('ENG', 'common/national_focus/05_united_kingdom.txt', 'Queen Elizabeth Carrier', 'carrier_hull_3'),
	('JAP', 'common/national_focus/05_japan.txt', 'Atago-class destroyer', 'destroyer_hull_3'),
]

# ---------------------------------------------------------------- agencias
AGENCY_TIER = {
	1: {'form_department': 1, 'passive_defense': 1},
	2: {'form_department': 1, 'passive_defense': 1, 'establish_cyber_operations_division': 1, 'training_centers': 1, 'counter_terror_operations': 1},
	3: {'form_department': 1, 'passive_defense': 2, 'establish_cyber_operations_division': 1, 'defensive_cyber_operations': 1, 'training_centers': 1,
		'counter_terror_operations': 1, 'economy_civilian': 1, 'army_department': 1, 'crypto_strength': 1},
	4: {'form_department': 1, 'passive_defense': 2, 'establish_cyber_operations_division': 1, 'defensive_cyber_operations': 2, 'offensive_cyber_operations': 1,
		'training_centers': 2, 'counter_terror_operations': 2, 'economy_civilian': 2, 'army_department': 2, 'crypto_strength': 2, 'decryption_boost': 1, 'invisible_ink': 1},
	5: {'form_department': 1, 'passive_defense': 3, 'establish_cyber_operations_division': 1, 'defensive_cyber_operations': 3, 'offensive_cyber_operations': 3,
		'cyber_warfare_operational_planning': 2, 'training_centers': 3, 'counter_terror_operations': 3, 'economy_civilian': 3, 'army_department': 3,
		'crypto_strength': 3, 'decryption_boost': 2, 'invisible_ink': 2, 'commando_training': 1, 'computer_servers': 1},
}
# Etiqueta -> (escalon, mejoras propias). El numero es el nivel final, contando lo que MD ya da en 2000.
AGENCY = {
	'USA': (5, {'computer_servers': 3, 'decryption_boost': 4, 'crypto_strength': 5, 'crypto_strength_2': 1, 'offensive_cyber_operations': 4, 'defensive_cyber_operations': 4,
		'cyber_warfare_operational_planning': 3, 'cyber_elite': 1, 'economy_civilian': 4, 'army_department': 4, 'training_centers': 4, 'counter_terror_operations': 4,
		'commando_training': 2, 'interrogation_techniques': 2, 'portable_radios': 2}),
	'SOV': (5, {'invisible_ink': 3, 'passive_defense': 4, 'suicide_pills': 2, 'psycho_warfare': 3, 'commando_training': 2, 'crypto_strength': 4,
		'offensive_cyber_operations': 4, 'interrogation_techniques': 2, 'anti_partisan': 2, 'plastic_explosives': 1}),
	'CHI': (5, {'blueprint_stealing': 3, 'passive_defense': 4, 'economy_civilian': 4, 'computer_servers': 2, 'offensive_cyber_operations': 4, 'crypto_strength': 4, 'anti_partisan': 2}),
	'ENG': (5, {'decryption_boost': 3, 'crypto_strength': 4, 'computer_servers': 2, 'diplo_training': 2, 'invisible_ink': 2}),
	'ISR': (5, {'invisible_ink': 3, 'commando_training': 3, 'offensive_cyber_operations': 4, 'plastic_explosives': 2, 'suicide_pills': 1, 'counter_terror_operations': 4, 'economy_civilian': 2}),
	'FRA': (4, {'offensive_cyber_operations': 2, 'crypto_strength': 3, 'counter_terror_operations': 3, 'commando_training': 2, 'decryption_boost': 2}),
	'GER': (4, {'crypto_strength': 3, 'decryption_boost': 2, 'computer_servers': 1}),
	'RAJ': (4, {'army_department': 2, 'counter_terror_operations': 2}),
	'PER': (4, {'offensive_cyber_operations': 3, 'commando_training': 2, 'anti_partisan': 2, 'plastic_explosives': 1, 'interrogation_techniques': 2}),
	'TUR': (4, {'commando_training': 1, 'counter_terror_operations': 3, 'invisible_ink': 2}),
	'PAK': (4, {'anti_partisan': 1, 'invisible_ink': 2, 'commando_training': 1}),
	'NKO': (3, {'offensive_cyber_operations': 4, 'cyber_warfare_operational_planning': 2, 'passive_defense': 4, 'suicide_pills': 3, 'invisible_ink': 1, 'commando_training': 2}),
	'KOR': (4, {'computer_servers': 1}),
	'JAP': (3, {'economy_civilian': 2, 'decryption_boost': 1}), 'AST': (3, {'decryption_boost': 2, 'crypto_strength': 2, 'offensive_cyber_operations': 1}),
	'CAN': (3, {'decryption_boost': 2, 'crypto_strength': 2}), 'NZL': (2, {'decryption_boost': 1}), 'HOL': (3, {'offensive_cyber_operations': 2, 'decryption_boost': 1}),
	'ITA': (3, {'counter_terror_operations': 2}), 'SPR': (3, {'counter_terror_operations': 2}), 'SWE': (3, {'decryption_boost': 2}), 'NRY': (3, {'decryption_boost': 1}),
	'FIN': (3, {}), 'BEL': (2, {'counter_terror_operations': 2}), 'SIN': (3, {'defensive_cyber_operations': 2}), 'TAI': (3, {'defensive_cyber_operations': 2}),
	'UKR': (3, {'defensive_cyber_operations': 2, 'invisible_ink': 1}), 'BLR': (2, {'passive_defense': 3, 'anti_partisan': 1}), 'BRA': (2, {}), 'SER': (2, {}),
	'EGY': (3, {'counter_terror_operations': 2, 'anti_partisan': 1}), 'ALG': (2, {'counter_terror_operations': 2, 'anti_partisan': 1}), 'IRQ': (2, {'counter_terror_operations': 2}),
	'CUB': (2, {'invisible_ink': 2, 'passive_defense': 3}), 'IND': (2, {'counter_terror_operations': 2}), 'SAF': (2, {}), 'VIE': (3, {'offensive_cyber_operations': 1}),
	# Agencias que MD no crea en 2000
	'POL': (3, {}), 'CZE': (2, {}), 'DEN': (3, {'decryption_boost': 1}), 'SWI': (2, {}), 'AUS': (2, {}), 'HUN': (2, {}), 'ROM': (2, {'defensive_cyber_operations': 1}),
	'BUL': (1, {}), 'GRE': (2, {}), 'POR': (1, {}), 'EST': (2, {'defensive_cyber_operations': 3}), 'LAT': (1, {}), 'LIT': (1, {'defensive_cyber_operations': 1, 'establish_cyber_operations_division': 1}),
	'SLO': (1, {}), 'SLV': (1, {}), 'CRO': (1, {}), 'ALB': (1, {}), 'MLV': (1, {}), 'GEO': (1, {}), 'ARM': (1, {}), 'AZE': (2, {}), 'CYP': (1, {}),
	'KAZ': (2, {}), 'UZB': (1, {'passive_defense': 2}), 'TRK': (1, {'passive_defense': 2}), 'KYR': (1, {}), 'TAJ': (1, {}), 'MON': (1, {}),
	'SAU': (3, {'counter_terror_operations': 3}), 'UAE': (3, {'computer_servers': 1, 'offensive_cyber_operations': 2}), 'QAT': (2, {}), 'JOR': (3, {'counter_terror_operations': 3, 'invisible_ink': 1}),
	'SYR': (2, {'interrogation_techniques': 3, 'anti_partisan': 2}), 'LEB': (1, {}), 'KUW': (1, {}), 'OMA': (1, {}), 'BHR': (1, {}),
	'MOR': (2, {'counter_terror_operations': 2}), 'TUN': (1, {}), 'ETH': (2, {}), 'SUD': (1, {}), 'NIG': (2, {}), 'KEN': (2, {}), 'UGA': (1, {}), 'RWA': (2, {}),
	'AGL': (1, {}), 'ZIM': (1, {}), 'GAH': (1, {}), 'BOT': (1, {}), 'SOM': (1, {}), 'AFG': (1, {'counter_terror_operations': 1}),
	'MEX': (2, {}), 'ARG': (2, {}), 'CHL': (1, {}), 'COL': (2, {'counter_terror_operations': 2}), 'PRU': (1, {}), 'VEN': (2, {'interrogation_techniques': 1}), 'ECU': (1, {}),
	'BAN': (1, {}), 'SRI': (1, {}), 'BRM': (1, {}), 'SIA': (2, {}), 'MAY': (2, {}), 'PHI': (1, {}), 'NEP': (1, {}), 'KOS': (1, {}), 'KUR': (1, {'counter_terror_operations': 1}),
}
# Nombre real de 2020 y logo de MD (interface: GFX_intelligence_agency_logo_<logo>).
AGENCY_NAME = {
	'POL': ('Agencja Wywiadu (AW)', 'pol'), 'CZE': ('Bezpečnostní informační služba (BIS)', 'cze'), 'DEN': ('Forsvarets Efterretningstjeneste (FE)', 'den'),
	'SWI': ('Nachrichtendienst des Bundes (NDB)', 'swi'), 'AUS': ('Bundesamt für Verfassungsschutz und Terrorismusbekämpfung (BVT)', 'aus'), 'HUN': ('Információs Hivatal (IH)', 'hun'),
	'ROM': ('Serviciul Român de Informații (SRI)', 'rom'), 'BUL': ('State Intelligence Agency (DAR)', 'bul'), 'GRE': ('National Intelligence Service (EYP)', 'gre'),
	'POR': ('Sistema de Informações da República Portuguesa (SIRP)', 'por'), 'EST': ('Välisluureamet (VLA)', 'est'), 'LAT': ('State Security Service (VDD)', 'lat'),
	'LIT': ('State Security Department (VSD)', 'lit'), 'SLO': ('Slovenská informačná služba (SIS)', 'slo'), 'SLV': ('Slovenska obveščevalno-varnostna agencija (SOVA)', 'generic_4'),
	'CRO': ('Sigurnosno-obavještajna agencija (SOA)', 'cro'), 'ALB': ('State Intelligence Service (SHISH)', 'alb'), 'MLV': ('Information and Security Service (SIS)', 'mlv'),
	'GEO': ('State Security Service of Georgia (SSSG)', 'geo'), 'ARM': ('National Security Service (NSS)', 'arm'), 'AZE': ('State Security Service (DTX)', 'aze'),
	'CYP': ('Cyprus Intelligence Service (KYP)', 'cyp'), 'KAZ': ('National Security Committee (KNB)', 'kaz'), 'UZB': ('State Security Service (DXX)', 'uzb'),
	'TRK': ('Ministry for National Security (MNB)', 'trk'), 'KYR': ('State Committee for National Security (GKNB)', 'kyr'), 'TAJ': ('State Committee for National Security (GKNB)', 'taj'),
	'MON': ('General Intelligence Agency of Mongolia (GIA)', 'generic_7'), 'SAU': ('General Intelligence Presidency (GIP)', 'sau'), 'UAE': ('Signals Intelligence Agency (SIA)', 'uae'),
	'QAT': ('Qatar State Security', 'generic_8'), 'JOR': ('General Intelligence Department (GID)', 'jor'), 'SYR': ('General Intelligence Directorate (GID)', 'syr'),
	'LEB': ('General Directorate of General Security', 'leb'), 'KUW': ('Kuwait State Security', 'generic_8'), 'OMA': ('Internal Security Service (ISS)', 'oma'), 'BHR': ('National Security Agency (NSA)', 'generic_5'),
	'MOR': ('General Directorate for Territorial Surveillance (DGST)', 'mor'), 'TUN': ('General Directorate of National Security', 'generic_8'), 'ETH': ('National Intelligence and Security Service (NISS)', 'eth'),
	'SUD': ('General Intelligence Service (GIS)', 'sud'), 'NIG': ('National Intelligence Agency (NIA)', 'nig'), 'KEN': ('National Intelligence Service (NIS)', 'ken'),
	'UGA': ('Internal Security Organisation (ISO)', 'uga'), 'RWA': ('National Intelligence and Security Service (NISS)', 'generic_7'), 'AGL': ('Serviço de Inteligência e Segurança do Estado (SINSE)', 'generic_5'),
	'ZIM': ('Central Intelligence Organisation (CIO)', 'generic_8'), 'GAH': ('National Intelligence Bureau (NIB)', 'gah'), 'BOT': ('Directorate of Intelligence and Security (DIS)', 'bot'),
	'SOM': ('National Intelligence and Security Agency (NISA)', 'som'), 'AFG': ('National Directorate of Security (NDS)', 'afg'), 'MEX': ('Centro Nacional de Inteligencia (CNI)', 'mex'),
	'ARG': ('Agencia Federal de Inteligencia (AFI)', 'arg'), 'CHL': ('Agencia Nacional de Inteligencia (ANI)', 'chl'), 'COL': ('Dirección Nacional de Inteligencia (DNI)', 'col'),
	'PRU': ('Dirección Nacional de Inteligencia (DINI)', 'pru'), 'VEN': ('Servicio Bolivariano de Inteligencia Nacional (SEBIN)', 'ven'), 'ECU': ('Centro de Inteligencia Estratégica (CIES)', 'generic_8'),
	'BAN': ('Directorate General of Forces Intelligence (DGFI)', 'ban'), 'SRI': ('State Intelligence Service (SIS)', 'generic_7'), 'BRM': ('Office of the Chief of Military Security Affairs (OCMSA)', 'brm'),
	'SIA': ('National Intelligence Agency (NIA)', 'sia'), 'MAY': ('Malaysian External Intelligence Organisation (MEIO)', 'may'), 'PHI': ('National Intelligence Coordinating Agency (NICA)', 'phi'),
	'NEP': ('National Investigation Department (NID)', 'nep'), 'KOS': ('Kosovo Intelligence Agency (AKI)', 'generic_8'), 'KUR': ('Asayish', 'generic_8'),
}

# ---------------------------------------------------------------- leyes
# Corrupcion: indice de percepcion 2020 de Transparencia Internacional (0 a 100). Escala medida contra los niveles que MD da en 2000; tope de 2 escalones.
CPI_STEPS = [(19, 10), (28, 9), (36, 8), (44, 7), (53, 6), (62, 5), (70, 4), (80, 3), (87, 2), (101, 1)]
CPI = {k: int(v) for k, v in (x.split(':') for x in '''DEN:88 NZL:88 FIN:85 SIN:85 SWE:85 SWI:85 NRY:84 HOL:82 LUX:80 GER:80 CAN:77 ENG:77 AST:77 HKG:77 AUS:76 BEL:76 EST:75 ICE:75
JAP:74 IRE:72 UAE:71 URG:71 FRA:69 BHU:68 CHL:67 USA:67 SEY:66 TAI:65 BAR:64 BAH:63 QAT:63 SPR:62 KOR:61 POR:61 BOT:60 BRU:60 ISR:60 LIT:60 SLV:60 STV:59 VER:58 COS:57
CYP:57 LAT:57 GEO:56 POL:56 STL:56 DMI:55 CZE:54 OMA:54 RWA:54 GRA:53 ITA:53 MLT:53 MRT:53 SAU:53 MAY:51 NAM:51 GRE:50 ARM:49 JOR:49 SLO:49 BLR:47 CRO:47 CUB:47 SAO:47 MNT:45 SEN:45
BUL:44 HUN:44 JAM:44 ROM:44 SAF:44 TUN:44 GAH:43 MLD:43 VAN:43 ARG:42 BHR:42 CHI:42 KUW:42 SOL:42 BEN:41 GUY:41 LES:41 BFA:40 RAJ:40 MOR:40 TIM:40 TRI:40 TUR:40 COL:39 ECU:39
BRA:38 ETH:38 KAZ:38 PRU:38 SER:38 SRI:38 SUR:38 TNZ:38 GAM:37 IND:37 ALB:36 ALG:36 CDI:36 ELS:36 KOS:36 SIA:36 VIE:36 BOS:35 MON:35 FYR:35 PAN:35 MLV:34 PHI:34 EGY:33 SWA:33
NEP:33 SIE:33 UKR:33 ZAM:33 NGR:32 BOL:31 KEN:31 KYR:31 MEX:31 PAK:31 AZE:30 GAB:30 MLW:30 MAL:30 SOV:30 LAO:29 MAU:29 TOG:29 DOM:28 GUI:28 LIB:28 BRM:28 PAR:28 AGL:27 DJI:27
PAP:27 UGA:27 BAN:26 CAR:26 UZB:26 CAM:25 GUA:25 PER:25 LEB:25 MAD:25 MOZ:25 NIG:25 TAJ:25 HON:24 ZIM:24 NIC:22 CBD:21 CHA:21 COM:21 ERI:21 IRQ:21 AFG:19 BUR:19 CNG:19 GUB:19 TRK:19
DRC:18 HAI:18 NKO:18 LBA:17 EGU:16 SUD:16 VEN:15 YEM:15 SYR:14 SOM:12 SSU:12'''.split())}
# Gasto militar de 2019-2020 en porcentaje del PIB (SIPRI, redondeado; los sin dato oficial son estimaciones; Somalia, en guerra, por encima de su cifra). Sin tope de escalones.
# Afuera a proposito: Corea del Norte, Eritrea, Siria y Afganistan (sin cifra confiable o en guerra).
MILEX_STEPS = [(0.2, 0), (1.25, 1), (2.15, 2), (3.35, 3), (5.05, 4), (7.1, 5), (10.5, 6), (15, 7), (99, 8)]
MILEX = {k: float(v) for k, v in (x.split(':') for x in '''USA:3.7 CHI:1.7 SOV:4.3 ENG:2.1 FRA:2.1 GER:1.4 ITA:1.6 SPR:1.4 JAP:1.0 KOR:2.8 ISR:5.6 CAN:1.4 AST:2.1 NZL:1.5 HOL:1.4 BEL:1.1 SWE:1.2 NRY:1.9
DEN:1.4 FIN:1.5 SWI:0.8 AUS:0.8 IRE:0.3 POR:1.4 GRE:2.8 POL:2.2 CZE:1.4 SLO:1.8 HUN:1.6 SLV:1.1 EST:2.3 LAT:2.3 LIT:2.1 ROM:1.9 BUL:1.8 CRO:1.8 SER:2.2 BOS:0.9 MNT:2.1 FYR:1.2 ALB:1.3
UKR:4.1 BLR:1.3 MLV:0.4 GEO:1.8 ARM:4.9 AZE:5.4 RAJ:2.9 PAK:4.0 TUR:2.8 PER:2.2 TAI:1.9 SIN:3.2 VIE:2.3 IND:0.9 SIA:1.4 MAY:1.1 PHI:1.0 BRM:2.9 BAN:1.3 SRI:1.9 NEP:1.3 CBD:1.7 MON:0.8
KAZ:1.1 KYR:2.9 TAJ:1.0 BRU:3.9 SAU:8.4 UAE:5.6 QAT:4.5 KUW:6.5 BHR:4.1 OMA:7.7 JOR:5.0 EGY:1.2 IRQ:3.2 LEB:3.0 BRA:1.4 ARG:0.8 CHL:1.9 COL:3.4 PRU:1.2 ECU:2.5 BOL:1.4 PAR:1.0 URG:2.0
MEX:0.6 GUA:0.4 HON:1.6 ELS:1.4 NIC:0.6 DOM:0.7 JAM:1.7 SAF:1.1 ALG:6.7 MOR:4.3 TUN:2.9 NIG:0.6 ETH:0.5 KEN:1.2 GAH:0.4 SEN:1.5 CDI:1.1 AGL:1.7 BOT:3.0 NAM:3.4 RWA:1.3 UGA:2.6 TNZ:1.1
SUD:1.0 SSU:1.9 CAM:1.0 CHA:2.9 MAL:3.4 NGR:2.0 BFA:2.4 MAU:2.5 GAB:1.8 CNG:3.3 BUR:2.3 ZAM:1.2 ZIM:0.7 MOZ:1.7 CUB:2.9 VEN:3.0 SIE:0.5 DRC:0.7 LIB:0.4 CAR:1.9 SOM:2.9'''.split())}
# Reclutamiento en agosto de 2020: 0 sin ejercito, 1 voluntario, 2 parcial, 3 obligatorio. Solo los que cambiaron desde 2000.
CONSCRIPTION = {
	'FRA': 1, 'SPR': 1, 'ITA': 1, 'GER': 1, 'POL': 1, 'CZE': 1, 'SLO': 1, 'HUN': 1, 'SLV': 1, 'ROM': 1, 'BUL': 1, 'CRO': 1, 'SER': 1, 'BOS': 1, 'FYR': 1, 'ALB': 1, 'POR': 1, 'LAT': 1,
	'LIT': 2, 'SWE': 2, 'GEO': 2, 'UKR': 3, 'TAI': 2, 'IRQ': 1, 'ECU': 1, 'JOR': 1, 'UAE': 2, 'QAT': 2, 'KUW': 2, 'MOR': 2, 'BHR': 1, 'AFG': 1, 'SAF': 1, 'SRI': 1,
}
WOMEN_2020 = {'NRY': 2, 'SWE': 2, 'SAU': 1, 'FRA': 1, 'GER': 1, 'ITA': 1, 'UKR': 1, 'KUW': 1}
# Formacion de oficiales: 0 bautismo de fuego ... 3 escuela, 4 academia, 5 formacion internacional.
OFFICERS = {'SOV': 4, 'CHI': 4, 'KOR': 4, 'TUR': 4, 'JAP': 4, 'EST': 5, 'LIT': 5, 'LAT': 5, 'ROM': 5, 'CRO': 5, 'SLO': 5, 'SLV': 5, 'BUL': 5, 'UAE': 4, 'SIN': 4, 'RAJ': 3, 'UKR': 4, 'COL': 4, 'GEO': 4, 'KOS': 4, 'HEZ': 3, 'ETH': 2, 'RWA': 3}
# Escalones de presupuesto que suben respecto de 2000: solo reformas grandes y conocidas de cobertura o de gasto.
HEALTH_UP = {'CHI': 1, 'SIA': 1, 'TUR': 1, 'IND': 1, 'VIE': 1, 'RWA': 1, 'GAH': 1, 'USA': 1, 'KOR': 1, 'RAJ': 1, 'CHL': 1, 'PRU': 1, 'URG': 1, 'ECU': 1, 'GEO': 1, 'MEX': 1, 'KAZ': 1, 'PHI': 1, 'EST': 1, 'MOR': 1}
EDU_UP = {'CHI': 1, 'VIE': 1, 'BRA': 1, 'KOR': 1, 'RAJ': 1, 'TUR': 1, 'IND': 1, 'ECU': 1, 'CHL': 1, 'PRU': 1, 'URG': 1, 'POL': 1, 'SIN': 1, 'EST': 1, 'UAE': 1}
# Alfabetizacion de adultos hacia 2018-2021 (UNESCO, aproximada). Solo sube.
LITERACY = {'AGL': 0.712, 'ALG': 0.814, 'BFA': 0.412, 'BOT': 0.883, 'BUR': 0.747, 'CAM': 0.781, 'CNG': 0.806, 'DRC': 0.8, 'EGU': 0.949, 'EGY': 0.731, 'ERI': 0.766, 'ETH': 0.518, 'GAB': 0.855, 'GAH': 0.804,
	'GAM': 0.581, 'GUB': 0.529, 'GUI': 0.453, 'LBA': 0.91, 'LIB': 0.483, 'MAD': 0.773, 'MAL': 0.308, 'MAU': 0.67, 'MLW': 0.673, 'MOR': 0.759, 'MOZ': 0.634, 'MRT': 0.922, 'NAM': 0.923, 'NGR': 0.373,
	'NIG': 0.62, 'RWA': 0.759, 'SAF': 0.949, 'SAO': 0.948, 'SEN': 0.563, 'SSU': 0.345, 'SWA': 0.893, 'TNZ': 0.818, 'TOG': 0.665, 'TUN': 0.829, 'UGA': 0.79, 'VER': 0.908, 'ZAM': 0.875, 'ZIM': 0.897}

# ---------------------------------------------------------------- espacio (mdr_space.txt)
SPACE_COLUMNS = {
	'launch': ['mdr_sp_launcher', 'mdr_sp_heavy', 'mdr_sp_cryogenic', 'mdr_sp_smalllauncher', 'mdr_sp_reusable', 'mdr_sp_rapidreuse'],
	'crew': ['mdr_sp_crewed', 'mdr_sp_station', 'mdr_sp_longstay', 'mdr_sp_commercialcrew'],
	'power': ['mdr_sp_tracking', 'mdr_sp_powerarrays', 'mdr_sp_rtg'],
	'debris': ['mdr_sp_tracking', 'mdr_sp_debris', 'mdr_sp_awareness', 'mdr_sp_hardening', 'mdr_sp_spacecommand', 'mdr_sp_avoidance'],
	'sats': ['mdr_sp_microgravity', 'mdr_sp_smallsat', 'mdr_sp_commercialsat', 'mdr_sp_constellation', 'mdr_sp_servicing'],
	'travel': ['mdr_sp_navigation', 'mdr_sp_gravityassist', 'mdr_sp_translunar', 'mdr_sp_deepnet', 'mdr_sp_precisionland', 'mdr_sp_aerobrake'],
}
# tier: 1 agencia, 2 lanzador propio, 3 potencia. budget: centesimas de punto del PBI en 2020. done: proyectos ya cumplidos.
SPACE = {
	'USA': dict(tier=3, budget=11, astronauts=48, prestige=61, done='reuse_trial probe_mercury probe_asteroid micro_lab', col=dict(launch=2020, crew=2015, power=2010, debris=2020, sats=2020, travel=2015)),
	'SOV': dict(tier=3, sites=[(1069, 1, 'Vostochny, next to Svobodny')], budget=12, astronauts=24, prestige=31, col=dict(launch=2005, crew=2005, power=2005, debris=2015, sats=2005, travel=2005)),
	'CHI': dict(tier=3, sites=[(531, 1, 'Wenchang')], budget=6, scientists=1130, engineers=4100, astronauts=11, prestige=34, done='astro_corps crew_capsule eva_suit engine_test probe_moon', col=dict(launch=2010, crew=2005, power=2010, debris=2010, sats=2010, travel=2010)),
	'JAP': dict(tier=2, budget=6, astronauts=7, prestige=16, done='probe_moon probe_asteroid join_iss', col=dict(launch=2005, power=2005, debris=2005, sats=2010, travel=2005)),
	'RAJ': dict(tier=2, budget=6, scientists=610, engineers=2300, prestige=15, done='probe_moon probe_mars', col=dict(launch=2005, power=2005, debris=1995, sats=2005, travel=2005)),
	'FRA': dict(tier=2, budget=11, astronauts=3, prestige=15, esa=True, done='probe_moon probe_venus probe_mars join_iss', col=dict(launch=2010, power=2005, debris=2015, sats=2010, travel=2010)),
	'GER': dict(tier=1, budget=7, astronauts=2, prestige=8, esa=True, done='join_iss', col=dict(power=2005, debris=2005, sats=2010, travel=2005)),
	'ITA': dict(tier=2, budget=6, astronauts=2, prestige=7, esa=True, done='join_iss', col=dict(launch=2010, power=2005, debris=2005, sats=2010, travel=2005)),
	'ENG': dict(tier=1, budget=3, astronauts=1, prestige=6, esa=True, done='join_iss', col=dict(power=2005, debris=2005, sats=2015, travel=2005)),
	'CAN': dict(tier=1, budget=2, astronauts=4, prestige=6, done='join_iss', col=dict(power=2005, debris=2005, sats=2010, travel=1995)),
	'ISR': dict(tier=2, budget=2, prestige=7, col=dict(launch=1990, debris=1995, sats=2010, travel=1995)),
	'UKR': dict(tier=2, budget=3, prestige=5, col=dict(launch=2005, debris=1995, sats=2005, travel=1990)),
	'KOR': dict(tier=2, budget=4, prestige=5, col=dict(launch=1990, debris=1995, sats=2010, travel=1990)),
	'PER': dict(tier=2, sites=[(1149, 1, 'Semnan')], budget=2, prestige=4, col=dict(launch=1990, debris=1995, sats=2005)),
	'NKO': dict(tier=2, sites=[(1200, 1, 'Sohae')], budget=9, prestige=3, col=dict(launch=1990, debris=1995)),
	'NZL': dict(tier=2, sites=[(750, 1, 'Mahia, Rocket Lab')], budget=1, prestige=5, col=dict(launch=1990, sats=2010)),
	'UAE': dict(tier=1, budget=7, astronauts=2, prestige=7, col=dict(sats=2005, debris=1995, travel=2000)),
	'LUX': dict(tier=1, budget=8, prestige=2, esa=True, col=dict(sats=2010)),
	'BRA': dict(tier=1, budget=1, prestige=2, col=dict(debris=1995, sats=2005)), 'ARG': dict(tier=1, budget=2, prestige=3, col=dict(debris=1995, sats=2010)),
	'SPR': dict(tier=1, budget=3, prestige=3, esa=True, col=dict(debris=2005, sats=2010, travel=1990)), 'HOL': dict(tier=1, budget=2, prestige=2, esa=True, col=dict(sats=2010)),
	'BEL': dict(tier=1, budget=5, prestige=2, esa=True, col=dict(sats=2010)), 'SWE': dict(tier=1, budget=2, prestige=2, esa=True, col=dict(sats=2010, debris=1995)),
	'SWI': dict(tier=1, budget=3, prestige=2, esa=True, col=dict(sats=2010)), 'NRY': dict(tier=1, budget=3, prestige=2, esa=True, col=dict(sats=2010, debris=1995)),
	'DEN': dict(tier=1, budget=1, prestige=2, esa=True, col=dict(sats=2010)), 'FIN': dict(tier=1, budget=2, prestige=2, esa=True, col=dict(sats=2010)),
	'AUS': dict(tier=1, budget=2, prestige=1, esa=True, col=dict(sats=2005)), 'IRE': dict(tier=1, budget=1, prestige=1, esa=True, col=dict(sats=2005)),
	'POR': dict(tier=1, budget=1, prestige=1, esa=True, col=dict(sats=2005)), 'POL': dict(tier=1, budget=1, prestige=1, esa=True, col=dict(sats=2005)),
	'CZE': dict(tier=1, budget=2, prestige=1, esa=True, col=dict(sats=2005)), 'ROM': dict(tier=1, budget=2, prestige=1, esa=True, col=dict(sats=2005)),
	'GRE': dict(tier=1, budget=1, prestige=1, esa=True), 'HUN': dict(tier=1, budget=1, prestige=1, esa=True), 'EST': dict(tier=1, budget=1, prestige=1, esa=True, col=dict(sats=2005)),
	'AST': dict(tier=1, budget=1, prestige=2, col=dict(debris=2000, sats=2005)), 'KAZ': dict(tier=1, budget=3, astronauts=1, prestige=2, col=dict(sats=2005)),
	'TUR': dict(tier=1, budget=1, prestige=2, col=dict(debris=1995, sats=2005)), 'TAI': dict(tier=1, budget=1, prestige=2, col=dict(debris=1995, sats=2010)),
	'PAK': dict(tier=1, budget=1, prestige=1, col=dict(sats=2000)), 'IND': dict(tier=1, budget=1, prestige=1, col=dict(sats=2005)),
	'SAF': dict(tier=1, budget=1, prestige=1, col=dict(sats=2005)), 'SAU': dict(tier=1, budget=2, prestige=2, col=dict(sats=2005)), 'NIG': dict(tier=1, budget=1, prestige=1, col=dict(sats=2000)),
	'MEX': dict(tier=1, budget=1, prestige=1), 'EGY': dict(tier=1, budget=1, prestige=1), 'ALG': dict(tier=1, budget=1, prestige=1, col=dict(sats=2005)),
	'VIE': dict(tier=1, budget=1, prestige=1, col=dict(sats=2000)), 'SIA': dict(tier=1, budget=1, prestige=1, col=dict(sats=2000)), 'MAY': dict(tier=1, budget=1, prestige=1),
	'PHI': dict(tier=1, budget=1, prestige=1), 'SIN': dict(tier=1, budget=1, prestige=1, col=dict(sats=2010)), 'BLR': dict(tier=1, budget=1, prestige=1), 'AZE': dict(tier=1, budget=2, prestige=1),
	'VEN': dict(tier=1, budget=1, prestige=1), 'BOL': dict(tier=1, budget=1, prestige=1), 'PAR': dict(tier=1, budget=1, prestige=0),
}


def write_notes(C, TAGS, LAW, DOC, VARIANT, DESIGN_CHANGES):
	groups = collections.OrderedDict()
	for t in TAGS: groups.setdefault((C[t].mil, C[t].civ), []).append(t)
	n = ['# Notas del inicio de 2020: investigaciones, agencias y niveles de Estado\n',
		'Generado por `herramientas/make_2020_tech.py`. Es material para pasar a CLAUDE.md, COMPATIBILIDAD.md, `revisar_logs.pl` y las historias cuando termine la otra sesión. Sin probar en el juego.\n',
		'## 1. Proyectos especiales (ya sumados a `history/countries`)\n',
		'La tabla está en `herramientas/proyectos_2020.py`. `make_scenario_2020.py` los escribe en el bloque `2020.8.17` y `make_2020_tech.py` da sus tecnologías y espíritus; correr los dos en ese orden al cambiarla. '
		'Quedan afuera los que solo habilitan piezas (superportaviones, antitorpedos, drones navales y terrestres) y el tren maglev (MD le da +30 % de crecimiento de productividad, demasiado para las líneas cortas que existían).\n',
		'| País | Proyectos |', '|---|---|']
	for t, p in PROJECTS_2020.items(): n.append(f'| {t} | {", ".join("`" + x + "`" for x in p)} |')
	n += ['\n## 2. Fila para la tabla de sistemas de CLAUDE.md\n',
		f'| **Inicio de 2020: investigaciones, agencias y niveles** | Solo con `mdr_start_2020`; corre una vez (`mdr_2020_tech_done`). Le suma a los {len(TAGS)} países de 2020 lo que les falta respecto de su historia de 2000: '
		f'tecnologías por área (tabla `LEVELS`: año militar, año civil y excepciones), doctrinas, {sum(len(v) for v in VARIANT.values())} diseños de MD, {len(AGENCY)} agencias de inteligencia ({len(AGENCY_NAME)} nuevas), corrupción (índice 2020), gasto militar (SIPRI), reclutamiento, '
		'oficiales, salud, educación, alfabetización y agencias espaciales (niveles, presupuesto, 7 miembros nuevos de la ESA y 5 cosmódromos). El generador comprueba requisitos, excluyentes, DLC y proyectos, y no escribe nada si algo falla. '
		'`set_technology` no corre `on_research_complete`: los efectos que importan (fertilizantes, tierras raras, uranio, lanzadores de misiles, microchips, refinería) se llaman a mano detrás de `NOT = { has_tech }`, así no se duplican con `mdr_country_init`. '
		'Tecnologías, doctrinas, diseños y agencias van en el bloque `2020.8.17` de cada historia (entre las marcas `BEGIN/END make_2020_tech.py`, sin tocarlas a mano), porque si las crea un script el juego muestra el aviso; `historia_2020_tech.json` guarda esas líneas para que `make_scenario_2020.py` no las pierda. '
		'Lo espacial corre el primer día, porque `mdr_space_start` escribe antes los valores de 2000. Diagnóstico: `MDR 2020 TEC OK / FALLA / FIN` al empezar y a los 30 días. Sin probar en el juego | '
		'`herramientas/make_2020_tech.py` (tablas) genera el bloque de las historias, `historia_2020_tech.json`, `mdr_2020_tech.txt`, `mdr_2020_intel.txt` y `on_actions/mdr_2020_tech_on_actions.txt` (no editar a mano); pendientes en `herramientas/notas_2020_tech.md` |\n',
		'En "Después de cada actualización de MD", paso 2: correr `python herramientas/make_2020_tech.py` después de `make_scenario_2020.py`.\n',
		'## 3. Para COMPATIBILIDAD.md\n',
		'- No reemplaza ningún archivo de MD. Depende de los nombres de: `common/technologies/*`, `common/intelligence_agency_upgrades`, `common/doctrines`, ideas de `AA_corruption_laws.txt`, `AA_law_budget.txt` y `AA_law_military_ideas.txt`, '
		'logos `GFX_intelligence_agency_logo_*`, y de los efectos `add_missile_building_level`, `md_tech_microchip_production_*_effect`, `md_tech_composite_production_*_effect`, `calculate_cyber_capability`, `EDU_update_education_idea_DYNMOD`, marca `MD_skip_treasury_cost` y arreglo `global.cyber_capable_nations`.',
		'- Prueba tras actualizar: correr el generador (se detiene si algo cambió de nombre) y mirar `MDR 2020 TEC FIN: 0 fallas` en un inicio de 2020.\n',
		'## 4. Para `revisar_logs.pl`\n',
		'Después del bloque `2020 start` (usa las mismas `@tail` y `@out`), sumar:\n', '```perl', '# Inicio de 2020: tecnologias, agencias y leyes (make_2020_tech.py)',
		'if (my @y = grep { /MDR 2020 TEC (OK|FALLA|FIN)/ } @tail) {', '\tmy @bad = grep { /MDR 2020 TEC FALLA/ } @y; my $ok = grep { /MDR 2020 TEC OK/ } @y; my $runs = grep { /MDR 2020 TEC FIN/ } @y;', '\ts/^\\[[^\\]]*\\]\\[[^\\]]*\\]:\\s*// for @bad;',
		'\tpush @out, "== Inicio de 2020, tecnologias y agencias: $runs controles, $ok paises bien, ".scalar(@bad)." fallas", (map { "  $_" } @bad), \'\';', '}', '```',
		f'Lo normal son {2 * len(TAGS)} líneas OK (dos pasadas; menos si un país desapareció) y dos FIN con 0 fallas. Los patrones `MDR 2020 OK`, `FALLA` y `FIN` que ya existen no se pisan: estas líneas llevan `TEC` en el medio.\n',
		'## 5. Niveles por grupo\n', 'Año de la tecnología más nueva. Del nivel 2000 para abajo, las armas pesadas van cinco años más atrás que la infantería. Las excepciones por área están en `LEVELS`.\n',
		'| Militar | Civil | Países |', '|---|---|---|']
	for (m, c), ts in sorted(groups.items(), reverse=True): n.append(f'| {m} | {c} | {" ".join(ts)} |')
	n += ['\n## 6. Diseños\n', 'Las tecnologías nuevas habilitan sobre todo piezas: los cascos y fuselajes de casi todos los países son los mismos de 2000 (el casco de tanque de 1995 sigue hasta 2020), así que sus diseños siguen sirviendo. '
		'La IA además arma los suyos con `common/ai_equipment` de MD y experiencia. Solo se crearon diseños donde el casco o fuselaje es nuevo, copiados de MD:\n']
	for t, vs in VARIANT.items():
		for dlc, name, _ in vs:
			ch = DESIGN_CHANGES.get((t, name)); n.append(f'- {t}: {name}' + (f' (piezas posteriores a 2020 cambiadas: {", ".join("`" + x + "`" for x in ch)})' if ch else ''))
	n.append('- Sin diseño propio en MD, los arma la IA o el jugador: J-20, Type 075 Yushen, Borei-A, KSS-III.\n')
	n += ['## 7. Datos aproximados\n',
		'- Los años por área son una estimación por país, no un inventario: miden lo que el país **sabía fabricar** en 2020, no lo que tenía desplegado ni lo que compró.',
		'- Corrupción: índice 2020 de memoria (±1 punto), pasado a los 10 niveles de MD con una escala medida contra 2000, tope de 2 escalones.',
		'- Gasto militar: SIPRI 2019-2020 redondeado, tope de 2 escalones. Se paga con el PIB calculado para 2000: puede apretar presupuestos chicos.',
		'- Salud y educación: un escalón más solo donde hubo una reforma grande conocida. Alfabetización: UNESCO 2018-2021, aproximada, y nunca baja.',
		'- Mejoras de agencia: criterio propio según capacidad conocida; no hay dato público.',
		'- Presupuestos espaciales, astronautas y prestigio: órdenes de magnitud.\n',
		'## 8. Dudoso: no se tocó\n',
		'- **Satélites en órbita:** MD ya pone en 2000 una flota de tamaño actual (791 de EE. UU., varios con tecnología de 2005). Sumar más la duplicaría.',
		'- **Estaciones de internet** (edificio): subirlas suma productividad y gasto fijo sobre un PIB de 2000. Conviene hacerlo con la fase del PIB.',
		'- **Organizaciones terroristas:** son arreglos con índices fijos (`setup_all_orgs`); MD avisa que no se toquen. Arrancan las seis de 2000 (Al Qaeda, Boko Haram, Hizb ut-Tahrir, LRA, Jemaah Islamiyah y Abu Sayyaf); el Estado Islámico no tiene un índice propio.',
		'- **Policía, burocracia y gasto social:** no tienen un dato de 2020 que se traduzca a sus niveles sin inventar.',
		'- **Japón:** MD bloquea sus doctrinas aérea y naval por el artículo 9; solo recibe la terrestre.',
		'- **Ley de intervención exterior:** depende de la política; queda para la otra sesión.',
		'- **SOV `mbt_tech_3`, USA `mbt_tech_3`:** el T-14 y el tanque siguiente eran prototipos. **BLR** no tiene energía nuclear: Ostrovets arrancó en noviembre de 2020.',
		f'- Leyes que la historia de MD no define: {", ".join(t for t in TAGS if any(o is None for o, _ in LAW[t])) or "ninguna"} (se agregaron).\n']
	return '\n'.join(n)

# ================================================================ GENERADOR

problems = []
def bad(t): problems.append(t)

# ---------------------------------------------------------------- reading
TOK = re.compile(r'"(?:[^"\\]|\\.)*"|#[^\n]*|[{}]|[<>=!]+|[^\s{}=<>!"#]+')
def rd(f): return open(f, encoding='utf-8-sig', errors='replace').read()
def parse(text):
	T = [x for x in TOK.findall(text) if x[0] != '#']; i = 0
	def block():
		nonlocal i
		out = []
		while i < len(T) and T[i] != '}':
			k = T[i]; i += 1
			if k == '{':
				out.append((None, block())); i += 1; continue
			if i < len(T) and T[i][0] in '=<>!':
				i += 1
				if T[i] == '{':
					i += 1; v = block(); i += 1
				else:
					v = T[i]; i += 1
				out.append((k, v))
			else: out.append((k, None))
		return out
	return block()
def files(pattern):
	d = {}
	for base in (MD, MOD):
		for f in glob.glob(os.path.join(base, pattern)): d[os.path.basename(f)] = f
	return d
def get(b, k, default=None):
	for a, v in b or []:
		if a == k: return v
	return default
def alls(b, k): return [v for a, v in b if a == k]

TECH = {}
for name, f in sorted(files('common/technologies/*.txt').items()):
	for k, v in parse(rd(f)):
		if k == 'technologies':
			for a, b in v:
				if a and a[0] != '@' and isinstance(b, list): TECH[a] = (name, b)
PROJECTS = {k for f in files('common/special_projects/projects/*.txt').values() for k, v in parse(rd(f)) if isinstance(v, list)}
PARENTS = collections.defaultdict(list); SUBOF = {}
for t, (f, b) in TECH.items():
	for p in alls(b, 'path'): PARENTS[get(p, 'leads_to_tech')].append(t)
	for s, _ in get(b, 'sub_technologies', []): SUBOF[s] = t
XOR = {t: {a for x in alls(b, 'XOR') + alls(b, 'xor') for a, _ in x} for t, (f, b) in TECH.items()}

def year(t):
	y = get(TECH[t][1], 'start_year')
	if y: return int(y)
	return year(SUBOF[t]) if t in SUBOF else None

# Owners at the start of 2020, from the state files (our 2020.8.17 blocks included).
OWNER = {}
for f in files('history/states/*.txt').values():
	s = get(parse(rd(f)), 'state'); h = get(s, 'history', []); o = get(h, 'owner')
	for d, v in h:
		if d and re.fullmatch(r'\d+\.\d+\.\d+', d) and get(v, 'owner'): o = get(v, 'owner')
	OWNER[int(get(s, 'id'))] = o
TAGS = sorted(set(OWNER.values()) - {None})
# Our own lines inside the history files (written below) do not count as something the country already had.
BEGIN, END = '\t# BEGIN make_2020_tech.py', '\t# END make_2020_tech.py'
OWN = re.compile(re.escape(BEGIN) + r'.*?' + re.escape(END) + r'[^\n]*\n', re.S)
HISTFILE = {n[:3]: f for n, f in files('history/countries/*.txt').items()}
HIST = {n: alive(OWN.sub('', rd(f))) for n, f in HISTFILE.items()}
class Country: pass
C = {}
for tag in TAGS:
	c = C[tag] = Country(); text = re.sub(r'#[^\n]*', '', HIST[tag])
	c.tree = parse(text)
	c.projects = set(re.findall(r'complete_special_project\s*=\s*sp:(\w+)', text))
	c.agency = 'create_intelligence_agency' in text
	c.upgrades = collections.Counter(re.findall(r'\bupgrade_intelligence_agency\s*=\s*(\w+)', text))
	c.words = set(re.findall(r'(?<![\w=])\w+', text))
	c.text = text
	# What the submod's own start-up gives on top (mdr_wheat.txt, mdr_ammo.txt); the effects below are guarded, so order does not matter.

# ---------------------------------------------------------------- areas
def area(t):
	f = TECH[t][0]
	if t in SUBOF: return area(SUBOF[t])
	r = AREA_RULES.get(f)
	if r is None: return None
	for pat, a in r:
		if re.match(pat, t): return a
	return None
def cond(t):
	"""DLC branch the technology belongs to; '' = always."""
	f = TECH[t][0]
	if re.match(r'ICBM|NIRBM', t): return 'NUK'
	if f.startswith('NSB_') or t.startswith('nsb_') or t == 'helo_ops_tech': return 'NSB'
	if f in ('armor.txt', 'artillery.txt', 'anti_air.txt') or f == 'helicopter_techs.txt': return '!NSB'
	if f == 'BBA_aircraft.txt': return 'BBA'
	if f in ('fixed_wing.txt', 'bombers.txt'): return '!BBA'
	if f in ('ballistic_missiles.txt', 'cruise_missiles.txt', 'missile_defense.txt'): return 'GOT'
	if f == 'non_got_missiles.txt': return '!GOT'
	if re.match(r'(de|en)cryption_', t): return '!LAR'
	return ''
IMPLIES = {'NUK': {'', 'GOT', 'NUK'}}
def gate(t):
	"""Special projects a technology needs. None = not reachable by research alone (focus, doctrine, never)."""
	a = str(get(TECH[t][1], 'allow') or '')
	g = set(re.findall(r'sp:(sp_\w+)', a))
	if not g and a and "('always', 'yes')" not in a and 'has_completed_space_program' not in a and 'mdr_space_tier' not in a: return None
	for pat, p in EXTRA_GATE:
		if re.fullmatch(pat, t): g = g | {p}
	return g
AREA = {t: area(t) for t in TECH}
# What a country already has: a technology counts only if its history gives it in EVERY DLC combination where that technology exists.
# (Some histories give satellites or towed guns inside a DLC branch, and without that DLC the country would be left with a hole.)
DLCS = ['No Step Back', 'By Blood Alone', 'Gotterdammerung', 'La Resistance']
def holds(limit, D):
	for k, v in limit or []:
		if k == 'has_dlc': x = v.strip('"') in D or v.strip('"') not in DLCS
		elif k == 'NOT': x = not any(holds([q], D) for q in v)
		elif k == 'OR': x = any(holds([q], D) for q in v)
		elif k == 'AND': x = holds(v, D)
		else: x = 'date' not in k or True
		if not x: return False
	return True
def history(b, D, own):
	for k, v in b:
		if k == 'set_technology': own |= {a for a, x in v if a != 'popup' and x == '1'}
		elif k == 'if' or (k and re.fullmatch(r'\d+\.\d+\.\d+', k)):
			if holds(get(v, 'limit'), D): history([x for x in v if x[0] != 'else'], D, own)
			else:
				for q in alls(v, 'else'): history(q, D, own)
COND_DLC = {'NSB': (0, True), '!NSB': (0, False), 'BBA': (1, True), '!BBA': (1, False), 'GOT': (2, True), '!GOT': (2, False), 'NUK': (2, True), '!LAR': (3, False)}
COMBOS = [{d for i, d in enumerate(DLCS) if n >> i & 1} for n in range(16)]
for tag in TAGS:
	runs = []
	for D in COMBOS:
		own = set(); history(C[tag].tree, D, own); runs.append((D, own))
	C[tag].had = set()
	for t in set().union(*(o for _, o in runs)):
		if t not in TECH: continue
		i = COND_DLC.get(cond(t))
		if all(t in o for D, o in runs if i is None or (DLCS[i[0]] in D) == i[1]): C[tag].had.add(t)
for f in sorted({f for f, _ in TECH.values()}):
	if f not in AREA_RULES and f not in AREA_IGNORED: bad(f'archivo de tecnologias sin clasificar: {f}')
for t in TECH:
	if AREA[t] == 'sin' : bad(f'tecnologia sin area: {t}')

def needs(t):
	"""(list of alternatives, set of all required)"""
	dep = {a for d in alls(TECH[t][1], 'dependencies') for a, _ in d}
	alt = list(PARENTS.get(t, []))
	if t in SUBOF: dep = dep | {SUBOF[t]}
	return alt, dep

def reachable(t, projects, had, stack=()):
	if t in had: return True
	if t in stack: return False
	if t in EXCLUDED or (AREA[t] is None) or (year(t) or 0) > 2020: return False
	g = gate(t)
	if g is None or not g <= projects: return False
	alt, dep = needs(t); s = stack + (t,)
	return all(reachable(d, projects, had, s) for d in dep) and (not alt or any(reachable(a, projects, had, s) for a in alt))
def close(t, projects, have, new):
	if t in have or t in new: return
	new.add(t); alt, dep = needs(t)
	for d in dep: close(d, projects, have, new)
	if alt and not any(a in have or a in new for a in alt):
		ok = sorted((a for a in alt if reachable(a, projects, have | new)), key=lambda a: (year(a) or 0, a))
		close(ok[0], projects, have, new)

LEVEL = {}
for line in LEVELS.strip().splitlines():
	line = line.split('#')[0].split()
	if not line: continue
	tag, mil, civ = line[0], int(line[1]), int(line[2])
	if tag in LEVEL: bad(f'{tag} dos veces en LEVELS')
	if tag not in C: bad(f'{tag} no existe en 2020'); continue
	lv = {a: mil for a in MIL_AREAS}; lv.update({a: civ for a in CIV_AREAS})
	# Heavy weapons lag behind the infantry kit wherever there is no big arms industry.
	for a in HEAVY: lv[a] = mil if mil >= 2005 else mil - 5
	lv['sam'] = min(mil, 2005); lv['drone'] = {2020: 2020, 2015: 2005, 2010: 2005, 2005: 1995}.get(mil)
	lv['net'] = {2020: 2020, 2015: 2015, 2010: 2015, 2005: 2010, 2000: 2010, 1995: 2005, 1990: 2000}[civ]
	lv['gen'] = civ - 5; lv['ai'] = 2020 if civ == 2020 else civ - 10 if civ >= 2005 else None; lv['green'] = civ - 5
	# Advanced materials, 3D printing and grid batteries: behind the rest outside the leading economies.
	lv['nano'] = civ if civ >= 2015 else civ - 5 if civ == 2010 else civ - 15; lv['battery'] = civ if civ >= 2010 else None
	lv['chips'] = lv['comp'] = min(civ, 2005); lv['nucp'] = min(civ, 2005)
	if any(re.match(r'COMSAT|SPYSAT', t) for t in C[tag].had): lv['sat'] = min(civ, 2005)
	for kv in line[3:]:
		a, v = kv.split('=')
		if a not in MIL_AREAS + CIV_AREAS + OTHER_AREAS: bad(f'{tag}: area {a} desconocida')
		lv[a] = int(v)
	LEVEL[tag] = lv; C[tag].mil, C[tag].civ = mil, civ
for tag in TAGS:
	if tag not in LEVEL: bad(f'{tag} existe en 2020 y no esta en LEVELS')
for tag, ps in PROJECTS_2020.items():
	if tag not in C: bad(f'PROJECTS_2020: {tag} no existe en 2020')
	for p in ps:
		if p not in PROJECTS: bad(f'PROJECTS_2020: {p} no existe')
	if tag in C and not set(ps) <= C[tag].projects: print(f'aviso: a la historia de {tag} le falta {sorted(set(ps) - C[tag].projects)}: correr antes make_scenario_2020.py')
for tag, ts in ALSO.items():
	for t in ts:
		if t not in TECH: bad(f'ALSO: {tag}: la tecnologia {t} no existe')
if problems: sys.exit('ERROR\n' + '\n'.join(problems))

for tag in TAGS:
	c = C[tag]; lv = LEVEL[tag]; c.allproj = c.projects | set(PROJECTS_2020.get(tag, ()))
	want = set()
	for t in TECH:
		a = AREA[t]; y = year(t)
		if not a or a not in lv or lv[a] is None or y is None or y > lv[a] or t in EXCLUDED: continue
		if a in AREA_PROJECT and AREA_PROJECT[a] not in c.allproj: continue
		if any(re.fullmatch(p, t) for p in NOT_FOR.get(tag, ())): continue
		want.add(t)
	want |= set(ALSO.get(tag, ()))
	new = set(); c.dropped = set()
	for t in sorted(want, key=lambda t: (year(t) or 0, t)):
		if t not in TECH: bad(f'{tag}: {t} no existe'); continue
		if reachable(t, c.allproj, c.had): close(t, c.allproj, c.had, new)
		elif t in ALSO.get(tag, ()): bad(f'{tag}: {t} pedida a mano y no alcanzable')
		else: c.dropped.add(t)
	# Subtechnologies travel with their parent.
	for s, p in SUBOF.items():
		if (p in new or p in c.had) and s not in c.had and s not in EXCLUDED and (year(s) or 0) <= 2020: new.add(s)
	# Holes in Millennium Dawn's own list (a technology without the one before it) are filled when nothing blocks them.
	for t in sorted(c.had):
		if t not in TECH or AREA[t] is None: continue
		alt, dep = needs(t)
		if (alt and not any(a in c.had or a in new for a in alt)) or not dep <= (c.had | new):
			for d in list(dep) + ([] if any(a in c.had or a in new for a in alt) else alt[:1]):
				if d not in c.had and reachable(d, c.allproj, c.had): close(d, c.allproj, c.had, new)
	c.new = new - c.had

# ---------------------------------------------------------------- checks
def check(tag):
	c = C[tag]; have = c.had | c.new
	for t in c.new:
		if t not in TECH: bad(f'{tag}: tecnologia {t} no existe'); continue
		if (year(t) or 0) > 2020: bad(f'{tag}: {t} es posterior a 2020')
		alt, dep = needs(t); ct = cond(t); ok = IMPLIES.get(ct, {'', ct})
		for d in dep:
			if d not in have: bad(f'{tag}: a {t} le falta {d}')
			elif cond(d) not in ok: bad(f'{tag}: {t} ({ct}) pide {d}, de otro DLC ({cond(d)})')
		if alt and not any(a in have for a in alt): bad(f'{tag}: a {t} le falta una de {alt}')
		if gate(t) is None or not gate(t) <= c.allproj: bad(f'{tag}: {t} exige {gate(t)}')
		for x in XOR.get(t, ()):
			if x in have: bad(f'{tag}: {t} y {x} se excluyen')
for tag in TAGS: check(tag)

# ---------------------------------------------------------------- effects that Millennium Dawn runs when a research ends (set_technology does not)
def strip(b):
	"""The block without tooltips and logs, and without conditions that only wrap them or answer to a focus or a law."""
	out = []
	for k, v in b:
		if k in ('custom_effect_tooltip', 'log', 'limit'): continue
		if k in ('if', 'else', 'else_if', 'hidden_effect'):
			if re.search('has_completed_focus|non_nuclear_power', str(v)): continue
			v = strip(v)
			if v: out.append((k, v))
			continue
		out.append((k, v))
	return out
def on_complete(t):
	"""Script to run by hand, '' when there is nothing to do."""
	if t in COMPLETE: return COMPLETE[t]
	b = strip(get(TECH[t][1], 'on_research_complete') or []); s = []
	for k, v in b:
		if v == 'yes' and k in SAFE_COMPLETE: s.append(f'{k} = yes')
		elif k == 'modify_building_resources': s.append('modify_building_resources = { ' + ' '.join(f'{a} = {x}' for a, x in v) + ' }')
		else: bad(f'{t}: on_research_complete sin tratar: {k} {v}')
	return ' '.join(s)

LIMIT = {'NSB': 'has_dlc = "No Step Back"', '!NSB': 'NOT = { has_dlc = "No Step Back" }', 'BBA': 'has_dlc = "By Blood Alone"',
	'!BBA': 'NOT = { has_dlc = "By Blood Alone" }', 'GOT': 'has_dlc = "Gotterdammerung"', '!GOT': 'NOT = { has_dlc = "Gotterdammerung" }',
	'!LAR': 'NOT = { has_dlc = "La Resistance" }',
	'NUK': 'has_dlc = "Gotterdammerung" NOT = { has_game_rule = { rule = rule_nuclear_weapons option = disabled } }'}
ORDER = ['', 'NSB', '!NSB', 'BBA', '!BBA', 'GOT', '!GOT', 'NUK', '!LAR']
def leaves(ts):
	"""Last technology of each chain: enough to check the whole chain."""
	used = set()
	for t in ts:
		alt, dep = needs(t); used |= set(alt) | dep
	return sorted(t for t in ts if t not in used)

# ---------------------------------------------------------------- doctrines
GRAND = {}; SUBD = {}
for f in files('common/doctrines/grand_doctrines/*.txt').values():
	for k, v in parse(rd(f)):
		if isinstance(v, list) and get(v, 'folder'): GRAND[k] = (get(v, 'folder'), [x for x, _ in get(v, 'tracks', [])])
for base in (MD,):
	for f in glob.glob(os.path.join(base, 'common/doctrines/subdoctrines/*/*.txt')):
		for k, v in parse(rd(f)):
			if isinstance(v, list) and get(v, 'track'): SUBD[k] = get(v, 'track')
for name, (grand, subs, mastery) in DOCTRINES.items():
	if grand not in GRAND: bad(f'doctrina {grand} no existe'); continue
	free = list(GRAND[grand][1])
	for s in subs:
		if s not in SUBD: bad(f'subdoctrina {s} no existe'); continue
		if SUBD[s] not in free: bad(f'{name}: {s} no entra en {grand}'); continue
		free.remove(SUBD[s])
	if len(set(subs)) != len(subs): bad(f'{name}: subdoctrina repetida')
DOC = {}
for name, tags in DOCTRINE_OF.items():
	folder = GRAND[DOCTRINES[name][0]][0]
	for tag in tags.split():
		if tag not in C: bad(f'doctrina {name}: {tag} no existe en 2020'); continue
		if folder in DOC.setdefault(tag, {}): bad(f'{tag}: dos doctrinas de {folder}')
		DOC[tag][folder] = name
for tag in TAGS:
	d = DOC.setdefault(tag, {})
	if 'land' not in d: d['land'] = 'land_poor' if C[tag].mil < 2005 else 'land_common'
	if 'air' not in d and tag not in NO_DOCTRINE and 'sp_aircraft_project' in C[tag].allproj and C[tag].mil >= 2000: d['air'] = 'air_common'
	if 'naval' not in d and tag not in NO_DOCTRINE and 'sp_naval_vessel_project' in C[tag].allproj and C[tag].mil >= 2000: d['naval'] = 'naval_common'

# ---------------------------------------------------------------- agencies
UP = {}; UPNEED = {}
t_up = parse(rd(files('common/intelligence_agency_upgrades/*.txt')['intelligence_agency_upgrades.txt']))
for br, v in t_up:
	for k, b in v:
		if k and k.startswith('upgrade_') and isinstance(b, list):
			UP[k] = len(alls(b, 'level')); s = str(get(b, 'available') or '')
			UPNEED[k] = (set(re.findall(r"'has_done_agency_upgrade', '(\w+)'", s)), set(re.findall(r"'has_tech', '(\w+)'", s)))
LOGOS = set(re.findall(r'GFX_intelligence_agency_logo_\w+', ' '.join(rd(f) for f in files('interface/*.gfx').values())))
def upgrades(tag):
	want = collections.Counter(C[tag].upgrades); base, extra = AGENCY[tag]
	for src in (AGENCY_TIER[base], extra):
		for k, n in src.items():
			k = 'upgrade_' + k
			if k not in UP: bad(f'mejora {k} no existe'); continue
			if n > UP[k]: bad(f'{tag}: {k} {n} pasa del maximo {UP[k]}')
			want[k] = max(want[k], n)
	out = []; done = collections.Counter(C[tag].upgrades); have = C[tag].had | C[tag].new
	todo = [k for k in UP if want[k] > done[k]]
	while todo:
		k = next((k for k in todo if all(done[n] for n in UPNEED[k][0])), None)
		if k is None: bad(f'{tag}: requisitos de agencia sin cumplir {todo}'); break
		for t in UPNEED[k][1]:
			if t not in have: bad(f'{tag}: {k} exige {t}')
		out += [k] * (want[k] - done[k]); done[k] = want[k]; todo.remove(k)
	C[tag].agency_total = sum(want.values()); C[tag].agency_want = want
	return out
for tag in AGENCY:
	if tag not in C: bad(f'agencia: {tag} no existe en 2020')
	elif not C[tag].agency and tag not in AGENCY_NAME: bad(f'agencia: {tag} no tiene en MD y le falta nombre')
for tag, (n, logo) in AGENCY_NAME.items():
	if 'GFX_intelligence_agency_logo_' + logo not in LOGOS: bad(f'{tag}: logo {logo} no existe')
	if tag in C and C[tag].agency: bad(f'{tag} ya tiene agencia en su historia')
for tag in TAGS:
	if C[tag].agency and tag not in AGENCY: bad(f'{tag} tiene agencia en MD y falta en AGENCY')

# ---------------------------------------------------------------- laws
IDEAS = {k for f in files('common/ideas/*.txt').values() for k in re.findall(r'^\t\t(\w+)\s*=\s*\{', rd(f), re.M)}
DEFENCE = [f'defence_{i:02d}' for i in range(10)]; CORR = [f'corruption_level_{i:02d}' for i in range(1, 11)]
HEALTH = [f'health_{i:02d}' for i in range(1, 7)]; EDU = [f'edu_{i:02d}' for i in range(1, 6)]
DRAFT = ['no_military', 'volunteer_army', 'partial_draft_army', 'draft_army']; WOMEN = ['no_women_in_military', 'volunteer_women', 'drafted_women']
OFFICER = ['officer_baptism_by_fire', 'officer_basic_training', 'officer_advanced_training', 'officer_military_school', 'officer_military_academy', 'officer_international_education']
LAW_GROUPS = [DEFENCE, CORR, HEALTH, EDU, DRAFT, WOMEN, OFFICER]
for x in DEFENCE + CORR + HEALTH + EDU + DRAFT + WOMEN + OFFICER + ['mdr_space_esa', 'nuclear_energy', 'non_nuclear_power'] + list(PROJECT_EFFECTS.values()):
	if x not in IDEAS: bad(f'idea {x} no existe')
def now(tag, group):
	"""Law of 2000 in the history file (None when there is none or the file has several)."""
	x = [g for g in group if g in C[tag].words]
	return x[0] if len(x) == 1 else None
def step(v, table):
	for lim, r in table:
		if v < lim: return r
def laws(tag):
	out = []
	def put(group, new, limit=None):
		old = now(tag, group)
		if old is None:
			if limit is None and not any(g in C[tag].words for g in group): out.append((None, group[new]))   # Millennium Dawn forgot the law of this country
			else: C[tag].unknown.append(group[0])
			return
		i, j = group.index(old), new
		if limit: j = max(i - limit, min(i + limit, j))
		j = max(0, min(len(group) - 1, j))
		if j != i: out.append((old, group[j]))
	if tag in CPI: put(CORR, step(CPI[tag], CPI_STEPS) - 1, 2)
	if tag in MILEX: put(DEFENCE, step(MILEX[tag], MILEX_STEPS))
	if tag in CONSCRIPTION: put(DRAFT, CONSCRIPTION[tag])
	if tag in WOMEN_2020: put(WOMEN, WOMEN_2020[tag])
	if tag in OFFICERS and now(tag, OFFICER): put(OFFICER, max(OFFICERS[tag], OFFICER.index(now(tag, OFFICER) or OFFICER[0])))
	if tag in HEALTH_UP: put(HEALTH, HEALTH.index(now(tag, HEALTH) or 'health_01') + HEALTH_UP[tag])
	if tag in EDU_UP: put(EDU, EDU.index(now(tag, EDU) or 'edu_01') + EDU_UP[tag])
	return out
for d in (CPI, MILEX, CONSCRIPTION, WOMEN_2020, OFFICERS, HEALTH_UP, EDU_UP, LITERACY, SPACE):
	for tag in d:
		if tag not in C: bad(f'{tag} no existe en 2020 (tabla de leyes o espacio)')

# ---------------------------------------------------------------- space
SPT = {t for t in TECH if t.startswith('mdr_sp_')}
def space_chain(tag):
	x = SPACE[tag]; out = ['mdr_sp_foundations']
	for col, y in x.get('col', {}).items():
		if col not in SPACE_COLUMNS: bad(f'{tag}: columna espacial {col}'); continue
		for t in SPACE_COLUMNS[col]:
			if t not in SPT: bad(f'{t} no existe'); continue
			if year(t) <= min(y, 2020): out.append(t)
	have = set(out)
	for t in out:
		alt, dep = needs(t)
		if t != 'mdr_sp_foundations' and not any(a in have for a in alt): bad(f'{tag}: a {t} le falta {alt}')
	return out
sp_text = rd(os.path.join(MOD, 'common/scripted_effects/mdr_space_program.txt'))
for tag, x in SPACE.items():
	for f in x.get('done', '').split():
		if f'mdr_sa_{f}_done' not in sp_text: bad(f'{tag}: marca espacial {f} no existe')

# ---------------------------------------------------------------- designs: blocks of Millennium Dawn, copied as they are
def balanced(text, i):
	d = 1
	while d: d += (text[i] == '{') - (text[i] == '}'); i += 1
	return i
MODTECH = collections.defaultdict(set)
for t, (f, b) in TECH.items():
	for k in ('enable_equipment_modules', 'enable_equipments'):
		for x in alls(b, k):
			for a, _ in x: MODTECH[a].add(t)
VARIANT = {}; DESIGN_CHANGES = {}
for tag, src, name, kind in DESIGNS:
	f = os.path.join(MD, src); text = rd(f); hit = None
	for m in re.finditer(r'create_equipment_variant\s*=\s*\{', text):
		e = balanced(text, m.end()); blk = text[m.end():e - 1]
		if f'"{name}"' in blk and re.search(r'type\s*=\s*' + kind + r'\b', blk): hit = blk; break
	if not hit: bad(f'disenio {name} ({kind}) no esta en {src}'); continue
	if f'"{name}"' in C[tag].text: bad(f'{tag} ya tiene el disenio {name}'); continue
	b = parse(hit); have = C[tag].had | C[tag].new; miss = []; changed = []
	base = re.sub(r'(small|medium|large)_plane_\w+?_airframe', r'\1_plane_airframe', kind)   # role airframes are copies the engine makes of the plain one
	if not (MODTECH.get(kind) or MODTECH.get(base, set())) & have: miss.append(kind)
	mods = get(b, 'modules', [])
	for i, (slot, x) in enumerate(mods):
		# A piece from after 2020 is changed for the newest one of the same family the country has.
		y = x
		while MODTECH.get(y) and not MODTECH[y] & have:
			m = re.fullmatch(r'(.*?)(\d+)', y)
			if not m or int(m[2]) < 2 or not MODTECH.get(f'{m[1]}{int(m[2]) - 1}'): miss.append(x); break
			y = f'{m[1]}{int(m[2]) - 1}'
		else:
			if y != x: mods[i] = (slot, y); changed.append(f'{x} -> {y}')
	if changed: DESIGN_CHANGES[(tag, name)] = sorted(set(changed))
	if miss: bad(f'{tag}: el disenio {name} usa piezas sin investigar: {[(x, sorted(MODTECH[x])[:3]) for x in miss]}')
	dlc = 'By Blood Alone' if 'plane' in kind else 'No Step Back' if 'tank' in kind else 'Man the Guns' if '_hull_' in kind else None
	def fmt(b, ind):
		s = ''
		for k, v in b:
			s += '\t' * ind + (f'{k} = {{\n' + fmt(v, ind + 1) + '\t' * ind + '}\n' if isinstance(v, list) else f'{k} = {v}\n')
		return s
	VARIANT.setdefault(tag, []).append((dlc, name, '\t\tcreate_equipment_variant = {\n' + fmt([p for p in b if p[0] != 'obsolete'], 3) + '\t\t}\n'))

# ---------------------------------------------------------------- writing
def wrap(names, ind, per=9):
	names = sorted(names); s = ''
	for i in range(0, len(names), per): s += '\t' * ind + ' '.join(f'{n} = 1' for n in names[i:i + per]) + '\n'
	return s
out = ['''# GENERATED by herramientas/make_2020_tech.py: do not edit by hand.
# Technologies, doctrines, designs and space agencies of the 17 August 2020 start. Millennium Dawn's 2000 history also applies to that start,
# so each country only gets what it still lacks. Nothing here runs in the 2000 start (mdr_start_2020, mdr_2020_tech_on_actions.txt).
# set_technology does not run on_research_complete, so the effects of those blocks that matter are called here, each one guarded by has_tech.

mdr_2020_tech_all = {
''']
for tag in TAGS: out.append(f'\tif = {{ limit = {{ country_exists = {tag} }} {tag} = {{ mdr_2020_tech_{tag} = yes }} }}\n')
out.append('}\n')
checks = {}
for tag in TAGS:
	c = C[tag]; h = ''; s = f'\nmdr_2020_tech_{tag} = {{ # {len(c.new)} technologies with the history\n'
	groups = collections.defaultdict(set); special = collections.defaultdict(list)
	for t in c.new:
		if t in SPT: continue
		fx = on_complete(t)
		(special[cond(t)].append((year(t) or 0, t, fx)) if fx else groups[cond(t)].add(t))
	for k in ORDER:
		if groups[k]:
			ind = 1
			if k: h += f'\tif = {{ limit = {{ {LIMIT[k]} }}\n'; ind = 2
			h += '\t' * ind + 'set_technology = {\n' + wrap(groups[k], ind + 1) + '\t' * (ind + 1) + 'popup = no\n' + '\t' * ind + '}\n' + ('\t}\n' if k else '')
		if special[k]:
			ind = 1
			if k: s += f'\tif = {{ limit = {{ {LIMIT[k]} }}\n'; ind = 2
			for _, t, fx in sorted(special[k]):
				give = '' if t in GIVES_ITSELF else f'set_technology = {{ {t} = 1 popup = no }} '
				s += '\t' * ind + f'if = {{ limit = {{ NOT = {{ has_tech = {t} }} }} {give}{fx} }}\n'
			if k: s += '\t}\n'
	for folder in ('land', 'equipment', 'air', 'naval'):
		if folder in DOC[tag]:
			grand, subs, mastery = DOCTRINES[DOC[tag][folder]]
			if f'set_grand_doctrine = {grand}' not in c.text: h += f'\tset_grand_doctrine = {grand}\n'
			for x in subs:
				if f'set_sub_doctrine = {x}' not in c.text: h += f'\tset_sub_doctrine = {x}\n'
				if mastery: h += f'\tadd_mastery = {{ amount = {mastery} sub_doctrine = {x} }}\n'
	for p in PROJECTS_2020.get(tag, ()):
		x = PROJECT_EFFECTS.get(p)
		if x: s += f'\tif = {{ limit = {{ NOT = {{ has_idea = {x} }} }} add_ideas = {x} }}\n'
	if 'sp_nuclear_energy' in PROJECTS_2020.get(tag, ()): s += '\tif = { limit = { NOT = { has_idea = nuclear_energy } NOT = { has_idea = non_nuclear_power } } add_ideas = nuclear_energy }\n'
	for dlc, name, blk in VARIANT.get(tag, []):
		h += (f'\tif = {{ limit = {{ has_dlc = "{dlc}" }}\n' if dlc else '\tif = { limit = { always = yes }\n') + blk + '\t}\n'
	s += '}\n'
	c.history = h
	out.append(s)
	checks[tag] = {k: leaves([t for t in c.new if t not in SPT and cond(t) == k]) for k in ORDER}

out.append('''
# Space agencies. Runs on the first day, after mdr_country_init has written the levels of 2000 (mdr_space_start).
mdr_2020_space_all = {
	set_global_flag = mdr_space_hist_per
	set_global_flag = mdr_space_hist_uae
	set_global_flag = mdr_space_hist_ast
	set_global_flag = mdr_space_hist_tur
''')
for tag in SPACE: out.append(f'\tif = {{ limit = {{ country_exists = {tag} }} {tag} = {{ mdr_2020_space_{tag} = yes }} }}\n')
out.append('\tmdr_space_sites_refresh = yes\n}\n')
for tag, x in SPACE.items():
	s = f'\nmdr_2020_space_{tag} = {{\n\tif = {{ limit = {{ check_variable = {{ mdr_space_tier = 0 }} }} mdr_space_found = yes }}\n'
	s += '\tset_technology = { ' + ' '.join(f'{t} = 1' for t in space_chain(tag)) + ' popup = no }\n'
	s += f'\tset_variable = {{ mdr_space_tier = {x["tier"]} }}\n\tset_variable = {{ mdr_space_hq = {x["tier"]} }}\n\tset_variable = {{ mdr_space_budget = {x["budget"]} }}\n'
	for k in ('scientists', 'engineers', 'astronauts', 'prestige'):
		if k in x: s += f'\tset_variable = {{ mdr_space_{k} = {x[k]} }}\n'
	for f in x.get('done', '').split(): s += f'\tset_country_flag = mdr_sa_{f}_done\n'
	if x.get('esa'): s += '\tif = { limit = { NOT = { has_idea = mdr_space_esa } } add_ideas = mdr_space_esa }\n'
	for state, n, what in x.get('sites', []):
		if OWNER.get(state) != tag: bad(f'{tag}: el estado {state} no es suyo')
		s += f'\t{state} = {{ if = {{ limit = {{ is_controlled_by = {tag} }} add_building_construction = {{ type = mdr_spaceport level = {n} instant_build = yes }} }} }} # {what}\n'
	s += '\tmdr_space_refresh = yes\n\tmdr_space_claim_past_goals = yes\n}\n'
	out.append(s)

# ---- intel file
it = ['''# GENERATED by herramientas/make_2020_tech.py: do not edit by hand.
# Cyber power and state levels (corruption, military spending, conscription, health, education, literacy) of the 17 August 2020 start.
# Only what differs from the 2000 history. Nothing here runs in the 2000 start.
''']
for tag in AGENCY:
	ups = upgrades(tag); C[tag].newups = ups
	if not ups and tag not in AGENCY_NAME: continue
	s = f'\tif = {{ limit = {{ has_dlc = "La Resistance" }}\n'
	if tag in AGENCY_NAME:
		n, logo = AGENCY_NAME[tag]
		s += f'\t\tcreate_intelligence_agency = {{ name = "{n}" icon = GFX_intelligence_agency_logo_{logo} }}\n'
	if ups:
		s += '\t\t# Upgrades of the last twenty years were paid long ago: no charge and no change of opinion.\n\t\tset_country_flag = MD_skip_treasury_cost\n'
		s += '\t\tif = { limit = { has_idea = intelligence_community } set_variable = { mdr_2020_ic = intelligence_community_opinion } }\n'
		for u in ups: s += f'\t\tupgrade_intelligence_agency = {u}\n'
		s += '\t\tif = { limit = { has_idea = intelligence_community } set_variable = { intelligence_community_opinion = mdr_2020_ic } clear_variable = mdr_2020_ic }\n'
		s += '\t\tclr_country_flag = MD_skip_treasury_cost\n'
	C[tag].history += s + '\t}\n'
it.append('''
# First day: cyber power is read from the agency upgrades, and the AI looks for its rivals in this list.
mdr_2020_cyber_refresh = {
	every_country = {
		limit = { OR = { has_done_agency_upgrade = upgrade_establish_cyber_operations_division NOT = { has_dlc = "La Resistance" } } }
		if = { limit = { has_done_agency_upgrade = upgrade_establish_cyber_operations_division NOT = { is_in_array = { global.cyber_capable_nations = THIS } } }
			add_to_array = { global.cyber_capable_nations = THIS }
		}
		calculate_cyber_capability = yes
	}
}
''')
LAW = {}
for tag in TAGS:
	C[tag].unknown = []; LAW[tag] = laws(tag)
it.append('\nmdr_2020_laws_all = {\n')
lawtags = [t for t in TAGS if LAW[t] or t in LITERACY]
for tag in lawtags:
	for i, _ in enumerate([0]): it.append(f'\tif = {{ limit = {{ country_exists = {tag} }} {tag} = {{ mdr_2020_laws_{tag} = yes }} }}\n')
it.append('}\n')
for tag in lawtags:
	s = f'\nmdr_2020_laws_{tag} = {{\n'
	for old, new in LAW[tag]:
		if old is None:
			s += f'\tif = {{ limit = {{ NOT = {{ has_idea = {new} }} }} add_ideas = {new} }}\n'; continue
		# The focuses completed at the start may already have moved the law, so every other level of the group is looked at.
		group = next(g for g in LAW_GROUPS if new in g); word = 'if'
		for g in group:
			if g == new: continue
			s += f'\t{word} = {{ limit = {{ has_idea = {g} }} swap_ideas = {{ remove_idea = {g} add_idea = {new} }} }}\n'; word = 'else_if'
	if tag in LITERACY:
		m = re.search(r'literacy_rate\s*=\s*([\d.]+)', C[tag].text)
		if not m: bad(f'{tag}: sin literacy_rate en la historia')
		elif LITERACY[tag] > float(m[1]):
			s += f'\tif = {{ limit = {{ has_variable = literacy_rate check_variable = {{ literacy_rate < {LITERACY[tag]} }} }}\n\t\tset_variable = {{ literacy_rate = {LITERACY[tag]} }}\n\t\tEDU_update_education_idea_DYNMOD = yes\n\t}}\n'
	it.append(s + '}\n')

# ---- diagnosis
d = ['''
# Diagnosis (rule "Modo diagnostico" only): MDR 2020 TEC OK / FALLA per country at the start and 30 days later, then one FIN line with the total.
# Only the last technology of each chain is looked at. Laws are checked at the start only: later the game changes them.
mdr_2020_tech_check = {
	if = { limit = { has_game_rule = { rule = mdr_rule_diagnostics option = yes } }
		set_variable = { global.mdr_2020_tec_bad = 0 }
''']
for tag in TAGS: d.append(f'\t\tif = {{ limit = {{ country_exists = {tag} }} {tag} = {{ mdr_2020_tech_check_{tag} = yes }} }}\n')
d.append('\t\tlog = "[GetDateText]: MDR 2020 TEC FIN: [?global.mdr_2020_tec_bad] fallas"\n\t}\n}\n')
for tag in TAGS:
	s = f'\nmdr_2020_tech_check_{tag} = {{\n\tset_temp_variable = {{ mdr_tec = 0 }}\n'
	def fail(limit, what): return f'\tif = {{ limit = {{ {limit} }} add_to_temp_variable = {{ mdr_tec = 1 }} log = "[GetDateText]: MDR 2020 TEC FALLA: {tag} {what}" }}\n'
	for k in ORDER:
		if checks[tag][k]:
			pre = LIMIT[k] + ' ' if k else ''
			s += fail(pre + 'NOT = { AND = { ' + ' '.join(f'has_tech = {t}' for t in checks[tag][k]) + ' } }', f'tecnologias {k or "comunes"}'.replace('!', 'sin '))
	if PROJECTS_2020.get(tag): s += fail('has_dlc = "Gotterdammerung" NOT = { AND = { ' + ' '.join(f'is_special_project_completed = sp:{p}' for p in PROJECTS_2020[tag]) + ' } }', 'proyectos especiales')
	for folder in ('land', 'air', 'naval'):
		if folder in DOC[tag]: s += fail(f'NOT = {{ has_doctrine = {DOCTRINES[DOC[tag][folder]][0]} }} NOT = {{ has_global_flag = mdr_2020_tec_late }}', f'doctrina {folder}')
	if tag in AGENCY:
		s += fail('has_dlc = "La Resistance" has_intelligence_agency = no', 'sin agencia')
		# has_done_agency_upgrade failed for every country at the start (game.log, 23 December 2026): maybe it only counts finished upgrades or is
		# refreshed later. So the failure looks only at one-level upgrades and a month later; the others are written as data.
		single = sorted(u for u, n in C[tag].agency_want.items() if n and UP[u] == 1)
		if single: s += fail('has_global_flag = mdr_2020_tec_late has_dlc = "La Resistance" NOT = { AND = { ' + ' '.join(f'has_done_agency_upgrade = {u}' for u in single) + ' } }', 'mejoras de agencia de un nivel')
		if tag in ('USA', 'SOV', 'CHI', 'ISR', 'ARG'):
			for u, n in sorted(C[tag].agency_want.items()):
				if n: s += f'\tif = {{ limit = {{ has_dlc = "La Resistance" has_done_agency_upgrade = {u} }} log = "[GetDateText]: MDR 2020 TEC DATO: {tag} {u} hecha ({n} de {UP[u]})" else = {{ log = "[GetDateText]: MDR 2020 TEC DATO: {tag} {u} no figura ({n} de {UP[u]})" }} }}\n'
			s += f'\tlog = "[GetDateText]: MDR 2020 TEC DATO: {tag} ofensiva cibernetica [?modifier@cyber_offense_power_modifier]"\n'
	if LAW[tag]: s += fail('NOT = { has_global_flag = mdr_2020_tec_late } NOT = { AND = { ' + ' '.join(f'has_idea = {n}' for _, n in LAW[tag]) + ' } }', 'leyes')
	s += f'\tif = {{ limit = {{ check_variable = {{ mdr_tec = 0 }} }} log = "[GetDateText]: MDR 2020 TEC OK: {tag}" }}\n\tadd_to_variable = {{ global.mdr_2020_tec_bad = mdr_tec }}\n}}\n'
	d.append(s)

on = '''# GENERATED by herramientas/make_2020_tech.py. Second start (17 August 2020): technologies, doctrines, agencies, laws and space programmes.
# Never runs in the 2000 start (mdr_start_2020) and runs once (global flags). The first step repeats the guarded call of mdr_on_actions.txt, so
# the map of 2020 is always ready before this, whichever file the game reads first.
on_actions = {
	on_startup = {
		effect = {
			random_country = {
				if = { limit = { mdr_start_2020 = yes NOT = { has_global_flag = mdr_2020_tech_done } }
					if = { limit = { NOT = { has_global_flag = mdr_2020_done } } mdr_scenario_2020 = yes }
					set_global_flag = mdr_2020_tech_done
					mdr_2020_tech_all = yes
					mdr_2020_laws_all = yes
					mdr_2020_tech_check = yes
					set_global_flag = { flag = mdr_2020_tec_wait days = 30 value = 1 }
					log = "[GetDateText]: MDR 2020 TEC: technologies, laws and agencies set"
				}
			}
		}
	}
	# Day one: what depends on the submod's own country start (space agencies) and the cyber list. Day 30: second check.
	on_daily_USA = {
		effect = {
			if = { limit = { has_global_flag = mdr_2020_tech_done NOT = { has_global_flag = mdr_2020_tec_late } }
				if = { limit = { NOT = { has_global_flag = mdr_2020_tec_day1 } }
					set_global_flag = mdr_2020_tec_day1
					mdr_2020_space_all = yes
					mdr_2020_cyber_refresh = yes
				}
				if = { limit = { NOT = { has_global_flag = mdr_2020_tec_wait } }
					set_global_flag = mdr_2020_tec_late
					mdr_2020_tech_check = yes
				}
			}
		}
	}
}
'''
if problems: sys.exit(f'ERROR: {len(problems)} problemas, no se escribio nada\n' + '\n'.join(problems[:60]))
def write(p, text):
	with open(os.path.join(MOD, p), 'w', encoding='utf-8', newline='\n') as f: f.write(text)
write('common/scripted_effects/mdr_2020_tech.txt', ''.join(out + d))
write('common/scripted_effects/mdr_2020_intel.txt', ''.join(it))
write('common/on_actions/mdr_2020_tech_on_actions.txt', on)
# History: agencies, doctrines, designs and technologies, as Millennium Dawn does for 2000. Made by a script on day one, the game announces them.
# At the top of the block, before the special projects: a project that finds its technology already known has nothing to announce.
block = {tag: BEGIN + ' (do not edit by hand)\n' + C[tag].history + END + '\n' for tag in TAGS}
# Lebanon has no file of ours: Millennium Dawn writes its country inside Syria's history, which is read later (see make_scenario_2020.py).
inner = ''.join('\t' + l + '\n' for l in C['LEB'].history.splitlines())
del block['LEB']
block['SYR'] = block['SYR'].replace(END, '\tLEB = {\n' + inner + '\t}\n' + END)
write('herramientas/historia_2020_tech.json', json.dumps(block, ensure_ascii=False, indent=0))
for tag in block:
	f = HISTFILE[tag]
	if not f.startswith(MOD): sys.exit(f'{tag}: su historia no esta en el mod, correr antes make_scenario_2020.py')
	with open(f, encoding='utf-8', newline='') as x: raw = x.read()
	new = OWN.sub('', raw); m = list(re.finditer(r'(?m)^2020\.8\.17 = \{\r?\n', new)); assert len(m) == 1, tag   # the 20 files of actualizar_historias.py mix line endings
	new = new[:m[0].end()] + block[tag] + new[m[0].end():]
	if new != raw:
		with open(f, 'w', encoding='utf-8', newline='') as x: x.write(new)
NOTES = write_notes(C, TAGS, LAW, DOC, VARIANT, DESIGN_CHANGES)
write('herramientas/notas_2020_tech.md', NOTES)
print(f'{len(TAGS)} paises, {sum(len(C[t].new) for t in TAGS)} tecnologias; agencias {len(AGENCY)} ({len(AGENCY_NAME)} nuevas); '
	f'leyes {sum(len(v) for v in LAW.values())}; espacio {len(SPACE)}; disenios {sum(len(v) for v in VARIANT.values())}')
if '-v' in sys.argv:
	for t in TAGS: print(t, len(C[t].had), '+', len(C[t].new), 'sin proyecto:', ' '.join(sorted(C[t].dropped))[:200])
	print({t: C[t].unknown for t in TAGS if C[t].unknown})
	for t in TAGS: print(t, ' '.join(f'{a}>{b}' for a, b in LAW[t]))

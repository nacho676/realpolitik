"""Economia del inicio del 17 de agosto de 2020: poblacion, edificios, productividad, recursos, energia y finanzas.

Lee:
  datos_economia/datos_2020.json   Banco Mundial y Our World in Data (2000, 2019 y 2020), por pais
  datos_economia/imf_debt.json     deuda publica del FMI (2019)
  datos_economia/base_2000.json    lo que el juego calcula de verdad el 1 de enero de 2000 (sacado de una partida)
  history/states                   dueños y poblacion: Millennium Dawn, pisado por nuestras copias con el bloque 2020.8.17
Escribe:
  common/scripted_effects/mdr_2020_economy_gen.txt      tablas (no editar a mano)
  herramientas/datos_economia/informe_2020.txt          por pais: objetivo, PIB antes de calibrar, factor, energia, edificios
  herramientas/datos_economia/corrida_2020.json         (solo con --registro) lo que midio el diagnostico en una partida real
Con --registro <game.log> guarda las lineas MDR 2020 ECO de esa partida: el simulador del presupuesto se ajusta con ellas.
Correr desde la carpeta del mod, despues de cada actualizacion de MD y despues de make_scenario_2020.py:
    python herramientas/make_2020_economy.py
Se detiene (sin escribir nada) si un estado, edificio, recurso o etiqueta no existe, si un nivel pasa el maximo, si un estado de la tabla no es
de ese dueño en 2020 o si el factor de calibracion queda fuera de 0,37 a 2,71. Tambien se detiene si, simulando lo que hace el juego, un pais queda sin electricidad,
con otro numero de fabricas u oficinas, con un presupuesto fuera de -9% a 7% del PIB, o si al mundo le faltan granos.
"""
import glob
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import make_real_economy as R  # noqa: E402

MOD, MD, DATA = R.MOD, R.MD, R.DATA
OUT = MOD / "common" / "scripted_effects" / "mdr_2020_economy_gen.txt"
REPORT = DATA / "informe_2020.txt"
SCALE = 0.859          # escala de MD: la misma que usa make_real_economy.py para 2000
TREASURY = 1.46        # reservas reales -> tesoro de MD, como en 2000
FMIN, FMAX = 0.37, 2.71
ERR, WARN = [], []

# --------------------------------------------------------------------------------------------------------------------- codigos
ISO = dict(R.ISO, BFA="BFA", GUB="GNB", KOS="XKX", LUX="LUX", SAO="STP", STK="KNA", STL="LCA", STV="VCT", VIE="VNM", SSU="SSD")
# Paises sin datos propios o con territorio distinto al de los datos: (PIB en miles de millones de dolares PPA de 2021, poblacion en millones).
# Todos son ESTIMACIONES. Un valor None toma el del Banco Mundial; "resto" es el total del pais de origen menos lo asignado a los demas.
EST = {
    "TAI": (1306, 23.56), "NKO": (46, 26.1), "CUB": (130, 11.18), "VEN": (168, 28.44), "ERI": (7.5, 3.29), "SSU": (11.7, 10.6),
    "LIC": (6.0, 0.039), "MNC": (7.6, 0.038), "HLS": (0.12, 0.0008),
    # Yemen (total 63 y 36,1)
    "HOU": (35, 22.1), "YEM": (28, 14.0),
    # Somalia (24,1 y 16,5)
    "SOM": (11.5, 7.6), "AIA": (1.0, 1.1), "PUN": (4.6, 3.1), "SML": (7.0, 4.7),
    # Libia (100,4 y 7,0): los pozos estan en el este y el sur
    "LBA": (62, 4.6), "HOR": (38.4, 2.4),
    # Siria (100,3 y 20,8)
    "SYR": (70, 13.0), "ROJ": (13.5, 2.9), "NUS": (9.3, 3.1), "FSA": (6.0, 1.5),
    # Irak (565,9 y 42,1)
    "IRQ": (483, 36.8), "KUR": (83, 5.4),
    # Ucrania: el Banco Mundial ya excluye Crimea, y desde 2014 el PIB excluye el Donbas ocupado
    "UKR": (None, 40.5), "DPR": (12.4, 2.25), "LPR": (6.5, 1.43),
    # Georgia, Moldavia y Chipre: las cifras oficiales ya excluyen estos territorios
    "ABK": (1.9, 0.245), "SOO": (0.35, 0.054), "PMR": (4.2, 0.469), "NCY": (8.9, 0.36), "CYP": (None, 0.888),
    "PAL": (24.0, 2.76), "HAM": (5.4, 2.05), "SHA": (0.5, 0.18), "NKR": (1.4, 0.149),
    "TAL": (0.4, 0.215),
}
# Etiquetas que se reparten la poblacion y el PIB de un pais segun su poblacion de 2000 y un factor de ingreso propio.
SHARE = {
    "BRM": {"BRM": 1.0, "KAC": 0.70, "KAR": 0.55, "SHN": 0.80, "WAA": 0.90},
    "LEB": {"LEB": 1.0, "HEZ": 0.75},
}
ADD = {"SOV": (27.0, 2.4)}   # Crimea y Sebastopol, que las cifras de Rusia del Banco Mundial no traen
SUB = {"AZE": (0.0, 0.149)}  # Nagorno Karabaj, contado en Azerbaiyan
PARENT = {"HOU": "YEM", "HOR": "LBA", "ROJ": "SYR", "NUS": "SYR", "FSA": "SYR", "DPR": "UKR", "LPR": "UKR", "TIM": "IND", "KUR": "IRQ",
          "SSU": "SUD", "KOS": "SER"}

# --------------------------------------------------------------------------------------------------------------------- finanzas
DEBT_MANUAL = {"CUB": 52, "NKO": 9, "SYR": 61, "YEM": 76, "HOU": 23, "LBA": 34, "HOR": 41, "DPR": 4, "LPR": 4, "ROJ": 3, "NUS": 3, "FSA": 3,
               "KUR": 37, "AIA": 3, "SML": 7, "PUN": 11, "ABK": 14, "SOO": 9, "PMR": 27, "NKR": 23, "NCY": 53, "HAM": 31, "HEZ": 8, "SHA": 3,
               "KAC": 3, "KAR": 3, "SHN": 3, "WAA": 3, "TAL": 3, "MNC": 4, "LIC": 1, "HLS": 6, "PAL": 34, "AFG": 6, "ERI": 189, "SOM": 87}
RES_MANUAL = {"TAI": 488.7, "VEN": 6.4, "CUB": 9.3, "NKO": 3.4, "SYR": 0.6, "HOU": 0.4, "YEM": 0.9, "LBA": 61.0, "HOR": 7.3, "KUR": 2.1, "IRQ": 52.3,
              "PER": 89.0, "ERI": 0.2, "SSU": 0.1, "ROJ": 0.3, "NUS": 0.1, "FSA": 0.1, "DPR": 0.2, "LPR": 0.1, "LEB": 26.0, "HEZ": 0.7, "ABK": 0.1,
              "SOO": 0.03, "PMR": 0.4, "NCY": 1.7, "TAL": 0.2, "AFG": 9.0, "SML": 0.2, "PUN": 0.05, "SOM": 0.1, "AIA": 0.1, "PAL": 0.6, "HAM": 0.1,
              "KAC": 0.1, "KAR": 0.05, "SHN": 0.05, "WAA": 0.3, "MNC": 5.1, "LIC": 7.0, "HLS": 1.7, "TIM": 19.6, "UZB": 32.0, "ARG": 43.2}
# Tasa de interes que paga de verdad cada deuda a mediados de 2020. El resto sale de INTEREST().
INT_MANUAL = {"JAP": 0.8, "ITA": 2.2, "GRE": 1.6, "POR": 1.7, "SPR": 1.6, "USA": 1.7, "ENG": 1.4, "FRA": 1.1, "BEL": 1.3, "CHI": 3.1, "ARG": 11.7, "LEB": 17.3,
              "VEN": 23.9, "TUR": 10.9, "EGY": 10.4, "NIG": 9.8, "BRA": 6.7, "RAJ": 6.9, "PAK": 10.2, "UKR": 10.6, "SRI": 9.8, "ZAM": 14.6, "AGL": 11.3,
              "SOV": 5.7, "SAF": 8.1, "MEX": 6.3, "PER": 14.3, "SUD": 16.2, "ZIM": 17.1, "SYR": 16.7, "ECU": 10.8, "COS": 8.6, "GAH": 11.9, "KEN": 8.9,
              "MOZ": 10.1, "IRQ": 7.6, "BLR": 7.9, "MON": 8.4, "ERI": 6.4, "SIN": 1.3, "SUR": 14.1, "NCY": 8.8, "BHR": 6.4, "JAM": 6.2}
# Tasa de los bancos centrales, agosto de 2020 (MD acepta de 0 a 30).
CB = {"USA": .25, "JAP": 0, "ENG": .1, "CHI": 3.85, "RAJ": 4, "BRA": 2, "SOV": 4.25, "TUR": 8.25, "ARG": 30, "MEX": 4.5, "SAF": 3.5, "IND": 4, "KOR": .5, "AST": .25,
      "CAN": .25, "SWI": 0, "SWE": 0, "NRY": 0, "DEN": 0, "POL": .1, "CZE": .25, "HUN": .6, "ROM": 1.5, "BUL": 0, "CRO": .05, "UKR": 6, "KAZ": 9, "EGY": 9.25,
      "NIG": 12.5, "GAH": 14.5, "KEN": 7, "PAK": 7, "BAN": 4.75, "SRI": 4.5, "VIE": 4.5, "SIA": .5, "MAY": 1.75, "PHI": 2.25, "SIN": .1, "CHL": .5, "COL": 2.25,
      "PRU": .25, "URG": 4.5, "PAR": .75, "BOL": 4, "ECU": 8, "VEN": 30, "PER": 18, "SAU": 1, "UAE": 1.5, "QAT": 2.5, "KUW": 1.5, "BHR": 1, "OMA": .5, "ISR": .1,
      "NZL": .25, "ICE": 1, "GEO": 8, "ARM": 4.5, "AZE": 6.75, "UZB": 15, "BLR": 7.75, "MLV": 3, "MON": 9, "ZAM": 8, "ZIM": 30, "AGL": 15.5, "ETH": 7, "UGA": 7,
      "TNZ": 5, "MOZ": 10.25, "DRC": 18.5, "SIE": 14, "LIB": 25, "YEM": 27, "HOU": 27, "LEB": 10, "SYR": 9, "SUD": 16, "JAM": .5, "DOM": 3.5, "COS": .75, "GUA": 1.75,
      "HON": 3, "HAI": 10, "MOR": 1.5, "TUN": 6.75, "ALG": 3, "JOR": 2.5, "IRQ": 4, "TAI": 1.13, "HKG": .5, "MLW": 13.5, "BOT": 4.25, "NAM": 4, "RWA": 4.5, "SER": 1.25,
      "ALB": .5, "FYR": 1.5, "KYR": 5, "TAJ": 10.75, "TRK": 5, "NEP": 3, "CUB": 2.25, "GAM": 10, "DPR": 4.25, "LPR": 4.25, "ABK": 4.25, "SOO": 4.25, "NCY": 8.25, "FSA": 8.25}
EURO = "AUS BEL FIN FRA GER HOL IRE ITA LUX POR SPR GRE SLV MLT CYP SLO EST LAT LIT".split()
EU_NEW = "CYP CZE EST HUN LAT LIT MLT POL SLO SLV BUL ROM CRO".split()
EURO_NEW = "GRE SLV MLT CYP SLO EST LAT LIT".split()
CPI = {"VEN": 95, "ZIM": 95, "SUD": 95, "LEB": 84.3, "SYR": 95, "ARG": 42.0, "PER": 36.5, "YEM": 21.7, "HOU": 21.7, "TAI": -.2, "CUB": 3.1, "NKO": 2.9, "ERI": 4.8,
       "UZB": 12.9, "TRK": 6.1, "LBA": 1.5, "HOR": 5.6, "ROJ": 71, "NUS": 47, "FSA": 38, "SSU": 24.0, "SOM": 4.3, "AFG": 5.6}   # tope de 95% para que se pueda jugar
# Ciclo economico: por defecto sale del crecimiento medio de 2013 a 2019; estos son los que no encajan con ese promedio.
CYCLE = {"VEN": "depression", "LEB": "depression", "SYR": "depression", "YEM": "depression", "HOU": "depression", "ZIM": "recession", "ARG": "recession", "PER": "recession",
         "ECU": "recession", "SAF": "stagnation", "ITA": "stagnation", "JAP": "stagnation", "BRA": "stagnation", "MEX": "stagnation", "LBA": "recession",
         "HOR": "recession", "SUD": "recession", "NKO": "stagnation", "CUB": "recession", "AGL": "recession", "ZAM": "recession", "SSU": "recession", "DPR": "recession",
         "LPR": "recession", "ROJ": "stagnation", "NUS": "depression", "FSA": "recession", "ERI": "stagnation", "HKG": "recession", "HAM": "recession",
         "TAI": "stable_growth", "KUR": "stagnation", "UKR": "stable_growth", "GER": "stable_growth", "SOV": "stagnation", "HEZ": "depression", "NIC": "recession",
         "TRI": "recession", "IRQ": "stagnation", "NIG": "stagnation", "USA": "stable_growth", "LUX": "stable_growth"}
TRADE = {"NKO": "mdr_isolated_economy", "PER": "semi_consumption_economy", "SYR": "semi_consumption_economy", "VEN": "semi_consumption_economy", "CUB": "semi_consumption_economy",
         "VIE": "export_economy", "CHI": "export_economy", "RAJ": "mixed_economy", "SIN": "globalized_trade_economy", "HKG": "globalized_trade_economy",
         "HOL": "globalized_trade_economy", "IRE": "globalized_trade_economy", "GER": "export_economy", "KOR": "export_economy", "TAI": "export_economy", "SOV": "export_economy",
         "KAZ": "export_economy", "MEX": "export_economy", "POL": "export_economy", "CZE": "export_economy"}
# Fondos soberanos a mediados de 2020, en miles de millones de dolares (misma medida que mdr_economy_start).
FUNDS = {"NRY": 1050, "UAE": 1050, "KUW": 530, "SIN": 690, "QAT": 295, "SAU": 360, "HKG": 540, "KAZ": 58, "AZE": 43, "BRU": 39, "SOV": 177, "PER": 61, "KOR": 157, "AST": 113,
         "CHL": 19, "BOT": 4.9, "NZL": 29, "TIM": 18}
TARGET_BALANCE = {"USA": -3.1, "CHI": -1.9, "JAP": -2.2, "SAU": -2.9, "ARG": -3.4, "VEN": -4.3, "LEB": -4.1, "BRA": -3.3, "RAJ": -3.1, "ITA": -1.7, "FRA": -2.3, "ENG": -2.2,
                  "GER": 0.6, "SWI": 0.7, "NRY": 1.1, "SIN": 1.2, "SOV": 0.7, "KOR": 0.6, "HOL": 0.6, "DEN": 0.7, "SWE": 0.4, "TAI": 0.3, "PER": -2.6, "PAK": -3.2, "EGY": -3.1,
                  "SYR": -3.3, "NKO": -0.9}

# Multinacionales: presencia de 2020 donde cambio respecto de 2000 (empresa: pais nivel; 0 = se fue). Las nacidas despues de 2000 las activa mdr_mnc_births.
MNC = {"exxonmobil": "VEN 0; NRY 0; QAT 4; KAZ 3; GUY 2; IRQ 2; PAP 3", "shell": "OMA 4; NRY 1; AST 3; BRA 3; KAZ 2; QAT 2", "bp": "VEN 0; COL 0; OMA 2; IRQ 2; TRI 3", "total": "KAZ 2; UAE 2; LBA 1; BRM 1",
       "chevron": "VEN 1; IND 2; AST 4", "eni": "VEN 1; LBA 3; EGY 5; MOZ 1", "repsol": "ARG 0; VEN 1; LBA 1; BRA 1", "lukoil": "UZB 3; IRQ 2; KAZ 2", "angloamerican": "NAM 0; ZAM 0; VEN 0; BRA 2; PRU 1",
       "glencore": "DRC 3; KAZ 3; AST 3", "freeport": "IND 3; PRU 3; CHL 1", "cogema": "NGR 3; KAZ 3; CAN 3", "cameco": "KAZ 2; USA 1", "toyota": "AST 1; CHI 4; SIA 4; IND 3; MEX 2",
       "volkswagen": "CHI 5; MEX 4; SLO 3", "gm": "GER 0; ENG 0; AST 0; CHI 5; CAN 2; MEX 4; KOR 2; BRA 3", "walmart": "GER 0; BRA 0; CHI 3; MEX 5; RAJ 2; CHL 2", "intel": "PHI 0; COS 1; IRE 4; ISR 5; VIE 2",
       "samsung": "VIE 5; CHI 2; RAJ 3; BRA 2; MEX 2", "foxconn": "CHI 5; VIE 1; RAJ 2; CZE 2; BRA 1", "nokia": "CHI 1; HUN 1; RAJ 1; MEX 0; KOR 0", "petrochina": "SUD 2; KAZ 3; VEN 2; IRQ 3; BRM 1",
       "gazprom": "UKR 1; GER 4; TUR 3; SER 2; ARM 2", "petrobras": "AGL 0; NIG 0; ARG 1; BOL 2", "siemens": "CHI 4", "nestle": "CHI 3"}
MNC_NAT = {"repsol": "ARG 3"}   # YPF, estatal desde 2012

# --------------------------------------------------------------------------------------------------------------------- edificios
CAP = dict(industrial_complex=50, offices=50, arms_factory=35, dockyard=20, agriculture_district=10, microchip_plant=5, composite_plant=5, synthetic_refinery=2,
           nuclear_reactor=20, renewable_energy_infra=20, fossil_powerplant=20, internet_station=11, infrastructure=6, rail_terminal=5, air_base=10, radar_station=6,
           anti_air_building=5, fuel_silo=5, enrichment_facility=1, mdr_cropland=10, mdr_uranium_mine=6, mdr_rare_earth_complex=10, mdr_desalination_plant=1,
           mdr_recycling_plant=3, mdr_regional_university=2, mdr_electric_arc_furnace=2, mdr_data_center=5, mdr_smart_grid_center=1, mdr_early_warning_center=1,
           mdr_oil_well=5, mdr_iron_mine=5, mdr_aluminium_mine=5, mdr_tungsten_mine=5, naval_base=10, mdr_fishing_port=1)
SHARED = """industrial_complex arms_factory dockyard synthetic_refinery offices agriculture_district microchip_plant composite_plant stronghold_network naval_headquarters
energy_infrastructure industrial_infrastructure mdr_electric_arc_furnace mdr_data_center mdr_smart_grid_center""".split()
SLOTS = [1, 4, 8, 10, 14, 18, 22, 26, 29, 33, 36, 40, 43, 47, 51, 55, 57, 61, 65]
MAXSLOTS = 104

# Fabricas militares y astilleros de 2020 (total del pais). El resto crece segun el gasto militar real.
MIL = {"CHI": 86, "USA": 66, "SOV": 49, "RAJ": 63, "KOR": 23, "TUR": 31, "ISR": 7, "PAK": 16, "SAU": 14, "UAE": 10, "PER": 17, "NKO": 7, "UKR": 9, "JAP": 16, "GER": 11,
       "FRA": 13, "ENG": 12, "ITA": 8, "SPR": 6, "POL": 7, "BRA": 14, "EGY": 7, "VIE": 4, "IND": 8, "SIN": 2, "TAI": 6, "BLR": None, "SYR": 1, "LBA": 1, "DPR": 1, "LPR": 1,
       "SWE": 4, "AST": 7, "CAN": 6, "ALG": 5, "VEN": 1, "ARG": 3, "SAF": 4, "AZE": 2, "GRE": 4, "ROM": 4, "SER": 4, "CZE": 3, "IRQ": 4}
DOCK = {"CHI": 47, "KOR": 29, "JAP": 17, "USA": 45, "SOV": 32, "RAJ": 12, "TUR": 9, "GER": 14, "FRA": 20, "ENG": 15, "ITA": 16, "SPR": 12, "HOL": 13, "NRY": 11, "SWE": 6,
        "DEN": 3, "TAI": 5, "SIN": 4, "VIE": 4, "IND": 6, "BRA": 4, "UKR": 2, "POL": 1, "PHI": 3, "GRE": 6, "AST": 3, "PER": 3, "PAK": 2, "BAN": 2, "HKG": 1, "FIN": 1, "POR": 7,
        "UAE": 1, "EGY": 2, "NKO": 2, "HOR": 0, "LBA": 0}
# Microchips, compuestos y otros con lugar propio: (etiqueta, estado, nivel final).
FIXED = {
    "microchip_plant": """TAI 1155 5; TAI 598 4; TAI 1156 4; TAI 599 2; TAI 1157 4; KOR 604 5; KOR 606 4; KOR 605 3; KOR 607 1; CHI 1096 3; CHI 540 3; CHI 541 2; CHI 536 2;
        CHI 534 2; CHI 532 3; CHI 547 2; CHI 570 1; CHI 559 1; CHI 586 1; USA 811 4; USA 800 3; USA 806 3; USA 810 2; USA 769 1; USA 772 1; USA 808 1; USA 773 1; USA 766 1;
        JAP 615 3; JAP 613 3; JAP 609 3; JAP 616 1; GER 44 2; GER 38 2; GER 45 1; GER 43 1; FRA 62 2; FRA 56 1; HOL 47 2; HOL 46 1; IRE 27 1; ISR 206 2; SIN 530 3; MAY 528 1;
        MAY 527 1; AUS 75 1; ITA 80 1; ITA 81 1; ITA 82 1; VIE 519 1; PHI 1229 1; SOV 1189 1; SOV 667 1; UKR 698 1; ENG 13 1; ENG 16 1; SWE 34 1; BLR 703 1; MEX 836 1""",
    "composite_plant": """CHI 536 2; CHI 541 2; CHI 534 1; CHI 544 2; CHI 540 1; CHI 552 1; CHI 554 1; CHI 559 1; CHI 549 1; USA 800 3; USA 811 3; USA 809 2; USA 791 2; USA 794 1;
        USA 768 1; JAP 612 2; JAP 613 2; JAP 610 1; KOR 604 1; KOR 605 2; KOR 607 1; GER 43 2; GER 38 1; FRA 60 1; FRA 63 1; FRA 959 1; ENG 15 1; ENG 16 1; SPR 91 1; SPR 93 1;
        ITA 957 1; ITA 80 1; TUR 1244 1; TUR 159 1; TAI 599 1; RAJ 467 1; RAJ 471 1; SOV 1189 1; SOV 661 1; SOV 665 1; MEX 834 1; MEX 828 1; MOR 377 1; POL 628 1; UAE 180 1; SAU 176 1""",
    "synthetic_refinery": """CHI 544 1; CHI 538 2; CHI 552 1; CHI 534 1; CHI 537 1; CHI 548 1; CHI 541 1; RAJ 987 2; RAJ 436 1; RAJ 469 1; RAJ 989 1; RAJ 467 1; SAU 174 2; SAU 932 1; SAU 178 1;
        UAE 180 2; KUW 172 2; USA 800 2; USA 797 2; USA 787 1; KOR 605 2; KOR 607 1; SIN 530 2; VIE 521 1; VIE 519 1; TUR 156 1; BRA 888 1; QAT 181 1; OMA 182 1; PER 978 1; PER 399 1;
        SOV 668 1; SOV 677 1; SOV 1067 1; TAI 599 1; TAI 1156 1; ALG 380 1; IRQ 1143 1; MAY 527 1; SIA 509 1; POL 113 1; EGY 216 1; JAP 612 1; IND 634 1""",
    "enrichment_facility": "CHI 586 1; CHI 559 1; CHI 560 1; PER 976 1; PER 1144 1; USA 803 1; BRA 883 1; RAJ 467 1; PAK 422 1; NKO 602 1; JAP 616 1; SOV 1065 1",
    "mdr_uranium_mine": """KAZ 717 6; KAZ 716 4; KAZ 718 3; KAZ 714 3; KAZ 719 2; KAZ 715 2; CAN 756 6; CAN 763 1; AST 745 4; AST 747 2; AST 746 1; NAM 282 5; NGR 1108 3; SOV 1070 2; SOV 1071 1;
        USA 789 1; USA 800 0; UZB 726 4; UKR 1090 1; CHI 562 1; CHI 592 1; CHI 556 1; RAJ 451 1; RAJ 460 1; SAF 275 1; PER 1147 1; PAK 422 1; BRA 887 1; CZE 117 0; ROM 151 0""",
    "mdr_rare_earth_complex": """CHI 556 10; CHI 562 10; CHI 586 9; CHI 585 4; CHI 560 7; CHI 534 5; CHI 537 4; CHI 574 5; CHI 572 4; CHI 544 3; CHI 578 5; USA 811 10; AST 746 7; BRM 505 2; BRM 930 3;
        KAC 496 4; RAJ 465 5; MAY 528 3; MON 596 3; SIA 509 2""",
    "mdr_desalination_plant": """ISR 204 1; ISR 206 1; SAU 932 1; AST 746 1; AST 743 1; AST 741 1; AST 745 1; AST 1221 1; ALG 386 1; ALG 387 1; ALG 384 1; EGY 213 1; SPR 969 1; SPR 86 1; SPR 92 1;
        USA 811 1; CHI 548 1; CHI 544 1; SIN 530 1; RAJ 462 1; PER 978 1; PER 1146 1; TUN 389 1; CYP 145 1; MLT 85 1; LBA 391 1; MOR 378 1; CHL 472 1; PER 401 1; HAM 209 1""",
    "mdr_recycling_plant": """GER 39 3; GER 43 2; GER 42 2; GER 38 1; JAP 615 3; JAP 612 2; JAP 613 1; KOR 604 2; KOR 605 1; HOL 46 2; BEL 50 2; AUS 76 2; SWI 74 2; SWE 34 1; DEN 4 1; DEN 6 1;
        TAI 598 1; TAI 599 1; SLV 124 1; ITA 80 2; ITA 78 1; ENG 16 1; ENG 11 1; ENG 15 1; FRA 56 1; FRA 62 1; SPR 86 1; SPR 88 1; CHI 534 2; CHI 541 1; CHI 538 1; CHI 547 1; USA 811 2; USA 769 1;
        USA 809 1; USA 778 1; CAN 763 1; CAN 754 1; AST 743 1; SIN 530 1; NRY 32 1; FIN 102 1; POL 115 1; CZE 117 1; BRA 882 1; IRE 27 1; LUX 53 1""",
    "mdr_regional_university": """USA 767 2; USA 811 2; USA 769 2; USA 800 1; USA 809 1; USA 777 1; USA 778 1; USA 771 1; USA 772 1; ENG 13 2; ENG 14 1; ENG 15 1; ENG 9 1; GER 43 1; GER 42 1; GER 45 1;
        FRA 56 1; FRA 62 1; JAP 615 1; JAP 612 1; CHI 547 2; CHI 540 2; CHI 538 1; CHI 541 1; CHI 534 1; CHI 570 1; CHI 559 1; CHI 564 1; KOR 604 2; TAI 1155 1; HKG 595 1; SIN 530 2; CAN 763 1;
        CAN 754 1; AST 743 1; AST 1221 1; RAJ 471 1; RAJ 467 1; RAJ 462 1; RAJ 431 1; SOV 652 1; SOV 644 1; SOV 680 1; SWI 72 1; SWI 74 1; HOL 46 1; BEL 50 1; SWE 34 1; DEN 4 1; ISR 204 1;
        ISR 205 1; BRA 882 1; SAU 177 1; ITA 80 1; SPR 86 1; FIN 102 1; NRY 32 1; AUS 76 1; IRE 27 1; NZL 750 1; MEX 835 1; TUR 159 1; PER 405 1; MAY 528 1; SAF 281 1; POL 114 1""",
    "mdr_electric_arc_furnace": "USA 776 2; USA 798 2; USA 794 1; ITA 80 2; TUR 158 1; TUR 156 1; SPR 88 1; KOR 606 1; SAU 174 1; PER 976 1; RAJ 987 1; MEX 832 1; EGY 214 1; GER 42 1; CHI 541 2; CHI 534 1; UAE 180 1",
    "mdr_data_center": """USA 773 5; USA 811 4; USA 800 3; USA 809 3; USA 778 2; USA 810 2; USA 792 2; USA 806 1; USA 781 1; USA 770 1; CAN 762 1; CAN 763 1; IRE 27 2; HOL 46 2; ENG 13 3; GER 41 3;
        FRA 56 2; SWE 442 1; SIN 530 2; HKG 595 1; JAP 615 3; JAP 612 1; KOR 604 2; TAI 1156 1; CHI 547 3; CHI 540 2; CHI 532 3; CHI 582 3; CHI 556 1; CHI 541 1; RAJ 471 2; RAJ 462 1; AST 1221 2;
        BRA 882 1; SOV 652 2; SOV 685 1; DEN 6 1; FIN 102 1; UAE 179 1; ISR 204 1; SAF 281 1; SPR 91 1; ITA 80 1; CHL 468 1; BEL 52 1""",
    "mdr_smart_grid_center": "DEN 4 1; GER 42 1; GER 41 1; HOL 46 1; KOR 605 1; JAP 613 1; USA 811 1; USA 800 1; CHI 541 1; CHI 540 1; ITA 80 1; SWE 34 1; SIN 530 1; AUS 76 1; EST 105 1; FIN 102 1; ENG 13 1; FRA 62 1",
    "mdr_early_warning_center": "IND 631 1; RAJ 990 1; TUR 1244 1; NZL 750 1; MEX 835 1; PRU 904 1; AST 743 1; SIA 508 1; ITA 81 1; KOR 604 1; SPR 91 1; SOV 1137 1",
}
# Bases que crecieron: aereas, radares y antiaereas (nivel final). El resto sube un nivel donde el gasto militar real se multiplico.
BASES = {
    "air_base": "SYR 189 7; CHI 531 7; CHI 592 7; CHI 589 5; CHI 537 8; QAT 181 9; UAE 180 8; RAJ 428 4; RAJ 473 8; POL 114 6; TUR 159 8; EGY 216 7; SOV 669 7; SOV 643 7; LBA 391 4; HOR 395 4; HOR 397 4",
    "radar_station": "CHI 531 4; CHI 537 5; CHI 538 4; RAJ 429 4; SOV 669 4; SOV 642 5; SOV 643 4; SOV 644 4; POL 116 2; KOR 604 5; JAP 618 4; TAI 598 5; TUR 159 3; ISR 206 4; UAE 180 4; SAU 176 4; NRY 31 4; EST 105 2; ROM 284 3",
    "anti_air_building": "CHI 531 4; CHI 537 5; CHI 540 5; CHI 547 5; SOV 669 5; SOV 642 5; SOV 652 5; SOV 643 4; SYR 186 4; SYR 189 5; PER 405 4; PER 976 4; PER 1146 4; ISR 204 5; ISR 206 4; SAU 176 5; SAU 178 3; UAE 180 4; TAI 598 5; KOR 604 5; NKO 602 5; RAJ 429 4; ROM 284 3; POL 114 3; VIE 522 3",
    "fuel_silo": "CHI 538 4; CHI 544 4; CHI 552 4; CHI 534 3; CHI 537 3; CHI 592 3; CHI 541 3; RAJ 990 3; RAJ 467 3; RAJ 989 2; USA 797 5; USA 800 5; JAP 609 3; KOR 605 4; KOR 607 3; SIN 530 4; UAE 180 3; SAU 174 4; IND 631 2; VIE 521 1; TUR 161 2; HOL 46 4; BRA 882 3; PAK 426 2; EGY 214 2; BAN 492 1; PHI 736 2; IRQ 171 2; NIG 334 1; MEX 838 2; GER 38 3",
}
# Puertos grandes nuevos: la primera base naval del estado llega a este nivel.
PORTS = {"CHI": {531: 8, 538: 9, 540: 10, 435: 9, 534: 9}, "PAK": {416: 5}, "GRE": {141: 9}, "MOR": {374: 7}, "SRI": {483: 5}, "SIN": {530: 10}, "SOV": {1140: 7},
         "DJI": {237: 6}, "SYR": {189: 6}, "IND": {631: 6}, "PAN": {868: 6}, "POL": {113: 7}, "PER": {401: 4}}
# Peso extra de un estado al repartir lo nuevo (lugares reales), y recursos que subieron en lugares concretos.
WEIGHT = {
    "renewable_energy_infra": {"CHI": {556: 6, 592: 5, 560: 5, 1072: 4, 549: 4, 588: 4, 544: 3, 558: 3}, "USA": {800: 6, 781: 5, 799: 4, 784: 4, 811: 5, 790: 2, 778: 2, 780: 2, 804: 2},
                               "GER": {37: 3, 38: 4, 1079: 3, 539: 3, 43: 2, 972: 2}, "RAJ": {462: 4, 436: 3, 984: 4, 467: 4, 469: 2}, "SPR": {970: 3, 90: 3, 944: 2, 93: 3, 968: 2},
                               "ENG": {9: 3, 437: 3, 10: 3, 14: 3}, "BRA": {889: 3, 1027: 4, 887: 3}, "DEN": {6: 4}, "FRA": {54: 2, 305: 2}, "JAP": {616: 2, 609: 2, 617: 2}, "TUR": {156: 3, 1246: 2},
                               "MEX": {837: 3, 829: 2}, "AST": {745: 3, 743: 2, 741: 2}, "CHL": {472: 4}, "MOR": {376: 4, 378: 2}, "VIE": {519: 3, 521: 2}, "CAN": {763: 3, 762: 2, 755: 2}},
    "oil": {"USA": {800: 5, 787: 6, 803: 6, 774: 9, 804: 2, 797: 2}, "CHI": {592: 3, 559: 2}, "CAN": {755: 3}, "BRA": {883: 5, 882: 3}, "SOV": {679: 3, 685: 3, 688: 3, 691: 3, 677: 2},
            "ISR": {204: 1}, "AST": {746: 4, 741: 2}, "IRQ": {171: 2}, "NRY": {30: 1, 31: 1}},
    "nuclear_reactor": {"CHI": {534: 5, 537: 5, 538: 4, 541: 3, 552: 3, 531: 1, 574: 1, 544: 1}, "RAJ": {462: 3, 432: 2, 469: 2, 467: 1}, "SOV": {1130: 1, 656: 2, 653: 2, 667: 2, 644: 2}, "KOR": {605: 5, 607: 3}},
}
# Produccion de 2020 sobre la de 2000 (USGS, World Steel, FAO; aproximada). El petroleo sale de Our World in Data (petroleo y gas).
RATIO = {
    "steel": {"CHI": 8.3, "RAJ": 3.7, "JAP": .78, "USA": .72, "SOV": 1.21, "KOR": 1.56, "TUR": 2.5, "GER": .77, "BRA": 1.13, "PER": 4.4, "TAI": 1.24, "UKR": .66, "ITA": .76, "VIE": 40, "MEX": 1.08, "SPR": .69,
              "CAN": .66, "FRA": .55, "POL": .75, "SAU": 2.6, "EGY": 2.9, "BEL": .53, "ENG": .47, "AUS": 1.19, "HOL": 1.07, "AST": .64, "IND": 3.2, "SAF": .46, "VEN": .1, "CZE": .72, "SWE": .84,
              "KAZ": .82, "ALG": 3.4, "BAN": 4, "MAY": 1.8, "PAK": 3.7, "ARG": .81, "PHI": 1.1, "SYR": .1, "DPR": .4, "ROM": .6, "SLO": .92, "FIN": .85},
    "aluminium": {"CHI": 13, "SOV": 1.12, "RAJ": 5.6, "CAN": 1.31, "UAE": 5.4, "AST": .89, "BHR": 3.0, "NRY": 1.29, "USA": .28, "ICE": 3.8, "SAU": 9, "MAY": 25, "GER": .82, "FRA": .97, "BRA": .54, "SAF": 1.07,
                  "VEN": .04, "ENG": .14, "QAT": 9, "OMA": 9, "MOZ": 10, "GUI": 4.8, "IND": 9, "PER": 3.2, "ITA": .12, "SPR": .55, "HOL": .13, "KAZ": 4, "ARG": 1.26, "EGY": 1.7, "JAM": .68, "VIE": 9, "GRE": 1.1,
                  "ROM": 1.6, "GAH": .3, "CAM": .7, "SLO": 1.3},
    "tungsten": {"CHL": 1.24, "PRU": 3.9, "CHI": 2.9, "DRC": 14, "AST": 1.06, "SOV": 1.6, "USA": .83, "ZAM": 3.4, "IND": .5, "CAN": .92, "KAZ": 1.28, "MEX": 2.0, "POL": .86, "MON": 2.6, "BOL": 1.1, "ARG": .3,
                 "PER": 2.1, "VIE": 1.6, "RWA": 1.7, "ZIM": 1.2, "PAN": 6, "SER": 1.2, "SPR": 7},
    "chromium": {"SAF": 2.0, "KAZ": 2.7, "RAJ": 1.3, "ZIM": .85, "TUR": 6, "SOV": 1.6, "DRC": 1.3, "CHI": 2.0, "CAN": 1.1, "USA": .6, "AST": 1.1, "GAH": 1.9, "SUD": 8, "FIN": 3.6, "ISR": .9, "LES": 1.4, "BOT": .7},
    "rubber": {"SIA": 1.95, "IND": 2.2, "MAY": .56, "VIE": 4.2, "CHI": 1.53, "RAJ": 1.09, "CDI": 7.8, "CBD": 8.5, "LAO": 5, "BRM": 6, "PHI": 6, "LIB": .7, "GUA": 3.3, "SRI": .9, "BRA": 2.4, "NIG": 1.36, "SOV": 1.3,
               "PAP": 1.2, "CAM": .9},
}
# Exponente que comprime las razones: en MD la demanda sale de los ejercitos, que no crecieron como la industria real.
SOFT = {"oil": 1.0, "steel": .55, "aluminium": .5, "tungsten": .6, "chromium": .6, "rubber": .6}
WORLD = {"steel": 1.42, "aluminium": 1.45, "tungsten": 1.35, "chromium": 1.35, "rubber": 1.33}   # cuanto crece la oferta mundial
MINE = {"oil": ("mdr_oil_well", 4), "steel": ("mdr_iron_mine", 5), "aluminium": ("mdr_aluminium_mine", 4), "tungsten": ("mdr_tungsten_mine", 3)}
DEPOSIT = {"oil": "mdr_oil_deposit", "steel": "mdr_iron_deposit", "aluminium": "mdr_aluminium_deposit", "tungsten": "mdr_tungsten_deposit"}


# ===================================================================================================================== lectura
def read(p):
    return re.sub(r"#.*", "", Path(p).read_text(encoding="utf-8-sig", errors="replace"))


def load_states():
    """Dueño en 2020, nombre, poblacion y recursos de cada estado; nuestras copias pisan a las de Millennium Dawn."""
    out = {}
    for root in (MD, MOD):
        for f in glob.glob(str(root / "history" / "states" / "*.txt")):
            t = read(f)
            i = int(re.search(r"\bid\s*=\s*(\d+)", t).group(1))
            own = re.findall(r"\bowner\s*=\s*(\w+)", t)
            r = re.search(r"\bresources\s*=\s*\{([^}]*)\}", t)
            port = max(re.findall(r"\b(\d+)\s*=\s*\{[^{}]*?\bnaval_base\s*=\s*(\d+)", t), key=lambda x: int(x[1]), default=None)
            out[i] = dict(name=Path(f).stem.split("-", 1)[1].strip(), owner=own[-1] if own else None, mp=int(re.search(r"\bmanpower\s*=\s*(\d+)", t).group(1)),
                          res={k: int(float(v)) for k, v in re.findall(r"(\w+)\s*=\s*([\d.]+)", r.group(1))} if r else {},
                          port=(int(port[0]), int(port[1])) if port else None)
    return out


ST = load_states()
BASE = json.loads((DATA / "base_2000.json").read_text(encoding="utf-8"))
B0 = {int(i): s for i, s in BASE["estados"].items()}
C0 = BASE["paises"]
D = json.loads((DATA / "datos_2020.json").read_text(encoding="utf-8"))["paises"]
IMF = json.loads((DATA / "imf_debt.json").read_text(encoding="utf-8"))["values"]["GGXWDG_NGDP"]
MDC = R.md_countries()
_, BY_NAME = R.wb_values("wb_gdp.json")
TAGS = set()
for f in glob.glob(str(MD / "common" / "country_tags" / "*.txt")):
    TAGS |= set(re.findall(r"^\s*(\w{3})\s*=", read(f), re.M))
BUILDINGS = set()
for f in (MOD / "common" / "buildings").glob("*.txt"):
    BUILDINGS |= set(re.findall(r"^\t(\w+)\s*=\s*\{", read(f), re.M))
RESOURCES = set()
for f in [*(MD / "common" / "resources").glob("*.txt"), *(MOD / "common" / "resources").glob("*.txt")]:
    RESOURCES |= set(re.findall(r"^\t(\w+)\s*=\s*\{", read(f), re.M))
ARABLE = set(map(int, re.findall(r"^\t\t(\d+) = \{ mdr_cropland_arable", (MOD / "common/scripted_effects/mdr_cropland_start.txt").read_text(encoding="utf-8"), re.M)))
for i, s in ST.items():
    if i not in B0:
        ERR.append(f"estado {i} {s['name']}: no esta en base_2000.json (cambio el mapa: volver a sacar la base de una partida nueva)")
    elif abs(s["mp"] - B0[i]["pop"]) > max(50, s["mp"] * .01):
        WARN.append(f"estado {i} {s['name']}: la poblacion de MD cambio ({B0[i]['pop']} -> {s['mp']})")
for b in CAP:
    if b not in BUILDINGS:
        ERR.append(f"edificio {b}: no existe")
for r in list(RATIO) + ["oil", "uranium", "wheat", "rare_earths"]:
    if r not in RESOURCES:
        ERR.append(f"recurso {r}: no existe")
OWN = defaultdict(list)
for i, s in ST.items():
    if s["owner"]:
        OWN[s["owner"]].append(i)
COUNTRIES = sorted(OWN)
for table in (EST, DEBT_MANUAL, RES_MANUAL, INT_MANUAL, CB, CPI, CYCLE, TRADE, FUNDS, TARGET_BALANCE, MIL, DOCK, PORTS):
    for t in table:
        if t not in TAGS:
            ERR.append(f"etiqueta {t}: no existe en Millennium Dawn")
        elif t not in OWN:
            WARN.append(f"etiqueta {t}: no tiene tierra en 2020, se ignora")


def iso_of(t):
    if t in ISO:
        return ISO[t]
    return None if t in R.SKIP or t not in MDC else BY_NAME.get(MDC[t][0].lower())


def dat(t, key, default=None):
    return D.get(iso_of(t) or PARENT.get(t) and iso_of(PARENT[t]) or "", {}).get(key, default)


# --------------------------------------------------------------------------------------------------------------------- objetivos
TARGET, POP, EST_TAGS = {}, {}, set()
for t in COUNTRIES:
    d = D.get(iso_of(t) or "", {})
    g, p = d.get("gdp2019"), d.get("pop2020")
    if t in EST:
        g, p = EST[t][0] or g, EST[t][1] or p
        EST_TAGS.add(t)
    for table, sign in ((ADD, 1), (SUB, -1)):
        if t in table:
            g, p = g + sign * table[t][0], p + sign * table[t][1]
    TARGET[t], POP[t] = g, p
for main, parts in SHARE.items():
    g, p = TARGET[main], POP[main]
    pop0 = {t: sum(ST[i]["mp"] for i in OWN[t]) for t in parts}
    tot = sum(pop0.values())
    w = sum(pop0[t] * k for t, k in parts.items())
    for t, k in parts.items():
        POP[t], TARGET[t] = p * pop0[t] / tot, g * pop0[t] * k / w
        EST_TAGS.add(t)
for t in COUNTRIES:
    if not TARGET[t] or not POP[t]:
        ERR.append(f"{t} ({MDC.get(t, ('?',))[0]}): sin PIB o poblacion de 2020; agregarlo a EST")
        TARGET[t], POP[t] = TARGET[t] or 1, POP[t] or .1
    TARGET[t] *= SCALE
POPS = {}   # poblacion final de cada estado
for t in COUNTRIES:
    tot = sum(ST[i]["mp"] for i in OWN[t])
    for i in OWN[t]:
        POPS[i] = ST[i]["mp"] if B0[i]["pop"] < 1000 else round(ST[i]["mp"] * POP[t] * 1e6 / tot)

# --------------------------------------------------------------------------------------------------------------------- PIB de MD
WRATE = dict(nuclear_reactor=.115, fossil_powerplant=.0075, renewable_energy_infra=.0225, arms_factory=.0188, dockyard=.0188)
WGDP = dict(agriculture_district=.075, mdr_cropland=.0075, microchip_plant=.0375, composite_plant=.0375, synthetic_refinery=.184)
OWNB = dict(mdr_desalination_plant=(12.6, .42), mdr_recycling_plant=(9.8, .47), mdr_regional_university=(52.7, 1.9), mdr_electric_arc_furnace=(21.4, 3.9), mdr_data_center=(16.8, 9.4),
            mdr_smart_grid_center=(8.4, .78), mdr_uranium_mine=(12.4, .5), mdr_rare_earth_complex=(11.8, 1.5), mdr_oil_well=(17.3, .7), mdr_iron_mine=(18.6, .5), mdr_aluminium_mine=(16.2, .6),
            mdr_tungsten_mine=(14.4, .6))
GDEF = dict(industrial_complex=17.5, offices=50, arms_factory=1.5, dockyard=1.5, agriculture_district=4, mdr_cropland=1.25, microchip_plant=32, composite_plant=28, synthetic_refinery=10)
PCT = dict(industrial_complex="civil_fac_percent", offices="office_fac_percent", arms_factory="military_factory_total_percent", dockyard="naval_factory_total_percent",
           agriculture_district="agriculture_district_fac_percent", microchip_plant="microchip_plant_percent", composite_plant="composite_plant_percent",
           synthetic_refinery="synthetic_refinery_percent")
HGDP = {1: .10, 2: .20, 3: .35, 4: .50, 5: .65, 6: .80}


def wf_gdpc(g):
    return max(-.3, .1 - .001 * g)


def tag_base(t):
    return C0.get(t) or C0.get(PARENT.get(t, ""), {})


def levels0(states):
    n = defaultdict(int)
    for i in states:
        for b, l in B0[i]["b"].items():
            n[b] += l
    return n


def coefs(t):
    """Lo que rinde cada edificio en ese pais, sacado de la partida real de 2000 (ideas y leyes incluidas)."""
    c, v = {}, tag_base(t)
    own = [i for i, s in B0.items() if s["owner"] == (t if t in C0 else PARENT.get(t))]
    n = levels0(own)
    pf = max(v.get("overall_productivity", 1000), 100) / 1000
    raw = v.get("gdp_total", 0) / (v.get("mdr_gdp_calib") or 1) / pf
    for b, d in GDEF.items():
        c[b] = d
        if b in PCT and raw and n[b] > 1 and v.get(PCT[b]):
            c[b] = min(max(v[PCT[b]] * raw / n[b], d * .6), d * 1.9)
    if raw and v.get("mdr_cropland_gdp") and n["mdr_cropland"]:
        c["mdr_cropland"] = min(max(v["mdr_cropland_gdp"] / n["mdr_cropland"], .7), 2.4)
    g = v.get("gdp_per_capita", 10)
    wrg = 1 + 3 / max(g, 5)
    c["w_civ"] = min(max(v.get("workers_per_civ_fac_display", 206 * wrg) / 1000 / wrg, .08), .4)
    c["w_off"] = min(max(v.get("workers_per_office_display", 473 * wrg) / 1000 / wrg, .2), .9)
    m = v.get("workforce_total_display", 0) / (.6 * v["population_total_m"]) if v.get("population_total_m") else 1
    c["wf"] = m - 1 - wf_gdpc(g)
    agri = v.get("gdp_from_agriculture", 0) / v["agriculture_workers"] if v.get("agriculture_workers") else 3.677
    c["agri"] = min(max(agri, 2.2), 5.5)
    c["res"] = min(max(v.get("resources_percent", 0) * raw / v["total_resource_amount"], .2), .9) if v.get("total_resource_amount") else .5
    c["health"] = int(v.get("health_law", 2) or 2)
    got = sum(ST[i]["res"].get(r, 0) for i in own for r in ("oil", *RATIO)) + 20 * (n["microchip_plant"] + n["composite_plant"])
    c["kres"] = min(max(v.get("total_resource_amount", 0) / got, .8), 2.6) if got > 20 else 1.4
    return c


CO = {t: coefs(t) for t in COUNTRIES}


def gdp_raw(t, n, prod, pop, gpc, resources):
    """calculate_gdp de 00_money_system.txt antes de nuestra calibracion. Devuelve (PIB, desempleo, cumplimiento de fabricas y oficinas)."""
    c = CO[t]
    wf = max(.01, pop * .6 * min(max(1 + c["wf"] + wf_gdpc(gpc), 0), 1.5))
    total = wf
    conv = max(gpc, .1)
    rw = min(resources * .075 / conv, wf * .75)
    out = resources * c["res"] * (1 if not resources or rw < wf * .75 else rw * conv / (resources * .075))
    wf -= rw
    share = .9 - .02 * conv if conv < 1.3 else min(max(1.076 * .9 / conv * (2 - 1.076 / conv), 0), .9)
    agw = wf * share
    out += agw * c["agri"]
    wf -= agw
    wrg = 1 + 3 / max(conv, 5)

    def fill(need):
        nonlocal wf
        if need <= 0:
            return 1
        got = min(need, max(wf, 0))
        wf -= got
        return got / need
    for b, y in (("nuclear_reactor", 4), ("fossil_powerplant", 1.7), ("renewable_energy_infra", 2)):
        out += n[b] * y * fill(n[b] * WRATE[b])
    for b in ("arms_factory", "dockyard"):
        out += n[b] * c[b] * fill(n[b] * WRATE[b])
    f1 = fill(n["industrial_complex"] * c["w_civ"] * wrg)
    out += n["industrial_complex"] * c["industrial_complex"] * f1
    f2 = fill(n["offices"] * c["w_off"] * wrg)
    out += n["offices"] * c["offices"] * f2
    for b, w in WGDP.items():
        out += n[b] * c[b] * fill(n[b] * w * wrg)
    out += n["internet_station"] * 3.5 * fill(n["internet_station"] * .012)
    out += n["rail_terminal"] * 2.5
    fill(pop * .1 * .06)   # salud y administracion, aproximado
    f3 = fill(min(sum(n[b] * w for b, (w, _) in OWNB.items()) / 1000 * wrg, total * .12))
    out += sum(n[b] * y for b, (_, y) in OWNB.items()) * f3
    out += pop * .1 * gpc * HGDP[c["health"]]
    return out * prod / 1000, wf / total, min(f1, f2)


# --------------------------------------------------------------------------------------------------------------------- reparto
def slots(i):
    m = re.match(r"state_(\d+)$", B0[i]["cat"] or "")
    return min(MAXSLOTS, (SLOTS[int(m.group(1))] if m else 0) + B0[i]["slots"])


LV = {i: defaultdict(int, B0[i]["b"]) for i in ST if i in B0}   # niveles finales, se van llenando
for i in LV:                                                     # Severnaya Zemlya trae un distrito agricola en 2000; la limpieza de 2020 lo quita
    if i > 1250:
        LV[i].pop("agriculture_district", None)
LOCK = defaultdict(set)                                          # (edificio) -> estados con nivel fijado por tabla


def used(i):
    return sum(LV[i][b] for b in SHARED)


def spread(t, b, total, bias=.35, limit=None):
    """Lleva la suma del pais a `total`: baja desde los estados mas cargados o suma por el metodo de los divisores (poblacion, base y lugares reales)."""
    states = [i for i in OWN[t] if POPS[i] > 40000 and i not in LOCK[b] and i <= 1250]      # los polares (1251 en adelante) no se escriben: faltan con map=off
    if not states:
        states = [i for i in OWN[t] if i not in LOCK[b] and i <= 1250]
    cap = limit or CAP[b]
    pop = sum(POPS[i] for i in states) or 1
    base = sum(B0[i]["b"].get(b, 0) for i in states)
    extra = WEIGHT.get(b, {}).get(t, {})
    w = {i: (POPS[i] / pop * (1 - bias) + (B0[i]["b"].get(b, 0) / base if base else POPS[i] / pop) * bias) * extra.get(i, 1) for i in states}
    now = sum(LV[i][b] for i in OWN[t])
    while now > total:
        c = [i for i in states if LV[i][b] > 0]
        if not c:
            break
        i = max(c, key=lambda i: (LV[i][b] / (w[i] + 1e-6), LV[i][b]))
        LV[i][b] -= 1
        now -= 1
    while now < total:
        c = [i for i in states if LV[i][b] < cap and (b not in SHARED or used(i) < MAXSLOTS - 6)]
        if b == "dockyard":
            c = [i for i in c if B0[i]["b"].get(b, 0) or ST[i]["port"]]
        if b == "mdr_cropland":
            c = [i for i in c if i in ARABLE]
        if not c:
            break
        i = max(c, key=lambda i: w[i] / (LV[i][b] + 1))
        LV[i][b] += 1
        now += 1
    return now


def table(text):
    for item in filter(None, (x.strip() for x in text.replace("\n", " ").split(";"))):
        t, i, l = item.split()
        yield t, int(i), int(l)


for b, text in {**FIXED, **BASES}.items():
    for t, i, l in table(text):
        if i not in ST:
            ERR.append(f"{b}: el estado {i} ({t}) no existe")
        elif ST[i]["owner"] != t:
            ERR.append(f"{b}: el estado {i} {ST[i]['name']} es de {ST[i]['owner']} en 2020, la tabla dice {t}")
        elif l > CAP[b]:
            ERR.append(f"{b}: nivel {l} en {i} pasa el maximo {CAP[b]}")
        else:
            LV[i][b] = l if b in FIXED else max(l, LV[i][b])
            LOCK[b].add(i)
for b, by in WEIGHT.items():
    for t, w in by.items():
        for i in w:
            if i not in ST or ST[i]["owner"] != t:
                ERR.append(f"peso de {b}: el estado {i} no es de {t} en 2020")

# --------------------------------------------------------------------------------------------------------------------- por pais
GPC = {t: TARGET[t] / POP[t] for t in COUNTRIES}
G0 = {t: min(max(tag_base(t).get("gdp_per_capita", GPC[t]), .2), 150) for t in COUNTRIES}
PROD = {}


def prod0(t):
    p = sum(ST[i]["mp"] for i in OWN[t]) or 1
    return sum((B0[i]["prod"] or 600) * ST[i]["mp"] for i in OWN[t]) / p


P0 = {t: prod0(t) for t in COUNTRIES}
GROWTH = {t: GPC[t] / G0[t] for t in COUNTRIES}
for t in COUNTRIES:
    top = max(P0[t] * 1.04, 480 + 120 * math.sqrt(GPC[t]))      # un pais pobre no puede ser mas productivo que uno rico
    PROD[t] = min(P0[t] * min(max(GROWTH[t] ** .33, .82), 1.55), top, 1560)
wp = sum(PROD[t] * POP[t] for t in COUNTRIES) / sum(POP.values())
if wp > 930:   # el centro mundial de MD es 1000 como minimo: el promedio tiene que quedar debajo para que no se mueva el PIB al mes
    for t in COUNTRIES:
        PROD[t] *= 930 / wp
milg = {}
for t in COUNTRIES:
    a, b = dat(t, "mil2000"), dat(t, "mil2020")
    milg[t] = min(max((b * .67 / a) ** .3, .85), 1.4) if a and b else 1.0


def war_state(t):
    return t in ("SYR", "YEM", "HOU", "LBA", "HOR", "NUS", "FSA", "ROJ", "SOM", "AIA", "SSU", "TAL", "DPR", "LPR")


def res_ratio(t, r):
    if r == "oil":
        a, b = dat(t, "oilgas2000", 0), dat(t, "oilgas2019", 0)
        if t in ("DPR", "LPR", "ABK", "SOO", "PMR") or not a:
            return 1.0 if not b else 1.6
        k = b / a
        return min(max({"VEN": .22, "SYR": .06, "ROJ": .3, "YEM": .2, "HOU": .1, "HOR": .8, "LBA": .8}.get(t, k), .06), 3.1)
    return RATIO[r].get(t, 1.0)


def grow_infra(t):
    g = GROWTH[t]
    return 0 if war_state(t) or g < 1.12 else 2 if g > 3.2 else 1


def net_level(t, i):
    u = dat(t, "net2020", 30)
    top = POPS[i] == max(POPS[j] for j in OWN[t])
    return max(1, round(u / 100 * (4.3 if GPC[t] > 25 else 3.6) + .2 + (1 if top else 0)))


for t in COUNTRIES:
    ds = [i for i in OWN[t] if POPS[i] > 40000]
    gi = grow_infra(t)
    for i in ds:
        lv = LV[i]
        lv["infrastructure"] = min(max(lv["infrastructure"], min(lv["infrastructure"] + gi, 5)), 6) or 1
        if war_state(t) and not t == "TAL":
            lv["infrastructure"] = max(1, lv["infrastructure"] - 1)
        if gi and (lv["rail_terminal"] or POPS[i] > (9e6 if GPC[t] > 6 else 4e7)):
            lv["rail_terminal"] = max(lv["rail_terminal"], min(3, lv["rail_terminal"] + (2 if t == "CHI" else 1)))
        if (dat(t, "mil2020") or 0) * .67 > 2.4 * (dat(t, "mil2000") or 1e9) and not war_state(t):
            for b in ("air_base", "radar_station", "anti_air_building"):
                if lv[b] and i not in LOCK[b]:
                    lv[b] = min(CAP[b], lv[b] + 1)
    n0 = levels0(OWN[t])
    # Internet: segun usuarios, sin pasar de un 8% del PIB (los paises con muchos estados chicos se inflaban).
    net = n0["internet_station"] if war_state(t) else min(sum(net_level(t, i) for i in ds), max(round(.08 * TARGET[t] * 1000 / PROD[t] / 3.5), n0["internet_station"], 1)) if TARGET[t] > .4 else 0
    for i in OWN[t]:
        LV[i]["internet_station"] = 2 if LV[i]["mdr_data_center"] else 0
    spread(t, "internet_station", net, 0, 7)
    spread(t, "arms_factory", MIL[t] if MIL.get(t) is not None else round(n0["arms_factory"] * milg[t]), .7)
    spread(t, "dockyard", DOCK[t] if t in DOCK else n0["dockyard"], .8)
    # Agro: levels follow the real harvest; fertilizer technologies add their own yield per level.
    a, b = dat(t, "cereal2000"), dat(t, "cereal2019")
    k = min(max((b / a) / 1.1, .6), 1.75) if a and b else 1.1
    if war_state(t):
        k = min(k, .8)
    if n0["mdr_cropland"]:
        spread(t, "mdr_cropland", max(1, round(n0["mdr_cropland"] * k)), .75)
    spread(t, "agriculture_district", round(n0["agriculture_district"] * min(max(k, .8), 1.45)), .7)
    # Electricity: average gigawatts of 2020 (Our World in Data).
    nuc = dat(t, "nuc2020", 0) if t not in PARENT else 0
    spread(t, "nuclear_reactor", max(1, round(nuc / 2.55)) if nuc > .1 else (1 if t in ("NKO", "UAE") else 0), .8)
    ren = dat(t, "ren2020", 0) if t not in PARENT or t in ("KOS",) else 0
    spread(t, "renewable_energy_infra", max(round(ren / .42), n0["renewable_energy_infra"] if not war_state(t) else 0, 1 if ren > .1 else 0), .25)

# Granos: con mas gente y mas ingreso la necesidad (mdr_food.txt) crece mas que la cosecha real. Suben las tierras de quien no se abastece, y si no alcanza, las de todos.
def ferts():
    """Tecnologias de fertilizantes de cada pais en 2020 (make_2020_tech.py); cada una suma 1 por nivel."""
    f = MOD / "common" / "scripted_effects" / "mdr_2020_tech.txt"
    out = {}
    if f.exists():
        for m in re.finditer(r"^mdr_2020_tech_(\w{3}) = \{(.*?)^\}", f.read_text(encoding="utf-8"), re.M | re.S):
            out[m[1]] = len(set(re.findall(r"mdr_fertilizers_(\d+) = 1", m[2])))
    return out


FERT = ferts()
if not FERT:
    WARN.append("no se pudieron leer los fertilizantes de mdr_2020_tech.txt: se suponen 2 por pais")


def grain_need(t):
    g = GPC[t]
    return POP[t] * 10 * (.22 if g < 3 else .32 if g < 10 else .45 if g < 25 else .6)


def grain_made(t):
    """Unidades de 100 mil toneladas. 11,3: rinde medio por nivel de los exportadores en la partida de 2000, sin sus 2 fertilizantes."""
    return sum(LV[i]["mdr_cropland"] for i in OWN[t]) * (11.3 + FERT.get(t, 2))


GRAIN0 = sum(grain_made(t) for t in COUNTRIES) / sum(grain_need(t) for t in COUNTRIES)
for step in range(12):
    if sum(grain_made(t) for t in COUNTRIES) >= 1.05 * sum(grain_need(t) for t in COUNTRIES):
        break
    for t in COUNTRIES:
        now = sum(LV[i]["mdr_cropland"] for i in OWN[t])
        if now and not war_state(t) and (step > 5 or grain_made(t) < grain_need(t)):
            spread(t, "mdr_cropland", max(now + 1, round(now * 1.04)) if now > 3 or step in (2, 8) else now, .75)
GRAIN = sum(grain_made(t) for t in COUNTRIES) / sum(grain_need(t) for t in COUNTRIES)
if GRAIN < 1:
    ERR.append(f"al mundo le faltan granos: produce {GRAIN:.0%} de lo que come")

# --------------------------------------------------------------------------------------------------------------------- recursos
RES0 = {i: dict(ST[i]["res"]) for i in ST}
RESADD = defaultdict(dict)
report_res = {}
for r in ("oil", *RATIO):
    want, prod = {}, {}
    for t in COUNTRIES:
        base = sum(RES0[i].get(r, 0) for i in OWN[t])
        if not base:
            continue
        prod[t] = base
        want[t] = base * max(res_ratio(t, r), .04) ** SOFT[r]
    if r == "oil":
        # En MD el gasto de combustible sigue al PIB por habitante y crece mas que en la realidad: la oferta sube hasta cubrir 1,6 veces el gasto.
        fuel = sum(POP[t] * 19 * (GPC[t] * .02 + .1) * 1.2 for t in COUNTRIES) / 16 * 1.42   # 1,42: lo que suman las centrales
        k = max(1, 1.6 * fuel / 1.578 / sum(want.values()))
        want = {t: x * (k if res_ratio(t, r) > .5 else 1) for t, x in want.items()}
    else:
        k = sum(prod.values()) * WORLD[r] / sum(want.values())
        want = {t: x * k if res_ratio(t, r) >= .9 else x * min(k, 1) for t, x in want.items()}
    report_res[r] = (sum(prod.values()), sum(want.values()))
    for t, x in want.items():
        base = prod[t]
        delta = round(x - base)
        states = [i for i in OWN[t] if RES0[i].get(r, 0) > 0]
        w = {i: RES0[i][r] * WEIGHT.get(r, {}).get(t, {}).get(i, 1) for i in states}
        if delta < 0:
            left = -delta
            for i in sorted(states, key=lambda i: -RES0[i][r]):
                cut = min(round(-delta * RES0[i][r] / base), RES0[i][r], left)
                if cut:
                    RESADD[i][r] = -cut
                    left -= cut
        elif delta > 0:
            tw = sum(w.values())
            for i in states:
                a = round(delta * w[i] / tw)
                if r in MINE:      # un tercio como maximo sale de pozos y minas nuestros, el resto es el yacimiento
                    b, y = MINE[r]
                    m = min(CAP[b] - 1, int(a * .34 / y))
                    LV[i][b] = max(LV[i][b], m)
                    a -= m * y
                if a > 0:
                    RESADD[i][r] = a
    for t, m in WEIGHT.get(r, {}).items() if r in WEIGHT else ():
        for i in m:
            if not RES0[i].get(r, 0) and i in ST:
                ERR.append(f"peso de {r}: el estado {i} {ST[i]['name']} no tiene ese recurso")

# --------------------------------------------------------------------------------------------------------------------- energia
FLAT = dict(infrastructure=.008, internet_station=.06, air_base=.012, radar_station=.006, anti_air_building=.003, fuel_silo=.004, rail_terminal=.005, enrichment_facility=.35, mdr_uranium_mine=.03,
            mdr_rare_earth_complex=.11, mdr_desalination_plant=.17, mdr_recycling_plant=.09, mdr_regional_university=.05, mdr_electric_arc_furnace=1.35, mdr_data_center=1.6, mdr_smart_grid_center=.02,
            mdr_spaceport=.06, mdr_oil_well=.07, mdr_iron_mine=.05, mdr_aluminium_mine=.06, mdr_tungsten_mine=.05)
USE = dict(industrial_complex=.5, offices=.25, agriculture_district=.1, arms_factory=.5, dockyard=.5, microchip_plant=.75, composite_plant=.8, synthetic_refinery=.2)
HYDRO = {}


def hydro_setup(t):
    """Represas: escala lo que ya hay en los estados con la generacion real; si no habia, lo pone en el estado con mas agua o el mas poblado."""
    a, b = dat(t, "hyd2000", 0), dat(t, "hyd2020", 0)
    if t in PARENT and t not in ("TIM", "KOS"):
        return
    st = {i: B0[i].get("hyd", 0) for i in OWN[t] if B0[i].get("hyd", 0) > 0}
    now = sum(st.values())
    if not now:
        if b > .12:
            HYDRO[max(OWN[t], key=lambda i: POPS[i])] = round(b, 3)
        return
    k = min(max(b / a, .55), 7) if a and b else 1
    if t == "CHI":      # Tres Gargantas, Jinsha y Lancang se llevan lo nuevo
        new = now * k - now
        for i in st:
            HYDRO[i] = round(st[i] * 1.35, 3)
        rest = new - now * .35
        for i, w in {570: .22, 586: .33, 585: .17, 578: .28}.items():
            HYDRO[i] = round(HYDRO.get(i, 0) + rest * w, 3)
    elif abs(k - 1) > .04:
        for i in st:
            HYDRO[i] = round(st[i] * k, 3)


def energy(t, n):
    v = tag_base(t)
    p0, g0 = v.get("population_total_m", 1), max(v.get("gdp_per_capita", 1), 1)
    ref = p0 * .01 * g0 * .025 * 28 * 1.5
    kp = min(max(v.get("population_energy_use_display_var", ref) / ref, .5), 1.6) if ref else 1
    own = [i for i, s in B0.items() if s["owner"] == (t if t in C0 else PARENT.get(t))]
    m = levels0(own)
    bref = sum(m[b] * u for b, u in USE.items()) * 1.25
    kb = min(max(v.get("energy_use_buildings_total_display_var", bref) / bref, .55), 1.5) if bref else 1
    pop = POP[t] * .01 * max(GPC[t], 1) * .025 * 28 * 1.5 * kp
    build = sum(n[b] * u for b, u in USE.items()) * 1.25 * kb
    flat = max(0, v.get("other_energy_use_display_var", 0) - sum(m[b] * u for b, u in FLAT.items()) * 1.25) * min(1, POP[t] / max(p0, .01)) + sum(n[b] * u for b, u in FLAT.items()) * 1.25
    nr = v.get("nuclear_reactors", 0)
    kn = min(max(v.get("nuclear_energy_generation", 0) / (nr * 4), 1), 1.9) if nr else 1.1
    kh = v["hydroelectric_energy_generation"] / v["hydroelectric_energy_generation_base"] if v.get("hydroelectric_energy_generation_base") else 1
    hyd = sum(HYDRO.get(i, B0[i].get("hyd", 0)) for i in OWN[t]) * kh + sum(B0[i].get("geo", 0) for i in OWN[t])
    ren = sum(LV[i]["renewable_energy_infra"] * .25 * B0[i].get("rcf", 1) for i in OWN[t])
    per = min(max(v.get("fossil_pp_energy_per_plant_display", 2), 1.6), 3.2)
    return pop + build + flat, n["nuclear_reactor"] * 4 * kn + hyd + ren, per


for t in COUNTRIES:
    hydro_setup(t)


def total(t):
    n = defaultdict(int)
    for i in OWN[t]:
        for b, l in LV[i].items():
            n[b] += l
    return n


def resources_of(t):
    return sum(max(0, B0[i] and RES0[i].get(r, 0) + RESADD[i].get(r, 0)) for i in OWN[t] for r in ("oil", *RATIO)) * CO[t]["kres"] + sum(LV[i][b] * y for i in OWN[t] for b, y in (
        ("microchip_plant", 20), ("composite_plant", 20), ("mdr_oil_well", 4), ("mdr_iron_mine", 5), ("mdr_aluminium_mine", 4), ("mdr_tungsten_mine", 3))) * CO[t]["kres"]


INFO = {}
for t in COUNTRIES:
    n0 = levels0(OWN[t])
    f0 = tag_base(t).get("mdr_gdp_calib") or 1.0
    want = min(max(f0 ** .6, .78), 1.12)                       # factor buscado, cerca del de 2000 para que el pais no cambie de escala
    a, b = dat(t, "serv2000"), dat(t, "serv2019")
    c = CO[t]
    oc, cc = c["offices"], c["industrial_complex"]
    base_share = n0["offices"] * oc / max(n0["offices"] * oc + n0["industrial_complex"] * cc, 1)
    if not n0["offices"] + n0["industrial_complex"]:
        base_share = .5
    share = min(max(base_share + ((b - a) / 100 * 1.1 if a and b else .06), .22), .83)
    if t in PARENT and t not in ("KOS", "TIM"):
        share = .4
    res = resources_of(t)
    civ, off = n0["industrial_complex"], n0["offices"]
    per = 2
    for rnd in range(6):
        n = total(t)
        n["industrial_complex"], n["offices"] = civ, off
        use, gen, per = energy(t, n)
        fos = max(math.ceil((use * 1.09 - gen) / per), 0)
        if dat(t, "fos2020", 0) > .25 or t in PARENT:
            fos = max(fos, round(n0["fossil_powerplant"] * .4), 1)
        fos = min(fos, 20 * len([i for i in OWN[t] if POPS[i] > 40000]) or 20)
        spread(t, "fossil_powerplant", fos, .5)
        n = total(t)
        # Fabricas y oficinas: las que hacen falta para llegar al objetivo con el factor buscado.
        goal = TARGET[t] / want
        n["industrial_complex"] = n["offices"] = 0
        rest, _, _ = gdp_raw(t, n, PROD[t], POP[t], GPC[t], res)
        need = max(0, goal - rest) / (PROD[t] / 1000)
        off = round(need * share / oc)
        civ = round((need - off * oc) / cc)
        if civ < 1 and TARGET[t] > 4:
            civ = 1
        n["industrial_complex"], n["offices"] = max(civ, 0), max(off, 0)
        raw, un, ful = gdp_raw(t, n, PROD[t], POP[t], GPC[t], res)
        if ful < .985 and rnd < 5:                             # falta gente: mas productividad en vez de mas edificios
            PROD[t] = min(PROD[t] * 1.05, 1640)
    lo = .72                                                   # no se demuele mas de lo que hace falta para no bajar de este factor
    if (civ < n0["industrial_complex"] or off < n0["offices"]) and not war_state(t):   # antes que demoler, menos productividad (nunca menos de 92% de la de 2000)
        n["industrial_complex"], n["offices"] = max(civ, n0["industrial_complex"]), max(off, n0["offices"])
        raw, un, ful = gdp_raw(t, n, PROD[t], POP[t], GPC[t], res)
        if TARGET[t] / raw < want:
            PROD[t] = min(PROD[t], max(PROD[t] * TARGET[t] / raw / want, P0[t] * .92))
    if civ < n0["industrial_complex"] or off < n0["offices"]:
        for cv, of in ((max(civ, n0["industrial_complex"]), max(off, n0["offices"])), (civ, max(off, n0["offices"])), (max(civ, n0["industrial_complex"]), off)):
            n["industrial_complex"], n["offices"] = cv, of
            raw, un, ful = gdp_raw(t, n, PROD[t], POP[t], GPC[t], res)
            if TARGET[t] / raw >= lo:
                civ, off = cv, of
                break
    if not war_state(t) and TARGET[t] > 5:                      # nadie en paz pierde mas de la mitad de sus fabricas
        civ, off = max(civ, math.ceil(n0["industrial_complex"] / 2)), max(off, n0["offices"] // 2)
    spread(t, "industrial_complex", civ, .55)
    spread(t, "offices", off, .55)
    n = total(t)
    use, gen, per = energy(t, n)
    fos = min(max(math.ceil((use * 1.09 - gen) / per), 1 if dat(t, "fos2020", 0) > .25 or t in PARENT else 0), 20 * max(1, len([i for i in OWN[t] if POPS[i] > 40000])))
    spread(t, "fossil_powerplant", max(fos, round(n0["fossil_powerplant"] * .4)), .5)
    n = total(t)
    raw, un, ful = gdp_raw(t, n, PROD[t], POP[t], GPC[t], res)
    f = TARGET[t] / raw
    if f < .7:                                                 # paises minimos o en guerra: lo que queda de mas es productividad
        PROD[t] = max(PROD[t] * f / .74, 104)
        raw, un, ful = gdp_raw(t, n, PROD[t], POP[t], GPC[t], res)
    use, gen, per = energy(t, n)
    fuel = POP[t] * 19 * (GPC[t] * .02 + .1) * 1.2 + n["fossil_powerplant"] * 20 * .83
    spread(t, "fuel_silo", max(sum(LV[i]["fuel_silo"] for i in OWN[t]), min(round(fuel * 24 * 17 / 200000), 4 * len(OWN[t]))), .3)   # 17 dias de reserva
    n = total(t)
    INFO[t] = dict(raw=raw, f=TARGET[t] / raw, un=un, ful=ful, use=use, gen=gen + n["fossil_powerplant"] * per, n=n, n0=n0,
                   fuel=fuel)
    if INFO[t]["f"] < FMIN and TARGET[t] < .1:                 # Tuvalu: una sola central ya da mas que su PIB real; queda en el minimo posible
        TARGET[t] = round(raw * (FMIN + .01), 3)
        GPC[t] = TARGET[t] / POP[t]
        INFO[t]["f"] = TARGET[t] / raw
        EST_TAGS.add(t)
        WARN.append(f"{t}: PIB objetivo subido a {TARGET[t]} (minimo del simulador)")
    if not FMIN <= INFO[t]["f"] <= FMAX:
        ERR.append(f"{t}: factor {INFO[t]['f']:.2f} fuera de {FMIN} a {FMAX} (objetivo {TARGET[t]:.2f}, antes de calibrar {raw:.2f})")
def check_2000():
    """Repite la cuenta para el 1 de enero de 2000 y la compara con lo que calculo el juego: mide el error del simulador."""
    errs = []
    own = defaultdict(list)
    for i, s in B0.items():
        own[s["owner"]].append(i)
    for t, v in C0.items():
        if t not in CO or not v.get("mdr_gdp_calib") or v["gdp_total"] < 5:
            continue
        real = v["gdp_total"] / v["mdr_gdp_calib"]
        raw, _, _ = gdp_raw(t, levels0(own[t]), v["overall_productivity"], v["population_total_m"], v["gdp_per_capita"], v.get("total_resource_amount", 0))
        errs.append((raw / real, t, real))
    errs.sort()
    return errs


# ===================================================================================================================== finanzas
def debt_ratio(t):
    if t in DEBT_MANUAL:
        return DEBT_MANUAL[t]
    y = IMF.get(iso_of(t) or "", {})
    for k in ("2019", "2018", "2020", "2017", "2016"):
        if k in y:
            return y[k]
    EST_DEBT.add(t)
    return 47.0


EST_DEBT = set()
DEBT = {t: round(debt_ratio(t), 1) for t in COUNTRIES}


def interest(t):
    if t in INT_MANUAL:
        return INT_MANUAL[t]
    g, d = GPC[t], DEBT[t]
    return round((1.1 if g > 30 else 3.3 if g > 14 else 5.6 if g > 5 else 3.6) + min(d, 150) / 100 * (.6 if g > 30 else 1.9), 1)


def cycle(t):
    if t in CYCLE:
        return CYCLE[t]
    d = D.get(iso_of(t) or "", {})
    if not d.get("gdp2013") or not d.get("gdp2019"):
        return "stagnation"
    g = ((d["gdp2019"] / d["gdp2013"]) ** (1 / 6) - 1) * 100
    return "recession" if g < -.4 else "stagnation" if g < 1.2 else "stable_growth" if g < 5.3 else "fast_growth"


def covid(t):
    """Golpe de la pandemia: 2 fuerte, 1 leve, segun la caida real del PIB de 2020."""
    d = D.get(iso_of(t) or "", {})
    if not d.get("gdp2020") or not d.get("gdp2019"):
        return 1 if t in ("TAI", "NKO", "ERI") else 2
    return 1 if d["gdp2020"] / d["gdp2019"] > .985 else 2



def treasury(t):
    r = RES_MANUAL.get(t, D.get(iso_of(t) or "", {}).get("reserves2020"))
    if not r:
        r = TARGET[t] * .035
        EST_RES.add(t)
    return max(round(r * TREASURY, 3), .05)


EST_RES = set()


def balance(t):
    return TARGET_BALANCE.get(t, .3 if GPC[t] > 45 else -1.1 if GPC[t] > 15 else -1.7)


# ===================================================================================================================== presupuesto
# Lo que cobra y gasta un pais por semana, con las formulas de 00_money_system.txt. La partida de 2000 (base_2000.json) da lo que no sale de una formula
# (ejercito, exportaciones) y corrida_2020.json lo corrige con lo que se vio de verdad en un inicio de 2020.
RUN_FILE = DATA / "corrida_2020.json"
RUN = json.loads(RUN_FILE.read_text(encoding="utf-8"))["resultado"] if RUN_FILE.exists() else {}
TAX = dict(pop=(5, 34), corp=(7, 35))         # impuestos que puede dejar puestos el inicio
OLD_TAX = dict(pop=(4, 41), corp=(6, 43))     # los de la partida de corrida_2020.json
LADDER = dict(bureau=(.0007, [1, 1.6, 2.2, 2.8, 3.4]), police=(.00098, [1, 1.6, 2.2, 2.8, 3.4]), edu=(.00036, [1, 2.25, 3.5, 4.75, 6]),
              health=(.00062, [1.1, 2.2, 4.4, 6.5, 8.8, 11]), social=(.00115, [1, 2.5, 4, 5.5, 7.5, 9.5]))
MICRO = .35                                   # MICROSTATE_fix: 18 mil millones al anio, fijos, para cualquier pais de la lista; en 2020 se quita
FLAT = {"GRN": .012, "HEZ": .65}              # ayudas fijas de MD que siguen (subsidio danes; fondos de Hezbola)
MARZ = {"ARM": .35, "NKR": .418}              # MD le cobra 18 mil millones al anio a Artsaj y se los da a Armenia: en 2020 no (00_money_system.txt)
FACILITY = {"MNT": .175}                      # centro de proyectos especiales de Tivat, que en 2020 no cuesta nada (00_money_system.txt)
m = re.search(r"^gifted_income_list = \{(.*?)^\}", (MD / "common/scripted_triggers/05_misc_mechanic_scripted_triggers.txt").read_text(encoding="utf-8-sig"), re.M | re.S)
GIFTED = set(re.findall(r"original_tag = (\w{3})", m[1])) if m else set()
if not GIFTED:
    ERR.append("no se encontro gifted_income_list en Millennium Dawn")
# Palancas del modificador mdr_2020_budget: dinero que da cada unidad (signo) y los pasos, en orden, si falta o si sobra dinero.
SIGN = {"exp": 1, "tax": 1, "civ": -1, "def": -1}
STEPS = {"falta": [("def", 0), ("civ", 0), ("exp", 0), ("civ", -.43), ("def", -.43), ("def", -.83), ("civ", -.71), ("tax", 1.7)],
         "sobra": [("tax", 0), ("civ", 0), ("def", 0), ("exp", -.57), ("civ", 1.9), ("def", .9), ("civ", 6.1), ("def", 4.3)]}


def laws(t):
    out = {}
    for root in (MD, MOD):
        for f in glob.glob(str(root / "history" / "countries" / f"{t} - *.txt")):
            out = {k: int(v) for k, v in re.findall(r"\b(bureau|police|edu|health|social)_0(\d)\b", read(f))}
    return out


def civil(t, pop, g, infl, n):
    law, c = LAWS[t], (1 + infl) * (1 + .006 * g)
    cost = sum(pop * 10 * c * k * lad[min(law.get(name, 1), len(lad)) - 1] for name, (k, lad) in LADDER.items())
    infra = n["nuclear_reactor"] * .125 + n["fossil_powerplant"] * .012 + n["renewable_energy_infra"] * .03 + n["internet_station"] * .018 + n["rail_terminal"] * .015
    return cost + infra * c * min(max(pop, .25), 1)


LAWS = {t: laws(t) for t in COUNTRIES}
KC = sorted(v["corporate_tax"] / v["corporate_tax_rate"] / (v["gdp_total"] / v["mdr_gdp_calib"]) for v in C0.values()
            if v.get("corporate_tax_rate") and v.get("mdr_gdp_calib") and v.get("gdp_total", 0) > 5)
KC = KC[len(KC) // 2]


def inflation(t):
    return min(max(CPI.get(t, D.get(iso_of(t) or "", {}).get("cpi2020", 2.4)), -3), 95) / 100


def fiscal(t):
    """Partes del presupuesto semanal de 2020 en miles de millones: impuestos por punto, exportaciones y otros, gasto civil, defensa e intereses."""
    v, x, g = C0.get(t, {}), INFO[t], TARGET[t]
    c = dict(tp=POP[t] * .45 * (GPC[t] * .008 + .75) * .007, tc=KC * x["raw"], interest=g * DEBT[t] / 100 * interest(t) * .00019)
    c["civ"] = civil(t, POP[t], GPC[t], inflation(t), x["n"])
    c["def"], c["exp"], c["flat"] = .4 * c["civ"], .1 * g / 52, FLAT.get(t, 0)
    if v.get("gdp_total", 0) > .5:
        c0 = civil(t, v["population_total_m"], v["gdp_per_capita"], 0, x["n0"])
        c["def"] = max(v["display_expense"] - c0 - v.get("debt", 0) * v.get("interest_rate", 0) * .00019, .05 * c0) * (1 + inflation(t))
        c["exp"] = max(v["display_income"] - v["tax_gain"] - (MICRO if t in GIFTED else 0) - c["flat"], 0)
        if t == "NKR":
            c["def"] = max(c["def"] - MARZ[t], .05 * c0)
            c["exp"] = 0
    r = RUN.get(t)
    if r is not None and g > .3:
        r = r / 5200 * g
        gift = MICRO if t in GIFTED else 0
        tax = lambda k: c["tp"] * OLD_TAX["pop"][k] + c["tc"] * OLD_TAX["corp"][k]
        if r < (balance(t) - 1.5) / 5200 * g:      # impuestos en el tope y aun asi faltaba: el resto es gasto que no veiamos
            c["def"] = max(tax(1) + c["exp"] + c["flat"] + gift - r - c["civ"] - c["interest"], .05 * c["civ"])
        elif r > (balance(t) + 1.5) / 5200 * g:    # impuestos en el piso y aun asi sobraba: el resto es ingreso
            c["exp"] = max(r + c["civ"] + c["def"] + c["interest"] - tax(0) - c["flat"] - gift, 0)
    if t == "HLS":
        c["exp"] = .0007                       # diezmo y cartera acotados en mdr_small_economies.txt
    if t == "ARM":
        c["exp"] = max(c["exp"] - MARZ[t], 0)
    if t in FACILITY:
        c["def"] = max(c["def"] - FACILITY[t], .05 * c["civ"])
    return c


def levers_step(gap, x, slope):
    for lever, limit in STEPS["falta" if gap > 0 else "sobra"]:
        room = limit - x[lever]
        up = (gap > 0) == (SIGN[lever] > 0)
        room = max(room, 0) if up else min(room, 0)
        if slope[lever] < .00002 or not room:
            continue
        d = gap * SIGN[lever] / slope[lever]
        d = min(max(d, min(room, 0)), max(room, 0))
        x[lever] += d
        gap -= d * slope[lever] * SIGN[lever]
    return gap


SCALED = {}


def solve(t, c):
    """Repite mdr_2020_eco_budget: impuestos enteros y despues las palancas. Devuelve (resultado en % del PIB al anio, impuestos, palancas)."""
    g = TARGET[t]
    goal = balance(t) / 5200 * g
    x = dict.fromkeys(SIGN, 0.0)
    rest = c["exp"] + c["flat"] - c["civ"] - c["def"] - c["interest"]
    p, q = C0.get(t, {}).get("population_tax_rate") or 25, C0.get(t, {}).get("corporate_tax_rate") or 20
    c = dict(c)
    for step in range(3):
        if step == 2:                                          # mdr_2020_eco_scale: impuestos y gasto por el mismo factor
            s = min(max(.53 / 52 * g / max(c["tp"] * p + c["tc"] * q, 1e-6), .07), 1)
            c.update({k: c[k] * s for k in ("tp", "tc", "civ", "def")})
            rest = c["exp"] + c["flat"] - c["civ"] - c["def"] - c["interest"]
            SCALED[t] = s
        gain = max(c["tp"] * p + c["tc"] * q, 1e-6)
        k = min(max((goal - rest - gain) / gain + 1, .3), 2.7)
        p, q = min(max(round(p * k), TAX["pop"][0]), TAX["pop"][1]), min(max(round(q * k), TAX["corp"][0]), TAX["corp"][1])
    slope = {"exp": c["exp"], "tax": c["tp"] * p + c["tc"] * q, "civ": c["civ"], "def": c["def"]}
    gap = levers_step(goal - rest - slope["tax"], x, slope)
    return (goal - gap) / g * 5200, (p, q), x


def check_budget():
    """Caso base y casos malos (gasto e ingresos no fiscales mas altos o mas bajos de lo que da la cuenta)."""
    out = {}
    for t in COUNTRIES:
        c = fiscal(t)
        r, tax, x = solve(t, c)
        bad = [solve(t, {**c, "exp": c["exp"] * a, "civ": c["civ"] * b, "def": c["def"] * b})[0] for a in (.6, 1.4) for b in (.7, 1.4)]
        out[t] = (r, tax, x, min(bad), max(bad))
        if TARGET[t] > 1 and not -9 <= r <= 7:
            (WARN if t == "GRN" else ERR).append(f"{t}: resultado fiscal simulado {r:.1f}% del PIB al anio, palancas {({k: round(v, 2) for k, v in x.items()})}")
    return out


def levers():
    """Las mismas palancas, escritas para el juego."""
    L = ["# Country scope. Money missing (+) or left over (-) every week in mdr_eg, in millions, and what one unit of each lever of mdr_2020_budget moves.",
         "# Steps in order until the gap closes; make_2020_economy.py runs the same list for every country.", "mdr_2020_eco_levers = {"]
    for name, op in (("falta", ">"), ("sobra", "<")):
        L.append(f"\t{'if' if op == '>' else 'else_if'} = {{ limit = {{ check_variable = {{ mdr_eg {op} 0 }} }}")
        for lever, limit in STEPS[name]:
            up = (op == ">") == (SIGN[lever] > 0)
            lo, hi = ("0", "mdr_er") if up else ("mdr_er", "0")
            L += [f"\t\tif = {{ limit = {{ check_variable = {{ mdr_es_{lever} > 0.02 }} }}",
                  f"\t\t\tset_temp_variable = {{ mdr_er = {{ value = {limit} subtract = mdr_2020_adj_{lever} clamp = {{ min = {'0' if up else '-100'} max = {'100' if up else '0'} }} }} }}",
                  f"\t\t\tset_temp_variable = {{ mdr_ed = {{ value = mdr_eg divide = mdr_es_{lever}" + (" multiply = -1" if SIGN[lever] < 0 else "") + f" clamp = {{ min = {lo} max = {hi} }} }} }}",
                  f"\t\t\tadd_to_variable = {{ mdr_2020_adj_{lever} = mdr_ed }}",
                  f"\t\t\t{'subtract_from' if SIGN[lever] > 0 else 'add_to'}_temp_variable = {{ mdr_eg = {{ value = mdr_ed multiply = mdr_es_{lever} }} }}", "\t\t}"]
        L.append("\t}")
    return L + ["}", ""]


BUDGET = check_budget()


# Lo que hace el juego con los edificios, leido del texto generado: parte de 2000 mas lo que hayan sumado los enfoques.
def play_buildings(text, extra):
    lv = {i: defaultdict(int, B0[i]["b"]) for i in B0}
    for i in lv:
        for b in SWEEP:
            lv[i][b] += extra
    seen, block = defaultdict(set), re.search(r"^mdr_2020_eco_buildings = \{(.*?)^\}", text, re.M | re.S)[1]
    for m in re.finditer(r"^\t(\d+) = \{(.*)\} #", block, re.M):
        i, target, diff = int(m[1]), 0, 0
        for a in re.finditer(r"mdr_lv = (\d+)|mdr_2020_lv_(\w+) = yes|(if = \{ limit = \{ check_variable = \{ mdr_lx < 0 \} \} )?set_building_level = \{ type = (\w+) level = (\d+) \}|remove_building = \{ type = (\w+) level = (\d+)", m[2]):
            if a[1]:
                target = int(a[1])
            elif a[2]:
                diff = lv[i][a[2]] - target
                lv[i][a[2]] -= max(diff, 0)
                seen[a[2]].add(i)
            elif a[4] and not (a[3] and diff >= 0):
                lv[i][a[4]] = int(a[5]) if int(a[5]) >= lv[i][a[4]] else 0      # bajar con set_building_level deja 0
            elif a[6]:
                lv[i][a[6]] = max(lv[i][a[6]] - int(a[7]), 0)
    if "mdr_2020_eco_sweep = yes" in block:
        for i in lv:
            for b in SWEEP:
                if i not in seen[b]:
                    lv[i][b] = 0
    return lv


def check_buildings(text):
    """Fallas de fabricas, oficinas y electricidad que daria el texto generado, con 0, 1 y 3 edificios sumados por los enfoques."""
    bad = []
    for extra in (0, 1, 3):
        lv = play_buildings(text, extra)
        for t in COUNTRIES:
            n = defaultdict(int)
            for i in OWN[t]:
                for b, k in lv[i].items():
                    n[b] += k
            for b in SWEEP:
                if n[b] != INFO[t]["n"][b]:
                    bad.append((t, extra, b, n[b], INFO[t]["n"][b]))
            use, gen, per = energy(t, n)
            if use > .01 and (gen + n["fossil_powerplant"] * per) / use < 1.02:
                bad.append((t, extra, "energia", round((gen + n["fossil_powerplant"] * per) / use, 2), 1))
    return bad


HOSTS = defaultdict(dict)
src = (HERE / "make_mnc.py").read_text(encoding="utf-8")
for cid, text in MNC.items():
    if f'"{cid}"' not in src:
        ERR.append(f"multinacional {cid}: no existe en make_mnc.py")
    for item in text.split(";"):
        t, l = item.split()
        if t not in OWN:
            ERR.append(f"multinacional {cid}: {t} no existe en 2020")
        HOSTS[cid][t] = int(l)


# ===================================================================================================================== salida
ORDER = ["infrastructure", "internet_station", "rail_terminal", "nuclear_reactor", "fossil_powerplant", "renewable_energy_infra", "industrial_complex", "offices", "arms_factory", "dockyard",
         "agriculture_district", "microchip_plant", "composite_plant", "synthetic_refinery", "mdr_electric_arc_furnace", "mdr_data_center", "mdr_smart_grid_center", "enrichment_facility",
         "air_base", "radar_station", "anti_air_building", "fuel_silo", "mdr_cropland", "mdr_uranium_mine", "mdr_rare_earth_complex", "mdr_desalination_plant", "mdr_recycling_plant",
         "mdr_regional_university", "mdr_early_warning_center", "mdr_oil_well", "mdr_iron_mine", "mdr_aluminium_mine", "mdr_tungsten_mine"]


# Edificios que dan los enfoques ya cumplidos: la tabla manda en todos los estados, tambien donde no cambia nada.
SWEEP = ["industrial_complex", "offices", "arms_factory", "dockyard", "agriculture_district", "microchip_plant", "composite_plant", "synthetic_refinery", "nuclear_reactor",
         "fossil_powerplant", "renewable_energy_infra", "internet_station", "rail_terminal"]


def validate():
    for i in ST:
        if i > 1250:
            continue
        for b in ORDER:
            if LV[i][b] > max(CAP[b], B0[i]["b"].get(b, 0)):
                ERR.append(f"estado {i} {ST[i]['name']}: {b} {LV[i][b]} pasa el maximo {CAP[b]}")
        if LV[i]["mdr_cropland"] and i not in ARABLE:
            ERR.append(f"estado {i} {ST[i]['name']}: tierras de cultivo sin suelo cultivable")
        if LV[i]["mdr_data_center"] and LV[i]["internet_station"] < 2:
            ERR.append(f"estado {i} {ST[i]['name']}: centro de datos sin internet nivel 2")
        if LV[i]["dockyard"] and not ST[i]["port"] and not B0[i]["b"].get("dockyard"):
            ERR.append(f"estado {i} {ST[i]['name']}: astillero sin costa")
        if used(i) > MAXSLOTS:
            ERR.append(f"estado {i} {ST[i]['name']}: {used(i)} espacios usados de {MAXSLOTS}")


def write():
    L = ["# Generated by herramientas/make_2020_economy.py - do not edit by hand.",
         "# Economy of the 17 August 2020 start: final levels, not increments. Called once by mdr_2020_economy (mdr_2020_economy.txt).", ""]
    names = lambda t: MDC.get(t, ("?",))[0]
    # 1. population
    L.append("# Population of 2020 (World Bank), with the internal shares of 2000. Adds or removes the difference with Millennium Dawn's states.")
    L.append("mdr_2020_eco_population = {")
    for t in COUNTRIES:
        ds = [(i, POPS[i] - ST[i]["mp"]) for i in sorted(OWN[t]) if i <= 1250 and abs(POPS[i] - ST[i]["mp"]) >= 100]
        if ds:
            L.append(f"\t# {t} {names(t)}: {POP[t]:.2f} million")
            for i, d in ds:                      # de a 2 millones: por si el motor guarda el numero con tres decimales (tope 2.147.483)
                step = 2000000 if d > 0 else -2000000
                parts = [step] * int(d / step) + ([d - int(d / step) * step] if d % 2000000 else [])
                L.append(f"\t{i} = {{ " + " ".join(f"add_manpower = {x}" for x in parts) + " }")
    L += ["}", ""]
    # 2. buildings
    extra, blocks = {}, []
    for t in COUNTRIES:
        rows = []
        for i in sorted(OWN[t]):
            if i > 1250:
                continue
            parts = []
            free = slots(i) - used(i)
            if used(i) > sum(B0[i]["b"].get(b, 0) for b in SHARED) and free < max(3, used(i) // 9):
                add = min(max(3, used(i) // 9) - free, MAXSLOTS - slots(i))
                if add > 0:
                    extra[i] = add
                    parts.append(f"add_extra_state_shared_building_slots = {add}")
            for b in ORDER:
                old = B0[i]["b"].get(b, 0)
                if LV[i][b] == old and not (b in SWEEP and old):
                    continue
                if b == "mdr_uranium_mine" and LV[i][b]:
                    parts.append("mdr_uranium_grant_tech = yes")
                if b == "mdr_rare_earth_complex" and LV[i][b]:
                    parts.append("mdr_rare_grant_tech = yes")
                if b in {m for m, _ in MINE.values()} and LV[i][b]:
                    r = next(r for r, (m, _) in MINE.items() if m == b)
                    parts.append(f"mdr_2020_dep_{r} = yes")
                parts.append(f"set_temp_variable = {{ mdr_lv = {LV[i][b]} }} mdr_2020_lv_{b} = yes")
                # Russia: the base table comes from a game of 2000, where Millennium Dawn adds 16 factories when it starts. They are not there in 2020, so
                # its buildings are always raised if they fall short (67 of 83 factories in four games).
                if LV[i][b] > old or (t == "SOV" and LV[i][b]):
                    parts.append(f"if = {{ limit = {{ check_variable = {{ mdr_lx < 0 }} }} set_building_level = {{ type = {b} level = {LV[i][b]} }} }}")
            p = PORTS.get(t, {}).get(i)
            if p:
                if not ST[i]["port"]:
                    ERR.append(f"puerto: el estado {i} {ST[i]['name']} no tiene base naval en Millennium Dawn")
                elif p > ST[i]["port"][1]:
                    parts.append(f"if = {{ limit = {{ any_province_building_level = {{ province = {{ id = {ST[i]['port'][0]} }} building = naval_base level < {p} }} }} set_building_level = {{ type = naval_base level = {p} province = {ST[i]['port'][0]} }} }}")
            if parts:
                rows.append(f"\t{i} = {{ {' '.join(parts)} }} # {ST[i]['name']}")
        if rows:
            blocks += [f"\t# {t} {names(t)}", *rows]
    L += ["# Buildings: every line leaves the final level of 2020, whatever the completed focuses added before (history/countries, 2020.8.17).",
          "mdr_2020_eco_buildings = {", *blocks, "\tmdr_2020_eco_sweep = yes", "}", ""]
    L += ["# State scope, with the final level in mdr_lv. set_building_level only works upwards: a lower level leaves the building at 0 (seen in the game,",
          "# 23 December 2026), so the surplus is taken away with remove_building. mdr_lx < 0 afterwards means levels are missing.", ""]
    for b in ORDER:
        L += [f"mdr_2020_lv_{b} = {{", f"\tset_temp_variable = {{ mdr_lx = {{ value = building_level@{b} subtract = mdr_lv }} }}", "\tset_temp_variable = { mdr_ly = mdr_lx }"]
        for k in (32, 16, 8, 4, 2, 1):
            if k <= max(CAP[b], 4):
                L.append(f"\tif = {{ limit = {{ check_variable = {{ mdr_ly > {k - .5} }} }} remove_building = {{ type = {b} level = {k} }} subtract_from_temp_variable = {{ mdr_ly = {k} }} }}")
        if b in SWEEP:
            L.append(f"\tset_state_flag = mdr_2020_k_{b}")
        L += ["}", ""]
    L += ["# Buildings the completed focuses put where the tables have none.", "mdr_2020_eco_sweep = {", "\tset_temp_variable = { mdr_lv = 0 }", "\tevery_state = {"]
    for b in SWEEP:
        L += [f"\t\tif = {{ limit = {{ has_state_flag = mdr_2020_k_{b} }} clr_state_flag = mdr_2020_k_{b} }}", f"\t\telse_if = {{ limit = {{ {b} > 0 }} mdr_2020_lv_{b} = yes clr_state_flag = mdr_2020_k_{b} }}"]
    L += ["\t}", "}", ""]
    # 3. resources
    L += ["# Deposits: difference between the output of 2020 and 2000 (production and prices scale compressed, see make_2020_economy.py).", "mdr_2020_eco_resources = {"]
    for i in sorted(RESADD):
        if RESADD[i] and i <= 1250:
            L.append(f"\t{i} = {{ " + " ".join(f"add_resource = {{ type = {r} amount = {a} }}" for r, a in RESADD[i].items() if a) + f" }} # {ST[i]['name']}")
    L += ["}", ""]
    # 4. productivity and dams
    L += ["# State productivity (1000 = world reference of Millennium Dawn) and average output of dams in GW.", "mdr_2020_eco_productivity = {"]
    for i in sorted(ST):
        t = ST[i]["owner"]
        if not t or i > 1250:
            continue
        p = min(max((B0[i]["prod"] or 600) * PROD[t] / max(P0[t], 100), 101), 2100)
        L.append(f"\t{i} = {{ set_variable = {{ productivity_state_var = {p:.0f} }}" + (f" set_variable = {{ hydroelectric_energy_production_var = {HYDRO[i]} }}" if i in HYDRO else "") + " }")
    L += ["}", ""]
    # 5. country tables
    L += ["# Per country: GDP target (World Bank 2019 x 0.859), population, debt (IMF 2019, % of GDP), treasury (reserves x 1.46), inflation, policy rate, real interest on the debt,",
          "# budget balance wanted (% of GDP a year). 'est' marks an estimate.", "mdr_2020_eco_countries = {"]
    for t in COUNTRIES:
        x = INFO[t]
        cb = CB.get(t, 0 if t in EURO else 4.6 if GPC[t] < 12 else 1.8)
        cpi = CPI.get(t, D.get(iso_of(t) or "", {}).get("cpi2020", 2.4))
        v = [("mdr_gdp_target", f"{TARGET[t]:.3f}"), ("mdr_2020_gdpc", f"{GPC[t]:.3f}"), ("mdr_2020_pop", f"{POP[t]:.3f}"), ("mdr_debt_ratio_2000", f"{DEBT[t]:.1f}"), ("treasury", f"{treasury(t):.3f}"),
             ("cb_policy_rate", f"{cb:g}"), ("inflation_rate_var", f"{min(max(cpi, -3), 95) / 100:.4f}"), ("mdr_2020_rate", f"{interest(t):g}"), ("mdr_2020_balance", f"{balance(t):g}"),
             ("mdr_2020_civ", x["n"]["industrial_complex"]), ("mdr_2020_off", x["n"]["offices"]), ("mdr_2020_fos", x["n"]["fossil_powerplant"])]
        body = " ".join(f"set_variable = {{ {k} = {a} }}" for k, a in v)
        nr = x["n"]["nuclear_reactor"]
        if nr:
            body += f" set_variable = {{ var_reactor_material_stockpile = {2500 * nr} }}"
        if t in FUNDS:
            body += f" set_variable = {{ mdr_fund_balance = {FUNDS[t]:g} }}"
        body += f" mdr_2020_cycle_{cycle(t)} = yes"
        if t in TRADE:
            body += f" mdr_2020_trade_{TRADE[t]} = yes"
        body += f" add_timed_idea = {{ idea = mdr_2020_covid_{covid(t)} days = {290 if covid(t) == 2 else 170} }}"
        L.append(f"\tif = {{ limit = {{ country_exists = {t} }} {t} = {{ {body} }} }} # {names(t)}" + (" est" if t in EST_TAGS else ""))
    L += [f"\tset_variable = {{ global.average_world_productivity = {sum(PROD[t] * POP[t] for t in COUNTRIES) / sum(POP.values()):.0f} }}", "}", ""]
    # 6. laws without price
    for kind, opts in (("cycle", ["depression", "recession", "stagnation", "stable_growth", "fast_growth", "economic_boom"]),
                       ("trade", ["mdr_isolated_economy", "md_closed_economy", "consumption_economy", "semi_consumption_economy", "mixed_economy", "export_economy", "globalized_trade_economy"])):
        for o in sorted({cycle(t) for t in COUNTRIES} if kind == "cycle" else set(TRADE.values())):
            L.append(f"mdr_2020_{kind}_{o} = {{")
            L.append("\tset_country_flag = disable_cycle_costs")
            k = "if"
            for q in opts:
                if q != o:
                    L.append(f"\t{k} = {{ limit = {{ has_idea = {q} }} swap_ideas = {{ remove_idea = {q} add_idea = {o} }} }}")
                    k = "else_if"
            L += [f"\telse_if = {{ limit = {{ NOT = {{ has_idea = {o} }} }} add_ideas = {o} }}", "\tclr_country_flag = disable_cycle_costs", "}", ""]
    for r, b in DEPOSIT.items():
        L += [f"mdr_2020_dep_{r} = {{", f"\tif = {{ limit = {{ check_variable = {{ building_level@{b} < 1 }} }} add_building_construction = {{ type = {b} level = 1 instant_build = yes }} }}", "}", ""]
    # 7. European Union and euro
    L += ["# European Union and euro of August 2020 (Millennium Dawn's own ideas and effects).", "mdr_2020_eco_europe = {", "\tif = { limit = { ENG = { has_idea = EU_member } } ENG = { leaving_EU = yes } }"]
    L += [f"\tif = {{ limit = {{ country_exists = {t} {t} = {{ NOT = {{ has_idea = EU_member }} }} }} {t} = {{ set_variable = {{ europeanism = 0.6 }} add_ideas = EU_member }} }}" for t in EU_NEW]
    for t in EURO_NEW:
        L.append(f"\tif = {{ limit = {{ country_exists = {t} {t} = {{ NOT = {{ has_idea = euro }} }} }} {t} = {{ " + ("if = { limit = { has_idea = GRE_the_drachma_idea } remove_ideas = GRE_the_drachma_idea } if = { limit = { NOT = { has_idea = GRE_euro_adopted } } add_ideas = GRE_euro_adopted } " if t == "GRE" else "")
                 + "joining_the_euro = yes if = { limit = { NOT = { has_idea = euro } } add_ideas = euro } } }")
    L += ["\tupdate_eu_dirty_variable = yes", "}", ""]
    # 8. multinationals
    L += ["# Multinationals: levels of 2020 where they changed. 0 leaves the country.", "mdr_2020_eco_mnc = {"]
    for cid, h in HOSTS.items():
        for t, l in h.items():
            nat = {a.split()[0]: a.split()[1] for a in MNC_NAT.get(cid, "").split(";") if a.strip()}.get(t)
            L.append(f"\tif = {{ limit = {{ country_exists = {t} }} {t} = {{ set_variable = {{ mdr_mnc_{cid} = {l} }}" + (f" set_variable = {{ mdr_mnc_{cid}_nat = {nat} }}" if nat else "")
                     + (f" if = {{ limit = {{ NOT = {{ is_in_array = {{ array = global.mdr_mnc_{cid}_h value = THIS }} }} }} add_to_array = {{ global.mdr_mnc_{cid}_h = THIS }} }}" if l or nat else "") + " } }")
    L += ["}", "", *levers()]
    for t, extra, b, got, want in check_buildings("\n".join(L)):
        ERR.append(f"{t}: {b} {got} de {want} (con {extra} de mas por los enfoques)")
    if ERR:
        return False
    OUT.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    rep = ["Inicio del 17 de agosto de 2020: resumen de make_2020_economy.py. PIB en miles de millones, escala de MD (Banco Mundial 2019 x 0,859).",
           "pais | PIB objetivo | antes de calibrar | factor | PIB/hab (miles) | poblacion (M) | productividad | civiles | oficinas | militares | astilleros | fosiles/nucl/renov | energia (oferta/uso) | desempleo | deuda % | tasa % | ciclo | resultado fiscal % (casos malos) | impuestos | escala | palancas exportacion, civil, defensa, recaudacion | *=estimado"]
    for t in sorted(COUNTRIES, key=lambda t: -TARGET[t]):
        x, n, m = INFO[t], INFO[t]["n"], INFO[t]["n0"]
        a = lambda b: f"{m[b]}>{n[b]}"
        rep.append(f"{t}{'*' if t in EST_TAGS else ''} | {TARGET[t]:.1f} | {x['raw']:.1f} | {x['f']:.2f} | {GPC[t]:.1f} | {POP[t]:.2f} | {P0[t]:.0f}>{PROD[t]:.0f} | {a('industrial_complex')} | {a('offices')} | {a('arms_factory')} | {a('dockyard')} | "
                   f"{n['fossil_powerplant']}/{n['nuclear_reactor']}/{n['renewable_energy_infra']} | {x['gen'] / x['use']:.2f} | {x['un']:.0%} | {DEBT[t]:.0f} | {interest(t):g} | {cycle(t)} | "
                   f"{BUDGET[t][0]:.1f} ({BUDGET[t][3]:.0f} a {BUDGET[t][4]:.0f}) | {BUDGET[t][1][0]}/{BUDGET[t][1][1]} | x{SCALED[t]:.2f} | " + " ".join(f"{BUDGET[t][2][k]:+.2f}" for k in ("exp", "civ", "def", "tax")))
    REPORT.write_text("\n".join(rep) + "\n", encoding="utf-8", newline="\n")
    print("espacios extra:", len(extra), "estados;", "deuda estimada:", " ".join(sorted(EST_DEBT)), "; reservas estimadas:", " ".join(sorted(EST_RES)))
    return True


def save_run(path):
    """Guarda el resultado fiscal y la energia que midio el diagnostico en la primera pasada de una partida."""
    text = Path(path).read_text(encoding="utf-8", errors="replace").split("MDR 2020 ECO FIN")[0]
    res = {t: float(v) for t, v in re.findall(r"FALLA: (\w{3}) resultado fiscal ([-\d.]+)", text) + re.findall(r"OK: (\w{3}) PIB.*?resultado ([-\d.]+)", text)}
    en = {t: float(v) for t, v in re.findall(r"FALLA: (\w{3}) energia cubierta ([\d.]+)", text) + re.findall(r"OK: (\w{3}) PIB.*?energia ([\d.]+)", text)}
    RUN_FILE.write_text(json.dumps({"_origen": "game.log de un inicio de 2020 con diagnostico, 18 de agosto de 2020; impuestos de 4 a 41 y de 6 a 43, con MICROSTATE_fix",
                                    "resultado": dict(sorted(res.items())), "energia": dict(sorted(en.items()))}, indent=0), encoding="utf-8", newline="\n")
    print("guardado", RUN_FILE.relative_to(MOD), len(res), "paises")


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--registro":
        save_run(sys.argv[2])
        sys.exit()
    validate()
    done = not ERR and write()
    for x in ERR:
        print("ERROR", x)
    for x in WARN:
        print("aviso", x)
    e = check_2000()
    print(f"simulador contra la partida real de 2000: mediana {e[len(e) // 2][0]:.3f}, 80% central de {e[len(e) // 10][0]:.2f} a {e[-len(e) // 10][0]:.2f} ({len(e)} paises)")
    fs = sorted((x["f"], t) for t, x in INFO.items())
    print(f"factores: {len(fs)} paises, {sum(.7 <= f <= 1.4 for f, _ in fs)} entre 0,7 y 1,4; menores {[(t, round(f, 2)) for f, t in fs[:8]]}, mayores {[(t, round(f, 2)) for f, t in fs[-4:]]}")
    lev = [t for t in COUNTRIES if any(abs(v) > .01 for v in BUDGET[t][2].values())]
    far = [(t, round(BUDGET[t][3]), round(BUDGET[t][4])) for t in COUNTRIES if TARGET[t] > 1 and not (-9 <= BUDGET[t][3] and BUDGET[t][4] <= 7)]
    print(f"presupuesto: {len(COUNTRIES)} paises, {len(lev)} usan palancas; fuera de rango solo en los casos malos: {far}")
    print(f"granos: {GRAIN0:.0%} -> {GRAIN:.0%} de lo que come el mundo")
    print("productividad media mundial", round(sum(PROD[t] * POP[t] for t in COUNTRIES) / sum(POP.values())), "| energia bajo 1:", [(t, round(x["gen"] / x["use"], 2)) for t, x in INFO.items() if x["gen"] < x["use"]])
    print("recursos (yacimientos 2000 -> 2020):", {r: (round(a), round(b)) for r, (a, b) in report_res.items()}, "| combustible en petroleo:", round(sum(x["fuel"] for x in INFO.values()) / 16))
    for b in ("industrial_complex", "offices", "microchip_plant", "composite_plant", "mdr_cropland", "mdr_uranium_mine", "mdr_rare_earth_complex", "fossil_powerplant"):
        print(f"  {b}: {sum(x['n0'][b] for x in INFO.values())} -> {sum(x['n'][b] for x in INFO.values())}", end=";")
    print()
    if not done:
        sys.exit("No se escribio nada.")
    print("Escrito", OUT.relative_to(MOD), "y", REPORT.relative_to(MOD))

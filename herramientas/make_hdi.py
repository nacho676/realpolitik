"""Human Development Index at game start (2000): target per country.

Source: UNDP Human Development Report 2002 (HDI of the year 2000), typed in below by ISO3; values are rounded to
3 decimals and some are approximate. Countries without a figure get an estimate from their 2000 GDP per capita
(World Bank PPP, herramientas/datos_economia/wb_pc.json), flagged in the comment of each line.

The 17 August 2020 start uses the HDI of 2019 (targets_2020, datos_economia/datos_2020.json).

Writes common/scripted_effects/mdr_hdi_gen.txt (mdr_hdi_targets and mdr_hdi_targets_2020, global scope, one of them called once at start). Run:
    python herramientas/make_hdi.py
"""
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import make_real_economy as R  # noqa: E402  (ISO table, tag list, World Bank reader)

OUT = R.MOD / "common" / "scripted_effects" / "mdr_hdi_gen.txt"

HDI = {
    "GNB": .349, "STP": .632, "KNA": .814, "LCA": .772, "VCT": .733,
    "NOR": .942, "SWE": .941, "AUS": .939, "CAN": .937, "NLD": .938, "BEL": .937, "ISL": .936, "USA": .934,
    "JPN": .932, "IRL": .930, "CHE": .928, "GBR": .928, "FIN": .930, "AUT": .929, "LUX": .930, "FRA": .928,
    "DNK": .926, "NZL": .917, "DEU": .921, "ESP": .918, "ITA": .916, "ISR": .905, "HKG": .889, "GRC": .892,
    "SGP": .885, "CYP": .891, "KOR": .879, "PRT": .874, "SVN": .881, "MLT": .866, "BRB": .888, "BRN": .872,
    "CZE": .861, "ARG": .849, "SVK": .836, "HUN": .837, "URY": .831, "POL": .841, "CHL": .831, "BHR": .839,
    "KWT": .820, "CRI": .820, "EST": .826, "LTU": .808, "QAT": .826, "ARE": .816, "HRV": .803, "MEX": .796,
    "LVA": .791, "BGR": .795, "PAN": .784, "TTO": .802, "ROU": .775, "MYS": .790, "BLR": .780, "RUS": .779,
    "SAU": .769, "BRA": .757, "COL": .763, "VEN": .770, "PER": .747, "THA": .762, "TUR": .734, "UKR": .753,
    "KAZ": .765, "LBN": .758, "MKD": .780, "JAM": .742, "PHL": .751, "IRN": .719, "CHN": .712, "LKA": .731,
    "JOR": .743, "SYR": .685, "EGY": .648, "DZA": .704, "TUN": .740, "MAR": .606, "IND": .577, "IDN": .684,
    "VNM": .688, "ZAF": .684, "BOL": .672, "HND": .634, "NIC": .631, "GTM": .625, "PAK": .527, "BGD": .510,
    "NPL": .504, "KEN": .513, "GHA": .563, "NGA": .462, "ETH": .362, "MOZ": .318, "MLI": .337, "NER": .292,
    "SLE": .275, "BDI": .324, "TZA": .435, "UGA": .489, "ZMB": .434, "ZWE": .551, "COD": .428, "AGO": .377,
    "SEN": .430, "CIV": .431, "CMR": .501, "SDN": .490, "YEM": .450, "HTI": .454, "MMR": .549, "KHM": .538,
    "LAO": .525, "MNG": .655, "UZB": .675, "BFA": .299, "TCD": .350, "ECU": .731, "PRY": .738, "DOM": .722,
    "SLV": .704, "CUB": .783, "GEO": .741, "ARM": .729, "AZE": .722, "MDA": .700, "KGZ": .698, "TJK": .672,
    "TKM": .741, "OMN": .770, "LBY": .783, "IRQ": .590, "BWA": .614, "NAM": .627, "GAB": .632, "LSO": .510,
    "MWI": .388, "RWA": .419, "SOM": .340, "ERI": .430, "TGO": .489, "BEN": .420, "GIN": .425, "MRT": .448,
    "LBR": .380, "GMB": .440, "PNG": .540, "FJI": .733, "BTN": .520, "PRK": .700, "ALB": .735, "BIH": .720,
    "SRB": .760, "MDV": .745, "GUY": .720, "SUR": .760, "BLZ": .777, "BHS": .812,
}


def cube(x):
    return x ** (1 / 3)


def income_index(gdpc_k):
    return max(0.0, min(1.0, math.log(10 * gdpc_k) / math.log(750)))


# 2020 start: tags split from a country, with the points they stand below or above it (all estimates).
SPLIT_2020 = {"HOU": ("YEM", -.012), "HOR": ("LBY", -.013), "ROJ": ("SYR", -.021), "NUS": ("SYR", -.057), "FSA": ("SYR", -.043), "DPR": ("UKR", -.049), "LPR": ("UKR", -.058),
              "KUR": ("IRQ", .031), "NKR": ("ARM", -.037), "ABK": ("GEO", -.061), "SOO": ("GEO", -.083), "PMR": ("MDA", -.017), "NCY": ("CYP", -.071), "HAM": ("PSE", -.013),
              "HEZ": ("LBN", -.019), "SML": ("SOM", .043), "PUN": ("SOM", .021), "AIA": ("SOM", -.037), "TAL": ("AFG", -.041), "SHA": ("MAR", -.107), "KAC": ("MMR", -.013),
              "KAR": ("MMR", -.049), "SHN": ("MMR", -.021), "WAA": ("MMR", -.053)}
FIXED_2020 = {"TAI": .916, "NKO": .583, "KOS": .742, "MNC": .938, "SMA": .853, "HLS": .902, "MAC": .922, "FAO": .927, "GRN": .823, "SOM": .381}
ISO_2020 = {"BFA": "BFA", "GUB": "GNB", "LUX": "LUX", "SAO": "STP", "STK": "KNA", "STL": "LCA", "STV": "VCT", "VIE": "VNM", "SSU": "SSD"}


def targets_2020(countries):
    """HDI of 2019 (UNDP, Our World in Data) for the 17 August 2020 start."""
    data = json.loads((R.DATA / "datos_2020.json").read_text(encoding="utf-8"))["paises"]
    _, by_name = R.wb_values("wb_gdp.json")
    out = ["", "# HDI of 2019 (UNDP) for the 17 August 2020 start. 'est' = estimated.", "mdr_hdi_targets_2020 = {"]
    n = 0
    for tag in sorted(countries):
        name = countries[tag][0]
        iso, note = ISO_2020.get(tag) or (None if tag in R.SKIP else R.ISO.get(tag) or by_name.get(name.lower())), ""
        if tag in SPLIT_2020:
            v, note = data[SPLIT_2020[tag][0]].get("hdi2019", .5) + SPLIT_2020[tag][1], " est"
        elif tag in FIXED_2020:
            v, note = FIXED_2020[tag], " est"
        else:
            v = data.get(iso or "", {}).get("hdi2019")
        if v:
            n += 1
            out.append(f"\tif = {{ limit = {{ country_exists = {tag} }} {tag} = {{ set_variable = {{ mdr_hdi_target = {v:.3f} }} }} }} # {name}{note}")
    print(f"HDI 2020 start: {n} countries")
    return out + ["}"]


def main():
    gdp, by_name = R.wb_values("wb_gdp.json")
    pc, _ = R.wb_values("wb_pc.json")
    countries = R.md_countries()
    lines = [
        "# Generated by herramientas/make_hdi.py - do not edit by hand.",
        "# HDI of the year 2000 (UNDP HDR 2002; some values approximate). Lines marked 'est' are estimated from GDP per capita.",
        "mdr_hdi_targets = {",
    ]
    real = est = 0
    for tag in sorted(countries):
        if tag in R.SKIP:
            continue
        iso = ISO_2020.get(tag) or R.ISO.get(tag) or by_name.get(countries[tag][0].lower())
        if not iso:
            continue
        if iso in HDI:
            v, note = HDI[iso], ""
            real += 1
        elif iso in pc:
            v, note = 0.135 + 0.84 * income_index(pc[iso] / 1000), " est"
            est += 1
        else:
            continue
        lines.append(f"\tif = {{ limit = {{ country_exists = {tag} }} {tag} = {{ set_variable = {{ mdr_hdi_target = {v:.3f} }} }} }}"
                     f" # {countries[tag][0]} ({iso}){note}")
    lines.append("}")
    lines += targets_2020(countries)
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"HDI table: {real} real, {est} estimated")


if __name__ == "__main__":
    main()

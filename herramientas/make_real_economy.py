"""Real 2000 economy: GDP and public debt for every country at game start.

Sources (saved in herramientas/datos_economia/):
  wb_gdp.json   World Bank NY.GDP.MKTP.PP.KD, GDP PPP in constant international dollars, year 2000
  wb_pc.json    World Bank NY.GDP.MKTP.PP.KD per capita, only to find Millennium Dawn's scale
  imf_debt.json IMF GGXWDG_NGDP, general government gross debt as % of GDP
  EST, EST_DEBT and RATE below are estimates by hand (interest really paid on the debt, small countries without data)

Millennium Dawn measures GDP in billions of PPP dollars of an older base year: its starting gdp_per_capita
values are the World Bank figures times about 0.85. The scale factor is measured here (median of MD / World Bank)
so our targets stay on MD's scale and budgets keep their balance.

Writes common/scripted_effects/mdr_real_economy_gen.txt. Run:
    python herramientas/make_real_economy.py
"""
import json
import os
import re
import statistics
from pathlib import Path

MOD = Path(__file__).resolve().parent.parent
MD = MOD.parent / "Millennium-Dawn-2.0.3"
DATA = MOD / "herramientas" / "datos_economia"
OUT = MOD / "common" / "scripted_effects" / "mdr_real_economy_gen.txt"

# MD tag -> ISO3 where the names differ (only countries that existed in 2000)
ISO = {
    "BAH": "BHS", "BOS": "BIH", "BRM": "MMR", "BRU": "BRN", "CNG": "COG", "CUB": "CUB", "CZE": "CZE",
    "DJI": "DJI", "DRC": "COD", "EGY": "EGY", "ERI": "ERI", "FYR": "MKD", "GAM": "GMB", "HKG": "HKG",
    "HOL": "NLD", "KOR": "KOR", "KYR": "KGZ", "LAO": "LAO", "LIC": "LIE", "MAC": "MAC", "MNC": "MCO",
    "NAU": "NRU", "NKO": "PRK", "PAL": "PSE", "PER": "IRN", "SLO": "SVK", "SOM": "SOM", "SOV": "RUS",
    "SWA": "SWZ", "SYR": "SYR", "TAI": "TWN", "TIM": "TLS", "TRI": "TTO", "TUR": "TUR", "USA": "USA",
    "VEN": "VEN", "VER": "CPV", "YEM": "YEM", "MIC": "FSM", "GUB": "GNB", "LUX": "LUX", "SAO": "STP", "STK": "KNA",
    "STL": "LCA", "STV": "VCT",
}
# No World Bank figure for 2000, and MD's own gives impossible incomes per head (3.1 million dollars in the Vatican, 138,000 in the
# Faroes). South Ossetia keeps MD's (118,000 a head): its exports alone are worth many times its real GDP. Estimates by hand, already on MD's scale, in billions.
EST = {
    "HLS": 0.063, "LIC": 3.6, "MNC": 4.4, "FAO": 1.53, "ABK": 0.53, "NCY": 3.1, "SHA": 0.34, "PMR": 2.3, "SHN": 0.46, "HAM": 4.7,
    "IEK": 0.27, "DJI": 1.9, "KOS": 3.7, "PUK": 2.1, "NKR": 0.47,
}
EST_DEBT = {"HLS": 3.0, "FAO": 47.0, "DJI": 71.0}
# What each State really paid on its public debt around 2000 (interest bill over debt, %), estimates by hand. MD charges ten points per 100% of
# debt whoever owes it, which made Japan pay 13%. Countries without a row: concessional_rate() or MD's own rule.
RATE = {
    "USA": 6.2, "JAP": 2.7, "GER": 5.6, "FRA": 5.4, "ENG": 6.3, "ITA": 6.0, "SPR": 5.7, "POR": 5.7, "GRE": 7.6, "IRE": 5.1, "BEL": 6.1, "HOL": 5.8,
    "AUS": 5.6, "FIN": 5.7, "DEN": 6.4, "SWE": 6.6, "NRY": 5.3, "SWI": 3.7, "LUX": 4.6, "CAN": 7.6, "AST": 6.9, "NZL": 6.8, "ICE": 7.4, "MLT": 6.1,
    "CYP": 6.0, "ISR": 6.6, "KOR": 6.9, "TAI": 5.4, "SIN": 3.6, "HKG": 5.9, "CZE": 6.4, "SLV": 7.2, "SLO": 8.6, "POL": 8.8, "HUN": 9.7, "EST": 5.2,
    "LAT": 7.1, "LIT": 7.3, "CRO": 6.2, "ROM": 13.7, "BUL": 5.7, "FYR": 4.4, "ALB": 8.3, "BOS": 3.1, "SER": 6.7, "SOV": 7.7, "UKR": 8.1, "BLR": 6.9,
    "MLV": 9.3, "GEO": 4.7, "ARM": 3.2, "AZE": 2.9, "KAZ": 6.1, "TUR": 14.9, "ARG": 9.4, "BRA": 14.3, "MEX": 9.8, "CHL": 7.1, "COL": 10.7, "PRU": 6.3,
    "URG": 7.7, "PAR": 5.6, "BOL": 4.1, "ECU": 9.6, "VEN": 10.9, "CUB": 5.1, "JAM": 15.7, "DOM": 6.2, "COS": 11.7, "PAN": 7.2, "GUA": 6.8, "ELS": 6.4,
    "HON": 3.7, "NIC": 3.3, "BLZ": 7.6, "TRI": 8.7, "BAR": 7.1, "BAH": 6.8, "RAJ": 9.7, "PAK": 8.9, "BAN": 4.3, "SRI": 9.1, "NEP": 2.7, "CHI": 3.4,
    "IND": 8.9, "PHI": 9.3, "SIA": 5.8, "MAY": 5.9, "VIE": 3.1, "LAO": 1.7, "CBD": 1.4, "MON": 2.3, "BRM": 5.9, "EGY": 7.8, "MOR": 7.1, "ALG": 5.6,
    "TUN": 5.9, "LBA": 3.3, "JOR": 4.4, "LEB": 12.7, "SYR": 3.8, "IRQ": 4.6, "PER": 7.6, "SAU": 6.1, "KUW": 6.2, "OMA": 6.3, "BHR": 6.4, "QAT": 7.1,
    "UAE": 5.3, "SAF": 12.2, "NIG": 6.4, "GAH": 9.7, "KEN": 8.2, "ZIM": 17.3, "NAM": 9.6, "BOT": 4.1, "MRT": 8.3, "GAB": 6.1, "CDI": 4.3, "CNG": 4.4,
    "AGL": 6.6, "SUD": 1.6,
}


def concessional_rate(gdpc, ratio):
    """Poor, very indebted countries owed almost everything to the World Bank and other States, on soft terms."""
    return 1.9 if gdpc is not None and gdpc < 3.4 and ratio > 43 else None


# tags that share a name with a World Bank entry but are not that country in 2000
SKIP = {"SSU", "KOS", "PTR", "CAT", "SCO", "QUE", "TEX", "CAL", "FLA", "NYK", "HWI", "ASK", "WAS", "NIR"}


def wb_values(name):
    rows = json.loads((DATA / name).read_text(encoding="utf-8"))[1]
    return ({r["countryiso3code"]: r["value"] for r in rows if r["value"]},
            {r["country"]["value"].lower(): r["countryiso3code"] for r in rows})


def md_countries():
    out = {}
    for f in sorted(os.listdir(MD / "history" / "countries")):
        tag, name = f[:3], f[6:-4]
        text = (MD / "history" / "countries" / f).read_text(encoding="utf-8", errors="replace")
        pc = re.search(r"gdp_per_capita\s*=\s*([\d.]+)", text)
        out[tag] = (name, float(pc.group(1)) if pc else None)
    return out


def main():
    gdp, by_name = wb_values("wb_gdp.json")
    pc, _ = wb_values("wb_pc.json")
    imf = json.loads((DATA / "imf_debt.json").read_text(encoding="utf-8"))["values"]["GGXWDG_NGDP"]
    countries = md_countries()

    iso_of = {}
    for tag, (name, _) in countries.items():
        if tag in SKIP:
            continue
        iso = ISO.get(tag) or by_name.get(name.lower())
        if iso:
            iso_of[tag] = iso

    ratios = [mdpc / (pc[iso] / 1000) for tag, iso in iso_of.items()
              if (mdpc := countries[tag][1]) and iso in pc]
    scale = statistics.median(ratios)

    def debt_ratio(iso):
        years = imf.get(iso, {})
        for y in ("2000", "2001", "1999"):
            if y in years:
                return years[y]
        return None

    lines = [
        "# Generated by herramientas/make_real_economy.py - do not edit by hand.",
        f"# GDP: World Bank 2000 PPP x {scale:.3f} (Millennium Dawn's scale, measured on {len(ratios)} countries).",
        "# Debt: IMF general government gross debt, % of GDP, 2000.",
        "mdr_real_economy_targets = {",
    ]
    n_gdp = n_debt = 0
    bad = sorted(t for t in (*EST, *EST_DEBT, *RATE) if t not in countries)
    if bad:
        raise SystemExit("unknown tags: " + " ".join(bad))
    for tag in sorted({*iso_of, *EST, *RATE}):
        iso = iso_of.get(tag)
        body = []
        target = gdp[iso] * scale / 1e9 if iso and iso in gdp else EST.get(tag)
        if target:
            body.append(f"set_variable = {{ mdr_gdp_target = {target:.3f} }}")
            n_gdp += 1
        r = debt_ratio(iso)
        if r is None:
            r = EST_DEBT.get(tag)
        if r is not None:
            body.append(f"set_variable = {{ mdr_debt_ratio_2000 = {r:.1f} }}")
            n_debt += 1
        rate = RATE.get(tag) or concessional_rate(pc[iso] * scale / 1000 if iso in pc else None, r or 0)
        if rate:
            body.append(f"set_variable = {{ mdr_debt_real_rate = {rate:.1f} }}")
        if body:
            lines.append(f"\tif = {{ limit = {{ country_exists = {tag} }} {tag} = {{ {' '.join(body)} }} }}"
                         f" # {countries[tag][0]} ({iso or 'estimate'})")
    lines.append("}")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    missing = sorted(t for t in iso_of if iso_of[t] not in gdp)
    print(f"scale {scale:.3f}; GDP for {n_gdp}, debt for {n_debt} countries")
    print("No World Bank GDP (MD's own GDP kept):", " ".join(missing))


if __name__ == "__main__":
    main()

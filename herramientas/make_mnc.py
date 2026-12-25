"""Multinationals (Realpolitik): company table and generator.

Writes:
  common/scripted_effects/mdr_mnc_gen.txt   seed at start, monthly loop per company
  localisation/{spanish,english}/mdr_mnc_gen_l_*.yml   company and decision names
Rules live in common/scripted_effects/mdr_mnc.txt and MULTINACIONALES.md.

Run from the mod folder:  python herramientas/make_mnc.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Host share of profit (royalties + taxes) by sector, and the resource an extractive company needs to be invited.
SECTORS = {
    "oil": dict(take=0.37, resource="oil", es="petróleo y gas", en="oil and gas"),
    "mining": dict(take=0.37, resource="steel", es="minería", en="mining"),
    "uranium": dict(take=0.37, resource="uranium", es="uranio", en="uranium"),
    "agro": dict(take=0.23, resource=None, es="alimentos", en="food"),
    "industry": dict(take=0.23, resource=None, es="industria", en="manufacturing"),
    "tech": dict(take=0.23, resource=None, es="tecnología", en="technology"),
    "retail": dict(take=0.23, resource=None, es="comercio minorista", en="retail"),
    "shipping": dict(take=0.23, resource=None, es="transporte marítimo", en="shipping"),
    "pharma": dict(take=0.23, resource=None, es="farmacia", en="pharmaceuticals"),
    "rare": dict(take=0.37, resource="rare_earths", es="tierras raras", en="rare earths"),
}
EXTRACTIVE = {"oil", "mining", "uranium", "rare"}
WEST = {"USA", "ENG", "FRA", "GER", "HOL", "ITA", "SPR", "SWI", "CAN", "AST", "JAP", "FIN", "NRY", "SWE", "DEN"}

# id, name, headquarters, sector, net profit in 2000 (billions of dollars, approximate), hosts {tag: level 1-5}
COMPANIES = [
    ("exxonmobil", "ExxonMobil", "USA", "oil", 17.7,
     dict(NIG=4, AGL=3, QAT=3, CAN=3, ENG=2, NRY=2, KAZ=2, IND=2, VEN=2, AST=2, EGU=3)),
    ("shell", "Royal Dutch Shell", "HOL", "oil", 12.7,
     dict(NIG=5, OMA=4, BRU=4, MAY=3, ENG=3, NRY=2, CAN=2, USA=3, AST=2, PHI=1, GAB=2)),
    ("bp", "BP", "ENG", "oil", 11.9,
     dict(USA=4, AZE=4, AGL=3, EGY=3, TRI=4, COL=3, NRY=2, ALG=2, IND=2, ARG=2, VEN=1)),
    ("total", "TotalFinaElf", "FRA", "oil", 7.0,
     dict(NIG=3, AGL=4, GAB=4, CNG=4, QAT=2, IND=3, NRY=2, ENG=2, VEN=2, KAZ=2, LBA=2)),
    ("chevron", "Chevron", "USA", "oil", 5.2,
     dict(KAZ=4, NIG=3, AGL=4, AST=2, IND=3, VEN=2, SIA=2, ENG=1)),
    ("eni", "Eni", "ITA", "oil", 5.8,
     dict(LBA=4, ALG=3, EGY=4, NIG=3, KAZ=3, CNG=3, AGL=2, NRY=1, VEN=1)),
    ("repsol", "Repsol YPF", "SPR", "oil", 2.1,
     dict(ARG=5, BOL=3, ALG=2, VEN=2, LBA=2, TRI=2, PRU=2)),
    ("lukoil", "LUKoil", "SOV", "oil", 3.0,
     dict(AZE=2, KAZ=2, EGY=1, ROM=1)),
    ("bhp", "BHP", "AST", "mining", 1.5,
     dict(CHL=4, PRU=2, CAN=2, USA=2, BRA=1, COL=2)),
    ("riotinto", "Rio Tinto", "ENG", "mining", 1.7,
     dict(AST=5, USA=3, CAN=3, IND=3, NAM=3, SAF=2, BRA=1)),
    ("angloamerican", "Anglo American", "ENG", "mining", 2.1,
     dict(SAF=5, CHL=3, BOT=3, NAM=2, ZAM=2, VEN=1, COL=2)),
    ("glencore", "Glencore", "SWI", "mining", 0.6,
     dict(COL=2, KAZ=2, PRU=2, ZAM=2, AST=2, SAF=2)),
    ("freeport", "Freeport-McMoRan", "USA", "mining", 0.15,
     dict(IND=5, PRU=2)),
    ("cogema", "Cogema", "FRA", "uranium", 0.9,
     dict(NGR=5, CAN=3, KAZ=2)),
    ("cameco", "Cameco", "CAN", "uranium", 0.1,
     dict(USA=2, KAZ=2)),
    ("cargill", "Cargill", "USA", "agro", 0.6,
     dict(ARG=3, BRA=3, RAJ=2, CHI=2, ENG=2, AST=2, MAY=2, CAN=2)),
    ("nestle", "Nestlé", "SWI", "agro", 3.8,
     dict(USA=4, FRA=3, GER=3, BRA=3, MEX=3, RAJ=2, CHI=2, ENG=3, JAP=2, PHI=2, ARG=2)),
    ("unilever", "Unilever", "HOL", "agro", 1.1,
     dict(ENG=4, RAJ=4, BRA=3, IND=3, USA=3, CHI=2, SAF=2, NIG=2)),
    ("cocacola", "Coca-Cola", "USA", "agro", 2.2,
     dict(MEX=4, BRA=3, CHI=2, JAP=3, GER=2, PHI=2, RAJ=2, SAF=2, ARG=2)),
    ("toyota", "Toyota", "JAP", "industry", 4.5,
     dict(USA=4, CAN=2, ENG=2, FRA=1, SIA=3, TUR=2, CHI=2, BRA=1, AST=2, IND=2)),
    ("volkswagen", "Volkswagen", "GER", "industry", 2.0,
     dict(CHI=4, BRA=4, MEX=4, SPR=3, CZE=4, SLO=2, ARG=2, SAF=2)),
    ("gm", "General Motors", "USA", "industry", 4.5,
     dict(GER=3, CAN=4, MEX=3, BRA=3, CHI=3, ENG=2, AST=2)),
    ("siemens", "Siemens", "GER", "industry", 7.4,
     dict(USA=3, CHI=3, ENG=2, FRA=2, BRA=2, RAJ=2, AST=1, SAF=1)),
    ("walmart", "Walmart", "USA", "retail", 6.3,
     dict(MEX=4, CAN=3, ENG=3, GER=2, BRA=1, CHI=1, ARG=1)),
    ("intel", "Intel", "USA", "tech", 10.5,
     dict(IRE=4, ISR=4, MAY=3, CHI=2, COS=3, PHI=2)),
    ("samsung", "Samsung Electronics", "KOR", "tech", 5.0,
     dict(CHI=3, USA=2, MEX=1, VIE=1, RAJ=1, HUN=1)),
    ("foxconn", "Foxconn", "TAI", "tech", 0.6,
     dict(CHI=5, MEX=1, CZE=1)),
    ("nokia", "Nokia", "FIN", "tech", 3.9,
     dict(CHI=3, USA=1, GER=1, HUN=1, MEX=1, KOR=1)),

    # ---- Added 4 Dec 2026. A host value is a level, or (level, year it opens). A company with born=Y does not
    # exist before Y (EXTRA); curve = (year, net profit in billions) points, linear in between, flat after the last.
    # Profit is what the company makes outside its home country (rough figures).
    ("petrochina", "PetroChina", "CHI", "oil", 6.1,
     dict(SUD=4, KAZ=2, VEN=1)),
    ("gazprom", "Gazprom", "SOV", "oil", 3.3,
     dict(UKR=3, BLR=3, GER=3, TUR=2, HUN=1, SLO=1)),
    ("aramco", "Saudi Aramco", "SAU", "oil", 7.9,
     dict(KOR=3, JAP=2, CHI=2, USA=3, PHI=1)),
    ("petrobras", "Petrobras", "BRA", "oil", 5.4,
     dict(BOL=3, AGL=2, ARG=2, NIG=1)),
    ("equinor", "Equinor (Statoil)", "NRY", "oil", 3.2,
     dict(AGL=2, AZE=2, ENG=2, NIG=1, CAN=2, USA=1)),
    ("rosatom", "Rosatom", "SOV", "uranium", 0.9,
     dict(KAZ=2, CHI=2, RAJ=3, PER=3, TUR=(1, 2010))),
    ("kazatomprom", "Kazatomprom", "KAZ", "uranium", 0.4,
     dict(CHI=2, SOV=1, FRA=1)),
    ("northern_re", "China Northern Rare Earth", "CHI", "rare", 0.05,
     dict(MON=(1, 2010), SOV=(1, 2012))),
    ("lynas", "Lynas", "AST", "rare", 0.05,
     dict(MAY=2)),
    ("albemarle", "Albemarle", "USA", "mining", 0.1,
     dict(CHL=2, AST=(2, 2015))),
    ("sqm", "SQM", "CHL", "mining", 0.1,
     dict(ARG=1, CHI=1, AST=(1, 2017))),
    ("adm", "Archer Daniels Midland", "USA", "agro", 0.3,
     dict(BRA=3, ARG=2, CHI=1, GER=2, HOL=2)),
    ("syngenta", "Syngenta", "SWI", "agro", 0.4,
     dict(BRA=2, USA=2, RAJ=1, ARG=1)),
    ("tata", "Tata Group", "RAJ", "industry", 0.9,
     dict(ENG=2, USA=1, SAF=1)),
    ("byd", "BYD", "CHI", "industry", 0.4,
     dict(RAJ=1, TUR=(1, 2023), BRA=(2, 2024))),
    ("catl", "CATL", "CHI", "industry", 0.08,
     dict(GER=(2, 2022), HUN=(2, 2023))),
    ("tesla", "Tesla", "USA", "industry", 0.03,
     dict(CHI=(3, 2019), GER=(2, 2022), CAN=1)),
    ("boeing", "Boeing", "USA", "industry", 2.1,
     dict(AST=2, ENG=1, JAP=2, CAN=1)),
    ("airbus", "Airbus (EADS)", "FRA", "industry", 0.5,
     dict(ENG=2, GER=3, SPR=3, CHI=(1, 2008), USA=(1, 2015))),
    ("huawei", "Huawei", "CHI", "tech", 0.6,
     dict(SOV=2, RAJ=1, SIA=1, BRA=(1, 2005))),
    ("microsoft", "Microsoft", "USA", "tech", 9.4,
     dict(IRE=3, RAJ=2, CHI=2, SIN=2, ENG=2)),
    ("apple", "Apple", "USA", "tech", 0.8,
     dict(IRE=2, SIN=1, CHI=(3, 2007), RAJ=(1, 2017), VIE=(1, 2018))),
    ("google", "Google", "USA", "tech", 0.4,
     dict(IRE=3, RAJ=2, SIN=2, TAI=(1, 2012))),
    ("meta", "Meta", "USA", "tech", 0.2,
     dict(IRE=(2, 2009), SIN=(1, 2012), SWE=(1, 2011), DEN=(1, 2017))),
    ("amazon", "Amazon", "USA", "retail", 0.1,
     dict(GER=3, ENG=3, JAP=2, FRA=2, RAJ=(2, 2013))),
    ("tsmc", "TSMC", "TAI", "tech", 1.6,
     dict(USA=1, CHI=(1, 2004), JAP=(1, 2021), GER=(1, 2024))),
    ("asml", "ASML", "HOL", "tech", 0.4,
     dict(USA=1, KOR=1, TAI=1)),
    ("maersk", "Maersk", "DEN", "shipping", 1.1,
     dict(USA=3, CHI=2, SIN=2, HOL=2, ENG=1)),
    ("cosco", "COSCO", "CHI", "shipping", 0.2,
     dict(USA=1, HOL=1, SIN=1, GRE=(2, 2009))),
    ("pfizer", "Pfizer", "USA", "pharma", 3.7,
     dict(ENG=3, GER=2, FRA=2, JAP=2, IRE=3, BEL=3, CHI=2)),
    ("astrazeneca", "AstraZeneca", "ENG", "pharma", 2.2,
     dict(SWE=3, USA=3, FRA=2, CHI=2, JAP=1)),
    ("moderna", "Moderna", "USA", "pharma", 0.02,
     dict(CAN=(1, 2022), ENG=(1, 2022), AST=(1, 2023))),
    ("sinovac", "Sinovac", "CHI", "pharma", 0.01,
     dict(IND=(1, 2020), BRA=(1, 2020), TUR=(1, 2020), CHL=(1, 2020))),
]

# Companies that start later and/or change profit over time.
EXTRA = {
    "petrochina": dict(curve=[(2000, 6.1), (2008, 17.8), (2013, 21.9), (2020, 6.7), (2025, 12.4)]),
    "gazprom": dict(curve=[(2000, 3.3), (2008, 26.1), (2014, 8.5), (2021, 16.9), (2023, 4.1)]),
    "aramco": dict(curve=[(2000, 7.9), (2008, 14.4), (2014, 19.8), (2020, 11.3), (2024, 16.7)]),
    "petrobras": dict(curve=[(2000, 5.4), (2008, 18.9), (2013, 11.0), (2016, 0.9), (2019, 10.2), (2022, 36.6), (2024, 12.3)]),
    "equinor": dict(curve=[(2000, 3.2), (2008, 8.1), (2013, 5.0), (2018, 7.5), (2022, 28.7), (2024, 8.8)]),
    "rosatom": dict(born=2007, curve=[(2007, 0.9), (2015, 2.1), (2022, 4.2)]),
    "kazatomprom": dict(born=2009, curve=[(2009, 0.4), (2018, 0.7), (2022, 0.9)]),
    "northern_re": dict(curve=[(2000, 0.05), (2010, 0.2), (2021, 1.5), (2024, 0.2)]),
    "lynas": dict(born=2011, curve=[(2011, 0.05), (2019, 0.1), (2022, 0.5), (2024, 0.2)]),
    "albemarle": dict(curve=[(2000, 0.1), (2010, 0.2), (2018, 0.4), (2022, 2.7), (2024, 0.2)]),
    "sqm": dict(curve=[(2000, 0.1), (2010, 0.5), (2018, 0.4), (2022, 3.5), (2024, 0.3)]),
    "adm": dict(curve=[(2000, 0.3), (2008, 1.8), (2014, 1.3), (2022, 4.3), (2024, 1.8)]),
    "syngenta": dict(born=2001, curve=[(2001, 0.4), (2010, 1.4), (2016, 1.7), (2023, 1.1)]),
    "tata": dict(curve=[(2000, 0.9), (2008, 2.8), (2015, 4.1), (2023, 7.6)]),
    "byd": dict(born=2008, curve=[(2008, 0.4), (2015, 0.6), (2021, 0.6), (2023, 4.2), (2025, 5.9)]),
    "catl": dict(born=2011, curve=[(2011, 0.08), (2018, 0.7), (2021, 2.3), (2023, 6.8), (2025, 7.9)]),
    "tesla": dict(born=2003, curve=[(2003, 0.03), (2018, 0.05), (2020, 0.72), (2021, 5.5), (2022, 12.6), (2023, 15.0), (2025, 7.1)]),
    "boeing": dict(curve=[(2000, 2.1), (2007, 4.1), (2015, 5.2), (2018, 10.5), (2020, 1.0), (2024, 1.0)]),
    "airbus": dict(curve=[(2000, 0.5), (2008, 0.9), (2014, 2.7), (2019, 1.3), (2022, 4.2), (2024, 4.2)]),
    "huawei": dict(curve=[(2000, 0.6), (2010, 4.7), (2018, 8.9), (2022, 5.1), (2025, 7.4)]),
    "microsoft": dict(curve=[(2000, 9.4), (2008, 17.7), (2015, 12.2), (2020, 44.3), (2024, 88.1)]),
    "apple": dict(curve=[(2000, 0.8), (2007, 3.5), (2010, 14.0), (2012, 41.7), (2019, 55.3), (2022, 99.8), (2025, 93.7)]),
    "google": dict(born=2004, curve=[(2004, 0.4), (2008, 4.2), (2012, 10.7), (2016, 19.5), (2021, 76.0), (2024, 100.1)]),
    "meta": dict(born=2004, curve=[(2004, 0.01), (2009, 0.2), (2012, 0.5), (2014, 2.9), (2016, 10.2), (2021, 39.4), (2022, 23.2), (2025, 60.0)]),
    "amazon": dict(born=2003, curve=[(2003, 0.1), (2009, 0.6), (2015, 0.6), (2017, 3.0), (2019, 11.6), (2021, 33.4), (2022, 2.0), (2024, 59.2)]),
    "tsmc": dict(curve=[(2000, 1.6), (2005, 2.7), (2010, 5.1), (2015, 9.0), (2020, 17.6), (2022, 34.6), (2024, 37.2)]),
    "asml": dict(curve=[(2000, 0.4), (2007, 1.3), (2015, 2.3), (2020, 4.0), (2023, 8.4)]),
    "maersk": dict(curve=[(2000, 1.1), (2008, 3.9), (2012, 1.2), (2016, 0.5), (2021, 18.0), (2022, 29.2), (2024, 4.5)]),
    "cosco": dict(curve=[(2000, 0.2), (2007, 2.0), (2012, 0.4), (2018, 0.8), (2021, 3.7), (2024, 2.9)]),
    "pfizer": dict(curve=[(2000, 3.7), (2007, 8.1), (2012, 14.6), (2020, 9.6), (2021, 22.0), (2022, 31.4), (2024, 8.0)]),
    "astrazeneca": dict(curve=[(2000, 2.2), (2010, 8.4), (2015, 2.6), (2020, 3.2), (2024, 3.3)]),
    "moderna": dict(born=2010, curve=[(2010, 0.02), (2020, 0.05), (2021, 12.2), (2022, 8.4), (2023, 0.1)]),
    "sinovac": dict(born=2003, curve=[(2003, 0.01), (2009, 0.02), (2020, 0.2), (2021, 2.3), (2022, 0.9), (2023, 0.1)]),
    # Older companies whose real fortunes changed a lot.
    "nokia": dict(curve=[(2000, 3.9), (2007, 9.6), (2012, 0.3), (2016, 0.4), (2023, 2.0)]),
    "samsung": dict(curve=[(2000, 5.0), (2010, 13.9), (2018, 38.0), (2023, 12.0)]),
    "intel": dict(curve=[(2000, 10.5), (2010, 11.0), (2021, 19.9), (2024, 1.0)]),
}


def host_list(cid, hosts):
    """[(tag, level, year)] with the year the host opens (2000 = at the start of the game)."""
    born = EXTRA.get(cid, {}).get("born", 2000)
    out = []
    for tag, v in hosts.items():
        lv, yr = v if isinstance(v, tuple) else (v, born)
        out.append((tag, lv, max(yr, born)))
    return out


def per_level(profit_b, hosts):
    """Weekly profit per level, in millions (3 decimals is plenty at this scale)."""
    levels = sum(v[0] if isinstance(v, tuple) else v for v in hosts.values())
    return max(round(profit_b * 1000 / 52 / levels, 3), 0.001)


def curve_steps(curve, hosts):
    """[(year, weekly profit per level)] one entry per year from the first point to the last."""
    out = []
    for (y0, p0), (y1, p1) in zip(curve, curve[1:]):
        for y in range(y0, y1):
            out.append((y, per_level(p0 + (p1 - p0) * (y - y0) / (y1 - y0), hosts)))
    out.append((curve[-1][0], per_level(curve[-1][1], hosts)))
    return out


def gen_effects():
    out = ["# Generated by herramientas/make_mnc.py. Do not edit by hand.", ""]
    out += ["mdr_mnc_start = {", "\tif = { limit = { NOT = { has_global_flag = mdr_mnc_started } }",
            "\t\tset_global_flag = mdr_mnc_started"]
    for cid, _name, hq, _sec, _p, hosts in COMPANIES:
        for tag, lv, yr in host_list(cid, hosts):
            assert tag != hq, (cid, tag)
            if yr > 2000:
                continue
            out += [f"\t\tif = {{ limit = {{ country_exists = {tag} }}",
                    f"\t\t\t{tag} = {{",
                    f"\t\t\t\tset_variable = {{ mdr_mnc_{cid} = {lv} }}",
                    f"\t\t\t\tadd_to_array = {{ global.mdr_mnc_{cid}_h = THIS }}",
                    "\t\t\t}", "\t\t}"]
    out += ["\t\tmdr_mnc_world_monthly = yes", "\t}", "}", ""]

    # Births, hosts that open in a later year, and yearly profit curves. Runs every month before the tick.
    out += ["mdr_mnc_births = {"]
    for cid, _name, hq, _sec, _p, hosts in COMPANIES:
        born = EXTRA.get(cid, {}).get("born", 2000)
        if born > 2000:
            out += [f"\tif = {{ limit = {{ date > {born}.1.1 NOT = {{ has_global_flag = mdr_mnc_{cid}_born }} }}",
                    f"\t\tset_global_flag = mdr_mnc_{cid}_born", "\t}"]
        for tag, lv, yr in host_list(cid, hosts):
            if yr <= 2000:
                continue
            out += [f"\tif = {{ limit = {{ date > {yr}.1.1 NOT = {{ has_global_flag = mdr_mnc_{cid}_b_{tag} }} }}",
                    f"\t\tset_global_flag = mdr_mnc_{cid}_b_{tag}",
                    f"\t\tif = {{ limit = {{ country_exists = {tag} }}",
                    f"\t\t\t{tag} = {{",
                    f"\t\t\t\tif = {{ limit = {{ NOT = {{ has_country_flag = mdr_mnc_{cid}_out }} NOT = {{ check_variable = {{ mdr_mnc_{cid} > 0 }} }} }}",
                    f"\t\t\t\t\tset_variable = {{ mdr_mnc_{cid} = {lv} }}",
                    f"\t\t\t\t\tset_variable = {{ mdr_mnc_{cid}_frz = 0 }}",
                    f"\t\t\t\t\tif = {{ limit = {{ NOT = {{ is_in_array = {{ array = global.mdr_mnc_{cid}_h value = THIS }} }} }}",
                    f"\t\t\t\t\t\tadd_to_array = {{ global.mdr_mnc_{cid}_h = THIS }}",
                    "\t\t\t\t\t}", "\t\t\t\t}", "\t\t\t}", "\t\t}", "\t}"]
        if "curve" in EXTRA.get(cid, {}):
            out += [f"\tmdr_mnc_curve_{cid} = yes"]
    out += ["}", ""]

    for cid, _name, hq, _sec, _p, hosts in COMPANIES:
        curve = EXTRA.get(cid, {}).get("curve")
        if not curve:
            continue
        steps = curve_steps(curve, hosts)
        out += [f"mdr_mnc_curve_{cid} = {{"]
        for i, (yr, pw) in enumerate(reversed(steps)):
            kw = "if" if i == 0 else "else_if"
            out += [f"\t{kw} = {{ limit = {{ date > {yr}.1.1 }} set_variable = {{ global.mdr_mnc_pw_{cid} = {pw} }} }}"]
        out += [f"\telse = {{ set_variable = {{ global.mdr_mnc_pw_{cid} = {steps[0][1]} }} }}", "}", ""]

    out += ["mdr_mnc_tick_all = {"] + [f"\tmdr_mnc_tick_{c[0]} = yes" for c in COMPANIES] + ["}", ""]

    for cid, _name, hq, sec, profit, hosts in COMPANIES:
        pw = per_level(profit, hosts)
        pw_line = (f"\t\tset_temp_variable = {{ mdr_mnc_pw = global.mdr_mnc_pw_{cid} }}"
                   if "curve" in EXTRA.get(cid, {}) else f"\t\tset_temp_variable = {{ mdr_mnc_pw = {pw} }}")
        out += [f"mdr_mnc_tick_{cid} = {{",
                "\tset_temp_variable = { mdr_mnc_hq_sum = 0 }",
                "\tset_temp_variable = { mdr_mnc_hq_ok = 0 }",
                f"\tif = {{ limit = {{ country_exists = {hq} }}",
                f"\t\t{hq} = {{ save_event_target_as = mdr_mnc_hq }}",
                "\t\tset_temp_variable = { mdr_mnc_hq_ok = 1 }",
                "\t}",
                f"\tfor_each_scope_loop = {{ array = global.mdr_mnc_{cid}_h",
                f"\t\tset_temp_variable = {{ mdr_mnc_lv = mdr_mnc_{cid} }}",
                f"\t\tset_temp_variable = {{ mdr_mnc_frz = mdr_mnc_{cid}_frz }}",
                f"\t\tset_temp_variable = {{ mdr_mnc_nat = mdr_mnc_{cid}_nat }}",
                pw_line,
                f"\t\tset_temp_variable = {{ mdr_mnc_take = {SECTORS[sec]['take']} }}",
                f"\t\tset_temp_variable = {{ mdr_mnc_west = {1 if hq in WEST else 0} }}",
                f"\t\tset_temp_variable = {{ mdr_mnc_ext = {1 if sec in EXTRACTIVE else 0} }}",
                "\t\tset_temp_variable = { mdr_mnc_hol = 0 }",
                f"\t\tif = {{ limit = {{ has_country_flag = mdr_mnc_{cid}_new }} set_temp_variable = {{ mdr_mnc_hol = 1 }} }}",
                "\t\tmdr_mnc_host_step = yes",
                f"\t\tset_variable = {{ mdr_mnc_{cid} = mdr_mnc_lv }}",
                f"\t\tset_variable = {{ mdr_mnc_{cid}_frz = mdr_mnc_frz }}",
                "\t\tif = { limit = { check_variable = { mdr_mnc_left = 1 } }",
                f"\t\t\tset_country_flag = {{ flag = mdr_mnc_{cid}_out days = 1825 value = 1 }}",
                "\t\t}",
                "\t}",
                "\tif = { limit = { check_variable = { mdr_mnc_hq_ok = 1 } check_variable = { mdr_mnc_hq_sum > 0 } }",
                "\t\tevent_target:mdr_mnc_hq = {",
                "\t\t\tif = { limit = { NOT = { has_variable = mdr_mnc_income_m } } set_variable = { mdr_mnc_income_m = 0 } }",
                "\t\t\tadd_to_variable = { mdr_mnc_income_m = mdr_mnc_hq_sum }",
                "\t\t}",
                "\t}",
                "}", ""]
    return "\n".join(out)


def icon_for(cid, stock):
    """Own art (made by mnc_iconos_desde_png.py) when the sheet has been cut, else the stock decision icon."""
    return f"GFX_decision_mdr_mnc_{cid}" if (ROOT / f"gfx/interface/mdr/mnc/mdr_mnc_{cid}.dds").exists() else stock


def nat_avail(hq, sec, ind):
    """Conditions to nationalize (same for the decision and the tab)."""
    # Political power: with royalties, mixed firm or state monopoly an extractive company is cheaper to take.
    if sec in EXTRACTIVE:
        out = [f"{ind}custom_trigger_tooltip = {{ tooltip = mdr_mnc_nat_pp_tt mdr_mnc_can_pay_nat_ext = yes }}"]
    else:
        out = [f"{ind}has_political_power > 49"]
    out += [f"{ind}custom_trigger_tooltip = {{", f"{ind}\ttooltip = mdr_mnc_nat_cooldown_tt",
           f"{ind}\tNOT = {{ has_country_flag = mdr_mnc_nat_cooldown }}", f"{ind}}}"]
    if sec not in EXTRACTIVE:
        # Factories and brands: only in a war or embargo with the home country, or under a communist or nationalist government.
        out += [f"{ind}custom_trigger_tooltip = {{", f"{ind}\ttooltip = mdr_mnc_nat_need_tt", f"{ind}\tOR = {{",
                f"{ind}\t\thas_war_with = {hq}", f"{ind}\t\tis_embargoed_by = {hq}",
                f"{ind}\t\thas_government = communism", f"{ind}\t\thas_government = nationalist",
                f"{ind}\t}}", f"{ind}}}"]
    return out


def nat_effect(cid, hq, ind):
    c = next(c for c in COMPANIES if c[0] == cid)
    pw = per_level(c[4], c[5])
    pay = f"{ind}mdr_mnc_pay_nat_ext = yes" if c[3] in EXTRACTIVE else f"{ind}add_political_power = -50"
    return [pay,
            f"{ind}set_temp_variable = {{ mdr_rep_loss = mdr_mnc_{cid} }}",
            f"{ind}multiply_temp_variable = {{ mdr_rep_loss = {pw} }}",
            f"{ind}add_to_variable = {{ mdr_mnc_{cid}_nat = mdr_mnc_{cid} }}",
            f"{ind}set_variable = {{ mdr_mnc_{cid} = 0 }}",
            f"{ind}set_variable = {{ mdr_mnc_{cid}_frz = 0 }}",
            f"{ind}set_country_flag = {{ flag = mdr_mnc_{cid}_out days = 3650 value = 1 }}",
            f"{ind}set_country_flag = {{ flag = mdr_mnc_nat_cooldown days = 180 value = 1 }}",
            f"{ind}add_stability = 0.023",
            f"{ind}add_timed_idea = {{ idea = mdr_mnc_expropriation_risk days = 1825 }}",
            f"{ind}if = {{ limit = {{ country_exists = {hq} }}",
            # PREV, not ROOT: the monthly AI pass runs inside every_country. The headquarters then answers (mdr_reprisals.txt).
            f"{ind}\t{hq} = {{ add_opinion_modifier = {{ target = PREV modifier = mdr_mnc_expropriated }} mdr_reprisal_open = yes }}",
            f"{ind}}}",
            f"{ind}set_temp_variable = {{ mdr_wn_in_co = {COMPANIES.index(c) + 1} }} set_temp_variable = {{ mdr_wn_in_other = {hq}.id }} mdr_wn_nationalized = yes"]


def inv_conds(cid, hq, sec, ind):
    """(visible, available) lines to invite a company (same for the decision and the tab)."""
    res = SECTORS[sec]["resource"]
    vis = [f"{ind}NOT = {{ original_tag = {hq} }}", f"{ind}country_exists = {hq}",
           f"{ind}NOT = {{ check_variable = {{ mdr_mnc_{cid} > 0 }} }}",
           f"{ind}NOT = {{ has_country_flag = mdr_mnc_{cid}_out }}"]
    if EXTRA.get(cid, {}).get("born", 2000) > 2000:
        vis += [f"{ind}has_global_flag = mdr_mnc_{cid}_born"]
    if res:
        vis += [f"{ind}any_owned_state = {{ has_resources_amount = {{ resource = {res} amount > 2 }} }}"]
    avail = [f"{ind}custom_trigger_tooltip = {{ tooltip = mdr_mnc_inv_pp_tt mdr_mnc_can_pay_invite = yes }}",
             f"{ind}has_stability > 0.41",
             f"{ind}custom_trigger_tooltip = {{ tooltip = mdr_inv_banned_tt NOT = {{ has_idea = mdr_inv_banned }} }}",
             f"{ind}custom_trigger_tooltip = {{ tooltip = mdr_mnc_inv_wex_tt check_variable = {{ mdr_wex < 13 }} }}",
             f"{ind}NOT = {{ has_war_with = {hq} }}",
             f"{ind}NOT = {{ is_embargoed_by = {hq} }}",
             f"{ind}{hq} = {{ NOT = {{ is_embargoed_by = ROOT }} has_opinion = {{ target = ROOT value > -10 }} }}"]
    if sec in EXTRACTIVE:
        avail += [f"{ind}custom_trigger_tooltip = {{ tooltip = mdr_mnc_res_state_tt NOT = {{ has_idea = mdr_res_state }} }}"]
    if hq in WEST:
        avail += [f"{ind}mdr_is_under_western_sanctions = no"]
    return vis, avail


def inv_effect(cid, ind):
    hq = next(c[2] for c in COMPANIES if c[0] == cid)
    return [f"{ind}mdr_mnc_pay_invite = yes",
            f"{ind}set_temp_variable = {{ percent_change = 2.7 }}",
            f"{ind}set_temp_variable = {{ tag_index = {hq}.id }}",
            f"{ind}set_temp_variable = {{ influence_target = THIS.id }}",
            f"{ind}change_influence_percentage = yes",
            f"{ind}set_variable = {{ mdr_mnc_{cid} = 1 }}",
            f"{ind}set_variable = {{ mdr_mnc_{cid}_frz = 0 }}",
            f"{ind}set_country_flag = {{ flag = mdr_mnc_{cid}_new days = 1095 value = 1 }}",
            f"{ind}if = {{ limit = {{ NOT = {{ is_in_array = {{ array = global.mdr_mnc_{cid}_h value = THIS }} }} }}",
            f"{ind}\tadd_to_array = {{ global.mdr_mnc_{cid}_h = THIS }}",
            f"{ind}}}"]


TAG_NAMES = {
    "USA": ("Estados Unidos", "the United States"), "HOL": ("Países Bajos", "the Netherlands"),
    "ENG": ("Reino Unido", "the United Kingdom"), "FRA": ("Francia", "France"), "ITA": ("Italia", "Italy"),
    "SPR": ("España", "Spain"), "SOV": ("Rusia", "Russia"), "AST": ("Australia", "Australia"),
    "SWI": ("Suiza", "Switzerland"), "CAN": ("Canadá", "Canada"), "JAP": ("Japón", "Japan"),
    "GER": ("Alemania", "Germany"), "KOR": ("Corea del Sur", "South Korea"), "TAI": ("Taiwán", "Taiwan"),
    "FIN": ("Finlandia", "Finland"), "CHI": ("China", "China"), "SAU": ("Arabia Saudita", "Saudi Arabia"),
    "RAJ": ("India", "India"), "BRA": ("Brasil", "Brazil"), "KAZ": ("Kazajistán", "Kazakhstan"),
    "CHL": ("Chile", "Chile"), "DEN": ("Dinamarca", "Denmark"), "NRY": ("Noruega", "Norway"),
}


def gen_ai():
    """AI-only monthly pass, same legality as the tab: nationalize extractive firms under communist or nationalist
    governments (factories and brands also need a war or embargo), invite in democracies and poor countries."""
    out = ["# Generated by herramientas/make_mnc.py. AI only, called monthly from mdr_mnc_world_monthly.",
           "mdr_mnc_ai_monthly = {"]
    for cid, _name, hq, sec, _profit, _hosts in COMPANIES:
        t = "\t\t\t\t"
        nat = [f"{t}check_variable = {{ mdr_mnc_{cid} > 0 }}"]
        if sec in EXTRACTIVE:
            nat += [f"{t}OR = {{ has_government = communism has_government = nationalist }}"]
        nat += nat_avail(hq, sec, t)
        # 2020 start: the wave of the 2000s is over. Two quiet years, and afterwards only against a headquarters the country dislikes.
        nat += [f"{t}OR = {{ NOT = {{ mdr_start_2020 = yes }} AND = {{ NOT = {{ has_global_flag = mdr_mnc_ai_quiet }} country_exists = {hq} has_opinion = {{ target = {hq} value < -19 }} }} }}"]
        vis, avail = inv_conds(cid, hq, sec, t)
        inv = [f"{t}OR = {{ has_government = democratic check_variable = {{ gdp_per_capita < 7 }} }}",
               f"{t}NOT = {{ OR = {{ has_government = communism has_government = nationalist }} }}"] + vis + avail
        out += ["\tif = {", "\t\tlimit = {"] + nat + ["\t\t}", "\t\trandom_list = {", "\t\t\t20 = {"]
        out += nat_effect(cid, hq, "\t\t\t\t") + ["\t\t\t}", "\t\t\t80 = { }", "\t\t}", "\t}"]
        out += ["\tif = {", "\t\tlimit = {"] + inv + ["\t\t}", "\t\trandom_list = {", "\t\t\t15 = {"]
        out += inv_effect(cid, "\t\t\t\t") + ["\t\t\t}", "\t\t\t85 = { }", "\t\t}", "\t}"]
    out += ["}", ""]
    return "\n".join(out)


def gen_loc(lang):
    es = lang == "spanish"
    out = [f"l_{lang}:"]
    for cid, name, hq, sec, profit, _hosts in COMPANIES:
        hqn = TAG_NAMES[hq][0 if es else 1]
        secn = SECTORS[sec]["es" if es else "en"]
        ext = sec in EXTRACTIVE
        if es:
            nat_law = " Cuesta 50 de poder político (39 con regalías altas, 33 con empresa mixta o monopolio estatal)." if ext else " Cuesta 50 de poder político."
            inv_law = " Cuesta 25 de poder político (33 con inversión con aprobación, 41 con socio local obligatorio)."
            inv_law += " Con monopolio estatal de los recursos no se puede." if ext else ""
        else:
            nat_law = " It costs 50 political power (39 with high royalties, 33 with a mixed company or state monopoly)." if ext else " It costs 50 political power."
            inv_law = " It costs 25 political power (33 with investment approval, 41 with a required local partner)."
            inv_law += " Not possible with a state monopoly on resources." if ext else ""
        if es:
            out += [f' mdr_mnc_nat_{cid}: "Nacionalizar {name}"',
                    f' mdr_mnc_nat_{cid}_desc: "§Y{name}§! ({secn}, sede en {hqn}) opera aquí con nivel §Y[?ROOT.mdr_mnc_{cid}]§! de 5. Si la nacionalizamos, la empresa estatal se queda con el 61% de su ganancia, pero el país sede se enoja y los inversores van a pedir más por venir durante cinco años.{nat_law}"',
                    f' mdr_mnc_inv_{cid}: "Invitar a {name}"',
                    f' mdr_mnc_inv_{cid}_desc: "§Y{name}§! ({secn}, sede en {hqn}) puede abrir operaciones aquí. Entra con nivel 1 y crece si el país está estable y en paz. Los primeros tres años paga menos impuestos.{inv_law}"']
        else:
            out += [f' mdr_mnc_nat_{cid}: "Nationalize {name}"',
                    f' mdr_mnc_nat_{cid}_desc: "§Y{name}§! ({secn}, headquartered in {hqn}) operates here at level §Y[?ROOT.mdr_mnc_{cid}]§! of 5. If we nationalize it, the state company keeps 61% of its profit, but its home country takes offence and investors will charge more for five years.{nat_law}"',
                    f' mdr_mnc_inv_{cid}: "Invite {name}"',
                    f' mdr_mnc_inv_{cid}_desc: "§Y{name}§! ({secn}, headquartered in {hqn}) can open operations here. It starts at level 1 and grows while the country is stable and at peace. It pays lower taxes for the first three years.{inv_law}"']
    return "\n".join(out) + "\n"


def main():
    (ROOT / "common/scripted_effects/mdr_mnc_gen.txt").write_text(gen_effects() + "\n" + gen_ai(), encoding="utf-8", newline="\n")
    for lang in ("spanish", "english"):
        p = ROOT / f"localisation/{lang}/mdr_mnc_gen_l_{lang}.yml"
        p.write_text(gen_loc(lang), encoding="utf-8-sig", newline="\n")
    total = sum(len(c[5]) for c in COMPANIES)
    print(f"{len(COMPANIES)} companies, {total} host entries")


if __name__ == "__main__":
    main()

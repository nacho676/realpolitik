"""Public debt (Realpolitik): a spirit that changes by itself with the weight of the debt and the confidence of the lenders. Both starts.

Writes: common/scripted_effects/mdr_debt.txt, common/dynamic_modifiers/mdr_debt_modifiers.txt, common/ideas/mdr_debt_ideas.txt,
common/decisions/mdr_debt_decisions.txt, events/mdr_debt_events.txt and the texts. The interest that each State really paid at the start is in
make_real_economy.py (2000) and make_2020_economy.py (2020); Millennium Dawn's own bankruptcy (bankruptcy_decisions.txt) stays as it is and is reused.
Run from the mod folder:  python herramientas/make_debt.py          (then anotar_eventos.py)
Simulator with the same rules, on saved games: python herramientas/simular_deuda.py
"""
from mdr_gen import HIST, O, Mod

# ---------------------------------------------------------------- numbers (simular_deuda.py imports them)
UP = (61, 109, 211)          # risk that raises the level to 1, 2, 3
DOWN = (47, 88, 163)         # risk that lowers it from 1, 2, 3
SMOOTH = 0.37                # weight of the new month in the risk
LEVEL = {                    # political power, building speed, stability, cost of receiving investment, interest points
    1: (-0.03, -0.04, 0, 0, 0),
    2: (-0.07, -0.09, -0.03, 0.13, 1.7),
    3: (-0.13, -0.17, -0.07, 0.29, 3.7),
}
PANIC = 0.23                 # interest points for each point of confidence lost in a dated crisis
# Confidence that does not come from the figures: real dates (tag, from, to, points).
TRUST = """
LEB 1990.1.1 2019.10.17 43      deposits of the diaspora
LEB 2019.10.17 2027.1.1 -17     the banks close
ARG 1999.1.1 2001.7.10 -5       one peso, one dollar
ARG 2001.7.10 2005.6.1 -37      zero deficit, the corralito and the default
ARG 2014.7.30 2016.4.22 -11     holdouts
ARG 2018.4.25 2024.4.1 -17      the run on the peso
ECU 1999.9.1 2001.7.1 -17       default on the Brady bonds
ECU 2008.12.12 2010.1.1 -13
ECU 2020.3.23 2021.1.1 -9
TUR 2001.2.19 2002.3.1 -19      the lira floats
TUR 2002.3.1 2003.4.1 -9
GRE 2009.10.20 2012.4.1 -23     the deficit was not 3.7% but 12.7%
GRE 2012.4.1 2018.8.20 -13
VEN 2014.7.1 2017.11.13 -13
VEN 2017.11.13 2027.1.1 -23
SOV 1998.8.17 2003.1.1 -11      August 1998
UKR 1998.9.1 2001.1.1 -7
UKR 2014.3.1 2016.1.1 -13
UKR 2022.2.24 2027.1.1 -17
PAK 1998.5.28 2001.12.1 -7      sanctions for the bomb
IND 1998.1.1 2003.12.1 5        the creditors' club keeps lending
SRI 2022.4.12 2024.12.1 -21
ZAM 2020.9.22 2024.6.1 -17
GAH 2022.12.19 2024.10.1 -19
IRE 2010.10.1 2013.12.1 -11
POR 2011.3.15 2014.5.1 -11
SPR 2012.4.10 2014.1.1 -7
CYP 2012.5.1 2016.3.1 -13
ICE 2008.10.6 2011.8.1 -19
IRQ 1990.8.6 2004.11.21 -23
SER 1992.6.1 2004.7.1 -13
"""


def rows():
    out = []
    for line in TRUST.strip().splitlines():
        t, a, b, p = line.split()[:4]
        out.append((t, a, b, int(p)))
    return out


def key(d):
    y, mo, da = (int(x) for x in d.split("."))
    return y * 372 + mo * 31 + da


def trust_script():
    tags, body = {}, ""
    for t, a, b, p in rows():
        # Already there on 1 January 2000: always. Between the two starts: with historical events or in the 2020 start. Later: only with historical events.
        cond = "" if key(a) <= key("2000.1.1") else f"OR = {{ {HIST} mdr_start_2020 = yes }}" if key(a) <= key("2020.8.17") else HIST
        eff = f"add_to_variable = {{ mdr_dc_hist = {p} }}"
        if p < 0:
            eff += f" add_to_variable = {{ mdr_debt_panic = {round(-p * PANIC, 1)} }}"
        first = "" if key(a) <= key("2000.1.1") else f"date > {a} "
        tags.setdefault(t, "")
        tags[t] += f"if = {{ limit = {{ {first}date < {b} {cond} }} {eff} }} "
    for i, (t, x) in enumerate(tags.items()):
        body += f"{'if' if not i else 'else_if'} = {{ limit = {{ original_tag = {t} }} {x} }} "
    return body


def main():
    m = Mod("mdr_debt", "make_debt.py")
    corr = "".join(f"{'if' if i == 1 else 'else_if'} = {{ limit = {{ has_idea = corruption_level_{i:02d} }} set_variable = {{ mdr_dc_corr = {round((5 - i) * 2.3, 1)} }} }} "
                   for i in range(1, 11))
    lv = lambda n: "".join(f"set_variable = {{ mdr_debt_{k} = {v} }} " for k, v in zip(("pp", "build", "stab", "inv", "rate"), LEVEL[n]))
    eff = f"""
    # Country scope. Points of confidence, 0 to 100, one variable per part for the texts: currency, income, size, stability, corruption and history.
    mdr_debt_confidence = {{
        # A currency the rest of the world saves in; without one, how strong it is.
        if = {{ limit = {{ has_country_flag = is_usd_issuer has_idea = us_dollar }} set_variable = {{ mdr_dc_cur = 29 }} }}
        else_if = {{ limit = {{ has_country_flag = is_jpy_issuer has_idea = japanese_yen }} set_variable = {{ mdr_dc_cur = 27 }} }}
        else_if = {{ limit = {{ OR = {{ has_country_flag = is_gbp_issuer has_country_flag = is_chf_issuer }} uses_own_reserve_currency = yes }} set_variable = {{ mdr_dc_cur = 19 }} }}
        else_if = {{ limit = {{ has_idea = euro }} set_variable = {{ mdr_dc_cur = 13 }} }}
        else_if = {{ limit = {{ has_country_flag = is_cny_issuer date > 2009.7.1 }} set_variable = {{ mdr_dc_cur = 11 }} }}
        else = {{ set_variable = {{ mdr_dc_cur = {{ value = currency_strength subtract = 1 multiply = 23 clamp = {{ min = -14 max = 5 }} }} }} }}
        set_variable = {{ mdr_dc_rich = {{ value = gdp_per_capita multiply = 0.47 clamp = {{ min = 0 max = 23.5 }} }} }}
        if = {{ limit = {{ check_variable = {{ gdp_total > 7300 }} }} set_variable = {{ mdr_dc_size = 11 }} }}
        else_if = {{ limit = {{ check_variable = {{ gdp_total > 1900 }} }} set_variable = {{ mdr_dc_size = 7 }} }}
        else_if = {{ limit = {{ check_variable = {{ gdp_total > 470 }} }} set_variable = {{ mdr_dc_size = 4 }} }}
        else_if = {{ limit = {{ check_variable = {{ gdp_total > 93 }} }} set_variable = {{ mdr_dc_size = 1 }} }}
        else = {{ set_variable = {{ mdr_dc_size = 0 }} }}
        set_variable = {{ mdr_dc_stab = {{ value = stability subtract = 0.5 multiply = 37 clamp = {{ min = -19 max = 11 }} }} }}
        set_variable = {{ mdr_dc_corr = 0 }}
        {corr}
        # Past defaults (Millennium Dawn's bankruptcy, ours and those of the national trees: the worst one counts), agreements, sanctions.
        set_variable = {{ mdr_dc_hist = 0 }}
        set_variable = {{ mdr_debt_panic = 0 }}
        if = {{ limit = {{ OR = {{ has_active_mission = debt_default_main_mission has_country_flag = recent_financial_collapse has_country_flag = mdr_debt_defaulted has_idea = mdr_arg_default_eterno }} }}
            add_to_variable = {{ mdr_dc_hist = -29 }}
        }}
        else_if = {{ limit = {{ OR = {{ has_idea = mdr_2020_default has_idea = mdr_arg_default has_idea = mdr_pak_defaulter }} }}
            add_to_variable = {{ mdr_dc_hist = -23 }}
        }}
        else_if = {{ limit = {{ OR = {{ has_country_flag = mdr_debt_swapped has_country_flag = mdr_mer_defaulted has_idea = mdr_arg_holdouts has_idea = mdr_mexx_bond_trouble has_idea = mdr_2020_restructuring }} }}
            add_to_variable = {{ mdr_dc_hist = -9 }}
        }}
        if = {{ limit = {{ has_idea = mdr_debt_austerity }} add_to_variable = {{ mdr_dc_hist = 7 }} }}
        if = {{ limit = {{ OR = {{ has_country_flag = mdr_debt_program has_active_mission = cheap_loan_from_the_imf_mission }} }} add_to_variable = {{ mdr_dc_hist = 5 }} }}
        if = {{ limit = {{ has_idea = mdr_swift_cut_idea }} add_to_variable = {{ mdr_dc_hist = -9 }} }}
        {trust_script()}
        # Nobody is immune: above 130% of GDP every extra point of debt counts against the country.
        set_variable = {{ mdr_dc_debt = {{ value = debt divide = {{ value = gdp_total clamp = {{ min = 0.05 max = 10000000 }} }} subtract = 1.3 multiply = -11 clamp = {{ min = -37 max = 0 }} }} }}
        set_variable = {{
            mdr_debt_conf = {{
                value = 17
                add = mdr_dc_cur
                add = mdr_dc_rich
                add = mdr_dc_size
                add = mdr_dc_stab
                add = mdr_dc_corr
                add = mdr_dc_hist
                add = mdr_dc_debt
                clamp = {{ min = 0 max = 100 }}
            }}
        }}
    }}

    # Country scope, after mdr_debt_confidence. Millennium Dawn charges ten points of interest per 100% of debt whoever owes it. mdr_2020_rate_gap brings the
    # first day to what each State really paid; here, the part that moves: trusted countries pay little for new debt and nothing for world tension.
    mdr_debt_credit = {{
        set_temp_variable = {{ mdr_db_ratio = {{ value = debt divide = {{ value = gdp_total clamp = {{ min = 0.05 max = 10000000 }} }} clamp = {{ min = 0 max = 5 }} }} }}
        if = {{ limit = {{ NOT = {{ has_variable = mdr_debt_base }} }} set_variable = {{ mdr_debt_base = mdr_db_ratio }} }}
        if = {{ limit = {{ NOT = {{ has_variable = mdr_2020_rate_gap }} }} set_variable = {{ mdr_2020_rate_gap = 0 }} }}
        # 0 with little confidence, 0.93 for the most trusted; it runs out between 270% and 530% of GDP.
        set_temp_variable = {{
            mdr_db_rel = {{
                value = mdr_debt_conf
                subtract = 23
                divide = 61
                clamp = {{ min = 0 max = 0.93 }}
                multiply = {{ value = 5.3 subtract = mdr_db_ratio divide = 2.6 clamp = {{ min = 0 max = 1 }} }}
            }}
        }}
        set_variable = {{
            mdr_debt_credit_total = {{
                value = mdr_debt_base
                subtract = mdr_db_ratio
                multiply = 10
                subtract = threat_interest_premium
                multiply = mdr_db_rel
                add = mdr_2020_rate_gap
                add = mdr_debt_panic
                clamp = {{ min = -41 max = 31 }}
            }}
        }}
        if = {{ limit = {{ NOT = {{ has_dynamic_modifier = {{ modifier = mdr_2020_credit }} }} NOT = {{ check_variable = {{ mdr_debt_credit_total = 0 }} }} }}
            add_dynamic_modifier = {{ modifier = mdr_2020_credit }}
        }}
        force_update_dynamic_modifier = yes
    }}

    # Country scope. Weight: share of the income that goes in interest, without what world tension and our own spirit add (they are not the country's
    # weight, and it would feed itself), plus a quarter of the debt over GDP (a tenth in poor countries, that owe on soft terms).
    mdr_debt_weigh = {{
        set_variable = {{ mdr_debt_svc = {{ value = debt_rate multiply = 100 divide = {{ value = display_income clamp = {{ min = 0.0001 max = 10000000 }} }} clamp = {{ min = 0 max = 999 }} }} }}
        set_variable = {{ mdr_debt_pct = {{ value = debt multiply = 100 divide = {{ value = gdp_total clamp = {{ min = 0.05 max = 10000000 }} }} clamp = {{ min = 0 max = 999 }} }} }}
        set_temp_variable = {{ mdr_db_core = {{ value = interest_rate subtract = threat_interest_premium }} }}
        if = {{ limit = {{ check_variable = {{ mdr_debt_rate > 0 }} }} subtract_from_temp_variable = {{ mdr_db_core = mdr_debt_rate }} }}
        clamp_temp_variable = {{ var = mdr_db_core min = 0.5 max = 50 }}
        set_temp_variable = {{ mdr_db_core = {{ value = mdr_db_core divide = {{ value = interest_rate clamp = {{ min = 0.5 max = 50 }} }} clamp = {{ min = 0 max = 1 }} }} }}
        set_temp_variable = {{ mdr_db_share = {{ value = mdr_debt_svc multiply = mdr_db_core clamp = {{ min = 0 max = 70 }} }} }}
        set_temp_variable = {{ mdr_db_weight = {{ value = mdr_debt_pct multiply = 0.25 }} }}
        if = {{ limit = {{ check_variable = {{ gdp_per_capita < 5 }} }} multiply_temp_variable = {{ mdr_db_weight = 0.43 }} }}
        clamp_temp_variable = {{ var = mdr_db_weight max = 70 }}
        add_to_temp_variable = {{ mdr_db_weight = mdr_db_share }}
        set_temp_variable = {{
            mdr_db_risk = {{
                value = mdr_db_weight
                multiply = 100
                divide = {{ value = mdr_debt_conf multiply = 0.9 add = 11 }}
                clamp = {{ min = 0 max = 999 }}
            }}
        }}
    }}

    # Country scope, input mdr_debt_level: the numbers of the spirit and the spirit itself.
    mdr_debt_apply = {{
        if = {{ limit = {{ check_variable = {{ mdr_debt_level = 1 }} }} {lv(1)} }}
        else_if = {{ limit = {{ check_variable = {{ mdr_debt_level = 2 }} }} {lv(2)} }}
        else_if = {{ limit = {{ check_variable = {{ mdr_debt_level = 3 }} }} {lv(3)} }}
        else = {{ {"".join(f"set_variable = {{ mdr_debt_{k} = 0 }} " for k in ("pp", "build", "stab", "inv", "rate"))} }}
        # Above 15% of interest Millennium Dawn already slows building and lowers stability: only the difference is added.
        if = {{ limit = {{ has_dynamic_modifier = {{ modifier = very_high_interest_country_modifiers }} }}
            subtract_from_variable = {{ mdr_debt_build = high_interest_penalty_modifier }}
            subtract_from_variable = {{ mdr_debt_stab = stability_factor_very_high_interest_modifier }}
            clamp_variable = {{ var = mdr_debt_build max = 0 }}
            clamp_variable = {{ var = mdr_debt_stab max = 0 }}
        }}
        if = {{ limit = {{ has_dynamic_modifier = {{ modifier = mdr_debt_heavy }} NOT = {{ check_variable = {{ mdr_debt_level = 1 }} }} }} remove_dynamic_modifier = {{ modifier = mdr_debt_heavy }} }}
        if = {{ limit = {{ has_dynamic_modifier = {{ modifier = mdr_debt_risky }} NOT = {{ check_variable = {{ mdr_debt_level = 2 }} }} }} remove_dynamic_modifier = {{ modifier = mdr_debt_risky }} }}
        if = {{ limit = {{ has_dynamic_modifier = {{ modifier = mdr_debt_crisis }} NOT = {{ check_variable = {{ mdr_debt_level = 3 }} }} }} remove_dynamic_modifier = {{ modifier = mdr_debt_crisis }} }}
        if = {{ limit = {{ check_variable = {{ mdr_debt_level = 1 }} NOT = {{ has_dynamic_modifier = {{ modifier = mdr_debt_heavy }} }} }} add_dynamic_modifier = {{ modifier = mdr_debt_heavy }} }}
        if = {{ limit = {{ check_variable = {{ mdr_debt_level = 2 }} NOT = {{ has_dynamic_modifier = {{ modifier = mdr_debt_risky }} }} }} add_dynamic_modifier = {{ modifier = mdr_debt_risky }} }}
        if = {{ limit = {{ check_variable = {{ mdr_debt_level = 3 }} NOT = {{ has_dynamic_modifier = {{ modifier = mdr_debt_crisis }} }} }} add_dynamic_modifier = {{ modifier = mdr_debt_crisis }} }}
        force_update_dynamic_modifier = yes
    }}

    # Country scope, once a month (mdr_on_actions.txt).
    mdr_debt_monthly = {{
        if = {{ limit = {{ NOT = {{ has_variable = mdr_debt_level }} }} set_variable = {{ mdr_debt_level = 0 }} set_variable = {{ mdr_debt_risk = 0 }} set_variable = {{ mdr_debt_rate = 0 }} }}
        set_variable = {{ mdr_debt_old = mdr_debt_level }}
        # Someone who stopped paying is remembered for seven years.
        if = {{ limit = {{ has_active_mission = debt_default_main_mission }} set_country_flag = {{ flag = mdr_debt_defaulted days = 2550 value = 1 }} }}
        if = {{ limit = {{ check_variable = {{ debt > 0.0005 }} check_variable = {{ gdp_total > 0.02 }} any_owned_state = {{ always = yes }} }}
            mdr_debt_confidence = yes
            mdr_debt_credit = yes
            mdr_debt_weigh = yes
            set_variable = {{ mdr_debt_risk = {{ value = mdr_db_risk subtract = mdr_debt_risk multiply = {SMOOTH} add = mdr_debt_risk }} }}
        }}
        else = {{
            set_variable = {{ mdr_debt_risk = 0 }}
            set_variable = {{ mdr_debt_svc = 0 }}
            set_variable = {{ mdr_debt_pct = 0 }}
        }}
        # One step at a time, and it takes less risk to stay than to arrive.
        if = {{ limit = {{ check_variable = {{ mdr_debt_level = 0 }} check_variable = {{ mdr_debt_risk > {UP[0]} }} }} set_variable = {{ mdr_debt_level = 1 }} }}
        else_if = {{ limit = {{ check_variable = {{ mdr_debt_level = 1 }} check_variable = {{ mdr_debt_risk > {UP[1]} }} }} set_variable = {{ mdr_debt_level = 2 }} }}
        else_if = {{ limit = {{ check_variable = {{ mdr_debt_level = 2 }} check_variable = {{ mdr_debt_risk > {UP[2]} }} }} set_variable = {{ mdr_debt_level = 3 }} }}
        else_if = {{ limit = {{ check_variable = {{ mdr_debt_level = 3 }} check_variable = {{ mdr_debt_risk < {DOWN[2]} }} }} set_variable = {{ mdr_debt_level = 2 }} }}
        else_if = {{ limit = {{ check_variable = {{ mdr_debt_level = 2 }} check_variable = {{ mdr_debt_risk < {DOWN[1]} }} }} set_variable = {{ mdr_debt_level = 1 }} }}
        else_if = {{ limit = {{ check_variable = {{ mdr_debt_level = 1 }} check_variable = {{ mdr_debt_risk < {DOWN[0]} }} }} set_variable = {{ mdr_debt_level = 0 }} }}
        if = {{ limit = {{ OR = {{ check_variable = {{ mdr_debt_level > 0 }} check_variable = {{ mdr_debt_old > 0 }} }} }} mdr_debt_apply = yes }}
        if = {{ limit = {{ mdr_diag_on = yes NOT = {{ check_variable = {{ mdr_debt_old = mdr_debt_level }} }} }}
            log = "[GetDateText]: MDR DEUDA nivel [THIS.GetTag] de [?mdr_debt_old|0] a [?mdr_debt_level|0]: riesgo [?mdr_debt_risk|0], confianza [?mdr_debt_conf|0], deuda [?mdr_debt_pct|0], intereses [?mdr_debt_svc|0] de los ingresos, tasa [?interest_rate|1]"
        }}
        mdr_debt_news = yes
    }}

    # Country scope. Windows: at most one each three years; the AI only gets the one of the crisis.
    mdr_debt_news = {{
        mdr_wn_debt = yes
        # The day it falls into the crisis the economy enters Millennium Dawn's recession, unless it is already there or worse.
        if = {{ limit = {{ check_variable = {{ mdr_debt_level = 3 }} check_variable = {{ mdr_debt_old = 2 }} NOT = {{ OR = {{ has_idea = recession has_idea = depression }} }} }} recession = yes }}
        if = {{ limit = {{ check_variable = {{ mdr_debt_level = 3 }} }}
            if = {{ limit = {{ NOT = {{ has_country_flag = mdr_debt_event_cd }} NOT = {{ has_active_mission = debt_default_main_mission }} NOT = {{ has_country_flag = recent_financial_collapse }} }}
                set_country_flag = {{ flag = mdr_debt_event_cd days = 1095 value = 1 }}
                country_event = {{ id = mdr_debt.1 days = 2 }}
            }}
            # Anger in the streets while it lasts (mdr_civil_laws.txt).
            add_to_variable = {{ mdr_unrest_hidden = 1.3 }}
            clamp_variable = {{ var = mdr_unrest_hidden min = 0 max = 100 }}
            if = {{ limit = {{ NOT = {{ has_country_flag = mdr_debt_protest_cd }} NOT = {{ has_country_flag = mdr_debt_quiet }} }}
                random = {{ chance = 9 set_country_flag = {{ flag = mdr_debt_protest_cd days = 730 value = 1 }} country_event = {{ id = mdr_debt.3 days = 5 }} }}
            }}
        }}
        else_if = {{ limit = {{ is_ai = no check_variable = {{ mdr_debt_level = 2 }} check_variable = {{ mdr_debt_old = 1 }} NOT = {{ has_country_flag = mdr_debt_warn_cd }} }}
            set_country_flag = {{ flag = mdr_debt_warn_cd days = 1095 value = 1 }}
            country_event = {{ id = mdr_debt.2 days = 1 }}
        }}
        else_if = {{ limit = {{ is_ai = no check_variable = {{ mdr_debt_level = 2 }} check_variable = {{ mdr_debt_old = 3 }} NOT = {{ has_country_flag = mdr_debt_back_cd }} }}
            set_country_flag = {{ flag = mdr_debt_back_cd days = 1095 value = 1 }}
            country_event = {{ id = mdr_debt.4 days = 1 }}
        }}
    }}

    # Any country scope, once, at the end of mdr_real_economy_start (both starts).
    mdr_debt_start = {{
        every_country = {{
            limit = {{ check_variable = {{ gdp_total > 0.02 }} }}
            set_variable = {{ mdr_debt_level = 0 }}
            set_variable = {{ mdr_debt_risk = 0 }}
            set_variable = {{ mdr_debt_rate = 0 }}
            # No windows in the first months: the crises of the first day are already known.
            set_country_flag = {{ flag = mdr_debt_event_cd days = 290 value = 1 }}
            set_country_flag = {{ flag = mdr_debt_warn_cd days = 290 value = 1 }}
            set_country_flag = {{ flag = mdr_debt_quiet days = 290 value = 1 }}
            if = {{ limit = {{ check_variable = {{ debt > 0.0005 }} }}
                mdr_debt_confidence = yes
                mdr_debt_credit = yes
                calculate_interest_rate = yes
                # 2000: the gap with the interest really paid (the 2020 start already measured its own in mdr_2020_eco_recalculate).
                if = {{ limit = {{ has_variable = mdr_debt_real_rate NOT = {{ mdr_start_2020 = yes }} }}
                    set_variable = {{ mdr_2020_rate = mdr_debt_real_rate }}
                    mdr_2020_eco_interest = yes
                    calculate_interest_rate = yes
                }}
                update_display = yes
                mdr_debt_weigh = yes
                set_variable = {{ mdr_debt_risk = mdr_db_risk }}
                if = {{ limit = {{ check_variable = {{ mdr_debt_risk > {UP[2]} }} }} set_variable = {{ mdr_debt_level = 3 }} }}
                else_if = {{ limit = {{ check_variable = {{ mdr_debt_risk > {UP[1]} }} }} set_variable = {{ mdr_debt_level = 2 }} }}
                else_if = {{ limit = {{ check_variable = {{ mdr_debt_risk > {UP[0]} }} }} set_variable = {{ mdr_debt_level = 1 }} }}
                if = {{ limit = {{ check_variable = {{ mdr_debt_level > 0 }} }}
                    mdr_debt_apply = yes
                    # The interest really paid already included the mistrust of that day.
                    if = {{ limit = {{ has_variable = mdr_2020_rate check_variable = {{ mdr_debt_rate > 0 }} }}
                        subtract_from_variable = {{ mdr_2020_rate_gap = mdr_debt_rate }}
                        mdr_debt_credit = yes
                    }}
                }}
                ingame_update_setup = yes
            }}
        }}
    }}

    # Country scope, input temp mdr_debt_anger: Millennium Dawn's protest strength. Interest and recession already feed it every week there,
    # and a dear debt already weakens the currency and brings inflation (00_currency_effects.txt): only the blow of each decision is added here.
    mdr_debt_street = {{
        if = {{ limit = {{ has_variable = protest_strength NOT = {{ has_country_flag = disabled_protests_system }} }}
            add_to_variable = {{ protest_strength = mdr_debt_anger }}
            clamp_variable = {{ var = protest_strength min = 0 max = 100 }}
        }}
    }}

    # Country scope: tighten the belt for two years.
    mdr_debt_adjust = {{
        set_temp_variable = {{ temp_opinion = -7 }} change_labour_unions_opinion = yes
        set_temp_variable = {{ temp_opinion = -3 }} change_small_medium_business_owners_opinion = yes
        set_temp_variable = {{ temp_opinion = 5 }} change_international_bankers_opinion = yes
        if = {{ limit = {{ NOT = {{ has_idea = euro }} check_variable = {{ currency_strength > 0 }} }} multiply_variable = {{ currency_strength = 1.03 }} clamp_variable = {{ var = currency_strength min = 0.15 max = 2.0 }} }}
        set_temp_variable = {{ party_index = ruling_party }} set_temp_variable = {{ party_popularity_increase = -0.017 }} set_temp_variable = {{ temp_outlook_increase = 0 }} change_relative_party_popularity = yes
        set_temp_variable = {{ mdr_debt_anger = 7 }} mdr_debt_street = yes
        add_timed_idea = {{ idea = mdr_debt_austerity days = 730 }}
        if = {{ limit = {{ is_ai = yes check_variable = {{ population_tax_rate < 31 }} }}
            add_to_variable = {{ population_tax_rate = 2 }}
            add_to_variable = {{ corporate_tax_rate = 1 }}
        }}
        ingame_update_setup = yes
    }}

    # Country scope: the creditors take 23% less and everybody signs.
    mdr_debt_swap = {{
        set_temp_variable = {{ debt_change = {{ value = debt multiply = -0.23 }} }}
        modify_debt_effect = yes
        set_country_flag = {{ flag = mdr_debt_swapped days = 1460 value = 1 }}
        if = {{ limit = {{ has_idea = mdr_2020_default }} remove_ideas = mdr_2020_default }}
        set_temp_variable = {{ temp_opinion = -7 }} change_international_bankers_opinion = yes
        set_temp_variable = {{ temp_opinion = -5 }} change_wall_street_opinion = yes
        if = {{ limit = {{ NOT = {{ has_idea = euro }} check_variable = {{ currency_strength > 0 }} }} multiply_variable = {{ currency_strength = 0.97 }} clamp_variable = {{ var = currency_strength min = 0.15 max = 2.0 }} }}
        set_temp_variable = {{ party_index = ruling_party }} set_temp_variable = {{ party_popularity_increase = -0.007 }} set_temp_variable = {{ temp_outlook_increase = 0 }} change_relative_party_popularity = yes
        ingame_update_setup = yes
    }}

    # Country scope: Millennium Dawn's IMF, with the same offer its decision makes (10% of the debt for one demand).
    mdr_debt_imf = {{
        set_temp_variable = {{ temp_opinion = -9 }} change_labour_unions_opinion = yes
        set_temp_variable = {{ temp_opinion = 7 }} change_international_bankers_opinion = yes
        set_temp_variable = {{ temp_opinion = -3 }} change_farmers_opinion = yes
        if = {{ limit = {{ NOT = {{ has_idea = euro }} check_variable = {{ currency_strength > 0 }} }} multiply_variable = {{ currency_strength = 1.02 }} clamp_variable = {{ var = currency_strength min = 0.15 max = 2.0 }} }}
        set_temp_variable = {{ party_index = ruling_party }} set_temp_variable = {{ party_popularity_increase = -0.023 }} set_temp_variable = {{ temp_outlook_increase = 0 }} change_relative_party_popularity = yes
        set_temp_variable = {{ mdr_debt_anger = 9 }} mdr_debt_street = yes
        if = {{ limit = {{ country_exists = USA NOT = {{ original_tag = USA }} }}
            set_temp_variable = {{ percent_change = 2.3 }} set_temp_variable = {{ tag_index = USA.id }} set_temp_variable = {{ influence_target = THIS.id }}
            change_influence_percentage = yes
        }}
        set_country_flag = {{ flag = mdr_debt_program days = 910 value = 1 }}
        set_variable = {{ debt_bailout = {{ value = debt multiply = 0.10 clamp = {{ min = 0.01 max = 10000000 }} }} }}
        random_list = {{
            23 = {{ modifier = {{ factor = 0 OR = {{ has_idea = bureau_01 has_idea = bureau_02 }} }} country_event = {{ id = bankruptcy.100 days = 3 }} }}
            13 = {{ modifier = {{ factor = 0 OR = {{ has_idea = defence_01 has_idea = defence_02 }} }} country_event = {{ id = bankruptcy.101 days = 3 }} }}
            27 = {{ modifier = {{ factor = 0 OR = {{ has_idea = social_01 has_idea = social_02 }} }} country_event = {{ id = bankruptcy.105 days = 3 }} }}
            37 = {{ country_event = {{ id = bankruptcy.113 days = 3 }} }}
        }}
    }}

    # Country scope: stop paying. Same steps as Millennium Dawn's decision bankruptcy_default_on_debts, so its mission and its consequences follow.
    mdr_debt_stop_paying = {{
        set_variable = {{ debt_default_left = {{ value = debt multiply = 0.5 round = yes }} }}
        set_variable = {{ debt_default_total = debt_default_left }}
        multiply_variable = {{ debt = 0.25 }}
        depression = yes
        activate_mission = debt_default_main_mission
        set_temp_variable = {{ temp_opinion = -19 }} change_international_bankers_opinion = yes
        set_temp_variable = {{ temp_opinion = -13 }} change_wall_street_opinion = yes
        set_temp_variable = {{ temp_opinion = -9 }} change_industrial_conglomerates_opinion = yes
        set_temp_variable = {{ temp_opinion = -7 }} change_oligarchs_opinion = yes
        set_temp_variable = {{ temp_opinion = 3 }} change_labour_unions_opinion = yes
        if = {{ limit = {{ NOT = {{ has_idea = euro }} check_variable = {{ currency_strength > 0 }} }} multiply_variable = {{ currency_strength = 0.79 }} clamp_variable = {{ var = currency_strength min = 0.15 max = 2.0 }} }}
        set_temp_variable = {{ party_index = ruling_party }} set_temp_variable = {{ party_popularity_increase = -0.041 }} set_temp_variable = {{ temp_outlook_increase = 0 }} change_relative_party_popularity = yes
        set_temp_variable = {{ mdr_debt_anger = 13 }} mdr_debt_street = yes
        set_variable = {{ old_gdp = gdp_total }}
        set_country_flag = {{ flag = mdr_debt_defaulted days = 2550 value = 1 }}
        ingame_update_setup = yes
    }}
    """
    m.write("common/scripted_effects/mdr_debt.txt", eff, "# Public debt: weight against confidence, four levels (0 healthy, 1 heavy, 2 risky, 3 crisis). Design and numbers in the generator.\n\n")

    # ---------------------------------------------------------------- spirits
    body = """political_power_factor = mdr_debt_pp production_speed_buildings_factor = mdr_debt_build stability_factor = mdr_debt_stab
        receiving_investment_cost_modifier = mdr_debt_inv interest_rate_multiplier_modifier = mdr_debt_rate"""
    icons = {"heavy": "GFX_idea_debt", "risky": "GFX_idea_recession", "crisis": "GFX_idea_great_depression2"}
    m.write("common/dynamic_modifiers/mdr_debt_modifiers.txt", "\n".join(f"mdr_debt_{k} = {{ icon = {i} {body} }}" for k, i in icons.items()))
    figures_es = ("\\n\\n§YPeso:§! los intereses se llevan el §Y[?mdr_debt_svc|0]%§! de los ingresos y la deuda es el §Y[?mdr_debt_pct|0]%§! del PIB."
                  "\\n§YConfianza:§! §Y[?mdr_debt_conf|0]§! de 100. Moneda [?mdr_dc_cur|+0], ingreso por habitante [?mdr_dc_rich|+0], tamaño [?mdr_dc_size|+0], estabilidad [?mdr_dc_stab|+0], corrupción [?mdr_dc_corr|+0], historia y acuerdos [?mdr_dc_hist|+0], exceso de deuda [?mdr_dc_debt|+0]."
                  f"\\n§YRiesgo:§! §Y[?mdr_debt_risk|0]§! (pesada desde {UP[0]}, riesgosa desde {UP[1]}, crisis desde {UP[2]}; para bajar hay que quedar debajo de {DOWN[0]}, {DOWN[1]} y {DOWN[2]})."
                  "\\n\\n§GBaja§! con superávit, pagando deuda, más ingresos, estabilidad, menos corrupción y una moneda fuerte. §RSube§! con déficit, tasas altas, moneda débil, inestabilidad y si se deja de pagar (se recuerda siete años). Se revisa una vez por mes.")
    figures_en = ("\\n\\n§YWeight:§! interest takes §Y[?mdr_debt_svc|0]%§! of the income and the debt is §Y[?mdr_debt_pct|0]%§! of GDP."
                  "\\n§YConfidence:§! §Y[?mdr_debt_conf|0]§! out of 100. Currency [?mdr_dc_cur|+0], income per head [?mdr_dc_rich|+0], size [?mdr_dc_size|+0], stability [?mdr_dc_stab|+0], corruption [?mdr_dc_corr|+0], history and agreements [?mdr_dc_hist|+0], excess debt [?mdr_dc_debt|+0]."
                  f"\\n§YRisk:§! §Y[?mdr_debt_risk|0]§! (heavy from {UP[0]}, risky from {UP[1]}, crisis from {UP[2]}; to come down it must fall below {DOWN[0]}, {DOWN[1]} and {DOWN[2]})."
                  "\\n\\nIt §Gfalls§! with a surplus, paying debt, more income, stability, less corruption and a strong currency. It §Rrises§! with deficits, high rates, a weak currency, instability and a default (remembered for seven years). Checked once a month.")
    for k, es, en, des, den in (
            ("heavy", "Deuda pública: pesada", "Public Debt: Heavy", "Se paga, pero cada año deja menos margen para gobernar.", "It gets paid, but every year leaves less room to govern."),
            ("risky", "Deuda pública: riesgosa", "Public Debt: Risky", "Los que prestan piden más y firman por menos tiempo.", "Lenders ask for more and sign for less time."),
            ("crisis", "Deuda pública: crisis", "Public Debt: Crisis", "Nadie quiere el próximo bono. Cada vencimiento es una noche en vela en el Ministerio de Hacienda.", "Nobody wants the next bond. Every maturity is a sleepless night at the Treasury.")):
        m.loc(f"mdr_debt_{k}", es, en)
        m.loc(f"mdr_debt_{k}_desc", des + figures_es, den + figures_en)
    m.idea("mdr_debt_austerity", "economic_road_idea",
           {"bureaucracy_cost_multiplier_modifier": -0.10, "social_cost_multiplier_modifier": -0.10, "infrastructure_cost_multiplier_modifier": -0.10,
            "tax_gain_multiplier_modifier": 0.05, "stability_factor": -0.041, "productivity_growth_modifier": -0.07, "political_power_factor": -0.03},
           "Plan de ajuste", "Austerity Plan",
           "Menos obras, menos cargos y sueldos que no alcanzan a los precios. Los mercados lo miran: suma 7 puntos de confianza en la deuda mientras dura.",
           "Fewer works, fewer posts and wages that do not catch up with prices. The markets are watching: 7 points of confidence in the debt while it lasts.")

    # ---------------------------------------------------------------- events
    adj_tt = ("Dos años de §YPlan de ajuste§!: menos gasto, más recaudación, menos estabilidad y §G+7§! de confianza.\\nLa moneda se afirma y los banqueros aprueban. Los sindicatos no: más protestas y menos votos para el gobierno.", "Two years of §YAusterity Plan§!: less spending, more revenue, less stability and §G+7§! confidence.\\nThe currency firms up and the bankers approve. The unions do not: more protests and fewer votes for the government.")
    imf_tt = ("El Fondo Monetario ofrece perdonar el §G10%§! de la deuda a cambio de una condición. §G+5§! de confianza por dos años y medio.\\nMás influencia de Estados Unidos, más protestas, sindicatos en contra y menos votos.", "The Monetary Fund offers to forgive §G10%§! of the debt for one condition. §G+5§! confidence for two and a half years.\\nMore influence for the United States, more protests, unions against us and fewer votes.")
    swap_tt = ("La deuda baja §G23%§!. §R-9§! de confianza por cuatro años, los banqueros se ofenden y la moneda pierde un §R3%§!.", "The debt falls §G23%§!. §R-9§! confidence for four years, the bankers take offence and the currency loses §R3%§!.")
    stop_tt = ("La deuda baja §G75%§!, pero entra en vigor la quiebra: depresión, un año para arreglar con los acreedores y §R-29§! de confianza por siete años.\\nLa moneda pierde un §R21%§!, vienen inflación y protestas, y bancos, empresas y votantes le dan la espalda al gobierno.", "The debt falls §G75%§!, but bankruptcy begins: depression, one year to settle with the creditors and §R-29§! confidence for seven years.\\nThe currency loses §R21%§!, inflation and protests follow, and banks, companies and voters turn their backs on the government.")
    imf_ok = "is_full_state = yes NOT = { has_idea = IMF_debt_relief_received } NOT = { has_idea = IMF_debt_relief_rejected } NOT = { has_idea = mdr_swift_cut_idea }"
    real_default = f"""{HIST} OR = {{
        AND = {{ original_tag = ECU date > 2008.12.1 date < 2010.1.1 }}
        AND = {{ original_tag = VEN date > 2017.11.1 }}
        AND = {{ original_tag = LEB date > 2020.3.1 }}
        AND = {{ original_tag = SRI date > 2022.4.1 date < 2024.1.1 }}
        AND = {{ original_tag = ZAM date > 2020.9.1 date < 2023.1.1 }}
        AND = {{ original_tag = GAH date > 2022.12.1 date < 2024.1.1 }}
    }}"""
    m.ev(1, ("No hay quien compre el próximo bono", "Nobody Wants the Next Bond"),
         ("La subasta de esta mañana quedó desierta. El ministro volvió con una carpeta y cuatro hojas: qué recortar, a quién pedirle, cómo cambiar los papeles viejos por otros más largos y, en la última, un solo renglón: dejar de pagar.\\n\\nLos intereses se llevan el §Y[?mdr_debt_svc|0]%§! de los ingresos y la deuda es el §Y[?mdr_debt_pct|0]%§! del PIB.",
          "This morning's auction had no bids. The minister came back with a folder and four sheets: what to cut, whom to ask, how to swap the old papers for longer ones and, on the last, a single line: stop paying.\\n\\nInterest takes §Y[?mdr_debt_svc|0]%§! of the income and the debt is §Y[?mdr_debt_pct|0]%§! of GDP."),
         [O(("Recortar donde duela", "Cut where it hurts"), "add_political_power = -31 hidden_effect = { mdr_debt_adjust = yes }",
            "base = 31 modifier = { factor = 0 has_idea = mdr_debt_austerity } modifier = { factor = 2.3 check_variable = { mdr_debt_conf > 23 } } modifier = { factor = 0.3 has_stability < 0.35 }",
            "NOT = { has_idea = mdr_debt_austerity }", adj_tt),
          O(("Llamar al Fondo Monetario", "Call the Monetary Fund"), "add_political_power = -43 hidden_effect = { mdr_debt_imf = yes }",
            "base = 43 modifier = { factor = 0.2 OR = { has_government = communism has_government = nationalist has_government = fascism } } modifier = { factor = 0 has_war = yes }", imf_ok, imf_tt),
          O(("Canjear los bonos por otros más largos", "Swap the bonds for longer ones"), "add_political_power = -53 hidden_effect = { mdr_debt_swap = yes }",
            "base = 19 modifier = { factor = 2.3 check_variable = { gdp_per_capita < 13 } } modifier = { factor = 7 original_tag = ARG }", "NOT = { has_country_flag = mdr_debt_swapped }", swap_tt),
          O(("No pagamos", "We do not pay"), "hidden_effect = { mdr_debt_stop_paying = yes }",
            f"base = 1 modifier = {{ factor = 7 check_variable = {{ mdr_debt_risk > 700 }} }} modifier = {{ factor = 0 OR = {{ original_tag = ARG has_war = yes is_subject = yes }} }} modifier = {{ add = 900 {real_default} }}",
            "is_subject = no NOT = { has_active_mission = debt_default_main_mission }", stop_tt)],
         pic="GFX_banking_crisis", trigger="check_variable = { mdr_debt_level > 1 } NOT = { has_active_mission = debt_default_main_mission }", comment="Debt crisis: the four ways out")
    m.ev(2, ("Los que prestan empiezan a preguntar", "The Lenders Start Asking"),
         ("Hace un año firmaban sin leer. Ahora mandan economistas jóvenes con zapatos caros que piden las planillas de tres años y no se quedan a almorzar.\\n\\nTodavía hay tiempo de arreglarlo sin que nadie se entere en la calle.",
          "A year ago they signed without reading. Now they send young economists in expensive shoes who ask for three years of spreadsheets and do not stay for lunch.\\n\\nThere is still time to fix it before the street finds out."),
         [O(("Ajustar ahora, que es más barato", "Adjust now, while it is cheaper"), "add_political_power = -23 hidden_effect = { mdr_debt_adjust = yes }", "base = 50", "NOT = { has_idea = mdr_debt_austerity }", adj_tt),
          O(("Ofrecer un canje antes de que lo pidan", "Offer a swap before they ask for it"), "add_political_power = -41 hidden_effect = { mdr_debt_swap = yes }", "base = 10", "NOT = { has_country_flag = mdr_debt_swapped }", swap_tt),
          O(("Que pregunten", "Let them ask"), "", "base = 10")],
         pic="GFX_stock_market", trigger="check_variable = { mdr_debt_level > 1 }", comment="Player only: before the crisis")
    m.ev(3, ("Cacerolas frente al Banco Central", "Pots and Pans at the Central Bank"),
         ("Empezó una jubilada con una olla y una cuchara de madera. A las diez de la noche eran cuadras enteras. Nadie grita contra los acreedores: no saben cómo se llaman. Al ministro sí lo conocen.",
          "It began with a pensioner, a pot and a wooden spoon. By ten at night it was whole blocks. Nobody shouts at the creditors: they do not know their names. The minister's they know."),
         [O(("Aflojar un poco la mano", "Loosen the grip a little"),
            "add_stability = 0.013 hidden_effect = { set_temp_variable = { treasury_change = { value = gdp_total multiply = -0.0037 } } modify_treasury_effect = yes set_temp_variable = { mdr_debt_anger = -11 } mdr_debt_street = yes set_temp_variable = { temp_opinion = 3 } change_labour_unions_opinion = yes add_to_variable = { mdr_unrest_hidden = -7 } clamp_variable = { var = mdr_unrest_hidden min = 0 max = 100 } }",
            "base = 57", None, ("Cuesta §R0,37%§! del PIB del tesoro y calma las protestas y a los sindicatos.", "Costs §R0.37%§! of GDP from the treasury and calms the protests and the unions.")),
          O(("Explicar los números por televisión", "Explain the figures on television"), "add_political_power = -29 hidden_effect = { set_temp_variable = { mdr_debt_anger = -5 } mdr_debt_street = yes }", "base = 31", None, ("Las protestas bajan un poco.", "Protests ease a little.")),
          O(("Vallas y gases", "Fences and tear gas"),
            "add_stability = -0.023 hidden_effect = { set_temp_variable = { mdr_debt_anger = -13 } mdr_debt_street = yes add_to_variable = { protest_radicalisation = 1 } clamp_variable = { var = protest_radicalisation min = 0 max = 10 } set_temp_variable = { temp_opinion = -9 } change_labour_unions_opinion = yes add_to_variable = { mdr_unrest_hidden = 9 } clamp_variable = { var = mdr_unrest_hidden min = 0 max = 100 } }",
            "base = 13 modifier = { factor = 2.7 has_elections = no }", None, ("Vacía la calle por ahora, pero §Rradicaliza§! las protestas, ofende a los sindicatos y suma descontento oculto.", "Clears the street for now, but §Rradicalises§! the protests, offends the unions and adds hidden unrest."))],
         pic="GFX_ecu_protest", trigger="check_variable = { mdr_debt_level = 3 }", comment="Protests during the crisis")
    m.ev(4, ("El bono se vendió antes del café", "The Bond Sold Out Before Coffee"),
         ("La subasta duró once minutos y sobraron compradores. El ministro pidió que se lo repitieran. Después se aflojó la corbata, por primera vez en mucho tiempo.",
          "The auction took eleven minutes and there were buyers left over. The minister asked them to say it again. Then he loosened his tie, for the first time in a long while."),
         [O(("Que quede en acta", "Put that on the record"), "add_political_power = 43 add_stability = 0.017", "base = 50")],
         pic="GFX_stock_market", comment="Player only: out of the crisis")
    m.write_events("mdr_debt_events")
    m.write_ideas("mdr_debt_ideas")

    # ---------------------------------------------------------------- decisions
    for k, es, en, des, den in (
            ("mdr_debt_category", "Deuda pública", "Public Debt", "Peso contra confianza." + figures_es, "Weight against confidence." + figures_en),
            ("mdr_debt_dec_adjust", "Plan de ajuste", "Austerity plan", "Dos años de recortes para que los números cierren antes de que los cierre otro.", "Two years of cuts to balance the books before someone else does."),
            ("mdr_debt_dec_swap", "Ofrecer un canje de deuda", "Offer a debt swap", "Papeles nuevos, más largos y por menos dinero. Los acreedores firman con cara de velorio.", "New papers, longer and for less money. The creditors sign with funeral faces.")):
        m.loc(k, es, en)
        m.loc(k + "_desc", des, den)
    m.loc("mdr_debt_adjust_tt", *adj_tt)
    m.loc("mdr_debt_swap_tt", *swap_tt)
    m.write("common/decisions/mdr_debt_decisions.txt", """mdr_debt_category = {
        mdr_debt_dec_adjust = {
            icon = GFX_decision_bancru_depts_button
            cost = 37
            days_re_enable = 910
            available = { NOT = { has_idea = mdr_debt_austerity } }
            complete_effect = {
                log = "[GetDateText]: [Root.GetName]: Decision mdr_debt_dec_adjust"
                custom_effect_tooltip = mdr_debt_adjust_tt
                hidden_effect = { mdr_debt_adjust = yes }
            }
            # Before the crisis, not after it: risky, or heavy and getting close, with a budget that does not close.
            ai_will_do = {
                base = 37
                modifier = { factor = 0 check_variable = { mdr_debt_risk < 87 } }
                modifier = { factor = 0 check_variable = { treasury_rate > 0 } check_variable = { mdr_debt_level < 3 } }
                modifier = { factor = 0 OR = { has_war = yes has_stability < 0.27 } }
                modifier = { factor = 3.1 check_variable = { mdr_debt_risk > 150 } }
            }
        }
        mdr_debt_dec_swap = {
            icon = GFX_decision_bancru_ask_button
            cost = 73
            days_re_enable = 1825
            visible = { check_variable = { mdr_debt_level > 1 } }
            available = {
                is_subject = no
                NOT = { has_country_flag = mdr_debt_swapped }
                NOT = { has_active_mission = debt_default_main_mission }
            }
            complete_effect = {
                log = "[GetDateText]: [Root.GetName]: Decision mdr_debt_dec_swap"
                custom_effect_tooltip = mdr_debt_swap_tt
                hidden_effect = { mdr_debt_swap = yes }
            }
            # Only when cutting was not enough.
            ai_will_do = {
                base = 13
                modifier = { factor = 0 check_variable = { mdr_debt_level < 3 } }
                modifier = { factor = 0 NOT = { has_idea = mdr_debt_austerity } NOT = { has_country_flag = mdr_debt_program } }
                modifier = { factor = 2.7 check_variable = { mdr_debt_risk > 300 } }
            }
        }
    }""")
    m.write_loc("mdr_debt")
    m.check_sprites([*icons.values(), "GFX_decision_bancru_depts_button", "GFX_decision_bancru_ask_button", "GFX_decisions_category_dept"])
    print("public debt:", len(m.events), "events,", len(rows()), "dated rows of confidence")


if __name__ == "__main__":
    main()

"""Aid and loans between states, and support for dependent states. Writes (do not edit by hand):
common/scripted_effects/mdr_aid.txt, common/scripted_triggers/mdr_aid_triggers.txt, common/scripted_diplomatic_actions/mdr_aid_action.txt,
common/decisions/mdr_subject_decisions.txt and its category, common/opinion_modifiers/mdr_aid_opinions.txt, common/on_actions/mdr_aid_on_actions.txt,
events/mdr_aid_events.txt and mdr_aid_l_*.yml. Run from the mod folder: python herramientas/make_aid.py, then anotar_eventos.py and make_diag_opciones.py.

Right-click action on a country: donate, offer a loan, ask for one, or forgive what it owes. Every amount is the smaller of a share of the
giver's GDP and a share of the receiver's, so a big country does not drown a small one and nobody is ruined by it.
Loans: one at a time per borrower, 48 monthly payments, outside the public debt of Millennium Dawn (it is a debt with a state, not with
the market, and must not pay interest twice). Three missed payments and the lender decides what to do.
AI: gives or lends once every 400 days at most, only to a friend in trouble, only with money to spare, and never borrows to do it.
Variables. Player with the window open: mdr_aid_to, mdr_aid_gift, mdr_aid_lend, mdr_aid_ask. Whoever is offered: mdr_aid_from, mdr_aid_kind
(1 gift, 2 loan, 3 it is asked to lend) and mdr_aid_amt. Borrower: mdr_aid_lender, mdr_aid_left, mdr_aid_pay, mdr_aid_miss (flag mdr_aid_debtor).
"""
from mdr_gen import O, Mod, influence, money

m = Mod("mdr_aid", "make_aid.py")
GIFT = (0.0011, 0.013)      # share of the giver's GDP, share of the receiver's
LOAN = (0.0037, 0.041)
INTEREST, MONTHS = 1.113, 48
SUB = (0.0031, 0.023)       # budget support of a dependent state


def mult(share):            # variables keep five decimals: multiply first, divide last
    return round(share * 1000, 4)


def amount(out, giver, taker, shares, scope_g, scope_t):
    """out = min(share of the giver's GDP, share of the receiver's), in billions, at least 0.01."""
    g, t = shares
    return f"""{scope_g} = {{ set_temp_variable = {{ mdr_t_a = gdp_total }} }} {scope_t} = {{ set_temp_variable = {{ mdr_t_b = gdp_total }} }}
        multiply_temp_variable = {{ mdr_t_a = {mult(g)} }} divide_temp_variable = {{ mdr_t_a = 1000 }}
        multiply_temp_variable = {{ mdr_t_b = {mult(t)} }} divide_temp_variable = {{ mdr_t_b = 1000 }}
        if = {{ limit = {{ check_variable = {{ mdr_t_a > mdr_t_b }} }} set_temp_variable = {{ mdr_t_a = mdr_t_b }} }}
        clamp_temp_variable = {{ var = mdr_t_a min = 0.01 }}
        set_variable = {{ {out} = mdr_t_a }} """


# ================================================================ triggers
HOME = "FROM = { is_autonomy_that_cannot_change_level = yes }"
m.write("common/scripted_triggers/mdr_aid_triggers.txt", f"""
# Scope: the other country. ROOT: whoever gives, lends or asks.
mdr_aid_target_ok = {{
    exists = yes
    NOT = {{ tag = ROOT }}
    NOT = {{ original_tag = ROOT }}
    NOT = {{ has_war_with = ROOT }}
    has_capitulated = no
    NOT = {{ has_idea = non_state_actor }}
}}
# Scope: a country that can part with money: no crisis of its own, no war at home.
mdr_aid_solvent = {{
    check_variable = {{ mdr_debt_level < 2 }}
    check_variable = {{ treasury > 0 }}
    has_civil_war = no
    has_capitulated = no
    NOT = {{ ai_has_major_economic_problems = yes }}
}}
# Scope: a country in trouble: a debt nobody wants, an empty treasury or an invasion.
mdr_aid_in_need = {{
    OR = {{
        check_variable = {{ mdr_debt_level > 1 }}
        AND = {{ check_variable = {{ mdr_debt_level > 0 }} check_variable = {{ treasury < 0.1 }} }}
        has_defensive_war = yes
    }}
}}
# Scope: the borrower. PREV: the lender it is thinking about.
mdr_aid_friend = {{
    OR = {{
        is_in_faction_with = PREV
        is_subject_of = PREV
        PREV = {{ has_guaranteed = PREV }}
        AND = {{ has_opinion = {{ target = PREV value > 37 }} PREV = {{ has_opinion = {{ target = PREV value > 37 }} }} }}
    }}
}}
# AI giver, ROOT = THIS. Large countries, at peace, with a treasury that does not notice it.
mdr_aid_ai_giver = {{
    is_ai = yes
    is_subject = no
    OR = {{ has_idea = super_power has_idea = great_power has_idea = large_power mdr_is_aid_donor = yes }}
    NOT = {{ has_country_flag = mdr_aid_ai_cd }}
    NOT = {{ has_country_flag = mdr_aid_debtor }}
    has_defensive_war = no
    mdr_aid_solvent = yes
    NOT = {{ ai_has_deficit = yes }}
    set_temp_variable = {{ mdr_t_spare = gdp_total }}
    multiply_temp_variable = {{ mdr_t_spare = 0.013 }}
    check_variable = {{ treasury > mdr_t_spare }}
}}
# Decisions on dependent states. ROOT: the overlord, FROM: the subject. Provinces with a governor are left out: they are not states.
mdr_sub_is_state = {{
    FROM = {{ exists = yes is_subject_of = ROOT }}
    NOT = {{ {HOME} }}
}}
# The overlord can pay the budget support of FROM.
mdr_sub_can_pay = {{
    FROM = {{ set_temp_variable = {{ mdr_t_b = gdp_total }} }}
    set_temp_variable = {{ mdr_t_a = gdp_total }}
    multiply_temp_variable = {{ mdr_t_a = {SUB[0]} }}
    multiply_temp_variable = {{ mdr_t_b = {SUB[1]} }}
    OR = {{ check_variable = {{ treasury > mdr_t_a }} check_variable = {{ treasury > mdr_t_b }} }}
}}
mdr_sub_corrupt = {{
    OR = {{ {' '.join(f'has_idea = corruption_level_{n:02d}' for n in range(5, 11))} }}
}}
""")

# ================================================================ effects
m.write("common/scripted_effects/mdr_aid.txt", f"""
# Scope: the other country. ROOT: the player. From the diplomatic action: works out the amounts and opens the window.
mdr_aid_open_for = {{
    ROOT = {{
        set_variable = {{ mdr_aid_to = PREV.id }}
        {amount('mdr_aid_gift', 0, 0, GIFT, 'ROOT', 'PREV')}
        {amount('mdr_aid_lend', 0, 0, LOAN, 'ROOT', 'PREV')}
        {amount('mdr_aid_ask', 0, 0, LOAN, 'PREV', 'ROOT')}
        set_variable = {{ mdr_aid_owes = 0 }}
        PREV = {{ if = {{ limit = {{ has_country_flag = mdr_aid_debtor check_variable = {{ mdr_aid_lender = ROOT.id }} }}
            set_temp_variable = {{ mdr_t_l = mdr_aid_left }} ROOT = {{ set_variable = {{ mdr_aid_owes = mdr_t_l }} }} }} }}
        country_event = {{ id = mdr_aid.1 }}
    }}
}}
# Scope: whoever makes the offer (ROOT too), event target mdr_aid_t the other. Input: temp variables mdr_t_kind and mdr_t_amt.
mdr_aid_propose = {{
    save_event_target_as = mdr_aid_f
    set_country_flag = {{ flag = mdr_aid_cd days = 97 value = 1 }}
    event_target:mdr_aid_t = {{
        ROOT = {{ set_country_flag = {{ flag = mdr_aid_cd@PREV days = 211 value = 1 }} }}
        set_variable = {{ mdr_aid_from = ROOT.id }}
        set_variable = {{ mdr_aid_kind = mdr_t_kind }}
        set_variable = {{ mdr_aid_amt = mdr_t_amt }}
        set_country_flag = {{ flag = mdr_aid_busy days = 31 value = 1 }}
        country_event = {{ id = mdr_aid.2 hours = 6 }}
    }}
}}
# Scope: whoever receives a gift (ROOT too), event target mdr_aid_f the giver, mdr_aid_amt the amount. The money may have gone meanwhile.
mdr_aid_take_gift = {{
    set_temp_variable = {{ mdr_t_amt = mdr_aid_amt }}
    set_temp_variable = {{ mdr_t_neg = mdr_t_amt }}
    multiply_temp_variable = {{ mdr_t_neg = -1 }}
    event_target:mdr_aid_f = {{ {money('mdr_t_neg')} }}
    {money('mdr_t_amt')}
    # Influence by what the money means here: up to 2.3%.
    set_temp_variable = {{ mdr_t_pct = mdr_t_amt }}
    multiply_temp_variable = {{ mdr_t_pct = 177 }}
    divide_temp_variable = {{ mdr_t_pct = gdp_total }}
    clamp_temp_variable = {{ var = mdr_t_pct min = 0.3 max = 2.3 }}
    set_temp_variable = {{ percent_change = mdr_t_pct }}
    event_target:mdr_aid_f = {{ set_temp_variable = {{ tag_index = THIS.id }} }}
    set_temp_variable = {{ influence_target = THIS.id }}
    change_influence_percentage = yes
    add_opinion_modifier = {{ target = event_target:mdr_aid_f modifier = mdr_aid_thanks }}
}}
# Scope: the borrower, event target mdr_aid_l the lender. Input: temp variable mdr_t_amt.
mdr_aid_take_loan = {{
    set_temp_variable = {{ mdr_t_neg = mdr_t_amt }}
    multiply_temp_variable = {{ mdr_t_neg = -1 }}
    event_target:mdr_aid_l = {{ {money('mdr_t_neg')} }}
    {money('mdr_t_amt')}
    set_variable = {{ mdr_aid_left = mdr_t_amt }}
    multiply_variable = {{ mdr_aid_left = {INTEREST} }}
    set_variable = {{ mdr_aid_pay = mdr_aid_left }}
    divide_variable = {{ mdr_aid_pay = {MONTHS} }}
    # Tiny loans would round to nothing.
    clamp_variable = {{ var = mdr_aid_pay min = 0.0005 }}
    set_variable = {{ mdr_aid_miss = 0 }}
    event_target:mdr_aid_l = {{ PREV = {{ set_variable = {{ mdr_aid_lender = PREV.id }} }} }}
    set_country_flag = mdr_aid_debtor
    set_temp_variable = {{ percent_change = 1.1 }}
    event_target:mdr_aid_l = {{ set_temp_variable = {{ tag_index = THIS.id }} }}
    set_temp_variable = {{ influence_target = THIS.id }}
    change_influence_percentage = yes
    add_opinion_modifier = {{ target = event_target:mdr_aid_l modifier = mdr_aid_lent }}
}}
# Scope: the borrower.
mdr_aid_clear = {{
    clr_country_flag = mdr_aid_debtor
    set_variable = {{ mdr_aid_left = 0 }} set_variable = {{ mdr_aid_pay = 0 }} set_variable = {{ mdr_aid_miss = 0 }} set_variable = {{ mdr_aid_lender = 0 }}
}}
# Every country, monthly. ROOT = THIS. Borrowers pay; an AI with money to spare looks for a friend in trouble.
mdr_aid_monthly = {{
    if = {{ limit = {{ has_country_flag = mdr_aid_debtor }} mdr_aid_pay_month = yes }}
    if = {{ limit = {{ mdr_aid_ai_giver = yes }} mdr_aid_ai_look = yes }}
}}
mdr_aid_pay_month = {{
    # A lender that no longer exists, or one we are fighting, collects nothing: the first ends the debt, the second only stops it.
    if = {{ limit = {{ NOT = {{ var:mdr_aid_lender = {{ exists = yes }} }} }} mdr_aid_clear = yes }}
    else_if = {{ limit = {{ has_war_with = var:mdr_aid_lender }} }}
    else_if = {{
        limit = {{ check_variable = {{ treasury > mdr_aid_pay }} }}
        set_temp_variable = {{ mdr_t_p = mdr_aid_pay }}
        if = {{ limit = {{ check_variable = {{ mdr_t_p > mdr_aid_left }} }} set_temp_variable = {{ mdr_t_p = mdr_aid_left }} }}
        set_temp_variable = {{ mdr_t_neg = mdr_t_p }}
        multiply_temp_variable = {{ mdr_t_neg = -1 }}
        set_temp_variable = {{ treasury_change = mdr_t_neg }} mdr_balance_due_loans = yes
        var:mdr_aid_lender = {{ set_temp_variable = {{ treasury_change = mdr_t_p }} mdr_balance_due_loans = yes }}
        subtract_from_variable = {{ mdr_aid_left = mdr_t_p }}
        set_variable = {{ mdr_aid_miss = 0 }}
        if = {{
            limit = {{ check_variable = {{ mdr_aid_left < 0.0004 }} }}
            var:mdr_aid_lender = {{ save_event_target_as = mdr_aid_l }}
            country_event = {{ id = mdr_aid.5 }}
            mdr_aid_clear = yes
        }}
    }}
    else = {{
        add_to_variable = {{ mdr_aid_miss = 1 }}
        if = {{
            limit = {{ check_variable = {{ mdr_aid_miss > 2 }} }}
            # The next notice, if it still does not pay, is half a year away.
            set_variable = {{ mdr_aid_miss = -3 }}
            save_event_target_as = mdr_aid_b
            var:mdr_aid_lender = {{ country_event = {{ id = mdr_aid.4 }} }}
        }}
    }}
}}
mdr_aid_ai_look = {{
    random = {{
        chance = 11
        random_other_country = {{
            limit = {{
                mdr_aid_target_ok = yes
                mdr_aid_in_need = yes
                mdr_aid_friend = yes
                NOT = {{ mdr_sn_general = yes }}
                NOT = {{ has_country_flag = mdr_aid_busy }}
                NOT = {{ has_country_flag = mdr_aid_helped }}
                # The wars of the calendar have their own aid (mdr_aft_ukr_aid).
                NOT = {{ has_country_flag = mdr_aft_scripted }}
            }}
            save_event_target_as = mdr_aid_t
            set_country_flag = {{ flag = mdr_aid_helped days = 293 value = 1 }}
            ROOT = {{
                set_country_flag = {{ flag = mdr_aid_ai_cd days = 401 value = 1 }}
                {amount('mdr_aid_gift', 0, 0, GIFT, 'ROOT', 'event_target:mdr_aid_t')}
                {amount('mdr_aid_lend', 0, 0, LOAN, 'ROOT', 'event_target:mdr_aid_t')}
                # A loan to whoever may pay it back; a gift to a country being invaded or drowning in debt.
                if = {{
                    limit = {{ event_target:mdr_aid_t = {{ has_defensive_war = no check_variable = {{ mdr_debt_level < 3 }} NOT = {{ has_country_flag = mdr_aid_debtor }} }} }}
                    set_temp_variable = {{ mdr_t_kind = 2 }}
                    set_temp_variable = {{ mdr_t_amt = mdr_aid_lend }}
                }}
                else = {{
                    set_temp_variable = {{ mdr_t_kind = 1 }}
                    set_temp_variable = {{ mdr_t_amt = mdr_aid_gift }}
                }}
                mdr_aid_propose = yes
            }}
        }}
    }}
}}
# Decisions on dependent states. ROOT: the overlord, FROM: the subject.
mdr_sub_pay_budget = {{
    {amount('mdr_sub_amt', 0, 0, SUB, 'ROOT', 'FROM')}
    set_temp_variable = {{ mdr_t_amt = mdr_sub_amt }}
    set_temp_variable = {{ mdr_t_neg = mdr_t_amt }}
    multiply_temp_variable = {{ mdr_t_neg = -1 }}
    {money('mdr_t_neg')}
    FROM = {{
        {money('mdr_t_amt')}
        add_stability = 0.017
        {influence('ROOT', 'FROM', 1.7)}
        add_opinion_modifier = {{ target = ROOT modifier = mdr_aid_thanks }}
    }}
}}
""", "# Aid and loans between states, and support for dependent states. Design and numbers in the generator.\n")

m.write("common/on_actions/mdr_aid_on_actions.txt", "on_actions = { on_monthly = { effect = { mdr_aid_monthly = yes } } }")
m.write("common/opinion_modifiers/mdr_aid_opinions.txt", """opinion_modifiers = {
    mdr_aid_thanks = { value = 17 decay = 0.43 }
    mdr_aid_lent = { value = 9 decay = 0.29 }
    mdr_aid_forgiven = { value = 27 decay = 0.31 }
    mdr_aid_squeezed = { value = -23 decay = 0.27 }
    mdr_aid_unpaid = { value = -13 decay = 0.37 }
    mdr_aid_spurned = { value = -4 decay = 0.61 }
    mdr_sub_meddled = { value = -11 decay = 0.31 }
}""")
for k, es, en in (("mdr_aid_thanks", "Ayuda recibida", "Aid Received"), ("mdr_aid_lent", "Nos prestaron", "They Lent to Us"), ("mdr_aid_forgiven", "Deuda perdonada", "Debt Forgiven"),
                  ("mdr_aid_squeezed", "Cobró con condiciones", "Collected with Strings"), ("mdr_aid_unpaid", "No nos pagan", "They Do Not Pay Us"),
                  ("mdr_aid_spurned", "Ayuda rechazada", "Aid Refused"), ("mdr_sub_meddled", "Auditores en los ministerios", "Auditors in the Ministries")):
    m.loc(k, es, en)

# ================================================================ diplomatic action
def ctt(key, es, en, trig):
    m.loc(key, es, en)
    return f"custom_trigger_tooltip = {{ tooltip = {key} {trig} }} "


m.write("common/scripted_diplomatic_actions/mdr_aid_action.txt", f"""scripted_diplomatic_actions = {{
    # Opens the window (event mdr_aid.1). ROOT is the player, THIS the other country. The AI acts from mdr_aid_monthly.
    mdr_aid_action = {{
        allowed = {{ always = yes }}
        visible = {{ NOT = {{ tag = ROOT }} ROOT = {{ is_ai = no }} }}
        selectable = {{
            {ctt('mdr_aid_target_tt', 'Existe, no se rindió y no estamos en guerra con él', 'It exists, has not surrendered and is not at war with us', 'mdr_aid_target_ok = yes')}
            {ctt('mdr_aid_busy_tt', 'No tiene otra oferta sin responder', 'It has no other offer waiting for an answer', 'NOT = { has_country_flag = mdr_aid_busy }')}
            {ctt('mdr_aid_cd_tt', 'Pasaron 97 días desde nuestra última oferta y 211 desde la última a este país', '97 days have passed since our last offer, and 211 since the last one to this country', 'ROOT = { NOT = { has_country_flag = mdr_aid_cd } NOT = { has_country_flag = mdr_aid_cd@PREV } }')}
            {ctt('mdr_aid_pp_tt', 'Tenemos 23 de poder político', 'We have 23 political power', 'ROOT = { has_political_power > 22.9 }')}
        }}
        requires_acceptance = no
        show_acceptance_on_action_button = no
        cost = 0
        icon = 1
        complete_effect = {{ log = "[GetDateText]: [Root.GetName]: diplomatic action complete_effect mdr_aid_action" mdr_aid_open_for = yes }}
        send_description = MDR_AID_ACTION_DESC
        receive_description = MDR_AID_ACTION_DESC
        ai_desire = {{ base = -1 }}
    }}
}}""")
m.loc("MDR_AID_ACTION_TITLE", "Ayuda y préstamos", "Aid and Loans")
m.loc("MDR_AID_ACTION_ACTION_DESC", "Donar dinero, ofrecer o pedir un préstamo, o perdonar lo que nos deben.", "Donate money, offer or ask for a loan, or forgive what they owe us.")
m.loc("MDR_AID_ACTION_DESC", "Se abre una ventana con las opciones y los montos.", "A window opens with the options and the amounts.")

# ================================================================ events
T = "event_target:mdr_aid_t"


def offer(kind, var, pp=23):
    return (f"add_political_power = -{pp} hidden_effect = {{ set_temp_variable = {{ mdr_t_kind = {kind} }} set_temp_variable = {{ mdr_t_amt = {var} }} mdr_aid_propose = yes }}")


m.ev(1, ("Ayuda y préstamos: [mdr_aid_t.GetName]", "Aid and Loans: [mdr_aid_t.GetName]"),
     ("El Tesoro preparó las cuentas. Los montos dependen del tamaño de las dos economías.\\n\\nDonación: §Y[?mdr_aid_gift|3]§! mil millones de dólares\\nPréstamo que podemos dar: §Y[?mdr_aid_lend|3]§! mil millones de dólares\\nPréstamo que podemos pedir: §Y[?mdr_aid_ask|3]§! mil millones de dólares\\nNos debe: §Y[?mdr_aid_owes|3]§! mil millones de dólares\\nEn el Tesoro: §Y[?treasury|3]§! mil millones de dólares",
      "The Treasury has prepared the figures. The amounts depend on the size of both economies.\\n\\nDonation: §Y[?mdr_aid_gift|3]§! billion dollars\\nLoan we can give: §Y[?mdr_aid_lend|3]§! billion dollars\\nLoan we can ask for: §Y[?mdr_aid_ask|3]§! billion dollars\\nIt owes us: §Y[?mdr_aid_owes|3]§! billion dollars\\nIn the Treasury: §Y[?treasury|3]§! billion dollars"),
     [O(("Dejarlo así.", "Leave it."), "", "base = 100"),
      O(("Donar.", "Donate."), offer(1, "mdr_aid_gift"), "base = 0", "check_variable = { treasury > mdr_aid_gift }",
        ("Si lo acepta, recibe el dinero, mejora la relación y ganamos hasta 2,3% de influencia.", "If it accepts, it receives the money, relations improve and we gain up to 2.3% influence.")),
      O(("Ofrecer un préstamo.", "Offer a loan."), offer(2, "mdr_aid_lend"), "base = 0", f"check_variable = {{ treasury > mdr_aid_lend }} {T} = {{ NOT = {{ has_country_flag = mdr_aid_debtor }} }}",
        ("Lo devuelve en 48 cuotas mensuales, con 11,3% de interés en total. Ganamos 1,1% de influencia.", "It pays it back in 48 monthly instalments, with 11.3% interest in all. We gain 1.1% influence.")),
      O(("Pedir un préstamo.", "Ask for a loan."), offer(3, "mdr_aid_ask"), "base = 0", f"NOT = {{ has_country_flag = mdr_aid_debtor }} {T} = {{ check_variable = {{ treasury > ROOT.mdr_aid_ask }} }}",
        ("Si acepta, lo devolvemos en 48 cuotas mensuales, con 11,3% de interés en total. Gana 1,1% de influencia sobre nosotros.", "If it accepts, we pay it back in 48 monthly instalments, with 11.3% interest in all. It gains 1.1% influence over us.")),
      O(("Perdonar lo que nos debe.", "Forgive what it owes us."), f"add_political_power = -23 hidden_effect = {{ {T} = {{ mdr_aid_clear = yes add_opinion_modifier = {{ target = ROOT modifier = mdr_aid_forgiven }} }} }}", "base = 0", "check_variable = { mdr_aid_owes > 0 }",
        ("La deuda queda en cero y la relación mejora mucho.", "The debt is wiped out and relations improve a great deal."))],
     "GFX_banking_crisis", imm="hidden_effect = { var:mdr_aid_to = { save_event_target_as = mdr_aid_t } }",
     comment="The player chooses. Amounts worked out in mdr_aid_open_for. The first option is what closing the window means.")

SAVE = "hidden_effect = { var:mdr_aid_from = { save_event_target_as = mdr_aid_f } }"
F = "event_target:mdr_aid_f"
K = lambda n: f"check_variable = {{ mdr_aid_kind = {n} }}"
END = "clr_country_flag = mdr_aid_busy"
RICH = f"{F} = {{ check_variable = {{ treasury > ROOT.mdr_aid_amt }} }}"
NEWS = f"{F} = {{ country_event = {{ id = mdr_aid.3 hours = 4 }} }}"
YES = f"set_country_flag = {{ flag = mdr_aid_said_yes days = 5 value = 1 }}"
m.ev(2, ("Una oferta de [mdr_aid_f.GetName]", "An Offer from [mdr_aid_f.GetName]"),
     [(K(1), "[mdr_aid_f.GetNameDefCap] ofrece §Y[?mdr_aid_amt|3]§! mil millones de dólares sin pedir nada por escrito. Nuestro embajador recuerda que lo que no se escribe también se cobra.",
       "[mdr_aid_f.GetNameDefCap] offers §Y[?mdr_aid_amt|3]§! billion dollars and asks for nothing in writing. Our ambassador points out that what is not written down is collected too."),
      (K(2), "[mdr_aid_f.GetNameDefCap] ofrece un préstamo de §Y[?mdr_aid_amt|3]§! mil millones de dólares a 48 cuotas mensuales. Es más barato que el mercado y tiene un solo dueño.",
       "[mdr_aid_f.GetNameDefCap] offers a loan of §Y[?mdr_aid_amt|3]§! billion dollars in 48 monthly instalments. It is cheaper than the market, and it has a single owner."),
      (K(3), "[mdr_aid_f.GetNameDefCap] nos pide un préstamo de §Y[?mdr_aid_amt|3]§! mil millones de dólares a 48 cuotas mensuales. Los bancos no quieren prestarle o le cobran demasiado.",
       "[mdr_aid_f.GetNameDefCap] asks us for a loan of §Y[?mdr_aid_amt|3]§! billion dollars in 48 monthly instalments. The banks will not lend to it, or charge it too much.")],
     [O(("No, gracias.", "No, thank you."), f"{F} = {{ add_opinion_modifier = {{ target = ROOT modifier = mdr_aid_spurned }} }} hidden_effect = {{ clr_country_flag = mdr_aid_said_yes {END} {NEWS} }}",
        # Asked to lend: the same reasons an AI needs to lend by itself. Offered a loan: only whoever needs it wants to owe.
        f"base = 9 modifier = {{ add = 100 {K(3)} OR = {{ NOT = {{ mdr_aid_solvent = yes }} NOT = {{ has_opinion = {{ target = {F} value > 17 }} }} {F} = {{ mdr_sn_general = yes }} {F} = {{ check_variable = {{ mdr_debt_level = 3 }} }} }} }} "
        f"modifier = {{ add = 47 {K(2)} NOT = {{ mdr_aid_in_need = yes }} }} modifier = {{ add = 90 has_opinion = {{ target = {F} value < -37 }} }}"),
      O(("Aceptar el dinero.", "Accept the money."), f"hidden_effect = {{ {YES} mdr_aid_take_gift = yes {END} {NEWS} }}", "base = 90", f"{K(1)} {RICH}",
        ("Recibimos el dinero. [mdr_aid_f.GetNameDefCap] gana influencia sobre nosotros.", "We receive the money. [mdr_aid_f.GetNameDefCap] gains influence over us.")),
      O(("Tomar el préstamo.", "Take the loan."), f"hidden_effect = {{ {YES} set_temp_variable = {{ mdr_t_amt = mdr_aid_amt }} {F} = {{ save_event_target_as = mdr_aid_l }} mdr_aid_take_loan = yes {END} {NEWS} }}", "base = 57", f"{K(2)} {RICH} NOT = {{ has_country_flag = mdr_aid_debtor }}",
        ("Recibimos el dinero y pagamos cada mes. Tres cuotas sin pagar y el acreedor decide qué hacer.", "We receive the money and pay every month. After three missed instalments the lender decides what to do.")),
      O(("Prestarle.", "Lend it."), f"hidden_effect = {{ {YES} set_temp_variable = {{ mdr_t_amt = mdr_aid_amt }} save_event_target_as = mdr_aid_l {F} = {{ mdr_aid_take_loan = yes }} {END} {NEWS} }}", "base = 41", f"{K(3)} check_variable = {{ treasury > mdr_aid_amt }} {F} = {{ NOT = {{ has_country_flag = mdr_aid_debtor }} }}",
        ("Sale del Tesoro y vuelve en 48 cuotas, con 11,3% de interés en total. Ganamos 1,1% de influencia.", "It leaves the Treasury and comes back in 48 instalments, with 11.3% interest in all. We gain 1.1% influence."))],
     "GFX_politics_negotiations", imm=SAVE, comment="Whoever receives the offer.")
m.ev(3, ("La respuesta de [FROM.GetName]", "The Answer of [FROM.GetName]"),
     [("FROM = { has_country_flag = mdr_aid_said_yes }", "[FROM.GetNameDefCap] aceptó. La transferencia ya se hizo.", "[FROM.GetNameDefCap] has accepted. The transfer has been made."),
      ("NOT = { FROM = { has_country_flag = mdr_aid_said_yes } }", "[FROM.GetNameDefCap] contestó con mucha cortesía que no.", "[FROM.GetNameDefCap] answered, very politely, no.")],
     [O(("Bien.", "Very well."), ai="base = 100")], "GFX_politics_talks", trigger="is_ai = no", comment="Players only: how it ended. FROM answered.")
B = "event_target:mdr_aid_b"
m.ev(4, ("[mdr_aid_b.GetNameDefCap] no paga", "[mdr_aid_b.GetNameDefCap] Is Not Paying"),
     ("Van tres cuotas sin pagar. El ministro de allá habla de un problema pasajero. Todavía debe §Y[?mdr_aid_seen|3]§! mil millones de dólares.",
      "Three instalments have gone unpaid. Their minister speaks of a passing problem. §Y[?mdr_aid_seen|3]§! billion dollars is still owed."),
     [O(("Darle más tiempo.", "Give it more time."), f"add_opinion_modifier = {{ target = {B} modifier = mdr_aid_unpaid }} hidden_effect = {{ {B} = {{ multiply_variable = {{ mdr_aid_pay = 0.61 }} }} }}", "base = 51",
        tt=("Las cuotas bajan 39% y son más.", "The instalments fall by 39%, and there are more of them.")),
      O(("Perdonar la deuda.", "Forgive the debt."), f"add_political_power = -31 hidden_effect = {{ {B} = {{ mdr_aid_clear = yes add_opinion_modifier = {{ target = ROOT modifier = mdr_aid_forgiven }} }} }}",
        f"base = 7 modifier = {{ add = 31 OR = {{ is_in_faction_with = {B} {B} = {{ has_defensive_war = yes }} }} }}", tt=("La deuda queda en cero y la relación mejora mucho.", "The debt is wiped out and relations improve a great deal.")),
      O(("Cobrarnos de otra manera.", "Collect some other way."), f"{B} = {{ add_stability = -0.017 add_opinion_modifier = {{ target = ROOT modifier = mdr_aid_squeezed }} }} hidden_effect = {{ {B} = {{ {influence('ROOT', 'THIS', 3.7)} mdr_aid_clear = yes }} }}",
        f"base = 23 modifier = {{ add = 23 NOT = {{ has_opinion = {{ target = {B} value > 0 }} }} }} modifier = {{ factor = 0.3 is_in_faction_with = {B} }}", tt=("La deuda se cancela a cambio de contratos y puestos: ganamos 3,7% de influencia.", "The debt is cancelled in exchange for contracts and posts: we gain 3.7% influence."))],
     "GFX_banking_crisis", trigger=f"{B} = {{ has_country_flag = mdr_aid_debtor }}", imm=f"hidden_effect = {{ {B} = {{ set_temp_variable = {{ mdr_t_l = mdr_aid_left }} }} set_variable = {{ mdr_aid_seen = mdr_t_l }} }}", comment="The lender, after three missed payments. Event target mdr_aid_b: the borrower.")
m.ev(5, ("La última cuota", "The Last Instalment"), ("Le terminamos de pagar a [mdr_aid_l.GetName]. En el ministerio alguien enmarcó el recibo.", "We have finished paying [mdr_aid_l.GetName]. Someone at the ministry has framed the receipt."),
     [O(("Una deuda menos.", "One debt less."), "add_political_power = 11", "base = 100")], "GFX_treaty")
m.write_events("mdr_aid_events")

# ================================================================ dependent states
def dec(k, icon, cost, nm, ds, avail, body, ai, reen, remove=None, days=0):
    m.used.add(icon)
    m.loc(k, *nm); m.loc(k + "_desc", *ds)
    return f"""{k} = {{ icon = {icon} cost = {cost} days_re_enable = {reen} {f'days_remove = {days}' if days else ''}
        target_array = subjects target_root_trigger = {{ num_subjects > 0 }} target_trigger = {{ mdr_sub_is_state = yes }}
        available = {{ {avail} }}
        complete_effect = {{ log = "[GetDateText]: [Root.GetName]: Decision {k} on [From.GetName]" {body} }}
        {f'remove_effect = {{ {remove} }}' if remove else ''}
        ai_will_do = {{ {ai} }} }} """


def tip(key, es, en):
    m.loc(key, es, en)
    return f"custom_effect_tooltip = {key} "


AIOK = "modifier = { factor = 0 OR = { mdr_aid_solvent = no ai_has_deficit = yes } } modifier = { factor = 0.4 has_war = yes }"
d = "mdr_subject_category = { "
d += dec("mdr_sub_budget", "GFX_decision_money_dec", 31, ("Sostener el presupuesto de [FROM.GetName]", "Support the Budget of [FROM.GetName]"),
         ("Sueldos de maestros, combustible para las patrullas, medicamentos. Lo que un Estado dependiente no llega a pagar, lo paga quien depende de que siga en pie.",
          "Teachers' wages, fuel for the patrols, medicines. What a dependent state cannot pay is paid by whoever depends on it staying on its feet."),
         ctt("mdr_sub_pay_tt", "El Tesoro alcanza para pagarlo", "The Treasury can afford it", "mdr_sub_can_pay = yes"),
         tip("mdr_sub_budget_tt", "Le damos 2,3% de su PIB (como mucho, 0,31% del nuestro). Gana 1,7% de estabilidad y nosotros 1,7% de influencia.",
             "We give it 2.3% of its GDP (at most 0.31% of ours). It gains 1.7% stability and we gain 1.7% influence.") + "hidden_effect = { mdr_sub_pay_budget = yes }",
         f"base = 1 modifier = {{ add = 7 FROM = {{ OR = {{ has_stability < 0.41 check_variable = {{ mdr_debt_level > 1 }} has_defensive_war = yes }} }} }} {AIOK}", 180)
d += dec("mdr_sub_audit", "GFX_decision_generic_police_action", 61, ("Auditar los ministerios de [FROM.GetName]", "Audit the Ministries of [FROM.GetName]"),
         ("Contadores nuestros revisan los contratos de allá. Aparecen puentes pagados dos veces y soldados que no existen. A los ministros no les gusta.",
          "Our accountants go through their contracts. Bridges paid for twice and soldiers who do not exist turn up. The ministers do not like it."),
         ctt("mdr_sub_corrupt_tt", "Su corrupción es de nivel 5 o más", "Its corruption is at level 5 or more", "FROM = { mdr_sub_corrupt = yes }"),
         tip("mdr_sub_audit_tt", "En 173 días baja un nivel su corrupción. Perdemos 2,9% de influencia y empeora la relación.", "In 173 days its corruption falls by one level. We lose 2.9% influence and relations get worse.")
         + "hidden_effect = { FROM = { add_opinion_modifier = { target = ROOT modifier = mdr_sub_meddled } } }",
         "base = 1 modifier = { add = 3 FROM = { OR = { has_idea = corruption_level_08 has_idea = corruption_level_09 has_idea = corruption_level_10 } } } modifier = { factor = 0 OR = { has_war = yes has_political_power < 137 } }", 293,
         f"if = {{ limit = {{ FROM = {{ exists = yes is_subject_of = ROOT }} }} FROM = {{ decrease_corruption = yes }} {influence('ROOT', 'FROM', -2.9)} }}", 173)
d += dec("mdr_sub_police", "GFX_decisions_police", 43, ("Instructores para la policía de [FROM.GetName]", "Trainers for the Police of [FROM.GetName]"),
         ("Un contingente chico enseña a patrullar sin disparar primero. También enseña a quién llamar cuando hay problemas.",
          "A small contingent teaches them to patrol without shooting first. It also teaches them whom to call when there is trouble."),
         ctt("mdr_sub_unstable_tt", "Su estabilidad es menor a 57%", "Its stability is below 57%", "FROM = { has_stability < 0.57 }")
         + ctt("mdr_sub_rifles_tt", "Tenemos 1.300 armas de infantería en el depósito", "We have 1,300 infantry weapons in the stockpile", "has_equipment = { infantry_weapons_type > 1299 }"),
         tip("mdr_sub_police_tt", "Mandamos 1.300 armas de infantería. Su estabilidad sube 4,3%.", "We send 1,300 infantry weapons. Its stability rises by 4.3%.")
         + "add_command_power = -7 hidden_effect = { send_equipment = { equipment = infantry_weapons_type amount = 1300 target = FROM } FROM = { add_stability = 0.043 } }",
         "base = 1 modifier = { add = 5 FROM = { has_stability < 0.31 } } modifier = { factor = 0 OR = { has_war = yes NOT = { has_equipment = { infantry_weapons_type > 4700 } } } }", 241)
m.write("common/decisions/mdr_subject_decisions.txt", d + "}")
m.write("common/decisions/categories/mdr_subject_categories.txt", "mdr_subject_category = { icon = GFX_decision_category_generic_foreign_policy priority = 129 visible = { num_subjects > 0 } }")
m.loc("mdr_subject_category", "Estados dependientes", "Dependent States")
m.loc("mdr_subject_category_desc", "Los países que dependen de nosotros también son un gasto. No aparecen las regiones y repúblicas que son parte de nuestro propio Estado.",
      "The countries that depend on us are also an expense. Regions and republics that are part of our own state are not listed.")
m.write_loc("mdr_aid")
m.check_sprites()
print("aid: ok")

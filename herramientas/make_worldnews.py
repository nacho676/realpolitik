"""World news (Realpolitik): short news for players about things that happen elsewhere and they would not hear of.

Writes: common/scripted_effects/mdr_worldnews.txt, common/scripted_triggers/mdr_worldnews_triggers.txt, events/mdr_worldnews_events.txt,
common/on_actions/mdr_worldnews_on_actions.txt, common/scripted_localisation/mdr_worldnews_loc.txt,
the texts (the rule itself is in common/game_rules/mdr_game_rules.txt). Company names come from make_mnc.py: run this after it.

One entry, mdr_wn_report. The other systems call the small wrappers (mdr_wn_debt, mdr_wn_nationalized, ...) with one line each:
make_debt.py, make_mnc.py, mdr_reprisals.txt, mdr_swift.txt, mdr_sanctions.txt, mdr_mongolia.txt.
The impositions of SWIFT, secondary sanctions and technology embargo already have their own news (mdr_swift.2, mdr_sec.3, mdr_sec.12).

Run from the mod folder:  python herramientas/make_worldnews.py
"""
from mdr_gen import ROOT, Mod
from make_mnc import COMPANIES

CAP_DAYS = 23        # at most one piece of news per player in this time; what does not fit is dropped
WAIT_DAYS = 5        # the most important of what arrives in these days is the one published (a reprisal replaces its nationalization)
BIG, HUGE = 930, 1900  # gdp_total (billions): large economy; so large that its crises are news for everybody

A, B = "[mdr_wn_a.GetName]", "[mdr_wn_b.GetName]"
CO, NUM, RANK = "[Root.mdr_wn_co_name]", "[?Root.mdr_wn_num|0]", "[Root.mdr_wn_rank_name]"

# type: (weight, a crisis of a very large country is news for everybody, picture, title (es, en), three texts (es, en))
NEWS = {
    1: (7, True, "GFX_news_market_crash", (f"Crisis de deuda en {A}", f"Debt crisis in {A}"), [
        (f"Nadie quiere los bonos de {A}. La deuda ya equivale al {NUM}% del PIB.",
         f"Nobody wants the bonds of {A}. Its debt now stands at {NUM}% of GDP."),
        (f"El Gobierno de {A} se quedó sin quien le preste a un precio razonable, con una deuda del {NUM}% del PIB.",
         f"The government of {A} has run out of lenders at any reasonable price, with debt at {NUM}% of GDP."),
        (f"Los mercados le cierran la puerta a {A}: debe el {NUM}% de su PIB y cada vencimiento es una prueba.",
         f"Markets have shut the door on {A}: it owes {NUM}% of its GDP and every maturity is a test.")]),
    2: (9, True, "GFX_news_market_crash", (f"{A} deja de pagar", f"{A} stops paying"), [
        (f"El Gobierno de {A} suspende los pagos de una deuda que llegaba al {NUM}% del PIB.",
         f"The government of {A} has suspended payments on a debt that had reached {NUM}% of GDP."),
        (f"Cesación de pagos en {A}. Los acreedores tenían en la mano el equivalente al {NUM}% de la economía del país.",
         f"Default in {A}. Creditors were holding paper worth {NUM}% of the country's economy."),
        (f"{A} anuncia que no pagará. Con una deuda del {NUM}% del PIB, a los tenedores de bonos les espera una larga negociación.",
         f"{A} announces it will not pay. With debt at {NUM}% of GDP, bondholders face a long negotiation.")]),
    3: (3, True, "GFX_world_stockmarket", (f"{A} sale de la crisis de deuda", f"{A} leaves its debt crisis"), [
        (f"Los inversores vuelven a comprar bonos de {A}. La deuda queda en el {NUM}% del PIB.",
         f"Investors are buying the bonds of {A} again. Debt stands at {NUM}% of GDP."),
        (f"Lo peor pasó en {A}: el Gobierno vuelve a conseguir crédito, con una deuda del {NUM}% del PIB.",
         f"The worst is over in {A}: the government can borrow again, with debt at {NUM}% of GDP."),
        (f"El Tesoro de {A} respira. Con la deuda en el {NUM}% del PIB, ya nadie habla de colapso.",
         f"The treasury of {A} can breathe again. With debt at {NUM}% of GDP, nobody is talking about collapse.")]),
    4: (4, False, "GFX_news_refinery_industry", (f"{A} nacionaliza {CO}", f"{A} nationalises {CO}"), [
        (f"El Gobierno de {A} toma el control de las operaciones de {CO}, empresa con sede en {B}.",
         f"The government of {A} has taken over the local operations of {CO}, a company based in {B}."),
        (f"{CO} pierde sus activos en {A}, que ahora son del Estado. En {B} hablan de expropiación.",
         f"{CO} has lost its assets in {A}, which now belong to the state. In {B} they call it expropriation."),
        (f"Desde hoy lo que {CO} tenía en {A} es una empresa estatal. El país sede, {B}, todavía no respondió.",
         f"From today, what {CO} owned in {A} is a state company. Its home country, {B}, has yet to answer.")]),
    5: (5, False, "GFX_news_trade_agreement", (f"Aranceles contra {A}", f"Tariffs against {A}"), [
        (f"El Gobierno de {B} castiga con aranceles a {A} por la nacionalización de {CO}.",
         f"The government of {B} is punishing {A} with tariffs over the nationalisation of {CO}."),
        (f"La expropiación de {CO} le cuesta caro a {A}: sus productos pagarán más para entrar a {B} durante dos años.",
         f"The expropriation of {CO} is proving costly for {A}: its goods will pay more to enter {B} for two years."),
        (f"Guerra comercial entre {B} y {A}. El motivo tiene nombre: {CO}.",
         f"Trade war between {B} and {A}. The reason has a name: {CO}.")]),
    6: (6, False, "GFX_news_press_conference", (f"Activos congelados a {A}", f"Assets of {A} frozen"), [
        (f"Los tribunales de {B} congelan fondos de {A} en el exterior por la nacionalización de {CO}.",
         f"Courts in {B} have frozen funds that {A} held abroad over the nationalisation of {CO}."),
        (f"{B} responde a la expropiación de {CO} donde más duele: en las cuentas de {A}.",
         f"{B} answers the expropriation of {CO} where it hurts most: in the accounts of {A}."),
        (f"El caso {CO} escala. El Gobierno de {B} inmoviliza dinero de {A} hasta que haya indemnización.",
         f"The {CO} case escalates. The government of {B} is holding money of {A} until there is compensation.")]),
    7: (5, True, "GFX_news_trade_agreement", (f"{A} vuelve a SWIFT", f"{A} returns to SWIFT"), [
        (f"El Gobierno de {B} levanta la expulsión: los bancos de {A} vuelven al sistema de pagos internacional.",
         f"The government of {B} lifts the expulsion: the banks of {A} are back in the international payment system."),
        (f"Termina el aislamiento financiero de {A}, que recupera la mayor parte de sus reservas congeladas.",
         f"The financial isolation of {A} is over, and most of its frozen reserves are coming back."),
        (f"Los bancos de {A} pueden volver a transferir dinero al exterior, con el visto bueno de {B}.",
         f"The banks of {A} can send money abroad again, with the blessing of {B}.")]),
    8: (4, True, "GFX_news_press_conference", (f"Fin de las sanciones secundarias contra {A}", f"Secondary sanctions on {A} end"), [
        (f"El Gobierno de {B} deja de castigar a quienes comercian con {A}.",
         f"The government of {B} will no longer punish those who trade with {A}."),
        (f"Comerciar con {A} deja de ser un riesgo: {B} retira las sanciones secundarias.",
         f"Trading with {A} is no longer a risk: {B} is withdrawing its secondary sanctions."),
        (f"Las empresas pueden volver a {A} sin miedo a las represalias de {B}.",
         f"Companies can return to {A} without fear of reprisals from {B}.")]),
    9: (4, True, "GFX_news_trade_agreement", (f"Fin del embargo tecnológico a {A}", f"Technology embargo on {A} lifted"), [
        (f"El Gobierno de {B} vuelve a permitir la venta de alta tecnología a {A}.",
         f"The government of {B} allows high technology to be sold to {A} again."),
        (f"{A} recupera el acceso a chips y maquinaria avanzada que {B} le negaba.",
         f"{A} regains access to the chips and advanced machinery that {B} had been denying it."),
        (f"Se levanta el embargo: los proveedores de {B} ya pueden tomar pedidos de {A}.",
         f"The embargo is lifted: suppliers in {B} can take orders from {A} again.")]),
    10: (5, True, "GFX_news_press_conference", (f"{A} sube de rango", f"{A} rises"), [
        (f"Nadie lo anunció, pero el trato ya cambió: {A} es ahora {RANK}.",
         f"Nobody announced it, but it is already being treated differently: {A} is now {RANK}."),
        (f"En las cumbres, a {A} le cambiaron el lugar en la mesa. Para los analistas ya es {RANK}.",
         f"At summits {A} has been given another seat at the table. Analysts now count it as {RANK}."),
        (f"El peso de {A} en la economía mundial ya es el de {RANK}.",
         f"The weight of {A} in the world economy makes it {RANK}.")]),
    11: (5, True, "GFX_news_market_crash", (f"{A} pierde peso en el mundo", f"{A} loses weight in the world"), [
        (f"{A} ya no pesa lo que pesaba. Para los analistas ahora es {RANK}.",
         f"{A} does not weigh what it used to. Analysts now count it as {RANK}."),
        (f"Fue lento y nadie quiso decirlo primero: {A} hoy es {RANK}.",
         f"It was slow, and nobody wanted to say it first: today {A} is {RANK}."),
        (f"Las embajadas en {A} reciben menos personal y menos visitas. Hoy es {RANK}.",
         f"Embassies in {A} are getting fewer staff and fewer visits. Today it is {RANK}.")]),
}
# Fixtures of the diagnostic control: (subject, other party) per type.
FIX = {1: ("ARG", None), 2: ("ARG", None), 3: ("ARG", None), 4: ("VEN", "USA"), 5: ("ARG", "SPR"),
       6: ("VEN", "USA"), 7: ("PER", "USA"), 8: ("PER", "USA"), 9: ("SOV", "USA"),
       10: ("CHI", None), 11: ("SOV", None)}


# What is at stake, added to every wording of the type.
STAKES = {
    10: ("Sus vecinos van a consultar antes de decidir, y sus rivales van a mirar qué compra su ejército.", "Its neighbours will consult it before deciding, and its rivals will watch what its army buys."),
    11: ("Sus aliados empiezan a buscar otras garantías, y sus rivales, a probar hasta dónde llega.", "Its allies are starting to look for other guarantees, and its rivals to test how far it reaches."),
    1: ("Si nadie presta, quedan dos caminos: un recorte brutal o dejar de pagar.", "If nobody lends, two roads remain: brutal cuts or default."),
    2: ("El país queda fuera del crédito por años, y sus bancos y sus socios cargan con las pérdidas.", "The country is shut out of credit for years, and its banks and partners bear the losses."),
    3: ("Vuelve a haber margen para gastar, pero los acreedores no olvidan rápido.", "There is room to spend again, but creditors do not forget quickly."),
    4: ("La sede puede callar, protestar, poner aranceles o congelar fondos, y otras empresas miran antes de invertir.", "The home country may stay silent, protest, impose tariffs or freeze funds, and other firms will think twice before investing."),
    5: ("La salida sigue abierta: una indemnización cerraría la disputa.", "There is still a way out: compensation would close the dispute."),
    6: ("Sin esa plata el Gobierno tiene menos margen; una indemnización destrabaría las cuentas.", "Without that money the government has less room; compensation would unlock the accounts."),
    7: ("Vuelven las exportaciones y la inversión que el corte había frenado.", "Exports and investment that the cut had stalled can return."),
    8: ("Los socios que se habían ido pueden volver a comprar y vender sin castigo.", "Partners who left can buy and sell again without punishment."),
    9: ("La industria y los laboratorios pueden volver a comprar lo que habían tenido que reemplazar o contrabandear.", "Industry and laboratories can buy again what they had to replace or smuggle."),
}


def cid_index(cid):
    return next(i for i, c in enumerate(COMPANIES, 1) if c[0] == cid)


def effects():
    weights = "".join(f"{'if' if t == 1 else 'else_if'} = {{ limit = {{ check_variable = {{ mdr_wn_in_type = {t} }} }} set_temp_variable = {{ mdr_wn_new = {w} }} }} "
                      for t, (w, *_r) in NEWS.items())
    wide = " ".join(f"check_variable = {{ mdr_wn_in_type = {t} }}" for t, n in NEWS.items() if n[1])
    publish = "".join(f"{'if' if t == 1 else 'else_if'} = {{ limit = {{ check_variable = {{ mdr_wn_type = {t} }} }} news_event = {{ id = mdr_wn.{10 + t} }} }} "
                      for t in NEWS)
    control = ""
    for t, (who, oth) in FIX.items():
        exist = f"country_exists = {who}" + (f" country_exists = {oth}" if oth else "")
        control += f"""
        if = {{ limit = {{ {exist} }}
            set_variable = {{ mdr_wn_type = {t} }}
            set_variable = {{ mdr_wn_who = {who}.id }}
            set_variable = {{ mdr_wn_oth = {oth + '.id' if oth else 0} }}
            set_variable = {{ mdr_wn_co = {cid_index('exxonmobil') if 4 <= t <= 6 else 0} }}
            set_variable = {{ mdr_wn_num = 57 }}
            mdr_wn_build = yes
            if = {{ limit = {{ check_variable = {{ mdr_wn_ok = 1 }} }}
                log = "MDR DIAG OK Noticias: tipo {t} armado: [mdr_wn_a.GetName]{', [mdr_wn_b.GetName]' if oth else ''}{', [This.mdr_wn_co_name]' if 4 <= t <= 6 else ''} [GetDateText]"
            }}
            else = {{ log = "MDR DIAG FALLA Noticias: tipo {t} no se arma [GetDateText]" }}
        }}
        else = {{ log = "MDR DIAG INFO Noticias: tipo {t} sin probar, faltan sus paises" }}"""
    return f"""
    # THE entry. Subject country scope. Temps: mdr_wn_in_type (1..{len(NEWS)}), mdr_wn_in_other (country id or 0),
    # mdr_wn_in_co (company number, 0 = none) and mdr_wn_in_num.
    # Only human players are looked at.
    mdr_wn_report = {{
        if = {{ limit = {{ mdr_wn_on = yes }}
            set_temp_variable = {{ mdr_wn_huge = 0 }}
            set_temp_variable = {{ mdr_wn_big = 0 }}
            if = {{ limit = {{ OR = {{ is_major = yes check_variable = {{ gdp_total > {HUGE} }} }} }} set_temp_variable = {{ mdr_wn_huge = 1 }} }}
            if = {{ limit = {{ check_variable = {{ gdp_total > {BIG} }} }} set_temp_variable = {{ mdr_wn_big = 1 }} }}
            every_country = {{ limit = {{ is_ai = no }} mdr_wn_consider = yes }}
        }}
    }}

    # Player scope, PREV = the subject. How much the player cares; nothing at all means no news.
    mdr_wn_consider = {{
        set_temp_variable = {{ mdr_wn_me = THIS.id }}
        if = {{ limit = {{ NOT = {{ tag = PREV }} NOT = {{ check_variable = {{ mdr_wn_in_other = mdr_wn_me }} }} NOT = {{ has_country_flag = mdr_wn_cd }} }}
            set_temp_variable = {{ mdr_wn_rel = 0 }}
            if = {{ limit = {{ is_neighbor_of = PREV }} add_to_temp_variable = {{ mdr_wn_rel = 5 }} }}
            if = {{ limit = {{ is_in_faction_with = PREV }} add_to_temp_variable = {{ mdr_wn_rel = 4 }} }}
            if = {{ limit = {{ has_country_flag = trade_agreement@PREV }} add_to_temp_variable = {{ mdr_wn_rel = 2 }} }}
            # Strong influence in either direction: one of the three biggest influencers.
            set_temp_variable = {{ mdr_wn_infl = 0 }}
            set_temp_variable = {{ mdr_wn_them = PREV.id }}
            if = {{ limit = {{ OR = {{ check_variable = {{ influence_array^0 = mdr_wn_them }} check_variable = {{ influence_array^1 = mdr_wn_them }} check_variable = {{ influence_array^2 = mdr_wn_them }} }} }} set_temp_variable = {{ mdr_wn_infl = 3 }} }}
            PREV = {{ if = {{ limit = {{ OR = {{ check_variable = {{ influence_array^0 = mdr_wn_me }} check_variable = {{ influence_array^1 = mdr_wn_me }} check_variable = {{ influence_array^2 = mdr_wn_me }} }} }} set_temp_variable = {{ mdr_wn_infl = 3 }} }} }}
            add_to_temp_variable = {{ mdr_wn_rel = mdr_wn_infl }}
            if = {{ limit = {{ check_variable = {{ mdr_wn_huge = 1 }} OR = {{ {wide} }} }} add_to_temp_variable = {{ mdr_wn_rel = 6 }} }}
            else_if = {{ limit = {{ check_variable = {{ mdr_wn_big = 1 }} }} add_to_temp_variable = {{ mdr_wn_rel = 2 }} }}
            if = {{ limit = {{ check_variable = {{ mdr_wn_rel > 0 }} }}
                {weights}
                add_to_temp_variable = {{ mdr_wn_new = mdr_wn_rel }}
                if = {{ limit = {{ NOT = {{ has_country_flag = mdr_wn_pending }} }}
                    mdr_wn_store = yes
                    set_country_flag = {{ flag = mdr_wn_pending days = {WAIT_DAYS + 3} value = 1 }}
                    country_event = {{ id = mdr_wn.1 days = {WAIT_DAYS} }}
                }}
                else_if = {{ limit = {{ check_variable = {{ mdr_wn_score < mdr_wn_new }} }} mdr_wn_store = yes }}
            }}
        }}
    }}

    mdr_wn_store = {{
        set_variable = {{ mdr_wn_score = mdr_wn_new }}
        set_variable = {{ mdr_wn_type = mdr_wn_in_type }}
        set_variable = {{ mdr_wn_who = mdr_wn_them }}
        set_variable = {{ mdr_wn_oth = mdr_wn_in_other }}
        set_variable = {{ mdr_wn_co = mdr_wn_in_co }}
        set_variable = {{ mdr_wn_num = mdr_wn_in_num }}
    }}

    # Player scope: the countries of the stored news and which of the three wordings. mdr_wn_ok = 1 when it can be shown.
    mdr_wn_build = {{
        set_variable = {{ mdr_wn_ok = 0 }}
        if = {{ limit = {{ check_variable = {{ mdr_wn_who > 0 }} }}
            var:mdr_wn_who = {{ save_event_target_as = mdr_wn_a }}
            set_variable = {{ mdr_wn_ok = 1 }}
        }}
        if = {{ limit = {{ check_variable = {{ mdr_wn_oth > 0 }} }} var:mdr_wn_oth = {{ save_event_target_as = mdr_wn_b }} }}
        else_if = {{ limit = {{ check_variable = {{ mdr_wn_type > 3 }} check_variable = {{ mdr_wn_type < 10 }} }} set_variable = {{ mdr_wn_ok = 0 }} }}
        if = {{ limit = {{ check_variable = {{ mdr_wn_type > 3 }} check_variable = {{ mdr_wn_type < 7 }} OR = {{ check_variable = {{ mdr_wn_co < 1 }} check_variable = {{ mdr_wn_co > {len(COMPANIES)} }} }} }} set_variable = {{ mdr_wn_ok = 0 }} }}
        random_list = {{ 1 = {{ set_variable = {{ mdr_wn_var = 0 }} }} 1 = {{ set_variable = {{ mdr_wn_var = 1 }} }} 1 = {{ set_variable = {{ mdr_wn_var = 2 }} }} }}
    }}

    # Player scope, WAIT_DAYS after the first report (mdr_wn.1).
    mdr_wn_publish = {{
        clr_country_flag = mdr_wn_pending
        mdr_wn_build = yes
        if = {{ limit = {{ mdr_wn_on = yes check_variable = {{ mdr_wn_ok = 1 }} }}
            set_country_flag = {{ flag = mdr_wn_cd days = {CAP_DAYS} value = 1 }}
            # The diagnostic run forces events: they are written down instead of shown.
            if = {{ limit = {{ mdr_diag_on = yes }} log = "MDR DIAG INFO Noticia tipo [?mdr_wn_type|0] sobre [mdr_wn_a.GetName], puntaje [?mdr_wn_score|0] [GetDateText]" }}
            else = {{ {publish} }}
        }}
    }}

    # ---- hooks: one line each in the other systems ----
    # Country scope, monthly, from mdr_debt_news. Falls into crisis, stops paying, gets out.
    mdr_wn_debt = {{
        set_temp_variable = {{ mdr_wn_in_type = 0 }}
        set_temp_variable = {{ mdr_wn_in_num = mdr_debt_pct }}
        if = {{ limit = {{ has_active_mission = debt_default_main_mission }}
            if = {{ limit = {{ NOT = {{ has_country_flag = mdr_wn_in_default }} }}
                set_country_flag = mdr_wn_in_default
                set_temp_variable = {{ mdr_wn_in_type = 2 }}
                # Half of the old debt is what Millennium Dawn keeps in debt_default_total.
                set_temp_variable = {{ mdr_wn_in_num = {{ value = debt_default_total multiply = 200 divide = {{ value = gdp_total clamp = {{ min = 0.05 max = 10000000 }} }} clamp = {{ min = 0 max = 999 }} }} }}
            }}
        }}
        else_if = {{ limit = {{ has_country_flag = mdr_wn_in_default check_variable = {{ mdr_debt_level < 3 }} }}
            clr_country_flag = mdr_wn_in_default
            set_temp_variable = {{ mdr_wn_in_type = 3 }}
        }}
        else_if = {{ limit = {{ check_variable = {{ mdr_debt_level = 3 }} check_variable = {{ mdr_debt_old = 2 }} NOT = {{ has_country_flag = mdr_wn_crisis_told }} }}
            set_country_flag = {{ flag = mdr_wn_crisis_told days = 365 value = 1 }}
            set_temp_variable = {{ mdr_wn_in_type = 1 }}
        }}
        else_if = {{ limit = {{ check_variable = {{ mdr_debt_level = 2 }} check_variable = {{ mdr_debt_old = 3 }} NOT = {{ has_country_flag = mdr_wn_out_told }} }}
            set_country_flag = {{ flag = mdr_wn_out_told days = 365 value = 1 }}
            set_temp_variable = {{ mdr_wn_in_type = 3 }}
        }}
        if = {{ limit = {{ check_variable = {{ mdr_wn_in_type > 0 }} }}
            set_temp_variable = {{ mdr_wn_in_other = 0 }}
            set_temp_variable = {{ mdr_wn_in_co = 0 }}
            mdr_wn_report = yes
        }}
    }}

    # Expropriator scope. Temps mdr_wn_in_co and mdr_wn_in_other (headquarters).
    mdr_wn_nationalized = {{
        set_variable = {{ mdr_wn_last_co = mdr_wn_in_co }}
        set_temp_variable = {{ mdr_wn_in_type = 4 }}
        set_temp_variable = {{ mdr_wn_in_num = 0 }}
        mdr_wn_report = yes
    }}

    # Expropriator scope, after mdr_reprisal_set_cost (mdr_rep_hq).
    mdr_wn_reprisal = {{
        set_temp_variable = {{ mdr_wn_in_other = mdr_rep_hq }}
        set_temp_variable = {{ mdr_wn_in_co = mdr_wn_last_co }}
        set_temp_variable = {{ mdr_wn_in_num = 0 }}
        mdr_wn_report = yes
    }}
    mdr_wn_reprisal_tariffs = {{ set_temp_variable = {{ mdr_wn_in_type = 5 }} mdr_wn_reprisal = yes }}
    mdr_wn_reprisal_freeze = {{ set_temp_variable = {{ mdr_wn_in_type = 6 }} mdr_wn_reprisal = yes }}

    # Target scope. Temp mdr_wn_in_other = the power that lifts it.
    mdr_wn_lifted = {{
        set_temp_variable = {{ mdr_wn_in_co = 0 }}
        set_temp_variable = {{ mdr_wn_in_num = 0 }}
        mdr_wn_report = yes
    }}
    mdr_wn_swift_lifted = {{ set_temp_variable = {{ mdr_wn_in_type = 7 }} mdr_wn_lifted = yes }}
    mdr_wn_sec_lifted = {{ set_temp_variable = {{ mdr_wn_in_type = 8 }} set_temp_variable = {{ mdr_wn_in_other = mdr_sec_imposer }} mdr_wn_lifted = yes }}
    mdr_wn_te_lifted = {{ set_temp_variable = {{ mdr_wn_in_type = 9 }} set_temp_variable = {{ mdr_wn_in_other = mdr_te_imposer }} mdr_wn_lifted = yes }}

    # Country scope, monthly (mdr_on_actions.txt). Millennium Dawn's rank (power_ranking_name_var, worked out every quarter) as steps: 4 superpower,
    # 3 great, 2 large, 1 the rest. A change counts when it has lasted four months, so a country on the edge does not go up and down in the news.
    mdr_rank_monthly = {{
        if = {{ limit = {{ has_variable = power_ranking_name_var }}
            set_temp_variable = {{ mdr_rk = 1 }}
            if = {{ limit = {{ check_variable = {{ power_ranking_name_var = 2 }} }} set_temp_variable = {{ mdr_rk = 4 }} }}
            else_if = {{ limit = {{ check_variable = {{ power_ranking_name_var = 3 }} }} set_temp_variable = {{ mdr_rk = 3 }} }}
            else_if = {{ limit = {{ check_variable = {{ power_ranking_name_var = 4 }} }} set_temp_variable = {{ mdr_rk = 2 }} }}
            if = {{ limit = {{ NOT = {{ has_variable = mdr_rank_told }} }} set_variable = {{ mdr_rank_told = mdr_rk }} }}
            else_if = {{ limit = {{ NOT = {{ check_variable = {{ mdr_rank_told = mdr_rk }} }} }}
                add_to_variable = {{ mdr_rank_wait = 1 }}
                if = {{ limit = {{ check_variable = {{ mdr_rank_wait > 3 }} }}
                    set_temp_variable = {{ mdr_wn_in_type = 11 }}
                    if = {{ limit = {{ check_variable = {{ mdr_rk > mdr_rank_told }} }} set_temp_variable = {{ mdr_wn_in_type = 10 }} }}
                    set_variable = {{ mdr_rank_told = mdr_rk }}
                    set_variable = {{ mdr_rank_wait = 0 }}
                    set_temp_variable = {{ mdr_wn_in_other = 0 }}
                    set_temp_variable = {{ mdr_wn_in_co = 0 }}
                    set_temp_variable = {{ mdr_wn_in_num = mdr_rk }}
                    # A player's own country is told directly.
                    if = {{ limit = {{ is_ai = no mdr_wn_on = yes }}
                        set_variable = {{ mdr_wn_num = mdr_rk }}
                        if = {{ limit = {{ check_variable = {{ mdr_wn_in_type = 10 }} }} country_event = {{ id = mdr_wn.30 }} }}
                        else = {{ country_event = {{ id = mdr_wn.31 }} }}
                    }}
                    mdr_wn_report = yes
                }}
            }}
            else = {{ set_variable = {{ mdr_rank_wait = 0 }} }}
        }}
    }}

    # Diagnostic control, player scope: one news of each type is put together, nothing is shown.
    mdr_wn_check = {{
        {control}
        clear_variable = mdr_wn_type
        clear_variable = mdr_wn_score
    }}
    """


def events():
    out = [f"""
    # Hidden: the wait is over, the stored news goes out.
    country_event = {{ id = mdr_wn.1 hidden = yes is_triggered_only = yes immediate = {{ mdr_wn_publish = yes }} }}

    # Diagnostic rule only (mdr_worldnews_on_actions.txt).
    country_event = {{ id = mdr_wn.90 hidden = yes is_triggered_only = yes immediate = {{ mdr_wn_check = yes }} }}
    """]
    for t, (_w, _wide, pic, _title, texts) in NEWS.items():
        eid = f"mdr_wn.{10 + t}"
        descs = " ".join(f"desc = {{ text = {eid}.d{i} trigger = {{ check_variable = {{ mdr_wn_var = {i} }} }} }}" for i in range(len(texts)))
        out.append(f"news_event = {{ id = {eid} title = {eid}.t {descs} picture = {pic} is_triggered_only = yes option = {{ name = {eid}.a }} }}")
    for n in (30, 31):
        out.append(f"country_event = {{ id = mdr_wn.{n} title = mdr_wn.{n}.t desc = mdr_wn.{n}.d picture = {'GFX_politics_talks' if n == 30 else 'GFX_politics_demands'} is_triggered_only = yes option = {{ name = mdr_wn.{n}.a }} }}")
    return "add_namespace = mdr_wn\n" + "\n".join(out)


def main():
    m = Mod("mdr_wn", "make_worldnews.py")
    m.write("common/scripted_effects/mdr_worldnews.txt", effects())
    m.write("common/scripted_triggers/mdr_worldnews_triggers.txt",
            "mdr_wn_on = { NOT = { has_game_rule = { rule = mdr_rule_worldnews option = disabled } } }")
    m.write("events/mdr_worldnews_events.txt", events())
    m.write("common/on_actions/mdr_worldnews_on_actions.txt", """
    on_actions = { on_startup = { effect = {
        every_country = { limit = { is_ai = no mdr_diag_on = yes mdr_wn_on = yes } country_event = { id = mdr_wn.90 days = 9 } }
    } } }""")
    names = " ".join(f"text = {{ trigger = {{ check_variable = {{ mdr_wn_co = {i} }} }} localization_key = mdr_wn_co_{i} }}" for i in range(1, len(COMPANIES) + 1))
    m.write("common/scripted_localisation/mdr_worldnews_loc.txt",
            f"defined_text = {{ name = mdr_wn_co_name {names} text = {{ localization_key = mdr_wn_co_0 }} }} "
            "defined_text = { name = mdr_wn_rank_name " + " ".join(f"text = {{ trigger = {{ check_variable = {{ mdr_wn_num = {i} }} }} localization_key = mdr_wn_rank_{i} }}" for i in (4, 3, 2)) + " text = { localization_key = mdr_wn_rank_1 } }")
    for i, es, en in ((4, "una superpotencia", "a superpower"), (3, "una gran potencia", "a great power"), (2, "una potencia grande", "a large power"), (1, "un país de peso menor", "a country of lesser weight")):
        m.loc(f"mdr_wn_rank_{i}", es, en)
    own = "[Root.mdr_wn_rank_name]"
    m.loc("mdr_wn.30.t", "Otro lugar en la mesa", "Another Seat at the Table")
    m.loc("mdr_wn.30.d", f"Hace meses que nos llaman antes de anunciar las cosas. Los demás gobiernos ya nos tratan como a {own}.", f"For months now they have been calling us before announcing things. Other governments already treat us as {own}.")
    m.loc("mdr_wn.30.a", "Ya era hora.", "About time.")
    m.loc("mdr_wn.31.t", "Nadie avisó", "Nobody Told Us")
    m.loc("mdr_wn.31.d", f"Nos enteramos de la reunión por los diarios. Para los demás gobiernos, hoy somos {own}.", f"We found out about the meeting from the papers. To other governments, today we are {own}.")
    m.loc("mdr_wn.31.a", "Que se guarden la silla.", "They can keep the chair.")
    m.loc("MDR_RULE_WORLDNEWS", "Noticias del mundo", "World news")
    m.loc("MDR_RULE_WORLDNEWS_ON", "Activadas", "Enabled")
    m.loc("MDR_RULE_WORLDNEWS_ON_DESC", "Noticias breves sobre deudas, nacionalizaciones y sanciones en países que te importan.", "Short news about debts, nationalisations and sanctions in countries that matter to you.")
    m.loc("MDR_RULE_WORLDNEWS_OFF", "Desactivadas", "Disabled")
    m.loc("MDR_RULE_WORLDNEWS_OFF_DESC", "No llegan estas noticias.", "These news items are not shown.")
    m.loc("mdr_wn_co_0", "una empresa extranjera", "a foreign company")
    for i, c in enumerate(COMPANIES, 1):
        m.loc(f"mdr_wn_co_{i}", c[1], c[1])
    closers = {1: ("Malas noticias", "Bad news"), 2: ("Se veía venir", "It was coming"), 3: ("Menos mal", "Just as well"),
               4: ("Tomamos nota", "Noted"), 5: ("Esto recién empieza", "This is only the beginning"), 6: ("Fuerte", "Heavy-handed"),
               7: ("Vuelven los negocios", "Back to business"), 8: ("Cambian los vientos", "The wind has changed"), 9: ("Interesante", "Interesting"),
               10: ("Habrá que acostumbrarse", "We will have to get used to it"), 11: ("Todo pasa", "Everything passes")}
    for t, (_w, _wide, pic, title, texts) in NEWS.items():
        eid = f"mdr_wn.{10 + t}"
        m.used.add(pic)
        m.loc(eid + ".t", *title)
        for i, (es, en) in enumerate(texts):
            m.loc(f"{eid}.d{i}", f"{es}\\n\\n{STAKES[t][0]}", f"{en}\\n\\n{STAKES[t][1]}")
        m.loc(eid + ".a", *closers[t])
    m.write_loc("mdr_worldnews")
    m.check_sprites(["GFX_production_licenses"])
    hooks = {"common/scripted_effects/mdr_debt.txt": "mdr_wn_debt", "common/scripted_effects/mdr_mnc_gen.txt": "mdr_wn_nationalized",
             "common/scripted_guis/mdr_mnc_gui.txt": "mdr_wn_nationalized", "common/scripted_effects/mdr_mongolia.txt": "mdr_wn_nationalized",
             "common/scripted_effects/mdr_reprisals.txt": "mdr_wn_reprisal_", "common/scripted_effects/mdr_swift.txt": "mdr_wn_swift_lifted",
             "common/scripted_effects/mdr_sanctions.txt": "mdr_wn_te_lifted"}
    missing = [f for f, h in hooks.items() if h not in (ROOT / f).read_text(encoding="utf-8-sig")]
    print("world news:", len(NEWS), "types; hooks missing in:", missing or "none")


if __name__ == "__main__":
    main()

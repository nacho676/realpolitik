#!/usr/bin/env python3
"""Runs every "Probar:" diagnostic decision by itself, each in the country it needs, in one game.
Reads the effects from common/decisions/mdr_diag_*_decisions.txt (so they stay in sync) and writes
common/scripted_effects/mdr_diag_auto_extra.txt (calendar) and events/mdr_diag_auto_events.txt (one hidden
event per test, so ROOT is the target country). Run again after changing a diagnostic decision."""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = ['mdr_diag_events_decisions.txt', 'mdr_diag_crisis_decisions.txt', 'mdr_diag_crisis2_decisions.txt']

def block(text, start):
    """Text inside the braces that open at or after start."""
    i = text.index('{', start)
    depth = 0
    for j in range(i, len(text)):
        depth += {'{': 1, '}': -1}.get(text[j], 0)
        if depth == 0:
            return text[i + 1:j].strip()
    raise ValueError(start)

effects = {}
for name in FILES:
    text = re.sub(r'#[^\n]*', '', (ROOT / 'common/decisions' / name).read_text(encoding='utf-8-sig'))
    for m in re.finditer(r'^\t(mdr_diag_\w+)\s*=\s*\{', text, re.M):
        body = block(text, m.start())
        effects[m[1]] = block(body, body.index('complete_effect'))

# Tests that have no decision of their own.
effects.update({
    'swift': 'SER = { country_event = { id = mdr_dauto.900 } }',
    'veterans': 'set_variable = { mdr_vet_k = 300 } mdr_veterans_monthly = yes',
    'kaliningrad_visas': 'country_event = { id = mdr_kal.1 }',
    'kaliningrad_goods': 'country_event = { id = mdr_kal.10 }',
    'suez_close': 'set_temp_variable = { mdr_strait_id = 2 } mdr_strait_close = yes',
    'suez_open': 'if = { limit = { has_global_flag = mdr_strait_2_closed } set_temp_variable = { mdr_strait_id = 2 } mdr_strait_reopen = yes }',
})

# Ultimatum from the right-click menu (mdr_ult_demand.txt): Paraguay gets a state from Bolivia; Ecuador and Chile both threaten Peru, which refuses both,
# so the queue is tested too. A claim is added first, and everything is undone on day 158.
def ultimatum(target, flag, player=False):
    return (('set_country_flag = mdr_uld_as_player ' if player else '') + f'set_country_flag = mdr_uld_test add_political_power = 200 {target} = {{ set_country_flag = {flag} '
            f'random_owned_state = {{ limit = {{ is_capital = no is_controlled_by = PREV NOT = {{ is_core_of = ROOT }} NOT = {{ has_state_flag = mdr_uld_test_state }} }} '
            f'add_claim_by = ROOT set_state_flag = mdr_uld_test_state ROOT = {{ set_variable = {{ mdr_uld_test_s = PREV.id }} }} }} }} '
            f'set_variable = {{ mdr_uld_to = {target}.id }} set_variable = {{ mdr_uld_i = 0 }} mdr_uld_build = yes '
            f'set_variable = {{ mdr_uld_state = mdr_uld_test_s }} set_variable = {{ mdr_uld_type = 2 }} set_variable = {{ mdr_uld_prob = mdr_uld_p2 }} '
            f'var:mdr_uld_state = {{ save_event_target_as = mdr_uld_ns }} log = "MDR DIAG DETALLE Ultimatum: [ROOT.GetName] exige [mdr_uld_ns.GetName] con [?mdr_uld_prob|0]% de probabilidad ([?mdr_uld_n|0] posibles)" '
            f'add_political_power = -67 mdr_uld_send = yes')
def ultimatum_undo(target, goal):
    return ((f'if = {{ limit = {{ has_wargoal_against = {{ target = {target} type = take_state_focus }} }} remove_wargoal = {{ type = take_state_focus target = {target} }} }} ' if goal else
             f'if = {{ limit = {{ var:mdr_uld_test_s = {{ is_owned_by = ROOT }} }} {target} = {{ transfer_state = var:ROOT.mdr_uld_test_s }} }} ')
            + 'var:mdr_uld_test_s = { remove_claim_by = ROOT clr_state_flag = mdr_uld_test_state } '
            + ''.join(f'clr_country_flag = {f} ' for f in ('mdr_uld_test', 'mdr_uld_cd', f'mdr_uld_cd{target}', 'mdr_uld_wg', 'mdr_uld_pending', 'mdr_uld_as_player', 'mdr_uld_nowg', 'mdr_uld_wins'))
            + f'{target} = {{ clr_country_flag = mdr_uld_force_yes clr_country_flag = mdr_uld_force_no }}')
# The rejected nuclear ultimatum gave the United States a war goal and the AI used it: a real war with North Korea and China for seven months.
effects['mdr_diag_ultimatum_received'] = 'USA = { set_truce = { target = NKO days = 330 } } ' + effects['mdr_diag_ultimatum_received']
effects.update({
    # PAR and ECU play by the rules of a player: the win is counted, and Ecuador is too weak to get a war goal against Peru. Chile stays an AI.
    'uld_yes': ultimatum('BOL', 'mdr_uld_force_yes', True),
    'uld_no': ultimatum('PRU', 'mdr_uld_force_no', True),
    'uld_no_2': ultimatum('PRU', 'mdr_uld_force_no'),
    'uld_yes_undo': ultimatum_undo('BOL', False),
    'uld_no_undo': ultimatum_undo('PRU', True),
    'uld_no_2_undo': ultimatum_undo('PRU', True),
})

# (day, test, country). Order matters inside a chain; days leave time for events to resolve.
P = 'mdr_diag_'
PLAN = [
    (3, 'veterans', 'SOV'), (4, 'kaliningrad_visas', 'LIT'), (5, P+'reprisal', 'VEN'), (6, P+'reprisal_as_hq', 'SPR'),
    (7, P+'secondary', 'JAP'), (9, P+'embargo', 'PER'), (11, P+'smuggling_found', 'PER'), (13, P+'gas', 'GER'),
    (15, P+'ultimatum', 'KUW'), (21, P+'ultimatum_received', 'NKO'), (24, P+'nuke_alarm', 'PER'),
    (26, P+'embargo_off', 'PER'), (27, 'swift', 'SER'), (29, P+'alca', 'USA'), (31, P+'911_leads', 'USA'),
    (37, P+'911_roll', 'USA'), (39, P+'scandal', 'ITA'), (41, P+'leak', 'ITA'), (43, P+'panama', 'ENG'),
    (45, P+'sport_bid', 'CAN'), (47, P+'sport_open', 'CAN'), (49, P+'sport_host', 'FRA'),
    (51, P+'ref_wave', 'TUR'), (53, P+'ref_camp_story', 'TUR'), (55, P+'ref_home', 'TUR'), (57, P+'ref_history', 'GER'),
    (59, P+'pan_sars', 'CHI'), (61, P+'pan_month', 'CHI'), (63, P+'pan_flu', 'MEX'), (65, P+'pan_ebola', 'GUI'),
    (67, P+'pan_covid_here', 'ITA'), (69, P+'post_win', 'FRA'), (73, P+'post_incident', 'FRA'), (75, P+'post_month', 'FRA'),
    (77, P+'kos_talks', 'SER'), (83, P+'kos_resolve', 'SER'), (85, P+'montenegro', 'SER'), (87, P+'confed', 'SER'),
    (89, P+'mer_laws', 'BRA'), (91, P+'mer_vote', 'BRA'), (93, P+'mer_close', 'BRA'), (95, P+'mer_rotate', 'BRA'),
    (96, P+'mer_bank', 'BRA'), (97, P+'mer_suspend', 'URG'), (99, P+'mer_readmit', 'URG'), (101, P+'mer_paraguay', 'BRA'),
    (102, P+'mer_venezuela', 'BRA'), (103, P+'mer_aftosa', 'ARG'), (104, P+'mer_final', 'ARG'), (105, P+'mer_mill', 'URG'),
    (106, P+'mer_chinafta', 'URG'), (107, P+'mer_itaipu', 'PAR'), (108, P+'mer_tractors', 'FRA'), (109, P+'mer_mate', 'ARG'),
    (111, P+'mer_gaucho', 'ARG'), (112, P+'mer_shed', 'PAR'), (113, P+'mer_contagion', 'ARG'), (114, P+'mer_late', 'ARG'),
    (115, 'suez_close', 'EGY'), (116, P+'arg_block', 'ARG'), (117, P+'arg_eng', 'ARG'), (118, P+'arg_letter', 'ARG'),
    (119, P+'arg_dollar', 'ARG'), (120, P+'arg_orcadas', 'ARG'), (121, P+'kr_lunch', 'SOV'), (123, P+'kr_yukos', 'SOV'),
    (125, P+'kr_tea', 'SOV'), (127, P+'kr_march', 'SOV'), (129, P+'kr_low', 'SOV'), (132, P+'kr_coup', 'SOV'),
    (133, 'kaliningrad_goods', 'LIT'), (134, P+'tr_stock', 'UKR'), (136, P+'tr_sugar', 'UKR'), (138, P+'tr_pirates', 'UKR'),
    (139, P+'tr_dinner', 'UKR'), (140, P+'tr_back', 'UKR'), (142, P+'tr_heat', 'UKR'), (144, 'suez_open', 'EGY'),
    (146, P+'ult_two', 'SER'),
    (147, 'uld_yes', 'PAR'), (147, 'uld_no', 'ECU'), (147, 'uld_no_2', 'CHL'),
    (158, 'uld_yes_undo', 'PAR'), (158, 'uld_no_undo', 'ECU'), (158, 'uld_no_2_undo', 'CHL'),
]

# (day, what, trigger): the few outcomes that are certain enough to check.
CHECKS = [
    (5, 'las pensiones suben el gasto', 'SOV = { has_dynamic_modifier = { modifier = mdr_veteran_pensions } }'),
    (10, 'el embargo queda puesto', 'PER = { has_country_flag = mdr_te_active }'),
    (18, 'Irak queda en guerra con Kuwait', 'IRQ = { has_war_with = KUW }'),
    (29, 'SWIFT expulsa al pais', 'SER = { has_country_flag = mdr_swift_cut }'),
    (92, 'la votacion del MERCOSUR se abre', 'check_variable = { global.mdr_mer_vote > 0 }'),
    (116, 'Egipto figura como quien cerro Suez', 'EGY = { check_variable = { global.mdr_strait_2_closer = THIS.id } }'),
    (157, 'el ultimatum aceptado entrega el territorio y deja tregua', 'PAR = { has_truce_with = BOL NOT = { has_country_flag = mdr_uld_pending } var:mdr_uld_test_s = { is_owned_by = PREV } }'),
    (157, 'el ultimatum aceptado a un jugador hace que el siguiente asuste menos', 'PAR = { has_country_flag = mdr_uld_wins check_variable = { mdr_uld_wins_n = 1 } }'),
    (157, 'el rechazo a un jugador debil no da objetivo de guerra', 'ECU = { has_country_flag = mdr_uld_nowg NOT = { has_country_flag = mdr_uld_wg } NOT = { has_wargoal_against = PRU } NOT = { has_country_flag = mdr_uld_pending } }'),
    (157, 'el segundo ultimatum al mismo pais no se mezcla', 'CHL = { has_wargoal_against = { target = PRU type = take_state_focus } has_country_flag = mdr_uld_wg }'),
    (157, 'ninguna guerra por los ultimatums de prueba', 'PRU = { NOT = { has_war_with = ECU } NOT = { has_war_with = CHL } NOT = { has_country_flag = mdr_ult_busy } }'),
    (159, 'la prueba de ultimatums queda limpia', 'NOT = { PAR = { has_country_flag = mdr_uld_test } } NOT = { ECU = { has_wargoal_against = PRU } } NOT = { CHL = { has_wargoal_against = PRU } } PAR = { var:mdr_uld_test_s = { is_owned_by = BOL NOT = { is_claimed_by = PAR } } }'),
]

unused = sorted(set(effects) - {t for _, t, _ in PLAN})
assert not unused, ('not scheduled', unused)
missing = sorted({t for _, t, _ in PLAN} - set(effects))
assert not missing, ('unknown test', missing)

head = '# Generated by herramientas/make_diag_auto.py. Do not edit by hand.\n'
ev = [head, 'add_namespace = mdr_dauto\n']
cal = [head, '# Player scope, every day with the diagnostic rule, after mdr_diag_auto_daily.\nmdr_diag_auto_extra = {\n']

def event(n, body):
    ev.append(f'country_event = {{\n\tid = mdr_dauto.{n}\n\thidden = yes\n\tis_triggered_only = yes\n\timmediate = {{\n\t\t{body}\n\t}}\n}}\n')

for n, (day, test, tag) in enumerate(PLAN, 1):
    short = test.replace(P, '')
    event(n, f'log = "MDR DIAG PRUEBA {short} en [Root.GetName]: empieza [GetDateText]"\n\t\t{effects[test]}')
    cal.append(f'\tif = {{ limit = {{ check_variable = {{ global.mdr_diag_days = {day} }} }}\n'
               f'\t\tif = {{ limit = {{ country_exists = {tag} }} {tag} = {{ country_event = {{ id = mdr_dauto.{n} }} }} }}\n'
               f'\t\telse = {{ log = "MDR DIAG INFO Prueba salteada (no existe {tag}): {short}" }}\n\t}}\n')
# SWIFT needs the power as ROOT and the target as FROM.
event(900, 'USA = { country_event = { id = mdr_dauto.901 } }')
event(901, 'mdr_swift_apply = yes')
for day, what, trig in CHECKS:
    cal.append(f'\tif = {{ limit = {{ check_variable = {{ global.mdr_diag_days = {day} }} }}\n'
               f'\t\tif = {{ limit = {{ {trig} }} log = "MDR DIAG OK Prueba: {what}" }}\n'
               f'\t\telse = {{ log = "MDR DIAG FALLA Prueba: {what} [GetDateText]" }}\n\t}}\n')
cal.append('}\n')
(ROOT / 'events/mdr_diag_auto_events.txt').write_bytes(''.join(ev).encode('utf-8'))
(ROOT / 'common/scripted_effects/mdr_diag_auto_extra.txt').write_bytes(''.join(cal).encode('utf-8'))
print(len(PLAN), 'tests,', len(CHECKS), 'checks')

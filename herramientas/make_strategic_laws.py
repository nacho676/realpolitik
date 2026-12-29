# Generates the "Economy and Security" laws (category mdr_security_economy): war economy, strategic resources, foreign
# investment, agrarian policy, climate policy and arms exports (6 laws, 25 levels).
# Writes common/ideas/mdr_strategic_laws.txt, common/scripted_effects/mdr_strategic_laws.txt, the Spanish and English
# texts, interface/mdr_laws3.gfx and placeholder icons (60x68) that the real art replaces
# (herramientas/leyes_estrategicas_desde_png.py).
# usage: python herramientas/make_strategic_laws.py   (from the mod folder)
import os, struct
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

RES6 = ['oil', 'aluminium', 'rubber', 'tungsten', 'steel', 'chromium']

# law key: (slot, level variable, picture prefix, default level, name es, name en, ideas)
# idea: (id, name es, name en, desc es, desc en, modifiers, available, ai)
LAWS = []


def law(key, slot, var, pic, default, name_es, name_en, ideas):
	LAWS.append(dict(key=key, slot=slot, var=var, pic=pic, default=default, name_es=name_es, name_en=name_en, ideas=ideas))


def idea(id, es, en, des, den, mods, avail='', ai=''):
	return dict(id=id, es=es, en=en, des=des, den=den, mods=mods, avail=avail, ai=ai)


# ---------------------------------------------------------------- 1. War economy
law('war', 'mdr_war_economy_law', 'mdr_war_econ_level', 'war', 1, 'Economía', 'Economy', [
	idea('mdr_war_civil', 'Economía civil', 'Civilian economy',
		'La industria trabaja para el consumidor y la construcción civil avanza rápido. Las fábricas producen todo lo que el mercado pide, pero el país no está listo para una guerra.',
		'Industry works for the consumer and civilian construction moves fast. Factories make whatever the market asks for, but the country is not ready for a war.',
		[('stability_factor', 0.05), ('production_speed_industrial_complex_factor', 0.05), ('consumer_goods_expected_value', 0.03)],
		ai='''modifier = { has_war = no check_variable = { mdr_war_econ_level > 1 } add 6 }'''),
	idea('mdr_war_prep', 'Preparación industrial', 'Industrial preparation',
		'El Estado pide a las empresas que mantengan capacidad de reconversión y reserven parte de su producción para encargos militares.',
		'The state asks firms to keep spare capacity for conversion and to set aside part of their output for military orders.',
		[('production_speed_arms_factory_factor', 0.03), ('production_factory_efficiency_gain_factor', 0.05), ('consumer_goods_expected_value', -0.02), ('mdr_defence_spending_factor', 0.05)],
		ai='''modifier = { has_war = no any_neighbor_country = { has_war = yes } check_variable = { mdr_war_econ_level < 2 } add 8 }'''),
	idea('mdr_war_partial', 'Movilización parcial', 'Partial mobilization',
		'Los planes de movilización se activan: se limitan los bienes de consumo, se fijan cupos de producción militar y el gobierno dirige a las grandes fábricas. La población nota los recortes.',
		'Mobilization plans are activated: consumer goods are limited, military output quotas are set and the government directs the large factories. The population feels the cuts.',
		[('production_speed_arms_factory_factor', 0.06), ('production_factory_efficiency_gain_factor', 0.08), ('production_factory_max_efficiency_factor', 0.03),
		 ('conversion_cost_civ_to_mil_factor', -0.09), ('mdr_ammo_gain_factor', 0.04), ('consumer_goods_expected_value', -0.05), ('stability_factor', -0.05), ('mdr_defence_spending_factor', 0.1)],
		ai='''modifier = { has_war = yes check_variable = { mdr_war_econ_level < 3 } add 5 }'''),
	idea('mdr_war_economy', 'Economía de guerra', 'War economy',
		'La industria entera trabaja para el frente. Los mejores obreros e ingenieros van a las fábricas de armas, y el reclutamiento y el entrenamiento se desorganizan. Solo la adoptan en guerra los gobiernos que no son de orientación occidental, y con más de 50% de apoyo a la guerra.',
		'All of industry works for the front. The best workers and engineers go to the arms factories, and recruitment and training fall into disorder. Only governments that are not Western-oriented adopt it, at war and with over 50% war support.',
		[('production_speed_arms_factory_factor', 0.10), ('production_factory_efficiency_gain_factor', 0.12), ('production_factory_max_efficiency_factor', 0.06),
		 ('conversion_cost_civ_to_mil_factor', -0.18), ('mdr_ammo_gain_factor', 0.08), ('consumer_goods_expected_value', -0.08), ('stability_factor', -0.10),
		 ('training_time_factor', 0.10), ('mdr_defence_spending_factor', 0.2)],
		avail='''custom_trigger_tooltip = { tooltip = mdr_war_econ_req_tt has_war = yes }
			custom_trigger_tooltip = { tooltip = mdr_war_econ_ideo4_tt NOT = { has_government = democratic } }
			custom_trigger_tooltip = { tooltip = mdr_war_econ_ws4_tt has_war_support > 0.5 }''',
		ai='''modifier = { has_war = yes has_stability > 0.45 check_variable = { mdr_war_econ_level = 3 } add 5 }'''),
	idea('mdr_war_total', 'Guerra total', 'Total war',
		'Todo el país queda subordinado al esfuerzo bélico: racionamiento, turnos continuos y fábricas sin descanso. El rendimiento es el máximo posible y el descontento también. Solo la adoptan en guerra los gobiernos que no son de orientación occidental, y con más de 70% de apoyo a la guerra.',
		'The whole country is subordinated to the war effort: rationing, round-the-clock shifts and factories that never rest. Output is as high as it can get, and so is the discontent. Only governments that are not Western-oriented adopt it, at war and with over 70% war support.',
		[('production_speed_arms_factory_factor', 0.15), ('production_factory_efficiency_gain_factor', 0.18), ('production_factory_max_efficiency_factor', 0.10),
		 ('conversion_cost_civ_to_mil_factor', -0.27), ('mdr_ammo_gain_factor', 0.12), ('consumer_goods_expected_value', -0.12), ('stability_factor', -0.15),
		 ('training_time_factor', 0.15), ('mdr_defence_spending_factor', 0.3)],
		avail='''custom_trigger_tooltip = { tooltip = mdr_war_econ_req_tt has_war = yes }
			custom_trigger_tooltip = { tooltip = mdr_war_econ_ideo5_tt NOT = { has_government = democratic } }
			custom_trigger_tooltip = { tooltip = mdr_war_econ_ws5_tt has_war_support > 0.7 }''',
		ai='''modifier = { has_war = yes has_stability > 0.6 check_variable = { mdr_war_econ_level = 4 } add 4 }'''),
])

# ---------------------------------------------------------------- 2. Strategic resources
res_mod = lambda f: [('local_resources_%s_factor' % r, f) for r in RES6]
law('res', 'mdr_resources_law', 'mdr_res_level', 'res', 3, 'Recursos estratégicos', 'Strategic resources', [
	idea('mdr_res_free', 'Concesión privada libre', 'Open private concessions',
		'Las empresas privadas explotan las minas y los pozos con pocas trabas. La producción crece, pero el Estado se queda con una parte pequeña. Las multinacionales extractivas se tratan sin cambios.',
		'Private firms work the mines and wells with few restrictions. Output grows, but the state keeps a small share. Extractive multinationals are treated as usual.',
		res_mod(0.10) + [('resource_export_multiplier_modifier', 0.03)],
		ai='''modifier = { has_government = democratic check_variable = { gdp_per_capita < 15 } add 4 }'''),
	idea('mdr_res_royalties', 'Regalías altas', 'High royalties',
		'El Estado deja la explotación a las empresas, pero se queda con una parte grande de lo que se extrae. Cobra bien; atrae menos inversión. Las multinacionales extractivas entregan el 47% de su ganancia en vez del 37%, y nacionalizarlas cuesta 39 de poder político en vez de 50.',
		'The state leaves extraction to firms but keeps a large share of what is produced. It collects well and attracts less investment. Extractive multinationals hand over 47% of their profit instead of 37%, and nationalizing them costs 39 political power instead of 50.',
		res_mod(0.05) + [('resource_export_multiplier_modifier', 0.12), ('receiving_investment_cost_modifier', 0.05)],
		ai='''modifier = { has_government = neutrality add 2 }'''),
	idea('mdr_res_mixed', 'Empresa mixta', 'Joint venture',
		'El Estado y las empresas explotan juntos cada yacimiento. Hay menos riesgo de expropiación y ganancia para ambos, a cambio de mucha burocracia. Las multinacionales extractivas entregan el 52% de su ganancia en vez del 37%, y nacionalizarlas cuesta 33 de poder político en vez de 50.',
		'The state and firms work each deposit together. There is less risk of expropriation and a profit for both, at the price of heavy bureaucracy. Extractive multinationals hand over 52% of their profit instead of 37%, and nationalizing them costs 33 political power instead of 50.',
		res_mod(0.07) + [('resource_export_multiplier_modifier', 0.08), ('resource_extraction_workforce_requirement_modifier', 0.05), ('bureaucracy_cost_multiplier_modifier', 0.10)],
		ai='''modifier = { has_government = democratic check_variable = { gdp_per_capita > 15 } add 2 }'''),
	idea('mdr_res_state', 'Monopolio estatal', 'State monopoly',
		'Una empresa pública se queda con todo lo que sale de la tierra. El Estado fija precios y destinos, pero el capital privado se retira. No se puede invitar ninguna multinacional extractiva; las que siguen entregan el 52% de su ganancia y nacionalizarlas cuesta 33 de poder político en vez de 50.',
		'A public company takes everything that comes out of the ground. The state sets prices and destinations, but private capital withdraws. No extractive multinational can be invited; those still here hand over 52% of their profit, and nationalizing them costs 33 political power instead of 50.',
		res_mod(-0.07) + [('resource_export_multiplier_modifier', 0.15), ('receiving_investment_cost_modifier', 0.15), ('bureaucracy_cost_multiplier_modifier', 0.20)],
		ai='''modifier = { OR = { has_government = communism has_government = nationalist } add 5 }
				modifier = { has_government = democratic NOT = { check_variable = { resource@oil < 25 } } check_variable = { gdp_per_capita < 10 } add 2 }'''),
])

# ---------------------------------------------------------------- 3. Foreign investment
law('inv', 'mdr_investment_law', 'mdr_inv_level', 'inv', 2, 'Inversión extranjera', 'Foreign investment', [
	idea('mdr_inv_open', 'Inversión abierta', 'Open investment',
		'Cualquier empresa extranjera puede instalarse y comprar. Las multinacionales llegan rápido y traen tecnología, pero el país queda expuesto a sus decisiones.',
		'Any foreign company may set up and buy. Multinationals arrive fast and bring technology, but the country is exposed to their decisions.',
		[('productivity_growth_modifier', 0.05), ('receiving_investment_cost_modifier', -0.10), ('stability_factor', -0.03)],
		ai='''modifier = { has_government = democratic add 3 }
				modifier = { has_government = democratic check_variable = { gdp_per_capita < 10 } add 2 }'''),
	idea('mdr_inv_approval', 'Inversión con aprobación', 'Investment with approval',
		'Una comisión del gobierno revisa cada compra y cada proyecto extranjero. Solo entran los que convienen, y a un ritmo más lento. Invitar una multinacional cuesta 33 de poder político en vez de 25.',
		'A government commission reviews every foreign purchase and project. Only those that suit the country get in, at a slower pace. Inviting a multinational costs 33 political power instead of 25.',
		[('productivity_growth_modifier', 0.03), ('receiving_investment_cost_modifier', -0.03), ('bureaucracy_cost_multiplier_modifier', 0.05)],
		ai=''),
	idea('mdr_inv_partner', 'Socio local obligatorio', 'Local partner required',
		'Todo capital extranjero debe asociarse con una empresa local. Más ganancia queda en el país, pero casi nadie quiere invertir en esas condiciones. Invitar una multinacional cuesta 41 de poder político en vez de 25.',
		'All foreign capital must partner with a local firm. More of the profit stays in the country, but few want to invest on those terms. Inviting a multinational costs 41 political power instead of 25.',
		[('productivity_growth_modifier', 0.01), ('receiving_investment_cost_modifier', 0.05), ('bureaucracy_cost_multiplier_modifier', 0.10)],
		ai='''modifier = { OR = { has_government = communism has_government = nationalist has_government = neutrality } add 3 }'''),
	idea('mdr_inv_banned', 'Inversión extranjera prohibida', 'Foreign investment banned',
		'Las empresas extranjeras no pueden operar. No se puede invitar ninguna, y las que están hoy se van a los seis meses. El país gana en autonomía y pierde en tecnología.',
		'Foreign firms may not operate. None can be invited, and those already here leave after six months. The country gains in autonomy and loses in technology.',
		[('productivity_growth_modifier', -0.02), ('receiving_investment_cost_modifier', 0.30), ('stability_factor', 0.03), ('bureaucracy_cost_multiplier_modifier', 0.15)],
		ai='''modifier = { mdr_is_under_western_sanctions = yes add 4 }
				modifier = { has_totalitarian_government = yes add 2 }'''),
])

# ---------------------------------------------------------------- 4. Agrarian policy
law('agr', 'mdr_agrarian_law', 'mdr_agr_level', 'agr', 2, 'Política agraria', 'Agrarian policy', [
	idea('mdr_agr_market', 'Mercado agrario libre', 'Free agricultural market',
		'El campo se rige por los precios del mercado mundial. Se exporta más y a mejor precio, pero los depósitos son chicos y un mal año se paga caro.',
		'Farming follows world market prices. More is exported at a better price, but stocks are small and a bad year is costly.',
		[('mdr_food_storage_factor', -0.10), ('agriculture_tax_modifier', 0.10)],
		ai='''modifier = { has_variable = mdr_food_self_sufficiency check_variable = { mdr_food_self_sufficiency > 130 } add 5 }'''),
	idea('mdr_agr_subsidy', 'Subsidios agrarios', 'Farm subsidies',
		'El Estado paga parte de las semillas, el combustible y el crédito de los productores. Se cosecha más, a costa del presupuesto.',
		'The state pays part of producers\' seed, fuel and credit. Harvests grow, at the budget\'s expense.',
		[('mdr_food_production_factor', 0.06), ('tax_gain_multiplier_modifier', -0.02), ('mdr_additional_spending_factor', 0.05)],
		ai='''modifier = { has_variable = mdr_food_self_sufficiency check_variable = { mdr_food_self_sufficiency < 100 } check_variable = { mdr_food_self_sufficiency > 70 } add 3 }'''),
	idea('mdr_agr_reserve', 'Reserva estratégica de granos', 'Strategic grain reserve',
		'Grandes silos públicos guardan granos para las malas cosechas y las guerras. Se produce algo menos porque el Estado compra y almacena.',
		'Large public silos store grain for bad harvests and wars. Production is somewhat lower because the state buys and stockpiles.',
		[('mdr_food_storage_factor', 0.25), ('mdr_food_production_factor', -0.03), ('mdr_additional_spending_factor', 0.10)],
		ai='''modifier = { has_variable = mdr_food_self_sufficiency check_variable = { mdr_food_self_sufficiency < 90 } has_war = yes add 4 }
				modifier = { has_variable = mdr_food_self_sufficiency check_variable = { mdr_food_self_sufficiency < 70 } add 4 }'''),
	idea('mdr_agr_selfsuf', 'Autosuficiencia alimentaria', 'Food self-sufficiency',
		'El país deja de depender del mercado para comer. Se obliga a sembrar, se fijan cupos y se protege al campo, a costa de la eficiencia y los impuestos.',
		'The country stops depending on the market to eat. Planting is compelled, quotas are set and farming is protected, at the cost of efficiency and tax revenue.',
		[('mdr_food_production_factor', 0.10), ('tax_gain_multiplier_modifier', -0.05), ('mdr_additional_spending_factor', 0.15)],
		ai='''modifier = { has_variable = mdr_food_self_sufficiency check_variable = { mdr_food_self_sufficiency < 60 } has_totalitarian_government = yes add 5 }
				modifier = { mdr_is_under_western_sanctions = yes add 3 }'''),
])

# ---------------------------------------------------------------- 5. Climate policy
law('cli', 'mdr_climate_law', 'mdr_cli_level', 'cli', 1, 'Política climática', 'Climate policy', [
	idea('mdr_cli_none', 'Sin límites de emisiones', 'No emission limits',
		'Las fábricas emiten lo que quieren. La industria rinde más, y el aire y los ríos pagan la cuenta.',
		'Factories emit whatever they like. Industry performs better, and the air and the rivers pay the bill.',
		[('production_factory_max_efficiency_factor', 0.04), ('mdr_pollution_factor', 0.15)],
		ai='''modifier = { check_variable = { gdp_per_capita < 10 } add 4 }'''),
	idea('mdr_cli_goals', 'Metas voluntarias', 'Voluntary targets',
		'El gobierno fija metas de emisiones que las empresas cumplen si quieren. Algo mejora, sin que nadie pierda.',
		'The government sets emission targets that firms meet if they wish. Things improve a little and nobody loses.',
		[('mdr_pollution_factor', -0.05)],
		ai='''modifier = { has_government = democratic check_variable = { gdp_per_capita > 15 } add 3 }'''),
	idea('mdr_cli_tax', 'Impuesto al carbono', 'Carbon tax',
		'Cada tonelada emitida paga un impuesto. La contaminación baja y el Estado cobra, pero la industria pesada protesta.',
		'Every tonne emitted pays a tax. Pollution falls and the state collects, but heavy industry protests.',
		[('mdr_pollution_factor', -0.15), ('tax_gain_multiplier_modifier', 0.03), ('stability_factor', -0.02), ('infrastructure_cost_multiplier_modifier', 0.10), ('mdr_additional_spending_factor', 0.05)],
		ai='''modifier = { has_government = democratic check_variable = { gdp_per_capita > 25 } add 4 }'''),
	idea('mdr_cli_neutral', 'Neutralidad climática obligatoria', 'Mandatory climate neutrality',
		'La ley obliga a llegar a cero emisiones netas. La contaminación cae mucho y el clima lo agradece, pero la industria y la construcción pagan un costo alto.',
		'The law requires net zero emissions. Pollution drops sharply and the climate benefits, but industry and construction bear a high cost.',
		[('mdr_pollution_factor', -0.30), ('production_factory_max_efficiency_factor', -0.06), ('production_speed_buildings_factor', -0.10), ('infrastructure_cost_multiplier_modifier', 0.20), ('mdr_additional_spending_factor', 0.10)],
		ai='''modifier = { has_government = democratic check_variable = { gdp_per_capita > 35 } date > 2035.1.1 add 5 }'''),
])

# ---------------------------------------------------------------- 6. Arms exports
law('arm', 'mdr_arms_law', 'mdr_arm_level', 'arm', 3, 'Exportación de armas', 'Arms exports', [
	idea('mdr_arm_banned', 'Exportación de armas prohibida', 'Arms exports banned',
		'El país no vende armas a nadie: en el mercado internacional se cancela todo contrato en el que sea el vendedor (puede seguir comprando) y no puede vender barcos ni excedentes. Su política exterior gana credibilidad.',
		'The country sells arms to no one: on the international market every contract where it is the seller is cancelled (it can still buy), and it cannot sell ships or surplus. Its foreign policy gains credibility.',
		[('opinion_gain_monthly_factor', 0.05), ('bureaucracy_cost_multiplier_modifier', 0.15)],
		ai='''modifier = { check_variable = { num_of_military_factories < 5 } add 3 }
				modifier = { has_government = democratic add 1 }'''),
	idea('mdr_arm_allies', 'Exportación solo a aliados', 'Arms exports to allies only',
		'Solo se vende a países de la misma facción, a nuestros súbditos y a nuestro señor. En el mercado internacional se cancela todo contrato con cualquier otro comprador. Las ventas de barcos rinden 5 % más.',
		'Sales are limited to members of the same faction, our subjects and our overlord. On the international market every contract with any other buyer is cancelled. Ship sales earn 5% more.',
		[],
		ai=''),
	idea('mdr_arm_license', 'Exportación con licencia', 'Licensed arms exports',
		'Cada venta pasa por un permiso del gobierno. En el mercado internacional se vende sin restricciones de comprador. Las ventas de barcos rinden 10 % más.',
		'Every sale goes through a government permit. On the international market there is no restriction on buyers. Ship sales earn 10% more.',
		[('opinion_gain_monthly_factor', -0.02), ('bureaucracy_cost_multiplier_modifier', 0.10)],
		ai='''modifier = { has_government = democratic check_variable = { num_of_military_factories > 14 } add 3 }'''),
	idea('mdr_arm_free', 'Exportación libre', 'Free arms exports',
		'Cualquier productor vende a cualquier comprador. Las ventas de barcos rinden 20 % más y, cuando la maneja la IA, el país ofrece más equipo en el mercado internacional. El mundo desconfía y en casa crecen los intereses ligados a la guerra.',
		'Any producer sells to any buyer. Ship sales earn 20% more and, when run by the AI, the country puts more equipment on the international market. The world distrusts it and war-linked interests grow at home.',
		[('opinion_gain_monthly_factor', -0.06), ('stability_factor', -0.02)],
		ai='''modifier = { OR = { has_government = communism has_government = nationalist } check_variable = { num_of_military_factories > 14 } add 4 }
				modifier = { has_war = yes add 2 }'''),
])

# Spending note: each idea's texts list the budget lines its modifiers move, from the same numbers.
SPEND_ES = {'mdr_defence_spending_factor': 'Defensa', 'bureaucracy_cost_multiplier_modifier': 'Burocracia',
	'police_cost_multiplier_modifier': 'Seguridad interna', 'social_cost_multiplier_modifier': 'Bienestar',
	'infrastructure_cost_multiplier_modifier': 'Infraestructura', 'mdr_additional_spending_factor': 'Gastos adicionales'}
SPEND_EN = {'mdr_defence_spending_factor': 'Defence', 'bureaucracy_cost_multiplier_modifier': 'Bureaucracy',
	'police_cost_multiplier_modifier': 'Internal security', 'social_cost_multiplier_modifier': 'Welfare',
	'infrastructure_cost_multiplier_modifier': 'Infrastructure', 'mdr_additional_spending_factor': 'Additional expenses'}
for _L in LAWS:
	for _I in _L['ideas']:
		_es, _en = [], []
		for _k, _v in _I['mods']:
			if _k in SPEND_ES:
				_sg = '+' if _v > 0 else ''
				_p = format(round(_v * 100, 1), 'g')
				_es.append('%s %s%%' % (SPEND_ES[_k], (_sg + _p).replace('.', ',')))
				_en.append('%s %s%%' % (SPEND_EN[_k], _sg + _p))
		if _es:
			_I['des'] += ' Gasto: ' + ', '.join(_es).replace('%', ' %').replace('  %', ' %') + '.'
			_I['den'] += ' Spending: ' + ', '.join(_en) + '.'

# Start levels around 2000, by tag; anything not listed gets the default level of the law. Rows apply in order, the last match wins.
def T(txt):
	t = txt.split()
	return t[0] if False else 'OR = { ' + ' '.join('original_tag = ' + x for x in t) + ' }'

START = {
	# 2: permanent readiness; 3: general mobilization (Eritrea and Ethiopia in their 1998-2000 war, Angola, North Korea)
	'war': [(2, 'has_war = yes'), (2, T('ISR PAK KOR TAI SYR IRQ SOV')), (3, T('NKO ERI ETH AGL'))],
	# 1: private concessions; 2: high royalties; 4: state monopoly (national oil companies, Pemex, Aramco, communist states)
	'res': [
		(1, T('USA CAN AST ENG NZL IRE CHL PRU BOL ARG PHI SAF GER FRA ITA SPR POR BEL HOL DEN SWE FIN AUS GRE SWI')),
		(2, T('SOV KAZ AZE ZIM DRC MOR')),
		(4, T('CHI VIE CUB LAO NKO SAU IRQ PER KUW UAE QAT OMA BHR LBA ALG SYR YEM MEX BLR TRK UZB')),
	],
	# 1: open; 3: local partner or foreign ownership caps (China's joint ventures, Gulf sponsors, Algeria 51/49); 4: closed
	'inv': [
		(1, T('USA CAN ENG AST NZL IRE SIN HOL BEL LUX SWI DEN SWE FIN GER CZE HUN POL EST CHL PRU KOR')),
		(3, T('CHI VIE CUB LAO SAU KUW UAE QAT OMA BHR PER MAY BRM LBA ETH')),
		(4, T('NKO TRK IRQ')),
	],
	# 1: free market (big exporters, post-Soviet Russia); 3: grain stocks and price supports (India, Japan, Egypt, Philippines); 4: self-sufficiency (China, Saudi wheat)
	'agr': [
		(1, T('AST NZL ARG BRA URG CHL CAN UKR KAZ SIA PAR SOV')),
		(3, T('RAJ IND JAP KOR SWI NRY EGY PAK PHI PER TAI VIE LAO BRM')),
		(4, T('CHI NKO CUB SAU IRQ LBA')),
	],
	# 2: voluntary targets (EU Climate Change Programme, Japan, Switzerland); 3: carbon tax (Nordic countries since the early 1990s)
	'cli': [
		(2, T('GER FRA ENG ITA SPR POR BEL LUX AUS IRE HOL JAP SWI GRE')),
		(3, T('SWE NRY FIN DEN')),
	],
	# 1: banned (Japan's three principles); 2: allies only (Norway, Denmark, New Zealand); 4: free (post-Soviet and Balkan exporters, China, Iran, North Korea)
	'arm': [
		(1, T('JAP')),
		(2, T('NRY DEN NZL')),
		(4, T('SOV CHI NKO BLR UKR BUL SER PER')),
	],
}

# 17 August 2020 start: applied after the rows above, only with mdr_start_2020. Same dates as AI_EXTRA below.
START_2020 = {
	'war': [(1, T('ERI ETH AGL IRQ')), (2, 'has_war = yes'), (2, T('UKR ARM AZE NKR PER'))],
	'res': [(3, T('SOV ARG MEX IRQ')), (4, T('BOL VEN'))],
	'inv': [(2, T('CHI VIE SAU UAE QAT IRQ BRM')), (3, T('SOV ALG VEN'))],
	'agr': [(2, T('LBA')), (3, T('SAU IRQ')), (4, T('SOV'))],
	'cli': [(2, T('CHI RAJ BRA IND TUR AST KAZ')),
		(3, T('GER FRA ENG ITA SPR POR BEL LUX AUS IRE HOL GRE POL CZE SLO HUN SLV EST LAT LIT ROM BUL CRO CYP MLT JAP CAN SWI NZL KOR ICE LIC CHL SAF COL ARG SIN MEX UKR'))],
	'arm': [(2, T('JAP'))],
}

# Historical changes the AI follows (added to ai_will_do of the idea): real dates of laws and nationalizations.
AI_EXTRA = {
	# Japan lifted its arms export ban in April 2014 (allies and partners with strict conditions).
	'mdr_arm_banned': ['modifier = { original_tag = JAP date < 2014.4.1 add 8 }', 'modifier = { has_war = yes factor = 0.2 }'],
	'mdr_arm_allies': ['modifier = { original_tag = JAP date > 2014.4.1 add 6 }'],
	# Russia: Yukos and the return of the state to oil and gas (2004); Venezuela 2007, Bolivia 2005-2006, Argentina's YPF 2012, Mexico's energy reform 2013.
	'mdr_res_mixed': ['modifier = { original_tag = SOV date > 2004.12.1 add 6 }', 'modifier = { original_tag = MEX date > 2013.12.20 add 8 }',
		'modifier = { original_tag = ARG date > 2012.4.16 add 8 }'],
	'mdr_res_royalties': ['modifier = { original_tag = BOL date > 2005.5.1 add 6 }'],
	'mdr_res_state': ['modifier = { original_tag = VEN date > 2007.5.1 add 8 }', 'modifier = { original_tag = BOL date > 2006.5.1 add 8 }'],
	# China's Foreign Investment Law (2020 ends joint-venture requirements in most sectors), Russia's strategic sectors law (2008), Algeria's 51/49 rule (2009).
	'mdr_inv_approval': ['modifier = { original_tag = CHI date > 2020.1.1 add 6 }'],
	'mdr_inv_partner': ['modifier = { original_tag = SOV date > 2008.5.1 add 6 }', 'modifier = { original_tag = ALG date > 2009.1.1 add 6 }'],
	# Saudi wheat self-sufficiency was phased out from 2008; Russia's import substitution after the 2014 counter-sanctions.
	'mdr_agr_reserve': ['modifier = { original_tag = SAU date > 2008.1.1 add 6 }'],
	'mdr_agr_selfsuf': ['modifier = { original_tag = SOV date > 2014.8.1 add 6 }'],
	# EU emissions trading (2005) and Climate Law (2021); Japan's warming tax (2012); China's pilots (2013) and national trading (2021); Canada's carbon price (2019).
	'mdr_cli_goals': ['modifier = { original_tag = CHI date > 2013.1.1 add 5 }'],
	'mdr_cli_tax': ['modifier = { OR = { original_tag = GER original_tag = FRA original_tag = ENG original_tag = ITA original_tag = SPR original_tag = POR original_tag = BEL original_tag = LUX original_tag = AUS original_tag = IRE original_tag = HOL original_tag = GRE } date > 2005.1.1 add 6 }',
		'modifier = { original_tag = JAP date > 2012.10.1 add 6 }', 'modifier = { original_tag = CHI date > 2021.7.1 add 5 }',
		'modifier = { original_tag = CAN date > 2019.1.1 add 6 }'],
	'mdr_cli_neutral': ['modifier = { OR = { original_tag = GER original_tag = FRA original_tag = ENG original_tag = ITA original_tag = SPR original_tag = POR original_tag = BEL original_tag = LUX original_tag = AUS original_tag = IRE original_tag = HOL original_tag = DEN original_tag = SWE original_tag = FIN } date > 2021.7.1 add 7 }'],
	# A country that falls below 35% stability steps back from total war.
	'mdr_war_partial': ['modifier = { has_war = yes has_stability < 0.35 check_variable = { mdr_war_econ_level > 3 } add 6 }'],
}
for L in LAWS:
	for I in L['ideas']:
		for line in AI_EXTRA.get(I['id'], []):
			I['ai'] = (I['ai'] + '\n' if I['ai'] else '') + line

LEVEL_VAR = {l['key']: l['var'] for l in LAWS}


def w(path, text, bom=False):
	os.makedirs(os.path.dirname(path), exist_ok=True)
	with open(path, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n') as f:
		f.write(text)


def fmt(v):
	s = ('%.4f' % v).rstrip('0').rstrip('.')
	return s


# ---------------------------------------------------------------- ideas
out = ['# Generated by herramientas/make_strategic_laws.py. Category "Economy and Security" (common/idea_tags/00_idea.txt).',
	'# The requirements only gate the change; keeping the law does not depend on them. Start levels: mdr_strategic_laws_start.',
	'ideas = {']
for L in LAWS:
	out.append('\t%s = {' % L['slot'])
	out.append('\t\tlaw = yes')
	out.append('\t\tuse_list_view = yes')
	for lv, I in enumerate(L['ideas'], 1):
		out.append('')
		out.append('\t\t%s = {' % I['id'])
		out.append('\t\t\tcancel_if_invalid = no')
		out.append('\t\t\tallowed_civil_war = { always = yes }')
		out.append('\t\t\tpicture = mdr_law_%s_%d' % (L['pic'], lv))
		if I['avail']:
			out.append('\t\t\tavailable = {')
			out.append('\t\t\t\t' + I['avail'])
			out.append('\t\t\t}')
		out.append('\t\t\ton_add = { set_variable = { %s = %d } }' % (L['var'], lv))
		if lv == L['default']:
			out.append('\t\t\tdefault = yes')
		out.append('\t\t\tcost = 150')
		out.append('\t\t\tremoval_cost = -1')
		out.append('\t\t\tlevel = %d' % lv)
		if I['mods']:
			out.append('\t\t\tmodifier = {')
			for k, v in I['mods']:
				out.append('\t\t\t\t%s = %s' % (k, fmt(v)))
			out.append('\t\t\t}')
		out.append('\t\t\tai_will_do = {')
		out.append('\t\t\t\tbase = 1')
		out.append('\t\t\t\tmodifier = { has_idea = %s add = 2 }' % I['id'])
		if I['ai']:
			for line in I['ai'].split('\n'):
				line = line.strip()
				if line:
					# "add 5" -> "add = 5"
					import re
					line = re.sub(r'\badd (\d+)', r'add = \1', line)
					out.append('\t\t\t\t' + line)
		out.append('\t\t\t}')
		out.append('\t\t}')
	out.append('\t}')
out.append('}')
w('common/ideas/mdr_strategic_laws.txt', '\n'.join(out) + '\n')

# ---------------------------------------------------------------- effects
eff = ['# Generated by herramientas/make_strategic_laws.py. "Economy and Security" laws (common/ideas/mdr_strategic_laws.txt).',
	'# Input for each mdr_<law>_set: temp variable mdr_strat_target (the level).', '']
for L in LAWS:
	ids = [i['id'] for i in L['ideas']]
	eff.append('mdr_%s_set = {' % L['key'])
	eff.append('\tremove_ideas = { %s }' % ' '.join(ids))
	for n, i in enumerate(ids, 1):
		kw = 'if' if n == 1 else ('else' if n == len(ids) else 'else_if')
		if kw == 'else':
			eff.append('\telse = { add_ideas = %s }' % i)
		else:
			eff.append('\t%s = { limit = { check_variable = { mdr_strat_target = %d } } add_ideas = %s }' % (kw, n, i))
	eff.append('}')
	eff.append('')
eff.append('# Country init: the level of each law around 2000, by tag; the rest keep the default of the law.')
eff.append('mdr_strategic_laws_start = {')
for L in LAWS:
	eff.append('\tset_temp_variable = { mdr_strat_target = %d }' % L['default'])
	rows = START.get(L['key'], [])
	for n, (lv, cond) in enumerate(rows):
		eff.append('\tif = { limit = { %s } set_temp_variable = { mdr_strat_target = %d } }' % (cond, lv))
	if START_2020.get(L['key']):
		eff.append('\tif = {')
		eff.append('\t\tlimit = { mdr_start_2020 = yes }')
		for lv, cond in START_2020[L['key']]:
			eff.append('\t\tif = { limit = { %s } set_temp_variable = { mdr_strat_target = %d } }' % (cond, lv))
		eff.append('\t}')
	eff.append('\tmdr_%s_set = yes' % L['key'])
eff.append('}')
eff.append('')
eff.append('# Weekly fallback for countries that came up without the start (new tags).')
eff.append('mdr_strategic_laws_weekly = {')
eff.append('\tmdr_arms_market_sweep = yes')
eff.append('\tif = { limit = { NOT = { has_variable = mdr_war_econ_level } } mdr_strategic_laws_start = yes }')
eff.append('}')
eff.append('')
eff.append('# Seller scope. Arms export law: the price of a naval sale is higher the freer the exports are.')
eff.append('mdr_arms_export_price = {')
eff.append('\tset_temp_variable = { mdr_arms_mult = 1 }')
eff.append('\tif = { limit = { has_idea = mdr_arm_allies } set_temp_variable = { mdr_arms_mult = 1.05 } }')
eff.append('\telse_if = { limit = { has_idea = mdr_arm_license } set_temp_variable = { mdr_arms_mult = 1.1 } }')
eff.append('\telse_if = { limit = { has_idea = mdr_arm_free } set_temp_variable = { mdr_arms_mult = 1.2 } }')
eff.append('\tmultiply_variable = { mdr_sale_unit = mdr_arms_mult }')
eff.append('\tmultiply_variable = { mdr_sale_total = mdr_arms_mult }')
eff.append('}')
w('common/scripted_effects/mdr_strategic_laws.txt', '\n'.join(eff) + '\n')

# ---------------------------------------------------------------- international market
# The engine has no one-way "cannot sell" rule (can_access_market would also stop purchases), so the law cancels the
# purchase contract: one hour after it starts and, for contracts already running when the law changes, once a week.
MARKET_HEAD = '# Generated by herramientas/make_strategic_laws.py. Arms export law on the international market.\n'
w('common/scripted_triggers/mdr_arms_market.txt', MARKET_HEAD + '''
# Seller scope, ROOT is the buyer: the seller's law does not let it sell to ROOT. Same rule as mdr_arms_export_ok.
mdr_arms_law_blocks_root = {
	OR = {
		has_idea = mdr_arm_banned
		AND = {
			has_idea = mdr_arm_allies
			NOT = {
				OR = {
					is_in_faction_with = ROOT
					is_subject_of = ROOT
					ROOT = { is_subject_of = PREV }
				}
			}
		}
	}
}
''')
w('common/scripted_effects/mdr_arms_market.txt', MARKET_HEAD + '''
# Buyer scope, and it must be ROOT: cancels its contracts with sellers whose law forbids the sale.
mdr_arms_market_sweep = {
	if = {
		limit = { any_purchase_contract = { buyer = ROOT } }
		every_purchase_contract = {
			limit = { buyer = ROOT }
			set_temp_variable = { mdr_arms_hit = 0 }
			random_country = {
				limit = {
					PREV = { seller = PREV }
					mdr_arms_law_blocks_root = yes
				}
				set_temp_variable = { mdr_arms_hit = 1 }
				ROOT = { set_variable = { mdr_arms_seller = PREV.id } }
				if = {
					limit = { is_ai = no }
					country_event = mdr_arms.3
				}
			}
			if = {
				limit = { check_variable = { mdr_arms_hit = 1 } }
				cancel_purchase_contract = yes
				if = {
					limit = { ROOT = { is_ai = no } }
					ROOT = { country_event = mdr_arms.2 }
				}
			}
		}
	}
}
''')
w('common/on_actions/mdr_arms_market_on_actions.txt', MARKET_HEAD + '''# The scope is the contract. The check waits an hour so Millennium Dawn's own contract counters settle first.
on_actions = {
	on_contract_started = {
		effect = {
			random_country = {
				limit = { PREV = { buyer = PREV } }
				country_event = { id = mdr_arms.1 hours = 1 }
			}
		}
	}
}
''')
ev = ['', 'add_namespace = mdr_arms', '', 'country_event = {', '\tid = mdr_arms.1', '\tis_triggered_only = yes', '\thidden = yes',
	'\timmediate = { mdr_arms_market_sweep = yes }', '}']
for n in (2, 3):
	ev += ['', 'country_event = {', '\tid = mdr_arms.%d' % n, '\tis_triggered_only = yes', '\ttitle = mdr_arms.%d.t' % n, '\tdesc = mdr_arms.%d.d' % n,
		'\tpicture = GFX_report_event_Gun_Smuggling_2', '\toption = { name = mdr_arms.%d.a }' % n, '}']
w('events/mdr_arms_market_events.txt', MARKET_HEAD + '\n'.join(ev) + '\n')
# The AI: a country with the exports banned lists nothing for sale; with free exports it lists more.
TYPES = '''air_transport anti_air anti_tank armor artillery cas convoy cv_cas cv_fighter cv_interceptor fighter heavy_fighter infantry interceptor mechanized motorized naval_bomber scout_plane strategic_bomber suicide tactical_bomber train'''.split()
ai = [MARKET_HEAD]
for name, idea_id, value in (('mdr_arms_market_banned', 'mdr_arm_banned', -100000), ('mdr_arms_market_free', 'mdr_arm_free', 37)):
	ai += ['%s = {' % name, '\tallowed = { always = yes }', '\tenable = { has_idea = %s }' % idea_id, '\tabort_when_not_enabled = yes']
	ai += ['\tai_strategy = { type = equipment_market_for_sale_factor id = %s value = %d }' % (t, value) for t in TYPES]
	ai += ['}', '']
w('common/ai_strategy/mdr_arms_market.txt', '\n'.join(ai))

# ---------------------------------------------------------------- texts
def yml(lang, rows):
	return 'l_%s:\n' % lang + ''.join(' %s: "%s"\n' % (k, v.replace('"', '\\"')) for k, v in rows)

es = [('mdr_security_economy', 'Economía y Seguridad'),
	('mdr_war_econ_req_tt', 'El país está en guerra'),
	('mdr_war_econ_ideo4_tt', 'El gobierno no es de orientación occidental'),
	('mdr_war_econ_ws4_tt', 'El apoyo a la guerra supera el 50%'),
	('mdr_war_econ_ideo5_tt', 'El gobierno no es de orientación occidental'),
	('mdr_war_econ_ws5_tt', 'El apoyo a la guerra supera el 70%'),
	('mdr_arms_export_tt', 'Nuestra ley de exportación de armas permite vender a este país'),
	('mdr_inv_banned_tt', 'La ley de inversión extranjera no es §YInversión extranjera prohibida§!'),
	('mdr_arms.2.t', 'Contrato de armas cancelado'),
	('mdr_arms.2.d', 'La ley de exportación de armas de [?mdr_arms_seller.GetName] no permite vendernos. El contrato del mercado internacional quedó cancelado y las fábricas civiles que lo pagaban están libres.'),
	('mdr_arms.2.a', 'Buscaremos otro proveedor'),
	('mdr_arms.3.t', 'Venta frenada por nuestra ley'),
	('mdr_arms.3.d', '[From.GetName] encargó equipo nuestro en el mercado internacional, pero nuestra ley de exportación de armas no permite venderle. El contrato quedó cancelado.'),
	('mdr_arms.3.a', 'La ley es la ley'),
	('mdr_food_production_factor', '£wheat_texticon Producción de granos'),
	('mdr_food_production_factor_desc', 'Granos que cosecha el país cada año.')]
en = [('mdr_security_economy', 'Economy and Security'),
	('mdr_war_econ_req_tt', 'The country is at war'),
	('mdr_war_econ_ideo4_tt', 'The government is not Western-oriented'),
	('mdr_war_econ_ws4_tt', 'War support is above 50%'),
	('mdr_war_econ_ideo5_tt', 'The government is not Western-oriented'),
	('mdr_war_econ_ws5_tt', 'War support is above 70%'),
	('mdr_arms_export_tt', 'Our arms export law allows selling to this country'),
	('mdr_inv_banned_tt', 'The foreign investment law is not §YForeign investment banned§!'),
	('mdr_arms.2.t', 'Arms contract cancelled'),
	('mdr_arms.2.d', 'The arms export law of [?mdr_arms_seller.GetName] does not allow selling to us. The international market contract was cancelled and the civilian factories paying for it are free.'),
	('mdr_arms.2.a', 'We will find another supplier'),
	('mdr_arms.3.t', 'Sale stopped by our law'),
	('mdr_arms.3.d', '[From.GetName] ordered equipment of ours on the international market, but our arms export law does not allow selling to them. The contract was cancelled.'),
	('mdr_arms.3.a', 'The law is the law'),
	('mdr_food_production_factor', '£wheat_texticon Grain Production'),
	('mdr_food_production_factor_desc', 'Grain the country harvests every year.')]
for L in LAWS:
	es.append((L['slot'], L['name_es'])); en.append((L['slot'], L['name_en']))
	for I in L['ideas']:
		es += [(I['id'], I['es']), (I['id'] + '_desc', I['des'])]
		en += [(I['id'], I['en']), (I['id'] + '_desc', I['den'])]
w('localisation/spanish/mdr_strategic_laws_l_spanish.yml', yml('spanish', es), bom=True)
w('localisation/english/mdr_strategic_laws_l_english.yml', yml('english', en), bom=True)

# ---------------------------------------------------------------- placeholder icons
def dds(img, path):
	w_, h_ = img.size
	px = b''.join(bytes((b, g, r, a)) for r, g, b, a in img.convert('RGBA').tobytes() and [tuple(img.getpixel((x, y))) for y in range(h_) for x in range(w_)])
	hd = b'DDS ' + struct.pack('<7I', 124, 0x100F, h_, w_, w_ * 4, 0, 0) + b'\0' * 44
	hd += struct.pack('<2I4s5I', 32, 0x41, b'\0\0\0\0', 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000) + struct.pack('<5I', 0x1000, 0, 0, 0, 0)
	os.makedirs(os.path.dirname(path), exist_ok=True)
	open(path, 'wb').write(hd + px)

COLORS = {'war': (170, 60, 50), 'res': (150, 110, 50), 'inv': (60, 110, 160), 'agr': (90, 140, 60), 'cli': (60, 140, 130), 'arm': (110, 80, 140)}
try:
	font = ImageFont.load_default(size=30)
	small = ImageFont.load_default(size=11)
except TypeError:
	font = small = ImageFont.load_default()
gfx = ['spriteTypes = {']
for L in LAWS:
	for lv in range(1, len(L['ideas']) + 1):
		name = '%s_%d' % (L['pic'], lv)
		path = 'gfx/interface/ideas/mdr/mdr_law_%s.dds' % name
		if not os.path.exists(path) or os.environ.get('MDR_FORCE_PLACEHOLDERS'):
			c = COLORS[L['key']]
			im = Image.new('RGBA', (60, 68), (0, 0, 0, 0))
			d = ImageDraw.Draw(im)
			d.rounded_rectangle((2, 2, 57, 65), radius=8, fill=c + (255,), outline=(235, 220, 170, 255), width=2)
			d.text((30, 30), str(lv), fill=(255, 255, 255, 255), font=font, anchor='mm')
			d.text((30, 54), L['pic'].upper(), fill=(255, 255, 255, 230), font=small, anchor='mm')
			dds(im, path)
		gfx.append('\tspriteType = { name = "GFX_idea_mdr_law_%s" textureFile = "%s" }' % (name, path))
gfx.append('}')
w('interface/mdr_laws3.gfx', '\n'.join(gfx) + '\n')
print('ok: %d ideas' % sum(len(L['ideas']) for L in LAWS))

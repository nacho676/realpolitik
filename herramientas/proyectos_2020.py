# Proyectos especiales completados entre 2000 y agosto de 2020 que la historia de Millennium Dawn no marca. La leen dos generadores:
#   make_scenario_2020.py  los escribe en el bloque 2020.8.17 de history/countries (un script no puede completarlos sin mostrar el aviso)
#   make_2020_tech.py      da las tecnologias que dependen de ellos y los efectos que MD aplica al terminar el proyecto
# Al cambiar esta tabla, correr los dos, en ese orden.
PROJECTS_2020 = {
	'USA': ['sp_active_protection_systems', 'sp_stealth_destroyer', 'sp_secure_military_network', 'sp_biofuel_e10_blend', 'sp_agriculture_drone', 'sp_robotic_surgery'],
	'CHI': ['sp_stealth_technology', 'sp_hypersonic_missile', 'sp_active_protection_systems', 'sp_ground_fireandforget',
		'sp_secure_military_network', 'sp_agriculture_drone'],
	'SOV': ['sp_hypersonic_missile', 'sp_active_protection_systems', 'sp_secure_military_network'],
	'ISR': ['sp_active_protection_systems', 'sp_secure_military_network', 'sp_agriculture_drone'],
	'ENG': ['sp_ground_fireandforget', 'sp_secure_military_network'], 'FRA': ['sp_ground_fireandforget', 'sp_secure_military_network'], 'GER': ['sp_ground_fireandforget'], 'JAP': ['sp_ground_fireandforget', 'sp_agriculture_drone'],
	'KOR': ['sp_ground_fireandforget', 'sp_agriculture_drone'], 'RAJ': ['sp_ground_fireandforget'], 'TUR': ['sp_ground_fireandforget', 'sp_composite_production'],
	'PAK': ['sp_aircraft_project'], 'HOU': ['sp_missile_project'], 'HEZ': ['sp_missile_project'], 'UAE': ['sp_nuclear_energy', 'sp_space_program'],
	'ARG': ['sp_nuclear_energy', 'sp_space_program'], 'BUL': ['sp_nuclear_energy'], 'HUN': ['sp_nuclear_energy'], 'SLO': ['sp_nuclear_energy'],
	'SLV': ['sp_nuclear_energy'], 'ROM': ['sp_nuclear_energy'], 'MEX': ['sp_nuclear_energy', 'sp_space_program'], 'SAF': ['sp_nuclear_energy'],
	'BRA': ['sp_biofuel_e10_blend'],
	'PER': ['sp_mdr_uranium_labs'], 'BRM': ['sp_mdr_rare_earth_labs'], 'NKO': ['sp_mdr_uranium_labs'], 'HOL': ['sp_agriculture_drone'],
	'AST': ['sp_space_program'], 'NZL': ['sp_space_program', 'sp_agriculture_drone'], 'LUX': ['sp_space_program'], 'KAZ': ['sp_space_program'], 'SAU': ['sp_space_program'],
	'NIG': ['sp_space_program'], 'PHI': ['sp_space_program'], 'IND': ['sp_space_program'], 'VEN': ['sp_space_program'], 'BOL': ['sp_space_program'],
	'MAY': ['sp_space_program'], 'SIN': ['sp_space_program'], 'POR': ['sp_space_program'], 'PAR': ['sp_space_program'],
}

# Lo que MD da al terminar el proyecto y no es una tecnologia (la historia de MD tampoco se apoya en eso: lo escribe aparte).
PROJECT_EFFECTS = {
	'sp_secure_military_network': 'sp_secure_military_network_idea',
	'sp_biofuel_e10_blend': 'sp_biofuel_e10_blend_idea',
	'sp_agriculture_drone': 'sp_agriculture_drone_idea',
	'sp_robotic_surgery': 'sp_robotic_surgery_idea',
}
# Los que solo habilitan piezas o unidades (superportaviones, drones navales de reconocimiento, antitorpedos, drones terrestres) quedan afuera:
# si la historia no aplicara ese efecto, el pais figuraria con el proyecto hecho y sin la pieza, y no podria repetirlo.

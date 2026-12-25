# Accesos militares y garantias del 17 de agosto de 2020. No corre sola: make_scenario_2020.py los pone en la historia (asi el juego no
# muestra el aviso "Base militar en el extranjero" al empezar) y make_2020_after.py los repasa y los controla.
ACCESS = {  # quien entra: quien lo deja entrar
	"USA": "IRQ AFG ROJ NGR PHI COL ELS SOM KEN", "SOV": "HOR CAR SOO", "TUR": "QAT SOM LBA KUR", "CHI": "DJI TAJ", "ENG": "KEN BHR BLZ", "FRA": "UAE JOR MAU IRQ",
	"ITA": "DJI NGR", "JAP": "DJI", "RAJ": "OMA SIN", "UAE": "ERI SML YEM HOR", "SAU": "YEM BHR", "EGY": "HOR", "KEN": "SOM", "ETH": "SOM", "UGA": "SOM", "BUR": "SOM", "DJI": "SOM", "RWA": "CAR",
}
ACCESS_OFF = [("SOV", "GEO"), ("SOV", "VIE"), ("ISR", "HAM")]   # quien entraba, donde: bases rusas cerradas en 2007 y 2002; Gaza
GUARANTEE = {"USA": "MIC MAR PAU KOS", "SAU": "BHR"}
HISTORY = {}
for guest, hosts in ACCESS.items():
	for host in hosts.split(): HISTORY.setdefault(host, []).append(f'give_military_access = {guest}')
for guest, host in ACCESS_OFF: HISTORY.setdefault(max(guest, host), []).append(f'{guest} = {{ diplomatic_relation = {{ country = {host} relation = military_access active = no }} }}')
for a, bs in GUARANTEE.items():
	for b in bs.split(): HISTORY.setdefault(a, []).append(f'give_guarantee = {b}')

# -*- coding: utf-8 -*-
"""Real default design names for countries MD leaves with generic names ("1975 MBT").
Writes localisation/{english,spanish}/mdr_design_names_<batch>_l_<lang>.yml (UTF-8 BOM).
Keys follow MD: <TAG>_<archetype>_<N>. Tags are checked against MD common/country_tags.
Stats, costs and research are untouched. Run after the role-chassis generators (no ordering needed: localisation only).
Batches: tanks (this file); add PLANES/HELIS/SHIPS/INF tables below.
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(ROOT, '..', 'Millennium-Dawn-2.0.3')

# MBT generations 0..6 = 1965, 1975, 1995, 2015, 2035, 2055, 2075 (MD). Real tanks to 2015, plausible successors after.
MBT = {
 'BRA': ['M41C','Leopard 1A5BR','Leopard 2A6 BR','Guarani MBT-2015','Guarani MBT-35','Guarani MBT-55','Guarani MBT-75'],
 'ARG': ['TAM','TAM 2C','TAM 2CA2','TAM 2IP','TAM-35','TAM-55','TAM-75'],
 'MEX': ['M3 Stuart Sedena','AMX-13 DN','ERC-90 Sagaie MX','Leopard 2A4 MX','Tlaloc MBT-35','Tlaloc MBT-55','Tlaloc MBT-75'],
 'EGY': ['T-54E','M60A3 Patton','M1A1 Abrams EG','M1A2S EG','Ramses MBT-35','Ramses MBT-55','Ramses MBT-75'],
 'SAU': ['AMX-30S','M60A3 SA','M1A2S Abrams','M1A2S SEPv3 SA','Faisal MBT-35','Faisal MBT-55','Faisal MBT-75'],
 'UAE': ['AMX-30 UAE','Leclerc Tropicalise','Leclerc UAE','Leclerc XLR UAE','Falcon MBT-35','Falcon MBT-55','Falcon MBT-75'],
 'JOR': ['Centurion Khalid','Challenger 1 Al Hussein','Challenger 1 Falcon','Al Hussein II','Hashemite MBT-35','Hashemite MBT-55','Hashemite MBT-75'],
 'ALG': ['T-55 DZ','T-72M1 DZ','T-90SA DZ','T-90MS DZ','Atlas MBT-35','Atlas MBT-55','Atlas MBT-75'],
 'MOR': ['M48A5 Patton','M60A3 MA','M1A1SA Abrams','M1A2 SEPv3 MA','Atlas MBT-35','Atlas MBT-55','Atlas MBT-75'],
 'SAF': ['Olifant Mk1A','Olifant Mk1B','Olifant Mk2','Olifant Mk3','Impala MBT-35','Impala MBT-55','Impala MBT-75'],
 'VIE': ['T-54B','T-55M3','T-62M','T-90S VN','Lac Long MBT-35','Lac Long MBT-55','Lac Long MBT-75'],
 'SIN': ['AMX-13 SM1','Leopard 2A4 SG','Leopard 2SG','Leopard 2A7 SG','Merlion MBT-35','Merlion MBT-55','Merlion MBT-75'],
 'SWI': ['Pz 61','Pz 68','Leopard 2 (Pz 87 WE)','Pz 87 WE Werter','Alpen MBT-35','Alpen MBT-55','Alpen MBT-75'],
 'AUS': ['M60A1 AUT','Kurassier','Leopard 2A4 AUT','Leopard 2A7 AUT','Donau MBT-35','Donau MBT-55','Donau MBT-75'],
 'POR': ['M48A5 Patton','M60A3 Patton PT','Leopard 2A6 PT','Leopard 2A7 PT','Lusitano MBT-35','Lusitano MBT-55','Lusitano MBT-75'],
 'ROM': ['T-55 RO','TR-85','TR-85M1 Bizonul','Abrams M1A2 RO','Carpati MBT-35','Carpati MBT-55','Carpati MBT-75'],
 'HUN': ['T-55AM','T-72M1 HU','T-72M2','Leopard 2A7HU','Pannonia MBT-35','Pannonia MBT-55','Pannonia MBT-75'],
 'BUL': ['T-55AM2','T-72M1 BG','T-72M1 BG Mod','Leopard 2A4 BG','Balkan MBT-35','Balkan MBT-55','Balkan MBT-75'],
 'SER': ['M-84','M-84A','M-84AS','M-84AB1','Morava MBT-35','Morava MBT-55','Morava MBT-75'],
 'CRO': ['M-84','M-84A4 Sabljar','M-84D','Leopard 2A8 HR','Adriatic MBT-35','Adriatic MBT-55','Adriatic MBT-75'],
 'CHL': ['Leopard 1V','Leopard 1V Mod','Leopard 2A4 CL','Leopard 2A6 CL','Andes MBT-35','Andes MBT-55','Andes MBT-75'],
 'COL': ['M3A1 Stuart CO','EE-9 Cascavel','Leopard 1A5 CO','Leopard 2A4 CO','Andino MBT-35','Andino MBT-55','Andino MBT-75'],
 'VEN': ['AMX-30V','AMX-30V Mod','T-72B1V','T-72B3 VE','Bolivar MBT-35','Bolivar MBT-55','Bolivar MBT-75'],
 'PRU': ['T-55','T-55 Mod','T-55AM2P','T-72B3 PE','Inca MBT-35','Inca MBT-55','Inca MBT-75'],
 'RAJ': ['Vijayanta','T-72M1 Ajeya','T-90S Bhishma','Arjun Mk2','FMBT-35','FMBT-55','FMBT-75'],
 'TAI': ['M48A5','CM11 Brave Tiger','M1A2T Abrams','CM-35 Brave Tiger II','Formosa MBT-35','Formosa MBT-55','Formosa MBT-75'],
 'PHI': ['M113 FSV','Scorpion 90','Sabrah ASCOD','Sabrah ASCOD II','Maharlika MBT-35','Maharlika MBT-55','Maharlika MBT-75'],
 'MAL': ['PT-91M Pendekar','PT-91M Pendekar II','PT-91M Pendekar III','Pendekar MBT-15','Pendekar MBT-35','Pendekar MBT-55','Pendekar MBT-75'],
 'NZL': ['M113 NZ','LAV III NZ','LAV 6.0 NZ','LAV 6.0 NZ II','Kiwi MBT-35','Kiwi MBT-55','Kiwi MBT-75'],
 'SPA': ['AMX-30E','Leopard 2A4 ES','Leopardo 2E','Leopardo 2E Evolucion','Hispania MBT-35','Hispania MBT-55','Hispania MBT-75'],
}
TANKS = {'mbt_equipment': MBT}

# Planes: generations 1..6 (strike = small airframe, fighter = medium airframe). Real up to gen 3, plausible successors after.
STRIKE = {
 'BRA': ['F-5EM','F-5M','Gripen E (F-39E)','Gripen NG-35','AMX-55','AMX-75'],
 'ARG': ['A-4AR Fightinghawk','F-16AM Fighting Falcon','FA-50AR','FA-50 Block 20 AR','Pampa-35','Pampa-55'],
 'EGY': ['MiG-21MF EG','F-16C Block 40 EG','Rafale EM EG','Rafale F4 EG','Horus-35','Horus-55'],
 'SAU': ['F-5E Saudi','Tornado IDS Saudi','F-15SA Strike Eagle','Typhoon Tranche 4 SA','Saqr-35','Saqr-55'],
 'UAE': ['Mirage 2000-9','F-16E/F Block 60','Rafale F4 UAE','Rafale F5 UAE','Falcon-35','Falcon-55'],
 'SAF': ['Mirage F1AZ','Impala Mk2','Gripen C (SA)','Gripen E (SA)','Rooivalk-35','Rooivalk-55'],
 'VIE': ['MiG-21bis VN','Su-22M4 VN','Su-27SK VN','Su-30MK2 VN','Rong-35','Rong-55'],
 'ROM': ['MiG-21 LanceR','F-16AM RO','F-16AM MLU RO','F-35A RO','Carpati-35','Carpati-55'],
 'POR': ['A-7P Corsair II','F-16AM PT','F-16AM MLU PT','F-35A PT','Lusitano-35','Lusitano-55'],
 'TAI': ['F-5E Tiger II TW','F-CK-1 Ching-kuo','F-16V Viper','F-CK-2 Hsiang-Lung','Formosa-35','Formosa-55'],
 'SPA': ['F-5B ES','EF-18A Hornet','EF-18M Hornet','Eurofighter Halcon','FCAS-ES Phoenix','FCAS-ES Phoenix II'],
}
FIGHTER = {
 'BRA': ['F-5E Tiger II','Mirage 2000C BR','Gripen C (F-39C)','Gripen E (F-39E)','NGF-BR 35','NGF-BR 55'],
 'EGY': ['MiG-21bis EG','F-16A Block 15 EG','F-16C Block 52 EG','Rafale EM EG','Horus-35','Horus-55'],
 'SAU': ['F-5E Saudi','F-15C Eagle SA','F-15SA Strike Eagle','Typhoon Tranche 3 SA','Saqr-35','Saqr-55'],
 'UAE': ['Mirage 5AD','Mirage 2000-9','F-16E Block 60','Rafale F4 UAE','Falcon-35','Falcon-55'],
 'VIE': ['MiG-21bis VN','Su-27SK VN','Su-30MK2 VN','Su-35S VN','Rong-35','Rong-55'],
 'ROM': ['MiG-21 LanceR C','F-16AM RO','F-16AM MLU RO','F-35A RO','Carpati-35','Carpati-55'],
 'TAI': ['F-5E TW','F-CK-1A Ching-kuo','F-16V Viper','F-CK-2 Hsiang-Lung','Formosa-35','Formosa-55'],
 'SPA': ['F-4C Phantom ES','EF-18A Hornet','Eurofighter C.16','Eurofighter C.16 Tranche 4','FCAS-ES Phoenix','FCAS-ES Phoenix II'],
}
PLANES = {'small_plane_strike_airframe': STRIKE, 'medium_plane_fighter_airframe': FIGHTER}

def valid_tags():
    t = ''
    d = os.path.join(MD, 'common', 'country_tags')
    for f in os.listdir(d): t += open(os.path.join(d, f), encoding='utf-8-sig', errors='ignore').read()
    return set(re.findall(r'^([A-Z0-9]{3})\s*=', t, re.M))

def md_has(arch):
    p = os.path.join(MD, 'localisation', 'english', 'equipment_l_english.yml')
    return set(re.findall(r'^ ([A-Z0-9]{3})_%s_\d+:' % arch, open(p, encoding='utf-8-sig').read(), re.M))

def write(batch, tables):
    ok = valid_tags(); lines = []
    for arch, tab in tables.items():
        have = md_has(arch)
        for tag, names in tab.items():
            if tag not in ok: print('SKIP bad tag', tag); continue
            if tag in have: print('SKIP MD already names', tag, arch); continue
            for i, n in enumerate(names):
                k = i + (1 if 'plane' in arch or 'helicopter' in arch else 0)
                lines.append(' %s_%s_%d: "%s"' % (tag, arch, k, n))
                if 'attack_helicopter' in arch: lines.append(' %s_%s_%d_short: "%s"' % (tag, arch, k, n))
    for lang in ('english', 'spanish'):
        p = os.path.join(ROOT, 'localisation', lang, 'mdr_design_names_%s_l_%s.yml' % (batch, lang))
        open(p, 'w', encoding='utf-8-sig', newline='\n').write('l_%s:\n' % lang + '\n'.join(lines) + '\n')
    print(batch, len(lines), 'keys')

# Helicopters: attack_helicopter_1..5 (+ _short, as MD), transport_helicopter_1..5.
ATTACK = {
 'BRA': ['HB-350 Esquilo armado','AH-2 Sabre (Mi-35M)','AH-2 Sabre II','HX-BR Gaviao','HX-BR Gaviao II'],
 'EGY': ['Gazelle EG','Mi-24V EG','AH-64D Apache EG','Ka-52 Alligator EG','Horus-AH'],
 'SAU': ['AS 365 Dauphin SA','AH-64A Apache SA','AH-64E Apache Guardian SA','AH-64E Block 2 SA','Saqr-AH'],
 'UAE': ['SA 342 Gazelle UAE','AH-64A Apache UAE','AH-64D Apache UAE','AH-64E Apache UAE','Falcon-AH'],
 'SAF': ['Alouette III armado','Rooivalk Mk1','Rooivalk Mk1A','Rooivalk Mk2','Impala-AH'],
 'VIE': ['Mi-8TV VN','Mi-24A VN','Mi-35P VN','Mi-28NE VN','Rong-AH'],
 'ROM': ['IAR-317 Airfox','IAR-330 SOCAT','IAR-330 SOCAT II','AH-64E Apache RO','Carpati-AH'],
 'SPA': ['Bo 105 ES','HA-28 Tigre HAP','HA-28 Tigre HAD','HA-28 Tigre Mk3','Hispania-AH'],
 'TAI': ['AH-1W SuperCobra TW','AH-64E Apache TW','OH-58D Kiowa TW','AH-64E Block 2 TW','Formosa-AH'],
}
TRANSPORT = {
 'BRA': ['UH-1H Iroquois BR','AS 332 Super Puma BR','H-60L Black Hawk BR','H225M Caracal BR','Gaviao-T'],
 'EGY': ['Mi-8T EG','UH-60A Black Hawk EG','CH-47D Chinook EG','Ka-52K Egypt','Horus-T'],
 'SAU': ['AB 205 SA','UH-60A Black Hawk SA','UH-60M Black Hawk SA','CH-47F Chinook SA','Saqr-T'],
 'SAF': ['Alouette III SAAF','Oryx','Oryx Mk2','CH-47F Chinook ZA','Impala-T'],
 'VIE': ['Mi-8T VN','Mi-17V5 VN','Mi-171 VN','Mi-171Sh VN','Rong-T'],
 'SPA': ['AB 205 ES','AS 332B Super Puma ES','NH90 TTH ES','CH-47F Chinook ES','Hispania-T'],
}
HELIS = {'attack_helicopter': ATTACK, 'transport_helicopter': TRANSPORT}
# Medium tank roles: SPG = medium_tank_artillery_equipment_0..6 (generations as MBT).
SPG = {
 'BRA': ['M108 BR','M109A3 BR','M109A5 BR','M109A7 BR','AP-35','AP-55','AP-75'],
 'EGY': ['M109A2 EG','M109A5 EG','Himmat','PzH 2000 EG','Ramses-AP35','Ramses-AP55','Ramses-AP75'],
 'SAU': ['M109A1B SA','M109A5 SA','PLZ-45 SA','CAESAR SA','Faisal-AP35','Faisal-AP55','Faisal-AP75'],
 'SPA': ['M109A1 ES','M109A5 ES','SIAC 155/52','Cesar ES','Hispania-AP35','Hispania-AP55','Hispania-AP75'],
 'SAF': ['G6 Rhino','G6-52','G6-52 Mk2','G6-52L','Impala-AP35','Impala-AP55','Impala-AP75'],
 'TAI': ['M109A2 TW','M109A5 TW','M109A6 Paladin TW','CM-32 SPG','Formosa-AP35','Formosa-AP55','Formosa-AP75'],
}
ROLES = {'medium_tank_artillery_equipment': SPG}

# IFV = medium_tank_flame_equipment_0..6, APC = medium_tank_amphibious_equipment_0..6 (generations as MBT).
IFV = {
 'BRA': ['EE-11 Urutu armado','M113B BR','Guarani IFV','Guarani IFV-15','Guarani IFV-35','Guarani IFV-55','Guarani IFV-75'],
 'EGY': ['BMP-1 EG','BMP-1 EG Mod','M2A2 Bradley EG','Fahd-30','Ramses IFV-35','Ramses IFV-55','Ramses IFV-75'],
 'SAU': ['AMX-10P SA','M2A2 Bradley SA','LAV-25 SA','LAV 6.0 SA','Faisal IFV-35','Faisal IFV-55','Faisal IFV-75'],
 'SAF': ['Ratel-20','Ratel-90','Ratel ZT3','Badger','Impala IFV-35','Impala IFV-55','Impala IFV-75'],
 'SPA': ['AMX-30 VCI','BMR-M1','Pizarro','Dragon 8x8 ES','Hispania IFV-35','Hispania IFV-55','Hispania IFV-75'],
 'VIE': ['BMP-1 VN','BMP-1 VN Mod','BMP-2 VN','BMP-3 VN','Rong IFV-35','Rong IFV-55','Rong IFV-75'],
 'ROM': ['MLI-84','MLI-84M Jder','Piranha V RO','Piranha V RO II','Carpati IFV-35','Carpati IFV-55','Carpati IFV-75'],
}
APC = {
 'BRA': ['EE-11 Urutu','EE-11 Urutu III','VBTP-MR Guarani','Guarani 6x6 II','Guarani APC-35','Guarani APC-55','Guarani APC-75'],
 'EGY': ['BTR-60 EG','Walid','Fahd','Fahd-30 APC','Ramses APC-35','Ramses APC-55','Ramses APC-75'],
 'SAU': ['AML-90 SA','M113A2 SA','LAV-AT SA','Al-Massa','Faisal APC-35','Faisal APC-55','Faisal APC-75'],
 'SAF': ['Ratel','Ratel Mk2','Mamba','RG-31 Nyala','Impala APC-35','Impala APC-55','Impala APC-75'],
 'SPA': ['BMR-600','VEC Cavalry','VCR 8x8 Dragon','Dragon 8x8 ES','Hispania APC-35','Hispania APC-55','Hispania APC-75'],
 'VIE': ['BTR-60PB VN','BTR-152 VN','BTR-80 VN','BTR-82A VN','Rong APC-35','Rong APC-55','Rong APC-75'],
}
ROLES['medium_tank_flame_equipment'] = IFV
ROLES['medium_tank_amphibious_equipment'] = APC
# Large planes: awacs / transport airframe 1..6.
AWACS = {
 'BRA': ['EMB-145 AEW&C R-99','R-99B','E-99M','KC-390 AEW BR','AEW-BR 35','AEW-BR 55'],
 'EGY': ['E-2C Hawkeye EG','E-2C Hawkeye 2000 EG','E-2D EG','Horus AEW 3','Horus AEW 4','Horus AEW 5'],
 'SAU': ['E-3A Sentry SA','E-3A Sentry SA Mod','E-3G Sentry SA','Saab 2000 Erieye SA','Saqr AEW 5','Saqr AEW 6'],
 'SPA': ['CN-235 AEW ES','C-295 AEW ES','A330 AEW&C ES','A400M AEW ES','Hispania AEW 5','Hispania AEW 6'],
 'ROM': ['An-26 AEW RO','C-27J AEW RO','A330 AEW&C RO','A400M AEW RO','Carpati AEW 5','Carpati AEW 6'],
}
AIRLIFT = {
 'BRA': ['C-130H Hercules BR','C-130M Hercules BR','KC-390 Millennium','KC-390 Millennium II','KC-X 35','KC-X 55'],
 'EGY': ['C-130H EG','C-130H-30 EG','C-130J-30 EG','Il-76MD EG','Horus Lift 5','Horus Lift 6'],
 'SAU': ['C-130H SA','C-130H-30 SA','C-130J-30 SA','A330 MRTT SA','Saqr Lift 5','Saqr Lift 6'],
 'SPA': ['C-212 Aviocar','CN-235','C-295','A400M Atlas ES','Hispania Lift 5','Hispania Lift 6'],
 'ROM': ['An-26 RO','C-130B RO','C-27J Spartan RO','A400M Atlas RO','Carpati Lift 5','Carpati Lift 6'],
 'SAF': ['C-130B SAAF','C-130BZ','C-130J SA','A400M Atlas SA','Impala Lift 5','Impala Lift 6'],
 'VIE': ['An-26 VN','An-26B VN','CASA C-295 VN','Il-76 VN','Rong Lift 5','Rong Lift 6'],
}
PLANES['large_plane_awacs_airframe'] = AWACS
PLANES['large_plane_air_transport_airframe'] = AIRLIFT

# Tank destroyer / SPAA / MRL (medium_tank_destroyer|aa|rocket_equipment_0..6, generations as MBT).
def _g(a, b): return [a[0], a[1], a[2], a[3]] + b
TD = {
 'BRA': ['EE-9 Cascavel 90','EE-9 Cascavel 105','Centauro BR','Guarani 105','Guarani TD-35','Guarani TD-55','Guarani TD-75'],
 'EGY': ['SU-100 EG','ZSU-57 TD EG','M60A3 TTS TD','Fahd TD-105','Ramses TD-35','Ramses TD-55','Ramses TD-75'],
 'SAU': ['AMX-10RC SA','AML-90 SA','LAV-AT SA','Centauro SA','Faisal TD-35','Faisal TD-55','Faisal TD-75'],
 'SAF': ['Ratel-90 TD','Ratel-90 Mod','Rooikat 76','Rooikat 105','Impala TD-35','Impala TD-55','Impala TD-75'],
 'SPA': ['M56 Scorpion ES','AMX-13 ES','VEC-M1 TOW','Centauro ES','Hispania TD-35','Hispania TD-55','Hispania TD-75'],
 'VIE': ['SU-76 VN','PT-76 VN','BRDM-2 ATGM VN','BTR-80-105 VN','Rong TD-35','Rong TD-55','Rong TD-75'],
}
AA = {
 'BRA': ['M42 Duster BR','Gepard BR','Gepard BR Mod','Guarani SPAA','Guarani AA-35','Guarani AA-55','Guarani AA-75'],
 'EGY': ['ZSU-23-4 EG','ZSU-23-4M EG','Sinai-23','Tor-M2E EG','Ramses AA-35','Ramses AA-55','Ramses AA-75'],
 'SAU': ['AMX-30SA','Shahine','Crotale NG SA','Pantsir-S1 SA','Faisal AA-35','Faisal AA-55','Faisal AA-75'],
 'SAF': ['Ystervark','Ystervark Mod','Umkhonto SPAA','Umkhonto-R SPAA','Impala AA-35','Impala AA-55','Impala AA-75'],
 'SPA': ['AMX-30 DCA','Roland ES','NASAMS ES','Skyranger ES','Hispania AA-35','Hispania AA-55','Hispania AA-75'],
 'VIE': ['ZSU-23-4 VN','ZSU-23-4M VN','Strela-10 VN','Tor-M2 VN','Rong AA-35','Rong AA-55','Rong AA-75'],
}
MRL = {
 'BRA': ['Astros I','Astros II','Astros II Mk3','Astros 2020','Astros-35','Astros-55','Astros-75'],
 'EGY': ['BM-21 EG','Sakr-36','RAAD','Sakr-80','Ramses MRL-35','Ramses MRL-55','Ramses MRL-75'],
 'SAU': ['Type 63 SA','M270 MLRS SA','PHL-03 SA','HIMARS SA','Faisal MRL-35','Faisal MRL-55','Faisal MRL-75'],
 'SAF': ['Valkiri Mk1','Valkiri Mk2','Valkiri Mk3','Valkiri Mk4','Impala MRL-35','Impala MRL-55','Impala MRL-75'],
 'SPA': ['Teruel','Teruel Mod','SBT-1','SILAM','Hispania MRL-35','Hispania MRL-55','Hispania MRL-75'],
 'VIE': ['BM-21 VN','BM-21 VN Mod','BM-27 VN','Type 90B VN','Rong MRL-35','Rong MRL-55','Rong MRL-75'],
}
ROLES['medium_tank_destroyer_equipment'] = TD
ROLES['medium_tank_aa_equipment'] = AA
ROLES['medium_tank_rocket_equipment'] = MRL

if __name__ == '__main__':
    write('tanks', TANKS)
    write('planes', PLANES)
    write('helis', HELIS)
    write('roles', ROLES)

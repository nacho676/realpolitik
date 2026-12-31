"""Spanish names on the map: countries, cosmetic names and capitals that Millennium Dawn left in English.

Edits our copies of MD's Spanish files (localisation/spanish/), only where the text is still the English one, so it can be run again after
an update of Millennium Dawn or after merging a new copy. It also removes the space MD leaves at the end of state and city names.

  python herramientas/traduccion/nombres_mapa.py
"""
import re
from pathlib import Path

ES = Path(__file__).resolve().parents[2] / "localisation/spanish"

# English text left -> (name, name with article). The article form is the one MD keeps in the *_DEF keys.
NAMES = {
    "Japanese Empire": ("Imperio del Japón", "el Imperio del Japón"), "Empire of Japan": ("Imperio del Japón", "el Imperio del Japón"),
    "Islamic State of Afghanistan": ("Estado Islámico de Afganistán", "el Estado Islámico de Afganistán"),
    "Nei Mongol S.A.R.": ("R.A.E. de Mongolia Interior", "la R.A.E. de Mongolia Interior"),
    "Mongolia S.A.R.": ("R.A.E. de Mongolia", "la R.A.E. de Mongolia"),
    "Far Eastern Republic S.A.R.": ("R.A.E. del Lejano Oriente", "la R.A.E. del Lejano Oriente"),
    "Republic of Arabia": ("República de Arabia", "la República de Arabia"),
    "People's Republic of Arabia": ("República Popular de Arabia", "la República Popular de Arabia"),
    "Islamic Republic of Arabia": ("República Islámica de Arabia", "la República Islámica de Arabia"),
    "Arab Republic of Arabia": ("República Árabe de Arabia", "la República Árabe de Arabia"),
    "Islamic Emirate of Arabia": ("Emirato Islámico de Arabia", "el Emirato Islámico de Arabia"),
    "Malorossiyan People's Republic": ("República Popular de la Pequeña Rusia", "la República Popular de la Pequeña Rusia"),
    "Swedish Volost": ("Vólost sueco", "el Vólost sueco"),
    "Khartoum Caliphate": ("Califato de Jartum", "el Califato de Jartum"),
    "Azerbaijani Workers' Revolutionary Party": ("Partido Revolucionario de los Trabajadores Azerbaiyanos", "el Partido Revolucionario de los Trabajadores Azerbaiyanos"),
    "Kingdom of France": ("Reino de Francia", "el Reino de Francia"), "Third French Empire": ("Tercer Imperio francés", "el Tercer Imperio francés"),
    "The Western Empire": ("Imperio de Occidente", "el Imperio de Occidente"), "Kingdom of Jerusalem": ("Reino de Jerusalén", "el Reino de Jerusalén"),
    "French Commune": ("Comuna Francesa", "la Comuna Francesa"), "United Workers' Republic": ("República Obrera Unida", "la República Obrera Unida"),
    "United Provinces": ("Provincias Unidas", "las Provincias Unidas"),
    "People's Army of Colombia": ("Ejército del Pueblo de Colombia", "el Ejército del Pueblo de Colombia"),
    "Lithuanian-Belarusian Socialist Republic": ("República Socialista Lituano-Bielorrusa", "la República Socialista Lituano-Bielorrusa"),
    "Greater Khalistan": ("Gran Jalistán", "el Gran Jalistán"), "Greater Idel-Ural": ("Gran Idel-Ural", "el Gran Idel-Ural"),
    "Fourth Bulgarian Empire": ("Cuarto Imperio búlgaro", "el Cuarto Imperio búlgaro"),
    "Greater Tsardom of Bulgaria": ("Gran Zarato de Bulgaria", "el Gran Zarato de Bulgaria"),
    "Bulgarian-Byzantine Empire": ("Imperio búlgaro-bizantino", "el Imperio búlgaro-bizantino"),
    "Tsardom of Bulgaria": ("Zarato de Bulgaria", "el Zarato de Bulgaria"),
    "People's Republic of Bulgaria": ("República Popular de Bulgaria", "la República Popular de Bulgaria"),
    "Socialist Republic of Bulgaria": ("República Socialista de Bulgaria", "la República Socialista de Bulgaria"),
    "Free Territory of Bulgaria": ("Territorio Libre de Bulgaria", "el Territorio Libre de Bulgaria"),
    "Free Territory": ("Territorio Libre", "el Territorio Libre"), "Tanganyika": ("Tanganica", "Tanganica"),
    "Zaire": ("Zaire", "el Zaire"), "Siam": ("Siam", "Siam"), "Qatar": ("Catar", "Catar"),
    "Silesian People's Republic": ("República Popular de Silesia", "la República Popular de Silesia"),
    "Vitebsk People's Republic": ("República Popular de Vítebsk", "la República Popular de Vítebsk"),
    "Federative Duchy of West Indies": ("Ducado Federativo de las Antillas", "el Ducado Federativo de las Antillas"),
    "Fourth": ("Cuarto Reich", "el Cuarto Reich"), "West Virginia": ("Virginia Occidental", "Virginia Occidental"),
    "Wales": ("Gales", "Gales"), "Isle of Man": ("Isla de Man", "la Isla de Man"), "Kashmir": ("Cachemira", "Cachemira"),
    "Hejaz": ("Hiyaz", "el Hiyaz"), "Nejd": ("Néyed", "el Néyed"), "Novorossiya": ("Nueva Rusia", "Nueva Rusia"),
    "Malorossiya": ("Pequeña Rusia", "la Pequeña Rusia"), "Emirate Al-Batum": ("Emirato de Batumi", "el Emirato de Batumi"),
    "Imarat Luhansk": ("Emirato de Lugansk", "el Emirato de Lugansk"), "Imarat Odessa": ("Emirato de Odesa", "el Emirato de Odesa"),
    "Imarat Kharkiv": ("Emirato de Járkov", "el Emirato de Járkov"), "Imarat Malorossiya": ("Emirato de la Pequeña Rusia", "el Emirato de la Pequeña Rusia"),
    "Donetsk PR": ("R. P. de Donetsk", "la República Popular de Donetsk"), "Luhansk PR": ("R. P. de Lugansk", "la República Popular de Lugansk"),
    "Odessa PR": ("R. P. de Odesa", "la República Popular de Odesa"), "Kharkiv PR": ("R. P. de Járkov", "la República Popular de Járkov"),
    "Great Emirate of the Far East": ("Gran Emirato del Lejano Oriente", "el Gran Emirato del Lejano Oriente"),
    "Allied Somali Forces": ("Fuerzas Somalíes Aliadas", "las Fuerzas Somalíes Aliadas"),
    "Galmudug State": ("Estado de Galmudug", "el Estado de Galmudug"), "Ras Kamboni Brigades": ("Brigadas Ras Kamboni", "las Brigadas Ras Kamboni"),
    "Somali Warlord Alliance": ("Alianza de Caudillos Somalíes", "la Alianza de Caudillos Somalíes"),
    "Bosnian Caliphate": ("Califato bosnio", "el Califato bosnio"),
    "Bosnian Mujahideen Revolt": ("Revuelta de los muyahidines bosnios", "la revuelta de los muyahidines bosnios"),
    "Parliamentary Assembly of Bosnia": ("Asamblea Parlamentaria de Bosnia", "la Asamblea Parlamentaria de Bosnia"),
    "Workers' Republic of Bosnia and Herzegovina": ("República Obrera de Bosnia y Herzegovina", "la República Obrera de Bosnia y Herzegovina"),
    "Cartel of the Suns": ("Cartel de los Soles", "el Cartel de los Soles"),
    "Central African Justice and Peace Council": ("Consejo Centroafricano de Justicia y Paz", "el Consejo Centroafricano de Justicia y Paz"),
    "Kurdistan Democratic Party": ("Partido Democrático del Kurdistán", "el Partido Democrático del Kurdistán"),
    "Peru-Bolivian Confederation": ("Confederación Perú-Boliviana", "la Confederación Perú-Boliviana"),
    "Scottish Syndicate": ("Sindicato escocés", "el Sindicato escocés"), "Welsh Syndicate": ("Sindicato galés", "el Sindicato galés"),
    "Spanish Empire": ("Imperio español", "el Imperio español"),
    "Union of the Peoples of Cameroon": ("Unión de los Pueblos de Camerún", "la Unión de los Pueblos de Camerún"),
    "Schweizerische Republik": ("Schweizerische Republik", "la Schweizerische Republik"),
    "North Yemen": ("Yemen del Norte", "Yemen del Norte"), "South Yemen": ("Yemen del Sur", "Yemen del Sur"), "Tavria": ("Táurida", "Táurida"),
}
# Half translated by Millennium Dawn: whole text -> text
FIXES = {
    "Albanian Party of Labour": "Partido del Trabajo de Albania", "East belicense": "Alemania Oriental",
    "El Caliphate of Latakia": "el Califato de Latakia", "El Emirato de Crimea": "el Emirato de Crimea",
    "El Estado Islámico of Siria": "el Estado Islámico de Siria", "El estado Islámico of Bangladesh": "el Estado Islámico de Bangladés",
    "Estado Islámico of Bangladesh": "Estado Islámico de Bangladés", "Estado Islámico of Bosnia": "Estado Islámico de Bosnia",
    "Estado Islámico of Siria": "Estado Islámico de Siria", "Great Emirate of Yakukutistanishtan": "Gran Emirato de Yakutistán",
    "Gran Kashmir": "Gran Cachemira", "Hetmanate of Donetsk": "Hetmanato de Donetsk", "House of Representatives of Libia": "Cámara de Representantes de Libia",
    "Knyazyate of Luhanshina": "Principado de Lugansk", "Libio National Army": "Ejército Nacional Libio", "the Libio National Army": "el Ejército Nacional Libio",
    "La República Federal Siria": "la República Federal Siria", "The Estados Unidos": "los Estados Islámicos", "The Fourth": "el Cuarto Reich",
    "The Reino Unido": "el Reino Unido", "el Federación de la Commonwealth": "la Federación de la Commonwealth", "the Estado Islámico": "el Estado Islámico",
    "Estado de Hejaz": "Estado del Hiyaz", "Estado de Nejd": "Estado del Néyed",
}
# Adjectives (keys *_ADJ) still in English
ADJECTIVES = {
    "Alpine": "Alpino", "Arabian": "Arábigo", "Bohemian": "Bohemio", "Bosnian": "Bosnio", "Chechen": "Checheno", "Congolese": "Congoleño",
    "Darfuri": "de Darfur", "Donetsk PRs": "de Donetsk", "Luhansk PRs": "de Lugansk", "Kharkiv PRs": "de Járkov", "Odessa PRs": "de Odesa",
    "Kharkivshina": "de Járkov", "Luhanshina": "de Lugansk", "Odeshina": "de Odesa", "Eastern Siberian": "de Siberia Oriental", "Ghanaian": "Ghanés",
    "Hatayan": "de Hatay", "Hejazi": "del Hiyaz", "Nejdi": "del Néyed", "Israeli": "Israelí", "Japanese": "Japonés",
    "Kabardino-Balkarian": "de Kabardia-Balkaria", "Kabyle": "Cabilio", "Karakalpak": "Karakalpako", "Karachay-Cherkessia": "de Karacháyevo-Cherkesia",
    "Kashmir": "de Cachemira", "Khaleeji": "Jaliyí", "Kosovar": "Kosovar", "Kurdish": "Kurdo", "Manx": "de Man", "Mongolian": "Mongol",
    "Malorossiya": "de la Pequeña Rusia", "Papal": "Pontificio", "Puntlander": "de Puntlandia", "Qatifi": "de Qatif", "Sammarinese": "Sanmarinense",
    "San Marinan": "Sanmarinense", "Scottish": "Escocés", "South Yemeni": "Yemení del Sur", "Sri Lankan": "Ceilandés", "Welsh": "Galés",
    "West Virginia": "de Virginia Occidental", "West Virginian": "de Virginia Occidental", "Yakut": "Yakuto", "Yugoslav": "Yugoslavo",
    "Zanzibari": "de Zanzíbar", "Vitebsk People's Republic": "de Vítebsk", "Taiwan": "Taiwanés", "Volga": "del Volga", "Vermont": "de Vermont",
    "Hong Kong": "de Hong Kong", "Crimean": "de Crimea",
}
# Capitals (and Khartoum's neighbours): province of the victory point -> Spanish name
CAPITALS = {
    345: "Adama", 5010: "Adís Abeba", 9493: "Acra", 1145: "Argel", 7151: "Amán", 391: "Ámsterdam", 13287: "Andorra la Vieja", 6598: "Amberes",
    3378: "Riad", 12333: "Asjabad", 10308: "Astaná", 4109: "Atenas", 11266: "Bagdad", 7661: "Bakú", 13207: "Gaza", 11761: "Pekín", 3379: "Belfast",
    2077: "Ciudad de Belice", 11954: "Bengasi", 11586: "Belgrado", 6521: "Berlín", 12583: "Biskek", 12891: "Bisáu", 516: "Bruselas",
    9617: "Bucarest", 2220: "Buyumbura", 7859: "Canberra", 12885: "Cayena", 11686: "Chisináu", 11929: "Daca", 8124: "Yibuti", 5139: "Libreville",
    11437: "Dnipró", 16481: "Dnipró", 3916: "Erbil", 13939: "Dublín", 10886: "Ciudad de Guatemala", 7622: "La Habana", 10129: "Hanói", 4982: "Georgetown",
    7381: "Yakarta", 1086: "Jerusalén", 11608: "Yuba", 4987: "Katmandú", 9556: "Járkov", 12881: "Jartum", 5117: "Kinsasa",
    4245: "Calcuta", 525: "Kiev", 16512: "Kiev", 6287: "Copenhague", 5199: "Lusaka", 5033: "Lhasa", 9627: "Liubliana", 11333: "Londres", 9461: "Lugansk",
    1903: "Malabo", 1965: "Ciudad de México", 3780: "Milán", 5081: "Mogadiscio", 13288: "Mónaco", 6380: "Moscú", 11653: "Múnich", 2081: "Yamena",
    3878: "Nueva York", 6709: "Nuakchot", 11670: "Odesa", 10836: "Uagadugú", 7617: "Ciudad de Panamá", 11506: "París", 13018: "Port-Louis",
    3284: "Puerto España", 4641: "Puerto Príncipe", 11542: "Praga", 4052: "Pionyang", 13255: "Reikiavik", 7221: "Seúl", 3686: "Sebastopol",
    12299: "Singapur", 11857: "Skopie", 949: "Sofía", 6050: "Estocolmo", 11617: "Sujumi", 7186: "Taipéi", 3152: "Tallin", 1459: "Taskent",
    1599: "Tiflis", 8010: "Timbu", 9914: "Tirana", 1182: "Tokio", 1149: "Trípoli", 7180: "Túnez", 3167: "Urumchi", 13276: "Ciudad del Vaticano",
    1464: "Vientián", 3320: "Vilna", 957: "Vladivostok", 3544: "Varsovia", 11666: "Viena", 12320: "Ereván", 11329: "Yaundé", 7408: "Bangkok",
    10840: "Saná", 6034: "Bandar Seri Begawan", 9940: "Heraclión", 3672: "Grozni", 9398: "Yamusukro",
    14628: "Nukualofa", 792: "Beirut", 8245: "Maputo", 6464: "Katowice", 11241: "Vítebsk", 13014: "Praia", 4801: "Ulán Bator",
}
FILES = ("countries_l_spanish.yml", "MD_countries_cosmetic_l_spanish.yml", "MD_focus_BOS_l_spanish.yml", "MD_focus_SAU_l_spanish.yml", "MD_focus_SUB_l_spanish.yml")
# MD ends most of these names with a space, which shows as "Terremoto en Tula ."
TRIM = ("state_names_l_spanish.yml", "victory_points_l_spanish.yml", "MD_terrain_cities_l_spanish.yml")
LINE = re.compile(r'^( *)([\w.\-]+)(:\d*\s*)"(.*)"(.*)$')


def country_key(key, file):
    """In the focus files only the names used by a cosmetic tag."""
    return "focus" not in file or re.fullmatch(r"(BOS_(gov_old_name|islamic_revolt|islamic_upper)|bos_workers_republic|HOU_north_yemen|YEM_south_yemen|CRM_Tavria)(_DEF)?", key)


def name(key, text):
    if key.endswith("_ADJ"):
        return ADJECTIVES.get(text)
    if text in FIXES:
        return FIXES[text]
    article = re.match(r"(?:the|The) (.+)$", text)
    plain = text if text in NAMES else article[1] if article and article[1] in NAMES else None
    if plain is None:
        return None
    return NAMES[plain][1 if key.endswith("_DEF") else 0]


def main():
    total = 0
    for file in (*FILES, "victory_points_l_spanish.yml"):
        path = ES / file
        raw = path.read_bytes()
        nl = "\r\n" if b"\r\n" in raw else "\n"
        lines = raw.decode("utf-8-sig").split(nl)
        done = 0
        for i, line in enumerate(lines):
            m = LINE.match(line)
            if not m:
                continue
            if file.startswith("victory"):
                p = re.fullmatch(r"(?:SOV_)?VICTORY_POINTS_(\d+)", m[2])
                new = CAPITALS.get(int(p[1])) if p else None
                if new and "\\n" in m[4]:      # some have a second line: "(Right Bank)"
                    new += "\\n(margen izquierda)" if "Left" in m[4] or "izquierda" in m[4] else "\\n(margen derecha)"
            else:
                new = name(m[2], m[4]) if country_key(m[2], file) else None
            if new and new != m[4]:
                lines[i] = f'{m[1]}{m[2]}{m[3]}"{new}"{m[5]}'
                done += 1
        if done:
            path.write_bytes(b"\xef\xbb\xbf" + nl.join(lines).encode("utf-8"))
        print(f"{file}: {done}")
        total += done
    for file in TRIM:
        total += trim(ES / file)
    return total


def trim(path):
    """Removes the spaces before the closing quote of every value; nothing else changes."""
    raw = path.read_bytes()
    lines = raw.split(b"\n")
    done = 0
    for i, line in enumerate(lines):
        new = re.sub(rb'^( *[\w.\-]+:\d*[ \t]*".*?)[ \t]+("\r?)$', rb"\1\2", line)
        if new != line:
            lines[i] = new
            done += 1
    if done:
        path.write_bytes(b"\n".join(lines))
    print(f"{path.name}: {done} sin espacio final")
    return done


if __name__ == "__main__":
    main()

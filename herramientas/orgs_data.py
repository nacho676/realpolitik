"""Organisations window: the order of the pages and which one opens first for each country. The only table to edit for that.

PAGES     order of the arrows: (number, key, name es/en, longer name for the tooltip)
DEFAULT   first line that matches wins: (page, "TAG TAG ...") or (page, script condition). Whoever is not here opens the European Union.
A page that is not available (the European Union with its game rule off) is skipped by the arrows and by the default.
"""
PAGES = [
    (1, "eu", "Unión Europea|European Union"),
    (2, "mer", "MERCOSUR|MERCOSUR"),
    (3, "brics", "BRICS|BRICS"),
    (4, "ua", "Unión Africana|African Union"),
    (5, "ccg", "Consejo de Cooperación del Golfo|Gulf Cooperation Council"),
    (6, "ocs", "Organización de Cooperación de Shanghái|Shanghai Cooperation Organisation"),
    (7, "asean", "ASEAN|ASEAN"),
    (8, "liga_arabe", "Liga Árabe|Arab League"),
]
DEFAULT = [
    (3, "CHI SOV RAJ PER UAE IND"),
    (2, "ARG BRA PAR URG BOL CHL COL ECU GUY PRU SUR VEN MEX PAN CUB DOM HAI GUA HON ELS NIC COS"),
    (4, "is_african_nation = yes"),                         # Egypt, Ethiopia and South Africa included
    (5, "SAU QAT BHR KUW OMA"),
    (6, "KAZ KYR TAJ UZB TRK AFG TAL PAK MON"),
    (7, "BRM BRU CBD LAO MAY PHI SIA SIN VIE TIM"),
    (8, "JOR LEB SYR IRQ YEM PAL HAM HOU HEZ"),
]

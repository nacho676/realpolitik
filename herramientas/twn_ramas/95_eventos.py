# Hook the hand-written events (events/mdr_taiwan_events.txt) to the focus that tells that part of history.
HOOKS = {"P1": 3, "X2": 4, "P7": 5, "X4": 6, "X11": 7, "P22": 8, "S4": 9, "I9": 10, "X23": 11,
         "P29": 12, "D24": 13, "C28": 14, "M5": 15, "P31": 16}
for _x in F:
    _k = _x["id"][len("mdr_twn_"):]
    if _k in HOOKS:
        _x["eff"] = list(_x["eff"]) + [ev(HOOKS[_k])]

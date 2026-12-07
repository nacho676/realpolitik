# Hand-written events that remain attached to deliberate focus choices.
HOOKS = {"X2": 4, "P7": 5, "X4": 6, "X11": 7, "S4": 9, "I9": 10,
         "X23": 11, "D24": 13, "C28": 14, "M5": 15}
for _x in F:
    _k = _x["id"][len("mdr_twn_"):]
    if _k in HOOKS:
        _x["eff"] = list(_x["eff"]) + [ev(HOOKS[_k])]

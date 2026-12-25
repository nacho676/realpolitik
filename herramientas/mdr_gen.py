"""Shared helpers of the generators make_mercosur.py, make_kremlin.py and make_arms_traffic.py.

- fmt(text): reads compact Paradox script, checks the braces and writes it indented with tabs.
- Mod: collects events, ideas, decisions and texts (Spanish and English) and writes the files.
Every sprite used is checked against Millennium Dawn's and our own .gfx files.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT.parent / "Millennium-Dawn-2.0.3"
HIST = "has_game_rule = { rule = mdr_rule_world_events option = historical }"
DYN = "has_game_rule = { rule = mdr_rule_world_events option = dynamic }"

TOK = re.compile(r'"[^"\n]*"|#[^\n]*|[{}]|[<>=]|[^\s{}<>=#"]+')


EXPAND = {"properties", "opinion_modifiers"}  # blocks revisar_mod.pl reads line by line


def parse(text):
    stack, cur = [], []
    for t in TOK.findall(text):
        if t == "{":
            stack.append(cur)
            cur = []
        elif t == "}":
            assert stack, "too many closing braces near: " + text[:200]
            done, cur = cur, stack.pop()
            cur.append(done)
        else:
            cur.append(t)
    assert not stack, "unclosed brace in: " + text[:300]
    return cur


def _statements(toks):
    """Group a token list into statements: comment | key op value | bare word."""
    i, out = 0, []
    while i < len(toks):
        t = toks[i]
        if isinstance(t, str) and t.startswith("#"):
            out.append((t,))
            i += 1
        elif i + 2 < len(toks) + 0 and toks[i + 1] in ("=", "<", ">"):
            out.append((t, toks[i + 1], toks[i + 2]))
            i += 3
        else:
            out.append((t,))
            i += 1
    return out


def _one(toks):
    return " ".join("{ " + _one(t) + " }" if isinstance(t, list) else t for t in toks)


def _has_comment(toks):
    return any(_has_comment(t) if isinstance(t, list) else t.startswith("#") for t in toks)


def _depth(toks):
    return 1 + max([_depth(t) for t in toks if isinstance(t, list)] or [0])


def _emit(toks, ind, out):
    for st in _statements(toks):
        if len(st) == 3 and isinstance(st[2], list):
            line = f"{st[0]} {st[1]} {{ {_one(st[2])} }}"
            many = len(_statements(st[2])) > 4
            if len(line) < 118 and not (st[0] in EXPAND or (ind == 0 and st[0].endswith("event"))) and _depth(st[2]) <= 3 and not _has_comment(st[2]) and not (many and _depth(st[2]) > 1) and st[2]:
                out.append("\t" * ind + line)
            else:
                out.append("\t" * ind + f"{st[0]} {st[1]} {{")
                _emit(st[2], ind + 1, out)
                out.append("\t" * ind + "}")
        else:
            out.append("\t" * ind + " ".join(x if isinstance(x, str) else "{ " + _one(x) + " }" for x in st))


def fmt(text, ind=0):
    out = []
    _emit(parse(text), ind, out)
    return "\n".join(out)


def sprites():
    names = set()
    for base in (MD, ROOT):
        for p in (base / "interface").glob("*.gfx"):
            names |= set(re.findall(r'name\s*=\s*"?(GFX_[^"\s]+)"?', p.read_text(encoding="utf-8", errors="replace")))
    return names


def O(text, eff="", ai="base = 50", trig=None, tt=None):
    """Event option: text (es, en), visible effects, ai_chance body, trigger, tooltip (es, en)."""
    return dict(text=text, eff=eff, ai=ai, trig=trig, tt=tt)


class Mod:
    def __init__(self, ns, script):
        self.ns, self.script = ns, script
        self.es, self.en = {}, {}
        self.events, self.ideas, self.used = [], [], set()

    # ---- texts ----
    def loc(self, key, es, en):
        assert key not in self.es, "duplicate text " + key
        for t in (es, en):
            assert '"' not in t, (key, "double quote in text")
        self.es[key], self.en[key] = es, en

    def write_loc(self, name):
        for lang, d in (("spanish", self.es), ("english", self.en)):
            body = f"l_{lang}:\n" + "".join(f' {k}: "{v}"\n' for k, v in d.items())
            (ROOT / f"localisation/{lang}/{name}_l_{lang}.yml").write_text(body, encoding="utf-8-sig", newline="\n")

    # ---- events ----
    def ev(self, n, t=None, d=None, opts=(), pic=None, news=False, hidden=False, imm="", trigger="", comment=None):
        """d is (es, en) or a list of (trigger, es, en)."""
        eid = f"{self.ns}.{n}"
        o = [f"# {comment}"] if comment else []
        body = f"id = {eid} is_triggered_only = yes "
        if hidden:
            body += "hidden = yes "
        else:
            self.loc(eid + ".t", *t)
            body += f"title = {eid}.t "
            if isinstance(d, list):
                for i, (tr, es, en) in enumerate(d):
                    self.loc(f"{eid}.d{i}", es, en)
                    body += f"desc = {{ text = {eid}.d{i} trigger = {{ {tr} }} }} "
            else:
                self.loc(eid + ".d", *d)
                body += f"desc = {eid}.d "
            self.used.add(pic)
            body += f"picture = {pic} "
        if news:
            body += "major = yes "
        if trigger:
            body += f"trigger = {{ {trigger} }} "
        if imm:
            body += f"immediate = {{ {imm} }} "
        for i, op in enumerate(opts):
            k = f"{eid}.{'abcefgh'[i]}"     # no "d": that key is the description
            self.loc(k, *op["text"])
            body += f"option = {{ name = {k} "
            if op["trig"]:
                body += f"trigger = {{ {op['trig']} }} "
            if op["tt"]:
                self.loc(k.replace(".", "_") + "_tt", *op["tt"])
                body += f"custom_effect_tooltip = {k.replace('.', '_')}_tt "
            body += f"{op['eff']} ai_chance = {{ {op['ai']} }} }} "
        o.append(fmt(f"{'news_event' if news else 'country_event'} = {{ {body} }}"))
        self.events.append("\n".join(o))

    def write_events(self, name):
        (ROOT / f"events/{name}.txt").write_text(
            f"# Generated by herramientas/{self.script}. Do not edit by hand.\nadd_namespace = {self.ns}\n\n" + "\n\n".join(self.events) + "\n",
            encoding="utf-8", newline="\n")

    # ---- ideas ----
    def idea(self, iid, picture, mods, es, en, des, den, extra=""):
        self.used.add("GFX_idea_" + picture)
        self.loc(iid, es, en)
        self.loc(iid + "_desc", des, den)
        m = " ".join(f"{k} = {v}" for k, v in mods.items())
        self.ideas.append(f"{iid} = {{ picture = {picture} allowed = {{ always = no }} allowed_civil_war = {{ always = yes }} {extra} modifier = {{ {m} }} }}")

    def write_ideas(self, name):
        self.write(f"common/ideas/{name}.txt", "ideas = { country = { " + " ".join(self.ideas) + " } }")

    # ---- files ----
    def write(self, rel, text, head=""):
        """Formatted script file with one blank line between top-level blocks."""
        blocks, buf = [], []
        for ln in fmt(text).split("\n"):
            if ln and not ln.startswith(("\t", "}")) and buf and not buf[-1].startswith("#"):
                blocks.append("\n".join(buf))
                buf = []
            buf.append(ln)
        blocks.append("\n".join(buf))
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(f"# Generated by herramientas/{self.script}. Do not edit by hand.\n{head}" + "\n\n".join(blocks) + "\n",
                     encoding="utf-8", newline="\n")

    def check_sprites(self, extra=()):
        have = sprites()
        miss = sorted(x for x in self.used | set(extra) if x and x not in have)
        if miss:
            raise SystemExit("Sprites missing: " + ", ".join(miss))


def story(flag, start, end, cond, effect, every=41):
    """World monthly pass: one story, once. Historical: inside its real window. Dynamic: any month after `start`, 1 in `every`."""
    return f"""if = {{ limit = {{ NOT = {{ has_global_flag = {flag} }} date > {start} {cond} }}
        if = {{ limit = {{ {HIST} date < {end} }} set_global_flag = {flag} {effect} }}
        else_if = {{ limit = {{ {DYN} }} random_list = {{ {every - 1} = {{ }} 1 = {{ set_global_flag = {flag} {effect} }} }} }} }}"""


def money(b):
    return f"set_temp_variable = {{ treasury_change = {b} }} modify_treasury_effect = yes"


def influence(who, target, pct):
    """Influence of `who` (scope word) over `target` changes by pct."""
    return (f"set_temp_variable = {{ percent_change = {pct} }} set_temp_variable = {{ tag_index = {who}.id }} "
            f"set_temp_variable = {{ influence_target = {target}.id }} change_influence_percentage = yes")

#!/usr/bin/env python3
"""Pie "como se quita" en las descripciones de los espiritus malos de los ocho paises con arbol propio.

Lee ideas, arboles, eventos, decisiones y efectos ya generados, busca que quita, cambia o mejora cada
espiritu y agrega el pie al final de su _desc (es y en). Se puede correr muchas veces: primero quita el
pie anterior (marca MARK). Un generador de arbol lo borra: volver a correr despues.

Uso: python herramientas/pie_espiritus.py [--ver]   (--ver: solo la tabla, no escribe)
"""
import glob
import os
import re
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(os.path.dirname(ROOT), "Millennium-Dawn-2.0.3")
LANGS = ("spanish", "english")
COUNTRIES = [  # file name, idea prefix, history tag
	("argentina", "mdr_arg_", "ARG"), ("mexico", "mdr_mex_", "MEX"), ("mongolia", "mdr_mon_", "MON"),
	("pakistan", "mdr_pak_", "PAK"), ("taiwan", "mdr_twn_", "TAI"), ("sudafrica", "mdr_saf_", "SAF"),
	("vietnam", "mdr_vnm_", "VIE"), ("filipinas", "mdr_phi_", "PHI"),
	("generico", "mdr_gen_", "COL"),  # our branches of the generic tree
]
# Modifiers where a positive value is the bad one; in every other modifier the bad one is negative.
POSITIVE_IS_BAD = re.compile(r"cost|interest_rate|consumer_goods|energy_use|chip_consumption|pollution|training_time")
MARK = "\\n§W§!§W--------------§!\\n"  # literal \n inside the yml; the empty §W§! marks the footer as ours
MARK_RE = re.compile(re.escape(MARK) + r".*(?=\"[ \t]*\r?$)", re.M)
MAX_WAYS = 4

errors = []


def read(path):
	with open(path, encoding="utf-8-sig", newline="") as f:
		return f.read()


def files(pattern):
	return sorted(glob.glob(os.path.join(ROOT, pattern)))


# ---------------------------------------------------------------- Paradox script parser
TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|[{}]|[<>=]+|[^\s{}<>=#"]+|#[^\n]*')


def parse(text):
	"""List of (key, value) pairs; value is a string, a list (block) or None for bare words."""
	toks = [t for t in TOKEN.findall(text) if t[0] != "#"]
	pos = 0

	def block():
		nonlocal pos
		out = []
		while pos < len(toks):
			t = toks[pos]
			pos += 1
			if t == "}":
				return out
			if t == "{":
				out.append(("", block()))
			elif pos < len(toks) and toks[pos][0] in "<>=":
				pos += 1
				v = toks[pos]
				pos += 1
				out.append((t, block() if v == "{" else v))
			else:
				out.append((t, None))
		return out

	return block()


def get(block, key):
	for k, v in block:
		if k == key:
			return v
	return None


def has_key(block, keys):
	for k, v in block:
		if k in keys or (isinstance(v, list) and has_key(v, keys)):
			return True
	return False


# ---------------------------------------------------------------- localisation
def load_loc(folder, lang):
	loc = {}
	# plain files first, replace/ wins
	paths = glob.glob(os.path.join(folder, "localisation", lang, "**", "*.yml"), recursive=True)
	for p in sorted(paths, key=lambda p: ("replace" in p, p)):
		for m in re.finditer(r'^[ \t]+([\w.\-]+):\d*[ \t]*"(.*)"', read(p), re.M):
			loc[m[1]] = (m[2], p)
	return loc


LOC = {lang: load_loc(ROOT, lang) for lang in LANGS}


def need_loc(key, what):
	for lang in LANGS:
		if key not in LOC[lang]:
			errors.append(f"sin texto ({lang}): {key} [{what}]")


# ---------------------------------------------------------------- what each script block does
class Unit:
	"""One place that runs effects: a focus, event, decision, scripted effect or on_action."""

	def __init__(self, kind, uid, title=None):
		self.kind, self.id, self.title = kind, uid, title
		self.removes = {}  # idea -> [ideas added in the same branch, conditional]
		self.adds = {}  # idea -> set of days (0 = no time limit)
		self.calls = set()  # effects and events it runs
		self.options = 0
		self.option_removes = {}  # idea -> options that remove it


EFFECT_NAMES = set()


def words(value):
	return [k for k, v in value if v is None] if isinstance(value, list) else [value]


def walk(unit, block, cond, opt=None):
	removed, added = [], []
	for k, v in block:
		if k in ("limit", "trigger", "available", "visible", "ai_will_do", "ai_chance", "bypass", "allow_branch",
				"custom_effect_tooltip", "effect_tooltip"):
			continue
		if k in ("remove_ideas", "remove_idea"):
			removed += words(v)
		elif k in ("add_ideas", "add_idea"):
			for i in words(v):
				added.append(i)
				unit.adds.setdefault(i, set()).add(0)
		elif k == "add_timed_idea" and isinstance(v, list):
			i = get(v, "idea")
			added.append(i)
			d = str(get(v, "days") or 0)  # a variable counts as an unknown limit
			unit.adds.setdefault(i, set()).add(int(d) if d.isdigit() else -1)
		elif k == "swap_ideas" and isinstance(v, list):
			old, new = get(v, "remove_idea"), get(v, "add_idea")
			removed.append(old)
			added.append(new)
			unit.adds.setdefault(new, set()).add(0)
		elif k in ("country_event", "news_event"):
			unit.calls.add(("event", get(v, "id") if isinstance(v, list) else v))
		elif k in EFFECT_NAMES and v == "yes":
			unit.calls.add(("effect", k))
		elif isinstance(v, list):
			if k == "option":
				unit.options += 1
				walk(unit, v, cond, unit.options)
				continue
			c = cond
			if k in ("random", "random_list"):
				c = True
			elif k in ("if", "else_if", "else"):
				limit = get(v, "limit") or []
				# "if has_idea -> remove it" is not a real condition
				real = [x for x, _ in limit if x not in ("has_idea", "NOT", "OR")]
				c = cond or bool(real) or k != "if"
			sub_removed, sub_added = walk(unit, v, c, opt)
			added += sub_added
	for i in removed:
		repl = [a for a in added if a != i]
		old = unit.removes.get(i)
		if old is None:
			unit.removes[i] = [set(repl), cond]
		else:
			old[0] |= set(repl)
			old[1] = old[1] and cond
		if opt is not None:
			unit.option_removes.setdefault(i, set()).add(opt)
	return removed, added


# ---------------------------------------------------------------- load
IDEAS = {}  # idea -> (country, {modifier: value})
for country, prefix, tag in COUNTRIES:
	for path in files(f"common/ideas/mdr_{country}*.txt"):
		for _, cats in parse(read(path)):
			for _, ideas in cats:
				for name, body in ideas:
					if isinstance(body, list):
						mods = {}
						for k, v in get(body, "modifier") or []:
							try:
								mods[k] = float(v)
							except (TypeError, ValueError):
								pass
						IDEAS[name] = (country, mods)

SKIP = re.compile(r"mdr_2020|diag|week_pass")  # scenario setup and tests are not ways a player has
effect_blocks, event_blocks, other_units = {}, [], []
for path in files("common/scripted_effects/*.txt"):
	if not SKIP.search(os.path.basename(path)):
		for name, body in parse(read(path)):
			if isinstance(body, list):
				effect_blocks[name] = body
EFFECT_NAMES.update(effect_blocks)

units = {}
for name, body in effect_blocks.items():
	u = units[("effect", name)] = Unit("effect", name)
	walk(u, body, False)


def focuses(tree):
	for k, v in tree:
		if k in ("focus", "shared_focus", "joint_focus") and isinstance(v, list):
			yield v
		elif k == "focus_tree":
			yield from focuses(v)


PREREQ, EXCL = {}, {}
for country, prefix, tag in COUNTRIES:
	for f in focuses(parse(read(os.path.join(ROOT, f"common/national_focus/mdr_{country}.txt")))):
		fid = get(f, "id")
		u = units[("focus", fid)] = Unit("focus", fid)
		for part in ("completion_reward", "select_effect"):
			walk(u, get(f, part) or [], False)
		PREREQ[fid] = [[x for k, x in v if k == "focus"] for k, v in f if k == "prerequisite"]
		EXCL.setdefault(fid, set())
		for k, v in f:
			if k == "mutually_exclusive":
				for k2, x in v:
					if k2 == "focus":
						EXCL[fid].add(x)
						EXCL.setdefault(x, set()).add(fid)

for path in files("events/mdr_*.txt"):
	if SKIP.search(os.path.basename(path)):
		continue
	for k, v in parse(read(path)):
		if k in ("country_event", "news_event") and isinstance(v, list):
			eid = get(v, "id")
			title = get(v, "title")
			u = units[("event", eid)] = Unit("event", eid, title if isinstance(title, str) else f"{eid}.t")
			walk(u, v, False)

for path in files("common/decisions/*.txt"):
	if SKIP.search(os.path.basename(path)):
		continue
	text = read(path)
	if "mdr_" not in text:
		continue
	for _, cat in parse(text):
		if isinstance(cat, list):
			for name, body in cat:
				if isinstance(body, list):
					u = units[("decision", name)] = Unit("decision", name)
					for part in ("complete_effect", "remove_effect", "timeout_effect", "cancel_effect"):
						walk(u, get(body, part) or [], False)

for path in files("common/on_actions/mdr_*.txt"):
	if SKIP.search(os.path.basename(path)):
		continue
	for _, block in parse(read(path)):
		for name, body in block:
			u = units.setdefault(("auto", name), Unit("auto", name))
			walk(u, body, False)

# history: ideas given from the start (no time limit) count as sources, never as removers
history_adds = set()
for country, prefix, tag in COUNTRIES:
	for path in glob.glob(os.path.join(ROOT, "history", "countries", f"{tag} - *.txt")):
		history_adds.update(re.findall(r"\badd_ideas = (mdr_\w+)", read(path)))
for path in files("common/scripted_effects/mdr_2020_*.txt"):
	history_adds.update(re.findall(r"\badd_ideas = (mdr_\w+)", read(path)))

callers = {}
for key, u in units.items():
	for c in u.calls:
		callers.setdefault(c, []).append(key)


def sources(key, givers=(), seen=None):
	"""Player-visible units that end up running `key` (effects are followed up to their callers)."""
	seen = set() if seen is None else seen
	if key in seen:
		return []
	seen.add(key)
	kind = key[0]
	if kind in ("focus", "decision", "auto"):
		return [key]
	up = callers.get(key, [])
	if kind == "event":
		# name the focus or decision that fires it; otherwise the event itself
		found = []
		for k in up:
			found += sources(k, givers, seen)
		# a focus that gives the spirit is not the way out: name the later event instead
		named = [k for k in found if k[0] in ("focus", "decision") and k not in givers]
		return named or [key]
	found = []
	for k in up:
		found += sources(k, givers, seen)
	return found


# ---------------------------------------------------------------- focus logic
_required = {}


def required(fid):
	"""Focuses that are certainly completed before fid (itself included)."""
	if fid not in _required:
		_required[fid] = {fid}
		out = {fid}
		for group in PREREQ.get(fid, []):
			sets = [required(p) for p in group]
			if sets:
				out |= set.intersection(*sets)
		_required[fid] = out
	return _required[fid]


def incompatible(a, b):
	rb = required(b)
	return any(EXCL.get(x, set()) & rb for x in required(a))


def useless(remover, adders):
	"""The focus can never remove the spirit: excluded by, or always done before, every focus that gives it."""
	if remover[0] != "focus" or not adders or any(a[0] != "focus" for a in adders):
		return False
	r = remover[1]
	return all(a[1] != r and (incompatible(r, a[1]) or r in required(a[1])) for a in adders)


# ---------------------------------------------------------------- classify
def bad(mods):
	return {k: v for k, v in mods.items() if v and (v > 0) == bool(POSITIVE_IS_BAD.search(k))}


def change(old, new):
	"""How the replacement compares: 'gone', 'better', 'worse' or 'other'."""
	if new not in IDEAS:
		return "other"
	a, b = bad(IDEAS[old][1]), bad(IDEAS[new][1])
	if not b:
		return "gone"
	if set(b) <= set(a) and all(abs(b[k]) <= abs(a[k]) for k in b) and b != a:
		return "better"
	if set(a) <= set(b) and all(abs(a[k]) <= abs(b[k]) for k in a) and b != a:
		return "worse"
	return "other"


def same_family(a, b):
	return b.startswith(a + "_") or a.startswith(b + "_") or re.sub(r"_\d+$", "", a) == re.sub(r"_\d+$", "", b)


def adders_of(idea):
	"""(player-visible sources, set of day limits)."""
	who, days = [], set()
	for key, u in units.items():
		if idea in u.adds:
			days |= u.adds[idea]
			who += sources(key)
	if idea in history_adds:
		who.append(("history", idea))
		days.add(0)
	return sorted(set(who)), days


def ways_for(idea):
	"""{source: (effect on the spirit, replacement or None, conditional)}."""
	adders, _ = adders_of(idea)
	found, dead = {}, []
	for key, u in units.items():
		if idea not in u.removes:
			continue
		repl, cond = u.removes[idea]
		if idea in u.adds:
			continue  # removes and gives it back: a refresh
		if key[0] == "event" and u.options > 1 and len(u.option_removes.get(idea, ())) < u.options \
				and idea in u.option_removes:
			cond = True
		new, effect = None, "gone"
		ranked = sorted((r for r in repl if r in IDEAS), key=lambda r: (not same_family(idea, r), r))
		for r in ranked:
			how = change(idea, r)
			if how == "gone" and not same_family(idea, r):
				continue  # an unrelated bonus spirit given by the same step
			if not same_family(idea, r) and how == "other" and not set(bad(IDEAS[r][1])) & set(bad(IDEAS[idea][1])):
				continue  # an unrelated spirit with its own drawback
			new, effect = r, how
			break
		for src in sources(key, adders):
			if useless(src, adders):
				dead.append(src)
				continue
			prev = found.get(src)
			if prev is None or (prev[2] and not cond):
				found[src] = (effect, new, cond)
	return found, dead


# ---------------------------------------------------------------- text
T = {
	"spanish": {
		"focus": "el enfoque §Y{}§!", "decision": "la decisión §Y{}§!", "event": "el suceso «§Y{}§!»",
		"gone": "Se §Gquita§! con {}.", "better": "§GMejora§! con {}.", "worse": "§REmpeora§! con {}.",
		"other": "Se cambia por «§Y{n}§!» con {w}.",
		"or": " o ", "more": ", y otras",
		"may": " (según cómo resulte)",
		"only_time": "Vence solo {}.", "also_time": "Si no, vence solo {}.", "time_some": "Cuando llega con plazo, vence solo {}.",
		"auto": "Puede §Gquitarse§! solo con el paso del tiempo, si se cumplen las condiciones.",
		"d": "a los {} días", "m": "a los {} meses", "y": "a los {} años",
		"range": "entre {} y {}", "rd": "{} días", "rm": "{} meses", "ry": "{} años",
	},
	"english": {
		"focus": "the §Y{}§! focus", "decision": "the §Y{}§! decision", "event": "the \"§Y{}§!\" event",
		"gone": "§GRemoved§! by {}.", "better": "§GImproved§! by {}.", "worse": "§RWorsened§! by {}.",
		"other": "Replaced by \"§Y{n}§!\" through {w}.",
		"or": " or ", "more": ", among others",
		"may": " (depending on how it turns out)",
		"only_time": "Expires on its own {}.", "also_time": "Otherwise it expires on its own {}.",
		"time_some": "When it comes with a time limit, it expires on its own {}.",
		"auto": "It may be §GRemoved§! over time, if the conditions are met.",
		"d": "after {} days", "m": "after {} months", "y": "after {} years",
		"range": "between {} and {} after it starts", "rd": "{} days", "rm": "{} months", "ry": "{} years",
	},
}


def span(days):
	if days < 60:
		return "d", days
	if days < 720:
		return "m", round(days / 30.4)
	y = round(days / 365 * 2) / 2
	return "y", int(y) if y == int(y) else y


def duration(lang, days):
	t = T[lang]

	def fmt(prefix, d):
		unit, n = span(d)
		if lang == "spanish":
			n = str(n).replace(".", ",")
		return t[prefix + unit].format(n)

	lo, hi = min(days), max(days)
	if span(lo) == span(hi):
		return fmt("", lo)
	return t["range"].format(fmt("r", lo), fmt("r", hi))


def source_name(lang, src):
	kind, uid = src
	if kind == "focus":
		need_loc(uid, "enfoque")
		return T[lang]["focus"].format(f"${uid}$")
	if kind == "decision":
		need_loc(uid, "decisión")
		return T[lang]["decision"].format(f"${uid}$")
	title = units[src].title
	need_loc(title, "suceso")
	return T[lang]["event"].format(f"${title}$")


def footer(lang, idea, ways, days, adders):
	t = T[lang]
	timed = sorted(d for d in days if d > 0)
	lines = []
	named = {s: w for s, w in ways.items() if s[0] != "auto"}
	groups = {}
	order = {"gone": 0, "better": 1, "other": 2, "worse": 3}
	kinds = {"focus": 0, "decision": 1, "event": 2}
	ranked = sorted(named.items(), key=lambda x: (order[x[1][0]], x[1][2], kinds[x[0][0]], x[0][1]))
	for src, (effect, new, cond) in ranked[:MAX_WAYS]:
		groups.setdefault((effect, new if effect == "other" else None), []).append((src, cond))
	for i, ((effect, new), group) in enumerate(groups.items()):
		names = []
		for src, cond in group:
			name = source_name(lang, src) + (t["may"] if cond else "")
			if name not in names:
				names.append(name)
		text = t["or"].join(names) if len(names) < 3 else ", ".join(names[:-1]) + t["or"] + names[-1]
		if len(ranked) > MAX_WAYS and i == len(groups) - 1:
			text += t["more"]
		if effect == "other":
			need_loc(new, "espíritu")
			lines.append(t["other"].format(n=f"${new}$", w=text))
		else:
			lines.append(t[effect].format(text))
	if not named and any(s[0] == "auto" for s in ways):
		lines.append(t["auto"])
	if timed:
		key = "time_some" if 0 in days else ("also_time" if lines else "only_time")
		lines.append(t[key].format(duration(lang, timed)))
	return "\\n".join(lines)


# ---------------------------------------------------------------- run
def write(path, text):
	data = ("\ufeff" + text).encode("utf-8")
	for attempt in range(6):
		try:
			with open(path, "wb") as f:
				f.write(data)
			with open(path, "rb") as f:
				if f.read() == data:
					return
		except OSError:
			pass
		time.sleep(1 + attempt)
	errors.append(f"no se pudo escribir {path}")


def main():
	only_show = "--ver" in sys.argv
	sys.stdout.reconfigure(encoding="utf-8")
	feet = {lang: {} for lang in LANGS}
	report = []
	for idea, (country, mods) in IDEAS.items():
		negative = bad(mods)
		if not negative:
			continue
		adders, days = adders_of(idea)
		ways, dead = ways_for(idea)
		if not adders:
			report.append((country, idea, "nunca se entrega", "", dead))
			continue
		if not any(d > 0 for d in days) and not ways:
			report.append((country, idea, "SIN SALIDA", "", dead))
			continue
		for lang in LANGS:
			feet[lang][idea] = footer(lang, idea, ways, days, adders)
		how = [f"{s[1]}:{w[0]}" for s, w in sorted(ways.items())]
		how += [f"plazo {sorted(d for d in days if d)}"] if any(days) else []
		report.append((country, idea, ", ".join(how), feet["spanish"][idea], dead))

	# spirits of other mods (MD) that our country files remove: listed, not written
	foreign = {}
	for key, u in units.items():
		if key[0] in ("focus", "event"):
			for i in u.removes:
				if i not in IDEAS:
					foreign.setdefault(i, []).append(key[1])

	# every file of ours is cleaned first, so a spirit that stopped needing a footer loses it
	changed = 0
	for lang in LANGS:
		done = set()
		pending = {}
		for path in glob.glob(os.path.join(ROOT, "localisation", lang, "**", "mdr_*.yml"), recursive=True):
			raw = read(path)  # read right before writing: other sessions regenerate these files
			text = MARK_RE.sub("", raw) if "§W§!§W---" in raw else raw
			for idea, foot in feet[lang].items():
				m = re.search(rf'^([ \t]+{idea}_desc:\d*[ \t]*".*)("[ \t]*\r?)$', text, re.M)
				if m:
					text = text[:m.start()] + m[1] + MARK + foot + m[2] + text[m.end():]
					done.add(idea)
			if text != raw and not only_show:
				write(path, text)
				changed += 1
		for idea in feet[lang]:
			if idea not in done:
				errors.append(f"sin clave _desc ({lang}): {idea}")

	for country, _, _ in COUNTRIES:
		rows = [r for r in report if r[0] == country]
		total = sum(1 for i, (c, _) in IDEAS.items() if c == country)
		with_foot = sum(1 for r in rows if r[3])
		print(f"\n== {country}: {total} espíritus, {len(rows)} malos, {with_foot} con pie")
		for _, idea, how, foot, dead in rows:
			print(f"  {idea}  <- {how}")
			if foot:
				print(f"      {foot}")
			if dead:
				print(f"      (no sirven, excluidos o previos: {', '.join(sorted({d[1] for d in dead}))})")
	print(f"\nEspíritus ajenos que quitan nuestros árboles o eventos: {foreign or 'ninguno'}")
	print(f"Archivos escritos: {changed}; pies por idioma: {len(feet['spanish'])}")
	if errors:
		print("\nERRORES:")
		for e in sorted(set(errors)):
			print("  " + e)
		sys.exit(1)


main()

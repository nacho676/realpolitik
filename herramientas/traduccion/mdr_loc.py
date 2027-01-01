"""Shared code of the translation tools (respaldo.py, tanda.py, validar.py, grupos.py): files, groups, checks and progress.

Progress lives in herramientas/traduccion/estado/:
  hechas/<lang>/<file>.json   {key: hash of the English text it was translated from}  ("md:<hash>" = taken from Millennium Dawn)
  ingles.json                 hashes of the English texts at the last respaldo.py run (tells an old fallback from a hand translation)
  memoria_<lang>.json         exact matches from the game and MD translations
  tanda_<lang>_<group>.json   the batch a session is working on
"""
import collections
import contextlib
import functools
import hashlib
import json
import os
import re
import sys
import time
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LOC = ROOT / "localisation"
MDLOC = ROOT.parent / "Millennium-Dawn-2.0.3" / "localisation"
STATE = HERE / "estado"

TARGETS = ("russian", "simp_chinese", "french")
FALLBACK = TARGETS + ("german", "polish", "braz_por", "japanese", "korean")
SHORT = {"ru": "russian", "zh": "simp_chinese", "fr": "french"}
ABBR = {v: k for k, v in SHORT.items()}

# ---------------------------------------------------------------- groups
# Names are file names without the "mdr_" prefix and the "_l_<lang>.yml" ending. A new file not listed here goes to group i.
GROUPS = {
    "a": ("Organizaciones regionales y MERCOSUR", "orgs mercosur afu arl ase bri gcc sco summit alca"),
    "b": ("Economía, sociedad, clima, desastres y leyes",
          "debt contagion aid dotcom employment extraction hdi health covid strategic_laws resource_storage autoimport rare_project rare_techs "
          "uranium_techs research_fix research_slots tech_bonus tech_lines area phase2 phase3 phase5 phase6 phase7 reprisal scandal "
          "replace/replaced_from_vanilla_buildings"),
    "c": ("Programa espacial", "space_program space_colony space_techs space space_auto space_auto_all space_keyboard "
                              "replace/mdr_space_auto_all_replace"),
    "d": ("Diplomacia (ONU, sanciones, gas, refugiados, noticias)",
          "un posture sanctions swift gas refugees worldnews kaliningrad strait_pressure 911 usoe_capital kremlin balkans postwar partitions ea dsi"),
    "e": ("Guerra (munición, ultimátums, barcos, prisioneros, OTAN)",
          "ultimatum ult_demand hul ship_sale prisoners prisoners_rows art5 war_exhaustion nukes traffic ct_auto taiwan_war rally bomb"),
    "f": ("Inicio de 2020", "scenario_2020 2020_after 2020_economy 2020_road 2020_tension"),
    "g": ("Árbol genérico", "generico_focus generico_ramas generico_ideas_gen"),
    "h": ("Multinacionales", "mnc mnc_tab mnc_gen"),
    "i": ("Varios", "replace/mdr_replace l welcome ui map_modes ai ai_paths gov gore sports cores veterans mio plane_roles arctic_map "
                    "diagnostics diag_events diag_crisis diag_crisis2"),
}
# The eight focus trees are one group per country, without the focus descriptions: those are the group "desc", for later.
COUNTRIES = {"argentina": "Argentina", "mexico": "México", "mongolia": "Mongolia", "pakistan": "Pakistán", "taiwan": "Taiwán",
             "sudafrica": "Sudáfrica", "vietnam": "Vietnam", "filipinas": "Filipinas"}
for c, name in COUNTRIES.items():
    files = [c + s for s in ("", "_focus", "_ramas", "_ideas_gen")] + ([c + "_events"] if c == "mongolia" else [])
    GROUPS[c] = (f"Árbol de {name} (sin las descripciones de enfoques)", " ".join(files))
GROUPS["desc"] = ("Descripciones de enfoques de los ocho países (para más adelante)", "")


@functools.lru_cache(maxsize=None)
def focus_desc_keys():
    """Description keys of every focus of the eight country trees."""
    out = set()
    for c in COUNTRIES:
        tree = (ROOT / "common" / "national_focus" / f"mdr_{c}.txt").read_text(encoding="utf-8-sig")
        ids = re.findall(r"\b(?:shared_focus|focus|joint_focus)\s*=\s*\{\s*id\s*=\s*(\w+)", re.sub(r"#[^\n]*", "", tree))
        if not ids:
            sys.exit(f"ERROR: no focus ids in mdr_{c}.txt")
        out.update(i + "_desc" for i in ids)
    return frozenset(out)


def in_group(group, key):
    """Groups are lists of files, except that the country groups and "desc" share theirs and split them by key."""
    if group == "desc":
        return key in focus_desc_keys()
    return group not in COUNTRIES or key not in focus_desc_keys()


def is_names(rel):
    """Design names: model codes, copied as they are."""
    return "design_names" in rel


# Written for every language by another tool (radio.py), so translators never see them
GENERATED = ("mdr_radio",)


def english_files():
    """Relative names ("mdr_afu", "replace/mdr_replace") of our English files, design names included."""
    out = []
    for p in sorted(LOC.glob("english/*.yml")) + sorted(LOC.glob("english/replace/*.yml")):
        sub = "replace/" if p.parent.name == "replace" else ""
        rel = sub + p.name[: -len("_l_english.yml")]
        if rel not in GENERATED:
            out.append(rel)
    return out


def path(lang, rel):
    return LOC / lang / f"{rel}_l_{lang}.yml"


def md_path(lang, rel):
    return MDLOC / lang / f"{rel}_l_{lang}.yml"


def group_files():
    """{group: [rel]} covering every English file (design names excluded) once; "desc" repeats the country files."""
    files = [f for f in english_files() if not is_names(f)]
    by_short = {}
    for f in files:
        sub, _, name = f.rpartition("/")
        if name.startswith("mdr_") and not (sub and name in ("mdr_replace", "mdr_space_auto_all_replace")):
            name = name[4:]
        by_short[(sub + "/" if sub else "") + name] = f
    out, used = {g: [] for g in GROUPS}, set()
    for g, (_, names) in GROUPS.items():
        for n in names.split():
            f = by_short.get(n)
            if f is None:
                continue
            if f in used:
                sys.exit(f"ERROR: {f} is in two groups")
            used.add(f)
            out[g].append(f)
    out["i"] += [f for f in files if f not in used]
    out["desc"] = [f for c in COUNTRIES for f in out[c]]
    return out


# ---------------------------------------------------------------- yml
LINE = re.compile(r'^(\s*([^\s#:"]+):\d*\s*")(.*)("[^"]*)$', re.S)
HEADER = re.compile(r"^\s*l_\w+:")


def read_lines(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return f.read().splitlines(keepends=True)


def parse_line(line):
    body = line.rstrip("\r\n")
    if body.lstrip().startswith("#"):
        return None
    return LINE.match(body)


def values(p):
    """{key: raw value} of a file, {} if it does not exist."""
    out = {}
    if p.exists():
        for l in read_lines(p):
            m = parse_line(l)
            if m:
                out[m.group(2)] = m.group(3)
    return out


def set_value(line, value):
    body = line.rstrip("\r\n")
    m = LINE.match(body)
    return m.group(1) + value + m.group(4) + line[len(body):]


def atomic_write(p, text, encoding):
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    with open(tmp, "w", encoding=encoding, newline="") as f:
        f.write(text)
    for attempt in range(40):  # OneDrive or a reader can hold the target for a moment
        try:
            os.replace(tmp, p)
            return
        except PermissionError:
            time.sleep(0.25)
    os.replace(tmp, p)


def write_lines(p, lines):
    """Writes a .yml with BOM, only if it changed. Returns True if written."""
    text = "".join(lines)
    if p.exists():
        with open(p, encoding="utf-8", newline="") as f:
            if f.read() == "\ufeff" + text:
                return False
    atomic_write(p, text, "utf-8-sig")
    return True


def read_json(p, default):
    if not p.exists():
        return default
    return json.loads(p.read_text(encoding="utf-8"))


def write_json(p, data):
    atomic_write(p, json.dumps(data, ensure_ascii=False, indent=0, sort_keys=True) + "\n", "utf-8")


def done_path(lang, rel):
    return STATE / "hechas" / lang / (rel.replace("/", "__") + ".json")


def h(text):
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:10]


@contextlib.contextmanager
def lock(lang):
    """One writer per language at a time (up to three sessions share this folder)."""
    STATE.mkdir(parents=True, exist_ok=True)
    p = STATE / f"lock_{lang}"
    start = time.time()
    while True:
        try:
            os.close(os.open(p, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
            break
        except (FileExistsError, PermissionError):
            try:
                if time.time() - p.stat().st_mtime > 300:
                    p.unlink()
                    continue
            except OSError:
                pass
            if time.time() - start > 120:
                sys.exit(f"ERROR: {p} is locked. If no other tool is running, delete it.")
            time.sleep(0.3)
    try:
        yield
    finally:
        with contextlib.suppress(OSError):
            p.unlink()


# ---------------------------------------------------------------- checks
SEC = re.compile(r"§.")
VAR = re.compile(r"\$[A-Za-z_][^$\s]*\$")
BR = re.compile(r"\[[^\[\]]*\]")
PND = re.compile(r"£[A-Za-z0-9_]+(?:\|\d+)?£?")
AT = re.compile(r"@[A-Z][A-Z0-9]{2}(?![A-Za-z])")
ESC = re.compile(r"\\.")
BAREQUOTE = re.compile(r'(?<!\\)"')
SCRIPTS = {"russian": {"LATIN", "CYRILLIC"}, "simp_chinese": {"LATIN", "CJK", "FULLWIDTH", "IDEOGRAPHIC"}, "french": {"LATIN"}}
OWN = {"russian": re.compile(r"[\u0400-\u04FF]"), "simp_chinese": re.compile(r"[\u3400-\u9fff]")}
MIN_RATIO = {"russian": 0.55, "simp_chinese": 0.18, "french": 0.6}


def strip_codes(s):
    for r in (SEC, VAR, BR, PND, AT, ESC):
        s = r.sub(" ", s)
    return s


VARS = re.compile("|".join(r.pattern for r in (VAR, BR, PND, AT)))


def shape(en):
    """Texts with the same shape differ only in their variables, so one translation serves them all."""
    return VARS.sub("\x00", en)


def same_but_codes(rep, other):
    """{code in rep: code in other} when a translation of rep can be turned into one of other, else None."""
    if shape(rep) != shape(other):
        return None
    swap = {}
    for a, b in zip(VARS.findall(rep), VARS.findall(other)):
        if swap.setdefault(a, b) != b:
            return None
    return swap


def expand(translations, texts):
    """{english: translation} for every text in texts that is in translations or differs from one only in variables."""
    by_shape = collections.defaultdict(list)
    for en in translations:
        by_shape[shape(en)].append(en)
    out = {}
    for en in texts:
        if en in translations:
            out[en] = translations[en]
            continue
        for rep in by_shape.get(shape(en), ()):
            swap = same_but_codes(rep, en)
            if swap is not None:
                out[en] = VARS.sub(lambda m: swap.get(m.group(), m.group()), translations[rep])
                break
    return out


def representatives(texts):
    """One text for each set that shares a translation, in order."""
    by_shape, out = collections.defaultdict(list), []
    for en in texts:
        reps = by_shape[shape(en)]
        if not any(same_but_codes(rep, en) is not None for rep in reps):
            reps.append(en)
            out.append(en)
    return out


def codes(s):
    c = collections.Counter()
    for r in (SEC, VAR, BR, PND, AT):
        c.update(r.findall(s))
    c.update(e for e in ESC.findall(s) if e != '\\"')
    return c


def needs_translation(en):
    """False for texts that are only codes, numbers, punctuation, a single capital letter (keyboard keys) or an id (GFX_...)."""
    s = strip_codes(en).strip()
    if re.fullmatch(r"[A-Za-z0-9]*_\w+", s):
        return False
    return any(ch.isalpha() for ch in s) and not (len(s) == 1 and s.isupper())


def numbers(s):
    s = re.sub(r"(?<=\d)[.,\u00a0\u202f](?=\d)", "", s)
    s = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", "", s)
    return set(re.findall(r"\d+", s))


def fit_spaces(en, tr):
    """Texts glued by the game keep the leading and trailing spaces of the English one."""
    lead = en[: len(en) - len(en.lstrip(" "))]
    trail = en[len(en.rstrip(" ")):]
    return lead + tr.strip(" ") + trail


def check(en, tr, lang, skip_numbers=False):
    """List of problems (in Spanish, the translator sessions read them). Empty = good."""
    bad = []
    if not tr.strip():
        return ["vacía"]
    if "\n" in tr or "\r" in tr or "\t" in tr:
        bad.append("tiene un salto de línea o tabulación reales: usar \\n")
    if "\ufffd" in tr:
        bad.append("caracteres rotos (codificación)")
    a, b = codes(en), codes(tr)
    if a != b:
        lost, extra = list((a - b).elements())[:4], list((b - a).elements())[:4]
        bad.append("códigos distintos" + (f", faltan {' '.join(lost)}" if lost else "") + (f", sobran {' '.join(extra)}" if extra else ""))
    if len(BAREQUOTE.findall(tr)) > len(BAREQUOTE.findall(en)) or tr.count('\\"') > en.count('\\"'):
        bad.append('comillas rectas de más: usar « » (ru, fr) o “ ” (zh)')
    for m in PND.finditer(tr):
        if not m.group().endswith("£") and tr[m.end(): m.end() + 1].isalpha():
            bad.append(f"falta un espacio después de {m.group()}")
            break
    plain_en, plain = strip_codes(en), strip_codes(tr)
    if lang in SCRIPTS:
        for ch in plain:
            if ch.isalpha() and ch not in en:
                script = unicodedata.name(ch, "?").split()[0]
                if script not in SCRIPTS[lang] and ch not in "ºªµ":
                    bad.append(f"carácter de otro idioma: {ch} ({script})")
                    break
        if lang == "russian":
            for w in re.findall(r"[A-Za-z\u0400-\u04FF]+", plain):
                if re.search(r"[A-Za-z]", w) and re.search(r"[\u0400-\u04FF]", w):
                    bad.append(f"palabra con letras latinas y cirílicas mezcladas: {w}")
                    break
        words = re.findall(r"[A-Za-z]{2,}", plain_en)
        if words:
            if lang in OWN:
                if not OWN[lang].search(plain):
                    bad.append("quedó sin traducir (si es un nombre propio que no cambia, responder =)")
                elif re.search(r"(?:\b[a-z]{2,}\b[ ,]+){4}\b[a-z]{2,}\b", plain):
                    bad.append("quedó un tramo en inglés")
            elif tr.strip() == en.strip() and len(words) >= 3:
                bad.append("quedó sin traducir (si es un nombre propio que no cambia, responder =)")
        if len(plain_en) > 80 and len(plain) < MIN_RATIO[lang] * len(plain_en):
            bad.append("demasiado corta: ¿falta una parte del texto?")
    if not skip_numbers:
        kept = re.sub(r"\d[\d.,]*(?=\s*(?:million|billion|trillion|thousand|bn\b|st\b|nd\b|rd\b|th\b))", " ", plain_en, flags=re.I)
        lost = numbers(kept) - numbers(plain)
        if lost:
            bad.append(f"faltan números: {' '.join(sorted(lost))} (si es a propósito, poner ! después del número de línea)")
    return bad


def utf8_console():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")

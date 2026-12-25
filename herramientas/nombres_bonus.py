"""Los bonus de investigacion de los arboles propios llevan de nombre el id del enfoque que los da, como en MD: asi la pantalla de investigacion
muestra el titulo del enfoque y no una clave cruda (mdr_pak_krl). Tambien pone el freno de quiebra de MD: la IA no elige un enfoque que gasta tesoro mientras corre la mision
bankruptcy_incoming_collapse (solo en ai_will_do: el jugador puede elegirlo igual). Correrlo despues de regenerar un arbol; se puede repetir."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOC = set()
for f in (ROOT / "localisation/english").rglob("*.yml"):
    LOC |= set(re.findall(r"(?m)^\s*([\w.]+):", f.read_text(encoding="utf-8-sig")))
GUARD = "modifier = { factor = 0 has_active_mission = bankruptcy_incoming_collapse }"
SPENDS = re.compile(r"treasury_change = (?:-|\{[^}]*multiply = -)")


def guard(text):
    """Adds GUARD as the last line of ai_will_do in every focus whose reward spends treasury. Safe to repeat."""
    parts, n = re.split(r"(?m)^(?=\t(?:shared_)?focus = \{)", text), 0
    for k, b in enumerate(parts[1:], 1):
        a = b.find("\t\tai_will_do = {")
        if a < 0 or "bankruptcy_incoming_collapse" in b or not SPENDS.search(b): continue
        i = b.index("{", a); depth = 0
        for j in range(i, len(b)):
            depth += (b[j] == "{") - (b[j] == "}")
            if not depth: break
        body = b[i + 1:j]; assert "#" not in body.split("\n")[-1], b[:60]
        body = "\n" + "\t\t\t" + body.strip() if "\n" not in body else body.rstrip()
        parts[k] = b[:i + 1] + body + "\n\t\t\t" + GUARD + "\n\t\t" + b[j:]; n += 1
    return "".join(parts), n


total = guards = 0
for f in sorted((ROOT / "common/national_focus").glob("mdr_*.txt")):
    t, now, out = f.read_text(encoding="utf-8"), None, []
    for line in t.split("\n"):
        m = re.match(r"\t\tid = (\w+)", line)
        if m: now = m[1]
        m = re.search(r"add_tech_bonus = \{ name = (\w+)", line)
        if m and m[1] not in LOC and now in LOC:
            line = line.replace(m[0], f"add_tech_bonus = {{ name = {now}"); total += 1
        out.append(line)
    new, n = guard("\n".join(out)); guards += n
    if new != t: f.write_text(new, encoding="utf-8", newline="\n")
print(total, "nombres de bonus corregidos;", guards, "frenos de quiebra puestos")

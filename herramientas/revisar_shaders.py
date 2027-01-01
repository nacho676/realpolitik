"""Compila los shaders del mod sin abrir el juego en OpenGL (GLSL 1.20), DirectX 11 y DirectX 9, con el globo encendido y apagado.

    python herramientas/revisar_shaders.py                   todo (un minuto largo); correrlo antes de publicar
    python herramientas/revisar_shaders.py pdxmap sky        solo esos shaders
    python herramientas/revisar_shaders.py --base COMMIT     ademas compara el resultado de DirectX con el de ese commit

Cada archivo sale de donde lo toma el juego: el mod, si no Millennium Dawn, si no el juego base. Solo Windows: usa la
placa de video para OpenGL (tambien con el armado que usa el juego en placas Intel), d3dcompiler_47.dll para DirectX 11 y
d3dx9_43.dll para DirectX 9. No escribe nada.
"""
import ctypes as C
import ctypes.wintypes as W
import hashlib
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(os.path.dirname(ROOT), "Millennium-Dawn-2.0.3", "gfx", "FX")
GAME = os.environ.get("HOI4_DIR", r"C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV") + r"\gfx\FX"
ENGINE_DEFINES = {"restorescene.shader": ["HDR", "COLOR_LUT"]}  # the ones hoi4.exe adds by itself with every effect on


# ---- reading the game's files
def read(name, base=None):
    if base:
        r = subprocess.run(["git", "-C", ROOT, "show", f"{base}:gfx/FX/{name}"], capture_output=True)
        if r.returncode == 0:
            return r.stdout.decode("latin1").replace("\r", "")
    for d in ([] if base else [os.path.join(ROOT, "gfx", "FX")]) + [MD, GAME]:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return open(p, encoding="latin1", newline="").read().replace("\r", "")
    raise FileNotFoundError(name)


def parse(text):
    """Code blocks, samplers, constant buffers, structs and effects. Outside [[ ]] a # starts a comment."""
    out = {"code": [], "samplers": [], "cb": [], "structs": [], "effects": [], "includes": []}
    bodies = []

    def keep(m):
        bodies.append(m[1])
        return f"[[{len(bodies) - 1}]]"

    t = re.sub(r"\[\[(.*?)\]\]", keep, text, flags=re.S)
    t = re.sub(r"(#|//).*", "", t)
    m = re.search(r"Includes\s*=\s*\{(.*?)\}", t, re.S)
    out["includes"] = re.findall(r'"([^"]+)"', m[1]) if m else []
    stage, depth = None, 0
    for m in re.finditer(r"\{|\}|\b(PixelShader|VertexShader)\s*=\s*(?=\{)|(?:MainCode\s+(\w+)|\bCode)\s*(?:ConstantBuffers[^\[]*)?\[\[(\d+)\]\]"
                         r"|Samplers\s*=\s*(?=\{)|ConstantBuffer\(\s*(\d+\s*,\s*\d+)\s*\)\s*\{([^}]*)\}"
                         r"|VertexStruct\s+(\w+)\s*\{([^}]*)\}|Effect\s+(\w+)\s*\{((?:[^{}]|\{[^{}]*\})*)\}", t):
        s = m[0]
        if s == "{":
            depth += 1
        elif s == "}":
            depth -= 1
            if depth == 0:
                stage = None
        elif m[1]:
            stage = "p" if m[1] == "PixelShader" else "v"
        elif m[3]:
            out["code"].append((m[2], stage, bodies[int(m[3])]))
        elif m[4]:
            i, reg = re.findall(r"\d+", m[4])
            out["cb"].append((i, stage, m[5], int(reg)))
        elif m[6]:
            out["structs"].append((m[6], stage, m[7].replace("@", "#")))
        elif m[8]:
            d = re.search(r"Defines\s*=\s*\{([^}]*)\}", m[9])
            sh = {k: re.search(k + r'\s*=\s*"(\w+)"', m[9]) for k in ("VertexShader", "PixelShader")}
            out["effects"].append((m[8], sh["VertexShader"][1], sh["PixelShader"][1], re.findall(r'"(\w+)"', d[1]) if d else []))
        else:
            b = re.match(r"\{((?:[^{}]|\{[^{}]*\})*)\}", t[m.end():])[1]
            for n, body in re.findall(r"(\w+)\s*=\s*\{([^}]*)\}", b):
                out["samplers"].append((n, int(re.search(r"Index\s*=\s*(\d+)", body)[1]), '"Cube"' in body))
    return out


def fields(struct):
    """(type, name, semantic) of each field, and the preprocessor lines in between."""
    for line in struct.split("\n"):
        line = line.strip()
        if line.startswith("#"):
            yield line, None, None
        elif m := re.match(r"(\w+)\s+(\w+)\s*:\s*(\w+)", line):
            yield m[1], m[2], m[3]


def registers(body, reg):
    """DirectX 9 has no constant buffers: each value gets a register, and small ones share one."""
    s, used, last = "", 4, ""
    reg -= 1
    for v in body.split(";"):
        if not v.strip():
            continue
        kind, name = v.split()[:2]
        n = re.match(r"(\w+)\[(\d+)\]", name)
        wide = {"float4x4": 16, "float3": 3, "float2": 2, "float": 1}.get(kind, 4)
        if n or wide >= 4:
            s += f"{kind} {name} : register(c{reg + 1});\n"
            reg += wide // 4 * (int(n[2]) if n else 1) if wide >= 4 else int(n[2])
            used = 4
            continue
        if used + wide > 4:
            reg, used, last = reg + 1, 0, f"MDR_BATCH_{reg + 1}_{name}"
            s += f"float4 {last} : register(c{reg});\n"
        s += f"#define {name} {last}.{'xyzw'[used:used + wide]}\n"
        used += wide
    return s


# ---- putting one shader together as the engine does (checked against shadercache/*.scache)
def build(name, main, stage, defines, api, globe, base=None):
    text = read(name, base)
    me = parse(text)
    parts = []
    for inc in me["includes"]:
        x = read(inc, base)
        if inc == "constants.fxh" and globe is not None:
            x = re.sub(r"(MDR_GLOBE_ON = )[01]\.0f", r"\g<1>%d.0f" % globe, x)
        parts.append(parse(x))
    parts.append(me)
    with open(os.path.join(ROOT, "map", "provinces.bmp"), "rb") as f:
        bmp = f.read(26)
    size = [int.from_bytes(bmp[i:i + 4], "little") for i in (18, 22)]
    gl = api in ("gl", "intel")
    s = "#version 120\n" + ("#define NO_SHADER_TEXTURE_LOD\n" if api == "intel" else "#extension GL_ARB_shader_texture_lod : enable\n") if gl else ""
    s += "#define PIXEL_SHADER\n" if stage == "p" else "#define VERTEX_SHADER\n"
    s += f"#define MAP_SIZE_X {size[0]}.000\n#define MAP_SIZE_Y {size[1]}.000\n#define GRADIENT_BORDERS\n"
    s += "".join(f"#define {d} 1.000\n" for d in ("MAP_POW2_X", "MAP_POW2_Y", "FOW_POW2_X", "FOW_POW2_Y"))
    s += "".join(f"#define {d}\n" for d in defines)
    s += "#define PDX_OPENGL 1\n#define uint4 ivec4\n" if gl else ""
    s += open(os.path.join(GAME, "defines_glsl.fxh" if gl else "defines_hlsl.fxh" if api == "dx9" else "defines_hlsl_dx11.fxh"), encoding="latin1").read().replace("\r", "") + "\n"
    mine = [x for p in parts for x in p["samplers"]]
    if gl:
        s += "".join(f"uniform sampler{'Cube' if cube else '2D'} {n};\n" for n, _, cube in mine)
    elif stage == "p":
        for n, i, cube in mine:
            k = "Cube" if cube else "2D"
            if api == "dx9":
                s += f"sampler{k.upper()} {n} : register(s{i});\n"
                continue
            s += f"Texture{k} {n}_Texture : register(t{i});\nSamplerState {n}_Sampler : register(s{i});\n#define {n} CreateSampler{k}({n}_Texture, {n}_Sampler)\n"
    for p in parts:
        for i, st, body, reg in p["cb"]:
            if st in (None, stage) and api == "dx9":
                s += registers(body, reg)
            elif st in (None, stage):
                s += "".join(f"uniform {' '.join(x.split())};\n" for x in body.split(";") if x.strip()) if gl else f"cbuffer dx11_cb{i} : register(b{i})\n{{{body}}}\n"
    structs = {}
    for p in parts:
        for n, _, body in p["structs"]:
            structs[n] = list(fields(body))
            s += f"struct {n}\n{{\n" + "".join(f"\t{a} {b}{'' if gl else ' : ' + c};\n" if b else a + "\n" for a, b, c in structs[n]) + "};\n"
    for p in parts:
        s += "".join(c for n, st, c in p["code"] if not n and st in (None, stage))
    code = next(c for n, st, c in me["code"] if n == main and st == stage)
    if not gl:
        return s + code
    # OpenGL: main() gets and gives structs, so the engine wraps it with attributes and varyings.
    m = re.search(r"(\w+)\s+main\s*\(\s*(?:const\s+)?(?:in\s+)?(\w+)\s+(\w+)\s*\)\s*(?::\s*\w+)?", code)
    s += code[:m.start()] + f"{m[1]} glsl_main( {m[2]} {m[3]} )" + code[m.end():]

    def io(word, prefix, struct, line):
        decl = body = ""
        for a, b, c in structs[struct]:
            if b is None:
                decl, body = decl + a + "\n", body + a + "\n"
                continue
            n = re.sub(r"\D", "", a) or "1"
            if not (c == "PDX_POSITION" and word == "varying"):
                decl += f"{word} {'float' if n == '1' else 'vec' + n} {prefix}{c};\n"
            body += line(a, b, c) + "\n"
        return decl, body

    if stage == "v":
        d1, b1 = io("attribute", "a_", m[2], lambda a, b, c: f"I.{b} = {a}( a_{c} );")
        d2, b2 = io("varying", "v_", m[1], lambda a, b, c: f"gl_Position = O.{b};" if c == "PDX_POSITION" else f"v_{c} = O.{b};")
        return s + f"\n{d1}{d2}void main()\n{{\n{m[2]} I;\n{b1}{m[1]} O = glsl_main( I );\n{b2}}}\n"
    d, b = io("varying", "v_", m[2], lambda a, b, c: f"I.{b} = gl_FragCoord;" if c == "PDX_POSITION" else f"I.{b} = v_{c};")
    return s + f"\n{d}void main()\n{{\n{m[2]} I;\n{b}gl_FragColor = glsl_main( I );\n}}\n"


# ---- compilers
class OpenGL:
    def __init__(self):
        class Pfd(C.Structure):
            _fields_ = [("size", W.WORD), ("version", W.WORD), ("flags", W.DWORD), ("type", C.c_ubyte), ("bits", C.c_ubyte), ("rest", C.c_ubyte * 28)]
        u, g, self.gl = C.WinDLL("user32"), C.WinDLL("gdi32"), C.WinDLL("opengl32")
        u.CreateWindowExW.restype = W.HWND
        u.CreateWindowExW.argtypes = [W.DWORD, W.LPCWSTR, W.LPCWSTR, W.DWORD] + [C.c_int] * 4 + [C.c_void_p] * 4
        u.GetDC.restype, u.GetDC.argtypes = C.c_void_p, [W.HWND]
        g.ChoosePixelFormat.argtypes, g.SetPixelFormat.argtypes = [C.c_void_p] * 2, [C.c_void_p, C.c_int, C.c_void_p]
        self.gl.wglCreateContext.restype, self.gl.wglCreateContext.argtypes = C.c_void_p, [C.c_void_p]
        self.gl.wglMakeCurrent.argtypes = [C.c_void_p] * 2
        self.gl.wglGetProcAddress.restype, self.gl.glGetString.restype = C.c_void_p, C.c_char_p
        dc = u.GetDC(u.CreateWindowExW(0, "STATIC", "mdr", 0, 0, 0, 8, 8, None, None, None, None))
        p = Pfd(size=C.sizeof(Pfd), version=1, flags=0x25, bits=32)
        g.SetPixelFormat(dc, g.ChoosePixelFormat(dc, C.byref(p)), C.byref(p))
        self.gl.wglMakeCurrent(dc, self.gl.wglCreateContext(dc))
        self.name = (self.gl.glGetString(0x1F01) or b"sin contexto").decode()

    def call(self, name, res, *args):
        types = [C.c_uint if isinstance(a, int) else C.c_void_p for a in args]
        return C.WINFUNCTYPE(res, *types)(self.gl.wglGetProcAddress(name.encode()))(*[a if isinstance(a, int) else C.cast(a, C.c_void_p) for a in args])

    def status(self, kind, what, obj):
        ok, log = C.c_int(), C.create_string_buffer(8192)
        self.call(f"glGet{kind}iv", None, obj, what, C.pointer(ok))
        self.call(f"glGet{kind}InfoLog", None, obj, 8191, C.pointer(C.c_int()), log)
        return "" if ok.value else "; ".join(log.value.decode("latin1").split("\n")[:2]) or "error sin texto"

    def compile(self, src, stage):
        sh = self.call("glCreateShader", C.c_uint, 0x8B30 if stage == "p" else 0x8B31)
        buf = C.c_char_p(src.encode("latin1"))
        size = C.c_int(len(src))
        self.call("glShaderSource", None, sh, 1, C.pointer(buf), C.pointer(size))
        self.call("glCompileShader", None, sh)
        return sh, self.status("Shader", 0x8B81, sh)

    def link(self, a, b):
        pr = self.call("glCreateProgram", C.c_uint)
        for x in (a, b):
            self.call("glAttachShader", None, pr, x)
        self.call("glLinkProgram", None, pr)
        return self.status("Program", 0x8B82, pr)


def blob(b):
    vt = C.cast(C.cast(b, C.POINTER(C.c_void_p))[0], C.POINTER(C.c_void_p))
    return C.string_at(C.WINFUNCTYPE(C.c_void_p, C.c_void_p)(vt[3])(b), C.WINFUNCTYPE(C.c_size_t, C.c_void_p)(vt[4])(b))


def directx(src, stage):
    d, o, e = C.WinDLL("d3dcompiler_47.dll"), C.c_void_p(), C.c_void_p()
    raw = src.encode("latin1")
    h = d.D3DCompile(raw, C.c_size_t(len(raw)), None, None, None, b"main", b"ps_5_0" if stage == "p" else b"vs_5_0", 0, 0, C.byref(o), C.byref(e))
    return ("", hashlib.md5(blob(o)).hexdigest()) if h == 0 else (blob(e).decode("latin1").split("\n")[0], None)


def directx9(src, stage):
    d, o, e = C.WinDLL("d3dx9_43.dll"), C.c_void_p(), C.c_void_p()  # the compiler hoi4.exe loads
    raw = src.encode("latin1")
    h = d.D3DXCompileShader(raw, C.c_uint(len(raw)), None, None, b"main", b"ps_3_0" if stage == "p" else b"vs_3_0", C.c_uint(0), C.byref(o), C.byref(e), None)
    if h == 0:
        return ""
    return next((x for x in blob(e).decode("latin1").split("\n") if "error" in x), "error") if e else "error sin texto"


# ---- one file per process: a driver that crashes only takes that one down
def check(name, base):
    me, gl = parse(read(name)), OpenGL()
    done, n = {}, {"gl": 0, "dx": 0, "link": 0, "igual": 0, "juego": 0, "in": 0, "d9": 0}

    def once(kind, src, run):
        k = (kind, src)
        if k not in done:
            done[k] = run()
            n[kind[:2]] += 1
        return done[k]

    def report(what, main, st, defs, api, err):
        # Some old effects are already broken in the game's own files and nothing uses them: not our error.
        try:
            src = build(name, main, st, defs, api, None, "juego")
            if (gl.compile(src, st)[1] if api in ("gl", "intel") else directx9(src, st) if api == "dx9" else directx(src, st)[0]):
                n["juego"] += 1
                return
        except (FileNotFoundError, StopIteration):
            pass
        print(f"FALLA {what} {main}: {err}")

    has_globe = "constants.fxh" in me["includes"]
    for eff, vs, ps, defs in me["effects"]:
        for extra in ([], ENGINE_DEFINES.get(name, [])) if name in ENGINE_DEFINES else ([],):
            for globe in (1, 0) if has_globe else (None,):
                where = f"{name} {eff}{' globo ' + ('encendido' if globe else 'apagado') if has_globe else ''}"
                got = []
                for main, st in ((vs, "v"), (ps, "p")):
                    src = build(name, main, st, defs + extra, "gl", globe)
                    sh, err = once("gl" + st, src, lambda: gl.compile(src, st))
                    got.append(None if err else sh)
                    if err:
                        report(f"OpenGL  {where}", main, st, defs + extra, "gl", err)
                    else:
                        src = build(name, main, st, defs + extra, "intel", globe)
                        err = once("in" + st, src, lambda: gl.compile(src, st))[1]
                        if err:
                            report(f"OpenGL Intel {where}", main, st, defs + extra, "intel", err)
                    src = build(name, main, st, defs + extra, "dx", globe)
                    err, code = once("dx" + st, src, lambda: directx(src, st))
                    if err:
                        report(f"DirectX {where}", main, st, defs + extra, "dx", err)
                    else:
                        src9 = build(name, main, st, defs + extra, "dx9", globe)
                        err = once("d9" + st, src9, lambda: directx9(src9, st))
                        if err:
                            report(f"DirectX 9 {where}", main, st, defs + extra, "dx9", err)
                    if base and code:
                        old = build(name, main, st, defs + extra, "dx", globe, base)
                        _, was = (err, code) if old == src else done.setdefault(("old", old), None) or done.update({("old", old): directx(old, st)}) or done["old", old]
                        if was == code:
                            n["igual"] += 1
                        else:
                            print(f"DISTINTO DirectX {where} {main}: cambia respecto de {base}")
                if None not in got:
                    err = gl.link(*got)
                    n["link"] += 1
                    if err:
                        print(f"FALLA OpenGL  {where} (union): {err}")
    print(f"TOTAL {n['gl']} {n['link']} {n['dx']} {n['igual']} {n['juego']} {n['in']} {n['d9']} {gl.name}")


def main():
    args = sys.argv[1:]
    base = None
    if "--base" in args:
        i = args.index("--base")
        base = args[i + 1]
        del args[i:i + 2]
    if args[:1] == ["--uno"]:
        return check(args[1], base)
    if args:
        names = [a if a.endswith(".shader") else a + ".shader" for a in args]
    else:  # ours, and the ones of Millennium Dawn and the game that read our .fxh files
        ours = {f for f in os.listdir(os.path.join(ROOT, "gfx", "FX"))}
        every = {f for d in (os.path.join(ROOT, "gfx", "FX"), MD, GAME) if os.path.isdir(d) for f in os.listdir(d) if f.endswith(".shader")}
        names = sorted(f for f in every if f in ours or ours & set(parse(read(f))["includes"]))

    def one(f):
        cmd = [sys.executable, os.path.abspath(__file__), "--uno", f] + (["--base", base] if base else [])
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=150)
            return f, r.stdout, "" if r.returncode == 0 else (r.stderr.strip().split("\n")[-1] or f"se cerro con el codigo {r.returncode}")
        except subprocess.TimeoutExpired:
            return f, "", "tardo demasiado"

    bad, tot, card = 0, [0] * 7, ""
    with ThreadPoolExecutor(3) as ex:
        for f, out, err in ex.map(one, names):
            for line in out.splitlines():
                if line.startswith("TOTAL "):
                    p = line.split(" ", 8)
                    tot, card = [a + int(b) for a, b in zip(tot, p[1:8])], p[8]
                else:
                    bad += 1
                    print(line)
            if err:
                bad += 1
                print(f"FALLA {f}: no se pudo revisar ({err})")
    print(f"{len(names)} archivos. OpenGL 1.20 ({card}): {tot[0]} compilaciones, {tot[5]} como en Intel y {tot[1]} uniones. DirectX 9: {tot[6]} compilaciones. DirectX 11: {tot[2]} compilaciones" + (f", {tot[3]} identicas a {base}." if base else "."))
    if tot[4]:
        print(f"{tot[4]} fallas que ya trae el juego base (efectos viejos sin uso), no cuentan.")
    print("Shaders sin errores" if not bad else f"ERRORES: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

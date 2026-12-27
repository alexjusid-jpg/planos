#!/usr/bin/env python3
"""Revisa que todos los links internos del sitio apunten a archivos que existen.

Mira:
  - cada página .html del repositorio (src=, href=, url(...) con rutas relativas);
  - projects.json (carpetas que abre el inicio, portadas y archivos de cada ZIP).

No cambia ni borra nada: solo informa.

Uso:  python3 tools/check_links.py            (todo el sitio)
      python3 tools/check_links.py nesher     (solo una carpeta)
"""
import json, os, re, subprocess, sys
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
only = sys.argv[1].strip("/") if len(sys.argv) > 1 else ""

files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
files = [f for f in files if f]
fset = set(files)
dirs = {os.path.dirname(f) for f in files}
for d in list(dirs):
    while d:
        d = os.path.dirname(d)
        dirs.add(d)

SKIP = ("http:", "https:", "mailto:", "tel:", "data:", "javascript:", "blob:", "#", "//", "whatsapp:")
ATTR = re.compile(r'''(?:src|href|poster|data-src)\s*=\s*["']([^"']+)["']|url\(\s*["']?([^"')]+)["']?\s*\)''', re.I)


def exists(path):
    path = os.path.normpath(path)
    if path in (".", ""):
        return "index.html" in fset
    if path in fset:
        return True
    if path in dirs:
        return os.path.join(path, "index.html") in fset or True  # carpeta existente
    return False


problems = []
checked = 0
for f in files:
    if not f.endswith(".html") or (only and not f.startswith(only + "/") and f != only):
        continue
    txt = open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()
    base = os.path.dirname(f)
    mb = re.search(r'<base href="([^":]+)"', txt)
    if mb:
        base = os.path.normpath(os.path.join(base, mb.group(1)))
    for m in ATTR.finditer(txt):
        if txt[max(0, m.start() - 6):m.start()].lower() == "<base ":
            continue  # <base href> no es un link
        ref = (m.group(1) or m.group(2) or "").strip()
        if not ref or ref.lower().startswith(SKIP) or "${" in ref or "{{" in ref or "+" in ref:
            continue
        clean = unquote(ref.split("#")[0].split("?")[0])
        if not clean or ("." not in clean and "/" not in clean) or re.fullmatch(r"\w+\.(href|src|url|value|name)", clean):
            continue  # código JavaScript (por ej. a.href = ...), no es un link a un archivo
        target = clean.lstrip("/") if clean.startswith("/") else os.path.join(base, clean)
        checked += 1
        if not exists(target):
            line = txt.count("\n", 0, m.start()) + 1
            problems.append((f, line, ref))

# projects.json
pj_problems = []
if not only:
    # el programa que arma la lista tiene que conocer todos los proyectos de projects.json
    src = open(os.path.join(ROOT, "tools", "build_projects.py"), encoding="utf-8").read()
    in_script = set(re.findall(r'"id":\s*"([^"]+)"', src))
    try:
        in_json = [p["id"] for p in json.load(open(os.path.join(ROOT, "lista-m7q4xk29vt", "projects.json"), encoding="utf-8"))]
    except Exception:
        in_json = []
    for pid in in_json:
        if pid not in in_script:
            pj_problems.append(f"'{pid}' está en projects.json pero falta en tools/build_projects.py "
                               "(si se vuelve a correr el programa, desaparece del inicio)")
if not only:
    try:
        P = json.load(open(os.path.join(ROOT, "lista-m7q4xk29vt", "projects.json"), encoding="utf-8"))
    except Exception as e:  # noqa
        P = []
        pj_problems.append(f"projects.json no se pudo leer: {e}")
    for p in P:
        pid = p.get("id")
        for l, path in (p.get("open") or {}).items():
            if not exists(path):
                pj_problems.append(f"{pid} [{l}] abre una carpeta que no existe: {path}")
        if p.get("cover") and p["cover"] not in fset:
            pj_problems.append(f"{pid}: falta la portada {p['cover']}")
        for l, z in (p.get("zip") or {}).items():
            for zf in z.get("files", []):
                if zf not in fset:
                    pj_problems.append(f"{pid} [{l}] el ZIP incluye un archivo que no existe: {zf}")
    # carpetas de proyecto que no están en la lista del inicio
    listed = {p.get("id") for p in P}
    for d in sorted({f.split("/")[0] for f in files if "/" in f}):
        if os.path.exists(os.path.join(ROOT, d, "index.html")) and d not in listed \
                and d not in ("covers", "lista-m7q4xk29vt", "mis-apps", "simple-claude", "solicitud", "tools"):
            pj_problems.append(f"La carpeta '{d}' tiene página pero NO está en la lista del inicio (projects.json)")

print(f"Links revisados: {checked}")
if problems:
    print(f"\nLinks rotos en páginas ({len(problems)}):")
    for f, line, ref in problems:
        print(f"  {f}:{line}  →  {ref}")
else:
    print("Páginas: no hay links rotos.")
if not only:
    if pj_problems:
        print(f"\nProblemas en la lista de proyectos ({len(pj_problems)}):")
        for x in pj_problems:
            print("  " + x)
    else:
        print("Lista de proyectos (projects.json): todo bien.")
sys.exit(1 if problems or pj_problems else 0)

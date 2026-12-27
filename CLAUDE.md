# Planos Máster — instrucciones para Claude

Sitio web estático (GitHub Pages, rama `main`) con los proyectos de **llamada de enfermería**
de Alex: planos 2D, 3D, recorridos, videos, presentaciones, BOQ (Excel), CAD y BIM.
Dirección pública: https://alexjusid-jpg.github.io/planos/ (no indexada: `robots.txt` + `noindex`).

## Reglas obligatorias

1. **Tres idiomas siempre: español, inglés y hebreo.** Todo texto visible nuevo o modificado
   va en los tres. Si se cambia un idioma, se cambian los otros dos en el mismo trabajo.
2. **Hebreo de derecha a izquierda.** Las páginas o bloques en hebreo llevan `dir="rtl"` y
   `lang="he"`; al cambiar de idioma en una página se pone `document.documentElement.dir = "rtl"`
   para hebreo y `"ltr"` para los otros. Números, códigos y medidas dentro de texto hebreo van en
   `<span dir="ltr">` cuando se desordenan. Usar propiedades lógicas de CSS
   (`margin-inline-start`, `inset-inline-start`) en vez de left/right cuando se pueda.
3. **Fondo siempre blanco, nunca oscuro.** Páginas, PDF, portadas, presentaciones y capturas:
   fondo `#fff`. No usar modo oscuro (`prefers-color-scheme: dark`) ni fondos negros o gris oscuro.
   Poner `color-scheme: light`.
4. **Nombres exactos de los proyectos.** Copiarlos tal cual de la tabla de abajo (o de
   `projects.json`). No traducirlos, abreviarlos ni inventar variantes.
5. **El proyecto `baana_karmiel` se llama siempre «מרכז גריאטרי בענה כרמיאל»**, en los tres
   idiomas. **Nunca escribir "Karmiel"** (ni "Baana Karmiel", "Carmiel", etc.) en ningún texto
   que se vea: páginas, títulos, PDF, Excel, presentaciones, portadas, mensajes ni explicaciones.
   La carpeta `baana_karmiel/` y los nombres de archivo viejos (`BaanaKarmiel_...`) son técnicos:
   no se renombran sin permiso de Alex (rompería los links publicados). Los archivos nuevos de
   ese proyecto se nombran con el prefijo `Baana_`.
6. **No borrar nada sin permiso.** Antes de borrar, mover, renombrar o reemplazar archivos o
   carpetas, decirle a Alex exactamente qué y por qué, y esperar su "sí". Esto incluye versiones
   viejas (`yoseftal`, `yoseftal_rev05`, `yoseftal_ex1`, `yoseftal_ex2`): son historial.
   Nada de `git push --force` ni de reescribir el historial.
7. **Explicarle a Alex en español simple, paso a paso.** Frases cortas, sin jerga técnica
   (o explicada en una línea), pasos numerados cuando haya que hacer algo, y al final un resumen
   de qué cambió y cómo verlo/usarlo.

## Nombres exactos de los proyectos

| Carpeta | Español | Inglés | Hebreo |
|---|---|---|---|
| `yoseftal_rev08` (principal) | Yoseftal – Pabellón de internación | Yoseftal – Hospital ward | יוספטל – מחלקת אשפוז |
| `migdalei` | Migdalei Yam HaTijon – Departamentos tutelados | Migdalei Yam HaTikhon – Assisted living | מגדלי ים התיכון – דיור מוגן |
| `migdalei/demo` | Migdalei Yam HaTijon – Departamento Demo | Migdalei Yam HaTikhon – Sample apartment | מגדלי ים התיכון – דירה לדוגמה |
| `nesher` | Nesher – Centro médico geriátrico | Nesher – Geriatric medical center | נשר – מרכז רפואי גריאטרי |
| `baana_karmiel` | מרכז גריאטרי בענה כרמיאל | מרכז גריאטרי בענה כרמיאל | מרכז גריאטרי בענה כרמיאל |
| `yoseftal_rev05` | Yoseftal · REV05 | Yoseftal · REV05 | יוספטל · REV05 |
| `yoseftal` | Yoseftal · primera versión | Yoseftal · first version | יוספטל · גרסה ראשונה |
| `yoseftal_ex1` | Yoseftal · ejemplo 1 | Yoseftal · example 1 | יוספטל · דוגמה 1 |
| `yoseftal_ex2` | Yoseftal · ejemplo 2 | Yoseftal · example 2 | יוספטל · דוגמה 2 |

Si se agrega un proyecto, sumarlo a esta tabla.

## Cómo está armado

- `index.html` — portada neutra: **no nombrar proyectos ni clientes aquí** (la ve quien acorta un link).
- `lista-m7q4xk29vt/` — lista privada de Alex: lee su `projects.json` y muestra cada proyecto (abrir, compartir, link, ZIP).
  No mandar esta dirección a clientes. No es una clave: solo no está enlazada desde la portada.
- `<proyecto>/` — cada proyecto. Dos formas:
  - con carpetas `es/`, `en/`, `he/` (una página por idioma), p. ej. `yoseftal_rev08`, `migdalei`;
  - una sola `index.html` con selector de idioma interno (textos en un objeto de traducciones),
    p. ej. `nesher`, `baana_karmiel`.
  Cada proyecto tiene un `LEEME.md` o `README` con qué hay y cómo se modifica.
- `covers/` — portadas "Plano de <Proyecto>" (HTML + PDF), "Mis links" y la guía.
- `solicitud/` — formulario para pedir un plano; envía a Google Drive con
  `tools/apps_script/Code.gs` (instrucciones en `tools/apps_script/INSTRUCCIONES.md`).
- `mis-apps/` — lanzador privado de las otras apps de Alex (PWA).
- `tools/` — programas que generan archivos (no editar a mano lo que generan):
  - `build_projects.py` → `projects.json` (la lista del inicio). **Todo proyecto del inicio
    tiene que estar en su lista `PROJECTS`**, si no desaparece al volver a correrlo.
  - `build_covers.py` → `covers/Plano de <X>.html` (necesita `pip install qrcode pillow`).
  - `build_links.py` → `covers/Mis links Planos Master.html`.
  - `check_links.py` → revisa links rotos y la lista de proyectos (no cambia nada).
  Los PDF de portadas se hacen con Playwright (Chromium) desde el HTML, fondo blanco.

## Al terminar cualquier cambio

1. `python3 tools/build_projects.py` si cambiaron archivos de un proyecto (actualiza los ZIP).
2. `python3 tools/check_links.py` → tiene que decir que no hay problemas.
3. Revisar que los tres idiomas estén al día (skill `/revisar-traducciones`).
4. Commit con mensaje claro y subir a GitHub; explicarle a Alex qué cambió.

## Herramientas de Claude en este repo

- `/nuevo-proyecto` — agrega un proyecto nuevo con todos los pasos (`.claude/skills/nuevo-proyecto`).
- `/revisar-traducciones` — compara ES/EN/HE y avisa qué falta (`.claude/skills/revisar-traducciones`).
- Ayudante `revisor-links` — revisa links y archivos faltantes (`.claude/agents/revisor-links.md`).

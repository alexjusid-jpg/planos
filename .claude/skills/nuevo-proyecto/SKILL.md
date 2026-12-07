---
name: nuevo-proyecto
description: Agrega un proyecto nuevo al sitio Planos Máster con todos los pasos (carpeta, tres idiomas, lista del inicio, portada, links, revisión y subida a GitHub). Usar cuando Alex pide sumar o publicar un proyecto nuevo.
argument-hint: "<nombre exacto del proyecto> [carpeta]"
disable-model-invocation: true
---

# Agregar un proyecto nuevo

Datos que pasó Alex: $ARGUMENTS

Seguir las reglas de `CLAUDE.md` (tres idiomas, hebreo RTL, fondo blanco, nombre exacto,
no borrar nada sin permiso, explicar en español simple). Avanzar paso a paso y contarle a Alex,
en frases cortas, qué se va haciendo.

## Paso 1 — Confirmar los datos (preguntar solo lo que falte)

- **Nombre exacto** del proyecto en español, inglés y hebreo. Si Alex dio un solo nombre,
  preguntar si se usa igual en los tres idiomas (como «מרכז גריאטרי בענה כרמיאל»). No traducir
  ni inventar nombres.
- **Subtítulo** en los tres idiomas (por defecto: «Llamada de enfermería» / «Nurse call» /
  «קריאת אחות», más la versión si hay, p. ej. «· v1»).
- **Carpeta**: corta, minúsculas, sin espacios ni acentos (p. ej. `nesher`). Comprobar que no
  exista ya. No usar en la carpeta palabras que Alex no quiere ver escritas.
- **¿Es principal?** (`main: True` aparece arriba en el inicio; `False` va en "versiones").
- **Material**: dónde están los planos y archivos del cliente (subidos al chat, Drive, etc.).

## Paso 2 — Crear la carpeta del proyecto

- Elegir una de las dos formas que ya usa el sitio (mirar un proyecto parecido y copiar su estilo):
  - una `index.html` con selector ES/EN/עב (como `nesher/` o `baana_karmiel/`), o
  - carpetas `es/`, `en/`, `he/` con una página cada una (como `migdalei/`).
- Toda página nueva: `<meta name="robots" content="noindex,nofollow">`, fondo blanco,
  `color-scheme: light`, `dir="rtl"` en hebreo y cambio de `dir` al cambiar de idioma.
- Archivos pesados en `assets/` y documentos en `docs/`. Avisar si alguno pasa de 50 MB
  (GitHub rechaza archivos de más de 100 MB).
- Escribir `LEEME.md` en la carpeta: qué hay, de dónde salió el material, supuestos y cómo
  modificarlo (ver `baana_karmiel/LEEME.md` como ejemplo).

## Paso 3 — Sumarlo a la lista del inicio

1. Agregar la entrada en `PROJECTS` de `tools/build_projects.py` (id = carpeta, nombre exacto
   en los tres idiomas, subtítulo, `main`). Si tiene portada, sumarla también en el diccionario
   `cov` de ese archivo.
2. Correr `python3 tools/build_projects.py` y confirmar que aparece en la salida.
3. Agregar el nombre exacto a la tabla "Nombres exactos de los proyectos" de `CLAUDE.md`.

## Paso 4 — Portada y "Mis links" (si Alex los quiere)

- Portada: agregar el proyecto en `PROJECTS` de `tools/build_covers.py` (imagen, nombres EN/HE,
  fecha, versión, links) → `pip install qrcode pillow` si falta → `python3 tools/build_covers.py`
  → hacer el PDF con Playwright desde el HTML (fondo blanco, links activos).
- Mis links: agregar el grupo del proyecto en `tools/build_links.py` → correrlo.

## Paso 5 — Revisar

1. `python3 tools/check_links.py` → tiene que terminar sin problemas.
2. Usar `/revisar-traducciones <carpeta>` para confirmar los tres idiomas.
3. Sacar capturas con Playwright (celular y computadora; ES y HE) y mirarlas: fondo blanco,
   hebreo a la derecha, nombre exacto, nada cortado.

## Paso 6 — Subir y explicar

1. Commit con mensaje claro (p. ej. «Nuevo proyecto: <nombre>») y subir a GitHub.
2. Explicarle a Alex en español simple:
   - qué se creó y dónde,
   - el link para abrirlo (`https://alexjusid-jpg.github.io/planos/<carpeta>/`),
   - que aparece en el inicio, y qué quedó pendiente (si algo).

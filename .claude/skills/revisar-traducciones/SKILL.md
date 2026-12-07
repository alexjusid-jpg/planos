---
name: revisar-traducciones
description: Compara las versiones en español, inglés y hebreo de una página o proyecto del sitio Planos Máster y avisa qué falta o no coincide (textos, links, archivos, dirección RTL del hebreo, fondo blanco, nombres exactos). Usar después de cambiar textos o cuando Alex pide revisar los idiomas.
argument-hint: "[carpeta del proyecto o página; vacío = todo el sitio]"
---

# Revisar los tres idiomas (ES · EN · HE)

Qué revisar: $ARGUMENTS (si está vacío, revisar todo el sitio, proyecto por proyecto).

**Esta revisión no cambia nada.** Primero se informa; se corrige solo si Alex dice que sí.

## Paso 1 — Encontrar las versiones de cada idioma

El sitio usa dos formas:
- **Carpetas por idioma**: `<proyecto>/es/`, `<proyecto>/en/`, `<proyecto>/he/`. Comparar los
  archivos con el mismo papel (p. ej. `es/LEEME_ES.md` ↔ `en/README_EN.md` ↔ `he/README_HE.md`,
  `presentacion_ES.pptx` ↔ `presentation_EN.pptx` ↔ `presentation_HE.pptx`).
- **Una página con selector**: el texto está en un objeto de traducciones dentro del HTML
  (claves con versión `es`, `en`, `he`, o tres objetos por idioma). Comparar clave por clave.
- Otras páginas con textos en los tres idiomas: `index.html`, `solicitud/index.html`,
  `covers/*.html`, `mis-apps/index.html`.

## Paso 2 — Qué comparar

1. **Textos que faltan**: claves o párrafos que están en un idioma y no en otro, vacíos, o que
   quedaron en el idioma equivocado (p. ej. texto en inglés dentro de la versión hebrea).
2. **Mismo contenido**: números, cantidades, pisos, fechas, versiones (REV, v1) y medidas
   iguales en los tres. Las listas y tablas, con la misma cantidad de filas.
3. **Links y archivos**: cada versión apunta a su archivo del mismo idioma y el archivo existe
   (se puede usar `python3 tools/check_links.py <carpeta>`).
4. **Hebreo de derecha a izquierda**: `lang="he"` y `dir="rtl"` (o el cambio de `dir` al
   elegir hebreo); números y códigos que se desordenan, dentro de `<span dir="ltr">`;
   nada alineado a la izquierda a la fuerza.
5. **Fondo blanco**: ningún fondo oscuro ni modo oscuro.
6. **Nombres exactos**: el nombre del proyecto coincide con la tabla de `CLAUDE.md`.
   En el proyecto `baana_karmiel` el nombre visible es siempre «מרכז גריאטרי בענה כרמיאל» y
   **"Karmiel" no aparece en ningún texto visible** (los nombres de archivo viejos no cuentan).
7. Archivos binarios (pptx, xlsx, pdf, mp4): comparar que existan los tres y, si se puede,
   la cantidad de diapositivas, hojas o páginas.

## Paso 3 — Informe para Alex (en español simple)

- Empezar con una línea: «Todo coincide» o «Encontré N cosas para corregir».
- Agrupar por proyecto. Para cada problema: qué página, en qué idioma falta o está mal, y
  cómo se arreglaría, en una frase corta.
- Terminar preguntando: «¿Querés que lo corrija?». Si dice que sí, corregir los tres idiomas a
  la vez, volver a revisar y subir a GitHub.

# Departamento Demo (tipo G) — Migdalei Yam HaTijon

Sub-plano de Migdalei. Una sola página con selector de idioma (ES / EN / עב).

- Plano base: Danya, "בינוי – טיפוס G", hoja G-01, escala 1:50, rev 2 (09/12/2026).
- Equipos: 4 tiradores ACE40320203 (inodoro y ducha en cada baño), panel metálico VoIP ACE81211936 (dormitorio),
  tablet SmartFonet 8" ACE52040720 (opción 7" ACE52040718) en el living, luz de pasillo ACE41010109 opcional.
- Afuera, al costado de la puerta (puerta libre): cubículo de enfermería con pantalla táctil, mini switch PoE, servidor Buslogic, Wi-Fi y reloj.
- Botones de diseño: marco plástico blanco / negro / rojo / dorado / verde (estos 4 colores son muestra visual a confirmar), metal plateado y vidrio (reales, propuesta 9722600020).
- Para cambiar posiciones: en index.html, listas `D` (equipos), `W` (muros), `F` (muebles), `C` (cables). Medidas en metros.

## Versión 3 (13/12/2026)
- Cada lugar tiene todos los modelos de la propuesta 9722600020 con su foto real (baños, entrada, dormitorio, living, pasillo). Los de plástico cambian el color del marco.
- Alarma: llamada (rojo) → Presencia (verde) → Cancelar.
- Muebles 3D: KayKit Furniture Bits (CC0, uso libre) incrustados en la página.
- Lista de modelos por lugar: objeto `OPTS`; fichas de cada código: objeto `CAT`; nombres: objeto `MN`.

## Paquete completo (14/12/2026)
- Tarjeta propia en el inicio: "Migdalei Yam HaTijon – Departamento Demo" (id `migdalei/demo` en tools/build_projects.py).
- Páginas de descargas: `es/`, `en/`, `he/` (video, planos 2D PDF, AutoCAD DXF, BOQ Excel y PDF). Compartido en `comun/`: modelo BIM (IFC) y paredes de muestra (PDF, DXF, PPTX).
- ZIP listos para iCloud en `zip/` (no entran en el ZIP del inicio).
- Generadores (fuera del repo): /home/claude/pkg/dxf_ifc.py, boqx.py, pages.py; video: /home/claude/vid1/mk.py.
- El DXF de la versión en hebreo tiene el texto en inglés (el hebreo se ve al revés en muchos programas CAD).

# Paredes de muestra – Departamento Demo (Migdalei Yam HaTijon)

Página 3D de las paredes de showroom: baño, living, dormitorio, entrada, baño público,
puesto de enfermería y gabinete de comunicaciones. Idiomas: inglés y hebreo (pedido de Alex).

- Cada pared: el producto real de Advantecnia a su altura real, cartel arriba,
  vista de atrás con cajas, caños y cable, y el cuadro de opciones (yeso + marco de madera, en atril).
- Pintura o empapelado: 12 opciones. También se escribe un código RAL y pinta pared y cuadro
  (el color en pantalla es aproximado; si el RAL no está en la tabla, la página lo dice).
- Solo productos reales. Los tiradores de colores (negro, rojo, dorado, verde) NO existen y se sacaron.
- Inodoro: tirador a 0,60 m del piso. Ducha: 1,80 m.

Cómo se modifica: los datos están en /home/claude/walls/config.py y la plantilla en tpl3d.html
(fuera del repo). Se regenera con build3d.py y se copia out/3d_bath.html a esta carpeta como index.html.
Link a una pared: index.html#living, #bedroom, #entrance, #public, #desk, #rack.

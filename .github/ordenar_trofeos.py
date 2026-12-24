"""Acomoda los trofeos en filas de cuatro y oculta los que aún no tienen rango."""
import re
import sys

COLUMNAS, LADO, MARGEN = 4, 115, 10

ruta = sys.argv[1]
svg = open(ruta, encoding="utf-8").read()
inicio = re.compile(r'<svg\s+x="\d+"\s+y="\d+"\s+width="%d"' % LADO)
cortes = [m.start() for m in inicio.finditer(svg)]
if not cortes:
    sys.exit("No se encontraron trofeos en la imagen")

cuerpo = svg[: svg.rindex("</svg>")]
paneles = [cuerpo[a:b] for a, b in zip(cortes, cortes[1:] + [len(cuerpo)])]
paneles = [p for p in paneles if ">Unknown<" not in p]

salida = []
for i, panel in enumerate(paneles):
    x = (i % COLUMNAS) * (LADO + MARGEN)
    y = (i // COLUMNAS) * (LADO + MARGEN)
    salida.append(re.sub(r'x="\d+"\s+y="\d+"', f'x="{x}" y="{y}"', panel, count=1))

filas = -(-len(paneles) // COLUMNAS)
ancho = min(len(paneles), COLUMNAS) * (LADO + MARGEN) - MARGEN
alto = filas * (LADO + MARGEN) - MARGEN
with open(ruta, "w", encoding="utf-8") as archivo:
    archivo.write(
        f'<svg width="{ancho}" height="{alto}" viewBox="0 0 {ancho} {alto}" '
        f'fill="none" xmlns="http://www.w3.org/2000/svg">{"".join(salida)}</svg>'
    )

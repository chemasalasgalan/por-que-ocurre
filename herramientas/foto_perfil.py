"""Foto de perfil del canal: un signo de interrogación cuyo punto es un planeta que gira.

Uso: python herramientas/foto_perfil.py [carpeta de salida]
YouTube la recorta en círculo, así que todo lo importante queda dentro del círculo central.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pqo.video.lienzo import AMARILLO, AZUL_OSCURO, CIAN, FONDO, mezcla  # noqa: E402

RAIZ = Path(__file__).resolve().parents[1]
N = 1600  # se dibuja al doble y se reduce a 800


def dibujar() -> Image.Image:
    im = Image.new("RGB", (N, N), FONDO)
    d = ImageDraw.Draw(im)
    c = N / 2
    # halo suave para que el fondo no sea plano
    for k in range(60, 0, -1):
        r = N * 0.52 * k / 60
        d.ellipse((c - r, c - r, c + r, c + r), fill=mezcla(FONDO, AZUL_OSCURO, 0.9 * (1 - k / 60)))
    # estrellas discretas
    for k in range(70):
        x = (k * 7919) % N
        y = (k * 104729) % N
        if math.hypot(x - c, y - c) < N * 0.47:
            s = 3 + (k % 3) * 2
            d.ellipse((x - s, y - s, x + s, y + s), fill=mezcla(FONDO, (255, 255, 255), 0.25 + 0.1 * (k % 4)))
    # el signo de interrogación, sin su punto
    fuente = ImageFont.truetype(str(RAIZ / "recursos/fuentes/Inter-Black.otf"), 1150)
    capa = Image.new("L", (N, N), 0)
    ImageDraw.Draw(capa).text((c, c - 90), "?", font=fuente, fill=255, anchor="mm")
    caja = capa.getbbox()
    corte = caja[1] + (caja[3] - caja[1]) * 0.735          # por debajo de aquí está el punto
    ImageDraw.Draw(capa).rectangle((0, corte, N, N), fill=0)
    sombra = Image.new("RGB", (N, N), mezcla(FONDO, (0, 0, 0), 0.5))
    im.paste(sombra, (14, 18), capa)
    im.paste(Image.new("RGB", (N, N), AMARILLO), (0, 0), capa)
    # el punto es un planeta con su órbita
    cx = (caja[0] + caja[2]) / 2 - 6
    cy = caja[1] + (caja[3] - caja[1]) * 0.9
    R = 140
    d.ellipse((cx - R - 12, cy - R - 12, cx + R + 12, cy + R + 12), fill=mezcla(FONDO, CIAN, 0.55))
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=mezcla(AZUL_OSCURO, CIAN, 0.3))
    for f in (0.35, 0.75):
        d.ellipse((cx - R * f, cy - R, cx + R * f, cy + R), outline=mezcla(AZUL_OSCURO, CIAN, 0.85), width=9)
    d.line((cx - R, cy, cx + R, cy), fill=mezcla(AZUL_OSCURO, CIAN, 0.85), width=9)
    # órbita inclinada y su satélite
    orb = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    do = ImageDraw.Draw(orb)
    do.ellipse((cx - 330, cy - 104, cx + 330, cy + 104), outline=CIAN + (255,), width=20)
    orb = orb.rotate(18, center=(cx, cy), resample=Image.BICUBIC)
    # la mitad trasera de la órbita queda tapada por el planeta
    tapa = Image.new("L", (N, N), 255)
    dt = ImageDraw.Draw(tapa)
    dt.pieslice((cx - R - 2, cy - R - 2, cx + R + 2, cy + R + 2), 180 - 18, 360 - 18, fill=0)
    im.paste(orb, (0, 0), Image.composite(orb.split()[3], Image.new("L", (N, N), 0), tapa))
    a = math.radians(-18 + 200)
    sx, sy = cx + 330 * math.cos(math.radians(200)), cy + 104 * math.sin(math.radians(200))
    dx, dy = sx - cx, sy - cy
    ang = math.radians(-18)
    sx, sy = cx + dx * math.cos(ang) - dy * math.sin(ang), cy + dx * math.sin(ang) + dy * math.cos(ang)
    d.ellipse((sx - 40, sy - 40, sx + 40, sy + 40), fill=AMARILLO, outline=FONDO, width=8)
    return im.resize((800, 800), Image.LANCZOS)


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "recursos/marca")
    out.mkdir(parents=True, exist_ok=True)
    im = dibujar()
    im.save(out / "foto-de-perfil.png")
    # vista previa tal como la recorta YouTube, en grande y en pequeño
    prev = Image.new("RGB", (1100, 820), (24, 24, 24))
    for tam, x, y in ((800, 10, 10), (176, 870, 60), (88, 914, 300), (36, 940, 440)):
        m = Image.new("L", (800, 800), 0)
        ImageDraw.Draw(m).ellipse((0, 0, 799, 799), fill=255)
        prev.paste(im.resize((tam, tam), Image.LANCZOS), (x, y), m.resize((tam, tam), Image.LANCZOS))
    prev.save(out / "foto-de-perfil-vista-previa.jpg", quality=88)

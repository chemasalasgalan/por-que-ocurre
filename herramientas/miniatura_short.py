"""Miniaturas verticales (2160x3840) de los Shorts de la bufanda: una escena ampliada y 2-4 palabras enormes.

Uso: python herramientas/miniatura_short.py [--short cuerda] [--salida recursos/miniaturas/shorts]
Los textos van en la mitad superior y lejos de los bordes: YouTube recorta y tapa la parte de abajo.
"""
from __future__ import annotations

import argparse
import importlib
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pqo.monigote.short_s1 import _f  # noqa: E402

AN, AL = 2160, 3840
AMARILLO, BLANCO, ROJO, NEGRO = (255, 208, 40), (255, 255, 255), (255, 66, 54), (18, 18, 22)

# short: (escena, segundo, recorte (x, y, ancho) en la escena de 1080x1920, [(texto, color)])
MINIATURAS = {
    "s1": ("salida", 1.2, (60, 60, 960), [("20 SECONDS", AMARILLO), ("TOO EARLY", BLANCO)]),
    "cuerda": ("gancho", 0.7, (130, -150, 900), [("HE CUT", BLANCO), ("THE ROPE", ROJO)]),
    "petrov": ("cinco", 1.5, (215, 330, 650), [("5 NUKES?", ROJO), ("HE SAID NO", BLANCO)]),
    "emus": ("final", 0.6, (60, 170, 960), [("ARMY VS", BLANCO), ("BIRDS", AMARILLO)]),
    "eiffel": ("gancho", 1.6, (90, -150, 960), [("HE SOLD", BLANCO), ("THIS", AMARILLO)]),
    "globos": ("gancho", 2.8, (140, -40, 800), [("16,000 FT", AMARILLO), ("IN A CHAIR", BLANCO)]),
}


def miniatura(nombre: str) -> Image.Image:
    escena, t, (x, y, ancho), textos = MINIATURAS[nombre]
    G = importlib.import_module(f"pqo.monigote.short_{nombre}")
    S = 4
    img = Image.new("RGB", (1080 * S, 1920 * S), "white")
    original = G._t

    def solo_carteles(d, S, x, y, s, tam, color=None, grosor=8):      # fuera los rótulos; los carteles se quedan
        if grosor == 0:
            original(d, S, x, y, s, tam, color, 0)
    G._t = solo_carteles
    try:
        getattr(G, escena)(ImageDraw.Draw(img), t, 4.0, t, S, "en")
    finally:
        G._t = original
    alto = ancho * AL / AN
    if y < 0:                                             # más cielo por arriba, del color del borde
        lienzo = Image.new("RGB", (img.width, img.height + int(-y * S)), img.getpixel((5, 2)))
        lienzo.paste(img, (0, int(-y * S)))
        img, y = lienzo, 0
    img = img.crop((int(x * S), int(y * S), int((x + ancho) * S), int((y + alto) * S))).resize((AN, AL), Image.LANCZOS)
    # degradado oscuro arriba para que el texto se lea sobre cualquier fondo
    capa = Image.new("L", (1, AL), 0)
    for yy in range(AL):
        capa.putpixel((0, yy), int(150 * max(0, 1 - yy / 1700)))
    img.paste(NEGRO, (0, 0), capa.resize((AN, AL)))
    yy = 470
    for s, color in textos:
        tam = 560
        while _f(tam, 1).getlength(s) > AN - 330:
            tam -= 8
        f = _f(tam, 1)
        som = Image.new("L", (AN, AL), 0)
        ImageDraw.Draw(som).text((AN // 2 + 14, yy + 26), s, font=f, fill=200, anchor="mm", stroke_width=46)
        img.paste(NEGRO, (0, 0), som.filter(ImageFilter.GaussianBlur(18)))
        ImageDraw.Draw(img).text((AN // 2, yy), s, font=f, fill=color, anchor="mm", stroke_width=36, stroke_fill=NEGRO)
        yy += int(tam * 0.60) + 190
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--short", choices=sorted(MINIATURAS))
    ap.add_argument("--salida", default="recursos/miniaturas/shorts")
    a = ap.parse_args()
    Path(a.salida).mkdir(parents=True, exist_ok=True)
    for n in [a.short] if a.short else MINIATURAS:
        miniatura(n).save(Path(a.salida) / f"{n}-en.jpg", quality=90)


if __name__ == "__main__":
    main()

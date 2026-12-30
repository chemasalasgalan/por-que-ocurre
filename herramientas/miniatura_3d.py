"""Rotula las miniaturas verticales de los Shorts en 3D sobre su fondo limpio (recursos/miniaturas/shorts/fondos).

Uso: python herramientas/miniatura_3d.py [--idioma es]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))
from pqo.monigote.short_s1 import _f  # noqa: E402

AN, AL = 1080, 1920
AMARILLO, BLANCO, NEGRO = (255, 208, 40), (255, 255, 255), (18, 18, 22)
MARGEN = 70                                               # a cada lado, para que el recorte no coma letras

# (idioma, nombre): (fondo, inclinación, [(texto, color, altura del centro, tamaño máximo)])
MINIATURAS = {
    ("es", "globos"): ("globos3d", 3, [("CASI 5.000 M", AMARILLO, 330, 200), ("¡EN UNA SILLA!", BLANCO, 500, 170)]),
    ("es", "wojtek"): ("wojtek3d", 0, [("¿SOLDADO?", BLANCO, 215, 200), ("¡UN OSO!", AMARILLO, 400, 220)]),
    ("es", "onoda"): ("onoda", 3, [("LA GUERRA ACABÓ", BLANCO, 235, 150), ("ÉL NO SE", BLANCO, 1330, 200),
                                   ("LO CREYÓ", AMARILLO, 1520, 210)]),
}


def miniatura(idioma: str, nombre: str) -> Image.Image:
    fondo, giro, textos = MINIATURAS[idioma, nombre]
    img = Image.open(RAIZ / "recursos/miniaturas/shorts/fondos" / f"{fondo}.jpg").convert("RGB").resize((AN, AL))
    for s, color, y, tam in textos:
        while _f(tam, 1).getlength(s) > AN - 2 * MARGEN - 40:
            tam -= 2
        f, capa = _f(tam, 1), Image.new("RGBA", (AN, AL), (0, 0, 0, 0))
        som = Image.new("L", (AN, AL), 0)
        ImageDraw.Draw(som).text((AN // 2 + 7, y + 13), s, font=f, fill=200, anchor="mm", stroke_width=20)
        ImageDraw.Draw(capa).text((AN // 2, y), s, font=f, fill=color, anchor="mm", stroke_width=18, stroke_fill=NEGRO)
        som = som.filter(ImageFilter.GaussianBlur(8)).rotate(giro, Image.BICUBIC, center=(AN // 2, y))
        capa = capa.rotate(giro, Image.BICUBIC, center=(AN // 2, y))
        img.paste(NEGRO, (0, 0), som)
        img.paste(capa, (0, 0), capa)
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--idioma", default="es")
    a = ap.parse_args()
    for idioma, nombre in MINIATURAS:
        if idioma == a.idioma:
            miniatura(idioma, nombre).save(RAIZ / "recursos/miniaturas/shorts" / f"3d-{nombre}-{idioma}.jpg", quality=92)


if __name__ == "__main__":
    main()

"""Tres variantes de miniatura (1280x720) del vídeo 004, para «Probar y comparar» en YouTube.

No se reproduce el logotipo real de la marca: la flor es una margarita genérica.
"""
from __future__ import annotations

import importlib
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from PIL import Image  # noqa: E402

from pqo.video.escenas_004_apertura import (FRESA, LIMON, MENTA, NARANJA_C, caja_registradora, flor, nino,  # noqa: E402
                                            piruleta, reloj_blando)
from pqo.video.lienzo import AMARILLO, BLANCO, CIAN, FONDO, NARANJA, ROJO, Lienzo  # noqa: E402


def a():
    """Piruleta gigante con la flor: «Lo dibujó DALÍ»."""
    L = Lienzo()
    for k in range(5):
        L.circulo(1400, 430, 300 + 60 * k, borde=(40 + 10 * k, 40 + 8 * k, 30), grosor=6)
    piruleta(L, 1400, 400, 3.6, envuelta=True, flor_arriba=True)
    L.texto(70, 300, "Lo dibujó", 150, BLANCO, "black", "lm")
    L.texto(70, 520, "DALÍ", 260, AMARILLO, "black", "lm", literal=True)
    return L


def b():
    """Reloj blando + piruleta: ¿Dalí hizo ESTO?"""
    L = Lienzo()
    reloj_blando(L, 1180, 330, 1.6, 0.0)
    piruleta(L, 1560, 560, 2.6, FRESA)
    L.texto(70, 300, "¿Dalí", 190, BLANCO, "black", "lm")
    L.texto(70, 520, "hizo", 170, BLANCO, "black", "lm")
    L.texto(70, 740, "ESTO?", 230, AMARILLO, "black", "lm")
    return L


def c():
    """La caja registradora y el niño: el truco de la caja."""
    L = Lienzo()
    caja_registradora(L, 1260, 560, 1.4, 1.0)
    for i, col in enumerate((FRESA, LIMON, MENTA, NARANJA_C)):
        piruleta(L, 1640 + (i % 2) * 130, 250 + (i // 2) * 190, 0.8, col)
    nino(L, 1700, 800, 0.9, CIAN, ojos_x=-1)
    L.texto(70, 300, "El truco", 180, BLANCO, "black", "lm")
    L.texto(70, 520, "de la", 150, BLANCO, "black", "lm")
    L.texto(70, 740, "CAJA", 240, NARANJA, "black", "lm")
    return L


def main(salida="out", idioma="es"):
    out = RAIZ / salida
    out.mkdir(parents=True, exist_ok=True)
    prefijo = "miniatura-004" if idioma == "es" else f"miniatura-004-{idioma}"
    if idioma != "es":
        from pqo.video import lienzo
        lienzo.TRADUCCION.update({"Lo dibujó": "Drawn by", "¿Dalí": "Did Dalí", "hizo": "make", "ESTO?": "THIS?",
                                  "El truco": "The", "de la": "checkout", "CAJA": "TRICK"})
    for nombre, f in (("a", a), ("b", b), ("c", c)):
        f().imagen().resize((1280, 720), Image.LANCZOS).save(out / f"{prefijo}-{nombre}.jpg", quality=93)
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))

"""Tres variantes de miniatura (1280x720) del vídeo 002, para «Probar y comparar» en YouTube."""
from __future__ import annotations

import importlib
import math
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from PIL import Image  # noqa: E402

from pqo.video.escenas_001 import globo  # noqa: E402
from pqo.video.escenas_002_apertura import (NORTE, SUR, bateria, bobina, iman_herradura, rana)  # noqa: E402
from pqo.video.escenas_002_b6 import campo_tierra, nucleo  # noqa: E402
from pqo.video.lienzo import AMARILLO, BLANCO, CIAN, FONDO, NARANJA, ROJO, VERDE, Lienzo  # noqa: E402


def a():
    """El imán que no se gasta: herradura enorme y pila infinita."""
    L = Lienzo()
    for k in range(6):  # líneas de campo
        L.circulo(1420, 560, 330 + 70 * k, borde=(30 + 8 * k, 60 + 10 * k, 90 + 10 * k), grosor=6)
    iman_herradura(L, 1420, 470, 2.9)
    L.texto(70, 280, "10 años", 210, BLANCO, "black", "lm")
    L.texto(70, 500, "sin pilas", 190, AMARILLO, "black", "lm")
    bateria(L, 420, 820, 1.0, VERDE, 1.6)
    L.texto(420, 820, "∞", 160, FONDO, "black", literal=True)
    return L


def b():
    """La rana que flota dentro de un imán."""
    L = Lienzo()
    bobina(L, 1360, 560, 0.7, 1.0, 900)
    rana(L, 1360, 480, 2.1, 1.0)
    L.texto(70, 300, "Un imán", 170, BLANCO, "black", "lm")
    L.texto(70, 510, "la hace", 170, BLANCO, "black", "lm")
    L.texto(70, 720, "FLOTAR", 230, AMARILLO, "black", "lm")
    return L


def c():
    """La Tierra con el núcleo al rojo: ¿un imán?"""
    L = Lienzo()
    campo_tierra(L, 1420, 560, 360, 0.3, 1.0)
    globo(L, 1420, 560, 360, 0.5)
    nucleo(L, 1420, 560, 360, 1.0, 0.0, flujo=True)
    L.texto(70, 330, "5.000 °C", 200, NARANJA, "black", "lm")
    L.texto(80, 560, "¿y es", 160, BLANCO, "black", "lm")
    L.texto(80, 760, "un imán?", 170, CIAN, "black", "lm")
    return L


def main(salida="out", idioma="es"):
    out = RAIZ / salida
    out.mkdir(parents=True, exist_ok=True)
    prefijo = "miniatura-002" if idioma == "es" else f"miniatura-002-{idioma}"
    if idioma != "es":
        from pqo.video import lienzo
        from pqo.video.videos import VIDEOS
        lienzo.TRADUCCION.update(importlib.import_module(VIDEOS["002"]["textos"][idioma]).TEXTOS)
    for nombre, f in (("a", a), ("b", b), ("c", c)):
        f().imagen().resize((1280, 720), Image.LANCZOS).save(out / f"{prefijo}-{nombre}.jpg", quality=93)
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))

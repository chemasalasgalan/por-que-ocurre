"""Genera tres variantes de miniatura (1280x720) para probarlas en YouTube Studio."""
from __future__ import annotations

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from PIL import Image  # noqa: E402

from pqo.video.escenas_001 import estelas, globo  # noqa: E402
from pqo.video.lienzo import AMARILLO, BLANCO, FONDO, NARANJA, ROJO, Lienzo  # noqa: E402


def a():
    """El dato, enorme, junto al planeta."""
    L = Lienzo()
    estelas(L, 3.1, 1.0, 60)
    globo(L, 1560, 560, 330, 0.6)
    L.texto(70, 330, "1.600", 440, AMARILLO, "black", "lm")
    L.texto(90, 610, "km/h", 190, BLANCO, "black", "lm")
    L.caja(470, 860, 800, 170, relleno=ROJO, radio=30)
    L.texto(470, 860, "y no lo notas", 104, BLANCO, "black")
    return L


def b():
    """La paradoja: todo corre y la taza no se mueve."""
    L = Lienzo()
    estelas(L, 1.7, 1.0, 70)
    x, y = 1380, 600
    L.elipse(x, y + 240, 400, 56, relleno=(196, 204, 214))
    L.elipse(x + 240, y + 20, 100, 124, borde=BLANCO, grosor=36)
    L.caja(x, y + 30, 470, 400, relleno=BLANCO, radio=110)
    L.elipse(x, y - 150, 212, 48, relleno=(120, 78, 48))
    L.texto(70, 250, "Vas a", 150, BLANCO, "black", "lm")
    L.texto(70, 500, "1.600", 360, AMARILLO, "black", "lm")
    L.texto(80, 730, "km/h", 150, BLANCO, "black", "lm")
    L.texto(70, 930, "¿y el café ni se mueve?", 96, NARANJA, "black", "lm")
    return L


def c():
    """La pregunta, con el planeta ocupando el encuadre."""
    L = Lienzo()
    globo(L, 960, 1180, 820, 0.9)
    estelas(L, 0.8, 0.9, 40)
    L.flecha(420, 300, 1500, 300, AMARILLO, 34, 110)
    L.texto(960, 150, "¿Por qué no lo notas?", 150, BLANCO, "black")
    L.caja(960, 530, 1240, 260, relleno=AMARILLO, radio=50)
    L.texto(960, 530, "1.600 km/h", 180, FONDO, "black")
    return L


def main(salida="out", idioma="es"):
    out = RAIZ / salida
    out.mkdir(parents=True, exist_ok=True)
    prefijo = "miniatura" if idioma == "es" else f"miniatura-{idioma}"
    if idioma != "es":  # los textos de las miniaturas se traducen como los de las escenas
        import importlib
        from pqo.video import lienzo
        lienzo.TRADUCCION.update(importlib.import_module(f"pqo.video.textos_{idioma}").TEXTOS)
    for nombre, f in (("a", a), ("b", b), ("c", c)):
        f().imagen().resize((1280, 720), Image.LANCZOS).save(out / f"{prefijo}-{nombre}.jpg", quality=93)
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))

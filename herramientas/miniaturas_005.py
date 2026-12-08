"""Tres variantes de miniatura (1280x720) del vídeo 005, en español e inglés, para «Probar y comparar» en YouTube.

A: «18 cént.» enorme junto a una moneda y una cesta. B: «×4 que un súper». C: la moneda de 100 yenes y «el truco».
Letra muy grande y colores de alto contraste para que se lea en un móvil. Sin logotipos reales.

Uso: python herramientas/miniaturas_005.py [carpeta]   (por defecto, recursos/miniaturas)
Deja miniatura-005-{a,b,c}.jpg, miniatura-005-en-{a,b,c}.jpg y 005-principal.jpg (la A en español).
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from PIL import Image  # noqa: E402

from pqo.video.escenas_005_apertura import (ORO, PLATA, ROSA, cesta, etiqueta, moneda, pila, porcion,  # noqa: E402
                                            producto)
from pqo.video.lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, Lienzo, mezcla  # noqa: E402

TEXTOS = {
    "es": {"a1": "18", "a2": "cént.", "moneda": "1 €", "b1": "×4", "b2": "que un", "b3": "súper", "b4": "4,5",
           "c1": "el", "c2": "TRUCO", "c3": "100 yenes"},
    "en": {"a1": "18¢", "a2": "", "moneda": "$1", "b1": "4×", "b2": "a super-", "b3": "market", "b4": "4.5",
           "c1": "the", "c2": "TRICK", "c3": "100 yen"},
}


def halo(L, x, y, r, color, pasos=5):
    """Anillos suaves detrás del objeto principal, para separarlo del fondo."""
    for k in range(pasos, 0, -1):
        L.circulo(x, y, r + 40 * k, relleno=mezcla(FONDO, color, 0.05 * (pasos - k + 1)))


def a(T):
    """«18 cént.» enorme, una moneda con su porción y una cesta."""
    L = Lienzo()
    halo(L, 1440, 400, 300, AMARILLO)
    moneda(L, 1440, 400, 300, T["moneda"], mezcla(ORO, GRIS, 0.35), tam=170)
    porcion(L, 1440, 400, 300 * 0.88, 0.18, CIAN)
    cesta(L, 1520, 820, 1.25, [("bote", CIAN), ("globo", ROSA), ("caja", NARANJA), ("rollo", BLANCO)])
    if T["a2"]:
        L.texto(50, 430, T["a1"], 520, AMARILLO, "black", "lm", literal=True)
        L.texto(80, 790, T["a2"], 220, BLANCO, "black", "lm", literal=True)
    else:
        L.texto(30, 540, T["a1"], 470, AMARILLO, "black", "lm", literal=True)
    return L


def b(T):
    """«×4 que un súper»: dos pilas de monedas, una cuatro veces más alta."""
    L = Lienzo()
    halo(L, 1450, 560, 330, CIAN)
    pila(L, 1250, 930, 4.5, 1.25, mezcla(ORO, GRIS, 0.4), paso=26)
    pila(L, 1620, 930, 18, 1.25, ORO, paso=26)
    L.texto(1250, 1010, T["b4"], 70, GRIS, "black", literal=True)
    L.texto(1620, 1010, "18", 70, AMARILLO, "black", literal=True)
    L.texto(40, 360, T["b1"], 480, AMARILLO, "black", "lm", literal=True)
    L.texto(70, 700, T["b2"], 150, BLANCO, "black", "lm", literal=True)
    L.texto(70, 870, T["b3"], 170, BLANCO, "black", "lm", literal=True)
    return L


def c(T):
    """La moneda de 100 yenes y «el truco»."""
    L = Lienzo()
    halo(L, 1380, 520, 360, BLANCO)
    moneda(L, 1380, 520, 360, "100", PLATA, tam=230, sakura=True)
    for i, (x, y, col) in enumerate(((1010, 180, AMARILLO), (1800, 240, CIAN), (1820, 880, NARANJA))):
        etiqueta(L, x, y, "100", 60, col)
    L.texto(70, 330, T["c1"], 200, BLANCO, "black", "lm", literal=True)
    L.texto(40, 590, T["c2"], 250, NARANJA, "black", "lm", literal=True)
    L.texto(80, 850, T["c3"], 100, mezcla(FONDO, PLATA, 0.9), "black", "lm", literal=True)
    return L


def main(salida: str = "recursos/miniaturas", idioma: str | None = None) -> int:
    """Sin idioma, genera los dos (uso local); el flujo de montaje pasa `out <idioma>`."""
    out = RAIZ / salida
    out.mkdir(parents=True, exist_ok=True)
    for id_, T in TEXTOS.items():
        if idioma and id_ != idioma:
            continue
        prefijo = "miniatura-005" if id_ == "es" else f"miniatura-005-{id_}"
        for nombre, f in (("a", a), ("b", b), ("c", c)):
            f(T).imagen().resize((1280, 720), Image.LANCZOS).save(out / f"{prefijo}-{nombre}.jpg", quality=93)
    if (out / "miniatura-005-a.jpg").exists():
        shutil.copyfile(out / "miniatura-005-a.jpg", out / "005-principal.jpg")
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))

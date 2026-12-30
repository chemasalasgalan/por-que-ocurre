"""Escenas de un vídeo largo cuyo fondo es un fotograma 3D (herramientas/blender/render_largo.py) y piezas 2D comunes.

escena("nombre3d", rótulos, extra) devuelve una escena normal de producir.py. Cada rótulo es
(línea, retraso, texto, x, y, tamaño, color[, duración]) y se ve hasta la línea siguiente, si no se da duración.
"""
from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image

from . import tierra
from .escenas_006_apertura import rotulo
from .lienzo import AMARILLO, BLANCO, ROJO, clamp, prog, rebote, suave


def escena(nombre3d, rotulos=(), extra=None, nombre=None):
    lineas = sorted({r[0] for r in rotulos})

    def f(L, t, dur, ctx):
        if extra:
            extra(L, t, dur, ctx)
        for r in rotulos:
            linea, d, texto, x, y, tam, color = r[:7]
            ini = max(0.0, ctx.rel(linea)) + d
            sig = [ctx.rel(n) for n in lineas if n > linea]
            fin = ini + r[7] if len(r) > 7 else (min(sig) if sig else dur + 9)
            fin = min([fin] + [q for q in (max(0.0, ctx.rel(o[0])) + o[1] for o in rotulos if o[3:5] == (x, y)) if q > ini])   # el nuevo quita al anterior
            if ini <= t < fin:
                rotulo(L, x, y, texto, tam, color, rebote(prog(t, ini, 0.3)))
    f.__name__ = nombre or nombre3d
    f.nombre3d = nombre3d
    return f


def fondo_3d(bloque: str, i: int) -> Image.Image | None:
    """Fotograma i del bloque. None si no se ha renderizado (pruebas sin 3D)."""
    base = os.environ.get("FOTOGRAMAS_3D")
    if not base:
        return None
    f = Path(base) / f"{bloque}-{i:05d}.jpg"
    if not f.exists():
        raise FileNotFoundError(f"falta el fotograma 3D {f.name}")
    im = Image.open(f).convert("RGB")
    return im if im.size == (1920, 1080) else im.resize((1920, 1080), Image.LANCZOS)


def tachon(L, x, y, r, p, color=ROJO, grosor=34):
    """Cruz de «descartado»."""
    if p <= 0:
        return
    a, b = clamp(p * 2), clamp(p * 2 - 1)
    L.linea(x - r, y - r, x - r + 2 * r * a, y - r + 2 * r * a, color, grosor)
    if b > 0:
        L.linea(x + r, y - r, x + r - 2 * r * b, y - r + 2 * r * b, color, grosor)


def velo(L, a=150, color=(8, 14, 26)):
    """Oscurece el fondo para que se lea lo que va encima."""
    if a > 2:
        L.caja(960, 540, 2100, 1240, relleno=color + (int(a),), radio=0)


@lru_cache(maxsize=6)
def _mapa(lon: float, lat: float, grados: float) -> Image.Image:
    """Mapa con relieve real; se amplía la altura, no el color, para que la costa salga nítida."""
    z = tierra.relieve()
    w, h = grados * 4, grados * 4 * 9 / 16
    cx, cy = ((lon + 180) % 360) * 4, (90 - lat) * 4
    m = int(w / 2 + 3)
    cols = np.arange(int(cx) - m, int(cx) + m + 1) % 1440
    f0, f1 = max(0, int(cy - h / 2) - 2), min(720, int(cy + h / 2) + 3)
    rec = Image.fromarray(z[f0:f1][:, cols].astype(np.float32), "F")
    x0, y0 = cx - w / 2 - (int(cx) - m), cy - h / 2 - f0
    zz = np.asarray(rec.transform((1600, 900), Image.EXTENT, (x0, y0, x0 + w, y0 + h), Image.BICUBIC))
    c = np.where((zz > 0)[..., None], tierra._rampa(np.maximum(zz, 0), tierra.TIERRA), tierra._rampa(np.minimum(zz, 0), tierra.MAR))
    gx, gy = np.gradient(zz, axis=1) * w / 100, np.gradient(zz, axis=0) * h / 60
    luz = np.clip(1 + (-gx + gy) / np.where(zz > 0, 900, 5000), 0.75, 1.25)
    return Image.fromarray(np.clip(c * luz[..., None], 0, 255).astype(np.uint8)).convert("RGBA")


class Mapa:
    """Mapa a pantalla completa que se va acercando a su centro."""

    def __init__(s, lon, lat, grados):
        s.lon, s.lat, s.g = lon, lat, grados

    def dibuja(s, L, t, dur, acerca=0.12):
        s.e = 1.0 + acerca * suave(t / max(dur, 0.1))
        im = _mapa(s.lon, s.lat, s.g)
        L.pegar(im.resize((int(1920 * s.e), int(1080 * s.e)), Image.BILINEAR), 960, 540)

    def xy(s, lon, lat):
        k = 1920 / s.g * s.e
        d = (lon - s.lon + 180) % 360 - 180
        return 960 + d * k, 540 - (lat - s.lat) * k


def chincheta(L, x, y, p, texto=None, color=AMARILLO, lado=1, tam=48):
    if p <= 0:
        return
    k = rebote(clamp(p))
    L.poligono([(x, y), (x - 24 * k, y - 58 * k), (x + 24 * k, y - 58 * k)], color)
    L.circulo(x, y - 74 * k, 33 * k, relleno=color, borde=BLANCO, grosor=5)
    if texto and p > 0.6:
        w = L.ancho_texto(texto, tam, "black") + tam * 1.1
        rotulo(L, x + lado * (w / 2 + 52), y - 74, texto, tam, color, rebote(prog(p, 0.6, 0.4)))


def titulo(L, t, numero, texto):
    """Cartela de capítulo: número grande y nombre de la historia."""
    p = rebote(prog(t, 0.05, 0.35))
    if p <= 0.05:
        return
    L.caja(960, 300, 1180 * p, 260 * p, relleno=(14, 18, 28), borde=AMARILLO, grosor=8, radio=44)
    L.circulo(560, 300, 92 * p, relleno=AMARILLO)
    L.texto(560, 300, numero, 130 * p, (14, 18, 28), "black", literal=True)
    L.texto(1070, 300, texto, 108 * p, BLANCO, "black")

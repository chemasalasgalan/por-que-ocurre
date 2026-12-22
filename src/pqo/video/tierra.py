"""La Tierra con su relieve real: globo que gira y mapa con el mar en otro sitio.

Relieve: ETOPO1 (NOAA, dominio público), recursos/mapas/relieve-025.npz (herramientas/relieve.py).

Mar sin giro: con la roca quieta, el nivel del mar baja en el ecuador y sube en los polos como
A·sen²(latitud) + C. C sale de conservar el volumen de agua y A, de que en el ecuador falten 8 km, la cifra
del cálculo de Witold Fraczek (Esri) que cuenta el guion. Es una recreación, no su mapa.
"""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image

ARCHIVO = Path(__file__).resolve().parents[3] / "recursos" / "mapas" / "relieve-025.npz"
CAIDA_ECUADOR = 8000.0

MAR = [(-9000, (8, 30, 66)), (-5000, (14, 54, 104)), (-2500, (22, 86, 148)), (-300, (40, 132, 190)), (0, (104, 196, 226))]
TIERRA = [(0, (92, 160, 84)), (400, (120, 176, 92)), (1200, (190, 178, 112)), (2600, (160, 122, 84)), (4500, (230, 226, 222)),
          (8000, (250, 250, 252))]
FONDO_SECO = [(0, (232, 206, 142)), (1500, (214, 176, 110)), (4000, (184, 134, 84)), (8000, (150, 100, 66))]


@lru_cache(maxsize=1)
def relieve():
    z = np.load(ARCHIVO)["z"].astype(np.float32)[:, :-1]
    return (z[:-1] + z[1:]) / 2                                  # 720 x 1440, centros de celda


@lru_cache(maxsize=1)
def _latitudes():
    return np.radians(90 - (np.arange(720) + 0.5) * 0.25)


def _volumen(z, mar):
    """Volumen de agua, en unidades de altura por área."""
    w = np.cos(_latitudes())[:, None]
    return float((np.maximum(mar - z, 0) * w).sum())


@lru_cache(maxsize=64)
def nivel(k: float):
    """Altura del mar por latitud, con k = 0 (hoy) a 1 (sin giro)."""
    z = relieve()
    if k <= 0:
        return np.zeros(720, np.float32)
    v0 = _volumen(z, np.zeros((720, 1), np.float32))
    s2 = np.sin(_latitudes()) ** 2

    def resuelve(A):
        lo, hi = -A, 0.0
        for _ in range(26):
            c = (lo + hi) / 2
            if _volumen(z, (A * s2 + c)[:, None].astype(np.float32)) > v0:
                hi = c
            else:
                lo = c
        return (lo + hi) / 2
    return (_amplitud() * k * s2 + resuelve(_amplitud() * k)).astype(np.float32)


@lru_cache(maxsize=1)
def _amplitud():
    z = relieve()
    v0 = _volumen(z, np.zeros((720, 1), np.float32))
    s2 = np.sin(_latitudes()) ** 2
    lo, hi = 8000.0, 40000.0
    for _ in range(20):                                       # con C = -8 km, ¿qué A conserva el agua?
        A = (lo + hi) / 2
        if _volumen(z, (A * s2 - CAIDA_ECUADOR)[:, None].astype(np.float32)) > v0:
            hi = A
        else:
            lo = A
    return (lo + hi) / 2


def _rampa(v, tabla):
    x = [p for p, _ in tabla]
    return np.stack([np.interp(v, x, [c[i] for _, c in tabla]) for i in range(3)], -1)


@lru_cache(maxsize=40)
def mapa(k: float = 0.0):
    """Mapa en color (720x1440x3, uint8) con el mar en su sitio nuevo; el fondo del mar seco va en ocre."""
    z = relieve()
    mar = nivel(k)[:, None]
    h = z - mar
    c = np.where((h > 0)[..., None], np.where((z > 0)[..., None], _rampa(np.maximum(z, 0), TIERRA),
                                              _rampa(np.maximum(h, 0), FONDO_SECO)), _rampa(np.minimum(h, 0), MAR))
    gx = np.roll(z, -1, 1) - np.roll(z, 1, 1)
    gy = np.vstack([z[1:], z[-1:]]) - np.vstack([z[:1], z[:-1]])
    seco = h > 0
    luz = np.clip(1 + (-gx + gy) / np.where(seco, 5200, 16000), 0.72, 1.28)
    hielo = (z > 0) & seco & ((np.degrees(_latitudes())[:, None] < -63))
    c = np.where(hielo[..., None], np.array([236, 243, 250]), c)
    return np.clip(c * luz[..., None], 0, 255).astype(np.uint8)


def paso(k: float) -> float:
    return round(max(0.0, min(1.0, k)) * 24) / 24


@lru_cache(maxsize=6)
def _malla(R: int, inclina: float):
    n = 2 * R + 1
    y, x = np.mgrid[0:n, 0:n].astype(np.float32)
    x, y = (x - R) / R, (R - y) / R
    r2 = x * x + y * y
    z = np.sqrt(np.maximum(0, 1 - r2))
    ci, si = np.cos(inclina), np.sin(inclina)
    y2, z2 = y * ci + z * si, z * ci - y * si
    fila = np.clip(((np.pi / 2 - np.arcsin(np.clip(y2, -1, 1))) / np.pi * 720).astype(np.int32), 0, 719)
    lon = np.arctan2(x, z2)
    luz = np.clip(0.42 + 0.75 * (0.62 * z - 0.45 * x + 0.40 * y), 0.25, 1.12)
    borde = np.clip((1 - np.sqrt(r2)) * R, 0, 1)
    return fila, lon, luz[..., None], (borde * 255).astype(np.uint8)


def globo(R: int, lon0: float, k: float = 0.0, inclina: float = 0.25) -> Image.Image:
    """Imagen RGBA del globo de radio R centrado en la longitud lon0 (grados); k mueve el mar."""
    fila, lon, luz, alfa = _malla(int(R), inclina)
    col = (((np.degrees(lon) + lon0 + 180) % 360) * 4).astype(np.int32) % 1440
    c = np.clip(mapa(paso(k))[fila, col] * luz, 0, 255).astype(np.uint8)
    return Image.fromarray(np.dstack([c, alfa]), "RGBA")


def plano(ancho: int, k: float = 0.0) -> Image.Image:
    return Image.fromarray(mapa(paso(k))).resize((ancho, ancho // 2), Image.LANCZOS)

"""Short «globos3d»: el mismo guion, voz y datos que «globos», con las escenas en 3D (herramientas/blender/globos3d.py)."""
from __future__ import annotations

from .comun import BLANCO
from .short_globos import CIERRE, EFECTOS, GANCHO, GUION  # noqa: F401
from .short_onoda import _fondo3d
from .short_s1 import AMARILLO, ROJO, _pop, _t


def gancho(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t > dur * 0.62:
        _t(d, S, 540, 385, "TOO WELL!", 130 * _pop(t, dur * 0.62), ROJO)


def sueno(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t < dur * 0.44:
        _t(d, S, 540, 330, "CALIFORNIA, 1982", 88 * _pop(t), AMARILLO)


def plan(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    pasos = (("1. FLOAT AWAY", 0.05), ("2. POP BALLOONS", 0.42), ("3. COME DOWN", 0.76))
    s, ini = [p for p in pasos if t >= p[1] * dur or p is pasos[0]][-1]
    _t(d, S, 540, 330, s, 92 * _pop(t, ini * dur), AMARILLO)


def sube(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t > 1.0:
        _t(d, S, 540, 330, "WHOOOSH!", 128 * _pop(t, 1.0), BLANCO)


def avion(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t < dur * 0.40:
        if t > 0.3:
            _t(d, S, 540, 330, "16,000 FT", 124 * _pop(t, 0.3), AMARILLO)
    elif t < dur * 0.62:
        _t(d, S, 540, 330, "UH... WHAT?", 112 * _pop(t, dur * 0.40), BLANCO)


def pistola(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    for ini, x, y in ((0.4, 700, 420), (0.8, 330, 520), (1.15, 640, 330)):
        if ini < t < ini + 0.4:
            _t(d, S, x, y, "POP!", 120 * _pop(t, ini), ROJO)
    if t > 1.75:
        _t(d, S, 540, 330, "OOPS.", 140 * _pop(t, 1.75), AMARILLO)


def cable(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t > 2.1:
        _t(d, S, 540, 330, "BLACKOUT!", 118 * _pop(t, 2.1), AMARILLO)


def final(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t > dur * 0.5:
        _t(d, S, 540, 320, "NEVER AGAIN.", 104 * _pop(t, dur * 0.5), AMARILLO)
        _t(d, S, 540, 430, "DON'T TRY THIS!", 76 * _pop(t, dur * 0.5), ROJO)

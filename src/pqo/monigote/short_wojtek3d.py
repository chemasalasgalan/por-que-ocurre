"""Short «wojtek3d»: el mismo guion, voz y datos que «wojtek», con las escenas en 3D (herramientas/blender/wojtek3d.py)."""
from __future__ import annotations

from .comun import BLANCO
from .short_onoda import _fondo3d
from .short_s1 import AMARILLO, ROJO, VERDE, _pop, _t
from .short_wojtek import CIERRE, EFECTOS, GANCHO, GUION, SE_ESCRIBE  # noqa: F401


def gancho(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t > 1.5:
        _t(d, S, 540, 535, "OFFICIALLY.", 108 * _pop(t, 1.5), AMARILLO)


def cachorro(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    _t(d, S, 540, 500, "IRAN, 1942", 84 * _pop(t), BLANCO)
    if t > 2.4:
        _t(d, S, 540, 625, "WOJTEK", 124 * _pop(t, 2.4), AMARILLO)


def barco(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t < dur * 0.5:
        _t(d, S, 540, 535, "TO ITALY", 100 * _pop(t), BLANCO)
    else:
        _t(d, S, 540, 535, "ENLIST FIRST!", 100 * _pop(t, dur * 0.5), ROJO)


def alistado(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t > 0.9:
        _t(d, S, 540, 535, "ENLISTED!", 122 * _pop(t, 0.9), VERDE)


def numero(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t < 1.2:
        _t(d, S, 540, 535, "RANK: PRIVATE", 82 * _pop(t, 0.2), BLANCO)
    else:
        _t(d, S, 540, 535, "OWN NUMBER", 96 * _pop(t, 1.2), AMARILLO)


def cajas(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    _t(d, S, 540, 500, "MONTE CASSINO, 1944", 68 * _pop(t), BLANCO)
    if t > 1.4:
        _t(d, S, 540, 605, "WITNESSES SAY...", 80 * _pop(t, 1.4), AMARILLO)


def cabo(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t > 0.6:
        _t(d, S, 540, 535, "CORPORAL!", 124 * _pop(t, 0.6), AMARILLO)


def insignia(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t > 1.0:
        _t(d, S, 540, 535, "THE NEW BADGE", 88 * _pop(t, 1.0), AMARILLO)

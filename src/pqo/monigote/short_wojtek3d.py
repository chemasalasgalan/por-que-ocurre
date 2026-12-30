"""Short «wojtek3d»: el mismo guion, voz y datos que «wojtek», con las escenas en 3D (herramientas/blender/wojtek3d.py)."""
from __future__ import annotations

from .comun import BLANCO
from .short_onoda import _fondo3d
from .short_s1 import AMARILLO, ROJO, VERDE, _pop, _t
from .short_wojtek import CIERRE, SE_ESCRIBE  # noqa: F401
from .short_wojtek import EFECTOS as _EF

GANCHO = {"en": ("THIS BEAR HAD", "AN ARMY RANK."), "es": ("ESTE OSO TENÍA", "RANGO MILITAR.")}

GUION = {
    "en": [
        ("This bear had a rank, an army number, and even got promoted.", "gancho"),
        ("In 1942, in Iran, Polish soldiers adopted an orphaned bear cub.", "huerfano"),
        ("They named him Voytek.", "cachorro"),
        ("Then the company went to Italy.", "barco"),
        ("But to go with them, he had to be enlisted.", "papeles"),
        ("So they did it. They enlisted the bear.", "alistado"),
        ("He became a private, with his own number.", "numero"),
        ("In 1944, at Monte Cassino, witnesses say he carried crates of artillery shells.", "cajas"),
        ("He was promoted to corporal.", "cabo"),
        ("And his company's new badge? A bear carrying a shell.", "insignia"),
    ],
    "es": [
        ("Este oso tenía rango, número de soldado y hasta lo ascendieron.", "gancho"),
        ("En mil novecientos cuarenta y dos, en Irán, unos soldados polacos adoptan a un osezno huérfano.", "huerfano"),
        ("Lo llaman Voytek.", "cachorro"),
        ("Entonces, la compañía se va a Italia.", "barco"),
        ("Pero para ir con ellos, el oso tenía que estar alistado.", "papeles"),
        ("Y eso hicieron. Alistaron al oso.", "alistado"),
        ("Soldado raso, con su propio número.", "numero"),
        ("En el cuarenta y cuatro, en Monte Cassino, hay testigos que dicen que cargaba cajas de munición de artillería.", "cajas"),
        ("Lo ascendieron a cabo.", "cabo"),
        ("¿Y el nuevo emblema de su compañía? Un oso con un proyectil.", "insignia"),
    ],
}

EFECTOS = {**_EF, "gancho": [(0.9, "toque"), (1.7, "toque2"), (2.6, "impacto")], "huerfano": [(0.2, "toque")],
           "cachorro": [(0.3, "impacto")], "barco": [(0.2, "silbido")], "papeles": [(0.9, "toque2")]}


def gancho(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    for i, s in enumerate(("RANK", "NUMBER", "PROMOTED!")):
        ini = dur * (0.27, 0.52, 0.78)[i]
        if ini < t < dur * (0.52, 0.78, 9)[i]:
            _t(d, S, 540, 535, s, 118 * _pop(t, ini), (BLANCO, BLANCO, AMARILLO)[i])


def huerfano(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t < dur * 0.6:
        _t(d, S, 540, 385, "IRAN, 1942", 96 * _pop(t), BLANCO)


def cachorro(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t > 0.3:
        _t(d, S, 540, 385, "WOJTEK", 140 * _pop(t, 0.3), AMARILLO)


def barco(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    _t(d, S, 540, 385, "TO ITALY", 110 * _pop(t), BLANCO)


def papeles(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t > 0.9:
        _t(d, S, 540, 385, "SOLDIERS ONLY?", 100 * _pop(t, 0.9), ROJO)


def alistado(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t > 0.9:
        _t(d, S, 540, 385, "ENLISTED!", 122 * _pop(t, 0.9), VERDE)


def numero(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t < 1.2:
        _t(d, S, 540, 385, "RANK: PRIVATE", 82 * _pop(t, 0.2), BLANCO)
    else:
        _t(d, S, 540, 385, "OWN NUMBER", 96 * _pop(t, 1.2), AMARILLO)


def cajas(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    _t(d, S, 540, 330, "MONTE CASSINO, 1944", 68 * _pop(t), BLANCO)
    if t > 1.4:
        _t(d, S, 540, 430, "WITNESSES SAY...", 80 * _pop(t, 1.4), AMARILLO)


def cabo(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t > 0.6:
        _t(d, S, 540, 385, "CORPORAL!", 124 * _pop(t, 0.6), AMARILLO)


def insignia(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t > 1.0:
        _t(d, S, 540, 330, "THE NEW BADGE", 80 * _pop(t, 1.0), AMARILLO)

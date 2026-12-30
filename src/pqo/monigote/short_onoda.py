"""Short «onoda»: el soldado que siguió en guerra hasta 1974. Primer Short con las escenas en 3D.

Los fotogramas los hace Blender (herramientas/blender/onoda.py) y llegan en la carpeta FOTOGRAMAS_3D; aquí se
pegan y se ponen los rótulos. Fuentes en guiones-monigote/onoda/publicacion-en.txt.
"""
from __future__ import annotations

import os
from pathlib import Path

from PIL import Image

from .short_s1 import AMARILLO, ROJO, _pop, _t

BLANCO = (255, 255, 255)
GANCHO = {"en": ("WWII ENDED IN 1945.", "NOT FOR HIM."), "es": ("LA GUERRA ACABÓ EN 1945.", "PARA ÉL, NO.")}

GUION = {
    "en": [
        ("World War Two ended in 1945. This soldier kept fighting until 1974.", "gancho"),
        ("In 1944, Hiroo Onoda was sent to a small island in the Philippines.", "isla"),
        ("His orders? Never surrender.", "orden"),
        ("In 1945, the war ended. Leaflets fell from the sky.", "panfletos"),
        ("But he thought it was a trick.", "truco"),
        ("So he stayed in the jungle for almost twenty-nine years.", "anos"),
        ("And his war cost lives on the island.", "aldea"),
        ("In 1974, a young traveler finally found him.", "viajero"),
        ("But he still said no. Only his commander could stop him.", "no"),
        ("So his old commander flew in, and gave him the order in person.", "comandante"),
        ("And after almost three decades, his war was over.", "final"),
    ],
    "es": [
        ("La Segunda Guerra Mundial acabó en el cuarenta y cinco. Este soldado siguió luchando hasta el setenta y cuatro.", "gancho"),
        ("En mil novecientos cuarenta y cuatro, mandan a Hiroo Onoda a una pequeña isla de Filipinas.", "isla"),
        ("¿Sus órdenes? No rendirse jamás.", "orden"),
        ("En el cuarenta y cinco, la guerra termina. Y del cielo caen panfletos.", "panfletos"),
        ("Pero él cree que es una trampa.", "truco"),
        ("Así que se queda en la selva casi veintinueve años.", "anos"),
        ("Y su guerra costó vidas en la isla.", "aldea"),
        ("En el setenta y cuatro, un joven viajero por fin lo encuentra.", "viajero"),
        ("Y aun así, dice que no. Solo su comandante puede pararlo.", "no"),
        ("Así que su antiguo comandante vuela hasta allí y le da la orden en persona.", "comandante"),
        ("Y después de casi tres décadas, su guerra se acabó.", "final"),
    ],
}

CIERRE = {
    "en": {"voz": "Would you have believed the leaflets? Tell me in the comments.",
           "pantalla": ("WOULD YOU HAVE", "BELIEVED THEM?"), "abajo": "SUBSCRIBE FOR MORE STORIES"},
    "es": {"voz": "¿Tú te habrías creído los panfletos? Dímelo en los comentarios.",
           "pantalla": ("¿TÚ LO HABRÍAS", "CREÍDO?"), "abajo": "SUSCRÍBETE PARA MÁS HISTORIAS"},
}

EFECTOS = {
    "gancho": [(0.15, "toque"), (2.4, "impacto")],
    "isla": [(0.3, "toque")],
    "orden": [(0.8, "impacto")],
    "aldea": [],
    "panfletos": [(0.4, "toque"), (1.6, "barrido")],
    "truco": [(0.8, "toque2")],
    "anos": [(0.4, "toque"), (1.4, "toque"), (2.4, "toque"), (3.4, "toque")],
    "viajero": [(0.6, "toque2")],
    "no": [(0.2, "impacto")],
    "comandante": [(0.9, "toque")],
    "final": [(0.3, "impacto")],
}


def _fondo3d(d, T, S):
    carpeta = os.environ.get("FOTOGRAMAS_3D")
    fs = sorted(Path(carpeta).glob("*.jpg")) if carpeta else []
    if not fs:                                            # sin render: fondo liso, para las pruebas
        d.rectangle([0, 0, 1080 * S, 1920 * S], fill=(60, 120, 90))
        return
    i = int(T * 30 + 1e-6)
    p = Path(carpeta) / f"{i:05d}.jpg"
    if not p.exists():                                    # el más cercano por debajo (final congelado)
        p = max((q for q in fs if int(q.stem) <= i), default=fs[0], key=lambda q: int(q.stem))
    d._image.paste(Image.open(p).convert("RGB").resize((1080 * S, 1920 * S), Image.BICUBIC))


def gancho(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t > dur * 0.55:
        _t(d, S, 540, 535, "1974?!", 170 * _pop(t, dur * 0.55), ROJO)


def isla(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    _t(d, S, 540, 385, "PHILIPPINES, 1944", 74 * _pop(t), AMARILLO)


def orden(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t > 0.8:
        _t(d, S, 540, 385, "NEVER SURRENDER", 82 * _pop(t, 0.8), ROJO)


def aldea(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)


def panfletos(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    _t(d, S, 540, 385, "1945: IT'S OVER", 90 * _pop(t), AMARILLO)


def truco(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t > 0.7:
        _t(d, S, 540, 385, "A TRICK!", 120 * _pop(t, 0.7), ROJO)


def anos(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    ano = 1945 + round(29 * min(1.0, t / max(dur * 0.85, 0.1)))
    _t(d, S, 540, 385, str(ano), 150, AMARILLO)


def viajero(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    _t(d, S, 540, 385, "FOUND!", 120 * _pop(t, 0.4), AMARILLO)


def no(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    if t < 1.4:
        _t(d, S, 540, 385, "NO.", 150 * _pop(t), ROJO)
    else:
        _t(d, S, 540, 385, "NOT WITHOUT ORDERS", 64 * _pop(t, 1.4), BLANCO)


def comandante(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    _t(d, S, 540, 385, "HIS OLD COMMANDER", 68 * _pop(t), AMARILLO)


def final(d, t, dur, T, S, idioma):
    _fondo3d(d, T, S)
    _t(d, S, 540, 385, "MISSION OVER", 100 * _pop(t, 0.3), AMARILLO)

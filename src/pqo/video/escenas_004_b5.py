"""Bloque 5 del vídeo 004: la venta de 2006 y por qué un caramelo necesitaba a Dalí."""
from __future__ import annotations

import math

from .escenas_004_apertura import (FRESA, LIMON, MENTA, NARANJA_C, PANEL, caja_registradora, contador, flor,
                                   garabato, gotas, mano, nino, piruleta, reloj_blando, titulo)
from .escenas_004_b1 import fabrica
from .escenas_004_b2 import radio
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale


def venta(L, t, dur, ctx):
    """1-3: 2006, la venta a Perfetti Van Melle por unos 400 millones; Bernat murió en 2003."""
    r2, r3 = ctx.rel(2), ctx.rel(3)
    a = sale(prog(t, 0.05, 0.4))
    L.texto(960, 160, "2006", 110, mezcla(FONDO, AMARILLO, a), "black", literal=True)
    if t > r2:
        p = sale(prog(t, r2, 0.4))
        L.caja(560, 450, 640 * p, 150 * p, relleno=PANEL, radio=30)
        L.texto(560, 450, "Perfetti Van Melle", 48 * p, BLANCO, "black", literal=True)
        L.texto(560, 540, "Italia · Países Bajos", 36 * p, GRIS, "extrabold")
        contador(L, 1360, 440, 400 * sale(prog(t, r2 + 0.6, 1.4)), 150, AMARILLO)
        L.texto(1360, 560, "millones de euros (aprox.)", 40 * p, GRIS, "extrabold")
    if t > r3:
        g = sale(prog(t, r3, 0.4))
        L.caja(960, 780, 860 * g, 90 * g, relleno=PANEL, radio=30)
        L.texto(960, 780, "Enric Bernat · 1923–2003", 44 * g, BLANCO, "black", literal=True)


def hoy(L, t, dur, ctx):
    """4-6: hoy, doce millones al día; la sede sigue en Sant Esteve; el caramelo es casi el mismo."""
    r5, r6 = ctx.rel(5), ctx.rel(6)
    contador(L, 560, 380, 12_000_000 * sale(prog(t, 0.05, 1.4)), 110, AMARILLO)
    L.texto(560, 490, "cada día", 54, mezcla(FONDO, BLANCO, sale(prog(t, 0.3, 0.3))), "black")
    if t > r5:
        p = sale(prog(t, r5, 0.5))
        fabrica(L, 1380, 420, 0.7 * p, 1.0, ctx.T)
        L.texto(1380, 660, "Sant Esteve Sesrovires", 40 * p, CIAN, "black", literal=True)
    if t > r6:
        g = rebote(prog(t, r6, 0.4))
        L.caja(960, 770, 1200 * g, 90 * g, relleno=PANEL, radio=30)
        L.texto(960, 770, "una bola · un palo · una flor", 46 * g, AMARILLO, "black")


def por_que(L, t, dur, ctx):
    """7-8: ¿por qué necesitaba a Dalí? Cómo se llama, dónde está y cómo se ve."""
    r8 = ctx.rel(8)
    a = sale(prog(t, 0.05, 0.4))
    L.texto(960, 300, "¿Por qué necesitaba a Dalí?", 84, mezcla(FONDO, AMARILLO, a), "black")
    if t > r8:
        for i, s in enumerate(["cómo se llama", "dónde está", "cómo se ve"]):
            p = rebote(prog(t, r8 + 1.2 + 0.5 * i, 0.4))
            if p < 0.05:
                continue
            x = 480 + i * 480
            L.caja(x, 600, 400 * p, 140 * p, relleno=PANEL, borde=CIAN, grosor=4, radio=34)
            L.texto(x, 600, s, 44 * p, BLANCO, "black")


def resumen(L, t, dur, ctx):
    """9-12: el palo, la radio, la caja registradora y Dalí: cuatro piezas."""
    piezas = [(ctx.rel(9), "el palo"), (ctx.rel(10), "el nombre"), (ctx.rel(11), "la caja"), (ctx.rel(12), "la cara")]
    for i, (ini, s) in enumerate(piezas):
        if t < ini:
            continue
        p = rebote(prog(t, ini, 0.45))
        x = 300 + i * 440
        y = 420
        if i == 0:
            piruleta(L, x, y - 20, 1.1 * p)
        elif i == 1:
            radio(L, x, y, 0.55 * p, ctx.T)
        elif i == 2:
            caja_registradora(L, x, y, 0.6 * p, 0.6)
        else:
            flor(L, x, y, 130 * p, giro=ctx.T * 0.2)
        L.texto(x, 700, s, 50 * p, AMARILLO, "black")


def proxima_vez(L, t, dur, ctx):
    """13: la obra de Dalí que más gente ha tenido en la mano."""
    caja_registradora(L, 520, 540, 0.9, 0.6)
    for i in range(5):
        p = rebote(prog(t, 0.2 + 0.1 * i, 0.4))
        piruleta(L, 900 + i * 100, 520, 0.5 * p, envuelta=True, flor_arriba=True)
    q = sale(prog(t, 1.0, 0.6))
    mano(L, 1500, 560 - 40 * q, 0.9 * q)
    piruleta(L, 1500, 420 - 40 * q, 0.7 * q, envuelta=True, flor_arriba=True)
    g = sale(prog(t, 1.6, 0.5))
    L.texto(960, 160, "la obra de Dalí con más público", 62, mezcla(FONDO, AMARILLO, g), "black")


def final(L, t, dur, ctx):
    """14: el vídeo de los imanes y suscribirse."""
    a = sale(prog(t, 0.05, 0.4))
    L.caja(660, 460, 640 * a, 360 * a, relleno=PANEL, borde=CIAN, grosor=5, radio=30)
    L.texto(660, 400, "¿Por qué un imán", 46 * a, BLANCO, "black")
    L.texto(660, 470, "no se gasta nunca?", 46 * a, BLANCO, "black")
    b = rebote(prog(t, 1.0, 0.4))
    L.caja(1360, 460, 420 * b, 120 * b, relleno=ROJO, radio=30)
    L.texto(1360, 460, "Suscríbete", 54 * b, BLANCO, "black")


ESCENAS = [(1, venta, "impacto"), (4, hoy, "barrido"), (7, por_que, "silbido"), (9, resumen, "barrido"),
           (13, proxima_vez, "barrido"), (14, final, "barrido")]

EFECTOS = [(2, 0.6, "toque"), (3, 0.1, "toque2"), (5, 0.2, "toque"), (8, 1.2, "toque"), (9, 0.0, "toque2"),
           (10, 0.0, "toque2"), (11, 0.0, "toque2"), (12, 0.0, "impacto")]

SILENCIOS = [(7, 0.6)]

MOSTRAR = {"perfeti": "Perfetti", "mele": "Melle"}

CLAVES = {"2006": "amarillo", "millones": "amarillo", "dali": "amarillo", "palo": "amarillo", "radio": "cian",
          "registradora": "amarillo", "flor": "amarillo", "amarilla": "amarillo", "iman": "cian",
          "suscribete": "naranja", "mentos": "cian"}

PLANOS = {6: (1.12, 960, 700), 12: (1.15, 960, 700)}

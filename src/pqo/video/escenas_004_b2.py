"""Bloque 2 del vídeo 004: el nombre que llegó por la radio y el truco de la caja registradora."""
from __future__ import annotations

import math

from .escenas_004_apertura import (FRESA, LIMON, MENTA, NARANJA_C, PANEL, adulto, caja_registradora, contador,
                                   nino, piruleta, tarro, titulo)
from .escenas_004_b1 import fabrica
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale


def radio(L, x, y, e=1.0, T=0.0, ondas=1.0):
    """Radio antigua con ondas de sonido."""
    k = e
    L.caja(x, y, 420 * k, 260 * k, relleno=(150, 100, 70), radio=40)
    L.circulo(x - 90 * k, y, 80 * k, relleno=(90, 60, 45))
    for i in range(5):
        L.linea(x - 150 * k, y - 50 * k + i * 25 * k, x - 30 * k, y - 50 * k + i * 25 * k, (120, 80, 60), 5 * k)
    L.caja(x + 100 * k, y - 40 * k, 140 * k, 50 * k, relleno=(230, 210, 160), radio=8)
    L.circulo(x + 70 * k, y + 60 * k, 22 * k, relleno=(230, 210, 160))
    L.circulo(x + 130 * k, y + 60 * k, 22 * k, relleno=(230, 210, 160))
    for j in range(3):
        q = (T * 0.8 + j / 3) % 1
        r = (240 + 160 * q) * k
        a = (1 - q) * ondas
        for s in range(-3, 4):
            ang = -math.pi / 2 + s * 0.12
            L.circulo(x + math.cos(ang) * r * 0.2 + 250 * k * q, y + math.sin(ang) * r * 0.3, 8 * k,
                      relleno=mezcla(FONDO, AMARILLO, a))


def agencia(L, t, dur, ctx):
    """1-2: principios de los sesenta, una agencia busca otro nombre; la respuesta llega por la radio."""
    r2 = ctx.rel(2)
    a = sale(prog(t, 0.05, 0.4))
    L.texto(960, 160, "principios de los años sesenta", 56, mezcla(FONDO, GRIS, a), "black")
    for i, s in enumerate(["GOL", "¿?", "¿?"]):
        p = rebote(prog(t, 0.4 + 0.3 * i, 0.4))
        L.caja(500 + i * 460, 420, 360 * p, 160 * p, relleno=PANEL, radio=30)
        L.texto(500 + i * 460, 420, s, 80 * p, mezcla(PANEL, BLANCO if i else GRIS, p), "black", literal=True)
    if t > r2:
        radio(L, 960, 700, 0.8 * rebote(prog(t, r2, 0.4)), ctx.T)


def jingle(L, t, dur, ctx):
    """3-6: un anuncio repetía «Chupa Chups»; viene de chupar; «Es redondo y dura mucho»."""
    r4, r5, r6 = ctx.rel(4), ctx.rel(5), ctx.rel(6)
    radio(L, 520, 500, 1.0, ctx.T)
    for i in range(4):
        p = sale(prog(t, 0.3 + 0.45 * i, 0.3))
        y = 260 + i * 110
        L.texto(1260 + 30 * math.sin(ctx.T * 3 + i), y, "¡Chupa Chups!", 64 * p, mezcla(FONDO, NARANJA, p), "black",
                literal=True)
    if t > r5:
        q = sale(prog(t, r5, 0.4))
        L.caja(1260, 730, 620 * q, 90, relleno=PANEL, radio=28)
        L.texto(1260, 730, "de «chupar»", 46 * q, AMARILLO, "black")
    if t > r6:
        g = rebote(prog(t, r6, 0.4))
        L.caja(960, 160, 1100 * g, 120 * g, relleno=PANEL, borde=AMARILLO, grosor=5, radio=40)
        L.texto(960, 160, "«Es redondo y dura mucho»", 58 * g, BLANCO, "black")


def mostrador(L, t, dur, ctx):
    """7-9: el truco fue dónde colocarlo; antes, tarros detrás del mostrador; Bernat hizo lo contrario."""
    r8, r9 = ctx.rel(8), ctx.rel(9)
    titulo(L, t, "El truco: dónde estaba el caramelo", 140, 62, AMARILLO)
    if t > r8:
        p = sale(prog(t, r8, 0.4))
        for i in range(3):
            tarro(L, 520 + i * 260, 360, 0.8 * p)
        L.caja(780, 600, 900, 120, relleno=(120, 90, 70), radio=14)  # mostrador
        nino(L, 1540, 560, 0.8 * p, CIAN)
        L.texto(1540, 420, "?", 70 * p, mezcla(FONDO, GRIS, p), "black", literal=True)
        L.texto(780, 760, "lejos de los niños", 44 * p, mezcla(FONDO, GRIS, p), "extrabold")
    if t > r9:
        g = rebote(prog(t, r9, 0.4))
        L.caja(960, 770, 820 * g, 90 * g, relleno=ROJO, radio=30)
        L.texto(960, 770, "Bernat hizo lo contrario", 46 * g, BLANCO, "black")


def altura(L, t, dur, ctx):
    """10-11: junto a la caja, a la altura de los ojos de un niño; mientras los padres pagan."""
    r11 = ctx.rel(11)
    caja_registradora(L, 760, 520, 1.0, 0.5 + 0.5 * math.sin(ctx.T * 3))
    for i in range(4):
        p = rebote(prog(t, 0.3 + 0.1 * i, 0.4))
        piruleta(L, 1100 + i * 70, 560, 0.45 * p, [FRESA, LIMON, MENTA, NARANJA_C][i])
    nino(L, 1420, 560, 1.0 * sale(prog(t, 0.2, 0.4)), CIAN, ojos_x=-1)
    y_ojos = 554
    q = sale(prog(t, 0.9, 0.5))
    L.linea(1390, y_ojos, 1390 - 200 * q, y_ojos, mezcla(FONDO, AMARILLO, q * 0.8), 4)
    L.texto(1300, 410, "a la altura de sus ojos", 40, mezcla(FONDO, AMARILLO, q), "black")
    if t > r11:
        p = sale(prog(t, r11, 0.5))
        adulto(L, 1700, 330, 0.9 * p)
        L.texto(1700, 770, "pagando…", 40, mezcla(FONDO, GRIS, p), "extrabold")


def impulso(L, t, dur, ctx):
    """12-13: la compra por impulso: barato, visible, al alcance; nadie dice que no."""
    r13 = ctx.rel(13)
    titulo(L, t, "Compra por impulso", 140, 72, AMARILLO)
    cosas = [("barato", AMARILLO), ("visible", CIAN), ("al alcance", NARANJA), ("al pagar", VERDE)]
    for i, (s, c) in enumerate(cosas):
        p = rebote(prog(t, 0.4 + 0.35 * i, 0.4))
        x = 360 + i * 400
        L.circulo(x, 400, 120 * p, relleno=mezcla(FONDO, c, 0.85))
        L.texto(x, 400, s, 38 * p, FONDO, "black")
    if t > r13:
        q = sale(prog(t, r13, 0.4))
        L.texto(960, 610, "sin tiempo para pensarlo", 50, mezcla(FONDO, BLANCO, q), "black")


def norma(L, t, dur, ctx):
    """14-15: no inventó la idea, pero la hizo norma con los tenderos; hoy, la zona de caja de todos los súper."""
    r15 = ctx.rel(15)
    a = sale(prog(t, 0.05, 0.4))
    caja_registradora(L, 560, 470, 1.1 * a)
    g = rebote(prog(t, 0.5, 0.45))
    for i in range(3):
        piruleta(L, 820 + i * 80, 430 - 20 * i, 0.7 * g)
    L.caja(1420, 430, 660 * a, 110 * a, relleno=PANEL, borde=CIAN, grosor=4, radio=30)
    L.texto(1420, 430, "la norma de los tenderos", 44 * a, CIAN, "black")
    if t > r15:
        q = rebote(prog(t, r15, 0.4))
        L.caja(960, 760, 900 * q, 90 * q, relleno=PANEL, borde=AMARILLO, grosor=4, radio=30)
        L.texto(960, 760, "hoy: la zona de caja", 46 * q, AMARILLO, "black")


def espana(L, t, dur, ctx):
    """16-18: en cinco años, 300.000 puntos de venta; 1959, las patentes; 1967, la gran fábrica."""
    r17, r18 = ctx.rel(17), ctx.rel(18)
    a = sale(prog(t, 0.05, 0.4))
    L.texto(520, 220, "en 5 años", 80, mezcla(FONDO, AMARILLO, a), "black")
    contador(L, 520, 420, 300_000 * sale(prog(t, 0.3, 1.4)), 110, BLANCO)
    L.texto(520, 520, "puntos de venta", 40, mezcla(FONDO, GRIS, a), "extrabold")
    if t > r17:
        p = sale(prog(t, r17, 0.4))
        L.caja(1380, 300, 640 * p, 150 * p, relleno=PANEL, radio=30)
        L.texto(1380, 270, "1959", 56 * p, AMARILLO, "black", literal=True)
        L.texto(1380, 330, "compra patentes parecidas", 36 * p, BLANCO, "extrabold")
    if t > r18:
        q = sale(prog(t, r18, 0.5))
        fabrica(L, 1380, 640, 0.6 * q, 1.0, ctx.T)
        L.texto(1380, 770, "1967 · Sant Esteve Sesrovires", 38 * q, BLANCO, "black", literal=True)


def envoltorio(L, t, dur, ctx):
    """19-20: España se le queda pequeña; el problema: el envoltorio."""
    r20 = ctx.rel(20)
    a = sale(prog(t, 0.05, 0.4))
    L.caja(560, 470, 360 * (1 - 0.3 * a), 280 * (1 - 0.3 * a), relleno=mezcla(PANEL, ROJO, 0.4), radio=30)
    L.texto(560, 470, "España", 60, BLANCO, "black")
    for i in range(6):
        ang = i * math.pi / 3 + ctx.T * 0.2
        L.flecha(560 + math.cos(ang) * 200, 470 + math.sin(ang) * 200, 560 + math.cos(ang) * (230 + 90 * a),
                 470 + math.sin(ang) * (230 + 90 * a), mezcla(FONDO, CIAN, a), 8, 24)
    if t > r20:
        g = rebote(prog(t, r20, 0.45))
        piruleta(L, 1380, 430, 2.0 * g, envuelta=True)
        L.texto(1380, 770, "el envoltorio", 60 * g, AMARILLO, "black")


ESCENAS = [(1, agencia, "impacto"), (3, jingle, "barrido"), (7, mostrador, "barrido"), (10, altura, "barrido"),
           (12, impulso, "barrido"), (14, norma, "barrido"), (16, espana, "barrido"), (19, envoltorio, "silbido")]

EFECTOS = [(2, 0.2, "toque"), (6, 0.1, "impacto"), (9, 0.1, "impacto"), (15, 0.2, "toque2"), (17, 0.1, "toque"),
           (18, 0.2, "toque"), (20, 0.1, "impacto")]

SILENCIOS = [(20, 0.4)]

CLAVES = {"radio": "cian", "chupa": "naranja", "chups": "naranja", "chupar": "naranja", "redondo": "amarillo",
          "caja": "amarillo", "registradora": "amarillo", "ninos": "cian", "nino": "cian", "impulso": "amarillo",
          "envoltorio": "amarillo", "cinco": "amarillo", "1967": "amarillo"}

PLANOS = {18: (1.15, 1380, 700)}

PLANOS_REALES = [
    {"linea": 15, "dura": 4.0, "archivo": "Supermarket_Grocery_Products_(13083756734).webm", "desde": 124.0,
     "credito": "Vídeo: USDA, Lance Cheung (dominio público)",
     "credito_en": "Footage: USDA, Lance Cheung (public domain)"},
]

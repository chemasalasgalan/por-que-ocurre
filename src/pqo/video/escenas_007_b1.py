"""Bloque 1 del vídeo 007: el negocio de los viernes, los recargos y lo que Netflix era en el año 2000."""
from __future__ import annotations

import math

from .escenas_004_apertura import caja_registradora
from .escenas_005_apertura import billete, camion, contar, cruz, factura, moneda, porcion, reloj
from .escenas_006_apertura import PANEL, PIEL, figura, rotulo
from .escenas_007_apertura import CINTAS, MORADO, MOSTRAR, ROJO_SOBRE, baldas, directivo, noche, peli, sobre, videoclub
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave


def viernes(L, t, dur, ctx):
    """1: un viernes por la noche de los noventa."""
    noche(L, ctx.T)
    videoclub(L, 1180, 530, 1.2, 1.0 if (ctx.T * 9) % 7 > 0.4 else 0.8)
    x = -80 + 700 * sale(prog(t, 0.1, dur * 0.9))
    figura(L, x, 700 + 5 * abs(math.sin(ctx.T * 8)), 1.0, 0.05 * math.sin(ctx.T * 8), ctx.T, VERDE)
    p = rebote(prog(t, 0.2, 0.4))
    L.caja(330, 230, 300 * p, 280 * p, relleno=BLANCO, radio=20)
    L.caja(330, 120, 300 * p, 70 * p, relleno=ROJO, radio=20)
    L.texto(330, 120, "años 90", 44 * p, BLANCO, "black")
    L.texto(330, 260, "VIERNES", 60 * p, FONDO, "black")


def media_hora(L, t, dur, ctx):
    """2: media hora de vueltas y la que querías no está."""
    m = dur * 0.62
    baldas(L, 960 - 60 * math.sin(t * 0.8), 400, 11, 3, 1.05, (6, 1))
    if t < m:
        x = 960 + 620 * math.sin(t * 1.7)
        L.circulo(x, 400 + 150 * math.sin(t * 2.6), 120, borde=AMARILLO, grosor=10)
        reloj(L, 1700, 720, 90, t, BLANCO, 5)
        return
    x = 960 - 60 * math.sin(t * 0.8) + 1.05 * 124
    q = rebote(prog(t, m, 0.35))
    L.circulo(x, 400, 130 * q, borde=ROJO, grosor=12)
    rotulo(L, 960, 740, "la que querías… no está", 66, ROJO, q)


def la_devuelves_tarde(L, t, dur, ctx):
    """3: te llevas otra; y si la devuelves tarde, pagas."""
    m = dur * 0.42
    figura(L, 420, 560, 1.4, 0.0, ctx.T, VERDE, triste=t > m)
    peli(L, 600, 520, 1.0 * rebote(prog(t, 0.1, 0.35)), CINTAS[4])
    if t > m:
        reloj(L, 1080, 340, 150 * rebote(prog(t, m, 0.35)), t, ROJO, 12)
        L.texto(1080, 560, "tarde", 70 * rebote(prog(t, m, 0.35)), ROJO, "black")
        for i in range(4):
            p = sale(prog(t, m + 0.7 + 0.15 * i, 0.5))
            if p > 0:
                moneda(L, 560 + 960 * p, 640 - 300 * math.sin(math.pi * p) - 26 * i * p, 46, "", giro=ctx.T * 4 + i)
        caja_registradora(L, 1550, 500, 0.85 * rebote(prog(t, m + 0.5, 0.35)), 0.5 + 0.5 * math.sin(ctx.T * 8))


def imperio(L, t, dur, ctx):
    """4: había convertido ese viernes en un imperio."""
    for i in range(28):
        p = rebote(prog(t, 0.05 + 0.05 * i, 0.3))
        videoclub(L, 190 + (i % 7) * 257, 190 + (i // 7) * 170, 0.33 * p, 1.0)
    rotulo(L, 960, 440, "un imperio de viernes", 80, AMARILLO, rebote(prog(t, dur * 0.55, 0.35)))


def recargos(L, t, dur, ctx):
    """5: en 1999, casi 700 millones de dólares por alargar los alquileres."""
    p = sale(prog(t, dur * 0.3, 1.6))
    L.texto(960, 150, "por alargar los alquileres, en 1999", 58, BLANCO, "black")
    contar(L, 960, 400, 693 * p, 300, AMARILLO, " M$", prefijo="≈ " if p >= 1 else "")
    for i in range(24):                                           # lluvia de monedas
        f = (ctx.T * 0.6 + i * 0.137) % 1
        if t > dur * 0.3:
            moneda(L, 120 + (i * 379) % 1700, -40 + 940 * f, 26, "", giro=ctx.T * 5 + i)
    rotulo(L, 960, 660, "la mina de oro: los retrasos", 60, NARANJA, rebote(prog(t, dur * 0.12, 0.35)))


def uno_de_cada(L, t, dur, ctx):
    """6: uno de cada seis dólares y medio."""
    for i in range(7):
        w = 1.0 if i < 6 else 0.5
        p = rebote(prog(t, 0.1 + 0.12 * i, 0.35))
        c = NARANJA if i == 0 else (92, 150, 104)
        x = 270 + i * 235 - (0 if i < 6 else 58)
        s = 1.0 + (0.18 * abs(math.sin(ctx.T * 4)) if i == 0 and t > 1.2 else 0)
        if w == 1:
            billete(L, x, 400, 0.98 * p * s, c)
        else:
            L.caja(x, 400, 113 * p, 108 * p, relleno=c, radio=8)
    L.texto(960, 180, "de cada 6,5 dólares que entraban…", 62, BLANCO, "black")
    rotulo(L, 480, 600, "1, por retrasos", 62, NARANJA, rebote(prog(t, dur * 0.35, 0.35)))


def te_enfadabas(L, t, dur, ctx):
    """7: ganaba dinero cuando tú te enfadabas."""
    figura(L, 520, 570, 1.5, 0.03 * math.sin(ctx.T * 22), ctx.T, VERDE, triste=True)
    for i in range(3):
        f = (ctx.T * 0.9 + i / 3) % 1
        L.circulo(520 + (-60 + 60 * i), 230 - 80 * f, 24 + 20 * f, relleno=(255, 92, 92, int(200 * (1 - f))))
    L.flecha(760, 470, 1040, 470, AMARILLO, 18, 54)
    caja_registradora(L, 1400, 430, 1.15, 0.5 + 0.5 * math.sin(ctx.T * 6))
    for i in range(5):
        f = (ctx.T * 0.8 + i / 5) % 1
        billete(L, 1260 + 70 * i, 300 - 210 * f, 0.5 * (1 - f * 0.4))
    rotulo(L, 960, 800, "guárdate esta idea", 60, AMARILLO, rebote(prog(t, dur * 0.66, 0.35)))


def por_correo(L, t, dur, ctx):
    """8-9: Netflix enviaba DVD por correo; nada de internet."""
    r9 = ctx.rel(9)
    L.caja(960, 540, 2300, 1300, relleno=mezcla(FONDO, (92, 176, 226), 0.35), radio=0)
    L.caja(960, 1010, 2300, 420, relleno=(70, 82, 98), radio=0)
    if t < r9:
        sobre(L, 960, 420, 1.6 * rebote(prog(t, 0.1, 0.4)))
        return
    u, d = t - r9, dur - r9
    if u < d * 0.35:
        p = sale(prog(u, 0.0, 0.6))
        peli(L, 960, 180 + 250 * p, 1.4, disco=True)
        sobre(L, 960, 520, 1.5)
        rotulo(L, 960, 800, "DVD por correo", 66, AMARILLO, rebote(prog(u, 0.2, 0.35)))
    elif u < d * 0.70:
        L.caja(960, 390, 820, 480, relleno=(40, 48, 60), borde=GRIS, grosor=10, radio=28)
        L.poligono([(900, 300), (900, 480), (1060, 390)], BLANCO)
        L.caja(960, 680, 220, 60, relleno=GRIS, radio=10)
        cruz(L, 960, 390, 210, prog(u, d * 0.42, 0.45), ROJO, 34)
        rotulo(L, 960, 800, "nada de ver películas por internet", 56, ROJO, rebote(prog(u, d * 0.42, 0.35)))
    else:
        x = -300 + 1500 * sale(prog(u, d * 0.68, d * 0.32))
        camion(L, x, 620, 1.2, ctx.T, 0.0, CIAN)
        sobre(L, x - 50, 620, 0.62)
        rotulo(L, 960, 180, "un sobre y un cartero", 70, AMARILLO, rebote(prog(u, d * 0.72, 0.35)))


def clientes(L, t, dur, ctx):
    """10: menos de 300.000 clientes."""
    n = int(300 * sale(prog(t, 0.1, 1.2)))
    for i in range(n):
        L.circulo(470 + (i % 30) * 34, 480 + (i // 30) * 32, 10, relleno=mezcla(ROJO_SOBRE, BLANCO, 0.12 * (i % 4)))
    L.texto(960, 260, "< 300.000", 190, AMARILLO, "black")
    L.texto(960, 390, "clientes", 64, BLANCO, "black")


def perdidas(L, t, dur, ctx):
    """11: ese año perdió 57 millones, más de lo que pedía."""
    base, h = 730, 9.2
    for x, v, c, s, ini in ((640, 57, ROJO, "perdió en un año", 0.2), (1280, 50, AMARILLO, "pedía por la empresa", dur * 0.55)):
        p = sale(prog(t, ini, 0.9))
        L.caja(x, base - v * h * p / 2, 300, v * h * p, relleno=c, radio=14)
        if p > 0:
            contar(L, x, base - v * h * p - 60, v * p, 90, c, " M$")
        L.texto(x, base + 46, s, 46, mezcla(FONDO, BLANCO, p), "black")
    L.linea(400, base, 1520, base, GRIS, 6)


def la_comprarias(L, t, dur, ctx):
    """12: ¿tú la habrías comprado?"""
    sobre(L, 960, 330, 1.2 + 0.05 * math.sin(ctx.T * 5))
    rotulo(L, 960, 620, "¿Tú la habrías comprado?", 96, AMARILLO, rebote(prog(t, 0.1, 0.35)))


ESCENAS = [(1, viernes, "impacto"), (2, media_hora, "barrido"), (3, la_devuelves_tarde, "barrido"), (4, imperio, "impacto"),
           (5, recargos, "silbido"), (6, uno_de_cada, "barrido"), (7, te_enfadabas, "barrido"), (8, por_correo, "barrido"),
           (10, clientes, "barrido"), (11, perdidas, "impacto"), (12, la_comprarias, "silbido")]
EFECTOS = [(2, 2.6, "impacto"), (3, 1.6, "toque2"), (5, 1.4, "toque"), (6, 1.0, "toque"), (7, 2.0, "toque2"), (9, 1.6, "impacto"),
           (11, 2.2, "toque")]
SILENCIOS = [(12, 0.5)]
MOSTRAR = {**MOSTRAR, "deuvedes": "DVD"}
CLAVES = {"viernes": "amarillo", "tarde": "naranja", "pagas": "naranja", "imperio": "amarillo", "retrasos": "naranja",
          "setecientos": "amarillo", "enfadabas": "naranja", "netflix": "naranja", "correo": "cian", "sobre": "cian",
          "cartero": "cian", "trescientos": "amarillo", "cincuenta": "amarillo", "comprado": "amarillo"}
PLANOS = {}
PLANOS_REALES = []

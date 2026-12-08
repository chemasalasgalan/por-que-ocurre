"""Bloque 4 del vídeo 004: a la conquista del mundo, del espacio y de un banquillo de fútbol."""
from __future__ import annotations

import math

from .escenas_001 import globo
from .escenas_004_apertura import FRESA, LIMON, MENTA, NARANJA_C, PANEL, adulto, contador, piruleta, titulo
from .escenas_004_b1 import fabrica
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale


def estacion(L, x, y, e=1.0, T=0.0):
    """Estación espacial sencilla: módulos y paneles solares."""
    k = e
    if k <= 0.05:
        return
    L.caja(x, y, 360 * k, 70 * k, relleno=(200, 205, 214), radio=30)
    L.caja(x, y - 90 * k, 70 * k, 200 * k, relleno=(185, 190, 200), radio=30)
    for lado in (-1, 1):
        L.caja(x + lado * 330 * k, y, 240 * k, 120 * k, relleno=(60, 90, 160), radio=6)
        for i in range(4):
            L.linea(x + lado * 330 * k - 120 * k + i * 80 * k, y - 60 * k, x + lado * 330 * k - 120 * k + i * 80 * k,
                    y + 60 * k, (40, 60, 110), 3 * k)
    L.circulo(x + 150 * k, y - 20 * k, 10 * k, relleno=mezcla(FONDO, ROJO, 0.5 + 0.5 * math.sin(T * 4)))


def cigarrillo(L, x, y, e=1.0, T=0.0):
    k = e
    L.caja(x, y, 220 * k, 34 * k, relleno=(240, 240, 236), radio=6)
    L.caja(x - 85 * k, y, 50 * k, 34 * k, relleno=(220, 160, 90), radio=6)
    L.circulo(x + 110 * k, y, 17 * k, relleno=ROJO)
    for i in range(3):
        q = (T * 0.5 + i / 3) % 1
        L.circulo(x + 120 * k + 20 * q * k, y - 40 * k - 90 * q * k, 14 * k * (1 + q), relleno=mezcla(FONDO, GRIS, 0.5 * (1 - q)))


def sale_de_espana(L, t, dur, ctx):
    """1-2: con el envoltorio nuevo, sale de España; siempre donde todo el mundo lo vea."""
    r2 = ctx.rel(2)
    globo(L, 960, 520, 300 * sale(prog(t, 0.05, 0.5)), ctx.T * 0.3)
    for i in range(6):
        p = rebote(prog(t, 0.4 + 0.2 * i, 0.4))
        ang = i * math.pi / 3 + ctx.T * 0.15
        piruleta(L, 960 + math.cos(ang) * 420, 520 + math.sin(ang) * 330, 0.5 * p, envuelta=True, flor_arriba=True)
    if t > r2:
        q = sale(prog(t, r2, 0.4))
        L.caja(960, 120, 980 * q, 90, relleno=PANEL, radio=30)
        L.texto(960, 120, "donde todo el mundo lo vea", 46 * q, AMARILLO, "black")


def paises(L, t, dur, ctx):
    """3-4: 1990, 164 países; 1991, fábrica en San Petersburgo."""
    r4 = ctx.rel(4)
    a = sale(prog(t, 0.05, 0.4))
    L.texto(560, 220, "1990", 90, mezcla(FONDO, AMARILLO, a), "black", literal=True)
    contador(L, 560, 450, 164 * sale(prog(t, 0.3, 1.2)), 200, BLANCO)
    L.texto(560, 600, "países", 60, mezcla(FONDO, GRIS, a), "black")
    if t > r4:
        p = sale(prog(t, r4, 0.5))
        fabrica(L, 1380, 520, 0.8 * p, 1.0, ctx.T)
        L.texto(1380, 770, "1991 · San Petersburgo", 46 * p, CIAN, "black")


def espacio(L, t, dur, ctx):
    """5-7: 1995, al espacio: la empresa envía caramelos a la estación Mir."""
    r6, r7 = ctx.rel(6), ctx.rel(7)
    a = sale(prog(t, 0.05, 0.4))
    L.texto(960, 160, "1995", 110, mezcla(FONDO, AMARILLO, a), "black", literal=True)
    estacion(L, 960, 480, 1.3 * sale(prog(t, 0.3, 0.6)), ctx.T)
    if t > r6:
        q = sale(prog(t, r6, 1.6))
        piruleta(L, 960 + 500 * (1 - q), 480 + 250 * (1 - q) - 30 * math.sin(ctx.T * 2), 0.6, ang=ctx.T)
        L.texto(960, 640, "Mir", 70, mezcla(FONDO, CIAN, sale(prog(t, r6, 0.4))), "black", literal=True)
    if t > r7:
        g = rebote(prog(t, r7, 0.4))
        L.caja(960, 770, 760 * g, 90 * g, relleno=PANEL, borde=AMARILLO, grosor=4, radio=30)
        L.texto(960, 770, "comido en órbita", 46 * g, AMARILLO, "black")


def futbol(L, t, dur, ctx):
    """8-11: el fútbol: 1991, un entrenador operado del corazón cambia el tabaco por un caramelo."""
    r9, r10, r11 = ctx.rel(9), ctx.rel(10), ctx.rel(11)
    a = sale(prog(t, 0.05, 0.4))
    # banquillo
    L.caja(960, 650, 1100, 60, relleno=(70, 110, 170), radio=16)
    L.caja(960, 560, 1100, 40, relleno=(90, 130, 190), radio=12)
    L.circulo(1600, 300, 80 * a, relleno=BLANCO)
    for k in range(5):
        ang = k * 2 * math.pi / 5 + ctx.T
        L.circulo(1600 + math.cos(ang) * 45 * a, 300 + math.sin(ang) * 45 * a, 18 * a, relleno=FONDO)
    if t > r9:
        p = sale(prog(t, r9, 0.4))
        L.texto(560, 220, "febrero de 1991", 56, mezcla(FONDO, AMARILLO, p), "black")
        for lado in (-1, 1):  # corazón
            L.circulo(560 + lado * 30 * p, 340, 38 * p, relleno=ROJO)
        L.poligono([(560 - 66 * p, 352), (560 + 66 * p, 352), (560, 430 * p + 352 * (1 - p))], ROJO)
    if t > r10:
        q = sale(prog(t, r10, 0.4))
        cigarrillo(L, 770, 440, 0.9 * (1 - q * 0.0), ctx.T)
        L.linea(700, 380, 960, 500, mezcla(FONDO, ROJO, q), 14)
        L.flecha(1020, 440, 1140, 440, mezcla(FONDO, BLANCO, q), 8, 26)
        piruleta(L, 1280, 400, 0.8 * rebote(prog(t, r10 + 0.4, 0.4)), FRESA, ang=1.2)
    if t > r11:
        g = rebote(prog(t, r11, 0.4))
        L.caja(960, 770, 1000 * g, 90 * g, relleno=PANEL, borde=CIAN, grosor=4, radio=30)
        L.texto(960, 770, "una alternativa al tabaco", 46 * g, CIAN, "black")


def familia(L, t, dur, ctx):
    """12-13: el control pasa a su hijo Xavier; en 1994 nace Smint."""
    r13 = ctx.rel(13)
    a = sale(prog(t, 0.05, 0.4))
    adulto(L, 620, 380, 1.0 * a, mezcla(PANEL, NARANJA, 0.6))
    adulto(L, 900, 420, 0.85 * rebote(prog(t, 0.6, 0.4)), mezcla(PANEL, CIAN, 0.6))
    q = sale(prog(t, 0.9, 0.5))
    L.flecha(700, 300, 770, 300, mezcla(FONDO, AMARILLO, q), 8, 24)
    L.texto(760, 770, "1991 · Xavier Bernat", 44, mezcla(FONDO, BLANCO, q), "black", literal=True)
    if t > r13:
        g = rebote(prog(t, r13, 0.45))
        L.caja(1440, 460, 300 * g, 180 * g, relleno=(240, 248, 250), radio=30)
        for i in range(3):
            L.caja(1440 - 70 + i * 70, 460, 44 * g, 44 * g, relleno=mezcla((240, 248, 250), MENTA, 0.8), radio=12)
        L.texto(1440, 660, "1994 · Smint", 52 * g, MENTA, "black", literal=True)


ESCENAS = [(1, sale_de_espana, "impacto"), (3, paises, "barrido"), (5, espacio, "silbido"), (8, futbol, "barrido"),
           (12, familia, "barrido")]

EFECTOS = [(2, 0.2, "toque"), (4, 0.2, "toque"), (6, 0.4, "toque2"), (7, 0.1, "impacto"), (9, 0.2, "toque"),
           (10, 0.6, "toque2"), (11, 0.1, "impacto"), (13, 0.1, "toque")]

SILENCIOS = [(7, 0.4)]

MOSTRAR = {"craif": "Cruyff", "esmint": "Smint"}

CLAVES = {"paises": "amarillo", "espacio": "cian", "mir": "cian", "orbita": "cian", "futbol": "naranja",
          "corazon": "naranja", "tabaco": "naranja", "cigarrillo": "naranja", "1995": "amarillo",
          "1990": "amarillo", "xavier": "amarillo", "esmint": "cian"}

PLANOS = {10: (1.15, 960, 700)}

PLANOS_REALES = [
    {"linea": 6, "dura": 4.0, "archivo": "Sts-71-mir-dock-2.ogv", "desde": 2.0, "recorte": "crop=iw/2:ih:0:0",
     "credito": "Vídeo: NASA, misión STS-71 (dominio público)",
     "credito_en": "Footage: NASA, STS-71 mission (public domain)"},
]

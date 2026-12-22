"""Bloque 2 del vídeo 006: la Tierra frena despacio y el mar se va a los polos (mapa recreado con ETOPO1)."""
from __future__ import annotations

import math

from .escenas_001 import visto
from .escenas_001_b4 import montana
from .escenas_006_apertura import PANEL, credito_mapa, esfera, figura, mapa, recorte, rotulo
from .escenas_006_b1 import AGUA, ROCA, casa
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave


def despacio(L, t, dur, ctx):
    """1-2: frena tan despacio que nadie sale volando; mira el mar."""
    r2 = ctx.rel(2)
    v = max(0.0, 1 - t / (r2 * 0.95))
    giro = 60 * (min(t, r2 * 0.95) - min(t, r2 * 0.95) ** 2 / (2 * r2 * 0.95))
    zoom = suave(prog(t, r2 + 0.6, dur - r2))
    esfera(L, 680, 440, 340 + 60 * zoom, 160 - giro)
    L.caja(1420, 440, 90, 480, relleno=PANEL, borde=GRIS, grosor=4, radio=40)
    if v > 0.02:
        L.caja(1420, 440 + 230 * (1 - v), 66, 460 * v, relleno=CIAN, radio=30)
    L.texto(1420, 150, "giro", 54, BLANCO, "black")
    L.texto(1560, 440, f"{round(100 * v)} %", 76, CIAN if v > 0 else ROJO, "black", "lm")
    if t < r2:
        rotulo(L, 1420, 770, "2 · muy despacio", 54, CIAN, rebote(prog(t, 0.3, 0.35)))
    else:
        rotulo(L, 1420, 770, "mira el mar", 72, AMARILLO, rebote(prog(t, r2 + 1.0, 0.35)))


def achatada(L, t, dur, ctx):
    """3: al girar, la Tierra se ensancha por el centro (dibujo muy exagerado)."""
    q = 0.5 - 0.5 * math.cos(min(t, 2.4) / 2.4 * math.pi)
    rx, ry = 300 * (1 + 0.24 * q), 300 * (1 - 0.14 * q)
    L.circulo(960, 430, 300, borde=GRIS, grosor=5)
    L.elipse(960, 430, rx, ry, relleno=(28, 92, 150), borde=CIAN, grosor=8)
    for k in range(6):                                           # meridianos que giran
        a = ctx.T * 1.6 + k * math.pi / 6
        L.elipse(960, 430, rx * abs(math.sin(a)), ry, borde=(120, 200, 240, 120), grosor=3)
    L.linea(960, 60, 960, 430 - ry, BLANCO, 6)
    L.linea(960, 430 + ry, 960, 800, BLANCO, 6)
    for s in (-1, 1):
        L.flecha(960 + s * (rx + 20), 430, 960 + s * (rx + 20 + 150 * q), 430, AMARILLO, 16, 44)
    rotulo(L, 960, 430, "se ensancha", 70, AMARILLO, rebote(prog(t, 1.4, 0.35)))
    L.texto(1640, 770, "dibujo exagerado", 36, GRIS, "semibold")


def ocho_km(L, t, dur, ctx):
    """4-5: el giro sostiene en el ecuador unos 8 km de agua de más, casi la altura del Everest."""
    r5 = ctx.rel(5)
    base, alto = 760, 560
    p = sale(prog(t, 0.6, 1.6))
    h = alto * 8 / 8.85 * p
    x = 960 - 330 * sale(prog(t, r5 - 0.1, 0.5))
    L.caja(x, base - h / 2, 300, h, relleno=AGUA, radio=10)
    for i in range(7):
        L.circulo(x - 130 + i * 43, base - h + 4 * math.sin(ctx.T * 4 + i), 24 if p > 0.1 else 0, relleno=(110, 190, 230))
    L.linea(120, base, 1800, base, GRIS, 6)
    L.flecha(x - 210, base, x - 210, base - h, AMARILLO, 10, 34)
    L.texto(x - 240, base - h / 2, "≈ 8 km", 76, AMARILLO, "black", "rm")
    if t > r5:
        q = rebote(prog(t, r5 + 0.4, 0.45))
        montana(L, 1330, base, 620 * q, alto * q, ROCA)
        L.texto(1330, base - alto - 50, "Everest", 60 * q, BLANCO, "black")
        L.texto(1330, base - 80, "8,8 km", 60 * q, BLANCO, "black")
    else:
        rotulo(L, 960, 110, "agua de más en el ecuador", 60, CIAN, rebote(prog(t, 0.2, 0.35)))


def se_suelta(L, t, dur, ctx):
    """6: sin giro, nada sujeta esa agua."""
    q = suave(prog(t, dur * 0.45, dur * 0.5))
    base = 760
    h = 500 * (1 - 0.82 * q)
    w = 300 + 1500 * q
    L.caja(960, base - h / 2, w, h, relleno=AGUA, radio=int(20 + 40 * q))
    L.linea(120, base, 1800, base, GRIS, 6)
    a = 1 - prog(t, dur * 0.40, 0.3)
    for s in (-1, 1) if a > 0.03 else ():                          # la «mano» del giro que la sujetaba
        L.flecha(960 + s * 420, 420, 960 + s * 190, 420, mezcla(FONDO, AMARILLO, a), 18, 50)
    L.texto(960, 160, "giro", 80, mezcla(FONDO, AMARILLO, a), "black")
    if q > 0:
        rotulo(L, 960, 160, "nada la sujeta", 74, ROJO, rebote(prog(t, dur * 0.45, 0.35)))


def condicion(L, t, dur, ctx):
    """7: condición: la roca no cambia de forma; solo se mueve el agua."""
    rotulo(L, 960, 120, "una condición", 64, BLANCO, rebote(prog(t, 0.1, 0.35)))
    medio = dur * 0.52
    for i, (s, s2, c, ini) in enumerate((("la roca", "no cambia de forma", ROCA, 0.18), ("el agua", "se mueve", AGUA, 0.34))):
        p = rebote(prog(t, dur * ini, 0.4))
        x = 560 + 800 * i
        L.caja(x, 400, 660 * p, 300 * p, relleno=mezcla(PANEL, c, 0.55), borde=c, grosor=6, radio=36)
        L.texto(x, 350, s, 74 * p, BLANCO, "black")
        L.texto(x, 455, s2, 48 * p, AMARILLO, "black")
    if t > medio:
        rotulo(L, 960, 690, "en la vida real, la roca también se iría redondeando", 44, GRIS, rebote(prog(t, medio, 0.35)))


def se_marcha(L, t, dur, ctx):
    """8: el mar se va hacia los polos."""
    credito_mapa(L)
    k = 0.62 * suave(prog(t, 0.3, dur * 0.95))
    mapa(L, 960, 440, 1240, k)
    for i in range(4):
        f = (ctx.T * 0.6 + i * 0.25) % 1
        a = int(220 * math.sin(math.pi * f))
        x = 520 + i * 290
        L.flecha(x, 400 - 60 * f, x, 330 - 130 * f, (255, 255, 255, a), 12, 36)
        L.flecha(x, 480 + 60 * f, x, 550 + 130 * f, (255, 255, 255, a), 12, 36)


def calculo(L, t, dur, ctx):
    """9: el cálculo de un especialista en mapas (Witold Fraczek, Esri)."""
    p = rebote(prog(t, 0.05, 0.4))
    L.caja(960, 400, 1000 * p, 600 * p, relleno=(40, 48, 60), borde=GRIS, grosor=6, radio=30)
    L.caja(960, 400, 940 * p, 540 * p, relleno=FONDO, radio=14)
    L.poligono([(360, 700), (1560, 700), (1660, 770), (260, 770)], (70, 80, 94))
    if p > 0.9:
        q = prog(t, 0.6, dur * 0.5)
        mapa(L, 960, 400, 900, 1.0 * suave(q), marco=False)
        x = 510 + 900 * ((ctx.T * 0.6) % 1)
        L.linea(x, 178, x, 622, (94, 214, 255, 150), 6)
    L.texto(960, 160, "recreación propia del cálculo de Witold Fraczek (Esri)", 32, BLANCO, "semibold")
    rotulo(L, 960, 640, "parece otro planeta", 62, AMARILLO, rebote(prog(t, dur * 0.72, 0.35)))


def dos_oceanos(L, t, dur, ctx):
    """10: un océano enorme en el norte y otro en el sur."""
    credito_mapa(L)
    mapa(L, 960, 440, 1300, 1.0)
    rotulo(L, 960, 200, "océano del norte", 60, CIAN, rebote(prog(t, dur * 0.4, 0.35)))
    rotulo(L, 960, 700, "océano del sur", 60, CIAN, rebote(prog(t, dur * 0.72, 0.35)))


def norte(L, t, dur, ctx):
    """11: las tierras bajas de Siberia y del norte de Canadá, bajo el agua."""
    credito_mapa(L)
    for i, (x, s, lon, lat, ini) in enumerate(((500, "Siberia", 95, 60, 0.12), (1420, "norte de Canadá", -100, 60, 0.45))):
        p = sale(prog(t, 0.05 + 0.15 * i, 0.4))
        k = suave(prog(t, dur * ini, dur * 0.35))
        recorte(L, x, 440 + 40 * (1 - p), 820, 560, k, lon, lat, 78)
        rotulo(L, x, 110, s, 56, BLANCO, p)
        if k > 0.8:
            rotulo(L, x, 440, "bajo el agua", 58, CIAN, rebote(prog(t, dur * (ini + 0.27), 0.35)))


def continente(L, t, dur, ctx):
    """12-13: sale a la luz el fondo del mar: un continente que da la vuelta al mundo."""
    credito_mapa(L)
    r13 = ctx.rel(13)
    if t < r13:
        recorte(L, 960, 440, 1500, 640, suave(prog(t, 0.2, r13 * 0.8)), -25, 0, 110)
        rotulo(L, 960, 440, "el fondo del Atlántico", 60, AMARILLO, rebote(prog(t, r13 * 0.62, 0.35)))
        return
    u = t - r13
    esfera(L, 960, 440, 360, -30 - 52 * u, 1.0, inclina=0.10)
    rotulo(L, 960, 440, "la vuelta entera al mundo", 66, AMARILLO, rebote(prog(u, (dur - r13) * 0.5, 0.35)))


def andando(L, t, dur, ctx):
    """14: en ese mapa podrías rodear la Tierra andando."""
    credito_mapa(L)
    esfera(L, 960, 1010, 640, -20 - ctx.T * 16, 1.0, inclina=1.52)      # vista desde el polo: el borde es el ecuador
    paso = math.sin(ctx.T * 9)
    figura(L, 960, 270 + 5 * abs(paso), 1.0, 0.04 * paso, ctx.T, NARANJA)
    for i in range(6):                                             # huellas que quedan atrás
        a = -0.13 * (i + 1) - (ctx.T * 0.28 % 0.13)
        L.circulo(960 + 652 * math.sin(a), 1010 - 652 * math.cos(a), 11 - i, relleno=(90, 60, 40, 220 - 30 * i))
    rotulo(L, 960, 760, "sin mojarte los pies", 66, AMARILLO, rebote(prog(t, dur * 0.6, 0.35)))


def casa_hundida(L, t, dur, ctx):
    """15: la casa del polo, en el fondo del océano."""
    for i in range(12):
        L.caja(960, 45 + 90 * i, 2300, 92, relleno=mezcla((30, 110, 170), (6, 24, 52), i / 11), radio=0)
    L.poligono([(-200, 1200), (-200, 760), (500, 735), (1100, 765), (2120, 740), (2120, 1200)], (150, 160, 150))
    casa(L, 960, 770, 1.6, 0.0, (150, 96, 88))
    L.linea(1330, 770, 1330, 620, (90, 64, 46), 16)
    L.caja(1330, 565, 290, 120, relleno=(150, 60, 60), borde=GRIS, grosor=5, radio=14)
    L.texto(1330, 565, "SE VENDE", 50, mezcla(BLANCO, CIAN, 0.4), "black")
    for i in range(3):                                             # peces
        x = (ctx.T * (120 + 40 * i) + i * 700) % 2300 - 200
        y = 260 + 130 * i + 16 * math.sin(ctx.T * 2 + i)
        c = (AMARILLO, NARANJA, CIAN)[i]
        L.elipse(x, y, 60, 30, relleno=c)
        L.poligono([(x - 48, y), (x - 96, y - 32), (x - 96, y + 32)], c)
        L.circulo(x + 32, y - 6, 6, relleno=FONDO)
    for i in range(16):
        y = 800 - (ctx.T * 110 + i * 97) % 800
        L.circulo(700 + (i * 173) % 560 + 10 * math.sin(ctx.T * 3 + i), y, 6 + i % 5, borde=(200, 236, 250, 170), grosor=3)
    rotulo(L, 960, 130, "¿te acuerdas de la casa?", 64, AMARILLO, rebote(prog(t, 0.2, 0.35)))


ESCENAS = [(1, despacio, "impacto"), (3, achatada, "barrido"), (4, ocho_km, "barrido"), (6, se_suelta, "impacto"),
           (7, condicion, "barrido"), (8, se_marcha, "silbido"), (9, calculo, "barrido"), (10, dos_oceanos, "impacto"),
           (11, norte, "barrido"), (12, continente, "impacto"), (14, andando, "barrido"), (15, casa_hundida, "silbido")]

EFECTOS = [(2, 1.0, "toque"), (3, 1.4, "toque"), (5, 0.4, "impacto"), (6, 1.4, "toque2"), (10, 1.6, "toque"), (13, 0.1, "impacto"),
           (15, 0.2, "toque2")]

SILENCIOS = [(12, 0.5)]

MOSTRAR = {}

CLAVES = {"despacio": "cian", "mar": "cian", "agua": "cian", "ocho": "amarillo", "everest": "amarillo", "roca": "naranja",
          "polos": "amarillo", "ordenador": "cian", "oceano": "cian", "siberia": "amarillo", "canada": "amarillo",
          "continente": "amarillo", "gigante": "amarillo", "casa": "amarillo"}

PLANOS = {}

PLANOS_REALES = []

"""Bloque 3 del vídeo 007: la pelea interna, el frenazo de 2007 y la última tienda."""
from __future__ import annotations

import math

from .escenas_004_apertura import piruleta
from .escenas_005_apertura import billete, cruz, moneda, reloj
from .escenas_006_apertura import PANEL, coche, estelas, figura, rotulo
from .escenas_007_apertura import CINTAS, MORADO, MOSTRAR, ROJO_SOBRE, directivo, noche, peli, sobre, videoclub
from .escenas_007_b2 import ANTIOCO
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave

ICAHN = dict(traje=(96, 62, 62), corbata=CIAN, pelo=(214, 214, 218))


def consigo_misma(L, t, dur, ctx):
    """1: Blockbuster se peleó consigo misma."""
    golpe = abs(math.sin(ctx.T * 5))
    videoclub(L, 960 - 330 - 60 * golpe, 420, 0.95, 1.0)
    videoclub(L, 960 + 330 + 60 * golpe, 420, 0.95, 1.0)
    q = max(0.0, 1 - golpe * 2.2)
    for i in range(10):
        a = i * math.tau / 10 + 0.2
        L.linea(960 + 40 * math.cos(a), 420 + 40 * math.sin(a), 960 + 170 * q * math.cos(a) + 41 * math.cos(a), 420 + 170 * q * math.sin(a) + 41 * math.sin(a),
                (255, 197, 61, int(255 * q)), 14)
    rotulo(L, 960, 760, "contra sí misma", 76, ROJO, rebote(prog(t, dur * 0.5, 0.35)))


def una_fortuna(L, t, dur, ctx):
    """2: quitar recargos y crecer en internet, con más de 1.000 millones de deuda."""
    m = dur * 0.55
    peso = suave(prog(t, m, 0.6))
    y = 430 + 130 * peso
    videoclub(L, 960, y, 0.9, 1.0)
    for i, (s, ini) in enumerate((("sin recargos", 0.10), ("crecer en internet", 0.28))):
        p = rebote(prog(t, dur * ini, 0.35))
        rotulo(L, 370 + 1180 * i, 170, s, 56, (NARANJA, CIAN)[i], p)
        for j in range(4):
            f = (ctx.T * 0.8 + j / 4) % 1
            if p > 0.9:
                billete(L, 370 + 1180 * i, 260 + 330 * f, 0.6 * (1 - 0.5 * f), (150, 90, 80))
    if peso > 0:
        L.caja(960, y - 300 - 260 * (1 - peso), 620, 150, relleno=ROJO, radio=26)
        L.texto(960, y - 300 - 260 * (1 - peso), "+1.000 M$ de deuda", 58, BLANCO, "black")


def icahn(L, t, dur, ctx):
    """3-4: Carl Icahn entra en el consejo peleando; discuten por la estrategia y por el sueldo."""
    r4 = ctx.rel(4)
    enfado = "enfado" if t > r4 * 0.6 else "serio"
    p = rebote(prog(t, 0.1, 0.4))
    vib = 4 * math.sin(ctx.T * 20) if t > r4 else 0
    directivo(L, 480 + vib, 420, 1.15 * p, T=ctx.T, gesto=enfado, **ICAHN)
    directivo(L, 1440 - vib, 420, 1.15, T=ctx.T + 1, gesto=enfado, **ANTIOCO)
    L.caja(960, 780, 1500, 110, relleno=(110, 76, 54), radio=30)
    L.texto(480, 780, "Carl Icahn", 50, BLANCO, "black", literal=True)
    L.texto(1440, 780, "John Antioco", 50, BLANCO, "black", literal=True)
    if t > r4:
        rotulo(L, 960, 230, "la estrategia", 60, AMARILLO, rebote(prog(t, r4 + 0.3, 0.35)))
        rotulo(L, 960, 380, "el sueldo", 60, NARANJA, rebote(prog(t, r4 + (dur - r4) * 0.6, 0.35)))
    else:
        rotulo(L, 960, 200, "el consejo", 60, GRIS, rebote(prog(t, 0.5, 0.35)))


def se_va(L, t, dur, ctx):
    """5: en julio de 2007, Antioco se va."""
    L.caja(1450, 420, 330, 620, relleno=(255, 236, 190), radio=10)
    L.poligono([(1285, 110), (1200, 70), (1200, 790), (1285, 730)], (110, 76, 54))
    x = 700 + 620 * suave(prog(t, 0.2, dur * 0.9))
    directivo(L, x, 430, 1.0 * (1 - 0.35 * suave(prog(t, 0.2, dur * 0.9))), T=ctx.T, gesto="triste", **ANTIOCO)
    rotulo(L, 480, 150, "julio de 2007", 76, CIAN, rebote(prog(t, 0.05, 0.35)))


def sustituto(L, t, dur, ctx):
    """6: el sustituto: suben los precios, fuera las películas gratis, deja de crecer en internet."""
    directivo(L, 330, 430, 1.1 * rebote(prog(t, 0.1, 0.4)), (84, 96, 70), AMARILLO, ctx.T, "serio", 0.0, (60, 48, 42))
    L.texto(330, 800, "de una cadena de tiendas de barrio", 32, GRIS, "extrabold")
    for i, (s, c, ini) in enumerate((("suben los precios", ROJO, 0.42), ("fuera las películas gratis", NARANJA, 0.58), ("internet deja de crecer", GRIS, 0.80))):
        p = rebote(prog(t, dur * ini, 0.35))
        L.caja(1230, 230 + i * 200, 1080 * p, 160 * p, relleno=PANEL, borde=c, grosor=6, radio=34)
        L.texto(1290, 230 + i * 200, s, 62 * p, BLANCO, "black")
        x, y = 790, 230 + i * 200
        if p < 0.9:
            continue
        if i == 0:
            L.flecha(x, y + 46, x, y - 50, ROJO, 16, 44)
        elif i == 1:
            peli(L, x, y, 0.75, CINTAS[2])
            cruz(L, x, y, 46, 1.0, ROJO, 14)
        else:
            L.linea(x - 60, y + 10, x + 60, y + 10, GRIS, 16)


def en_linea(L, t, dur, ctx):
    """7: ese mismo año, Netflix empieza a poner películas en línea."""
    p = rebote(prog(t, 0.1, 0.4))
    L.caja(960, 400, 1040 * p, 600 * p, relleno=(34, 40, 52), borde=ROJO_SOBRE, grosor=12, radio=34)
    k = suave(prog(t, dur * 0.3, 0.6))
    L.circulo(960, 380, 130 * p * (1 + 0.06 * math.sin(ctx.T * 6)), relleno=ROJO_SOBRE)
    L.poligono([(918, 310), (918, 450), (1040, 380)], BLANCO)
    L.caja(960, 640, 880, 18, relleno=PANEL, radio=8)
    L.caja(520 + 440 * k, 640, 880 * k, 18, relleno=ROJO_SOBRE, radio=8)
    L.circulo(520 + 880 * k, 640, 20, relleno=BLANCO)
    L.texto(960, 180, "Netflix", 70 * p, BLANCO, "black", literal=True)
    rotulo(L, 960, 790, "2007: películas en línea", 62, AMARILLO, rebote(prog(t, dur * 0.4, 0.35)))


def freno_y_gas(L, t, dur, ctx):
    """8: uno pisó el freno justo cuando el otro aceleraba."""
    for i, (y, c, n) in enumerate(((330, MORADO, "Blockbuster"), (690, ROJO_SOBRE, "Netflix"))):
        L.caja(960, y + 60, 2300, 190, relleno=(58, 64, 78), radio=0)
        v = 900 if i else 900 * max(0.0, 1 - t / (dur * 0.45))
        d = 900 * t * (1 + 0.6 * t) if i else 900 * (min(t, dur * 0.45) - min(t, dur * 0.45) ** 2 / (0.9 * dur))
        for j in range(10):
            L.caja((j * 240 - d) % 2400 - 200, y + 60, 120, 12, relleno=GRIS, radio=4)
        x = 760 + (560 * suave(prog(t, dur * 0.35, dur * 0.6)) if i else 0)
        coche(L, x, y + 40, 1.5, -0.06 if i else (0.05 if v > 0 else 0), c)
        L.texto(x, y - 140, n, 48, BLANCO, "black", literal=True)
        if i and t > dur * 0.35:
            for j in range(5):
                L.linea(x - 240 - 60 * j, y - 30 + 22 * j, x - 380 - 90 * j, y - 30 + 22 * j, (255, 197, 61, 200), 8)
        if not i and t > dur * 0.3:
            L.circulo(x - 205, y - 10, 22, relleno=ROJO)
    rotulo(L, 1500, 250, "freno", 64, ROJO, rebote(prog(t, dur * 0.3, 0.35)))
    rotulo(L, 420, 610, "acelerador", 64, VERDE, rebote(prog(t, dur * 0.6, 0.35)))


def quiebra(L, t, dur, ctx):
    """9: bancarrota en septiembre de 2010, con cerca de 1.000 millones de deuda."""
    noche(L, ctx.T)
    a = 1 - suave(prog(t, dur * 0.3, 0.6))
    videoclub(L, 960, 530, 1.25, a, a < 0.1)
    rotulo(L, 960, 130, "septiembre de 2010", 66, CIAN, rebote(prog(t, 0.05, 0.35)))
    rotulo(L, 960, 520, "BANCARROTA", 140, ROJO, rebote(prog(t, dur * 0.48, 0.3)))
    rotulo(L, 960, 790, "≈ 1.000 M$ de deuda", 60, NARANJA, rebote(prog(t, dur * 0.72, 0.35)))


def no_lo_explica(L, t, dur, ctx):
    """10-11: aquel no del 2000 no lo explica todo: supo competir, pero salía caro, debía mucho y frenó."""
    r11 = ctx.rel(11)
    if t < r11:
        L.texto(960, 300, "el NO del 2000", 130, mezcla(FONDO, ROJO, sale(prog(t, 0.1, 0.3))), "black")
        rotulo(L, 960, 540, "no lo explica todo", 90, AMARILLO, rebote(prog(t, r11 * 0.5, 0.35)))
        return
    u, d = t - r11, dur - r11
    for i, (s, c, ini) in enumerate((("supo competir", VERDE, 0.02), ("le salía carísimo", NARANJA, 0.36), ("debía muchísimo", ROJO, 0.58), ("y frenó", GRIS, 0.82))):
        p = rebote(prog(u, d * ini, 0.35))
        L.caja(960, 170 + i * 180, 1000 * p, 146 * p, relleno=PANEL, borde=c, grosor=7, radio=40)
        L.texto(1010, 170 + i * 180, s, 74 * p, BLANCO, "black")
        L.circulo(560, 170 + i * 180, 42 * p, relleno=c)
        L.texto(560, 170 + i * 180, str(i + 1), 52 * p, FONDO, "black", literal=True)


def ultima(L, t, dur, ctx):
    """12-13: queda uno, en Bend (Oregón); y procura devolverla a tiempo."""
    r13 = ctx.rel(13)
    noche(L, ctx.T)
    for i, (x, h) in enumerate(((150, 420), (420, 520), (1560, 470), (1820, 540))):     # montes nevados
        L.poligono([(x - 330, 800), (x, 800 - h), (x + 330, 800)], (52, 60, 96))
        L.poligono([(x - 80, 800 - h * 0.76), (x, 800 - h), (x + 80, 800 - h * 0.76)], (214, 222, 236))
    videoclub(L, 960, 560, 1.15, 1.0)
    if t < r13:
        rotulo(L, 960, 130, "la última del mundo", 72, AMARILLO, rebote(prog(t, 0.3, 0.35)))
        rotulo(L, 960, 225 + 40, "Bend, Oregón", 50, CIAN, rebote(prog(t, r13 * 0.35, 0.35)), literal=False)
        return
    reloj(L, 1560, 380, 140 * rebote(prog(t, r13 + 0.1, 0.35)), ctx.T, AMARILLO, 6)
    rotulo(L, 960, 130, "y devuélvela a tiempo", 76, AMARILLO, rebote(prog(t, r13 + 0.2, 0.35)))


def cierre(L, t, dur, ctx):
    """14: enlaza con el 004."""
    a = sale(prog(t, 0.05, 0.4))
    L.caja(660, 440, 820 * a, 500 * a, relleno=PANEL, borde=CIAN, grosor=5, radio=30)
    piruleta(L, 660, 330, 0.8 * a, envuelta=True, flor_arriba=True)
    L.texto(660, 590, "¿Por qué el logo de", 42 * a, BLANCO, "black")
    L.texto(660, 645, "Chupa Chups lo dibujó Dalí?", 42 * a, BLANCO, "black")
    b = rebote(prog(t, 1.4, 0.4))
    L.caja(1450, 440, 440 * b, 130 * b, relleno=ROJO, radio=34)
    L.texto(1450, 440, "Suscríbete", 58 * b, BLANCO, "black")


ESCENAS = [(1, consigo_misma, "impacto"), (2, una_fortuna, "barrido"), (3, icahn, "barrido"), (5, se_va, "silbido"), (6, sustituto, "barrido"),
           (7, en_linea, "impacto"), (8, freno_y_gas, "barrido"), (9, quiebra, "impacto"), (10, no_lo_explica, "silbido"),
           (12, ultima, "barrido"), (14, cierre, "barrido")]
EFECTOS = [(2, 3.4, "impacto"), (4, 0.3, "toque"), (6, 3.2, "toque"), (6, 4.6, "toque2"), (8, 1.6, "toque2"), (9, 2.2, "impacto"),
           (11, 0.1, "toque"), (13, 0.2, "toque2")]
SILENCIOS = [(10, 0.4)]
MOSTRAR = {**MOSTRAR, "aican": "Icahn", "oregon": "Oregón"}
CLAVES = {"peleo": "naranja", "fortuna": "naranja", "mil": "amarillo", "millones": "amarillo", "2007": "cian", "precios": "naranja",
          "netflix": "naranja", "freno": "naranja", "aceleraba": "amarillo", "bancarrota": "naranja", "solo": "amarillo", "oregon": "cian",
          "tiempo": "amarillo", "dali": "amarillo", "todo": "amarillo"}
PLANOS = {}
PLANOS_REALES = []

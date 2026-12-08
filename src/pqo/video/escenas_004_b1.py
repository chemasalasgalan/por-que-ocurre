"""Bloque 1 del vídeo 004: el problema de las manos pegajosas y el caramelo con palo."""
from __future__ import annotations

import math

from .escenas_004_apertura import (COLA, FRESA, LIMON, MADERA, MENTA, NARANJA_C, PALO, PANEL, PAPEL, adulto,
                                   gotas, mano, nino, piruleta, titulo)
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale


def fabrica(L, x, y, e=1.0, humo=0.0, T=0.0):
    """Fábrica sencilla con chimenea y humo."""
    k = e
    L.caja(x, y + 60 * k, 520 * k, 240 * k, relleno=(80, 90, 106), radio=10)
    for i in range(3):
        L.poligono([(x - 260 * k + i * 173 * k, y - 60 * k), (x - 87 * k + i * 173 * k, y - 60 * k),
                    (x - 87 * k + i * 173 * k, y - 140 * k)], (100, 110, 126))
    L.caja(x + 200 * k, y - 160 * k, 50 * k, 200 * k, relleno=(110, 120, 136), radio=6)
    for j in range(4):
        q = (T * 0.3 + j / 4) % 1
        L.circulo(x + 200 * k + 40 * q * k, y - 270 * k - 180 * q * k, (30 + 40 * q) * k,
                  relleno=mezcla(FONDO, GRIS, (1 - q) * 0.6 * humo))
    for i in range(4):
        L.caja(x - 190 * k + i * 110 * k, y + 70 * k, 60 * k, 70 * k, relleno=mezcla((40, 50, 60), AMARILLO, 0.5), radio=6)


def tenedor(L, x, y, e=1.0, color=GRIS):
    k = e
    L.caja(x, y + 120 * k, 26 * k, 220 * k, relleno=color, radio=12)
    L.caja(x, y, 90 * k, 40 * k, relleno=color, radio=12)
    for i in range(4):
        L.caja(x - 33 * k + i * 22 * k, y - 60 * k, 12 * k, 90 * k, relleno=color, radio=6)


def barcelona(L, t, dur, ctx):
    """1-2: Barcelona, años cincuenta; una familia de confiteros, tres generaciones."""
    r2 = ctx.rel(2)
    a = sale(prog(t, 0.05, 0.4))
    L.texto(960, 200, "Barcelona", 110, mezcla(FONDO, BLANCO, a), "black", literal=True)
    L.texto(960, 300, "años cincuenta", 56, mezcla(FONDO, GRIS, a), "extrabold")
    if t > r2:
        for i in range(3):
            p = rebote(prog(t, r2 + 0.4 * i, 0.4))
            x = 560 + i * 400
            adulto(L, x, 470, 0.9 * p, mezcla(PANEL, NARANJA, 0.5 + 0.15 * i))
            L.texto(x, 770, f"{i + 1}.ª generación", 40, mezcla(FONDO, AMARILLO, p), "black")


def granja(L, t, dur, ctx):
    """3-4: 1954, Granja Asturias, una fábrica de mermelada de manzana que iba mal."""
    r4 = ctx.rel(4)
    fabrica(L, 700, 520, 1.1 * sale(prog(t, 0.05, 0.5)), 1.0, ctx.T)
    a = sale(prog(t, 0.3, 0.4))
    L.texto(1420, 300, "1954", 110, mezcla(FONDO, AMARILLO, a), "black", literal=True)
    L.texto(1420, 420, "Granja Asturias", 56, mezcla(FONDO, BLANCO, a), "black", literal=True)
    L.texto(1420, 490, "mermelada de manzana", 42, mezcla(FONDO, GRIS, a), "extrabold")
    q = sale(prog(t, 0.9, 0.8))
    L.flecha(1300, 580, 1300 + 260 * q, 580 + 160 * q, ROJO, 12, 34)
    if t > r4:
        g = rebote(prog(t, r4, 0.4))
        L.circulo(1640, 760, 70 * g, relleno=mezcla(FONDO, CIAN, 0.3))
        L.texto(1640, 760, "?", 90 * g, CIAN, "black", literal=True)


def para_quien(L, t, dur, ctx):
    """5-6: pensados para adultos, pero los comían los niños; manos y ropa pegajosas."""
    r6 = ctx.rel(6)
    adulto(L, 560, 360, 1.0 * sale(prog(t, 0.05, 0.4)))
    a = sale(prog(t, 0.2, 0.35))
    L.texto(560, 770, "pensado para…", 44, mezcla(FONDO, GRIS, a), "extrabold")
    b = rebote(prog(t, 0.9, 0.4))
    nino(L, 1360, 440, 1.2 * b, CIAN)
    L.texto(1360, 770, "…lo comían ellos", 44, mezcla(FONDO, AMARILLO, b), "black")
    if t > r6:
        p = sale(prog(t, r6, 0.4))
        mano(L, 1580, 480, 0.6 * p)
        gotas(L, 1580, 520, ctx.T, 0.8)
        L.circulo(1300, 590, 26 * p, relleno=FRESA)
        L.circulo(1420, 640, 20 * p, relleno=FRESA)


def tenedor_palo(L, t, dur, ctx):
    """7-9: ¿y con un tenedor? No. Un palo, sí. El caramelo no toca los dedos."""
    r8, r9 = ctx.rel(8), ctx.rel(9)
    a = sale(prog(t, 0.05, 0.35))
    L.circulo(640, 400, 90 * a, relleno=FRESA)
    tenedor(L, 640, 560, 1.0 * a)
    L.texto(640, 770, "¿con tenedor?", 48, mezcla(FONDO, BLANCO, a), "black")
    if t > r8:
        b = sale(prog(t, r8, 0.3))
        L.linea(500, 300, 780, 780, mezcla(FONDO, ROJO, b), 16)
        L.linea(780, 300, 500, 780, mezcla(FONDO, ROJO, b), 16)
        g = rebote(prog(t, r8 + 0.6, 0.45))
        piruleta(L, 1300, 420, 1.6 * g)
        L.texto(1300, 770, "con palo", 52, mezcla(FONDO, VERDE, g), "black")
    if t > r9:
        p = sale(prog(t, r9, 0.4))
        mano(L, 1300 - 120, 760 - 60 * p, 0.55 * p)


def ventajas(L, t, dur, ctx):
    """10-12: lo que resuelve el palo: hace de mango; compartir, guardar, volver a la boca."""
    r11, r12 = ctx.rel(11), ctx.rel(12)
    titulo(L, t, "Lo que resuelve un palo", 140, 70, AMARILLO)
    piruleta(L, 480, 470, 1.3 * rebote(prog(t, 0.2, 0.4)), ang=0.25 * math.sin(ctx.T * 1.5))
    items = [(r11, "hace de mango"), (r12, "se puede compartir"), (r12 + 0.6, "se puede guardar un momento"),
             (r12 + 1.2, "vuelve a la boca sin tocarlo")]
    for i, (ini, s) in enumerate(items):
        if t < ini:
            continue
        p = sale(prog(t, ini, 0.35))
        y = 330 + i * 130
        L.caja(1250 + 40 * (1 - p), y, 900, 96, relleno=PANEL, radio=26)
        L.circulo(870 + 40 * (1 - p), y, 22, relleno=mezcla(PANEL, VERDE, p))
        L.texto(1270 + 40 * (1 - p), y, s, 44, mezcla(PANEL, BLANCO, p), "extrabold")


def en_serie(L, t, dur, ctx):
    """13-14: ya existían; Bernat quería fabricarlos a lo grande, en serie, en todas partes."""
    r14 = ctx.rel(14)
    a = sale(prog(t, 0.05, 0.35))
    L.texto(960, 160, "Ya existían en otros países", 60, mezcla(FONDO, GRIS, a), "black")
    if t > r14:
        p = sale(prog(t, r14, 0.4))
        L.caja(960, 600, 1500, 40, relleno=(70, 80, 96), radio=20)  # cinta
        colores = [FRESA, LIMON, NARANJA_C, COLA, MENTA]
        for i in range(16):
            x = 200 + ((ctx.T * 160 + i * 110) % 1600)
            piruleta(L, x, 480, 0.55 * p, colores[i % 5])
        g = rebote(prog(t, r14 + 0.4, 0.4))
        L.texto(960, 770, "a lo grande · en serie · en todas partes", 52 * g, AMARILLO, "black")


def sabores(L, t, dur, ctx):
    """15-17: 1958, el control de la empresa; una bola a rayas a una peseta; palo de madera y luego de plástico."""
    r16, r17 = ctx.rel(16), ctx.rel(17)
    a = sale(prog(t, 0.05, 0.4))
    L.texto(960, 180, "1958", 130, mezcla(FONDO, AMARILLO, a), "black", literal=True)
    if t > r16:
        colores = [FRESA, LIMON, NARANJA_C, COLA, MENTA]
        for i, c in enumerate(colores):
            p = rebote(prog(t, r16 + 0.25 * i, 0.4))
            x = 360 + i * 300
            madera = t < r17 + 1.0
            piruleta(L, x, 470, 1.0 * p, c, palo=MADERA if madera else (236, 236, 230))
        g = rebote(prog(t, r16 + 1.2, 0.4))
        L.texto(960, 770, "una peseta cada uno", 52 * g, AMARILLO, "black")
    if t > r17:
        q = sale(prog(t, r17, 0.4))
        txt = "palo de madera" if t < r17 + 1.0 else "→ de plástico"
        L.caja(960, 310, 560 * q, 80, relleno=PANEL, radio=26)
        L.texto(960, 310, txt, 44 * q, BLANCO, "black")


def gol(L, t, dur, ctx):
    """18-19: se llamaba Gol; era corto, pero no funcionó."""
    r19 = ctx.rel(19)
    g = rebote(prog(t, 0.6, 0.5))
    L.caja(960, 430, 760 * g, 300 * g, relleno=PANEL, borde=VERDE, grosor=6, radio=40)
    L.texto(960, 430, "GOL", 200 * g, VERDE, "black", literal=True)
    if t > r19:
        p = sale(prog(t, r19 + 0.8, 0.4))
        L.linea(620, 330, 1300, 530, mezcla(FONDO, ROJO, p), 18)
        L.texto(960, 760, "hacía falta algo mejor", 56, mezcla(FONDO, AMARILLO, sale(prog(t, r19, 0.4))), "black")


ESCENAS = [(1, barcelona, "impacto"), (3, granja, "barrido"), (5, para_quien, "barrido"), (7, tenedor_palo, "barrido"),
           (10, ventajas, "barrido"), (13, en_serie, "barrido"), (15, sabores, "barrido"), (18, gol, "silbido")]

EFECTOS = [(2, 0.3, "toque"), (6, 0.2, "toque2"), (8, 0.0, "impacto"), (11, 0.0, "toque"), (12, 0.2, "toque"),
           (16, 0.1, "toque2"), (18, 0.6, "impacto")]

SILENCIOS = [(18, 0.5)]

CLAVES = {"pegajosas": "naranja", "palo": "amarillo", "tenedor": "cian", "ninos": "cian", "1958": "amarillo",
          "gol": "cian", "peseta": "naranja", "serie": "amarillo", "mango": "amarillo"}

PLANOS = {7: (1.15, 960, 700), 14: (1.12, 960, 700)}

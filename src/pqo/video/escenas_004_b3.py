"""Bloque 3 del vídeo 004: Dalí, la margarita y, sobre todo, dónde colocarla."""
from __future__ import annotations

import math

from .escenas_004_apertura import (FRESA, LIMON, MENTA, NARANJA_C, PANEL, PAPEL, flor, garabato, piruleta,
                                   reloj_blando, titulo)
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale

NEGRO = (30, 30, 34)


def taza(L, x, y, e=1.0, T=0.0):
    k = e
    L.caja(x, y, 160 * k, 130 * k, relleno=BLANCO, radio=24)
    L.circulo(x + 95 * k, y, 36 * k, borde=BLANCO, grosor=14 * k)
    L.caja(x, y + 80 * k, 240 * k, 24 * k, relleno=BLANCO, radio=12)
    for i in range(3):
        q = (T * 0.5 + i / 3) % 1
        L.circulo(x - 40 * k + i * 40 * k, y - 100 * k - 80 * q * k, 12 * k * (1 - q), relleno=mezcla(FONDO, GRIS, 1 - q))


def logo_viejo(L, t, dur, ctx):
    """1: el logotipo de entonces, letras rojas y negras, que no llamaba la atención."""
    a = sale(prog(t, 0.05, 0.4))
    L.caja(960, 430, 760, 300, relleno=PAPEL, radio=30)
    garabato(L, 860, 400, 300, ROJO, 14, 0.0, a)
    garabato(L, 1080, 470, 260, NEGRO, 12, 2.0, sale(prog(t, 0.4, 0.6)))
    L.texto(960, 760, "rojo y negro: no llamaba la atención", 46, mezcla(FONDO, GRIS, a), "extrabold")


def cafe(L, t, dur, ctx):
    """2-3: 1969, un café con un amigo; ese amigo era Salvador Dalí."""
    r3 = ctx.rel(3)
    a = sale(prog(t, 0.05, 0.4))
    L.texto(960, 160, "1969", 110, mezcla(FONDO, AMARILLO, a), "black", literal=True)
    taza(L, 700, 520, 1.2 * a, ctx.T)
    taza(L, 1220, 520, 1.2 * a, ctx.T + 1.3)
    if t > r3:
        g = rebote(prog(t, r3, 0.45))
        L.caja(1220, 300, 620 * g, 120 * g, relleno=PANEL, borde=AMARILLO, grosor=5, radio=36)
        L.texto(1220, 300, "Salvador Dalí", 64 * g, AMARILLO, "black", literal=True)
        reloj_blando(L, 1220, 760, 0.6 * g, ctx.T)


def dolares(L, t, dur, ctx):
    """4-5: famosísimo y amigo del dinero; Breton: «Avida Dollars», un anagrama."""
    r5 = ctx.rel(5)
    a = sale(prog(t, 0.05, 0.4))
    for i in range(10):
        q = (ctx.T * 0.25 + i / 10) % 1
        L.texto(200 + i * 170, 160 + 600 * q, "$", 60, mezcla(FONDO, VERDE, (1 - q) * a), "black", literal=True)
    if t > r5:
        p = sale(prog(t, r5, 0.5))
        letras_a = "SALVADOR DALI"
        letras_b = "AVIDA DOLLARS"
        # las letras se recolocan de un nombre al otro
        orden = _anagrama(letras_a, letras_b)
        for i, ch in enumerate(letras_a):
            if ch == " ":
                continue
            j = orden[i]
            x0, x1 = 420 + i * 90, 420 + j * 90
            m = suave_l(clamp((t - r5 - 0.8) / 1.2))
            x = x0 + (x1 - x0) * m
            y = 420 - 120 * math.sin(math.pi * m)
            L.texto(x, y, ch, 90 * p, mezcla(FONDO, AMARILLO if m > 0.5 else BLANCO, p), "black", literal=True)
        q = sale(prog(t, r5 + 2.2, 0.4))
        L.texto(960, 640, "«ansioso de dólares»", 54, mezcla(FONDO, GRIS, q), "black")
        L.texto(960, 740, "apodo de André Breton", 40, mezcla(FONDO, GRIS, q), "extrabold")


def _anagrama(a, b):
    """Para cada letra de `a`, la posición que ocupa en `b` (mismas letras)."""
    libres = list(range(len(b)))
    res = []
    for ch in a:
        j = next(k for k in libres if b[k] == ch)
        libres.remove(j)
        res.append(j)
    return res


def suave_l(x):
    return x * x * (3 - 2 * x)


def margarita(L, t, dur, ctx):
    """6-7: menos de una hora; el nombre dentro de una margarita, con colores vivos."""
    r7 = ctx.rel(7)
    a = sale(prog(t, 0.05, 0.4))
    # reloj de arena de una hora que se vacía rápido
    q = clamp(t / 3.0)
    L.poligono([(560, 280), (720, 280), (640, 400)], mezcla(FONDO, AMARILLO, 0.3 * a))
    L.poligono([(560, 520), (720, 520), (640, 400)], mezcla(FONDO, AMARILLO, 0.3 * a))
    L.poligono([(560 + 80 * q, 280 + 120 * q), (720 - 80 * q, 280 + 120 * q), (640, 400)], mezcla(FONDO, AMARILLO, a))
    L.texto(640, 620, "menos de una hora", 44, mezcla(FONDO, BLANCO, a), "black")
    if t > r7:
        g = rebote(prog(t, r7, 0.5))
        flor(L, 1320, 430, 220 * g, giro=ctx.T * 0.15)
        garabato(L, 1320, 420, 230 * g, ROJO, 14, ctx.T, sale(prog(t, r7 + 0.4, 0.9)))
        L.texto(1320, 760, "una margarita", 50 * g, AMARILLO, "black")


def colocarlo(L, t, dur, ctx):
    """8-9: lo más inteligente no fue el dibujo, sino dónde colocarlo."""
    r9 = ctx.rel(9)
    a = sale(prog(t, 0.05, 0.4))
    L.texto(960, 330, "No fue el dibujo", 80, mezcla(FONDO, GRIS, a), "black")
    if t > r9:
        g = rebote(prog(t, r9, 0.45))
        L.caja(960, 560, 1000 * g, 160 * g, relleno=AMARILLO, radio=40)
        L.texto(960, 560, "Fue dónde colocarlo", 76 * g, FONDO, "black")


def arriba(L, t, dur, ctx):
    """10-11: el logotipo arriba, no en un lado; se ve entero desde cualquier ángulo."""
    r11 = ctx.rel(11)
    a = sale(prog(t, 0.05, 0.4))
    # a la izquierda: logo en un lado (solo se ve un trozo)
    piruleta(L, 560, 420, 1.8 * a, envuelta=True)
    L.caja(560 + 70, 420, 60, 110, relleno=AMARILLO, radio=10)
    L.texto(560, 780, "en un lado", 46, mezcla(FONDO, GRIS, a), "black")
    b = rebote(prog(t, 0.8, 0.45))
    piruleta(L, 1360, 420, 1.8 * b, envuelta=True, flor_arriba=True)
    L.texto(1360, 780, "arriba", 56, mezcla(FONDO, AMARILLO, b), "black")
    if t > r11:
        for k in range(8):  # miradas desde todos los ángulos
            ang = k * math.pi / 4 + ctx.T * 0.3
            p = sale(prog(t, r11 + 0.1 * k, 0.4))
            x, y = 1360 + math.cos(ang) * 300, 400 + math.sin(ang) * 220
            L.flecha(x, y, 1360 + math.cos(ang) * 200, 400 + math.sin(ang) * 150, mezcla(FONDO, CIAN, p), 6, 18)


def expositor(L, t, dur, ctx):
    """12-14: el expositor visto desde arriba; trozos de letras frente a la marca entera."""
    r13, r14 = ctx.rel(13), ctx.rel(14)
    a = sale(prog(t, 0.05, 0.4))
    if t < r14:
        titulo(L, t, "Un expositor, visto desde arriba", 150, 56, BLANCO)
    lado = t > r13 + 1.2  # primero «logo en un lado», luego «arriba»
    cols = [FRESA, LIMON, MENTA, NARANJA_C]
    for i in range(4):
        for j in range(6):
            x, y = 520 + j * 176, 270 + i * 120
            p = rebote(prog(t, 0.2 + 0.03 * (i * 6 + j), 0.3))
            L.circulo(x, y, 62 * p, relleno=mezcla((246, 244, 236), cols[(i + j) % 4], 0.5))
            if t > r13:
                if lado:
                    flor(L, x, y, 50 * p, giro=0.3 * i)
                else:
                    L.caja(x + 48, y, 22 * p, 60 * p, relleno=AMARILLO, radio=6)
    if t > r13:
        L.texto(960, 730, "arriba: la marca entera en cada bola" if lado else "en un lado: trozos de letras", 44,
                AMARILLO if lado else GRIS, "black")
    if t > r14:
        g = rebote(prog(t, r14, 0.4))
        L.caja(960, 160, 900 * g, 80 * g, relleno=PANEL, borde=AMARILLO, grosor=4, radio=26)
        L.texto(960, 160, "diseño pensado para vender", 42 * g, AMARILLO, "black")


def colores(L, t, dur, ctx):
    """15-17: los colores: amarillo que llama desde lejos y rojo que resalta; se reconoce sin leerlo."""
    r16, r17 = ctx.rel(16), ctx.rel(17)
    titulo(L, t, "Los colores", 140, 80, AMARILLO)
    if r16 < t < r17:
        p = sale(prog(t, r16, 0.5))
        L.circulo(700, 480, 200 * p, relleno=AMARILLO)
        garabato(L, 700, 480, 220 * p, ROJO, 18, ctx.T, p)
        L.circulo(1220, 480, 200 * p, relleno=(90, 100, 120))
        garabato(L, 1220, 480, 220 * p, (110, 120, 140), 18, ctx.T, p)
        L.texto(700, 740, "se ve desde lejos", 44, mezcla(FONDO, AMARILLO, p), "black")
        L.texto(1220, 740, "se pierde", 44, mezcla(FONDO, GRIS, p), "black")
    if t > r17:
        q = sale(prog(t, r17, 1.2))
        # alejamos el punto de vista: la flor se hace pequeña pero se sigue reconociendo
        flor(L, 960, 450, 260 * (1 - 0.8 * q))
        garabato(L, 960, 440, 260 * (1 - 0.8 * q), ROJO, max(3, 16 * (1 - 0.8 * q)), ctx.T, 1.0)
        L.texto(960, 740, "aunque no puedas leerlo", 46, mezcla(FONDO, BLANCO, q), "black")


def retocado(L, t, dur, ctx):
    """18-19: se ha retocado, pero la flor sigue ahí; cuánto cobró, nadie lo sabe."""
    r19 = ctx.rel(19)
    for i in range(4):
        p = rebote(prog(t, 0.1 + 0.25 * i, 0.4))
        flor(L, 420 + i * 360, 420, (90 + 8 * i) * p, petalos=8 + (i % 2), color=mezcla(AMARILLO, NARANJA, 0.1 * i))
        L.texto(420 + i * 360, 600, ["1969", "…", "…", "hoy"][i], 44 * p, GRIS, "black", literal=True)
    if t > r19:
        g = rebote(prog(t, r19, 0.45))
        L.caja(960, 780, 900 * g, 110 * g, relleno=PANEL, borde=CIAN, grosor=4, radio=34)
        L.texto(960, 780, "¿Cuánto cobró? Nadie lo sabe", 48 * g, CIAN, "black")


ESCENAS = [(1, logo_viejo, "impacto"), (2, cafe, "barrido"), (4, dolares, "barrido"), (6, margarita, "barrido"),
           (8, colocarlo, "silbido"), (10, arriba, "barrido"), (12, expositor, "barrido"), (15, colores, "barrido"),
           (18, retocado, "barrido")]

EFECTOS = [(3, 0.1, "impacto"), (5, 0.8, "toque"), (7, 0.2, "toque2"), (9, 0.0, "impacto"), (11, 0.1, "toque"),
           (13, 1.2, "toque2"), (16, 0.1, "toque"), (19, 0.1, "toque2")]

SILENCIOS = [(9, 0.5)]

MOSTRAR = {"breton": "Breton", "avida": "Avida", "dolars": "Dollars"}

CLAVES = {"dali": "amarillo", "1969": "amarillo", "margarita": "amarillo", "arriba": "amarillo",
          "colocarlo": "amarillo", "amarillo": "amarillo", "rojo": "naranja", "dolares": "cian", "dolars": "cian",
          "flor": "amarillo", "fortuna": "cian", "vender": "naranja"}

PLANOS = {13: (1.12, 960, 700)}

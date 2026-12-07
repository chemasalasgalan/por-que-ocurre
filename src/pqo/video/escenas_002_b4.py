"""Bloque 4 del vídeo 002: lo que sí acaba con un imán, y por qué el de la nevera es tan flojo."""
from __future__ import annotations

import math

from .escenas_001 import visto
from .escenas_002_apertura import (NORTE, PANEL, SUR, iman_barra, iman_herradura, iman_nevera, nevera, termometro)
from .escenas_002_b2 import COLORES_DOMINIO, azar, rejilla
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave

GOMA = (60, 60, 66)
NEO = (190, 196, 206)


def llama(L, x, y, T, e=1.0):
    for k in range(3):
        f = 1 + 0.12 * math.sin(T * 9 + k)
        c = [ROJO, NARANJA, AMARILLO][k]
        s = (1 - 0.28 * k) * e * f
        L.circulo(x, y, 60 * s, relleno=c)
        L.poligono([(x - 55 * s, y - 10 * s), (x, y - 170 * s), (x + 55 * s, y - 10 * s)], c)


def estropear(L, t, dur, ctx):
    """1-3: no se gasta, pero se puede estropear; sobre todo con calor."""
    r2, r3 = ctx.rel(2), ctx.rel(3)
    g = rebote(prog(t, 0.0, 0.35))
    L.texto(960, 180, "Sí", 140 * g, AMARILLO, "black")
    iman_herradura(L, 960, 470, 1.2, sale(prog(t, 0.2, 0.4)))
    if t > r2:
        L.texto(960, 760, "no se gasta... pero se estropea", 52, mezcla(FONDO, BLANCO, sale(prog(t, r2, 0.35))), "black")
    if t > r3:
        llama(L, 1450, 620, ctx.T, sale(prog(t, r3, 0.4)))
        llama(L, 470, 620, ctx.T, sale(prog(t, r3 + 0.2, 0.4)))


def agitacion(L, t, dur, ctx):
    """4-7: el calor es agitación; por encima de un umbral, el orden desaparece de golpe."""
    r5, r6, r7 = ctx.rel(5), ctx.rel(6), ctx.rel(7)
    calor = clamp(0.3 * prog(t, r5, 1.5) + 0.3 * prog(t, r6, 1.5) + 0.4 * prog(t, r7 + 1.5, 1.2))
    color = mezcla(CIAN, ROJO, calor)
    termometro(L, 220, 520, calor, color, 460)
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 130, "El calor es movimiento", 70, mezcla(FONDO, BLANCO, a), "black")
    roto = calor > 0.85

    def ang(i, j):
        tiembla = (0.15 + 0.9 * calor) * math.sin(ctx.T * (8 + 6 * calor) + i * 1.7 + j * 2.3)
        if roto:
            return azar(i, j) + tiembla
        return -math.pi / 2 + tiembla

    rejilla(L, 1020, 560, 1360, 560, 14, 6, ang, lambda i, j: mezcla(AMARILLO, ROJO, calor), 62)
    if r6 < t and not roto:
        L.texto(1020, 900 - 20, "un poco más débil", 44, mezcla(FONDO, GRIS, sale(prog(t, r6, 0.4))), "extrabold")
    if roto:
        g = rebote(prog(t, r7 + 2.6, 0.3))
        L.caja(1020, 560, 640 * g, 150 * g, relleno=FONDO, borde=ROJO, grosor=5, radio=30)
        L.texto(1020, 560, "¡Orden roto!", 76 * g, ROJO, "black")


def curie(L, t, dur, ctx):
    """8-10: temperatura de Curie; el hierro, a 770 grados."""
    r9, r10 = ctx.rel(9), ctx.rel(10)
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 160, "Temperatura de Curie", 86, mezcla(FONDO, AMARILLO, a), "black")
    L.texto(960, 260, "Pierre Curie, 1895", 44, mezcla(FONDO, GRIS, a), "extrabold")
    if t > r9:
        p = sale(prog(t, r9, 1.2))
        L.texto(960, 520, f"{int(round(770 * p))} °C", 200, NARANJA, "black")
        L.texto(960, 670, "en el hierro", 52, mezcla(FONDO, BLANCO, sale(prog(t, r9, 0.4))), "extrabold")
    if t > r10:
        q = sale(prog(t, r10, 0.4))
        L.caja(960, 820 - 10, 1000, 100, relleno=PANEL, radio=30)
        L.texto(960, 810, "por encima, deja de ser magnético", 46, mezcla(PANEL, BLANCO, q), "extrabold")


def reimantar(L, t, dur, ctx):
    """11-12: si un imán pasa de su Curie, no se recupera al enfriarse: hay que volver a imantarlo."""
    r12 = ctx.rel(12)
    pasos = [("caliente", ROJO), ("frío otra vez", CIAN)]
    for k, (s, c) in enumerate(pasos):
        p = sale(prog(t, 0.2 + 1.2 * k, 0.4))
        x = 560 + 800 * k
        if p <= 0:
            continue
        if k == 0:
            iman_barra(L, x, 480, 380, 120)
            llama(L, x, 700, ctx.T, 0.6 * p)
        else:
            L.caja(x, 480, 380, 120, relleno=GRIS, radio=6)
            L.texto(x, 480, "?", 70, FONDO, "black")
        L.texto(x, 300, s, 54, mezcla(FONDO, c, p), "black")
    if t > 1.4:
        L.flecha(820, 480, 1120, 480, BLANCO, 10, 30)
    if t > r12:
        g = rebote(prog(t, r12, 0.35))
        L.caja(960, 820 - 20, 980 * g, 120 * g, relleno=PANEL, borde=AMARILLO, grosor=4, radio=30)
        L.texto(960, 800, "Hay que volver a imantarlo", 56 * g, AMARILLO, "black")


def vaso(L, x, y, color, e=1.0):
    L.caja(x, y, 300 * e, 320 * e, borde=mezcla(BLANCO, FONDO, 0.3), grosor=6, radio=24)
    L.caja(x, y + 40 * e, 280 * e, 230 * e, relleno=mezcla(FONDO, color, 0.55), radio=20)


def gadolinio_vasos(L, t, dur, ctx):
    """13-17: el gadolinio: Curie a unos 20 grados; agua fría, se pega; agua tibia, se suelta."""
    r14, r15, r16, r17 = (ctx.rel(n) for n in (14, 15, 16, 17))
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 120, "Gadolinio", 86, mezcla(FONDO, AMARILLO, a), "black")
    if t > r14:
        L.texto(960, 210, "temperatura de Curie: unos 20 °C", 46, mezcla(FONDO, BLANCO, sale(prog(t, r14, 0.35))),
                "extrabold")
    vaso(L, 430, 640, CIAN, 0.9)
    L.texto(430, 820, "agua fría", 40, CIAN, "extrabold")
    vaso(L, 1490, 640, NARANJA, 0.9)
    L.texto(1490, 820, "agua tibia", 40, NARANJA, "extrabold")
    iman_barra(L, 960, 340, 420, 110)
    # el trozo de gadolinio: sale del agua fría, se pega; pasa a la tibia; vuelve y ya no se pega
    if t < r15:
        gx, gy, pegado = 430, 650, False
    elif t < r16:
        q = sale(prog(t, r15, 0.9))
        gx, gy, pegado = 430 + 530 * q, 650 - 210 * q, q > 0.95
    else:
        q = sale(prog(t, r16, 0.9))
        gx, gy = 960 + 530 * q, 440 + 210 * q
        if t > r16 + 2.0:  # sale tibio y se acerca al imán: no se pega
            w = sale(prog(t, r16 + 2.0, 0.9))
            gx, gy = 1490 - 530 * w, 650 - 130 * w
        pegado = False
    L.caja(gx, gy, 170, 70, relleno=(170, 170, 160), borde=BLANCO, grosor=3, radio=8)
    L.texto(gx, gy, "Gd", 40, FONDO, "black", literal=True)
    if pegado:
        L.texto(1250, 440, "¡se pega!", 50, CIAN, "black")
    if t > r16 + 2.9:
        L.texto(1250, 440, "no se pega", 50, NARANJA, "black")
    if t > r17:
        L.texto(960, 760, "magnético en invierno", 40, mezcla(FONDO, BLANCO, sale(prog(t, r17, 0.3))), "extrabold")


def golpes(L, t, dur, ctx):
    """18-20: también lo debilitan los golpes y otro imán más fuerte al revés."""
    r19, r20 = ctx.rel(19), ctx.rel(20)
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 130, "Otras dos maneras", 70, mezcla(FONDO, BLANCO, a), "black")
    # izquierda: martillo
    b = sale(prog(t, r19, 0.35))
    L.caja(500, 540, 720, 600, relleno=PANEL, radio=40, borde=mezcla(PANEL, NARANJA, b), grosor=4)
    golpe = abs(math.sin(ctx.T * 3)) if t > r19 else 0.0
    iman_barra(L, 500, 640, 360, 100)
    ang = -0.9 * (1 - golpe)
    hx, hy = 500 + 160 * math.cos(ang - 1.2), 560 + 160 * math.sin(ang - 1.2)
    L.linea(660, 520, hx, hy, (150, 100, 60), 18)
    L.caja(hx, hy, 90, 60, relleno=GRIS, radio=8)
    L.texto(500, 310, "golpes", 52, mezcla(PANEL, NARANJA, b), "black")
    # derecha: imán más fuerte al revés
    c = sale(prog(t, r20, 0.35))
    L.caja(1420, 540, 720, 600, relleno=PANEL, radio=40, borde=mezcla(PANEL, ROJO, c), grosor=4)
    vuelta = suave(prog(t, r20 + 1.0, 1.5))
    iman_barra(L, 1420, 640, 300, 90, math.pi * vuelta)
    if c > 0:
        iman_barra(L, 1420, 450, 440, 130, math.pi, c)
    L.texto(1420, 310, "un imán más fuerte", 46, mezcla(PANEL, ROJO, c), "black")


def un_siglo(L, t, dur, ctx):
    """21-24: sin calor ni golpes, dura muchísimo: unos pocos por ciento en un siglo."""
    r22, r23, r24 = ctx.rel(22), ctx.rel(23), ctx.rel(24)
    if t < r22:
        L.texto(960, 520, "¿Cuánto dura?", 110 * rebote(prog(t, 0.05, 0.35)), BLANCO, "black")
        return
    g = rebote(prog(t, r22, 0.35))
    L.texto(960, 170, "Muchísimo", 100 * g, AMARILLO, "black")
    p = suave(prog(t, r23, max(1.5, r24 - r23)))
    L.linea(260, 680, 1660, 680, PANEL, 14)
    L.linea(260, 680, 260 + 1400 * p, 680, CIAN, 14)
    L.texto(260, 750, "hoy", 40, BLANCO, "extrabold")
    L.texto(1660, 750, "100 años", 40, BLANCO, "extrabold")
    fuerza = 100 - 3 * p
    L.texto(960, 470, f"{fuerza:.0f} %", 140, mezcla(FONDO, VERDE, sale(prog(t, r23, 0.4))), "black")
    L.texto(960, 580, "de su fuerza (unos pocos por ciento menos)", 36, mezcla(FONDO, GRIS, sale(prog(t, r23, 0.4))),
            "semibold")
    if t > r24:
        L.texto(960, 860, "prácticamente permanente", 48, mezcla(FONDO, AMARILLO, sale(prog(t, r24, 0.35))), "black")


def pizzeria(L, t, dur, ctx):
    """25-28: el imán de la pizzería: goma con polvo cerámico, flojo y barato."""
    r26, r27, r28 = ctx.rel(26), ctx.rel(27), ctx.rel(28)
    nevera(L, 460, 560, 0.9)
    resbala = 40 * suave(prog(t, 0.5, 2.0)) * abs(math.sin(ctx.T * 1.3))
    L.caja(480, 470 + resbala, 230, 290, relleno=BLANCO, radio=6)  # el folio
    L.caja(480, 360 + resbala, 200, 130, relleno=NARANJA, radio=14)
    L.texto(480, 360 + resbala, "PIZZA", 40, BLANCO, "black")
    if t > r26:
        L.texto(1340, 260, "barato, no fuerte", 56, mezcla(FONDO, AMARILLO, sale(prog(t, r26, 0.35))), "black")
    if t > r27:  # corte: goma con granitos dentro
        q = sale(prog(t, r27, 0.5))
        L.caja(1340, 520, 760 * q, 220 * q, relleno=GOMA, radio=20)
        for i in range(int(70 * q)):
            L.circulo(1000 + (i * 97) % 680, 440 + (i * 53) % 160, 8, relleno=(140, 100, 80))
        L.texto(1340, 700, "goma + polvo cerámico", 44, mezcla(FONDO, BLANCO, q), "extrabold")
    if t > r28:
        L.texto(1340, 790, "mucho más flojo que los mejores", 38, mezcla(FONDO, GRIS, sale(prog(t, r28, 0.35))),
                "semibold")


def franjas(L, t, dur, ctx):
    """29-33: el truco: franjas norte-sur que concentran la fuerza en una cara."""
    r30, r31, r32, r33 = (ctx.rel(n) for n in (30, 31, 32, 33))
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 130, "Un truco escondido", 70, mezcla(FONDO, AMARILLO, a), "black")
    x0, w, y, h = 360, 1200, 560, 140
    vuelta = suave(prog(t, r33, 1.0))
    if t < r31:  # superficie que parece lisa
        L.caja(960, y, w, h, relleno=GOMA, radio=16)
        if t > r30:
            L.texto(960, y + 160, "parece lisa", 46, mezcla(FONDO, GRIS, sale(prog(t, r30, 0.3))), "extrabold")
        return
    n = 12
    p = sale(prog(t, r31, 1.0))
    for k in range(n):
        x = x0 + (k + 0.5) * w / n
        c = NORTE if k % 2 == 0 else SUR
        L.caja(x, y, w / n - 4, h, relleno=mezcla(GOMA, c, p), radio=6)
        if p > 0.6:
            L.texto(x, y, "N" if k % 2 == 0 else "S", 44, BLANCO, "black", literal=True)
    if t > r32:  # campo: arquitos cortos por una cara, casi nada por la otra
        q = sale(prog(t, r32, 0.5))
        lado = -1 if vuelta < 0.5 else 1
        for k in range(n - 1):
            xa = x0 + (k + 0.5) * w / n
            xb = xa + w / n
            for s in range(10):
                u0, u1 = s / 10, (s + 1) / 10
                ya = y + lado * (h / 2 + 50 * math.sin(math.pi * u0) * q + 4)
                yb = y + lado * (h / 2 + 50 * math.sin(math.pi * u1) * q + 4)
                L.linea(xa + (xb - xa) * u0, ya, xa + (xb - xa) * u1, yb, mezcla(FONDO, CIAN, 0.8 * q), 4)
        L.texto(1700, y + lado * 130, "cara que se pega", 36, mezcla(FONDO, CIAN, q), "extrabold")
    if t > r33:
        g = rebote(prog(t, r33 + 0.6, 0.35))
        L.texto(960, 860, "del revés, no se sujeta", 52 * g, NARANJA, "black")


def deslizar(L, t, dur, ctx):
    """34-37: experimento casero: dos imanes de nevera deslizándose dan tirones."""
    r35, r36, r37 = ctx.rel(35), ctx.rel(36), ctx.rel(37)
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 130, "Pruébalo en casa", 76, mezcla(FONDO, AMARILLO, a), "black")
    n = 12
    for k in range(n):  # imán de abajo, fijo
        x = 360 + (k + 0.5) * 100
        L.caja(x, 620, 96, 90, relleno=NORTE if k % 2 == 0 else SUR, radio=6)
    if t > r35:
        # el de arriba avanza a tirones: se queda un rato en cada franja y salta a la siguiente
        u = (t - r35) * 0.8
        salto = math.floor(u) + suave(clamp((u % 1 - 0.6) / 0.4))
        dx = 100 * (salto % 4)
        for k in range(8):
            x = 560 + dx + (k + 0.5) * 100
            L.caja(x, 520, 96, 90, relleno=SUR if k % 2 == 0 else NORTE, radio=6)
        L.caja(560 + dx + 400, 440, 160, 60, relleno=(240, 205, 170), radio=30)  # dedo
    if t > r36:  # gráfica de los tirones
        L.texto(960, 800, "tirón, tirón, tirón...", 46, mezcla(FONDO, CIAN, sale(prog(t, r36, 0.35))), "black")
    if t > r37:
        L.texto(960, 880, "cada tirón es una franja que encaja", 38, mezcla(FONDO, GRIS, sale(prog(t, r37, 0.35))),
                "semibold")


def neodimio(L, t, dur, ctx):
    """38-41: neodimio: Sagawa y General Motors; 1 gramo sostiene 1 kilo; dónde están."""
    r39, r40, r41 = ctx.rel(39), ctx.rel(40), ctx.rel(41)
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 130, "Imanes de neodimio", 76, mezcla(FONDO, AMARILLO, a), "black")
    if t < r40:
        L.circulo(960, 480, 120 * rebote(prog(t, 0.2, 0.4)), relleno=NEO)
        L.circulo(960, 480, 60 * rebote(prog(t, 0.2, 0.4)), relleno=FONDO)
        if t > r39:
            for k, (s, sub) in enumerate((("Masato Sagawa", "Japón"), ("General Motors", "EE. UU."))):
                p = sale(prog(t, r39 + 0.6 * k, 0.35))
                L.caja(560 + 800 * k, 720, 600, 140, relleno=PANEL, radio=30)
                L.texto(560 + 800 * k, 700, s, 48, mezcla(PANEL, BLANCO, p), "black")
                L.texto(560 + 800 * k, 755, sub, 34, mezcla(PANEL, GRIS, p), "extrabold")
            L.texto(960, 860, "principios de los años ochenta", 40, mezcla(FONDO, GRIS, sale(prog(t, r39 + 1.0, 0.4))),
                    "extrabold")
        return
    if t < r41:
        p = sale(prog(t, r40, 0.4))
        L.texto(560, 300, "Nd · Fe · B", 64, mezcla(FONDO, CIAN, p), "black", literal=True)
        L.circulo(560, 520, 40, relleno=NEO)
        L.texto(560, 620, "1 gramo", 50, BLANCO, "black")
        sube = sale(prog(t, r40 + 1.5, 0.8))
        L.caja(1300, 640 - 60 * sube, 360, 200, relleno=GRIS, radio=12)
        L.texto(1300, 640 - 60 * sube, "1 kg", 80, FONDO, "black")
        L.circulo(1300, 510 - 60 * sube, 30, relleno=NEO)
        return
    usos = ["coches eléctricos", "aerogeneradores", "auriculares", "discos duros"]
    for i, s in enumerate(usos):
        p = sale(prog(t, r41 + 0.5 + 0.8 * i, 0.35))
        y = 300 + i * 140
        if p <= 0:
            L.caja(960, y, 900, 110, borde=mezcla(FONDO, GRIS, 0.5), grosor=3, radio=30)
            continue
        L.caja(960, y, 900, 110, relleno=PANEL, radio=30)
        visto(L, 600, y, 50, prog(t, r41 + 0.6 + 0.8 * i, 0.3))
        L.texto(680, y, s, 52, mezcla(PANEL, BLANCO, p), "extrabold", "lm")


def punto_debil(L, t, dur, ctx):
    """42-44: su punto débil es el calor: unos 80 grados; en los coches, aditivos."""
    r43, r44 = ctx.rel(43), ctx.rel(44)
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 140, "Su punto débil: el calor", 72, mezcla(FONDO, NARANJA, a), "black")
    calor = sale(prog(t, r43, 1.5))
    termometro(L, 420, 540, 0.2 + 0.6 * calor, mezcla(CIAN, ROJO, calor), 420)
    L.texto(560, 540, f"{int(round(20 + 60 * calor))} °C", 90, mezcla(CIAN, ROJO, calor), "black", "lm")
    if t > r44:
        p = sale(prog(t, r44, 0.4))
        L.caja(1380, 560, 620, 300, relleno=PANEL, borde=VERDE, grosor=4, radio=30)
        L.texto(1380, 500, "en coches eléctricos:", 40, mezcla(PANEL, BLANCO, p), "extrabold")
        L.texto(1380, 590, "+ disprosio, terbio", 48, mezcla(PANEL, VERDE, p), "black")


ESCENAS = [(1, estropear, "impacto"), (4, agitacion, "barrido"), (8, curie, "barrido"), (11, reimantar, "barrido"),
           (13, gadolinio_vasos, "barrido"), (18, golpes, "barrido"), (21, un_siglo, "barrido"),
           (25, pizzeria, "barrido"), (29, franjas, "barrido"), (34, deslizar, "barrido"), (38, neodimio, "impacto"),
           (42, punto_debil, "barrido")]

EFECTOS = [(9, 0.0, "toque"), (12, 0.0, "toque2"), (16, 0.0, "toque"), (22, 0.0, "impacto"), (31, 0.0, "toque"),
           (33, 0.6, "toque2"), (40, 1.5, "toque")]

SILENCIOS = [(13, 0.6)]

MOSTRAR = {"kuri": "Curie"}

CLAVES = {"calor": "naranja", "calentarlo": "naranja", "curie": "amarillo", "grados": "naranja", "gadolinio": "amarillo",
          "golpearlo": "naranja", "siglo": "amarillo", "permanente": "amarillo", "franjas": "cian", "norte": "cian",
          "sur": "cian", "neodimio": "amarillo", "tirones": "cian", "barato": "naranja"}

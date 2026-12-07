"""Bloque 3 del vídeo 002: todo es un poco magnético; la rana que flota."""
from __future__ import annotations

import math

from .escenas_002_apertura import NORTE, PANEL, SUR, bobina, iman_barra, iman_herradura, iman_nevera, rana
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave

AGUA = (90, 170, 240)


def gota(L, x, y, e=1.0):
    L.circulo(x, y + 20 * e, 60 * e, relleno=AGUA)
    L.poligono([(x - 52 * e, y + 0 * e), (x, y - 90 * e), (x + 52 * e, y + 0 * e)], AGUA)
    L.circulo(x - 20 * e, y + 6 * e, 14 * e, relleno=mezcla(AGUA, (255, 255, 255), 0.6))


def la_rana(L, t, dur, ctx):
    """1-3: y ahora, la rana; no es del todo verdad que no sean magnéticos."""
    r2, r3 = ctx.rel(2), ctx.rel(3)
    rana(L, 960, 540 + 10 * math.sin(ctx.T * 2), 1.4 * rebote(prog(t, 0.05, 0.4)), ctx.T)
    if t > r2:
        cosas = ["madera", "agua", "tu cuerpo"]
        for i, s in enumerate(cosas):
            p = sale(prog(t, r2 + 0.4 * i, 0.3))
            L.texto(400 + i * 560, 860, s + ": no magnético", 40, mezcla(FONDO, GRIS, p), "extrabold")
    if t > r3:
        g = rebote(prog(t, r3, 0.35))
        L.caja(960, 180, 860 * g, 130 * g, relleno=ROJO, radio=30)
        L.texto(960, 180, "No es del todo verdad", 62 * g, BLANCO, "black")


def todo_responde(L, t, dur, ctx):
    """4-5: todo responde un poco, pero muy débil."""
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 150, "Todo responde un poco", 74, mezcla(FONDO, BLANCO, a), "black")
    iman_barra(L, 960, 360, 420, 110)
    objetos = [(380, "madera", (170, 120, 70)), (740, "agua", AGUA), (1180, "plástico", (230, 120, 200)),
               (1540, "tú", (240, 205, 170))]
    for i, (x, s, c) in enumerate(objetos):
        p = sale(prog(t, 0.4 + 0.3 * i, 0.35))
        L.circulo(x, 660, 80 * p, relleno=c)
        L.texto(x, 790, s, 40, mezcla(FONDO, BLANCO, p), "extrabold")
        if t > ctx.rel(5):  # flechitas diminutas: una respuesta débil
            k = 0.5 + 0.5 * math.sin(ctx.T * 4 + i)
            L.flecha(x, 560, x, 560 - 30 * k, mezcla(FONDO, CIAN, 0.7), 4, 12)
    if t > ctx.rel(5):
        L.texto(960, 860, "tan débil que no se ve", 44, mezcla(FONDO, GRIS, sale(prog(t, ctx.rel(5), 0.4))),
                "extrabold")


def agua_repelida(L, t, dur, ctx):
    """6-8: el agua es repelida, muy débilmente: diamagnetismo."""
    r7, r8 = ctx.rel(7), ctx.rel(8)
    iman_barra(L, 960, 760, 460, 120)
    empuje = 18 * sale(prog(t, 0.6, 0.8))
    gota(L, 960, 470 - empuje, 1.5)
    p = sale(prog(t, 0.6, 0.4))
    L.flecha(1150, 560, 1150, 560 - 140 * p, CIAN, 10, 30)
    L.texto(1330, 480, "la repele", 52, mezcla(FONDO, CIAN, p), "black")
    if t > r7:
        L.texto(1330, 560, "muy, muy poco", 40, mezcla(FONDO, GRIS, sale(prog(t, r7, 0.3))), "extrabold")
    if t > r8:
        g = rebote(prog(t, r8, 0.35))
        L.caja(960, 170, 820 * g, 130 * g, relleno=PANEL, borde=CIAN, grosor=4, radio=30)
        L.texto(960, 170, "diamagnetismo", 76 * g, CIAN, "black")


def invisible(L, t, dur, ctx):
    """9-10: con un imán de nevera, nada; con uno muy potente, todo cambia."""
    r10 = ctx.rel(10)
    a = sale(prog(t, 0, 0.35))
    L.caja(500, 540, 680, 600, relleno=PANEL, radio=40)
    iman_nevera(L, 500, 420, 1.2)
    gota(L, 500, 660, 0.9)
    L.texto(500, 290, "imán de nevera", 44, mezcla(PANEL, BLANCO, a), "extrabold")
    L.texto(500, 790, "efecto: invisible", 40, mezcla(PANEL, GRIS, a), "extrabold")
    b = sale(prog(t, r10, 0.4))
    L.caja(1420, 540, 680, 600, relleno=PANEL, radio=40, borde=mezcla(PANEL, AMARILLO, b), grosor=5)
    if b > 0:
        bobina(L, 1420, 560, ctx.T, b, 420)
        gota(L, 1420, 520 - 60 * sale(prog(t, r10 + 0.5, 0.8)), 0.7)
        L.texto(1420, 290, "imán gigante", 44, mezcla(PANEL, AMARILLO, b), "extrabold")


def laboratorio(L, t, dur, ctx):
    """11-14: 1997, Andre Geim hace flotar una rana a 16 teslas."""
    r12, r13, r14 = ctx.rel(12), ctx.rel(13), ctx.rel(14)
    a = sale(prog(t, 0.05, 0.35))
    L.texto(380, 150, "1997", 90, mezcla(FONDO, AMARILLO, a), "black")
    L.texto(380, 240, "Países Bajos", 40, mezcla(FONDO, GRIS, a), "extrabold")
    L.texto(380, 300, "Andre Geim", 44, mezcla(FONDO, BLANCO, a), "extrabold")
    bobina(L, 960, 520, ctx.T, 1.0, 560)
    sube = sale(prog(t, r13, 1.4))
    y = 700 - 230 * sube + 12 * math.sin(ctx.T * 2.4) * sube
    rana(L, 960, y, 0.9, ctx.T)
    if t > r14:  # fuerzas equilibradas
        p = sale(prog(t, r14, 0.4))
        L.flecha(830, y, 830, y - 170 * p, CIAN, 12, 34)
        L.texto(680, y - 120, "campo", 44, mezcla(FONDO, CIAN, p), "black", "rm")
        L.flecha(830, y + 40, 830, y + 40 + 170 * p, ROJO, 12, 34)
        L.texto(680, y + 140, "gravedad", 44, mezcla(FONDO, ROJO, p), "black", "rm")
    b = sale(prog(t, 0.8, 0.5))
    L.texto(1560, 250, f"{int(round(16 * b))} T", 120, AMARILLO, "black")
    if t > r12:
        c = sale(prog(t, r12, 1.2))
        L.texto(1560, 380, f"{int(round(300000 * c)):,}".replace(",", ".") + " ×", 60, CIAN, "black")
        L.texto(1560, 440, "el campo de la Tierra", 36, mezcla(FONDO, GRIS, sale(prog(t, r12, 0.3))), "extrabold")


def premios(L, t, dur, ctx):
    """15-17: Ig Nobel en 2000 y Nobel en 2010: el único con los dos."""
    r16, r17 = ctx.rel(16), ctx.rel(17)
    a = rebote(prog(t, 0.1, 0.4))
    L.circulo(560, 480, 170 * a, relleno=mezcla(FONDO, NARANJA, 0.8))
    L.circulo(560, 480, 130 * a, relleno=NARANJA)
    L.texto(560, 470, "Ig", 90 * a, FONDO, "black")
    L.texto(560, 720, "Ig Nobel", 56, mezcla(FONDO, NARANJA, a), "black")
    L.texto(560, 790, "2000 · la rana", 40, mezcla(FONDO, GRIS, a), "extrabold")
    b = rebote(prog(t, r16, 0.4))
    if b > 0:
        L.circulo(1360, 480, 170 * b, relleno=mezcla(FONDO, AMARILLO, 0.8))
        L.circulo(1360, 480, 130 * b, relleno=AMARILLO)
        L.texto(1360, 470, "N", 100 * b, FONDO, "black", literal=True)
        L.texto(1360, 720, "Nobel", 56, mezcla(FONDO, AMARILLO, b), "black")
        L.texto(1360, 790, "2010 · el grafeno", 40, mezcla(FONDO, GRIS, b), "extrabold")
    if t > r17:
        g = rebote(prog(t, r17, 0.35))
        L.caja(960, 170, 900 * g, 120 * g, relleno=PANEL, borde=AMARILLO, grosor=4, radio=30)
        L.texto(960, 170, "La única persona con los dos", 54 * g, BLANCO, "black")


def escala(L, t, dur, ctx):
    """18-19: escala de campos magnéticos (logarítmica)."""
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 130, "¿Cuánto es un tesla?", 70, mezcla(FONDO, BLANCO, a), "black")
    datos = [("La Tierra", 0.00005, "0,00005 T", CIAN, 0.0), ("Imán de nevera", 0.005, "≈ 0,005 T", NARANJA, 0.0),
             ("Resonancia", 3, "hasta 3 T", VERDE, ctx.rel(19)), ("La rana", 16, "16 T", AMARILLO, 0.0),
             ("Florida", 45, "más de 45 T", ROJO, 0.4)]
    lo, hi = math.log10(0.00002), math.log10(60)
    for i, (s, v, et, c, ini) in enumerate(datos):
        p = sale(prog(t, ini + 0.3 * i, 0.7))
        y = 280 + i * 125
        L.texto(330, y, s, 40, mezcla(FONDO, BLANCO, clamp(p * 3)), "extrabold", "rm")
        L.caja(360 + 600, y, 1200, 50, relleno=PANEL, radio=25)
        largo = 1200 * (math.log10(v) - lo) / (hi - lo) * p
        if largo > 30:
            L.caja(360 + largo / 2, y, largo, 50, relleno=c, radio=25)
            L.texto(380 + largo, y, et, 36, c, "black", "lm")
    L.texto(960, 900 - 30, "(cada paso de la escala es 10 veces más)", 32, mezcla(FONDO, GRIS, a), "semibold")


def electroimanes(L, t, dur, ctx):
    """20-22: todos son electroimanes: necesitan corriente; 31 megavatios."""
    r21, r22 = ctx.rel(21), ctx.rel(22)
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 130, "Todos son electroimanes", 70, mezcla(FONDO, AMARILLO, a), "black")
    bobina(L, 640, 560, ctx.T, 1.0, 520)
    if t > r21:  # cable y corriente que circula
        p = sale(prog(t, r21, 0.4))
        for k in range(14):
            q = (ctx.T * 0.8 + k / 14) % 1
            L.circulo(640 - 300 + 600 * q, 880, 10, relleno=mezcla(FONDO, AMARILLO, p))
        L.linea(340, 880, 940, 880, mezcla(FONDO, GRIS, p), 6)
        L.texto(1420, 380, "corriente constante", 50, mezcla(FONDO, BLANCO, p), "black")
    if t > r22:
        q = sale(prog(t, r22, 1.2))
        L.texto(1420, 560, f"{int(round(31 * q))} MW", 150, ROJO, "black")
        L.texto(1420, 680, "una pequeña central eléctrica", 40, mezcla(FONDO, GRIS, sale(prog(t, r22, 0.4))),
                "extrabold")


def vuelta(L, t, dur, ctx):
    """23-24: volvamos a los imanes normales: ¿qué puede acabar con ellos?"""
    iman_herradura(L, 960, 430, 1.4, rebote(prog(t, 0.1, 0.4)))
    r24 = ctx.rel(24)
    if t > r24:
        g = rebote(prog(t, r24, 0.35))
        L.texto(960, 820, "¿Qué puede acabar con ellos?", 70 * g, AMARILLO, "black")


ESCENAS = [(1, la_rana, "impacto"), (4, todo_responde, "barrido"), (6, agua_repelida, "barrido"),
           (9, invisible, "barrido"), (11, laboratorio, "silbido"), (15, premios, "barrido"), (18, escala, "barrido"),
           (20, electroimanes, "barrido"), (23, vuelta, "barrido")]

EFECTOS = [(3, 0.0, "toque"), (8, 0.0, "toque2"), (13, 0.3, "silbido"), (16, 0.0, "toque"), (17, 0.0, "impacto"),
           (22, 0.3, "toque2")]

SILENCIOS = [(13, 0.5)]

MOSTRAR = {"gueim": "Geim"}

CLAVES = {"rana": "naranja", "agua": "cian", "diamagnetismo": "cian", "repelida": "cian", "teslas": "amarillo",
          "flota": "naranja", "floto": "naranja", "nobel": "amarillo", "electroimanes": "amarillo",
          "megavatios": "naranja", "corriente": "amarillo", "tierra": "cian"}

# cambios de plano dentro de las escenas largas (línea: zoom, centro x, centro y)
PLANOS = {13: (1.18, 960, 560)}

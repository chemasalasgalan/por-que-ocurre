"""Bloque 4 del vídeo 001: pesas menos, la Tierra achatada y el péndulo de Foucault."""
from __future__ import annotations

import math

from .escenas_001 import PANEL, estelas, globo, visto
from .escenas_001_b1 import persona
from .escenas_001_b2 import ficha
from .escenas_001_b3 import cruz
from .lienzo import (AMARILLO, AZUL_OSCURO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog,
                     rebote, sale, suave)

NIEVE = (235, 240, 248)
ROCA = (92, 100, 120)


def coma(v, d=2):
    return f"{v:.{d}f}".replace(".", ",")


def pendulo(L, x, y, largo, T, amp=0.35, vel=2.4, color=AMARILLO, r=30, grosor=5):
    a = amp * math.sin(T * vel)
    bx, by = x + largo * math.sin(a), y + largo * math.cos(a)
    L.linea(x, y, bx, by, mezcla(FONDO, BLANCO, 0.7), grosor)
    L.circulo(bx, by, r, relleno=color)
    L.circulo(x, y, 8, relleno=BLANCO)
    return bx, by


def bascula(L, x, y, kilos, color=AMARILLO):
    L.caja(x, y, 380, 90, relleno=PANEL, borde=mezcla(FONDO, BLANCO, 0.5), grosor=5, radio=24)
    L.caja(x, y - 120, 300, 110, relleno=FONDO, borde=color, grosor=5, radio=20)
    L.texto(x, y - 120, coma(kilos) + " kg", 64, color, "black")
    persona(L, x, y - 230, 2.0)


def montana(L, x, base, ancho, alto, color=ROCA):
    L.poligono([(x - ancho / 2, base), (x, base - alto), (x + ancho / 2, base)], color)
    k = 0.28
    L.poligono([(x - ancho / 2 * k, base - alto * (1 - k)), (x, base - alto), (x + ancho / 2 * k, base - alto * (1 - k)),
                (x + ancho * 0.05, base - alto * (1 - k) + 22), (x - ancho * 0.06, base - alto * (1 - k) + 10)], NIEVE)


def disco(L, cx, cy, R, giro, color=AZUL_OSCURO):
    """Suelo visto desde arriba, con marcas que permiten ver si gira."""
    L.circulo(cx, cy, R, relleno=color, borde=CIAN, grosor=6)
    for k in range(12):
        a = giro + k * math.tau / 12
        L.linea(cx + (R - 36) * math.sin(a), cy - (R - 36) * math.cos(a), cx + (R - 8) * math.sin(a), cy - (R - 8) * math.cos(a),
                BLANCO if k == 0 else mezcla(color, CIAN, 0.6), 10 if k == 0 else 5)


def traza(L, cx, cy, R, ang, T, color=AMARILLO, grosor=8, bola=True):
    dx, dy = math.sin(ang), -math.cos(ang)
    L.linea(cx - dx * R, cy - dy * R, cx + dx * R, cy + dy * R, color, grosor)
    if bola:
        s = math.sin(T * 3.2) * R * 0.92
        L.circulo(cx + dx * s, cy + dy * s, 24, relleno=BLANCO)


# --- escenas ---------------------------------------------------------------
def pesada(L, t, dur, ctx):
    r2, r3, r4, r5 = (ctx.rel(n) for n in (2, 3, 4, 5))
    cx, cy, R = 520, 460, 270
    globo(L, cx, cy, R, ctx.T * 0.9)
    viaje = suave(prog(t, r2, (r3 - r2) * 0.8))
    a = -math.pi / 2 + viaje * math.pi / 2
    px, py = cx + (R + 34) * math.cos(a), cy + (R + 34) * math.sin(a)
    L.circulo(px, py, 26 + 5 * math.sin(ctx.T * 6), relleno=AMARILLO)
    L.texto(cx, cy - R - 90, "Polo Norte", 40, BLANCO if viaje < 0.5 else GRIS, "black")
    L.texto(cx + R + 60, cy + 70, "ecuador", 40, BLANCO if viaje > 0.5 else GRIS, "black", "lm")
    L.linea(cx - R, cy, cx + R, cy, mezcla(AZUL_OSCURO, AMARILLO, 0.5), 4)
    kilos = 70.0 - 0.37 * suave(prog(t, r2 + (r3 - r2) * 0.5, 1.2))
    bascula(L, 1400, 640, kilos, AMARILLO if kilos > 69.99 else NARANJA)
    L.texto(1400, 130, "en el Polo Norte" if viaje < 0.5 else "en el ecuador", 60, BLANCO, "black")
    if r4 <= t < r5:
        g = rebote(prog(t, r4 + (r5 - r4) * 0.35, 0.35))
        if g > 0:
            L.caja(1740, 400, 280 * g, 120 * g, relleno=NARANJA, radio=34)
            L.texto(1740, 400, "−0,5 %", 70 * g, FONDO, "black")
    elif t >= r5:
        g = rebote(prog(t, r5 + (dur - r5) * 0.55, 0.35))
        L.caja(1740, 400, 280, 120, relleno=PANEL, borde=NARANJA, grosor=5, radio=34)
        L.texto(1740, 400, "−0,5 %", 60, NARANJA, "black")
        if g > 0:
            L.caja(1060, 400, 300 * g, 120 * g, relleno=AMARILLO, radio=34)
            L.texto(1060, 400, "−370 g", 74 * g, FONDO, "black")


def motivos(L, t, dur, ctx):
    estelas(L, ctx.T, 0.3, 18)
    g = rebote(prog(t, 0.05, 0.35))
    L.texto(960, 250, "Dos motivos", 170 * g, AMARILLO, "black")
    for k in range(2):
        p = rebote(prog(t, dur * (0.2 + 0.15 * k), 0.3))
        if p > 0:
            L.caja(780 + k * 360, 520, 300 * p, 200 * p, relleno=PANEL, borde=(CIAN, NARANJA)[k], grosor=6, radio=40)
            L.texto(780 + k * 360, 520, str(k + 1), 130 * p, (CIAN, NARANJA)[k], "black")
    L.texto(960, 730, "y los dos vienen del giro", 56, mezcla(FONDO, BLANCO, sale(prog(t, dur * 0.5, 0.4))), "black")


def motivo1(L, t, dur, ctx):
    r8 = ctx.rel(8)
    L.texto(960, 100, "1. Parte de la gravedad se gasta en la curva", 54, CIAN, "black")
    cx, cy, R = 560, 1150, 620
    globo(L, cx, cy, R, ctx.T * 0.5)
    px, py = cx, cy - R
    persona(L, px, py, 1.6)
    # salir recto frente a seguir la curva
    p0 = sale(prog(t, dur * 0.42, 0.8))
    if p0 > 0:
        for k in range(int(6 * p0)):
            L.linea(px + 60 + k * 70, py - 60, px + 100 + k * 70, py - 60, GRIS, 6)
        L.texto(px + 260, py - 110, "salir recto", 38, mezcla(FONDO, GRIS, p0), "black")
    # reparto de la gravedad
    x0, y0, largo = 1250, 250, 480
    p1 = sale(prog(t, dur * 0.12, 0.6))
    L.texto(x0, y0 - 50, "gravedad", 44, mezcla(FONDO, AMARILLO, p1), "black")
    L.caja(x0, y0 + largo * p1 / 2, 110, max(largo * p1, 4), relleno=AMARILLO, radio=20)
    p2 = sale(prog(t, dur * 0.3, 0.5))
    if p2 > 0:
        trozo = 46
        L.caja(x0, y0 + largo - trozo / 2, 110, trozo, relleno=NARANJA, radio=12)
        L.linea(x0 + 70, y0 + largo - trozo / 2, x0 + 150, y0 + largo - trozo / 2, NARANJA, 5)
        L.texto(x0 + 170, y0 + largo - trozo / 2 - 22, "para hacerte girar", 40, mezcla(FONDO, NARANJA, p2), "black", "lm")
        L.texto(x0 + 170, y0 + largo - trozo / 2 + 24, "con el planeta", 40, mezcla(FONDO, NARANJA, p2), "black", "lm")
    if t >= r8:
        p3 = sale(prog(t, r8, 0.5))
        L.linea(x0 + 70, y0 + 200, x0 + 150, y0 + 200, AMARILLO, 5)
        L.texto(x0 + 170, y0 + 178, "lo que te aprieta", 40, mezcla(FONDO, AMARILLO, p3), "black", "lm")
        L.texto(x0 + 170, y0 + 224, "contra la báscula", 40, mezcla(FONDO, AMARILLO, p3), "black", "lm")
        cruz(L, x0, y0 + largo - 23, 40, rebote(prog(t, r8 + (dur - r8) * 0.5, 0.3)), ROJO, 12)


def motivo2(L, t, dur, ctx):
    r10, r11, r12, r13 = (ctx.rel(n) for n in (10, 11, 12, 13))
    L.texto(960, 100, "2. El giro ha deformado el planeta", 54, NARANJA, "black")
    cx, cy, R = 620, 480, 270
    d = suave(prog(t, r11, (r12 - r11) * 0.7))
    rx, ry = R * (1 + 0.16 * d), R * (1 - 0.12 * d)
    L.elipse(cx, cy, rx + 10, ry + 10, relleno=mezcla(FONDO, CIAN, 0.5))
    L.elipse(cx, cy, rx, ry, relleno=AZUL_OSCURO)
    for k in range(-2, 3):
        L.elipse(cx, cy, rx * abs(math.cos(ctx.T * 0.5 + k * 0.63)), ry, borde=mezcla(AZUL_OSCURO, CIAN, 0.35), grosor=3)
    L.linea(cx - rx, cy, cx + rx, cy, mezcla(AZUL_OSCURO, AMARILLO, 0.6), 4)
    L.linea(cx, cy - ry - 60, cx, cy + ry + 60, mezcla(FONDO, BLANCO, 0.5), 4)
    if t < r10:
        g = rebote(prog(t, 0.1, 0.35))
        L.texto(1400, 420, "Segundo motivo", 80 * g, BLANCO, "black")
        L.texto(1400, 520, "más curioso", 60, mezcla(FONDO, NARANJA, sale(prog(t, r10 * 0.4, 0.4))), "black")
    elif t < r11:
        q = suave(prog(t, r10, (r11 - r10) * 0.5))
        L.texto(1400, 330, f"{int(4500 * q):,}".replace(",", "."), 150, AMARILLO, "black")
        L.texto(1400, 450, "millones de años girando", 50, BLANCO, "black")
        ficha(L, 1400, 620, "la roca cede, muy despacio", sale(prog(t, r10 + (r11 - r10) * 0.55, 0.4)), NARANJA, ancho=760, tam=44)
    elif t < r12:
        if d > 0.1:
            for s in (-1, 1):
                L.flecha(cx + s * (rx - 110), cy - 40, cx + s * (rx + 90), cy - 40, AMARILLO, 10, 30)
                L.flecha(cx - 50, cy + s * (ry + 110), cx - 50, cy + s * (ry - 30), CIAN, 10, 30)
        ficha(L, 1400, 360, "ensanchado por el ecuador", sale(prog(t, r11 + (r12 - r11) * 0.35, 0.4)), AMARILLO, ancho=760, tam=44)
        ficha(L, 1400, 500, "achatado por los polos", sale(prog(t, r11 + (r12 - r11) * 0.65, 0.4)), CIAN, ancho=760, tam=44)
    else:
        p1 = sale(prog(t, r12 + 0.6, 0.6))
        L.linea(cx, cy, cx + rx * p1, cy, AMARILLO, 10)
        L.linea(cx, cy, cx, cy - ry * p1, CIAN, 10)
        L.circulo(cx, cy, 14, relleno=BLANCO)
        if t < r13:
            ficha(L, 1400, 300, "al ecuador: 6.378 km", p1, AMARILLO, ancho=700, tam=46)
            ficha(L, 1400, 430, "a los polos: 6.357 km", sale(prog(t, r12 + (r13 - r12) * 0.55, 0.4)), CIAN, ancho=700, tam=46)
            g = rebote(prog(t, r12 + (r13 - r12) * 0.3, 0.35))
            if g > 0:
                L.caja(1400, 620, 440 * g, 150 * g, relleno=AMARILLO, radio=40)
                L.texto(1400, 620, "+21 km", 100 * g, FONDO, "black")
        else:
            persona(L, cx + rx + 6, cy + 50, 1.1)
            ficha(L, 1400, 330, "en el ecuador: más lejos del centro", sale(prog(t, r13 + 0.3, 0.4)), AMARILLO, ancho=820, tam=42)
            L.flecha(1400, 400, 1400, 470, mezcla(FONDO, BLANCO, 0.6), 8, 26)
            ficha(L, 1400, 540, "gravedad algo más débil", sale(prog(t, r13 + (dur - r13) * 0.5, 0.4)), NARANJA, ancho=820, tam=42)
    L.texto(cx, 800, "(deformación exagerada en el dibujo)", 30, mezcla(FONDO, GRIS, clamp(d * 2)), "extrabold")


def montanas(L, t, dur, ctx):
    r15, r16, r17, r18 = (ctx.rel(n) for n in (15, 16, 17, 18))
    base = 760
    if t < r15:
        estelas(L, ctx.T, 0.3, 18)
        g = rebote(prog(t, 0.1, 0.35))
        L.texto(960, 330, "Una consecuencia", 110 * g, BLANCO, "black")
        L.texto(960, 480, "que sorprende", 110 * g, AMARILLO, "black")
        return
    L.linea(0, base, 1920, base, mezcla(FONDO, CIAN, 0.5), 8)
    montana(L, 560, base, 620, 470)
    L.texto(560, base + 50, "Everest", 50, BLANCO, "black")
    if t < r17:
        L.texto(560, 120, "8.849 m", 80, AMARILLO, "black")
        L.texto(560, 200, "sobre el nivel del mar", 40, BLANCO, "extrabold")
        if t < r16:
            g = rebote(prog(t, r15 + (r16 - r15) * 0.45, 0.35))
            if g > 0:
                L.caja(1380, 420, 620 * g, 150 * g, relleno=AMARILLO, radio=40)
                L.texto(1380, 420, "la más alta", 84 * g, FONDO, "black")
        else:
            L.texto(1380, 330, "¿El punto más alejado", 54, BLANCO, "black")
            L.texto(1380, 400, "del centro de la Tierra?", 54, BLANCO, "black")
            g = rebote(prog(t, r16 + (r17 - r16) * 0.6, 0.35))
            if g > 0:
                L.texto(1380, 560, "No es su cima", 90 * g, ROJO, "black")
    else:
        p = sale(prog(t, r17, 0.5))
        montana(L, 1380, base, 660, 360 * p, (110, 96, 96))
        L.texto(1380, base + 50, "Chimborazo (Ecuador)", 50, mezcla(FONDO, AMARILLO, p), "black")
        q = sale(prog(t, r17 + (r18 - r17) * 0.4, 0.6))
        L.texto(560, 120, "Distancia al centro", 46, mezcla(FONDO, BLANCO, q), "black")
        if q > 0:
            L.texto(560, 220, "6.382,3 km", 70 * q, BLANCO, "black")
            L.texto(1380, 250, "6.384,4 km", 84 * q, AMARILLO, "black")
            g = rebote(prog(t, r17 + (r18 - r17) * 0.7, 0.35))
            if g > 0:
                L.caja(1380, 150, 300 * g, 90 * g, relleno=VERDE, radio=30)
                L.texto(1380, 150, "+2 km", 56 * g, FONDO, "black")
        if t >= r18:  # el Everest, con cara de circunstancias
            L.circulo(520, 520, 9, relleno=FONDO)
            L.circulo(600, 520, 9, relleno=FONDO)
            L.linea(530, 580, 560, 566, FONDO, 7)
            L.linea(560, 566, 590, 580, FONDO, 7)
            g = rebote(prog(t, r18 + 0.2, 0.35))
            L.caja(960, 410, 560 * g, 96 * g, relleno=PANEL, borde=GRIS, grosor=4, radio=30)
            L.texto(960, 410, "Lo sentimos, Everest", 46 * g, BLANCO, "black")


def escrito(L, t, dur, ctx):
    estelas(L, ctx.T, 0.3, 18)
    cx, cy, R = 520, 460, 260
    L.elipse(cx, cy, R * 1.14 + 10, R * 0.9 + 10, relleno=mezcla(FONDO, CIAN, 0.5))
    L.elipse(cx, cy, R * 1.14, R * 0.9, relleno=AZUL_OSCURO)
    for k in range(-2, 3):
        L.elipse(cx, cy, R * 1.14 * abs(math.cos(ctx.T * 0.6 + k * 0.63)), R * 0.9, borde=mezcla(AZUL_OSCURO, CIAN, 0.4), grosor=3)
    g = rebote(prog(t, 0.6, 0.35))
    if g > 0:
        L.texto(1360, 330, "Sí se nota", 130 * g, AMARILLO, "black")
    ficha(L, 1360, 540, "está escrito en la forma del planeta", sale(prog(t, dur * 0.5, 0.4)), BLANCO, ancho=900, tam=44)


def faltaba(L, t, dur, ctx):
    r21, r22 = ctx.rel(21), ctx.rel(22)
    L.texto(960, 110, "Pero faltaba algo", 76 * rebote(prog(t, 0.1, 0.35)), BLANCO, "black")
    if t < r21:
        L.texto(960, 440, "la prueba directa", 90, mezcla(FONDO, AMARILLO, sale(prog(t, r21 * 0.35, 0.4))), "black")
        L.texto(960, 560, "hecha en la Tierra, a la vista de todos", 44, mezcla(FONDO, GRIS, sale(prog(t, r21 * 0.55, 0.4))), "extrabold")
    for k, texto in enumerate(("la forma del planeta", "las diferencias de peso")):
        p = sale(prog(t, r21 + k * (r22 - r21) * 0.35, 0.4))
        ficha(L, 480, 320 + k * 150, texto, p, CIAN, ancho=700, tam=44)
    g = rebote(prog(t, r21 + (r22 - r21) * 0.7, 0.3))
    if g > 0:
        L.texto(480, 640, "indicios", 90 * g, GRIS, "black")
    if t >= r22:
        p = sale(prog(t, r22, 0.5))
        L.caja(1380, 480, 760 * p, 520 * p, relleno=PANEL, borde=AMARILLO, grosor=6, radio=30)
        if p > 0.9:
            L.texto(1380, 290, "un experimento en una sala", 44, AMARILLO, "black")
            q = sale(prog(t, r22 + (dur - r22) * 0.55, 0.4))
            L.texto(1380, 500, "?", 300 - 40 * q + 16 * math.sin(ctx.T * 4), mezcla(PANEL, BLANCO, 0.9), "black")
            L.texto(1380, 690, "que mostrara el giro a simple vista", 36, mezcla(PANEL, BLANCO, q), "extrabold")


def foucault(L, t, dur, ctx):
    estelas(L, ctx.T, 0.3, 18)
    g = rebote(prog(t, 0.3, 0.4))
    if g > 0:
        L.texto(640, 380, "1851", 330 * g, AMARILLO, "black")
    pendulo(L, 1450, 120, 520, ctx.T)
    ficha(L, 640, 640, "Léon Foucault, físico francés", sale(prog(t, dur * 0.5, 0.4)), BLANCO, ancho=900, tam=50)


def plano(L, t, dur, ctx):
    r25, r26 = ctx.rel(25), ctx.rel(26)
    L.texto(960, 100, "La idea: la inercia otra vez", 58, BLANCO, "black")
    pendulo(L, 500, 190, 470, ctx.T, 0.4)
    if t < r26:
        L.texto(500, 780, "de lado", 36, GRIS, "black")
    if t >= r25:
        p = sale(prog(t, r25, 0.5))
        cx, cy, R = 1380, 470, 250 * p
        if p > 0.5:
            disco(L, cx, cy, R, 0)
            traza(L, cx, cy, R * 0.86, 0, ctx.T)
            L.texto(cx, cy - R - 40, "N", 44, BLANCO, "black")
            L.texto(cx, cy + R + 40, "S", 44, BLANCO, "black")
            L.texto(cx + 380, cy - 20, "desde", 36, GRIS, "black")
            L.texto(cx + 380, cy + 24, "arriba", 36, GRIS, "black")
        if t < r26:
            ficha(L, 860, 250, "mismo plano", sale(prog(t, r25 + (r26 - r25) * 0.55, 0.4)), AMARILLO, ancho=380, tam=44)
        else:
            ficha(L, 800, 250, "norte–sur… y sigue norte–sur", 1.0, AMARILLO, ancho=560, tam=34)
            ficha(L, 520, 790, "nada en el cable lo obliga a girar", sale(prog(t, r26 + (dur - r26) * 0.6, 0.4)), BLANCO, ancho=800, tam=40)


def polo(L, t, dur, ctx):
    r28, r29 = ctx.rel(28), ctx.rel(29)
    cx, cy, R = 620, 480, 300
    giro = 0.0 if t < r28 else 0.5 * (t - r28 - (r29 - r28) * 0.45) if t > r28 + (r29 - r28) * 0.45 else 0.0
    desde_suelo = t >= r29 + (dur - r29) * 0.2
    if not desde_suelo:
        disco(L, cx, cy, R, -giro)
        a = -giro + math.pi / 3
        persona(L, cx + (R - 80) * math.sin(a), cy - (R - 80) * math.cos(a) + 40, 0.9)
        traza(L, cx, cy, R * 0.8, 0, ctx.T)
        L.texto(cx, 110, "Sobre el Polo Norte, visto desde fuera", 44, BLANCO, "black")
    else:
        disco(L, cx, cy, R, 0)
        a = math.pi / 3
        persona(L, cx + (R - 80) * math.sin(a), cy - (R - 80) * math.cos(a) + 40, 0.9)
        traza(L, cx, cy, R * 0.8, giro, ctx.T)
        L.texto(cx, 110, "Lo mismo, visto desde el suelo", 44, AMARILLO, "black")
    if t < r28:
        ficha(L, 1400, 400, "un péndulo en el polo", sale(prog(t, 0.4, 0.4)), BLANCO, ancho=720, tam=46)
    elif t < r29:
        ficha(L, 1400, 330, "el péndulo mantiene su plano", sale(prog(t, r28, 0.4)), AMARILLO, ancho=780, tam=44)
        ficha(L, 1400, 480, "el suelo gira debajo", sale(prog(t, r28 + (r29 - r28) * 0.45, 0.4)), CIAN, ancho=780, tam=44)
    else:
        ficha(L, 1400, 330, "parece que gira el péndulo", sale(prog(t, r29 + (dur - r29) * 0.2, 0.4)), AMARILLO, ancho=780, tam=44)
        g = rebote(prog(t, r29 + (dur - r29) * 0.65, 0.35))
        if g > 0:
            L.caja(1400, 540, 720 * g, 150 * g, relleno=AMARILLO, radio=40)
            L.texto(1400, 540, "1 vuelta = 1 día", 76 * g, FONDO, "black")


def historia(L, t, dur, ctx):
    r31, r32 = ctx.rel(31), ctx.rel(32)
    L.texto(520, 110, "Tres intentos, 1851", 58, BLANCO, "black")
    ficha(L, 520, 280, "1. el sótano de su casa: 2 m", sale(prog(t, 0.5, 0.4)), CIAN, ancho=800, tam=42)
    ficha(L, 520, 430, "2. el Observatorio de París", sale(prog(t, r31, 0.4)), NARANJA, ancho=800, tam=42)
    ficha(L, 520, 580, "3. el Panteón de París", sale(prog(t, r32 + (dur - r32) * 0.3, 0.4)), AMARILLO, ancho=800, tam=42)
    x = 1420
    if t < r31:
        L.caja(x, 500, 420, 520, relleno=PANEL, borde=mezcla(FONDO, BLANCO, 0.4), grosor=5, radio=10)
        pendulo(L, x, 250, 300, ctx.T, 0.4, 3.4, CIAN, 24)
    elif t < r32 + (dur - r32) * 0.3:
        L.caja(x, 520, 420, 480, relleno=PANEL, borde=mezcla(FONDO, BLANCO, 0.4), grosor=5, radio=10)
        L.elipse(x, 280, 210, 150, relleno=PANEL, borde=mezcla(FONDO, BLANCO, 0.4), grosor=5)
        L.caja(x, 520, 410, 470, relleno=PANEL, radio=10)
        pendulo(L, x, 160, 500, ctx.T, 0.3, 2.4, NARANJA, 28)
        L.texto(x, 800, "«vengan a ver girar la Tierra»", 36, mezcla(FONDO, BLANCO, sale(prog(t, r31 + (r32 - r31) * 0.45, 0.4))), "extrabold")
    else:
        p = sale(prog(t, r32 + (dur - r32) * 0.3, 0.5))
        L.elipse(x, 330, 330 * p, 250 * p, relleno=PANEL, borde=AMARILLO, grosor=6)
        L.caja(x, 560, 660 * p, 460, relleno=FONDO)
        for k in range(6):
            L.caja(x - 300 + k * 120, 560, 40, 440 * p, relleno=PANEL, borde=mezcla(FONDO, AMARILLO, 0.5), grosor=3, radio=6)
        L.linea(x - 340, 786, x + 340, 786, AMARILLO, 8)
        pendulo(L, x, 110, 610, ctx.T, 0.2, 1.5, AMARILLO, 34)
        ficha(L, 380, 720, "28 kg", sale(prog(t, r32 + (dur - r32) * 0.5, 0.35)), BLANCO, ancho=300, tam=50)
        ficha(L, 720, 720, "67 m de cable", sale(prog(t, r32 + (dur - r32) * 0.65, 0.35)), BLANCO, ancho=340, tam=44)


def rota(L, t, dur, ctx):
    r34 = ctx.rel(34)
    cx, cy, R = 640, 470, 320
    disco(L, cx, cy, R, 0)
    horas = t * 0.9
    paso = math.radians(11.3)
    for k in range(int(horas) + 1):
        if k < horas - 0.0:
            traza(L, cx, cy, R * 0.82, k * paso, ctx.T, mezcla(AZUL_OSCURO, AMARILLO, 0.35), 5, bola=False)
    traza(L, cx, cy, R * 0.82, horas * paso, ctx.T)
    L.texto(cx, 100, "El suelo del Panteón, desde arriba", 44, BLANCO, "black")
    L.texto(1400, 300, f"hora {int(horas) + 1}", 110, BLANCO, "black")
    L.texto(1400, 420, coma(horas * 11.3, 0) + "° girados", 60, CIAN, "black")
    if t >= r34:
        g = rebote(prog(t, r34 + 0.2, 0.35))
        L.caja(1400, 620, 700 * g, 160 * g, relleno=AMARILLO, radio=40)
        L.texto(1400, 620, "11° cada hora", 84 * g, FONDO, "black")


def latitud(L, t, dur, ctx):
    r36, r37 = ctx.rel(36), ctx.rel(37)
    L.texto(960, 100, "Depende de dónde estés", 60, BLANCO, "black")
    datos = [("Polo", "24 h", 1.0, CIAN, 0.3), ("París", "32 h", 0.753, AMARILLO, dur * 0.12), ("Ecuador", "no gira", 0.0, NARANJA, r37)]
    for k, (lugar, tiempo, factor, color, ini) in enumerate(datos):
        p = sale(prog(t, ini, 0.5))
        if p <= 0:
            continue
        cx, cy, R = 380 + k * 580, 450, 190 * p
        disco(L, cx, cy, R, 0)
        traza(L, cx, cy, R * 0.82, t * 0.7 * factor, ctx.T + k, color)
        L.texto(cx, 700, lugar, 54, mezcla(FONDO, BLANCO, p), "black")
        L.texto(cx, 780, tiempo, 60, mezcla(FONDO, color, p), "black")
    if r36 <= t < r37:
        L.flecha(520, 230, 1400, 230, mezcla(FONDO, BLANCO, 0.6 * sale(prog(t, r36, 0.5))), 8, 28)
        L.texto(960, 190, "más lejos del polo, más lento", 40, mezcla(FONDO, BLANCO, sale(prog(t, r36 + 0.5, 0.4))), "black")


def regla(L, t, dur, ctx):
    r39 = ctx.rel(39)
    L.texto(960, 110, "La regla de Foucault", 66, BLANCO, "black")
    p = sale(prog(t, dur * 0.06, 0.5))
    L.caja(960, 310, 1300 * p, 190, relleno=PANEL, borde=AMARILLO, grosor=6, radio=44)
    if p > 0.9:
        L.texto(960, 310, "tiempo de giro = 24 h ÷ sen(latitud)", 62, AMARILLO, "black")
    if t >= r39:
        pasos = [("tu péndulo tarda 32 h", BLANCO), ("latitud: 49°", CIAN), ("estás en París", AMARILLO)]
        for k, (texto, color) in enumerate(pasos):
            q = sale(prog(t, r39 + (dur - r39) * (0.15 + 0.27 * k), 0.4))
            ficha(L, 420 + k * 540, 600, texto, q, color, ancho=480, tam=40)
            if k < 2 and q > 0.9:
                L.flecha(420 + k * 540 + 250, 600, 420 + k * 540 + 290, 600, mezcla(FONDO, BLANCO, 0.6), 8, 22)
        L.texto(960, 760, "sin mirar el cielo", 46, mezcla(FONDO, GRIS, sale(prog(t, r39 + (dur - r39) * 0.8, 0.4))), "black")


def cierre(L, t, dur, ctx):
    estelas(L, ctx.T, 0.3, 18)
    pendulo(L, 500, 110, 560, ctx.T, 0.3, 2.0)
    L.texto(1340, 130, "Por primera vez", 80 * rebote(prog(t, 0.1, 0.35)), AMARILLO, "black")
    for k, texto in enumerate(("sin telescopio", "sin estrellas", "sin salir de una sala")):
        p = sale(prog(t, dur * (0.38 + 0.17 * k), 0.4))
        ficha(L, 1340, 320 + k * 150, texto, p, BLANCO, ancho=760, tam=50)
        if p > 0.9:
            visto(L, 1780, 320 + k * 150, 70, prog(t, dur * (0.38 + 0.17 * k) + 0.3, 0.3))


ESCENAS = [(1, pesada, "barrido"), (6, motivos, "impacto"), (7, motivo1, "barrido"), (9, motivo2, "barrido"),
           (14, montanas, "barrido"), (19, escrito, "impacto"), (20, faltaba, "barrido"), (23, foucault, "impacto"),
           (24, plano, "barrido"), (27, polo, "barrido"), (30, historia, "barrido"), (33, rota, "barrido"),
           (35, latitud, "barrido"), (38, regla, "barrido"), (40, cierre, "impacto")]

EFECTOS = [(2, 0.0, "silbido"), (3, 0.0, "toque"), (4, 0.0, "toque2"), (5, 0.0, "toque"), (8, 0.0, "toque"),
           (10, 0.0, "toque"), (11, 0.0, "barrido"), (12, 0.0, "toque2"), (13, 0.0, "toque"), (15, 0.0, "barrido"),
           (16, 0.0, "toque"), (17, 0.0, "impacto"), (18, 0.0, "silbido"), (21, 0.0, "toque"), (22, 0.0, "toque2"),
           (25, 0.0, "toque"), (26, 0.0, "toque2"), (28, 0.0, "toque"), (29, 0.0, "impacto"), (31, 0.0, "toque"),
           (32, 0.0, "barrido"), (34, 0.0, "impacto"), (36, 0.0, "toque"), (37, 0.0, "toque2"), (39, 0.0, "toque")]

SILENCIOS = [(18, 0.5), (23, 0.5)]
GOLPE_INICIAL = 0.1

# Cambios de plano dentro de las escenas largas: línea -> (zoom, centro x, centro y)
PLANOS = {10: (1.12, 1060, 490), 11: (1.0, 960, 540), 12: (1.12, 1060, 490), 13: (1.0, 960, 540)}

MOSTRAR = {"fuco": "Foucault", "leon": "Léon"}

CLAVES = {"bascula": "cian", "polo": "cian", "ecuador": "amarillo", "menos": "naranja", "gramos": "amarillo",
          "motivos": "amarillo", "giro": "cian", "gravedad": "cian", "curva": "cian", "deformado": "naranja",
          "ensanchado": "amarillo", "achatado": "cian", "kilometros": "amarillo", "everest": "cian",
          "chimborazo": "amarillo", "nota": "amarillo", "forma": "naranja", "indicios": "naranja",
          "experimento": "amarillo", "foucault": "amarillo", "inercia": "amarillo", "pendulo": "cian",
          "plano": "naranja", "suelo": "naranja", "dia": "amarillo", "panteon": "amarillo", "paris": "cian",
          "once": "amarillo", "grados": "amarillo", "latitud": "amarillo", "regla": "naranja", "tierra": "cian",
          "telescopio": "naranja", "estrellas": "naranja", "sala": "amarillo"}

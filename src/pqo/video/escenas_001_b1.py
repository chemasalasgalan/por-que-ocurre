"""Bloque 1 del vídeo 001: el argumento de la torre y el barco de Galileo."""
from __future__ import annotations

import math

from .escenas_001 import MARRON, PANEL, estelas, visto
from .lienzo import (AMARILLO, AZUL_OSCURO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog,
                     rebote, sale, suave)

SUELO = 760
PIEDRA = (214, 220, 230)


# --- piezas ------------------------------------------------------------------
def torre(L, x, alto=470, ancho=96, color=GRIS):
    L.caja(x, SUELO - alto / 2, ancho, alto, relleno=color, radio=8)
    for k in (-1, 0, 1):  # almenas
        L.caja(x + k * 36, SUELO - alto - 14, 24, 30, relleno=color, radio=4)
    for k in range(4):   # ventanas
        L.caja(x, SUELO - 90 - k * 100, 22, 40, relleno=mezcla(color, FONDO, 0.6), radio=10)


def persona(L, x, y, e=1.0, color=BLANCO):
    """Figura de pie; (x, y) son los pies."""
    L.linea(x, y - 8 * e, x, y - 62 * e, color, 12 * e)
    L.circulo(x, y - 84 * e, 22 * e, relleno=color)


def suelo(L, color=VERDE):
    L.linea(-200, SUELO, 2200, SUELO, mezcla(FONDO, color, 0.6), 10)


def caida(p):
    """Altura recorrida (0-1) en una caída con aceleración."""
    return clamp(p) ** 2


def cabina(L, cx, cy, w, h, T, deriva=0.0, salto=None, objetos=(1, 1, 1)):
    """Cabina sin ventanas con mariposas, pecera y botella que gotea.

    `deriva` desplaza lo que hay dentro hacia atrás: sirve para dibujar lo que
    la intuición espera (y no ocurre). `objetos` permite que aparezcan de uno en uno.
    """
    L.caja(cx, cy, w, h, relleno=PANEL, borde=mezcla(FONDO, BLANCO, 0.55), grosor=6, radio=26)
    piso = cy + h / 2 - 26
    L.linea(cx - w / 2 + 20, piso, cx + w / 2 - 20, piso, mezcla(PANEL, MARRON, 0.9), 10)
    e = h / 420
    if objetos[0]:  # mariposas
        a = objetos[0]
        for k in range(3):
            mx = cx - w * 0.30 + 60 * e * math.sin(T * 1.3 + k * 2.1) + 40 * e * math.sin(T * 2.9 + k) - deriva * (k + 1) * 0.5
            my = cy - h * 0.18 + 46 * e * math.sin(T * 1.9 + k * 1.3)
            ala = abs(math.sin(T * 14 + k)) * 18 * e * a
            col = (AMARILLO, NARANJA, CIAN)[k]
            L.elipse(mx - ala * 0.6, my, ala, 14 * e * a, relleno=col)
            L.elipse(mx + ala * 0.6, my, ala, 14 * e * a, relleno=col)
            L.linea(mx, my - 10 * e * a, mx, my + 10 * e * a, BLANCO, 3)
    if objetos[1]:  # pecera
        a = objetos[1]
        px, py, r = cx + w * 0.02, piso - 70 * e, 62 * e * a
        L.circulo(px, py, r, relleno=mezcla(PANEL, CIAN, 0.22), borde=CIAN, grosor=4)
        for k in range(2):
            fx = px + (r * 0.5) * math.sin(T * (1.1 + k * 0.5) + k * 2) - deriva * 0.25
            fy = py + (r * 0.3) * math.sin(T * 1.7 + k)
            sentido = 1 if math.cos(T * (1.1 + k * 0.5) + k * 2) > 0 else -1
            L.elipse(fx, fy, 16 * e * a, 9 * e * a, relleno=NARANJA)
            L.poligono([(fx - sentido * 14 * e, fy), (fx - sentido * 28 * e, fy - 9 * e), (fx - sentido * 28 * e, fy + 9 * e)], NARANJA)
        L.caja(px, piso - 6 * e, 90 * e * a, 12 * e, relleno=mezcla(PANEL, BLANCO, 0.5), radio=4)
    if objetos[2]:  # botella que gotea y recipiente
        a = objetos[2]
        bx, techo = cx + w * 0.30, cy - h / 2 + 20
        L.caja(bx, techo + 40 * e, 34 * e * a, 70 * e * a, relleno=mezcla(PANEL, VERDE, 0.7), radio=10)
        L.caja(bx, techo + 84 * e, 12 * e * a, 20 * e * a, relleno=mezcla(PANEL, VERDE, 0.7), radio=4)
        for k in range(3):
            q = (T * 0.7 + k / 3) % 1
            gy = techo + 100 * e + (piso - 40 * e - techo - 100 * e) * caida(q)
            L.circulo(bx - deriva * caida(q), gy, 7 * e * a, relleno=CIAN)
        L.caja(bx, piso - 20 * e, 70 * e * a, 36 * e * a, relleno=mezcla(PANEL, BLANCO, 0.45), radio=8)
    if salto is not None:  # persona que salta a un lado y a otro
        fase = salto % 2
        sentido = 1 if fase < 1 else -1
        q = fase % 1
        sx = cx - w * 0.22 + sentido * 70 * e * suave(q) - (0 if sentido > 0 else -70 * e) - 35 * e
        sy = piso - 4 - 70 * e * math.sin(math.pi * q)
        persona(L, sx, sy, e * 0.9)


def barco(L, x, y, e=1.0):
    """Barco de vela visto de lado; (x, y) es el centro de la línea de flotación."""
    L.poligono([(x - 190 * e, y - 50 * e), (x + 210 * e, y - 50 * e), (x + 150 * e, y + 30 * e), (x - 150 * e, y + 30 * e)], MARRON)
    L.linea(x, y - 50 * e, x, y - 300 * e, BLANCO, 8 * e)
    L.poligono([(x + 10 * e, y - 290 * e), (x + 10 * e, y - 80 * e), (x + 170 * e, y - 80 * e)], BLANCO)
    L.poligono([(x - 10 * e, y - 260 * e), (x - 10 * e, y - 80 * e), (x - 130 * e, y - 80 * e)], mezcla(BLANCO, FONDO, 0.2))


def mar(L, y, T, vel=0.0):
    for k in range(26):
        x = (k * 90 - T * vel) % 2340 - 200
        L.elipse(x, y + 10 * math.sin(T * 2 + k), 52, 12, relleno=mezcla(FONDO, CIAN, 0.5))
    L.caja(960, y + 120, 2400, 220, relleno=mezcla(FONDO, AZUL_OSCURO, 0.9), radio=0)


# --- escenas ---------------------------------------------------------------
def objecion(L, t, dur, ctx):
    a = rebote(prog(t, 0, 0.4))
    L.texto(960, 260, "La objeción", 170 * a, AMARILLO, "black")
    b = sale(prog(t, dur * 0.45, 0.4))
    L.caja(960, 520, 900 * b, 150, relleno=PANEL, borde=VERDE, grosor=5, radio=36)
    L.texto(1000, 520, "Merece respeto", 76 * b, BLANCO, "black")
    visto(L, 640, 520, 70, prog(t, dur * 0.45 + 0.2, 0.3))
    for k in range(5):
        x = 420 + k * 270
        L.circulo(x, 720, 10 + 6 * math.sin(ctx.T * 3 + k), relleno=mezcla(FONDO, CIAN, 0.5))


def torre_suelta(L, t, dur, ctx):
    suelo(L)
    x = 760
    torre(L, x)
    persona(L, x - 14, SUELO - 484)
    cae = ctx.rel(3)
    if t < cae - 0.1:  # la piedra en la mano
        L.circulo(x + 70, SUELO - 520, 20, relleno=PIEDRA)
        L.linea(x - 8, SUELO - 540, x + 56, SUELO - 524, BLANCO, 8)
    else:
        q = ((t - cae + 0.1) % 2.0) / 1.4
        L.circulo(x + 70, SUELO - 520 + 500 * caida(q), 20, relleno=PIEDRA)
        seg = clamp(q) * 3
        L.caja(1380, 330, 420, 170, relleno=PANEL, borde=CIAN, grosor=4, radio=30)
        L.texto(1380, 300, f"{seg:.1f} s".replace(".", ","), 84, CIAN, "black")
        L.texto(1380, 375, "de caída", 36, GRIS, "extrabold")
    a = sale(prog(t, 0.1, 0.4))
    L.texto(1380, 150, "Una torre alta", 80, mezcla(FONDO, BLANCO, a), "black")
    L.texto(1380, 560, "y una piedra", 52, mezcla(FONDO, GRIS, sale(prog(t, dur * 0.3, 0.4))), "extrabold")


def torre_mueve(L, t, dur, ctx):
    """Lo que predecía la objeción: la torre avanza y la piedra se queda atrás."""
    suelo(L)
    r5 = ctx.rel(5)
    avance = 760 * suave(prog(t, 0.6, max(1.5, r5 - 1.0)))
    x0 = 430
    x = x0 + avance
    torre(L, x0, color=mezcla(FONDO, GRIS, 0.28))        # dónde estaba
    torre(L, x)
    persona(L, x - 14, SUELO - 484)
    for k in range(8):                                    # estela de la torre
        yy = SUELO - 420 + k * 52
        L.linea(x - 70, yy, x - 70 - 150 * clamp(avance / 400), yy, mezcla(FONDO, CIAN, 0.55), 5)
    L.flecha(x0 + 70, 180, x0 + 70 + max(60, avance - 90), 180, AMARILLO, 10, 34)
    L.texto(x0 + 70 + avance / 2, 120, "la torre avanza hacia el este", 44, AMARILLO, "extrabold")
    q = clamp((t - 0.6) / max(1.5, r5 - 1.0))
    L.circulo(x0 + 70, SUELO - 520 + 500 * caida(q), 20, relleno=PIEDRA)   # la piedra «se queda»
    if t > r5:
        g = rebote(prog(t, r5, 0.35))
        L.linea(x0 + 70 - 42 * g, SUELO - 62, x0 + 70 + 42 * g, SUELO + 22, ROJO, 14)
        L.linea(x0 + 70 + 42 * g, SUELO - 62, x0 + 70 - 42 * g, SUELO + 22, ROJO, 14)
        L.caja(x0 + 260, SUELO - 250, 540 * g, 130 * g, relleno=ROJO, radio=28)
        L.texto(x0 + 260, SUELO - 250, "debería caer aquí", 56 * g, BLANCO, "black")
        L.flecha(x - 60, SUELO + 50, x0 + 130, SUELO + 50, mezcla(FONDO, BLANCO, 0.8), 6, 24)
        L.texto((x + x0) / 2 + 40, SUELO + 50 - 34, "cientos de metros", 36, BLANCO, "extrabold")


def torre_real(L, t, dur, ctx):
    suelo(L)
    x = 700
    torre(L, x)
    persona(L, x - 14, SUELO - 484)
    ciclo = 1.25
    n = int(t / ciclo)
    q = (t % ciclo) / 0.95
    L.circulo(x + 70, SUELO - 520 + 500 * caida(q), 20, relleno=PIEDRA)
    for k in range(min(n, 4)):  # piedras ya caídas, todas al pie
        L.circulo(x + 70 + (k - 1.5) * 26, SUELO - 20, 18, relleno=mezcla(PIEDRA, FONDO, 0.25))
    L.texto(1330, 170, "Nadie ha visto eso", 84, BLANCO, "black")
    for k in range(min(n, 4)):
        visto(L, 1130 + k * 130, 330, 80, 1.0)
    if n < 4:
        visto(L, 1130 + n * 130, 330, 80, clamp(q - 0.9) * 8)
    r = dur - 1.2
    if t > r:
        g = rebote(prog(t, r, 0.3))
        L.caja(1330, 540, 620 * g, 190 * g, relleno=VERDE, radio=36)
        L.texto(1330, 540, "Siempre", 130 * g, FONDO, "black")


def aristoteles(L, t, dur, ctx):
    for k in range(5):  # columnas de un templo
        x = 300 + k * 110
        L.caja(x, 520, 54, 330, relleno=mezcla(FONDO, BLANCO, 0.75), radio=8)
    L.poligono([(220, 340), (520, 190), (820, 340)], mezcla(FONDO, BLANCO, 0.85))
    L.caja(520, 705, 640, 40, relleno=mezcla(FONDO, BLANCO, 0.75), radio=6)
    a = sale(prog(t, 0.1, 0.4))
    L.texto(1370, 190, "Los seguidores", 70, mezcla(FONDO, BLANCO, a), "black")
    L.texto(1370, 275, "de Aristóteles", 70, mezcla(FONDO, AMARILLO, a), "black")
    r = ctx.rel(8)
    p1 = sale(prog(t, r, 0.35))
    if p1 > 0:
        L.caja(1370 + 60 * (1 - p1), 440, 760, 110, relleno=PANEL, radio=26)
        L.texto(1370 + 60 * (1 - p1), 440, "La piedra cae recta", 52, BLANCO, "extrabold")
    p2 = sale(prog(t, r + (dur - r) * 0.45, 0.35))
    if p2 > 0:
        L.flecha(1370, 505, 1370, 505 + 60 * p2, CIAN, 10, 30)
        L.caja(1370, 640, 760 * p2, 110, relleno=PANEL, borde=CIAN, grosor=5, radio=26)
        L.texto(1370, 640, "la Tierra está quieta", 52 * p2, CIAN, "black")


def cielo_no(L, t, dur, ctx):
    r = dur * 0.5
    apag = suave(prog(t, r - 0.3, 0.4))
    # telescopio y estrellas
    for k in range(9):
        L.circulo(260 + k * 73 % 560, 170 + (k * 137) % 300, 8 + 5 * math.sin(ctx.T * 4 + k), relleno=mezcla(mezcla(FONDO, BLANCO, 0.9), FONDO, apag * 0.7))
    L.linea(330, 690, 600, 430, mezcla(mezcla(FONDO, BLANCO, 0.85), FONDO, apag * 0.7), 44)
    L.linea(430, 760, 470, 590, mezcla(GRIS, FONDO, apag * 0.7), 14)
    L.linea(540, 760, 470, 590, mezcla(GRIS, FONDO, apag * 0.7), 14)
    L.texto(500, 110, "Mirar al cielo", 60, mezcla(BLANCO, FONDO, apag * 0.6), "black")
    if t > r - 0.3:
        g = rebote(prog(t, r - 0.3, 0.3))
        L.linea(240, 240, 240 + 520 * g, 240 + 520 * g, ROJO, 18)
        L.texto(500, 820, "no bastaba", 54 * g, ROJO, "black")
    # la idea nueva: el movimiento
    p = sale(prog(t, r, 0.4))
    if p > 0:
        L.texto(1380, 200, "Había que entender", 62, mezcla(FONDO, BLANCO, p), "black")
        L.texto(1380, 290, "el movimiento", 96, mezcla(FONDO, AMARILLO, p), "black")
        x = 1020 + ((t - r) * 320) % 720
        for k in range(6):
            L.circulo(x - k * 46, 520, 34 - k * 4, relleno=mezcla(FONDO, CIAN, 0.9 - k * 0.14))
        L.flecha(1020, 640, 1740, 640, mezcla(FONDO, BLANCO, 0.7), 8, 30)


def galileo(L, t, dur, ctx):
    a = rebote(prog(t, 0, 0.4))
    L.texto(960, 170, "Galileo Galilei", 150 * a, BLANCO, "black")
    r = ctx.rel(11)
    if t >= r:
        p = sale(prog(t, r, 1.0))
        L.texto(480, 470, str(int(1500 + 132 * p)), 230, AMARILLO, "black")
        # el libro
        g = sale(prog(t, r + 0.6, 0.4))
        L.caja(1290, 500, 300 * g, 380 * g, relleno=mezcla(FONDO, NARANJA, 0.9), radio=14)
        L.caja(1170, 500, 26 * g, 380 * g, relleno=mezcla(FONDO, NARANJA, 0.6), radio=8)
        L.texto(1300, 440, "DIÁLOGO", 46 * g, FONDO, "black")
        for k in range(3):  # tres personajes que conversan
            b = rebote(prog(t, r + (dur - r) * (0.35 + 0.14 * k), 0.3))
            if b > 0:
                x = 1560 + k * 80
                L.circulo(x, 360 + k * 120, 44 * b, relleno=(CIAN, VERDE, BLANCO)[k])
                L.texto(x, 360 + k * 120, "…", 50 * b, FONDO, "black")
        f = sale(prog(t, r + (dur - r) * 0.72, 0.4))
        L.texto(960, 800, "un experimento que cualquiera puede imaginar", 46, mezcla(FONDO, BLANCO, f), "extrabold")


def entra_cabina(L, t, dur, ctx):
    mar(L, 700, ctx.T)
    barco(L, 520, 700, 1.25)
    L.caja(520, 668, 250, 60, relleno=mezcla(MARRON, FONDO, 0.55), borde=AMARILLO, grosor=4, radio=10)   # la cabina, bajo cubierta
    L.linea(650, 640, 980, 470, AMARILLO, 5)
    r = ctx.rel(13)
    paso = (dur - r) / 3.6
    obj = tuple(rebote(prog(t, r + k * paso, 0.35)) for k in range(3))
    cabina(L, 1350, 440, 760, 520, ctx.T, objetos=obj)
    L.texto(1350, 130, "Una cabina sin ventanas", 56, BLANCO, "black")
    nombres = ["mariposas", "pecera", "botella que gotea"]
    for k in range(3):
        if obj[k] > 0.5:
            L.texto(1350 + (-280, -20, 240)[k], 745, nombres[k], 30, (AMARILLO, CIAN, VERDE)[k], "extrabold")


def parado(L, t, dur, ctx):
    L.caja(960, 110, 700, 100, relleno=PANEL, borde=CIAN, grosor=5, radio=30)
    L.texto(960, 110, "BARCO PARADO", 62, CIAN, "black")
    r = ctx.rel(16)
    cabina(L, 760, 480, 980, 560, ctx.T, salto=(t - r) * 0.9 if t >= r else None)
    filas = ["Mariposas: a todos lados", "Peces: sin esfuerzo", "Gotas: dentro"]
    r15 = ctx.rel(15)
    for k, texto in enumerate(filas):
        p = sale(prog(t, r15 + k * (r - r15) / 3, 0.3))
        if p > 0:
            L.caja(1560 + 40 * (1 - p), 340 + k * 120, 560, 92, relleno=PANEL, radio=22)
            L.texto(1560 + 40 * (1 - p), 340 + k * 120, texto, 38, mezcla(PANEL, BLANCO, p), "extrabold")
    if t >= r:
        p = sale(prog(t, r, 0.3))
        L.flecha(700, 800, 700 - 150 * p, 800, AMARILLO, 8, 26)
        L.flecha(820, 800, 820 + 150 * p, 800, AMARILLO, 8, 26)
        L.texto(760, 800, "=", 60, AMARILLO, "black")


def navega(L, t, dur, ctx):
    estelas(L, ctx.T, 0.5, 30)
    L.caja(960, 110, 1040, 100, relleno=PANEL, borde=AMARILLO, grosor=5, radio=30)
    L.texto(960, 110, "NAVEGANDO · velocidad constante", 54, AMARILLO, "black")
    r20 = ctx.rel(20)
    cabina(L, 760, 480, 980, 560, ctx.T, salto=(t - r20) * 0.9 if t >= r20 else None)
    filas = [(18, "Mariposas: igual"), (18.5, "Peces: igual"), (19, "Gotas: dentro"), (20, "El salto: igual")]
    for k, (linea, texto) in enumerate(filas):
        ini = ctx.rel(int(linea)) + (0.5 * (ctx.rel(19) - ctx.rel(18)) if linea != int(linea) else 0)
        p = sale(prog(t, ini, 0.3))
        if p > 0:
            y = 300 + k * 112
            L.caja(1560 + 40 * (1 - p), y, 560, 90, relleno=PANEL, radio=22)
            visto(L, 1330 + 40 * (1 - p), y, 46, prog(t, ini + 0.1, 0.3))
            L.texto(1380 + 40 * (1 - p), y, texto, 38, mezcla(PANEL, BLANCO, p), "extrabold", "lm")


def conclusion(L, t, dur, ctx):
    r = ctx.rel(22)
    cabina(L, 470, 380, 700, 420, ctx.T)
    cabina(L, 1450, 380, 700, 420, ctx.T + 3.3)
    L.texto(470, 120, "¿Parado?", 62, CIAN, "black")
    L.texto(1450, 120, "¿Navegando?", 62, AMARILLO, "black")
    rn = dur - 1.5
    if t < rn:
        L.texto(960, 380, "=", 190 * rebote(prog(t, 0.4, 0.4)), BLANCO, "black")
    if t >= r:
        p = sale(prog(t, r, 0.4))
        L.caja(960, 700, 1500 * p, 130, relleno=PANEL, borde=AMARILLO, grosor=5, radio=34)
        L.texto(960, 700, "Ningún experimento los distingue", 64 * p, BLANCO, "black")
    if t >= rn:
        g = rebote(prog(t, rn, 0.3))
        L.caja(960, 380, 620 * g, 200 * g, relleno=ROJO, radio=36)
        L.texto(960, 380, "Ninguno", 140 * g, BLANCO, "black")


def vuelta_torre(L, t, dur, ctx):
    """La respuesta: torre, persona y piedra comparten el movimiento."""
    suelo(L)
    r24, r26 = ctx.rel(24), ctx.rel(26)
    if t < r26:
        x = 260 + 1100 * ((t * 0.16) % 1)
        for k in range(1, 5):
            torre(L, x - k * 90, color=mezcla(FONDO, GRIS, 0.30 - k * 0.05))
        torre(L, x)
        persona(L, x - 14, SUELO - 484)
        q = ((t % 2.2) / 1.5)
        L.circulo(x + 70, SUELO - 520 + 500 * caida(q), 20, relleno=PIEDRA)
        L.flecha(x - 60, 150, x + 200, 150, AMARILLO, 10, 34)
        L.texto(960, 90, "Todo se mueve junto", 70, mezcla(FONDO, BLANCO, sale(prog(t, 0.2, 0.4))), "black")
        if t >= r24:
            p = sale(prog(t, r24, 0.4))
            L.caja(960, 850 - 60, 1100 * p, 100, relleno=PANEL, borde=CIAN, grosor=4, radio=28)
            L.texto(960, 850 - 60, "la piedra ya llevaba esa velocidad", 48 * p, CIAN, "black")
    else:  # la gota y la piedra, la misma razón
        p = sale(prog(t, r26, 0.4))
        cabina(L, 520, 440, 760, 520, ctx.T, objetos=(0, 0, 1))
        torre(L, 1380)
        persona(L, 1366, SUELO - 484)
        q = (((t - r26) % 2.0) / 1.4)
        L.circulo(1450, SUELO - 520 + 500 * caida(q), 20, relleno=PIEDRA)
        L.texto(960, 110, "La misma razón", 90 * (0.9 + 0.1 * p), AMARILLO, "black")
        L.texto(960, 440, "=", 150, BLANCO, "black")


ESCENAS = [(1, objecion, "impacto"), (2, torre_suelta, "barrido"), (4, torre_mueve, "barrido"),
           (6, torre_real, "barrido"), (7, aristoteles, "barrido"), (9, cielo_no, "barrido"),
           (10, galileo, "impacto"), (12, entra_cabina, "barrido"), (14, parado, "barrido"),
           (17, navega, "barrido"), (21, conclusion, "barrido"), (23, vuelta_torre, "barrido")]

EFECTOS = [(5, 0.0, "impacto"), (8, 0.0, "toque"), (13, 0.0, "toque"), (15, 0.0, "toque2"), (16, 0.0, "toque"),
           (18, 0.0, "toque"), (19, 0.0, "toque2"), (20, 0.0, "toque"), (22, 0.0, "impacto"), (26, 0.0, "toque2")]

SILENCIOS = [(22, 0.6)]
GOLPE_INICIAL = 0.1

CLAVES = {"torre": "cian", "piedra": "cian", "tierra": "cian", "barco": "cian", "cabina": "cian",
          "gira": "cian", "movimiento": "amarillo", "este": "amarillo", "metros": "amarillo",
          "siempre": "naranja", "nunca": "naranja", "ninguno": "naranja", "ningun": "naranja",
          "galileo": "amarillo", "aristoteles": "amarillo", "recta": "naranja", "quieta": "naranja",
          "mariposas": "amarillo", "peces": "amarillo", "gotas": "amarillo", "gota": "amarillo",
          "parado": "cian", "navegando": "amarillo", "experimento": "naranja"}

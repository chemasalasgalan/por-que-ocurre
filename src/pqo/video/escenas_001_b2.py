"""Bloque 2 del vídeo 001: la inercia (avión, tren, salto y helicóptero)."""
from __future__ import annotations

import math

from .escenas_001 import PANEL, estelas, globo, visto
from .escenas_001_b1 import SUELO, cabina, persona, suelo
from .lienzo import (AMARILLO, AZUL_OSCURO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog,
                     rebote, sale, suave)


def ficha(L, x, y, texto, p, color=BLANCO, ancho=None, tam=44):
    """Etiqueta redondeada que entra desde la derecha."""
    if p <= 0:
        return
    w = ancho or (L.ancho_texto(texto, tam, "extrabold") + 70)
    dx = 50 * (1 - p)
    L.caja(x + dx, y, w, tam * 2.1, relleno=PANEL, borde=color, grosor=4, radio=tam * 0.7)
    L.texto(x + dx, y, texto, tam, mezcla(PANEL, color, p), "extrabold")


def bici(L, x, y, T, vel=1.0):
    for dx in (-80, 80):
        L.circulo(x + dx, y, 60, borde=BLANCO, grosor=8)
        ang = T * 6 * vel
        for k in range(4):
            a = ang + k * math.pi / 2
            L.linea(x + dx, y, x + dx + 56 * math.cos(a), y + 56 * math.sin(a), mezcla(FONDO, BLANCO, 0.5), 3)
    L.linea(x - 80, y, x - 10, y - 90, CIAN, 9)
    L.linea(x - 10, y - 90, x + 60, y - 90, CIAN, 9)
    L.linea(x + 60, y - 90, x + 80, y, CIAN, 9)
    L.linea(x - 10, y - 90, x + 10, y, CIAN, 9)
    L.linea(x + 10, y, x - 80, y, CIAN, 9)
    L.linea(x + 60, y - 90, x + 50, y - 120, CIAN, 9)
    L.linea(x + 30, y - 122, x + 76, y - 122, BLANCO, 9)
    persona(L, x - 14, y - 96, 1.1)


def avion(L, x, y, e=1.0):
    L.elipse(x, y, 260 * e, 44 * e, relleno=BLANCO)
    L.poligono([(x - 40 * e, y), (x - 150 * e, y + 150 * e), (x - 90 * e, y + 150 * e), (x + 70 * e, y)], mezcla(BLANCO, FONDO, 0.18))
    L.poligono([(x - 40 * e, y), (x - 130 * e, y - 120 * e), (x - 80 * e, y - 120 * e), (x + 50 * e, y)], mezcla(BLANCO, FONDO, 0.1))
    L.poligono([(x - 250 * e, y), (x - 300 * e, y - 100 * e), (x - 250 * e, y - 100 * e), (x - 180 * e, y - 10 * e)], CIAN)
    for k in range(7):
        L.circulo(x - 90 * e + k * 44 * e, y - 8 * e, 9 * e, relleno=AZUL_OSCURO)


def tren(L, x, y, color, n=5):
    """Fila de vagones; x es el borde izquierdo."""
    for k in range(n):
        vx = x + k * 520
        L.caja(vx + 250, y, 500, 230, relleno=color, radio=26)
        for j in range(3):
            L.caja(vx + 100 + j * 150, y - 30, 110, 90, relleno=mezcla(color, FONDO, 0.75), radio=14)
        L.caja(vx + 250, y + 90, 500, 26, relleno=mezcla(color, FONDO, 0.35), radio=6)


def helicoptero(L, x, y, T):
    L.elipse(x, y, 110, 62, relleno=NARANJA)
    L.elipse(x + 40, y - 6, 46, 34, relleno=mezcla(NARANJA, CIAN, 0.8))
    L.linea(x - 90, y - 8, x - 250, y - 30, NARANJA, 16)
    L.linea(x - 250, y - 70, x - 250, y + 6, NARANJA, 10)
    L.linea(x, y - 62, x, y - 92, BLANCO, 8)
    ancho = 230 * abs(math.cos(T * 28))
    L.linea(x - ancho, y - 94, x + ancho, y - 94, BLANCO, 8)
    L.linea(x - 70, y + 86, x + 80, y + 86, BLANCO, 8)
    L.linea(x - 40, y + 56, x - 40, y + 86, BLANCO, 6)
    L.linea(x + 40, y + 56, x + 40, y + 86, BLANCO, 6)


# --- escenas ---------------------------------------------------------------
def inercia(L, t, dur, ctx):
    r = ctx.rel(2)
    a = sale(prog(t, 0.1, 0.4))
    L.texto(960, 150, "Tiene nombre", 60, mezcla(FONDO, GRIS, a), "extrabold")
    if t < r:
        L.texto(960, 430, "?", 420 + 20 * math.sin(ctx.T * 5), mezcla(FONDO, AMARILLO, 0.2 + 0.6 * a), "black")
    if t >= r:
        g = rebote(prog(t, r, 0.4))
        L.texto(960, 380, "INERCIA", 300 * g, AMARILLO, "black")
        p = sale(prog(t, r + (dur - r) * 0.35, 0.4))
        ficha(L, 620, 650, "Newton", p, BLANCO, tam=56)
        p2 = sale(prog(t, r + (dur - r) * 0.55, 0.4))
        ficha(L, 1010, 650, "1.ª ley", p2, CIAN, tam=56)
        p3 = sale(prog(t, r + (dur - r) * 0.75, 0.4))
        ficha(L, 1370, 650, "1687", p3, AMARILLO, tam=56)


def intuicion(L, t, dur, ctx):
    r = ctx.rel(4)
    a = rebote(prog(t, 0, 0.35))
    L.caja(960, 150, 1050 * a, 130, relleno=PANEL, borde=NARANJA, grosor=5, radio=36)
    L.texto(960, 150, "Va contra la intuición", 70 * a, NARANJA, "black")
    if t < r:
        L.linea(200, 700, 1720, 700, mezcla(FONDO, BLANCO, 0.4 * clamp(a)), 8)
        L.caja(520, 610, 180 * clamp(a), 170 * clamp(a), relleno=CIAN, radio=18)
    if t >= r:  # una mano empuja una caja; cuando deja de empujar, la caja se para
        ciclo = ((t - r) % 4.0)
        empuja = ciclo < 2.2
        x = 520 + 420 * suave(clamp(ciclo / 2.2)) + (0 if empuja else 40 * (1 - math.exp(-(ciclo - 2.2) * 4)))
        L.linea(200, 700, 1720, 700, mezcla(FONDO, BLANCO, 0.4), 8)
        L.caja(x, 610, 180, 170, relleno=CIAN, radio=18)
        if empuja:
            L.flecha(x - 330, 610, x - 110, 610, AMARILLO, 22, 60)
            L.texto(x - 220, 520, "empujas", 42, AMARILLO, "extrabold")
        else:
            L.texto(x, 480, "se para", 50, ROJO, "black")
        p = sale(prog(t, r + 0.3, 0.4))
        L.texto(1380, 400, "¿Hay que seguir", 56, mezcla(FONDO, BLANCO, p), "black")
        L.texto(1380, 470, "empujando?", 56, mezcla(FONDO, BLANCO, p), "black")


def bici_pelota(L, t, dur, ctx):
    L.linea(-100, 620, 2100, 620, mezcla(FONDO, BLANCO, 0.4), 8)
    mitad = dur * 0.52
    frena = 1 - suave(prog(t, 0.6, mitad - 0.8))
    x = 300 + 700 * (prog(t, 0, mitad) - 0.35 * prog(t, 0.6, mitad - 0.8) ** 2)
    bici(L, x, 560, ctx.T * frena, frena)
    if frena < 0.08:
        L.texto(x, 300, "se para", 60, ROJO, "black")
    if t >= mitad:
        q = prog(t, mitad, dur - mitad - 0.5)
        bx = 1150 + 520 * sale(q)
        L.circulo(bx, 572, 46, relleno=NARANJA)
        L.linea(bx, 572, bx + 40 * math.cos(bx / 46), 572 + 40 * math.sin(bx / 46), FONDO, 6)
        if q >= 1:
            L.texto(bx, 430, "se detiene", 54, ROJO, "black")
    L.texto(960, 130, "Parece que todo acaba parándose", 62, BLANCO, "black")


def rozamiento(L, t, dur, ctx):
    L.linea(-100, 620, 2100, 620, mezcla(FONDO, BLANCO, 0.4), 8)
    r7 = ctx.rel(7)
    fuera = suave(prog(t, r7, 0.5))
    bici(L, 760, 560, ctx.T * (0.3 + 0.9 * fuera), 0.3 + 0.9 * fuera)
    rojo = mezcla(ROJO, FONDO, fuera)
    p1 = sale(prog(t, dur * 0.25, 0.4))
    if p1 > 0 and fuera < 1:
        L.flecha(1100, 440, 1100 - 200 * p1, 440, rojo, 18, 50)
        L.texto(1250, 440, "el aire", 54, rojo, "black")
    p2 = sale(prog(t, dur * 0.15, 0.4))
    if p2 > 0 and fuera < 1:
        L.flecha(900, 680, 900 - 200 * p2, 680, rojo, 18, 50)
        L.texto(1120, 690, "el rozamiento", 54, rojo, "black")
    L.texto(960, 140, "No se para sola", 84, BLANCO, "black")
    if t >= r7:
        g = rebote(prog(t, r7, 0.35))
        L.caja(1380, 300, 640 * g, 130 * g, relleno=VERDE, radio=34)
        L.texto(1380, 300, "sin frenos…", 70 * g, FONDO, "black")
        estelas(L, ctx.T, 0.5 * fuera, 26)


def ley(L, t, dur, ctx):
    estelas(L, ctx.T, 0.35, 22)
    y = 330
    L.linea(-100, y + 62, 2100, y + 62, mezcla(FONDO, CIAN, 0.4), 6)
    x = -100 + (t * 330) % 2200
    for k in range(7):
        L.circulo(x - k * 60, y, 54 - k * 6, relleno=mezcla(FONDO, AMARILLO, 0.95 - k * 0.13))
    L.texto(960, 140, "Lo que se mueve, sigue moviéndose", 66, BLANCO, "black")
    trozos = ["en línea recta", "a la misma velocidad", "hasta que algo lo cambia"]
    for k, texto in enumerate(trozos):
        p = sale(prog(t, dur * (0.3 + 0.2 * k), 0.4))
        ficha(L, 420 + k * 540, 600, texto, p, (CIAN, AMARILLO, NARANJA)[k], ancho=500, tam=38)


def en_avion(L, t, dur, ctx):
    estelas(L, ctx.T, 1.0, 50)
    for k in range(5):  # nubes
        x = (k * 520 - ctx.T * 260) % 2500 - 250
        L.elipse(x, 640 + 40 * (k % 2), 190, 46, relleno=mezcla(FONDO, BLANCO, 0.16))
        L.elipse(x + 110, 610 + 40 * (k % 2), 130, 50, relleno=mezcla(FONDO, BLANCO, 0.16))
    avion(L, 760 + 16 * math.sin(ctx.T * 1.3), 400 + 10 * math.sin(ctx.T * 0.9), 1.5)
    r = ctx.rel(10)
    ficha(L, 1450, 200, "10.000 m de altura", sale(prog(t, r, 0.4)), CIAN, tam=46)
    ficha(L, 1450, 320, "900 km/h", sale(prog(t, r + (dur - r) * 0.35, 0.4)), AMARILLO, tam=58)
    ficha(L, 1450, 450, "y te sirven una bebida", sale(prog(t, r + (dur - r) * 0.65, 0.4)), BLANCO, tam=40)


def vaso(L, t, dur, ctx):
    r12 = ctx.rel(12)
    L.texto(960, 110, "Dentro de la cabina", 56, GRIS, "extrabold")
    bx, by = 760, 300
    L.caja(bx, by - 60, 80, 190, relleno=mezcla(FONDO, VERDE, 0.8), radio=20)
    L.caja(bx + 4, by + 46, 30, 40, relleno=mezcla(FONDO, VERDE, 0.8), radio=8)
    for k in range(12):  # el chorro, recto
        q = (ctx.T * 1.4 + k / 12) % 1
        L.circulo(bx + 4, by + 70 + 330 * q * q, 12, relleno=NARANJA)
    L.caja(bx + 4, 720, 150, 160, relleno=mezcla(FONDO, BLANCO, 0.25), borde=BLANCO, grosor=5, radio=16)
    nivel = 110 * clamp(t / dur * 1.3)
    L.caja(bx + 4, 795 - nivel / 2, 136, max(4, nivel), relleno=NARANJA, radio=8)
    visto(L, bx + 150, 700, 70, prog(t, 0.8, 0.4))
    cruz = t < r12
    if cruz:  # lo que no ocurre: el chorro saliendo disparado hacia la cola
        a = sale(prog(t, dur * 0.2, 0.4))
        for k in range(9):
            q = k / 9
            L.circulo(bx + 4 - 520 * q * a, by + 70 + 260 * q * q, 10, relleno=mezcla(FONDO, GRIS, 0.6))
        g = rebote(prog(t, dur * 0.3, 0.3))
        L.linea(300 - 40 * g, 520 - 40 * g, 300 + 40 * g, 520 + 40 * g, ROJO, 16)
        L.linea(300 + 40 * g, 520 - 40 * g, 300 - 40 * g, 520 + 40 * g, ROJO, 16)
        L.texto(350, 430, "no sale disparado", 44 * g, ROJO, "black")
    else:
        p = suave(prog(t, r12, dur - r12 - 0.5))
        L.linea(1150, 330, 1750, 330, mezcla(FONDO, BLANCO, 0.4), 6)
        avion(L, 1200 + 480 * p, 270, 0.45)
        L.texto(1450, 400, f"el avión avanza: {int(60 * p)} m", 44, AMARILLO, "black")
        L.linea(1150, 560, 1750, 560, mezcla(FONDO, BLANCO, 0.4), 6)
        L.circulo(1200 + 480 * p, 520, 22, relleno=NARANJA)
        L.texto(1450, 630, f"el líquido avanza: {int(60 * p)} m", 44, NARANJA, "black")
        if p > 0.9:
            L.texto(1450, 740, "ya llevaba esa velocidad", 42, BLANCO, "extrabold")


def compartido(L, t, dur, ctx):
    r14 = ctx.rel(14)
    estelas(L, ctx.T, 0.4, 22)
    nombres = ["Tú", "El vaso", "El aire", "El avión"]
    for k, n in enumerate(nombres):
        p = sale(prog(t, 0.2 + k * (r14 - 0.4) / 4.4, 0.35))
        if p > 0:
            y = 190 + k * 125
            ficha(L, 560, y, n, p, BLANCO, ancho=420, tam=50)
            L.flecha(820, y, 820 + 420 * p, y, AMARILLO, 14, 44)
            L.texto(1420, y, "900 km/h", 50, mezcla(FONDO, AMARILLO, p), "black")
    if t >= r14:
        g = rebote(prog(t, r14, 0.35))
        L.caja(960, 730, 1500 * g, 130 * g, relleno=AMARILLO, radio=36)
        L.texto(960, 730, "Movimiento compartido = invisible", 70 * g, FONDO, "black")


def trenes(L, t, dur, ctx):
    r16, r17, r18, r19, r20 = (ctx.rel(n) for n in (16, 17, 18, 19, 20))
    desliza = 0 if t < r17 else 30 * (t - r17) + 22 * (t - r17) ** 1.6
    # el tren de al lado, visto por nuestra ventanilla
    if t >= r19:  # se ve el andén, fijo, con su señal
        L.caja(960, 700, 2000, 40, relleno=mezcla(FONDO, BLANCO, 0.5), radio=0)
        L.linea(1500, 700, 1500, 540, BLANCO, 10)
        L.caja(1500, 500, max(230, L.ancho_texto("ANDÉN", 46, "black") + 50), 90, relleno=VERDE, radio=14)
        L.texto(1500, 500, "ANDÉN", 46, FONDO, "black")
    tren(L, -700 - desliza, 430, (64, 120, 170))
    # marco de la ventanilla
    for x, y, w, h in ((960, 60, 1920, 140), (960, 800, 1920, 150), (90, 430, 200, 760), (1830, 430, 200, 760)):
        L.caja(x, y, w, h, relleno=(34, 40, 52), radio=0)
    L.caja(960, 430, 1560, 610, borde=(70, 80, 98), grosor=18, radio=60)
    if t < r16:
        L.texto(960, 60, "Seguro que te ha pasado", 54, BLANCO, "black")
    elif t < r18:
        L.texto(960, 60, "Dos trenes en la estación", 54, BLANCO, "black")
    elif t < r19:
        g = rebote(prog(t, r18, 0.35))
        L.caja(960, 430, 900 * g, 190 * g, relleno=PANEL, borde=AMARILLO, grosor=6, radio=40)
        L.texto(960, 430, "¿Quién se mueve?", 96 * g, AMARILLO, "black")
        L.texto(960, 60, "¿Arrancas tú o arranca el otro?", 54, BLANCO, "black")
    elif t < r20:
        L.texto(960, 60, "Necesitas algo fijo para saberlo", 54, BLANCO, "black")
    else:
        L.texto(960, 60, "Tus ojos solo ven movimiento relativo", 54, CIAN, "black")


def preguntas(L, t, dur, ctx):
    a = rebote(prog(t, 0, 0.35))
    L.texto(960, 200, "Dos preguntas clásicas", 96 * a, BLANCO, "black")
    for k, (texto, color) in enumerate((("El salto", CIAN), ("El helicóptero", NARANJA))):
        g = rebote(prog(t, dur * (0.35 + 0.25 * k), 0.35))
        if g > 0:
            L.caja(520 + k * 880, 520, 720 * g, 300 * g, relleno=PANEL, borde=color, grosor=6, radio=44)
            L.texto(520 + k * 880, 480, str(k + 1), 120 * g, color, "black")
            L.texto(520 + k * 880, 600, texto, 60 * g, BLANCO, "black")


def salto(L, t, dur, ctx):
    r23, r24 = ctx.rel(23), ctx.rel(24)
    suelo(L)
    for k in range(16):  # marcas del suelo, para ver que avanza
        x = (k * 150 + (ctx.T * 120 if t >= r23 else 0)) % 2250 - 150
        L.linea(x, SUELO + 6, x, SUELO + 40, mezcla(FONDO, VERDE, 0.6), 6)
    q = (t % 1.6) / 1.0
    alto = 190 * math.sin(math.pi * clamp(q))
    persona(L, 960, SUELO - alto, 1.7)
    if t < r23:
        L.texto(960, 130, "Si saltas en el sitio…", 76, BLANCO, "black")
        g = sale(prog(t, dur * 0.12, 0.4))
        persona(L, 560, SUELO, 1.7, mezcla(FONDO, GRIS, 0.5 * g))
        L.texto(560, SUELO - 250, "¿aterrizas aquí?", 44, mezcla(FONDO, GRIS, g), "extrabold")
        L.flecha(900, SUELO - 330, 640, SUELO - 330, mezcla(FONDO, GRIS, g), 8, 28)
    elif t < r24:
        p = sale(prog(t, r23, 1.4))
        L.texto(960, 130, "En medio segundo", 76, BLANCO, "black")
        L.flecha(400, SUELO + 90, 400 + 1100 * p, SUELO + 90, AMARILLO, 14, 44)
        L.texto(960, 300, f"el suelo avanza {int(232 * p)} m", 84, AMARILLO, "black")
    else:
        p = sale(prog(t, r24, 1.2))
        L.flecha(400, SUELO + 90, 1500, SUELO + 90, AMARILLO, 14, 44)
        L.flecha(400, 420, 400 + 1100 * p, 420, CIAN, 14, 44)
        L.texto(960, 130, f"y tú también: {int(232 * p)} m", 84, CIAN, "black")
        if t > dur - 1.6:
            g = rebote(prog(t, dur - 1.6, 0.3))
            L.caja(1420, 620, 700 * g, 130 * g, relleno=VERDE, radio=34)
            L.texto(1420, 620, "Aterrizas donde estabas", 54 * g, FONDO, "black")


def en_helicoptero(L, t, dur, ctx):
    r26, r27, r28, r29 = (ctx.rel(n) for n in (26, 27, 28, 29))
    suelo(L)
    mueve_suelo = r26 <= t < r27
    desfase = (t - r26) * 260 if mueve_suelo else 0
    for k in range(8):  # edificios
        x = (k * 300 - desfase) % 2400 - 200
        h = 120 + (k * 67) % 150
        L.caja(x, SUELO - h / 2, 130, h, relleno=mezcla(FONDO, GRIS, 0.55 if not mueve_suelo else 0.35), radio=8)
    if mueve_suelo:
        x = 2100 - desfase * 1.2
        L.caja(x, SUELO - 150, 150, 300, relleno=mezcla(FONDO, AMARILLO, 0.5), radio=8)
        L.texto(x, SUELO - 340, "destino", 40, mezcla(FONDO, AMARILLO, 0.7), "black")
    helicoptero(L, 860, 360 + 10 * math.sin(ctx.T * 3), ctx.T)
    if t < r26:
        L.texto(960, 110, "¿Y un helicóptero?", 84, BLANCO, "black")
    elif t < r27:
        L.texto(960, 110, "¿Esperar a que el destino llegue solo?", 60, GRIS, "black")
    elif t < r28:
        g = rebote(prog(t, r27, 0.3))
        L.caja(1420, 380, 380 * g, 240 * g, relleno=ROJO, radio=44)
        L.texto(1420, 380, "No", 190 * g, BLANCO, "black")
    else:
        p = sale(prog(t, r28, 0.6))
        for y, texto, color in ((250, "el helicóptero", NARANJA), (560, "el aire", CIAN), (SUELO + 70, "el suelo", VERDE)):
            L.flecha(1150, y, 1150 + 380 * p, y, color, 14, 44)
            L.texto(1380, y - 56, texto, 44, mezcla(FONDO, color, p), "black")
        if t >= r29:
            f = sale(prog(t, r29, 0.4))
            L.texto(960, 110, "Quieto en el aire = quieto respecto a la Tierra", 56, mezcla(FONDO, BLANCO, f), "black")


def primera_pieza(L, t, dur, ctx):
    r31, r32, r33 = ctx.rel(31), ctx.rel(32), ctx.rel(33)
    cx, cy, R = 960, 470, 235
    if t >= r33:  # la atmósfera, girando con el planeta
        for k in range(22):
            a = k * math.tau / 22 + ctx.T * 0.9
            L.circulo(cx + (R + 60) * math.cos(a), cy + (R + 60) * math.sin(a), 16, relleno=mezcla(FONDO, CIAN, 0.55))
    globo(L, cx, cy, R, ctx.T * 0.9)
    if t < r31:
        g = rebote(prog(t, 0, 0.35))
        L.texto(960, 110, "Primera pieza", 96 * g, AMARILLO, "black")
        p = sale(prog(t, dur * 0.06, 0.4))
        L.caja(cx, cy, 300 * p, 200 * p, relleno=PANEL, borde=BLANCO, grosor=5, radio=24)
        L.texto(cx, cy, "la cabina", 44 * p, BLANCO, "black")
    elif t < r32:
        nombres = ["Tú", "El suelo", "Los edificios", "Los océanos", "El aire"]
        pos = [(430, 250), (1500, 250), (380, 480), (1540, 480), (960, 110)]
        for k, (n, (x, y)) in enumerate(zip(nombres, pos)):
            ficha(L, x, y, n, sale(prog(t, r31 + k * (r32 - r31) / 5.5, 0.35)), (BLANCO, VERDE, GRIS, CIAN, AMARILLO)[k], tam=46)
        L.texto(960, 800, "giran juntos", 60, mezcla(FONDO, BLANCO, sale(prog(t, r32 - 1.2, 0.4))), "black")
    elif t < r33:
        g = rebote(prog(t, r32, 0.35))
        L.texto(960, 110, "Viento de 1.600 km/h", 84 * g, GRIS, "black")
        c = sale(prog(t, r32 + 0.9, 0.35))
        L.linea(960 - 480 * c, 110, 960 + 480 * c, 110, ROJO, 14)
    else:
        L.texto(960, 110, "La atmósfera gira con el planeta", 66, CIAN, "black")


ESCENAS = [(1, inercia, "barrido"), (3, intuicion, "barrido"), (5, bici_pelota, "barrido"),
           (6, rozamiento, "barrido"), (8, ley, "impacto"), (9, en_avion, "barrido"), (11, vaso, "barrido"),
           (13, compartido, "barrido"), (15, trenes, "barrido"), (21, preguntas, "barrido"),
           (22, salto, "barrido"), (25, en_helicoptero, "barrido"), (30, primera_pieza, "impacto")]

EFECTOS = [(2, 0.0, "impacto"), (7, 0.0, "toque2"), (10, 0.0, "toque"), (12, 0.0, "toque"), (14, 0.0, "impacto"),
           (17, 0.0, "barrido"), (18, 0.0, "toque2"), (19, 0.0, "toque"), (23, 0.0, "toque"), (24, 0.0, "toque2"),
           (26, 0.0, "barrido"), (27, 0.0, "impacto"), (31, 0.0, "toque"), (32, 0.0, "toque2"), (33, 0.0, "barrido")]

SILENCIOS = [(14, 0.5), (27, 0.5)]
GOLPE_INICIAL = 0.1

# Cambios de plano dentro de las escenas largas: línea -> (zoom, centro x, centro y)
PLANOS = {17: (1.25, 960, 440), 18: (1.0, 960, 540), 19: (1.15, 1080, 500), 20: (1.0, 960, 540)}

CLAVES = {"inercia": "amarillo", "newton": "amarillo", "movimiento": "amarillo", "velocidad": "amarillo",
          "moviendose": "amarillo", "invisible": "naranja", "compartido": "naranja", "relativo": "naranja",
          "avion": "cian", "tren": "cian", "helicoptero": "cian", "tierra": "cian", "suelo": "cian",
          "aire": "cian", "atmosfera": "cian", "bicicleta": "cian", "rozamiento": "naranja",
          "doscientos": "amarillo", "metros": "amarillo", "novecientos": "amarillo", "kilometros": "amarillo",
          "juntos": "naranja", "pieza": "amarillo"}

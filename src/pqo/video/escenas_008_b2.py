"""Bloque 2 del vídeo 008: la planta en Y, los escalones en espiral y el túnel de viento."""
from __future__ import annotations

import math

from .escenas_005_apertura import cruz
from .escenas_006_apertura import PANEL, figura, rotulo
from .escenas_008_apertura import (CRISTAL, CRISTAL_O, MOSTRAR, TRAMOS, VIENTO, desierto, doblez, rachas, remolino, torre)
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave


def planta(L, x, y, R, giro=0.0, alas=(1.0, 1.0, 1.0), nucleo=1.0, color=CRISTAL, luz=(0, 0, 0)):
    """Planta en Y vista desde el cielo: núcleo de seis lados y tres alas de punta redonda."""
    if R < 6:
        return
    for i, largo in enumerate(alas):
        a = giro + i * math.tau / 3 - math.pi / 2
        c, s = math.cos(a), math.sin(a)
        if largo > 0.05:
            col = mezcla(mezcla(color, FONDO, 0.12), AMARILLO, luz[i])
            L.linea(x, y, x + R * largo * c, y + R * largo * s, mezcla(col, FONDO, 0.35), R * 0.46)
            L.linea(x, y, x + R * largo * c, y + R * largo * s, col, R * 0.38)
            for k in range(1, 5):
                q = 0.25 * k * largo
                if q < largo:
                    L.linea(x + R * q * c - R * 0.17 * s, y + R * q * s + R * 0.17 * c, x + R * q * c + R * 0.17 * s, y + R * q * s - R * 0.17 * c,
                            mezcla(col, FONDO, 0.4), 4)
    if nucleo > 0.05:
        r = R * 0.32 * nucleo
        L.poligono([(x + r * 1.12 * math.cos(giro + k * math.pi / 3), y + r * 1.12 * math.sin(giro + k * math.pi / 3)) for k in range(6)], FONDO)
        L.poligono([(x + r * math.cos(giro + k * math.pi / 3), y + r * math.sin(giro + k * math.pi / 3)) for k in range(6)], (206, 200, 190))


# --- escenas ---------------------------------------------------------------------
def desde_el_cielo(L, t, dur, ctx):
    """1-3: tres partes; desde arriba tiene forma de Y: núcleo de seis lados y tres alas."""
    r2, r3 = ctx.rel(2), ctx.rel(3)
    if t < r2:
        for i in range(3):
            p = rebote(prog(t, 0.2 + 0.25 * i, 0.35))
            L.circulo(520 + i * 440, 420, 150 * p, relleno=PANEL, borde=AMARILLO if i == 0 and t > r2 * 0.6 else GRIS, grosor=9)
            L.texto(520 + i * 440, 420, str(i + 1), 150 * p, AMARILLO if i == 0 and t > r2 * 0.6 else BLANCO, "black", literal=True)
        L.texto(960, 160, "tres trucos", 80, BLANCO, "black")
        return
    u = t - r2
    L.caja(960, 540, 2300, 1300, relleno=(196, 166, 118), radio=0)
    for i in range(7):
        L.linea(-100, 90 + 150 * i, 2020, 40 + 150 * i, (176, 146, 100), 16)
    alas = [sale(prog(t, r3 + (dur - r3) * (0.55 + 0.12 * i), 0.5)) if t > r3 else 1.0 for i in range(3)]
    if r3 < t < r3 + (dur - r3) * 0.55:
        alas = [1 - suave(prog(t, r3, 0.4))] * 3
    planta(L, 820, 440, 330, math.pi + 0.10 * math.sin(u * 0.8), alas, 1.0)
    if t < r3:
        g = rebote(prog(t, r2 + (r3 - r2) * 0.6, 0.35))
        rotulo(L, 1480, 400, "Y", 300, AMARILLO, g, literal=True)
    else:
        rotulo(L, 1470, 330, "núcleo de 6 lados", 60, BLANCO, rebote(prog(t, r3 + (dur - r3) * 0.2, 0.35)))
        rotulo(L, 1470, 480, "+ 3 alas", 76, AMARILLO, rebote(prog(t, r3 + (dur - r3) * 0.7, 0.35)))


def tripode(L, t, dur, ctx):
    """4-5: cada ala sujeta a las otras dos; empujes por donde empujes, hay una pata al otro lado."""
    r5 = ctx.rel(5)
    x, y, R = 960, 440, 300
    if t < r5:
        k = int(t / (r5 / 3)) % 3
        planta(L, x, y, R, luz=[1.0 if i == k else 0 for i in range(3)])
        rotulo(L, 960, 110, "como un trípode", 64, AMARILLO, rebote(prog(t, r5 * 0.55, 0.35)))
        return
    d = (dur - r5) / 3
    k = min(2, int((t - r5) / d))
    u = (t - r5) - k * d
    a = k * math.tau / 3 + math.pi / 2                             # empuje desde el lado contrario al ala k
    c, s = math.cos(a), math.sin(a)
    emp = 14 * math.exp(-4 * u) * math.sin(u * 20)
    planta(L, x - emp * c, y - emp * s, R, luz=[1.0 if i == k else 0 for i in range(3)])
    q = sale(prog(u, 0.05, 0.4))
    L.flecha(x + (560 - 60 * q) * c, y + (560 - 60 * q) * s * 0.72, x + (330 - 130 * q) * c, y + (330 - 130 * q) * s * 0.72, CIAN, 26, 70)
    ax, ay = x - (R + 90) * c, y - (R + 60) * s
    rotulo(L, ax + (240 if abs(c) < 0.3 else -170 * (1 if c > 0 else -1)), min(760, max(90, ay)), "aguanta", 60, VERDE, rebote(prog(u, 0.25, 0.3)))


def escalones(L, t, dur, ctx):
    """6-8: 27 escalones en espiral, para que la torre cambie de forma según subes."""
    r7, r8 = ctx.rel(7), ctx.rel(8)
    torre(L, 700, 840, 770, 0, 1.35, marca=int(len(TRAMOS) * clamp((t - r7) / ((r8 - r7) * 0.8))) if t > r7 else 0)
    if t < r7:
        rotulo(L, 1380, 420, "los escalones", 90, AMARILLO, rebote(prog(t, r7 * 0.5, 0.35)))
        return
    if t < r8:
        n = int(27 * clamp((t - r7) / ((r8 - r7) * 0.8)))
        L.texto(1380, 360, str(n), 300, AMARILLO, "black", literal=True)
        L.texto(1380, 560, "escalones en espiral", 60, BLANCO, "black")
        for i in range(n):                                       # espiral vista desde arriba
            a = i * 0.62
            L.circulo(1380 + (150 - 4.6 * i) * math.cos(a), 690 + (60 - 1.8 * i) * math.sin(a), 7, relleno=CIAN)
        return
    p = rebote(prog(t, r8 + 0.1, 0.35))
    rotulo(L, 1380, 260, "¿adorno?", 80, GRIS, p)
    cruz(L, 1380, 260, 90, prog(t, r8 + (dur - r8) * 0.25, 0.35), ROJO, 22)
    rotulo(L, 1380, 520, "cambia de forma", 74, AMARILLO, rebote(prog(t, r8 + (dur - r8) * 0.5, 0.35)))
    rotulo(L, 1380, 660, "según subes", 60, AMARILLO, rebote(prog(t, r8 + (dur - r8) * 0.75, 0.35)))


def otro_edificio(L, t, dur, ctx):
    """9: a cada altura el viento se encuentra con un edificio distinto."""
    torre(L, 520, 840, 770, 0, 1.3)
    cortes = ((0.12, (1.0, 1.0, 0.92)), (0.45, (0.72, 0.52, 0.72)), (0.72, (0.34, 0.5, 0.2)))
    for i, (h, alas) in enumerate(cortes):
        p = rebote(prog(t, 0.2 + dur * 0.24 * i, 0.4))
        y = 840 - 770 * h
        yy = (690, 430, 170)[i]
        L.linea(380, y, 660, y, (255, 197, 61, int(255 * min(1, max(0, p)))), 8)
        L.linea(670, y, 1080 - 120, yy, (255, 197, 61, int(150 * min(1, max(0, p)))), 4)
        planta(L, 1130, yy + 12, 120 * p, 0, alas, color=(CRISTAL, (150, 210, 190), (214, 190, 220))[i])
        L.texto(1480, yy, ("abajo", "en medio", "arriba")[i], 64 * p, BLANCO, "black")


def desacuerdo(L, t, dur, ctx):
    """10-11: abajo un ritmo y arriba otro; unos tiran a un lado y otros al contrario."""
    r11 = ctx.rel(11)
    v = 7 * math.sin(ctx.T * 4.1) + 4 * math.sin(ctx.T * 6.7)
    torre(L, 960, 840, 770, v, 1.2)
    ritmos = (2.0, 2.9, 3.7, 4.8, 6.1)
    for i, w in enumerate(ritmos):
        h = 0.10 + 0.19 * i
        y, x = 840 - 770 * h, 960 + doblez(h, v)
        lado = 1 if math.sin(ctx.T * w + i * 2.1) > 0 else -1
        f = ((ctx.T * w + i * 2.1) / math.pi) % 1
        ancho = 130 - 22 * i
        remolino(L, x + lado * (ancho + 110 + 40 * f), y, 58 - 6 * i, ctx.T * w / 3, lado, a=int(255 * (1 - 0.6 * f)))
        if t > r11:
            L.flecha(x + lado * ancho, y, x + lado * (ancho + 110), y, CIAN if lado < 0 else NARANJA, 14, 38)
    if t < r11:
        rotulo(L, 1560, 730, "un ritmo", 56, CIAN, rebote(prog(t, 0.5, 0.35)))
        rotulo(L, 1560, 160, "otro ritmo", 56, NARANJA, rebote(prog(t, r11 * 0.6, 0.35)))
    else:
        rotulo(L, 380, 130, "no se ponen de acuerdo", 54, VERDE, rebote(prog(t, r11 + (dur - r11) * 0.6, 0.35)))


def no_sabe_bailar(L, t, dur, ctx):
    """12: el viento sigue ahí, pero ya no sabe bailar."""
    rachas(L, ctx.T, 90, 790, 18, 1100, 120)
    x, y = 960 + 60 * math.sin(ctx.T * 2.3), 400 + 26 * math.sin(ctx.T * 3.7)
    for dx, dy, r in ((-190, 20, 110), (-70, -60, 140), (90, -40, 130), (200, 30, 100), (0, 50, 140)):
        L.circulo(x + dx, y + dy, r, relleno=(214, 234, 246))
    for s in (-1, 1):                                             # ojos mareados
        remolino(L, x + s * 80, y - 20, 34, ctx.T, s, FONDO)
    for i in range(6):
        L.linea(x - 60 + i * 20, y + 66 + 10 * math.sin(i * 2 + ctx.T * 6), x - 40 + i * 20, y + 66 + 10 * math.sin(i * 2 + 2 + ctx.T * 6), FONDO, 8)
    rotulo(L, 960, 730, "ya no encuentra el ritmo", 68, AMARILLO, rebote(prog(t, dur * 0.45, 0.35)))


def tunel(L, t, dur, ctx):
    """13: más de 40 pruebas en túnel de viento."""
    L.caja(960, 440, 1560, 480, relleno=(30, 38, 52), borde=GRIS, grosor=12, radio=40)
    rachas(L, ctx.T, 240, 640, 16, 1200, 190, 330, 1500)
    L.circulo(300, 440, 200, relleno=(54, 62, 78), borde=GRIS, grosor=14)
    for i in range(5):
        a = ctx.T * 14 + i * math.tau / 5
        L.linea(300, 440, 300 + 170 * math.cos(a), 440 + 170 * math.sin(a), (150, 160, 178), 36)
    L.circulo(300, 440, 34, relleno=BLANCO)
    torre(L, 1080, 664, 400, 8 * math.sin(ctx.T * 9), 1.1)
    L.caja(1080, 672, 260, 22, relleno=GRIS, radio=8)
    n = int(40 * sale(prog(t, 0.6, 1.6)))
    rotulo(L, 960, 110, "3 · paciencia", 60, CIAN, rebote(prog(t, 0.2, 0.35)))
    rotulo(L, 960, 780, ("+" if n >= 40 else "") + f"{n} pruebas", 84, AMARILLO, rebote(prog(t, 0.5, 0.35)))


def maqueta(L, t, dur, ctx):
    """14: maquetas 500 veces más pequeñas, y aun así tan altas como una persona."""
    m = dur * 0.55
    L.linea(300, 780, 1620, 780, GRIS, 6)
    q = suave(prog(t, 0.2, m * 0.8))
    alto = 760 - 320 * q
    torre(L, 760, 778, alto, 0, 1.2)
    rotulo(L, 1330 if t < m else 420, 220, "÷ 500", 100, AMARILLO, rebote(prog(t, 0.4, 0.35)))
    if t > m:
        p = rebote(prog(t, m, 0.4))
        figura(L, 1140, 778 - 111 * 1.306, 1.306 * p, 0.0, ctx.T)
        L.linea(620, 778 - 440, 1300, 778 - 440, (255, 255, 255, 170), 5)
        rotulo(L, 1500, 420, "como tú", 66, CIAN, p)


def probar(L, t, dur, ctx):
    """15: probaban, cambiaban la forma y volvían a probar."""
    k = int(ctx.T / 0.9) % 3
    for i, (s, c) in enumerate((("probar", CIAN), ("cambiar", NARANJA), ("volver a probar", VERDE))):
        a = -math.pi / 2 + i * math.tau / 3
        x, y = 960 + 480 * math.cos(a), 430 + 260 * math.sin(a)
        p = rebote(prog(t, dur * 0.22 * i, 0.35))
        rotulo(L, x, y, s, 66 + (6 if i == k else 0), c, p)
        b0, b1 = a + 0.5, a + math.tau / 3 - 0.5
        ant = None
        for j in range(13):
            b = b0 + (b1 - b0) * j / 12
            q = (960 + 480 * math.cos(b), 430 + 260 * math.sin(b))
            if ant:
                L.linea(*ant, *q, mezcla(FONDO, GRIS, clamp(p)), 10)
            ant = q
    torre(L, 960, 640, 330 + 8 * math.sin(ctx.T * 3), 0, 1.0 + 0.12 * math.sin(ctx.T * 2.2))


ESCENAS = [(1, desde_el_cielo, "impacto"), (4, tripode, "barrido"), (6, escalones, "impacto"), (9, otro_edificio, "barrido"),
           (10, desacuerdo, "barrido"), (12, no_sabe_bailar, "silbido"), (13, tunel, "barrido"), (14, maqueta, "barrido"), (15, probar, "barrido")]
EFECTOS = [(2, 1.6, "impacto"), (3, 0.8, "toque"), (5, 0.2, "toque"), (5, 1.4, "toque2"), (7, 0.2, "toque"), (8, 0.5, "impacto"),
           (11, 2.4, "toque2"), (13, 2.2, "toque2"), (14, 2.6, "toque")]
SILENCIOS = [(6, 0.4), (12, 0.4)]
MOSTRAR = {**MOSTRAR, "griega.": "griega."}
CLAVES = {"cielo": "cian", "griega": "amarillo", "alas": "amarillo", "tripode": "amarillo", "escalones": "amarillo", "espiral": "cian",
          "forma": "amarillo", "viento": "cian", "izquierda": "cian", "derecha": "naranja", "bailar": "amarillo", "cuarenta": "amarillo",
          "quinientas": "amarillo", "persona": "cian"}
PLANOS = {}
PLANOS_REALES = [{"linea": 12, "dura": 2.6, "archivo": "vortices-guadalupe.webm", "desde": 0.3, "recorte": "crop=iw*0.88:ih*0.88:0:0",
                  "credito": "Remolinos de nubes tras la isla Guadalupe (México): NOAA / CIRA (dominio público)",
                  "credito_en": "Cloud vortices behind Guadalupe Island (Mexico): NOAA / CIRA (public domain)"}]

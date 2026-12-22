"""Apertura del vídeo 008: la torre que se mueve. Piezas comunes: torre escalonada, planta en Y, remolinos y viento."""
from __future__ import annotations

import math

from .escenas_001 import visto
from .escenas_005_apertura import cruz
from .escenas_006_apertura import PANEL, figura, rotulo
from .lienzo import (AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave)

CRISTAL = (150, 186, 214)
CRISTAL_O = (92, 126, 160)
ARENA = (206, 172, 118)
VIENTO = (190, 232, 255)
# altura (0-1) a la que termina cada tramo y medio ancho a izquierda, centro y derecha: los escalones van alternándose
TRAMOS = [(0.10, 86, 34, 80), (0.20, 80, 34, 64), (0.29, 62, 34, 64), (0.38, 62, 34, 47), (0.47, 45, 32, 47), (0.55, 45, 30, 32),
          (0.63, 30, 28, 32), (0.70, 30, 26, 18), (0.77, 16, 24, 18), (0.83, 0, 20, 0), (0.88, 0, 13, 0), (0.93, 0, 8, 0), (1.0, 0, 3.5, 0)]


def doblez(h, vaiven):
    """Desplazamiento horizontal a la altura h (0-1) cuando la punta se mueve `vaiven`."""
    return vaiven * h ** 1.9


def torre(L, x, base, alto, vaiven=0.0, e=1.0, brillo=1.0, marca=None, hasta=1.0, color=None):
    """Torre escalonada (dibujo propio, simplificado). `marca` resalta los escalones hasta ese índice; `hasta` la recorta."""
    if alto < 20:
        return
    k = alto / 760 * e
    c1, c2 = color or CRISTAL, mezcla(color or CRISTAL, FONDO, 0.38)
    y0 = 0.0
    for i, (y1, iz, ce, de) in enumerate(TRAMOS):
        if y0 >= hasta:
            break
        fin = min(y1, hasta)
        n = max(1, int((fin - y0) * 26))
        for j in range(n):
            a, b = y0 + (fin - y0) * j / n, y0 + (fin - y0) * (j + 1) / n
            xa, xb = x + doblez(a, vaiven), x + doblez(b, vaiven)
            ya, yb = base - a * alto + 0.6, base - b * alto
            for izq, der, c in ((-iz, 0, c2), (0, de, mezcla(c1, c2, 0.45)), (-ce, ce, c1)):
                if der - izq > 1:
                    L.poligono([(xa + izq * k, ya), (xa + der * k, ya), (xb + der * k, yb), (xb + izq * k, yb)], mezcla(FONDO, c, brillo))
        if i < len(TRAMOS) - 1:
            sig = TRAMOS[i + 1]
            xs, ys = x + doblez(fin, vaiven), base - fin * alto
            enc = marca is not None and i < marca
            for viejo, nuevo, s in ((iz, sig[1], -1), (de, sig[3], 1)):
                if viejo - nuevo > 8:
                    L.linea(xs + s * nuevo * k, ys, xs + s * viejo * k, ys, AMARILLO if enc else mezcla(FONDO, BLANCO, 0.6 * brillo), (11 if enc else 4) * k)
        y0 = y1
    for i in range(1, 22):                                       # forjados
        h = i / 27
        if h < hasta:
            tr = next(t for t in TRAMOS if h <= t[0])
            xx, yy = x + doblez(h, vaiven), base - h * alto
            L.linea(xx - max(tr[1], tr[2]) * k * 0.94, yy, xx + max(tr[3], tr[2]) * k * 0.94, yy, mezcla(FONDO, CRISTAL_O, 0.55 * brillo), 1.6 * k)


def torre_recta(L, x, base, alto, vaiven=0.0, ancho=90, color=(150, 156, 170)):
    n = 26
    for i in range(n):
        a, b = i / n, (i + 1) / n
        xa, xb = x + doblez(a, vaiven), x + doblez(b, vaiven)
        L.poligono([(xa - ancho / 2, base - a * alto), (xa + ancho / 2, base - a * alto), (xb + ancho / 2, base - b * alto), (xb - ancho / 2, base - b * alto)],
                   mezcla(color, FONDO, 0.12 if i % 2 else 0.0))
        L.linea(xb - ancho / 2 + 12, base - b * alto + 12, xb + ancho / 2 - 12, base - b * alto + 12, mezcla(color, CIAN, 0.45), 6)


def remolino(L, x, y, r, T, sentido=1, color=VIENTO, a=255):
    """Remolino de trazo continuo."""
    if r < 4 or a < 8:
        return
    ant = None
    for i in range(34):
        q = i / 33
        an = sentido * (q * 4.4 * math.pi - T * 5)
        p = (x + r * q * math.cos(an), y + r * q * math.sin(an))
        if ant:
            L.linea(*ant, *p, color + (int(a * (0.35 + 0.65 * q)),), 3 + 5 * q * r / 70)
        ant = p


def rachas(L, T, y0=80, y1=800, n=16, vel=900, a=150, x0=-200, x1=2100):
    for i in range(n):
        y = y0 + (y1 - y0) * ((i * 0.618) % 1)
        largo = 160 + 40 * (i % 4)
        x = x0 + ((T * (vel + 60 * (i % 5)) + i * 397) % (x1 - x0))
        L.linea(x, y, x + largo, y, VIENTO + (a,), 6)


def desierto(L, base=800, cielo=(38, 58, 104)):
    for i in range(9):
        L.caja(960, 50 + 100 * i, 2300, 104, relleno=mezcla(cielo, (240, 168, 110), max(0, i - 3) / 6), radio=0)
    for i in range(18):                                          # ciudad lejana
        h = 60 + (i * 53) % 130
        L.caja(40 + i * 112, base - h / 2, 74, h, relleno=(70, 72, 104), radio=4)
    L.caja(960, base + 200, 2300, 400, relleno=ARENA, radio=0)


# --- escenas ---------------------------------------------------------------------
def se_mueve(L, t, dur, ctx):
    """1: mide más de 800 metros. Y se mueve."""
    desierto(L, 840)
    m = dur * 0.68
    v = 46 * math.sin((t - m) * 3.4) if t > m else 0
    torre(L, 960, 842, 780, v)
    p = sale(prog(t, 0.3, 1.4))
    rotulo(L, 400, 300, f"+{int(800 * p)} m", 130, BLANCO, rebote(prog(t, 0.2, 0.35)))
    rotulo(L, 1500, 300, "y se mueve", 90, AMARILLO, rebote(prog(t, m, 0.35)))


def metro_y_medio(L, t, dur, ctx):
    """2: la punta puede balancearse un metro y medio (vaivén exagerado en el dibujo)."""
    L.caja(960, 540, 2300, 1300, relleno=(52, 84, 132), radio=0)
    for i in range(7):
        x = (ctx.T * (40 + 12 * (i % 3)) + i * 340) % 2400 - 240
        for dx, r in ((-70, 40), (0, 62), (74, 44)):
            L.circulo(x + dx, 720 + 40 * (i % 3), r, relleno=(226, 236, 246, 170))
    v = 170 * math.sin(ctx.T * 2.6)
    torre(L, 960, 2400, 2180, v * 1.25, 0.85)
    y = 220
    L.linea(790, y - 90, 790, y + 130, (255, 255, 255, 170), 5)
    L.linea(1130, y - 90, 1130, y + 130, (255, 255, 255, 170), 5)
    L.flecha(950, y - 60, 800, y - 60, AMARILLO, 10, 32)
    L.flecha(970, y - 60, 1120, y - 60, AMARILLO, 10, 32)
    rotulo(L, 1480, 260, "1,5 m", 130, AMARILLO, rebote(prog(t, dur * 0.45, 0.35)))
    L.texto(1480, 400, "vaivén exagerado", 36, BLANCO, "semibold")


def buena_noticia(L, t, dur, ctx):
    """3: y eso es una buena noticia."""
    v = 40 * math.sin(ctx.T * 3.0)
    torre(L, 560, 830, 740, v)
    L.circulo(1240, 340, 190 * rebote(prog(t, 0.2, 0.4)), relleno=mezcla(FONDO, VERDE, 0.25), borde=VERDE, grosor=12)
    visto(L, 1240, 340, 180, sale(prog(t, 0.45, 0.5)))
    rotulo(L, 1240, 640, "una buena noticia", 72, VERDE, rebote(prog(t, 0.6, 0.35)))


def el_enemigo(L, t, dur, ctx):
    """4: a esa altura lo que amenaza no es el peso: es el viento."""
    m = dur * 0.68
    v = 0 if t < m else 34 + 16 * math.sin(ctx.T * 4)
    if t > m:
        rachas(L, ctx.T, 90, 790, 22, 1500, 190)
    torre(L, 960, 830, 740, v)
    p = rebote(prog(t, dur * 0.42, 0.35))
    rotulo(L, 430, 380, "¿su peso?", 72, GRIS, p)
    cruz(L, 430, 380, 80, prog(t, dur * 0.56, 0.35), ROJO, 20)
    rotulo(L, 1500, 380, "EL VIENTO", 100, CIAN, rebote(prog(t, m, 0.35)))


def el_ritmo(L, t, dur, ctx):
    """5: no solo la fuerza, sino el ritmo."""
    m = dur * 0.72
    n = 30
    for i in range(n):
        x = 240 + i * 50
        f = (ctx.T * 1.1 - i / n * 2) % 1
        g = math.exp(-((f - 0.15) * 7) ** 2)
        h = 30 + 330 * g
        L.caja(x, 460, 26, h, relleno=mezcla(CIAN, AMARILLO, g), radio=13)
    if t < m:
        rotulo(L, 960, 150, "no solo por lo fuerte que sopla", 56, GRIS, rebote(prog(t, 0.3, 0.35)))
    else:
        rotulo(L, 960, 460, "EL RITMO", 170, AMARILLO, rebote(prog(t, m, 0.3)))


def lo_confundieron(L, t, dur, ctx):
    """6-7: no podían parar el viento; lo confundieron."""
    r7 = ctx.rel(7)
    fin = r7 + (dur - r7) * 0.55
    if t < fin:
        rachas(L, ctx.T, 90, 790, 24, 1300, 180)
        figura(L, 1060 - 60 * suave(prog(t, 0.4, r7)), 560, 1.3, -0.16 * suave(prog(t, 0.4, r7)), ctx.T, NARANJA, triste=True)
        L.caja(925 - 60 * suave(prog(t, 0.4, r7)), 470, 30, 330, relleno=ROJO, borde=BLANCO, grosor=5, radio=10)
        rotulo(L, 960, 130, "pararlo: imposible", 66, ROJO, rebote(prog(t, 0.4, 0.35)))
        return
    u = t - fin
    torre(L, 960, 830, 740, 8 * math.sin(ctx.T * 5))
    for i in range(9):
        a = ctx.T * (1.2 + 0.2 * (i % 3)) + i * 0.9
        x, y = 960 + (330 + 60 * (i % 3)) * math.cos(a), 440 + (190 + 40 * (i % 2)) * math.sin(a * 1.3)
        remolino(L, x, y, 52, ctx.T + i, 1 if i % 2 else -1, a=200)
        if i % 3 == 0:
            L.texto(x + 80, y - 40, "?", 80, AMARILLO, "black")
    rotulo(L, 960, 470, "LO CONFUNDIERON", 130, AMARILLO, rebote(prog(u, 0.05, 0.3)))


ESCENAS = [(1, se_mueve, "impacto"), (2, metro_y_medio, "barrido"), (3, buena_noticia, "silbido"), (4, el_enemigo, "barrido"),
           (5, el_ritmo, "barrido"), (6, lo_confundieron, "silbido")]
EFECTOS = [(1, 2.6, "impacto"), (3, 0.5, "toque2"), (4, 3.4, "impacto"), (5, 3.8, "toque2"), (7, 0.9, "impacto")]
SILENCIOS = [(3, 0.3), (7, 0.4)]
MOSTRAR = {"burch": "Burj", "jalifa": "Khalifa"}
CLAVES = {"ochocientos": "amarillo", "mueve": "amarillo", "metro": "amarillo", "medio": "amarillo", "viento": "cian", "ritmo": "amarillo",
          "confundieron": "amarillo", "buena": "amarillo"}
PLANOS = {}
PLANOS_REALES = []

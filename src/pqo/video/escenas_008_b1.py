"""Bloque 1 del vídeo 008: el columpio, los remolinos y por qué una torre recta es peor."""
from __future__ import annotations

import math

from .escenas_005_apertura import cruz
from .escenas_006_apertura import PANEL, PIEL, figura, rotulo
from .escenas_008_apertura import MOSTRAR, VIENTO, desierto, doblez, rachas, remolino, torre, torre_recta
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave


def columpio_(L, x, y, ang, color=CIAN):
    """Columpio con una niña; (x, y) es la barra de arriba y `ang`, el ángulo en radianes."""
    L.linea(x - 330, 800, x - 230, y, (170, 120, 80), 22)
    L.linea(x + 330, 800, x + 230, y, (170, 120, 80), 22)
    L.linea(x - 250, y, x + 250, y, (170, 120, 80), 24)
    R = 470
    c, s = math.cos(ang), math.sin(ang)

    def p(a, b):                                                # b: distancia a la barra; a: a lo ancho
        return x + b * s + a * c, y + b * c - a * s
    for a in (-46, 46):
        L.linea(*p(a, 0), *p(a, R), GRIS, 6)
    L.linea(*p(-66, R), *p(66, R), (200, 80, 70), 20)
    L.linea(*p(0, R - 20), *p(0, R - 130), color, 58)
    L.linea(*p(10, R - 10), *p(78, R - 2), (60, 78, 120), 28)
    L.linea(*p(78, R - 2), *p(92 + 30 * s, R + 74), (60, 78, 120), 24)
    for a in (-46, 46):
        L.linea(*p(a * 0.4, R - 110), *p(a, R - 150), color, 18)
        L.circulo(*p(a, R - 156), 13, relleno=PIEL)
    L.circulo(*p(4, R - 196), 48, relleno=PIEL)
    L.circulo(*p(-4, R - 222), 44, relleno=(90, 56, 40))
    L.circulo(*p(8, R - 188), 41, relleno=PIEL)
    for a in (2, 28):
        L.circulo(*p(a, R - 196), 5.5, relleno=FONDO)
    L.circulo(*p(-52, R - 226), 20, relleno=(90, 56, 40))


def mano(L, x, y, e=1.0):
    L.linea(x - 190 * e, y + 16 * e, x - 40 * e, y, NARANJA, 46 * e)
    L.circulo(x - 12 * e, y, 32 * e, relleno=PIEL)
    for i in range(4):
        L.linea(x + 4 * e, y - 22 * e + i * 14 * e, x + 34 * e, y - 26 * e + i * 16 * e, PIEL, 12 * e)


# --- escenas ---------------------------------------------------------------------
def columpio(L, t, dur, ctx):
    """1-3: un empujón fuerte sube poco; empujoncitos a tiempo, muchísimo."""
    r2, r3 = ctx.rel(2), ctx.rel(3)
    L.caja(960, 1000, 2300, 420, relleno=(62, 120, 78), radio=0)
    w = 3.1
    if t < r3:
        amp = 0.05 if t < r2 + 0.5 else 0.30 * math.exp(-0.16 * (t - r2 - 0.5))
        ang = amp * math.sin((t - r2 - 0.5) * w)
    else:
        u = t - r3
        amp = min(1.05, 0.16 + 0.20 * u)
        ang = amp * math.sin(u * w - math.pi / 2)
    columpio_(L, 960, 220, ang)
    if t < r2:
        rotulo(L, 960, 110, "un columpio", 72, AMARILLO, rebote(prog(t, 0.1, 0.35)))
    elif t < r3:
        q = prog(t, r2 + 0.1, 0.4)
        mano(L, 640 + 190 * math.sin(math.pi * q), 560, 1.4)
        rotulo(L, 960, 110, "1 empujón fuerte: sube un poco", 58, GRIS, rebote(prog(t, r2 + 0.7, 0.35)))
    else:
        u = t - r3
        f = (u * w / math.tau) % 1
        g = math.exp(-((min(f, 1 - f)) * 9) ** 2)
        x = 960 + 470 * math.sin(-amp) - 130
        mano(L, x + 5 + 60 * g, 220 + 470 * math.cos(amp) - 90, 0.9)
        rotulo(L, 960, 110, "empujoncitos en el momento justo", 58, AMARILLO, rebote(prog(u, 0.4, 0.35)))


def el_viento_sabe(L, t, dur, ctx):
    """4: el viento sabe hacer eso con los rascacielos."""
    desierto(L, 840)
    rachas(L, ctx.T, 100, 760, 18, 1200, 190)
    a = 20 + 60 * suave(prog(t, 0.3, dur))
    for i, (x, h) in enumerate(((700, 520), (960, 700), (1230, 600))):
        torre_recta(L, x, 842, h, a * math.sin(ctx.T * 3.1 + 0.2 * i), 96, ((150, 156, 170), (128, 150, 178), (168, 146, 150))[i])


def calle_remolinos(L, t, dur, ctx):
    """5-6: al rodear la torre se sueltan remolinos, primero por un lado y después por el otro (visto desde arriba)."""
    r6 = ctx.rel(6)
    x0, y0 = 520, 440
    L.texto(330, 110, "visto desde arriba", 40, GRIS, "extrabold")
    for i in range(9):                                            # flujo que llega
        y = 160 + i * 70
        f = (ctx.T * 0.9 + i * 0.13) % 1
        L.linea(60 + 260 * f, y, 200 + 260 * f, y, VIENTO + (int(170 * math.sin(math.pi * f)),), 7)
    per, vel = 1.15, 330
    for n in range(-1, int(ctx.T / per) + 1):
        ed = ctx.T - n * per
        x = x0 + 90 + vel * ed
        if ed < 0 or x > 2050:
            continue
        lado = 1 if n % 2 else -1
        remolino(L, x, y0 + lado * 120, 30 + 78 * min(1, ed / 1.2), ctx.T, lado, a=int(255 * min(1, ed * 3)))
    L.circulo(x0, y0, 120, relleno=(120, 130, 150), borde=BLANCO, grosor=8)
    L.texto(x0, y0, "torre", 46, FONDO, "black")
    if t > r6:
        d = (dur - r6) / 4
        k = int((t - r6) / d)
        u = (t - r6) - k * d
        iz = k % 2 == 0
        rotulo(L, 1300, 130 if iz else 760, "izquierda" if iz else "derecha", 84, CIAN if iz else NARANJA, rebote(prog(u, 0, 0.2)))


def tironcitos(L, t, dur, ctx):
    """7: cada remolino da un tironcito; si coincide el ritmo, la torre se columpia."""
    m = dur * 0.35
    w = 3.4
    amp = 14 if t < m else 14 + 130 * suave(prog(t, m, dur * 0.6))
    s = math.sin(ctx.T * w)
    torre_recta(L, 960, 830, 700, amp * s, 110)
    lado = 1 if math.cos(ctx.T * w) > 0 else -1
    f = (ctx.T * w / math.pi) % 1
    for i in range(3):
        remolino(L, 960 + lado * 260 + amp * s, 200 + i * 130, 66 * (0.5 + 0.5 * f), ctx.T, lado, a=int(255 * (1 - f)))
    L.flecha(960 + lado * 90 + amp * s, 170, 960 + lado * 260 + amp * s, 170, AMARILLO, 16, 44)
    if t < m:
        rotulo(L, 420, 420, "un tironcito", 62, AMARILLO, rebote(prog(t, 0.2, 0.35)))
    else:
        rotulo(L, 330, 420, "mismo ritmo", 70, ROJO, rebote(prog(t, m + 0.3, 0.35)))
        rotulo(L, 1540, 420, "se columpia", 70, ROJO, rebote(prog(t, dur * 0.76, 0.35)))


def cable(L, t, dur, ctx):
    """8: es lo que hace zumbar un cable con el viento."""
    desierto(L, 840, (60, 90, 140))
    rachas(L, ctx.T, 160, 560, 14, 1100, 170)
    for x in (300, 1620):
        L.linea(x, 840, x, 200, (110, 80, 60), 34)
        L.linea(x - 90, 260, x + 90, 260, (110, 80, 60), 22)
    for k in range(2):
        ant = None
        for i in range(61):
            q = i / 60
            y = 262 + 60 * k + 110 * 4 * q * (1 - q) + 15 * math.sin(math.pi * 3 * q) * math.sin(ctx.T * 42 + k)
            p = (300 + 1320 * q, y)
            if ant:
                L.linea(*ant, *p, (30, 34, 44), 9)
            ant = p
    for i in range(3):
        f = (ctx.T * 0.7 + i / 3) % 1
        L.texto(760 + 200 * i, 560 - 110 * f, "mmm", 50 + 26 * f, mezcla((160, 130, 118), BLANCO, math.sin(math.pi * f)), "black", literal=True)
    rotulo(L, 960, 720, "el zumbido de los cables", 60, AMARILLO, rebote(prog(t, dur * 0.4, 0.35)))


def todos_a_la_vez(L, t, dur, ctx):
    """9-10: en una torre recta los remolinos coinciden en toda la altura: miles de tirones a la vez."""
    r10 = ctx.rel(10)
    w = 3.2
    s = math.sin(ctx.T * w)
    amp = 30 + 90 * suave(prog(t, r10 - 0.5, 2.0))
    lado = 1 if math.cos(ctx.T * w) > 0 else -1
    f = (ctx.T * w / math.pi) % 1
    torre_recta(L, 960, 840, 760, amp * s, 120)
    for i in range(8):
        h = (i + 0.6) / 8.4
        y, x = 840 - 760 * h, 960 + doblez(h, amp * s)
        remolino(L, x + lado * (150 + 60 * f), y, 40, ctx.T, lado, a=int(255 * (1 - 0.7 * f)))
        if t > r10:
            L.flecha(x + lado * 66, y, x + lado * (66 + 90 + 70 * (1 - f)), y, ROJO, 12, 32)
    if t < r10:
        rotulo(L, 420, 300, "igual de abajo arriba", 54, GRIS, rebote(prog(t, 0.4, 0.35)))
        rotulo(L, 1520, 300, "se ponen de acuerdo", 54, CIAN, rebote(prog(t, r10 * 0.6, 0.35)))
    else:
        rotulo(L, 340, 430, "¡todos a la vez!", 76, ROJO, rebote(prog(t, r10 + 0.5, 0.35)))


def no_basta(L, t, dur, ctx):
    """11: no bastaba con hacerla más dura: había que evitar que el viento encontrara el ritmo."""
    m = dur * 0.46
    for i, (x, s, c, ini) in enumerate(((500, "más dura", GRIS, 0.15), (1420, "sin ritmo", AMARILLO, m))):
        p = rebote(prog(t, ini, 0.4))
        L.caja(x, 430, 780 * p, 600 * p, relleno=PANEL, borde=c, grosor=7, radio=44)
        L.texto(x, 660, s, 76 * p, c, "black")
        if p < 0.95:
            continue
        if i == 0:
            torre_recta(L, x, 600, 400, 0, 130)
            L.caja(x, 400, 190, 420, borde=(150, 160, 176), grosor=18, radio=10)
        else:
            torre(L, x, 600, 410, 6 * math.sin(ctx.T * 5), 1.2)
            for j in range(4):
                remolino(L, x + (-1) ** j * 200, 260 + 90 * j, 36, ctx.T * (0.7 + 0.25 * j), (-1) ** j, a=210)
    cruz(L, 500, 400, 170, prog(t, m * 0.6, 0.45), ROJO, 34)


ESCENAS = [(1, columpio, "impacto"), (4, el_viento_sabe, "silbido"), (5, calle_remolinos, "barrido"), (7, tironcitos, "barrido"),
           (8, cable, "barrido"), (9, todos_a_la_vez, "impacto"), (11, no_basta, "silbido")]
EFECTOS = [(2, 0.3, "impacto"), (3, 0.6, "toque"), (6, 0.1, "toque"), (6, 0.8, "toque2"), (7, 2.4, "impacto"), (10, 0.5, "impacto"),
           (11, 2.6, "toque2")]
SILENCIOS = [(4, 0.3), (11, 0.4)]
MOSTRAR = {**MOSTRAR}
CLAVES = {"columpio": "amarillo", "justo": "amarillo", "viento": "cian", "rascacielos": "cian", "remolinos": "cian", "remolino": "cian",
          "izquierda": "cian", "derecha": "naranja", "ritmo": "amarillo", "columpia": "naranja", "cable": "amarillo", "vez": "naranja"}
PLANOS = {}
PLANOS_REALES = [{"linea": 5, "retraso": 1.2, "dura": 2.3, "archivo": "vortices-canarias.webm", "desde": 0.9,
                  "recorte": "crop=iw*0.5:ih*0.5:iw*0.18:ih*0.40,eq=contrast=1.35:brightness=0.10",
                  "credito": "Remolinos de nubes tras las islas Canarias, vistos por satélite: NOAA / CIRA (dominio público)",
                  "credito_en": "Cloud vortices behind the Canary Islands, seen by satellite: NOAA / CIRA (public domain)"}]

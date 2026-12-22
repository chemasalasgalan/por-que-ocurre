"""Bloque 3 del vídeo 008: por qué creció más de 300 metros, los pilotes y el cierre."""
from __future__ import annotations

import math

from .escenas_002_apertura import iman_herradura
from .escenas_005_apertura import cruz
from .escenas_006_apertura import PANEL, figura, rotulo
from .escenas_008_apertura import ARENA, MOSTRAR, desierto, rachas, remolino, torre
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave

ESC = 740 / 830                                                  # píxeles por metro


def eiffel(L, x, base, alto, color=(190, 140, 96)):
    """Silueta de la torre Eiffel, a trazos."""
    if alto < 10:
        return
    k = alto / 330
    def w(h):
        return (62 * (1 - h) ** 2.3 + 4) * k
    n = 22
    for i in range(n):
        a, b = i / n, (i + 1) / n
        for s in (-1, 1):
            L.linea(x + s * w(a), base - a * alto, x + s * w(b), base - b * alto, color, 7 * k)
        if i % 2 == 0:
            L.linea(x - w(a), base - a * alto, x + w(b), base - b * alto, color, 3 * k)
            L.linea(x + w(a), base - a * alto, x - w(b), base - b * alto, color, 3 * k)
    for h in (0.18, 0.36, 0.86):
        L.linea(x - w(h) - 6 * k, base - h * alto, x + w(h) + 6 * k, base - h * alto, color, 9 * k)


def regla(L, x, base, p=1.0):
    L.linea(x, base, x, base - 740 * p, GRIS, 5)
    for m in range(0, 801, 100):
        if m * ESC <= 740 * p:
            L.linea(x - 16, base - m * ESC, x + 16, base - m * ESC, GRIS, 5)
            if m % 200 == 0 and m:
                L.texto(x - 34, base - m * ESC, f"{m} m", 34, GRIS, "extrabold", "rm")


def crece(L, t, dur, ctx):
    """1-5: el plan eran 518 metros; afinando la forma, acabó creciendo más de 300."""
    r2, r3, r4, r5 = (ctx.rel(n) for n in (2, 3, 4, 5))
    base = 830
    if t < r2:
        rotulo(L, 960, 420, "la sorpresa", 130, AMARILLO, rebote(prog(t, 0.1, 0.35)))
        return
    m = 518 * sale(prog(t, r2, 1.0))
    m += 60 * suave(prog(t, r3 + (r4 - r3) * 0.75, 0.6))
    d = (r5 - r4) / 3
    for i in range(3):
        m += 83.9 * rebote(prog(t, r4 + d * i + 0.05, 0.4))
    regla(L, 560, base, sale(prog(t, r2, 0.8)))
    torre(L, 960, base, max(30, m * ESC), 0, 1.15 * (830 / max(m, 1)) ** 0.25)
    L.linea(700, base - 518 * ESC, 1180, base - 518 * ESC, (255, 92, 92, 220), 6)
    if t < r3:
        rotulo(L, 1480, base - 518 * ESC, "el plan: 518 m", 62, ROJO, rebote(prog(t, r2 + (r3 - r2) * 0.45, 0.35)))
        return
    if t < r5:
        L.texto(1440, 330, f"{int(round(m))} m", 150, AMARILLO, "black")
        if t < r4:
            rotulo(L, 1440, 520, "mejor forma = más altura", 50, CIAN, rebote(prog(t, r3 + 0.8, 0.35)))
        else:
            for i in range(3):
                if t > r4 + d * i:
                    L.texto(1240 + i * 200, 520, "+", 150 * rebote(prog(t, r4 + d * i, 0.3)), VERDE, "black")
        return
    q = sale(prog(t, r5 + (dur - r5) * 0.45, 0.6))
    L.texto(1620, 230, "+310 m", 120, AMARILLO, "black")
    if q > 0:
        eiffel(L, 1290, base - 518 * ESC - 220 * (1 - q), 312 * ESC)
        L.linea(1200, base - 518 * ESC, 1400, base - 518 * ESC, (255, 92, 92, 220), 6)
        rotulo(L, 1560, 480, "una torre Eiffel de más", 46, NARANJA, q)


def suelo_corte(L, sup=300):
    L.caja(960, sup / 2 - 50, 2300, sup + 100, relleno=(92, 142, 186), radio=0)
    for i in range(6):
        L.caja(960, sup + 60 + i * 130, 2300, 132, relleno=mezcla(ARENA, (112, 82, 58), i / 6), radio=0)
    for i in range(60):
        L.circulo((i * 337) % 1920, sup + 40 + (i * i * 53) % 740, 4 + i % 4, relleno=(112, 84, 60, 120))


def pilotes(L, t, dur, ctx):
    """6-7: no llega a la roca dura: casi 200 pilotes de más de 40 metros."""
    r7 = ctx.rel(7)
    sup = 300
    suelo_corte(L, sup)
    torre(L, 960, sup, 900, 0, 1.5)
    if t < r7:
        p = suave(prog(t, r7 * 0.35, r7 * 0.55))
        L.caja(960, 850, 2300, 160, relleno=(84, 80, 88), radio=0)
        L.texto(400, 830, "roca dura", 50, BLANCO, "black")
        L.linea(960, sup, 960, sup + 470 * p, (255, 197, 61, 230), 40)
        rotulo(L, 1460, 560, "¿hasta la roca?", 64, AMARILLO, rebote(prog(t, r7 * 0.4, 0.35)))
        return
    u, d = t - r7, dur - r7
    if u < 0.7:
        rotulo(L, 960, 560, "PUES NO", 150, ROJO, rebote(prog(u, 0, 0.25)))
        return
    L.caja(960, sup + 26, 760, 56, relleno=(190, 188, 182), radio=6)
    n = 25
    for i in range(n):
        p = sale(prog(u, 0.7 + 0.05 * i, 0.5))
        x = 960 + (i - (n - 1) / 2) * 29
        L.linea(x, sup + 50, x, sup + 50 + 400 * p, (206, 204, 198), 14)
    rotulo(L, 360, 480, "casi 200 pilotes", 58, AMARILLO, rebote(prog(u, d * 0.35, 0.35)))
    if u > d * 0.6:
        q = sale(prog(u, d * 0.6, 0.5))
        L.flecha(1400, sup + 60, 1400, sup + 60 + 380 * q, CIAN, 12, 36)
        rotulo(L, 1630, 560, "+40 m", 76, CIAN, rebote(prog(u, d * 0.65, 0.35)))


def rozamiento(L, t, dur, ctx):
    """8: aguantan por rozamiento, como un palo clavado en la arena."""
    sup = 330
    suelo_corte(L, sup)
    L.circulo(1650, 120, 70, relleno=AMARILLO)
    baja = suave(prog(t, 0.1, dur * 0.35))
    y1 = sup + 60 + 380 * baja
    L.linea(960, y1 - 560, 960, y1, (150, 104, 66), 54)
    L.linea(948, y1 - 540, 948, y1 - 20, (180, 130, 86), 10)
    if t > dur * 0.4:
        for i in range(6):
            for s in (-1, 1):
                yy = sup + 70 + i * 62
                f = (ctx.T * 1.3 + i * 0.15) % 1
                L.flecha(960 + s * 58, yy + 26, 960 + s * 58, yy - 22 - 8 * f, AMARILLO, 9, 26)
        rotulo(L, 1430, 560, "la arena lo agarra", 60, AMARILLO, rebote(prog(t, dur * 0.42, 0.35)))
    cruz(L, 960, 840, 46, prog(t, dur * 0.7, 0.35), ROJO, 14)
    rotulo(L, 420, 560, "rozamiento", 72, CIAN, rebote(prog(t, dur * 0.18, 0.35)))


def el_mas_alto(L, t, dur, ctx):
    """9: enero de 2010, el edificio más alto del mundo."""
    L.caja(960, 540, 2300, 1300, relleno=(18, 22, 52), radio=0)
    for i in range(7):                                             # fuegos artificiales
        ed = (ctx.T * 0.8 + i * 0.37) % 1.4
        x, y = 260 + (i * 463) % 1420, 130 + (i * 137) % 260
        c = (AMARILLO, CIAN, NARANJA, VERDE, ROJO)[i % 5]
        for j in range(14):
            a = j * math.tau / 14
            r = 170 * sale(ed / 1.1)
            L.linea(x + r * 0.6 * math.cos(a), y + r * 0.6 * math.sin(a), x + r * math.cos(a), y + r * math.sin(a), c + (int(255 * max(0, 1 - ed / 1.2)),), 7)
    L.caja(960, 1040, 2300, 420, relleno=(36, 36, 60), radio=0)
    for i, (x, h) in enumerate(((420, 300), (600, 350), (1330, 390), (1510, 320))):
        L.caja(x, 832 - h / 2, 110, h, relleno=(70, 76, 110), radio=6)
    torre(L, 960, 832, 760)
    rotulo(L, 400, 130, "enero de 2010", 60, CIAN, rebote(prog(t, 0.1, 0.35)))
    rotulo(L, 960, 640, "el más alto del mundo", 80, AMARILLO, rebote(prog(t, dur * 0.55, 0.35)))


def ventanas(L, t, dur, ctx):
    """10: limpiar sus ventanas lleva entre tres y cuatro meses."""
    L.caja(560, 440, 900, 1000, relleno=(86, 130, 166), radio=0)
    for f in range(7):
        for c in range(6):
            x, y = 190 + c * 150, 20 + f * 140
            limpia = (f * 6 + c) / 42 < prog(t, 0.2, dur * 0.9)
            L.caja(x, y, 130, 120, relleno=(196, 232, 250) if limpia else (108, 138, 158), radio=6)
            if limpia:
                L.linea(x - 30, y + 26, x + 14, y - 30, (255, 255, 255, 170), 8)
    y = 200 + 420 * prog(t, 0.2, dur * 0.9)
    L.linea(520, -20, 520, y - 60, BLANCO, 5)
    L.linea(680, -20, 680, y - 60, BLANCO, 5)
    figura(L, 600, y, 0.95, 0.04 * math.sin(ctx.T * 6), ctx.T, NARANJA)
    L.caja(600, y + 108, 260, 26, relleno=GRIS, radio=6)
    for i in range(4):
        p = rebote(prog(t, 0.4 + dur * 0.13 * i, 0.35))
        x, yy = 1310 + (i % 2) * 300, 290 + (i // 2) * 290
        L.caja(x, yy, 250 * p, 240 * p, relleno=BLANCO, radio=20)
        L.caja(x, yy - 92 * p, 250 * p, 56 * p, relleno=ROJO if i < 3 else NARANJA, radio=16)
        L.texto(x, yy + 30, f"{i + 1}.º mes" if i < 3 else "¿4.º?", 52 * p, FONDO, "black")


def trampa(L, t, dur, ctx):
    """11-12: los escalones no son decoración: son una trampa para el viento."""
    r12 = ctx.rel(12)
    v = 6 * math.sin(ctx.T * 4)
    if t > r12:
        for i in range(7):
            f = (ctx.T * 0.7 + i / 7) % 1
            y = 180 + 85 * i
            L.linea(120 + 620 * f, y, 260 + 620 * f, y, (190, 232, 255, int(220 * math.sin(math.pi * f))), 7)
            remolino(L, 1200 + 90 * (i % 3) + 30 * math.sin(ctx.T * 2 + i), y, 50 - 3 * i, ctx.T * (0.6 + 0.2 * i), (-1) ** i, a=220)
    torre(L, 960, 840, 770, v, 1.3, marca=int(13 * clamp(t / (r12 * 0.7))))
    if t < r12:
        rotulo(L, 1500, 420, "no son decoración", 60, BLANCO, rebote(prog(t, r12 * 0.65, 0.35)))
    else:
        rotulo(L, 960, 470, "UNA TRAMPA PARA EL VIENTO", 92, AMARILLO, rebote(prog(t, r12 + 0.2, 0.3)))


def cierre(L, t, dur, ctx):
    """13: enlaza con el 002."""
    a = sale(prog(t, 0.05, 0.4))
    L.caja(660, 440, 820 * a, 500 * a, relleno=PANEL, borde=CIAN, grosor=5, radio=30)
    iman_herradura(L, 660, 360, 1.0, 0.8 * a)
    L.texto(660, 590, "¿De dónde saca un imán", 44 * a, BLANCO, "black")
    L.texto(660, 645, "su fuerza si no se gasta nunca?", 44 * a, AMARILLO, "black")
    b = rebote(prog(t, 1.4, 0.4))
    L.caja(1450, 440, 440 * b, 130 * b, relleno=ROJO, radio=34)
    L.texto(1450, 440, "Suscríbete", 58 * b, BLANCO, "black")


ESCENAS = [(1, crece, "impacto"), (6, pilotes, "barrido"), (8, rozamiento, "barrido"), (9, el_mas_alto, "impacto"), (10, ventanas, "barrido"),
           (11, trampa, "silbido"), (13, cierre, "barrido")]
EFECTOS = [(2, 1.6, "toque"), (4, 0.1, "toque"), (4, 0.9, "toque"), (4, 1.7, "toque2"), (5, 2.0, "impacto"), (7, 0.05, "impacto"),
           (8, 1.6, "toque"), (9, 2.2, "impacto"), (12, 0.2, "impacto")]
SILENCIOS = [(1, 0.4), (12, 0.4)]
MOSTRAR = {**MOSTRAR}
CLAVES = {"sorpresa": "amarillo", "quinientos": "amarillo", "dieciocho": "amarillo", "mas": "amarillo", "trescientos": "amarillo",
          "eiffel": "naranja", "roca": "naranja", "pilotes": "amarillo", "rozamiento": "cian", "arena": "amarillo", "alto": "amarillo",
          "meses": "cian", "trampa": "amarillo", "viento": "cian", "imanes": "naranja"}
PLANOS = {}
PLANOS_REALES = []

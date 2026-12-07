"""Bloque 2 del vídeo 002: el electrón es un imán, y por qué casi nada es magnético."""
from __future__ import annotations

import math

from .escenas_001 import visto
from .escenas_002_apertura import NORTE, PANEL, PIEL, SUR, electron, iman_barra, titulo
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave

HIERRO = (150, 158, 170)


def flechita(L, x, y, ang, largo, color, grosor=6):
    dx, dy = math.cos(ang) * largo / 2, math.sin(ang) * largo / 2
    L.flecha(x - dx, y - dy, x + dx, y + dy, color, grosor, largo * 0.38)


def rejilla(L, x, y, w, h, cols, filas, angulo, color=lambda i, j: CIAN, largo=None):
    """Rejilla de imanes atómicos; `angulo(i, j)` da la dirección de cada uno."""
    largo = largo or min(w / cols, h / filas) * 0.72
    for j in range(filas):
        for i in range(cols):
            px = x - w / 2 + (i + 0.5) * w / cols
            py = y - h / 2 + (j + 0.5) * h / filas
            flechita(L, px, py, angulo(i, j), largo, color(i, j), max(3, largo * 0.12))


def azar(i, j, semilla=0):
    return ((i * 7919 + j * 104729 + semilla * 31) % 1000) / 1000 * 2 * math.pi


def dominio_de(i, j, n=7, semilla=3):
    """Divide la rejilla en zonas (dominios) con una dirección cada una."""
    cx = [(k * 37 + semilla * 11) % 20 for k in range(n)]
    cy = [(k * 53 + semilla * 7) % 4 for k in range(n)]
    k = min(range(n), key=lambda q: (i - cx[q]) ** 2 + (j - cy[q]) ** 2)
    return k, ((k * 2.3 + semilla) % (2 * math.pi))


COLORES_DOMINIO = [CIAN, AMARILLO, NARANJA, VERDE, (190, 140, 255), (255, 120, 170)]


# --- escenas ---------------------------------------------------------------
def anio_1925(L, t, dur, ctx):
    """1: 1925, Goudsmit y Uhlenbeck: el electrón es un imán."""
    g = rebote(prog(t, 0.05, 0.4))
    L.texto(960, 200, "1925", 150 * g, AMARILLO, "black")
    for k, nombre in enumerate(("Samuel Goudsmit", "George Uhlenbeck")):
        a = sale(prog(t, 0.8 + 0.4 * k, 0.35))
        L.caja(560 + 800 * k, 400, 640, 100, relleno=PANEL, radio=26)
        L.texto(560 + 800 * k, 400, nombre, 48, mezcla(PANEL, BLANCO, a), "extrabold")
    e = sale(prog(t, dur * 0.55, 0.5))
    electron(L, 760, 680, 70, -math.pi / 2, sale(prog(t, dur * 0.4, 0.4)))
    if e > 0:
        L.texto(960, 680, "=", 90 * e, BLANCO, "black")
        iman_barra(L, 1200, 680, 260, 90, -math.pi / 2, e)


def peonza(L, t, dur, ctx):
    """2-3: espín significa giro, pero no gira de verdad."""
    x, y = 640, 520
    ang = ctx.T * 6
    ancho = 150 * abs(math.cos(ang)) + 30
    L.poligono([(x - 160, y - 40), (x + 160, y - 40), (x, y + 200)], mezcla(FONDO, NARANJA, 0.9))
    L.elipse(x, y - 40, 160, 50, relleno=NARANJA)
    L.caja(x, y - 120, 30, 120, relleno=NARANJA, radio=8)
    L.linea(x - ancho, y - 40, x + ancho, y - 40, mezcla(NARANJA, BLANCO, 0.6), 8)
    a = sale(prog(t, 0.3, 0.35))
    L.texto(1380, 360, "espín", 110, mezcla(FONDO, AMARILLO, a), "black")
    L.texto(1380, 470, "= «giro» en inglés", 48, mezcla(FONDO, GRIS, a), "extrabold")
    r3 = ctx.rel(3)
    if t > dur * 0.35:  # tachado: no gira de verdad
        k = sale(prog(t, dur * 0.35, 0.3))
        L.linea(440, 300, 440 + 400 * k, 300 + 460 * k, ROJO, 18)
        L.linea(840, 300, 840 - 400 * k, 300 + 460 * k, ROJO, 18)
    if t > r3:
        L.texto(1380, 680, "Es algo más extraño", 56, mezcla(FONDO, BLANCO, sale(prog(t, r3, 0.35))), "black")


def propiedades(L, t, dur, ctx):
    """4-5: tan básico como su carga; no se le puede quitar."""
    electron(L, 520, 540, 120, -math.pi / 2, sale(prog(t, 0, 0.4)))
    filas = [("masa", 0.2), ("carga eléctrica", 0.6), ("un imán", ctx.rel(5))]
    for i, (s, ini) in enumerate(filas):
        q = sale(prog(t, ini, 0.3))
        y = 360 + i * 160
        if q <= 0:
            L.caja(1300, y, 760, 120, borde=mezcla(FONDO, GRIS, 0.5), grosor=3, radio=30)
            continue
        L.caja(1300 + 40 * (1 - q), y, 760, 120, relleno=PANEL, radio=30,
               borde=AMARILLO if i == 2 else None, grosor=5)
        visto(L, 990 + 40 * (1 - q), y, 56, prog(t, ini + 0.1, 0.3))
        L.texto(1060 + 40 * (1 - q), y, s, 56, mezcla(PANEL, AMARILLO if i == 2 else BLANCO, q), "extrabold", "lm")
    if t > ctx.rel(5) + 1.5:
        L.texto(1300, 840, "y no se le puede quitar", 46, mezcla(FONDO, GRIS, sale(prog(t, ctx.rel(5) + 1.5, 0.4))),
                "extrabold")


def clave(L, t, dur, ctx):
    """6-11: la clave del vídeo: no es un motor encendido, es una propiedad fija."""
    r7, r8, r9, r10, r11 = (ctx.rel(n) for n in (7, 8, 9, 10, 11))
    if t < r10:
        a = sale(prog(t, 0, 0.35))
        L.texto(960, 120, "La clave de todo el vídeo", 72, mezcla(FONDO, AMARILLO, a), "black")
        # izquierda: un motor que gasta (engranaje, calor y depósito que baja)
        b = sale(prog(t, 0.3, 0.4))
        L.caja(500, 560, 700, 620, relleno=PANEL, radio=40, borde=mezcla(PANEL, ROJO, b), grosor=4)
        L.texto(500, 310, "UN MOTOR", 52, mezcla(PANEL, BLANCO, b), "black")
        ang = ctx.T * 3
        for k in range(8):
            q = ang + k * math.pi / 4
            L.linea(500, 520, 500 + 120 * math.cos(q), 520 + 120 * math.sin(q), mezcla(PANEL, GRIS, b), 34)
        L.circulo(500, 520, 90, relleno=mezcla(PANEL, GRIS, b))
        L.circulo(500, 520, 30, relleno=PANEL)
        if t > r8:
            for i in range(10):
                q = (ctx.T * 0.7 + i / 10) % 1
                L.circulo(380 + i * 26, 420 - 150 * q, 8 * (1 - q) + 2, relleno=mezcla(PANEL, NARANJA, 1 - q))
        nivel = 1 - 0.85 * suave(prog(t, r7, max(1.0, r10 - r7)))
        L.caja(500, 790, 400, 50, relleno=mezcla(PANEL, FONDO, 0.5), radio=25)
        L.caja(300 + 200 * nivel, 790, 400 * nivel, 50, relleno=ROJO, radio=25)
        # derecha: el electrón, siempre igual
        c = sale(prog(t, 0.6, 0.4))
        L.caja(1420, 560, 700, 620, relleno=PANEL, radio=40, borde=mezcla(PANEL, VERDE, c), grosor=4)
        L.texto(1420, 310, "UN ELECTRÓN", 52, mezcla(PANEL, BLANCO, c), "black")
        electron(L, 1420, 540, 90, -math.pi / 2, c)
        L.caja(1420, 790, 400, 50, relleno=mezcla(PANEL, VERDE, c), radio=25)
        L.texto(1420, 870, "como su masa", 40, mezcla(FONDO, GRIS, c), "extrabold")
        return
    g = rebote(prog(t, r10, 0.35))
    L.texto(960, 330, "Por eso", 80 * g, BLANCO, "black")
    L.texto(960, 470, "no se gasta", 140 * g, AMARILLO, "black")
    if t > r11:  # una piedra no se cansa de pesar
        p = sale(prog(t, r11, 0.4))
        L.poligono([(800, 760), (870, 680), (980, 670), (1080, 720), (1100, 800), (840, 820)], mezcla(FONDO, GRIS, p))
        L.flecha(950, 840, 950, 840 + 50 * p, ROJO, 10, 26)
        L.texto(1340, 740, "una piedra no se", 40, mezcla(FONDO, BLANCO, p), "extrabold", "lm")
        L.texto(1340, 790, "cansa de pesar", 40, mezcla(FONDO, BLANCO, p), "extrabold", "lm")


def no_pega(L, t, dur, ctx):
    """12-13: entonces, ¿por qué no es todo magnético?"""
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 140, "¿Por qué no es todo magnético?", 70, mezcla(FONDO, BLANCO, a), "black")
    r13 = ctx.rel(13)
    cosas = [("cuchara de madera", 0.0), ("lata de aluminio", 0.9), ("tú", 1.8)]
    for i, (s, d) in enumerate(cosas):
        p = rebote(prog(t, 0.3 + 0.3 * i, 0.35))
        q = rebote(prog(t, r13 + d, 0.35))
        x = 400 + i * 560
        if p <= 0:
            continue
        if i == 0:
            L.elipse(x, 440, 50 * p, 70 * p, relleno=(170, 120, 70))
            L.caja(x, 600, 26 * p, 220 * p, relleno=(170, 120, 70), radio=10)
        elif i == 1:
            L.caja(x, 520, 150 * p, 250 * p, relleno=(200, 206, 214), radio=20)
            L.caja(x, 520, 150 * p, 90 * p, relleno=ROJO, radio=6)
        else:
            L.circulo(x, 410, 70 * p, relleno=PIEL)
            L.caja(x, 590, 170 * p, 230 * p, relleno=NARANJA, radio=60)
        L.texto(x, 790, s, 46, mezcla(FONDO, BLANCO, p), "extrabold")
        if q > 0:
            iman_barra(L, x, 260, 200, 70, 0, q)
            L.texto(x, 340, "✗", 70 * q, ROJO, "black", literal=True)


def parejas(L, t, dur, ctx):
    """14-18: los electrones van en parejas opuestas y se anulan."""
    r15, r16, r17, r18 = (ctx.rel(n) for n in (15, 16, 17, 18))
    if t < r17:
        a = sale(prog(t, 0, 0.35))
        L.texto(960, 140, "Electrones en pareja", 70, mezcla(FONDO, BLANCO, a), "black")
        junta = sale(prog(t, 0.4, 0.8))
        electron(L, 960 - 120 - 200 * (1 - junta), 520, 80, -math.pi / 2, a)
        electron(L, 960 + 120 + 200 * (1 - junta), 520, 80, math.pi / 2, sale(prog(t, r15, 0.4)) if t > r15 else 0.4)
        if t > r16:
            g = rebote(prog(t, r16, 0.35))
            L.caja(960, 800, 640 * g, 130 * g, relleno=PANEL, borde=CIAN, grosor=4, radio=30)
            L.texto(960, 800, "↑ + ↓ = 0", 80 * g, CIAN, "black", literal=True)
        return
    # tu cuerpo: muchísimas parejas, todo anulado
    b = sale(prog(t, r17, 0.4))
    n = int(120 * b)
    for i in range(n):
        x = 220 + (i % 15) * 105
        y = 280 + (i // 15) * 75
        electron(L, x - 18, y, 14, -math.pi / 2, 0.7)
        electron(L, x + 18, y, 14, math.pi / 2, 0.7)
    L.texto(960, 160, "billones de billones de imanes", 56, mezcla(FONDO, AMARILLO, b), "black")
    if t > r18:
        g = rebote(prog(t, r18, 0.35))
        L.caja(960, 600, 700 * g, 170 * g, relleno=FONDO, borde=BLANCO, grosor=5, radio=30)
        L.texto(960, 600, "Desde fuera: nada", 70 * g, BLANCO, "black")


def desparejados(L, t, dur, ctx):
    """19-22: electrones sueltos, pero cada átomo a su aire: suman cero."""
    r20, r21, r22 = (ctx.rel(n) for n in (20, 21, 22))
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 140, "Hacen falta electrones sueltos", 66, mezcla(FONDO, BLANCO, a), "black")
    if t < r21:
        electron(L, 960, 520, 110, -math.pi / 2, sale(prog(t, 0.4, 0.4)))
        if t > r20:
            L.texto(960, 800, "Pero no basta", 70, mezcla(FONDO, NARANJA, sale(prog(t, r20, 0.35))), "black")
        return
    b = sale(prog(t, r21, 0.5))
    rejilla(L, 960, 540, 1500, 600, 12, 6, lambda i, j: azar(i, j) + 0.3 * math.sin(ctx.T + i),
            lambda i, j: mezcla(FONDO, CIAN, b), 70)
    if t > r22:
        g = rebote(prog(t, r22 + 0.6, 0.35))
        L.caja(960, 540, 560 * g, 170 * g, relleno=FONDO, borde=AMARILLO, grosor=5, radio=30)
        L.texto(960, 540, "Suman 0", 90 * g, AMARILLO, "black")


def estadio(L, t, dur, ctx):
    """23-28: en el hierro se ponen de acuerdo, como un estadio que se levanta."""
    r23, r24, r25, r26, r27, r28 = (ctx.rel(n) for n in (23, 24, 25, 26, 27, 28))
    simbolos = [("Fe", "hierro"), ("Co", "cobalto"), ("Ni", "níquel")]
    if t < r24:
        for k, (s, nom) in enumerate(simbolos):
            p = rebote(prog(t, 0.2 + 0.5 * k, 0.35))
            L.caja(520 + 440 * k, 500, 300 * p, 300 * p, relleno=PANEL, borde=AMARILLO, grosor=5, radio=30)
            L.texto(520 + 440 * k, 480, s, 120 * p, AMARILLO, "black", literal=True)
            L.texto(520 + 440 * k, 600, nom, 40 * p, BLANCO, "extrabold")
        L.texto(960, 160, "Se ponen de acuerdo", 70, BLANCO, "black")
        return
    # la ola de alineación avanza de izquierda a derecha
    frente = 1700 * suave(prog(t, r25, max(1.2, r27 - r25)))

    def ang(i, j):
        x = 210 + i * 100
        alin = clamp((frente - x) / 200)
        return azar(i, j, 2) * (1 - alin) + (-math.pi / 2) * alin

    rejilla(L, 960, 560, 1600, 600, 16, 6, ang, lambda i, j: mezcla(CIAN, AMARILLO, clamp((frente - 210 - i * 100) / 200)), 70)
    a = sale(prog(t, r24, 0.35))
    L.texto(960, 150, "Cada átomo copia al vecino", 64, mezcla(FONDO, BLANCO, a), "black")
    if t > r26:
        L.texto(960, 900 - 10, "como un estadio que se pone de pie", 42, mezcla(FONDO, GRIS, sale(prog(t, r26, 0.4))),
                "extrabold")
    if t > r27:
        g = rebote(prog(t, r27, 0.35))
        L.caja(960, 260, 760 * g, 110 * g, relleno=PANEL, borde=AMARILLO, grosor=4, radio=30)
        L.texto(960, 260, "dominio magnético", 56 * g, AMARILLO, "black")
    if t > r28:
        L.texto(1600, 150, "Pierre Weiss, 1906", 40, mezcla(FONDO, CIAN, sale(prog(t, r28, 0.4))), "extrabold")


def clavo_dominios(L, t, dur, ctx):
    """29-34: un clavo normal: muchos dominios, cada uno a su aire."""
    r30, r31, r32, r33, r34 = (ctx.rel(n) for n in (30, 31, 32, 33, 34))
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 140, "¿Por qué un clavo no es un imán?", 66, mezcla(FONDO, BLANCO, a), "black")
    # clavo grande, horizontal
    L.caja(900, 540, 1300, 240, relleno=HIERRO, radio=20)
    L.poligono([(1550, 420), (1780, 540), (1550, 660)], HIERRO)
    L.caja(240, 540, 40, 380, relleno=HIERRO, radio=10)
    z = sale(prog(t, r31, 0.6))
    if z > 0:
        def info(i, j):
            return dominio_de(i, j)

        def color(i, j):
            k, _ = info(i, j)
            return mezcla(HIERRO, COLORES_DOMINIO[k % len(COLORES_DOMINIO)], z)

        rejilla(L, 900, 540, 1260, 220, 20, 4, lambda i, j: info(i, j)[1], color, 46)
    if t > r32:
        L.texto(540, 760, "dentro: orden", 46, mezcla(FONDO, VERDE, sale(prog(t, r32, 0.3))), "black")
    if t > r33:
        L.texto(1260, 760, "entre ellos: desorden", 46, mezcla(FONDO, NARANJA, sale(prog(t, r33, 0.3))), "black")
    if t > r34:
        g = rebote(prog(t, r34, 0.35))
        L.caja(960, 300, 520 * g, 110 * g, relleno=FONDO, borde=AMARILLO, grosor=4, radio=30)
        L.texto(960, 300, "Total: 0", 64 * g, AMARILLO, "black")


def iman_llega(L, t, dur, ctx):
    """35-41: el imán alinea los dominios del clavo, el clavo salta; al retirarlo, vuelve el desorden."""
    r36, r37, r38, r39, r40, r41 = (ctx.rel(n) for n in (36, 37, 38, 39, 40, 41))
    llega = sale(prog(t, 0.2, 0.8))
    se_va = sale(prog(t, r40, 0.8))
    mx = 1900 - 300 * llega + 400 * se_va
    iman_barra(L, mx, 540, 300, 110, math.pi)  # el norte mira hacia el clavo
    alin = suave(prog(t, 0.6, max(1.0, r37 - 0.6))) * (1 - suave(prog(t, r40 + 0.3, max(0.8, r41 - r40))))
    salto = sale(prog(t, r39, 0.35)) * (1 - se_va)
    dx = 180 * salto

    def ang(i, j):
        k, a0 = dominio_de(i, j)
        return a0 * (1 - alin) + math.pi * alin  # el norte del imán induce un sur en la punta del clavo

    def color(i, j):
        k, _ = dominio_de(i, j)
        return mezcla(COLORES_DOMINIO[k % len(COLORES_DOMINIO)], AMARILLO, alin)

    L.caja(800 + dx, 540, 1100, 200, relleno=HIERRO, radio=18)
    L.poligono([(1350 + dx, 440), (1540 + dx, 540), (1350 + dx, 640)], HIERRO)
    rejilla(L, 800 + dx, 540, 1060, 180, 17, 3, ang, color, 44)
    if t > r37:
        p = sale(prog(t, r37, 0.35)) * (1 - se_va)
        L.texto(1450 + dx, 380, "S", 70 * p, SUR, "black", literal=True)
        L.texto(800, 770, "imán temporal", 50, mezcla(FONDO, AMARILLO, p), "black")
    if t > r38 and t < r40:
        L.texto(960, 170, "Polos opuestos se atraen", 64, mezcla(FONDO, BLANCO, sale(prog(t, r38, 0.35))), "black")
    if t > r41:
        L.texto(960, 170, "Se acabó el efecto", 64, mezcla(FONDO, NARANJA, sale(prog(t, r41, 0.35))), "black")


def permanente(L, t, dur, ctx):
    """42-48: el imán permanente: dominios atrapados. Resumen."""
    r43, r44, r45, r46, r47, r48 = (ctx.rel(n) for n in (43, 44, 45, 46, 47, 48))
    if t < r45:
        a = sale(prog(t, 0, 0.35))
        L.texto(960, 140, "Un imán permanente", 74, mezcla(FONDO, AMARILLO, a), "black")
        L.caja(960, 520, 1300, 300, relleno=mezcla(NORTE, FONDO, 0.55), radio=24)
        tiembla = 0.12 * math.sin(ctx.T * 9)
        rejilla(L, 960, 520, 1260, 260, 18, 4, lambda i, j: tiembla * math.sin(i + j), lambda i, j: AMARILLO, 52)
        if t > r43:
            k = sale(prog(t, r43, 0.4))
            for x in range(320, 1640, 120):  # barrotes: atrapados
                L.linea(x, 360, x, 360 + 320 * k, mezcla(FONDO, GRIS, 0.8), 6)
            L.texto(960, 760, "atrapados en su posición", 48, mezcla(FONDO, BLANCO, k), "extrabold")
        if t > r44:
            L.texto(960, 850, "en el fondo del cuenco", 42, mezcla(FONDO, CIAN, sale(prog(t, r44, 0.35))), "extrabold")
        return
    a = sale(prog(t, r45, 0.35))
    L.texto(960, 130, "La respuesta completa", 70, mezcla(FONDO, AMARILLO, a), "black")
    pasos = [(r46, "Electrones: imanes por naturaleza", CIAN), (r46 + 3.0, "Ordenados en dominios", AMARILLO),
             (r46 + 6.0, "Atrapados en esa formación", NARANJA), (r47, "Mientras no se desordenen, funciona", VERDE)]
    for i, (ini, s, c) in enumerate(pasos):
        p = sale(prog(t, ini, 0.35))
        y = 300 + i * 140
        if p <= 0:
            L.caja(960, y, 1300, 108, borde=mezcla(FONDO, c, 0.35), grosor=3, radio=30)
            continue
        L.caja(960 + 60 * (1 - p), y, 1300, 108, relleno=PANEL, borde=c, grosor=4, radio=30)
        L.texto(960 + 60 * (1 - p), y, s, 50, mezcla(PANEL, BLANCO, p), "extrabold")
    if t > r48:
        g = rebote(prog(t, r48, 0.35))
        L.texto(960, 870, "Y desordenarlos no es fácil", 50 * g, AMARILLO, "black")


ESCENAS = [(1, anio_1925, "impacto"), (2, peonza, "barrido"), (4, propiedades, "barrido"), (6, clave, "impacto"),
           (12, no_pega, "barrido"), (14, parejas, "barrido"), (19, desparejados, "barrido"), (23, estadio, "barrido"),
           (29, clavo_dominios, "barrido"), (35, iman_llega, "barrido"), (42, permanente, "barrido")]

EFECTOS = [(10, 0.0, "impacto"), (16, 0.0, "toque"), (18, 0.0, "toque2"), (22, 0.4, "toque"), (27, 0.0, "toque2"),
           (34, 0.0, "toque"), (39, 0.0, "impacto"), (41, 0.0, "toque2"), (47, 0.0, "toque")]

SILENCIOS = [(6, 0.6), (10, 0.5)]

MOSTRAR = {"jaudsmit": "Goudsmit", "ulenbek": "Uhlenbeck", "vais": "Weiss"}

CLAVES = {"electron": "cian", "electrones": "cian", "iman": "amarillo", "imanes": "amarillo", "espin": "amarillo",
          "gasta": "amarillo", "parejas": "cian", "anulan": "naranja", "cero": "naranja", "hierro": "amarillo",
          "dominios": "amarillo", "estadio": "naranja", "clavo": "naranja", "desorden": "naranja",
          "atrapados": "amarillo", "permanente": "amarillo"}

# cambios de plano dentro de las escenas largas (línea: zoom, centro x, centro y)
PLANOS = {26: (1.12, 960, 560), 38: (1.1, 900, 560), 44: (1.12, 960, 520)}

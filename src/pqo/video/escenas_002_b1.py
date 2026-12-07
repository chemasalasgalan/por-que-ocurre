"""Bloque 1 del vídeo 002: fuerza no es lo mismo que energía."""
from __future__ import annotations

import math

from .escenas_001 import visto
from .escenas_002_apertura import (NORTE, PANEL, PIEL, bateria, foto, iman_barra, iman_nevera, nevera, titulo)
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave

MADERA = (150, 100, 60)
LIBRO = (90, 120, 200)


def mesa(L, x, y, e=1.0):
    L.caja(x, y, 560 * e, 40 * e, relleno=MADERA, radio=10)
    L.caja(x - 230 * e, y + 150 * e, 34 * e, 270 * e, relleno=mezcla(MADERA, FONDO, 0.2), radio=8)
    L.caja(x + 230 * e, y + 150 * e, 34 * e, 270 * e, relleno=mezcla(MADERA, FONDO, 0.2), radio=8)


def libro(L, x, y, e=1.0):
    L.caja(x, y, 220 * e, 60 * e, relleno=LIBRO, radio=8)
    L.caja(x + 8 * e, y - 4 * e, 200 * e, 40 * e, relleno=(232, 228, 214), radio=4)
    L.caja(x, y + 18 * e, 220 * e, 24 * e, relleno=LIBRO, radio=6)


def mesa_libro(L, t, dur, ctx):
    """1-4: la mesa sostiene el libro día y noche."""
    mesa(L, 700, 640)
    caer = rebote(prog(t, 0.2, 0.4))
    libro(L, 700, 590 - 300 * (1 - caer) if caer > 0 else -200)
    r2, r3, r4 = ctx.rel(2), ctx.rel(3), ctx.rel(4)
    a = sale(prog(t, r2 + 0.3, 0.4))
    if a > 0:
        L.flecha(620, 560, 620, 560 - 200 * a, VERDE, 12, 36)
        L.texto(540, 420, "mesa", 40, mezcla(FONDO, VERDE, a), "extrabold")
        L.flecha(780, 620, 780, 620 + 200 * a, ROJO, 12, 36)
        L.texto(930, 760, "gravedad", 40, mezcla(FONDO, ROJO, a), "extrabold")
        L.texto(700, 260, "=", 120 * a, BLANCO, "black")
    if t > r3:  # el sol y la luna dan vueltas: pasan los días
        ang = (t - r3) * 2.2
        sx, sy = 1450 + 260 * math.cos(ang), 450 + 200 * math.sin(ang)
        mx, my = 1450 - 260 * math.cos(ang), 450 - 200 * math.sin(ang)
        L.circulo(sx, sy, 50, relleno=AMARILLO)
        L.circulo(mx, my, 40, relleno=(220, 226, 236))
        L.circulo(mx + 16, my - 10, 34, relleno=FONDO)
        L.texto(1450, 450, f"{int((t - r3) * 600):,} días".replace(",", "."), 44, GRIS, "extrabold")
    if t > r4:
        g = rebote(prog(t, r4, 0.35))
        L.texto(1450, 820, "¿Y la energía?", 76 * g, AMARILLO, "black")


def no_gasta(L, t, dur, ctx):
    """5-6: la mesa no gasta nada; hace fuerza pero no mueve nada."""
    mesa(L, 520, 620, 0.85)
    libro(L, 520, 578, 0.85)
    bateria(L, 520, 300, 1.0, VERDE, sale(prog(t, 0.1, 0.4)))
    r6 = ctx.rel(6)
    filas = [("Hace fuerza", True, r6), ("Mueve algo", False, r6 + max(0.6, (dur - r6) * 0.5))]
    for i, (s, si, ini) in enumerate(filas):
        q = sale(prog(t, ini, 0.3))
        y = 420 + i * 170
        if q <= 0:
            L.caja(1360, y, 720, 130, borde=mezcla(FONDO, GRIS, 0.5), grosor=3, radio=30)
            continue
        L.caja(1360, y, 720, 130, relleno=PANEL, radio=30)
        L.texto(1110, y, s, 58, mezcla(PANEL, BLANCO, q), "extrabold", "lm")
        if si:
            visto(L, 1600, y, 70, prog(t, ini + 0.1, 0.3))
        else:
            k = sale(prog(t, ini + 0.1, 0.3))
            L.linea(1570, y - 34 * k, 1640, y + 34 * k, ROJO, 14)
            L.linea(1640, y - 34 * k, 1570, y + 34 * k, ROJO, 14)
    a = sale(prog(t, 0.05, 0.35))
    L.texto(960, 120, "La mesa no gasta nada", 72, mezcla(FONDO, BLANCO, a), "black")


def formula(L, t, dur, ctx):
    """7-9: trabajo = fuerza × distancia; si la distancia es cero, cero."""
    r8, r9 = ctx.rel(8), ctx.rel(9)
    a = sale(prog(t, 0.1, 0.4))
    L.texto(960, 200, "La energía se gasta cuando una fuerza mueve algo", 52, mezcla(FONDO, BLANCO, a), "extrabold")
    piezas = [("TRABAJO", AMARILLO, 400), ("=", BLANCO, 660), ("FUERZA", CIAN, 900), ("×", BLANCO, 1140),
              ("DISTANCIA", NARANJA, 1460)]
    for i, (s, c, x) in enumerate(piezas):
        p = rebote(prog(t, r8 + 0.3 + 0.25 * i, 0.35))
        if p > 0:
            L.texto(x, 480, s, 78 * p, c, "black")
    if t > r9:
        z = rebote(prog(t, r9 + 0.2, 0.35))
        L.caja(1460, 640, 200 * z, 150 * z, relleno=PANEL, borde=NARANJA, grosor=5, radio=24)
        L.texto(1460, 640, "0", 110 * z, NARANJA, "black")
        w = rebote(prog(t, r9 + 1.0, 0.35))
        L.caja(400, 640, 200 * w, 150 * w, relleno=PANEL, borde=AMARILLO, grosor=5, radio=24)
        L.texto(400, 640, "0", 110 * w, AMARILLO, "black")
        L.texto(930, 640, "por grande que sea", 40, mezcla(FONDO, GRIS, w), "extrabold")


def musculo(L, t, dur, ctx):
    """10-14: el músculo trabaja por dentro: fibras que se contraen sin parar y calor."""
    r11, r12, r13, r14 = (ctx.rel(n) for n in (11, 12, 13, 14))
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 120, "¿Por qué se cansa tu brazo?", 72, mezcla(FONDO, BLANCO, a), "black")
    # el músculo, aumentado: un huso de fibras
    cx, cy = 760, 560
    zoom = sale(prog(t, r12 - 0.2, 0.6))
    L.elipse(cx, cy, 520, 200 + 30 * zoom, relleno=mezcla(FONDO, (200, 90, 90), 0.35 + 0.4 * zoom))
    for k in range(9):
        y = cy - 160 + k * 40
        fase = ctx.T * (9 + k % 3 * 3) + k
        enc = 0.5 + 0.5 * math.sin(fase) if t > r12 else 0.0
        largo = (430 - abs(k - 4) * 40) * (1 - 0.18 * enc)
        L.linea(cx - largo, y, cx + largo, y, mezcla((230, 120, 120), AMARILLO, enc * zoom), 14)
    if t > r13:  # calor que se escapa
        for i in range(16):
            q = (ctx.T * 0.6 + i / 16) % 1
            x = cx - 420 + (i * 59) % 840
            L.circulo(x + 20 * math.sin(q * 9 + i), cy - 230 - 260 * q, 12 * (1 - q) + 2,
                      relleno=mezcla(FONDO, NARANJA, 0.8 * (1 - q)))
        L.texto(1560, 420, "energía", 52, NARANJA, "black")
        L.texto(1560, 490, "→ calor", 52, NARANJA, "black")
    if t > r11:
        b = sale(prog(t, r11, 0.35))
        L.caja(1560, 700, 560, 120, relleno=PANEL, radio=30)
        L.texto(1560, 700, "Un músculo no es una mesa", 40, mezcla(PANEL, BLANCO, b), "extrabold")
    if t > r14:
        c = rebote(prog(t, r14, 0.35))
        L.texto(1560, 830, "Mucho trabajo por dentro", 44 * c, AMARILLO, "black")


def como_mesa(L, t, dur, ctx):
    """15-17: el imán se parece a la mesa, no al brazo."""
    r16, r17 = ctx.rel(16), ctx.rel(17)
    a = sale(prog(t, 0, 0.35))
    L.caja(500, 540, 720, 620, relleno=PANEL, radio=40)
    mesa(L, 500, 560, 0.7)
    libro(L, 500, 528, 0.7)
    L.texto(500, 300, "LA MESA", 56, mezcla(PANEL, BLANCO, a), "black")
    b = sale(prog(t, 0.6, 0.35))
    L.caja(1420, 540, 720, 620, relleno=PANEL, radio=40, borde=mezcla(PANEL, AMARILLO, b), grosor=5)
    nevera(L, 1420, 600, 0.5)
    foto(L, 1440, 540, 0.0, 0.6)
    iman_nevera(L, 1440, 485, 0.7)
    L.texto(1420, 300, "EL IMÁN", 56, mezcla(PANEL, BLANCO, b), "black")
    if t > r16:
        c = sale(prog(t, r16, 0.35))
        for x in (500, 1420):
            L.texto(x, 790, "se mueve: 0 cm", 44, mezcla(FONDO, CIAN, c), "extrabold")
    if t > r17:
        g = rebote(prog(t, r17 + 0.4, 0.35))
        L.caja(960, 160, 900 * g, 120 * g, relleno=VERDE, radio=30)
        L.texto(960, 160, "Energía gastada: 0", 64 * g, FONDO, "black")


def clac(L, t, dur, ctx):
    """18-22: la energía aparece al moverlo: el clac al pegarlo y el tirón al despegarlo."""
    r20, r21, r22 = ctx.rel(20), ctx.rel(21), ctx.rel(22)
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 110, "¿Cuándo hay energía?", 68, mezcla(FONDO, BLANCO, a), "black")
    nevera(L, 560, 600, 0.95)
    # el imán se acerca, acelera al final y choca
    acerca = prog(t, r20, max(0.8, r21 - r20 - 0.2))
    x = 1500 - 680 * acerca ** 3
    if t > r22:  # se despega tirando hacia la derecha
        x = 820 + 500 * sale(prog(t, r22 + 0.5, 1.2))
    iman_barra(L, x + 130, 520, 260, 90)
    if t > r22:
        L.linea(x + 260, 520, x + 420, 520, PIEL, 50)
        L.circulo(x + 270, 520, 46, relleno=PIEL)
        L.flecha(x + 330, 400, x + 480, 400, AMARILLO, 12, 36)
        L.texto(x + 400, 340, "tu energía", 44, AMARILLO, "black")
    choque = r20 + max(0.8, r21 - r20 - 0.2)
    if choque < t < r22 + 0.5:
        q = prog(t, choque, 0.6)
        g = rebote(prog(t, choque, 0.25))
        L.texto(1060, 330, "¡CLAC!", 110 * g, AMARILLO, "black")
        for k in range(3):
            rr = 80 + 160 * ((q + k / 3) % 1)
            L.circulo(830, 520, rr, borde=mezcla(AMARILLO, FONDO, (q + k / 3) % 1), grosor=5)
    if r21 < t < r22 + 0.5:
        b = sale(prog(t, r21, 0.35))
        L.texto(1480, 720, "sonido + calor", 56, mezcla(FONDO, NARANJA, b), "black")


def cuenco(L, t, dur, ctx):
    """23-28: una canica en el fondo de un cuenco."""
    r24, r25, r26, r27, r28 = (ctx.rel(n) for n in (24, 25, 26, 27, 28))
    cx, cy, R = 960, 380, 520
    # cuenco: arco inferior
    prev = None
    for i in range(61):
        ang = math.pi * (0.12 + 0.76 * i / 60)
        px, py = cx + R * math.cos(ang), cy + R * math.sin(ang)
        if prev:
            L.linea(prev[0], prev[1], px, py, mezcla(FONDO, CIAN, 0.8), 12)
        prev = (px, py)
    # la canica cae, oscila y se queda; al final alguien la saca
    if t < r24:
        ang = math.pi * 0.2
    elif t < r27:
        q = t - r24
        ang = math.pi / 2 + (math.pi * 0.3) * math.exp(-q * 0.9) * math.cos(q * 4.2)
    else:
        ang = math.pi / 2 - (math.pi * 0.32) * sale(prog(t, r27 + 0.2, 1.2))
    bx, by = cx + (R - 46) * math.cos(ang), cy + (R - 46) * math.sin(ang)
    L.circulo(bx, by, 46, relleno=NORTE)
    L.circulo(bx - 14, by - 14, 12, relleno=mezcla(NORTE, BLANCO, 0.6))
    etiquetas = [(r25, "Caer: libera energía", NARANJA, 230), (r26, "Quedarse: gratis", VERDE, 320),
                 (r27, "Sacarla: cuesta", ROJO, 410)]
    for ini, s, c, y in etiquetas:
        p = sale(prog(t, ini, 0.3))
        if p > 0:
            L.texto(330 + 40 * (1 - p), y, s, 46, mezcla(FONDO, c, p), "black", "lm")
    if t > r28:
        g = rebote(prog(t, r28, 0.35))
        L.caja(1560, 300, 560 * g, 130 * g, relleno=PANEL, borde=AMARILLO, grosor=4, radio=30)
        L.texto(1560, 300, "El sitio más cómodo", 46 * g, AMARILLO, "black")


def mitad(L, t, dur, ctx):
    """29-33: medio misterio resuelto; el clavo sí, la madera no."""
    r30, r31, r32, r33 = (ctx.rel(n) for n in (30, 31, 32, 33))
    if t < r31:
        p = suave(prog(t, 0.2, 0.8))
        L.circulo(960, 520, 230, borde=GRIS, grosor=8)
        if p > 0:  # media luna rellena
            pts = [(960, 520)] + [(960 + 230 * math.cos(-math.pi / 2 + math.pi * p * k / 30),
                                   520 + 230 * math.sin(-math.pi / 2 + math.pi * p * k / 30)) for k in range(31)]
            L.poligono(pts, VERDE)
        L.texto(960, 860, "Sujetar no gasta", 70, mezcla(FONDO, VERDE, sale(prog(t, r30, 0.35))), "black")
        L.texto(960, 160, "Medio misterio resuelto", 70, BLANCO, "black")
        return
    a = sale(prog(t, r31, 0.35))
    L.texto(960, 140, "¿Qué crea la atracción?", 76, mezcla(FONDO, AMARILLO, a), "black")
    iman_barra(L, 960, 380, 340, 100, math.pi / 2)
    tira = sale(prog(t, r32 + 0.4, 0.6))
    # clavo: salta hacia el imán
    cx, cy = 640, 700 - 200 * tira
    L.linea(cx, cy - 90, cx, cy + 90, (190, 196, 205), 16)
    L.caja(cx, cy - 92, 60, 14, relleno=(190, 196, 205), radio=4)
    L.texto(640, 840, "clavo", 44, BLANCO, "extrabold")
    # madera: se queda
    L.caja(1280, 720, 220, 80, relleno=MADERA, radio=10)
    L.texto(1280, 840, "madera", 44, BLANCO, "extrabold")
    if t > r33:
        z = suave(prog(t, r33, dur - r33))
        L.circulo(960, 560, 40 + 900 * z, borde=mezcla(CIAN, FONDO, z), grosor=6)
        L.texto(960, 560, "átomo", 60 * (0.5 + z), mezcla(FONDO, CIAN, sale(prog(t, r33, 0.3))), "black")


ESCENAS = [(1, mesa_libro, "barrido"), (5, no_gasta, "barrido"), (7, formula, "barrido"), (10, musculo, "barrido"),
           (15, como_mesa, "barrido"), (18, clac, "barrido"), (23, cuenco, "barrido"), (29, mitad, "barrido")]

EFECTOS = [(9, 0.4, "toque"), (21, -0.2, "impacto"), (17, 0.4, "toque2"), (25, 0.0, "toque"), (26, 0.0, "toque2"), (27, 0.0, "toque"),
           (33, 0.0, "silbido")]

SILENCIOS = [(30, 0.5)]

CLAVES = {"energia": "amarillo", "trabajo": "amarillo", "fuerza": "cian", "distancia": "naranja", "cero": "naranja",
          "musculo": "naranja", "calor": "naranja", "iman": "amarillo", "mesa": "cian", "clac": "amarillo",
          "canica": "cian", "cuenco": "cian", "atomo": "cian", "gasta": "amarillo"}

# cambios de plano dentro de las escenas largas (línea: zoom, centro x, centro y)
PLANOS = {13: (1.15, 760, 560)}

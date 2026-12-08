"""Escenas de la apertura del vídeo 002: ¿de dónde saca un imán su fuerza?

Mismo contrato que en el 001: cada escena es `f(L, t, dur, ctx)` y `ctx.rel(n)`
da el inicio de la línea `n` de la narración respecto al inicio de la escena.
Las piezas de dibujo de este archivo (imán, nevera, rana, electrón...) las
reutilizan los demás bloques del vídeo.
"""
from __future__ import annotations

import math

from .escenas_001 import globo, visto
from .lienzo import (AMARILLO, AZUL_OSCURO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, Lienzo, clamp,
                     mezcla, prog, rebote, sale, suave)

PANEL = (22, 28, 38)
NORTE = (235, 72, 72)      # polo norte de los imanes: rojo
SUR = (70, 140, 235)       # polo sur: azul
METAL = (176, 186, 198)
PIEL = (240, 205, 170)
RANA = (96, 196, 92)
NEVERA = (214, 220, 228)


# --- piezas reutilizables ------------------------------------------------
def iman_barra(L: Lienzo, x, y, largo=260, grueso=90, ang=0.0, e=1.0, letras=True):
    """Imán de barra: mitad norte (roja) y mitad sur (azul), girado `ang` radianes."""
    largo, grueso = largo * e, grueso * e
    if largo < 4:
        return
    c, s = math.cos(ang), math.sin(ang)

    def p(u, v):
        return (x + u * c - v * s, y + u * s + v * c)

    L.poligono([p(-largo / 2, -grueso / 2), p(0, -grueso / 2), p(0, grueso / 2), p(-largo / 2, grueso / 2)], SUR)
    L.poligono([p(0, -grueso / 2), p(largo / 2, -grueso / 2), p(largo / 2, grueso / 2), p(0, grueso / 2)], NORTE)
    if letras and e > 0.5:
        for u, letra in ((-largo / 4, "S"), (largo / 4, "N")):
            px, py = p(u, 0)
            L.texto(px, py, letra, grueso * 0.55, BLANCO, "black", literal=True)


def iman_herradura(L: Lienzo, x, y, tam=1.0, e=1.0):
    """Imán de herradura, abierto hacia abajo."""
    k = tam * e
    if k <= 0.05:
        return
    L.circulo(x, y, 120 * k, relleno=NORTE)
    L.circulo(x, y, 60 * k, relleno=FONDO)
    L.caja(x, y + 40 * k, 120 * k, 80 * k, relleno=FONDO, radio=1)
    L.caja(x - 90 * k, y + 70 * k, 60 * k, 150 * k, relleno=NORTE, radio=4)
    L.caja(x + 90 * k, y + 70 * k, 60 * k, 150 * k, relleno=SUR, radio=4)
    L.caja(x - 90 * k, y + 130 * k, 62 * k, 36 * k, relleno=METAL, radio=3)
    L.caja(x + 90 * k, y + 130 * k, 62 * k, 36 * k, relleno=METAL, radio=3)


def nevera(L: Lienzo, x, y, e=1.0):
    """Puerta de nevera vista de frente, con su tirador."""
    L.caja(x, y, 620 * e, 860 * e, relleno=NEVERA, radio=40)
    L.caja(x, y - 300 * e, 620 * e, 6 * e, relleno=(180, 188, 198), radio=2)
    L.caja(x - 250 * e, y - 380 * e, 18 * e, 110 * e, relleno=(150, 158, 170), radio=9)
    L.caja(x - 250 * e, y + 20 * e, 18 * e, 200 * e, relleno=(150, 158, 170), radio=9)


def foto(L: Lienzo, x, y, ang=0.0, e=1.0):
    """Foto de papel con un paisaje sencillo."""
    w, h = 250 * e, 190 * e
    c, s = math.cos(ang), math.sin(ang)

    def p(u, v):
        return (x + u * c - v * s, y + u * s + v * c)

    L.poligono([p(-w / 2, -h / 2), p(w / 2, -h / 2), p(w / 2, h / 2), p(-w / 2, h / 2)], BLANCO)
    m = 14 * e
    L.poligono([p(-w / 2 + m, -h / 2 + m), p(w / 2 - m, -h / 2 + m), p(w / 2 - m, h / 2 - m),
                p(-w / 2 + m, h / 2 - m)], (120, 180, 230))
    L.poligono([p(-w / 2 + m, h / 2 - m), p(-w / 6, -h / 8), p(w / 8, h / 6), p(w / 3, -h / 6),
                p(w / 2 - m, h / 2 - m)], (70, 150, 90))
    sx, sy = p(w / 4, -h / 4)
    L.circulo(sx, sy, 18 * e, relleno=AMARILLO)


def iman_nevera(L: Lienzo, x, y, e=1.0, color=NARANJA):
    """Imán de nevera redondo, de los de publicidad."""
    L.circulo(x, y + 6 * e, 46 * e, relleno=mezcla(color, FONDO, 0.45))
    L.circulo(x, y, 46 * e, relleno=color)
    L.circulo(x - 14 * e, y - 14 * e, 12 * e, relleno=mezcla(color, BLANCO, 0.5))


def rana(L: Lienzo, x, y, e=1.0, T=0.0):
    """Rana sencilla, vista de frente, con las patas colgando."""
    if e <= 0.05:
        return
    pata = 10 * math.sin(T * 2.2)
    for lado in (-1, 1):
        L.linea(x + lado * 60 * e, y + 50 * e, x + lado * (95 * e), y + (120 * e) + pata, RANA, 22 * e)
        L.elipse(x + lado * 100 * e, y + 128 * e + pata, 26 * e, 10 * e, relleno=RANA)
        L.linea(x + lado * 70 * e, y + 10 * e, x + lado * 120 * e, y + 40 * e, RANA, 18 * e)
    L.elipse(x, y + 20 * e, 100 * e, 80 * e, relleno=RANA)
    L.elipse(x, y + 40 * e, 64 * e, 46 * e, relleno=(196, 228, 150))
    for lado in (-1, 1):
        L.circulo(x + lado * 48 * e, y - 50 * e, 30 * e, relleno=RANA)
        L.circulo(x + lado * 48 * e, y - 52 * e, 18 * e, relleno=BLANCO)
        L.circulo(x + lado * 48 * e, y - 50 * e, 9 * e, relleno=FONDO)
    L.linea(x - 28 * e, y + 2 * e, x + 28 * e, y + 2 * e, (40, 110, 50), 5 * e)


def electron(L: Lienzo, x, y, r=40, ang=-math.pi / 2, e=1.0, brillo=1.0):
    """Electrón: esfera con una flecha que marca hacia dónde apunta su imán."""
    r *= e
    if r < 2:
        return
    L.circulo(x, y, r * 1.5, relleno=mezcla(FONDO, CIAN, 0.12 * brillo))
    L.circulo(x, y, r, relleno=mezcla(FONDO, CIAN, 0.85 * brillo))
    dx, dy = math.cos(ang) * r * 1.9, math.sin(ang) * r * 1.9
    L.flecha(x - dx * 0.6, y - dy * 0.6, x + dx, y + dy, mezcla(FONDO, AMARILLO, brillo), max(2, r * 0.22), r * 0.6)


def termometro(L: Lienzo, x, y, nivel, color, alto=360):
    """Termómetro vertical; `nivel` entre 0 y 1."""
    L.caja(x, y, 60, alto, relleno=PANEL, borde=GRIS, grosor=4, radio=30)
    L.circulo(x, y + alto / 2 + 20, 50, relleno=color)
    h = (alto - 40) * clamp(nivel)
    if h > 4:
        L.caja(x, y + alto / 2 - 20 - h / 2, 30, h, relleno=color, radio=15)


def bateria(L: Lienzo, x, y, nivel, color, e=1.0):
    """Pila horizontal con su nivel de carga."""
    w, h = 300 * e, 140 * e
    L.caja(x, y, w, h, borde=BLANCO, grosor=8, radio=22)
    L.caja(x + w / 2 + 14 * e, y, 24 * e, 56 * e, relleno=BLANCO, radio=8)
    lleno = (w - 36 * e) * clamp(nivel)
    if lleno > 6:
        L.caja(x - (w - 36 * e) / 2 + lleno / 2, y, lleno, h - 36 * e, relleno=color, radio=12)


def lineas_campo(L: Lienzo, x, y, largo, T, color=CIAN, n=5, alto=260, a=1.0):
    """Líneas de campo de un imán de barra horizontal: arcos de N a S con puntos que viajan."""
    for k in range(1, n + 1):
        h = alto * k / n
        pasos = 28
        prev = None
        for i in range(pasos + 1):
            u = i / pasos
            ang = math.pi * u
            px = x + (largo / 2) * math.cos(ang) * (1 + 0.5 * k / n)
            py = y - h * math.sin(ang)
            if prev:
                L.linea(prev[0], prev[1], px, py, mezcla(FONDO, color, 0.35 * a), 3)
            prev = (px, py)
        for lado in (1, -1):  # la mitad de abajo, simétrica
            pass
        u = (T * 0.35 + k * 0.17) % 1
        ang = math.pi * u
        L.circulo(x + (largo / 2) * math.cos(ang) * (1 + 0.5 * k / n), y - h * math.sin(ang), 6,
                  relleno=mezcla(FONDO, color, 0.9 * a))
        prev = None
        for i in range(pasos + 1):
            ang = math.pi * i / pasos
            px = x + (largo / 2) * math.cos(ang) * (1 + 0.5 * k / n)
            py = y + h * math.sin(ang)
            if prev:
                L.linea(prev[0], prev[1], px, py, mezcla(FONDO, color, 0.35 * a), 3)
            prev = (px, py)


def titulo(L: Lienzo, t, texto, y=130, tam=80, color=BLANCO, ini=0.0):
    a = sale(prog(t, ini, 0.35))
    L.texto(960, y + 30 * (1 - a), texto, tam, mezcla(FONDO, color, a), "black")


# --- escenas ---------------------------------------------------------------
def puerta(L, t, dur, ctx):
    """1-2: la nevera y el imán que sujeta una foto."""
    e = sale(prog(t, 0, 0.5))
    nevera(L, 700, 560 + 200 * (1 - e), 1.0)
    foto(L, 760, 430, -0.06)
    caer = rebote(prog(t, 0.35, 0.35))
    iman_nevera(L, 760, 345 - 260 * (1 - caer) if caer > 0 else -100, 1.0)
    r = ctx.rel(2)
    objetos = ["una foto", "la lista de la compra", "el teléfono del fontanero"]
    for i, s in enumerate(objetos):
        p = sale(prog(t, r + 0.6 + i * 0.75, 0.35))
        if p <= 0:
            continue
        y = 360 + i * 130
        L.caja(1460 + 50 * (1 - p), y, 640, 96, relleno=PANEL, radio=24)
        L.texto(1460 + 50 * (1 - p), y, s, 46, mezcla(PANEL, BLANCO, p), "extrabold")
    a = sale(prog(t, 0.6, 0.4))
    L.texto(1460, 200, "¿Qué hay en tu nevera?", 58, mezcla(FONDO, AMARILLO, a), "black")


def diez_anos(L, t, dur, ctx):
    """3-6: diez años sin pilas, sin enchufe, sin descanso."""
    p = sale(prog(t, 0.05, 1.2))
    golpe = 1 + 0.1 * (1 - sale(prog(t, 1.25, 0.3))) if t > 1.25 else 0.9 + 0.1 * p
    L.texto(560, 470, str(int(round(10 * p))), 420 * golpe, AMARILLO, "black")
    L.texto(560, 730, "años", 90, BLANCO, "black")
    filas = [(4, "Sin pilas"), (5, "Sin enchufe"), (6, "Sin descansar")]
    for i, (n, s) in enumerate(filas):
        ini = ctx.rel(n)
        q = sale(prog(t, ini, 0.3))
        y = 330 + i * 160
        if q <= 0:
            L.caja(1360, y, 760, 120, borde=mezcla(FONDO, GRIS, 0.5), grosor=3, radio=30)
            continue
        L.caja(1360 + 40 * (1 - q), y, 760, 120, relleno=PANEL, radio=30)
        visto(L, 1050 + 40 * (1 - q), y, 60, prog(t, ini + 0.1, 0.3))
        L.texto(1120 + 40 * (1 - q), y, s, 58, mezcla(PANEL, BLANCO, q), "extrabold", "lm")


def brazo(L, t, dur, ctx):
    """7-10: tú aprietas la foto y el brazo se cansa."""
    nevera(L, 420, 560, 0.85)
    foto(L, 470, 470, 0.03, 0.9)
    r8, r9, r10 = ctx.rel(8), ctx.rel(9), ctx.rel(10)
    temblor = 0.0
    if t > r9:
        temblor = (3 + 10 * prog(t, r9, 2.5)) * math.sin(ctx.T * 38)
    # brazo que entra desde la derecha y aprieta la foto
    entra = sale(prog(t, 0.1, 0.5))
    hx, hy = 520 + 600 * (1 - entra), 470 + temblor
    L.linea(hx + 40, hy + 10, 1150, 760, PIEL, 70)
    L.circulo(hx, hy, 62, relleno=PIEL)
    for k in range(4):
        L.linea(hx - 30, hy - 36 + k * 24, hx - 66, hy - 36 + k * 24, PIEL, 20)
    # reloj y medidor de cansancio
    if t > r8:
        minutos = 60 * suave(prog(t, r8, max(0.5, dur - (r8 - 0.0) - 0.4)))
        L.texto(1450, 220, f"{int(minutos)} min", 120, BLANCO, "black")
    nivel = clamp(0.15 * prog(t, r8, 1.0) + 0.45 * prog(t, r9, 1.2) + 0.4 * prog(t, r10, 0.8))
    color = mezcla(VERDE, ROJO, nivel)
    L.texto(1450, 400, "Cansancio", 48, GRIS, "extrabold")
    L.caja(1450, 500, 620, 70, relleno=PANEL, radio=35)
    if nivel > 0.05:
        L.caja(1450 - 310 + 310 * nivel, 500, 620 * nivel, 70, relleno=color, radio=35)
    if t > r10:
        g = rebote(prog(t, r10, 0.3))
        L.texto(1450 + temblor, 680, "¡No puedo más!", 72 * g, ROJO, "black")


def duelo(L, t, dur, ctx):
    """11-12: la mano se cansa, el imán no."""
    r12 = ctx.rel(12)
    a = sale(prog(t, 0, 0.35))
    L.caja(500, 560, 760, 680, relleno=PANEL, radio=40)
    L.texto(500, 290, "TU MANO", 64, mezcla(PANEL, BLANCO, a), "black")
    L.circulo(500, 520, 110, relleno=PIEL)
    for k in range(4):
        L.linea(440 + k * 40, 430, 440 + k * 40, 360, PIEL, 30)
    bateria(L, 500, 760, 1 - 0.9 * sale(prog(t, 0.2, 1.4)), ROJO)
    b = sale(prog(t, r12 - 0.1, 0.35))
    L.caja(1420, 560, 760, 680, relleno=PANEL, radio=40, borde=mezcla(PANEL, VERDE, b), grosor=5)
    L.texto(1420, 290, "EL IMÁN", 64, mezcla(PANEL, BLANCO, b), "black")
    iman_herradura(L, 1420, 470, 0.9, b)
    if b > 0:
        bateria(L, 1420, 760, 1.0, VERDE, b)
        L.texto(1420, 760, "∞", 90 * b, FONDO, "black", literal=True)


def gastos(L, t, dur, ctx):
    """13: todo lo que hace fuerza gasta algo."""
    titulo(L, t, "Todo lo que hace fuerza gasta algo", 160, 66)
    cosas = [("comida", NARANJA), ("gasolina", AMARILLO), ("electricidad", CIAN)]
    for i, (s, color) in enumerate(cosas):
        p = rebote(prog(t, 0.6 + i * 0.5 + max(0.0, (dur - 2.8)) * 0.25 * i, 0.35))
        x = 440 + i * 520
        if p <= 0:
            L.circulo(x, 520, 150, borde=mezcla(FONDO, GRIS, 0.5), grosor=3)
            continue
        L.circulo(x, 520, 150 * p, relleno=PANEL, borde=color, grosor=6)
        if i == 0:  # manzana
            L.circulo(x, 530, 70 * p, relleno=ROJO)
            L.linea(x, 460, x + 12, 430, (120, 78, 48), 10 * p)
            L.elipse(x + 34, 446, 26 * p, 12 * p, relleno=VERDE)
        elif i == 1:  # gota
            L.circulo(x, 550, 62 * p, relleno=AMARILLO)
            L.poligono([(x - 52 * p, 520), (x, 420 - 20 * p), (x + 52 * p, 520)], AMARILLO)
        else:  # rayo
            L.poligono([(x + 20, 420), (x - 50, 540), (x, 540), (x - 20, 630), (x + 50, 500), (x, 500)], CIAN)
        L.texto(x, 730, s, 50, mezcla(FONDO, BLANCO, p), "extrabold")


def lo_mas_raro(L, t, dur, ctx):
    """14: y eso no es lo más raro."""
    g = rebote(prog(t, 0.05, 0.35))
    L.texto(960, 470, "Y eso no es", 110 * g, BLANCO, "black")
    L.texto(960, 610, "lo más raro", 130 * g, AMARILLO, "black")
    for k in range(3):
        q = (t * 0.7 + k / 3) % 1
        L.circulo(960, 540, 420 + 320 * q, borde=mezcla(AMARILLO, FONDO, q), grosor=4)


def bobina(L: Lienzo, x, y, T, a=1.0, alto=640):
    """Electroimán vertical (bobina) visto de lado, con su hueco central."""
    for k in range(11):
        yy = y - alto / 2 + k * alto / 10
        L.caja(x - 230, yy, 120, 40, relleno=mezcla(FONDO, NARANJA, 0.75 * a), radio=14)
        L.caja(x + 230, yy, 120, 40, relleno=mezcla(FONDO, NARANJA, 0.75 * a), radio=14)
    for k in range(4):  # campo vertical dentro de la bobina
        xx = x - 105 + k * 70
        off = (T * 160 + k * 60) % 120
        for j in range(6):
            yy = y + alto / 2 - off - j * 120
            if y - alto / 2 < yy < y + alto / 2:
                L.flecha(xx, yy + 30, xx, yy - 30, mezcla(FONDO, CIAN, 0.55 * a), 4, 16)


def rana_flota(L, t, dur, ctx):
    """15: una rana viva flotando dentro de un imán muy potente."""
    a = sale(prog(t, 0, 0.4))
    bobina(L, 700, 560, ctx.T, a)
    sube = sale(prog(t, 0.6, 1.4))
    y = 760 - 250 * sube + 14 * math.sin(ctx.T * 2.4) * sube
    rana(L, 700, y, 0.95 * a, ctx.T)
    L.texto(1460, 330, "16", 230 * rebote(prog(t, 0.9, 0.4)), AMARILLO, "black")
    L.texto(1460, 480, "teslas", 70, mezcla(FONDO, BLANCO, sale(prog(t, 1.0, 0.4))), "black")
    c = sale(prog(t, 1.6, 0.4))
    L.texto(1460, 610, "300.000 veces", 54, mezcla(FONDO, CIAN, c), "extrabold")
    L.texto(1460, 670, "el campo de la Tierra", 40, mezcla(FONDO, GRIS, c), "semibold")
    L.texto(1460, 820, "Una rana viva, flotando", 46, mezcla(FONDO, BLANCO, sale(prog(t, 0.3, 0.4))), "extrabold")


def gadolinio(L, t, dur, ctx):
    """16: el metal que se pega en invierno y se suelta en un día templado."""
    iman_barra(L, 960, 300, 520, 120)
    calor = suave(prog(t, dur * 0.45, dur * 0.3))
    color = mezcla(CIAN, NARANJA, calor)
    termometro(L, 300, 560, 0.25 + 0.5 * calor, color)
    L.texto(380, 640, f"{int(round(10 + 15 * calor))} °C", 56, color, "black", "lm")
    caida = suave(prog(t, dur * 0.62, 0.5)) if calor > 0.6 else 0.0
    by = 420 + 380 * caida * caida
    L.caja(960, by, 260, 90, relleno=(170, 170, 160), borde=BLANCO, grosor=3, radio=8)
    L.texto(960, by, "Gd", 52, FONDO, "black", literal=True)
    if caida > 0.95:
        L.linea(780, 470 + 380, 1140, 470 + 380, GRIS, 6)
    estado = "Se pega" if calor < 0.55 else "Se suelta"
    L.texto(1540, 470, estado, 76, mezcla(FONDO, color, sale(prog(t, 0.2, 0.3))), "black")
    L.texto(1540, 570, "gadolinio", 44, GRIS, "extrabold")


def tierra_caliente(L, t, dur, ctx):
    """17: la Tierra no puede ser un imán de nevera: su centro está demasiado caliente."""
    cx, cy, R = 620, 560, 300
    globo(L, cx, cy, R, ctx.T * 0.4)
    corte = sale(prog(t, 0.6, 0.6))
    if corte > 0:  # corte para ver el núcleo
        L.circulo(cx, cy, R * 0.62 * corte, relleno=(150, 50, 30))
        L.circulo(cx, cy, R * 0.55 * corte, relleno=NARANJA)
        L.circulo(cx, cy, R * 0.25 * corte, relleno=AMARILLO)
    p = rebote(prog(t, 0.9, 0.4))
    L.texto(1420, 330, "5.000 °C", 120 * p, NARANJA, "black")
    L.texto(1420, 430, "el centro de la Tierra", 44, GRIS, "extrabold")
    q = sale(prog(t, dur * 0.55, 0.4))
    if q > 0:
        L.caja(1420, 640, 760, 170, relleno=PANEL, borde=CIAN, grosor=4, radio=30)
        L.texto(1420, 610, "Un imán deja de serlo a", 40, mezcla(PANEL, BLANCO, q), "extrabold")
        L.texto(1420, 670, "770 °C", 64, mezcla(PANEL, CIAN, q), "black")


def pregunta(L, t, dur, ctx):
    """18-20: la pregunta."""
    r19, r20 = ctx.rel(19), ctx.rel(20)
    lineas_campo(L, 960, 560, 360, ctx.T, a=0.8)
    iman_barra(L, 960, 560, 360, 110)
    L.texto(960, 170, "La pregunta", 70, mezcla(FONDO, GRIS, sale(prog(t, 0.1, 0.3)) * (1 - prog(t, r19, 0.2))), "black")
    a = rebote(prog(t, r19, 0.35))
    L.texto(960, 170, "¿De dónde saca su fuerza?", 92 * a, BLANCO, "black")
    b = rebote(prog(t, r20, 0.35))
    L.texto(960, 900, "¿Por qué no se gasta?", 92 * b, AMARILLO, "black")


def respuesta_corta(L, t, dur, ctx):
    """21: la respuesta corta: cada electrón es un imán diminuto."""
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 130, "La respuesta corta", 70, mezcla(FONDO, AMARILLO, a), "black")
    n = 1 + int(48 * suave(prog(t, dur * 0.45, dur * 0.4)))
    for i in range(n):
        if i == 0:
            electron(L, 960, 560, 110, -math.pi / 2, sale(prog(t, 0.3, 0.5)))
            continue
        ang = i * 2.39996
        rr = 240 + 28 * math.sqrt(i) * 6
        x, y = 960 + rr * math.cos(ang) * 1.5, 560 + rr * math.sin(ang) * 0.8
        if 80 < y < 1000 and 60 < x < 1860:
            electron(L, x, y, 26, -math.pi / 2 + 0.6 * math.sin(i * 1.7 + ctx.T), sale(prog(t, dur * 0.45 + i * 0.03, 0.3)), 0.7)
    c = sale(prog(t, dur * 0.3, 0.4))
    if c > 0:
        L.caja(960, 800, 1240, 100, relleno=PANEL, radio=30)
        L.texto(960, 800, "Cada electrón es un imán diminuto", 56, mezcla(PANEL, BLANCO, c), "black")


def promesa(L, t, dur, ctx):
    """22: qué vas a ver."""
    a = sale(prog(t, 0, 0.3))
    L.texto(960, 140, "En este vídeo", 80, mezcla(FONDO, BLANCO, a), "black")
    puntos = [("Qué significa eso", CIAN), ("Por qué no se pega todo a todo", AMARILLO),
              ("Cómo flota la rana", VERDE), ("El planeta que necesita un motor", NARANJA)]
    for i, (s, color) in enumerate(puntos):
        ini = 0.4 + i * (dur - 1.0) / 4
        p = sale(prog(t, ini, 0.35))
        y = 300 + i * 150
        if p <= 0:
            L.caja(960, y, 1300, 118, borde=mezcla(FONDO, color, 0.35 * a), grosor=4, radio=34)
            L.texto(390, y, str(i + 1), 56, mezcla(FONDO, color, 0.45 * a), "black")
            continue
        dx = 120 * (1 - p)
        L.caja(960 + dx, y, 1300, 118, relleno=PANEL, borde=color, grosor=4, radio=34)
        L.circulo(390 + dx, y, 44, relleno=color)
        L.texto(390 + dx, y, str(i + 1), 56, FONDO, "black")
        L.texto(480 + dx, y, s, 54, mezcla(PANEL, BLANCO, p), "extrabold", "lm")


def empecemos(L, t, dur, ctx):
    """23: empecemos por el brazo, que nos engaña."""
    L.circulo(760, 560, 130, relleno=PIEL)
    L.linea(860, 600, 1300, 900, PIEL, 90)
    for k in range(4):
        L.linea(690 + k * 46, 470, 690 + k * 46, 380, PIEL, 34)
    g = rebote(prog(t, dur * 0.4, 0.35))
    if g > 0:
        L.caja(1380, 330, 620 * g, 150 * g, relleno=ROJO, radio=30)
        L.texto(1380, 330, "NOS ENGAÑA", 76 * g, BLANCO, "black")
    a = sale(prog(t, 0.05, 0.35))
    L.texto(960, 130, "Empecemos por tu brazo", 72, mezcla(FONDO, BLANCO, a), "black")


# (línea de la narración en la que empieza, función, efecto de sonido al entrar)
ESCENAS = [(1, puerta, "impacto"), (3, diez_anos, "barrido"), (7, brazo, "barrido"), (11, duelo, "barrido"),
           (13, gastos, "barrido"), (14, lo_mas_raro, "impacto"), (15, rana_flota, "silbido"),
           (16, gadolinio, "barrido"), (17, tierra_caliente, "barrido"), (18, pregunta, "impacto"),
           (21, respuesta_corta, "barrido"), (22, promesa, "barrido"), (23, empecemos, "barrido")]

EFECTOS = [(4, 0.0, "toque"), (5, 0.0, "toque2"), (6, 0.0, "toque"), (10, 0.0, "impacto"),
           (12, 0.0, "toque2"), (19, 0.0, "toque"), (20, 0.0, "toque2")]

SILENCIOS = [(12, 0.6), (21, 0.5)]

CLAVES = {"iman": "amarillo", "imanes": "amarillo", "fuerza": "amarillo", "gasta": "amarillo", "gastar": "amarillo",
          "electron": "cian", "diminuto": "cian", "tierra": "cian", "planeta": "cian", "motor": "cian",
          "rana": "naranja", "caliente": "naranja", "brazo": "naranja", "cansa": "naranja", "anos": "amarillo"}

# planos reales de bancos libres (ver recursos/planos/fuentes.json): un plano real en el gancho
PLANOS_REALES = [{"linea": 17, "dura": 3.4, "archivo": "Aurora_Borealis_Pass_over_the_United_States_at_Night.ogv",
                  "desde": 4.5, "credito": "Imagen: NASA / ISS, Expedición 29 (dominio público)",
     "credito_en": "Image: NASA / ISS, Expedition 29 (public domain)"}]

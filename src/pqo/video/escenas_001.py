"""Escenas de la apertura del vídeo 001.

Cada escena es una función `f(L, t, dur, ctx)`: `t` es el tiempo dentro de la
escena, `dur` lo que dura, y `ctx.rel(n)` dice cuándo empieza la línea `n` de
la narración respecto al inicio de la escena. Así la imagen sigue a la voz
aunque cambie la duración de la locución.
"""
from __future__ import annotations

import math

from .lienzo import (AMARILLO, AZUL_OSCURO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, Lienzo, clamp,
                     mezcla, prog, rebote, sale, suave)

MARRON = (120, 78, 48)
PANEL = (22, 28, 38)


# --- piezas reutilizables ------------------------------------------------
def estelas(L: Lienzo, T: float, intensidad: float = 1.0, n: int = 46):
    """Líneas de velocidad: partículas que cruzan la pantalla hacia la izquierda."""
    for i in range(n):
        a = (i * 0.6180339) % 1
        y = 60 + ((i * 97) % 760)
        vel = 1500 + 1400 * a
        x = 2100 - ((T * vel + i * 311) % 2400)
        largo = (60 + 220 * a) * intensidad
        tono = mezcla(FONDO, CIAN if i % 3 else BLANCO, 0.18 + 0.5 * a * intensidad)
        L.linea(x, y, x + largo, y, tono, 2 + 3 * a)


def globo(L: Lienzo, cx, cy, R, fase, brillo=1.0):
    L.circulo(cx, cy, R + 14, relleno=mezcla(FONDO, CIAN, 0.10 * brillo))
    L.circulo(cx, cy, R, relleno=AZUL_OSCURO)
    manchas = [(0.3, 0.35, 0.34, 0.2), (1.2, -0.1, 0.42, 0.3), (2.1, 0.5, 0.3, 0.16), (3.0, -0.4, 0.36, 0.2),
               (3.9, 0.15, 0.46, 0.26), (4.9, 0.55, 0.26, 0.14), (5.6, -0.25, 0.38, 0.22)]
    for lon, lat, ancho, alto in manchas:  # «continentes» que delatan el giro
        visible = math.cos(lon + fase)
        if visible > 0.05:
            x = cx + R * math.cos(lat) * math.sin(lon + fase)
            y = cy - R * math.sin(lat)
            L.elipse(x, y, R * ancho * visible, R * alto, relleno=mezcla(AZUL_OSCURO, VERDE, 0.55 * brillo))
    for k in range(6):  # meridianos
        ancho = abs(math.sin(k * math.pi / 6 + fase))
        L.elipse(cx, cy, R * ancho, R, borde=mezcla(AZUL_OSCURO, CIAN, 0.45), grosor=2)
    for lat in (-0.9, -0.45, 0.0, 0.45, 0.9):  # paralelos
        y, medio = cy - R * math.sin(lat), R * math.cos(lat)
        L.linea(cx - medio, y, cx + medio, y, mezcla(AZUL_OSCURO, CIAN, 0.35), 2)
    L.circulo(cx, cy, R, borde=CIAN, grosor=5)


def visto(L: Lienzo, x, y, tam, p, color=VERDE):
    """Marca de comprobación que se dibuja con el progreso `p`."""
    if p <= 0:
        return
    a, b, c = (x - tam * 0.5, y), (x - tam * 0.12, y + tam * 0.4), (x + tam * 0.55, y - tam * 0.45)
    p1, p2 = clamp(p * 2), clamp(p * 2 - 1)
    L.linea(a[0], a[1], a[0] + (b[0] - a[0]) * p1, a[1] + (b[1] - a[1]) * p1, color, tam * 0.2)
    if p2 > 0:
        L.linea(b[0], b[1], b[0] + (c[0] - b[0]) * p2, b[1] + (c[1] - b[1]) * p2, color, tam * 0.2)


def miles(n: float) -> str:
    return f"{int(round(n)):,}".replace(",", ".")


# --- escenas ---------------------------------------------------------------
def velocidad(L, t, dur, ctx):
    estelas(L, ctx.T, 1.0)
    p = sale(prog(t, 0.05, 1.3))
    L.texto(960, 190, "AHORA MISMO", 54, CIAN, "extrabold")
    golpe = 1 + 0.12 * (1 - sale(prog(t, 1.35, 0.3))) if t > 1.35 else 0.9 + 0.1 * p
    L.texto(960, 440, ("+" if p >= 1 else "") + miles(1000 * p), 330 * golpe, AMARILLO, "black")
    L.texto(960, 660, "kilómetros por hora", 72, BLANCO, "extrabold")
    if t > 1.9:
        a = suave(prog(t, 1.9, 0.4))
        L.texto(960, 770, "en casi cualquier ciudad donde se habla español", 34, mezcla(FONDO, GRIS, a), "semibold")


def cafe(L, t, dur, ctx):
    estelas(L, ctx.T, 0.55)
    e = rebote(prog(t, 0, 0.35))
    x, y = 640, 470
    L.elipse(x, y + 150, 250 * e, 34 * e, relleno=(196, 204, 214))            # plato
    L.elipse(x + 150, y + 10, 62 * e, 78 * e, borde=BLANCO, grosor=22)         # asa
    L.caja(x, y + 20, 290 * e, 250 * e, relleno=BLANCO, radio=70)             # taza
    L.elipse(x, y - 95, 132 * e, 30 * e, relleno=MARRON)                      # café, quieto
    for k in range(3):                                                         # vapor
        for s in range(14):
            yy = y - 150 - s * 14
            xx = x - 60 + k * 60 + 14 * math.sin(s * 0.55 + ctx.T * 2.2 + k)
            L.circulo(xx, yy, 5, relleno=mezcla(FONDO, BLANCO, 0.55 * (1 - s / 14)))
    a = suave(prog(t, 0.45, 0.3))
    L.texto(1270, 330, "TEMBLORES", 58, mezcla(FONDO, BLANCO, a), "extrabold")
    L.texto(1270, 395, "DETECTADOS", 58, mezcla(FONDO, BLANCO, a), "extrabold")
    if t > 0.85:
        L.texto(1270, 590, "0", 300 * rebote(prog(t, 0.85, 0.35)), VERDE, "black")


def gira(L, t, dur, ctx):
    fase = ctx.T * 0.9
    cx, cy, R = 600, 500, 235
    globo(L, cx, cy, R, fase)
    # tú, de pie en lo alto, sin enterarte
    L.linea(cx, cy - R - 8, cx, cy - R - 62, BLANCO, 10)
    L.circulo(cx, cy - R - 84, 22, relleno=BLANCO)
    p = sale(prog(t, 0.5, 0.6))
    if p > 0:
        L.flecha(cx - 230, cy - R - 135, cx - 230 + 460 * p, cy - R - 135, AMARILLO, 12, 40)
        L.texto(cx, cy - R - 190, "ESTE", 48, mezcla(FONDO, AMARILLO, p), "black")
    a1 = sale(prog(t, 0.2, 0.4))
    L.texto(1330 + 60 * (1 - a1), 300, "La Tierra gira", 96, mezcla(FONDO, BLANCO, a1), "black")
    a2 = sale(prog(t, ctx.rel(4), 0.4))
    L.texto(1330 + 60 * (1 - a2), 420, "y te lleva con ella", 62, mezcla(FONDO, CIAN, a2), "extrabold")
    a3 = sale(prog(t, ctx.rel(4) + dur * 0.35, 0.4))
    if a3 > 0:
        L.caja(1330, 590, 560 * a3, 130, relleno=PANEL, borde=AMARILLO, grosor=4, radio=26)
        L.texto(1330, 590, "más rápido que un avión", 42, mezcla(PANEL, AMARILLO, a3), "extrabold")


def barras(L, t, dur, ctx):
    L.texto(960, 150, "¿Cuánto es eso?", 76, BLANCO, "black")
    L.texto(960, 235, "kilómetros por hora", 38, GRIS, "semibold")
    datos = [("Avión de pasajeros", 900, GRIS), ("Sonido", 1235, CIAN), ("Tú, en el ecuador", 1674, AMARILLO)]
    for i, (nombre, valor, color) in enumerate(datos):
        y = 370 + i * 150
        p = sale(prog(t, 0.15 + i * 0.45, 0.8))
        largo = 1000 * valor / 1674 * p
        L.texto(330, y - 52, nombre, 40, mezcla(FONDO, BLANCO, clamp(p * 3)), "extrabold", "lm")
        L.caja(330 + 500, y + 8, 1000, 54, relleno=PANEL, radio=27)
        if largo > 30:
            L.caja(330 + largo / 2, y + 8, largo, 54, relleno=color, radio=27)
        if p > 0:
            L.texto(330 + largo + 28, y + 8, miles(valor * p), 56, color, "black", "lm")
    if t > 1.9:  # énfasis en la barra que importa
        k = 0.5 + 0.5 * math.sin((t - 1.9) * 7)
        L.caja(330 + 500, 678, 1030, 84, borde=mezcla(FONDO, AMARILLO, 0.4 + 0.6 * k), grosor=5, radio=42)


def tranquilo(L, t, dur, ctx):
    estelas(L, ctx.T, 0.3, 24)
    # sofá y persona, inmóviles
    L.caja(470, 560, 520, 150, relleno=(58, 70, 92), radio=40)
    L.caja(470, 440, 520, 190, relleno=(72, 86, 112), radio=50)
    L.caja(210, 520, 90, 220, relleno=(48, 58, 78), radio=40)
    L.caja(730, 520, 90, 220, relleno=(48, 58, 78), radio=40)
    L.caja(470, 470, 150, 190, relleno=NARANJA, radio=50)
    L.circulo(470, 330, 62, relleno=(240, 205, 170))
    L.linea(446, 322, 462, 322, FONDO, 6)   # ojos cerrados
    L.linea(480, 322, 496, 322, FONDO, 6)
    a = sale(prog(t, 0.05, 0.35))
    L.texto(1280, 200, "Y tú, tan tranquilo", 78, mezcla(FONDO, BLANCO, a), "black")
    filas = ["El vaso no tiembla", "El pelo no se mueve", "Juras que estás parado"]
    base = ctx.rel(7)
    for i, texto in enumerate(filas):
        ini = base + i * (dur - base) / 3.4
        p = sale(prog(t, ini, 0.3))
        if p <= 0:
            continue
        y = 360 + i * 130
        L.caja(1280 + 40 * (1 - p), y, 780, 100, relleno=PANEL, radio=24)
        visto(L, 950 + 40 * (1 - p), y, 54, prog(t, ini + 0.1, 0.3))
        L.texto(1010 + 40 * (1 - p), y, texto, 48, mezcla(PANEL, BLANCO, p), "extrabold", "lm")


def dos_mil(L, t, dur, ctx):
    x1, x2, y = 260, 1660, 520
    p = suave(prog(t, 0.2, dur * 0.7))
    L.linea(x1, y, x2, y, PANEL, 14)
    L.linea(x1, y, x1 + (x2 - x1) * p, y, CIAN, 14)
    for k in range(21):
        xx = x1 + (x2 - x1) * k / 20
        if xx <= x1 + (x2 - x1) * p:
            L.linea(xx, y - 26, xx, y + 26, CIAN, 5)
    L.circulo(x1 + (x2 - x1) * p, y, 24, relleno=AMARILLO)
    L.texto(x1, y + 90, "Aristóteles", 44, BLANCO, "extrabold")
    L.texto(x1, y + 142, "siglo IV a. C.", 32, GRIS, "semibold")
    if p > 0.9:
        L.texto(x2, y + 90, "Galileo", 44, BLANCO, "extrabold")
        L.texto(x2, y + 142, "siglo XVII", 32, GRIS, "semibold")
    L.texto(960, 250, miles(2000 * p) + " años", 190 * (0.9 + 0.1 * rebote(prog(t, 0.2, 0.5))), AMARILLO, "black")
    a = suave(prog(t, dur * 0.45, 0.4))
    L.texto(960, 730, "el mejor argumento contra el giro de la Tierra", 44, mezcla(FONDO, BLANCO, a), "extrabold")


def objeciones(L, t, dur, ctx):
    a = sale(prog(t, 0, 0.3))
    L.texto(960, 160, "«Si la Tierra girase, lo notaríamos»", 68, mezcla(FONDO, BLANCO, a), "black")
    b = ctx.rel(10)
    tarjetas = [(480, "Viento brutal", b), (1440, "Piedras torcidas", b + (dur - b) * 0.5)]
    for k, (x, titulo, ini) in enumerate(tarjetas):
        e = sale(prog(t, 0.15 + 0.15 * k, 0.35))
        p = rebote(prog(t, ini, 0.35))
        if p <= 0:  # hueco a la espera: la pantalla no se queda vacía
            L.caja(x, 500, 760 * e, 440 * e, borde=mezcla(FONDO, GRIS, 0.5), grosor=3, radio=36)
            L.texto(x, 500, "?", 200 * e, mezcla(FONDO, GRIS, 0.35 + 0.15 * math.sin(ctx.T * 5 + k)), "black")
            continue
        L.caja(x, 500, 760 * (0.96 + 0.04 * p), 440 * (0.96 + 0.04 * p), relleno=PANEL, borde=NARANJA, grosor=4, radio=36)
        L.texto(x, 660, titulo, 56, BLANCO, "black")
    if t >= b:  # viento: ráfagas
        for i in range(7):
            yy = 360 + i * 34
            xx = 200 + ((ctx.T * 900 + i * 173) % 520)
            L.linea(xx, yy, xx + 110, yy, mezcla(PANEL, CIAN, 0.9), 7)
    ini2 = tarjetas[1][2]
    if t >= ini2:  # torre y piedra que cae lejos
        L.caja(1300, 470, 70, 260, relleno=GRIS, radio=8)
        q = (t - ini2) % 1.4 / 1.4
        L.circulo(1300 + 70 + 260 * q, 350 + 250 * q * q, 20, relleno=AMARILLO)
        L.linea(1180, 602, 1700, 602, mezcla(PANEL, BLANCO, 0.5), 5)


def pajaro(L, t, dur, ctx):
    suelo = 640
    L.linea(0, suelo, 1920, suelo, mezcla(FONDO, VERDE, 0.6), 10)
    # el árbol se va con la Tierra...
    xa = 1250 + 1500 * suave(prog(t, 0.5, dur * 0.8))
    L.caja(xa, suelo - 95, 44, 190, relleno=MARRON, radio=10)
    L.circulo(xa, suelo - 260, 130, relleno=mezcla(FONDO, VERDE, 0.85))
    L.circulo(xa - 80, suelo - 200, 90, relleno=mezcla(FONDO, VERDE, 0.75))
    L.circulo(xa + 85, suelo - 205, 95, relleno=mezcla(FONDO, VERDE, 0.8))
    for i in range(10):  # estela del árbol
        L.linea(xa - 190 - (i * 67 % 90), suelo - 330 + i * 31, xa - 320 - (i * 131 % 160), suelo - 330 + i * 31,
                mezcla(FONDO, BLANCO, 0.35 * prog(t, 0.35, 0.3)), 5)
    # ...y el pájaro se queda donde estaba
    px, py = 520, 330 + 14 * math.sin(ctx.T * 9)
    ala = 46 * math.sin(ctx.T * 22)
    k = 1.9
    L.elipse(px, py, 62 * k, 44 * k, relleno=AMARILLO)
    L.circulo(px + 58 * k, py - 26 * k, 34 * k, relleno=AMARILLO)
    L.poligono([(px + 88 * k, py - 30 * k), (px + 128 * k, py - 20 * k), (px + 88 * k, py - 8 * k)], NARANJA)
    L.circulo(px + 68 * k, py - 34 * k, 7 * k, relleno=FONDO)
    L.poligono([(px - 30 * k, py - 6 * k), (px + 20 * k, py - 6 * k), (px - 14 * k, py - (6 + 40) * k - ala)],
               mezcla(AMARILLO, NARANJA, 0.6))
    L.linea(px - 20, py + 80, px - 30, py + 130, NARANJA, 8)
    L.linea(px + 30, py + 80, px + 34, py + 130, NARANJA, 8)
    g = rebote(prog(t, dur * 0.45, 0.35))
    if g > 0:
        L.caja(1010, 170, 560 * g, 170 * g, relleno=BLANCO, radio=50)
        if g > 0.8:
            L.poligono([(800, 225), (870, 225), (720, 290)], BLANCO)
        L.texto(1010, 170, "¿Y mi árbol?", 78 * g, FONDO, "black")


def sello(L, t, dur, ctx):
    r = ctx.rel(13)
    a = rebote(prog(t, 0, 0.35))
    apagado = suave(prog(t, r, 0.2)) * 0.6
    L.caja(960, 360, 1180 * a, 230 * a, relleno=mezcla(PANEL, FONDO, apagado),
           borde=mezcla(VERDE, FONDO, apagado), grosor=6, radio=40)
    L.texto(1010, 360, "Buen argumento", 120 * a, mezcla(BLANCO, FONDO, apagado), "black")
    visto(L, 440, 360, 90, prog(t, 0.3, 0.35), mezcla(VERDE, FONDO, apagado))
    if t >= r:
        g = rebote(prog(t, r, 0.28))
        temblor = 10 * (1 - sale(prog(t, r, 0.5))) * math.sin(t * 70)
        L.caja(960 + temblor, 620, 1000 * g, 210 * g, relleno=ROJO, radio=30)
        L.texto(960 + temblor, 620, "EQUIVOCADO", 150 * g, BLANCO, "black")


def promesa(L, t, dur, ctx):
    a = sale(prog(t, 0, 0.3))
    L.texto(960, 150, "En este vídeo", 84, mezcla(FONDO, BLANCO, a), "black")
    puntos = [(15, "Qué siente tu cuerpo", CIAN), (16, "Por qué no es la velocidad", AMARILLO),
              (17, "La prueba, dentro de un edificio", NARANJA)]
    for i, (linea, texto, color) in enumerate(puntos):
        ini = ctx.rel(linea)
        p = sale(prog(t, ini, 0.35))
        y = 330 + i * 165
        if p <= 0:  # hueco reservado: la pantalla no se queda vacía mientras llega
            L.caja(960, y, 1300, 132, borde=mezcla(FONDO, color, 0.35 * a), grosor=4, radio=34)
            L.texto(390, y, str(i + 1), 62, mezcla(FONDO, color, 0.45 * a), "black")
            continue
        dx = 120 * (1 - p)
        activo = t < (ctx.rel(puntos[i + 1][0]) if i < 2 else dur + 1)
        L.caja(960 + dx, y, 1300, 132, relleno=PANEL, borde=color if activo else None, grosor=5, radio=34)
        L.circulo(390 + dx, y, 48, relleno=color)
        L.texto(390 + dx, y, str(i + 1), 62, FONDO, "black")
        L.texto(480 + dx, y, texto, 58, mezcla(PANEL, BLANCO, p), "extrabold", "lm")


def final(L, t, dur, ctx):
    cx, cy, R = 960, 470, 250
    for k in range(3):  # ondas que salen del planeta
        q = ((t * 0.55 + k / 3) % 1)
        L.circulo(cx, cy, R + 30 + 260 * q, borde=mezcla(CIAN, FONDO, q), grosor=5)
    globo(L, cx, cy, R, ctx.T * 0.9)
    a = sale(prog(t, 0.1, 0.4))
    L.texto(960, 120, "Sí notamos el giro", 96, mezcla(FONDO, AMARILLO, a), "black")
    r = ctx.rel(19)
    if t >= r:  # la lupa recorre el planeta
        p = t - r
        lx, ly = cx + 170 * math.cos(p * 2.2), cy + 110 * math.sin(p * 2.9)
        L.linea(lx + 62, ly + 62, lx + 150, ly + 150, BLANCO, 22)
        L.circulo(lx, ly, 92, borde=BLANCO, grosor=16)
        L.texto(960, 800, "solo hay que saber dónde mirar", 56, mezcla(FONDO, BLANCO, sale(prog(t, r, 0.4))), "extrabold")


# (línea de la narración en la que empieza, función, efecto de sonido al entrar)
ESCENAS = [(1, velocidad, "impacto"), (2, cafe, "barrido"), (3, gira, "barrido"), (5, barras, "barrido"),
           (6, tranquilo, "barrido"), (8, dos_mil, "barrido"), (9, objeciones, "barrido"),
           (11, pajaro, "silbido"), (12, sello, "barrido"), (14, promesa, "barrido"), (18, final, "impacto")]

# efectos atados al inicio de una línea concreta (línea, desfase en segundos, efecto)
EFECTOS = [(2, 0.85, "toque"), (10, 0.0, "toque"), (13, 0.0, "impacto"), (15, 0.0, "toque"),
           (16, 0.0, "toque2"), (17, 0.0, "toque"), (19, 0.0, "toque2")]

# la música se retira justo antes de estas líneas (línea, segundos de silencio)
SILENCIOS = [(13, 0.7)]

CLAVES = {"mil": "amarillo", "kilometros": "amarillo", "rapido": "amarillo", "velocidad": "amarillo",
          "dos": "amarillo", "anos": "amarillo",
          "tierra": "cian", "gira": "cian", "giro": "cian", "ecuador": "cian", "sonido": "cian", "avion": "cian",
          "cafe": "naranja", "tranquilo": "naranja", "equivocado": "naranja", "arbol": "naranja",
          "edificio": "naranja", "mirar": "naranja"}

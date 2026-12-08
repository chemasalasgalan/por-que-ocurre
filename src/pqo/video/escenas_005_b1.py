"""Bloque 1 del vídeo 005: Hirotake Yano, las etiquetas y todo a 100 yenes."""
from __future__ import annotations

import math

from .escenas_001 import globo, visto
from .escenas_004_apertura import adulto, titulo
from .escenas_005_apertura import (MADERA, MADERA_O, ORO, PANEL, PAPEL, PLATA, ROSA, SURTIDO, TIPOS, camion,
                                   contar, cruz, estanteria, etiqueta, factura, moneda, producto, reloj, tienda)
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave


def pez(L, x, y, e=1.0, color=CIAN):
    k = e
    if k <= 0.04:
        return
    L.elipse(x, y, 110 * k, 50 * k, relleno=color)
    L.poligono([(x + 90 * k, y), (x + 170 * k, y - 55 * k), (x + 170 * k, y + 55 * k)], color)
    L.circulo(x - 60 * k, y - 10 * k, 10 * k, relleno=FONDO)


def libros(L, x, y, e=1.0):
    """Montón de tomos de enciclopedia."""
    k = e
    if k <= 0.04:
        return
    for i, c in enumerate(((150, 60, 60), (60, 90, 150), (150, 60, 60), (60, 90, 150))):
        yy = y - i * 46 * k
        L.caja(x + (i % 2) * 14 * k, yy, 260 * k, 42 * k, relleno=c, radio=6 * k)
        L.linea(x - 100 * k + (i % 2) * 14 * k, yy, x + 100 * k + (i % 2) * 14 * k, yy, AMARILLO, 3 * k)


def puerta(L, x, y, e=1.0):
    k = e
    L.caja(x, y, 200 * k, 380 * k, relleno=(110, 70, 50), radio=10 * k)
    L.caja(x, y, 160 * k, 340 * k, borde=(80, 50, 36), grosor=6 * k, radio=6 * k)
    L.circulo(x + 60 * k, y + 10 * k, 12 * k, relleno=AMARILLO)


def cubo(L, x, y, e=1.0, color=VERDE):
    """Cubo de basura con tapa."""
    k = e
    if k <= 0.04:
        return
    L.poligono([(x - 90 * k, y - 110 * k), (x + 90 * k, y - 110 * k), (x + 70 * k, y + 110 * k),
                (x - 70 * k, y + 110 * k)], mezcla(color, FONDO, 0.25))
    L.caja(x, y - 120 * k, 210 * k, 30 * k, relleno=color, radio=10 * k)
    L.caja(x, y - 145 * k, 60 * k, 20 * k, relleno=color, radio=8 * k)
    for i in (-1, 0, 1):
        L.linea(x + i * 45 * k, y - 80 * k, x + i * 36 * k, y + 85 * k, mezcla(color, FONDO, 0.5), 8 * k)


# --- escenas ---------------------------------------------------------------
def japon_70(L, t, dur, ctx):
    """1-2: Japón, principios de los setenta; Hirotake Yano, veintitantos y con deudas tras el negocio de pescado."""
    r2 = ctx.rel(2)
    if t < r2:
        a = sale(prog(t, 0.05, 0.4))
        L.circulo(960, 300, 120 * a, relleno=ROJO)
        L.texto(960, 500, "Japón", 100, mezcla(FONDO, BLANCO, a), "black")
        L.texto(960, 590, "principios de los años setenta", 48, mezcla(FONDO, GRIS, a), "extrabold")
    else:
        p = rebote(prog(t, r2, 0.45))
        adulto(L, 560, 330, 1.1 * p, mezcla(PANEL, CIAN, 0.6))
        L.caja(560, 140, 520 * p, 90 * p, relleno=PANEL, borde=AMARILLO, grosor=4, radio=28)
        L.texto(560, 140, "Hirotake Yano", 50 * p, AMARILLO, "black", literal=True)
        q = sale(prog(t, r2 + 1.2, 0.6))
        pez(L, 1350, 300 + 260 * q, 1.0 * (1 - 0.3 * q), mezcla(CIAN, GRIS, q))
        L.flecha(1350, 360, 1350, 360 + 220 * q, mezcla(FONDO, ROJO, q), 10, 30)
        L.texto(1350, 220, "negocio de pescado", 42, mezcla(FONDO, BLANCO, q), "extrabold")
        for i in range(3):
            f = rebote(prog(t, r2 + 2.4 + 0.25 * i, 0.4))
            factura(L, 1180 + i * 170, 700, 0.8 * f, -0.12 + 0.12 * i)


def oficios(L, t, dur, ctx):
    """3-4: enciclopedias puerta a puerta (unos tres meses) y una empresa de recogida de basura."""
    r4 = ctx.rel(4)
    if t < r4:
        a = sale(prog(t, 0.05, 0.4))
        puerta(L, 640, 450, 1.1 * a)
        libros(L, 1000, 640, 1.1 * rebote(prog(t, 0.3, 0.4)))
        L.texto(960, 150, "enciclopedias, puerta a puerta", 56, mezcla(FONDO, BLANCO, a), "black")
        g = rebote(prog(t, 1.4, 0.4))
        L.caja(1380, 380, 320 * g, 90 * g, relleno=PANEL, borde=CIAN, grosor=4, radio=26)
        L.texto(1380, 380, "~3 meses", 48 * g, CIAN, "black")
        return
    p = rebote(prog(t, r4, 0.45))
    cubo(L, 760, 500, 1.5 * p)
    cubo(L, 1100, 540, 1.2 * rebote(prog(t, r4 + 0.3, 0.45)), (90, 120, 150))
    L.texto(960, 150, "recogida de basura", 56, mezcla(FONDO, VERDE, p), "black")
    q = sale(prog(t, r4 + 1.0, 1.2))
    for i in range(4):  # las deudas van bajando
        factura(L, 1420 + (i % 2) * 140, 330 + (i // 2) * 170 + 60 * q, 0.85 * (1 - q), 0.1 - 0.08 * i)
    L.texto(1490, 720, "para ir pagando", 44, mezcla(FONDO, GRIS, sale(prog(t, r4 + 0.8, 0.4))), "extrabold")


def ambulante(L, t, dur, ctx):
    """5-6: venta ambulante desde un camión; 1972, el primer puesto, con una estantería de madera."""
    r6 = ctx.rel(6)
    if t < r6:
        a = sale(prog(t, 0.05, 0.4))
        x = -200 + 900 * sale(prog(t, 0.05, 1.6))
        camion(L, x, 480, 1.3, ctx.T, sale(prog(t, 1.8, 0.6)), NARANJA)
        L.texto(960, 160, "venta ambulante", 66, mezcla(FONDO, AMARILLO, a), "black")
        adulto(L, x + 330, 420, 0.32 * sale(prog(t, 0.6, 0.4)), mezcla(PANEL, CIAN, 0.5))
        for i in range(3):
            p = rebote(prog(t, 2.2 + 0.3 * i, 0.4))
            adulto(L, 1380 + i * 170, 420, 0.62 * p, mezcla(PANEL, [CIAN, VERDE, ROSA][i], 0.5))
    else:
        p = sale(prog(t, r6, 0.4))
        L.texto(960, 130, "1972", 100, mezcla(FONDO, AMARILLO, p), "black", literal=True)
        L.caja(960, 300, 1300 * p, 60, relleno=mezcla(MADERA, NARANJA, 0.3), radio=12)  # toldo del puesto
        for i in range(10):
            L.caja(960 - 585 + i * 130, 345, 120 * p, 30, relleno=PAPEL if i % 2 else NARANJA, radio=6)
        estanteria(L, 960, 545, 1100, 330, 1.0, 2, 4, sale(prog(t, r6 + 0.3, 1.6)))
        L.texto(960, 770, "su primer puesto: una estantería de madera", 44, mezcla(FONDO, BLANCO, p), "black")


def etiquetas(L, t, dur, ctx):
    """7-8: el problema eran las etiquetas: ponerle precio a cada producto le robaba demasiado tiempo."""
    r8 = ctx.rel(8)
    a = sale(prog(t, 0.05, 0.4))
    L.texto(960, 150, "El problema: las etiquetas", 68, mezcla(FONDO, AMARILLO, a), "black")
    precios = ["30", "45", "120", "75", "200", "60", "95", "150", "80", "35", "110", "250"]
    for i, s in enumerate(precios):
        p = rebote(prog(t, 0.6 + 0.12 * i, 0.4))
        x = 260 + (i % 6) * 280 + 30 * math.sin(ctx.T * 1.3 + i)
        y = 330 + (i // 6) * 170 + 20 * math.cos(ctx.T * 1.1 + i)
        etiqueta(L, x, y, s, 40, SURTIDO[i % len(SURTIDO)], p)
    if t > r8:
        g = rebote(prog(t, r8, 0.45))
        reloj(L, 960, 640, 100 * g, ctx.T, BLANCO, vel=9.0)
        L.texto(1400, 640, "horas y horas", 48 * g, ROJO, "black")


def mismo_precio(L, t, dur, ctx):
    """9-11: todo al mismo precio; 1977, Daiso, todo a 100 yenes; una sola moneda, sin hacer cuentas."""
    r10, r11 = ctx.rel(10), ctx.rel(11)
    if t < r10:
        a = sale(prog(t, 0.05, 0.4))
        for i in range(8):
            p = sale(prog(t, 0.4 + 0.1 * i, 0.5))
            x = 280 + i * 195
            producto(L, x, 540, TIPOS[i], 1.35, SURTIDO[i % len(SURTIDO)])
            etiqueta(L, x + 10, 640, "100", 36, AMARILLO, p)
        L.texto(960, 200, "todo, al mismo precio", 76, mezcla(FONDO, AMARILLO, a), "black")
    elif t < r11:
        p = sale(prog(t, r10, 0.4))
        L.texto(960, 130, "1977", 100, mezcla(FONDO, AMARILLO, p), "black", literal=True)
        tienda(L, 960, 450, 0.95 * rebote(prog(t, r10, 0.45)), "Daiso", (200, 50, 90))
        L.texto(960, 760, "todo a 100 yenes", 56, mezcla(FONDO, AMARILLO, sale(prog(t, r10 + 0.8, 0.4))), "black")
    else:
        g = rebote(prog(t, r11, 0.5))
        moneda(L, 700, 430, 250 * g, "100", PLATA, giro=0.0, sakura=True)
        L.texto(700, 740, "una sola moneda", 50 * g, BLANCO, "black")
        q = sale(prog(t, r11 + 1.2, 0.5))
        for i, s in enumerate(["37 + 58 + 112…", "¿cambio?"]):
            y = 330 + i * 110
            L.texto(1400, y, s, 50, mezcla(FONDO, GRIS, q), "black")
            tache = sale(prog(t, r11 + 1.6 + 0.3 * i, 0.4))
            if tache > 0:  # tachado del ancho del texto
                w = L.ancho_texto(s, 50, "black") + 30
                L.linea(1400 - w / 2, y, 1400 - w / 2 + w * tache, y, ROJO, 8)
        L.texto(1400, 600, "sin hacer cuentas", 52, mezcla(FONDO, VERDE, sale(prog(t, r11 + 2.2, 0.4))), "black")


def minimo(L, t, dur, ctx):
    """12: para él, 100 yenes era lo mínimo con lo que una economía y una empresa pueden sostenerse.

    Es su idea parafraseada, no una cita literal: va sin comillas (verificador, 8 dic)."""
    a = sale(prog(t, 0.05, 0.4))
    adulto(L, 400, 360, 1.0 * a, mezcla(PANEL, CIAN, 0.6))
    L.texto(400, 760, "Hirotake Yano", 40, mezcla(FONDO, GRIS, a), "black", literal=True)
    g = rebote(prog(t, 0.6, 0.45))
    L.caja(1180, 400, 1060 * g, 330 * g, relleno=PANEL, borde=AMARILLO, grosor=5, radio=40)
    L.texto(1180, 330, "100 yenes es lo mínimo", 50 * g, BLANCO, "black")
    L.texto(1180, 400, "para que una economía", 50 * g, BLANCO, "black")
    L.texto(1180, 470, "y una empresa se sostengan", 50 * g, BLANCO, "black")
    q = sale(prog(t, 2.5, 0.5))
    moneda(L, 1180, 670, 70 * q, "100", PLATA, sakura=True, tam=36)


def tope(L, t, dur, ctx):
    """13-15: el secreto estaba antes de comprar: un tope de 70 yenes por producto; después, de 80."""
    r14, r15 = ctx.rel(14), ctx.rel(15)
    if t < r14:
        a = sale(prog(t, 0.05, 0.4))
        L.texto(960, 300, "El secreto no era el precio", 64, mezcla(FONDO, GRIS, a), "black")
        g = rebote(prog(t, 1.6, 0.45))
        L.caja(960, 500, 1100 * g, 140 * g, relleno=AMARILLO, radio=40)
        L.texto(960, 500, "era lo que hacía antes de comprar", 50 * g, FONDO, "black")
        return
    a = sale(prog(t, r14, 0.4))
    L.texto(960, 120, "lo que pagaba por cada producto", 48, mezcla(FONDO, BLANCO, a), "black")
    base, alto_100 = 720, 520
    y100 = base - alto_100
    L.linea(420, y100, 1500, y100, mezcla(FONDO, GRIS, a), 4)
    L.texto(1600, y100, "100", 44, mezcla(FONDO, GRIS, a), "black")
    tope_v = 70 if t < r15 else 70 + 10 * sale(prog(t, r15, 0.8))
    y_tope = base - alto_100 * tope_v / 100
    L.linea(420, y_tope, 1500, y_tope, ROJO, 8)
    contar(L, 1640, y_tope, tope_v, 52, ROJO, " yenes")
    for i in range(6):  # productos cuyo coste tiene que quedar por debajo del tope
        x = 520 + i * 180
        h = alto_100 * (0.45 + 0.08 * ((i * 3) % 5)) * min(1.0, tope_v / 70 if t > r15 else 1.0)
        h = min(h, alto_100 * tope_v / 100 - 8)
        p = sale(prog(t, r14 + 0.3 + 0.1 * i, 0.5))
        L.caja(x, base - h * p / 2, 110, h * p, relleno=SURTIDO[i % len(SURTIDO)], radio=12)
    L.linea(420, base, 1500, base, BLANCO, 6)
    if t > r15:
        g = rebote(prog(t, r15 + 0.9, 0.4))
        L.texto(960, 770, "mejores productos, que se vendían más", 44 * g, VERDE, "black")


def primero_precio(L, t, dur, ctx):
    """16: primero, el precio; después, el producto."""
    a = rebote(prog(t, 0.05, 0.4))
    L.caja(600, 420, 560 * a, 200 * a, relleno=AMARILLO, radio=40)
    L.texto(600, 380, "primero", 44 * a, FONDO, "black")
    L.texto(600, 450, "el precio", 70 * a, FONDO, "black")
    b = rebote(prog(t, 0.8, 0.4))
    L.flecha(910, 420, 1010, 420, mezcla(FONDO, BLANCO, b), 10, 32)
    L.caja(1320, 420, 560 * b, 200 * b, relleno=PANEL, borde=CIAN, grosor=5, radio=40)
    L.texto(1320, 380, "después", 44 * b, CIAN, "black")
    L.texto(1320, 450, "el producto", 70 * b, CIAN, "black")


def cadena(L, t, dur, ctx):
    """17: 1990, la cadena; 2001, unas 2.000 tiendas en Japón, con unas 30 nuevas cada mes."""
    a = sale(prog(t, 0.05, 0.4))
    L.linea(300, 300, 1620, 300, mezcla(FONDO, GRIS, a), 6)
    for x, s, ini in ((420, "1990", 0.1), (1500, "2001", 2.0)):
        p = rebote(prog(t, ini, 0.4))
        L.circulo(x, 300, 22 * p, relleno=AMARILLO)
        L.texto(x, 220, s, 60 * p, AMARILLO, "black", literal=True)
    L.texto(420, 380, "nace la cadena", 40, mezcla(FONDO, BLANCO, a), "extrabold")
    q = sale(prog(t, 2.0, 2.2))
    contar(L, 1500, 470, 2000 * q, 110, BLANCO)
    L.texto(1500, 560, "tiendas en Japón", 44, mezcla(FONDO, GRIS, sale(prog(t, 2.0, 0.4))), "extrabold")
    for i in range(30):  # una tienda nueva tras otra
        p = rebote(prog(t, 3.2 + 0.06 * i, 0.3))
        L.caja(420 + (i % 15) * 56, 520 + (i // 15) * 70, 40 * p, 46 * p, relleno=mezcla(PANEL, (200, 50, 90), 0.8),
               radio=6)
    g = sale(prog(t, 4.4, 0.4))
    L.texto(800, 720, "≈ 30 nuevas al mes", 50, mezcla(FONDO, CIAN, g), "black")


def mundo(L, t, dur, ctx):
    """18: hace una década, unas 4.300 tiendas en el mundo, casi 50.000 productos y el 99 % de marca propia."""
    globo(L, 560, 440, 270 * sale(prog(t, 0.05, 0.6)), ctx.T * 0.3)
    datos = [(0.6, 4300, " tiendas", "en el mundo", AMARILLO), (2.6, 50000, " productos", "a la venta", CIAN),
             (4.4, 99, " %", "con su propia marca", NARANJA)]
    for i, (ini, v, suf, nota, c) in enumerate(datos):
        if t < ini:
            continue
        p = sale(prog(t, ini, 0.4))
        y = 230 + i * 200
        L.caja(1340, y, 760 * p, 170, relleno=PANEL, radio=34)
        contar(L, 1340, y - 20, v * sale(prog(t, ini, 1.2)), 66, c, suf, prefijo="≈ " if i < 2 else "")
        L.texto(1340, y + 50, nota, 36, mezcla(PANEL, GRIS, p), "extrabold")


ESCENAS = [(1, japon_70, "impacto"), (3, oficios, "barrido"), (5, ambulante, "barrido"), (7, etiquetas, "silbido"),
           (9, mismo_precio, "impacto"), (12, minimo, "barrido"), (13, tope, "silbido"),
           (16, primero_precio, "impacto"), (17, cadena, "barrido"), (18, mundo, "barrido")]

EFECTOS = [(2, 0.1, "toque"), (3, 1.4, "toque2"), (4, 0.1, "toque"), (6, 0.1, "impacto"), (8, 0.1, "toque"),
           (10, 0.1, "impacto"), (11, 0.1, "toque2"), (14, 0.1, "toque"), (15, 0.2, "toque2"), (17, 2.0, "toque"),
           (18, 0.6, "toque2")]

SILENCIOS = [(13, 0.4), (16, 0.3)]

MOSTRAR = {"jirotaque": "Hirotake", "daiso": "Daiso"}

CLAVES = {"japon": "cian", "hirotake": "amarillo", "yano": "amarillo", "deudas": "naranja",
          "etiquetas": "amarillo", "precio": "amarillo", "1977": "amarillo", "daiso": "naranja", "cien": "amarillo",
          "yenes": "amarillo", "moneda": "cian", "setenta": "naranja", "ochenta": "naranja", "producto": "cian",
          "1990": "amarillo", "2001": "amarillo"}

PLANOS = {}

PLANOS_REALES = []

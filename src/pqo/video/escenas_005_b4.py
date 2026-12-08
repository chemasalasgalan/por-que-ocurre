"""Bloque 4 del vídeo 005: el precio único apaga la comparación; la sorpresa y la urgencia."""
from __future__ import annotations

import math

from .escenas_001 import visto
from .escenas_004_apertura import FRESA, LIMON, MENTA, NARANJA_C, caja_registradora, mano, piruleta, titulo
from .escenas_005_apertura import (MADERA, MADERA_O, ORO, PANEL, PAPEL, ROSA, MORADO, SURTIDO, TIPOS, cabeza, cerebro,
                                   cesta, contar, cruz, dinero, etiqueta, ingles, local, moneda, pila, porcion, producto, tienda)
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave


def interruptor(L, x, y, e=1.0, encendido=1.0):
    """Interruptor deslizante: verde encendido, gris apagado."""
    k = e
    c = mezcla(GRIS, VERDE, encendido)
    L.caja(x, y, 200 * k, 96 * k, relleno=mezcla(FONDO, c, 0.6), radio=48 * k)
    L.circulo(x - 52 * k + 104 * k * encendido, y, 40 * k, relleno=BLANCO)


def cofre(L, x, y, e=1.0, abierto=0.0, T=0.0):
    """Cofre del tesoro; al abrirse salen destellos."""
    k = e
    if k <= 0.04:
        return
    if abierto > 0.2:
        for i in range(10):  # destellos
            a = -math.pi / 2 + (i - 4.5) * 0.28
            r = (220 + 30 * math.sin(T * 4 + i)) * k * abierto
            L.linea(x + math.cos(a) * 140 * k, y - 60 * k + math.sin(a) * 140 * k, x + math.cos(a) * r * 1.6,
                    y - 60 * k + math.sin(a) * r * 1.4, mezcla(FONDO, AMARILLO, 0.6 * abierto), 8 * k)
    if abierto < 0.15:  # tapa cerrada, abombada
        L.caja(x, y - 60 * k, 380 * k, 110 * k, relleno=MADERA, radio=40 * k)
    else:  # tapa abierta hacia atrás, sujeta al borde de arriba
        alto = 150 * k * abierto
        L.poligono([(x - 190 * k, y - 40 * k), (x + 190 * k, y - 40 * k), (x + 165 * k, y - 40 * k - alto),
                    (x - 165 * k, y - 40 * k - alto)], MADERA)
        L.elipse(x, y - 40 * k, 175 * k, 30 * k, relleno=mezcla(ORO, BLANCO, 0.3))
    L.caja(x, y + 60 * k, 380 * k, 200 * k, relleno=MADERA_O, radio=20 * k)
    for dx in (-130, 130):
        L.caja(x + dx * k, y + 60 * k, 30 * k, 200 * k, relleno=ORO, radio=4 * k)
    L.caja(x, y - 10 * k, 60 * k, 60 * k, relleno=ORO, radio=10 * k)


def lista(L, x, y, lineas, e=1.0, tachadas=0):
    """Lista de la compra en papel."""
    k = e
    if k <= 0.04:
        return
    L.caja(x, y, 280 * k, 360 * k, relleno=PAPEL, radio=14 * k)
    L.texto(x, y - 130 * k, "lista", 34 * k, GRIS, "black")
    for i, s in enumerate(lineas):
        yy = y - 60 * k + i * 70 * k
        L.texto(x - 100 * k, yy, s, 34 * k, FONDO, "black", "lm")
        if i < tachadas:
            visto(L, x + 100 * k, yy, 40 * k, 1.0)


# --- escenas ---------------------------------------------------------------
def apaga(L, t, dur, ctx):
    """1: un precio único apaga la comparación del cerebro."""
    off = suave(prog(t, 1.6, 0.6))
    cabeza(L, 700, 400, 1.0 * sale(prog(t, 0.05, 0.4)), mezcla(PANEL, CIAN, 0.5))
    cerebro(L, 700, 380, 0.95, 1 - 0.85 * off)
    interruptor(L, 1360, 420, 1.4 * rebote(prog(t, 0.4, 0.4)), 1 - off)
    L.texto(1360, 280, "comparar", 56, mezcla(FONDO, BLANCO, sale(prog(t, 0.5, 0.4))), "black")
    L.texto(1360, 560, "apagado", 52, mezcla(FONDO, ROJO, off), "black")


def super_vs(L, t, dur, ctx):
    """2-3: en el súper miras, comparas y haces cuentas; en la tienda de todo a un euro ya sabes el precio."""
    r3 = ctx.rel(3)
    a = sale(prog(t, 0.05, 0.4))
    L.caja(540, 450, 760, 560, relleno=PANEL, radio=30)
    L.texto(540, 220, "supermercado", 52, mezcla(PANEL, BLANCO, a), "black")
    for i in range(3):
        p = rebote(prog(t, 0.3 + 0.2 * i, 0.4))
        x = 330 + i * 210
        producto(L, x, 560, ["bote", "caja", "tarro"][i], 1.3 * p, [CIAN, NARANJA, VERDE][i])
        etiqueta(L, x + 10, 620, "?", 40, GRIS, p, literal=True)
    for i, s in enumerate(["+", "−", "×", "÷"]):
        q = (ctx.T * 0.6 + i / 4) % 1
        L.texto(300 + i * 160, 350 - 60 * q, s, 60, mezcla(PANEL, AMARILLO, 1 - q), "black", literal=True)
    if t > r3:
        p = sale(prog(t, r3, 0.4))
        L.caja(1380, 450, 760 * p, 560, relleno=PANEL, borde=AMARILLO, grosor=4, radio=30)
        L.texto(1380, 220, "todo a 1 €", 52 * p, AMARILLO, "black")
        for i in range(3):
            q = rebote(prog(t, r3 + 0.3 + 0.15 * i, 0.4))
            x = 1170 + i * 210
            producto(L, x, 560, ["bote", "caja", "tarro"][i], 1.3 * q, [CIAN, NARANJA, VERDE][i])
            etiqueta(L, x + 10, 620, local(1), 34, AMARILLO, q)
        visto(L, 1380, 680 + 0, 60, sale(prog(t, r3 + 1.4, 0.5)))


def lo_quieres(L, t, dur, ctx):
    """4-5: dejas de preguntar cuánto cuesta y te preguntas si lo quieres; a un euro, casi todo merece la pena."""
    r5 = ctx.rel(5)
    a = rebote(prog(t, 0.05, 0.45))
    L.caja(560, 300, 640 * a, 140 * a, relleno=PANEL, borde=GRIS, grosor=4, radio=40)
    L.texto(560, 300, "¿cuánto cuesta?", 58 * a, GRIS, "black")
    tache = sale(prog(t, 1.4, 0.4))
    if tache > 0:  # tachado del ancho del texto
        w = L.ancho_texto("¿cuánto cuesta?", 58, "black") + 30
        L.linea(560 - w / 2, 300, 560 - w / 2 + w * tache, 300, ROJO, 12)
    b = rebote(prog(t, 2.0, 0.45))
    L.caja(1360, 300, 640 * b, 140 * b, relleno=PANEL, borde=AMARILLO, grosor=5, radio=40)
    L.texto(1360, 300, "¿lo quiero?", 64 * b, AMARILLO, "black")
    if t > r5:
        for i in range(5):
            p = rebote(prog(t, r5 + 0.2 * i, 0.4))
            x = 400 + i * 280
            producto(L, x, 640, ["globo", "taza", "vela", "regalo", "estrella"][i], 1.0 * p, SURTIDO[i])
            visto(L, x + 70, 520, 44, sale(prog(t, r5 + 0.3 + 0.2 * i, 0.4)))
        L.texto(960, 760, "a un euro, casi todo merece la pena", 46, mezcla(FONDO, VERDE, sale(prog(t, r5, 0.4))), "black")


def vuelve(L, t, dur, ctx):
    """6-7: les interesa que vuelvas mucho y gastes poco; entras a por algo y sales con dos cosas más."""
    r7 = ctx.rel(7)
    if t < r7:
        a = sale(prog(t, 0.05, 0.4))
        L.texto(960, 140, "que vuelvas mucho, aunque gastes poco", 56, mezcla(FONDO, BLANCO, a), "black")
        dias = "MTWTFSS" if ingles() else "LMXJVSD"  # iniciales de los días, dibujadas tal cual
        for i, d in enumerate(dias):
            p = rebote(prog(t, 0.4 + 0.15 * i, 0.4))
            x = 360 + i * 200
            L.caja(x, 420, 160 * p, 180 * p, relleno=PANEL, borde=GRIS, grosor=3, radio=20)
            L.texto(x, 360, d, 40 * p, GRIS, "black", literal=True)
            if i % 2 == 0:
                moneda(L, x, 450, 40 * p, local(1), ORO, tam=24)
        return
    a = sale(prog(t, r7, 0.4))
    lista(L, 460, 450, ["pilas"], 1.1 * a, 1)
    L.texto(460, 720, "entras a por algo", 44, mezcla(FONDO, GRIS, a), "black")
    q = sale(prog(t, r7 + 1.6, 0.5))
    L.flecha(700, 450, 700 + 260 * q, 450, mezcla(FONDO, BLANCO, q), 10, 30)
    cesta(L, 1380, 480, 1.2 * rebote(prog(t, r7 + 1.8, 0.45)),
          [("caja", (90, 90, 100)), ("vela", ROSA), ("globo", AMARILLO)])
    g = rebote(prog(t, r7 + 2.8, 0.4))
    L.circulo(1640, 300, 70 * g, relleno=NARANJA)
    L.texto(1640, 300, "+2", 70 * g, FONDO, "black", literal=True)
    L.texto(1380, 740, "sales con tres", 44, mezcla(FONDO, NARANJA, sale(prog(t, r7 + 2.8, 0.4))), "black")


def sorpresa(L, t, dur, ctx):
    """8-9: la segunda arma es la sorpresa; un caso de Stanford: a Daiso se va por el gusto de descubrir cosas."""
    r9 = ctx.rel(9)
    if t < r9:
        a = rebote(prog(t, 0.05, 0.45))
        L.texto(960, 240, "La segunda arma:", 60, mezcla(FONDO, GRIS, sale(prog(t, 0.05, 0.4))), "black")
        L.texto(960, 380, "la sorpresa", 110 * a, AMARILLO, "black")
        producto(L, 960, 700, "regalo", 2.0 * rebote(prog(t, 0.6, 0.45)), ROSA)
        return
    a = sale(prog(t, r9, 0.4))
    L.caja(620, 450, 520 * a, 600 * a, relleno=PAPEL, radio=16)
    L.texto(620, 220, "Stanford", 44 * a, (140, 30, 40), "black", literal=True)
    L.texto(620, 280, "caso de estudio", 34 * a, GRIS, "extrabold")
    for j in range(6):
        L.linea(420, 360 + j * 50, 420 + (380 - 60 * (j % 3)) * a, 360 + j * 50, (190, 190, 200), 9)
    g = rebote(prog(t, r9 + 1.4, 0.45))
    L.caja(1340, 360, 620 * g, 130 * g, relleno=PANEL, borde=AMARILLO, grosor=4, radio=40)
    L.texto(1340, 360, "Daiso", 64 * g, AMARILLO, "black", literal=True)
    q = sale(prog(t, r9 + 2.4, 0.4))
    L.texto(1340, 520, "se va por el gusto", 52, mezcla(FONDO, BLANCO, q), "black")
    L.texto(1340, 590, "de descubrir cosas", 52, mezcla(FONDO, BLANCO, q), "black")


def tesoro(L, t, dur, ctx):
    """10: es como buscar un tesoro: nunca sabes qué vas a encontrar."""
    ab = sale(prog(t, 0.8, 0.8))
    cofre(L, 960, 520, 1.3 * rebote(prog(t, 0.05, 0.45)), ab, ctx.T)
    if ab > 0.5:
        for i in range(5):
            p = sale(prog(t, 1.4 + 0.15 * i, 0.8))
            ang = -math.pi / 2 + (i - 2) * 0.55
            producto(L, 960 + math.cos(ang) * 330 * p, 420 + math.sin(ang) * 240 * p, TIPOS[i + 2] if i != 2 else "estrella",
                     0.8 * p, SURTIDO[i])
    L.texto(960, 770, "nunca sabes qué vas a encontrar", 50, mezcla(FONDO, AMARILLO, sale(prog(t, 1.2, 0.4))), "black")


def action(L, t, dur, ctx):
    """11-13: al extremo: Action, de origen neerlandés, más de 100 tiendas en España, unos 150 productos nuevos cada semana;
    más de dos tercios de lo que vende cuesta menos de 2 €."""
    r12, r13 = ctx.rel(12), ctx.rel(13)
    if t < r12:
        a = rebote(prog(t, 0.05, 0.45))
        L.caja(960, 440, 900 * a, 200 * a, relleno=ROJO, radio=50)
        L.texto(960, 440, "al extremo", 100 * a, BLANCO, "black")
        return
    if t < r13:
        p = sale(prog(t, r12, 0.4))
        tienda(L, 480, 400, 0.85 * rebote(prog(t, r12, 0.45)), "Action", (30, 90, 170), semilla=5)
        L.texto(480, 680, "origen neerlandés", 40, mezcla(FONDO, GRIS, p), "extrabold")
        L.texto(480, 750, "más de 100 tiendas en España", 46, mezcla(FONDO, BLANCO, p), "black")
        q = sale(prog(t, r12 + 2.2, 0.4))
        L.caja(1380, 560, 820, 30, relleno=(70, 80, 96), radio=14)
        for i in range(7):
            x = 1000 + ((ctx.T * 180 + i * 125) % 800)
            producto(L, x, 544, TIPOS[i % 8], 0.7 * q, SURTIDO[i % len(SURTIDO)])
        contar(L, 1380, 300, 150 * sale(prog(t, r12 + 2.2, 1.2)), 110, AMARILLO)
        L.texto(1380, 400, "productos nuevos cada semana", 42, mezcla(FONDO, BLANCO, q), "black")
        return
    a = sale(prog(t, r13, 0.4))
    L.circulo(700, 450, 240 * a, relleno=mezcla(FONDO, GRIS, 0.4))
    porcion(L, 700, 450, 240 * a, (2 / 3) * sale(prog(t, r13 + 0.3, 1.0)), VERDE)
    L.texto(1350, 360, "más de 2/3", 90, mezcla(FONDO, VERDE, a), "black")
    L.texto(1350, 470, "de lo que vende", 46, mezcla(FONDO, BLANCO, a), "black")
    g = rebote(prog(t, r13 + 1.2, 0.45))
    etiqueta(L, 1350, 600, "< " + dinero(2, "€"), 64, AMARILLO, g)


def hoy(L, t, dur, ctx):
    """14: si puede no estar la semana que viene, lo coges hoy."""
    a = sale(prog(t, 0.05, 0.4))
    for i, (s, c) in enumerate((("hoy", VERDE), ("la semana que viene", GRIS))):
        x = 560 + i * 800
        L.caja(x, 430, 560, 420, relleno=PANEL, borde=c, grosor=4, radio=30)
        L.texto(x, 270, s, 50, mezcla(PANEL, c, a), "black")
    producto(L, 560, 560, "taza", 2.2 * a, ROSA)
    q = sale(prog(t, 1.0, 0.6))
    producto(L, 1360, 560, "taza", 2.2 * (1 - q), ROSA)
    if q > 0.8:
        L.texto(1360, 470, "?", 120, mezcla(PANEL, GRIS, q), "black", literal=True)
    g = sale(prog(t, 1.8, 0.5))
    mano(L, 560, 700 - 80 * g, 0.7 * g)


def caramelos(L, t, dur, ctx):
    """15: el mismo mecanismo que los caramelos junto a la caja: barato, a la vista y en el momento justo."""
    a = sale(prog(t, 0.05, 0.45))
    caja_registradora(L, 480, 480, 1.1 * a, 0.6 + 0.4 * math.sin(ctx.T * 3))
    for i, c in enumerate((FRESA, LIMON, MENTA, NARANJA_C, FRESA)):
        p = rebote(prog(t, 0.4 + 0.12 * i, 0.4))
        piruleta(L, 840 + i * 85, 450 - (i % 2) * 40, 0.55 * p, c, envuelta=True, flor_arriba=True)
    L.caja(1010, 640, 480, 50, relleno=(120, 90, 70), radio=12)
    for i, (s, c) in enumerate((("barato", AMARILLO), ("a la vista", CIAN), ("en el momento justo", NARANJA))):
        g = rebote(prog(t, 1.6 + 0.6 * i, 0.4))
        L.caja(1590, 300 + i * 130, 500 * g, 100 * g, relleno=mezcla(FONDO, c, 0.9), radio=30)
        L.texto(1590, 300 + i * 130, s, 44 * g, FONDO, "black")
    L.texto(760, 765, "como los caramelos junto a la caja", 46, mezcla(FONDO, BLANCO, sale(prog(t, 0.6, 0.4))), "black")


def sumadas(L, t, dur, ctx):
    """16: nadie piensa una compra de un euro; sumadas, dan mucho dinero."""
    a = sale(prog(t, 0.05, 0.4))
    moneda(L, 480, 400, 140 * a, local(1), ORO)
    L.texto(480, 610, "no se piensa", 48, mezcla(FONDO, GRIS, a), "black")
    q = suave(prog(t, 1.6, 3.0))
    for k in range(6):
        pila(L, 980 + k * 150, 700, 3 + 15 * q * (0.6 + 0.4 * ((k * 7) % 5) / 4), 0.6, ORO)
    L.texto(1350, 160, "sumadas, mucho dinero", 56, mezcla(FONDO, AMARILLO, sale(prog(t, 2.4, 0.4))), "black")


def enemigo(L, t, dur, ctx):
    """17: este negocio tiene un enemigo muy peligroso, y no es otra tienda."""
    a = sale(prog(t, 0.05, 0.6))
    L.circulo(960, 430, 260 * a, relleno=mezcla(FONDO, ROJO, 0.25))
    L.texto(960, 430, "?", 260 * a, mezcla(FONDO, ROJO, 0.9), "black", literal=True)
    L.texto(960, 120, "un enemigo muy peligroso", 60, mezcla(FONDO, BLANCO, a), "black")
    g = sale(prog(t, 2.4, 0.4))
    tienda(L, 1600, 500, 0.45 * g, "", GRIS, semilla=1)
    cruz(L, 1600, 500, 120, sale(prog(t, 2.8, 0.4)), ROJO, 12)
    L.texto(1600, 720, "no es otra tienda", 40, mezcla(FONDO, GRIS, g), "black")


ESCENAS = [(1, apaga, "impacto"), (2, super_vs, "barrido"), (4, lo_quieres, "barrido"), (6, vuelve, "barrido"),
           (8, sorpresa, "silbido"), (10, tesoro, "impacto"), (11, action, "barrido"), (14, hoy, "barrido"),
           (15, caramelos, "barrido"), (16, sumadas, "barrido"), (17, enemigo, "silbido")]

EFECTOS = [(1, 1.6, "impacto"), (3, 1.4, "toque2"), (4, 1.4, "toque"), (4, 2.0, "toque2"), (7, 2.8, "toque"),
           (9, 1.4, "toque2"), (10, 0.8, "impacto"), (12, 2.2, "toque"), (13, 1.2, "toque2"), (15, 1.6, "toque"),
           (16, 2.4, "toque2")]

SILENCIOS = [(8, 0.3), (17, 0.5)]

MOSTRAR = {"daiso": "Daiso", "acshon": "Action"}

CLAVES = {"cerebro": "cian", "comparacion": "cian", "quieres": "amarillo", "euro": "amarillo", "sorpresa": "amarillo",
          "stanford": "cian", "daiso": "naranja", "tesoro": "amarillo", "action": "naranja",
          "cincuenta": "amarillo", "tercios": "amarillo", "hoy": "naranja", "caramelos": "naranja",
          "enemigo": "naranja"}

PLANOS = {7: (1.1, 960, 700)}

PLANOS_REALES = [
    {"linea": 2, "dura": 4.0, "archivo": "Supermarket_Grocery_Products_(13083756734).webm", "desde": 5.4,
     "credito": "Vídeo: USDA, Lance Cheung (dominio público)",
     "credito_en": "Footage: USDA, Lance Cheung (public domain)"},
]

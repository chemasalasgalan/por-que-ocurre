"""Bloque 3 del vídeo 005: lo que te trae y lo que paga las facturas; márgenes y gastos."""
from __future__ import annotations

import math

from .escenas_004_apertura import titulo
from .escenas_005_apertura import (MORADO, ORO, PANEL, PAPEL, ROSA, BILLETE, billete, cabeza, contar, cruz, dinero,
                                   estanteria, etiqueta, factura, moneda, porcion, producto, tienda)
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave

BASICOS = (["bote", "rollo", "caja", "bote", "rollo", "caja"], [CIAN, (232, 232, 238), NARANJA])
CAPRICHOS = (["globo", "estrella", "regalo", "vela", "globo", "regalo"], [ROSA, AMARILLO, MORADO, ROJO])


def maquina(L, x, y, e=1.0, T=0.0, color=MORADO):
    """Máquina de pachinko genérica: cristal con clavos y bolitas que caen."""
    k = e
    if k <= 0.04:
        return
    L.caja(x, y, 220 * k, 400 * k, relleno=color, radio=22 * k)
    L.caja(x, y - 175 * k, 180 * k, 34 * k, relleno=mezcla(color, BLANCO, 0.3), radio=10 * k)
    for i in range(5):
        L.circulo(x - 72 * k + i * 36 * k, y - 175 * k, 8 * k,
                  relleno=AMARILLO if (int(T * 6) + i) % 2 else mezcla(color, FONDO, 0.3))
    L.circulo(x, y - 40 * k, 92 * k, relleno=mezcla(FONDO, CIAN, 0.18), borde=mezcla(color, BLANCO, 0.5), grosor=5 * k)
    for i in range(5):
        for j in range(4):
            L.circulo(x - 60 * k + j * 40 * k + (i % 2) * 20 * k, y - 100 * k + i * 30 * k, 4 * k, relleno=GRIS)
    for b in range(3):
        q = (T * 0.7 + b / 3) % 1
        L.circulo(x - 50 * k + b * 50 * k + 18 * math.sin(q * 12 + b) * k, y - 120 * k + 160 * q * k, 9 * k,
                  relleno=(220, 224, 232))
    L.caja(x, y + 120 * k, 160 * k, 60 * k, relleno=mezcla(color, FONDO, 0.35), radio=12 * k)


def prensa(L, x, y, w, e=1.0, apriete=0.0):
    """Prensa que baja sobre la caja de los gastos (ancho `w`, base en `y`); `apriete` 0-1."""
    k = e
    alto = 240 * k * (1 - 0.5 * apriete)
    L.caja(x, y + 16 * k, w + 140 * k, 32 * k, relleno=GRIS, radio=8 * k)
    L.caja(x, y - alto / 2, w, alto, relleno=ROJO, radio=14 * k)
    L.texto(x, y - alto / 2, "gastos", 64 * k * (1 - 0.3 * apriete), BLANCO, "black")
    tope = y - alto
    L.caja(x, tope - 22 * k, w + 100 * k, 44 * k, relleno=(170, 178, 190), radio=8 * k)
    L.caja(x, tope - 160 * k, 46 * k, 236 * k, relleno=(150, 160, 175), radio=8 * k)
    L.caja(x, tope - 280 * k, 260 * k, 30 * k, relleno=(150, 160, 175), radio=12 * k)
    for lado in (-1, 1):  # flechas que aprietan
        L.flecha(x + lado * (w / 2 + 120 * k), tope - 120 * k, x + lado * (w / 2 + 120 * k), tope - 20 * k,
                 mezcla(FONDO, ROJO, 0.4 + 0.6 * apriete), 8 * k, 26 * k)


def pieza(L, x, y, w, h, color, texto, e=1.0, hueco=False):
    """Pieza de puzle sencilla: caja con un saliente redondo a la derecha."""
    if e <= 0.04:
        return
    if hueco:
        L.caja(x, y, w * e, h * e, borde=mezcla(FONDO, AMARILLO, 0.8), grosor=5, radio=20)
        L.texto(x, y, "?", 90 * e, AMARILLO, "black", literal=True)
        return
    L.caja(x, y, w * e, h * e, relleno=color, radio=20)
    L.circulo(x + w * e / 2, y, 34 * e, relleno=color)
    L.texto(x, y, texto, 38 * e, FONDO, "black")


# --- escenas ---------------------------------------------------------------
def dos_baldas(L, t, dur, ctx):
    """1-3: no todo deja el mismo dinero: básicos que te hacen entrar y caprichos con mucho más margen.

    Las dos baldas, vacías y con el mismo precio, están desde el primer segundo: es el arranque
    del Short «margen» y no puede empezar con la pantalla vacía."""
    r2, r3 = ctx.rel(2), ctx.rel(3)
    titulo(L, t, "No todo deja el mismo dinero", 120, 64, BLANCO)
    for i, (x, r, tipos) in enumerate(((540, r2, BASICOS), (1380, r3, CAPRICHOS))):
        llenar = sale(prog(t, r, 1.4)) if t > r else 0.0
        estanteria(L, x, 470, 640, 400, rebote(prog(t, 0.05 + 0.2 * i, 0.45)), 2, i, llenar, *tipos)
        etiqueta(L, x, 212, "1 €", 46, AMARILLO, sale(prog(t, 0.45 + 0.2 * i, 0.4)), literal=False)
    if t > r2:
        p = sale(prog(t, r2, 0.4))
        L.texto(540, 720, "te hacen entrar", 50, mezcla(FONDO, CIAN, p), "black")
        L.texto(540, 770, "limpieza · papel · comida", 34, mezcla(FONDO, GRIS, p), "extrabold")
    if t > r3:
        p = sale(prog(t, r3, 0.4))
        L.texto(1380, 720, "mucho más margen", 50, mezcla(FONDO, AMARILLO, p), "black")
        L.texto(1380, 770, "fiesta · temporada · regalo", 34, mezcla(FONDO, GRIS, p), "extrabold")


def sin_referencia(L, t, dur, ctx):
    """4-5: sin precio de referencia nadie compara; los básicos te traen, los caprichos pagan las facturas."""
    r5 = ctx.rel(5)
    if t < r5:
        a = sale(prog(t, 0.05, 0.4))
        cabeza(L, 560, 360, 0.9 * a, mezcla(PANEL, CIAN, 0.5))
        L.texto(560, 340, "?", 140 * a, mezcla(FONDO, GRIS, 0.2), "black", literal=True)
        producto(L, 1260, 680, "globo", 2.4 * rebote(prog(t, 0.4, 0.45)), ROSA)
        etiqueta(L, 1470, 420, "¿?", 50, GRIS, sale(prog(t, 0.9, 0.4)), literal=True)
        L.texto(960, 120, "¿Cuánto debería costar esto?", 56, mezcla(FONDO, BLANCO, a), "black")
        L.texto(1560, 640, "nadie compara", 52, mezcla(FONDO, AMARILLO, sale(prog(t, 2.2, 0.4))), "black")
        return
    for i, (s1, s2, c, tipos) in enumerate((("Los básicos", "te traen", CIAN, BASICOS[0]),
                                            ("Los caprichos", "pagan las facturas", AMARILLO, CAPRICHOS[0]))):
        p = rebote(prog(t, r5 + 1.4 * i, 0.45))
        x = 560 + i * 800
        L.caja(x, 450, 680 * p, 500 * p, relleno=PANEL, borde=c, grosor=5, radio=40)
        for j in range(3):
            producto(L, x - 160 + j * 160, 520, tipos[j], 1.1 * p,
                     (BASICOS if i == 0 else CAPRICHOS)[1][j % 3])
        L.texto(x, 270, s1, 56 * p, c, "black")
        L.texto(x, 610, s2, 50 * p, BLANCO, "black")


def analisis(L, t, dur, ctx):
    """6-7: se nota en los números: un análisis de cuánto se quedan de cada venta antes de pagar los gastos."""
    r7 = ctx.rel(7)
    a = rebote(prog(t, 0.05, 0.45))
    L.caja(960, 150, 900 * a, 110 * a, relleno=PANEL, borde=AMARILLO, grosor=4, radio=40)
    L.texto(960, 150, "Se nota en los números", 58 * a, AMARILLO, "black")
    if t > r7:
        p = sale(prog(t, r7, 0.4))
        L.caja(500, 480, 400 * p, 500 * p, relleno=PAPEL, radio=16)
        for j in range(4):
            L.caja(500 - 90 + j * 60, 560 - 40 * j, 40 * p, (80 + 40 * j) * p, relleno=mezcla(PAPEL, CIAN, 0.7), radio=6)
        for j in range(3):
            L.linea(370, 300 + j * 34, 370 + 260 * p, 300 + j * 34, (190, 190, 200), 8)
        billete(L, 1320, 420, 2.0 * p)
        g = sale(prog(t, r7 + 1.6, 0.5))
        if g > 0:  # la parte del billete con la que se queda la tienda
            L.caja(1320 + 230 - 115 * g, 420, 230 * g, 220, relleno=mezcla(BILLETE, AMARILLO, 0.8), radio=12)
        L.texto(1320, 620, "lo que se queda de cada venta", 44, mezcla(FONDO, AMARILLO, g), "black")
        L.texto(1320, 690, "antes de pagar sus gastos", 40, mezcla(FONDO, GRIS, g), "extrabold")


def barras(L, t, dur, ctx):
    """8-9: Walmart, unos 25 céntimos de cada dólar; las dos grandes cadenas de un dólar de EE. UU., 30-36; Dollarama, 45."""
    r9 = ctx.rel(9)
    L.texto(960, 110, "céntimos que se quedan de cada dólar, antes de gastos", 44,
            mezcla(FONDO, GRIS, sale(prog(t, 0.05, 0.4))), "extrabold")
    filas = [(0.2, "Walmart", 25, None, GRIS, True), (2.4, "2 cadenas de un dólar (EE. UU.)", 30, 36, CIAN, False),
             (r9, "Dollarama", 45, None, AMARILLO, True)]
    x0, escala = 760, 20
    for i, (ini, nombre, v, v2, c, lit) in enumerate(filas):
        if t < ini:
            continue
        p = sale(prog(t, ini, 0.9))
        y = 270 + i * 190
        L.texto(x0 - 30, y, nombre, 40, mezcla(FONDO, BLANCO, sale(prog(t, ini, 0.3))), "black", "rm", literal=lit)
        L.caja(x0 + v * escala * p / 2, y, v * escala * p, 100, relleno=c, radio=14)
        if v2:
            q = sale(prog(t, ini + 0.9, 0.6))
            L.caja(x0 + v * escala + (v2 - v) * escala * q / 2, y, (v2 - v) * escala * q, 100,
                   relleno=mezcla(FONDO, c, 0.45), radio=14)
            L.texto(x0 + v2 * escala + 30, y, f"{v}–{v2}", 56, mezcla(FONDO, c, q), "black", "lm")
        else:
            contar(L, x0 + v * escala * p + 70, y, v * p, 56, c)


def gastos(L, t, dur, ctx):
    """10-12: casi la mitad es margen antes de sueldos, alquiler y luz; los gastos se aprietan: unos 15 céntimos."""
    r11, r12 = ctx.rel(11), ctx.rel(12)
    if t < r11:
        g = rebote(prog(t, 0.05, 0.45))
        moneda(L, 560, 430, 230 * g, "", mezcla(ORO, GRIS, 0.6))
        porcion(L, 560, 430, 230 * g * 0.88, 0.45 * sale(prog(t, 0.6, 1.0)), AMARILLO)
        q = sale(prog(t, 1.4, 0.4))
        L.texto(1300, 280, "casi la mitad", 64, mezcla(FONDO, AMARILLO, q), "black")
        L.texto(1300, 360, "es margen…", 56, mezcla(FONDO, BLANCO, q), "black")
        for i, s in enumerate(["sueldos", "alquileres", "luz"]):
            p = rebote(prog(t, 2.4 + 0.4 * i, 0.4))
            L.caja(1300, 480 + i * 100, 360 * p, 80 * p, relleno=PANEL, borde=ROJO, grosor=3, radio=26)
            L.texto(1300, 480 + i * 100, s, 40 * p, ROJO, "black")
        L.texto(1300, 770, "…antes de pagar esto", 40, mezcla(FONDO, GRIS, sale(prog(t, 2.2, 0.4))), "extrabold")
        return
    if t < r12:
        ap = suave(prog(t, r11 + 0.3, 1.2))
        prensa(L, 960, 700, 600, 1.0, ap)
        L.texto(960, 120, "aprietan los gastos", 66, mezcla(FONDO, ROJO, sale(prog(t, r11, 0.4))), "black")
        return
    a = sale(prog(t, r12, 0.4))
    L.texto(960, 120, "Dollarama · último trimestre", 50, mezcla(FONDO, BLANCO, a), "black")
    g = rebote(prog(t, r12 + 0.3, 0.45))
    moneda(L, 560, 450, 230 * g, "", mezcla(ORO, GRIS, 0.6))
    porcion(L, 560, 450, 230 * g * 0.88, 0.15 * sale(prog(t, r12 + 0.9, 1.0)), ROJO)
    contar(L, 1300, 380, 15 * sale(prog(t, r12 + 0.9, 1.0)), 110, ROJO, " cént.")
    L.texto(1300, 480, "de cada dólar", 44, mezcla(FONDO, BLANCO, a), "black")
    L.texto(1300, 560, "sueldos, tiendas y administración", 36, mezcla(FONDO, GRIS, a), "extrabold")


def pachinko(L, t, dur, ctx):
    """13: en Japón, Daiso abrió muchas tiendas en antiguos salones de pachinko."""
    a = sale(prog(t, 0.05, 0.4))
    L.texto(960, 110, "antiguos salones de pachinko", 58, mezcla(FONDO, BLANCO, a), "black")
    cambio = suave(prog(t, 2.6, 1.2))
    for i in range(5):
        p = rebote(prog(t, 0.2 + 0.12 * i, 0.4))
        x = 360 + i * 300
        if cambio < 0.5:
            maquina(L, x, 470, 0.95 * p * (1 - cambio * 2) + 0.001, ctx.T + i * 0.3,
                    [MORADO, ROJO, NARANJA, CIAN, ROSA][i])
    if cambio >= 0.5:
        estanteria(L, 960, 470, 1500, 440, 1.0, 3, 2, (cambio - 0.5) * 2)
        L.texto(960, 770, "ahora: una tienda", 48, mezcla(FONDO, AMARILLO, (cambio - 0.5) * 2), "black")


def ahorro(L, t, dur, ctx):
    """14-15: un precio único ahorra trabajo; margen alto y gastos bajos: de ahí salen los 18 céntimos."""
    r15 = ctx.rel(15)
    if t < r15:
        a = sale(prog(t, 0.05, 0.4))
        L.texto(960, 120, "un precio único ahorra trabajo", 58, mezcla(FONDO, BLANCO, a), "black")
        for i, s in enumerate(["0,95", "1,10", "-20 %"]):
            p = rebote(prog(t, 0.6 + 0.2 * i, 0.4))
            x = 520 + i * 440
            etiqueta(L, x, 400, s, 56, [CIAN, NARANJA, ROJO][i], p, literal=False)
            cruz(L, x, 400, 110, sale(prog(t, 1.8 + 0.25 * i, 0.4)), ROJO, 14)
        L.texto(960, 620, "sin etiquetas que cambiar ni ofertas que calcular", 46,
                mezcla(FONDO, VERDE, sale(prog(t, 2.6, 0.4))), "black")
        return
    piezas = [(r15, "margen alto", AMARILLO), (r15 + 1.0, "gastos bajos", CIAN)]
    for i, (ini, s, c) in enumerate(piezas):
        p = rebote(prog(t, ini, 0.45))
        x = 420 + i * 560
        L.caja(x, 440, 440 * p, 150 * p, relleno=c, radio=40)
        L.texto(x, 440, s, 52 * p, FONDO, "black")
    g = sale(prog(t, r15 + 0.6, 0.4))
    L.texto(700, 440, "+", 90, mezcla(FONDO, BLANCO, g), "black", literal=True)
    L.texto(1260, 440, "=", 90, mezcla(FONDO, BLANCO, sale(prog(t, r15 + 1.6, 0.4))), "black", literal=True)
    q = rebote(prog(t, r15 + 2.0, 0.45))
    moneda(L, 1580, 440, 150 * q, "18", ORO)
    L.texto(1580, 650, "céntimos de cada dólar", 40, mezcla(FONDO, AMARILLO, q), "black")


def en_tu_cabeza(L, t, dur, ctx):
    """16: falta la pieza más importante, y no está en la tienda: está en tu cabeza."""
    piezas = [("comprar barato", VERDE), ("la estantería", AMARILLO), ("gastos bajos", CIAN)]
    for i, (s, c) in enumerate(piezas):
        p = rebote(prog(t, 0.1 + 0.2 * i, 0.4))
        pieza(L, 380 + i * 400, 330, 330, 150, c, s, p)
    pieza(L, 1580, 330, 330, 150, None, "", rebote(prog(t, 0.9, 0.4)), hueco=True)
    if t > 2.6:
        g = rebote(prog(t, 2.6, 0.5))
        cabeza(L, 1580, 560, 0.45 * g, mezcla(PANEL, CIAN, 0.5))
        L.texto(860, 600, "la pieza que falta está en tu cabeza", 50 * g, AMARILLO, "black")


ESCENAS = [(1, dos_baldas, "impacto"), (4, sin_referencia, "barrido"), (6, analisis, "silbido"), (8, barras, "barrido"),
           (10, gastos, "barrido"), (13, pachinko, "barrido"), (14, ahorro, "barrido"), (16, en_tu_cabeza, "silbido")]

EFECTOS = [(2, 0.1, "toque"), (3, 0.1, "toque2"), (5, 0.1, "impacto"), (5, 1.5, "toque2"), (7, 1.6, "toque"),
           (8, 0.2, "toque"), (8, 2.4, "toque"), (9, 0.1, "impacto"), (11, 0.3, "impacto"), (12, 0.9, "toque2"),
           (14, 1.8, "toque"), (15, 2.0, "impacto")]

SILENCIOS = [(6, 0.3), (16, 0.4)]

MOSTRAR = {"dolarama": "Dollarama", "daiso": "Daiso"}

CLAVES = {"margen": "naranja", "basicos": "cian", "caprichos": "amarillo", "facturas": "amarillo",
          "walmart": "cian", "dollarama": "naranja", "cuarenta": "amarillo", "mitad": "amarillo",
          "quince": "naranja", "pachinko": "cian", "dieciocho": "amarillo", "cabeza": "cian", "compara": "cian"}

PLANOS = {}

PLANOS_REALES = []

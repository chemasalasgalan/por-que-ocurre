"""Escenas de la apertura del vídeo 004: ¿por qué el logo de Chupa Chups lo dibujó Dalí?

Mismo contrato que en los vídeos anteriores: cada escena es `f(L, t, dur, ctx)` y
`ctx.rel(n)` da el inicio de la línea `n` de la narración respecto al inicio de la
escena. Las piezas de este archivo (piruleta, flor, caja registradora, niño,
reloj blando...) las reutilizan los demás bloques del 004.

Nota de estilo: no se reproduce el logotipo real de la marca. La «flor» es una
margarita genérica sin letras, para hablar del diseño sin copiarlo.
"""
from __future__ import annotations

import math

from .escenas_001 import globo
from .lienzo import (AMARILLO, AZUL_OSCURO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, Lienzo, clamp,
                     mezcla, prog, rebote, sale, suave)

PANEL = (22, 28, 38)
FRESA = (235, 70, 95)
LIMON = (245, 220, 70)
NARANJA_C = (255, 150, 60)
COLA = (140, 80, 50)
MENTA = (110, 220, 170)
PALO = (236, 236, 230)
MADERA = (196, 150, 96)
PIEL = (240, 205, 170)
PAPEL = (246, 244, 236)


# --- piezas reutilizables ------------------------------------------------
def piruleta(L: Lienzo, x, y, e=1.0, color=FRESA, ang=0.0, palo=PALO, envuelta=False, flor_arriba=False):
    """Caramelo redondo con palo. (x, y) es el centro de la bola; el palo sale hacia `ang` + abajo."""
    if e <= 0.04:
        return
    r = 70 * e
    largo = 210 * e
    dx, dy = math.sin(ang) * largo, math.cos(ang) * largo
    L.linea(x, y, x - dx, y + dy, palo, 16 * e)
    if envuelta:
        L.circulo(x, y, r * 1.08, relleno=PAPEL)
        L.circulo(x, y, r * 0.95, relleno=mezcla(PAPEL, color, 0.55))
        # pliegues del envoltorio en el cuello
        L.poligono([(x - r * 0.5, y + r * 0.85), (x + r * 0.5, y + r * 0.85), (x + r * 0.15, y + r * 1.25),
                    (x - r * 0.15, y + r * 1.25)], PAPEL)
        if flor_arriba:
            flor(L, x, y - r * 0.15, r * 0.62)
    else:
        L.circulo(x, y, r, relleno=color)
        L.circulo(x - r * 0.35, y - r * 0.35, r * 0.25, relleno=mezcla(color, BLANCO, 0.55))


def flor(L: Lienzo, x, y, r, e=1.0, giro=0.0, petalos=8, color=AMARILLO, centro=True):
    """Margarita genérica: pétalos redondos alrededor de un círculo. Sin letras."""
    r *= e
    if r < 2:
        return
    for k in range(petalos):
        a = giro + 2 * math.pi * k / petalos
        L.circulo(x + math.cos(a) * r * 0.62, y + math.sin(a) * r * 0.62, r * 0.42, relleno=color)
    L.circulo(x, y, r * 0.66, relleno=color)
    if centro:
        L.circulo(x, y, r * 0.34, relleno=mezcla(color, BLANCO, 0.35))


def garabato(L: Lienzo, x, y, w, color=ROJO, grosor=10, fase=0.0, p=1.0):
    """Trazo ondulado que sugiere letras sin escribir ninguna."""
    pasos = 24
    prev = None
    for i in range(int(pasos * clamp(p)) + 1):
        u = i / pasos
        px = x - w / 2 + w * u
        py = y + math.sin(u * 14 + fase) * grosor * 1.3
        if prev:
            L.linea(prev[0], prev[1], px, py, color, grosor)
        prev = (px, py)


def caja_registradora(L: Lienzo, x, y, e=1.0, luz=0.0):
    """Caja registradora antigua, vista de frente."""
    k = e
    L.caja(x, y + 60 * k, 420 * k, 200 * k, relleno=(70, 80, 96), radio=18)
    L.caja(x, y - 70 * k, 300 * k, 110 * k, relleno=(90, 100, 118), radio=14)
    L.caja(x, y - 70 * k, 220 * k, 60 * k, relleno=mezcla((20, 30, 26), VERDE, 0.25 + 0.5 * luz), radio=8)
    for i in range(3):
        for j in range(4):
            L.caja(x - 120 * k + j * 80 * k, y + 20 * k + i * 44 * k, 56 * k, 30 * k, relleno=(190, 196, 206), radio=6)
    L.caja(x, y + 175 * k, 460 * k, 40 * k, relleno=(50, 58, 70), radio=8)


def nino(L: Lienzo, x, y, e=1.0, color=CIAN, ojos_x=0.0):
    """Niño sencillo: cabeza y cuerpo. (x, y) es la cabeza."""
    k = e
    if k <= 0.05:
        return
    L.caja(x, y + 150 * k, 170 * k, 200 * k, relleno=color, radio=60)
    L.circulo(x, y, 70 * k, relleno=PIEL)
    for lado in (-1, 1):
        L.circulo(x + lado * 24 * k + ojos_x * 8 * k, y - 6 * k, 8 * k, relleno=FONDO)
    L.linea(x - 16 * k, y + 30 * k, x + 16 * k, y + 30 * k, (150, 90, 70), 5 * k)


def adulto(L: Lienzo, x, y, e=1.0, color=GRIS):
    """Adulto sencillo, más alto que el niño."""
    k = e
    L.caja(x, y + 210 * k, 200 * k, 300 * k, relleno=color, radio=70)
    L.circulo(x, y, 72 * k, relleno=PIEL)
    for lado in (-1, 1):
        L.circulo(x + lado * 24 * k, y - 6 * k, 8 * k, relleno=FONDO)


def tarro(L: Lienzo, x, y, e=1.0, llenos=(FRESA, LIMON, MENTA, NARANJA_C)):
    """Tarro de cristal con caramelos."""
    k = e
    L.caja(x, y, 200 * k, 260 * k, relleno=mezcla(FONDO, CIAN, 0.12), borde=mezcla(FONDO, CIAN, 0.55), grosor=5,
           radio=36)
    L.caja(x, y - 145 * k, 150 * k, 40 * k, relleno=(150, 120, 90), radio=10)
    for i, c in enumerate(llenos * 3):
        L.circulo(x - 60 * k + (i % 4) * 40 * k, y + 90 * k - (i // 4) * 40 * k, 18 * k, relleno=c)


def reloj_blando(L: Lienzo, x, y, e=1.0, T=0.0):
    """Reloj de bolsillo que se derrite sobre una rama: motivo genérico del surrealismo."""
    k = e
    if k <= 0.05:
        return
    caida = 0.25 + 0.05 * math.sin(T * 1.5)
    L.linea(x - 260 * k, y - 20 * k, x + 200 * k, y - 20 * k, (120, 90, 60), 22 * k)
    pts = []
    for i in range(41):
        a = 2 * math.pi * i / 40
        rx, ry = 130 * k, 110 * k
        px, py = x + math.cos(a) * rx, y + math.sin(a) * ry
        if py > y - 20 * k:  # la parte de abajo cuelga
            py += (py - y + 20 * k) * caida * 2.2 * (1 - abs(math.cos(a)) * 0.4)
        pts.append((px, py))
    L.poligono(pts, (238, 214, 120))
    L.poligono([(px * 0.86 + x * 0.14, py * 0.86 + (y + 10 * k) * 0.14) for px, py in pts], (250, 244, 220))
    L.linea(x, y, x + 50 * k, y - 30 * k, FONDO, 7 * k)
    L.linea(x, y, x - 10 * k, y + 70 * k, FONDO, 6 * k)


def gotas(L: Lienzo, x, y, T, e=1.0, color=FRESA, n=5):
    """Gotitas pegajosas que caen."""
    for i in range(n):
        q = (T * 0.6 + i / n) % 1
        L.circulo(x + (i - n / 2) * 26 * e, y + 120 * q * e, (10 - 5 * q) * e, relleno=mezcla(FONDO, color, 1 - q))


def mano(L: Lienzo, x, y, e=1.0, color=PIEL):
    """Mano abierta muy sencilla."""
    k = e
    L.caja(x, y + 30 * k, 130 * k, 140 * k, relleno=color, radio=40)
    for i in range(4):
        L.caja(x - 48 * k + i * 32 * k, y - 60 * k, 26 * k, 90 * k, relleno=color, radio=13)
    L.caja(x + 80 * k, y + 20 * k, 70 * k, 30 * k, relleno=color, radio=15)


def contador(L: Lienzo, x, y, valor, tam, color, sufijo=""):
    s = f"{int(round(valor)):,}".replace(",", ".") + sufijo
    L.texto(x, y, s, tam, color, "black", literal=True)


def titulo(L: Lienzo, t, texto, y=130, tam=74, color=BLANCO, ini=0.0):
    a = sale(prog(t, ini, 0.35))
    L.texto(960, y + 30 * (1 - a), texto, tam, mezcla(FONDO, color, a), "black")


# --- escenas ---------------------------------------------------------------
def junto_caja(L, t, dur, ctx):
    """1-2: el logotipo que ves junto a la caja: una margarita genérica y un garabato rojo, nunca letras ni el logo real."""
    caja_registradora(L, 560, 560, 1.0, 0.5 + 0.5 * math.sin(ctx.T * 3))
    r2 = ctx.rel(2)
    # expositor con piruletas al lado de la caja
    for i in range(5):
        p = rebote(prog(t, 0.3 + 0.12 * i, 0.4))
        piruleta(L, 1180 + i * 110, 430 - (i % 2) * 40, 0.55 * p, envuelta=True, flor_arriba=True)
    L.caja(1400, 650, 620, 60, relleno=(120, 90, 70), radio=12)
    if t > r2:
        g = rebote(prog(t, r2, 0.45))
        flor(L, 1400, 330 - 20, 150 * g, giro=ctx.T * 0.2)
        garabato(L, 1400, 300, 160 * g, ROJO, 10, ctx.T, sale(prog(t, r2 + 0.3, 0.8)))


def es_de(L, t, dur, ctx):
    """3-4: es de una marca de caramelos, y lo dibujó Salvador Dalí."""
    r4 = ctx.rel(4)
    piruleta(L, 640, 420, 2.0 * rebote(prog(t, 0.05, 0.45)), envuelta=True, flor_arriba=True)
    a = sale(prog(t, 0.3, 0.35))
    L.texto(640, 770, "un caramelo con palo", 52, mezcla(FONDO, BLANCO, a), "black")
    if t > r4:
        g = rebote(prog(t, r4, 0.4))
        L.caja(1340, 470, 700 * g, 260 * g, relleno=PANEL, borde=AMARILLO, grosor=5, radio=40)
        L.texto(1340, 420, "lo dibujó", 50 * g, mezcla(PANEL, GRIS, g), "extrabold")
        L.texto(1340, 510, "Salvador Dalí", 86 * g, AMARILLO, "black", literal=True)


def relojes(L, t, dur, ctx):
    """5-6: el de los relojes blandos; menos de una hora, en una servilleta."""
    r6 = ctx.rel(6)
    reloj_blando(L, 620, 420, 1.5 * sale(prog(t, 0.05, 0.5)), ctx.T)
    a = sale(prog(t, 0.4, 0.4))
    L.texto(620, 770, "el pintor surrealista más famoso", 46, mezcla(FONDO, BLANCO, a), "black")
    if t > r6:
        p = sale(prog(t, r6, 0.4))
        L.caja(1380, 460, 520 * p, 420 * p, relleno=PAPEL, radio=18)
        flor(L, 1380, 440, 130 * sale(prog(t, r6 + 0.5, 1.0)), color=AMARILLO)
        q = sale(prog(t, r6 + 0.2, 0.4))
        L.texto(1380, 760, "< 1 hora", 70, mezcla(FONDO, AMARILLO, q), "black")


def pregunta(L, t, dur, ctx):
    """7-8: lo interesante es por qué un caramelo necesitaba a un genio."""
    r8 = ctx.rel(8)
    a = sale(prog(t, 0.05, 0.35))
    L.texto(960, 250, "No es quién lo dibujó", 70, mezcla(FONDO, GRIS, a), "black")
    if t > r8:
        g = rebote(prog(t, r8, 0.4))
        piruleta(L, 640, 560, 1.4 * g)
        L.texto(960, 560, "+", 120 * g, BLANCO, "black", literal=True)
        reloj_blando(L, 1300, 520, 0.9 * g, ctx.T)
        L.texto(960, 770, "¿Por qué necesitaba a un genio?", 60 * g, AMARILLO, "black")


def doce_millones(L, t, dur, ctx):
    """9-10: doce millones al día en más de 150 países; el espacio y el fútbol."""
    r10 = ctx.rel(10)
    p = sale(prog(t, 0.05, 1.6))
    contador(L, 600, 400, 12_000_000 * p, 130, AMARILLO)
    L.texto(600, 520, "al día", 60, mezcla(FONDO, BLANCO, sale(prog(t, 0.3, 0.3))), "black")
    globo(L, 1400, 430, 220 * sale(prog(t, 0.6, 0.6)), ctx.T * 0.3)
    L.texto(1400, 720, "más de 150 países", 48, mezcla(FONDO, CIAN, sale(prog(t, 0.9, 0.4))), "black")
    if t > r10:
        q = sale(prog(t, r10, 0.4))
        L.caja(960, 770, 1100 * q, 90, relleno=PANEL, radio=30)
        L.texto(960, 770, "una estación espacial · un banquillo de fútbol", 42 * q, BLANCO, "extrabold")


def pegajoso(L, t, dur, ctx):
    """11-12: todo empezó con niños con las manos pegajosas."""
    r12 = ctx.rel(12)
    mano(L, 700, 480, 1.6 * sale(prog(t, 0.05, 0.4)))
    gotas(L, 700, 560, ctx.T, 1.6)
    L.circulo(760, 360, 60, relleno=FRESA)
    a = sale(prog(t, 0.4, 0.35))
    L.texto(1350, 400, "manos", 90, mezcla(FONDO, BLANCO, a), "black")
    L.texto(1350, 510, "pegajosas", 90, mezcla(FONDO, FRESA, a), "black")
    if t > r12:
        g = rebote(prog(t, r12, 0.4))
        L.caja(1350, 720, 640 * g, 100 * g, relleno=PANEL, borde=AMARILLO, grosor=4, radio=30)
        L.texto(1350, 720, "→ una obra de Dalí", 50 * g, AMARILLO, "black")


ESCENAS = [(1, junto_caja, "impacto"), (3, es_de, "barrido"), (5, relojes, "barrido"), (7, pregunta, "silbido"),
           (9, doce_millones, "barrido"), (11, pegajoso, "barrido")]

EFECTOS = [(2, 0.2, "toque"), (4, 0.1, "impacto"), (6, 0.3, "toque2"), (8, 0.2, "toque"), (12, 0.2, "toque2")]

SILENCIOS = [(4, 0.4)]

CLAVES = {"logotipo": "amarillo", "flor": "amarillo", "amarilla": "amarillo", "dali": "amarillo",
          "chupa": "naranja", "chups": "naranja", "millones": "amarillo", "pegajosas": "naranja",
          "genio": "cian", "caramelo": "naranja"}

PLANOS = {9: (1.12, 900, 700)}

PLANOS_REALES = [
    {"linea": 1, "dura": 3.6, "archivo": "Supermarket_Grocery_Products_(13083756734).webm", "desde": 5.4,
     "credito": "Vídeo: USDA, Lance Cheung (dominio público)",
     "credito_en": "Footage: USDA, Lance Cheung (public domain)"},
]

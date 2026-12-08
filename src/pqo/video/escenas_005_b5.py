"""Bloque 5 del vídeo 005: la inflación contra el precio único, y el cierre.

Las líneas 10-12 cuentan cosas distintas en cada idioma: en español, las tiendas
de «todo a cien» y el paso al euro; en inglés, Daiso en 2004, el impuesto japonés
y sus tiendas de Estados Unidos. Esas dos escenas eligen su dibujo con `ingles()`
y escriben sus textos tal cual (literal=True), porque no hay traducción posible.
"""
from __future__ import annotations

import math

from .escenas_001 import visto
from .escenas_004_apertura import adulto, caja_registradora, piruleta
from .escenas_005_apertura import (MORADO, ORO, PANEL, PAPEL, PLATA, ROSA, SURTIDO, TIPOS, billete, camion, cesta,
                                   contar, cruz, dinero, etiqueta, ingles, local, moneda, producto, tienda, trazo)
from .escenas_005_b2 import caja_carton
from .escenas_005_b4 import cofre, lista
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave


def termometro(L, x, y, e=1.0, nivel=0.5):
    k = e
    if k <= 0.04:
        return
    L.caja(x, y - 40 * k, 80 * k, 460 * k, relleno=PANEL, borde=GRIS, grosor=5 * k, radio=40 * k)
    L.circulo(x, y + 220 * k, 75 * k, relleno=ROJO)
    h = 380 * k * clamp(nivel)
    L.caja(x, y + 170 * k - h / 2, 44 * k, h + 40 * k, relleno=ROJO, radio=22 * k)
    for i in range(6):
        L.linea(x + 50 * k, y - 220 * k + i * 70 * k, x + 80 * k, y - 220 * k + i * 70 * k, GRIS, 4 * k)


def gente(L, x, y, n, buenos, e=1.0, p=1.0):
    """Fila de `n` personitas; las `buenos` primeras en verde."""
    for i in range(n):
        q = clamp(p * n - i)
        if q <= 0:
            continue
        c = VERDE if i < buenos else GRIS
        cx = x + (i - (n - 1) / 2) * 110 * e
        L.circulo(cx, y - 60 * e, 28 * e * q, relleno=c)
        L.caja(cx, y + 10 * e, 70 * e * q, 90 * e * q, relleno=c, radio=30 * e)


# --- escenas ---------------------------------------------------------------
def inflacion(L, t, dur, ctx):
    """1-2: su enemigo es la inflación: si todo sube y tu precio no se mueve, cada año queda menos margen."""
    r2 = ctx.rel(2)
    a = sale(prog(t, 0.05, 0.4))
    termometro(L, 380, 430, 1.0 * a, 0.25 + 0.6 * sale(prog(t, 0.3, 1.6)))
    L.texto(380, 760, "inflación", 56, mezcla(FONDO, ROJO, a), "black")
    if t > r2:
        p = sale(prog(t, r2, 0.4))
        techo, suelo = 260, 720
        etiqueta(L, 1100, techo - 70, local(1), 52, AMARILLO, p)
        L.linea(820, techo, 1380, techo, mezcla(FONDO, AMARILLO, p), 10)
        L.texto(1640, techo, "no se mueve", 42, mezcla(FONDO, AMARILLO, p), "black")
        sube = suave(prog(t, r2 + 0.6, 3.0))
        tope = suelo - (220 + 200 * sube)
        L.caja(1100, (tope + suelo) / 2, 400, suelo - tope, relleno=GRIS, radio=14)
        L.texto(1100, (tope + suelo) / 2, "costes", 48, FONDO, "black")
        hueco = tope - techo - 12
        if hueco > 8:
            L.caja(1100, techo + 6 + hueco / 2, 400, hueco, relleno=mezcla(FONDO, VERDE, 0.85), radio=14)
            if hueco > 50:
                L.texto(1100, techo + 6 + hueco / 2, "margen", min(48, hueco * 0.6), FONDO, "black")
        L.flecha(1460, suelo, 1460, tope + 20, mezcla(FONDO, ROJO, sube), 8, 26)


def dollar_tree(L, t, dur, ctx):
    """3-4: Dollar Tree aguantó 35 años a un dólar; en noviembre de 2021 pasó a 1,25 $."""
    r4 = ctx.rel(4)
    a = sale(prog(t, 0.05, 0.4))
    tienda(L, 520, 420, 0.95 * rebote(prog(t, 0.05, 0.45)), "Dollar Tree", (40, 130, 80), semilla=1)
    L.texto(520, 750, "Estados Unidos", 42, mezcla(FONDO, GRIS, a), "extrabold")
    contar(L, 1380, 220, 35 * sale(prog(t, 0.6, 1.4)), 90, BLANCO, " años")
    cambio = sale(prog(t, r4 + 1.2, 0.5)) if t > r4 else 0.0
    g = rebote(prog(t, 1.2, 0.45))
    if cambio < 0.5:
        etiqueta(L, 1380, 470, dinero(1, "$"), 110, AMARILLO, g * (1 - cambio * 2) + 0.001)
    else:
        etiqueta(L, 1380, 470, dinero(1.25, "$"), 110, NARANJA, rebote((cambio - 0.5) * 2))
    if t > r4:
        p = sale(prog(t, r4, 0.4))
        L.caja(1380, 700, 620 * p, 90 * p, relleno=PANEL, borde=NARANJA, grosor=4, radio=30)
        L.texto(1380, 700, "noviembre de 2021", 46 * p, NARANJA, "black")


def motivos(L, t, dur, ctx):
    """5-6: transporte, distribución y sueldos; aun así, 9 de cada 10 clientes seguirían comprando igual o más."""
    r6 = ctx.rel(6)
    if t < r6:
        L.texto(960, 130, "¿Por qué?", 70, mezcla(FONDO, BLANCO, sale(prog(t, 0.05, 0.4))), "black")
        p0 = rebote(prog(t, 0.3, 0.45))
        camion(L, 380, 430, 0.6 * p0, ctx.T, 0.0, CIAN)
        L.texto(420, 640, "transporte", 44, mezcla(FONDO, CIAN, p0), "black")
        p1 = rebote(prog(t, 1.2, 0.45))
        for j in range(3):
            caja_carton(L, 900 + j * 120, 470 - (j % 2) * 90, 0.7 * p1)
        L.texto(1020, 640, "distribución", 44, mezcla(FONDO, NARANJA, p1), "black")
        p2 = rebote(prog(t, 2.4, 0.45))
        for j in range(3):
            billete(L, 1560 + j * 20, 470 - j * 34, 1.1 * p2)
        L.texto(1580, 640, "sueldos", 44, mezcla(FONDO, VERDE, p2), "black")
        return
    p = sale(prog(t, r6, 0.4))
    gente(L, 960, 430, 10, 9, 1.4, sale(prog(t, r6 + 0.2, 1.4)))
    L.texto(960, 180, "9 de cada 10 clientes", 76, mezcla(FONDO, VERDE, p), "black")
    L.texto(960, 680, "seguirían comprando igual o más", 50, mezcla(FONDO, BLANCO, sale(prog(t, r6 + 1.6, 0.4))),
            "black")


def poundland(L, t, dur, ctx):
    """7-8: Poundland, en 2017, artículos a 2 y 5 libras; en 2019, de 50 peniques a 5 libras en todas sus tiendas."""
    r8 = ctx.rel(8)
    a = sale(prog(t, 0.05, 0.4))
    tienda(L, 480, 420, 0.85 * rebote(prog(t, 0.05, 0.45)), "Poundland", (120, 60, 160), semilla=4)
    L.texto(480, 720, "Reino Unido", 42, mezcla(FONDO, GRIS, a), "extrabold")
    if t < r8:
        g = sale(prog(t, 1.4, 0.4))
        L.texto(1340, 200, "2017", 90, mezcla(FONDO, AMARILLO, g), "black", literal=True)
        etiqueta(L, 1340, 360, dinero(1, "£"), 70, GRIS, rebote(prog(t, 0.8, 0.4)))
        for i, v in enumerate((2, 5)):
            etiqueta(L, 1200 + i * 300, 540, dinero(v, "£"), 70, [AMARILLO, NARANJA][i], rebote(prog(t, 2.2 + 0.5 * i, 0.4)))
        return
    g = sale(prog(t, r8, 0.4))
    L.texto(1340, 200, "2019", 90, mezcla(FONDO, AMARILLO, g), "black", literal=True)
    largo = 700 * sale(prog(t, r8 + 0.4, 1.0))
    L.caja(1000 + largo / 2, 420, largo, 40, relleno=mezcla(CIAN, NARANJA, 0.5), radio=20)
    etiqueta(L, 1050, 520, dinero(50, "p"), 56, CIAN, rebote(prog(t, r8 + 0.4, 0.4)))
    etiqueta(L, 1660, 520, dinero(5, "£"), 56, NARANJA, rebote(prog(t, r8 + 1.2, 0.4)))
    L.texto(1340, 680, "en todas sus tiendas", 46, mezcla(FONDO, BLANCO, sale(prog(t, r8 + 1.8, 0.4))), "black")


def dollarama_5(L, t, dur, ctx):
    """9: Dollarama ya no es una tienda de un dólar: en 2022 subió su precio máximo a 5."""
    a = sale(prog(t, 0.05, 0.4))
    tienda(L, 520, 420, 0.95 * rebote(prog(t, 0.05, 0.45)), "Dollarama", (40, 120, 70), semilla=2)
    etiqueta(L, 1300, 260, dinero(1, "$"), 70, GRIS, a)
    cruz(L, 1300, 260, 90, sale(prog(t, 1.4, 0.4)), ROJO, 12)
    g = rebote(prog(t, 2.2, 0.45))
    L.texto(1380, 450, "2022", 80, mezcla(FONDO, AMARILLO, g), "black", literal=True)
    L.texto(1380, 560, "precio máximo", 46, mezcla(FONDO, BLANCO, g), "black")
    etiqueta(L, 1380, 680, dinero(5, "$"), 80, AMARILLO, rebote(prog(t, 2.6, 0.45)))


def todo_a_cien(L, t, dur, ctx):
    """10-11 en español: las tiendas de «todo a cien» de los noventa; cien pesetas, unos 60 céntimos de euro.
    10-11 en inglés: Daiso vendía a 200, 300, 400 y 500 yenes desde 2004; con el impuesto, 100 yenes son 110."""
    r11 = ctx.rel(11)
    if ingles():
        if t < r11:
            p = sale(prog(t, 0.05, 0.4))
            tienda(L, 480, 420, 0.85 * rebote(prog(t, 0.05, 0.45)), "Daiso", (200, 50, 90))
            L.texto(1340, 200, "2004", 90, mezcla(FONDO, AMARILLO, p), "black", literal=True)
            for i, v in enumerate((200, 300, 400, 500)):
                etiqueta(L, 1160 + (i % 2) * 380, 400 + (i // 2) * 170, f"{v} yen", 56, SURTIDO[i],
                         rebote(prog(t, 1.2 + 0.4 * i, 0.4)))
            return
        p = sale(prog(t, r11, 0.4))
        moneda(L, 520, 430, 220 * rebote(prog(t, r11, 0.45)), "100", PLATA, sakura=True)
        L.texto(960, 430, "+ 10% tax", 60, mezcla(FONDO, ROJO, sale(prog(t, r11 + 1.0, 0.4))), "black", literal=True)
        g = rebote(prog(t, r11 + 2.0, 0.45))
        etiqueta(L, 1480, 430, "110 yen", 80, AMARILLO, g)
        L.texto(1480, 600, "at the till", 46, mezcla(FONDO, BLANCO, g), "black", literal=True)
        return
    if t < r11:
        p = sale(prog(t, 0.05, 0.4))
        tienda(L, 620, 420, 1.0 * rebote(prog(t, 0.05, 0.45)), "TODO A 100", (220, 60, 60), semilla=6)
        L.texto(620, 750, "España · años noventa", 44, mezcla(FONDO, GRIS, p), "extrabold", literal=True)
        g = rebote(prog(t, 1.6, 0.45))
        L.caja(1440, 420, 560 * g, 130 * g, relleno=PANEL, borde=AMARILLO, grosor=4, radio=40)
        L.texto(1440, 420, "su época dorada", 52 * g, AMARILLO, "black", literal=True)
        return
    g = rebote(prog(t, r11, 0.45))
    moneda(L, 600, 430, 200 * g, "100", ORO)
    L.texto(600, 690, "pesetas", 50, mezcla(FONDO, BLANCO, g), "black", literal=True)
    q = sale(prog(t, r11 + 0.9, 0.4))
    L.texto(960, 430, "≈", 120, mezcla(FONDO, BLANCO, q), "black", literal=True)
    moneda(L, 1320, 430, 160 * rebote(prog(t, r11 + 1.2, 0.45)), "0,60 €", ORO, tam=64)
    L.texto(1320, 690, "unos 60 céntimos", 50, mezcla(FONDO, AMARILLO, q), "black", literal=True)


def del_euro(L, t, dur, ctx):
    """12 en español: con el euro, de «todo a cien» a «todo a un euro» y después a 1, 2, 5 y 10 €.
    12 en inglés: en sus tiendas de Estados Unidos, los precios empiezan en unos 2 dólares."""
    if ingles():
        a = sale(prog(t, 0.05, 0.4))
        tienda(L, 620, 420, 1.0 * rebote(prog(t, 0.05, 0.45)), "Daiso", (200, 50, 90), semilla=3)
        L.texto(620, 750, "United States", 44, mezcla(FONDO, GRIS, a), "extrabold", literal=True)
        L.texto(1400, 330, "prices start at", 52, mezcla(FONDO, BLANCO, a), "black", literal=True)
        etiqueta(L, 1400, 480, "~" + dinero(2, "$"), 100, AMARILLO, rebote(prog(t, 0.8, 0.45)))
        return
    cambio = sale(prog(t, 1.2, 0.5))
    rotulo = "TODO A 100" if cambio < 0.5 else "TODO A 1 €"
    tienda(L, 600, 420, 1.0, rotulo, (220, 60, 60) if cambio < 0.5 else (40, 90, 170), semilla=6, literal=True)
    L.texto(600, 750, "llega el euro", 44, mezcla(FONDO, GRIS, sale(prog(t, 0.05, 0.4))), "extrabold", literal=True)
    for i, v in enumerate((1, 2, 5, 10)):
        etiqueta(L, 1220 + (i % 2) * 360, 360 + (i // 2) * 200, dinero(v, "€"), 80, SURTIDO[i],
                 rebote(prog(t, 3.0 + 0.5 * i, 0.4)))


def desaparece(L, t, dur, ctx):
    """13-14: el precio único casi ha desaparecido, pero el negocio sigue creciendo; el truco nunca fue el número."""
    r14 = ctx.rel(14)
    if t < r14:
        a = sale(prog(t, 0.05, 0.4))
        f = 1 - 0.8 * sale(prog(t, 0.8, 1.2))
        etiqueta(L, 560, 420, "precio único", 64, mezcla(FONDO, AMARILLO, f), a, literal=False)
        g = sale(prog(t, 2.0, 1.2))
        pts = [(1080, 680), (1240, 600), (1360, 630), (1520, 470), (1640, 500), (1800, 260)]
        trazo(L, pts, g, VERDE, 14, 46)
        L.texto(1440, 740, "el negocio sigue creciendo", 46, mezcla(FONDO, VERDE, g), "black")
        return
    a = sale(prog(t, r14, 0.4))
    etiqueta(L, 960, 400, local(1), 140, AMARILLO, rebote(prog(t, r14, 0.45)))
    cruz(L, 960, 400, 170, sale(prog(t, r14 + 1.0, 0.4)), ROJO, 18)
    L.texto(960, 680, "el truco nunca fue el número", 60, mezcla(FONDO, BLANCO, a), "black")


def truco_final(L, t, dur, ctx):
    """15: que entres sin pensar en el precio, que encuentres algo que no buscabas y que vuelvas la semana que viene."""
    pasos = [(0.2, "entras sin pensar en el precio", CIAN), (2.6, "encuentras algo que no buscabas", AMARILLO),
             (5.2, "vuelves la semana que viene", NARANJA)]
    for i, (ini, s, c) in enumerate(pasos):
        p = rebote(prog(t, ini, 0.45))
        y = 220 + i * 210
        L.circulo(330, y, 70 * p, relleno=c)
        L.texto(330, y, str(i + 1), 70 * p, FONDO, "black", literal=True)
        L.caja(1060, y, 1180 * p, 130 * p, relleno=PANEL, borde=c, grosor=4, radio=40)
        L.texto(1060, y, s, 48 * p, BLANCO, "black")


def quien_gana(L, t, dur, ctx):
    """16: cuando salgas con tres cosas que no estaban en tu lista, ya sabes quién ha ganado."""
    a = sale(prog(t, 0.05, 0.4))
    lista(L, 380, 440, ["pilas"], 1.1 * a, 0)
    g = rebote(prog(t, 0.8, 0.45))
    cesta(L, 900, 480, 1.1 * g, [("globo", ROSA), ("vela", AMARILLO), ("taza", CIAN)])
    L.circulo(1060, 300, 60 * g, relleno=NARANJA)
    L.texto(1060, 300, "+3", 60 * g, FONDO, "black", literal=True)
    q = sale(prog(t, 3.2, 0.5))
    caja_registradora(L, 1500, 470, 0.9 * q, 0.5 + 0.5 * math.sin(ctx.T * 6))
    L.texto(1500, 200, "¿quién ha ganado?", 54, mezcla(FONDO, AMARILLO, sale(prog(t, 4.2, 0.4))), "black")


def final(L, t, dur, ctx):
    """17: el vídeo de Chupa Chups y suscribirse."""
    a = sale(prog(t, 0.05, 0.4))
    L.caja(660, 440, 780 * a, 460 * a, relleno=PANEL, borde=CIAN, grosor=5, radio=30)
    piruleta(L, 660, 320, 0.8 * a, envuelta=True, flor_arriba=True)
    L.texto(660, 580, "¿Por qué el logo de", 42 * a, BLANCO, "black")
    L.texto(660, 635, "Chupa Chups lo dibujó Dalí?", 42 * a, BLANCO, "black")
    b = rebote(prog(t, 1.2, 0.4))
    L.caja(1420, 440, 440 * b, 130 * b, relleno=ROJO, radio=34)
    L.texto(1420, 440, "Suscríbete", 58 * b, BLANCO, "black")


ESCENAS = [(1, inflacion, "impacto"), (3, dollar_tree, "barrido"), (5, motivos, "barrido"), (7, poundland, "barrido"),
           (9, dollarama_5, "barrido"), (10, todo_a_cien, "barrido"), (12, del_euro, "barrido"),
           (13, desaparece, "silbido"), (15, truco_final, "barrido"), (16, quien_gana, "barrido"),
           (17, final, "barrido")]

EFECTOS = [(1, 0.3, "toque"), (2, 0.1, "toque2"), (4, 1.2, "impacto"), (6, 0.2, "toque"), (7, 2.2, "toque"),
           (8, 1.2, "toque2"), (9, 2.2, "impacto"), (11, 0.9, "toque"), (12, 3.0, "toque2"), (14, 1.0, "impacto"),
           (15, 0.2, "toque"), (15, 2.6, "toque"), (15, 5.2, "toque"), (16, 3.2, "toque2")]

SILENCIOS = [(13, 0.5)]

# «Dólar» con mayúscula es el nombre de la cadena; «dólar» en minúscula es la moneda.
MOSTRAR = {"Dólar": "Dollar", "tri": "Tree", "paundland": "Poundland", "dolarama": "Dollarama"}

CLAVES = {"inflacion": "naranja", "margen": "naranja", "dollar": "cian", "tree": "cian", "2021": "amarillo",
          "poundland": "cian", "2017": "amarillo", "2019": "amarillo", "dollarama": "cian", "2022": "amarillo",
          "pesetas": "amarillo", "euro": "amarillo", "truco": "amarillo", "ganado": "naranja", "chupa": "naranja",
          "chups": "naranja", "suscribete": "naranja"}

PLANOS = {}

PLANOS_REALES = []

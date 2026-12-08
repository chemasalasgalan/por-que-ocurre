"""Bloque 2 del vídeo 005: la cuenta al revés, los botes pequeños, China y los saldos."""
from __future__ import annotations

import math

from .escenas_001 import globo, visto
from .escenas_004_apertura import titulo
from .escenas_004_b1 import fabrica
from .escenas_005_apertura import (MADERA, ORO, PANEL, PAPEL, ROSA, SURTIDO, TIPOS, cruz, dinero, etiqueta, local, lupa,
                                   producto, tienda)
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave

CARTON = (186, 140, 92)


def bloque(L, x, y, w, h, color, texto, tam=40, tinta=FONDO, e=1.0):
    """Tramo de una barra apilada con su nombre dentro."""
    if e <= 0.03 or h < 4:
        return
    L.caja(x, y, w, h * e, relleno=color, radio=12)
    if h * e > tam * 1.2:
        L.texto(x, y, texto, tam, tinta, "black")


def caja_carton(L, x, y, e=1.0, texto=""):
    k = e
    if k <= 0.04:
        return
    L.caja(x, y, 170 * k, 130 * k, relleno=CARTON, radio=8 * k)
    L.linea(x - 85 * k, y - 30 * k, x + 85 * k, y - 30 * k, mezcla(CARTON, FONDO, 0.3), 5 * k)
    L.caja(x, y - 42 * k, 28 * k, 46 * k, relleno=mezcla(CARTON, BLANCO, 0.3), radio=3 * k)
    if texto:
        L.texto(x, y + 18 * k, texto, 26 * k, FONDO, "black")


def barco(L, x, y, e=1.0, T=0.0):
    """Portacontenedores sencillo, mirando a la derecha."""
    k = e
    L.poligono([(x - 330 * k, y), (x + 360 * k, y), (x + 290 * k, y + 110 * k), (x - 300 * k, y + 110 * k)],
               (60, 70, 90))
    L.caja(x - 250 * k, y - 90 * k, 90 * k, 180 * k, relleno=(220, 224, 230), radio=8 * k)
    L.caja(x - 250 * k, y - 140 * k, 60 * k, 30 * k, relleno=mezcla(FONDO, CIAN, 0.5), radio=6 * k)
    colores = [NARANJA, CIAN, ROJO, VERDE, AMARILLO, ROSA]
    for fila in range(2):
        for i in range(5):
            c = colores[(i + fila * 2) % len(colores)]
            L.caja(x - 140 * k + i * 100 * k, y - 32 * k - fila * 62 * k, 94 * k, 58 * k,
                   relleno=mezcla(c, FONDO, 0.25), radio=4 * k)
            for j in range(4):
                L.linea(x - 175 * k + i * 100 * k + j * 22 * k, y - 55 * k - fila * 62 * k,
                        x - 175 * k + i * 100 * k + j * 22 * k, y - 9 * k - fila * 62 * k,
                        mezcla(c, FONDO, 0.5), 3 * k)
    for i in range(8):  # olas
        q = (T * 0.6 + i / 8) % 1
        L.linea(x - 400 * k + i * 110 * k, y + 120 * k, x - 340 * k + i * 110 * k, y + 120 * k,
                mezcla(FONDO, CIAN, 0.5 * (1 - abs(q - 0.5) * 2)), 6 * k)


def balanza(L, x, y, e=1.0, inclin=0.0):
    """Balanza de dos platos; devuelve los centros de los platos para poner cosas encima."""
    k = e
    L.caja(x, y + 150 * k, 200 * k, 30 * k, relleno=GRIS, radio=10 * k)
    L.caja(x, y + 60 * k, 26 * k, 190 * k, relleno=GRIS, radio=10 * k)
    dx, dy = math.cos(inclin) * 300 * k, math.sin(inclin) * 300 * k
    L.linea(x - dx, y - 40 * k - dy, x + dx, y - 40 * k + dy, BLANCO, 12 * k)
    L.circulo(x, y - 40 * k, 18 * k, relleno=AMARILLO)
    platos = []
    for s in (-1, 1):
        px, py = x + s * dx, y - 40 * k + s * dy
        L.linea(px, py, px - 80 * k, py + 120 * k, GRIS, 4 * k)
        L.linea(px, py, px + 80 * k, py + 120 * k, GRIS, 4 * k)
        L.elipse(px, py + 125 * k, 110 * k, 22 * k, relleno=(170, 178, 190))
        platos.append((px, py + 112 * k))
    return platos


# --- escenas ---------------------------------------------------------------
def suma(L, t, dur, ctx):
    """1-3: la clave; en una tienda normal, el precio es una suma: coste + margen del fabricante + margen de la tienda."""
    r2, r3 = ctx.rel(2), ctx.rel(3)
    if t < r2:
        a = rebote(prog(t, 0.05, 0.45))
        L.caja(960, 420, 860 * a, 200 * a, relleno=PANEL, borde=AMARILLO, grosor=5, radio=50)
        L.texto(960, 400, "La clave de todo", 80 * a, AMARILLO, "black")
        L.texto(960, 470, "la idea de Yano", 40 * a, GRIS, "extrabold")
        return
    titulo(L, t - r2, "Tienda normal: el precio es una suma", 130, 60, BLANCO)
    base = 720
    tramos = [(r3, 220, GRIS, "coste de fabricarlo"), (r3 + 1.0, 110, CIAN, "+ margen del fabricante"),
              (r3 + 2.0, 120, NARANJA, "+ margen de la tienda")]
    y = base
    for ini, h, c, s in tramos:
        if t < ini:
            break
        p = sale(prog(t, ini, 0.5))
        bloque(L, 760, y - h * p / 2, 360, h, c, "", e=p)
        L.texto(1240, y - h / 2, s, 44, mezcla(FONDO, c, p), "black")
        y -= h * p
    if t > r3 + 2.8:
        g = rebote(prog(t, r3 + 2.8, 0.4))
        L.flecha(560, base, 560, y + 10, mezcla(FONDO, AMARILLO, g), 8, 28)
        etiqueta(L, 760, y - 60, "= precio", 48, AMARILLO, g, literal=False)


def al_reves(L, t, dur, ctx):
    """4-5: en una tienda de precio único la cuenta va al revés: el precio está fijado y todo tiene que caber debajo."""
    r5 = ctx.rel(5)
    titulo(L, t, "Precio único: la cuenta al revés", 130, 60, AMARILLO)
    techo = 330
    a = rebote(prog(t, 0.4, 0.45))
    etiqueta(L, 760, 260, local(1), 56, AMARILLO, a)
    L.linea(520, techo, 1000, techo, mezcla(FONDO, AMARILLO, a), 10)
    L.texto(1300, 260, "fijado antes de empezar", 44, mezcla(FONDO, AMARILLO, sale(prog(t, 0.8, 0.4))), "black")
    if t > r5:
        tramos = [(r5 + 0.3, 110, NARANJA, "margen de la tienda"), (r5 + 1.3, 100, CIAN, "margen del fabricante"),
                  (r5 + 2.3, 170, GRIS, "lo que puede costar")]
        y = techo + 8
        for ini, h, c, s in tramos:  # ahora se llena de arriba abajo
            if t < ini:
                break
            p = sale(prog(t, ini, 0.6))
            L.caja(760, y + h * p / 2, 360, h * p, relleno=c, radio=12)
            L.texto(1300, y + h / 2, s, 44, mezcla(FONDO, c, p), "black")
            y += h * p
        if t > r5 + 3.2:
            g = sale(prog(t, r5 + 3.2, 0.4))
            L.texto(960, 765, "todo tiene que caber debajo", 50, mezcla(FONDO, BLANCO, g), "black")


def encoger(L, t, dur, ctx):
    """6-8: si sale caro, más pequeño o fuera; botes más pequeños y menos unidades; tamaños hechos a medida."""
    r7, r8 = ctx.rel(7), ctx.rel(8)
    if t < r7:
        a = sale(prog(t, 0.05, 0.4))
        L.texto(960, 140, "¿Sale demasiado caro?", 66, mezcla(FONDO, BLANCO, a), "black")
        q = sale(prog(t, 1.4, 1.0))
        producto(L, 600, 700, "bote", 3.0 - 1.4 * q, CIAN)
        L.texto(600, 760, "más pequeño", 48, mezcla(FONDO, VERDE, sale(prog(t, 1.4, 0.4))), "black")
        b = sale(prog(t, 2.6, 0.4))
        producto(L, 1320, 700, "caja", 2.6, mezcla(NARANJA, GRIS, b * 0.6))
        cruz(L, 1320, 560, 150, b, ROJO, 18)
        L.texto(1320, 760, "o no se vende", 48, mezcla(FONDO, ROJO, b), "black")
    elif t < r8:
        p = sale(prog(t, r7, 0.4))
        for x, s, esc, n, c in ((560, "supermercado", 2.6, 12, GRIS), (1360, "tienda de precio único", 1.5, 6, AMARILLO)):
            L.texto(x, 170, s, 48, mezcla(FONDO, c, p), "black")
            producto(L, x - 150, 640, "bote", esc * p, CIAN)
            for i in range(n):  # paquete con más o menos unidades
                q = rebote(prog(t, r7 + 0.4 + 0.06 * i, 0.3))
                L.circulo(x + 70 + (i % 3) * 64, 640 - 40 - (i // 3) * 64, 26 * q, relleno=NARANJA)
        L.linea(960, 240, 960, 720, mezcla(FONDO, GRIS, p * 0.5), 4)
    else:
        p = sale(prog(t, r8, 0.5))
        fabrica(L, 620, 480, 0.9 * p, 1.0, ctx.T)
        L.caja(1250, 640, 720, 30, relleno=(70, 80, 96), radio=14)
        for i in range(6):
            x = 900 + ((ctx.T * 140 + i * 125) % 720)
            producto(L, x, 624, "bote", 0.7 * p, AMARILLO)
        L.texto(1250, 300, "tamaños a medida", 66, mezcla(FONDO, AMARILLO, p), "black")
        L.texto(1250, 380, "solo para estas tiendas", 42, mezcla(FONDO, GRIS, p), "extrabold")


def letra_pequena(L, t, dur, ctx):
    """9-11: precio bajo no es precio barato: por gramo, a veces más caro; lo ahorrado se pierde en cantidad."""
    r10, r11 = ctx.rel(10), ctx.rel(11)
    if t < r10:
        a = sale(prog(t, 0.05, 0.4))
        L.texto(960, 280, "precio bajo", 90, mezcla(FONDO, BLANCO, a), "black")
        g = rebote(prog(t, 1.0, 0.45))
        L.texto(960, 400, "≠", 110 * g, ROJO, "black", literal=True)
        L.texto(960, 520, "precio barato", 90, mezcla(FONDO, AMARILLO, g), "black")
        lupa(L, 1500, 640 - 20 * math.sin(ctx.T * 2), 1.2 * sale(prog(t, 0.6, 0.4)))
        L.texto(1500, 640 - 20 * math.sin(ctx.T * 2), "letra pequeña", 16, BLANCO, "extrabold")
        return
    if t < r11:
        a = sale(prog(t, r10, 0.4))
        L.texto(960, 110, "compara por gramo", 64, mezcla(FONDO, CIAN, a), "black")
        n = 1 + int(clamp((t - r10 - 1.0) / 0.8) * 2.999)  # se añaden botes pequeños hasta igualar
        inclin = -0.16 + 0.08 * (n - 1) if n < 3 else 0.0
        (xi, yi), (xd, yd) = balanza(L, 960, 500, 1.0 * a, inclin)
        for i in range(n):
            producto(L, xi - 70 + i * 70, yi, "tarro", 0.6 * a, AMARILLO)
        producto(L, xd, yd, "tarro", 1.5 * a, GRIS)
        L.texto(xi, 240, "precio único", 46, mezcla(FONDO, AMARILLO, a), "black")
        L.texto(xd, 240, "súper", 46, mezcla(FONDO, GRIS, a), "black")
        if n == 3:
            q = sale(prog(t, r10 + 3.0, 0.4))
            for i in range(3):
                etiqueta(L, xi - 120 + i * 120, 330, local(1), 30, AMARILLO, q)
            L.caja(960, 770, 1080 * q, 90, relleno=PANEL, borde=ROJO, grosor=4, radio=30)
            L.texto(960, 770, "por gramo, a veces sale más caro", 46 * q, ROJO, "black")
        return
    a = sale(prog(t, r11, 0.4))
    etiqueta(L, 600, 330, "ahorras en la etiqueta", 50, VERDE, rebote(prog(t, r11, 0.45)), literal=False)
    q = suave(prog(t, r11 + 1.2, 1.4))
    producto(L, 1340, 690, "bote", 2.8 - 1.2 * q, CIAN)
    L.texto(1340, 760, "pierdes en cantidad", 50, mezcla(FONDO, ROJO, sale(prog(t, r11 + 1.2, 0.4))), "black")


def mercancia(L, t, dur, ctx):
    """12-13: de dónde sale la mercancía: 1992, Larry Rossy abre el primer Dollarama en Quebec e importa de China."""
    r13 = ctx.rel(13)
    if t < r13:
        a = rebote(prog(t, 0.05, 0.45))
        L.caja(960, 440, 1100 * a, 180 * a, relleno=PANEL, borde=CIAN, grosor=5, radio=50)
        L.texto(960, 440, "¿De dónde sale la mercancía?", 64 * a, CIAN, "black")
        return
    p = sale(prog(t, r13, 0.4))
    L.texto(960, 110, "1992", 90, mezcla(FONDO, AMARILLO, p), "black", literal=True)
    tienda(L, 1540, 430, 0.62 * rebote(prog(t, r13 + 0.3, 0.45)), "Dollarama", (40, 120, 70), semilla=2)
    L.texto(1540, 640, "Larry Rossy · Quebec", 40, mezcla(FONDO, BLANCO, p), "black", literal=True)
    g = sale(prog(t, r13 + 2.5, 0.4))
    fabrica(L, 360, 470, 0.5 * g, 1.0, ctx.T)
    L.texto(360, 640, "China", 50, mezcla(FONDO, ROJO, g), "black")
    x = 420 + 640 * suave(prog(t, r13 + 3.0, 3.5))
    if t > r13 + 2.8:
        barco(L, x, 690, 0.55, ctx.T)


def pedido(L, t, dur, ctx):
    """14-15: directo de fábrica y en cantidades enormes, cada unidad sale más barata; con lo ahorrado, mejor calidad."""
    r15 = ctx.rel(15)
    if t < r15:
        L.texto(960, 120, "cuanto más grande el pedido…", 60, mezcla(FONDO, BLANCO, sale(prog(t, 0.05, 0.4))), "black")
        for i, (n, alto) in enumerate(((1, 300), (4, 190), (16, 90))):
            p = sale(prog(t, 0.6 + 1.0 * i, 0.5))
            x = 480 + i * 480
            cols = min(n, 4)
            for j in range(n):  # el pedido, en cajas
                cx = x + ((j % 4) - (cols - 1) / 2) * 62
                caja_carton(L, cx, 420 - (j // 4) * 46, 0.34 * rebote(prog(t, 0.6 + 1.0 * i + 0.03 * j, 0.3)))
            L.caja(x, 720 - alto * p / 2, 140, alto * p, relleno=mezcla(ROJO, VERDE, i / 2), radio=12)
        L.texto(960, 770, "…menos cuesta cada unidad", 48, mezcla(FONDO, VERDE, sale(prog(t, 2.8, 0.4))), "black")
        return
    # La frase es la lógica de Daiso contada por Tokyo Weekender, no palabras de Yano: sin comillas.
    a = sale(prog(t, r15, 0.4))
    tienda(L, 370, 400, 0.85 * rebote(prog(t, r15, 0.45)), "Daiso", (200, 50, 90))
    L.texto(370, 700, "la lógica de Daiso", 40, mezcla(FONDO, GRIS, a), "black")
    g = rebote(prog(t, r15 + 0.4, 0.45))
    L.caja(1180, 360, 1040 * g, 260 * g, relleno=PANEL, borde=AMARILLO, grosor=5, radio=40)
    L.texto(1180, 320, "cuanto más grande el pedido,", 46 * g, BLANCO, "black")
    L.texto(1180, 400, "más baja el precio", 46 * g, BLANCO, "black")
    q = rebote(prog(t, r15 + 3.5, 0.45))
    L.caja(1180, 620, 760 * q, 100 * q, relleno=VERDE, radio=34)
    L.texto(1180, 620, "→ mejor calidad", 52 * q, FONDO, "black")


def saldos(L, t, dur, ctx):
    """16-18: los saldos: lo fabricado de más, envases que cambian, género de temporada; lotes por muy poco."""
    r17, r18 = ctx.rel(17), ctx.rel(18)
    titulo(L, t, "Los saldos", 130, 90, AMARILLO)
    if t > r17:
        cosas = [(r17 + 0.2, "fabricó de más"), (r17 + 1.8, "envase antiguo"), (r17 + 3.4, "de temporada")]
        for i, (ini, s) in enumerate(cosas):
            p = rebote(prog(t, ini, 0.45))
            x = 480 + i * 480
            for j in range(3):
                caja_carton(L, x - 120 + j * 120, 540 - (j % 2) * 80, 0.7 * p)
            L.texto(x, 320, s, 46, mezcla(FONDO, BLANCO, p), "black")
    if t > r18:
        g = rebote(prog(t, r18, 0.4))
        L.caja(960, 700, 760 * g, 120 * g, relleno=ROJO, radio=36)
        L.texto(960, 700, "comprados por muy poco", 52 * g, BLANCO, "black")


def mitad(L, t, dur, ctx):
    """19: comprar barato es la mitad del truco; la otra mitad, lo que pones en la estantería."""
    a = rebote(prog(t, 0.05, 0.45))
    L.caja(560, 450, 640 * a, 420 * a, relleno=PANEL, borde=VERDE, grosor=5, radio=40)
    visto(L, 560, 380, 120 * a, sale(prog(t, 0.4, 0.5)))
    L.texto(560, 560, "comprar barato", 52 * a, VERDE, "black")
    b = rebote(prog(t, 2.0, 0.45))
    L.caja(1360, 450, 640 * b, 420 * b, relleno=PANEL, borde=AMARILLO, grosor=5, radio=40)
    L.texto(1360, 380, "?", 140 * b, AMARILLO, "black", literal=True)
    L.texto(1360, 560, "la estantería", 52 * b, AMARILLO, "black")
    L.texto(960, 760, "dos mitades del truco", 46, mezcla(FONDO, GRIS, sale(prog(t, 0.6, 0.4))), "extrabold")


ESCENAS = [(1, suma, "impacto"), (4, al_reves, "silbido"), (6, encoger, "barrido"), (9, letra_pequena, "barrido"),
           (12, mercancia, "barrido"), (14, pedido, "barrido"), (16, saldos, "barrido"), (19, mitad, "silbido")]

EFECTOS = [(2, 0.1, "toque"), (3, 1.4, "toque"), (3, 2.8, "toque2"), (4, 0.4, "impacto"), (6, 1.4, "toque"),
           (6, 2.6, "toque2"), (7, 0.1, "toque"), (9, 1.0, "impacto"), (10, 2.0, "toque2"), (13, 0.1, "impacto"),
           (14, 0.6, "toque"), (15, 3.5, "toque2"), (17, 0.2, "toque"), (18, 0.1, "impacto")]

SILENCIOS = [(4, 0.4), (19, 0.3)]

MOSTRAR = {"larri": "Larry", "rosi": "Rossy", "dolarama": "Dollarama", "daiso": "Daiso"}

CLAVES = {"clave": "amarillo", "suma": "amarillo", "margen": "naranja", "reves": "cian", "precio": "amarillo",
          "pequenos": "amarillo", "pequena": "amarillo", "gramos": "cian", "mililitros": "cian",
          "cantidad": "naranja", "dollarama": "naranja", "1992": "amarillo", "china": "cian", "saldos": "amarillo",
          "mitad": "amarillo"}

PLANOS = {8: (1.1, 960, 700)}

PLANOS_REALES = [
    {"linea": 10, "dura": 4.0, "archivo": "Supermarket_Grocery_Products_(13083756734).webm", "desde": 96.0,
     "credito": "Vídeo: USDA, Lance Cheung (dominio público)",
     "credito_en": "Footage: USDA, Lance Cheung (public domain)"},
    {"linea": 13, "dura": 4.0, "archivo": "Container_Ship_Dashcam_Around_The_World_In_70_Days_Timelapse,_4k,_60fps.480p.webm",
     "desde": 777.0, "credito": "Vídeo: Jonathan Fielding (CC BY)", "credito_en": "Footage: Jonathan Fielding (CC BY)"},
]

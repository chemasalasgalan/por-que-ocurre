"""Apertura del vídeo 006: la Tierra se para. Piezas comunes: globo y mapa con relieve real, calle y figura."""
from __future__ import annotations

import math

from . import tierra
from .escenas_001 import estelas, miles
from .lienzo import (AMARILLO, AZUL_OSCURO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote,
                     sale, suave)

PANEL = (22, 28, 38)
PIEL = (242, 200, 160)
CIELO = (92, 176, 226)
ACERA = (84, 96, 112)
TRONCO = (120, 82, 54)
HOJA = (76, 172, 96)


# --- piezas ------------------------------------------------------------------
def esfera(L, x, y, R, lon, k=0.0, inclina=0.25, halo=True):
    """La Tierra con su relieve; el radio se dibuja en saltos de 4 px para reutilizar la malla."""
    if R < 12:
        return
    if halo:
        for i, a in ((3, 26), (2, 44), (1, 70)):
            L.circulo(x, y, R + 9 * i, relleno=(94, 180, 255, a))
    malla = max(12, int(round(min(R, 420) / 60)) * 60)
    g = tierra.globo(malla, round(lon, 2), k, inclina)
    e = R / malla
    L.pegar(g.resize((max(1, int(g.width * e)), max(1, int(g.height * e))), 2) if abs(e - 1) > 0.01 else g, x, y)


def mapa(L, x, y, w, k=0.0, marco=True):
    if marco:
        L.caja(x, y, w + 20, w / 2 + 20, relleno=mezcla(FONDO, CIAN, 0.5), radio=16)
    L.pegar(tierra.plano(1440, k).resize((int(w), int(w // 2)), 2).convert("RGBA"), x, y)


def credito_mapa(L):
    """Todas las escenas con el mar sin giro llevan este rótulo (verificador, 22 dic 2026)."""
    L.texto(960, 860, "recreación propia · según el cálculo de W. Fraczek (Esri)", 32, (196, 206, 220), "semibold")


def recorte(L, x, y, w, h, k, lon, lat, ancho_grados):
    """Trozo del mapa centrado en (lon, lat)."""
    img = tierra.plano(1440, k)
    g = ancho_grados
    gh = g * h / w
    cx, cy = (lon + 180) * 4, (90 - lat) * 4
    c = img.crop((int(cx - g * 2), int(cy - gh * 2), int(cx + g * 2), int(cy + gh * 2))).resize((int(w), int(h)), 1)
    L.caja(x, y, w + 16, h + 16, relleno=mezcla(FONDO, CIAN, 0.6), radio=14)
    L.pegar(c.convert("RGBA"), x, y)


def figura(L, x, y, e=1.0, ang=0.0, T=0.0, color=NARANJA, vuela=False, triste=False):
    """Persona de dibujos; (x, y) es la cadera y `ang`, la inclinación (positivo: hacia la derecha)."""
    if e <= 0.04:
        return
    c, s = math.cos(ang), math.sin(ang)

    def p(a, b):
        return x + (a * c - b * s) * e, y + (a * s + b * c) * e

    def tramo(q, r, col, g):
        L.linea(*p(*q), *p(*r), col, g * e)
    m = math.sin(T * 17) if vuela else 0.0
    PANT = (52, 74, 120)
    if vuela:
        tramo((-12, 0), (-44, 78 + 12 * m), PANT, 30)
        tramo((12, 0), (0, 92 - 12 * m), PANT, 30)
        tramo((-24, -104), (-88, -128 + 26 * m), color, 24)
        tramo((24, -104), (74, -166 - 22 * m), color, 24)
        L.circulo(*p(-96, -132 + 28 * m), 15 * e, relleno=PIEL)
        L.circulo(*p(80, -176 - 23 * m), 15 * e, relleno=PIEL)
    else:
        tramo((-16, 0), (-20, 92), PANT, 30)
        tramo((16, 0), (20, 92), PANT, 30)
        for q in (-26, 26):
            tramo((q, 100), (q + 14, 100), (30, 34, 44), 22)
        tramo((-28, -104), (-56, -36), color, 24)
        tramo((28, -104), (56, -36), color, 24)
        L.circulo(*p(-59, -28), 15 * e, relleno=PIEL)
        L.circulo(*p(59, -28), 15 * e, relleno=PIEL)
    tramo((0, -12), (0, -92), color, 66)
    L.circulo(*p(0, -168), 48 * e, relleno=PIEL)
    for i in range(7):                                      # pelo, echado hacia atrás si vuela
        a = -2.7 + i * 0.36
        tira = (-26 + 8 * m) if vuela else 0
        tramo((44 * math.cos(a), -168 + 44 * math.sin(a)), (56 * math.cos(a) + tira, -168 + 58 * math.sin(a)), (74, 50, 36), 20)
    for lado in (-1, 1):
        L.circulo(*p(6 + lado * 17, -172), (10 if vuela else 7) * e, relleno=BLANCO if vuela else FONDO)
        if vuela:
            L.circulo(*p(8 + lado * 17, -172), 5 * e, relleno=FONDO)
    if vuela:
        L.circulo(*p(8, -143), 11 * e, relleno=(110, 30, 34))
    else:
        d = -7 if triste else 7
        tramo((-8, -146), (4, -146 + d), FONDO, 5)
        tramo((4, -146 + d), (16, -146), FONDO, 5)


def coche(L, x, y, e=1.0, ang=0.0, color=ROJO):
    if e <= 0.04:
        return
    c, s = math.cos(ang), math.sin(ang)

    def p(a, b):
        return x + (a * c - b * s) * e, y + (a * s + b * c) * e
    L.poligono([p(-130, 0), p(-126, -44), p(-78, -52), p(-44, -98), p(50, -98), p(88, -50), p(132, -40), p(134, 0)], color)
    L.poligono([p(-62, -52), p(-36, -86), p(0, -86), p(0, -52)], (198, 232, 246))
    L.poligono([p(10, -52), p(10, -86), p(44, -86), p(68, -52)], (198, 232, 246))
    for q in (-78, 78):
        L.circulo(*p(q, 0), 30 * e, relleno=(28, 32, 40))
        L.circulo(*p(q, 0), 13 * e, relleno=GRIS)


def arbol(L, x, y, e=1.0, ang=0.0, raices=False):
    if e <= 0.04:
        return
    c, s = math.cos(ang), math.sin(ang)

    def p(a, b):
        return x + (a * c - b * s) * e, y + (a * s + b * c) * e
    L.linea(*p(0, 0), *p(0, -120), TRONCO, 30 * e)
    if raices:
        for q in (-34, -12, 14, 36):
            L.linea(*p(0, -4), *p(q, 34), TRONCO, 9 * e)
    for a, b, r in ((-46, -150, 54), (46, -150, 54), (0, -200, 66), (0, -140, 56)):
        L.circulo(*p(a, b), r * e, relleno=HOJA)
    L.circulo(*p(-16, -214), 34 * e, relleno=mezcla(HOJA, BLANCO, 0.2))


EDIFICIOS = [(170, 330, (74, 98, 136)), (210, 450, (90, 84, 130)), (150, 260, (150, 104, 92)), (230, 390, (66, 112, 132)),
             (180, 500, (84, 92, 120)), (200, 300, (160, 126, 90))]


def calle(L, x0=0.0, tinta=1.0, suelo=700):
    """Calle con edificios; x0 la desplaza (se repite sin fin)."""
    L.caja(960, 350, 2300, suelo * 2 - 700 + 40, relleno=mezcla(FONDO, CIELO, 0.62 * tinta), radio=0)
    total = sum(w + 24 for w, _, _ in EDIFICIOS)
    for v in range(-2, 5):
        x = v * total + (x0 % total) - 200
        for i, (w, h, c) in enumerate(EDIFICIOS):
            cx = x + w / 2
            x += w + 24
            if not -200 < cx < 2120:
                continue
            L.caja(cx, suelo - h / 2, w, h, relleno=mezcla(FONDO, c, tinta), radio=8)
            for fila in range(int(h // 74)):
                for col in range(int(w // 56)):
                    luz = (i * 7 + fila * 3 + col * 5) % 4 == 0
                    L.caja(cx - w / 2 + 34 + col * 54, suelo - h + 44 + fila * 72, 28, 40,
                           relleno=mezcla(c, AMARILLO if luz else BLANCO, 0.75 if luz else 0.22), radio=4)
    L.caja(960, suelo + 200, 2300, 400, relleno=mezcla(FONDO, ACERA, tinta), radio=0)
    L.caja(960, suelo + 12, 2300, 24, relleno=mezcla(FONDO, (150, 160, 174), tinta), radio=0)
    for i in range(16):
        L.caja(-200 + (i * 160 + x0) % 2560, suelo + 110, 90, 12, relleno=mezcla(ACERA, BLANCO, 0.7), radio=4)


def rotulo(L, x, y, s, tam=60, color=AMARILLO, p=1.0, fondo=PANEL, literal=False):
    """Texto en una placa, para que se lea sobre cualquier fondo."""
    if p <= 0.05:
        return
    w = L.ancho_texto(s, tam, "black", literal) + tam * 1.1
    # los textos se pintan al final, encima de todo: los que quedan debajo de la placa se quitan
    (ax, ay), (bx, by) = L._p(x - w * p / 2, y - tam * 0.83 * p), L._p(x + w * p / 2, y + tam * 0.83 * p)
    L.textos[:] = [q for q in L.textos if not (ax < q[0] < bx and ay < q[1] < by)]
    L.caja(x, y, w * p, tam * 1.65 * p, relleno=fondo, borde=color, grosor=4, radio=tam * 0.4)
    L.texto(x, y, s, tam * p, color, "black", literal=literal)


# --- escenas -------------------------------------------------------------------
def se_para(L, t, dur, ctx):
    """1: la Tierra gira… y se para en seco."""
    corte = dur * 0.70
    giro = min(t, corte) * 46
    tiembla = 16 * math.exp(-5 * (t - corte)) * math.sin((t - corte) * 60) if t > corte else 0
    esfera(L, 960 + tiembla, 440, 345, 20 - giro)
    if t < corte:
        for i in range(3):
            f = (ctx.T * 0.9 + i / 3) % 1
            L.flecha(560 + 640 * f, 440 - 250 + 90 * i, 640 + 640 * f, 440 - 250 + 90 * i, (255, 255, 255, int(150 * math.sin(math.pi * f))), 8, 26)
    else:
        q = prog(t, corte, 0.35)
        L.circulo(960, 440, 345 + 420 * sale(q), borde=(255, 92, 92, int(255 * (1 - q))), grosor=16)
        rotulo(L, 960, 440, "STOP", 170, ROJO, rebote(prog(t, corte, 0.3)))


def tu_no(L, t, dur, ctx):
    """2: el suelo se para; tú, no."""
    r = dur * 0.52
    calle(L, 0)
    if t < r:
        coche(L, 380, 750, 1.1)
        arbol(L, 1500, 706, 1.1)
        figura(L, 900, 606, 1.0, 0.0, ctx.T)
        rotulo(L, 960, 150, "el suelo se para", 72, BLANCO, rebote(prog(t, 0.05, 0.3)))
        return
    v = (t - r) * 0.62
    for i in range(5):                                         # estela
        u = v - 0.05 * i
        if u > 0:
            L.circulo(900 + 1150 * u, 520 - 560 * u + 330 * u * u, 40 - 6 * i, relleno=(255, 255, 255, 70 - 12 * i))
    coche(L, 380 + 900 * v, 750 - 260 * v, 1.1, -0.5 * v)
    arbol(L, 1500 + 700 * v, 706 - 200 * v, 1.1, 0.9 * v, True)
    figura(L, 900 + 1150 * v, 606 - 560 * v + 330 * v * v, 1.1, 1.0 + 1.6 * v, ctx.T, vuela=True)
    rotulo(L, 960, 150, "tú, no", 96, AMARILLO, rebote(prog(v, 0.0, 0.3)))


def disparado(L, t, dur, ctx):
    """3: hacia el este a casi 1.300 km/h, si estás en Madrid."""
    L.caja(960, 540, 2300, 1300, relleno=mezcla(FONDO, CIELO, 0.45), radio=0)
    for i in range(9):                                         # nubes que pasan
        x = 2200 - ((ctx.T * (900 + 160 * (i % 3)) + i * 437) % 2700)
        y = 120 + (i * 173) % 640
        for dx, r in ((-60, 34), (0, 52), (62, 38)):
            L.circulo(x + dx, y, r, relleno=(232, 242, 250, 120))
    estelas(L, ctx.T, 1.0, 26)
    figura(L, 420 + 14 * math.sin(ctx.T * 5), 520 + 18 * math.sin(ctx.T * 3.3), 1.45, 1.25, ctx.T, vuela=True)
    p = sale(prog(t, 0.3, 1.8))
    L.caja(1330, 380, 860, 330, relleno=PANEL, borde=AMARILLO, grosor=6, radio=40)
    L.texto(1330, 340, "≈ " + miles(round(1270 * p / 10) * 10 if p < 1 else 1270), 170, AMARILLO, "black")
    L.texto(1330, 480, "km/h hacia el este", 56, BLANCO, "extrabold")
    rotulo(L, 1330, 640, "si estás en Madrid", 50, CIAN, rebote(prog(t, dur * 0.72, 0.35)))


def todo_sale(L, t, dur, ctx):
    """4: coches, árboles, mar y aire salen contigo."""
    calle(L, 0, 0.75)
    base = 640
    for i in range(4):
        u = t - 0.15 - 0.22 * i
        if u > 0:
            coche(L, -100 + 760 * u + i * 90, base + 60 - 90 * i - 90 * u, 0.95, 0.5 * u * (-1) ** i, (ROJO, CIAN, AMARILLO, VERDE)[i])
    for i in range(5):
        u = t - dur * 0.24 - 0.16 * i
        if u > 0:
            arbol(L, -160 + 800 * u, base - 30 - 110 * i + 60, 0.95, 1.1 * u + i, True)
    u = t - dur * 0.46
    if u > 0:                                                   # la ola
        x = -900 + 900 * u
        pts = [(x - 1500, 1100), (x - 1500, 420)]
        for j in range(31):
            q = j / 30
            pts.append((x - 1500 + 1700 * q, 420 - 130 * math.sin(q * math.pi * 0.9) ** 2 + 16 * math.sin(q * 20 + ctx.T * 8)))
        pts += [(x + 330, 420), (x + 250, 560), (x + 170, 800), (x + 200, 1100)]
        L.poligono(pts, (36, 128, 196))
        for j in range(12):
            L.circulo(x + 200 + 60 * math.sin(j * 2.3 + ctx.T * 6), 330 + j * 40, 34 + 14 * math.sin(j + ctx.T * 5), relleno=(236, 248, 255))
    if t > dur * 0.72:
        estelas(L, ctx.T, 1.0, 40)
    for i, (s, ini) in enumerate((("coches", 0.16), ("árboles", 0.30), ("el mar", 0.48), ("y el aire", 0.72))):
        rotulo(L, 330 + i * 420, 130, s, 58, (ROJO, VERDE, CIAN, BLANCO)[i], rebote(prog(t, dur * ini, 0.35)))


def dos_veces(L, t, dur, ctx):
    """5-6: vamos a parar el planeta dos veces: de golpe y despacio."""
    r6 = ctx.rel(6)
    medio = r6 + (dur - r6) * 0.38
    for i, (x, s, n, c) in enumerate(((500, "de golpe", "1", ROJO), (1420, "muy despacio", "2", CIAN))):
        p = rebote(prog(t, 0.2 + 0.25 * i, 0.4))
        L.caja(x, 440, 780 * p, 620 * p, relleno=PANEL, borde=c if t > (r6 if i == 0 else medio) else GRIS, grosor=6, radio=40)
        if i == 0:
            v = 60 * min(t, r6 + 0.5)
        else:
            u = max(0.0, t - medio)
            v = 60 * (min(t, medio) + (1 - math.exp(-0.8 * u)) / 0.8)
        esfera(L, x, 410, 200 * p, -v, halo=False)
        L.circulo(x - 330, 190, 46 * p, relleno=c)
        L.texto(x - 330, 190, n, 58 * p, FONDO, "black", literal=True)
        L.texto(x, 685, s, 64 * rebote(prog(t, r6 if i == 0 else medio, 0.35)), c, "black")


def el_mapa(L, t, dur, ctx):
    """7-8: el mapa, y el continente gigante que sale del fondo del mar."""
    r8 = ctx.rel(8)
    a = sale(prog(t, 0.05, 0.5))
    k = suave(prog(t, r8, (dur - r8) * 0.62))
    mapa(L, 960, 440, 1240 * (0.9 + 0.1 * a), k)
    if t < r8:
        rotulo(L, 960, 440, "mira bien este mapa", 74, AMARILLO, rebote(prog(t, 0.5, 0.35)))
    else:
        rotulo(L, 960, 440, "UN CONTINENTE GIGANTE", 76, AMARILLO, rebote(prog(t, r8 + (dur - r8) * 0.6, 0.35)))
        credito_mapa(L)


ESCENAS = [(1, se_para, "impacto"), (2, tu_no, "barrido"), (3, disparado, "silbido"), (4, todo_sale, "barrido"),
           (5, dos_veces, "barrido"), (7, el_mapa, "barrido")]

EFECTOS = [(2, 1.0, "impacto"), (3, 0.3, "toque"), (6, 0.1, "impacto"), (6, 1.6, "toque2"), (8, 0.1, "toque"), (8, 1.8, "impacto")]

SILENCIOS = [(2, 0.4)]

MOSTRAR = {}

CLAVES = {"tierra": "cian", "disparado": "naranja", "este": "amarillo", "trescientos": "amarillo", "mil": "amarillo",
          "golpe": "naranja", "despacio": "cian", "mapa": "amarillo", "continente": "amarillo", "gigante": "amarillo"}

PLANOS = {}

PLANOS_REALES = []

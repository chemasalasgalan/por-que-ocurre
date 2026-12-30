"""Bloque 4 del vídeo 009: la huida, y qué pasa en el mar cuando falta el jefe."""
from __future__ import annotations

import math
import random

from .en3d import Mapa, chincheta, escena, tachon, titulo
from .escenas_006_apertura import PANEL, rotulo
from .escenas_009_apertura import MOSTRAR
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, mezcla, prog, rebote, suave

COLA = 7.0                                                       # aire al final para la pantalla final de YouTube
CALIFORNIA, AUSTRALIA = Mapa(-120, 38, 34), Mapa(134, -29, 62)
MESES = ("NOV", "DIC", "ENE", "FEB", "MAR", "ABR", "MAY", "JUN", "JUL")
_rng = random.Random(11)
PUNTOS = [(2 * math.pi * k / 17 + _rng.uniform(-0.15, 0.15), _rng.uniform(0.25, 0.82), _rng.random()) for k in range(17)]


def huida(L, t, dur, ctx):
    CALIFORNIA.dibuja(L, t, dur, 0.2)
    titulo(L, t, "4", "La huida")
    chincheta(L, *CALIFORNIA.xy(-123.0, 37.7), prog(t, 0.5, 0.6), "San Francisco", AMARILLO, 1, 46)


def receptores(L, t, dur, ctx):
    """9-11: el radar de los receptores se va quedando sin puntos, y el reloj corre."""
    r10, r11 = ctx.rel(10), ctx.rel(11)
    x, y, R = 700, 470, 400
    L.circulo(x, y, R + 16, relleno=(40, 60, 70))
    L.circulo(x, y, R, relleno=(8, 34, 38), borde=(70, 200, 150), grosor=6)
    for k in (0.33, 0.66):
        L.circulo(x, y, R * k, borde=(36, 110, 90), grosor=4)
    L.linea(x - R, y, x + R, y, (36, 110, 90), 4)
    L.linea(x, y - R, x, y + R, (36, 110, 90), 4)
    a = 1.7 * ctx.T
    for k in range(26):
        L.linea(x, y, x + 0.98 * R * math.cos(a - 0.03 * k), y + 0.98 * R * math.sin(a - 0.03 * k), (90, 240, 170, 60 - 2 * k), 9)
    L.poligono([(x - 46, y + 22), (x - 20, y - 26), (x + 8, y - 8), (x + 30, y - 34), (x + 52, y + 22)], (150, 140, 124))
    fin = r11 + 1.6
    quedan = 0
    for i, (ang, d, f) in enumerate(sorted(PUNTOS, key=lambda q: q[2])):
        se_va = r10 - 0.6 + (fin - r10 + 0.6) * (i + 0.5) / 17
        u = prog(t, se_va, 1.0)
        quedan += t < se_va + 0.4
        q = d + (1.12 - d) * suave(u)
        if u < 1:
            px, py = x + R * q * math.cos(ang + 0.1 * ctx.T * (1 - u)), y + R * q * math.sin(ang + 0.1 * ctx.T * (1 - u))
            L.circulo(px, py, 22 + 5 * math.sin(6 * ctx.T + i), relleno=(255, 214, 70, int(90 * (1 - u))))
            L.circulo(px, py, 12, relleno=mezcla(AMARILLO, ROJO, u))
    rotulo(L, 1430, 250, f"{quedan}", 190, AMARILLO if quedan else ROJO, rebote(prog(t, 0.1, 0.3)), literal=True)
    L.texto(1430, 440, "tiburones", 60, BLANCO, "black")
    m = 470 * suave(prog(t, r10 - 0.6, fin - r10 + 0.6))            # 7 h 50 min
    rotulo(L, 1430, 600, f"{int(m // 60)} h {int(m % 60):02d} min", 84, CIAN, rebote(prog(t, 0.4, 0.3)), literal=True)
    if t > r11 + 1.7:
        rotulo(L, 1430, 760, "17 de 17", 90, ROJO, rebote(prog(t, r11 + 1.7, 0.3)))


def calendario(L, t, dur, ctx):
    """13: 16 de los 17 no vuelven hasta el verano siguiente, o más tarde."""
    for i, s in enumerate(MESES):
        p = rebote(prog(t, 0.02 + 0.16 * i, 0.25))
        x, y = 400 + 280 * (i % 5) + (140 if i > 4 else 0), 345 + 262 * (i // 5)
        verano = i == 8
        L.caja(x, y, 236 * p, 236 * p, relleno=(248, 248, 244), radio=26)
        L.caja(x, y - 82 * p, 236 * p, 72 * p, relleno=VERDE if verano else (214, 60, 60), radio=20)
        L.texto(x, y - 82 * p, s, 48 * p, BLANCO, "black", literal=True)
        if p > 0.9:
            if verano:
                L.poligono([(x - 60, y + 78), (x - 30, y - 6), (x + 4, y - 34), (x + 12, y + 30), (x + 44, y + 78)], (98, 120, 142))
                L.linea(x - 84, y + 84, x + 74, y + 84, CIAN, 10)
            else:
                tachon(L, x, y + 34, 46, prog(t, 0.6 + 0.2 * i, 0.25), (190, 200, 210), 14)
    rotulo(L, 960, 110, "16 de 17", 90, AMARILLO, rebote(prog(t, 0.0, 0.3)))
    rotulo(L, 960, 800, "hasta el verano siguiente, o más tarde", 58, CIAN, rebote(prog(t, 2.6, 0.3)))


def australia(L, t, dur, ctx):
    """20-22: en Australia, solo una de seis ausencias largas coincidía con orcas."""
    r21, r22 = ctx.rel(21), ctx.rel(22)
    AUSTRALIA.dibuja(L, t, dur, 0.15)
    if t < r21:
        rotulo(L, 960, 150, "no siempre son las orcas", 84, AMARILLO, rebote(prog(t, 0.9, 0.3)))
        return
    if t < r22:
        chincheta(L, *AUSTRALIA.xy(136.1, -35.2), prog(t, r21, 0.6), "islas Neptune", AMARILLO, 1, 46)
    if t < r21 + 0.9:
        return
    L.caja(960, 250, 1560, 330, relleno=PANEL, borde=(70, 84, 104), grosor=4, radio=34)
    rotulo(L, 960, 125, "12 años: 6 ausencias largas", 58, CIAN, rebote(prog(t, r21 + 1.0, 0.3)))
    for i in range(6):
        p = rebote(prog(t, r21 + 2.4 + 0.18 * i, 0.25))
        una = i == 2 and t > r21 + 5.0
        x = 960 + (i - 2.5) * 236
        L.circulo(x, 275, 76 * p, relleno=(22, 24, 32) if una else (70, 90, 112), borde=AMARILLO if una else GRIS, grosor=9 if una else 4)
        if p > 0.9:
            if una:
                L.elipse(x + 18, 254, 26, 14, relleno=BLANCO)
                L.texto(x, 306, "orcas", 36, AMARILLO, "black")
            else:
                L.texto(x, 275, "?", 84, BLANCO, "black", literal=True)
    if t > r22:
        rotulo(L, 960, 700, "hay motivos que aún no entendemos", 64, AMARILLO, rebote(prog(t, r22 + 0.8, 0.3)))


def _cazas(L, t, dur, ctx):
    """29-30: barras de cacerías."""
    r29, r30, r31 = ctx.rel(29), ctx.rel(30), ctx.rel(31)
    if r29 < t < r30:
        rotulo(L, 960, 120, f"{int(40 * suave(prog(t, r29 + 0.5, 1.2)))}", 130, AMARILLO, rebote(prog(t, r29 + 0.3, 0.3)), literal=True)
        rotulo(L, 960, 262, "cacerías en un año normal", 56, BLANCO, rebote(prog(t, r29 + 1.2, 0.3)))
    elif r30 <= t < r31:
        p = suave(prog(t, r30 + 0.4, 0.6))
        L.caja(960, 190, 1500 * p, 300, relleno=PANEL, borde=(70, 84, 104), grosor=4, radio=30)
        if p > 0.95:
            q = suave(prog(t, r30 + 1.0, 0.8))
            L.texto(366, 130, "normal", 48, BLANCO, "black")
            L.caja(520 + 520 * q, 130, 1040 * q, 70, relleno=(98, 160, 210), radio=14)
            q = suave(prog(t, r30 + 3.0, 0.8))
            L.texto(366, 245, "con orcas", 48, AMARILLO, "black")
            w = 40 + 220 * q
            L.caja(520 + w / 2, 245, w, 70, relleno=ROJO, radio=14)
            if t > r30 + 4.4:
                L.texto(1230, 245, "de 3,5 a 7 veces menos", 56, ROJO, "black")


def _final(L, t, dur, ctx):
    """46: pregunta final; después, marco para el vídeo siguiente y suscripción (los pone YouTube encima)."""
    r = ctx.rel(46)
    if t < r + 2.6:
        rotulo(L, 960, 130, "¿de quién huye?", 96, AMARILLO, rebote(prog(t, r + 0.4, 0.3)))
        return
    p = rebote(prog(t, r + 2.6, 0.4))
    L.caja(660, 330, 860 * p, 500 * p, relleno=(10, 24, 44), borde=CIAN, grosor=6, radio=26)
    L.circulo(1420, 330, 150 * p, relleno=(10, 24, 44), borde=ROJO, grosor=6)
    if p > 0.9:
        L.texto(660, 330, "Sigue por aquí", 64, BLANCO, "black")
        L.texto(1420, 330, "Suscríbete", 50, BLANCO, "black")


VACIA = (0, " ", -900, -900, 10, GRIS)
ESCENAS = [
    (1, huida, "impacto"),
    (2, escena("isla", [(2, 0.2, "islas Farallon", 960, 130, 76, AMARILLO), (3, 1.4, "un bufé", 960, 130, 96, NARANJA), (4, 2.4, "los cuentan y les ponen marcas", 960, 130, 62, CIAN)]), "barrido"),
    (5, escena("diecisiete", [(5, 0.1, "2 de noviembre de 2009", 960, 130, 70, CIAN, 2.7), (5, 2.9, "17 tiburones marcados", 960, 130, 80, AMARILLO)]), "impacto"),
    (6, escena("llegan", [(6, 0.1, "12:50", 330, 130, 100, CIAN), (7, 2.8, "cazan a otros animales", 960, 130, 66, AMARILLO), (8, 0.7, "2 horas y media", 960, 130, 80, CIAN)]), "impacto"),
    (9, receptores, "toque"),
    (12, escena("mar_vacio", [(12, 0.9, "volverán mañana, ¿no?", 960, 130, 72, AMARILLO)]), "silbido"),
    (13, calendario, "barrido"),
    (14, escena("mar_vacio2", [(14, 0.2, "una tarde", 560, 130, 80, CIAN, 1.6), (14, 1.9, "meses de susto", 960, 130, 92, ROJO), (15, 1.4, "y no consta que tocaran a ninguno", 960, 130, 64, AMARILLO)], nombre="mar_vacio2"), "impacto"),
    (16, escena("restaurante"), "barrido"),
    (17, escena("insomnio", [(17, 0.1, "¿cómo se enteran?", 960, 120, 76, AMARILLO), (17, 3.8, "nadie lo sabe seguro", 960, 120, 72, ROJO)]), "barrido"),
    (18, escena("se_enteran", [(18, 0.2, "¿las huelen?", 960, 130, 80, VERDE, 1.5), (18, 1.8, "¿las oyen?", 960, 130, 80, AMARILLO, 1.5), (18, 3.5, "¿ven huir a otros?", 960, 130, 80, CIAN), (19, 1.6, "¿miedo o competencia?", 960, 130, 76, NARANJA)]), "barrido"),
    (20, australia, "impacto"),
    (23, escena("estampida", [(23, 1.6, "17 a la vez", 960, 130, 100, ROJO)]), "impacto"),
    (24, escena("otro_sitio", [(24, 0.3, "7 aparecen en otra colonia", 960, 130, 68, CIAN), (24, 3.6, "unos 90 km al sur", 960, 130, 76, AMARILLO), (25, 0.2, "cambian de restaurante", 960, 130, 70, NARANJA)]), "barrido"),
    (26, escena("noventa_y_siete", [(26, 1.2, "1997", 330, 130, 110, CIAN), (27, 0.3, "8 semanas: 2 cacerías", 960, 130, 80, AMARILLO)]), "impacto"),
    (28, escena("fiesta", [(28, 0.9, "¡los elefantes marinos!", 960, 130, 76, AMARILLO), (29, *VACIA), (30, *VACIA), (31, 0.6, "su guardaespaldas", 960, 130, 80, NARANJA)], _cazas), "toque2"),
    (32, escena("jaula_vacia", [(32, 0.4, "Sudáfrica", 330, 130, 76, CIAN), (33, 3.0, "antes: solo 2 ausencias", 960, 130, 68, VERDE), (34, 0.9, "semanas... y meses", 960, 130, 80, ROJO)]), "silbido"),
    (35, escena("trono", [(36, 1.3, "el tiburón cobrizo", 960, 130, 76, NARANJA, 2.0), (36, 3.6, "adivina quién lo caza", 960, 130, 72, AMARILLO)]), "impacto"),
    (37, escena("cadena", [(37, 1.6, "focas sin miedo", 960, 130, 76, AMARILLO, 3.0), (37, 5.4, "¿comerán más pescado?", 960, 130, 76, CIAN, 1.8), (37, 7.3, "¿y los pingüinos?", 960, 130, 76, ROJO)]), "barrido"),
    (38, escena("pesca", [(38, 1.7, "la pesca también cuenta", 960, 130, 70, AMARILLO), (39, 1.0, "pero no explica un vacío tan de golpe", 960, 130, 58, ROJO)]), "barrido"),
    (40, escena("torre"), "barrido"),
    (41, escena("playa_fin", [(42, 1.1, "una clase de economía", 960, 120, 76, AMARILLO)]), "barrido"),
    (43, escena("familia", [(43, 0.9, "más energía, menos esfuerzo", 960, 130, 68, AMARILLO)]), "barrido"),
    (44, escena("se_va", [(44, 3.4, "irse a tiempo", 960, 130, 92, CIAN)]), "barrido"),
    (45, escena("aleta_final", [(45, 2.4, "¿de quién es?", 960, 130, 84, AMARILLO)]), "silbido"),
    (46, escena("persecucion", (), _final), "impacto"),
]
EFECTOS = [(3, 1.4, "toque"), (5, 2.9, "impacto"), (7, 0.0, "barrido"), (10, 0.0, "toque"), (10, 0.8, "toque2"), (11, 0.4, "toque"), (11, 1.7, "impacto"), (13, 2.6, "impacto"), (15, 0.0, "barrido"),
           (16, 2.2, "impacto"), (18, 1.8, "toque"), (18, 3.5, "toque2"), (21, 2.4, "toque"), (21, 5.0, "impacto"), (24, 3.6, "toque"), (25, 0.0, "barrido"), (27, 0.3, "toque2"), (29, 0.3, "toque"), (30, 3.0, "impacto"),
           (31, 0.2, "impacto"), (34, 0.9, "impacto"), (36, 3.6, "impacto"), (37, 5.4, "toque"), (37, 7.3, "toque2"), (39, 0.0, "barrido"), (40, 1.2, "impacto"), (42, 1.1, "impacto"), (44, 3.4, "toque2")]
SILENCIOS = [(6, 0.3), (12, 0.3), (17, 0.3), (46, 0.5)]
MOSTRAR = {**MOSTRAR}
CLAVES = {"higado": "naranja", "tiburon": "cian", "tiburones": "cian", "orca": "amarillo", "orcas": "amarillo", "diecisiete": "amarillo", "meses": "naranja", "nadie": "naranja", "cobrizo": "naranja",
          "pinguinos": "cian", "huyendo": "naranja", "economia": "amarillo", "restaurante": "amarillo", "elefantes": "amarillo"}
PLANOS = {}

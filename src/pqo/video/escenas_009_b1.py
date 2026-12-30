"""Bloque 1 del vídeo 009: el crimen y los culpables, Port y Starboard."""
from __future__ import annotations

import math

from .en3d import Mapa, chincheta, escena, tachon, titulo
from .escenas_006_apertura import rotulo
from .escenas_009_apertura import MOSTRAR
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, prog, rebote, suave

SUR = Mapa(22, -29, 62)


def crimen(L, t, dur, ctx):
    """1-2: cartela y mapa de Sudáfrica."""
    r2 = ctx.rel(2)
    SUR.dibuja(L, t, dur, 0.25)
    if t < r2:
        titulo(L, t, "1", "El crimen")
    else:
        chincheta(L, *SUR.xy(19.4, -34.6), prog(t, r2 + 0.9, 0.7), "Gansbaai, Sudáfrica", AMARILLO, 1, 52)
        rotulo(L, 330, 150, "2017", 110, CIAN, rebote(prog(t, r2 + 0.1, 0.35)))


def _cruces(L, t, dur, ctx):
    for n, x in ((6, 520), (7, 560), (8, 560)):
        ini = ctx.rel(n) + (1.3, 1.9, 1.7)[n - 6]
        fin = ctx.rel(n + 1) if n < 8 else dur
        if ini < t < fin:
            tachon(L, x, 500, 190, prog(t, ini, 0.35))


def _siete(L, t, dur, ctx):
    """11: siete de ocho sin hígado."""
    r = ctx.rel(11)
    if t < r:
        return
    for i in range(8):
        p = rebote(prog(t, r + 0.12 * i, 0.25))
        x = 960 + (i - 3.5) * 150
        falta = i < 7
        L.circulo(x, 150, 58 * p, relleno=(ROJO if falta else VERDE), borde=BLANCO, grosor=5)
        if falta:
            tachon(L, x, 150, 26, prog(t, r + 1.0 + 0.10 * i, 0.2), BLANCO, 12)
    rotulo(L, 960, 280, "7 de 8, sin hígado", 62, AMARILLO, rebote(prog(t, r + 1.6, 0.3)))


def cronometro(L, x, y, r, seg, p=1.0):
    if p <= 0.05:
        return
    r *= p
    L.circulo(x, y - r - 16 * p, 20 * p, relleno=GRIS)
    L.circulo(x, y, r + 14 * p, relleno=(210, 60, 60))
    L.circulo(x, y, r, relleno=(248, 248, 244))
    for i in range(12):
        a = i * math.tau / 12
        L.linea(x + 0.84 * r * math.sin(a), y - 0.84 * r * math.cos(a), x + 0.94 * r * math.sin(a), y - 0.94 * r * math.cos(a), FONDO, 5)
    a = seg / 60 * math.tau
    L.linea(x, y, x + 0.74 * r * math.sin(a), y - 0.74 * r * math.cos(a), (210, 60, 60), 9)
    L.circulo(x, y, 11 * p, relleno=FONDO)


def _reloj(L, t, dur, ctx):
    r = ctx.rel(26)
    if t < r:
        return
    s = 115 * suave(prog(t, r + 0.2, 2.2))
    cronometro(L, 330, 270, 150, s, rebote(prog(t, r, 0.3)))
    rotulo(L, 330, 510, f"{int(s) // 60}:{int(s) % 60:02d}", 84, BLANCO, rebote(prog(t, r + 0.1, 0.3)), literal=True)
    rotulo(L, 1420, 130, "menos de 2 minutos", 68, ROJO, rebote(prog(t, r + 2.3, 0.3)))


def _cuenta17(L, t, dur, ctx):
    r, r2 = ctx.rel(31), ctx.rel(32)
    if r < t < r2:
        n = max(3, min(17, 3 + int((t - r) / 0.12)))
        rotulo(L, 960, 130, f"{n}", 130, AMARILLO, rebote(prog(t, r, 0.3)), literal=True)
        rotulo(L, 960, 270, "por lo menos, en un solo día", 54, BLANCO, rebote(prog(t, r + 2.0, 0.3)))


ESCENAS = [
    (1, crimen, "impacto"),
    (3, escena("jaula"), "barrido"),
    (4, escena("orilla", [(5, 0.1, "1", 960, 130, 130, ROJO, 0.55), (5, 0.65, "2", 960, 130, 130, ROJO, 0.65), (5, 1.3, "3...", 960, 130, 130, ROJO)]), "impacto"),
    (6, escena("pistas", [(6, 0.1, "¿un barco?", 960, 120, 72, AMARILLO), (7, 0.1, "¿pescadores?", 960, 120, 72, AMARILLO), (8, 0.1, "¿una enfermedad?", 960, 120, 72, AMARILLO)], _cruces), "barrido"),
    (9, escena("autopsia", [(9, 2.6, "un solo desgarro, muy limpio", 960, 130, 64, AMARILLO), (10, 1.3, "un hueco", 1380, 130, 84, ROJO), (11, 0, " ", -900, -900, 10, GRIS)], _siete), "barrido"),
    (12, escena("nevera", [(12, 5.4, "solo falta el postre", 960, 120, 72, AMARILLO)]), "barrido"),
    (13, escena("dientes", [(13, 0.1, "¿quién?", 960, 130, 100, ROJO), (14, 0.6, "la primera pista", 960, 130, 66, CIAN, 3.6), (14, 5.4, "marcas de dientes", 960, 130, 76, AMARILLO, 3.0), (14, 8.6, "de orca", 500, 160, 110, ROJO)]), "silbido"),
    (15, escena("pareja", [(16, 1.2, "siempre se repite una pareja", 960, 120, 62, AMARILLO), (17, 3.5, "hacia la izquierda", 960, 120, 70, CIAN, 1.6), (17, 5.2, "hacia la derecha", 960, 120, 70, NARANJA),
                           (18, 0.7, "Port (babor)", 1430, 130, 66, CIAN)],
                lambda L, t, dur, ctx: rotulo(L, 490, 130, "Starboard (estribor)", 66, NARANJA, rebote(prog(t, ctx.rel(18) + 1.3, 0.3)))), "impacto"),
    (19, escena("aletas"), "barrido"),
    (20, escena("dron", [(20, 1.2, "faltan las imágenes", 960, 120, 66, AMARILLO), (21, 0.2, "2022", 1690, 130, 100, CIAN)]), "silbido"),
    (22, escena("dos_barcos", [(22, 0.3, "junio de 2023", 400, 130, 76, CIAN), (23, 0.2, "Starboard, solo", 960, 130, 76, NARANJA)]), "impacto"),
    (24, escena("agarra", [(24, 1.2, "2,5 metros", 1300, 130, 80, CIAN), (25, 0.5, "la aleta izquierda", 960, 130, 70, AMARILLO), (26, 0, " ", -900, -900, 10, GRIS)], _reloj), "barrido"),
    (27, escena("tesoro", [(27, 1.6, "¡el hígado!", 960, 130, 96, NARANJA)]), "impacto"),
    (28, escena("cafe", [(28, 0.1, "2 minutos", 960, 120, 84, AMARILLO)]), "toque"),
    (29, escena("siete_branquias", [(30, 3.4, "tiburones de siete branquias", 960, 120, 62, CIAN), (31, 0, " ", -900, -900, 10, GRIS), (32, 1.6, "¿adivinas cuál?", 960, 130, 76, NARANJA)], _cuenta17), "barrido"),
    (33, escena("pensar", [(33, 0.2, "caso resuelto: quién", 960, 120, 70, VERDE), (34, 0.3, "¿y por qué solo el hígado?", 960, 120, 76, AMARILLO)]), "impacto"),
]
EFECTOS = [(2, 0.9, "toque"), (5, 0.1, "impacto"), (5, 0.65, "impacto"), (5, 1.3, "impacto"), (6, 1.3, "toque2"), (7, 0.0, "barrido"), (7, 1.9, "toque2"), (8, 0.0, "barrido"),
           (8, 1.7, "toque2"), (10, 0.0, "barrido"), (11, 1.6, "impacto"), (12, 4.6, "silbido"), (14, 8.6, "impacto"), (17, 3.4, "toque"), (17, 5.1, "toque2"), (18, 0.7, "toque"),
           (18, 1.3, "toque2"), (21, 0.0, "barrido"), (25, 0.0, "impacto"), (26, 2.3, "impacto"), (31, 0.0, "barrido"), (34, 0.0, "barrido")]
SILENCIOS = [(13, 0.35), (25, 0.25), (34, 0.4)]
MOSTRAR = {**MOSTRAR}
CLAVES = {"higado": "naranja", "tiburon": "cian", "tiburones": "cian", "orca": "amarillo", "orcas": "amarillo", "port": "cian", "starboard": "naranja", "izquierda": "cian", "derecha": "naranja",
          "diecisiete": "amarillo", "corazon": "naranja", "hueco": "naranja", "dientes": "amarillo", "minutos": "amarillo"}
PLANOS = {}

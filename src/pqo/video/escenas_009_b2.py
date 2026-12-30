"""Bloque 2 del vídeo 009: el botín. Qué tiene el hígado de un tiburón blanco."""
from __future__ import annotations

import math

from .en3d import Mapa, escena, titulo
from .escenas_006_apertura import PANEL, rotulo
from .escenas_009_apertura import MOSTRAR
from .lienzo import AMARILLO, BLANCO, CIAN, GRIS, NARANJA, ROJO, VERDE, mezcla, prog, rebote, suave

PACIFICO, EUROPA = Mapa(-138, 27, 74), Mapa(17, 48, 58)
A, B = (-123, 37.4), (-157.5, 22.5)                               # de California hacia el medio del Pacífico


def _miles(n):
    return f"{int(n):,}".replace(",", ".")


def _ruta(L, M, a, b, p, color, arco=90):
    ant = None
    for i in range(41):
        q = i / 40
        if q > p:
            break
        x0, y0 = M.xy(*a)
        x1, y1 = M.xy(*b)
        pt = (x0 + (x1 - x0) * q, y0 + (y1 - y0) * q - arco * math.sin(math.pi * q))
        if ant:
            L.linea(*ant, *pt, color, 14)
        ant = pt
    return ant


def _aleta(L, x, y, s=1.0, color=(98, 120, 142)):
    L.poligono([(x - 50 * s, y), (x - 26 * s, y - 66 * s), (x + 2 * s, y - 92 * s), (x + 8 * s, y - 40 * s), (x + 34 * s, y)], color)
    L.linea(x - 74 * s, y + 5, x + 60 * s, y + 5, BLANCO, 9 * s)


def viaje(L, t, dur, ctx):
    """10-12: el viaje de 4.000 km y la comparación con Madrid-Moscú."""
    r11, r12 = ctx.rel(11), ctx.rel(12)
    m = r11 + (r12 - r11) * 0.42
    if not m < t < r12:
        PACIFICO.dibuja(L, t, dur, 0.14)
        p = suave(prog(t, 0.6, r11 - 0.2))
        pt = _ruta(L, PACIFICO, A, B, p, AMARILLO) or PACIFICO.xy(*A)
        L.circulo(*PACIFICO.xy(*A), 20, relleno=ROJO, borde=BLANCO, grosor=5)
        _aleta(L, pt[0], pt[1] - 10, 1.25)
        rotulo(L, PACIFICO.xy(*A)[0] + 220, PACIFICO.xy(*A)[1] - 110, "California", 54, BLANCO, rebote(prog(t, 0.2, 0.3)))
        if t >= r11 - 0.1:
            rotulo(L, 640, 140, f"{_miles(4000 * suave(prog(t, r11, 1.2)))} km", 116, AMARILLO, rebote(prog(t, r11 - 0.1, 0.3)), literal=True)
        if t >= r12:
            q = prog(t, r12, 0.4)                               # plato casi vacío
            L.circulo(1180, 630, 170 * rebote(q), relleno=(246, 246, 248), borde=GRIS, grosor=6)
            L.circulo(1180, 630, 112 * rebote(q), relleno=(226, 230, 236))
            if q > 0.8:
                L.elipse(1180, 630, 40, 18, relleno=NARANJA)
                L.poligono([(1216, 630), (1250, 610), (1250, 650)], NARANJA)
            rotulo(L, 1180, 850, "comen bastante menos", 54, NARANJA, rebote(prog(t, r12 + 0.5, 0.3)))
    else:
        EUROPA.dibuja(L, t - m, r12 - m, 0.08)
        a, b, c = (-3.7, 40.4), (37.6, 55.75), (45.5, 57.5)
        p = suave(prog(t, m + 0.2, (r12 - m) * 0.75))
        pt = _ruta(L, EUROPA, a, c, p, AMARILLO, 60)
        for q, s, d in ((a, "Madrid", 90), (b, "Moscú", 96)):
            x, y = EUROPA.xy(*q)
            L.circulo(x, y, 20, relleno=ROJO, borde=BLANCO, grosor=5)
            rotulo(L, x, y + d, s, 52, BLANCO, rebote(prog(t, m + (0.1 if s == "Madrid" else 0.7), 0.3)))
        if pt:
            _aleta(L, pt[0], pt[1] - 10, 1.1)


def _deposito(L, t, dur, ctx):
    """9: indicador de gasolina."""
    p = rebote(prog(t, 0.5, 0.4))
    if p < 0.1:
        return
    x, y, r = 1560, 330, 190 * p
    L.circulo(x, y, r, relleno=PANEL, borde=BLANCO, grosor=9)
    for i in range(9):
        a = -2.2 + 4.4 * i / 8
        L.linea(x + 0.72 * r * math.sin(a), y - 0.72 * r * math.cos(a), x + 0.88 * r * math.sin(a), y - 0.88 * r * math.cos(a), mezcla(ROJO, VERDE, i / 8), 12)
    a = -2.2 + 4.3 * suave(prog(t, 0.9, 1.1))
    L.linea(x, y, x + 0.66 * r * math.sin(a), y - 0.66 * r * math.cos(a), AMARILLO, 13)
    L.circulo(x, y, 20 * p, relleno=AMARILLO)
    L.texto(x, y + 0.55 * r, "lleno" if t > 1.9 else "", 46 * p, VERDE, "black")


def _kcal(L, t, dur, ctx):
    r22, r23 = ctx.rel(22), ctx.rel(23)
    if t < r22:
        rotulo(L, 480, 130, f"{_miles(2000000 * suave(prog(t, 0.4, 1.5)))} kcal", 94, AMARILLO, rebote(prog(t, 0.2, 0.3)), literal=True)
    elif t < r23:
        rotulo(L, 470, 130, "tú: 2.000 kcal al día", 72, CIAN, rebote(prog(t, r22 + 0.6, 0.3)))
    else:
        rotulo(L, 480, 130, f"{_miles(1000 * suave(prog(t, r23 + 0.1, 1.4)))} días de comida", 74, AMARILLO, rebote(prog(t, r23, 0.3)))
        rotulo(L, 480, 260, "más de 2 años y medio", 58, BLANCO, rebote(prog(t, r23 + 1.7, 0.3)))


ESCENAS = [
    (1, escena("tu_higado", [(2, 1.3, "1,5 kg, más o menos", 1300, 130, 74, NARANJA)], lambda L, t, dur, ctx: titulo(L, t, "2", "El botín") if t < ctx.rel(2) else None), "impacto"),
    (3, escena("rayos_x", [(3, 1.8, "más de la cuarta parte de su peso", 960, 130, 66, AMARILLO)]), "barrido"),
    (4, escena("tu_higado2", [(4, 0.3, "tú: 70 kg", 480, 130, 76, CIAN), (4, 2.3, "casi 20 kg de hígado", 1300, 130, 70, NARANJA)], nombre="tu_higado2"), "impacto"),
    (5, escena("flotador", [(6, 1.3, "1. hundirse menos", 960, 130, 80, AMARILLO), (7, 0.8, "bolsa de gas", 560, 130, 66, CIAN, 2.4), (7, 3.4, "el tiburón, no", 1300, 130, 72, ROJO), (8, 0.7, "aceite", 480, 130, 100, AMARILLO)]), "barrido"),
    (9, escena("deposito", [(9, 0.9, "2. su depósito", 560, 130, 80, AMARILLO)], _deposito), "impacto"),
    (10, viaje, "barrido"),
    (13, escena("planeo", [(13, 0.1, "¿cómo aguantan?", 960, 130, 76, AMARILLO), (14, 1.8, "deja de nadar y planea", 960, 130, 66, CIAN), (15, 0.2, "al principio: despacio", 960, 130, 66, VERDE, 2.1), (15, 2.4, "semanas después: más deprisa", 960, 130, 66, ROJO),
                           (16, 0.3, "se está quemando el hígado", 960, 130, 70, NARANJA)]), "silbido"),
    (17, escena("coche_seco", [(17, 0.3, "cada vez más vacío y más hundido", 960, 120, 60, AMARILLO)]), "barrido"),
    (18, escena("peso", [(19, 1.7, "456 kg", 560, 140, 130, AMARILLO), (20, 0.7, "unos 400 litros de aceite", 960, 130, 72, NARANJA)]), "barrido"),
    (21, escena("banquete", (), _kcal), "impacto"),
    (24, escena("ojos_orca", [(24, 1.8, "con ojos de orca", 960, 130, 80, AMARILLO)]), "barrido"),
    (25, escena("centro", [(25, 0.1, "músculo", 400, 130, 66, GRIS, 1.0), (25, 1.1, "piel dura", 960, 130, 66, GRIS, 1.0), (25, 2.1, "cartílago", 1500, 130, 66, GRIS, 1.1), (25, 3.2, "mucho trabajo, poca recompensa", 960, 130, 62, ROJO), (26, 0.8, "energía pura", 960, 130, 96, NARANJA)]), "silbido"),
    (27, escena("menus", [(27, 1.6, "saben elegir", 960, 130, 80, AMARILLO), (28, 0.8, "es cosa de familia", 960, 130, 72, CIAN), (29, 0.4, "unas: salmón", 480, 130, 72, NARANJA, 2.9), (29, 3.6, "otras: focas", 1430, 130, 72, CIAN), (30, 1.0, "vecinas, con menús distintos", 960, 130, 62, AMARILLO)]), "barrido"),
    (31, escena("receta", [(31, 0.1, "¿quién decide el menú?", 960, 120, 64, CIAN, 1.6), (31, 4.2, "cultura", 960, 120, 100, AMARILLO), (32, 1.6, "se aprende de los tuyos", 960, 120, 66, AMARILLO)]), "barrido"),
    (34, escena("salon", [(34, 0.9, "¿la caja fuerte o el sofá?", 960, 120, 70, AMARILLO)]), "barrido"),
    (35, escena("mandibula", [(35, 0.6, "quién", 420, 130, 76, VERDE), (36, 0.3, "la caja fuerte tiene dientes", 960, 130, 70, ROJO)],
                lambda L, t, dur, ctx: rotulo(L, 1480, 130, "por qué", 76, VERDE, rebote(prog(t, 1.6, 0.3))) if t < ctx.rel(36) else None), "impacto"),
]
EFECTOS = [(2, 1.3, "toque"), (4, 2.3, "impacto"), (6, 1.3, "toque"), (7, 3.4, "toque2"), (8, 0.7, "toque"), (11, 0.1, "impacto"), (12, 0.0, "barrido"), (14, 1.8, "silbido"), (15, 2.4, "impacto"),
           (16, 0.3, "toque2"), (19, 0.4, "impacto"), (20, 0.0, "barrido"), (22, 0.0, "barrido"), (23, 0.0, "barrido"), (23, 1.7, "impacto"), (25, 1.1, "toque"), (25, 2.1, "toque2"), (26, 0.8, "impacto"),
           (29, 3.6, "toque"), (31, 4.2, "impacto"), (36, 0.0, "impacto")]
SILENCIOS = [(5, 0.3), (18, 0.3), (36, 0.35)]
MOSTRAR = {**MOSTRAR}
CLAVES = {"higado": "naranja", "tiburon": "cian", "tiburones": "cian", "orca": "amarillo", "orcas": "amarillo", "aceite": "amarillo", "gasolina": "amarillo", "cultura": "amarillo", "kilocalorias": "amarillo",
          "energia": "naranja", "kilometros": "amarillo", "dientes": "naranja", "salmon": "naranja", "focas": "cian"}
PLANOS = {}

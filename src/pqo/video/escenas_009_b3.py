"""Bloque 3 del vídeo 009: el golpe, paso a paso."""
from __future__ import annotations

from .en3d import Mapa, chincheta, escena, titulo
from .escenas_006_apertura import rotulo
from .escenas_009_apertura import MOSTRAR
from .escenas_009_b1 import cronometro
from .lienzo import AMARILLO, BLANCO, CIAN, GRIS, NARANJA, ROJO, VERDE, prog, rebote, suave

MEXICO = Mapa(-104, 23, 46)


def golpe(L, t, dur, ctx):
    """1-2: cartela y golfo de California."""
    r2 = ctx.rel(2)
    MEXICO.dibuja(L, t, dur, 0.25)
    if t < r2:
        titulo(L, t, "3", "El golpe")
    else:
        chincheta(L, *MEXICO.xy(-109.6, 24.4), prog(t, r2 + 1.0, 0.7), "golfo de California", AMARILLO, 1, 54)
        rotulo(L, 960, 150, "15 de agosto de 2020", 78, CIAN, rebote(prog(t, r2 + 3.0, 0.35)))


def _bajo_el_agua(L, t, dur, ctx):
    """17: casi dos minutos sin ver nada."""
    r, r18 = ctx.rel(17), ctx.rel(18)
    if r + 1.2 < t < r18 - 0.1:
        s = 118 * suave(prog(t, r + 1.4, r18 - r - 1.8))
        cronometro(L, 960, 380, 170, s, rebote(prog(t, r + 1.2, 0.3)))
        rotulo(L, 960, 640, f"{int(s) // 60}:{int(s) % 60:02d}", 96, BLANCO, rebote(prog(t, r + 1.3, 0.3)), literal=True)


ESCENAS = [
    (1, golpe, "impacto"),
    (3, escena("cinco", [(3, 1.2, "5 orcas, todas hembras", 960, 130, 76, AMARILLO, 3.0), (3, 5.4, "como un atraco ensayado", 960, 130, 70, ROJO)]), "barrido"),
    (4, escena("joven", [(4, 1.4, "unos 2 metros", 960, 130, 80, CIAN)]), "barrido"),
    (5, escena("empuje", [(5, 0.1, "paso 1: sacarlo de su terreno", 960, 130, 70, AMARILLO), (6, 0.8, "hacia arriba", 1500, 200, 72, CIAN), (7, 1.0, "la mitad de salidas", 960, 130, 76, ROJO)]), "impacto"),
    (8, escena("vuelta", [(8, 0.1, "paso 2: darle la vuelta", 960, 130, 76, AMARILLO), (9, 0.3, "panza arriba", 960, 130, 84, CIAN), (10, 1.8, "se apagan", 960, 130, 96, NARANJA), (11, 2.7, "inmovilidad tónica", 960, 130, 84, AMARILLO)]), "impacto"),
    (12, escena("buceador", [(12, 0.8, "así los examinan", 960, 130, 70, CIAN), (13, 1.6, "¿lo hacen por eso? probablemente", 470, 130, 48, AMARILLO)]), "barrido"),
    (14, escena("mandibula2", [(14, 1.3, "controlar la boca", 960, 130, 76, AMARILLO)], nombre="mandibula2"), "silbido"),
    (15, escena("fuerza", [(15, 3.2, "unos 300 kg", 960, 120, 100, ROJO)]), "impacto"),
    (16, escena("hondo", [(16, 0.1, "paso 3: la extracción", 960, 130, 76, AMARILLO), (17, 0, " ", -900, -900, 10, GRIS), (18, 0.5, "¡el hígado!", 960, 130, 100, NARANJA)], _bajo_el_agua), "impacto"),
    (19, escena("reparto", [(20, 1.5, "lo comparten", 960, 130, 88, AMARILLO), (21, 0.5, "un ladrón", 480, 130, 76, CIAN), (22, 0.8, "¡burbujas!", 960, 130, 88, BLANCO)]), "barrido"),
    (23, escena("segundo", [(23, 0.9, "segundo tiburón", 960, 130, 76, CIAN)]), "barrido"),
    (24, escena("cria", [(24, 0.2, "3 de agosto de 2022", 960, 130, 72, CIAN), (25, 0.9, "una cría", 960, 130, 92, AMARILLO), (26, 0.8, "en primera fila", 960, 130, 76, AMARILLO), (27, 0.2, "¿se lo enseñan?", 960, 130, 76, CIAN, 2.4), (27, 2.8, "aún no se sabe", 960, 130, 76, ROJO)]), "impacto"),
    (28, escena("misterio", [(28, 2.6, "¿cómo lo sacan tan limpio?", 960, 120, 68, AMARILLO), (29, 1.8, "marcas de estiramiento", 960, 120, 68, NARANJA), (30, 2.6, "sin resolver", 960, 120, 92, ROJO)]), "barrido"),
    (31, escena("rey", [(31, 0.4, "ponte en su lugar", 960, 130, 72, CIAN), (33, 1.8, "alguien sabe abrirte", 960, 130, 80, ROJO), (34, 0.1, "¿qué haces?", 960, 130, 110, AMARILLO)]), "silbido"),
]
EFECTOS = [(2, 1.0, "toque"), (3, 5.4, "barrido"), (6, 0.8, "toque"), (7, 1.0, "impacto"), (9, 0.3, "impacto"), (10, 1.8, "silbido"), (11, 2.7, "impacto"), (15, 1.0, "impacto"), (18, 0.5, "impacto"), (20, 0.4, "toque"),
           (21, 0.5, "barrido"), (22, 0.8, "impacto"), (25, 0.9, "toque2"), (27, 2.8, "toque"), (29, 1.8, "toque2"), (30, 2.6, "impacto"), (33, 0.8, "impacto"), (34, 0.1, "toque2")]
SILENCIOS = [(17, 0.3), (34, 0.5)]
MOSTRAR = {**MOSTRAR}
CLAVES = {"higado": "naranja", "tiburon": "cian", "tiburones": "cian", "orca": "amarillo", "orcas": "amarillo", "arriba": "cian", "burbujas": "cian",
          "tonica": "amarillo", "inmovilidad": "amarillo", "cria": "amarillo", "boca": "naranja", "secreto": "naranja"}
PLANOS = {}

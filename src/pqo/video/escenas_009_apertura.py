"""Apertura del vídeo 009: un tiburón blanco en la playa, casi entero. Le falta el hígado."""
from __future__ import annotations

from .en3d import escena
from .escenas_006_apertura import rotulo
from .lienzo import AMARILLO, CIAN, NARANJA, ROJO, VERDE, prog, rebote

MOSTRAR = {"Stárbord": "Starboard"}


def _lista(L, t, dur, ctx):
    """2: dientes, cola y carne, todo en su sitio. 3: el hígado, no."""
    r2, r3 = ctx.rel(2), ctx.rel(3)
    for i, s in enumerate(("dientes", "cola", "carne")):
        ini = r2 + 1.3 + 0.75 * i
        if ini < t < r3:
            rotulo(L, 480 + 480 * i, 130, s, 66, VERDE, rebote(prog(t, ini, 0.25)))


ESCENAS = [
    (1, escena("ap_playa", [(1, 0.5, "Sudáfrica", 330, 130, 64, CIAN, 3.5), (3, 0.9, "falta el hígado", 960, 130, 92, ROJO)], _lista), "impacto"),
    (4, escena("ap_sombra", [(4, 3.4, "y ha dejado todo lo demás", 960, 130, 66, AMARILLO)]), "silbido"),
    (5, escena("ap_ocho", [(5, 1.9, "por lo menos 8", 960, 130, 92, AMARILLO)]), "impacto"),
    (6, escena("ap_rueda", [(6, 0.3, "los sospechosos", 960, 120, 80, AMARILLO, 1.9), (6, 2.3, "¿por qué esa pieza?", 1300, 130, 66, NARANJA)]), "barrido"),
    (7, escena("ap_giro", [(7, 0.6, "¿cómo se la quitan?", 960, 130, 72, NARANJA)]), "barrido"),
    (8, escena("ap_huida", [(8, 0.8, "¿y los demás tiburones?", 960, 130, 72, CIAN)]), "impacto"),
]
EFECTOS = [(3, 0.9, "impacto"), (5, 0.4, "toque"), (5, 0.9, "toque2"), (8, 2.4, "barrido")]
SILENCIOS = [(3, 0.4), (8, 0.3)]
CLAVES = {"higado": "naranja", "tiburon": "cian", "tiburones": "cian", "ocho": "amarillo", "sospechosos": "amarillo", "muerto": "naranja"}
PLANOS = {}

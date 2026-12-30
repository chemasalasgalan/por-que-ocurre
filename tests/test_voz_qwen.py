"""Piezas de la voz «vecino» que se pueden probar sin el modelo."""
import numpy as np

from pqo.video import voz as V
from pqo.video import voz_qwen as Q


def test_parecido():
    assert Q.parecido("El suelo se para.", "El suelo separa") == 1.0
    assert Q.parecido("Vas a mil trescientos kilómetros por hora.", "Vas a 1.300 kilómetros por hora.") > 0.95
    assert Q.parecido("Los árboles salen volando.", "Hoy hace mucho frío aquí.") < 0.6


def test_recorta_y_monta():
    tono = 0.5 * np.sin(np.linspace(0, 2000, Q.FS // 2))
    x = np.concatenate([np.zeros(Q.FS), tono, np.zeros(Q.FS), tono, np.zeros(Q.FS)])
    y = Q.recorta(x)
    assert 1.1 < len(y) / Q.FS < 1.35
    voz, palabras, _ = V._montar(["Hola mundo.", "Adiós."], [y.astype(np.float32)] * 2, Q.PAUSA, "es")
    assert [p.linea for p in palabras] == [1, 1, 2] and palabras[2].inicio > palabras[1].fin
    assert all(ref.exists() for ref, _, _ in Q.VOCES.values())

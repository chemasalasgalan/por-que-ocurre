"""La versión en inglés del vídeo 001 no deja nada en español."""
import json
from pathlib import Path

import pytest

from pqo.video import lienzo, textos_en

RAIZ = Path(__file__).resolve().parents[1]
GUION = RAIZ / "guiones" / "001-tierra-gira"
BLOQUES = ["apertura", "b1", "b2", "b3", "b4", "b5"]


def lineas(f: Path) -> list[str]:
    return [l for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]


@pytest.mark.parametrize("bloque", BLOQUES)
def test_mismas_lineas_que_el_guion_original(bloque):
    # Las escenas, efectos y cambios de plano van ligados al número de línea.
    assert len(lineas(GUION / "en" / f"{bloque}.txt")) == len(lineas(GUION / f"{bloque}.txt"))


def test_todos_los_textos_en_pantalla_tienen_traduccion(monkeypatch):
    monkeypatch.setattr(lienzo, "TRADUCCION", dict(textos_en.TEXTOS))
    monkeypatch.setattr(lienzo, "SIN_TRADUCIR", set())
    for texto in json.loads((GUION / "textos-en-pantalla.json").read_text(encoding="utf-8")):
        lienzo.traducir(texto.replace("#", "7"))
    assert not lienzo.SIN_TRADUCIR


def test_numeros_en_formato_ingles(monkeypatch):
    monkeypatch.setattr(lienzo, "TRADUCCION", dict(textos_en.TEXTOS))
    assert lienzo.traducir("1.600 km/h") == "1,600 km/h"
    assert lienzo.traducir("0,034 m/s²") == "0.034 m/s²"


def test_claves_y_capitulos_de_cada_bloque():
    assert set(textos_en.CLAVES) == set(BLOQUES) == set(textos_en.CAPITULOS)


def test_circulo_con_radio_negativo_no_falla():
    L = lienzo.Lienzo()
    L.circulo(100, 100, -3, relleno=lienzo.BLANCO)
    L.imagen()

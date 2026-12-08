"""La versión en inglés del vídeo 005 no deja nada en español, conserva las líneas del guion y las cifras;
y ninguna escena pasa de 25 s sin cambio de plano."""
import importlib
import json
import re
from pathlib import Path

import pytest

from pqo.video import lienzo, textos_005_en
from pqo.video.videos import VIDEOS, orden

RAIZ = Path(__file__).resolve().parents[1]
GUION = RAIZ / "guiones" / "005-todo-a-un-euro"
BLOQUES = orden("005")


def lineas(f: Path) -> list[str]:
    return [l for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]


@pytest.mark.parametrize("bloque", BLOQUES)
def test_mismas_lineas(bloque):
    assert len(lineas(GUION / "en" / f"{bloque}.txt")) == len(lineas(GUION / f"{bloque}.txt"))


def test_textos_traducidos(monkeypatch):
    monkeypatch.setattr(lienzo, "TRADUCCION", dict(textos_005_en.TEXTOS))
    monkeypatch.setattr(lienzo, "SIN_TRADUCIR", set())
    for texto in json.loads((GUION / "textos-en-pantalla.json").read_text(encoding="utf-8")):
        lienzo.traducir(texto.replace("#", "7"))
    assert not lienzo.SIN_TRADUCIR


def test_las_traducciones_conservan_las_cifras():
    for es, en in textos_005_en.TEXTOS.items():
        assert es.count("#") == en.count("#"), (es, en)


def test_cifras_en_formato_ingles(monkeypatch):
    monkeypatch.setattr(lienzo, "TRADUCCION", dict(textos_005_en.TEXTOS))
    assert lienzo.traducir("4,5 céntimos") == "4.5 cents"
    assert lienzo.traducir("≈ 4.300 tiendas") == "≈ 4,300 stores"
    assert lienzo.traducir("todo a 1 €") == "everything $1"


def test_claves_y_capitulos():
    assert set(textos_005_en.CLAVES) == set(BLOQUES) == set(textos_005_en.CAPITULOS)
    for claves in [textos_005_en.CLAVES[b] for b in BLOQUES] + [
            importlib.import_module(VIDEOS["005"]["bloques"][b][1]).CLAVES for b in BLOQUES]:
        assert set(claves.values()) <= {"amarillo", "cian", "naranja"}


@pytest.mark.parametrize("idioma", ["es", "en"])
@pytest.mark.parametrize("bloque", BLOQUES)
def test_escenas_de_menos_de_25_s(bloque, idioma):
    """Estimación a 2,7 palabras por segundo, con 0,3 s de pausa por línea y los años contados como 4 palabras."""
    E = importlib.import_module(VIDEOS["005"]["bloques"][bloque][1])
    ls = lineas((GUION / "en" if idioma == "en" else GUION) / f"{bloque}.txt")
    limites = [n for n, _, _ in E.ESCENAS] + [len(ls) + 1]
    for i, (n, f, _) in enumerate(E.ESCENAS):
        palabras = sum(4 if re.fullmatch(r"\d{4}[.,]?", w) else 1 for k in range(n, limites[i + 1])
                       for w in ls[k - 1].split())
        segundos = palabras / 2.7 + 0.3 * (limites[i + 1] - n)
        assert segundos < 25, (bloque, f.__name__, round(segundos, 1))

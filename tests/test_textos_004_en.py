"""La versión en inglés del vídeo 004 no deja nada en español y conserva las líneas del guion."""
import json
from pathlib import Path

import pytest

from pqo.video import lienzo, textos_004_en
from pqo.video.videos import orden

RAIZ = Path(__file__).resolve().parents[1]
GUION = RAIZ / "guiones" / "004-chupa-chups"
BLOQUES = orden("004")


def lineas(f: Path) -> list[str]:
    return [l for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]


@pytest.mark.parametrize("bloque", BLOQUES)
def test_mismas_lineas(bloque):
    assert len(lineas(GUION / "en" / f"{bloque}.txt")) == len(lineas(GUION / f"{bloque}.txt"))


def test_textos_traducidos(monkeypatch):
    monkeypatch.setattr(lienzo, "TRADUCCION", dict(textos_004_en.TEXTOS))
    monkeypatch.setattr(lienzo, "SIN_TRADUCIR", set())
    for texto in json.loads((GUION / "textos-en-pantalla.json").read_text(encoding="utf-8")):
        lienzo.traducir(texto.replace("#", "7"))
    assert not lienzo.SIN_TRADUCIR


def test_claves_y_capitulos():
    assert set(textos_004_en.CLAVES) == set(BLOQUES) == set(textos_004_en.CAPITULOS)

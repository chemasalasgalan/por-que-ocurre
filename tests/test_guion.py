from pathlib import Path

from pqo.guion import leer_guion

RAIZ = Path(__file__).resolve().parents[1]


def test_lee_cabecera_y_quita_titulos(tmp_path):
    ruta = tmp_path / "guion.md"
    ruta.write_text('---\ntitulo: "¿Por qué flota el hielo?"\nserie: fisica\n---\n\n## Dato\n\nUno dos tres.\n', encoding="utf-8")
    g = leer_guion(ruta)
    assert g.titulo == "¿Por qué flota el hielo?"
    assert g.narracion == "Uno dos tres."
    assert g.estado == "borrador"


def test_los_guiones_del_repositorio_se_leen():
    for ruta in (RAIZ / "guiones").glob("*/guion.md"):
        assert leer_guion(ruta).narracion

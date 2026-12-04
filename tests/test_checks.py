from pqo.checks import comprobar_guion, comprobar_titulo, contar_palabras
from pqo.config import cargar_perfil

PERFIL = cargar_perfil()


def test_perfil_tiene_lo_esencial():
    assert PERFIL["nombre"] == "Por Qué Ocurre"
    assert PERFIL["video"]["duracion_min"] < PERFIL["video"]["duracion_max"]
    assert PERFIL["publicacion"]["modo"] == "manual"


def test_contar_palabras_con_tildes():
    assert contar_palabras("¿Por qué el cielo es azul?") == 6


def test_guion_corto_falla():
    r = comprobar_guion("palabra " * 1000, PERFIL)
    assert not r.ok and "corto" in r.problemas[0]


def test_guion_en_rango_pasa():
    # 20 minutos a 185 palabras por minuto
    assert comprobar_guion("palabra " * 3700, PERFIL).ok


def test_guion_largo_falla():
    r = comprobar_guion("palabra " * 5000, PERFIL)
    assert not r.ok and "largo" in r.problemas[0]


def test_titulo_honesto_pasa():
    assert comprobar_titulo("¿Por qué el hielo flota?", PERFIL).ok


def test_titulo_con_formula_vetada_falla():
    r = comprobar_titulo("La NASA acaba de confirmar lo imposible", PERFIL)
    assert not r.ok


def test_titulo_con_mayusculas_falla():
    r = comprobar_titulo("¿De dónde sale REALMENTE la energía?", PERFIL)
    assert not r.ok and "REALMENTE" in r.problemas[0]

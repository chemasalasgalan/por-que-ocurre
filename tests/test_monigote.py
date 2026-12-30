"""El personaje se dibuja sin errores en todas sus poses, caras, sombreros y direcciones."""
import importlib

import pytest
from PIL import Image, ImageDraw

from pqo.monigote.personaje import CARAS, POSES, SOMBREROS, dibujar


def test_todas_las_combinaciones_dibujan():
    img = Image.new("RGB", (600, 600), "white")
    d = ImageDraw.Draw(img)
    for pose in POSES:
        for cara in CARAS:
            for mira in (1, -1):
                pts = dibujar(d, 300, 560, 40, pose, cara, mira=mira)
                assert 0 < pts["cabeza"][1] < 560
    for s in SOMBREROS:
        dibujar(d, 300, 560, 40, sombrero=s)


def test_pies_en_el_suelo():
    img = Image.new("RGB", (600, 600), "white")
    d = ImageDraw.Draw(img)
    for pose in POSES:
        pts = dibujar(d, 300, 500, 40, pose)
        assert abs(max(pts["pierna_i"][1], pts["pierna_d"][1]) - 500) < 10


def test_short_s1_escenas_existen_y_dibujan():
    from pqo.monigote import short_s1 as G
    img = Image.new("RGB", (1080, 1920), "white")
    d = ImageDraw.Draw(img)
    for linea, escena in G.GUION["en"]:
        assert len(linea.split()) <= 20
        if escena:
            for t in (0.0, 1.0, 3.0):
                getattr(G, escena)(d, t, 3.5, t, 1, "en")


@pytest.mark.parametrize("nombre", ["short_cuerda", "short_petrov", "short_emus", "short_eiffel", "short_globos", "short_onoda", "short_wojtek", "short_wojtek3d", "short_globos3d"])
def test_shorts_escenas_existen_y_dibujan(nombre):
    G = importlib.import_module(f"pqo.monigote.{nombre}")
    img = Image.new("RGB", (1080, 1920), "white")
    d = ImageDraw.Draw(img)
    for linea, escena in G.GUION["en"]:
        assert len(linea.split()) <= 20
        assert escena in G.EFECTOS
        for t in (0.0, 0.5, 1.0, 2.0, 3.0):
            getattr(G, escena)(d, t, 3.5, t, 1, "en")


def test_textos_de_los_shorts_caben_en_pantalla():
    """Ningún texto en pantalla se sale de 0-1080 px, tampoco en el pico de su animación de entrada."""
    from pqo.monigote.short_s1 import _f
    img = Image.new("RGB", (1080, 1920), "white")
    d = ImageDraw.Draw(img)
    for nombre in ("short_s1", "short_cuerda", "short_petrov", "short_emus", "short_eiffel", "short_globos", "short_onoda", "short_wojtek", "short_wojtek3d", "short_globos3d"):
        G = importlib.import_module(f"pqo.monigote.{nombre}")
        fuera = []

        def medir(d_, S, x, y, s, tam, color=None, grosor=8, _n=nombre):
            x0, _, x1, _ = _f(tam, 1).getbbox(s, stroke_width=int(grosor), anchor="mm")
            if x + x0 < 0 or x + x1 > 1080:
                fuera.append((_n, s, round(x + x0), round(x + x1)))

        def medir_cartel(d_, S, x, y, s, tam=60, color=None, _n=nombre):
            w = 30 + len(s) * tam * 0.36
            if x - w < 0 or x + w > 1080:
                fuera.append((_n, f"cartel {s}", round(x - w), round(x + w)))
        G._t, original = medir, G._t
        if hasattr(G, "_cartel"):
            G._cartel, cartel = medir_cartel, G._cartel
        try:
            for _, escena in G.GUION["en"]:
                if escena:
                    for k in range(0, 80):
                        t = k * 0.05
                        getattr(G, escena)(d, t, 4.0, t, 1, "en")
        finally:
            G._t = original
            if hasattr(G, "_cartel"):
                G._cartel = cartel
        assert not fuera, sorted(set(fuera))


def test_nombres_bien_escritos_en_los_subtitulos():
    """Lo que se escribe distinto de como suena sale bien en pantalla, y la clave existe en el guion."""
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "herramientas"))
    import short_bufanda as B
    P = B.preparar("wojtek", "en", simulado=True)
    textos = [p.texto for g in P["grupos"] for p in g]
    assert "Wojtek." in textos and not any("Voytek" in x for x in textos)


@pytest.mark.parametrize("nombre", ["short_onoda", "short_wojtek3d", "short_globos3d"])
def test_shorts_en_espanol(nombre):
    """Mismas escenas que en inglés, y todos los rótulos traducidos (si falta uno, _t falla)."""
    from pqo.monigote import short_s1
    G = importlib.import_module(f"pqo.monigote.{nombre}")
    assert [e for _, e in G.GUION["es"]] == [e for _, e in G.GUION["en"]]
    d = ImageDraw.Draw(Image.new("RGB", (1080, 1920), "white"))
    short_s1.IDIOMA = "es"
    try:
        for _, escena in G.GUION["es"]:
            for k in range(80):
                getattr(G, escena)(d, k * 0.05, 4.0, k * 0.05, 1, "es")
    finally:
        short_s1.IDIOMA = "en"


def test_boton_de_suscripcion_sin_salirse():
    """El aviso de suscripción cabe dentro del botón rojo, y el botón, dentro del panel."""
    import short_bufanda as B
    for idioma, cierre in B.CIERRE.items():
        izq, dcha, tam = B.boton_cierre(cierre["abajo"])
        assert 60 <= izq and dcha <= 1020
        assert B.fuente(tam).getlength(cierre["abajo"]) / B.S <= dcha - izq - 88, idioma

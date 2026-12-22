"""El personaje se dibuja sin errores en todas sus poses, caras, sombreros y direcciones."""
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


def test_short_cuerda_escenas_existen_y_dibujan():
    from pqo.monigote import short_cuerda as G
    img = Image.new("RGB", (1080, 1920), "white")
    d = ImageDraw.Draw(img)
    for linea, escena in G.GUION["en"]:
        assert len(linea.split()) <= 20
        assert escena in G.EFECTOS
        for t in (0.0, 0.5, 1.0, 2.0, 3.0):
            getattr(G, escena)(d, t, 3.5, t, 1, "en")

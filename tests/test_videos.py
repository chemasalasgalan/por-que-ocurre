"""Cada vídeo del registro tiene sus bloques y sus escenas apuntan a líneas que existen."""
import importlib
from pathlib import Path

from pqo.video.videos import VIDEOS

RAIZ = Path(__file__).resolve().parents[1]


def test_bloques_y_escenas():
    for clave, v in VIDEOS.items():
        for bloque, (archivo, modulo) in v["bloques"].items():
            lineas = [l for l in (RAIZ / "guiones" / v["carpeta"] / archivo).read_text(encoding="utf-8").splitlines()
                      if l.strip()]
            E = importlib.import_module(modulo)
            assert E.ESCENAS[0][0] == 1, (clave, bloque)
            for n, _, _ in E.ESCENAS:
                assert 1 <= n <= len(lineas), (clave, bloque, n)
            for n, _, _ in E.EFECTOS:
                assert 1 <= n <= len(lineas), (clave, bloque, n)
            assert bloque in v["capitulos"]


def test_silencio_en_la_primera_linea_no_rompe_la_mezcla():
    """El 22 dic 2026 el montaje del 008 falló por un silencio antes de la línea 1."""
    import numpy as np
    from pqo.video.audio import FS, mezclar
    mezclar(np.zeros(FS * 2), 3.0, [], [(-0.4, 0.4), (0.1, 0.4)], con_musica=True)

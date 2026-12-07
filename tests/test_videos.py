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

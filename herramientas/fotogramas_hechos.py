"""Apunta en un archivo los fotogramas ya renderizados que están enteros, para que render_largo.py haga solo los que faltan.

python herramientas/fotogramas_hechos.py carpeta hechos.txt     # añade al final; los cortados a medias no se apuntan
"""
import glob
import os
import sys

from PIL import Image


def enteros(carpeta):
    r = []
    for f in sorted(glob.glob(os.path.join(carpeta, "**", "*.jpg"), recursive=True)):
        try:
            with Image.open(f) as im:
                im.load()
            r.append(os.path.basename(f))
        except Exception:
            print("cortado:", f, flush=True)
    return r


if __name__ == "__main__":
    n = enteros(sys.argv[1])
    with open(sys.argv[2], "a", encoding="utf-8") as s:
        s.writelines(x + "\n" for x in n)
    print(len(n), "enteros")

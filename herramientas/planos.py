"""Descarga los planos reales (bancos libres) listados en recursos/planos/fuentes.json.

Uso: python herramientas/planos.py [--hojas carpeta]   # --hojas: hoja de contactos de cada plano (1 fotograma/s)
Los archivos no se guardan en el repositorio: se descargan en cada ejecución.
"""
from __future__ import annotations

import json
import subprocess
import sys
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CARPETA = RAIZ / "recursos" / "planos"


def main() -> int:
    fuentes = json.loads((CARPETA / "fuentes.json").read_text(encoding="utf-8"))
    hojas = Path(sys.argv[sys.argv.index("--hojas") + 1]) if "--hojas" in sys.argv else None
    for f in fuentes:
        destino = CARPETA / f["archivo"]
        if not destino.exists():
            pet = urllib.request.Request(f["url"], headers={"User-Agent": "PorQueOcurre/1.0 (canal de divulgación; github.com/chemasalasgalan)"})
            with urllib.request.urlopen(pet, timeout=300) as r:
                destino.write_bytes(r.read())
        print(f"{f['archivo']}: {destino.stat().st_size / 1e6:.1f} MB · {f['licencia']} · {f['autor']}")
        if hojas:
            hojas.mkdir(parents=True, exist_ok=True)
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(destino), "-vf",
                            "fps=1,scale=384:-1,drawtext=text='%{pts\\:hms}':x=8:y=8:fontcolor=yellow:fontsize=22,tile=6x7",
                            "-frames:v", "1", str(hojas / f"hoja-plano-{destino.stem}.jpg")], check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

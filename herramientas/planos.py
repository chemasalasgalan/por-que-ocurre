"""Descarga los planos reales (bancos libres) listados en recursos/planos/fuentes.json.

Uso: python herramientas/planos.py [--hojas carpeta] [--video NNN]   # --hojas: hoja de contactos de cada plano (1 fotograma/s)
Los archivos no se guardan en el repositorio: se descargan en cada ejecución.
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CARPETA = RAIZ / "recursos" / "planos"


def descargar(url: str, destino: Path, intentos: int = 6) -> bool:
    """Descarga con reintentos: Wikimedia responde 429 si llegan muchas peticiones seguidas."""
    pet = urllib.request.Request(url, headers={"User-Agent": "PorQueOcurre/1.0 (canal de divulgación; github.com/chemasalasgalan)"})
    for k in range(intentos):
        try:
            with urllib.request.urlopen(pet, timeout=300) as r:
                destino.write_bytes(r.read())
            time.sleep(2)  # una pausa entre archivos para no saturar el servidor
            return True
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as e:
            espera = 15 * (k + 1)
            print(f"aviso: {url} -> {e}; reintento en {espera} s", file=sys.stderr)
            time.sleep(espera)
    return False


def usados(video: str) -> set[str]:
    """Archivos de planos reales que usa un vídeo del registro (se leen del código, sin importarlo)."""
    import re
    sys.path.insert(0, str(RAIZ / "src"))
    from pqo.video.videos import VIDEOS
    res = set()
    for _, modulo in VIDEOS[video]["bloques"].values():
        fuente = (RAIZ / "src" / Path(*modulo.split("."))).with_suffix(".py").read_text(encoding="utf-8")
        res |= set(re.findall(r'"archivo":\s*"([^"]+)"', fuente))
    return res


def main() -> int:
    fuentes = json.loads((CARPETA / "fuentes.json").read_text(encoding="utf-8"))
    hojas = Path(sys.argv[sys.argv.index("--hojas") + 1]) if "--hojas" in sys.argv else None
    if "--video" in sys.argv:  # solo lo que necesita ese vídeo
        necesarios = usados(sys.argv[sys.argv.index("--video") + 1])
        fuentes = [f for f in fuentes if f["archivo"] in necesarios]
    for f in fuentes:
        destino = CARPETA / f["archivo"]
        if not destino.exists() and not descargar(f["url"], destino):
            print(f"aviso: no se pudo descargar {f['archivo']}; el vídeo se hará sin ese plano", file=sys.stderr)
            continue
        print(f"{f['archivo']}: {destino.stat().st_size / 1e6:.1f} MB · {f['licencia']} · {f['autor']}")
        if hojas:
            hojas.mkdir(parents=True, exist_ok=True)
            dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                        "default=nw=1:nk=1", str(destino)], capture_output=True, text=True).stdout or 42)
            fps = min(1.0, 42 / max(dur, 1))  # 42 viñetas que cubren todo el plano
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(destino), "-vf",
                            f"fps={fps:.4f},scale=384:-1,drawtext=text='%{{pts\\:hms}}':x=8:y=8:fontcolor=yellow:fontsize=22,tile=6x7",
                            "-frames:v", "1", str(hojas / f"hoja-plano-{destino.stem}.jpg")], check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

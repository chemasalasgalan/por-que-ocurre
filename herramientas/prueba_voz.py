"""Genera el mismo párrafo con varias voces de Kokoro para compararlas de oído.

Kokoro es un modelo de voz de código abierto (pesos con licencia Apache 2.0)
que se ejecuta en la propia máquina: no necesita cuenta, clave ni tarjeta.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro import KPipeline

TEXTO = (
    "Ahora mismo, sentado y sin moverte, viajas a más de mil seiscientos "
    "kilómetros por hora. La Tierra gira contigo encima y no notas nada. "
    "¿Por qué? Porque tu cuerpo no siente la velocidad: siente los cambios "
    "de velocidad. En este vídeo vamos a ver, paso a paso, qué significa eso, "
    "y por qué un avión en pleno vuelo se parece más a tu sofá de lo que crees."
)
VOCES = ["ef_dora", "em_alex", "em_santa"]
FRECUENCIA = 24000


def main(salida: str = "out/voces") -> int:
    destino = Path(salida)
    destino.mkdir(parents=True, exist_ok=True)
    pipeline = KPipeline(lang_code="e")  # 'e' = español
    generadas = 0
    for voz in VOCES:
        try:
            trozos = [np.asarray(audio) for _, _, audio in pipeline(TEXTO, voice=voz, speed=1)]
            audio = np.concatenate(trozos)
            sf.write(destino / f"{voz}.wav", audio, FRECUENCIA)
            print(f"{voz}: {len(audio) / FRECUENCIA:.1f} s")
            generadas += 1
        except Exception as error:  # una voz que falla no debe tumbar las demás
            print(f"{voz}: ERROR {error!r}")
    return 0 if generadas else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))

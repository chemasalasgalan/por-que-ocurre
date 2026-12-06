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
TEXTO_EN = (
    "Right now, you're moving at more than a thousand kilometers an hour. "
    "And your coffee hasn't even rippled. As you listen to this, sitting perfectly "
    "still, the Earth is carrying you east faster than a passenger jet. For almost "
    "two thousand years, that calm was the best argument against the idea that the "
    "Earth spins. It was a good argument. And it's wrong."
)
# Voces inglesas de Kokoro con mejor nota de calidad: dos femeninas y dos masculinas.
VOCES_EN = ["af_heart", "af_bella", "am_michael", "am_fenrir", "bm_george"]
FRECUENCIA = 24000


def main(salida: str = "out/voces", idioma: str = "es") -> int:
    destino = Path(salida)
    destino.mkdir(parents=True, exist_ok=True)
    texto, voces = (TEXTO, VOCES) if idioma == "es" else (TEXTO_EN, VOCES_EN)
    pipelines = {}
    generadas = 0
    for voz in voces:
        try:
            # la primera letra de la voz es su idioma: «e» español, «a» y «b» inglés
            pipeline = pipelines.setdefault(voz[0], KPipeline(lang_code=voz[0]))
            trozos = [np.asarray(audio) for _, _, audio in pipeline(texto, voice=voz, speed=1)]
            audio = np.concatenate(trozos)
            sf.write(destino / f"{voz}.wav", audio, FRECUENCIA)
            print(f"{voz}: {len(audio) / FRECUENCIA:.1f} s")
            generadas += 1
        except Exception as error:  # una voz que falla no debe tumbar las demás
            print(f"{voz}: ERROR {error!r}")
    return 0 if generadas else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))

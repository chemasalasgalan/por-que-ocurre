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
# Narrador de cuentos para Scarf Tales: los Shorts que más funcionan usan un hombre joven
# estadounidense, ritmo de 160-175 palabras por minuto y tono de narrador cercano.
TEXTO_CUENTO = (
    "In Japan, a train left twenty seconds early, and the company said sorry. "
    "November 2017, the Tsukuba Express, near Tokyo. The train was due to leave at "
    "9:44 and 40 seconds. It left at 9:44 and 20. Nobody complained. "
    "But that same day, the company posted a formal apology."
)
VOCES_CUENTO = ["am_michael", "am_puck", "am_fenrir", "am_echo", "am_liam", "am_eric", "am_onyx"]
VELOCIDAD_CUENTO = 1.12
# Variantes de am_fenrir (la elegida por Chema el 22 dic) con el mismo ritmo, unas 165
# palabras por minuto. Kokoro mezcla voces si se separan por comas: «a,b» es su media.
VARIANTES_FENRIR = {
    "fenrir": ("am_fenrir", 1.12),
    "fenrir-calmado": ("am_fenrir", 1.06),
    "fenrir-onyx": ("am_fenrir,am_onyx", 1.10),
    "fenrir-puck": ("am_fenrir,am_puck", 1.12),
    "fenrir-michael": ("am_fenrir,am_michael", 1.18),
    "fenrir-echo": ("am_fenrir,am_echo", 1.08),
    "fenrir-fenrir-puck": ("am_fenrir,am_fenrir,am_puck", 1.12),
}
FRECUENCIA = 24000


def main(salida: str = "out/voces", idioma: str = "es") -> int:
    destino = Path(salida)
    destino.mkdir(parents=True, exist_ok=True)
    velocidad = 1
    if idioma == "fenrir":
        pipeline = KPipeline(lang_code="a")
        for nombre, (voz, vel) in VARIANTES_FENRIR.items():
            try:
                audio = np.concatenate([np.asarray(a) for _, _, a in pipeline(TEXTO_CUENTO, voice=voz, speed=vel)])
                sf.write(destino / f"{nombre}.wav", audio, FRECUENCIA)
                seg = len(audio) / FRECUENCIA
                print(f"{nombre}: {seg:.1f} s, {len(TEXTO_CUENTO.split()) / seg * 60:.0f} palabras por minuto")
            except Exception as error:
                print(f"{nombre}: ERROR {error!r}")
        return 0
    if idioma == "cuento":
        texto, voces, velocidad = TEXTO_CUENTO, VOCES_CUENTO, VELOCIDAD_CUENTO
    else:
        texto, voces = (TEXTO, VOCES) if idioma == "es" else (TEXTO_EN, VOCES_EN)
    pipelines = {}
    generadas = 0
    for voz in voces:
        try:
            # la primera letra de la voz es su idioma: «e» español, «a» y «b» inglés
            pipeline = pipelines.setdefault(voz[0], KPipeline(lang_code=voz[0]))
            trozos = [np.asarray(audio) for _, _, audio in pipeline(texto, voice=voz, speed=velocidad)]
            audio = np.concatenate(trozos)
            sf.write(destino / f"{voz}.wav", audio, FRECUENCIA)
            seg = len(audio) / FRECUENCIA
            print(f"{voz}: {seg:.1f} s, {len(texto.split()) / seg * 60:.0f} palabras por minuto")
            generadas += 1
        except Exception as error:  # una voz que falla no debe tumbar las demás
            print(f"{voz}: ERROR {error!r}")
    return 0 if generadas else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))

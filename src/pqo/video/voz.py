"""Narración con Kokoro y tiempos de cada palabra.

Cada línea del guion se sintetiza por separado, así que el inicio y el final de
cada línea son exactos. Dentro de la línea, los tiempos de palabra salen de un
reconocedor de voz (faster-whisper) cuando está disponible y encaja con el
texto; si no, se reparten en proporción a la longitud de cada palabra.
"""
from __future__ import annotations

import difflib

import numpy as np
from scipy.signal import resample_poly

from .audio import FS
from .subtitulos import Palabra, normal

FS_KOKORO = 24000
PAUSA = 0.30


def _recortar(a: np.ndarray, margen=0.03) -> np.ndarray:
    umbral = np.abs(a).max() * 0.02
    idx = np.where(np.abs(a) > umbral)[0]
    if len(idx) == 0:
        return a
    m = int(margen * FS_KOKORO)
    return a[max(0, idx[0] - m): idx[-1] + m]


def _pesos(palabras: list[str]):
    dur, hueco = [], []
    for p in palabras:
        dur.append(len(normal(p)) + 1.2)
        hueco.append(4.0 if p[-1] in ".?!" else 2.2 if p[-1] in ",;:" else 0.0)
    return dur, hueco


def repartir(palabras: list[str], ini: float, fin: float, linea: int) -> list[Palabra]:
    dur, hueco = _pesos(palabras)
    hueco[-1] = 0.0
    unidad = (fin - ini) / (sum(dur) + sum(hueco))
    out, t = [], ini
    for p, d, h in zip(palabras, dur, hueco):
        out.append(Palabra(p, t, t + d * unidad, linea))
        t += (d + h) * unidad
    return out


def simular(lineas: list[str]):
    """Tiempos verosímiles sin sintetizar voz, para probar el montaje."""
    palabras, t = [], 0.25
    for n, linea in enumerate(lineas, 1):
        ps = linea.split()
        dur = sum(0.13 + 0.052 * len(normal(p)) for p in ps) + 0.18 * sum(p[-1] in ",." for p in ps[:-1])
        palabras += repartir(ps, t, t + dur, n)
        t += dur + PAUSA
    return np.zeros(int(t * FS)), palabras, "simulado"


def sintetizar(lineas: list[str], voz: str, velocidad: float, idioma: str = "es"):
    from . import voz_qwen as Q
    if voz in Q.VOCES:                        # Qwen3-TTS; las demás voces son de Kokoro
        audios, informe = Q.frases(lineas, voz)
        flojas = [f["linea"] for f in informe if f["parecido"] < 0.85]
        if flojas:
            print(f"Aviso: líneas que conviene escuchar: {flojas}")
        return _montar(lineas, audios, Q.PAUSA, idioma)
    from kokoro import KPipeline

    # En Kokoro, la primera letra de la voz es su idioma: «e» español, «a» inglés
    # americano, «b» inglés británico.
    pipeline = KPipeline(lang_code=voz[0])
    audios = [_recortar(np.concatenate([np.asarray(a, dtype=np.float32) for _, _, a in pipeline(linea, voice=voz, speed=velocidad)]))
              for linea in lineas]
    return _montar(lineas, audios, PAUSA, idioma)


def _montar(lineas, audios, pausa, idioma):
    """Une las líneas ya dichas (24 kHz) y calcula los tiempos de cada palabra."""
    trozos, limites, t = [np.zeros(int(0.25 * FS_KOKORO))], [], 0.25
    for audio in audios:
        limites.append((t, t + len(audio) / FS_KOKORO))
        trozos += [audio, np.zeros(int(pausa * FS_KOKORO))]
        t += len(audio) / FS_KOKORO + pausa
    voz24 = np.concatenate(trozos)
    palabras = []
    for n, (linea, (a, b)) in enumerate(zip(lineas, limites), 1):
        palabras += repartir(linea.split(), a, b, n)
    metodo = "proporcional"
    try:
        palabras, afinadas = _afinar(voz24, lineas, limites, palabras, idioma)
        metodo = f"reconocedor de voz en {afinadas} de {len(lineas)} líneas; proporcional en el resto"
    except Exception as error:  # el vídeo sale igual, con tiempos proporcionales
        print(f"Aviso: no se pudo afinar con el reconocedor de voz: {error!r}")
    return resample_poly(voz24, FS, FS_KOKORO), palabras, metodo


def _afinar(voz24, lineas, limites, base, idioma="es"):
    from faster_whisper import WhisperModel

    modelo = WhisperModel("small", device="cpu", compute_type="int8")
    voz16 = resample_poly(voz24, 16000, FS_KOKORO).astype(np.float32)
    segmentos, _ = modelo.transcribe(voz16, language=idioma, word_timestamps=True, beam_size=5)
    oidas = [(normal(w.word), w.start, w.end) for s in segmentos for w in (s.words or []) if normal(w.word)]
    out, afinadas, i = [], 0, 0
    for n, (linea, (a, b)) in enumerate(zip(lineas, limites), 1):
        guion = linea.split()
        mias = [p for p in base if p.linea == n]
        dentro = [o for o in oidas if a - 0.2 <= (o[1] + o[2]) / 2 <= b + 0.2]
        pares = difflib.SequenceMatcher(None, [normal(p) for p in guion], [o[0] for o in dentro]).get_matching_blocks()
        casadas = {x.a + k: dentro[x.b + k] for x in pares for k in range(x.size)}
        if len(casadas) >= max(1, int(0.7 * len(guion))):
            afinadas += 1
            for k, p in enumerate(mias):
                if k in casadas:
                    p.inicio, p.fin = max(a - 0.05, casadas[k][1]), min(b + 0.1, casadas[k][2])
            for k in range(1, len(mias)):  # orden estricto, sin solapes hacia atrás
                mias[k].inicio = max(mias[k].inicio, mias[k - 1].inicio + 0.04)
                mias[k].fin = max(mias[k].fin, mias[k].inicio + 0.05)
        out += mias
    return out, afinadas

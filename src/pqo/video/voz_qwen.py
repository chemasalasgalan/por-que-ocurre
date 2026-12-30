"""Voces «vecino» (Por Qué Ocurre) y «veterano» (La Bufanda Cuenta) con Qwen3-TTS (Apache 2.0), frase a frase y con control de calidad.

Cada frase se dice, se escucha con el reconocedor de voz y, si no se entiende bien o va a un ritmo raro, se repite con
otra semilla; se queda la mejor toma.
"""
from __future__ import annotations

import difflib
import re
from pathlib import Path

import numpy as np
from scipy.signal import resample_poly

FS = 24000
PAUSA = 0.16
TOMAS = 4
REF = Path(__file__).resolve().parents[3] / "recursos" / "voz" / "vecino.wav"
REF_TEXTO = ("Imagina que ahora mismo, sin avisar, la Tierra deja de girar. El suelo se para, ¡pero tú no! "
             "Sales disparado hacia el este a casi mil trescientos kilómetros por hora. "
             "Y contigo salen los coches, los árboles... ¡y hasta el mar! "
             "¿Y sabes qué es lo peor? Que salir volando no es lo peor. Lo peor es lo que viene después.")


# voz: referencia, lo que dice y su ritmo natural en sílabas por segundo
VOCES = {
    "vecino": (REF, REF_TEXTO, 6.6),
    "veterano": (REF.with_name("veterano.wav"),
                 "La Segunda Guerra Mundial acabó en el cuarenta y cinco. Este soldado siguió luchando hasta el setenta y cuatro. "
                 "¿Sus órdenes? No rendirse jamás. Un día, del cielo caen panfletos: ¡la guerra ha terminado! "
                 "Pero él cree que es una trampa. Así que se queda en la selva casi veintinueve años. "
                 "¿Y tú? ¿Te lo habrías creído?", 6.2),
}


def letras(s: str) -> str:
    return re.sub(r"[^a-záéíóúüñ]", "", s.lower())


def parecido(dicho: str, oido: str) -> float:
    """Compara letra a letra, sin espacios («se para» y «separa» suenan igual). Con cifras en lo oído, no penaliza el número."""
    a, b = letras(dicho), letras(oido)
    if not a:
        return 0.0
    r = difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()
    if re.search(r"\d", oido):                               # «mil trescientos» se oye como «1.300»: cuenta solo lo que sí se oyó en letras
        casadas = sum(x.size for x in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())
        r = max(r, casadas / max(1, len(b)))
    return r


def recorta(x: np.ndarray, tope: float = 0.20) -> np.ndarray:
    """Quita el silencio de los extremos y acorta los de dentro a `tope` segundos."""
    n = FS // 100
    e = np.array([np.abs(x[i:i + n]).max() for i in range(0, len(x) - n + 1, n)])
    if len(e) == 0 or e.max() == 0:
        return x
    mudo = e < 0.02 * e.max()
    vivos = np.where(~mudo)[0]
    ini, fin = max(0, vivos[0] - 2), min(len(e), vivos[-1] + 6)
    sale, i = [], ini
    while i < fin:
        j = i
        while j < fin and mudo[j] == mudo[i]:
            j += 1
        k = min(j - i, int(tope * 100)) if mudo[i] else j - i
        sale.append(x[i * n:(i + k) * n])
        i = j
    y = np.concatenate(sale)
    m = min(len(y) // 2, FS // 200)                          # 5 ms de fundido: sin chasquidos
    y[:m] *= np.linspace(0, 1, m)
    y[-m:] *= np.linspace(1, 0, m)
    return y


def nota(igual: float, silabas_s: float, natural: float = 6.6) -> float:
    return igual - 0.06 * max(0.0, abs(silabas_s - natural) - 1.2)


def silabas(s: str) -> int:
    return max(1, len(re.findall(r"[aeiouáéíóúü]+", s.lower())))


def frases(lineas: list[str], voz: str = "vecino"):
    """Devuelve el audio de cada línea a 24 kHz y un informe con la nota de cada una."""
    import torch
    from faster_whisper import WhisperModel
    from qwen_tts import Qwen3TTSModel

    ref, ref_texto, natural = VOCES[voz]
    torch.set_num_threads(4)
    oye = WhisperModel("small", device="cpu", compute_type="int8")
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.float32)
    p = m.create_voice_clone_prompt(ref_audio=str(ref), ref_text=ref_texto)
    audios, informe = [], []
    for n, linea in enumerate(lineas):
        mejor = None
        for toma in range(TOMAS):
            torch.manual_seed(1000 * toma + n + 17)
            w, sr = m.generate_voice_clone(text=linea, language="Spanish", voice_clone_prompt=p, temperature=0.9, top_p=0.95,
                                           max_new_tokens=int(12.5 * (4 + len(linea) / 9)))
            x = np.asarray(w[0], dtype=np.float64)
            if sr != FS:
                x = resample_poly(x, FS, sr)
            x = recorta(x)
            seg, _ = oye.transcribe(resample_poly(x, 16000, FS).astype(np.float32), language="es", beam_size=5)
            oido = " ".join(s.text.strip() for s in seg)
            igual, ritmo = parecido(linea, oido), silabas(linea) / (len(x) / FS)
            v = nota(igual, ritmo, natural)
            if mejor is None or v > mejor[0]:
                mejor = (v, x, igual, ritmo, toma + 1, oido)
            if v >= 0.96:
                break
        v, x, igual, ritmo, toma, oido = mejor
        x = x * (0.09 / max(1e-6, np.sqrt(np.mean(x[np.abs(x) > 0.02 * np.abs(x).max()] ** 2))))  # todas igual de fuertes
        audios.append(np.clip(x, -0.98, 0.98).astype(np.float32))
        informe.append(dict(linea=n + 1, nota=round(v, 3), parecido=round(igual, 3), silabas_s=round(ritmo, 1), toma=toma, oido=oido))
        print(f"voz {n + 1}/{len(lineas)}: parecido {igual:.2f}, {ritmo:.1f} sílabas/s, toma {toma} | {oido}", flush=True)
    return audios, informe

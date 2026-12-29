"""Voces al estilo de los vídeos cortos virales: naturales, con energía y rápidas (175-200 palabras por minuto).

Cada variante hace varias tomas y se queda con la que mejor se entiende y va a buen ritmo. Qwen3-TTS (Apache 2.0).
"""
import difflib
import re
import subprocess
import sys

import numpy as np
import soundfile as sf
import torch
from qwen_tts import Qwen3TTSModel
from scipy.signal import resample_poly

from prueba_voz_humana import REF

TEXTO = ("Imagina que ahora mismo, sin avisar, la Tierra deja de girar. El suelo se para, ¡pero tú no! "
         "Sales disparado hacia el este a casi mil trescientos kilómetros por hora. "
         "Y contigo salen los coches, los árboles... ¡y hasta el mar! "
         "¿Y sabes qué es lo peor? Que salir volando no es lo peor. Lo peor es lo que viene después.")
BASE = ("Native speaker of Castilian Spanish from Spain, peninsular accent (distinción of z and s). Fast pace, around 190 words per minute, "
        "no long pauses. He sounds like a real person, not like an announcer or a robot: spontaneous, conversational, lively pitch changes, "
        "stressing the surprising words, quick natural breaths. Close microphone, clean studio sound. ")
VOCES = {
    "R1": "Man around 30, medium-low, slightly raspy voice with an intriguing, mysterious touch. Popular YouTube Shorts storyteller telling an unbelievable fact to a friend.",
    "R2": "Man around 27, medium pitch, warm and very energetic. Viral TikTok creator, excited, almost laughing at how crazy the story is.",
    "R3": "Man around 35, deep confident voice, urgent and intense, hooks the listener from the first word. Viral curiosities channel narrator.",
}
norma = lambda s: re.findall(r"\w+", s.lower().replace("1.300", "mil trescientos").replace("1300", "mil trescientos"))


def recorta(x, sr, tope=0.22):
    """Acorta los silencios de más de `tope` segundos, sin tocar las palabras."""
    n = int(0.01 * sr)
    e = np.array([np.abs(x[i:i + n]).max() for i in range(0, len(x) - n, n)])
    mudo, sale, i = e < 0.02 * np.abs(x).max(), [], 0
    while i < len(e):
        j = i
        while j < len(e) and mudo[j] == mudo[i]:
            j += 1
        k = min(j - i, int(tope / 0.01)) if mudo[i] else j - i
        sale.append(x[i * n:(i + k) * n])
        i = j
    return np.concatenate(sale)


def main(nombre, ref, salida):
    from faster_whisper import WhisperModel
    torch.set_num_threads(4)
    W = WhisperModel("small", device="cpu", compute_type="int8")
    clon = nombre == "R4"                                    # la voz de misterio que eligió, con más ritmo
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-" + ("Base" if clon else "VoiceDesign"), device_map="cpu", dtype=torch.float32)
    if clon:
        p = m.create_voice_clone_prompt(ref_audio=ref, ref_text=REF)
    tomas = []
    for semilla in (5, 17, 29, 43):
        torch.manual_seed(semilla)
        if clon:
            w, sr = m.generate_voice_clone(text=TEXTO, language="Spanish", voice_clone_prompt=p, temperature=0.95, top_p=0.95)
        else:
            w, sr = m.generate_voice_design(text=TEXTO, language="Spanish", instruct=BASE + VOCES[nombre])
        x = recorta(np.asarray(w[0], dtype=np.float32), sr)
        seg, _ = W.transcribe(resample_poly(x.astype(np.float64), 16000, sr).astype(np.float32), language="es")
        oido = " ".join(s.text for s in seg)
        igual = difflib.SequenceMatcher(None, norma(TEXTO), norma(oido)).ratio()
        ppm = len(TEXTO.split()) / (len(x) / sr) * 60
        tomas.append((igual - abs(ppm - 188) / 400, semilla, igual, ppm, x, sr, oido))
        print(f"  {nombre} semilla {semilla}: {len(x) / sr:.1f} s, {ppm:.0f} ppm, coincidencia {igual:.2f} | {oido}", flush=True)
    _, semilla, igual, ppm, x, sr, _ = max(tomas, key=lambda t: t[0])
    tempo = min(1.18, max(1.0, 188 / ppm))                   # el empujón final de ritmo, sin cambiar el tono
    sf.write("crudo.wav", x, sr)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "crudo.wav", "-af", f"atempo={tempo:.3f}", salida], check=True)
    print(f"ELEGIDA {nombre}: semilla {semilla}, coincidencia {igual:.2f}, {ppm:.0f} ppm x {tempo:.2f}")


if __name__ == "__main__":
    main(*sys.argv[1:])

"""Variantes más humanas de la voz 3 («misterio»), elegida por Chema el 28 dic 2026. Qwen3-TTS (Apache 2.0)."""
import difflib
import re
import sys

import numpy as np
import soundfile as sf
import torch
from qwen_tts import Qwen3TTSModel

REF = ("Imagina que ahora mismo, sin avisar, la Tierra deja de girar. El suelo se para. Tú no. "
       "Sales disparado hacia el este a casi mil trescientos kilómetros por hora. "
       "Y contigo salen los coches, los árboles y hasta el mar. Pero lo peor no es salir volando. Es lo que viene después.")
# frases sueltas y escritas como se habla: cada una lleva su propia entonación y su propia pausa detrás
FRASES = [("Imagina que ahora mismo... sin avisar... la Tierra deja de girar.", 0.45), ("El suelo se para.", 0.30), ("Tú, no.", 0.60),
          ("Sales disparado hacia el este, a casi mil trescientos kilómetros por hora.", 0.35),
          ("Y contigo salen los coches, los árboles... ¡y hasta el mar!", 0.50),
          ("Pero, ¿sabes qué? Lo peor no es salir volando.", 0.45), ("Es lo que viene después.", 0.2)]
HUMANO = ("Native speaker of Castilian Spanish from Madrid, Spain, with a clear peninsular accent (distinción of z and s). "
          "Man around 40, low, slightly raspy voice. He is a real person telling a mystery to a friend late at night, close to the microphone: "
          "natural breathing, small hesitations, changing rhythm, some words almost whispered and others with sudden energy, "
          "genuine curiosity, never like an announcer, never monotone. Studio quality, no background noise.")


def main(nombre, ref, salida):
    torch.set_num_threads(4)
    texto = " ".join(f for f, _ in FRASES)
    if nombre == "A":                                        # mismo timbre que la muestra 3, frase a frase
        torch.manual_seed(11)
        m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.float32)
        p = m.create_voice_clone_prompt(ref_audio=ref, ref_text=REF)
        trozos = []
        for f, pausa in FRASES:
            w, sr = m.generate_voice_clone(text=f, language="Spanish", voice_clone_prompt=p, temperature=0.95, top_p=0.95)
            x = np.asarray(w[0])
            idx = np.where(np.abs(x) > 0.015 * np.abs(x).max())[0]
            trozos += [x[max(0, idx[0] - int(.05 * sr)):idx[-1] + int(.08 * sr)], np.zeros(int(pausa * sr), dtype=x.dtype)]
        x = np.concatenate(trozos)
    else:                                                    # interpretación nueva, con respiración y titubeos
        torch.manual_seed({"B": 7, "C": 23, "D": 41}[nombre])
        m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32)
        w, sr = m.generate_voice_design(text=texto, language="Spanish", instruct=HUMANO)
        x = w[0]
    sf.write(salida, x, sr)
    from faster_whisper import WhisperModel                 # se le pasa el audio ya leído: su lector de archivos choca con PyAV
    from scipy.signal import resample_poly
    x16 = resample_poly(np.asarray(x, dtype=np.float64), 16000, sr).astype(np.float32)
    seg, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(x16, language="es")
    oido = " ".join(s.text for s in seg)
    n = lambda s: re.findall(r"\w+", s.lower().replace("1.300", "mil trescientos").replace("1300", "mil trescientos"))
    print(f"VOZ {nombre}: {len(x) / sr:.1f} s, coincidencia {difflib.SequenceMatcher(None, n(texto), n(oido)).ratio():.2f} | {oido}")


if __name__ == "__main__":
    main(*sys.argv[1:])

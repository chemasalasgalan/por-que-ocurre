"""Casting de voces para La Bufanda Cuenta: la misma historia con voces inventadas a partir de una descripción (ninguna es de una persona real).

python herramientas/casting_voz.py qwen-cuentista salida.wav      # modelos: qwen (Qwen3-TTS) y vox (VoxCPM2), los dos Apache 2.0
"""
import difflib
import re
import sys
import time

import numpy as np
import soundfile as sf
import torch
from scipy.signal import resample_poly

TEXTO = ("La Segunda Guerra Mundial acabó en el cuarenta y cinco. Este soldado siguió luchando hasta el setenta y cuatro. "
         "¿Sus órdenes? No rendirse jamás. Un día, del cielo caen panfletos: ¡la guerra ha terminado! "
         "Pero él cree que es una trampa. Así que se queda en la selva casi veintinueve años. "
         "¿Y tú? ¿Te lo habrías creído?")
BASE = ("Native speaker of Castilian Spanish from Spain, peninsular accent. Fast lively pace, no long pauses. Sounds like a real person telling "
        "an unbelievable true story to a friend: spontaneous, expressive, playful pitch changes, never like an announcer or a robot. "
        "Close microphone, clean studio sound. ")
VOCES = {
    "cuentista": "Man around 28, bright medium-pitched voice, charming and mischievous, you can hear him smiling. Viral animated-stories narrator.",
    "ella": "Woman around 28, warm, clear and very expressive voice, curious and funny. Viral animated-stories narrator.",
    "veterano": "Man around 50, deep warm slightly raspy voice, wise storyteller with dry humour and suspense.",
}


def norma(s):
    s = s.lower().replace("45", "cuarenta y cinco").replace("74", "setenta y cuatro").replace("29", "veintinueve")
    return re.findall(r"\w+", s)


def main(nombre, salida):
    from faster_whisper import WhisperModel
    modelo, voz = nombre.split("-")
    desc = BASE + VOCES[voz]
    torch.set_num_threads(4)
    oye = WhisperModel("small", device="cpu", compute_type="int8")
    if modelo == "qwen":
        from qwen_tts import Qwen3TTSModel
        m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32)

        def decir():
            w, sr = m.generate_voice_design(text=TEXTO, language="Spanish", instruct=desc)
            return np.asarray(w[0], dtype=np.float64), sr
    else:
        from voxcpm import VoxCPM
        m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False)

        def decir():
            w = m.generate(text=f"({desc}){TEXTO}", cfg_value=2.0, inference_timesteps=10)
            return np.asarray(w, dtype=np.float64).squeeze(), m.tts_model.sample_rate
    tomas, t0 = [], time.time()
    for semilla in (5, 17, 29, 43):
        if tomas and time.time() - t0 > 3000:                 # sin pasarse del límite de la máquina
            break
        torch.manual_seed(semilla)
        x, sr = decir()
        seg, _ = oye.transcribe(resample_poly(x, 16000, sr).astype(np.float32), language="es", beam_size=5)
        oido = " ".join(s.text.strip() for s in seg)
        igual = difflib.SequenceMatcher(None, norma(TEXTO), norma(oido)).ratio()
        ppm = len(TEXTO.split()) / (len(x) / sr) * 60
        tomas.append((igual - abs(ppm - 180) / 400, semilla, igual, ppm, x, sr))
        print(f"{nombre} semilla {semilla}: {len(x) / sr:.1f} s, {ppm:.0f} ppm, coincidencia {igual:.2f}, {time.time() - t0:.0f} s | {oido}", flush=True)
    _, semilla, igual, ppm, x, sr = max(tomas, key=lambda t: t[0])
    sf.write(salida, x, sr)
    print(f"ELEGIDA {nombre}: semilla {semilla}, coincidencia {igual:.2f}, {ppm:.0f} ppm, {sr} Hz")


if __name__ == "__main__":
    main(*sys.argv[1:])

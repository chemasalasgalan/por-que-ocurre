"""Voces en español creadas con Qwen3-TTS VoiceDesign (Apache 2.0): inventadas a partir de una descripción, de nadie real."""
import sys
import time
from pathlib import Path

import soundfile as sf
import torch
from qwen_tts import Qwen3TTSModel

TEXTO = ("Imagina que ahora mismo, sin avisar, la Tierra deja de girar. El suelo se para. Tú no. "
         "Sales disparado hacia el este a casi mil trescientos kilómetros por hora. "
         "Y contigo salen los coches, los árboles y hasta el mar. Pero lo peor no es salir volando. Es lo que viene después.")
BASE = "Native speaker of Castilian Spanish from Madrid, Spain, with a clear peninsular accent (distinción of z and s). Studio quality, no background noise. "
VOCES = {
    "1-grave-viral": "Adult man around 35, deep and confident voice, firm and energetic narrator of viral facts videos on TikTok and YouTube Shorts, fast pace, strong hook, crisp diction.",
    "2-joven-energico": "Young man around 25, bright and energetic voice, friendly YouTuber telling surprising facts, fast and lively pace, natural enthusiasm.",
    "3-misterio": "Man around 40, low, slightly raspy and cinematic voice, storyteller of mysteries and curiosities, intense and suspenseful, medium-fast pace.",
    "4-cercano": "Man around 30, warm medium voice, natural and conversational science communicator, a touch of humour, agile pace, expressive intonation.",
}


def main(nombre, salida):
    torch.manual_seed(7)
    torch.set_num_threads(4)
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32)
    t = time.time()
    w, sr = m.generate_voice_design(text=TEXTO, language="Spanish", instruct=BASE + VOCES[nombre])
    Path(salida).mkdir(parents=True, exist_ok=True)
    sf.write(f"{salida}/{nombre}.wav", w[0], sr)
    d = len(w[0]) / sr
    print(f"{nombre}: {d:.1f} s de audio, {len(TEXTO.split()) / d * 60:.0f} ppm, {time.time() - t:.0f} s de cálculo")


if __name__ == "__main__":
    main(*sys.argv[1:])

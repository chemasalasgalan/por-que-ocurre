"""Shorts de La Bufanda Cuenta / Scarf Tales (formato vertical a pantalla completa).

Uso:
  python3 herramientas/short_bufanda.py --short s1 --idioma en --salida out              # con voz (kokoro)
  python3 herramientas/short_bufanda.py --short s1 --idioma en --simulado --solo-fotogramas 0,5,12
"""
from __future__ import annotations

import argparse
import importlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.io import wavfile

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))
from pqo.video import voz as V  # noqa: E402
from pqo.video.audio import FS, mezclar  # noqa: E402
from pqo.video import subtitulos as SUB  # noqa: E402

W, H, FPS, S = 1080, 1920, 30, 2
F_NEGRA = RAIZ / "recursos" / "fuentes" / "Inter-Black.otf"
NEGRO = (20, 20, 24)
BLANCO = (255, 255, 255)
MOSTAZA = (242, 176, 44)
# en: am_fenrir a 1,12 (unas 166 palabras por minuto), elegida por Chema el 22 dic 2026
VOCES = {"en": ("am_fenrir", 1.12), "es": ("em_santa", 0.9)}
SUB_Y = 1470


def fuente(tam):
    return ImageFont.truetype(str(F_NEGRA), int(tam * S))


def texto(d, x, y, t, tam, color=BLANCO, borde=NEGRO, grosor=8):
    d.text((x * S, y * S), t, font=fuente(tam), fill=color, stroke_width=int(grosor * S),
           stroke_fill=borde, anchor="mm")


def preparar(nombre, idioma, simulado):
    G = importlib.import_module(f"pqo.monigote.short_{nombre}")
    guion = G.GUION[idioma]
    frases = [linea for linea, _ in guion]
    if simulado:
        voz, palabras, metodo = V.simular(frases)
    else:
        nombre_voz, velocidad = VOCES[idioma]
        voz, palabras, metodo = V.sintetizar(frases, nombre_voz, velocidad, idioma)
    ini = {n: min(p.inicio for p in palabras if p.linea == n) for n in range(1, len(frases) + 1)}
    dur = palabras[-1].fin + 1.0
    escenas = []
    for n, (_, escena) in enumerate(guion, 1):
        if escena and (not escenas or escenas[-1][1] != escena):
            escenas.append([0.0 if n == 1 else ini[n] - 0.1, escena])
    SUB.MAX_PALABRAS, SUB.MAX_LETRAS = 3, 16
    grupos = SUB.agrupar(palabras)
    return dict(G=G, voz=voz, palabras=palabras, metodo=metodo, dur=dur, escenas=escenas, grupos=grupos,
                frases=frases, idioma=idioma)


def subtitulos(d, grupos, t):
    for i, g in enumerate(grupos):
        siguiente = grupos[i + 1][0].inicio if i + 1 < len(grupos) else g[-1].fin + 0.6
        if not (g[0].inicio - 0.04 <= t < min(g[-1].fin + 0.45, siguiente)):
            continue
        f = fuente(84)
        palabras = [p.texto.upper() for p in g]
        anchos = [d.textlength(p, font=f) for p in palabras]
        esp = 26 * S
        x = W * S / 2 - (sum(anchos) + esp * (len(anchos) - 1)) / 2
        for p, w, q in zip(palabras, anchos, g):
            color = MOSTAZA if q.inicio <= t < q.fin + 0.08 else BLANCO
            d.text((x + w / 2, SUB_Y * S), p, font=f, fill=color, stroke_width=10 * S, stroke_fill=NEGRO,
                   anchor="mm")
            x += w + esp
        return


def fotograma(T, P):
    G = P["G"]
    k = max(i for i, e in enumerate(P["escenas"]) if e[0] <= T + 1e-9)
    ini, nombre = P["escenas"][k]
    fin = P["escenas"][k + 1][0] if k + 1 < len(P["escenas"]) else P["dur"]
    img = Image.new("RGB", (W * S, H * S), (0, 0, 0))
    d = ImageDraw.Draw(img)
    getattr(G, nombre)(d, T - ini, fin - ini, T, S, P["idioma"])
    # gancho entero desde el fotograma 0
    l1, l2 = G.GANCHO[P["idioma"]]
    d.rounded_rectangle([60 * S, 150 * S, 1020 * S, 400 * S], radius=36 * S, fill=NEGRO)
    texto(d, 540, 228, l1, 62, BLANCO, NEGRO, 0)
    texto(d, 540, 320, l2, 62, MOSTAZA, NEGRO, 0)
    d.rounded_rectangle([90 * S, 425 * S, (90 + 900 * min(1, T / P["dur"])) * S, 433 * S], radius=4 * S,
                        fill=MOSTAZA)
    subtitulos(d, P["grupos"], T)
    return img.resize((W, H), Image.BILINEAR)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--short", required=True)
    ap.add_argument("--idioma", default="en", choices=["en", "es"])
    ap.add_argument("--simulado", action="store_true")
    ap.add_argument("--solo-fotogramas", default=None)
    ap.add_argument("--salida", default="out")
    a = ap.parse_args()
    out = RAIZ / a.salida
    out.mkdir(parents=True, exist_ok=True)
    P = preparar(a.short, a.idioma, a.simulado)
    base = f"bufanda-{a.short}-{a.idioma}"
    if a.solo_fotogramas:
        for s in a.solo_fotogramas.split(","):
            fotograma(float(s), P).save(out / f"{base}-{float(s):05.1f}.jpg", quality=88)
        print(json.dumps({"duracion_s": round(P["dur"], 1), "escenas": P["escenas"]}))
        return 0
    eventos = [(0.05, "impacto")] + [(e[0], "barrido") for e in P["escenas"][1:]]
    efectos = getattr(P["G"], "EFECTOS", {})
    for ini, escena in P["escenas"]:          # efectos propios de cada escena, en segundos desde su inicio
        eventos += [(ini + dt, nombre) for dt, nombre in efectos.get(escena, [])]
    pista = mezclar(P["voz"], P["dur"], eventos, [], con_musica=True)
    wav = out / f"{base}.wav"
    wavfile.write(wav, FS, (pista * 32767).astype(np.int16))
    video = out / f"{base}.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-i", str(wav), "-af", "loudnorm=I=-14:TP=-2:LRA=11",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest", "-movflags", "+faststart", str(video)],
        stdin=subprocess.PIPE)
    for i in range(int(P["dur"] * FPS)):
        ff.stdin.write(fotograma(i / FPS, P).tobytes())
    ff.stdin.close()
    if ff.wait() != 0:
        return 1
    wav.unlink()
    qc = {"short": a.short, "idioma": a.idioma, "duracion_s": round(float(P["dur"]), 2),
          "alineacion": P["metodo"], "escenas": P["escenas"], "texto": P["frases"]}
    (out / f"control-{base}.json").write_text(json.dumps(qc, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(qc, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Shorts de La Bufanda Cuenta / Scarf Tales (formato vertical a pantalla completa).

Uso:
  python3 herramientas/short_bufanda.py --short s1 --idioma en --salida out              # con voz (kokoro)
  python3 herramientas/short_bufanda.py --short s1 --idioma en --simulado --solo-fotogramas 0,5,12
"""
from __future__ import annotations

import argparse
import importlib
import json
import pickle
import subprocess
import sys
from dataclasses import replace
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
VOCES = {"en": ("am_fenrir", 1.12), "es": ("veterano", 1.0)}   # es: elegida el 30 dic 2026 (Qwen3-TTS)
SUB_Y = 1470
GANCHO_HASTA = 2.0          # segundos que se ve el rótulo inicial


def fuente(tam):
    return ImageFont.truetype(str(F_NEGRA), int(tam * S))


def texto(d, x, y, t, tam, color=BLANCO, borde=NEGRO, grosor=8):
    d.text((x * S, y * S), t, font=fuente(tam), fill=color, stroke_width=int(grosor * S),
           stroke_fill=borde, anchor="mm")


# Cierre que invita a comentar y a suscribirse (orden de Chema, 22 dic 2026). Cada Short
# puede traer el suyo en CIERRE; si no, se usa este. La frase hablada se añade al guion.
CIERRE = {
    "en": {"voz": "What would you have done? Tell me in the comments.",
           "pantalla": ("WHAT WOULD YOU", "HAVE DONE?"), "abajo": "SUBSCRIBE FOR MORE STORIES"},
    "es": {"voz": "¿Y tú qué habrías hecho? Dímelo en los comentarios.",
           "pantalla": ("¿Y TÚ QUÉ", "HABRÍAS HECHO?"), "abajo": "SUSCRÍBETE PARA MÁS HISTORIAS"},
}


S1 = importlib.import_module("pqo.monigote.short_s1")


def preparar(nombre, idioma, simulado, con_cierre=None):
    G = importlib.import_module(f"pqo.monigote.short_{nombre}")
    guion = list(G.GUION[idioma])
    if con_cierre is None:
        con_cierre = getattr(G, "CON_CIERRE", True)
    cierre = getattr(G, "CIERRE", CIERRE)[idioma] if con_cierre else None
    if cierre:
        guion.append((cierre["voz"], None))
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
    # nombres que se dicen de una forma y se escriben de otra (SE_ESCRIBE = {"Voytek.": "Wojtek."})
    escribe = getattr(G, "SE_ESCRIBE", {})
    palabras = [replace(p, texto=escribe.get(p.texto, p.texto)) for p in palabras]
    SUB.MAX_PALABRAS, SUB.MAX_LETRAS = 3, 16
    grupos = SUB.agrupar(palabras)
    inicio_cierre = ini[len(frases)] - 0.15 if cierre else None
    return dict(G=G, voz=voz, palabras=palabras, metodo=metodo, dur=dur, escenas=escenas, grupos=grupos,
                frases=frases, idioma=idioma, cierre=cierre, inicio_cierre=inicio_cierre)


def boton_cierre(rotulo):
    """Bordes del botón y tamaño de letra: el texto siempre queda dentro, con 45 px de aire a cada lado."""
    tam = 44
    while fuente(tam).getlength(rotulo) / S > 860 - 90:
        tam -= 1
    medio = max(370, fuente(tam).getlength(rotulo) / S / 2 + 45)
    return 540 - medio, 540 + medio, tam


def tarjeta_cierre(img, d, T, P):
    """Pregunta grande al final y aviso de suscripción, sobre la última escena oscurecida."""
    k = min(1.0, max(0.0, (T - P["inicio_cierre"]) / 0.35))
    capa = Image.new("RGBA", img.size, (12, 14, 20, int(205 * k)))
    img.paste(Image.alpha_composite(img.convert("RGBA"), capa).convert("RGB"))
    d = ImageDraw.Draw(img)
    # panel opaco detrás de la pregunta, para que no se mezcle con los textos de la última escena
    panel = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(panel).rounded_rectangle([40 * S, 650 * S, 1040 * S, 1290 * S], radius=40 * S,
                                            fill=(18, 20, 28, int(240 * k)))
    img.paste(Image.alpha_composite(img.convert("RGBA"), panel).convert("RGB"))
    d = ImageDraw.Draw(img)
    esc = 0.85 + 0.15 * k
    l1, l2 = P["cierre"]["pantalla"]
    texto(d, 540, 760, l1, 84 * esc, BLANCO, NEGRO, 10)
    texto(d, 540, 870, l2, 84 * esc, MOSTAZA, NEGRO, 10)
    texto(d, 540, 1000, "↓   ↓   ↓", 64 * esc, BLANCO, NEGRO, 8)
    izq, dcha, tam = boton_cierre(P["cierre"]["abajo"])
    d.rounded_rectangle([izq * S, 1150 * S, dcha * S, 1250 * S], radius=50 * S, fill=(214, 52, 52))
    texto(d, 540, 1200, P["cierre"]["abajo"], tam, BLANCO, NEGRO, 0)
    return d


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
    S1.IDIOMA = P["idioma"]
    getattr(G, nombre)(d, T - ini, fin - ini, T, S, P["idioma"])
    # gancho entero desde el fotograma 0; sale por arriba y deja la historia a pantalla completa (Chema, 28 dic 2026)
    q = min(1.0, max(0.0, (T - GANCHO_HASTA) / 0.3))
    if q < 1.0:
        l1, l2 = G.GANCHO[P["idioma"]]
        y = -420 * q * q
        d.rounded_rectangle([60 * S, (150 + y) * S, 1020 * S, (400 + y) * S], radius=36 * S, fill=NEGRO)
        texto(d, 540, 228 + y, l1, 62, BLANCO, NEGRO, 0)
        texto(d, 540, 320 + y, l2, 62, MOSTAZA, NEGRO, 0)
    if P["cierre"] and T >= P["inicio_cierre"]:
        d = tarjeta_cierre(img, d, T, P)
    else:
        subtitulos(d, P["grupos"], T)
    return img.resize((W, H), Image.BILINEAR)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--short", required=True)
    ap.add_argument("--idioma", default="en", choices=["en", "es"])
    ap.add_argument("--simulado", action="store_true")
    ap.add_argument("--solo-fotogramas", default=None)
    ap.add_argument("--salida", default="out")
    ap.add_argument("--sin-cierre", action="store_true")
    ap.add_argument("--con-cierre", action="store_true")
    ap.add_argument("--guardar", help="carpeta: solo voz y tiempos, para renderizar en 3D")
    ap.add_argument("--cargar", help="voz.pkl de --guardar")
    a = ap.parse_args()
    out = RAIZ / a.salida
    out.mkdir(parents=True, exist_ok=True)
    if a.cargar:                              # voz y tiempos ya hechos (flujo Short 3D): los mismos que usó Blender
        P = pickle.loads(Path(a.cargar).read_bytes())
        P["G"] = importlib.import_module(f"pqo.monigote.short_{a.short}")
    else:
        P = preparar(a.short, a.idioma, a.simulado, False if a.sin_cierre else (True if a.con_cierre else None))
    if a.guardar:
        c = Path(a.guardar)
        c.mkdir(parents=True, exist_ok=True)
        (c / "voz.pkl").write_bytes(pickle.dumps({k: v for k, v in P.items() if k != "G"}))
        (c / "tiempos.json").write_text(json.dumps({"dur": float(P["dur"]), "inicio_cierre": P["inicio_cierre"] and float(P["inicio_cierre"]),
                                                    "escenas": [[float(x), y] for x, y in P["escenas"]]}), encoding="utf-8")
        return 0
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

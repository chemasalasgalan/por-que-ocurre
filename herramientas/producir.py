"""Produce un tramo de vídeo: voz, imagen, subtítulos, sonido y control de calidad.

Uso:
  python herramientas/producir.py --simulado            # sin voz, para probar el montaje
  python herramientas/producir.py                       # con voz (necesita kokoro)
  python herramientas/producir.py --idioma en           # versión en inglés
  python herramientas/producir.py --simulado --recoger-textos textos.json
                                                        # lista los textos en pantalla del bloque
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
import time
from pathlib import Path
from types import SimpleNamespace

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

import numpy as np  # noqa: E402
from scipy.io import wavfile  # noqa: E402

from pqo.config import cargar_perfil  # noqa: E402
import importlib  # noqa: E402
from pqo.video import voz as V  # noqa: E402
from pqo.video.audio import FS, mezclar  # noqa: E402
from pqo.video import lienzo as LZ  # noqa: E402
from pqo.video.lienzo import ALTO, ANCHO, BLANCO, FONDO, Lienzo, mezcla, prog, sale  # noqa: E402
from pqo.video.subtitulos import agrupar, dibujar, srt  # noqa: E402

FPS = 30
# bloque -> (archivo de narración, módulo con sus escenas)
BLOQUES = {"apertura": ("apertura.txt", "pqo.video.escenas_001"),
           "b1": ("b1.txt", "pqo.video.escenas_001_b1"),
           "b2": ("b2.txt", "pqo.video.escenas_001_b2"),
           "b3": ("b3.txt", "pqo.video.escenas_001_b3"),
           "b4": ("b4.txt", "pqo.video.escenas_001_b4"),
           "b5": ("b5.txt", "pqo.video.escenas_001_b5")}


def estrellas(L, T):
    """Fondo con tres capas que se mueven a distinta velocidad: da profundidad."""
    for i in range(90):
        capa = i % 3
        x = (i * 733 % 1920 - T * (6 + 14 * capa)) % 1920
        y = i * 397 % 1080
        L.circulo(x, y, 1.2 + capa * 0.9, relleno=mezcla(FONDO, BLANCO, 0.12 + 0.10 * capa))


PLANOS = {}  # línea -> (zoom, cx, cy): cambio de plano dentro de una escena


def fotograma(T, escenas, lineas_ini, grupos, claves):
    k = max(i for i, e in enumerate(escenas) if e["ini"] <= T + 1e-9)
    e = escenas[k]
    t, dur = T - e["ini"], e["fin"] - e["ini"]
    zoom = 1 + 0.035 * (t / dur) + 0.09 * (1 - sale(prog(t, 0, 0.32)))
    frase = max((v for v in lineas_ini.values() if v <= T + 1e-9), default=0.0)
    if frase - e["ini"] > 0.6:  # no se suma al golpe de entrada de la escena
        zoom += 0.03 * (1 - sale(prog(T - frase, 0, 0.28)))
    cx, cy = ANCHO / 2, ALTO / 2
    cortes = [(lineas_ini[n], p) for n, p in PLANOS.items() if e["ini"] < lineas_ini[n] <= T + 1e-9]
    if cortes:  # el último plano declarado dentro de esta escena manda
        cuando, (z, cx, cy) = max(cortes, key=lambda c: c[0])
        zoom = zoom * z + 0.06 * (1 - sale(prog(T - cuando, 0, 0.3)))
    L = Lienzo(zoom=zoom, cx=cx, cy=cy)
    estrellas(L, T)
    ctx = SimpleNamespace(T=T, rel=lambda n: lineas_ini[n] - e["ini"])
    e["f"](L, t, dur, ctx)
    dibujar(L, grupos, T, claves)
    return L.imagen()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--simulado", action="store_true")
    ap.add_argument("--bloque", default="apertura", choices=sorted(BLOQUES))
    ap.add_argument("--salida", default="out")
    ap.add_argument("--sin-musica", action="store_true", help="solo voz y efectos; la música se añade al unir")
    ap.add_argument("--hasta", type=float, default=None, help="segundos a renderizar (pruebas)")
    ap.add_argument("--solo-fotogramas", default=None, help="tiempos separados por comas: guarda PNG y termina")
    ap.add_argument("--idioma", default="es", choices=["es", "en"])
    ap.add_argument("--voz", default=None, help="voz de Kokoro; por defecto, la del perfil para ese idioma")
    ap.add_argument("--recoger-textos", default=None, help="guarda en este JSON los textos en pantalla y termina")
    a = ap.parse_args()
    out = RAIZ / a.salida
    out.mkdir(parents=True, exist_ok=True)
    perfil = cargar_perfil()
    archivo, modulo = BLOQUES[a.bloque]
    E = importlib.import_module(modulo)
    guiones = RAIZ / "guiones/001-tierra-gira"
    if a.idioma != "es":
        guiones = guiones / a.idioma
    lineas = [l.strip() for l in (guiones / archivo).read_text(encoding="utf-8").splitlines() if l.strip()]
    pref = "video-001" if a.idioma == "es" else f"video-001-{a.idioma}"
    if a.idioma == "es":
        claves, mostrar = E.CLAVES, getattr(E, "MOSTRAR", {})
    else:  # textos en pantalla, palabras resaltadas y grafías del otro idioma
        T = importlib.import_module(f"pqo.video.textos_{a.idioma}")
        LZ.TRADUCCION.update(T.TEXTOS)
        claves, mostrar = T.CLAVES[a.bloque], T.MOSTRAR

    if a.simulado:
        voz, palabras, metodo = V.simular(lineas)
    else:
        nombre_voz = a.voz or perfil["voz"][a.idioma]
        velocidad = perfil["voz"].get(f"velocidad_{a.idioma}", perfil["voz"]["velocidad"])
        voz, palabras, metodo = V.sintetizar(lineas, nombre_voz, velocidad, a.idioma)
    dur_total = palabras[-1].fin + 1.6
    lineas_ini = {n: min(p.inicio for p in palabras if p.linea == n) for n in range(1, len(lineas) + 1)}
    # Palabras que se escriben distinto de como se le dictan a la voz (p. ej. «Fucó» → «Foucault»).
    from pqo.video.subtitulos import normal as _normal
    for p in palabras:
        escrito = mostrar.get(_normal(p.texto))
        if escrito:
            p.texto = escrito + "".join(c for c in p.texto[-2:] if c in ".,;:?!")
    grupos = agrupar(palabras)

    PLANOS.clear()
    PLANOS.update(getattr(E, "PLANOS", {}))
    escenas = []
    for j, (linea, f, fx) in enumerate(E.ESCENAS):
        escenas.append({"ini": 0.0 if j == 0 else lineas_ini[linea] - 0.12, "f": f, "fx": fx, "nombre": f.__name__})
    golpe_inicial = getattr(E, "GOLPE_INICIAL", 1.3)
    for j, e in enumerate(escenas):
        e["fin"] = escenas[j + 1]["ini"] if j + 1 < len(escenas) else dur_total

    if a.recoger_textos:
        LZ.REGISTRO = set()
        for i in range(int(dur_total * 3)):  # tres fotogramas por segundo bastan para verlos todos
            fotograma(i / 3, escenas, lineas_ini, grupos, claves)
        Path(a.recoger_textos).write_text(json.dumps(sorted(LZ.REGISTRO), ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{len(LZ.REGISTRO)} textos en pantalla")
        return 0

    if a.solo_fotogramas:
        for s in a.solo_fotogramas.split(","):
            fotograma(float(s), escenas, lineas_ini, grupos, claves).save(out / f"f_{float(s):06.2f}.png")
        print(json.dumps({e["nombre"]: round(e["ini"], 2) for e in escenas}))
        return 0

    # --- sonido ---
    eventos = [(e["ini"] + (golpe_inicial if j == 0 else 0.0), e["fx"]) for j, e in enumerate(escenas)]
    eventos += [(lineas_ini[n] + d, fx) for n, d, fx in E.EFECTOS]
    con_efecto = {n for n, _, _ in E.EFECTOS}
    eventos += [(lineas_ini[n], "barrido") for n in PLANOS if n not in con_efecto]
    silencios = [(lineas_ini[n] - s, lineas_ini[n]) for n, s in E.SILENCIOS]
    (out / f"silencios{pref[9:]}-{a.bloque}.json").write_text(json.dumps(silencios), encoding="utf-8")
    mezcla_final = mezclar(voz, dur_total, eventos, silencios, con_musica=not a.sin_musica)
    wavfile.write(out / "mezcla.wav", FS, (mezcla_final * 32767).astype(np.int16))

    # --- imagen ---
    n = int((a.hasta or dur_total) * FPS)
    video = out / f"{pref}-{a.bloque}.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ANCHO}x{ALTO}",
         "-r", str(FPS), "-i", "-", "-i", str(out / "mezcla.wav"),
         "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
         "-movflags", "+faststart", str(video)], stdin=subprocess.PIPE)
    t0 = time.time()
    for i in range(n):
        ff.stdin.write(fotograma(i / FPS, escenas, lineas_ini, grupos, claves).tobytes())
    ff.stdin.close()
    if ff.wait() != 0:
        return 1
    seg_render = time.time() - t0

    (out / f"{pref}-{a.bloque}.srt").write_text(srt(grupos), encoding="utf-8")
    duraciones = [round(e["fin"] - e["ini"], 2) for e in escenas]
    qc = {
        "duracion_s": round(dur_total, 2),
        "fotogramas": n,
        "segundos_de_render": round(seg_render, 1),
        "alineacion_de_palabras": metodo,
        "palabras": len(palabras),
        "grupos_de_subtitulos": len(grupos),
        "escenas": {e["nombre"]: {"inicio": round(e["ini"], 2), "dura": d} for e, d in zip(escenas, duraciones)},
        "escena_mas_larga_s": max(duraciones),
        "tiempos_de_linea": {str(k): round(v, 2) for k, v in lineas_ini.items()},
        "idioma": a.idioma,
        "textos_sin_traducir": sorted(LZ.SIN_TRADUCIR),
    }
    (out / f"control-de-calidad{pref[9:]}-{a.bloque}.json").write_text(json.dumps(qc, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(qc, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

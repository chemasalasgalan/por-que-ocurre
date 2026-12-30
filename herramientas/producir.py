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
from pqo.video.videos import VIDEOS  # noqa: E402

FPS = 30

def estrellas(L, T):
    """Fondo con tres capas que se mueven a distinta velocidad: da profundidad."""
    for i in range(90):
        capa = i % 3
        x = (i * 733 % 1920 - T * (6 + 14 * capa)) % 1920
        y = i * 397 % 1080
        L.circulo(x, y, 1.2 + capa * 0.9, relleno=mezcla(FONDO, BLANCO, 0.12 + 0.10 * capa))


BLOQUE = "apertura"  # el que se está produciendo (para buscar sus fotogramas 3D)
PLANOS = {}  # línea -> (zoom, cx, cy): cambio de plano dentro de una escena
REALES = []  # planos reales de bancos libres: {"ini", "fin", "carpeta", "credito"}


def preparar_reales(E, lineas_ini, tmp: Path, idioma: str = "es"):
    """Extrae a JPEG los fotogramas de cada plano real declarado por el bloque (PLANOS_REALES)."""
    REALES.clear()
    for k, p in enumerate(getattr(E, "PLANOS_REALES", [])):
        fuente = RAIZ / "recursos" / "planos" / p["archivo"]
        if not fuente.exists():
            print(f"aviso: falta {fuente}; el plano real se omite", file=sys.stderr)
            continue
        carpeta = tmp / f"plano{k}"
        carpeta.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(p.get("desde", 0)), "-t", str(p["dura"] + 0.5),
                        "-i", str(fuente), "-an", "-vf",
                        (p["recorte"] + "," if p.get("recorte") else "") +  # p. ej. quedarse con media pantalla
                        "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,"
                        "eq=brightness=-0.05:saturation=1.08", "-q:v", "3", str(carpeta / "%05d.jpg")], check=True)
        ini = lineas_ini[p["linea"]] + p.get("retraso", 0.0)
        REALES.append({"ini": ini, "fin": ini + p["dura"], "carpeta": carpeta, "credito": p.get(f"credito_{idioma}", p["credito"]),
                       "n": len(list(carpeta.glob("*.jpg")))})


def fotograma_real(T, grupos, claves):
    from PIL import Image
    for r in REALES:
        if r["ini"] <= T < r["fin"] and r["n"]:
            i = min(r["n"], 1 + int((T - r["ini"]) * FPS))
            fondo = Image.open(r["carpeta"] / f"{i:05d}.jpg").convert("RGB")
            L = Lienzo()
            L.texto(40, 1050, r["credito"], 22, mezcla(FONDO, BLANCO, 0.75), "semibold", "lm", literal=True)
            dibujar(L, grupos, T, claves)
            return L.imagen(fondo)
    return None


def fotograma(T, escenas, lineas_ini, grupos, claves):
    real = fotograma_real(T, grupos, claves)
    if real is not None:
        return real
    k = max(i for i, e in enumerate(escenas) if e["ini"] <= T + 1e-9)
    e = escenas[k]
    t, dur = T - e["ini"], e["fin"] - e["ini"]
    if hasattr(e["f"], "nombre3d"):              # el movimiento de cámara ya va en el 3D: rótulos y subtítulos, quietos
        from pqo.video.en3d import fondo_3d
        fondo = fondo_3d(BLOQUE, int(round(T * FPS)))
        L = Lienzo()
        e["f"](L, t, dur, SimpleNamespace(T=T, rel=lambda n: lineas_ini[n] - e["ini"]))
        dibujar(L, grupos, T, claves)
        return L.imagen(fondo)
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
    ap.add_argument("--video", default="001", choices=sorted(VIDEOS))
    ap.add_argument("--bloque", default="apertura")
    ap.add_argument("--salida", default="out")
    ap.add_argument("--sin-musica", action="store_true", help="solo voz y efectos; la música se añade al unir")
    ap.add_argument("--hasta", type=float, default=None, help="segundos a renderizar (pruebas)")
    ap.add_argument("--solo-fotogramas", default=None, help="tiempos separados por comas: guarda PNG y termina")
    ap.add_argument("--idioma", default="es", choices=["es", "en"])
    ap.add_argument("--voz", default=None, help="voz de Kokoro; por defecto, la del perfil para ese idioma")
    ap.add_argument("--recoger-textos", default=None, help="guarda en este JSON los textos en pantalla y termina")
    ap.add_argument("--guardar", default=None, help="guarda voz-<bloque>.pkl y tiempos-<bloque>.json en esta carpeta y termina")
    ap.add_argument("--cargar", default=None, help="usa la voz guardada en esta carpeta, sin sintetizar")
    a = ap.parse_args()
    global BLOQUE
    BLOQUE = a.bloque
    out = RAIZ / a.salida
    out.mkdir(parents=True, exist_ok=True)
    perfil = cargar_perfil()
    V_ = VIDEOS[a.video]
    archivo, modulo = V_["bloques"][a.bloque]
    E = importlib.import_module(modulo)
    guiones = RAIZ / "guiones" / V_["carpeta"]
    if a.idioma != "es":
        guiones = guiones / a.idioma
    lineas = [l.strip() for l in (guiones / archivo).read_text(encoding="utf-8").splitlines() if l.strip()]
    pref = f"video-{a.video}" if a.idioma == "es" else f"video-{a.video}-{a.idioma}"
    # sufijo de los informes: el 001 conserva sus nombres de siempre
    qs = ("" if a.video == "001" else f"-{a.video}") + ("" if a.idioma == "es" else f"-{a.idioma}")
    if a.idioma == "es":
        claves, mostrar = E.CLAVES, getattr(E, "MOSTRAR", {})
    else:  # textos en pantalla, palabras resaltadas y grafías del otro idioma
        T = importlib.import_module(V_["textos"][a.idioma])
        LZ.TRADUCCION.update(T.TEXTOS)
        claves, mostrar = T.CLAVES[a.bloque], T.MOSTRAR

    if a.cargar:
        import pickle
        voz, palabras, metodo = pickle.loads((Path(a.cargar) / f"voz-{a.bloque}.pkl").read_bytes())
    elif a.simulado:
        voz, palabras, metodo = V.simular(lineas)
    else:
        nombre_voz = a.voz or perfil["voz"][a.idioma]
        velocidad = perfil["voz"].get(f"velocidad_{a.idioma}", perfil["voz"]["velocidad"])
        voz, palabras, metodo = V.sintetizar(lineas, nombre_voz, velocidad, a.idioma)
    if a.guardar:
        import pickle
        Path(a.guardar).mkdir(parents=True, exist_ok=True)
        (Path(a.guardar) / f"voz-{a.bloque}.pkl").write_bytes(pickle.dumps((voz, palabras, metodo)))
    dur_total = palabras[-1].fin + getattr(E, "COLA", 1.6)  # COLA: aire al final, para la pantalla final de YouTube
    lineas_ini = {n: min(p.inicio for p in palabras if p.linea == n) for n in range(1, len(lineas) + 1)}
    # Palabras que se escriben distinto de como se le dictan a la voz (p. ej. «Fucó» → «Foucault»).
    from pqo.video.subtitulos import normal as _normal
    for p in palabras:
        # primero la palabra exacta (distingue «Dólar», la cadena, de «dólar», la moneda); luego la normalizada
        escrito = mostrar.get(p.texto.rstrip(".,;:?!")) or mostrar.get(_normal(p.texto))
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

    if a.guardar:                                # lo que necesita Blender: escenas 3D, su duración y cuándo empieza cada línea
        ls = [l for l, _, _ in E.ESCENAS] + [len(lineas) + 1]
        esc = [{"ini": round(e["ini"], 4), "fin": round(e["fin"], 4), "nombre": e["nombre"], "nombre3d": getattr(e["f"], "nombre3d", None),
                "rel": {str(n): round(lineas_ini[n] - e["ini"], 4) for n in range(ls[j], ls[j + 1])}} for j, e in enumerate(escenas)]
        (Path(a.guardar) / f"tiempos-{a.bloque}.json").write_text(json.dumps({"bloque": a.bloque, "dur": dur_total, "escenas": esc}, ensure_ascii=False), encoding="utf-8")
        print(f"{a.bloque}: {dur_total:.1f} s, {sum(1 for e in esc if e['nombre3d'])} escenas 3D de {len(esc)}")
        return 0

    import tempfile
    preparar_reales(E, lineas_ini, Path(tempfile.mkdtemp(prefix="planos-")), a.idioma)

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
    (out / f"silencios{qs}-{a.bloque}.json").write_text(json.dumps(silencios), encoding="utf-8")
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
    (out / f"control-de-calidad{qs}-{a.bloque}.json").write_text(json.dumps(qc, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(qc, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

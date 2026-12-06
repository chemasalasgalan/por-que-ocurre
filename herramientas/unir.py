"""Une los bloques del vídeo 001 en un solo vídeo, con sus subtítulos y su informe.

Uso: python herramientas/unir.py <carpeta con los bloques> <carpeta de salida> [idioma]
Deja dos versiones: la maestra (calidad completa) y una de revisión por debajo
de 95 MB, que es la que cabe en la rama `entregas`.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pqo.video.audio import FS, poner_musica  # noqa: E402

ORDEN = ["apertura", "b1", "b2", "b3", "b4", "b5"]
CAPITULOS = {"apertura": "1.600 km/h y no notas nada", "b1": "El argumento de la torre y el barco de Galileo",
             "b2": "La inercia", "b3": "Lo que sí sientes: la aceleración",
             "b4": "Pesas menos en el ecuador y el péndulo de Foucault",
             "b5": "Huracanes, cohetes y a qué velocidad vamos de verdad"}
LIMITE_MB = 92


def duracion(f: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration",
                        "-of", "csv=p=0", str(f)], capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def a_seg(s: str) -> float:
    h, m, r = s.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(r)


def marca(x: float, sep=",") -> str:
    ms = round(x * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d}{sep}{ms % 1000:03d}"


def leer_srt(f: Path):
    for bloque in re.split(r"\n\s*\n", f.read_text(encoding="utf-8").strip()):
        lineas = bloque.strip().splitlines()
        if len(lineas) >= 3 and "-->" in lineas[1]:
            ini, fin = (a_seg(x.strip()) for x in lineas[1].split("-->"))
            yield ini, fin, "\n".join(lineas[2:])


def main():
    partes, out = Path(sys.argv[1]), Path(sys.argv[2])
    idioma = sys.argv[3] if len(sys.argv) > 3 else "es"
    suf = "" if idioma == "es" else f"-{idioma}"  # «video-001-en-…» para el inglés
    capitulos_de = CAPITULOS
    if idioma != "es":
        import importlib
        capitulos_de = importlib.import_module(f"pqo.video.textos_{idioma}").CAPITULOS
    out.mkdir(parents=True, exist_ok=True)
    videos = [partes / f"video-001{suf}-{b}.mp4" for b in ORDEN]
    durs = [duracion(v) for v in videos]
    total = sum(durs)

    entradas = [x for v in videos for x in ("-i", str(v))]
    filtro = "".join(f"[{i}:v][{i}:a]" for i in range(len(videos))) + f"concat=n={len(videos)}:v=1:a=1[v][a]"
    # 1) imagen unida y, aparte, la pista de voz y efectos de todo el vídeo
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *entradas, "-filter_complex", filtro,
                    "-map", "[v]", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                    str(out / "imagen.mp4"), "-map", "[a]", "-ac", "1", "-ar", str(FS), str(out / "voz.wav")], check=True)
    # 2) una sola música continua, que baja cuando hay voz y calla en los silencios marcados
    _, pista = wavfile.read(out / "voz.wav")
    silencios, t0 = [], 0.0
    for b, d in zip(ORDEN, durs):
        f = partes / f"silencios{suf}-{b}.json"
        if f.exists():
            silencios += [(a + t0, z + t0) for a, z in json.loads(f.read_text(encoding="utf-8"))]
        t0 += d
    mezcla = poner_musica(pista.astype(np.float32) / 32768.0, silencios)
    wavfile.write(out / "mezcla.wav", FS, (mezcla * 32767).astype(np.int16))
    # 3) copia maestra y copia de revisión (por debajo de 95 MB)
    sonido = ["-af", "loudnorm=I=-14:TP=-2:LRA=11", "-ar", str(FS), "-ac", "2"]
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(out / "imagen.mp4"), "-i", str(out / "mezcla.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", *sonido, "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", str(out / f"video-001{suf}-maestro.mp4")], check=True)
    audio_k = 112
    video_k = int(LIMITE_MB * 8192 / total - audio_k)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(out / "imagen.mp4"), "-i", str(out / "mezcla.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-b:v", f"{video_k}k",
                    "-maxrate", f"{int(video_k * 1.5)}k", "-bufsize", f"{video_k * 3}k", "-pix_fmt", "yuv420p",
                    *sonido, "-c:a", "aac", "-b:a", f"{audio_k}k", "-movflags", "+faststart",
                    str(out / f"video-001{suf}-completo.mp4")], check=True)
    for f in ("imagen.mp4", "voz.wav", "mezcla.wav"):
        (out / f).unlink()

    subs, t0, capitulos, escenas, alineacion, sin_traducir = [], 0.0, [], {}, {}, []
    for b, d in zip(ORDEN, durs):
        capitulos.append(f"{int(t0) // 60:02d}:{int(t0) % 60:02d} {capitulos_de[b]}")
        subs += [(i + t0, f + t0, txt) for i, f, txt in leer_srt(partes / f"video-001{suf}-{b}.srt")]
        qc = json.loads((partes / f"control-de-calidad{suf}-{b}.json").read_text(encoding="utf-8"))
        sin_traducir = sorted(set(sin_traducir) | set(qc.get("textos_sin_traducir", [])))
        alineacion[b] = qc.get("alineacion_de_palabras")
        for nombre, e in qc.get("escenas", {}).items():
            escenas[f"{b}/{nombre}"] = {"inicio": round(e["inicio"] + t0, 2), "dura": e["dura"]}
        t0 += d
    (out / f"video-001{suf}-completo.srt").write_text(
        "".join(f"{n}\n{marca(i)} --> {marca(f)}\n{txt}\n\n" for n, (i, f, txt) in enumerate(subs, 1)), encoding="utf-8")
    (out / f"video-001{suf}-completo.vtt").write_text(
        "WEBVTT\n\n" + "".join(f"{marca(i, '.')} --> {marca(f, '.')}\n{txt}\n\n" for i, f, txt in subs), encoding="utf-8")
    (out / f"capitulos{suf}.txt").write_text("\n".join(capitulos) + "\n", encoding="utf-8")
    largas = {k: v["dura"] for k, v in escenas.items() if v["dura"] > 25}  # ahora divididas en planos
    (out / f"control-de-calidad{suf}-completo.json").write_text(json.dumps({
        "idioma": idioma, "textos_sin_traducir": sin_traducir, "duracion_s": round(total, 2), "duracion_min": round(total / 60, 2), "bloques": dict(zip(ORDEN, [round(d, 2) for d in durs])),
        "subtitulos": len(subs), "alineacion_de_palabras": alineacion, "escenas": len(escenas),
        "escenas_de_mas_de_25_s": largas, "musica": "una sola pista continua para todo el vídeo", "silencios_marcados": len(silencios),
        "version_de_revision_kbps": {"video": video_k, "audio": audio_k}},
        ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{total / 60:.2f} min, {len(subs)} subtítulos, {len(escenas)} escenas")


if __name__ == "__main__":
    main()

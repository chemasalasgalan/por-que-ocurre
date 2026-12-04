"""Une los bloques del vídeo 001 en un solo vídeo, con sus subtítulos y su informe.

Uso: python herramientas/unir.py <carpeta con los bloques> <carpeta de salida>
Deja dos versiones: la maestra (calidad completa) y una de revisión por debajo
de 95 MB, que es la que cabe en la rama `entregas`.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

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
    out.mkdir(parents=True, exist_ok=True)
    videos = [partes / f"video-001-{b}.mp4" for b in ORDEN]
    durs = [duracion(v) for v in videos]
    total = sum(durs)

    entradas = [x for v in videos for x in ("-i", str(v))]
    filtro = "".join(f"[{i}:v][{i}:a]" for i in range(len(videos))) + f"concat=n={len(videos)}:v=1:a=1[v][a]"
    comun = ["ffmpeg", "-loglevel", "error", "-y", *entradas, "-filter_complex", filtro, "-map", "[v]", "-map", "[a]",
             "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
    subprocess.run([*comun, "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac", "-b:a", "192k",
                    str(out / "video-001-maestro.mp4")], check=True)
    audio_k = 112
    video_k = int(LIMITE_MB * 8192 / total - audio_k)
    subprocess.run([*comun, "-c:v", "libx264", "-preset", "slow", "-b:v", f"{video_k}k", "-maxrate", f"{int(video_k * 1.5)}k",
                    "-bufsize", f"{video_k * 3}k", "-c:a", "aac", "-b:a", f"{audio_k}k",
                    str(out / "video-001-completo.mp4")], check=True)

    subs, t0, capitulos, escenas, alineacion = [], 0.0, [], {}, {}
    for b, d in zip(ORDEN, durs):
        capitulos.append(f"{int(t0) // 60:02d}:{int(t0) % 60:02d} {CAPITULOS[b]}")
        subs += [(i + t0, f + t0, txt) for i, f, txt in leer_srt(partes / f"video-001-{b}.srt")]
        qc = json.loads((partes / f"control-de-calidad-{b}.json").read_text(encoding="utf-8"))
        alineacion[b] = qc.get("alineacion_de_palabras")
        for nombre, e in qc.get("escenas", {}).items():
            escenas[f"{b}/{nombre}"] = {"inicio": round(e["inicio"] + t0, 2), "dura": e["dura"]}
        t0 += d
    (out / "video-001-completo.srt").write_text(
        "".join(f"{n}\n{marca(i)} --> {marca(f)}\n{txt}\n\n" for n, (i, f, txt) in enumerate(subs, 1)), encoding="utf-8")
    (out / "video-001-completo.vtt").write_text(
        "WEBVTT\n\n" + "".join(f"{marca(i, '.')} --> {marca(f, '.')}\n{txt}\n\n" for i, f, txt in subs), encoding="utf-8")
    (out / "capitulos.txt").write_text("\n".join(capitulos) + "\n", encoding="utf-8")
    largas = {k: v["dura"] for k, v in escenas.items() if v["dura"] > 25}
    (out / "control-de-calidad-completo.json").write_text(json.dumps({
        "duracion_s": round(total, 2), "duracion_min": round(total / 60, 2), "bloques": dict(zip(ORDEN, [round(d, 2) for d in durs])),
        "subtitulos": len(subs), "alineacion_de_palabras": alineacion, "escenas": len(escenas),
        "escenas_de_mas_de_25_s": largas, "version_de_revision_kbps": {"video": video_k, "audio": audio_k}},
        ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{total / 60:.2f} min, {len(subs)} subtítulos, {len(escenas)} escenas")


if __name__ == "__main__":
    main()

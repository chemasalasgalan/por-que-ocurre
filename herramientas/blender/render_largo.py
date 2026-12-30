"""Renderiza las escenas 3D de un vídeo largo (1920 x 1080) a partir de los tiempos que da producir.py --guardar.

python render_largo.py --modulo orcas3d --tiempos carpeta/ --salida f --trozo 0 --trozos 20       # todo el vídeo, por trozos
python render_largo.py --modulo orcas3d --tiempos carpeta/ --salida f --prueba --trozo 0 --trozos 10  # un fotograma por plano

Los fotogramas se llaman <bloque>-<número>.jpg; producir.py los usa de fondo y pone encima rótulos y subtítulos.
"""
import argparse
import glob
import importlib
import json
import math
import os
import sys
import time
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy  # noqa: E402
import estudio  # noqa: E402
from mathutils import Vector  # noqa: E402

FPS = 30


def planos_de(G, e):
    """[(segundo de la escena, posición, hacia, lente)] de una escena, ordenados."""
    r = [(max(0.0, e["rel"][str(n)] + d), p, h, l) for n, d, p, h, l in G.PLANOS[e["nombre3d"]] if str(n) in e["rel"]]
    r.sort(key=lambda q: q[0])
    dur = e["fin"] - e["ini"]
    r = [q for i, q in enumerate(r) if i == 0 or q[0] < dur - 0.7]       # nada de planos de medio segundo al final
    r[0] = (0.0, *r[0][1:])
    return r


def camara_en(ps, t, dur):
    i = max(j for j, q in enumerate(ps) if q[0] <= t + 1e-9)
    ini, p, hacia, lente = ps[i]
    fin = ps[i + 1][0] if i + 1 < len(ps) else dur
    p, hacia = Vector(p), Vector(hacia)
    c = bpy.context.scene.camera
    c.location = p.lerp(hacia, 0.12 * min(1.0, (t - ini) / max(fin - ini, 0.01)))
    c.rotation_euler = (hacia - c.location).to_track_quat("-Z", "Y").to_euler()
    c.data.lens = lente


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modulo", required=True)
    ap.add_argument("--tiempos", required=True, help="carpeta con los tiempos-<bloque>.json")
    ap.add_argument("--salida", default="f")
    ap.add_argument("--trozo", type=int, default=0)
    ap.add_argument("--trozos", type=int, default=1)
    ap.add_argument("--muestras", type=int, default=8)
    ap.add_argument("--ancho", type=int, default=1440)
    ap.add_argument("--prueba", action="store_true", help="solo un fotograma por plano")
    ap.add_argument("--escenas", default="", help="solo estas escenas 3D, separadas por comas")
    ap.add_argument("--hechos", default="", help="lista de fotogramas ya hechos (fotogramas_hechos.py): se saltan")
    a = ap.parse_args()
    G = importlib.import_module(a.modulo)
    solo = {x for x in a.escenas.split(",") if x}
    tareas = []                                                # (bloque, escena, número de fotograma)
    for f in sorted(glob.glob(os.path.join(a.tiempos, "tiempos-*.json"))):
        B = json.load(open(f, encoding="utf-8"))
        for e in B["escenas"]:
            if not e.get("nombre3d") or (solo and e["nombre3d"] not in solo):
                continue
            i0, i1 = (math.ceil(e[q] * FPS - 1e-6) for q in ("ini", "fin"))   # los mismos que pide producir.py
            if a.prueba:
                ps = planos_de(G, e)
                dur = e["fin"] - e["ini"]
                cortes = [q[0] for q in ps] + [dur]
                cuadros = [i0 + int((x + 0.7 * (y - x)) * FPS) for x, y in zip(cortes, cortes[1:])]
            else:
                cuadros = range(i0, i1)
            tareas += [(B["bloque"], e, i) for i in cuadros]
    if a.hechos and os.path.exists(a.hechos):                  # antes de repartir, para que lo que falta toque a todas
        hechos = set(open(a.hechos, encoding="utf-8").read().split())
        tareas = [q for q in tareas if f"{q[0]}-{q[2]:05d}.jpg" not in hechos]
    if a.prueba:                                               # por escenas enteras, para no reconstruirlas en cada trozo
        nombres = list(dict.fromkeys((b, e["nombre3d"]) for b, e, _ in tareas))
        mias = set(nombres[a.trozo::a.trozos])
        tareas = [q for q in tareas if (q[0], q[1]["nombre3d"]) in mias]
    else:
        tareas = tareas[len(tareas) * a.trozo // a.trozos:len(tareas) * (a.trozo + 1) // a.trozos]
    os.makedirs(a.salida, exist_ok=True)
    print(len(tareas), "fotogramas", flush=True)
    actual, f, t0, fallos = None, None, time.time(), 0
    for n, (bloque, e, i) in enumerate(tareas):
        clave = (bloque, e["nombre3d"], e["ini"])
        dur, t = e["fin"] - e["ini"], max(0.0, i / FPS - e["ini"])
        try:
            if clave != actual:
                estudio.nuevo()
                f = getattr(G, e["nombre3d"])()
                estudio.ajustes(a.muestras)
                r = bpy.context.scene.render
                r.resolution_x, r.resolution_y = a.ancho, a.ancho * 9 // 16
                actual, ps, rel = clave, planos_de(G, e), {int(k): v for k, v in e["rel"].items()}
            f(t, dur, i / FPS, lambda q: rel.get(q, 0.0 if q < min(rel) else dur))
            camara_en(ps, t, dur)
            bpy.context.scene.render.filepath = os.path.abspath(os.path.join(a.salida, f"{bloque}-{i:05d}.jpg"))
            bpy.ops.render.render(write_still=True)
        except Exception:
            print("FALLO", clave, flush=True)
            traceback.print_exc()
            if not a.prueba:
                raise
            actual, fallos = None, fallos + 1
            continue
        if n % 20 == 0 or a.prueba:
            print(f"LISTO {n + 1}/{len(tareas)} {e['nombre3d']} {(time.time() - t0) / (n + 1):.1f} s por fotograma", flush=True)
    sys.exit(1 if fallos else 0)


if __name__ == "__main__":
    main()

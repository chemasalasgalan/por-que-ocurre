"""Renderiza los fotogramas 3D de un Short a partir de sus tiempos (los da short_bufanda.py --guardar).

python render_short.py --short onoda --tiempos t.json --salida f --trozo 0 --trozos 20     # vídeo por trozos
python render_short.py --short onoda --tiempos t.json --salida f --segundos 0.5,3,7         # fotogramas sueltos
"""
import argparse
import importlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy  # noqa: E402
import estudio  # noqa: E402
from mathutils import Vector  # noqa: E402

FPS = 30


def plano(G, nombre, t, dur):
    """Cambios de plano dentro de una escena: PLANOS = {escena: [(desde, posición, hacia, lente)]}, con `desde` de 0 a 1.
    Antes del primero manda la cámara de la escena; cada plano nuevo avanza un poco para que nada quede quieto."""
    cam = bpy.context.scene.camera
    if "lente" not in cam:
        cam["lente"] = cam.data.lens
    cam.data.lens = cam["lente"]
    ps = getattr(G, "PLANOS", {}).get(nombre, [])
    for i in range(len(ps) - 1, -1, -1):
        desde, p, hacia, lente = ps[i]
        if t >= desde * dur:
            fin = ps[i + 1][0] if i + 1 < len(ps) else 1.0
            k = 0.10 * min(1.0, (t / dur - desde) / max(fin - desde, 0.01))
            p, hacia = Vector(p), Vector(hacia)
            cam.location = p.lerp(hacia, k)
            cam.rotation_euler = (hacia - cam.location).to_track_quat("-Z", "Y").to_euler()
            cam.data.lens = lente
            return


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--short", required=True)
    ap.add_argument("--tiempos")
    ap.add_argument("--salida", default="f")
    ap.add_argument("--segundos")
    ap.add_argument("--escena", help="renderiza un solo fotograma de esa escena (miniatura)")
    ap.add_argument("--trozo", type=int, default=0)
    ap.add_argument("--trozos", type=int, default=1)
    ap.add_argument("--muestras", type=int, default=16)
    ap.add_argument("--escala", type=int, default=100)
    a = ap.parse_args()
    G = importlib.import_module(a.short)
    if a.escena:
        estudio.nuevo()
        f = getattr(G, a.escena)()
        estudio.ajustes(a.muestras, a.escala)
        f(0.0, 1.0, 0.0)
        os.makedirs(a.salida, exist_ok=True)
        bpy.context.scene.render.filepath = os.path.abspath(os.path.join(a.salida, f"{a.short}-{a.escena}.jpg"))
        bpy.ops.render.render(write_still=True)
        return
    P = json.load(open(a.tiempos, encoding="utf-8"))
    # con la tarjeta final encima no hace falta seguir animando: se congela el último fotograma
    hasta = min(P["dur"], P["inicio_cierre"] + 0.5) if P.get("inicio_cierre") else P["dur"]
    total = int(hasta * FPS)
    if a.segundos:
        cuadros = sorted({min(total - 1, int(float(s) * FPS)) for s in a.segundos.split(",")})
    else:                              # reparto intercalado por bloques: los trozos tardan parecido
        cuadros = list(range(total * a.trozo // a.trozos, total * (a.trozo + 1) // a.trozos))
    os.makedirs(a.salida, exist_ok=True)
    actual, f = None, None
    for i in cuadros:
        T = i / FPS
        k = max(j for j, e in enumerate(P["escenas"]) if e[0] <= T + 1e-9)
        ini, nombre = P["escenas"][k]
        fin = P["escenas"][k + 1][0] if k + 1 < len(P["escenas"]) else P["dur"]
        if nombre != actual:
            estudio.nuevo()
            f = getattr(G, nombre)()
            estudio.ajustes(a.muestras, a.escala)
            actual = nombre
        f(T - ini, fin - ini, T)
        # la última escena sigue debajo de la tarjeta final: sus cambios de plano se reparten solo por lo que se ve
        visto = (P["inicio_cierre"] - ini) if k + 1 == len(P["escenas"]) and P.get("inicio_cierre") else fin - ini
        plano(G, nombre, T - ini, visto)
        bpy.context.scene.render.filepath = os.path.abspath(os.path.join(a.salida, f"{i:05d}.jpg"))
        bpy.ops.render.render(write_still=True)
        print("LISTO", i, nombre, flush=True)


if __name__ == "__main__":
    main()

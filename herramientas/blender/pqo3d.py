"""Escenas 3D en horizontal (1920x1080) para los vídeos largos de Por Qué Ocurre."""
import math
import random

import bpy
from estudio import Muneco, Tubo, caja, camara, cielo, cono, esfera, luz, mat, pose, toro, vacio


def horizontal(foco=None, abertura=2.8):
    e = bpy.context.scene
    e.render.resolution_x, e.render.resolution_y = 1920, 1080
    if foco:
        d = e.camera.data
        d.dof.use_dof, d.dof.focus_distance, d.dof.aperture_fstop = True, foco, abertura


def casa(x, y, color, alto, lado, ancho=3.6):
    """Edificio con ventanas, balcones y cornisa en la cara que da a la calle (lado = hacia dónde mira en x)."""
    v = vacio(None, (x, y, 0))
    W, V, M = mat((250, 244, 232), 0.8), mat((96, 160, 206), 0.12, 0.8), mat((60, 62, 74), 0.5, 0.3)
    caja((0, 0, alto / 2), (3.4, ancho, alto), mat(color, 0.9, ruido=0.07), v, bisel=0.05)
    caja((0, 0, alto + 0.08), (3.75, ancho + 0.12, 0.22), W, v, bisel=0.04)
    caja((0, 0, 0.95), (3.5, ancho + 0.03, 0.12), W, v, bisel=0.02)
    c = 1.72 * lado
    for piso in range(int((alto - 1.2) // 1.45)):
        z = 2.0 + 1.45 * piso
        for w in (-ancho * 0.27, ancho * 0.27):
            caja((c, w, z), (0.10, 0.86, 1.08), W, v, bisel=0.02)
            caja((c + 0.03 * lado, w, z), (0.10, 0.66, 0.88), V, v, bisel=0.01)
            caja((c + 0.06 * lado, w, z), (0.09, 0.05, 0.88), W, v, bisel=0.005)
            caja((c + 0.22 * lado, w, z - 0.56), (0.46, 1.04, 0.07), W, v, bisel=0.02)
            caja((c + 0.43 * lado, w, z - 0.22), (0.03, 1.04, 0.04), M, v, bisel=0.01)
            for k in range(7):
                caja((c + 0.43 * lado, w - 0.48 + 0.16 * k, z - 0.38), (0.025, 0.025, 0.32), M, v, bisel=0.003)
        for w in (-ancho * 0.25, ancho * 0.25):              # la cara que se ve de frente
            caja((w * 0.9, -ancho / 2 - 0.02, z), (0.80, 0.10, 1.08), W, v, bisel=0.02)
            caja((w * 0.9, -ancho / 2 - 0.05, z), (0.62, 0.10, 0.90), V, v, bisel=0.01)
    caja((c, 0, 0.62), (0.10, 0.80, 1.24), mat((120, 72, 44), 0.7, 0.2), v, bisel=0.03)
    return v


def coche(color, p, rot, e=1.0):
    v = vacio(None, p, rot)
    v.scale = (e,) * 3
    C, V, N, G = mat(color, 0.25, 0.9), mat((70, 120, 160), 0.08, 0.9), mat((28, 28, 32), 0.7), mat((206, 210, 216), 0.25, 0.6)
    caja((0, 0, 0.55), (3.3, 1.50, 0.62), C, v, bisel=0.22)
    caja((-0.15, 0, 1.02), (1.85, 1.30, 0.62), C, v, bisel=0.24)
    for s in (-1, 1):
        for x in (-0.55, 0.27):
            caja((x, 0.625 * s, 1.03), (0.68, 0.10, 0.36), V, v, bisel=0.05)
        for x in (-1.02, 1.02):
            cono((x, 0.70 * s, 0.32), 0.34, 0.34, 0.26, N, v, (math.pi / 2, 0, 0), 40)
            cono((x, 0.80 * s, 0.32), 0.19, 0.19, 0.12, G, v, (math.pi / 2, 0, 0), 32)
        esfera((1.62, 0.50 * s, 0.62), 0.15, mat((255, 246, 206), 0.2, 0.8, 0.6), v, (0.5, 1.15, 0.85))
        esfera((-1.62, 0.52 * s, 0.66), 0.12, mat((226, 40, 36), 0.3, 0.6, 0.3), v, (0.5, 1.2, 0.8))
    caja((0.72, 0, 1.03), (0.10, 1.08, 0.38), V, v, (0, -0.35, 0), 0.04)
    caja((1.64, 0, 0.36), (0.14, 1.42, 0.16), G, v, bisel=0.06)
    caja((0, 0, 0.27), (2.9, 1.2, 0.14), N, v, bisel=0.04)
    return v


def arbol(p, rot, e=1.0, raices=True, semilla=2):
    v = vacio(None, p, rot)
    v.scale = (e,) * 3
    rng = random.Random(semilla)
    T = mat((126, 84, 50), 0.9, ruido=0.2)
    Tubo([(0, 0, -0.1), (0.05, 0, 0.7), (-0.03, 0, 1.5)], 0.15, T, v)
    for k in range(17):
        a, z = rng.uniform(0, 6.28), rng.uniform(1.45, 2.75)
        r = 0.78 * math.sin(math.pi * min(1, (z - 1.1) / 1.9)) ** 0.7
        esfera((r * math.cos(a), r * math.sin(a), z), rng.uniform(0.36, 0.56),
               mat(rng.choice(((74, 160, 70), (96, 184, 76), (58, 140, 66))), 0.8, 0.1, ruido=0.18), v)
    if raices:
        esfera((0, 0, -0.18), 0.34, mat((110, 74, 48), 0.95, ruido=0.25), v, (1.15, 1.15, 0.75))
        for k in range(11):
            a = k * 0.571 + rng.uniform(-0.2, 0.2)
            q = rng.uniform(0.55, 0.85)
            Tubo([(0, 0, -0.1), (q * 0.6 * math.cos(a), q * 0.6 * math.sin(a), -0.32),
                  (q * math.cos(a + 0.3), q * math.sin(a + 0.3), -0.45 - 0.35 * rng.random())], 0.035, T, v)
    return v


def calle():
    cielo((52, 138, 226), (206, 234, 250), 0.85)
    luz("SUN", (-5, -7, 8), 4.6, 0.04, (255, 240, 212))
    luz("AREA", (4.5, -5, 4), 260, 3, (255, 236, 210), (0, 0, 2.4))
    caja((0, 14, -0.15), (6.4, 52, 0.3), mat((92, 96, 108), 0.95, ruido=0.08), bisel=0.02)
    for s in (-1, 1):
        caja((4.4 * s, 14, -0.06), (2.6, 52, 0.34), mat((206, 198, 186), 0.95, ruido=0.06), bisel=0.05)
    for k in range(12):
        caja((0, -5 + 3 * k, 0.005), (0.16, 1.5, 0.012), mat((250, 248, 240), 0.9), bisel=0.002)
    colores = ((240, 178, 92), (226, 116, 92), (250, 214, 132), (120, 176, 190), (236, 150, 120), (214, 196, 160))
    rng = random.Random(5)
    for k in range(7):
        for s in (-1, 1):
            casa(7.1 * s, 1.0 + 3.75 * k, colores[(k * 2 + (s > 0)) % 6], rng.choice((5.2, 6.6, 8.0)), -s)
    for x, y, z, r in ((-6, 38, 13, 2.4), (-3.6, 39, 12.6, 1.8), (-8, 39, 12.4, 1.7), (5, 40, 15.5, 2.1), (7.4, 40, 15, 1.6),
                       (2.9, 41, 15, 1.5)):
        esfera((x, y, z), r, mat((255, 255, 255), 0.95, emision=0.25), None, (1.3, 0.6, 0.62), seg=48)


def vecino():
    """Protagonista de Por Qué Ocurre: con piel, pantalón y zapatillas, para no confundirlo con el de Scarf Tales."""
    A = (46, 98, 196)
    m = Muneco(bufanda=False, gafas=False, ropa=A, pelo=(98, 62, 38), cartera=False)
    P, K, Z = mat((250, 200, 160), 0.45, 0.25), mat((206, 172, 122), 0.85, ruido=0.06), mat((248, 248, 250), 0.4, 0.4)
    for o in (m.cab.children[0], *m.man.values()):
        o.data = o.data.copy()
        o.data.materials.clear()
        o.data.materials.append(P)
        for h in o.material_slots:
            h.link, h.material = "OBJECT", P
    for l in "id":
        m.pr[l].o.hide_render = True
        m.pr[l] = Tubo([(0, 0, 0)] * 3, 0.105, K, m.raiz)
        for h in m.pie[l].material_slots:
            h.link, h.material = "OBJECT", Z
        m.pie[l].scale = [1.35 * v for v in m.pie[l].scale]
    esfera((0, 0, 1.55), 0.165, mat(A, 0.8), m.raiz)
    esfera((0, 0, 0.92), 0.165, K, m.raiz)
    return m


def muestra():
    """006, apertura: la Tierra se para y todo lo que hay en la calle sigue hacia el este (derecha)."""
    calle()
    coche((222, 44, 40), (-2.55, 1.6, 3.25), (0.35, 0.42, 0.35))
    coche((250, 196, 40), (2.7, 9.0, 3.3), (-0.3, -0.25, 0.5))
    coche((60, 130, 214), (-1.5, 15, 1.7), (0.2, 0.3, 0.2))
    arbol((2.55, 2.2, 3.55), (0.35, 0.95, 0.2), 0.86)
    arbol((-2.0, 9.5, 4.6), (0.2, 0.8, 0), 0.9, semilla=6)
    for y in (6, 12, 18):
        arbol((4.0, y, 0.15), (0, 0.32, 0), 0.95, False, 3 + y)
        arbol((-4.0, y + 1, 0.15), (0, 0.32, 0), 0.95, False, 9 + y)
    # la taza y las gafas de sol, también en marcha
    t = vacio(None, (2.05, -2.0, 1.30), (0.35, 0.75, 0.2))
    B = mat((250, 250, 250), 0.25, 0.7)
    cono((0, 0, 0), 0.13, 0.17, 0.30, B, t)
    cono((0, 0, 0.145), 0.15, 0.15, 0.02, mat((92, 54, 32), 0.2, 0.6), t)
    toro((-0.19, 0, 0), 0.085, 0.022, B, t, (math.pi / 2, 0, 0))
    rng = random.Random(4)
    for k in range(9):
        esfera((2.25 + 0.11 * k, -2.0 + rng.uniform(-0.08, 0.08), 1.42 + 0.05 * k + rng.uniform(-0.08, 0.08)),
               rng.uniform(0.022, 0.06), mat((104, 62, 36), 0.15, 0.8), None, (1.5, 1, 1))
    for k in range(26):
        esfera((rng.uniform(-4, 4), rng.uniform(-1, 8), rng.uniform(0.3, 4.5)), rng.uniform(0.025, 0.09),
               mat((130, 104, 80), 0.95), None, (1.4, 1, 0.8), (rng.random(), 0, rng.random()), 12)
    m, cam = vecino(), camara(33)

    def f(t, dur, T):
        p = {**pose("arriba"), "ci": (-0.46, -0.28, 1.72), "mi": (-0.52, -0.52, 2.30), "cd": (0.46, -0.12, 1.78),
             "md": (0.80, -0.30, 2.20), "ri": (-0.26, 0.10, 0.52), "pi": (-0.44, 0.22, 0.12), "rd": (0.20, -0.16, 0.46),
             "pd": (0.36, 0.20, 0.10)}
        m.poner(0.6, p, (-1.75, -1.6, 1.35), 0.0, (-0.05, -1.05, 0.10), "o", 0.20, 0.0, abre=1.45, esc=1.15)
        m.raiz.rotation_euler = (0.10, 1.25, 0.0)
        cam((0.2, -8.2, 1.15), (0.0, 0, 2.35))
        horizontal(6.7)
    return f

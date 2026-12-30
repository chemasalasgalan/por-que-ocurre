"""Escenas 3D del vídeo 009: por qué las orcas abren tiburones blancos para comerse el hígado.

Cada escena devuelve f(t, dur, T, R): t es el tiempo dentro de la escena y R(n), el segundo de la escena en que empieza la línea n.
PLANOS = {escena: [(línea, retraso, posición, hacia, lente)]}: un cambio de plano por frase, para que nada se quede quieto.
"""
import math
import random

from estudio import Tubo, caja, camara, cono, esfera, luz, mat, mezcla, pose, suave, toro, vacio
from mar3d import (Burbujas, Foca, Mar, Orca, Tiburon, agua, barco, exterior, higado, lecho, malla, nubes, pez, playa, roca)
from pqo3d import coche, vecino

PI = math.pi
PLANOS = {}
MADERA, METAL, HUECO = (150, 100, 62), (190, 196, 206), (64, 58, 84)


def _k(t, a, d):
    return suave((t - a) / d) if d else float(t >= a)


def _varado(p, rumbo=0.35, largo=4.6, hueco=True, **k):
    """Tiburón en la arena, de costado y enseñando la panza. El hueco es una ranura limpia, sin sangre."""
    s = Tiburon(largo, **k)
    if hueco:
        q = s.en(.33)
        esfera((0, 0, -.124), .060, mat(HUECO, 0.7), q, (1.15, 0.42, 0.16), seg=32)
        toro((0, 0, -.127), .060, .007, mat((226, 214, 214), 0.6), q, (0, 0, 0), (1.15, 0.42, 1))
    s.nada(0, 0.0, 0, 0.10)
    s.pon((p[0], p[1], p[2] + 0.125 * largo), rumbo, 0.02, -0.95)
    s.animo(0.25)
    s.boca.scale = (0.8, 0.9, 0.6)
    return s


def _panel(p, w, h, color, rot=(0, 0, 0), marco=MADERA):
    v = vacio(None, p, rot)
    caja((0, 0.04, 0), (w + 0.18, 0.08, h + 0.18), mat(marco, 0.7, ruido=0.1), v, bisel=0.02)
    caja((0, 0, 0), (w, 0.06, h), mat(color, 0.9), v, bisel=0.01)
    return v


def _cuarto(pared=(120, 156, 176), piso=(190, 150, 108)):
    from estudio import cielo
    cielo((120, 130, 150), (160, 160, 170), 0.55)
    luz("AREA", (-3.5, -5, 5.5), 520, 2.5, (255, 236, 208), (0, 0, 1))
    luz("AREA", (4.5, -4, 3.5), 200, 3, (190, 216, 255), (0, 0, 1))
    caja((0, 0, -0.1), (16, 14, 0.2), mat(piso, 0.7, 0.2, ruido=0.08))
    caja((0, 3.6, 3), (16, 0.2, 6.4), mat(pared, 0.95, ruido=0.03))
    caja((0, 3.45, 0.14), (16, 0.12, 0.28), mat((240, 236, 228), 0.7))


def _boya(p):
    v = vacio(None, p)
    esfera((0, 0, 0), 0.34, mat((255, 180, 30), 0.35, 0.6), v, (1, 1, 0.8))
    cono((0, 0, 0.45), 0.10, 0.06, 0.6, mat((90, 94, 104), 0.4), v)
    esfera((0, 0, 0.82), 0.08, mat((255, 70, 50), 0.3, 0.5, 2.0), v)
    return v


def _isla(p=(0, 16, 0), e=1.0):
    for k, (x, y, r, z) in enumerate(((-3.6, 0, 2.6, 0.2), (0.4, 1.5, 3.8, 0.4), (4.2, 0.4, 2.4, 0.1), (-1.6, -1.8, 1.7, -0.1), (2.2, -1.9, 1.5, -0.1), (6.4, 1, 1.4, 0))):
        roca((p[0] + x * e, p[1] + y * e, p[2] + z * e), r * e, (136, 126, 112), k + 2, (1.1, 0.9, 1.05))


# --- apertura ------------------------------------------------------------------------------------------

def ap_playa():
    ola = playa()
    _varado((0, 1.2, 0))
    m, cam = vecino(), camara(35)

    def f(t, dur, T, R):
        ola(T)
        m.poner(T, pose("pie", "aparta", _k(t, 0.4, 0.5)), (2.9, 2.6, 0), 0.75, (0.18, 0, 0.1 * math.sin(T)), "o", 0.18, 0.05, abre=1.35, esc=0.80)
    return f


PLANOS["ap_playa"] = [(1, 0, (3.4, -5.6, 1.9), (0.7, 1.5, 0.9), 32), (1, 2.3, (4.3, -1.5, 0.75), (2.0, 1.2, 0.62), 50), (2, 0, (2.9, -2.2, 0.9), (1.2, 1.3, 0.6), 34), (2, 1.6, (-3.6, -1.4, 1.1), (-1.2, 1.2, 0.6), 34),
                      (3, 0, (0.9, -2.6, 0.75), (0.55, 1.1, 0.42), 42)]


def ap_sombra():
    """Un tiburón nada tranquilo; detrás pasa una silueta enorme."""
    agua(lejos=17)
    s, o, b, cam = Tiburon(3.4), Orca(7.6, True), Burbujas(20), camara(35)

    def f(t, dur, T, R):
        b.mover(T)
        s.nada(T, 0.05, 5)
        s.pon((-0.6 + 0.35 * t, 0, -0.5 + 0.05 * math.sin(T)), 0.12)
        s.animo(_k(t, dur * 0.62, 0.5))
        o.nada(T, 0.05, 2.6)
        o.pon((-9.5 + 14.5 * suave(t / dur), 4.6, 1.1), 0.0)
    return f


PLANOS["ap_sombra"] = [(4, 0, (0.2, -6.8, -0.2), (0.2, 0, 0.35), 32), (4, 3.4, (4.4, -4.0, -0.3), (0.9, 0.4, -0.05), 34)]


def ap_ocho():
    ola = playa()
    xs = [(-3.0, 4.4), (0.6, 4.8), (4.0, 4.3), (-4.4, 2.0), (-1.0, 2.3), (2.5, 1.9), (-2.4, -0.3), (1.2, -0.4)]
    ss = [_varado((x, y, 0), 0.25 + 0.2 * math.sin(3 * i), 2.7) for i, (x, y) in enumerate(xs)]
    camara(35)

    def f(t, dur, T, R):
        ola(T)
        for i, s in enumerate(ss):
            k = min(1, max(0, (t - 0.25 - 0.22 * i) / 0.22))
            s.v.location.z = 0.34 + 3 * (1 - k) ** 2
            s.v.scale = (2.7 if k > 0 else 0.001,) * 3
    return f


PLANOS["ap_ocho"] = [(5, 0, (0.0, -8.4, 7.2), (0, 2.0, 0), 35)]


def ap_rueda():
    """Rueda de reconocimiento: dos orcas ante la pared de las medidas."""
    agua(lejos=40, rayos=False, particulas=30)
    caja((0, 3.2, 0), (16, 0.3, 9), mat((222, 214, 190), 0.9))
    for k in range(8):
        caja((0, 3.03, -3.2 + 0.9 * k), (16, 0.04, 0.05), mat((90, 90, 100), 0.8), bisel=0.004)
    luz("AREA", (0, -5, 4), 500, 1.5, (255, 244, 214), (0, 2, 0))
    a, b, B, cam = Orca(3.9, True, 2.1), Orca(3.9, True, -2.1), Burbujas(16), camara(35)

    def f(t, dur, T, R):
        B.mover(T)
        for o, x, r in ((a, -1.75, -PI / 2 + 0.35), (b, 1.75, -PI / 2 - 0.35)):
            o.nada(T + x, 0.02, 2.4)
            o.pon((x, 0.6, 0.1 + 0.08 * math.sin(1.6 * T + x)), r + 0.12 * math.sin(0.9 * T + x), 0.05)
    return f


PLANOS["ap_rueda"] = [(6, 0, (0, -6.6, 0.5), (0, 0, 0.15), 35), (6, 2.0, (-0.4, -5.4, 0.7), (-1.3, 0, 0.2), 35)]


def vuelta():
    """Dos orcas ponen al tiburón panza arriba."""
    agua(lejos=20)
    s, a, b, B, cam = Tiburon(2.6), Orca(4.6), Orca(4.4), Burbujas(34), camara(35)

    def f(t, dur, T, R):
        B.mover(T)
        g = _k(t, 0.8, 1.9)
        s.nada(T, 0.05 * (1 - 0.92 * _k(t, 2.4, 1.0)), 6)
        s.pon((0.3, 0, 0.1 + 0.05 * math.sin(T)), 0.10, 0.0, PI * g)
        s.animo(1 - 0.75 * _k(t, 3.0, 1.0))
        a.nada(T, 0.03, 3)
        a.pon((-2.8 + 0.35 * g, 0.75, -0.75 + 0.35 * g), 0.0, 0.16)
        b.nada(T + 1, 0.03, 3)
        b.pon((4.0, 1.9, 0.9 - 0.4 * g), PI - 0.20, -0.12)
    return f


PLANOS["vuelta"] = [(8, 0, (-0.6, -6.2, 0.3), (0, 0, 0), 32), (9, 0, (2.6, -3.0, 0.9), (0.7, 0, 0.1), 34), (10, 0, (0.4, -3.4, 0.5), (0.3, 0, 0.1), 35),
                    (11, 0, (2.9, -1.3, 0.1), (1.2, 0, 0.1), 38), (11, 2.6, (-1.0, -5.8, 2.0), (0, 0, 0), 32)]


def ap_giro():
    f = vuelta()
    return lambda t, dur, T, R: f(t + 0.7, dur, T, R)


PLANOS["ap_giro"] = [(7, 0, (0.8, -4.8, 0.4), (0.2, 0, 0), 34)]


def estampida(n=17):
    """Los tiburones huyen a la vez, hacia la cámara y hacia los lados."""
    agua(lejos=24, fondo=True)
    rng = random.Random(6)
    ss = []
    for k in range(n):
        s = Tiburon(rng.uniform(2.0, 3.0), tag=True)
        s.animo(1)
        ss.append((s, rng.uniform(-6.5, 6.5), rng.uniform(3, 13), rng.uniform(-1.7, 2.6), rng.uniform(0, 6)))
    B, cam = Burbujas(40, r=(0.03, 0.09)), camara(30)

    def f(t, dur, T, R):
        B.mover(T)
        for s, x, y, z, q in ss:
            s.nada(T + q, 0.075, 12)
            s.pon((x * (1 + 0.10 * t), y - 1.55 * t, z), -PI / 2 + 0.05 * x + 0.06 * math.sin(3 * T + q), 0.02 * z)
    return f


PLANOS["estampida"] = [(23, 0, (0, -6.0, 0.3), (0, 4, 0.4), 28), (23, 2.2, (4.5, -5.5, 2.0), (0, 2, 0.2), 32)]
ap_huida = estampida
PLANOS["ap_huida"] = [(8, 0, (0, -6.0, 0.2), (0, 4, 0.4), 28), (8, 2.4, (-3.4, -5.5, 1.6), (0, 2, 0.2), 32)]


# --- 1. el crimen ---------------------------------------------------------------------------------------

def jaula():
    agua(lejos=20)
    M = mat((150, 158, 170), 0.35, 0.5)
    v = vacio(None, (-1.6, 0, -0.2))
    for x in (-0.9, 0.9):
        for y in (-0.7, 0.7):
            Tubo([(x, y, -1.3), (x, y, 0), (x, y, 1.6)], 0.05, M, v)
    for z in (-1.3, -0.6, 0.9, 1.6):
        for y in (-0.7, 0.7):
            Tubo([(-0.9, y, z), (0.9, y, z)], 0.035, M, v)
        for x in (-0.9, 0.9):
            Tubo([(x, -0.7, z), (x, 0.7, z)], 0.035, M, v)
    for k in range(5):
        Tubo([(0.9, -0.5 + 0.25 * k, -1.3), (0.9, -0.5 + 0.25 * k, 0), (0.9, -0.5 + 0.25 * k, 1.6)], 0.02, M, v)
    m, s, B, cam = vecino(), Tiburon(4.4), Burbujas(26), camara(32)
    G = mat((255, 200, 40), 0.3, 0.6)                          # gafas de bucear
    g = vacio(m.cab, (0, -0.385, 0.06))
    caja((0, 0, 0), (0.60, 0.09, 0.27), mat((150, 214, 240), 0.05, 1.0), g, bisel=0.05)
    toro((0, -0.01, 0), 0.21, 0.035, G, g, (PI / 2, 0, 0), (1.45, 0.72, 1))
    Tubo([(0.34, 0, -0.10), (0.46, 0, 0.2), (0.44, 0.02, 0.62)], 0.035, G, g)

    def f(t, dur, T, R):
        B.mover(T)
        c = _k(t, dur * 0.45, 0.4)
        m.poner(T, pose("saluda", "arriba", c), (-1.65, 0, -1.35 + 0.05 * math.sin(2 * T)), 0.5, (0, 0, 0.2), "o" if c > .5 else "sonrie", 0.2 * c, 0.06 * c,
                abre=1 + 0.4 * c, esc=0.82)
        v.rotation_euler = (0.04 * math.sin(1.3 * T), 0.05 * math.sin(T), 0)
        s.nada(T, 0.05, 4.5)
        s.pon((6.0 - 3.6 * suave(t / dur), 0.5, 0.1), PI + 0.10)
    return f


PLANOS["jaula"] = [(3, 0, (0.6, -6.4, 0.5), (0.4, 0, 0.1), 30), (3, 2.0, (2.0, -3.4, 0.4), (-1.0, 0, 0.35), 34)]


def orilla():
    """Llegan a la orilla uno, otro y otro más."""
    ola = playa()
    ss = [_varado((x, y, 0), r, 4.0) for x, y, r in ((-3.4, 3.4, 0.3), (0.4, 2.2, 0.15), (3.9, 3.6, -0.25))]
    m, cam = vecino(), camara(33)

    def f(t, dur, T, R):
        ola(T)
        for i, s in enumerate(ss):
            k = _k(t, (0.3, R(5) + 0.55, R(5) + 1.25)[i], 0.7)
            s.v.location.y = (3.4, 2.2, 3.6)[i] + 5.5 * (1 - k)
        n = _k(t, R(5), 0.4)
        m.poner(T, pose("pie", "arriba", n), (-0.6, -1.2, 0), PI - 0.15, (0.05, 0, 0.2 * math.sin(2 * T)), "o", 0, 0, esc=0.78)
    return f


PLANOS["orilla"] = [(4, 0, (-1.8, -6.6, 2.6), (-0.6, 3, 0.5), 30), (5, 0, (0.6, -7.4, 4.4), (0.2, 3, 0.2), 32)]


def pistas():
    """Descartes: la hélice, el pescador y la enfermedad."""
    ola = playa()
    _varado((0.4, 1.8, 0))
    H, m, cam = vacio(None, (-2.6, -0.6, 1.5)), vecino(), camara(34)
    B = mat((222, 170, 70), 0.25, 0.7, ruido=0.05)
    esfera((0, 0, 0), 0.17, B, H, (1, 1.5, 1))
    for k in range(3):
        a = 2 * PI * k / 3
        esfera((0.52 * math.cos(a), 0, 0.52 * math.sin(a)), 0.42, B, H, (1.0, 0.13, 0.55), (0.5, -a, 0))
    N = vacio(None, (-2.5, -0.6, 0))                           # red y caja del pescador
    caja((0, 0, 0.35), (1.3, 0.9, 0.7), mat((60, 130, 200), 0.6), N, bisel=0.04)
    from mar3d import aleta
    for k in range(3):
        aleta(0.75, 0.55, 0.35, mat((110, 128, 146), 0.5), vacio(N, (-0.15 + 0.34 * k, -0.1 + 0.1 * k, 0.55), (0, 0, 0.3 * k)))
    E = vacio(None, (-2.4, -0.7, 1.15), (0, 0.45, 0))         # termómetro gigante
    cono((0, 0, 0.2), 0.11, 0.11, 1.5, mat((236, 246, 250), 0.1, 0.8), E)
    esfera((0, 0, -0.62), 0.22, mat((230, 50, 50), 0.2, 0.7, 0.2), E)
    cono((0, -0.02, 0.0), 0.125, 0.125, 0.9, mat((230, 50, 50), 0.2, 0.7, 0.2), E)

    def f(t, dur, T, R):
        ola(T)
        n = 6 + (t >= R(7)) + (t >= R(8))
        for o, q in ((H, 6), (N, 7), (E, 8)):
            k = _k(t, R(q), 0.35) if q == n else 0
            o.scale = (max(k, 0.001),) * 3
        H.rotation_euler = (0, 5 * T, 0.35)
        m.poner(T, {**pose("pie"), "cd": (0.40, -0.25, 1.35), "md": (0.16, -0.42, 1.52)}, (-4.1, 0.2, 0), 0.5, (0, 0.10, 0.25 * math.sin(1.3 * T)), "recta", 0.1, 0.03, esc=0.80)
    return f


PLANOS["pistas"] = [(6, 0, (-1.7, -5.4, 1.7), (-1.6, 1, 0.9), 33), (7, 0, (-3.6, -4.8, 1.8), (-1.8, 1, 0.8), 33), (7, 2.4, (0.9, -3.0, 1.3), (-0.9, 1.4, 0.8), 34),
                    (8, 0, (-1.2, -5.0, 1.4), (-1.7, 1, 0.9), 34), (8, 1.8, (1.0, -2.1, 0.9), (0.8, 1.5, 0.45), 40)]


def _lupa(padre=None):
    v = vacio(padre)
    toro((0, 0, 0), 0.24, 0.030, mat((40, 42, 52), 0.3, 0.6), v, (PI / 2, 0, 0))
    V = mat((190, 230, 250), 0.02, 1.0).copy()
    V.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.16
    esfera((0, 0, 0), 0.225, V, v, (1, 0.05, 1))
    Tubo([(0, 0, -0.26), (0, 0, -0.5), (0, 0, -0.74)], 0.045, mat(MADERA, 0.5, 0.4), v)
    return v


def autopsia():
    ola = playa()
    _varado((0, 1.5, 0))
    m, l, cam = vecino(), _lupa(), camara(34)
    p = {**pose("pie"), "cd": (0.50, -0.30, 1.05), "md": (0.62, -0.62, 1.10), "ci": (-0.34, -0.1, 1.15), "mi": (-0.2, -0.34, 1.0)}

    def f(t, dur, T, R):
        ola(T)
        s = 0.10 * math.sin(1.5 * T)
        m.poner(T, p, (-1.7, -0.3, 0), 1.9, (0.35, 0, 0.15 * math.sin(T)), "o" if t > R(10) else "recta", 0.1, 0.04, abre=1.3 if t > R(10) else 1, esc=0.78)
        l.location, l.rotation_euler = (0.05 + s, -0.1, 0.95), (0.35, 0, 0.35)
    return f


PLANOS["autopsia"] = [(9, 0, (3.6, -4.6, 2.0), (0, 1, 0.6), 33), (9, 2.4, (1.6, -2.0, 0.9), (0.7, 1.2, 0.42), 42), (10, 0, (1.9, -3.2, 1.5), (-0.8, 0.4, 0.9), 34),
                      (11, 0, (-0.4, -4.8, 3.6), (0.1, 1.4, 0.2), 34)]


def nevera():
    _cuarto((236, 206, 150))
    W, I = mat((236, 240, 246), 0.25, 0.7), mat((214, 232, 244), 0.5, 0.2, 0.15)
    caja((0.9, 2.5, 1.75), (2.3, 1.2, 3.5), W, bisel=0.10)
    caja((0.9, 1.90, 1.78), (1.95, 0.25, 3.1), I, bisel=0.04)
    caja((2.55, 1.2, 1.75), (0.22, 1.5, 3.4), W, None, (0, 0, 0.25), 0.08)
    luz("AREA", (0.9, 1.2, 3.0), 60, 0.8, (226, 244, 255), (0.9, 2, 1.4))
    V = mat((170, 200, 216), 0.1, 0.8)
    for z in (0.85, 1.65, 2.45):
        caja((0.9, 1.66, z), (1.9, 0.55, 0.05), V, bisel=0.01)
    cs = ((226, 70, 60), (90, 176, 84), (250, 190, 60), (240, 236, 220), (120, 90, 170))
    rng = random.Random(4)
    for z in (0.88, 2.48):
        for k in range(5):
            x = 0.12 + 0.39 * k
            c = mat(cs[(k + int(z)) % 5], 0.4, 0.5)
            if (k + int(z)) % 2:
                cono((x, 1.6, z + 0.24), 0.13, 0.10, 0.46, c)
            else:
                esfera((x, 1.6, z + 0.15), 0.16, c)
    for k in (0, 1, 3, 4):
        esfera((0.12 + 0.39 * k, 1.6, 1.83), 0.15, mat(cs[k], 0.4, 0.5))
    plato = vacio(None, (0.90, 1.42, 1.70))                    # el plato del postre, vacío
    cono((0, 0, 0.02), 0.16, 0.25, 0.05, mat((250, 250, 252), 0.2, 0.7), plato, seg=40)
    flan = vacio(plato)
    cono((0, 0, 0.17), 0.19, 0.13, 0.24, mat((246, 190, 84), 0.25, 0.7), flan, seg=40)
    cono((0, 0, 0.30), 0.135, 0.12, 0.03, mat((150, 74, 26), 0.15, 0.8), flan, seg=40)
    m, cam = vecino(), camara(35)

    def f(t, dur, T, R):
        q = _k(t, dur * 0.60, 0.3)
        flan.location = (0, -0.8 * q, 1.6 * q)
        flan.scale = (max(1 - q, 0.001),) * 3
        m.poner(T, pose("pie", "aparta", _k(t, dur * 0.66, 0.4)), (-1.15, 0.9, 0), 0.75, (0, 0, 0.1 * math.sin(T)), "o" if q > .5 else "sonrie", 0.2 * q, 0.06 * q,
                abre=1 + 0.45 * q, esc=0.95)
    return f


PLANOS["nevera"] = [(12, 0, (-1.0, -4.6, 1.9), (0.2, 2, 1.6), 32), (12, 3.6, (0.3, -1.2, 2.1), (0.8, 1.8, 1.72), 36)]


def dientes():
    """La pista: huellas de dientes de orca. Primero la lupa; después, la dueña de los dientes."""
    agua(lejos=16)
    o, l, B, cam = Orca(5.0, True), _lupa(), Burbujas(24), camara(35)
    s = Tiburon(3.6, (142, 128, 112), siete=True)
    M = mat((74, 62, 58), 0.8)
    for k in range(9):                                         # dos arcos de marcas en el costado que mira a la cámara
        for z, u in ((0.30, 1), (0.62, -1)):
            q, a = .455 + .011 * k, PI + z + u * 0.16 * ((k - 4) / 4) ** 2
            esfera(s.sup(q, a, 1.0), 0.0048, M, s.en(q), seg=12)
    s.nada(0, 0)                                               # coloca también las marcas

    def f(t, dur, T, R):
        B.mover(T)
        s.pon((-1.4, 0, 0), 0.0, 0, -0.5)
        l.location, l.rotation_euler = (-1.4 + 0.05 * math.sin(1.2 * T), -1.35, 0.02), (0.0, 0.3, 0)
        k = _k(t, dur * 0.62, 0.8)
        o.nada(T, 0.03, 3)
        o.pon((8.5 - 4.6 * k, -0.6, 0.6), PI + 0.35)
        o.boca.scale = (1, 1, 1 + 2.6 * k)
    return f


PLANOS["dientes"] = [(13, 0, (0.9, -4.6, 0.3), (-0.6, 0, -0.1), 34), (14, 1.6, (-1.4, -3.3, 0.05), (-1.4, 0, -0.05), 42), (14, 6.6, (-1.0, -4.4, 0.3), (2.2, -0.8, 0.35), 34)]


def pareja():
    """Port y Starboard: la aleta caída, una hacia cada lado."""
    agua(lejos=22)
    a, b, B, cam = Orca(5.0, True, 2.2), Orca(5.2, True, -2.2), Burbujas(30), camara(35)

    def f(t, dur, T, R):
        B.mover(T)
        y = 7.5 * (1 - _k(t, 0, 3.0))
        for o, x, q in ((a, 1.9, 0), (b, -1.9, 1.4)):
            o.nada(T + q, 0.035, 3)
            o.pon((x, 1.0 + y, 0.12 * math.sin(1.1 * T + q)), -PI / 2 + (0.18 if x < 0 else -0.18), 0.02)
    return f


PLANOS["pareja"] = [(15, 0, (0, -7.0, 0.4), (0, 2, 0.2), 32), (16, 0, (0, -6.2, 1.2), (0, 1, 0.2), 32), (17, 0, (0, 8.6, 3.0), (0, 1.0, 0.4), 32),
                    (17, 3.4, (1.9, 6.4, 2.0), (1.9, 1.3, 0.8), 38), (17, 5.1, (-1.9, 6.4, 2.0), (-1.9, 1.3, 0.8), 38), (18, 0, (0, -7.0, 0.8), (0, 1, 0.3), 34)]


def _superficie(**k):
    exterior()
    mar = Mar(**k)
    nubes(((-10, 44, 7, 2.2), (3, 46, 9, 2.6), (15, 43, 6, 2.0)))
    return mar


def _flota(o, mar, x, y, T, z=0.0, rumbo=0.0, cab=0.0):
    o.location = (x, y, float(mar.z(x, y, T)) + z)
    o.rotation_euler = (0.05 * math.sin(1.3 * T + x), 0.05 * math.sin(1.7 * T + y) + cab, rumbo)


def aletas():
    """Pasan dos aletas caídas por la superficie; detrás, la costa."""
    mar = _superficie()
    a, b, cam = Orca(5.2, True, 2.2), Orca(5.2, True, -2.2), camara(35)
    _isla((8, 34, -1.5), 1.6)

    def f(t, dur, T, R):
        mar.mover(T)
        for o, y, q in ((a, 0.6, 0.0), (b, 2.8, 1.5)):
            x = -3.4 + 0.85 * t - q
            o.nada(T + q, 0.045, 2.6)
            o.pon((x, y, float(mar.z(x, y, T)) - 0.28 + 0.12 * math.sin(1.5 * T + q)), 0.0, 0.04 * math.sin(1.5 * T + q))
    return f


PLANOS["aletas"] = [(19, 0, (0.5, -7.0, 1.1), (0, 2, 0.5), 32), (19, 2.4, (3.4, -4.6, 1.0), (-0.6, 1.5, 0.5), 34)]


def dron():
    mar = _superficie(alto=0.10, color=(24, 128, 172))
    a, b, s, cam = Orca(4.6, True, 2.2), Orca(4.6, True, -2.2), Tiburon(3.0), camara(35)
    v = vacio(None, (0, 0, 5))
    G, N = mat((232, 236, 242), 0.3, 0.6), mat((40, 42, 50), 0.4, 0.4)
    esfera((0, 0, 0), 0.28, G, v, (1.2, 1, 0.55))
    esfera((0, -0.16, -0.16), 0.10, N, v)
    esfera((0, -0.24, -0.18), 0.045, mat((255, 60, 50), 0.2, 0.6, 1.5), v)
    hel = []
    for x in (-1, 1):
        for y in (-1, 1):
            Tubo([(0, 0, 0.02), (0.55 * x, 0.55 * y, 0.08)], 0.035, G, v)
            h = vacio(v, (0.55 * x, 0.55 * y, 0.16))
            esfera((0, 0, 0), 0.34, N, h, (1, 0.09, 0.03))
            hel.append(h)

    def f(t, dur, T, R):
        mar.mover(T)
        u = max(0.0, t - R(21))
        v.location = (0.4 * math.sin(0.8 * T) + (1.9 if t >= R(21) else 0.0), -1.0, 4.4 + 0.12 * math.sin(2 * T))
        for i, h in enumerate(hel):
            h.rotation_euler = (0, 0, 23 * T + i)
        for o, q, r in ((a, 0.0, 0.0), (b, 2.2, 0.0)):
            o.nada(T + q, 0.04, 3)
            o.pon((-2.2 + 0.45 * u - 0.4 * q, 0.7 + 1.3 * q, 0.0), 0.10 - 0.08 * q)
        s.nada(T, 0.08, 9)
        s.pon((2.0 + 0.5 * u, 2.1, 0.02), 0.1 * math.sin(2 * T))
        s.animo(1)
    return f


PLANOS["dron"] = [(20, 0, (1.4, -5.4, 4.6), (0, 0, 4.2), 32), (21, 0, (0.4, -1.6, 9.4), (0.3, 1.5, 0), 32), (21, 2.4, (1.7, 0.6, 8.8), (1.7, 2.0, 0), 34)]


def dos_barcos():
    mar = _superficie()
    a, b = barco(1.15), barco(1.0, (250, 214, 90), (40, 96, 170))
    o, p, m, cam = Orca(5.4, True, -2.2), Orca(5.0, True, 2.2), vecino(), camara(33)

    def f(t, dur, T, R):
        mar.mover(T)
        _flota(a, mar, -3.9, 4.8, T, 0.05, 0.35)
        _flota(b, mar, 4.4, 6.4, T, 0.05, PI - 0.4)
        x = -3.4 + 0.42 * t
        o.nada(T, 0.045, 2.6)
        o.pon((x, 0.7, float(mar.z(x, 0.7, T)) - 0.38 + 0.12 * math.sin(1.5 * T)), 0.0, 0.05 * math.sin(1.5 * T))
        p.nada(T + 2, 0.04, 2.4)
        p.pon((9.5 + 0.6 * t, 15, -0.5), 0.3)
        m.poner(T, pose("pie", "saluda", 0.5 + 0.5 * math.sin(6 * T)), (-2.6, 5.0, 0.55 + float(mar.z(-2.6, 5, T))), 0.2, (0.1, 0, 0), "o", 0.1, 0.05, abre=1.3, esc=0.62)
    return f


PLANOS["dos_barcos"] = [(22, 0, (0.4, -8.4, 2.4), (0, 4, 0.7), 30), (22, 3.0, (-1.6, -2.4, 1.6), (-3.2, 4.8, 1.1), 34), (23, 0, (2.6, -4.6, 0.9), (0.4, 1, 0.5), 33),
                        (23, 2.0, (-1.0, -7.0, 1.6), (4.5, 10, 0.4), 40)]


def agarra():
    """Starboard sujeta la aleta izquierda del tiburón joven y empuja."""
    agua(lejos=18)
    s, o, B, cam = Tiburon(2.5), Orca(5.6, True, -2.2), Burbujas(44, vel=1.0), camara(35)

    def f(t, dur, T, R):
        B.mover(T)
        a = _k(t, R(25) - 0.2, 0.6)
        x = -0.9 + 0.12 * max(0, t - R(25)) * a
        s.nada(T, 0.05 + 0.03 * a, 6 + 5 * a)
        s.pon((x + 1.5, 0.1, 0.1 + 0.04 * math.sin(3 * T)), 0.05 + 0.10 * a * math.sin(5 * T), 0.0, 0.35 * a)
        s.animo(0.2 + 0.8 * a)
        o.nada(T, 0.05, 4)
        o.pon((x - 6.6 + 5.85 * _k(t, 0.2, R(25) + 0.2), 1.50, -0.10), -0.30 * a, 0.03)
        o.boca.scale = (1, 1, 1 + 2.0 * a)
    return f


PLANOS["agarra"] = [(24, 0, (0.8, -6.2, 0.6), (-0.6, 0, 0), 31), (25, 0, (5.0, 0.9, 0.8), (0.4, 0.5, 0.0), 32), (25, 2.0, (2.6, -4.4, 0.5), (0.4, 0.4, 0), 33),
                    (26, 0, (0.4, -6.0, 1.6), (0.6, 0, 0), 32), (26, 2.2, (4.6, -2.0, 1.2), (0.6, 0.5, 0), 33)]


def tesoro():
    """Starboard pasa por delante del barco con el hígado en la boca."""
    mar = _superficie()
    b, o, m, cam = barco(1.25), Orca(5.4, True, -2.2), vecino(), camara(34)
    o.lleva()

    def f(t, dur, T, R):
        mar.mover(T)
        _flota(b, mar, 0.8, 4.4, T, 0.05, 0.1)
        x = -3.0 + 0.75 * t
        o.nada(T, 0.045, 3)
        o.pon((x, 0.9, float(mar.z(x, 0.9, T)) + 0.05 + 0.10 * math.sin(1.7 * T)), -0.08, 0.10)
        m.poner(T, pose("arriba"), (2.3, 4.0, 0.62 + float(mar.z(2, 4, T))), -0.1, (0.15, 0, -0.2), "o", 0.2, 0.06, abre=1.45, esc=0.66)
    return f


PLANOS["tesoro"] = [(27, 0, (1.0, -5.4, 1.3), (0, 2, 0.6), 31), (27, 2.2, (4.2, -3.0, 1.1), (1.0, 1.0, 0.5), 34)]


def cafe():
    _cuarto()
    caja((0, 0.3, 1.0), (3.2, 1.3, 0.12), mat(MADERA, 0.5, 0.4, ruido=0.1), bisel=0.04)
    for x in (-1.4, 1.4):
        caja((x, 0.3, 0.5), (0.14, 1.0, 1.0), mat((120, 80, 50), 0.6), bisel=0.02)
    B = mat((250, 250, 252), 0.2, 0.8)
    t_ = vacio(None, (0.55, -0.05, 1.22))
    cono((0, 0, 0), 0.15, 0.20, 0.32, B, t_, seg=40)
    cono((0, 0, 0.155), 0.175, 0.175, 0.02, mat((92, 54, 32), 0.15, 0.7), t_, seg=40)
    toro((0.22, 0, 0), 0.09, 0.025, B, t_, (PI / 2, 0, 0))
    M = mat((60, 62, 72), 0.25, 0.6)                           # cafetera italiana
    c = vacio(None, (-0.75, 0.2, 1.06))
    cono((0, 0, 0.18), 0.24, 0.17, 0.36, mat(METAL, 0.15, 0.7), c, seg=8)
    cono((0, 0, 0.56), 0.17, 0.24, 0.40, mat(METAL, 0.15, 0.7), c, seg=8)
    cono((0, 0, 0.80), 0.24, 0.04, 0.12, M, c, seg=8)
    Tubo([(0.22, 0, 0.70), (0.42, 0, 0.66), (0.38, 0, 0.36)], 0.035, M, c)
    humo = [esfera((0, 0, 0), 0.04, mat((255, 255, 255), 1, emision=0.4), None, seg=16) for _ in range(6)]
    r = vacio(None, (1.7, 3.4, 3.5))                           # reloj de pared
    cono((0, 0, 0), 0.62, 0.62, 0.12, mat((250, 250, 246), 0.5), r, (PI / 2, 0, 0), 64)
    toro((0, -0.05, 0), 0.62, 0.06, mat((220, 70, 60), 0.3, 0.6), r, (PI / 2, 0, 0))
    ag = [vacio(r, (0, -0.09, 0)) for _ in range(2)]
    caja((0, 0, 0.20), (0.05, 0.03, 0.44), M, ag[0])
    caja((0, 0, 0.14), (0.06, 0.03, 0.30), M, ag[1])
    m, cam = vecino(), camara(35)

    def f(t, dur, T, R):
        for i, h in enumerate(humo):
            q = (0.35 * T + i / 6) % 1
            h.location = (0.55 + 0.05 * math.sin(6 * q + i), -0.05, 1.45 + 0.7 * q)
            h.scale = (0.045 * math.sin(PI * q) + 0.001,) * 3
        ag[0].rotation_euler, ag[1].rotation_euler = (0, 2.2 * T, 0), (0, 0.2 * T + 1, 0)
        m.poner(T, {**pose("pie"), "cd": (0.45, -0.32, 1.25), "md": (0.56, -0.72, 1.40), "ci": (-0.45, -0.3, 1.2), "mi": (-0.55, -0.6, 1.25)}, (-0.02, 1.35, 0.0), 0,
                (0.05, 0.1 * math.sin(1.5 * T), 0), "recta", -0.12, 0.0, abre=0.8, esc=1.0)
    return f


PLANOS["cafe"] = [(28, 0, (0.4, -4.4, 2.1), (0.1, 1, 1.75), 32), (28, 1.8, (1.2, -2.4, 1.8), (0.4, 1, 1.6), 34)]


def siete_branquias():
    """Diecisiete tiburones más pequeños en la arena."""
    ola = playa()
    rng = random.Random(9)
    ss = []
    for k in range(17):
        x, y = -4.6 + 1.85 * (k % 6) + 0.6 * ((k // 6) % 2) + rng.uniform(-0.2, 0.2), 4.6 - 2.1 * (k // 6) + rng.uniform(-0.2, 0.2)
        s = _varado((x, y, 0), rng.uniform(-0.3, 0.6), 1.75, True, lomo=(150, 132, 108), panza=(240, 232, 216), siete=True)
        ss.append(s)
    camara(33)

    def f(t, dur, T, R):
        ola(T)
        for i, s in enumerate(ss):
            k = min(1, max(0, (t - (0 if i < 3 else R(31) + 0.12 * (i - 3))) / 0.2)) if t < R(32) else 1
            s.v.scale = (1.75 * max(k, 0.001),) * 3
    return f


PLANOS["siete_branquias"] = [(29, 0, (-3.6, -0.6, 1.0), (-3.2, 4.6, 0.3), 34), (30, 0, (-0.6, -1.4, 1.8), (-2.6, 4.4, 0.2), 32), (30, 3.2, (-3.6, 0.6, 0.9), (-3.0, 4.6, 0.3), 36),
                             (31, 0, (0.3, -7.2, 6.4), (0.2, 2.2, 0), 33), (32, 0, (2.6, -3.4, 2.4), (0.6, 2.6, 0.2), 34)]


def pensar():
    """El vecino, delante del tiburón, se hace la pregunta buena."""
    ola = playa()
    _varado((0.6, 2.4, 0), 0.2, 5.0)
    m, cam = vecino(), camara(34)
    p = {**pose("pie"), "cd": (0.42, -0.25, 1.32), "md": (0.14, -0.44, 1.56), "ci": (-0.30, -0.28, 1.10), "mi": (0.20, -0.34, 1.12)}

    def f(t, dur, T, R):
        ola(T)
        m.poner(T, p, (-1.5, -0.4, 0), 0.35, (0.02, 0.12 * math.sin(1.1 * T), 0.3 * math.sin(0.8 * T)), "recta", 0.12, 0.04, esc=0.84)
    return f


PLANOS["pensar"] = [(33, 0, (-0.6, -5.2, 1.7), (-0.6, 1, 1.0), 33), (34, 0, (-2.6, -3.2, 1.7), (-1.2, 0.6, 1.35), 34), (34, 2.6, (2.4, -5.4, 2.2), (0, 1.5, 0.7), 33)]


# --- 2. el botín -----------------------------------------------------------------------------------------

def _bascula(p, w=1.6):
    v = vacio(None, p)
    M = mat(METAL, 0.25, 0.6)
    caja((0, 0, 0.12), (w, 1.1, 0.24), mat((70, 76, 92), 0.4, 0.5), v, bisel=0.06)
    caja((0, 0, 0.28), (w * 1.08, 1.2, 0.08), M, v, bisel=0.03)
    caja((0, -0.62, 0.14), (0.62, 0.06, 0.18), mat((30, 40, 36), 0.3, 0.5, 0.2), v, bisel=0.02)
    return v


def tu_higado():
    """El vecino con su hígado en la mano; después, con el que le tocaría si fuera un tiburón."""
    _cuarto((104, 146, 168))
    m, h, g, cam = vecino(), higado(0.24), higado(0.80), camara(35)
    _bascula((1.75, 0.3, 0), 1.9)
    p = {**pose("pie"), "cd": (0.44, -0.30, 1.20), "md": (0.40, -0.70, 1.36)}

    def f(t, dur, T, R):
        k = _k(t, R(4), 0.5)
        m.poner(T, p, (-0.9, 0.2, 0), 0.15, (0.12, 0, 0.1 + 0.1 * math.sin(T)), "o" if k > .5 else "sonrie", 0.1 * k, 0.05 * k, abre=1 + 0.35 * k, esc=1.0)
        h.location, h.rotation_euler = (-0.40, -0.72, 1.56 + 0.05 * math.sin(2 * T)), (0.35, 0, 0.8 * T)
        g.location = (1.85, 0.25, 0.72 + 3.5 * (1 - _k(t, R(4) + 0.3, 0.45)))
        g.rotation_euler = (0.25, 0, 0.35)
    return f


PLANOS["tu_higado"] = [(1, 0, (0.4, -5.6, 1.7), (0.2, 0, 1.35), 33), (2, 0, (0.3, -3.3, 1.9), (-0.5, 0, 1.6), 35), (2, 2.8, (-1.9, -3.4, 1.6), (-0.6, 0, 1.55), 36)]
tu_higado2 = tu_higado
PLANOS["tu_higado2"] = [(4, 0, (0.6, -5.6, 1.8), (0.4, 0, 1.2), 33), (4, 2.4, (2.6, -3.6, 1.6), (1.4, 0.2, 0.9), 34)]


def rayos_x():
    """El tiburón, transparente, con el hígado encendido dentro."""
    agua((40, 120, 170), (4, 24, 58), (10, 56, 100), 22)
    s, B, cam = Tiburon(4.8, alfa=0.38, higado_=True), Burbujas(20), camara(35)
    l = luz("POINT", (0, 0, 0), 26, 0.4, (255, 176, 90))
    l.parent = s.en(.42)

    def f(t, dur, T, R):
        B.mover(T)
        s.nada(T, 0.035, 3.4)
        s.pon((0.1, 0, 0.1 + 0.08 * math.sin(T)), 0.10 + 0.08 * math.sin(0.7 * T))
        s.higado.scale = (1 + 0.05 * math.sin(4 * T),) * 3
    return f


PLANOS["rayos_x"] = [(3, 0, (0.3, -6.0, 0.6), (0.1, 0, 0.05), 33), (3, 2.6, (1.4, -3.2, 0.2), (0.3, 0, 0.0), 36)]
deposito = rayos_x
PLANOS["deposito"] = [(9, 0, (-0.9, -5.2, 0.9), (0.2, 0, 0), 33)]
centro = rayos_x
PLANOS["centro"] = [(25, 0, (2.2, -5.4, 1.4), (0.2, 0, 0), 33), (25, 2.6, (-2.6, -4.0, 0.4), (-0.6, 0, 0), 35), (26, 0, (0.6, -3.0, -0.1), (0.35, 0, -0.02), 36)]


def flotador():
    """Un pez con su bolsa de gas y un tiburón que tira de aceite."""
    agua(lejos=20)
    P, B, cam = pez(mat((255, 150, 40), 0.3, 0.6), 7.0), Burbujas(26), camara(35)
    s = Tiburon(3.6, alfa=0.5, higado_=True)
    G = vacio()                                                # flotador
    for k in range(8):
        a0 = 2 * PI * k / 8
        Tubo([(0.62 * math.cos(a0 + j * PI / 16), 0, 0.62 * math.sin(a0 + j * PI / 16)) for j in range(5)], 0.17, mat((240, 60, 56) if k % 2 else (252, 252, 250), 0.35, 0.6), G)
    V = vacio()                                                # botella de aceite
    A = mat((250, 200, 50), 0.05, 1.0, 0.25)
    cono((0, 0, 0), 0.30, 0.30, 1.1, A, V, seg=40)
    cono((0, 0, 0.70), 0.30, 0.10, 0.34, A, V, seg=40)
    cono((0, 0, 0.98), 0.10, 0.10, 0.26, A, V, seg=24)
    cono((0, 0, 1.16), 0.13, 0.13, 0.12, mat((60, 130, 70), 0.4), V, seg=24)
    gotas = [esfera((0, 0, 0), 0.10, A, None) for _ in range(12)]

    def f(t, dur, T, R):
        B.mover(T)
        c = _k(t, R(8) - 0.2, 0.5)
        d = _k(t, R(7), 0.6)
        P.location, P.rotation_euler = (-1.9 - 6 * c - 6 * (1 - d), 0, 0.4 + 0.1 * math.sin(2 * T)), (0, 0, 0.12 * math.sin(6 * T))
        G.location, G.rotation_euler = (-1.75 - 6 * c - 6 * (1 - d), 0, 0.4 + 0.1 * math.sin(2 * T)), (0, 0, PI / 2)
        s.nada(T, 0.045, 4)
        s.pon((0.4 + 1.5 * d - 1.0 * c, 0.6, -0.55 + 0.07 * math.sin(T)), 0.12)
        V.location, V.rotation_euler = (-2.1 - 6 * (1 - c), -0.2, -0.1), (0, 0.25 + 0.1 * math.sin(2 * T), 0)
        for i, g in enumerate(gotas):
            q = (0.4 * T + i / 12) % 1
            g.location = (-1.7 + 0.3 * math.sin(5 * q + i), -0.2, 0.9 + 2.4 * q)
            g.scale = (0.11 * c * math.sin(PI * q) + 0.0005,) * 3
    return f


PLANOS["flotador"] = [(5, 0, (0.2, -6.0, 0.3), (0.3, 0, -0.2), 33), (6, 0, (2.4, -3.6, 0.2), (0.9, 0.5, -0.3), 34), (7, 0, (-0.2, -6.2, 0.4), (0, 0, 0), 32),
                      (7, 3.0, (0.9, -6.6, 0.0), (0.2, 0, -0.1), 32), (8, 0, (-0.4, -5.6, 0.5), (-0.5, 0, 0.2), 33), (8, 2.4, (-2.4, -4.2, 1.0), (-1.6, 0, 0.7), 35)]


def planeo():
    """Deja de nadar y planea hacia abajo; cada vez cae más deprisa, porque el hígado se le va gastando."""
    agua((70, 180, 216), (4, 34, 80), (16, 90, 140), 26)
    s, B, cam = Tiburon(3.8, alfa=0.45, higado_=True), Burbujas(30), camara(35)
    F = [esfera((0, 0, 0), 0.05, mat((255, 190, 80), 0.3, 0, 2.0), None, seg=12) for _ in range(16)]

    def f(t, dur, T, R):
        B.mover(T)
        g = _k(t, R(14), 0.8)
        r = 0.0 if t < R(14) else (t - R(14)) * 0.12
        if t >= R(15):
            r = 0.10 * (t - R(15))
        if t >= R(15) + 2.4:
            r = 0.55 * (t - R(15) - 2.4)
        if t >= R(16):
            r = 0.12 * math.sin(T)
        gasta = 1 - 0.62 * _k(t, R(15), R(16) - R(15) + 2.5)
        s.nada(T, 0.05 * (1 - 0.9 * g), 4.5)
        s.pon((0.0, 0, 1.0 - min(r, 2.4) if R(14) <= t < R(16) else 0.1), 0.08, -0.24 * g if t < R(16) else 0)
        s.higado.scale = (gasta,) * 3
        for i, o in enumerate(F):
            q = (0.7 * T + i / 16) % 1
            o.location = (0.3 - 2.6 * q, 0.2 * math.sin(i), 0.1 + 0.5 * math.sin(i * 2.1) * q)
            o.scale = (0.06 * math.sin(PI * q) * _k(t, R(16), 0.4) + 0.0004,) * 3
    return f


PLANOS["planeo"] = [(13, 0, (1.6, -6.0, 0.6), (0, 0, 0.2), 32), (14, 0, (-0.8, -6.6, 0.3), (0, 0, 0.3), 31), (14, 2.6, (3.4, -3.0, 0.8), (0.4, 0, 0.6), 34),
                    (15, 0, (0.2, -6.8, 0.0), (0, 0, 0.0), 31), (16, 0, (0.6, -3.4, 0.2), (0.2, 0, 0.1), 35)]


def coche_seco():
    from pqo3d import calle
    calle()
    c = coche((222, 60, 48), (0, 1.0, 0.02), (0, 0, 0.35), 1.15)
    m, cam = vecino(), camara(33)

    def f(t, dur, T, R):
        k = _k(t, dur * 0.35, dur * 0.6)
        c.location = (0, 1.0, 0.02 - 0.34 * k)
        c.scale = (1.15, 1.15, 1.15 * (1 - 0.18 * k + 0.01 * math.sin(30 * T) * (1 - k)))
        m.poner(T, pose("pie", "aparta", k), (-2.5, 0.2, 0), 0.7, (0.1, 0, 0), "o" if k > .4 else "recta", 0.15, 0.03, abre=1 + 0.3 * k, esc=0.82)
    return f


PLANOS["coche_seco"] = [(17, 0, (0.4, -6.2, 1.7), (-0.4, 1, 0.8), 32), (17, 2.4, (-1.6, -4.6, 1.0), (0, 1, 0.6), 33)]


def peso():
    """456 kilos: el hígado cae en la báscula. Después, las bañeras de aceite."""
    _cuarto((86, 112, 150))
    _bascula((-1.9, 0.6, 0), 2.8)
    g = higado(1.15)
    W, A = mat((250, 250, 252), 0.15, 0.9), mat((250, 190, 40), 0.03, 1.0, 0.12)
    for k in range(2):
        v = vacio(None, (2.0 + 2.3 * k, 0.6 + 0.3 * k, 0))
        cono((0, 0, 0.55), 0.70, 0.95, 0.85, W, v, seg=48).scale = (1.0, 1.0, 1)
        toro((0, 0, 0.98), 0.95, 0.08, W, v)
        cono((0, 0, 0.985), 0.90, 0.90, 0.06, A, v, seg=48)
        for a in (0.8, 2.3, 3.9, 5.5):
            esfera((0.6 * math.cos(a), 0.6 * math.sin(a), 0.1), 0.13, mat((230, 180, 70), 0.25, 0.6), v)
    m, cam = vecino(), camara(33)

    def f(t, dur, T, R):
        k = _k(t, 0.35, 0.35)
        b = 0.10 * math.exp(-3 * max(0, t - 0.7)) * math.sin(22 * max(0, t - 0.7))
        g.location, g.rotation_euler = (-1.75, 0.55, 0.85 + 4 * (1 - k)), (0.2, 0, 0.3)
        g.scale = (1 - b, 1 - b, 1 + 1.6 * b)
        m.poner(T, pose("aparta", "arriba", _k(t, R(20), 0.4)), (0.15, 1.7, 0), 0.0, (0.1, 0, 0.35 * math.sin(1.2 * T)), "o", 0.2, 0.06, abre=1.35, esc=0.95)
    return f


PLANOS["peso"] = [(18, 0, (0.6, -6.6, 2.4), (-0.6, 0.6, 1.1), 32), (19, 0, (-2.0, -4.6, 1.8), (-1.7, 0.6, 0.9), 33), (20, 0, (1.6, -5.6, 2.6), (1.6, 0.6, 0.9), 32),
                  (20, 2.6, (3.2, -3.0, 2.3), (2.9, 0.7, 0.8), 34)]


def banquete():
    """Dos años y medio de comida: platos hasta donde alcanza la vista."""
    _cuarto((206, 160, 120), (150, 110, 84))
    caja((0, 0.9, 0.95), (9, 2.6, 0.12), mat((250, 248, 242), 0.8), bisel=0.03)
    cs = ((226, 70, 60), (90, 176, 84), (250, 190, 60), (214, 140, 80), (244, 226, 190))
    rng = random.Random(5)
    W, pl = mat((252, 252, 252), 0.2, 0.7), []
    for i in range(11):
        for j in range(3):
            v = vacio(None, (-4.0 + 0.8 * i, 0.1 + 0.75 * j, 1.03))
            cono((0, 0, 0), 0.20, 0.31, 0.05, W, v, seg=32)
            for _ in range(3):
                esfera((rng.uniform(-0.12, 0.12), rng.uniform(-0.12, 0.12), 0.08), rng.uniform(0.07, 0.12), mat(rng.choice(cs), 0.45, 0.4), v, (1, 1, 0.7), seg=20)
            pl.append((v, rng.random()))
    m, cam = vecino(), camara(33)

    def f(t, dur, T, R):
        for v, q in pl:
            k = _k(t, 0.1 + 0.9 * q + (0 if q < .5 else R(23) - 0.4), 0.25)
            v.scale = (max(k, 0.001),) * 3
        a = 0.5 + 0.5 * math.sin(9 * T)
        m.poner(T, {**pose("pie"), "cd": (0.44, -0.30, 1.30), "md": mezcla((0.40, -0.60, 1.15), (0.10, -0.52, 1.80), a), "ci": (-0.44, -0.3, 1.2), "mi": (-0.42, -0.6, 1.2)},
                (0, 2.55, 0.1), 0, (0.12, 0, 0), "o" if a > .6 else "recta", 0, 0.03, esc=1.0)
    return f


PLANOS["banquete"] = [(21, 0, (0.0, -4.8, 2.7), (0, 1, 1.3), 32), (22, 0, (0.8, -2.6, 2.1), (0, 1.6, 1.5), 34), (23, 0, (-3.6, -4.2, 3.2), (0.4, 1, 1.0), 31),
                      (23, 2.6, (1.6, -3.4, 2.0), (0, 1.4, 1.4), 33)]


def ojos_orca():
    """La orca mira el tiburón y solo ve una cosa."""
    agua(lejos=22)
    s, o, B, cam = Tiburon(3.8, alfa=0.42, higado_=True), Orca(5.0, True, 2.2), Burbujas(20), camara(35)

    def f(t, dur, T, R):
        B.mover(T)
        s.nada(T, 0.04, 4)
        s.pon((2.7, 0.6, 0.0), 0.12)
        s.higado.scale = (1.1 + 0.12 * math.sin(6 * T),) * 3
        o.nada(T, 0.03, 2.6)
        o.pon((-2.5, -0.2, 0.3), -0.10 + 0.06 * math.sin(T), -0.03)
        o.boca.scale = (1, 1, 1.4 + 0.5 * math.sin(3 * T))
    return f


PLANOS["ojos_orca"] = [(24, 0, (0.4, -5.8, 0.9), (0.2, 0, 0.1), 32), (24, 2.4, (0.6, -3.6, 0.2), (-0.9, -0.1, 0.25), 36)]


def menus():
    """Orcas vecinas con menús distintos: unas, salmón; otras, focas."""
    agua(lejos=26, fondo=True)
    a, b, B, cam = Orca(3.6), Orca(4.2, True), Burbujas(20), camara(33)
    S = mat((236, 122, 96), 0.3, 0.6)
    pp = [(pez(S, 1.7), 0.35 * (k % 3), -0.5 * (k // 3), k) for k in range(8)]
    fo = Foca(1.9)

    def f(t, dur, T, R):
        B.mover(T)
        k = _k(t, R(28), 0.6)
        a.nada(T, 0.04, 3.4)
        a.pon((-3.3, 0.2, 0.2 + 0.1 * math.sin(T)), 0.12)
        b.nada(T + 2, 0.04, 3)
        b.pon((4.4, 0.8, 0.1 + 0.1 * math.sin(T + 2)), PI - 0.12)
        for v, y, z, q in pp:
            v.location = (-1.25 + 0.42 * (q % 4) + 0.08 * math.sin(4 * T + q) - 6 * (1 - k), y - 0.2, 0.55 + z + 0.1 * math.sin(3 * T + q))
            v.rotation_euler = (0, 0, 0.2 * math.sin(9 * T + q))
        fo.nada(T, 0.09, 7)
        fo.pon((1.55 + 0.1 * math.sin(2 * T) + 8 * (1 - _k(t, R(29) + 2.6, 0.6)), 0.3, 0.1), PI - 0.1, 0.1 * math.sin(3 * T))
    return f


PLANOS["menus"] = [(27, 0, (0.3, -5.4, 1.2), (3.6, 0.6, 0.2), 34), (28, 0, (0.2, -8.0, 0.8), (0.3, 0, 0.1), 30), (29, 0, (-1.4, -4.6, 0.7), (-1.8, 0, 0.2), 32),
                   (29, 3.4, (2.2, -5.0, 0.7), (2.6, 0.4, 0.1), 33), (30, 0, (0.3, -8.0, 1.6), (0.3, 0, 0.1), 31)]


def _gorro(o):
    v = vacio(o.en(.10), (0, 0, 0.088), (0, 0.15, 0))
    W = mat((252, 252, 252), 0.8)
    cono((0, 0, 0.022), .050, .050, .050, W, v, seg=32)
    for a in range(5):
        esfera((0.030 * math.cos(a * 1.257), 0.030 * math.sin(a * 1.257), 0.072), 0.036, W, v, seg=24)


def receta():
    """La orca cocinera enseña el menú a la cría."""
    agua(lejos=30, rayos=False)
    o, c, B, cam = Orca(4.2), Orca(2.0), Burbujas(18), camara(35)
    _gorro(o)
    p = _panel((1.5, 2.6, 0.9), 4.6, 2.9, (38, 84, 70))
    T_ = mat((246, 246, 240), 0.9, emision=0.2)
    s = Tiburon(1.9)
    s.v.parent = p
    s.nada(0, 0)
    s.pon((-0.9, -0.42, 0.35), 0.0)
    s.v.scale = (1.9, 0.7, 1.9)
    h = higado(0.34, p)
    h.location, h.rotation_euler = (1.35, -0.25, 0.35), (0.9, 0, 0)
    Tubo([(0.25, -0.1, 0.35), (0.6, -0.1, 0.35), (0.78, -0.1, 0.35)], 0.035, T_, p)
    cono((0.86, -0.1, 0.35), 0.10, 0.005, 0.18, T_, p, (0, PI / 2, 0), 16)
    for k in range(3):
        Tubo([(-1.9, -0.06, -0.55 - 0.28 * k), (-0.4 + 0.3 * k, -0.06, -0.55 - 0.28 * k)], 0.028, T_, p)

    def f(t, dur, T, R):
        B.mover(T)
        o.nada(T, 0.03, 2.6)
        o.pon((-2.5, 0.4, 0.55 + 0.08 * math.sin(1.4 * T)), 0.25 + 0.15 * math.sin(0.9 * T), 0.05)
        c.nada(T + 1, 0.04, 4)
        c.pon((-0.2, -1.1, -0.85 + 0.08 * math.sin(2 * T)), 0.75, 0.35)
    return f


PLANOS["receta"] = [(31, 0, (0.0, -6.4, 0.6), (-0.1, 0, 0.35), 32), (31, 3.0, (-0.6, -3.8, 0.8), (-1.6, 0, 0.6), 34), (32, 0, (1.0, -5.0, 0.2), (-0.1, 0, 0.1), 33),
                    (32, 2.8, (-3.4, -4.4, 0.8), (0.4, 1, 0.5), 32), (33, 0, (1.6, -3.0, 1.2), (1.5, 2.4, 0.95), 33)]


def salon():
    """¿La caja fuerte o el sofá?"""
    _cuarto((146, 126, 160), (150, 110, 80))
    S = mat((208, 92, 72), 0.9, ruido=0.06)
    caja((-2.5, 1.8, 0.50), (3.0, 1.2, 0.50), S, bisel=0.12)
    caja((-2.5, 2.35, 1.10), (3.0, 0.42, 1.2), S, bisel=0.14)
    for x in (-4.05, -0.95):
        caja((x, 1.75, 0.72), (0.42, 1.3, 0.8), S, bisel=0.14)
    M, D = mat((84, 96, 116), 0.3, 0.6), mat((255, 196, 50), 0.2, 0.7, 0.35)
    v = vacio(None, (2.3, 1.7, 0))
    caja((0, 0.35, 0.95), (1.9, 1.1, 1.9), M, v, bisel=0.08)
    caja((0, -0.17, 0.95), (1.5, 0.08, 1.5), mat((40, 44, 56), 0.6), v, bisel=0.03)
    for k in range(9):
        caja((-0.45 + 0.45 * (k % 3), -0.30, 0.35 + 0.17 * (k // 3)), (0.38, 0.30, 0.14), D, v, bisel=0.03)
    P = vacio(v, (0.95, -0.25, 0.95))
    caja((-0.0, -0.75, 0), (0.14, 1.6, 1.7), M, P, bisel=0.05)
    toro((0.10, -0.75, 0), 0.24, 0.04, mat(METAL, 0.2, 0.7), P, (0, PI / 2, 0))
    luz("POINT", (2.3, 0.9, 1.4), 90, 0.4, (255, 214, 110))
    m, cam = vecino(), camara(33)
    esfera((0, -0.33, 0.06), 0.26, mat((26, 26, 32), 0.7), m.cab, (1.45, 0.45, 0.42))   # antifaz

    def f(t, dur, T, R):
        k = _k(t, 0.4, dur * 0.55)
        m.poner(T, {**pose("pie"), "cd": (0.46, -0.30, 1.35), "md": (0.62, -0.62, 1.42), "ci": (-0.46, -0.3, 1.35), "mi": (-0.62, -0.6, 1.42)},
                (-0.9 + 1.5 * k, 0.4 + 0.04 * abs(math.sin(8 * T)) * (k < 1), 0.05 * abs(math.sin(8 * T)) * (k < 1)), 0.9, (0.05, 0, 0.15 * math.sin(2 * T)), "sonrie", -0.15, 0, esc=0.9)
    return f


PLANOS["salon"] = [(34, 0, (0.0, -6.0, 2.1), (0, 1, 1.1), 31), (34, 2.8, (0.4, -3.4, 1.8), (1.9, 1.4, 1.0), 33)]


def mandibula():
    """La caja fuerte tiene dientes."""
    agua(lejos=15)
    s, B, cam = Tiburon(5.0), Burbujas(30), camara(35)

    def f(t, dur, T, R):
        B.mover(T)
        a = 0.5 + 0.5 * math.sin(3.2 * T)
        s.nada(T, 0.03, 3)
        s.pon((0, 1.6 - 0.35 * suave(t / dur), 0.5), -PI / 2 + 0.16 * math.sin(0.8 * T), 0.10 + 0.04 * a)
        s.boca.scale = (1.15, 1.1, 1.0 + 2.4 * a)
    return f


PLANOS["mandibula"] = [(35, 0, (2.4, -5.0, 0.8), (0, -0.2, 0.45), 33), (36, 0, (0.0, -4.4, 0.25), (0, -0.7, 0.42), 34), (36, 2.6, (-1.6, -3.6, 0.4), (0, -0.7, 0.42), 36)]
mandibula2 = mandibula
PLANOS["mandibula2"] = [(14, 0, (-2.2, -5.0, 0.9), (0, -0.3, 0.45), 33), (14, 3.0, (0.7, -3.9, 0.3), (0, -0.7, 0.42), 35)]


# --- 3. el golpe ------------------------------------------------------------------------------------------

def cinco():
    """Cinco orcas vistas desde el aire."""
    mar = _superficie(alto=0.08, color=(26, 138, 176))
    oo = [Orca(3.6) for _ in range(5)]
    s, cam = Tiburon(1.8), camara(35)

    def f(t, dur, T, R):
        mar.mover(T)
        for i, o in enumerate(oo):
            o.nada(T + i, 0.04, 3)
            o.pon((-3.6 + 0.9 * t + (0, -1.6, -1.6, -3.4, -3.4)[i], 2.0 + (0, 1.5, -1.5, 3.0, -3.0)[i], -0.06), 0.04 * math.sin(T + i))
        s.nada(T, 0.08, 9)
        s.pon((3.3 + 0.9 * t, 2.0 + 0.2 * math.sin(2 * T), -0.02), 0.0)
        s.animo(1)
    return f


PLANOS["cinco"] = [(3, 0, (0.6, -4.2, 10.5), (0.2, 1.8, 0), 33), (3, 2.8, (6.0, -5.0, 3.2), (-0.4, 2, 0), 32), (3, 5.6, (0.0, -1.0, 12.0), (0.2, 2, 0), 33)]


def joven():
    agua(lejos=22, fondo=True)
    s, B, cam = Tiburon(2.0), Burbujas(18), camara(35)

    def f(t, dur, T, R):
        B.mover(T)
        s.nada(T, 0.055, 5)
        s.pon((-1.5 + 0.55 * t, 0, 0.05 * math.sin(T)), 0.08)
    return f


PLANOS["joven"] = [(4, 0, (0.4, -4.6, 0.3), (0, 0, 0), 32)]


def empuje():
    """Paso uno: hacia la superficie."""
    agua(lejos=22)
    W = mat((190, 240, 250), 0.1, 0.8, 0.5)
    caja((0, 6, 2.9), (30, 26, 0.05), W)
    s, a, b, B, cam = Tiburon(2.1), Orca(4.6), Orca(4.6), Burbujas(36), camara(35)

    def f(t, dur, T, R):
        B.mover(T)
        k = _k(t, R(6), R(7) - R(6))
        z = -1.3 + 3.2 * k
        s.nada(T, 0.07, 9)
        s.pon((0.5, 0, z), 0.12 + 0.12 * math.sin(4 * T), 0.25 * k * (1 - _k(t, R(7), 0.5)))
        s.animo(1)
        a.nada(T, 0.045, 4)
        a.pon((-3.1 + 0.3 * k - 2.5 * (1 - _k(t, 0, 1.2)), 0.2, z - 0.55), 0.06, 0.22)
        b.nada(T + 1.4, 0.045, 4)
        b.pon((1.9, 0.9, z - 2.3 + 0.2 * math.sin(2 * T)), PI - 0.6, 0.75)
    return f


PLANOS["empuje"] = [(5, 0, (0.6, -7.0, -0.8), (-0.2, 0, -0.9), 31), (6, 0, (-0.4, -7.2, -0.6), (0, 0, 0.1), 30), (6, 2.6, (3.0, -4.4, 0.2), (0.4, 0, 0.2), 33),
                    (7, 0, (0.8, -5.6, 1.0), (0.2, 0, 1.6), 32), (7, 2.4, (-2.4, -3.8, 2.3), (0.4, 0, 1.7), 33)]


def buceador():
    """Un buceador examina a un tiburón panza arriba."""
    agua(lejos=18, fondo=True)
    s, m, B, cam = Tiburon(2.7), vecino(), Burbujas(30), camara(35)
    G = mat((255, 200, 40), 0.3, 0.6)
    g = vacio(m.cab, (0, -0.385, 0.06))
    caja((0, 0, 0), (0.60, 0.09, 0.27), mat((150, 214, 240), 0.05, 1.0), g, bisel=0.05)
    toro((0, -0.01, 0), 0.21, 0.035, G, g, (PI / 2, 0, 0), (1.45, 0.72, 1))
    cono((0, 0.30, 1.25), 0.16, 0.16, 0.8, G, m.raiz)          # botella
    p = {**pose("pie"), "cd": (0.45, -0.40, 1.20), "md": (0.35, -0.85, 1.05), "ci": (-0.45, -0.4, 1.2), "mi": (-0.35, -0.85, 1.05)}

    def f(t, dur, T, R):
        B.mover(T)
        s.nada(T, 0.004, 1.5)
        s.pon((0.1, -0.7, -0.35 + 0.05 * math.sin(T)), 0.05, 0, PI)
        s.animo(0.15)
        m.poner(T, p, (0.0, 0.2, -1.5 + 0.06 * math.sin(1.3 * T)), 0.0, (0.25, 0, 0.12 * math.sin(T)), "recta", 0.05, 0.02, esc=0.85)
    return f


PLANOS["buceador"] = [(12, 0, (1.6, -5.6, 0.7), (0, 0, -0.2), 32), (13, 0, (-1.6, -4.4, 0.5), (0, 0, -0.2), 33), (13, 3.0, (2.2, -3.2, 0.3), (0.8, -0.6, -0.3), 35)]


def fuerza():
    """Trescientos kilos encima."""
    _cuarto((110, 120, 160))
    m, w, cam = vecino(), vacio(), camara(34)
    N = mat((56, 60, 74), 0.35, 0.5)
    cono((0, 0, 0), 1.05, 0.80, 1.1, N, w, seg=48)
    toro((0, 0, 0.72), 0.26, 0.08, N, w, (PI / 2, 0, 0))

    def f(t, dur, T, R):
        k = _k(t, 0.9, 0.3)
        w.location = (0, 0.3, 1.84 + 3.2 * (1 - k) + 0.02 * math.sin(25 * T) * k)
        m.poner(T, {**pose("sentado", "sentado"), "ci": (-0.55, -0.1, 0.75), "mi": (-0.62, -0.05, 1.2 - 0.12 * k), "cd": (0.55, -0.1, 0.75), "md": (0.62, -0.05, 1.2 - 0.12 * k)}
                if k > 0.3 else pose("pie", "arriba", _k(t, 0.2, 0.4)), (0, 0, -0.42 * (k > .3)), 0, (0.25 * k, 0.05 * math.sin(20 * T) * k, 0), "o", 0.25, 0.05, abre=1.5, esc=1.0)
    return f


PLANOS["fuerza"] = [(15, 0, (0.6, -5.4, 1.9), (0, 0, 1.4), 33), (15, 3.0, (-1.2, -3.4, 1.2), (0, 0, 1.1), 35)]


def hondo():
    """Se hunden con él. No se ve nada... y suben con el hígado."""
    agua((40, 130, 170), (2, 12, 34), (6, 44, 78), 14, particulas=90)
    s, a, b, B, cam = Tiburon(2.1), Orca(4.4), Orca(4.4), Burbujas(70, ((-3, 3), (-1, 3), (-4, 4)), (0.02, 0.10), 3, 1.6), camara(33)
    a.lleva()

    def f(t, dur, T, R):
        B.mover(T)
        baja, sube = _k(t, R(17) - 0.6, 2.4), _k(t, R(18) - 0.3, 1.6)
        s.nada(T, 0.01, 2)
        s.pon((0.4, 0, 0.3 - 7 * baja), 0.1, -0.5 * baja, PI)
        a.nada(T, 0.05, 4.5)
        a.carga.scale = (1 if sube > 0 else 0.001,) * 3
        if sube > 0:
            a.pon((-0.8 + 0.5 * sube, 0, -5.5 + 5.6 * sube), 0.25, 0.75 * (1 - 0.7 * sube))
        else:
            a.pon((-2.6 + 0.8 * baja, 0.2, -0.2 - 7 * baja), 0.05, -0.75 * baja)
        b.nada(T + 1, 0.05, 4.5)
        b.pon((3.2, 1.3, 0.6 - 7.5 * baja + 6.6 * sube), PI - 0.4, -0.7 * baja + 0.9 * sube)
    return f


PLANOS["hondo"] = [(16, 0, (0.4, -6.4, 0.6), (0, 0, 0), 32), (17, 0, (0.2, -6.6, 1.2), (0, 0, -1.2), 31), (17, 3.0, (0.0, -6.0, 0.4), (0, 0, -0.6), 30), (18, 0, (1.4, -5.0, 0.8), (0, 0, 0.0), 32)]


def reparto():
    """Se lo pasan de una a otra; llega el lobo marino y lo espantan con burbujas."""
    agua(lejos=24)
    ps = ((-2.9, 0.4, 0.5, 0.0), (0.0, 2.8, 0.9, -PI / 2), (2.9, 0.6, 0.4, PI))
    oo = [Orca(3.7) for _ in ps]
    h, fo, B, cam = higado(0.42), Foca(1.7, (120, 92, 74)), Burbujas(20), camara(34)
    C = Burbujas(60, ((-1.6, 0.4), (-1.9, -0.6), (-1.6, 1.6)), (0.05, 0.15), 5, 2.2)
    boca = ((-0.85, 0.35, 0.45), (0.0, 0.80, 0.85), (0.85, 0.6, 0.35))

    def f(t, dur, T, R):
        B.mover(T)
        q = max(0.0, (t - 0.4) / 1.5)
        i, k = int(q), suave(min(1.0, (q % 1) * 1.8))
        p0, p1 = boca[i % 3], boca[(i + 1) % 3]
        x = mezcla(p0, p1, k)
        h.location, h.rotation_euler = (x[0], x[1], x[2] + 0.35 * math.sin(PI * k)), (0.4, 0.2, 1.6 * T)
        for j, (o, (a, b, c, r)) in enumerate(zip(oo, ps)):
            cerca = 1 if j in (i % 3, (i + 1) % 3) else 0
            o.nada(T + j, 0.03, 3)
            o.pon((a, b, c + 0.06 * math.sin(1.4 * T + j)), r + 0.07 * math.sin(T + 2 * j), 0.0)
            o.boca.scale = (1, 1, 1 + 1.5 * cerca)
        e, u = _k(t, R(21), 1.4), _k(t, R(22) + 0.8, 1.2)
        fo.nada(T, 0.09, 8)
        fo.pon((-5.2 + 3.9 * e - 5.5 * u, -1.5, -0.7 + 0.5 * e), 0.35 if u < 0.05 else PI - 0.2, 0.25)
        C.mover(T)
        v = _k(t, R(22), 0.3) if t >= R(22) else 0
        for o, *_ in C.b:
            o.hide_render = v <= 0
    return f


PLANOS["reparto"] = [(19, 0, (0.4, -6.6, 1.0), (0, 0.8, 0.4), 31), (20, 0, (-1.8, -4.2, 1.6), (0.2, 0.6, 0.5), 32), (20, 2.2, (0.6, -3.6, 0.2), (0.2, 0.8, 0.6), 34),
                     (21, 0, (-0.8, -6.2, 0.2), (-0.7, 0, 0.0), 31), (22, 0, (0.4, -5.4, 0.3), (-0.9, -0.6, 0.0), 32)]


def segundo():
    """El segundo tiburón se hunde; se ve el hígado."""
    agua((40, 130, 170), (3, 18, 46), (8, 56, 94), 18)
    s, a, b, B, cam = Tiburon(2.2, alfa=0.55, higado_=True), Orca(4.4), Orca(4.2), Burbujas(40), camara(34)

    def f(t, dur, T, R):
        B.mover(T)
        k = _k(t, dur * 0.42, dur * 0.7)
        s.nada(T, 0.05 * (1 - k), 6)
        s.pon((0.2, 0, 0.5 - 1.9 * k), 0.15, -0.55 * k, PI * _k(t, 0.8, 1.4))
        a.nada(T, 0.04, 3.6)
        a.pon((-2.9 - 0.4 * k, 0.4, 0.3), 0.05, -0.2 * k)
        b.nada(T + 1, 0.04, 3.6)
        b.pon((3.2, 1.4, 1.0), PI - 0.3, -0.2)
    return f


PLANOS["segundo"] = [(23, 0, (0.2, -6.4, 0.7), (0, 0, 0.1), 32), (23, 3.2, (1.2, -4.4, -0.2), (0.2, 0, -0.5), 34)]


def cria():
    """En el grupo hay una cría, en primera fila."""
    agua(lejos=24)
    a, b, c, h, B, cam = Orca(4.6), Orca(4.3), Orca(1.9), higado(0.36), Burbujas(26), camara(34)

    def f(t, dur, T, R):
        B.mover(T)
        a.nada(T, 0.03, 2.8)
        a.pon((-3.0, 0.8, 0.7 + 0.08 * math.sin(T)), 0.02, -0.05)
        b.nada(T + 1, 0.03, 2.8)
        b.pon((3.2, 1.9, 0.9 + 0.08 * math.sin(T + 1)), PI - 0.15, -0.05)
        k = _k(t, R(25) - 0.4, 1.4)
        c.nada(T + 2, 0.05, 5)
        c.pon((-0.55 - 2.4 * (1 - k), -0.6, -0.35 + 0.05 * math.sin(2 * T)), 0.15, 0.06 + 0.06 * math.sin(4 * T))
        c.boca.scale = (1, 1, 1.4 + 1.2 * abs(math.sin(5 * T)))
        h.location, h.rotation_euler = (0.72, -0.42, -0.30 + 0.03 * math.sin(3 * T)), (0.3, 0.1, 0.5 * math.sin(T))
        h.scale = (max(0.001, _k(t, R(25) - 0.9, 0.4) - 0.35 * _k(t, R(25) + 1.5, 3)),) * 3
    return f


PLANOS["cria"] = [(24, 0, (0.2, -7.4, 1.4), (0, 0.4, 0.4), 31), (24, 3.0, (-3.0, -5.0, 2.0), (0, 0.4, 0.2), 32), (25, 0, (0.6, -4.2, 0.2), (0, -0.3, -0.1), 33),
                  (26, 0, (1.6, -2.8, -0.1), (-0.1, -0.5, -0.25), 35), (27, 0, (-0.6, -5.8, 0.5), (0, 0.3, 0.2), 32), (27, 3.2, (2.4, -4.6, 1.3), (0, 0, 0.1), 32)]


def misterio():
    """Marcas de estiramiento en el cuerpo de un tiburón."""
    ola = playa()
    s = _varado((0, 1.6, 0), 0.2, 4.8)
    M = mat((186, 190, 198), 0.8)
    for k in range(7):
        q = .40 + .035 * k
        a = s.en(q)
        Tubo([s.sup(q, x, 1.006) for x in (3.50 + 0.03 * k, 4.0, 4.5)], 0.0036, M, a)
    s.nada(0, 0.0, 0, 0.10)                                    # coloca también las marcas
    m, l, cam = vecino(), _lupa(), camara(34)
    p = {**pose("pie"), "cd": (0.50, -0.30, 1.05), "md": (0.62, -0.62, 1.10), "ci": (-0.42, -0.25, 1.32), "mi": (-0.14, -0.44, 1.56)}

    def f(t, dur, T, R):
        ola(T)
        m.poner(T, p, (-2.4, -0.3, 0), 1.5, (0.25, 0.1 * math.sin(1.1 * T), 0.2 * math.sin(T)), "recta", 0.14, 0.05, abre=1.15, esc=0.80)
        l.location, l.rotation_euler = (-1.0 + 0.35 * math.sin(0.9 * T), -0.05, 0.95), (0.35, 0, 0.3)
    return f


PLANOS["misterio"] = [(28, 0, (1.4, -5.4, 1.8), (-0.7, 0.8, 0.8), 32), (29, 0, (0.2, -2.8, 1.5), (-0.7, 1.4, 0.55), 36), (29, 3.4, (2.8, -4.2, 1.9), (-0.4, 1.4, 0.5), 33),
                      (30, 0, (-3.6, -4.4, 1.6), (-1.6, 0.6, 0.9), 33), (30, 3.0, (0.6, -6.0, 2.6), (-0.4, 1.4, 0.4), 33)]


def rey():
    """Toda la vida dando miedo... hasta que aparece una silueta."""
    agua(lejos=19, fondo=True)
    s, o, B, cam = Tiburon(4.0), Orca(6.6, True), Burbujas(22), camara(34)
    C = [mat(c, 0.3, 0.6) for c in ((255, 180, 40), (90, 190, 240), (250, 110, 90))]
    pp = [(pez(C[k % 3], 1.5), 1.2 * math.cos(k * 1.1), 0.8 * math.sin(k * 1.7), k) for k in range(12)]

    def f(t, dur, T, R):
        B.mover(T)
        mie = _k(t, R(33) + 0.4, 0.7)
        s.nada(T, 0.045 + 0.02 * mie, 4 + 3 * mie)
        s.pon((-0.4, 0, 0.1 + 0.05 * math.sin(T)), 0.12 + 0.10 * mie * math.sin(6 * T))
        s.animo(mie)
        for v, y, z, q in pp:
            u = 0.9 * max(0, t - R(32))
            v.location = (2.6 + 0.35 * (q % 4) + u * (1 + 0.2 * (q % 3)), y + 0.3, z + 0.1 * math.sin(3 * T + q))
            v.rotation_euler = (0, 0, 0.2 * math.sin(9 * T + q))
        o.nada(T, 0.04, 2.6)
        o.pon((-10 + 7.2 * _k(t, R(33), 3.0), 3.8, 1.2), 0.0)
    return f


PLANOS["rey"] = [(31, 0, (0.6, -5.8, 0.5), (0, 0, 0.1), 32), (32, 0, (2.8, -4.6, 0.3), (0.6, 0, 0.1), 32), (32, 2.6, (-1.8, -5.2, 1.4), (1.0, 0, 0), 32),
                 (33, 0, (0.4, -6.4, 0.2), (-0.4, 1, 0.5), 31), (34, 0, (2.9, -1.9, 0.2), (1.1, 0, 0.2), 34)]


# --- 4. la huida -------------------------------------------------------------------------------------------

def _elefantes(n, sitio, semilla=2, e=1.9):
    rng = random.Random(semilla)
    r = []
    for k in range(n):
        x, y, z = sitio(k, rng)
        s = Foca(e * rng.uniform(0.75, 1.15), rng.choice(((150, 118, 92), (132, 104, 84), (170, 138, 108))), True)
        r.append((s, x, y, z, rng.uniform(-2.4, -0.7), rng.uniform(0, 6)))
    return r


def _tumba(r, T, fiesta=0.0):
    for s, x, y, z, g, q in r:
        s.nada(T + q, 0.015 + 0.05 * fiesta, 2 + 5 * fiesta, 0.35 + 0.25 * fiesta * abs(math.sin(4 * T + q)))
        s.pon((x, y, z + 0.12 * fiesta * abs(math.sin(5 * T + q))), g, 0.22 + 0.25 * fiesta)


def isla():
    mar = _superficie(y0=-8)
    _isla((0, 9.5, -0.6), 1.15)
    caja((0, 5.6, -0.12), (11, 3.6, 0.9), mat((176, 160, 134), 0.95, ruido=0.12), bisel=0.35)
    r = _elefantes(11, lambda k, g: (-4.4 + 0.85 * k + g.uniform(-0.2, 0.2), 4.7 + 1.6 * (k % 2), 0.56))
    s, b, m, cam = Tiburon(4.0), barco(0.9), vecino(), camara(33)

    def f(t, dur, T, R):
        mar.mover(T)
        _tumba(r, T)
        x = -4 + 1.3 * (t - R(3))
        s.nada(T, 0.05, 4)
        s.pon((x, 0.9, float(mar.z(x, 0.9, T)) - 0.30), 0.0)
        _flota(b, mar, 3.2 - 8 * (t < R(4)) * 3, -0.6, T, 0.05, PI - 0.35)
        m.poner(T, {**pose("pie"), "cd": (0.44, -0.3, 1.2), "md": (0.52, -0.75, 1.0)}, (2.35 - 24 * (t < R(4)), -0.28, 0.42 + float(mar.z(3.2, -0.6, T))), 0.0, (0.3, 0, 0), "recta", 0, 0.03, esc=0.6)
    return f


PLANOS["isla"] = [(2, 0, (0.8, -9.0, 3.2), (0, 7, 1.2), 30), (2, 3.0, (-2.6, 0.6, 1.5), (-1.6, 5.4, 0.7), 34), (3, 0, (0.4, -4.4, 1.0), (-0.4, 3, 0.5), 31),
                  (4, 0, (1.0, -6.6, 1.9), (1.4, 1, 0.7), 32), (4, 3.0, (-0.8, -4.0, 1.4), (1.8, -0.4, 0.8), 34)]


def diecisiete():
    """Los 17 tiburones marcados, tranquilos alrededor de las islas."""
    agua(lejos=30, fondo=True)
    rng = random.Random(12)
    ss = []
    for k in range(17):
        a = 2 * PI * k / 17
        ss.append((Tiburon(rng.uniform(1.8, 2.5), tag=True), a, 3.0 + 1.9 * (k % 3), rng.uniform(-1.6, 1.7), rng.uniform(0, 6)))
    roca((0, 8.5, -2.8), 1.9, (112, 116, 118), 4, (1.3, 1, 1.1))
    B, cam = Burbujas(20), camara(31)

    def f(t, dur, T, R):
        B.mover(T)
        for s, a, r, z, q in ss:
            w = a + 0.16 * T
            s.nada(T + q, 0.045, 4)
            s.pon((r * 1.25 * math.cos(w), 4.5 + r * 0.8 * math.sin(w), z + 0.1 * math.sin(T + q)), w + PI / 2)
    return f


PLANOS["diecisiete"] = [(5, 0, (0.0, -5.4, 1.0), (0, 4, 0.1), 28), (5, 3.0, (3.4, -4.4, -0.6), (0, 4, 0.3), 30)]


def llegan():
    """Llegan las orcas y persiguen a otros animales."""
    mar = _superficie()
    _isla((-7, 26, -1.0), 1.5)
    oo = [Orca(5.0, k == 1) for k in range(3)]
    fo, cam = Foca(2.7, (134, 106, 86)), camara(33)

    def f(t, dur, T, R):
        mar.mover(T)
        x0 = -5.0 + 0.62 * t
        for i, o in enumerate(oo):
            x, y = x0 - 1.6 * (i % 2) - 0.7 * i, 0.6 + 1.9 * i
            o.nada(T + 2 * i, 0.05, 2.8)
            o.pon((x, y, float(mar.z(x, y, T)) - 0.38 + 0.22 * math.sin(1.4 * T + 2 * i)), 0.0, 0.10 * math.cos(1.4 * T + 2 * i))
        x = x0 + 4.9
        fo.nada(T, 0.10, 9)
        s = abs(math.sin(2.6 * T))
        fo.pon((x, 1.0, float(mar.z(x, 1, T)) - 0.25 + 0.75 * s), 0.0, 0.5 * math.cos(2.6 * T) * (1 if math.sin(2.6 * T) > 0 else -1))
        fo.v.hide_render = t < R(7) - 0.3
        for c in fo.v.children_recursive:
            c.hide_render = t < R(7) - 0.3
    return f


PLANOS["llegan"] = [(6, 0, (-1.0, -7.4, 1.4), (-3.0, 2, 0.4), 31), (7, 0, (0.4, -7.0, 1.7), (0.0, 1.4, 0.5), 30), (7, 2.8, (4.6, -4.8, 1.2), (1.4, 1.2, 0.5), 31),
                    (8, 0, (-5.5, -5.0, 2.2), (2.0, 3, 0.2), 31)]


def mar_vacio():
    """No queda nadie: agua, una boya con el receptor y burbujas."""
    agua(lejos=26, fondo=True, particulas=120)
    roca((3.4, 7.5, -2.4), 2.6, (112, 116, 118), 4, (1.2, 1, 1.3))
    b, B, cam = _boya((-1.0, 1.0, 0.9)), Burbujas(16), camara(31)
    Tubo([(-1.0, 1.0, 0.7), (-0.9, 1.0, -1.2), (-1.0, 1.0, -3.0)], 0.03, mat((60, 64, 74), 0.6))
    p, cam2 = pez(mat((255, 180, 40), 0.3, 0.6), 1.4), None

    def f(t, dur, T, R):
        B.mover(T)
        b.location = (-1.0 + 0.05 * math.sin(T), 1.0, 0.9 + 0.08 * math.sin(1.4 * T))
        p.location, p.rotation_euler = (-4.5 + 0.8 * t, 0.2, -0.6 + 0.1 * math.sin(3 * T)), (0, 0, 0.2 * math.sin(9 * T))
    return f


PLANOS["mar_vacio"] = [(12, 0, (0.4, -6.0, 0.4), (0, 3, 0.1), 29)]
mar_vacio2 = mar_vacio
PLANOS["mar_vacio2"] = [(14, 0, (-2.2, -4.4, 0.8), (-0.6, 2, 0.3), 32), (15, 0, (1.8, -5.6, -0.6), (-0.2, 2, 0.2), 30)]


def restaurante():
    """Una orca asoma por la puerta de tu restaurante favorito."""
    _cuarto((190, 84, 70), (120, 84, 62))
    caja((0, 0.2, 0.98), (2.0, 1.4, 0.10), mat((250, 246, 238), 0.8), bisel=0.03)
    cono((0, 0.2, 0.48), 0.32, 0.10, 0.96, mat((70, 60, 58), 0.5), None)
    v = vacio(None, (0.25, -0.05, 1.06))
    cono((0, 0, 0), 0.24, 0.36, 0.05, mat((252, 252, 252), 0.2, 0.7), v, seg=40)
    esfera((0, 0, 0.08), 0.20, mat((214, 130, 70), 0.4, 0.5), v, (1.2, 0.9, 0.6))
    caja((3.0, 3.52, 1.9), (2.6, 0.10, 3.8), mat((30, 40, 60), 0.6), bisel=0.02)
    for x in (1.62, 4.38):
        caja((x, 3.42, 1.95), (0.2, 0.2, 3.9), mat((96, 62, 42), 0.6, 0.2), bisel=0.03)
    caja((3.0, 3.42, 3.95), (3.0, 0.2, 0.22), mat((96, 62, 42), 0.6, 0.2), bisel=0.03)
    cartel = _panel((-2.4, 3.42, 3.1), 2.2, 1.0, (250, 214, 120))
    pez(mat((60, 120, 180), 0.4, 0.4), 2.6, cartel, (0, -0.1, 0))
    for x in (-2.2, 2.0):
        cono((x, 1.0, 4.4), 0.42, 0.06, 0.34, mat((250, 200, 90), 0.4, 0.3, 0.8), None)
        luz("POINT", (x, 0.9, 4.0), 70, 0.3, (255, 206, 130))
    luz("AREA", (1.6, 0.6, 3.0), 160, 1.0, (255, 240, 220), (3.0, 3.6, 1.9))   # para que se vea la cara de la orca
    o, m, cam = Orca(5.0, True, 2.2), vecino(), camara(33)

    def f(t, dur, T, R):
        k = _k(t, dur * 0.28, 0.8) - _k(t, dur * 0.62, 0.7)
        o.nada(T, 0.01, 2)
        o.pon((3.0, 6.4 - 1.9 * k, 1.9), -PI / 2 - 0.25, 0.0)
        s = _k(t, dur * 0.36, 0.3)
        h = _k(t, dur * 0.87, 1.1)
        m.poner(T, pose("sentado", "arriba", 0.0) if s < .5 else pose("pie", "arriba", s), (-0.5 - 6.5 * h, 1.15, 0.45 * (s < .5)), 0.2 + 1.2 * s * (1 - h) - 1.4 * h, (0, 0, 0.4 * s), "o" if s > .5 else "sonrie", 0.2 * s, 0.06 * s,
                abre=1 + 0.5 * s, esc=0.95)
    return f


PLANOS["restaurante"] = [(16, 0, (-0.6, -5.6, 2.2), (0.6, 1.5, 1.6), 31), (16, 3.2, (0.2, -3.2, 2.0), (2.6, 3, 1.9), 34), (16, 5.6, (0.8, -5.6, 2.4), (-0.4, 1.5, 1.4), 31)]


def insomnio():
    """¿Cómo se enteran? La pregunta que quita el sueño."""
    from estudio import cielo
    cielo((16, 22, 52), (28, 36, 74), 0.6)
    luz("AREA", (-4, -4, 5), 420, 2.5, (150, 180, 255), (0, 0, 1))
    luz("AREA", (3.6, -3, 3), 60, 1.2, (255, 206, 150), (0, 1, 1))
    caja((0, 0, -0.1), (16, 14, 0.2), mat((96, 80, 96), 0.8))
    caja((0, 3.6, 3), (16, 0.2, 6.4), mat((62, 72, 116), 0.95))
    caja((-2.4, 3.48, 3.0), (2.0, 0.06, 1.9), mat((20, 28, 66), 0.4, 0.4, 0.2), bisel=0.02)
    esfera((-2.1, 3.40, 3.3), 0.32, mat((255, 246, 210), 0.6, emision=1.2))
    W = mat((236, 238, 246), 0.9)
    caja((0.2, 1.0, 0.45), (2.6, 3.4, 0.5), mat((130, 90, 66), 0.6), bisel=0.05)
    caja((0.2, 1.0, 0.85), (2.4, 3.2, 0.40), W, bisel=0.14)
    caja((0.2, 2.7, 1.35), (2.7, 0.2, 1.9), mat((130, 90, 66), 0.6), bisel=0.06)
    caja((0.2, 2.2, 1.30), (1.7, 0.50, 0.62), W, None, (-0.45, 0, 0), 0.16)
    caja((0.2, 0.35, 1.16), (2.5, 2.1, 0.42), mat((84, 120, 196), 0.95, ruido=0.08), bisel=0.18)
    m, cam = vecino(), camara(34)

    def f(t, dur, T, R):
        m.poner(T, {**pose("sentado"), "ci": (-0.5, -0.15, 0.8), "mi": (-0.55, -0.45, 0.72), "cd": (0.5, -0.15, 0.8), "md": (0.55, -0.45, 0.72)}, (0.2, 1.55, 0.75), 0.0,
                (0.0, 0.05 * math.sin(T), 0.35 * math.sin(0.9 * T)), "recta", 0.16, 0.05, abre=1.45, esc=0.92)
    return f


PLANOS["insomnio"] = [(17, 0, (0.8, -4.8, 2.6), (0.1, 1.4, 1.6), 32), (17, 3.2, (-0.9, -2.0, 2.0), (0.2, 1.5, 1.75), 35)]


def se_enteran():
    """Tres hipótesis: el olor, el sonido o ver huir a otro."""
    agua(lejos=22)
    s, u, o, B, cam = Tiburon(3.4), Tiburon(2.8), Orca(4.6, True, 2.2), Burbujas(24), camara(33)
    N = [esfera((0, 0, 0), 0.1, mat((150, 226, 140), 0.6, 0, 0.3), None, (1.3, 0.8, 0.7)) for _ in range(14)]
    A = [toro((0, 0, 0), 0.5, 0.02, mat((255, 240, 160), 0.4, 0, 1.0), None, (0, PI / 2, 0)) for _ in range(5)]

    def f(t, dur, T, R):
        B.mover(T)
        d = max(0.5, (R(19) - R(18)) / 3)
        k = min(2, int(max(0, t - R(18)) / d))
        s.nada(T, 0.045, 4.5)
        s.pon((1.2, 0, 0.05 * math.sin(T)), PI + 0.10 if t < R(18) + 2 * d or t >= R(19) else 0.1)
        s.animo(0.5 + 0.4 * math.sin(1.5 * T))
        for i, n in enumerate(N):
            q = (0.35 * T + i / 14) % 1
            n.location = (-4.5 + 5.0 * q, -0.2 + 0.4 * math.sin(i), 0.5 * math.sin(5 * q + i))
            e = 0.20 * math.sin(PI * q) * (k == 0) + 0.0005
            n.scale = (1.4 * e, e, 0.8 * e)
        for i, a in enumerate(A):
            q = (0.5 * T + i / 5) % 1
            a.location = (-3.4 + 4.0 * q, 0, 0.1)
            a.scale = ((0.5 + 1.6 * q) * (k == 1 and t < R(19)) + 0.0005,) * 3
        u.nada(T, 0.08, 12)
        u.animo(1)
        u.pon((-4.5 + 4.4 * max(0, t - R(18) - 2 * d), -0.9, 0.9), 0.05)
        o.nada(T, 0.03, 2.4)
        o.pon((-4.6, 2.6, 0.5), 0.15)
    return f


PLANOS["se_enteran"] = [(18, 0, (0.4, -6.4, 0.5), (-0.4, 0, 0.1), 31), (18, 4.2, (2.4, -5.2, 1.0), (0, 0, 0.1), 32), (19, 0, (-1.8, -4.4, 0.4), (0.6, 0, 0.1), 33),
                        (19, 2.6, (0.6, -6.6, 1.4), (-0.6, 1, 0.2), 31)]


def otro_sitio():
    """Siete aparecen en otra colonia, más al sur."""
    mar = _superficie()
    caja((1.5, 6.4, -0.16), (13, 4.2, 0.8), mat((226, 200, 150), 0.95, ruido=0.08), bisel=0.35)
    _isla((9, 14, -1.0), 1.0)
    r = _elefantes(8, lambda k, g: (-3.6 + 1.25 * k, 5.4 + 1.3 * (k % 2), 0.46), 7)
    ss, cam = [Tiburon(2.6, tag=True) for _ in range(7)], camara(33)

    def f(t, dur, T, R):
        mar.mover(T)
        _tumba(r, T)
        for i, s in enumerate(ss):
            x, y = -6.0 + 0.75 * t + 1.25 * (i % 4) - 0.4 * (i // 4), 0.2 + 1.5 * (i // 4) + 0.4 * (i % 2)
            s.nada(T + i, 0.05, 5)
            s.pon((x, y, float(mar.z(x, y, T)) - 0.17), 0.0)
    return f


PLANOS["otro_sitio"] = [(24, 0, (-1.6, -6.6, 2.6), (-1.6, 3, 0.4), 31), (24, 3.4, (2.6, -5.0, 1.4), (0, 2.6, 0.4), 32), (25, 0, (0.8, -5.8, 1.1), (0.6, 4, 0.6), 32)]


def noventa_y_siete():
    """1997: dos orcas y un tiburón blanco, junto a un barco de turistas."""
    mar = _superficie(color=(22, 100, 140))
    _isla((-6, 28, -1.0), 1.5)
    b, a, o, s, cam = barco(1.2, (250, 250, 246), (40, 130, 120)), Orca(4.8), Orca(4.6), Tiburon(3.0), camara(33)
    a.lleva()

    def f(t, dur, T, R):
        mar.mover(T)
        _flota(b, mar, 3.0, 5.6, T, 0.05, PI - 0.3)
        k = _k(t, dur * 0.45, 0.6)
        s.nada(T, 0.07 * (1 - k), 8)
        s.pon((1.6, 0.8, -0.05 - 1.8 * k), 0.15, 0, 0.6 * k)
        s.animo(1)
        a.carga.scale = (max(k, 0.001),) * 3
        a.nada(T, 0.045, 3)
        a.pon((-4.6 + 3.2 * _k(t, 0, 2.2) + 0.5 * k * t * 0.4, 0.9, -0.12 + 0.18 * k + 0.08 * math.sin(1.6 * T)), 0.0, 0.08)
        o.nada(T + 1, 0.045, 3)
        o.pon((-4.0 + 0.5 * t, 3.0, -0.35 + 0.1 * math.sin(1.4 * T)), 0.0)
    return f


PLANOS["noventa_y_siete"] = [(26, 0, (0.2, -7.0, 1.9), (0, 2, 0.4), 31), (26, 4.0, (3.4, -4.6, 1.4), (0.6, 1, 0.3), 32),
                            (27, 0, (-2.6, -6.4, 2.4), (0.4, 2, 0.4), 31)]


def fiesta():
    """Los elefantes marinos celebran."""
    mar = _superficie()
    _isla((0, 10.5, -0.6), 1.2)
    caja((0, 4.4, -0.12), (13, 5.0, 0.9), mat((176, 160, 134), 0.95, ruido=0.12), bisel=0.35)
    r = _elefantes(9, lambda k, g: (-3.6 + 0.95 * k, 3.2 + 1.4 * (k % 2), 0.60), 5, 2.0)
    cs = [mat(c, 0.6, emision=0.3) for c in ((240, 70, 70), (250, 200, 50), (70, 160, 240), (110, 200, 100), (240, 120, 200))]
    rng = random.Random(2)
    C = [(caja((0, 0, 0), (0.09, 0.02, 0.13), cs[k % 5], bisel=0.002), rng.uniform(-5, 5), rng.uniform(0.5, 5), rng.random(), rng.uniform(1, 4)) for k in range(80)]
    o, cam = Orca(4.6, True, 2.2), camara(33)

    def f(t, dur, T, R):
        mar.mover(T)
        _tumba(r, T, 1.0 if t < R(29) or t >= R(30) else 0.15)
        for c, x, y, q, w in C:
            u = (q + 0.22 * T) % 1
            c.location, c.rotation_euler = (x + 0.3 * math.sin(4 * u + x), y, 4.8 - 4.6 * u), (w * T, 2 * w * T, 0)
        k = _k(t, R(31), 0.7)
        o.nada(T, 0.03, 3)
        o.pon((0.6, -0.7, -3.0 + 3.0 * k), 0.15, 0.55)
    return f


PLANOS["fiesta"] = [(28, 0, (0.4, -5.6, 2.2), (0, 3.4, 0.9), 31), (29, 0, (-3.0, -2.0, 1.6), (-0.6, 3.6, 0.7), 32), (30, 0, (0.0, -7.2, 3.4), (0, 3.4, 0.6), 31),
                    (30, 3.4, (3.0, -1.6, 1.5), (0.6, 3.6, 0.8), 33), (31, 0, (1.4, -6.4, 1.6), (0.6, 2, 0.7), 31)]


def jaula_vacia():
    """La misma jaula, el mismo vecino... y nadie."""
    f0 = jaula()
    import bpy
    e = bpy.context.scene

    def f(t, dur, T, R):
        f0(0.4 + 0.02 * t, 10, T, R)
        for o in e.objects:                                    # el tiburón, fuera de cuadro
            if o.name.startswith("v") and o.parent is None and abs(o.scale.x - 4.4) < 1e-3:
                o.location.x = 40
    return f


PLANOS["jaula_vacia"] = [(32, 0, (0.8, -6.4, 0.7), (0.4, 0, 0.1), 30), (33, 0, (1.8, -3.6, 0.5), (-1.0, 0, 0.35), 33), (33, 3.4, (2.6, -7.0, 1.4), (1.0, 0, 0), 30),
                         (34, 0, (-0.6, -4.6, 0.3), (-1.3, 0, 0.2), 33)]


def trono():
    """El sitio del jefe, vacío. Llega el tiburón cobrizo."""
    agua(lejos=22, fondo=True)
    v = vacio(None, (0, 1.2, -1.9))
    D, R_ = mat((250, 196, 60), 0.2, 0.8, 0.1), mat((190, 40, 56), 0.9)
    caja((0, 0, 0.45), (1.9, 1.4, 0.9), D, v, bisel=0.10)
    caja((0, -0.05, 0.98), (1.5, 1.2, 0.22), R_, v, bisel=0.10)
    caja((0, 0.62, 1.9), (1.8, 0.22, 2.3), D, v, bisel=0.10)
    caja((0, 0.48, 1.85), (1.3, 0.10, 1.7), R_, v, bisel=0.05)
    for x in (-0.85, 0.85):
        caja((x, -0.05, 1.25), (0.26, 1.3, 0.24), D, v, bisel=0.06)
        esfera((x, 0.62, 3.15), 0.17, D, v)
    s, o, B, cam = Tiburon(2.9, (176, 124, 72), (246, 232, 206)), Orca(5.4, True, -2.2), Burbujas(24), camara(33)

    def f(t, dur, T, R):
        B.mover(T)
        k = _k(t, R(36) - 0.3, 1.6)
        s.nada(T, 0.045, 4.5)
        s.pon((5.5 - 5.3 * k, 0.55, 0.1 + 0.05 * math.sin(T)), PI + 0.30 * k, 0.05)
        q = _k(t, R(36) + 3.0, 1.4)
        s.animo(q)
        o.nada(T, 0.04, 2.8)
        o.pon((-9 + 5.4 * q, 3.2, 1.4), 0.05, -0.08)
    return f


PLANOS["trono"] = [(35, 0, (0.6, -5.4, 0.2), (0, 1, -0.3), 32), (36, 0, (1.2, -5.8, 0.6), (0.4, 1, -0.1), 32), (36, 3.0, (-0.2, -6.6, 0.8), (-0.8, 1, 0.3), 31)]


def cadena():
    """Sin nadie que las asuste, las focas pueden acabar con más pescado... o con pingüinos."""
    mar = _superficie()
    caja((-1.8, 4.6, -0.1), (9, 4.0, 0.9), mat((186, 170, 144), 0.95, ruido=0.12), bisel=0.35)
    _isla((7, 14, -1), 1.0)
    N, W, O = mat((28, 30, 40), 0.4, 0.4), mat((250, 250, 250), 0.5, 0.3), mat((255, 160, 50), 0.5)
    pi = []
    for k in range(6):
        v = vacio(None, (-4.6 + 0.85 * k, 4.2 + 0.8 * (k % 2), 0.36))
        esfera((0, 0, 0.42), 0.27, N, v, (0.9, 0.8, 1.5))
        esfera((0, -0.08, 0.38), 0.22, W, v, (0.85, 0.8, 1.45))
        esfera((0, 0, 0.92), 0.19, N, v)
        for x in (-1, 1):
            esfera((0.075 * x, -0.15, 0.96), 0.045, W, v)
            esfera((0.075 * x, -0.19, 0.96), 0.024, N, v)
            esfera((0.27 * x, 0, 0.45), 0.20, N, v, (0.25, 0.6, 1.25), (0, -0.25 * x, 0))
            esfera((0.11 * x, -0.12, 0.03), 0.09, O, v, (1, 1.5, 0.4))
        cono((0, -0.24, 0.90), 0.05, 0.005, 0.14, O, v, (PI / 2, 0, 0), 16)
        pi.append(v)
    ff, S = [Foca(2.0, c) for c in ((120, 94, 76), (140, 110, 86))], mat((120, 170, 210), 0.2, 0.7)
    pp, cam = [pez(S, 1.3) for _ in range(9)], camara(33)

    def f(t, dur, T, R):
        mar.mover(T)
        for i, v in enumerate(pi):
            v.location.z = 0.36 + 0.08 * abs(math.sin(5 * T + i))
            v.rotation_euler = (0, 0.12 * math.sin(5 * T + i), 0.2 * math.sin(T + i))
        for i, s in enumerate(ff):
            x = 2.6 + 1.5 * i + 0.3 * math.sin(T + i) - 1.6 * _k(t, dur * 0.6, 2.0)
            s.nada(T + i, 0.06, 5, 0.2)
            s.pon((x, 1.4 + 1.1 * i, float(mar.z(x, 1.4, T)) - 0.02), PI - 0.35, 0.18)
        for i, p in enumerate(pp):
            q = (0.55 * T + i / 9) % 1
            p.location, p.rotation_euler = (0.2 - 1.6 * q + 0.35 * (i % 3), 0.2 + 0.4 * (i % 3), -0.3 + 1.1 * math.sin(PI * q)), (0, 1.1 * (q - 0.5) * 2, PI)
    return f


PLANOS["cadena"] = [(37, 0, (0.8, -5.6, 1.6), (0.6, 2.4, 0.5), 31), (37, 4.0, (1.6, -2.6, 1.0), (0.8, 1.4, 0.3), 33), (37, 7.0, (-2.2, -1.4, 1.5), (-2.2, 4.4, 0.9), 33)]


def pesca():
    """La pesca también cuenta."""
    mar = _superficie(color=(24, 104, 150))
    b, cam = barco(1.7, (70, 110, 150), (240, 150, 40)), camara(33)
    R_ = mat((222, 226, 214), 0.8)
    red = vacio(None, (-0.6, 1.4, 0.2))
    for k in range(9):
        a = 2 * PI * k / 9
        Tubo([(0.1 * math.cos(a), 0.1 * math.sin(a), 1.5), (0.75 * math.cos(a), 0.75 * math.sin(a), 0.7), (0.45 * math.cos(a), 0.45 * math.sin(a), -0.1), (0, 0, -0.25)], 0.014, R_, red)
    for z, r in ((0.95, 0.58), (0.6, 0.72), (0.25, 0.64), (0.0, 0.40)):
        toro((0, 0, z), r, 0.014, R_, red)
    S = [mat(c, 0.25, 0.7) for c in ((170, 196, 214), (140, 176, 200), (226, 170, 90))]
    rng = random.Random(3)
    for k in range(26):
        p = pez(S[k % 3], 1.25, red, (rng.uniform(-0.4, 0.4), rng.uniform(-0.4, 0.4), rng.uniform(0.05, 0.85)))
        p.rotation_euler = (rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(0, 6))
    cable = Tubo([(0, 0, 0)] * 3, 0.03, mat((60, 64, 74), 0.5))

    def f(t, dur, T, R):
        mar.mover(T)
        _flota(b, mar, 0.6, 5.0, T, 0.05, 0.15)
        z = 0.2 + 1.3 * suave(t / 3.0) + 0.05 * math.sin(1.5 * T)
        red.location, red.rotation_euler = (-0.6, 2.2, z), (0.06 * math.sin(1.6 * T), 0.08 * math.sin(1.2 * T), 0.2 * T)
        cable.poner([(-0.6, 2.2, z + 1.5), (-0.5, 3.4, 4.2), (-0.4, 5.0, 4.4)])
    return f


PLANOS["pesca"] = [(38, 0, (0.8, -6.6, 2.0), (0, 3, 1.3), 31), (38, 3.0, (-2.4, -2.6, 1.6), (-0.5, 2.2, 1.5), 33), (39, 0, (2.8, -5.6, 1.3), (0, 3, 1.2), 32)]


def torre():
    """Quitas una pieza de arriba y se mueve todo lo de abajo."""
    _cuarto((84, 132, 150))
    caja((0, 0.4, 0.45), (4.6, 2.2, 0.9), mat(MADERA, 0.6, 0.3, ruido=0.08), bisel=0.05)
    cs = ((94, 176, 110), (250, 196, 70), (90, 170, 226), (240, 140, 90), (120, 140, 160))
    P = []
    for k in range(5):
        v = vacio(None, (0, 0.4, 1.17 + 0.52 * k))
        w = 2.5 - 0.36 * k
        caja((0, 0, 0), (w, 0.8, 0.48), mat(cs[k], 0.5, 0.4), v, bisel=0.06)
        P.append(v)
    s = Tiburon(0.9)
    s.v.parent = P[4]
    s.nada(0, 0)
    s.pon((0, 0, 0.42), 0.2)
    f_ = Foca(0.8)
    f_.v.parent = P[3]
    f_.nada(0, 0)
    f_.pon((0, -0.46, 0.0), 0.0)
    for k in range(3):
        pez(mat((60, 90, 160), 0.3, 0.6), 0.9, P[2], (-0.5 + 0.5 * k, -0.44, 0))
    m, cam = vecino(), camara(34)

    def f(t, dur, T, R):
        q = _k(t, 1.0, 0.8)
        P[4].location = (2.4 * q, 0.4 - 0.9 * q, 1.17 + 2.08 + 0.35 * math.sin(PI * q))
        c = max(0.0, t - 1.7)
        for k in range(4):
            a = 0.055 * (k + 1) * min(1, c * 1.5) * math.sin(5.5 * c + 0.6 * k)
            P[k].location = (a * 1.6, 0.4, 1.17 + 0.52 * k)
            P[k].rotation_euler = (0, a * 0.8, 0.5 * a)
        m.poner(T, {**pose("pie"), "cd": (0.46, -0.25, 1.4), "md": (0.62, -0.62, 1.6)} if q < 1 else pose("aparta"), (-2.9, 0.4, 0), 0.8, (0.05, 0, 0.1), "recta" if q < 1 else "o", 0.1, 0.04,
                abre=1 + 0.4 * (q >= 1), esc=1.0)
    return f


PLANOS["torre"] = [(40, 0, (0.0, -6.2, 2.6), (-0.3, 0.4, 2.0), 32), (40, 2.2, (1.2, -4.6, 1.9), (0, 0.4, 1.9), 34)]

playa_fin = pensar
PLANOS["playa_fin"] = [(41, 0, (2.8, -5.6, 2.4), (0, 1.6, 0.7), 32), (42, 0, (-2.6, -3.4, 1.7), (-1.1, 0.6, 1.3), 34)]
familia = cria
PLANOS["familia"] = [(43, 0, (0.4, -6.8, 1.0), (0, 0.4, 0.3), 31), (43, 3.2, (1.8, -3.6, 0.1), (0, -0.2, 0.0), 34), (43, 6.4, (-2.8, -5.4, 1.6), (0, 0.2, 0.1), 32)]


def se_va():
    """El tiburón blanco se marcha a tiempo."""
    agua(lejos=24, fondo=True)
    s, o, B, cam = Tiburon(3.8), Orca(5.0, True, 2.2), Burbujas(26), camara(33)

    def f(t, dur, T, R):
        B.mover(T)
        k = _k(t, dur * 0.40, 1.2)
        s.nada(T, 0.05 + 0.02 * k, 4.5 + 4 * k)
        s.pon((0.3 + 0.9 * max(0, t - dur * 0.45) ** 1.6, 0, 0.1), 0.10 - 0.1 * k)
        s.animo(0.7 * k)
        o.nada(T, 0.04, 2.6)
        o.pon((-9.0 + 5.0 * k, 3.4, 1.0), 0.05)
    return f


PLANOS["se_va"] = [(44, 0, (1.0, -5.6, 0.4), (0.2, 0, 0.1), 32), (44, 3.0, (-2.4, -6.4, 1.0), (0.4, 1, 0.3), 30)]


def aleta_final():
    """Una aleta en el mar... y, debajo, quién la persigue."""
    mar = _superficie()
    s, cam = Tiburon(4.4), camara(33)

    def f(t, dur, T, R):
        mar.mover(T)
        x = -4 + 1.2 * t
        s.nada(T, 0.06, 6)
        s.pon((x, 1.2, float(mar.z(x, 1.2, T)) - 0.52), 0.0)
    return f


PLANOS["aleta_final"] = [(45, 0, (0.6, -6.0, 1.1), (-0.6, 2, 0.4), 31), (45, 2.6, (3.8, -4.0, 0.7), (-0.2, 1.4, 0.3), 33)]


def persecucion():
    """Cierre: la orca detrás del tiburón. Deja libre el centro de la imagen para la pantalla final."""
    agua((40, 130, 176), (4, 26, 60), (10, 62, 106), 24)
    s, o, B, cam = Tiburon(2.6), Orca(5.2, True, 2.2), Burbujas(30), camara(31)

    def f(t, dur, T, R):
        B.mover(T)
        x = 0.35 * math.sin(0.8 * T)
        s.nada(T, 0.07, 9)
        s.animo(1)
        s.pon((2.6 + x, 0.4, -1.75 + 0.1 * math.sin(2 * T)), 0.05)
        o.nada(T, 0.05, 3.6)
        o.pon((-2.4 + 0.7 * x, 0.8, -1.55), 0.03)
        o.boca.scale = (1, 1, 1.6 + 0.6 * math.sin(4 * T))
    return f


PLANOS["persecucion"] = [(46, 0, (0.2, -7.6, 0.1), (0.1, 0, -0.1), 31)]

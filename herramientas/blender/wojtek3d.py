"""Escenas 3D del Short «wojtek3d». Cada función monta el decorado y devuelve f(t, dur, T). Sin combates ni heridos."""
import math
import random

from estudio import (Muneco, Oso, Tubo, caja, camara, cielo, cono, esfera, luz, mat, pose, suave, suelo, toro, vacio)

CAQUI = (134, 126, 84)


def _nico(**k):
    return Muneco(gorro="boina", **k)


def _soldado(pelo=(92, 60, 38)):
    return Muneco(gorro="boina", bufanda=False, gafas=False, ropa=CAQUI, cartera=False)


def _luces(calida=True):
    luz("SUN", (-4, -6, 7), 4.2, 0.05, (255, 238, 208) if calida else (240, 242, 250))
    luz("AREA", (3.2, 2.6, 3.6), 260, 2.4, (255, 230, 190), (0, 0, 1.5))
    luz("AREA", (1.0, -5.5, 2.6), 120, 3, (255, 244, 232), (0, 0, 1.6))


def _tienda(p, giro=0.0, e=1.0):
    v = vacio(None, p, (0, 0, giro))
    v.scale = (e, e, e)
    lona = mat((206, 190, 146), 0.95, ruido=0.10)
    for x in (-1, 1):
        caja((0.62 * x, 0, 0.80), (0.05, 2.4, 2.05), lona, v, (0, -0.66 * x, 0), 0.02)
    caja((0, 1.05, 0.55), (1.6, 0.04, 1.1), mat((150, 136, 102), 0.95), v, bisel=0.01)
    Tubo([(0, -1.25, 0), (0, -1.25, 1.66)], 0.035, mat((120, 84, 52), 0.8), v)


def _caja_municion(p, padre=None, giro=0.0, e=1.0):
    v = vacio(padre, p, (0, 0, giro))
    v.scale = (e, e, e)
    M, O = mat((190, 140, 84), 0.8, ruido=0.18), mat((140, 98, 56), 0.85, ruido=0.12)
    caja((0, 0, 0), (0.92, 0.46, 0.46), M, v, bisel=0.02)
    for x in (-0.36, 0.36):
        caja((x, 0, 0), (0.09, 0.50, 0.50), O, v, bisel=0.012)
    for z in (-0.08, 0.08):
        caja((0, -0.232, z), (0.90, 0.006, 0.012), O, v, bisel=0.001)
    return v


def desierto(semilla=3):
    """Campamento en el desierto: dunas, montañas al fondo, tiendas y piedras."""
    cielo((84, 164, 232), (255, 232, 190), 0.85)
    _luces()
    suelo((226, 186, 124), alto=0.7, llano=3.2, semilla=semilla)
    rng = random.Random(semilla)
    for k in range(26):                                       # sierra lejana: lomas anchas y solapadas
        x, y = rng.uniform(-17, 17), rng.uniform(17, 26)
        r = rng.uniform(2.2, 4.4)
        esfera((x, y, -0.4), r, mat(rng.choice(((196, 152, 112), (184, 140, 106), (206, 164, 122))), 0.95, ruido=0.2), None,
               (rng.uniform(1.1, 1.8), 0.8, rng.uniform(0.7, 1.15)), (0, rng.uniform(-0.25, 0.25), 0), 48)
    _tienda((-2.5, 4.4, 0), 0.35)
    _tienda((2.7, 5.2, 0), -0.40, 1.1)
    for k in range(16):
        a, r = rng.uniform(0, math.pi), rng.uniform(2.4, 7)
        esfera((r * math.cos(a), r * math.sin(a), 0.02), rng.uniform(0.08, 0.26), mat((184, 150, 112), 0.95, ruido=0.15), None,
               (1.2, 1, 0.6), (0, 0, a), 24)


def gancho():
    desierto(3)
    o, a, b, n, cam = Oso(gorra=True), _soldado(), _soldado(), _nico(), camara(46)

    def f(t, dur, T):
        o.poner(T, ("abajo", "saluda"), (0.12, 0, 0), 0.0, (0, 0.04 * math.sin(T * 2), 0), "sonrie", 1.0, k=(t + 0.15) / 0.45)
        a.poner(T, pose("pie", "saludo_militar", t / 0.4), (-1.05, 1.35, 0), 0.10, (0, 0, -0.1), "recta", 0.05)
        b.poner(T, pose("pie", "saludo_militar", t / 0.5), (1.22, 1.45, 0), -0.10, (0, 0, 0.1), "recta", 0.05)
        n.poner(T, pose("pie", "aparta", t / 0.5), (-0.98, -0.55, 0), 0.75, (-0.10, 0, 0.15), "o", 0.15, 0.05, 0.6, 1.2, 0.72)
        k = suave(t / max(dur, 0.1))
        cam((0.35 - 0.25 * k, -7.4 + 1.1 * k, 1.75), (0.02, 0, 1.95))
    return f


def cachorro():
    desierto(8)
    o, a, n, cam = Oso(), _soldado(), _nico(), camara(46)

    def f(t, dur, T):
        o.poner(T, "arriba", (0.10, -0.55, 0.10 * abs(math.sin(T * 5))), 0.12 * math.sin(T * 2.2), (-0.10, 0.10 * math.sin(T * 3), 0),
                "sonrie", 0.50, k=0.5 + 0.5 * math.sin(T * 5), cabezon=1.22)
        n.poner(T, pose("pie", "alto", t / 0.5), (-0.88, 0.10, 0), 0.50, (0.18, 0, 0.05), "sonrie", 0.12, 0.03, 0.5, 1.15)
        a.poner(T, pose("pie", "saluda", (t - 0.3) / 0.4), (0.95, 0.35, 0), -0.40, (0.14, 0, 0), "sonrie", 0.1, 0.03)
        k = suave(t / max(dur, 0.1))
        cam((-0.4 + 0.7 * k, -7.2 + 0.8 * k, 1.60), (0, 0, 1.82))
    return f


def huerfano():
    """El osezno, solo entre las dunas; al fondo llegan los soldados."""
    desierto(8)
    o, a, b, n, cam = Oso(), _soldado(), _soldado((60, 40, 28)), _nico(), camara(40)

    def f(t, dur, T):
        k = min(1.0, t / max(dur, 0.1))
        o.poner(T, "abajo", (0.0, -1.5, 0), 0.25 * math.sin(T * 1.6), (0.05, 0.10 * math.sin(T * 2.2), 0.5 * math.sin(T * 1.6)), "o",
                0.42, cabezon=1.28)
        for q, x, y, g in ((n, -0.75, 0.0, 0.25), (a, 0.75, 0.5, -0.25), (b, 0.0, 1.3, 0.0)):
            p = pose("pie", "saluda" if q is b else "alto", (k - 0.6) / 0.2)
            z = math.sin(T * 9 + x) * (1 - suave((k - 0.62) / 0.08))
            p["pi"], p["pd"] = (-0.18, 0.18 * z, 0.07 + 0.05 * max(0, z)), (0.18, -0.18 * z, 0.07 + 0.05 * max(0, -z))
            q.poner(T, p, (x * (1 + 0.5 * (1 - k)), y + 4.5 * (1 - suave(k / 0.65)), 0), g, (0.22 * suave((k - 0.5) / 0.2), 0, 0),
                    "o" if k < 0.8 else "sonrie", 0.12, 0.04, *((0.6, 1.2) if q is n else ()))
        cam((0.3 - 0.3 * k, -5.6, 0.95), (0, 0, 1.15))
    return f


def papeles():
    """La mesa de alistamiento: el oficial dice que no y el oso espera con cara de pena."""
    _oficina()
    M, O = mat((168, 116, 68), 0.7, 0.1, ruido=0.18), mat((120, 80, 46), 0.8)
    caja((0, -0.62, 0.92), (2.5, 0.75, 0.09), M, bisel=0.02)
    for x in (-1.1, 1.1):
        caja((x, -0.62, 0.45), (0.10, 0.60, 0.88), O, bisel=0.02)
    rng = random.Random(3)
    for x, h in ((-0.95, 9), (0.95, 14), (0.55, 6)):          # montones de papeles
        for k in range(h):
            caja((x, -0.62, 0.975 + 0.022 * k), (0.34, 0.44, 0.018), mat(rng.choice(((250, 244, 226), (238, 226, 198))), 0.9), None,
                 (0, 0, rng.uniform(-0.12, 0.12)), 0.003)
    s, o, n, cam = _soldado((60, 40, 28)), Oso(), _nico(), camara(44)

    def f(t, dur, T):
        niega = 0.35 * math.sin(T * 8) * suave((t - 0.5) / 0.3)
        s.poner(T, pose("pie", "alto", (t - 0.4) / 0.3), (-0.62, 0.15, 0), 0.30, (0.05, 0, niega), "recta", -0.35, -0.02)
        o.poner(T, "abajo", (0.66, 0.35, 0), -0.25, (0.16, 0.12, 0.10 * math.sin(T * 1.5)), "o", 0.92)
        n.poner(T, pose("pie", "arriba", (t - 1.0) / 0.4), (-1.30, 1.3, 0), 0.4, (0, 0, 0), "triste", 0.35, 0.05, 0.3, 1.1)
        cam((0.3, -7.2 + 0.2 * t, 2.1), (0, 0, 1.9))
    return f


def barco():
    cielo((80, 160, 226), (220, 238, 248), 0.9)
    _luces()
    mar = mat((30, 116, 170), 0.12, 0.6).copy()
    nn, ll = mar.node_tree.nodes, mar.node_tree.links
    ola, rel = nn.new("ShaderNodeTexNoise"), nn.new("ShaderNodeBump")
    ola.inputs["Scale"].default_value = 40
    rel.inputs["Strength"].default_value = 0.3
    ll.new(ola.outputs["Fac"], rel.inputs["Height"])
    ll.new(rel.outputs[0], nn["Principled BSDF"].inputs["Normal"])
    caja((0, 32, -0.9), (120, 60, 0.4), mar, bisel=0.01)
    caja((0, -4, -0.25), (30, 12, 0.5), mat((178, 160, 134), 0.95, ruido=0.12), bisel=0.05)     # muelle
    for x in (-2.1, 2.1):
        cono((x, 1.5, 0.22), 0.16, 0.13, 0.44, mat((58, 58, 64), 0.5, 0.2))
        esfera((x, 1.5, 0.46), 0.19, mat((58, 58, 64), 0.5, 0.2), None, (1, 1, 0.5))
    v = vacio(None, (1.6, 9, 0))
    G, W, Rj = mat((116, 128, 142), 0.6, ruido=0.06), mat((238, 240, 242), 0.5, 0.2), mat((206, 52, 44), 0.5, 0.3)
    caja((0, 0, 0.55), (8.6, 2.6, 2.3), G, v, bisel=0.35)
    caja((0, 0, 1.74), (8.8, 2.7, 0.10), W, v, bisel=0.04)
    caja((0.8, 0, 2.45), (4.2, 1.9, 1.35), W, v, bisel=0.10)
    caja((0.6, 0, 3.45), (2.4, 1.6, 0.75), W, v, bisel=0.10)
    for x in (0.1, 1.4):
        cono((x, 0, 4.45), 0.34, 0.30, 1.4, Rj, v)
        cono((x, 0, 5.05), 0.35, 0.35, 0.20, mat((40, 40, 46), 0.6), v)
    for k in range(5):
        esfera((-0.85 + 0.82 * k, -0.94, 2.50), 0.17, mat((90, 150, 190), 0.1, 0.8), v, (1, 0.25, 1))
    o, n, s, cam = Oso(), _nico(), _soldado(), camara(46)

    def f(t, dur, T):
        v.location.z = 0.06 * math.sin(T * 1.6)
        v.rotation_euler = (0.010 * math.sin(T * 1.3), 0.008 * math.sin(T * 1.1), 0.12)
        q = t > dur * 0.5
        o.poner(T, "abajo", (0.62, -0.10, 0), -0.20, (0.05, 0.10 * suave((t - dur * 0.5) / 0.4), 0.18 * math.sin(T * 1.1)), "o" if q else "sonrie", 0.92)
        n.poner(T, pose("pie", "aparta", (t - dur * 0.45) / 0.4), (-0.80, -0.10, 0), 0.42, (0, 0, 0.10), "triste" if q else "sonrie",
                0.35 if q else 0.1, 0.03, 0.8, 1.1)
        s.poner(T, pose("pie"), (-1.75, 1.6, 0), 0.3, (0, 0, 0), "recta")
        k = suave(t / max(dur, 0.1))
        cam((-0.5 + 0.8 * k, -7.6 + 0.4 * k, 1.85), (0, 0, 2.05))
    return f


def _oficina():
    cielo((150, 140, 120), (236, 220, 190), 0.55)
    luz("AREA", (-2.5, -3.5, 4.5), 330, 2.5, (255, 236, 205), (0, 0, 1.2))
    luz("AREA", (2.8, 1.2, 3.6), 180, 1.6, (255, 214, 160), (0, 0, 1.5))
    luz("AREA", (0.5, -5.5, 2.2), 90, 3, (255, 246, 236), (0, 0, 1.6))
    caja((0, 0, -0.1), (16, 16, 0.2), mat((150, 112, 76), 0.8, ruido=0.18))
    lona = mat((214, 198, 154), 0.95, ruido=0.10)
    for x in range(-6, 7):                                    # pared de lona con pliegues
        cono((x * 0.62, 3.0, 2.6), 0.36, 0.36, 5.4, lona, seg=32)
    M, P = mat((120, 82, 50), 0.8, ruido=0.15), mat((232, 212, 168), 0.9, ruido=0.08)
    caja((-0.05, 2.45, 3.05), (2.3, 0.06, 1.4), M, bisel=0.03)
    caja((-0.05, 2.41, 3.05), (2.1, 0.04, 1.2), P, bisel=0.01)          # mapa inventado
    for x, z, r in ((-0.6, 3.15, 0.26), (0.1, 2.90, 0.34), (0.55, 3.25, 0.20)):
        esfera((x, 2.385, z), r, mat((140, 170, 110), 0.9), None, (1.2, 0.03, 0.8))


def alistado():
    _oficina()
    M, O = mat((168, 116, 68), 0.7, 0.1, ruido=0.18), mat((120, 80, 46), 0.8)
    caja((0, -0.62, 0.92), (2.5, 0.75, 0.09), M, bisel=0.02)
    for x in (-1.1, 1.1):
        caja((x, -0.62, 0.45), (0.10, 0.60, 0.88), O, bisel=0.02)
    caja((0.15, -0.72, 0.975), (0.52, 0.40, 0.012), mat((250, 244, 226), 0.9), None, (0, 0, 0.08), 0.002)
    sello = vacio()
    cono((0, 0, 0.05), 0.10, 0.10, 0.08, mat((70, 44, 30), 0.6), sello)
    cono((0, 0, 0.17), 0.035, 0.05, 0.18, mat((190, 60, 46), 0.4, 0.5), sello)
    marca = caja((0.20, -0.74, 0.984), (0.24, 0.12, 0.004), mat((40, 150, 80), 0.7), None, (0, 0, 0.2), 0.001)
    o, n, cam = Oso(gorra=True), _nico(), camara(46)

    def f(t, dur, T):
        g = suave((t - 0.55) / 0.35) - suave((t - 1.15) / 0.4)         # baja el sello y lo levanta
        o.poner(T, ("abajo", "saluda"), (0.66, 0.12, 0), -0.18, (0.10 - 0.10 * suave((t - 1) / 0.3), 0, 0), "sonrie", 0.96, k=(t - 1.15) / 0.35)
        p = pose("pie", "lee", 1)
        mano = (0.52 - 0.02 * g, -0.72, 1.50 - 0.30 * g)
        p["cd"], p["md"] = (0.50, -0.25, 1.30), mano
        n.poner(T, p, (-0.72, 0.02, 0), 0.10, (0.22, 0, 0.15), "sonrie", 0.05, 0.02, 0.2, 1.05)
        sello.location = (-0.17, -0.70, 1.26 - 0.29 * g)
        marca.hide_render = t < 0.9
        k = suave(t / max(dur, 0.1))
        cam((0.4 - 0.5 * k, -7.0 + 0.5 * k, 2.15), (0, 0, 1.92))
    return f


def numero():
    _oficina()
    o, n, cam = Oso(gorra=True), _nico(), camara(48)
    c = vacio(o.raiz)                                          # la cartilla, en las zarpas
    caja((0, 0, 0), (0.92, 0.05, 0.64), mat((116, 124, 78), 0.8, ruido=0.06), c, bisel=0.02)
    caja((0, -0.026, 0), (0.84, 0.02, 0.56), mat((250, 242, 220), 0.9), c, bisel=0.006)
    caja((-0.24, -0.040, 0.02), (0.28, 0.01, 0.38), mat((150, 196, 220), 0.8), c, bisel=0.003)
    P, H, N = mat((136, 86, 50), 0.9), mat((214, 170, 122), 0.9), mat((24, 22, 24), 0.4)
    esfera((-0.24, -0.050, 0.02), 0.105, P, c, (1, 0.15, 1))
    for x in (-1, 1):
        esfera((-0.24 + 0.08 * x, -0.048, 0.105), 0.040, P, c, (1, 0.2, 1))
        esfera((-0.24 + 0.04 * x, -0.066, 0.045), 0.013, N, c, (1, 0.3, 1))
    esfera((-0.24, -0.062, -0.02), 0.050, H, c, (1, 0.2, 0.8))
    esfera((-0.24, -0.074, -0.005), 0.016, N, c, (1.2, 0.3, 0.8))
    for k in range(4):
        caja((0.18, -0.040, 0.17 - 0.11 * k), (0.40 - 0.06 * (k % 2), 0.008, 0.030), mat((120, 112, 96), 0.9), c, bisel=0.002)

    def f(t, dur, T):
        s = suave((t + 0.1) / 0.4)
        o.poner(T, "carga", (0.10, 0, 0), 0.0, (0.06, 0.05 * math.sin(T * 2.4), 0), "sonrie", 1.0, k=s)
        c.location, c.rotation_euler = (0, -0.92, 0.80 + 0.32 * s), (-0.10, 0.02 * math.sin(T * 2), 0)
        n.poner(T, pose("pie", "arriba", (t - 0.5) / 0.4), (-1.02, 0.55, 0), 0.35, (0, 0, 0.1), "sonrie", 0.12, 0.04, 0.4, 1.1, 0.80)
        k = suave(t / max(dur, 0.1))
        cam((0.2 * (1 - k), -6.4 + 0.9 * k, 1.75), (0, 0, 1.85))
    return f


def italia(ruinas=True):
    """Italia, 1944: monte verde con piedras y cipreses. La abadía de Montecassino, en ruinas: la bombardearon en febrero
    de 1944 y los polacos combatieron allí en mayo."""
    cielo((140, 160, 184), (232, 226, 210), 0.8)
    _luces(False)
    suelo((132, 142, 88), alto=0.8, llano=3.4, semilla=5)
    rng = random.Random(6)
    R = mat((150, 146, 134), 0.95, ruido=0.2)
    cono((1.5, 19, 1.9), 9.5, 2.2, 5.0, mat((122, 130, 92), 0.95, ruido=0.25), seg=14)
    if ruinas:
        W, W2 = mat((196, 184, 160), 0.95, ruido=0.18), mat((160, 150, 132), 0.95, ruido=0.2)
        hueco = mat((84, 78, 70), 0.95)
        for x, h, w in ((-0.75, 0.95, 0.42), (-0.30, 0.45, 0.45), (0.18, 1.45, 0.40), (0.62, 0.70, 0.44), (1.10, 0.30, 0.48),
                        (1.62, 0.62, 0.42), (2.05, 1.10, 0.38), (2.48, 0.40, 0.46), (2.95, 0.85, 0.40), (3.40, 0.35, 0.42)):
            caja((x + 0.1, 18.4, 4.25 + h / 2), (w, 0.5, h), W, None, (0, rng.uniform(-0.07, 0.07), rng.uniform(-0.1, 0.1)), 0.03)
            if h > 0.6:
                caja((x + 0.1, 18.14, 4.25 + h * 0.55), (0.13, 0.04, 0.28), hueco, bisel=0.01)
        for k in range(46):                                   # escombros
            x = rng.uniform(-1.1, 3.9)
            caja((x, rng.uniform(17.4, 18.3), 4.20 + rng.uniform(-0.05, 0.22)), [rng.uniform(0.12, 0.34) for _ in range(3)],
                 rng.choice((W, W2)), None, [rng.uniform(0, 3) for _ in range(3)], 0.02)
    for k in range(26):
        a, r = rng.uniform(0, math.pi), rng.uniform(2.6, 8)
        esfera((r * math.cos(a), r * math.sin(a), 0.03), rng.uniform(0.10, 0.36), R, None, (1.2, 1, 0.7), (0, 0, a), 24)
    for k in range(7):                                        # cipreses
        x, y = rng.uniform(-6, 6), rng.uniform(6, 11)
        esfera((x, y, 1.5), 0.5, mat((52, 92, 58), 0.9, ruido=0.2), None, (0.75, 0.75, 3.0))


def cajas():
    italia()
    for x, z, g in ((1.62, 0.24, 0.1), (1.58, 0.72, -0.06), (1.64, 1.20, 0.12)):
        _caja_municion((x, 0.75, z), None, g)
    o, n, cam = Oso(gorra=True), _nico(), camara(46)
    _c = _caja_municion((0, 0, 0), o.raiz)

    def f(t, dur, T):
        k = min(1.0, t / max(dur, 0.1))
        o.poner(T, "carga", (-0.60 + 0.52 * k, -0.55 + 0.05 * k, 0.03 * abs(math.sin(T * 7))), 0.42, (0.05, 0, 0), "sonrie", 0.98, paso=1.0)
        _c.location, _c.rotation_euler = (0, -0.84, 1.20 + 0.02 * math.sin(T * 14)), (0, 0.03 * math.sin(T * 7), 0)
        n.poner(T, pose("pie", "alto", (t - 0.3) / 0.4), (-1.15, 1.15, 0), 0.45, (0, 0, 0.05), "o", 0.15, 0.05, 0.6, 1.2)
        cam((-0.45 + 0.55 * k, -7.5 + 0.3 * k, 1.60), (0.0, 0, 2.00))
    return f


def cabo():
    italia(False)
    _tienda((-2.5, 4.4, 0), 0.35)
    o, n, a, cam = Oso(gorra=True, galones=True), _nico(), _soldado(), camara(46)
    rng = random.Random(9)
    col = [mat(c, 0.6, emision=0.2) for c in ((255, 206, 60), (226, 60, 48), (90, 190, 240), (250, 249, 245))]
    conf = [(caja((0, 0, 0), (0.09, 0.012, 0.06), rng.choice(col), bisel=0.002), rng.uniform(-1.8, 1.8), rng.uniform(-1.4, 1.2),
             rng.uniform(0, 5), rng.uniform(0, 6.3), rng.uniform(0.8, 1.4)) for _ in range(70)]

    def f(t, dur, T):
        g = suave((t - 0.6) / 0.25)
        salto = 1 + 0.35 * math.sin(math.pi * max(0.0, min(1.0, (t - 0.6) / 0.35)))
        o.poner(T, ("abajo", "saluda"), (0.10, -0.1, 0), 0.10, (-0.04, 0.05 * math.sin(T * 3), 0), "sonrie", 1.0, k=(t - 0.1) / 0.4, galones=g * salto)
        n.poner(T, pose("pie", "arriba", (t - 0.5) / 0.3), (-1.02, 0.45, 0.10 * abs(math.sin(T * 6)) * g), 0.35, (-0.05, 0, 0.1), "sonrie", 0.12, 0.05, 0.7, 1.15, 0.85)
        a.poner(T, pose("pie", "saludo_militar", t / 0.4), (1.15, 1.0, 0), -0.25, (0, 0, 0.05), "sonrie", 0.05)
        for c, x, y, z0, fa, v in conf:
            c.location = (x + 0.2 * math.sin(T * 2 + fa), y, (z0 - v * t * 1.3) % 5 + 0.05)
            c.rotation_euler = (T * 4 + fa, T * 3 + fa, fa)
            c.hide_render = t < 0.6
        k = suave(t / max(dur, 0.1))
        cam((-0.45 + 0.35 * k, -7.2 + 1.0 * k, 1.65), (0, 0, 1.98))
    return f


def insignia():
    cielo((96, 108, 72), (188, 192, 146), 0.7)
    _luces()
    suelo((104, 112, 74), alto=0.3)
    v = vacio(None, (0.30, 0.6, 2.05))
    G, Cr, Rj = mat((222, 176, 70), 0.3, 0.7), mat((244, 234, 206), 0.6, 0.2, ruido=0.04), mat((206, 44, 38), 0.45, 0.4)
    cono((0, 0.10, 0), 1.24, 1.24, 0.16, G, v, (math.pi / 2, 0, 0), 96)
    cono((0, 0.00, 0), 1.14, 1.14, 0.10, Cr, v, (math.pi / 2, 0, 0), 96)
    toro((0, -0.05, 0), 1.08, 0.055, Rj, v, (math.pi / 2, 0, 0))
    toro((0, 0.02, 0), 1.22, 0.075, G, v, (math.pi / 2, 0, 0))
    o = Oso()                                                  # dibujo propio, no copia del emblema real
    o.raiz.parent = v
    p = vacio(o.raiz)
    L, A = mat((214, 164, 62), 0.25, 0.7), mat((120, 126, 134), 0.3, 0.6)
    cono((-0.10, 0, 0), 0.17, 0.17, 0.85, L, p, (0, math.pi / 2, 0), 48)
    cono((0.52, 0, 0), 0.165, 0.02, 0.42, A, p, (0, math.pi / 2, 0), 48)
    n, cam = _nico(), camara(46)

    def f(t, dur, T):
        s = suave(t / 0.45)
        v.scale = (0.05 + 0.95 * s,) * 3
        v.rotation_euler = (0, 0, 0.22 * math.sin(T * 1.5) + 6.28 * (1 - s))
        o.poner(T, "carga", (0, -0.42, -0.92), 0, (0, 0, 0), "sonrie", 0.70)
        p.location, p.rotation_euler = (0, -0.90, 1.16), (0, -0.22, 0)
        n.poner(T, pose("pie", "saluda", (t - 0.3) / 0.4), (-1.02, -0.75, 0), 0.55, (-0.10, 0, 0.10), "sonrie", 0.12, 0.04, 0.5, 1.15, 0.68)
        k = suave(t / max(dur, 0.1))
        cam((0.25 - 0.3 * k, -7.2 + 0.6 * k, 1.75), (0.05, 0, 1.95))
    return f


# (desde, cámara, hacia, lente): cada escena cambia de plano cada 1-2 segundos
PLANOS = {
    "gancho": [(0.27, (-1.6, -4.8, 0.9), (0.1, 0, 1.75), 55), (0.52, (1.5, -4.2, 2.4), (0.15, 0, 2.0), 62),
               (0.78, (0.2, -5.6, 1.4), (0.1, 0, 1.95), 60)],
    "huerfano": [(0.42, (0.7, -3.9, 0.55), (0, -1.5, 0.72), 58), (0.70, (-0.3, -6.8, 2.3), (0, -0.2, 1.05), 44)],
    "cachorro": [(0.55, (0.8, -4.0, 1.1), (0.10, -0.55, 1.0), 62)],
    "barco": [(0.55, (1.7, -5.4, 2.4), (0.1, 0, 1.75), 52)],
    "papeles": [(0.30, (-0.1, -4.6, 1.9), (-0.6, 0.1, 1.95), 58), (0.62, (1.3, -4.4, 1.7), (0.66, 0.3, 1.75), 58)],
    "alistado": [(0.18, (0.35, -3.1, 2.2), (0.0, -0.70, 1.10), 48), (0.55, (1.5, -5.0, 1.7), (0.5, 0, 1.85), 56)],
    "numero": [(0.48, (0.35, -3.5, 1.45), (0.0, -0.92, 1.15), 45)],
    "cajas": [(0.28, (1.9, -5.4, 0.8), (-0.35, -0.5, 1.6), 46), (0.52, (-1.3, -4.6, 1.7), (-0.10, -0.6, 1.6), 48),
              (0.76, (0.9, -7.4, 2.6), (0.1, 0, 1.75), 48)],
    "cabo": [(0.50, (-1.3, -4.0, 1.5), (-0.12, -0.2, 1.72), 48)],
    "insignia": [(0.38, (-1.4, -5.2, 1.5), (-0.1, 0, 1.95), 50), (0.70, (0.7, -6.6, 2.3), (0.05, 0, 1.9), 48)],
}


def miniatura():
    """Fotograma único para la miniatura: el oso cuadrado, con boina, y Nico alucinando."""
    desierto(3)
    o, n, cam = Oso(gorra=True), _nico(), camara(50)

    def f(t, dur, T):
        o.poner(0.6, ("abajo", "saluda"), (0.24, 0, 0), 0.05, (0, 0.05, 0), "sonrie", 1.05)
        n.poner(0.6, pose("aparta"), (-0.66, -0.80, 0), 0.60, (-0.10, 0, 0.12), "o", 0.18, 0.07, 0.6, 1.35, 0.62)
        cam((0.1, -6.3, 1.55), (0.0, 0, 1.95))
    return f

"""Escenas 3D del Short «globos3d»: Larry Walters y su silla con 42 globos (California, 1982). Nico hace de Larry."""
import math
import random

from estudio import Muneco, Tubo, caja, camara, cielo, cono, esfera, luz, mat, pose, suave, suelo, toro, vacio
from pqo3d import arbol

COLORES = ((236, 60, 56), (250, 200, 50), (60, 150, 230), (90, 190, 96), (250, 250, 246), (244, 130, 50))


def _nube(p, e=1.0, rng=random):
    v = vacio(None, p)
    m = mat((255, 255, 255), 1.0, emision=0.22)
    for dx, dz, r in ((-1.1, -0.05, 0.50), (-0.45, 0.18, 0.75), (0.35, 0.10, 0.68), (1.05, -0.08, 0.48), (0.0, -0.15, 0.6)):
        esfera((dx * e, rng.uniform(-0.2, 0.2), dz * e), r * e, m, v, (1, 0.8, 0.75), seg=32)
    return v


def _alto():
    """Cielo abierto, con nubes a varias distancias. Devuelve las nubes para moverlas."""
    cielo((36, 112, 214), (170, 214, 246), 0.85)
    luz("SUN", (-5, -7, 8), 4.4, 0.05, (255, 244, 220))
    luz("AREA", (4, -6, 3), 320, 3, (255, 240, 220), (0, 0, 2))
    rng = random.Random(4)
    return [(_nube((x, y, z), e, rng), z) for x, y, z, e in (
        (-3.2, 7, 6.0, 1.3), (3.4, 9, 3.2, 1.5), (-3.8, 10, 0.6, 1.6), (2.6, 6, 8.4, 1.1), (4.2, 12, 11.0, 1.8), (-1.4, 14, 9.6, 1.5), (0.6, 11, -2.2, 1.7))]


def _silla(padre):
    A, V, W = mat((206, 210, 216), 0.25, 0.6), mat((50, 160, 96), 0.7), mat((248, 248, 244), 0.7)
    v = vacio(padre)
    for x in (-0.36, 0.36):
        Tubo([(x, -0.42, 0.02), (x, 0.0, 0.16), (x, 0.40, 0.30), (x, 0.62, 1.12)], 0.030, A, v)
        Tubo([(x, 0.42, 0.02), (x, 0.0, 0.16), (x, -0.40, 0.30)], 0.030, A, v)
        Tubo([(x, -0.40, 0.30), (x, -0.36, 0.56), (x, 0.44, 0.58)], 0.034, A, v)
    for z, y in ((0.02, -0.42), (0.02, 0.42), (0.30, -0.40), (1.12, 0.62)):
        Tubo([(-0.36, y, z), (0, y, z), (0.36, y, z)], 0.028, A, v)
    for k in range(6):
        caja((0, -0.33 + 0.135 * k, 0.315), (0.70, 0.115, 0.022), V if k % 2 else W, v, bisel=0.006)
        q = (k + 0.5) / 6
        caja((0, 0.42 + 0.19 * q, 0.34 + 0.76 * q), (0.70, 0.022, 0.110), W if k % 2 else V, v, (-0.25, 0, 0), 0.006)
    return v


def _larry(n=42, arriba=4.15, radio=1.45):
    """Silla, Nico sentado y racimo de n globos. Todo cuelga de un mismo vacío."""
    v = vacio()
    _silla(v)
    m = Muneco(cartera=False)
    m.raiz.parent = v
    C, G = mat((236, 236, 236), 0.8), []
    racimo = vacio(v, (0, 0.15, arriba))
    for k in range(n):
        z = 1 - 2 * (k + 0.5) / n
        a, r = k * 2.39996, radio * (0.62 if k % 3 == 0 else 1.0)
        q = math.sqrt(1 - z * z)
        p = (r * q * math.cos(a), r * 0.85 * q * math.sin(a), r * 0.92 * z)
        g = vacio(racimo, p)
        M = mat(COLORES[k % 6], 0.16, 0.9)
        esfera((0, 0, 0), 0.37, M, g, (0.94, 0.94, 1.10), seg=40)
        cono((0, 0, -0.42), 0.055, 0.02, 0.07, M, g, seg=12)
        G.append(g)
        if k % 2 == 0:
            Tubo([(p[0], p[1], p[2] - 0.42), (p[0] * 0.45, p[1] * 0.45, -1.7), ((0.34 if k % 4 else -0.34), 0.34 if k % 8 < 4 else 0.10, -arriba + 0.6)], 0.007, C, racimo)
    return v, m, racimo, G


def _mece(v, racimo, T, base, e=1.0):
    v.location = (base[0] + 0.06 * math.sin(T * 1.3), base[1], base[2] + 0.08 * math.sin(T * 1.7))
    v.rotation_euler = (0.03 * math.sin(T * 1.1), 0.05 * math.sin(T * 1.5), 0.08 * math.sin(T * 0.8))
    v.scale = (e, e, e)
    racimo.rotation_euler = (0.03 * math.sin(T * 1.9), 0.04 * math.sin(T * 1.6), 0.10 * math.sin(T * 0.7))


def _barrio(noche=False):
    f, _ = cielo((70, 156, 232), (214, 236, 248), 0.85)
    s = luz("SUN", (-5, -7, 8), 4.4, 0.05, (255, 240, 210))
    a = luz("AREA", (3.5, -5, 3.5), 240, 3, (255, 238, 214), (0, 0, 1.5))
    suelo((112, 178, 92), alto=0.25, llano=6.0, semilla=4)
    W, T1 = mat((250, 246, 236), 0.8), mat((176, 74, 56), 0.85, ruido=0.12)
    luces = []
    for x, y, c, g in ((-4.0, 9.5, (246, 206, 140), 0.12), (4.1, 10.5, (150, 196, 214), -0.14), (0.2, 15, (240, 160, 130), 0)):
        v = vacio(None, (x, y, 0), (0, 0, g))
        caja((0, 0, 1.25), (4.4, 3.4, 2.5), mat(c, 0.9, ruido=0.05), v, bisel=0.04)
        cono((0, 0, 3.15), 3.35, 0.05, 1.5, T1, v, (0, 0, math.pi / 4), 4)
        caja((0, -1.72, 0.95), (0.85, 0.08, 1.8), mat((112, 70, 46), 0.6, 0.2), v, bisel=0.02)
        for q in (-1.4, 1.4):
            caja((q, -1.71, 1.5), (1.05, 0.08, 1.0), W, v, bisel=0.02)
            vid = mat((255, 222, 140) if noche else (110, 172, 214), 0.15, 0.7, emision=1.5 if noche else 0.0)
            luces.append(caja((q, -1.75, 1.5), (0.86, 0.08, 0.82), vid, v, bisel=0.01))
    for k in range(23):                                       # valla blanca
        caja((-6.6 + 0.6 * k, 6.2, 0.45), (0.34, 0.06, 0.9), W, bisel=0.03)
    for z in (0.3, 0.65):
        caja((0, 6.25, z), (13.6, 0.05, 0.09), W, bisel=0.01)
    arbol((-2.0, 12.0, 0), (0, 0, 0), 1.5, False, 3)
    arbol((2.1, 13.0, 0), (0, 0, 1), 1.4, False, 8)
    return f, s, a, luces


def _padres(o):
    r = []
    while o.parent:
        o = o.parent
        r.append(o)
    return r


def miniatura():
    """Fotograma único para la miniatura: Larry alucinado, los globos y el avión detrás."""
    _alto()
    v, m, r, G = _larry(42, 3.55)
    a = vacio(None, (1.9, 6.5, 2.0), (0, -0.10, 0.25))
    W, Z = mat((248, 250, 252), 0.25, 0.8), mat((40, 96, 190), 0.3, 0.7)
    cono((0, 0, 0), 0.8, 0.8, 5.0, W, a, (0, math.pi / 2, 0), 64)
    esfera((-2.5, 0, 0), 0.8, W, a, (1.45, 1, 1), seg=64)
    caja((0, -0.80, -0.25), (5.0, 0.06, 0.12), Z, a, bisel=0.02)
    for k in range(6):
        esfera((-1.6 + 0.6 * k, -0.76, 0.2), 0.15, mat((90, 150, 200), 0.08, 0.9), a, (0.8, 0.35, 1.1))
    cam = camara(44)

    def f(t, dur, T):
        _mece(v, r, 0.6, (0, 0, 0))
        p = pose("sentado")
        p.update({j: pose("arriba")[j] for j in ()})
        p["ci"], p["mi"], p["cd"], p["md"] = (-0.50, -0.10, 1.10), (-0.66, -0.20, 1.55), (0.50, -0.10, 1.10), (0.66, -0.20, 1.55)
        m.poner(0.6, p, (0, 0.05, 0), 0.05, (0.05, 0.08, 0.08), "o", 0.2, 0.06, 1.0, 1.4)
        cam((0.4, -6.3, 1.0), (0.05, 0, 2.05))
    return f


def gancho():
    N = _alto()
    v, m, r, G = _larry()
    cam = camara(48)

    def f(t, dur, T):
        for o, z in N:
            o.location.z = z - 0.55 * T
        _mece(v, r, T, (0, 0, 0))
        q = t > dur * 0.62
        m.poner(T, pose("sentado", "arriba" if not q else "sentado", 0), (0, 0.05, 0.0), 0.0, (-0.10, 0, 0.25 * math.sin(T * 1.6)), "o" if q else "sonrie",
                0.25 if q else 0.1, 0.05, 1.0, 1.35 if q else 1.05)
        k = suave(t / max(dur, 0.1))
        cam((0.6 - 0.4 * k, -10.8 + 1.0 * k, 1.6), (0, 0, 2.75))
    return f


def sueno():
    """Larry, camionero, mira al cielo con un globo en la mano; detrás, su camión."""
    _barrio()
    c = vacio(None, (1.55, 3.6, 0), (0, 0, -0.42))
    R, W, N, V = mat((214, 52, 46), 0.3, 0.8), mat((244, 244, 240), 0.5, 0.3), mat((28, 28, 32), 0.7), mat((110, 170, 210), 0.1, 0.9)
    caja((0, 1.7, 1.75), (1.9, 3.6, 2.3), W, c, bisel=0.06)
    caja((0, -0.95, 1.30), (1.8, 1.35, 1.75), R, c, bisel=0.18)
    caja((0, -1.75, 0.85), (1.65, 0.7, 0.85), R, c, bisel=0.14)
    caja((0, -1.60, 1.72), (1.45, 0.12, 0.62), V, c, (-0.12, 0, 0), 0.05)
    caja((0, -2.10, 0.80), (1.05, 0.06, 0.50), mat((206, 210, 216), 0.2, 0.7), c, bisel=0.02)
    for x in (-0.66, 0.66):
        esfera((x, -2.08, 0.85), 0.14, mat((255, 246, 206), 0.2, 0.8, 0.8), c, (1, 0.5, 1))
    for y in (-1.45, 0.9, 2.6):
        for x in (-0.88, 0.88):
            cono((x, y, 0.42), 0.42, 0.42, 0.28, N, c, (0, math.pi / 2, 0), 40)
            cono((x * 1.12, y, 0.42), 0.22, 0.22, 0.12, W, c, (0, math.pi / 2, 0), 32)
    m, cam = Muneco(cartera=False), camara(44)
    g = vacio()
    M = mat(COLORES[0], 0.16, 0.9)
    esfera((0, 0, 0), 0.36, M, g, (0.94, 0.94, 1.12), seg=40)
    hilo = Tubo([(0, 0, 0)] * 3, 0.008, mat((240, 240, 240), 0.8))

    def f(t, dur, T):
        p = pose("saluda")
        m.poner(T, p, (-0.60, 0, 0), 0.25, (-0.34, 0, 0.12 * math.sin(T * 1.2)), "sonrie", 0.22, 0.05, 0.5, 1.15)
        g.location = (-0.02 + 0.08 * math.sin(T * 1.4), -0.05, 3.15 + 0.05 * math.sin(T * 2))
        a, b = (0.10, 0.08, 2.10), tuple(g.location)
        hilo.poner([a, ((a[0] + b[0]) / 2 + 0.04, 0, (a[2] + b[2]) / 2), (b[0], b[1], b[2] - 0.38)])
        k = suave(t / max(dur, 0.1))
        cam((0.5 - 0.3 * k, -7.6 + 0.3 * k, 1.5), (0.1, 0, 1.95))
    return f


def plan():
    """La silla, atada al suelo, con los globos tirando hacia arriba."""
    _barrio()
    v, m, r, G = _larry()
    cam = camara(46)
    E = mat((150, 104, 62), 0.9)
    cono((0.95, -0.7, 0.12), 0.05, 0.05, 0.5, E)
    cuerda = Tubo([(0, 0, 0)] * 3, 0.022, mat((214, 180, 120), 0.9))
    pist = _pistola(m.raiz)

    def f(t, dur, T):
        _mece(v, r, T, (0, 0, 0.45), 0.92)
        p = pose("sentado")
        p["cd"], p["md"] = (0.52, -0.16, 0.98), (0.80, -0.42, 1.20)
        m.poner(T, p, (0, 0.05, 0), 0.0, (-0.05, 0, 0.15 * math.sin(T * 1.8)), "sonrie", 0.05, 0.04, 0.5, 1.1)
        pist.location, pist.rotation_euler = (0.84, -0.48, 1.30), (0, -0.75, 0.2)
        cuerda.poner([(0.95, -0.7, 0.32), (0.6, -0.5, 0.5), (0.33, -0.35, 0.72)])
        k = suave(t / max(dur, 0.1))
        cam((-0.6 + 0.4 * k, -10.6, 1.7), (0, 0, 2.75))
    return f


def _gorra(m, color, cinta=None):
    """Gorra de plato (policía o piloto)."""
    A = mat(color, 0.7)
    cono((0, 0.0, 0.40), 0.40, 0.44, 0.16, A, m.cab, seg=48)
    esfera((0, 0, 0.49), 0.44, A, m.cab, (1.05, 1.05, 0.22), seg=48)
    esfera((0, -0.36, 0.33), 0.24, mat((20, 26, 50), 0.3, 0.6), m.cab, (1.1, 0.8, 0.10), (0.15, 0, 0))
    if cinta:
        toro((0, 0, 0.36), 0.41, 0.022, mat(cinta, 0.3, 0.6), m.cab)


def _pistola(padre=None):
    """Pistola de perdigones, de juguete en el dibujo."""
    v = vacio(padre)
    N, M = mat((52, 150, 226), 0.35, 0.6), mat((250, 206, 60), 0.5, 0.3)
    caja((0.12, 0, 0.05), (0.40, 0.08, 0.11), N, v, bisel=0.025)
    caja((0.36, 0, 0.05), (0.10, 0.09, 0.12), mat((255, 120, 30), 0.4, 0.5, 0.2), v, bisel=0.025)
    caja((-0.03, 0, -0.07), (0.10, 0.075, 0.20), M, v, (0, 0.25, 0), 0.02)
    return v


def sube():
    _barrio()
    v, m, r, G = _larry()
    cam = camara(44)
    b = Muneco(bufanda=False, gafas=False, ropa=(200, 90, 90), pelo=(96, 62, 40), cartera=False)
    nubes = [_nube((x, 6, z), 1.2) for x, z in ((-2.5, 16), (2.6, 21), (-2.2, 27), (2.0, 33), (-2.6, 39))]
    estela = [caja((x, 0.6, 0), (0.05, 0.05, 1.5), mat((255, 255, 255), 0.9, emision=0.6), bisel=0.01) for x in (-1.9, -1.2, 1.3, 2.0)]
    cuerda = Tubo([(0, 0, 0)] * 3, 0.022, mat((214, 180, 120), 0.9))

    def f(t, dur, T):
        u = max(0.0, t - 0.9)
        z = 0.35 + (1.4 * u * u if u < 1 else 1.4 + 9 * (u - 1) + 4 * (u - 1) ** 2)
        _mece(v, r, T * (1 + 2 * min(1, u)), (0, 0, z), 0.92)
        m.poner(T, pose("sentado"), (0, 0.05, 0), 0, (0.15 if u < 0.3 else -0.1, 0, 0.2 * math.sin(T * 5)), "o" if u > 0 else "recta", 0.3, 0.06, 1.0, 1.4 if u > 0 else 1.0)
        b.poner(T, pose("pie", "arriba", u / 0.3), (1.35, 1.4, 0), -0.3, (-0.4 * min(1, u), 0, 0), "o", 0.2, 0.05)
        cuerda.poner([(0.95, -0.7, 0.05), (0.8, -0.6, 0.08), (0.45, -0.4, 0.30 if u <= 0 else 0.08)])
        if u < 0.95:
            cam((0.6, -8.4, 0.9), (0.1, 0, 2.2 + 0.6 * u))
        else:                                                # ya en el aire: la cámara sube con él
            cam((-0.5, -9.2, z - 0.8), (0, 0, z + 2.0))
        for k, o in enumerate(estela):
            o.hide_render = u < 0.95
            o.location.z = z + 5 - ((T * 17 + k * 2.1) % 8)
    return f


def avion():
    N = _alto()
    v, m, r, G = _larry()
    a = vacio()
    W, Z, V = mat((248, 250, 252), 0.25, 0.8), mat((40, 96, 190), 0.3, 0.7), mat((120, 180, 220), 0.08, 0.9)
    cono((0, 0, 0), 0.95, 0.95, 7.5, W, a, (0, math.pi / 2, 0), 64)
    esfera((-3.75, 0, 0), 0.95, W, a, (1.45, 1, 1), seg=64)
    caja((0, -0.94, -0.30), (7.6, 0.06, 0.13), Z, a, bisel=0.02)
    for k in range(7):
        esfera((-0.85 + 0.62 * k, -0.90, 0.22), 0.17, V, a, (0.8, 0.35, 1.1))
    caja((0.7, -2.4, -0.45), (1.5, 3.6, 0.14), mat((210, 216, 226), 0.3, 0.6), a, (0, 0, 0.35), 0.05)
    caja((3.7, 0, 1.55), (1.2, 0.14, 1.9), Z, a, (0, 0.45, 0), 0.05)
    caja((-3.95, -0.70, 0.42), (0.95, 0.50, 0.52), mat((30, 40, 56), 0.2, 0.5), a, (0, 0, -0.55), 0.10)
    pil = []                                                 # los dos pilotos, asomados cada uno a su ventanilla
    for x, pelo in ((-2.95, (70, 48, 34)), (-1.85, (176, 120, 60))):
        cono((x, -0.86, 0.30), 0.44, 0.44, 0.16, mat((24, 32, 48), 0.3, 0.5), a, (math.pi / 2, 0, 0), 48)
        toro((x, -0.95, 0.30), 0.45, 0.055, mat((206, 212, 222), 0.25, 0.7), a, (math.pi / 2, 0, 0))
        q = Muneco(bufanda=False, gafas=False, ropa=(30, 44, 88), pelo=pelo, cartera=False)
        q.raiz.parent = a
        _gorra(q, (24, 34, 74), (240, 196, 70))
        for o in q.raiz.children_recursive:
            o.hide_render = not (o == q.cab or q.cab in _padres(o))
        pil.append((q, x))
    cam = camara(46)

    def f(t, dur, T):
        for o, z in N:
            o.location.x += 0.0
        _mece(v, r, T, (-1.25, 1.0, 0.2), 0.78)
        q = pose("sentado")
        q.update({j: pose("saluda")[j] for j in ("cd", "md")})
        q["cd"], q["md"] = (0.50, -0.05, 1.08), (0.72, -0.14, 1.52 + 0.08 * math.sin(T * 9))
        m.poner(T, q, (0, 0.05, 0), 0.35, (0, 0, 0.3), "sonrie", 0.1, 0.05, 1.0, 1.1)
        a.location = (7.6 - 5.0 * suave(t / 1.5) - 0.25 * t, 3.2, 1.0 + 0.05 * math.sin(T * 1.5))
        for q, x in pil:                                     # la cabeza queda en z = 0,30 (2,06 · 0,72 por encima de los pies)
            q.poner(T, pose("pie"), (x, -0.80, 0.30 - 2.06 * 0.72), -0.25, (0, 0, 0.05 * math.sin(T * 3 + x)), "o", 0.35, 0.02, 0, 1.6, 0.72)
        k = suave(t / max(dur, 0.1))
        cam((0.4, -10.2 + 0.4 * k, 1.6), (0.1, 1, 2.1))
    return f


def pistola():
    N = _alto()
    v, m, r, G = _larry()
    cam = camara(46)
    pist = _pistola()
    rng = random.Random(3)
    expl = [(G[k], t0, [(caja((0, 0, 0), (0.12, 0.02, 0.09), mat(COLORES[k % 6], 0.3, 0.6), bisel=0.004),
                         (rng.uniform(-1, 1), rng.uniform(-1, 0.2), rng.uniform(-0.6, 1))) for _ in range(9)])
            for k, t0 in ((2, 0.4), (8, 0.8), (13, 1.15))]

    def f(t, dur, T):
        for o, z in N:
            o.location.z = z + 0.2 * T % 3
        _mece(v, r, T, (0, 0, 0))
        cae = t > 1.65
        p = pose("sentado")
        p["cd"], p["md"] = (0.46, -0.10, 1.20), ((0.62, -0.22, 1.72) if not cae else (0.66, -0.42, 1.02))
        m.poner(T, p, (0, 0.05, 0), 0, (-0.32 if not cae else 0.35, 0, 0.0 if not cae else -0.30), "recta" if not cae else "o", 0.0 if not cae else 0.35, 0.05,
                0.7, 1.0 if not cae else 1.45)
        if cae:
            u = t - 1.65
            pist.location, pist.rotation_euler = (0.95 + 0.25 * u, -0.5, 1.3 - 2.6 * u * u), (0, T * 7, 0.4)
        else:
            pist.location, pist.rotation_euler = (0.72, -0.28, 1.86), (0, -1.35, 0.3)
        for g, t0, tr in expl:
            fuera = t >= t0
            for h in g.children:
                h.hide_render = fuera
            c = g.matrix_world.translation
            for o, d in tr:
                u = t - t0
                o.hide_render = not 0 <= u < 0.7
                o.location = (c[0] + d[0] * u * 2.4, c[1] + d[1] * u * 2 - 0.3, c[2] + d[2] * u * 2.2 - 2.5 * u * u)
                o.rotation_euler = (T * 9 * d[0], T * 7, d[2] * 3)
        cam((0.5, -10.4, 1.9), (0.1, 0, 2.7))
    return f


def cable():
    """Al bajar, se queda enganchado en un cable: chispas y apagón en el barrio."""
    fondo, sol, area, luces = _barrio(True)
    v, m, r, G = _larry(30, 3.7, 1.25)
    cam = camara(42)
    P = mat((120, 84, 56), 0.9, ruido=0.2)
    for x in (-3.1, 3.1):
        cono((x, 0.6, 2.6), 0.13, 0.11, 5.6, P)
        caja((x, 0.6, 4.75), (1.3, 0.12, 0.12), P, bisel=0.02)
    C = mat((36, 36, 42), 0.6)
    cab = [Tubo([(0, 0, 0)] * 3, 0.024, C) for _ in range(6)]
    ch = [caja((0, 0, 0), (0.035, 0.035, 0.30), mat((255, 224, 90), 0.5, emision=12), bisel=0.005) for _ in range(11)]
    chl = luz("POINT", (0.6, -0.5, 3.4), 0, 0.2, (255, 220, 120))

    def f(t, dur, T):
        b = suave(t / 1.5)
        z = 5.4 - 2.75 * b
        toque = t > 1.45
        _mece(v, r, T, (0, 0.55, z), 0.80)
        if toque:
            v.rotation_euler.y += 0.16
        m.poner(T, pose("sentado"), (0, 0.05, 0), 0, (0.2, 0, 0.35 * math.sin(T * 6)), "o", 0.35, 0.05, 0.6, 1.45)
        for k in range(3):                                   # tres cables de poste a poste
            y, h = 0.6 + 0.0 * k, 4.82
            x0 = (-0.5, 0.0, 0.5)[k]
            hunde = 0.75 + (0.45 if toque and k == 1 else 0)
            med = (0.0, 0.6 - 0.25 * (k == 1) * toque, h - hunde - 0.12 * k)
            cab[k].poner([(-3.1 + x0, y, h), med, (3.1 + x0, y, h)])
        apag = t > 2.1
        fondo.default_value = 0.42 if not apag else 0.10
        sol.data.energy = 1.5 if not apag else 0.35
        area.data.energy = 130 if not apag else 55
        for o in luces:
            o.hide_render = apag
        for k, o in enumerate(ch):
            u = (t - 1.45) * 2.2 + 0.09 * k
            o.hide_render = not (toque and t < 2.6)
            w = k * 0.571 + T * 3
            q = 0.25 + 0.55 * (u % 1)
            o.location = (0.55 + q * math.cos(w), 0.1, 3.45 + q * math.sin(w))
            o.rotation_euler = (0, math.pi / 2 - w, 0)
        chl.data.energy = 160 * abs(math.sin(T * 31)) if toque and t < 2.6 else 0
        cam((0.7, -11.6, 1.5), (0, 0.5, 3.7))
    return f


def final():
    _barrio()
    s = vacio(None, (-1.75, 1.3, 0), (0, 0, 0.5))
    _silla(s)
    m, cam = Muneco(cartera=False), camara(46)
    b = Muneco(bufanda=False, gafas=False, ropa=(40, 60, 128), pelo=(80, 56, 40), cartera=False)
    _gorra(b, (30, 44, 96))
    h = vacio(b.raiz)
    caja((0, 0, 0), (0.50, 0.02, 0.66), mat((252, 248, 234), 0.9), h, bisel=0.004)
    caja((0, -0.014, 0.22), (0.38, 0.01, 0.11), mat((214, 50, 46), 0.8), h, bisel=0.002)
    for k in range(4):
        caja((0, -0.014, 0.06 - 0.09 * k), (0.36, 0.008, 0.028), mat((160, 156, 144), 0.9), h, bisel=0.001)

    def f(t, dur, T):
        p = pose("pie", "lee", (t - 0.2) / 0.3)
        b.poner(T, p, (0.75, 0.1, 0), -0.45, (0.05, 0, 0), "recta", -0.25, 0.0)
        h.location, h.rotation_euler = (0.24, -0.86, 1.16 - 0.5 * (1 - suave((t - 0.2) / 0.3))), (0.1, 0, 0.2)
        q = t > 2.3
        niega = 0.40 * math.sin(T * 9) if q else 0
        m.poner(T, pose("pie", "aparta", (t - 2.2) / 0.3), (-0.68, 0, 0), 0.30, (0.03, 0, niega), "recta" if q else "o", 0.2, 0.05, 0.4, 1.2)
        k = suave(t / max(dur, 0.1))
        cam((-0.3 + 0.4 * k, -7.4, 1.8), (0, 0, 1.85))
    return f


# (desde, cámara, hacia, lente): cada escena cambia de plano cada 1-2 segundos
PLANOS = {
    "gancho": [(0.24, (1.6, -4.2, 0.7), (0, 0, 1.35), 46), (0.46, (0.3, -7.5, -1.6), (0, 0.3, 3.4), 40), (0.66, (-0.6, -3.7, 1.7), (0, 0, 1.5), 50),
               (0.84, (2.8, -11.5, 6.4), (0, 0, 2.6), 46)],
    "sueno": [(0.24, (3.6, -4.2, 1.7), (1.65, 2.6, 1.35), 36), (0.44, (0.3, -4.3, 1.4), (-0.55, 0, 2.05), 50), (0.68, (-0.9, -5.0, 0.6), (-0.25, 0, 2.65), 40),
              (0.86, (0.8, -7.8, 2.4), (0.1, 0, 1.9), 46)],
    "plan": [(0.26, (0.5, -5.8, 3.7), (0, 0.2, 4.6), 58), (0.50, (1.5, -4.2, 2.0), (0.25, 0, 1.75), 46), (0.76, (-1.4, -9.6, 0.7), (0, 0, 2.6), 42)],
    "avion": [(0.40, (0.9, -2.6, 1.5), (0.05, 2.3, 1.28), 40), (0.62, (0.0, -4.6, 1.7), (-1.05, 0.9, 1.45), 44), (0.82, (1.8, -11.5, 3.4), (0.2, 1, 2.0), 46)],
    "pistola": [(0.15, (0.9, -6.4, 3.5), (0.1, 0, 4.45), 60), (0.42, (-0.6, -4.3, 1.9), (0.2, 0, 1.6), 46), (0.64, (1.9, -4.2, 3.4), (0.6, -0.2, 0.5), 36)],
    "cable": [(0.42, (1.4, -5.6, 3.1), (0.15, 0.3, 3.75), 42), (0.68, (-1.2, -13.0, 2.4), (0, 1.5, 3.3), 42)],
    "final": [(0.24, (0.0, -3.9, 1.8), (0.62, -0.4, 1.80), 46), (0.50, (-0.2, -4.6, 1.9), (-0.68, 0, 2.18), 48), (0.78, (0.9, -7.8, 2.6), (0, 0, 1.8), 44)],
}

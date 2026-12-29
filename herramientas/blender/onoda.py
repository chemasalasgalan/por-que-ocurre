"""Escenas 3D del Short «onoda». Cada función monta el decorado y devuelve f(t, dur, T), que coloca todo en el segundo t."""
import math
import random

from mathutils import Vector

from estudio import (Muneco, Tubo, caja, camara, cielo, cono, esfera, llama, luces_selva, luz, malla_hoja, instancia, mat, palmera,
                     panfleto, planta, pose, selva, suave, suelo, toro, vacio)


def _onoda(**k):
    return Muneco(gorro="militar", **k)


def gancho():
    selva(3)
    luces_selva()
    rng = random.Random(5)
    for x, y, e in ((-0.95, -0.75, 1.05), (-0.35, -0.95, 0.85), (0.35, -0.95, 0.9), (0.95, -0.7, 1.05), (0, -0.7, 0.95)):
        planta(rng, (x, y, 0), e, 9)
    n, cam = _onoda(), camara(50)

    def f(t, dur, T):
        sube = suave((t + 0.12) / 0.45)
        busca = 0.55 * math.sin(t * 2.6) * suave((t - 0.9) / 0.5)
        n.poner(T, pose("aparta"), (0, 0, -0.75 + 0.62 * sube), 0, (0.02, 0, busca), "o", 0.15, 0.05, 0.45, 1.25)
        k = suave(t / max(dur, 0.1))
        cam((0.45 - 0.35 * k, -5.3 + 0.7 * k, 1.95), (0, 0, 1.92))
    return f


def isla():
    cielo((70, 150, 232), (206, 236, 250), 0.9)
    luz("SUN", (-5, -6, 8), 3.6, 0.05, (255, 242, 214))
    mar = mat((26, 140, 190), 0.12, 0.6).copy()
    nn, ll = mar.node_tree.nodes, mar.node_tree.links
    ola, rel = nn.new("ShaderNodeTexNoise"), nn.new("ShaderNodeBump")
    ola.inputs["Scale"].default_value = 60
    rel.inputs["Strength"].default_value = 0.25
    ll.new(ola.outputs["Fac"], rel.inputs["Height"])
    ll.new(rel.outputs[0], nn["Principled BSDF"].inputs["Normal"])
    esfera((0, 0, -60), 60, mar, None, seg=128)
    rng = random.Random(2)
    esfera((0, 1.6, -0.22), 3.0, mat((244, 220, 160), 0.95, ruido=0.06), None, (1.15, 0.9, 0.16), seg=64)
    esfera((0, 1.7, -0.10), 2.55, mat((86, 164, 78), 0.95, ruido=0.18), None, (1.15, 0.9, 0.26), seg=64)
    esfera((-0.5, 2.3, 0.3), 1.25, mat((62, 134, 72), 0.95, ruido=0.2), None, (1.1, 1, 1.15), seg=48)
    esfera((0.95, 2.5, 0.2), 0.9, mat((74, 150, 76), 0.95, ruido=0.2), None, (1.1, 1, 1.0), seg=48)
    for k in range(60):
        a, r = rng.uniform(0, 6.28), rng.uniform(0.2, 2.2)
        x, y = 1.15 * r * math.cos(a), 1.7 + 0.9 * r * math.sin(a)
        z = 0.52 * math.sqrt(max(0, 1 - (r / 2.55) ** 2))
        esfera((x, y, z), rng.uniform(0.14, 0.26), mat(rng.choice(((40, 130, 66), (60, 156, 70), (30, 108, 66))), 0.8, ruido=0.2), seg=16)
    for x, y, h, i in ((-1.9, 0.0, 1.3, (-0.3, -0.1)), (1.8, -0.1, 1.5, (0.35, -0.1)), (0.6, -0.55, 1.2, (0.2, -0.1))):
        v = vacio()
        M, L = mat((150, 112, 74), 0.85), mat((60, 168, 80), 0.45, 0.3)
        Tubo([(x, y, 0.1), (x + i[0] * 0.3, y, h * 0.5), (x + i[0], y + i[1], h)], 0.05, M, v)
        for k in range(9):
            instancia(malla_hoja(), L, (x + i[0], y + i[1], h), (0.15, 0, k * 0.7), (0.55, 0.85, 0.7), v)
    nub = mat((255, 255, 255), 1.0, emision=0.25)
    for x, y, z, e in ((-4.5, 9, 4.4, 1.2), (4.2, 10, 5.4, 1.3), (0.5, 12, 6.6, 1.1)):
        for dx, r in ((-0.9, 0.5), (-0.3, 0.75), (0.45, 0.65), (1.0, 0.45)):
            esfera((x + dx * e, y, z), r * e, nub, None, (1, 0.8, 0.8), seg=24)
    bote = vacio()
    Md = mat((156, 96, 54), 0.7, ruido=0.15)
    esfera((0, 0, 0.10), 0.62, Md, bote, (0.62, 1.25, 0.30), seg=48)
    esfera((0, 0, 0.20), 0.56, mat((96, 58, 34), 0.8), bote, (0.60, 1.22, 0.24), seg=48)
    toro((0, 0, 0.17), 0.60, 0.035, mat((240, 234, 214), 0.6), bote, (0, 0, 0), (0.64, 1.27, 1))
    for x in (-1, 1):                                       # remos
        Tubo([(0.22 * x, 0.0, 0.46), (0.98 * x, -0.25, 0.06)], 0.028, mat((206, 160, 104), 0.7), bote)
        esfera((1.05 * x, -0.27, 0.03), 0.13, mat((206, 160, 104), 0.7), bote, (1.2, 0.55, 0.25), (0, 0.45 * x, 0))
    n, cam = _onoda(cartera=False), camara(46)
    n.raiz.parent = bote

    def f(t, dur, T):
        k = suave(t / max(dur, 0.1))
        bote.location = (0.0, -3.2 + 1.7 * k, 0.02 + 0.04 * math.sin(T * 2.4))
        bote.rotation_euler = (0.05 * math.sin(T * 2.1), 0.05 * math.sin(T * 1.7), 0.10 * math.sin(T * 0.8))
        n.poner(T, pose("sentado"), (0, 0.05, 0.08), 0, (0, 0, 0.35 * math.sin(T * 1.2)), "recta", 0.1, 0.0, 0.8, 1.0, 0.62)
        a = -1.57 + 0.22 * (k - 0.5)
        cam((8.8 * math.cos(a), 1.0 + 8.8 * math.sin(a), 3.1 + 0.5 * k), (0, 0.4, 0.75))
    return f


def orden():
    """Su superior le da las órdenes; Onoda se cuadra."""
    selva(5)
    luces_selva()
    n = _onoda()
    c = Muneco(gorro="militar", bufanda=False, gafas=False, ropa=(118, 116, 70), cartera=False)
    esfera((0, -0.415, -0.075), 0.06, mat((40, 32, 28), 0.8), c.cab, (1.6, 0.5, 0.4))
    cam = camara(46)

    def f(t, dur, T):
        p = pose("pie", "alto", (t + 0.1) / 0.3)
        p["md"] = (p["md"][0], p["md"][1], p["md"][2] + 0.10 * math.sin(T * 9))
        c.poner(T, p, (0.70, -0.05, 0), -0.65, (0.05, 0, 0.05 * math.sin(T * 5)), "o" if math.sin(T * 15) > 0 else "recta", -0.40, -0.02)
        n.poner(T, pose("pie", "saludo_militar", (t - 0.6) / 0.25), (-0.70, 0.05, 0), 0.50, (-0.05, 0, 0), "recta", 0.05, 0.03, 0.35, 1.2)
        cam((-0.3 + 0.1 * t, -7.0, 1.9), (0, 0, 1.95))
    return f


def aldea():
    """El pueblo de la isla, al anochecer y en silencio. Sin violencia: solo cabañas con las luces apagadas y una vela."""
    selva(8, claro=5.0, atardecer=True)
    cielo((44, 52, 104), (226, 138, 104), 0.45)
    luz("SUN", (6, 7, 3), 1.6, 0.06, (255, 160, 110))
    luz("AREA", (-3, -5, 3.5), 90, 3, (150, 170, 230), (0, 0, 1))
    M, P = mat((132, 92, 56), 0.9, ruido=0.2), mat((176, 142, 84), 0.95, ruido=0.25)
    for x, y, g, e in ((-1.35, 2.6, 0.35, 1.0), (1.55, 3.4, -0.35, 1.05), (0.2, 6.0, 0.05, 1.1)):
        v = vacio(None, (x, y, 0), (0, 0, g))
        v.scale = (e, e, e)
        for a in (-0.85, 0.85):
            for b in (-0.7, 0.7):
                cono((a, b, 0.35), 0.07, 0.07, 0.75, M, v)
        caja((0, 0, 1.15), (2.0, 1.7, 1.0), M, v, bisel=0.03)
        caja((0, -0.87, 1.05), (0.50, 0.04, 0.78), mat((40, 30, 26), 0.9), v, bisel=0.01)
        cono((0, 0, 2.15), 1.75, 0.10, 1.15, P, v, (0, 0, 0.78), 4)
    cera, L = mat((250, 240, 214), 0.5), []
    for k, (x, y, h) in enumerate(((-0.42, -0.6, 0.34), (0.0, -0.75, 0.46), (0.40, -0.58, 0.28))):
        cono((x, y, h / 2), 0.075, 0.075, h, cera)
        L.append(llama(mat((255, 190, 80), 0.6, emision=8), (x, y, h + 0.01), 0.05, 0.17))
        luz("POINT", (x, y - 0.05, h + 0.2), 14, 0.08, (255, 170, 80))
    cam = camara(44)

    def f(t, dur, T):
        for k, o in enumerate(L):
            o.scale = (1 + 0.12 * math.sin(T * 13 + k), 1, 1 + 0.16 * math.sin(T * 11 + 2 * k))
        cam((0.4 - 0.2 * t, -5.6 + 0.25 * t, 1.5), (0, 1.0, 1.35))
    return f


def panfletos():
    selva(8)
    luces_selva()
    n, cam = _onoda(), camara(42)
    rng = random.Random(4)
    P = mat((252, 246, 226), 0.8)
    L = [(panfleto(P, (0, 0, 0), (0, 0, 0), 0.8), rng.uniform(-1.9, 1.9), rng.uniform(-1.5, 2.2), rng.uniform(0, 5.5), rng.uniform(0, 6.3),
          rng.uniform(0.7, 1.15)) for _ in range(46)]

    def f(t, dur, T):
        n.poner(T, pose("pie", "arriba", t / 0.7), (0, 0, 0), 0.15 * math.sin(T), (-0.38, 0, 0.35 * math.sin(t * 1.4)), "o", 0.1, 0.05, 0.4, 1.2)
        for o, x, y, z0, fa, v in L:
            z = (z0 - v * t * 1.1) % 5.5
            o.location = (x + 0.35 * math.sin(T * 1.6 + fa), y, z + 0.05)
            o.rotation_euler = (0.9 * math.sin(T * 1.9 + fa), 0.7 * math.cos(T * 1.5 + fa), fa + T * 0.7)
        cam((0.5 * math.sin(t * 0.5) - 0.2, -5.6 + 0.2 * t, 1.25), (0, 0, 2.12))
    return f


def truco():
    selva(3)
    luces_selva()
    n, cam = _onoda(), camara(58)
    h = panfleto(mat((252, 246, 226), 0.8), (0, 0, 0), (0, 0, 0), 1.0, n.raiz)

    def f(t, dur, T):
        niega = 0.30 * math.sin(t * 9) * suave((t - 0.75) / 0.3)
        n.poner(T, pose("lee"), (0, 0, 0), 0.10, (0.14 - 0.12 * suave((t - 0.6) / 0.3), 0, niega), "recta" if t < 0.7 else "triste", -0.38, -0.02, 0.35, 0.9)
        h.location, h.rotation_euler = (0, -0.68, 1.36), (0.55, 0.03 * math.sin(T * 7), 0)
        cam((0.55 - 0.15 * t, -4.9 + 0.12 * t, 2.05), (0.02, 0, 1.98))
    return f


def anos():
    selva(12)
    fondo, sol = luces_selva()
    n, cam = _onoda(), camara(48)
    tr = mat((112, 78, 52), 0.9, ruido=0.2)
    for a in (0.3, 1.35, 2.4):
        c = cono((0.75, -0.75, 0.10), 0.06, 0.06, 0.62, tr, None, (math.pi / 2, 0, a))
        del c
    llamas = [llama(mat(c, 0.6, emision=e), (0.75 + dx, -0.75 + dy, 0.10), r_, h) for c, e, dx, dy, r_, h in (
        ((255, 84, 16), 3, 0, 0.05, 0.19, 0.62), ((255, 96, 20), 3, -0.13, 0.02, 0.11, 0.38), ((255, 96, 20), 3, 0.13, 0.02, 0.12, 0.42),
        ((255, 160, 36), 5, 0.01, -0.07, 0.13, 0.44), ((255, 232, 140), 8, 0.0, -0.13, 0.08, 0.27))]
    brasa = luz("POINT", (0.75, -0.85, 0.55), 60, 0.2, (255, 150, 60))
    caja((0, 0.10, 0.14), (0.9, 0.42, 0.28), tr, None, (0, 0, 0.05), 0.10)
    setas = [esfera((x, y, 0.0), 0.10, mat((214, 70, 60), 0.5, 0.3), None, (1, 1, 0.6)) for x, y in ((-0.9, -0.5), (-1.1, -0.2), (-0.75, -0.15))]

    def f(t, dur, T):
        fase = t / max(dur, 0.1) * 5 * 2 * math.pi + 1.2           # cinco días y noches (menos de 1 por segundo)
        dia = 0.5 + 0.5 * math.sin(fase)
        fondo.default_value = 0.10 + 0.62 * dia
        sol.data.energy = 0.15 + 3.4 * dia
        a = fase % math.pi
        sol.rotation_euler = (Vector((0, 0, 0)) - Vector((6 * math.cos(a), -4, 1.5 + 6 * abs(math.sin(a))))).to_track_quat("-Z", "Y").to_euler()
        brasa.data.energy = 25 + 110 * (1 - dia)
        for k, o in enumerate(llamas):
            o.scale = (1 + 0.12 * math.sin(T * 17 + k), 1, 1 + 0.18 * math.sin(T * 13 + 2 * k))
        for k, s in enumerate(setas):
            e = 0.10 * (0.3 + 1.1 * t / max(dur, 0.1))
            s.scale, s.location.z = (e, e, e * 0.6), e * 1.2
        n.poner(T, pose("sentado"), (0, 0, 0), 0.12, (0.10 + 0.05 * math.sin(T * 1.3), 0, 0.30 * math.sin(T * 0.9)), "recta" if t < dur * 0.6 else "triste",
                0.12, 0, 0.25, 1.0)
        k = suave(t / max(dur, 0.1))
        cam((-0.9 + 1.5 * k, -5.0, 1.75), (0.18, 0, 1.38))
    return f


def viajero():
    selva(3)
    luces_selva()
    n = _onoda()
    v = Muneco(bufanda=False, gafas=False, ropa=(60, 140, 200), pelo=(84, 54, 36), cartera=False, mochila=True)
    Tubo([(-1.30, -0.35, -0.3), (-1.25, -0.35, 2.2), (-1.4, -0.35, 6)], 0.30, mat((112, 80, 56), 0.9, ruido=0.2))
    cam = camara(44)

    def f(t, dur, T):
        asoma = suave(t / 0.6)
        n.poner(T, pose("pie"), (-0.95 + 0.32 * asoma, 0.35, 0), 0.60, (0, 0.10, 0.05), "o", 0.1, 0.05, 0.3, 1.2)
        x = 1.35 - 0.68 * suave(t / 0.8)
        p = pose("pie", "saluda", (t - 0.4) / 0.4)
        p["md"] = (p["md"][0] + 0.12 * math.sin(T * 9) * suave((t - 0.7) / 0.2), p["md"][1], p["md"][2])
        paso = math.sin(T * 10) * (1 - suave((t - 0.7) / 0.3))
        p["pi"], p["pd"] = (-0.18, 0.16 * paso, 0.07 + 0.05 * max(0, paso)), (0.18, -0.16 * paso, 0.07 + 0.05 * max(0, -paso))
        v.poner(T, p, (x, -0.10, 0), -0.45, (0, 0.05, -0.05), "sonrie", 0.1, 0.03, 0)
        cam((0.25 - 0.1 * t, -7.2 + 0.15 * t, 1.95), (0.02, 0, 1.92))
    return f


def no():
    selva(8)
    luces_selva()
    n, cam = _onoda(), camara(50)

    def f(t, dur, T):
        niega = 0.42 * math.sin(t * 8) * (1 - suave((t - 1.5) / 0.4))
        n.poner(T, pose("pie", "alto", (t + 0.05) / 0.25), (0, 0, 0), 0.05, (0.04, 0, niega), "triste" if t < 1.5 else "recta", -0.42, -0.02, 0.45, 0.95)
        cam((-0.45, -5.2 + 0.12 * t, 1.75), (0.02, 0, 1.96))
    return f


def comandante():
    selva(12)
    luces_selva()
    n = _onoda()
    c = Muneco(gorro="fedora", bufanda=False, gafas=True, ropa=(120, 104, 88), cartera=False)
    gris = mat((206, 206, 210), 0.8)
    for x in (-1, 1):                                       # bigote y sienes canosas
        esfera((0.075 * x, -0.405, -0.075), 0.075, gris, c.cab, (1.15, 0.5, 0.45), (0, 0.35 * x, 0))
        esfera((0.37 * x, 0.02, -0.02), 0.085, gris, c.cab, (0.6, 1.1, 1.2))
    h = panfleto(mat((252, 246, 226), 0.8), (0, 0, 0), (0, 0, 0), 1.0, c.raiz)
    cam = camara(46)

    def f(t, dur, T):
        c.poner(T, pose("lee"), (0.70, -0.10, 0), -0.62, (0.10, 0, 0.05 * math.sin(T * 3)), "recta" if math.sin(T * 14) > 0 else "o", 0.0, 0.0, 0)
        h.location, h.rotation_euler = (0, -0.68, 1.36), (0.55, 0, 0)
        n.poner(T, pose("pie", "saludo_militar", (t - 0.9) / 0.35), (-0.70, 0.05, 0), 0.50, (0, 0, 0.0), "recta", 0.12, 0.03, 0.35, 1.1)
        k = suave(t / max(dur, 0.1))
        cam((-0.35 + 0.7 * k, -7.3 + 0.4 * k, 1.95), (0, 0, 1.92))
    return f


def final():
    selva(3, atardecer=True)
    cielo((236, 120, 86), (255, 214, 130), 0.85)
    luz("SUN", (5, 6, 3.2), 4.2, 0.06, (255, 176, 96))
    luz("AREA", (-2.5, -4.5, 2.6), 230, 3, (255, 226, 200), (0, 0, 1.4))
    n, cam = Muneco(), camara(50)
    # la gorra, ya en la mano
    g = Muneco(gorro="militar", bufanda=False, gafas=False, cartera=False)
    for o in list(g.raiz.children_recursive):
        if o is not g.gorro and g.gorro not in _padres(o):
            o.hide_render = True
    g.gorro.parent = n.raiz
    g.gorro.scale = (0.9, 0.9, 0.9)

    def f(t, dur, T):
        n.poner(T, pose("gorro_mano"), (0, 0, 0), 0.12, (0.10 - 0.16 * suave(t / 1.2), 0.06, 0.12 * math.sin(T * 0.8)), "sonrie", 0.30, 0.03, 0.75, 1.0)
        g.gorro.location, g.gorro.rotation_euler = (0.12, -0.60, 0.98), (0.35, 0, 0.15)
        k = suave(t / max(dur, 0.1))
        cam((0.5 - 0.3 * k, -4.9 - 0.8 * k, 1.8), (0, 0, 1.90))
    return f


# (desde, cámara, hacia, lente): cada escena cambia de plano cada 1-2 segundos
PLANOS = {
    "gancho": [(0.27, (1.3, -4.0, 1.3), (0, 0, 1.85), 52), (0.55, (0.0, -3.5, 2.0), (0, 0, 1.95), 58), (0.80, (-1.0, -5.8, 2.7), (0, 0, 1.7), 46)],
    "isla": [(0.45, (2.2, -5.8, 2.3), (0, -1.9, 0.75), 50), (0.75, (-2.6, -8.2, 4.6), (0, 0.5, 0.4), 46)],
    "orden": [(0.30, (-0.2, -4.2, 1.8), (0.66, -0.1, 1.98), 58), (0.62, (0.2, -4.2, 1.9), (-0.68, 0, 2.02), 58)],
    "panfletos": [(0.50, (0.3, -3.7, 0.7), (0, 0, 2.35), 40)],
    "truco": [(0.50, (-0.3, -3.3, 2.0), (0, 0, 2.02), 58)],
    "anos": [(0.33, (2.0, -4.6, 1.0), (0.25, 0, 1.15), 50), (0.66, (-1.8, -4.2, 2.3), (0.1, 0, 1.25), 52)],
    "aldea": [(0.55, (-0.5, -3.0, 0.65), (0, -0.7, 0.55), 46)],
    "viajero": [(0.55, (1.5, -4.4, 1.8), (0.65, -0.1, 1.95), 56)],
    "no": [(0.45, (0.7, -3.6, 1.8), (0, 0, 1.98), 56)],
    "comandante": [(0.36, (1.4, -4.5, 1.7), (0.62, -0.1, 1.9), 55), (0.70, (-1.5, -4.2, 1.9), (-0.66, 0, 1.98), 55)],
    "final": [(0.35, (-1.1, -3.7, 1.9), (0, 0, 1.95), 52), (0.70, (0.5, -8.2, 3.0), (0, 0, 1.8), 44)],
}


def miniatura():
    """Fotograma único para la miniatura: primer plano del soldado, sorprendido, con panfletos cayendo."""
    selva(3)
    luces_selva()
    n, cam = _onoda(), camara(52)
    P = mat((252, 246, 226), 0.8)
    rng = random.Random(11)
    for x, y, z, e in ((-0.85, -0.9, 2.55, 1.0), (0.80, -0.8, 2.75, 0.9), (-0.95, 0.5, 1.75, 1.0), (1.0, 0.3, 1.9, 1.0), (0.62, -1.3, 1.10, 0.9),
                       (-0.62, -1.4, 0.95, 0.9)):
        panfleto(P, (x, y, z), (rng.uniform(-0.6, 0.6), rng.uniform(-0.7, 0.7), rng.uniform(-0.6, 0.6)), 1.2 * e)
    for x, y, e in ((-1.0, -1.0, 1.0), (1.0, -1.0, 1.0)):
        planta(rng, (x, y, 0), e, 9)

    def f(t, dur, T):
        n.poner(0.6, pose("arriba"), (0, 0, 0), 0.05, (-0.02, 0.10, 0.08), "o", 0.18, 0.07, 0.6, 1.35)
        cam((0.35, -4.3, 1.75), (0, 0, 1.80))
    return f


def _padres(o):
    r = []
    while o.parent:
        o = o.parent
        r.append(o)
    return r



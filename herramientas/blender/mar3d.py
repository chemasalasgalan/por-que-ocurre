"""Animales y decorados del mar para los vídeos largos en 3D. Los animales nadan hacia +X; Y es su izquierda y Z, arriba.

Cada animal es un cuerpo por secciones, con el color pintado en los vértices, que se ondula en cada fotograma; las aletas,
los ojos y la boca van en vacíos que siguen esa ondulación. Sin sangre ni heridas: el hígado es un tesoro de color caramelo.
"""
import math
import random

import bpy
import numpy as np
from estudio import Tubo, caja, cielo, cono, esfera, lin, luz, mat, suave, toro, vacio

SECCIONES = 400


def _curva(puntos, k):
    s = np.linspace(0, 1, SECCIONES)
    v = np.interp(s, [p[0] for p in puntos], [p[k] for p in puntos])
    g = np.exp(-np.linspace(-2, 2, 31) ** 2)
    return np.convolve(np.pad(v, 15, "edge"), g / g.sum(), "valid")


def _sm(x, a, b):
    x = np.clip((x - a) / (b - a), 0, 1)
    return x * x * (3 - 2 * x)


def mat_pintado(rug=0.35, brillo=0.35, alfa=1.0):
    m = bpy.data.materials.new("pintado")
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    a, b = n.new("ShaderNodeAttribute"), n["Principled BSDF"]
    a.attribute_name = "Col"
    l.new(a.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value, b.inputs["Coat Weight"].default_value = rug, brillo
    b.inputs["Alpha"].default_value = alfa
    return m


def malla(v, f, m, padre=None, suave_=True):
    me = bpy.data.meshes.new("m")
    me.from_pydata(v, [], f)
    for q in me.polygons:
        q.use_smooth = suave_
    me.materials.append(m)
    o = bpy.data.objects.new("m", me)
    bpy.context.collection.objects.link(o)
    o.parent = padre
    return o


def aleta(largo, cuerda, flecha, m, padre=None, punta=0.25, grosor=0.12, curva=0.0, redonda=False):
    """Aleta de `largo` hacia +Z, con la cuerda hacia -X; `flecha` la echa hacia atrás y `curva` (radianes) la dobla de lado."""
    nu, nv, v = 16, 9, []
    y = z = 0.0
    for i in range(nu + 1):
        u = i / nu
        if i:
            y += largo / nu * math.sin(curva * u * 1.25)
            z += largo / nu * math.cos(curva * u * 1.25)
        c = cuerda * ((1 - 0.35 * u) * math.sqrt(max(0.02, 1 - u ** 4)) if redonda else (1 + (punta - 1) * u ** 0.8) * math.sqrt(max(0.03, 1 - u ** 7)))
        x0 = -flecha * u ** 1.25
        n = (math.cos(curva * u * 1.25), -math.sin(curva * u * 1.25))
        for lado in (1, -1):
            for j in range(nv):
                q = j / (nv - 1) if lado > 0 else 1 - j / (nv - 1)
                g = lado * grosor * c * 1.5 * math.sqrt(q) * (1 - q) * (1 - 0.4 * u)
                v.append((x0 - c * q, y + g * n[0], z + g * n[1]))
    k = 2 * nv
    f = [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(nu) for j in range(k)]
    f.append(tuple(range(nu * k, nu * k + k)))
    return malla(v, f, m, padre)


class Cuerpo:
    """perfil = [(s, medio ancho, alto por arriba, alto por abajo)], con s de 0 (morro) a 1 (cola) y todo en fracción del largo."""
    EJE = 1                                                    # 1: ondula de lado (tiburón); 2: arriba y abajo (orca, foca)
    PERFIL, NS, NA = [], 120, 72

    def __init__(s, largo=1.0, alfa=1.0, rug=0.35, brillo=0.35):
        s.v = vacio()
        s.L = largo
        s.v.scale = (largo,) * 3
        i = np.linspace(0, SECCIONES - 1, s.NS + 1).astype(int)
        s.w, s.t, s.b = (_curva(s.PERFIL, k)[i] for k in (1, 2, 3))
        s.s = np.linspace(0, 1, s.NS + 1)
        S, A = np.meshgrid(s.s, np.linspace(0, 2 * math.pi, s.NA, endpoint=False), indexing="ij")
        alto = np.where(np.sin(A) > 0, s.t[:, None], s.b[:, None])
        s.base = np.stack([0.5 - S, s.w[:, None] * np.cos(A), alto * np.sin(A)], -1).reshape(-1, 3)
        n = s.NA
        f = [(r * n + j, (r + 1) * n + j, (r + 1) * n + (j + 1) % n, r * n + (j + 1) % n) for r in range(s.NS) for j in range(n)]
        f += [tuple(range(n)), tuple(reversed(range(s.NS * n, s.NS * n + n)))]
        s.o = malla(s.base.tolist(), f, mat_pintado(rug, brillo, alfa), s.v)
        c = s.color(S, A).reshape(-1, 3) / 255.0
        c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
        at = s.o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
        at.data.foreach_set("color", np.hstack([c, np.ones((len(c), 1))]).astype(np.float32).ravel())
        s.S = S.ravel()
        s.anclas = []

    def color(s, S, A):
        return np.full(S.shape + (3,), 160.0)

    def en(s, q):
        """Vacío pegado al eje del cuerpo a la altura q (0 = morro)."""
        a = vacio(s.v)
        s.anclas.append((a, q))
        return a

    def sup(s, q, ang, fuera=1.0):
        """Punto de la piel a la altura q y ángulo `ang` (0 = costado izquierdo, pi/2 = lomo), relativo al ancla de q."""
        i = int(round(q * s.NS))
        return (0.0, fuera * s.w[i] * math.cos(ang), fuera * (s.t[i] if math.sin(ang) > 0 else s.b[i]) * math.sin(ang))

    def nada(s, T, amp=0.045, ritmo=5.0, dobla=0.0):
        """amp = coletazo; dobla = curva fija del cuerpo (positivo: hacia la izquierda, o hacia arriba en las orcas)."""
        def d(q):
            q = np.maximum(q, 0.0)
            return amp * (0.12 + 0.88 * q ** 1.7) * np.sin(5.2 * q - ritmo * T) + dobla * (q - 0.35) ** 2 * np.sign(q - 0.35)
        co = s.base.copy()
        co[:, s.EJE] += d(s.S)
        s.o.data.vertices.foreach_set("co", co.astype(np.float32).ravel())
        s.o.data.update()
        for a, q in s.anclas:
            z = float(d(np.array(q)))
            m = float(d(np.array(q + 0.01)) - d(np.array(q - 0.01))) / -0.02
            p = [0.5 - q, 0.0, 0.0]
            p[s.EJE] = z
            a.location = p
            a.rotation_euler = (0, 0, math.atan(m)) if s.EJE == 1 else (0, -math.atan(m), 0)

    def pon(s, p, rumbo=0.0, cabeceo=0.0, giro=0.0):
        """rumbo: 0 mira a la derecha, pi a la izquierda y -pi/2 a la cámara; cabeceo > 0 sube el morro; giro = pi, panza arriba."""
        s.v.location = p
        s.v.rotation_euler = (giro, -cabeceo, rumbo)


def _ojos(c, q, ang, r, negro=(18, 18, 24), blanco=(250, 250, 250), ceja=None):
    """Ojos de dibujos: globo blanco y pupila. Devuelve los vacíos para abrirlos más o menos."""
    B, N = mat(blanco, 0.2, 0.8), mat(negro, 0.15, 0.9)
    o = []
    for l in (1, -1):
        a = ang if l > 0 else math.pi - ang
        x, y, z = c.sup(q, a, 0.93)
        v = vacio(c.en(q), (x, y, z))
        esfera((0, 0, 0), r, B, v, (1, 0.62, 1.08), seg=32)
        esfera((0.22 * r, 0.44 * r * l, 0), r * 0.62, N, v, (1, 0.5, 1.1), seg=24)
        esfera((0.42 * r, 0.66 * r * l, 0.28 * r), r * 0.2, B, v, seg=16)
        if ceja:
            v2 = vacio(v, (0, 0.35 * r * l, r * 1.15))                 # ceño: baja hacia el morro
            Tubo([(1.05 * r, 0, -0.42 * r), (0, 0.10 * r * l, 0.10 * r), (-1.0 * r, 0, 0.12 * r)], r * 0.20, mat(ceja, 0.5), v2)
        o.append(v)
    return o


class Tiburon(Cuerpo):
    PERFIL = [(0, .006, .008, .006), (.04, .055, .046, .040), (.12, .094, .086, .080), (.25, .126, .124, .118), (.40, .135, .140, .130),
              (.55, .112, .118, .106), (.70, .070, .076, .064), (.85, .034, .040, .030), (.95, .024, .028, .022), (1, .014, .022, .016)]

    def __init__(s, largo=1.0, lomo=(98, 120, 142), panza=(246, 248, 250), alfa=1.0, higado_=False, tag=False, siete=False):
        """siete = tiburón de siete branquias: siete ranuras y una sola aleta en el lomo, cerca de la cola."""
        s.lomo, s.panza = lomo, panza
        super().__init__(largo, alfa)
        G, P = mat(lomo, 0.35, 0.35), mat(tuple(int(v * 0.86) for v in lomo), 0.4, 0.3)
        if siete:
            aleta(.070, .075, .055, G, vacio(s.en(.70), (0.03, 0, s.sup(.72, math.pi / 2)[2] - .008)))
        else:
            aleta(.155, .135, .085, G, vacio(s.en(.36), (0.05, 0, s.sup(.40, math.pi / 2)[2] - .012)))
            aleta(.035, .035, .025, G, vacio(s.en(.80), (0, 0, s.sup(.80, math.pi / 2)[2] - .004)))
        s.pec = {}
        for l in (1, -1):
            v = vacio(s.en(.27), (0.03, 0.085 * l, -0.070), (-1.95 * l, 0, 0))
            aleta(.21, .105, .125, P, v, 0.22)
            s.pec[l] = v
            aleta(.055, .05, .035, P, vacio(s.en(.66), (0, 0.035 * l, -0.045), (-2.1 * l, 0, 0)))
        c = s.en(.985)
        aleta(.205, .085, .14, G, vacio(c, (0.03, 0, 0)), 0.25)
        aleta(.150, .080, .09, G, vacio(c, (0.03, 0, 0), (math.pi, 0, 0)), 0.25)
        s.ojos = _ojos(s, .085, .42, .024, ceja=tuple(int(v * 0.6) for v in lomo))
        # boca: arco oscuro bajo el morro, con dientes
        b = s.en(.09)
        s.boca = vacio(b, (0.010, 0, -0.050), (0, 0.22, 0))
        esfera((0, 0, -0.002), 0.058, mat((96, 28, 40), 0.5), s.boca, (0.72, 0.96, 0.22), seg=32)
        d = vacio(b, (0.010, 0, -0.050), (0, 0.22, 0))          # los dientes no se estiran al abrir la boca
        W = mat((255, 255, 252), 0.2, 0.6)
        for k in range(11):
            a = -1.25 + 0.25 * k
            cono((0.040 * math.cos(a), 0.056 * math.sin(a), 0.000), 0.0075, 0.0008, 0.018, W, d, (math.pi, 0, 0), 10)
        for l in (1, -1):                                      # branquias
            for k in range(7 if siete else 4):
                q = .165 + .014 * k if siete else .185 + .016 * k
                e = s.en(q)
                Tubo([s.sup(q, a if l > 0 else math.pi - a, 1.004) for a in (-0.32, 0.0, 0.36)], 0.0026, mat((58, 70, 86), 0.7), e)
        s.higado = None
        if higado_:
            s.higado = higado(.17, s.en(.42), 1.1)
            s.higado.location = (0.02, 0, -0.012)
        if tag:                                                # marca de los científicos, en la base de la aleta
            t = vacio(s.en(.42), (0, 0.02, s.sup(.42, math.pi / 2)[2] + .012))
            cono((0, 0, 0), .011, .011, .05, mat((255, 220, 40), 0.3, 0.6, 0.8), t, (0, math.pi / 2, 0), 16)
            esfera((0.03, 0, 0), .013, mat((255, 60, 50), 0.3, 0.6, 2.0), t)

    def color(s, S, A):
        z = np.sin(A) + 0.10 * np.sin(23 * S) + 0.06 * np.sin(51 * S + 1)
        k = _sm(z, -0.22, -0.06)[..., None]
        return np.array(s.panza) * (1 - k) + np.array(s.lomo) * k

    def animo(s, miedo=0.0):
        """0 = tranquilo y serio; 1 = ojos como platos."""
        for o in s.ojos:
            o.scale = (1 + 0.55 * miedo,) * 3
        s.boca.scale = (1 + 0.15 * miedo, 1, 1 + 1.3 * miedo)


class Orca(Cuerpo):
    EJE = 2
    NS, NA = 170, 110
    PERFIL = [(0, .020, .020, .020), (.03, .055, .056, .046), (.10, .094, .098, .084), (.22, .130, .136, .120), (.38, .142, .150, .138),
              (.55, .118, .124, .112), (.72, .068, .076, .064), (.88, .030, .040, .032), (1, .012, .018, .014)]

    def __init__(s, largo=1.0, macho=False, caida=0.0, alfa=1.0):
        super().__init__(largo, alfa, 0.25, 0.6)
        N = mat((22, 24, 32), 0.25, 0.6)
        aleta(.23 if macho else .095, .105 if macho else .115, .06 if macho else .105, N, vacio(s.en(.40), (0.05, 0, s.sup(.42, math.pi / 2)[2] - .012)),
              0.42 if caida else 0.30, 0.30 if caida else 0.13, caida)
        s.pec = {}
        for l in (1, -1):
            v = vacio(s.en(.24), (0.03, 0.095 * l, -0.070), (-2.0 * l, 0, 0))
            aleta(.17, .105, .05, N, v, redonda=True)
            s.pec[l] = v
            aleta(.155, .085, .085, N, vacio(s.en(.985), (0.035, 0, 0), (-math.pi / 2 * l, 0, 0)), 0.25)
        s.ojos = _ojos(s, .105, .10, .0175)
        s.pico = s.en(.0)
        b = s.en(.05)
        s.boca = vacio(b, (0.012, 0, -0.030), (0, 0.10, 0))
        esfera((0, 0, -0.002), 0.053, mat((150, 60, 74), 0.5), s.boca, (0.95, 0.90, 0.22), seg=32)
        d = vacio(b, (0.012, 0, -0.030), (0, 0.10, 0))
        W = mat((255, 255, 250), 0.2, 0.6)
        for k in range(9):
            a = -1.2 + 0.3 * k
            cono((0.050 * math.cos(a), 0.047 * math.sin(a), 0.004), 0.0065, 0.002, 0.014, W, d, (math.pi, 0, 0), 10)
        for l in (1, -1):                                      # sonrisa: línea clara de la boca
            pts = []
            for q in (.03, .055, .08, .105):
                a = -0.36 + 1.2 * (q - .03)
                pts.append((0.05 - q, *s.sup(q, a if l > 0 else math.pi - a)[1:]))
            Tubo(pts, 0.0024, mat((92, 96, 108), 0.6), s.en(.05))
        s.carga = None

    def color(s, S, A):
        c = np.full(S.shape + (3,), (22.0, 24.0, 32.0))
        def pinta(k, col):
            nonlocal c
            c = c * (1 - k[..., None]) + np.array(col) * k[..., None]
        z = np.sin(A)
        lado = np.arcsin(np.clip(z, -1, 1))                   # -pi/2 panza ... 0 costado ... pi/2 lomo
        limite = np.interp(S, [0, .06, .16, .24, .34, .50, .58, .66, .72, .76], [-.34, -.30, -.50, -.95, -.80, -.72, -.30, -.18, -.55, -1.6])
        pinta(1 - _sm(lado - limite, -0.03, 0.03), (250, 250, 250))
        q = S + 0.055 * (lado - 0.38)
        pinta(1 - _sm(((q - .165) / .050) ** 2 + ((lado - 0.38) / .19) ** 2, 0.86, 1.14), (250, 250, 250))
        pinta(0.75 * (1 - _sm(((S - .545) / .055) ** 2 + ((lado - 1.35) / .42) ** 2, 0.6, 1.2)), (150, 154, 166))
        return c

    def lleva(s):
        """Lleva un hígado en la boca (como un tesoro)."""
        s.carga = higado(.085, s.pico)
        s.carga.location, s.carga.rotation_euler = (0.055, 0, -0.030), (0, 0, math.pi / 2)
        return s.carga


class Foca(Cuerpo):
    EJE = 2
    PERFIL = [(0, .030, .034, .030), (.05, .062, .066, .056), (.14, .078, .084, .074), (.24, .082, .088, .086), (.42, .135, .135, .130),
              (.60, .125, .120, .118), (.80, .066, .062, .060), (1, .022, .018, .018)]

    def __init__(s, largo=1.0, piel=(150, 118, 92), trompa=False):
        s.piel = piel
        super().__init__(largo, 1.0, 0.5, 0.25)
        P = mat(tuple(int(v * 0.85) for v in piel), 0.6, 0.2)
        for l in (1, -1):
            aleta(.15, .07, .05, P, vacio(s.en(.34), (0.02, 0.10 * l, -0.07), (-2.1 * l, 0, 0)), redonda=True)
            aleta(.10, .05, .06, P, vacio(s.en(.97), (0.02, 0.01 * l, 0), (-1.45 * l, 0, 0)), redonda=True)
        s.ojos = _ojos(s, .085, .40, .017, blanco=(40, 30, 28))
        h = s.en(.0)
        if trompa:
            esfera((0.012, 0, -0.012), 0.036, mat(tuple(int(v * 0.92) for v in piel), 0.5, 0.3), h, (1.0, 0.8, 1.5))
        esfera((0.020 if not trompa else 0.044, 0, 0.004 if not trompa else -0.03), 0.014, mat((34, 28, 30), 0.3, 0.6), h, (0.8, 1.3, 0.8))
        for l in (1, -1):
            esfera((-0.005, 0.018 * l, -0.012), 0.020, mat((206, 182, 156), 0.7), h)

    def color(s, S, A):
        k = _sm(np.sin(A), -0.7, 0.1)[..., None]
        return np.array(s.piel) * k + np.minimum(np.array(s.piel) * 1.35, 250) * (1 - k)


def pez(m, e=1.0, padre=None, p=(0, 0, 0)):
    v = vacio(padre, p)
    esfera((0, 0, 0), 0.10 * e, m, v, (1.7, 0.45, 0.8), seg=24)
    cono((-0.21 * e, 0, 0), 0.085 * e, 0.01, 0.12 * e, m, v, (0, math.pi / 2, 0), 12)
    for l in (1, -1):
        esfera((0.10 * e, 0.034 * e * l, 0.02 * e), 0.018 * e, mat((250, 250, 250), 0.3, 0.6), v)
        esfera((0.108 * e, 0.046 * e * l, 0.02 * e), 0.010 * e, mat((16, 16, 20), 0.3, 0.6), v)
    return v


def higado(r=0.3, padre=None, brilla=0.25):
    """Dos lóbulos largos, lisos y dorados, unidos por delante (hacia +X)."""
    v = vacio(padre)
    m = mat((226, 132, 58), 0.22, 0.8, brilla)
    for l, k in ((1, 1.0), (-1, 0.88)):
        esfera((-0.55 * r * k, 0.27 * r * l, 0), r * 0.42, m, v, (2.3 * k, 0.72, 0.62), (0, 0, 0.12 * l), 48)
    esfera((0.28 * r, 0, 0.02 * r), r * 0.42, m, v, (1.0, 1.15, 0.68), seg=48)
    return v


# --- decorados -----------------------------------------------------------------------------------------

def niebla(color, cerca, lejos, tope=0.80):
    """Bruma por distancia (compositor): da profundidad al agua sin volumétricos."""
    e = bpy.context.scene
    e.view_layers[0].use_pass_mist = True
    ms = e.world.mist_settings
    ms.start, ms.depth, ms.falloff = cerca, lejos - cerca, "LINEAR"
    e.use_nodes = True
    n, l = e.node_tree.nodes, e.node_tree.links
    n.clear()
    rl, mx, mu, co = (n.new(x) for x in ("CompositorNodeRLayers", "CompositorNodeMixRGB", "CompositorNodeMath", "CompositorNodeComposite"))
    mu.operation, mu.inputs[1].default_value = "MULTIPLY", tope
    mx.inputs[2].default_value = lin(color)
    l.new(rl.outputs["Mist"], mu.inputs[0])
    l.new(mu.outputs[0], mx.inputs[0])
    l.new(rl.outputs["Image"], mx.inputs[1])
    l.new(mx.outputs[0], co.inputs[0])


class Burbujas:
    def __init__(s, n=30, caja_=((-4, 4), (-2, 5), (-3, 3)), r=(0.02, 0.07), semilla=1, vel=0.7):
        rng = random.Random(semilla)
        m = mat((224, 246, 255), 0.05, 1.0, 0.35)
        s.z, s.vel = caja_[2], vel
        s.b = [(esfera((0, 0, 0), rng.uniform(*r), m, None, seg=16), rng.uniform(*caja_[0]), rng.uniform(*caja_[1]), rng.random(),
                rng.uniform(0.7, 1.3)) for _ in range(n)]

    def mover(s, T):
        a, b = s.z
        for o, x, y, f, v in s.b:
            o.location = (x + 0.07 * math.sin(3 * T * v + 9 * f), y, a + (b - a) * ((f + T * s.vel * v / (b - a)) % 1))


def agua(claro=(96, 206, 232), hondo=(6, 52, 104), bruma=(28, 124, 176), lejos=26.0, fondo=False, rayos=True, sol=4.2, particulas=60, semilla=1):
    """Bajo el agua: azul que se oscurece hacia abajo, luz de arriba, rayos y motas."""
    cielo(claro, hondo, 0.95)
    luz("SUN", (-2, -5, 9), sol, 0.25, (222, 246, 255))
    luz("AREA", (4, -7, 3), 420, 5, (210, 240, 255), (0, 0, 0))
    luz("AREA", (-5, 3, 5), 300, 4, (150, 226, 255), (0, 0, 0))
    rng = random.Random(semilla)
    P = mat((206, 240, 250), 0.5, 0, 0.5)
    motas = [esfera((rng.uniform(-6, 6), rng.uniform(-3, 9), rng.uniform(-3.5, 3.5)), rng.uniform(0.006, 0.018), P, None, seg=8) for _ in range(particulas)]
    if rayos:
        m = bpy.data.materials.new("rayo")
        m.use_nodes = True
        n, l = m.node_tree.nodes, m.node_tree.links
        t, em, mx = n.new("ShaderNodeBsdfTransparent"), n.new("ShaderNodeEmission"), n.new("ShaderNodeMixShader")
        em.inputs[0].default_value, em.inputs[1].default_value = lin((214, 250, 255)), 1.2
        mx.inputs[0].default_value = 0.055
        l.new(t.outputs[0], mx.inputs[1])
        l.new(em.outputs[0], mx.inputs[2])
        l.new(mx.outputs[0], n["Material Output"].inputs[0])
        for k in range(7):
            x, y, w = rng.uniform(-7, 7), rng.uniform(4, 10), rng.uniform(0.3, 0.9)
            o = malla([(x, y, 9), (x + w, y, 9), (x + w * 2.4 - 4.5, y, -7), (x - w - 4.5, y, -7)], [(0, 1, 2, 3)], m)
            o.visible_shadow = False
    if fondo:
        lecho((0, 6, -3.0))
    niebla(bruma, 7.0, lejos)
    return motas


def lecho(p=(0, 6, -3), color=(214, 196, 150)):
    from estudio import suelo
    o = suelo(color, 50, 0.7, 1.0, 7)
    o.location = p
    rng = random.Random(8)
    for k in range(16):
        x, y = rng.uniform(-9, 9), rng.uniform(-1, 11)
        roca((x, y, p[2] + 0.1), rng.uniform(0.25, 0.9), (112, 122, 134), k)
        for j in range(3):
            q = rng.uniform(0.6, 1.8)
            a, b = x + rng.uniform(-1, 1), y + rng.uniform(-0.6, 0.6)
            Tubo([(a, b, p[2]), (a + 0.2, b, p[2] + q * 0.5), (a - 0.1, b, p[2] + q)], 0.045, mat((66, 150, 96), 0.7), None)
    return o


def roca(p, r, color=(128, 122, 116), semilla=1, esc=(1.2, 1.0, 0.8)):
    rng = random.Random(semilla)
    f = [(rng.uniform(-3, 3), rng.uniform(-3, 3), rng.uniform(-3, 3), rng.uniform(0, 6)) for _ in range(5)]
    v, fa, n, m = [], [], 26, 18
    for i in range(m + 1):
        th = math.pi * i / m
        for j in range(n):
            a = 2 * math.pi * j / n
            x, y, z = math.sin(th) * math.cos(a), math.sin(th) * math.sin(a), math.cos(th)
            k = r * (1 + 0.13 * sum(math.sin(q[0] * x + q[1] * y + q[2] * z + q[3]) for q in f) / 1.6)
            v.append((k * x * esc[0], k * y * esc[1], k * z * esc[2]))
    for i in range(m):
        for j in range(n):
            fa.append((i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n))
    o = malla(v, fa, mat(color, 0.95, ruido=0.2))
    o.location = p
    return o


class Mar:
    """Superficie del mar vista desde fuera."""

    def __init__(s, y0=-8.0, y1=46.0, ancho=60.0, alto=0.16, color=(18, 112, 170), n=150):
        s.alto = alto
        xs, ys = np.linspace(-ancho / 2, ancho / 2, n), y0 + (y1 - y0) * np.linspace(0, 1, n) ** 1.7
        s.X, s.Y = np.meshgrid(xs, ys, indexing="ij")
        f = [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)]
        s.o = malla(np.stack([s.X, s.Y, s.X * 0], -1).reshape(-1, 3).tolist(), f, mat(color, 0.10, 0.6, ruido=0.12))
        s.mover(0)

    def z(s, x, y, T):
        return s.alto * (np.sin(0.9 * x + 1.4 * T) * 0.5 + np.sin(0.55 * x - 1.15 * y + 1.9 * T) * 0.45 + np.sin(2.3 * x + 1.9 * y - 2.4 * T) * 0.16
                         + np.sin(1.7 * y - 1.6 * T + 1) * 0.3)

    def mover(s, T):
        s.o.data.vertices.foreach_set("co", np.stack([s.X, s.Y, s.z(s.X, s.Y, T)], -1).astype(np.float32).ravel())
        s.o.data.update()


def nubes(lista, m=None):
    m = m or mat((255, 255, 255), 0.95, emision=0.25)
    for x, y, z, r in lista:
        for dx, dz, k in ((-1.0, -0.1, 0.6), (-0.2, 0.15, 1.0), (0.8, -0.05, 0.7)):
            esfera((x + dx * r, y, z + dz * r), r * k, m, None, (1.25, 0.6, 0.62), seg=32)


def exterior(sol=4.4, arriba=(44, 132, 222), abajo=(206, 234, 250)):
    cielo(arriba, abajo, 0.85)
    luz("SUN", (-5, -7, 8), sol, 0.05, (255, 240, 214))
    luz("AREA", (5, -6, 4), 300, 3, (255, 238, 214), (0, 0, 0.8))


def playa():
    """Arena en primer término, orilla a unos 7 m, mar y nubes. Devuelve la función que mueve las olas."""
    from estudio import suelo
    exterior()
    o = suelo((240, 210, 152), 60, 0.22, 5.0, 3)
    o.location = (0, -20.5, -0.02)
    mar = Mar(6.0, 60, 90, 0.10, (22, 140, 186))
    mar.o.location.z = -0.10
    E = mat((250, 253, 255), 0.7, emision=0.15)
    esp = [Tubo([(0, 0, 0)] * 24, 0.10, E) for _ in range(3)]
    nubes(((-9, 40, 9, 2.2), (4, 44, 11, 2.6), (14, 42, 8, 1.9), (-20, 46, 12, 2.6)))
    rng = random.Random(3)
    for k in range(26):
        esfera((rng.uniform(-6, 6), rng.uniform(-3, 5.5), 0.0), rng.uniform(0.02, 0.05), mat((250, 236, 214), 0.7), None, (1.3, 1, 0.5), seg=12)

    def mueve(T):
        mar.mover(T)
        for k, t in enumerate(esp):
            y = 6.3 + 0.9 * k + 0.35 * math.sin(0.9 * T + 2 * k)
            t.poner([(-16 + 32 * i / 23, y + 0.25 * math.sin(1.1 * i + k + 0.4 * T), 0.0 + 0.02 * k) for i in range(24)])
    return mueve


def barco(e=1.0, color=(240, 244, 248), franja=(222, 70, 52)):
    """Lancha de investigación. Proa hacia +X; el origen, en la línea de flotación."""
    v = vacio()
    v.scale = (e,) * 3
    n, sec, vs = 14, 9, []
    for i in range(n + 1):
        u = i / n
        w = 0.85 * math.sqrt(max(0.0, 1 - max(0.0, (u - 0.45) / 0.55) ** 2.2))
        for j in range(sec):
            a = -math.pi / 2 + math.pi * j / (sec - 1)
            q = math.cos(a) ** 0.6 if abs(math.cos(a)) > 1e-6 else 0
            vs.append((-2.1 + 4.4 * u + 0.35 * u * u * q * 0, w * math.sin(a) * (1 - 0.30 * q), 0.62 + 0.28 * u * u - 0.95 * q * (1 - 0.45 * u ** 3)))
    f = [(i * sec + j, i * sec + j + 1, (i + 1) * sec + j + 1, (i + 1) * sec + j) for i in range(n) for j in range(sec - 1)]
    f += [tuple(range(sec))]
    c = malla(vs, f, mat(color, 0.3, 0.6), v)
    g = c.modifiers.new("g", "SOLIDIFY")
    g.thickness = 0.07
    W, V, F = mat((250, 250, 250), 0.35, 0.5), mat((70, 128, 170), 0.08, 0.9), mat(franja, 0.35, 0.5)
    caja((-0.25, 0, 0.42), (3.4, 1.3, 0.06), mat((196, 160, 118), 0.8, ruido=0.1), v, bisel=0.01)
    caja((-0.35, 0, 1.05), (1.25, 1.05, 1.15), W, v, bisel=0.08)
    caja((0.25, 0, 1.25), (0.12, 0.90, 0.46), V, v, bisel=0.02)
    for l in (1, -1):
        caja((-0.35, 0.50 * l, 1.25), (0.95, 0.10, 0.42), V, v, bisel=0.02)
        Tubo([(-2.1, 0.80 * l, 0.70), (0.2, 0.86 * l, 0.72), (1.5, 0.62 * l, 0.86), (2.25, 0.05 * l, 0.98)], 0.05, F, v)
    caja((-0.35, 0, 1.68), (1.5, 1.25, 0.10), F, v, bisel=0.04)
    Tubo([(-0.6, 0, 1.7), (-0.6, 0, 2.5)], 0.025, mat((70, 74, 84), 0.4), v)
    esfera((-0.6, 0, 2.5), 0.06, mat((255, 80, 60), 0.3, 0.5, 1.5), v)
    return v

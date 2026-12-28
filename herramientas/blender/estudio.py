"""Estudio 3D de La Bufanda Cuenta (Blender 4.2, Cycles en CPU). Todo se modela por código.

Convenio: los personajes miran a -Y (hacia la cámara), X es la derecha de la pantalla y Z arriba. 1 unidad = 1 m.
"""
import math
import random

import bpy
from mathutils import Euler, Vector

FPS = 30
_mallas = {}


# --- utilidades --------------------------------------------------------------

def lin(c):
    r = []
    for v in c:
        v /= 255
        r.append(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4)
    return (*r, 1.0)


def suave(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def mezcla(a, b, k):
    return tuple(x + (y - x) * k for x, y in zip(a, b))


def nuevo():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _mallas.clear()
    e = bpy.context.scene
    e.view_settings.view_transform = "Standard"
    return e


def mat(color, rug=0.55, brillo=0.0, emision=0.0, nombre=None, ruido=0.0):
    clave = ("m", color, rug, brillo, emision, ruido)
    if clave in _mallas:
        return _mallas[clave]
    m = bpy.data.materials.new(nombre or "m")
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    b = n["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(color)
    b.inputs["Roughness"].default_value = rug
    b.inputs["Coat Weight"].default_value = brillo
    if emision:
        b.inputs["Emission Color"].default_value = lin(color)
        b.inputs["Emission Strength"].default_value = emision
    if ruido:                                   # variación suave de tono, para que nada quede plano
        t, r = n.new("ShaderNodeTexNoise"), n.new("ShaderNodeValToRGB")
        t.inputs["Scale"].default_value = 3.0
        r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = 0.35, 0.65
        r.color_ramp.elements[0].color = lin(tuple(int(v * (1 - ruido)) for v in color))
        r.color_ramp.elements[1].color = lin(tuple(min(255, int(v * (1 + ruido))) for v in color))
        l.new(t.outputs["Fac"], r.inputs[0])
        l.new(r.outputs[0], b.inputs["Base Color"])
    _mallas[clave] = m
    return m


def vacio(padre=None, p=(0, 0, 0), rot=(0, 0, 0)):
    o = bpy.data.objects.new("v", None)
    bpy.context.collection.objects.link(o)
    o.location, o.rotation_euler, o.parent = p, rot, padre
    return o


def instancia(malla, m, p=(0, 0, 0), rot=(0, 0, 0), esc=(1, 1, 1), padre=None):
    clave = (id(malla), id(m))
    if clave not in _mallas:
        c = malla.copy()
        c.materials.clear()
        c.materials.append(m)
        _mallas[clave] = c
    o = bpy.data.objects.new("i", _mallas[clave])
    bpy.context.collection.objects.link(o)
    o.location, o.rotation_euler, o.scale, o.parent = p, rot, esc, padre
    return o


def _desde_op(clave, op, **k):
    if clave not in _mallas:
        op(**k)
        o = bpy.context.object
        me = o.data
        for q in me.polygons:
            q.use_smooth = True
        bpy.data.objects.remove(o)
        _mallas[clave] = me
    return _mallas[clave]


def esfera(p, r, m, padre=None, esc=(1, 1, 1), rot=(0, 0, 0), seg=32):
    me = _desde_op(("esf", seg), bpy.ops.mesh.primitive_uv_sphere_add, radius=1, segments=seg, ring_count=seg // 2)
    return instancia(me, m, p, rot, tuple(r * e for e in esc), padre)


def cono(p, r1, r2, h, m, padre=None, rot=(0, 0, 0), seg=32):
    me = _desde_op(("cono", round(r1, 3), round(r2, 3), round(h, 3), seg), bpy.ops.mesh.primitive_cone_add,
                   radius1=r1, radius2=r2, depth=h, vertices=seg)
    o = instancia(me, m, p, rot, (1, 1, 1), padre)
    b = o.modifiers.new("b", "BEVEL")
    b.width, b.segments, b.limit_method = min(0.02, h * 0.2), 3, "ANGLE"
    return o


def caja(p, dims, m, padre=None, rot=(0, 0, 0), bisel=0.02):
    me = _desde_op(("caja",), bpy.ops.mesh.primitive_cube_add, size=1)
    c = me.copy()
    for v in c.vertices:
        v.co = (v.co.x * dims[0], v.co.y * dims[1], v.co.z * dims[2])
    c.materials.clear()
    c.materials.append(m)
    o = bpy.data.objects.new("caja", c)
    bpy.context.collection.objects.link(o)
    o.location, o.rotation_euler, o.parent = p, rot, padre
    b = o.modifiers.new("b", "BEVEL")
    b.width, b.segments = bisel, 4
    return o


def toro(p, R, r, m, padre=None, rot=(0, 0, 0), esc=(1, 1, 1)):
    me = _desde_op(("toro", round(R, 3), round(r, 3)), bpy.ops.mesh.primitive_torus_add, major_radius=R, minor_radius=r,
                   major_segments=56, minor_segments=18)
    return instancia(me, m, p, rot, esc, padre)


class Tubo:
    """Tubo suave por puntos que se pueden mover en cada fotograma."""

    def __init__(self, puntos, r, m, padre=None):
        c = bpy.data.curves.new("t", "CURVE")
        c.dimensions, c.bevel_depth, c.bevel_resolution, c.resolution_u, c.use_fill_caps = "3D", r, 5, 12, True
        s = c.splines.new("NURBS" if len(puntos) > 2 else "POLY")
        s.points.add(len(puntos) - 1)
        if len(puntos) > 2:
            s.order_u, s.use_endpoint_u = min(4, len(puntos)), True
        c.materials.append(m)
        self.o = bpy.data.objects.new("t", c)
        bpy.context.collection.objects.link(self.o)
        self.o.parent, self.s = padre, s
        self.poner(puntos)

    def poner(self, puntos):
        for q, p in zip(self.s.points, puntos):
            q.co = (*p, 1)


# --- bufanda -----------------------------------------------------------------

def mat_bufanda():
    if "bufanda" in _mallas:
        return _mallas["bufanda"]
    m = mat((214, 38, 30), 0.85).copy()
    n, l = m.node_tree.nodes, m.node_tree.links
    uv, sep, rampa = n.new("ShaderNodeUVMap"), n.new("ShaderNodeSeparateXYZ"), n.new("ShaderNodeValToRGB")
    e = rampa.color_ramp
    e.interpolation = "CONSTANT"
    rojo, crema = lin((214, 38, 30)), lin((250, 232, 200))
    e.elements[0].position, e.elements[0].color = 0.0, rojo
    e.elements[1].position, e.elements[1].color = 0.70, crema
    for pos, c in ((0.76, rojo), (0.82, crema), (0.88, rojo)):
        e.elements.new(pos).color = c
    onda, rel = n.new("ShaderNodeTexWave"), n.new("ShaderNodeBump")
    onda.inputs["Scale"].default_value, onda.inputs["Distortion"].default_value = 26, 1.5
    rel.inputs["Strength"].default_value, rel.inputs["Distance"].default_value = 0.35, 0.02
    b = n["Principled BSDF"]
    l.new(uv.outputs["UV"], sep.inputs[0])
    l.new(sep.outputs["X"], rampa.inputs[0])
    l.new(rampa.outputs[0], b.inputs["Base Color"])
    l.new(onda.outputs["Color"], rel.inputs["Height"])
    l.new(rel.outputs[0], b.inputs["Normal"])
    _mallas["bufanda"] = m
    return m


class Cola:
    N = 44

    def __init__(self, padre, largo=1.5, ancho=0.28):
        n = self.N
        me = bpy.data.meshes.new("cola")
        me.from_pydata([(0, 0, 0)] * ((n + 1) * 5), [], [(i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5)
                                                         for i in range(n) for j in range(4)])
        uv = me.uv_layers.new(name="UVMap")
        for q in me.polygons:
            q.use_smooth = True
            for li in q.loop_indices:
                k = me.loops[li].vertex_index
                uv.data[li].uv = ((k // 5) / n, (k % 5) / 4)
        me.materials.append(mat_bufanda())
        o = bpy.data.objects.new("cola", me)
        bpy.context.collection.objects.link(o)
        o.parent = padre
        g = o.modifiers.new("g", "SOLIDIFY")
        g.thickness = 0.055
        s = o.modifiers.new("s", "SUBSURF")
        s.levels = s.render_levels = 1
        self.me, self.largo, self.ancho = me, largo, ancho

    def mover(self, T, viento):
        """viento 0 = cuelga por la espalda; 1 = ondea en horizontal."""
        n = self.N
        x = z = 0.0
        paso = self.largo / n
        for i in range(n + 1):
            t = i / n
            ang = (1 - viento) * min(1.35, 3.2 * t)            # cuánto cae hacia el suelo
            if i:
                x -= paso * math.cos(ang)
                z -= paso * math.sin(ang)
            amp = (0.05 + 0.17 * viento) * t
            o1, o2 = math.sin(t * 7 - T * 6) * amp, math.sin(t * 5 - T * 4.2 + 1) * amp * 0.8
            giro = 0.45 * math.sin(t * 4 - T * 3) * t * viento
            for j in range(5):
                w = (j / 4 - 0.5) * self.ancho * (1 + 0.25 * t)
                self.me.vertices[i * 5 + j].co = (x - o1 * math.sin(ang), o2 + w * (math.sin(giro) + (1 - viento) * 0.75),
                                                  z + o1 * math.cos(ang) + w * math.cos(giro) * (0.3 + 0.7 * viento))
        self.me.update()


# --- personajes --------------------------------------------------------------

BASE = dict(cad=(0, 0, 0.92), cue=(0, 0, 1.60), ci=(-0.36, 0.03, 1.22), mi=(-0.42, -0.06, 0.88), cd=(0.36, 0.03, 1.22),
            md=(0.42, -0.06, 0.88), ri=(-0.15, -0.05, 0.50), pi=(-0.18, 0, 0.07), rd=(0.15, -0.05, 0.50), pd=(0.18, 0, 0.07))
POSES = {
    "pie": {},
    "arriba": dict(ci=(-0.50, -0.05, 1.70), mi=(-0.62, -0.12, 2.15), cd=(0.50, -0.05, 1.70), md=(0.62, -0.12, 2.15)),
    "alto": dict(cd=(0.34, -0.36, 1.36), md=(0.30, -0.80, 1.62), ci=(-0.42, 0.02, 1.25), mi=(-0.26, -0.10, 0.98)),
    "lee": dict(ci=(-0.36, -0.20, 1.18), mi=(-0.17, -0.62, 1.30), cd=(0.36, -0.20, 1.18), md=(0.17, -0.62, 1.30)),
    "saludo_militar": dict(cd=(0.62, -0.10, 1.66), md=(0.36, -0.30, 2.13)),
    "saluda": dict(cd=(0.50, -0.05, 1.66), md=(0.72, -0.14, 2.10)),
    "aparta": dict(ci=(-0.42, -0.25, 1.35), mi=(-0.60, -0.62, 1.48), cd=(0.42, -0.25, 1.35), md=(0.60, -0.62, 1.48)),
    "sentado": dict(cad=(0, 0, 0.34), cue=(0, -0.04, 1.02), ci=(-0.34, -0.12, 0.70), mi=(-0.24, -0.42, 0.62),
                    cd=(0.34, -0.12, 0.70), md=(0.24, -0.42, 0.62), ri=(-0.26, -0.42, 0.62), pi=(-0.20, -0.62, 0.07),
                    rd=(0.26, -0.42, 0.62), pd=(0.20, -0.62, 0.07)),
    "gorro_mano": dict(cd=(0.40, -0.18, 1.20), md=(0.22, -0.46, 1.18), ci=(-0.36, 0.0, 1.22), mi=(-0.40, -0.06, 0.88)),
}


def pose(a, b=None, k=0.0):
    p = {**BASE, **POSES[a]}
    if b:
        q = {**BASE, **POSES[b]}
        p = {j: mezcla(p[j], q[j], suave(k)) for j in p}
    return p


class Muneco:
    R = 0.42

    def __init__(s, gorro=None, bufanda=True, gafas=True, ropa=None, pelo=None, cartera=True, g=0.055, mochila=False):
        N, B = mat((24, 24, 28), 0.38, 0.25), mat((250, 249, 245), 0.32, 0.35)
        s.raiz = vacio()
        s.torso = Tubo([(0, 0, 0)] * 3, g * 1.15 if not ropa else 0.15, mat(ropa, 0.8) if ropa else N, s.raiz)
        brazo = mat(ropa, 0.8) if ropa else N
        s.br = {l: Tubo([(0, 0, 0)] * 3, g * (0.95 if not ropa else 1.3), brazo, s.raiz) for l in "id"}
        s.pr = {l: Tubo([(0, 0, 0)] * 3, g, N, s.raiz) for l in "id"}
        s.man = {l: esfera((0, 0, 0), 0.088, B, s.raiz) for l in "id"}
        s.pie = {l: esfera((0, 0, 0), 0.10, N, s.raiz, (0.85, 1.5, 0.7)) for l in "id"}
        s.cab = vacio(s.raiz)
        R = s.R
        esfera((0, 0, 0), R, B, s.cab, seg=64)
        s.ojos, s.cejas = [], []
        for x in (-0.155, 0.155):
            d = Vector((x, -math.sqrt(R * R - x * x - 0.0025), 0.05))
            eje = d.normalized().to_track_quat("Z", "Y").to_euler()
            if gafas:
                toro(d * 1.05, 0.125, 0.017, N, s.cab, eje)
                sg = 1 if x > 0 else -1
                Tubo([d * 1.05 + Vector((0.12 * sg, 0, 0)), (0.405 * sg, -0.10, 0.07)], 0.014, N, s.cab)
            ojo = vacio(s.cab, d * 0.985)
            esfera((0, 0, 0), 0.054, N, ojo, (1, 0.55, 1.25))
            esfera((0.018, -0.030, 0.026), 0.015, B, ojo)
            s.ojos.append(ojo)
            ce = vacio(s.cab, (x, -R * 0.93, 0.25))
            Tubo([(-0.075, 0.01, 0), (0, -0.012, 0.014), (0.075, 0.01, 0)], 0.015, N, ce)
            s.cejas.append(ce)
        if gafas:
            Tubo([(-0.035, -R * 1.045, 0.06), (0, -R * 1.06, 0.075), (0.035, -R * 1.045, 0.06)], 0.013, N, s.cab)
        abierta = vacio(s.cab, (0, -R * 0.865, -0.205), (0.40, 0, 0))
        esfera((0, 0, 0), 0.085, mat((92, 22, 30), 0.5), abierta, (1.15, 0.30, 0.95))
        esfera((0, -0.012, -0.036), 0.055, mat((240, 110, 110), 0.4), abierta, (1.05, 0.32, 0.62))
        s.bocas = {"o": abierta,
                   "sonrie": Tubo([(-0.11, -R * 0.93, -0.12), (0, -R * 0.93, -0.20), (0.11, -R * 0.93, -0.12)], 0.016, N, s.cab).o,
                   "recta": Tubo([(-0.075, -R * 0.95, -0.15), (0.075, -R * 0.95, -0.15)], 0.016, N, s.cab).o,
                   "triste": Tubo([(-0.09, -R * 0.93, -0.18), (0, -R * 0.96, -0.115), (0.09, -R * 0.93, -0.18)], 0.016, N, s.cab).o}
        s.gorro = None
        if gorro:
            s.gorro = getattr(s, "_" + gorro)()
        elif pelo is None:
            Tubo([(0, 0, 0.40), (0, 0, 0.50), (0.05, 0, 0.56), (0.11, 0, 0.62), (0.10, 0, 0.71), (0.02, 0, 0.75),
                  (-0.07, 0, 0.71), (-0.09, 0, 0.65)], 0.024, N, s.cab)
        if pelo:
            H = mat(pelo, 0.8, ruido=0.15)
            esfera((0, 0.07, 0.07), R * 1.03, H, s.cab, (1.02, 0.98, 0.98))
            for x, a in ((-0.26, 0.5), (-0.10, 0.2), (0.08, -0.15), (0.25, -0.5)):
                esfera((x, -0.27, 0.30), 0.13, H, s.cab, (1.0, 0.75, 0.75), (0.5, a, 0))
        s.cola = None
        if bufanda:
            b = mat_bufanda()
            s.cuello = vacio(s.raiz)
            toro((0, 0, -0.02), 0.185, 0.095, b, s.cuello, (0.10, 0.10, 0), (1.15, 1.15, 0.95))
            toro((0, 0, 0.09), 0.165, 0.085, b, s.cuello, (-0.12, 0.05, 0.6), (1.15, 1.15, 0.95))
            s.nudo = vacio(s.cuello, (0.13, 0.10, 0.0), (0, 0, -2.55))
            s.cola = Cola(s.nudo)
        s.cartera = None
        if cartera:
            C = mat((134, 82, 44), 0.6, ruido=0.12)
            s.cartera = vacio(s.raiz)
            caja((0.24, -0.02, 0.02), (0.13, 0.30, 0.22), C, s.cartera, bisel=0.03)
            caja((0.24, -0.02, 0.08), (0.145, 0.31, 0.12), mat((112, 66, 34), 0.6), s.cartera, bisel=0.03)
            s.correa = Tubo([(0, 0, 0)] * 3, 0.018, C, s.raiz)
        if mochila:
            Mo = mat((214, 120, 40), 0.8, ruido=0.12)
            s.moch = vacio(s.raiz)
            caja((0, 0.30, 0.02), (0.52, 0.32, 0.72), Mo, s.moch, bisel=0.10)
            caja((0, 0.50, -0.10), (0.34, 0.12, 0.34), mat((190, 100, 30), 0.8), s.moch, bisel=0.05)
            cono((0, 0.30, 0.50), 0.13, 0.13, 0.66, mat((60, 120, 150), 0.8), s.moch, (0, math.pi / 2, 0))
        else:
            s.moch = None

    def _militar(s):
        """Gorra de campaña verde, sin insignias, con cubrenuca y hojas de camuflaje."""
        g = vacio(s.cab, (0, 0, 0), (-0.10, 0, 0))
        K, K2 = mat((112, 118, 66), 0.85, ruido=0.12), mat((92, 98, 54), 0.85)
        cono((0, 0.02, 0.33), 0.415, 0.36, 0.24, K, g, seg=48)
        cono((0, 0.02, 0.24), 0.425, 0.425, 0.07, K2, g, seg=48)
        esfera((0, -0.33, 0.23), 0.27, K2, g, (1.05, 0.85, 0.09), (0.14, 0, 0))
        for x in (-0.24, 0, 0.24):
            caja((x, 0.36 - abs(x) * 0.35, 0.02), (0.23, 0.03, 0.42), K, g, (0.12, 0, -x * 1.5), 0.012)
        toro((0, 0.02, 0.275), 0.415, 0.022, mat((74, 60, 40), 0.8), g)
        for rx, rz, e, c in ((1.15, 2.7, 0.30, (70, 170, 80)), (0.85, 2.2, 0.34, (110, 196, 84)), (1.25, 3.2, 0.26, (46, 140, 70))):
            instancia(malla_hoja(), mat(c, 0.5, 0.3), (0.27, -0.27, 0.29), (rx, 0, rz + 0.9), (e, e, e), g)
        return g

    def _boina(s):
        """Boina militar caqui, sin insignias."""
        g = vacio(s.cab, (0, 0, 0), (-0.06, 0.10, 0))
        K = mat((128, 122, 78), 0.9, ruido=0.10)
        cono((0, 0.03, 0.27), 0.375, 0.35, 0.09, mat((92, 84, 54), 0.8), g, seg=48)
        esfera((0.05, 0.03, 0.36), 0.44, K, g, (1.05, 1.0, 0.30), (0, 0.10, 0), 48)
        esfera((0.05, 0.03, 0.49), 0.03, K, g)
        return g

    def _fedora(s):
        g = vacio(s.cab, (0, 0, 0), (-0.06, 0, 0))
        F = mat((112, 92, 74), 0.85, ruido=0.08)
        cono((0, 0.02, 0.42), 0.37, 0.30, 0.34, F, g, seg=48)
        esfera((0, 0, 0.27), 0.62, F, g, (1, 1, 0.045))
        cono((0, 0.02, 0.31), 0.378, 0.37, 0.07, mat((50, 40, 36), 0.7), g, seg=48)
        return g

    def poner(s, T, p, donde=(0, 0, 0), giro=0.0, cabeza=(0, 0, 0), boca="recta", ceja=0.0, alza=0.0, viento=0.5,
              abre=1.0, esc=1.0):
        s.raiz.location, s.raiz.rotation_euler, s.raiz.scale = donde, (0, 0, giro), (esc,) * 3
        resp = 0.012 * math.sin(T * 3.1)
        cad, cue = Vector(p["cad"]), Vector(p["cue"]) + Vector((0, 0, resp))
        s.torso.poner([cad, (cad + cue) / 2 + Vector((0, 0.02, 0)), cue])
        hom = cue + Vector((0, 0, -0.12))
        for l in "id":
            s.br[l].poner([hom, p["c" + l], p["m" + l]])
            s.pr[l].poner([cad, p["r" + l], p["p" + l]])
            s.man[l].location = p["m" + l]
            s.pie[l].location = Vector(p["p" + l]) + Vector((0, -0.07, 0))
        s.cab.location = cue + Vector((0, 0, 0.46))
        s.cab.rotation_euler = Euler((cabeza[0], cabeza[1], cabeza[2]), "XYZ")
        for k, v in s.bocas.items():
            v.hide_render = k != boca
            for h in v.children:
                h.hide_render = k != boca
        parpadea = 0.12 if (T * 0.42) % 1 > 0.955 else 1.0
        for o in s.ojos:
            o.scale = (abre, abre, abre * parpadea)
        for x, c in zip((-1, 1), s.cejas):
            c.rotation_euler = (0, ceja * x, 0)
            c.location.z = 0.25 + alza
        if s.cola:
            s.cuello.location = cue
            s.cola.mover(T, viento)
        if s.cartera:
            s.cartera.location = cad
            s.correa.poner([cad + Vector((0.22, 0.02, 0.10)), (cad + cue) / 2 + Vector((0.10, -0.12, 0.05)),
                            cue + Vector((-0.14, 0, -0.04))])
        if s.moch:
            s.moch.location = (cad + cue) / 2


class Oso:
    """Oso pardo de dibujos, de pie. Mide unos 2,6 con esc=1."""
    BR = {"abajo": ((0.66, -0.10, 1.05), (0.68, -0.22, 0.72)), "carga": ((0.62, -0.42, 1.02), (0.36, -0.80, 1.02)),
          "saluda": ((0.92, -0.18, 1.62), (0.50, -0.40, 2.22)), "arriba": ((0.86, -0.10, 1.75), (0.82, -0.18, 2.25))}

    def __init__(s, gorra=False, galones=False):
        P, O, H = mat((136, 86, 50), 0.95, ruido=0.22), mat((100, 62, 36), 0.95, ruido=0.2), mat((214, 170, 122), 0.9, ruido=0.08)
        N, B = mat((24, 22, 24), 0.25, 0.6), mat((250, 249, 245), 0.3, 0.3)
        s.raiz = vacio()
        s.cuerpo = vacio(s.raiz, (0, 0, 0.98))
        esfera((0, 0, 0), 0.62, P, s.cuerpo, (1.0, 0.82, 1.14), seg=64)
        esfera((0, -0.20, -0.06), 0.46, H, s.cuerpo, (0.95, 0.76, 1.12), seg=48)
        esfera((0, 0.50, -0.38), 0.13, O, s.cuerpo)
        s.pie = {l: esfera((0, 0, 0), 0.23, O, s.raiz, (0.95, 1.35, 0.72)) for l in "id"}
        s.pier = {l: esfera((0.30 * x, -0.02, 0.40), 0.29, P, s.raiz, (0.95, 1, 1.1)) for l, x in (("i", -1), ("d", 1))}
        s.br = {l: Tubo([(0, 0, 0)] * 3, 0.155, P, s.raiz) for l in "id"}
        s.man = {l: esfera((0, 0, 0), 0.185, O, s.raiz) for l in "id"}
        for x in (-1, 1):                                  # hombros redondos: tapan el corte del tubo
            esfera((0.42 * x, 0, 1.40), 0.175, P, s.raiz)
        s.cab = vacio(s.raiz)
        esfera((0, 0, 0), 0.47, P, s.cab, (1.06, 0.96, 0.96), seg=64)
        for x in (-1, 1):
            esfera((0.36 * x, 0.04, 0.36), 0.165, P, s.cab, (1, 0.6, 1))
            esfera((0.36 * x, -0.045, 0.355), 0.105, H, s.cab, (1, 0.5, 1))
            esfera((0.13 * x, -0.36, -0.13), 0.14, H, s.cab, (1.05, 0.9, 0.85))
        esfera((0, -0.36, -0.12), 0.20, H, s.cab, (1.05, 0.95, 0.80), seg=48)
        esfera((0, -0.545, -0.035), 0.075, N, s.cab, (1.25, 0.75, 0.80))
        s.ojos = []
        for x in (-1, 1):
            o = vacio(s.cab, (0.185 * x, -0.405, 0.10))
            esfera((0, 0, 0), 0.056, N, o, (1, 0.7, 1.2))
            esfera((0.018, -0.036, 0.026), 0.016, B, o)
            s.ojos.append(o)
            Tubo([(0.12 * x, -0.42, 0.225), (0.185 * x, -0.41, 0.25), (0.25 * x, -0.38, 0.225)], 0.018, O, s.cab)
        s.bocas = {"sonrie": Tubo([(-0.12, -0.50, -0.19), (0, -0.56, -0.265), (0.12, -0.50, -0.19)], 0.016, N, s.cab).o,
                   "o": esfera((0, -0.505, -0.245), 0.062, mat((92, 22, 30), 0.5), s.cab, (1, 0.6, 1.1))}
        if gorra:
            g = vacio(s.cab, (0, 0, 0), (-0.05, 0.12, 0))
            cono((0, 0.02, 0.405), 0.33, 0.31, 0.10, mat((92, 84, 54), 0.8), g, seg=48)
            esfera((0.05, 0.02, 0.50), 0.40, mat((128, 122, 78), 0.9, ruido=0.10), g, (1.05, 1.0, 0.30), (0, 0.10, 0), 48)
        s.gal = []
        if galones:
            A = mat((255, 206, 60), 0.4, 0.4, emision=0.15)
            for k in range(2):
                g = vacio(s.raiz)                          # dos tramos rectos: una V de verdad, pegada a la manga
                for x in (-1, 1):
                    Tubo([(0, -0.012, -0.055), (0.105 * x, 0.042, 0.045)], 0.024, A, g)
                s.gal.append(g)

    def poner(s, T, brazos="abajo", donde=(0, 0, 0), giro=0.0, cabeza=(0, 0, 0), boca="sonrie", esc=1.0, paso=0.0, k=1.0,
              cabezon=1.0, galones=0.0):
        """brazos: nombre, o (izquierdo, derecho); k mezcla desde «abajo»; paso = amplitud al andar."""
        s.raiz.location, s.raiz.rotation_euler, s.raiz.scale = donde, (0, 0.045 * paso * math.sin(T * 7), giro), (esc,) * 3
        r = 0.012 * math.sin(T * 2.7)
        s.cuerpo.scale = (1 + r, 1 + r, 1)
        for l, x in (("i", -1), ("d", 1)):
            o = math.sin(T * 7 + (0 if x > 0 else math.pi)) * paso
            s.pie[l].location = (0.30 * x, -0.12 - 0.22 * o, 0.16 + 0.12 * max(0, math.cos(T * 7 + (0 if x > 0 else math.pi))) * paso)
            s.pier[l].location = (0.30 * x, -0.02 - 0.10 * o, 0.40)
            n = brazos if isinstance(brazos, str) else brazos["id".index(l)]
            c, m = (mezcla(a, b, suave(k)) for a, b in zip(s.BR["abajo"], s.BR[n]))
            s.br[l].poner([(0.44 * x, 0, 1.40), (c[0] * x, c[1], c[2]), (m[0] * x, m[1], m[2])])
            s.man[l].location = (m[0] * x, m[1], m[2])
        s.cab.location, s.cab.scale = (0, -0.06, 1.98 + r), (cabezon,) * 3
        s.cab.rotation_euler = Euler(cabeza, "XYZ")
        for q, v in s.bocas.items():
            v.hide_render = q != boca
        p = 0.12 if (T * 0.37) % 1 > 0.955 else 1.0
        for o in s.ojos:
            o.scale = (1, 1, p)
        for i, g in enumerate(s.gal):
            g.location, g.scale = (-0.615 + 0.012 * i, -0.235 + 0.018 * i, 1.03 + 0.105 * i), (max(galones, 0.001),) * 3
            g.rotation_euler = (0.12, 0.12, -0.30)


# --- vegetación y decorados ---------------------------------------------------

def malla_hoja():
    """Hoja tropical de 1 m, doblada y con nervio central."""
    if "hoja" not in _mallas:
        v, f, n = [], [], 12
        for i in range(n + 1):
            t = i / n
            an = 0.30 * math.sin(math.pi * t ** 0.75) + 0.004
            for j in (-1, -0.5, 0, 0.5, 1):
                v.append((j * an, t, 0.55 * t - 0.75 * t * t + 0.16 * abs(j) * math.sin(math.pi * t)))
        for i in range(n):
            for j in range(4):
                a = i * 5 + j
                f.append((a, a + 1, a + 6, a + 5))
        me = bpy.data.meshes.new("hoja")
        me.from_pydata(v, [], f)
        for q in me.polygons:
            q.use_smooth = True
        _mallas["hoja"] = me
    return _mallas["hoja"]


VERDES = ((56, 170, 78), (88, 196, 84), (40, 146, 84), (138, 212, 84), (36, 130, 98))


def planta(rng, p, tam=1.0, hojas=8, verde=None):
    m = mat(verde or rng.choice(VERDES), 0.42, 0.35, ruido=0.12)
    for k in range(hojas):
        e = tam * rng.uniform(0.75, 1.15)
        instancia(malla_hoja(), m, p, (rng.uniform(0.1, 0.75), 0, k * 2.4 + rng.uniform(-0.3, 0.3)), (e, e, e))


def palmera(rng, p, alto=5.0, inclina=(0.8, 0.2)):
    T1 = mat((150, 112, 74), 0.85, ruido=0.18)
    pts = [Vector(p) + Vector((inclina[0] * t * t, inclina[1] * t * t, alto * t)) for t in (0, 0.33, 0.66, 1)]
    Tubo(pts, 0.14, T1)
    for k in range(9):
        t = (k + 1) / 10
        toro(pts[0] + (Vector((inclina[0] * t * t, inclina[1] * t * t, alto * t))), 0.13, 0.035, T1)
    m = mat((60, 168, 80), 0.45, 0.3, ruido=0.12)
    for k in range(11):
        instancia(malla_hoja(), m, pts[-1], (rng.uniform(0.0, 0.35), 0, k * 0.571 + rng.uniform(-0.15, 0.15)), (1.6, 2.5, 2.0))
    for k in range(3):
        esfera(pts[-1] + Vector((0.16 * math.cos(k * 2.1), 0.16 * math.sin(k * 2.1), -0.12)), 0.11, mat((110, 74, 44), 0.7))


def cielo(arriba, abajo, fuerza=0.9):
    w = bpy.data.worlds.new("w")
    bpy.context.scene.world = w
    w.use_nodes = True
    n, l = w.node_tree.nodes, w.node_tree.links
    tc, sep, mr, r = (n.new(x) for x in ("ShaderNodeTexCoord", "ShaderNodeSeparateXYZ", "ShaderNodeMapRange", "ShaderNodeValToRGB"))
    r.color_ramp.elements[0].position, r.color_ramp.elements[0].color = 0.48, lin(abajo)
    r.color_ramp.elements[1].position, r.color_ramp.elements[1].color = 0.72, lin(arriba)
    mr.inputs["From Min"].default_value = -1
    l.new(tc.outputs["Generated"], sep.inputs[0])
    l.new(sep.outputs["Z"], mr.inputs[0])
    l.new(mr.outputs[0], r.inputs[0])
    l.new(r.outputs[0], n["Background"].inputs[0])
    n["Background"].inputs[1].default_value = fuerza
    return n["Background"].inputs[1], r.color_ramp


def luz(tipo, p, energia, tam, color=(255, 255, 255), hacia=(0, 0, 1)):
    d = bpy.data.lights.new("l", tipo)
    d.energy, d.color = energia, lin(color)[:3]
    if tipo == "AREA":
        d.size = tam
    elif tipo == "SUN":
        d.angle = tam
    else:
        d.shadow_soft_size = tam
    o = bpy.data.objects.new("l", d)
    bpy.context.collection.objects.link(o)
    o.location = p
    o.rotation_euler = (Vector(hacia) - Vector(p)).to_track_quat("-Z", "Y").to_euler()
    return o


def camara(lente=50):
    c = bpy.data.cameras.new("c")
    c.lens = lente
    o = bpy.data.objects.new("c", c)
    bpy.context.collection.objects.link(o)
    bpy.context.scene.camera = o

    def mover(p, hacia):
        o.location = p
        o.rotation_euler = (Vector(hacia) - Vector(p)).to_track_quat("-Z", "Y").to_euler()
    return mover


def suelo(color, tam=44, alto=0.5, llano=3.0, semilla=1):
    n, v, f = 70, [], []
    rng = random.Random(semilla)
    fases = [(rng.uniform(0.25, 0.8), rng.uniform(0.25, 0.8), rng.uniform(0, 6)) for _ in range(6)]
    for i in range(n + 1):
        for j in range(n + 1):
            x, y = (i / n - 0.5) * tam, (j / n - 0.5) * tam
            h = sum(math.sin(a * x + b * y + c) for a, b, c in fases) / 6
            v.append((x, y, alto * h * suave((math.hypot(x, y) - llano) / 5)))
    for i in range(n):
        for j in range(n):
            a = i * (n + 1) + j
            f.append((a, a + n + 1, a + n + 2, a + 1))
    me = bpy.data.meshes.new("suelo")
    me.from_pydata(v, [], f)
    for q in me.polygons:
        q.use_smooth = True
    me.materials.append(mat(color, 0.95, ruido=0.18))
    o = bpy.data.objects.new("suelo", me)
    bpy.context.collection.objects.link(o)
    return o


def selva(semilla=3, claro=2.2, atardecer=False):
    """Claro en la selva: árboles, palmeras, plantas de hojas grandes, hierba, piedras y lianas."""
    rng = random.Random(semilla)
    suelo((86, 140, 66) if not atardecer else (120, 124, 60))
    corteza = [mat(c, 0.9, ruido=0.2) for c in ((112, 80, 56), (92, 70, 54), (128, 96, 66))]
    copas = [mat(c, 0.8, ruido=0.2) for c in ((36, 128, 70), (54, 150, 72), (26, 104, 72))]
    for k in range(30):
        a = rng.uniform(-0.15, math.pi + 0.15)
        r = rng.uniform(4.2, 13)
        x, y = r * math.cos(a), r * math.sin(a)
        h, g = rng.uniform(5.5, 9), rng.uniform(0.16, 0.34)
        Tubo([(x, y, -0.4), (x + rng.uniform(-0.3, 0.3), y, h * 0.5), (x + rng.uniform(-0.5, 0.5), y, h)], g, rng.choice(corteza))
        for _ in range(4):
            esfera((x + rng.uniform(-1.3, 1.3), y + rng.uniform(-1, 1), h + rng.uniform(-0.6, 1.0)), rng.uniform(1.0, 1.7),
                   rng.choice(copas), None, (1, 1, 0.75), seg=24)
    palmera(rng, (-2.9, 2.6, 0), 4.6, (0.9, 0))
    palmera(rng, (3.1, 3.4, 0), 5.2, (-0.8, 0.2))
    for k in range(46):
        a = rng.uniform(-0.45, math.pi + 0.45)
        r = rng.uniform(claro, 8.5)
        planta(rng, (r * math.cos(a), r * math.sin(a), 0), rng.uniform(0.7, 1.5), rng.randint(6, 9))
    hierba = [mat(c, 0.6) for c in ((96, 176, 74), (128, 200, 84), (70, 150, 66))]
    for k in range(420):
        a, r = rng.uniform(0, 2 * math.pi), rng.uniform(0.7, 7)
        e = rng.uniform(0.16, 0.34)
        instancia(malla_hoja(), rng.choice(hierba), (r * math.cos(a), r * math.sin(a), 0), (rng.uniform(0.7, 1.2), 0, rng.uniform(0, 6.28)),
                  (e * 0.35, e, e))
    for k in range(9):
        a, r = rng.uniform(0, math.pi), rng.uniform(1.6, 4)
        esfera((r * math.cos(a), r * math.sin(a), 0.02), rng.uniform(0.14, 0.34), mat((140, 146, 142), 0.9, ruido=0.12), None,
               (1.2, 1, 0.65), (0, 0, a))
    for k in range(6):
        x, y = rng.uniform(-3.2, 3.2), rng.uniform(3, 6)
        Tubo([(x, y, 7), (x + rng.uniform(-0.6, 0.6), y, 5), (x, y, rng.uniform(2.6, 3.6))], 0.03, copas[2])


def luces_selva():
    b, _ = cielo((96, 190, 240), (255, 244, 204), 0.85)
    sol = luz("SUN", (-4, -6, 7), 4.6, 0.05, (255, 238, 208))
    luz("AREA", (3.0, 2.6, 3.4), 300, 2.2, (255, 236, 190), (0, 0, 1.6))
    luz("AREA", (1.0, -5, 2.4), 130, 3, (255, 244, 232), (0, 0, 1.7))
    return b, sol


def llama(m, p, r, h):
    """Lengua de fuego: gota de revolución."""
    n, v, f = 16, [], []
    for i in range(13):
        t = i / 12
        rr = r * math.sin(math.pi * t ** 0.62) * (1 - 0.25 * t) + 0.001
        for j in range(n):
            a = 2 * math.pi * j / n
            v.append((rr * math.cos(a) + 0.10 * h * t * t * math.sin(5 * t), rr * math.sin(a), h * t))
    for i in range(12):
        for j in range(n):
            f.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
    me = bpy.data.meshes.new("llama")
    me.from_pydata(v, [], f)
    for q in me.polygons:
        q.use_smooth = True
    me.materials.append(m)
    o = bpy.data.objects.new("llama", me)
    bpy.context.collection.objects.link(o)
    o.location = p
    return o


def panfleto(m, p, rot, esc=1.0, padre=None):
    o = vacio(padre, p, rot)
    caja((0, 0, 0), (0.30 * esc, 0.008, 0.40 * esc), m, o, bisel=0.002)
    for k in range(5):
        caja((0, -0.006, (0.12 - 0.055 * k) * esc), (0.22 * esc, 0.004, 0.014 * esc), mat((90, 90, 96), 0.9), o, bisel=0.001)
    return o


def ajustes(muestras=16, escala=100):
    e = bpy.context.scene
    e.render.engine = "CYCLES"
    e.cycles.device = "CPU"
    e.cycles.samples = muestras
    e.cycles.use_adaptive_sampling = True
    e.cycles.use_denoising = True
    e.cycles.denoiser = "OPENIMAGEDENOISE"
    e.cycles.max_bounces, e.cycles.diffuse_bounces, e.cycles.glossy_bounces = 4, 2, 2
    e.render.use_persistent_data = True
    e.render.resolution_x, e.render.resolution_y, e.render.resolution_percentage = 1080, 1920, escala
    e.render.image_settings.file_format = "JPEG"
    e.render.image_settings.quality = 95

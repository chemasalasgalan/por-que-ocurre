"""Prueba de La Bufanda Cuenta en 3D (Blender, Cycles en CPU): Nico en la silla con los 42 globos.

Uso: python nico3d.py --desde 1 --hasta 180 --salida out [--muestras 24] [--escala 100]
Todo el modelo se construye por código, sin recursos de terceros. Unidades: metros aproximados.
"""
import argparse
import math
import os
import sys

import bpy
from mathutils import Vector

FPS = 30


def argumentos():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser()
    ap.add_argument("--desde", type=int, default=1)
    ap.add_argument("--hasta", type=int, default=1)
    ap.add_argument("--paso", type=int, default=1)
    ap.add_argument("--salida", default="out")
    ap.add_argument("--muestras", type=int, default=24)
    ap.add_argument("--escala", type=int, default=100)
    return ap.parse_args(argv)


def lin(c):
    """sRGB 0-255 a lineal."""
    r = []
    for v in c:
        v /= 255
        r.append(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4)
    return (*r, 1.0)


def material(nombre, color, rugosidad=0.5, brillo=0.0, emision=0.0):
    m = bpy.data.materials.new(nombre)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(color)
    b.inputs["Roughness"].default_value = rugosidad
    if "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = brillo
    if emision:
        b.inputs["Emission Color"].default_value = lin(color)
        b.inputs["Emission Strength"].default_value = emision
    return m


def poner(o, mat, padre=None, suave=True):
    o.data.materials.append(mat)
    if suave and o.type == "MESH":
        for p in o.data.polygons:
            p.use_smooth = True
    if padre:
        o.parent = padre
    return o


def esfera(p, r, mat, padre=None, esc=(1, 1, 1), seg=40):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=p, segments=seg, ring_count=seg // 2)
    o = bpy.context.object
    o.scale = esc
    return poner(o, mat, padre)


def tubo(puntos, r, mat, padre=None, cerrado=False):
    """Tubo suave que pasa por los puntos; devuelve el objeto para poder animarlo."""
    c = bpy.data.curves.new("tubo", "CURVE")
    c.dimensions, c.bevel_depth, c.bevel_resolution, c.resolution_u = "3D", r, 6, 10
    c.use_fill_caps = True
    s = c.splines.new("NURBS" if len(puntos) > 3 else "POLY")
    s.points.add(len(puntos) - 1)
    for q, p in zip(s.points, puntos):
        q.co = (*p, 1)
    if s.type == "NURBS":
        s.order_u, s.use_endpoint_u, s.use_cyclic_u = 4, not cerrado, cerrado
    o = bpy.data.objects.new("tubo", c)
    bpy.context.collection.objects.link(o)
    return poner(o, mat, padre)


def toro(p, R, r, mat, padre=None, rot=(0, 0, 0), esc=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(location=p, major_radius=R, minor_radius=r, rotation=rot,
                                     major_segments=64, minor_segments=20)
    o = bpy.context.object
    o.scale = esc
    return poner(o, mat, padre)


def caja(p, dims, mat, padre=None, rot=(0, 0, 0), bisel=0.02):
    bpy.ops.mesh.primitive_cube_add(size=1, location=p, rotation=rot)
    o = bpy.context.object
    o.scale = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    b = o.modifiers.new("bisel", "BEVEL")
    b.width, b.segments = bisel, 4
    return poner(o, mat, padre)


def material_bufanda():
    """Punto rojo con rayas crema a lo largo de la cola (coordenada U de la malla)."""
    m = material("bufanda", (214, 40, 30), 0.85)
    n, l = m.node_tree.nodes, m.node_tree.links
    uv, sep = n.new("ShaderNodeUVMap"), n.new("ShaderNodeSeparateXYZ")
    rampa = n.new("ShaderNodeValToRGB")
    e = rampa.color_ramp
    e.interpolation = "CONSTANT"
    rojo, crema = lin((214, 40, 30)), lin((250, 232, 200))
    e.elements[0].position, e.elements[0].color = 0.0, rojo
    e.elements[1].position, e.elements[1].color = 0.70, crema
    for pos, c in ((0.76, rojo), (0.82, crema), (0.88, rojo)):
        x = e.elements.new(pos)
        x.color = c
    ruido, relieve = n.new("ShaderNodeTexWave"), n.new("ShaderNodeBump")
    ruido.inputs["Scale"].default_value = 26
    ruido.inputs["Distortion"].default_value = 1.5
    relieve.inputs["Strength"].default_value = 0.35
    relieve.inputs["Distance"].default_value = 0.02
    b = n["Principled BSDF"]
    l.new(uv.outputs["UV"], sep.inputs[0])
    l.new(sep.outputs["X"], rampa.inputs[0])
    l.new(rampa.outputs[0], b.inputs["Base Color"])
    l.new(ruido.outputs["Color"], relieve.inputs["Height"])
    l.new(relieve.outputs[0], b.inputs["Normal"])
    return m


def cola(mat, padre, n=48, largo=1.9, ancho=0.30):
    """Cola de la bufanda: cinta con grosor, ondeando con fotogramas clave de forma."""
    v, f = [], []
    for i in range(n + 1):
        for j in range(5):
            v.append((0, 0, 0))
    for i in range(n):
        for j in range(4):
            a = i * 5 + j
            f.append((a, a + 1, a + 6, a + 5))
    me = bpy.data.meshes.new("cola")
    me.from_pydata(v, [], f)
    uv = me.uv_layers.new(name="UVMap")
    for poli in me.polygons:
        for li in poli.loop_indices:
            k = me.loops[li].vertex_index
            uv.data[li].uv = ((k // 5) / n, (k % 5) / 4)
    o = bpy.data.objects.new("cola", me)
    bpy.context.collection.objects.link(o)
    poner(o, mat, padre)
    g = o.modifiers.new("grosor", "SOLIDIFY")
    g.thickness = 0.055
    s = o.modifiers.new("suave", "SUBSURF")
    s.levels = s.render_levels = 1

    def deformar(T):
        for i in range(n + 1):
            t = i / n
            onda = math.sin(t * 7.0 - T * 6.0) * 0.20 * t
            onda2 = math.sin(t * 5.0 - T * 4.2 + 1.0) * 0.16 * t
            for j in range(5):
                w = (j / 4 - 0.5) * ancho * (1 + 0.25 * t)
                giro = 0.5 * math.sin(t * 4 - T * 3.0) * t
                me.vertices[i * 5 + j].co = (-0.20 - t * largo, onda2 + w * math.sin(giro),
                                             onda - 0.10 * t + w * math.cos(giro))
        me.update()
    return deformar


def construir():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    M = {"blanco": material("blanco", (250, 249, 245), 0.35, 0.3), "negro": material("negro", (22, 22, 26), 0.4, 0.2),
         "metal": material("metal", (196, 200, 208), 0.25, 0.3), "verde": material("verde", (44, 150, 92), 0.6),
         "cuero": material("cuero", (134, 82, 44), 0.6), "nube": material("nube", (255, 255, 255), 1.0, 0, 0.25),
         "cuerda": material("cuerda", (236, 236, 230), 0.8), "lente": material("lente", (255, 255, 255), 0.1, 1.0)}
    globos_mat = [material(f"globo{i}", c, 0.16, 1.0) for i, c in enumerate(
        ((236, 64, 58), (250, 190, 40), (58, 150, 232), (92, 196, 104), (246, 246, 244), (246, 128, 40)))]

    todo = bpy.data.objects.new("todo", None)
    bpy.context.collection.objects.link(todo)

    # silla de jardín
    for y in (-0.34, 0.34):
        tubo([(-0.42, y, -0.62), (0.36, y, 0.0)], 0.028, M["metal"], todo)
        tubo([(0.42, y, -0.62), (-0.36, y, 0.0)], 0.028, M["metal"], todo)
        tubo([(-0.40, y, 0.0), (0.42, y, 0.0)], 0.028, M["metal"], todo)
        tubo([(-0.40, y, 0.0), (-0.62, y, 0.95)], 0.028, M["metal"], todo)
    for k in range(6):
        caja((-0.30 + 0.13 * k, 0, 0.03), (0.105, 0.66, 0.022), M["verde" if k % 2 == 0 else "blanco"], todo, bisel=0.008)
    for k in range(6):
        t = (k + 0.7) / 6.6
        caja((-0.40 - 0.22 * t, 0, 0.95 * t), (0.022, 0.66, 0.115), M["verde" if k % 2 == 0 else "blanco"], todo,
             rot=(0, -0.23, 0), bisel=0.008)

    # Nico sentado, mirando a +X (la cámara está a un lado y delante)
    nico = bpy.data.objects.new("nico", None)
    bpy.context.collection.objects.link(nico)
    nico.parent = todo
    g = 0.055
    cadera, cuello = Vector((-0.12, 0, 0.12)), Vector((-0.20, 0, 0.92))
    tubo([cadera, (-0.15, 0, 0.5), cuello], g * 1.15, M["negro"], nico)
    for y in (-0.13, 0.13):
        tubo([cadera, (0.18, y, 0.14), (0.44, y, 0.13), (0.52, y, 0.02), (0.52, y, -0.34)], g, M["negro"], nico)
        esfera((0.60, y, -0.38), 0.10, M["negro"], nico, (1.5, 0.85, 0.7))
    for y, mano in ((-0.30, (0.30, -0.36, 0.30)), (0.30, (0.30, 0.36, 0.30))):
        tubo([(-0.19, 0, 0.78), (-0.10, y * 0.7, 0.62), (0.05, y, 0.42), mano], g * 0.92, M["negro"], nico)
        esfera(mano, 0.085, M["blanco"], nico)
        tubo([(0.30, y * 1.12, 0.0), (0.30, y * 1.12, 0.26)], 0.024, M["metal"], todo)

    cab = bpy.data.objects.new("cabeza", None)
    bpy.context.collection.objects.link(cab)
    cab.parent, cab.location = nico, (-0.16, 0, 1.38)
    R = 0.42
    esfera((0, 0, 0), R, M["blanco"], cab, seg=64)
    for y in (-0.155, 0.155):
        d = Vector((math.sqrt(max(0, R * R - y * y - 0.05 ** 2)), y, 0.05))
        ang = math.atan2(d.y, d.x)
        toro(d * 1.05, 0.125, 0.017, M["negro"], cab, rot=(0, math.pi / 2, ang))
        esfera(d * 0.985, 0.052, M["negro"], cab, (0.55, 1, 1.25))
        esfera(d * 1.035 + Vector((0.012, 0.016, 0.026)), 0.014, M["blanco"], cab)
        tubo([d * 1.05 + Vector((0, 0.12 * (1 if y > 0 else -1), 0)), (0.10, 0.405 * (1 if y > 0 else -1), 0.07)],
             0.014, M["negro"], cab)
        tubo([(R * 0.95, y - 0.06, 0.225 + (0.02 if y > 0 else 0.0)), (R * 0.97, y, 0.245), (R * 0.95, y + 0.06, 0.225)],
             0.013, M["negro"], cab)
    tubo([(R * 1.045, -0.035, 0.06), (R * 1.06, 0, 0.075), (R * 1.045, 0.035, 0.06)], 0.013, M["negro"], cab)
    esfera((R * 0.94, 0, -0.145), 0.062, M["negro"], cab, (0.45, 1.15, 1.0))       # boca de asombro
    # rizo en forma de interrogación
    rizo = [(0, 0.0, 0.40), (0, 0.0, 0.50), (0, 0.05, 0.56), (0, 0.11, 0.62), (0, 0.10, 0.71), (0, 0.02, 0.75),
            (0, -0.07, 0.71), (0, -0.09, 0.65)]
    tubo(rizo, 0.024, M["negro"], cab)

    # bufanda: dos vueltas gordas y cola
    buf = material_bufanda()
    toro((-0.20, 0, 0.90), 0.185, 0.095, buf, nico, rot=(0.10, 0.10, 0), esc=(1.15, 1.15, 0.95))
    toro((-0.20, 0, 1.01), 0.165, 0.085, buf, nico, rot=(-0.12, 0.05, 0.6), esc=(1.15, 1.15, 0.95))
    raiz = bpy.data.objects.new("raiz", None)
    bpy.context.collection.objects.link(raiz)
    raiz.parent, raiz.location, raiz.rotation_euler = nico, (-0.22, 0.10, 0.92), (0, 0, -0.45)
    mover_cola = cola(buf, raiz)

    # cartera
    caja((-0.08, 0.20, 0.22), (0.30, 0.10, 0.22), M["cuero"], nico, bisel=0.03)
    tubo([(-0.20, 0.20, 0.32), (-0.24, 0.10, 0.75), (-0.20, -0.10, 0.88)], 0.018, M["cuero"], nico)

    # 42 globos en racimo (esfera de Fibonacci rellena)
    centro = Vector((-0.10, 0, 3.55))
    globos = []
    for k in range(42):
        t = (k + 0.5) / 42
        rr = 1.10 * (0.45 + 0.55 * ((k * 0.618) % 1.0)) if k % 3 == 0 else 1.10
        z = 1 - 2 * t
        a = k * 2.399963
        h = math.sqrt(1 - z * z)
        p = centro + Vector((rr * h * math.cos(a), rr * h * math.sin(a), rr * 0.92 * z))
        o = esfera(p, 0.33, globos_mat[k % 6], todo, (1, 1, 1.16), 32)
        nudo = p + Vector((0, 0, -0.40))
        esfera(nudo, 0.035, globos_mat[k % 6], todo, seg=12)
        tubo([nudo, (p.x * 0.35, p.y * 0.35, 2.1 + 0.2 * z), (-0.10, 0, 1.95)], 0.006, M["cuerda"], todo)
        globos.append((o, p.copy(), k))
    for y in (-0.34, 0.34):
        tubo([(-0.10, 0, 1.95), (0.36, y, 0.02)], 0.012, M["cuerda"], todo)
        tubo([(-0.10, 0, 1.95), (-0.60, y, 0.90)], 0.012, M["cuerda"], todo)

    # nubes
    for (x, y, z, e) in ((-5.5, -7, -2.4, 1.7), (3.5, -9, 0.6, 1.5), (-6, -9, 3.6, 1.8), (5.5, -8, 4.6, 1.6),
                         (0.5, -10, -4.2, 2.2), (-2.6, 1.6, -3.0, 0.9), (2.7, 0.6, -2.9, 0.8)):
        for dx, dz, r in ((-1.0, -0.05, 0.55), (-0.35, 0.2, 0.8), (0.45, 0.12, 0.72), (1.1, -0.05, 0.5), (0.1, -0.12, 0.7)):
            esfera((x + dx * e, y, z + dz * e), r * e, M["nube"], None, (1, 0.8, 0.85), 32)

    # cielo degradado
    w = bpy.data.worlds.new("cielo")
    bpy.context.scene.world = w
    w.use_nodes = True
    n, l = w.node_tree.nodes, w.node_tree.links
    tc, sep, ramp = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeSeparateXYZ"), n.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[0].color = 0.35, lin((196, 228, 250))
    ramp.color_ramp.elements[1].position, ramp.color_ramp.elements[1].color = 0.68, lin((64, 136, 224))
    mr = n.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = -1
    l.new(tc.outputs["Generated"], sep.inputs[0])
    l.new(sep.outputs["Z"], mr.inputs[0])
    l.new(mr.outputs[0], ramp.inputs[0])
    l.new(ramp.outputs[0], n["Background"].inputs[0])
    n["Background"].inputs[1].default_value = 0.85

    def luz(tipo, p, energia, tam, color=(255, 255, 255), hacia=(0, 0, 1.5)):
        d = bpy.data.lights.new("luz", tipo)
        d.energy, d.color = energia, lin(color)[:3]
        if tipo == "AREA":
            d.size = tam
        else:
            d.angle = tam
        o = bpy.data.objects.new("luz", d)
        bpy.context.collection.objects.link(o)
        o.location = p
        o.rotation_euler = (Vector(hacia) - Vector(p)).to_track_quat("-Z", "Y").to_euler()
    luz("SUN", (5, 6, 9), 3.2, 0.12, (255, 244, 224))
    luz("AREA", (4, 5, 1), 260, 4, (255, 255, 255), (0, 0, 1.0))

    c = bpy.data.cameras.new("cam")
    c.lens = 46
    cam = bpy.data.objects.new("cam", c)
    bpy.context.collection.objects.link(cam)
    bpy.context.scene.camera = cam

    def fotograma(f):
        T = (f - 1) / FPS
        todo.location.z = 0.10 * math.sin(T * 1.5)
        todo.rotation_euler = (0.035 * math.sin(T * 1.3), 0.05 * math.sin(T * 1.1 + 1), 0)
        cab.rotation_euler = (0.05 * math.sin(T * 1.7), 0.10 * math.sin(T * 1.2) + 0.06, 0.45 + 0.30 * math.sin(T * 0.9))
        mover_cola(T)
        for o, p, k in globos:
            o.location = p + Vector((0.02 * math.sin(T * 1.6 + k), 0.02 * math.cos(T * 1.3 + k * 2), 0.03 * math.sin(T * 2 + k)))
        a = math.radians(52 + 14 * math.sin(T * 0.5 - 0.6))
        dist = 10.6 - 0.9 * min(1, T / 5)
        cam.location = (dist * math.cos(a), dist * math.sin(a), 1.7)
        cam.rotation_euler = (Vector((-0.15, 0, 2.05)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    return fotograma


def main():
    a = argumentos()
    fotograma = construir()
    e = bpy.context.scene
    e.render.engine = "CYCLES"
    e.cycles.device = "CPU"
    e.cycles.samples = a.muestras
    e.cycles.use_adaptive_sampling = True
    e.cycles.use_denoising = True
    e.cycles.denoiser = "OPENIMAGEDENOISE"
    e.cycles.max_bounces = 5
    e.render.use_persistent_data = False
    e.render.resolution_x, e.render.resolution_y = 1080, 1920
    e.render.resolution_percentage = a.escala
    e.render.image_settings.file_format = "PNG"
    e.view_settings.view_transform = "Standard"
    os.makedirs(a.salida, exist_ok=True)
    for f in range(a.desde, a.hasta + 1, a.paso):
        fotograma(f)
        e.render.filepath = os.path.abspath(os.path.join(a.salida, f"f{f:04d}.png"))
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()

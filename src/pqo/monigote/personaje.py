"""Personaje propio del canal «La Bufanda Cuenta».

«Nico» (nombre provisional): cabeza redonda con un rizo en lo alto, gafas
redondas, bufanda mostaza con dos puntas y una cartera de cuero cruzada.
Es un viajero que se asoma a cada época; cambia de sombrero según la
historia, pero la bufanda, las gafas y la cartera no cambian nunca, para
que se le reconozca en cualquier plano.

Se dibuja con PIL sobre una capa sobremuestreada (S) y se reduce después.
Todas las medidas salen de `r`, el radio de la cabeza.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

from PIL import ImageDraw

NEGRO = (24, 24, 28)
PIEL = (250, 248, 242)
MOSTAZA = (242, 176, 44)
MOSTAZA_OSC = (196, 132, 24)
# la bufanda: rojo tomate con dos rayas crema y flecos (el sello del canal)
BUFANDA = (228, 62, 44)
BUFANDA_OSC = (168, 36, 30)
RAYA = (252, 238, 212)
CUERO = (138, 86, 48)
CUERO_OSC = (98, 58, 30)


@dataclass
class Pose:
    """Ángulos en grados (0 = hacia abajo, positivo = hacia la derecha del dibujo)."""
    brazo_i: tuple[float, float] = (-18, -8)   # hombro, codo (relativo)
    brazo_d: tuple[float, float] = (18, 8)
    pierna_i: tuple[float, float] = (-10, 4)
    pierna_d: tuple[float, float] = (10, -4)
    inclinacion: float = 0.0                    # del tronco
    cabeza: float = 0.0                         # giro de la cabeza
    bufanda: float = 0.0                        # ondeo de las puntas (-1..1)


POSES = {
    "de_pie": Pose(),
    "senala": Pose(brazo_d=(112, -10), brazo_i=(-14, -10)),
    "encoge": Pose(brazo_i=(-62, 95), brazo_d=(62, -95), cabeza=-6),
    "camina": Pose(brazo_i=(24, -20), brazo_d=(-26, -18), pierna_i=(-24, 18),
                   pierna_d=(22, 6), inclinacion=4, bufanda=0.8),
    "corre": Pose(brazo_i=(52, -70), brazo_d=(-58, -64), pierna_i=(-42, 50),
                  pierna_d=(40, 8), inclinacion=12, bufanda=1.0),
    "brazos_arriba": Pose(brazo_i=(-115, -35), brazo_d=(115, 35), pierna_i=(-16, 0),
                          pierna_d=(16, 0)),
    "piensa": Pose(brazo_d=(40, -195), brazo_i=(-20, -10), cabeza=6),
    "manos_cadera": Pose(brazo_i=(-45, 80), brazo_d=(45, -80)),
}


@dataclass
class Cara:
    ojos: str = "punto"          # punto | grande | cerrado | entornado
    cejas: float = 0.0           # -1 enfado, 0 normal, 1 sorpresa
    boca: str = "sonrisa"        # sonrisa | ladeada | o | recta | risa | triste
    mirada: tuple[float, float] = (0.0, 0.0)


CARAS = {
    "normal": Cara(),
    "picaro": Cara(ojos="entornado", boca="ladeada", cejas=0.3, mirada=(0.3, 0)),
    "sorpresa": Cara(ojos="grande", boca="o", cejas=1.0),
    "preocupado": Cara(boca="triste", cejas=-0.6, mirada=(0, 0.2)),
    "risa": Cara(ojos="cerrado", boca="risa", cejas=0.4),
    "serio": Cara(boca="recta", cejas=-0.3),
}


def _p(x, y, ang, largo):
    a = math.radians(ang)
    return x + math.sin(a) * largo, y + math.cos(a) * largo


def _linea(d: ImageDraw.ImageDraw, pts, w, color=NEGRO):
    d.line(pts, fill=color, width=int(w), joint="curve")
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=color)


def _elipse(d, cx, cy, rx, ry, fill=None, outline=None, w=0):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill, outline=outline,
              width=int(w))


def _poligono(d, pts, fill, outline=NEGRO, w=0):
    d.polygon(pts, fill=fill)
    if w:
        d.line(list(pts) + [pts[0]], fill=outline, width=int(w), joint="curve")


def dibujar(d: ImageDraw.ImageDraw, x: float, suelo: float, r: float,
            pose: Pose | str = "de_pie", cara: Cara | str = "normal",
            sombrero: str | None = None, mira: int = 1, fase: float = 0.0) -> dict:
    """Dibuja a Nico con los pies en `suelo`. `mira` = 1 derecha, -1 izquierda.

    Devuelve puntos útiles (cabeza, mano derecha…) para colocar objetos.
    """
    if isinstance(pose, str):
        pose = POSES[pose]
    if isinstance(cara, str):
        cara = CARAS[cara]
    w = max(2.0, r * 0.16)                 # grosor del trazo
    muslo, espinilla = r * 1.05, r * 1.0
    tronco = r * 1.55
    hombro_off = r * 0.18

    # cadera a la altura justa para que el pie más bajo toque el suelo
    def pie(cad_y, ang):
        kx, ky = _p(x, cad_y, ang[0], muslo)
        fx, fy = _p(kx, ky, ang[0] + ang[1], espinilla)
        return (kx, ky), (fx, fy)

    altura = max(pie(0, pose.pierna_i)[1][1], pie(0, pose.pierna_d)[1][1])
    cad_y = suelo - altura - w * 0.6
    inc = pose.inclinacion * mira
    cuello = _p(x, cad_y, 180 - inc, tronco)
    cab = _p(*cuello, 180 - inc, r * 1.02)
    hom = _p(x, cad_y, 180 - inc, tronco - hombro_off)

    def lado(a):
        return (a[0] * mira, a[1] * mira)

    # piernas (la de atrás primero)
    puntos = {}
    for nombre, ang in (("pierna_i", lado(pose.pierna_i)), ("pierna_d", lado(pose.pierna_d))):
        (kx, ky), (fx, fy) = pie(cad_y, ang)
        _linea(d, [(x, cad_y), (kx, ky), (fx, fy)], w)
        _elipse(d, fx + r * 0.12 * mira, fy, r * 0.24, r * 0.12, fill=NEGRO)
        puntos[nombre] = (fx, fy)

    # brazo de atrás
    def brazo(ang):
        ex, ey = _p(*hom, ang[0], r * 0.85)
        mx, my = _p(ex, ey, ang[0] + ang[1], r * 0.8)
        return (ex, ey), (mx, my)

    def pinta_brazo(ang):
        (ex_, ey_), mano = brazo(ang)
        _linea(d, [hom, (ex_, ey_), mano], w)
        _elipse(d, *mano, r * 0.13, r * 0.13, fill=NEGRO)
        return mano

    # un brazo levantado se dibuja después de la cabeza para que no quede tapado
    bi = lado(pose.brazo_i)
    bd = lado(pose.brazo_d)
    _, mano_i = brazo(bi)
    _, mano_d = brazo(bd)
    tarde = [a for a in (bi, bd) if abs(a[0]) > 75 or abs(a[0] + a[1]) > 110]
    if bi not in tarde:
        pinta_brazo(bi)

    # tronco
    _linea(d, [(x, cad_y), cuello], w)

    # cartera: correa cruzada y bolsa en la cadera contraria a la mirada
    bx = x - r * 0.42 * mira
    by = cad_y - r * 0.05
    _linea(d, [(cuello[0] + r * 0.22 * mira, cuello[1] + r * 0.1), (bx, by - r * 0.2)],
           w * 0.75, CUERO_OSC)
    bolsa = [(bx - r * 0.34, by - r * 0.24), (bx + r * 0.34, by - r * 0.24),
             (bx + r * 0.3, by + r * 0.32), (bx - r * 0.3, by + r * 0.32)]
    _poligono(d, bolsa, CUERO, NEGRO, w * 0.55)
    _poligono(d, [(bx - r * 0.34, by - r * 0.24), (bx + r * 0.34, by - r * 0.24),
                  (bx + r * 0.3, by + r * 0.02), (bx - r * 0.3, by + r * 0.02)],
              CUERO_OSC, NEGRO, w * 0.55)
    _elipse(d, bx, by + r * 0.02, r * 0.06, r * 0.06, fill=MOSTAZA)

    # brazo de delante
    if bd not in tarde:
        pinta_brazo(bd)

    # cabeza
    cx, cy = cab
    _elipse(d, cx, cy, r, r, fill=PIEL, outline=NEGRO, w=w * 0.9)
    # rizo
    rx0, ry0 = cx - r * 0.1 * mira, cy - r * 0.98
    d.arc([rx0 - r * 0.22, ry0 - r * 0.42, rx0 + r * 0.22, ry0 + r * 0.02],
          start=180 if mira > 0 else -90, end=450 if mira > 0 else 180,
          fill=NEGRO, width=int(w * 0.8))

    # cara
    mx_, my_ = cara.mirada
    ox = r * 0.22 * mira + r * 0.08 * mx_ * mira
    oy = -r * 0.05 + r * 0.06 * my_
    ojos = [(cx + ox - r * 0.3, cy + oy), (cx + ox + r * 0.3, cy + oy)]
    for (gx, gy) in ojos:                    # gafas
        _elipse(d, gx, gy, r * 0.25, r * 0.25, outline=NEGRO, w=w * 0.45)
    d.line([(ojos[0][0] + r * 0.25, ojos[0][1]), (ojos[1][0] - r * 0.25, ojos[1][1])],
           fill=NEGRO, width=int(w * 0.4))
    for (gx, gy) in ojos:
        if cara.ojos == "punto":
            _elipse(d, gx, gy, r * 0.09, r * 0.115, fill=NEGRO)
            _elipse(d, gx + r * 0.03, gy - r * 0.04, r * 0.028, r * 0.028, fill=PIEL)
        elif cara.ojos == "grande":
            _elipse(d, gx, gy, r * 0.12, r * 0.15, fill=NEGRO)
            _elipse(d, gx + r * 0.04, gy - r * 0.05, r * 0.035, r * 0.035, fill=PIEL)
        elif cara.ojos == "entornado":
            d.chord([gx - r * 0.1, gy - r * 0.1, gx + r * 0.1, gy + r * 0.1], 0, 180, fill=NEGRO)
        else:
            d.arc([gx - r * 0.1, gy - r * 0.08, gx + r * 0.1, gy + r * 0.1], 200, 340,
                  fill=NEGRO, width=int(w * 0.45))
        # ceja
        ce = cara.cejas
        inn = gx - (r * 0.12 if gx < cx + ox else -r * 0.12)
        out = gx + (r * 0.12 if gx < cx + ox else -r * 0.12)
        yb = gy - r * 0.36 - r * 0.08 * ce
        d.line([(out, yb + r * 0.03 * ce), (inn, yb + r * 0.08 * (-ce if ce < 0 else 0) * -1)],
               fill=NEGRO, width=int(w * 0.5))
    bx_, by_ = cx + ox, cy + r * 0.45
    b = cara.boca
    if b == "sonrisa":
        d.arc([bx_ - r * 0.22, by_ - r * 0.2, bx_ + r * 0.22, by_ + r * 0.1], 20, 160,
              fill=NEGRO, width=int(w * 0.5))
    elif b == "ladeada":
        d.line([(bx_ - r * 0.18 * mira, by_), (bx_ + r * 0.2 * mira, by_ - r * 0.1)],
               fill=NEGRO, width=int(w * 0.5))
    elif b == "o":
        _elipse(d, bx_, by_, r * 0.09, r * 0.12, fill=NEGRO)
    elif b == "recta":
        d.line([(bx_ - r * 0.16, by_), (bx_ + r * 0.16, by_)], fill=NEGRO, width=int(w * 0.5))
    elif b == "risa":
        d.chord([bx_ - r * 0.24, by_ - r * 0.16, bx_ + r * 0.24, by_ + r * 0.22], 0, 180, fill=NEGRO)
    elif b == "triste":
        d.arc([bx_ - r * 0.18, by_ - r * 0.02, bx_ + r * 0.18, by_ + r * 0.22], 200, 340,
              fill=NEGRO, width=int(w * 0.5))

    # bufanda: cuello grueso de dos vueltas, una punta corta delante y una
    # cola larga que ondea detrás (con viento se estira en horizontal)
    sx, sy = cuello[0], cuello[1] - r * 0.02
    on = pose.bufanda
    atras = -mira
    _cola(d, (sx + r * 0.25 * atras, sy + r * 0.02), atras * (32 + 60 * on),
          r * (2.6 + 0.4 * on), r * 0.42, r * 0.18, atras * (70 - 40 * on), w, fase=fase)
    _cola(d, (sx + r * 0.12 * mira, sy + r * 0.12), 6 * mira, r * 1.15, r * 0.38,
          r * 0.05, mira * 14, w, corta=True, fase=fase * 0.6)
    cx0, cx1 = sx - r * 0.66, sx + r * 0.66
    d.rounded_rectangle([cx0, sy - r * 0.4, cx1, sy + r * 0.28], radius=r * 0.26,
                        fill=BUFANDA, outline=NEGRO, width=int(w * 0.6))
    d.arc([cx0 + r * 0.05, sy - r * 0.45, cx1 - r * 0.05, sy + r * 0.02], 20, 160,
          fill=BUFANDA_OSC, width=int(w * 0.45))
    for k in range(-4, 5):                       # canalé del punto
        xk = sx + k * r * 0.15
        d.line([(xk, sy - r * 0.18), (xk, sy + r * 0.16)], fill=BUFANDA_OSC,
               width=max(1, int(w * 0.22)))

    if sombrero:
        SOMBREROS[sombrero](d, cx, cy, r, w, mira)
    for a in tarde:
        pinta_brazo(a)

    puntos.update(cabeza=(cx, cy), mano_i=mano_i, mano_d=mano_d, cuello=cuello)
    return puntos


def _cola(d, base, ang0, largo, ancho, amp, curva, w, corta=False, fase=0.0):
    """Punta de la bufanda: tira ondulada que se estrecha, con dos rayas y flecos."""
    n = 28
    pts, x, y = [], base[0], base[1]
    paso = largo / n
    for i in range(n + 1):
        t = i / n
        ang = ang0 + curva * t * t
        if i:
            x, y = _p(x, y, ang, paso)
        pts.append((x, y, ang, t))
    centro = []
    for x, y, ang, t in pts:
        a = math.radians(ang)
        px, py = math.cos(a), -math.sin(a)          # perpendicular a la tira
        o = amp * math.sin(t * math.tau * 1.15 - fase) * t
        centro.append((x + px * o, y + py * o, px, py, t, ang))
    def tramo(t0, t1, color):
        izq, der = [], []
        for x, y, px, py, t, _ in centro:
            if t0 - 1e-9 <= t <= t1 + 1e-9:
                hw = ancho * (1 - 0.18 * t) / 2
                izq.append((x + px * hw, y + py * hw))
                der.append((x - px * hw, y - py * hw))
        if len(izq) > 1:
            d.polygon(izq + der[::-1], fill=color)
        return izq, der
    izq, der = tramo(0, 1, BUFANDA)
    for t0, t1 in ((0.70, 0.77), (0.84, 0.91)):
        tramo(t0, t1, RAYA)
    d.line(izq, fill=NEGRO, width=int(w * 0.55), joint="curve")
    d.line(der, fill=NEGRO, width=int(w * 0.55), joint="curve")
    d.line([izq[-1], der[-1]], fill=NEGRO, width=int(w * 0.55))
    # flecos
    x, y, px, py, t, ang = centro[-1]
    hw = ancho * 0.41
    for k in range(5):
        f = -1 + k * 0.5
        bx, by = x + px * hw * f, y + py * hw * f
        ex, ey = _p(bx, by, ang + f * 8, ancho * 0.38)
        d.line([(bx, by), (ex, ey)], fill=BUFANDA_OSC, width=max(2, int(w * 0.4)))


# --- sombreros de época (la bufanda y las gafas no cambian) ---------------

def _samurai(d, cx, cy, r, w, mira):
    casco = [(cx - r * 1.05, cy - r * 0.35), (cx - r * 0.95, cy - r * 0.95),
             (cx, cy - r * 1.22), (cx + r * 0.95, cy - r * 0.95), (cx + r * 1.05, cy - r * 0.35)]
    _poligono(d, casco, (52, 58, 74), NEGRO, w * 0.6)
    for lado_ in (-1, 1):  # faldón
        _poligono(d, [(cx + lado_ * r * 0.95, cy - r * 0.45), (cx + lado_ * r * 1.3, cy - r * 0.1),
                      (cx + lado_ * r * 1.15, cy + r * 0.15), (cx + lado_ * r * 0.88, cy - r * 0.2)],
                  (72, 80, 100), NEGRO, w * 0.5)
    for lado_ in (-1, 1):  # cuernos dorados
        d.line([(cx, cy - r * 1.05), (cx + lado_ * r * 0.55, cy - r * 1.75)],
               fill=(230, 180, 60), width=int(w * 0.9))


def _romano(d, cx, cy, r, w, mira):
    d.chord([cx - r * 1.04, cy - r * 1.12, cx + r * 1.04, cy + r * 0.2], 180, 360,
            fill=(196, 160, 90), outline=NEGRO, width=int(w * 0.6))
    d.chord([cx - r * 0.75, cy - r * 1.75, cx + r * 0.75, cy - r * 0.6], 180, 360,
            fill=(206, 50, 50), outline=NEGRO, width=int(w * 0.5))


def _revisor(d, cx, cy, r, w, mira):
    _poligono(d, [(cx - r * 0.9, cy - r * 0.62), (cx - r * 0.82, cy - r * 1.22),
                  (cx + r * 0.82, cy - r * 1.22), (cx + r * 0.9, cy - r * 0.62)],
              (36, 56, 110), NEGRO, w * 0.6)
    vx = cx + r * 0.55 * mira          # visera hacia donde mira
    _poligono(d, [(cx + r * 0.1 * mira, cy - r * 0.66), (vx + r * 0.6 * mira, cy - r * 0.6),
                  (vx + r * 0.5 * mira, cy - r * 0.48), (cx + r * 0.1 * mira, cy - r * 0.52)],
              NEGRO, NEGRO, 0)
    _elipse(d, cx, cy - r * 0.95, r * 0.12, r * 0.12, fill=(230, 180, 60))


def _soldado(d, cx, cy, r, w, mira):
    d.chord([cx - r * 1.15, cy - r * 1.3, cx + r * 1.15, cy + r * 0.05], 180, 360,
            fill=(96, 110, 70), outline=NEGRO, width=int(w * 0.6))
    d.line([(cx - r * 1.25, cy - r * 0.6), (cx + r * 1.25, cy - r * 0.6)], fill=NEGRO,
           width=int(w * 0.7))


def _pirata(d, cx, cy, r, w, mira):
    _poligono(d, [(cx - r * 1.3, cy - r * 0.7), (cx, cy - r * 1.55), (cx + r * 1.3, cy - r * 0.7),
                  (cx, cy - r * 0.95)], (40, 40, 46), NEGRO, w * 0.5)
    _elipse(d, cx, cy - r * 1.12, r * 0.14, r * 0.12, fill=PIEL)


def _gorro(d, cx, cy, r, w, mira):
    """Gorro de lana de montaña con pompón."""
    d.chord([cx - r * 1.02, cy - r * 1.25, cx + r * 1.02, cy + r * 0.05], 180, 360,
            fill=(60, 120, 200), outline=NEGRO, width=int(w * 0.6))
    d.rounded_rectangle([cx - r * 1.05, cy - r * 0.72, cx + r * 1.05, cy - r * 0.45], radius=r * 0.1,
                        fill=(245, 245, 240), outline=NEGRO, width=int(w * 0.5))
    _elipse(d, cx, cy - r * 1.32, r * 0.22, r * 0.22, fill=(245, 245, 240), outline=NEGRO, w=w * 0.5)


def _oficial(d, cx, cy, r, w, mira):
    """Gorra de plato militar, verde con banda roja (sin insignias reales)."""
    _elipse(d, cx, cy - r * 1.12, r * 1.3, r * 0.36, fill=(92, 104, 70), outline=NEGRO, w=w * 0.6)
    _poligono(d, [(cx - r * 0.92, cy - r * 0.95), (cx + r * 0.92, cy - r * 0.95),
                  (cx + r * 0.94, cy - r * 0.6), (cx - r * 0.94, cy - r * 0.6)], (190, 44, 44), NEGRO, w * 0.5)
    vx = cx + r * 0.55 * mira
    _poligono(d, [(cx + r * 0.05 * mira, cy - r * 0.64), (vx + r * 0.6 * mira, cy - r * 0.58),
                  (vx + r * 0.5 * mira, cy - r * 0.44), (cx + r * 0.05 * mira, cy - r * 0.5)], NEGRO, NEGRO, 0)
    _elipse(d, cx, cy - r * 0.78, r * 0.12, r * 0.12, fill=(230, 180, 60))


def _chistera(d, cx, cy, r, w, mira):
    d.rectangle([cx - r * 0.72, cy - r * 1.95, cx + r * 0.72, cy - r * 0.72], fill=(38, 38, 46), outline=NEGRO,
                width=int(w * 0.5))
    d.rectangle([cx - r * 0.72, cy - r * 1.05, cx + r * 0.72, cy - r * 0.78], fill=(150, 40, 60))
    _elipse(d, cx, cy - r * 0.72, r * 1.2, r * 0.16, fill=(38, 38, 46), outline=NEGRO, w=w * 0.5)


SOMBREROS = {"samurai": _samurai, "romano": _romano, "revisor": _revisor,
             "soldado": _soldado, "pirata": _pirata, "gorro": _gorro, "oficial": _oficial,
             "chistera": _chistera}

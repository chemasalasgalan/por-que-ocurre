"""Short «cuerda»: Simon Yates corta la cuerda de Joe Simpson (Siula Grande, Perú, 1985).

Fuentes (abiertas el 22 dic 2026) en guiones-monigote/BANCO.md:
- https://en.wikipedia.org/wiki/Touching_the_Void_(book)
- https://en.wikipedia.org/wiki/Simon_Yates_(mountaineer)
Nico (con la bufanda) hace de Simon; Joe es el monigote azul. Mismo formato de escenas que short_s1.
"""
from __future__ import annotations

import math

from .personaje import NEGRO, Pose, dibujar
from .short_s1 import ROJO, AMARILLO, _pop, _suave, _t

GANCHO = {"en": ("HE CUT THE ROPE.", "HIS PARTNER WAS ON IT."),
          "es": ("CORTÓ LA CUERDA.", "SU COMPAÑERO COLGABA DE ELLA.")}

# (línea que se dice, escena que empieza con ella; None = sigue la anterior)
GUION = {
    "en": [
        ("This climber cut the rope that was holding his partner.", "gancho"),
        ("Peru, 1985. Joe Simpson and Simon Yates had just climbed a mountain over twenty thousand feet high.", "cima"),
        ("On the way down, Joe fell and broke his leg.", "pierna"),
        ("So Simon lowered him down the mountain, three hundred feet at a time.", "bajada"),
        ("Then Joe went over a cliff and was left hanging in the air.", "colgado"),
        ("Simon couldn't see him or hear him, and he was slowly being pulled down too.", "tiron"),
        ("After more than an hour, he made a choice. He cut the rope.", "corte"),
        ("Joe fell into a deep crevasse. Simon thought he was dead.", "grieta"),
        ("But Joe survived, and crawled for three days back to camp.", "arrastra"),
        ("And Joe has always said he would have done the same.", "final"),
    ],
}

MOSTRAR = {"montaña": "SIULA GRANDE", "altura": "6,344 m"}

EFECTOS = {
    "gancho": [(0.9, "impacto")],
    "cima": [(0.2, "toque"), (0.7, "toque2")],
    "pierna": [(0.45, "impacto")],
    "bajada": [(0.3, "barrido"), (1.4, "barrido")],
    "colgado": [(0.25, "barrido"), (0.8, "toque2")],
    "tiron": [(0.6, "toque"), (1.6, "toque")],
    "corte": [(1.9, "impacto")],
    "grieta": [(0.2, "barrido"), (0.9, "impacto")],
    "arrastra": [(0.5, "toque"), (1.3, "toque"), (2.1, "toque")],
    "final": [(0.6, "impacto")],
}

CIELO_A, CIELO_B = (70, 110, 180), (170, 205, 236)
NIEVE, NIEVE_S = (244, 247, 252), (206, 218, 236)
ROCA = (118, 124, 140)
CUERDA = (240, 150, 40)
JOE = (40, 96, 190)


# --- fondos y figuras ----------------------------------------------------

def _cielo(d, S, noche=0.0):
    for y in range(0, 1920, 12):
        k = y / 1920
        c = [int(a + (b - a) * k) for a, b in zip(CIELO_A, CIELO_B)]
        c = tuple(int(v * (1 - 0.6 * noche)) for v in c)
        d.rectangle([0, y * S, 1080 * S, (y + 12) * S], fill=c)


def _picos(d, S, base=1150):
    d.polygon([(-200 * S, base * S), (250 * S, 640 * S), (700 * S, base * S)], fill=(150, 164, 196))
    d.polygon([(150 * S, 730 * S), (250 * S, 640 * S), (350 * S, 730 * S)], fill=NIEVE)
    d.polygon([(420 * S, base * S), (860 * S, 700 * S), (1300 * S, base * S)], fill=(136, 150, 186))
    d.polygon([(780 * S, 772 * S), (860 * S, 700 * S), (940 * S, 772 * S)], fill=NIEVE)


def _ladera(d, S, x0, y0, x1, y1, fondo=1920):
    """Ladera nevada: borde de (x0, y0) a (x1, y1) y relleno hasta abajo."""
    d.polygon([(x0 * S, y0 * S), (x1 * S, y1 * S), (x1 * S, fondo * S), (x0 * S, fondo * S)], fill=NIEVE)
    d.line([(x0 * S, y0 * S), (x1 * S, y1 * S)], fill=NIEVE_S, width=10 * S)


def _p(x, y, ang, largo):
    a = math.radians(ang)
    return x + math.sin(a) * largo, y + math.cos(a) * largo


def _joe(d, S, cx, cy, r=60, cuerpo=180, brazos=(-30, 30), piernas=((-18, 0), (18, 0)), rota=False,
         cara="normal"):
    """Monigote azul. (cx, cy) = cadera. Ángulos absolutos: 0 abajo, 180 arriba, + hacia la derecha."""
    w = int(r * 0.16 * S)
    cuello = _p(cx, cy, cuerpo, r * 1.55)
    cab = _p(*cuello, cuerpo, r * 1.0)
    for k, (a, b) in enumerate(piernas):
        rod = _p(cx, cy, a, r * 1.05)
        pie = _p(*rod, a + b, r * 1.0)
        color = ROJO if (rota and k == 1) else NEGRO
        d.line([(cx * S, cy * S), (rod[0] * S, rod[1] * S)], fill=NEGRO, width=w)
        d.line([(rod[0] * S, rod[1] * S), (pie[0] * S, pie[1] * S)], fill=color, width=w)
    d.line([(cx * S, cy * S), (cuello[0] * S, cuello[1] * S)], fill=JOE, width=int(w * 2.2))
    hom = _p(cx, cy, cuerpo, r * 1.35)
    for a in brazos:
        codo = _p(*hom, a, r * 0.8)
        mano = _p(*codo, a + 10, r * 0.75)
        d.line([(hom[0] * S, hom[1] * S), (codo[0] * S, codo[1] * S), (mano[0] * S, mano[1] * S)],
               fill=NEGRO, width=w, joint="curve")
    d.ellipse([(cab[0] - r) * S, (cab[1] - r) * S, (cab[0] + r) * S, (cab[1] + r) * S],
              fill=(255, 255, 255), outline=NEGRO, width=w)
    # gorro rojo oscuro, para distinguirlo de Nico
    d.chord([(cab[0] - r * 1.02) * S, (cab[1] - r * 1.25) * S, (cab[0] + r * 1.02) * S, (cab[1] + r * 0.05) * S],
            180, 360, fill=(150, 40, 60), outline=NEGRO, width=int(w * 0.6))
    ox, oy = cab[0], cab[1] + r * 0.1
    if cara == "dolor":
        for lx in (-0.35, 0.35):
            d.line([((ox + lx * r - 12) * S, (oy - 10) * S), ((ox + lx * r + 12) * S, (oy + 4) * S)],
                   fill=NEGRO, width=int(w * 0.6))
            d.line([((ox + lx * r - 12) * S, (oy + 4) * S), ((ox + lx * r + 12) * S, (oy - 10) * S)],
                   fill=NEGRO, width=int(w * 0.6))
        d.ellipse([(ox - r * 0.2) * S, (oy + r * 0.3) * S, (ox + r * 0.2) * S, (oy + r * 0.6) * S], fill=NEGRO)
    else:
        for lx in (-0.35, 0.35):
            d.ellipse([(ox + lx * r - 8) * S, (oy - 10) * S, (ox + lx * r + 8) * S, (oy + 8) * S], fill=NEGRO)
        if cara == "sonrie":
            d.arc([(ox - r * 0.35) * S, (oy + r * 0.05) * S, (ox + r * 0.35) * S, (oy + r * 0.55) * S], 20, 160,
                  fill=NEGRO, width=int(w * 0.6))
        else:
            d.line([((ox - r * 0.2) * S, (oy + r * 0.42) * S), ((ox + r * 0.2) * S, (oy + r * 0.42) * S)],
                   fill=NEGRO, width=int(w * 0.6))
    return {"cabeza": cab, "hombro": hom}


def _nico(d, S, x, suelo, r, pose="de_pie", cara="normal", T=0.0, mira=1, viento=0.6, bote=True):
    from dataclasses import replace
    from .personaje import POSES
    p = POSES[pose] if isinstance(pose, str) else pose
    p = replace(p, bufanda=max(p.bufanda, viento))
    y = suelo - (abs(math.sin(T * 3.2)) * 6 if bote else 0)
    return dibujar(d, x * S, y * S, r * S, p, cara, sombrero="gorro", mira=mira, fase=T * 5.5)


def _cuerda(d, S, pts, ancho=9):
    d.line([(x * S, y * S) for x, y in pts], fill=CUERDA, width=ancho * S, joint="curve")


def _copos(d, S, T, n=40):
    for k in range(n):
        x = (k * 263 + T * 40 * (1 + k % 3)) % 1080
        y = (k * 457 + T * 120 * (1 + k % 2)) % 1500 + 420
        rr = 3 + k % 3
        d.ellipse([(x - rr) * S, (y - rr) * S, (x + rr) * S, (y + rr) * S], fill=(255, 255, 255))


# --- escenas -------------------------------------------------------------

def gancho(d, t, dur, T, S, idioma):
    _cielo(d, S)
    _ladera(d, S, 0, 900, 700, 980)
    d.polygon([(700 * S, 980 * S), (720 * S, 1920 * S), (0, 1920 * S)], fill=NIEVE)
    d.rectangle([700 * S, 980 * S, 1080 * S, 1920 * S], fill=(96, 120, 160))   # vacío bajo el borde
    cortada = t > 0.9

    _nico(d, S, 360, 960, 82, Pose(brazo_i=(60, -40), brazo_d=(75, -30), inclinacion=-14),
          "preocupado" if not cortada else "sorpresa", T, mira=1, bote=False)
    if not cortada:
        _cuerda(d, S, [(470, 830), (700, 975), (760, 1300 + 6 * math.sin(T * 4))])
        _joe(d, S, 760, 1380 + 6 * math.sin(T * 4), 46, cuerpo=180, brazos=(160, 200),
             piernas=((-8, 0), (12, 0)))
        # cuchillo acercándose
        kx = 600 - 60 * _suave(t / 0.8)
        d.polygon([(kx * S, 900 * S), ((kx + 70) * S, 880 * S), ((kx + 70) * S, 905 * S)], fill=(210, 214, 222),
                  outline=NEGRO, width=3 * S)
    else:
        caida = (t - 0.9) * 900
        _cuerda(d, S, [(470, 830), (560, 890)])
        _cuerda(d, S, [(760, 1240 + caida), (750, 1330 + caida)])
        if 1380 + caida < 2100:
            _joe(d, S, 760, 1440 + caida, 46, cuerpo=180, brazos=(150, 210), piernas=((-20, 0), (25, 0)))
        _t(d, S, 600, 820, "SNAP!", 90 * _pop(t, 0.9), ROJO)


def cima(d, t, dur, T, S, idioma):
    _cielo(d, S)
    d.polygon([(-300 * S, 1920 * S), (540 * S, 1200 * S), (1380 * S, 1920 * S)], fill=ROCA)
    d.polygon([(260 * S, 1500 * S), (540 * S, 1200 * S), (820 * S, 1500 * S), (660 * S, 1440 * S),
               (540 * S, 1490 * S), (420 * S, 1430 * S)], fill=NIEVE)
    _nico(d, S, 440, 1270, 76, "brazos_arriba", "risa", T, mira=1, viento=1.0)
    _joe(d, S, 640, 1150, 52, brazos=(160, 210), piernas=((-15, 0), (15, 0)), cara="sonrie")
    _t(d, S, 540, 560, MOSTRAR["montaña"], 76 * _pop(t), AMARILLO)
    _t(d, S, 540, 650, "PERU · 1985", 56)
    if t > 0.6:
        _t(d, S, 850, 830, MOSTRAR["altura"], 80 * _pop(t, 0.6), (255, 255, 255))
    _copos(d, S, T, 20)


def pierna(d, t, dur, T, S, idioma):
    _cielo(d, S)
    _ladera(d, S, 0, 1150, 1080, 1350)
    cae = _suave(t / 0.45)
    if t < 0.45:
        _joe(d, S, 250 + 120 * cae, 1000 + 220 * cae, 70, cuerpo=180 - 70 * cae, brazos=(150, 230))
    else:
        _joe(d, S, 400, 1230, 70, cuerpo=100, brazos=(160, 120), piernas=((40, 0), (70, -40)), rota=True,
             cara="dolor")
        _t(d, S, 330, 900, "CRACK!", 96 * _pop(t, 0.45), ROJO)
    _nico(d, S, 790, 1320, 96, "de_pie", "sorpresa" if t > 0.5 else "normal", T,
          mira=-1)


def bajada(d, t, dur, T, S, idioma):
    _cielo(d, S)
    d.polygon([(0, 700 * S), (1080 * S, 1700 * S), (0, 1920 * S)], fill=NIEVE)
    d.line([(0, 700 * S), (1080 * S, 1700 * S)], fill=NIEVE_S, width=10 * S)
    _nico(d, S, 170, 815, 64, Pose(brazo_i=(70, -40), brazo_d=(80, -30), inclinacion=-16), "serio", T,
          mira=1, bote=False)
    k = 0.15 + 0.7 * _suave(t / max(dur, 0.1))
    jx, jy = 260 + 600 * k, 880 + 555 * k
    _cuerda(d, S, [(245, 755), (jx, jy - 60)])
    _joe(d, S, jx, jy - 30, 52, cuerpo=150, brazos=(130, 170), piernas=((-20, 0), (40, 0)), rota=True)
    _t(d, S, 720, 760, "300 FT", 96 * _pop(t), AMARILLO)
    _t(d, S, 720, 860, "AT A TIME", 52)
    _copos(d, S, T, 25)


def colgado(d, t, dur, T, S, idioma):
    _cielo(d, S)
    d.polygon([(0, 760 * S), (640 * S, 820 * S), (640 * S, 1920 * S), (0, 1920 * S)], fill=NIEVE)
    d.rectangle([600 * S, 820 * S, 660 * S, 1920 * S], fill=ROCA)
    _nico(d, S, 160, 790, 56, Pose(brazo_i=(80, -40), brazo_d=(90, -30), inclinacion=-14), "preocupado", T,
          mira=1, bote=False)
    bal = 18 * math.sin(T * 1.6)
    jx = 760 + bal
    _cuerda(d, S, [(220, 745), (640, 818), (jx, 1150)])
    _joe(d, S, jx, 1260, 46, cuerpo=180, brazos=(150, 200), piernas=((-10, 0), (14, 0)), rota=True, cara="dolor")
    _t(d, S, 900, 600, "?", 160 * _pop(t, 0.7), (255, 255, 255))
    _copos(d, S, T, 30)


def tiron(d, t, dur, T, S, idioma):
    _cielo(d, S, noche=min(0.5, t / dur * 0.5))
    _ladera(d, S, 0, 1230, 1080, 1350)
    baja = 50 * _suave(t / max(dur, 0.1))
    _nico(d, S, 470 + baja, 1300 + baja * 0.1, 92, Pose(brazo_i=(80, -30), brazo_d=(95, -20), inclinacion=-22,
                                                     pierna_i=(60, -40), pierna_d=(75, -50)),
          "preocupado", T, mira=1, bote=False, viento=1.0)
    _cuerda(d, S, [(600 + baja, 1150), (1100, 1250)])
    # asiento de nieve que se desmorona
    for k in range(6):
        x = 330 + k * 40 + baja
        y = 1310 + ((T * 80 + k * 37) % 120)
        d.ellipse([(x - 9) * S, (y - 9) * S, (x + 9) * S, (y + 9) * S], fill=NIEVE_S, outline=NEGRO, width=2 * S)
    _t(d, S, 540, 620, "1+ HOUR", 100 * _pop(t), AMARILLO)
    _copos(d, S, T, 50)


def corte(d, t, dur, T, S, idioma):
    _cielo(d, S, noche=0.5)
    _ladera(d, S, 0, 1100, 1080, 1180)
    cortada = t > 1.9
    if not cortada:
        _cuerda(d, S, [(0, 900), (1080, 900)], ancho=28)
        kx = 540
        ky = 800 + 60 * _suave((t - 0.8) / 1.0)
        d.polygon([((kx - 18) * S, (ky - 220) * S), ((kx + 18) * S, (ky - 220) * S), ((kx + 12) * S, ky * S),
                   ((kx - 30) * S, (ky - 30) * S)], fill=(214, 218, 228), outline=NEGRO, width=5 * S)
        d.rounded_rectangle([(kx - 28) * S, (ky - 330) * S, (kx + 28) * S, (ky - 210) * S], radius=10 * S,
                            fill=(90, 60, 40), outline=NEGRO, width=5 * S)
    else:
        sep = 40 + (t - 1.9) * 500
        _cuerda(d, S, [(0, 900), (540 - sep, 900 + sep * 0.2)], ancho=28)
        _cuerda(d, S, [(540 + sep, 900 + sep * 1.2), (1080, 900 + sep * 1.8)], ancho=28)
        _t(d, S, 540, 700, "CUT.", 130 * _pop(t, 1.9), ROJO)
    _nico(d, S, 200, 1160, 70, "de_pie", "serio", T, mira=1)


def grieta(d, t, dur, T, S, idioma):
    _cielo(d, S, noche=0.4)
    d.rectangle([0, 900 * S, 1080 * S, 1920 * S], fill=NIEVE)
    d.polygon([(380 * S, 900 * S), (700 * S, 900 * S), (600 * S, 1920 * S), (480 * S, 1920 * S)], fill=(30, 50, 90))
    d.polygon([(420 * S, 900 * S), (660 * S, 900 * S), (580 * S, 1920 * S), (500 * S, 1920 * S)], fill=(14, 24, 48))
    caida = 650 * _suave(t / 0.9)
    if caida < 640:
        _joe(d, S, 540, 700 + caida, 44, cuerpo=180, brazos=(140, 220), piernas=((-30, 0), (35, 0)))
    if t > 1.0:
        _nico(d, S, 860, 900, 70, "de_pie", "preocupado", T, mira=-1)
        _t(d, S, 640, 760, "JOE?!", 84 * _pop(t, 1.0), (255, 255, 255))
    _t(d, S, 230, 1100, "200+ FT", 70 * _pop(t, 0.3), AMARILLO)


def arrastra(d, t, dur, T, S, idioma):
    dia = min(3, 1 + int(t / max(dur, 0.1) * 3))
    _cielo(d, S, noche=0.3 if dia == 2 else 0.0)
    _picos(d, S, 1000)
    d.rectangle([0, 1000 * S, 1080 * S, 1920 * S], fill=NIEVE)
    x = 100 + 640 * (t / max(dur, 0.1))
    _joe(d, S, x, 1120, 62, cuerpo=95 + 6 * math.sin(T * 6), brazos=(60 + 20 * math.sin(T * 6), 30),
         piernas=((-80, 0), (-100, 0)), rota=True, cara="dolor")
    d.line([(0, 1190 * S), ((x - 60) * S, 1190 * S)], fill=NIEVE_S, width=14 * S)
    # tienda del campamento a la derecha
    d.polygon([(860 * S, 1180 * S), (960 * S, 1020 * S), (1060 * S, 1180 * S)], fill=(230, 120, 40), outline=NEGRO,
              width=6 * S)
    _t(d, S, 540, 600, f"DAY {dia}", 100 * _pop(t % (dur / 3 or 1)), AMARILLO)
    _t(d, S, 540, 710, "5 MILES", 60)


def final(d, t, dur, T, S, idioma):
    _cielo(d, S)
    _picos(d, S, 1300)
    d.rectangle([0, 1300 * S, 1080 * S, 1920 * S], fill=NIEVE)
    _joe(d, S, 380, 1160, 60, brazos=(-30, 120), piernas=((-15, 0), (15, 0)), cara="sonrie")
    _nico(d, S, 690, 1300, 86, "de_pie", "risa" if t > 0.6 else "normal", T, mira=-1, viento=0.9)
    _t(d, S, 540, 600, "\u201cI'D HAVE DONE", 74 * _pop(t, 0.6), (255, 255, 255))
    _t(d, S, 540, 690, "THE SAME.\u201d", 74 * _pop(t, 0.6), AMARILLO)

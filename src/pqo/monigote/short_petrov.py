"""Short «petrov»: la falsa alarma nuclear soviética del 26 de septiembre de 1983.

Fuentes (abiertas el 22 dic 2026) en guiones-monigote/petrov/publicacion-en.txt.
Las fuentes discrepan en si Petrov avisó a sus superiores: el guion solo dice que lo declaró falsa alarma.
Nico hace de Petrov. Mismo formato de escenas que short_s1.
"""
from __future__ import annotations

import math
from dataclasses import replace

from .personaje import NEGRO, POSES, Pose, dibujar
from .short_s1 import AMARILLO, ROJO, _pop, _suave, _t

BLANCO = (255, 255, 255)
GANCHO = {"en": ("5 NUKES INCOMING.", "HE SAID NO."),
          "es": ("5 MISILES NUCLEARES.", "ÉL DIJO QUE NO.")}

GUION = {
    "en": [
        ("A computer said five nuclear missiles were coming. This man said no.", "gancho"),
        ("September 1983. Stanislav Petrov was on night duty in a secret Soviet bunker.", "bunker"),
        ("The alarm went off. One American missile.", "uno"),
        ("Then four more.", "cinco"),
        ("His job was to warn his superiors. And that could have started a nuclear war.", "telefono"),
        ("But something felt wrong. Why start a war with only five missiles?", "duda"),
        ("So he called it a false alarm, without knowing for sure.", "decision"),
        ("He waited. No missiles came.", "espera"),
        ("The system had been fooled by sunlight on the clouds.", "sol"),
        ("And his reward back then? A reprimand, for his paperwork.", "final"),
    ],
}

CIERRE = {
    "en": {"voz": "Would you have believed the computer? Tell me in the comments.",
           "pantalla": ("WOULD YOU HAVE", "BELIEVED IT?"), "abajo": "SUBSCRIBE FOR MORE STORIES"},
    "es": {"voz": "¿Tú habrías creído al ordenador? Dímelo en los comentarios.",
           "pantalla": ("¿TÚ LO HABRÍAS", "CREÍDO?"), "abajo": "SUSCRÍBETE PARA MÁS HISTORIAS"},
}

EFECTOS = {
    "gancho": [(0.3, "toque2"), (0.7, "toque2"), (1.1, "toque2"), (1.5, "toque2"), (1.9, "toque2")],
    "bunker": [(0.2, "toque")],
    "uno": [(0.1, "silbido"), (1.0, "impacto")],
    "cinco": [(0.1, "toque2"), (0.3, "toque2"), (0.5, "toque2"), (0.7, "impacto")],
    "telefono": [(0.3, "toque"), (0.6, "toque"), (2.6, "impacto")],
    "duda": [(0.4, "toque2")],
    "decision": [(0.9, "impacto")],
    "espera": [(0.3, "toque"), (0.8, "toque"), (1.3, "toque")],
    "sol": [(0.3, "barrido")],
    "final": [(1.2, "impacto")],
}

PARED, PARED_R = (142, 160, 178), (206, 104, 100)
SUELO = (104, 114, 128)
MESA = (120, 92, 66)


def _sala(d, S, T, alarma=False):
    k = 0.5 + 0.5 * math.sin(T * 9) if alarma else 0.0
    c = tuple(int(a + (b - a) * k) for a, b in zip(PARED, PARED_R))
    d.rectangle([0, 0, 1080 * S, 1300 * S], fill=c)
    for x in range(0, 1081, 216):
        d.line([(x * S, 0), (x * S, 1300 * S)], fill=tuple(max(0, v - 14) for v in c), width=5 * S)
    d.rectangle([0, 1300 * S, 1080 * S, 1920 * S], fill=SUELO)
    d.rectangle([0, 1294 * S, 1080 * S, 1308 * S], fill=NEGRO)


def _pantalla(d, S, x0, y0, x1, y1, color=(20, 44, 40)):
    d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=26 * S, fill=(30, 32, 38), outline=NEGRO,
                        width=7 * S)
    d.rounded_rectangle([(x0 + 22) * S, (y0 + 22) * S, (x1 - 22) * S, (y1 - 22) * S], radius=14 * S, fill=color)


def _misil(d, S, x, y, e=1.0, color=(236, 238, 242), fuego=0.0):
    """Misil de punta hacia arriba centrado en (x, y)."""
    def q(px, py):
        return ((x + px * e) * S, (y + py * e) * S)
    if fuego:
        d.polygon([q(-13, 62), q(13, 62), q(0, 92 + 18 * fuego)], fill=(250, 160, 40))
    d.polygon([q(-18, 38), q(-38, 66), q(-18, 62)], fill=ROJO, outline=NEGRO)
    d.polygon([q(18, 38), q(38, 66), q(18, 62)], fill=ROJO, outline=NEGRO)
    d.rectangle([*q(-18, -36), *q(18, 62)], fill=color, outline=NEGRO, width=max(1, int(4 * S * e)))
    d.polygon([q(-18, -36), q(0, -78), q(18, -36)], fill=ROJO, outline=NEGRO)


def _nico(d, S, x, suelo, r, pose="de_pie", cara="normal", T=0.0, mira=1, viento=0.35, bote=True):
    p = POSES[pose] if isinstance(pose, str) else pose
    p = replace(p, bufanda=max(p.bufanda, viento))
    y = suelo - (abs(math.sin(T * 3.2)) * 6 if bote else 0)
    return dibujar(d, x * S, y * S, r * S, p, cara, sombrero="oficial", mira=mira, fase=T * 5.5)


def _telefono(d, S, x, y, T, suena=True):
    dx = 5 * math.sin(T * 40) if suena else 0
    d.rounded_rectangle([(x - 75) * S, (y - 60) * S, (x + 75) * S, y * S], radius=18 * S, fill=ROJO,
                        outline=NEGRO, width=6 * S)
    d.ellipse([(x - 26) * S, (y - 54) * S, (x + 26) * S, (y - 8) * S], fill=BLANCO, outline=NEGRO, width=4 * S)
    yy = y - 84 + (dx if suena else 0)
    d.rounded_rectangle([(x - 95 + dx) * S, (yy - 16) * S, (x + 95 + dx) * S, (yy + 14) * S], radius=14 * S,
                        fill=(170, 36, 36), outline=NEGRO, width=5 * S)
    for lado in (-72, 72):
        d.ellipse([(x + lado - 26 + dx) * S, (yy - 14) * S, (x + lado + 26 + dx) * S, (yy + 30) * S],
                  fill=(170, 36, 36), outline=NEGRO, width=5 * S)


def _mesa(d, S, x0, x1, y):
    d.rectangle([(x0 + 24) * S, y * S, (x0 + 52) * S, 1330 * S], fill=(92, 70, 50), outline=NEGRO, width=5 * S)
    d.rectangle([(x1 - 52) * S, y * S, (x1 - 24) * S, 1330 * S], fill=(92, 70, 50), outline=NEGRO, width=5 * S)
    d.rounded_rectangle([x0 * S, y * S, x1 * S, (y + 34) * S], radius=8 * S, fill=MESA, outline=NEGRO,
                        width=6 * S)


# --- escenas -------------------------------------------------------------

def gancho(d, t, dur, T, S, idioma):
    _sala(d, S, T, alarma=True)
    _pantalla(d, S, 90, 480, 990, 830, (120, 22, 26))
    for k in range(5):
        ini = 0.3 + 0.4 * k
        if t >= ini or t < 0.2:                    # el primer fotograma ya los enseña todos
            _misil(d, S, 200 + 170 * k, 655, 1.35 * (_pop(t, ini, 0.25) if t >= ini else 1), fuego=0.5)
    niega = 10 * math.sin(T * 14) if t > 2.6 else 0
    pose = replace(POSES["brazos_arriba"], cabeza=niega) if t > 2.6 else "de_pie"
    _nico(d, S, 540, 1390, 82, pose, "serio" if t > 2.6 else "sorpresa", T)
    if t > 2.6:
        _t(d, S, 850, 1090, "NO.", 150 * _pop(t, 2.6), AMARILLO)


def bunker(d, t, dur, T, S, idioma):
    d.rectangle([0, 0, 1080 * S, 1920 * S], fill=(16, 22, 46))
    for k in range(40):
        x, y = (k * 197) % 1080, 440 + (k * 131) % 460
        d.ellipse([x * S, y * S, (x + 5) * S, (y + 5) * S], fill=BLANCO)
    d.ellipse([840 * S, 740 * S, 940 * S, 840 * S], fill=(246, 240, 208))
    d.rectangle([0, 960 * S, 1080 * S, 1920 * S], fill=(74, 62, 52))
    d.rectangle([0, 950 * S, 1080 * S, 980 * S], fill=(56, 96, 60))
    # sala bajo tierra
    d.rounded_rectangle([190 * S, 1040 * S, 890 * S, 1410 * S], radius=34 * S, fill=PARED, outline=NEGRO,
                        width=10 * S)
    d.rectangle([500 * S, 900 * S, 580 * S, 1045 * S], fill=(110, 114, 122), outline=NEGRO, width=7 * S)
    _pantalla(d, S, 610, 1110, 850, 1270)
    a = T * 3
    d.line([(730 * S, 1190 * S), ((730 + 60 * math.cos(a)) * S, (1190 + 50 * math.sin(a)) * S)],
           fill=(90, 230, 140), width=6 * S)
    _nico(d, S, 400, 1395, 52, "de_pie", "normal", T, viento=0.2)
    _t(d, S, 540, 560, "SEPT 26, 1983", 84 * _pop(t), AMARILLO)
    _t(d, S, 540, 660, "SOVIET BUNKER", 62)


def _alarma(d, t, T, S, n, desde):
    _sala(d, S, T, alarma=True)
    _pantalla(d, S, 90, 480, 990, 870, (120, 22, 26))
    xs = [540] if n == 1 else [200 + 170 * k for k in range(5)]
    for k, x in enumerate(xs):
        ini = desde + 0.2 * k
        if k == 0 or t >= ini:
            _misil(d, S, x, 620 + 6 * math.sin(T * 8 + k), 1.15, fuego=0.6 + 0.4 * math.sin(T * 20 + k))
    visibles = 1 if n == 1 else 1 + sum(t >= desde + 0.2 * k for k in range(1, 5))
    _t(d, S, 540, 795, f"{visibles} MISSILE" + ("S" if visibles > 1 else ""), 66, BLANCO)


def uno(d, t, dur, T, S, idioma):
    _alarma(d, t, T, S, 1, 0)
    _nico(d, S, 540, 1390, 80, "brazos_arriba", "sorpresa", T, viento=0.7)


def cinco(d, t, dur, T, S, idioma):
    _alarma(d, t, T, S, 5, -0.1)
    _nico(d, S, 540, 1390, 80, "encoge", "preocupado", T, viento=0.7)


def telefono(d, t, dur, T, S, idioma):
    _sala(d, S, T, alarma=True)
    _mesa(d, S, 560, 1010, 1130)
    _telefono(d, S, 785, 1130, T)
    _nico(d, S, 290, 1390, 92, "senala", "preocupado", T, mira=1)
    if t < 2.3:
        _t(d, S, 540, 580, "HIS JOB:", 70, BLANCO)
        _t(d, S, 540, 680, "WARN THEM", 100 * _pop(t), AMARILLO)
    else:
        _t(d, S, 540, 580, "THE RISK:", 70, BLANCO)
        _t(d, S, 540, 680, "NUCLEAR WAR", 100 * _pop(t, 2.3), ROJO)


def duda(d, t, dur, T, S, idioma):
    _sala(d, S, T)
    # globo de pensamiento: cinco misiles y una interrogación
    d.ellipse([250 * S, 480 * S, 1010 * S, 860 * S], fill=BLANCO, outline=NEGRO, width=7 * S)
    for x, y, r in ((400, 890, 26), (365, 950, 16)):
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=BLANCO, outline=NEGRO, width=5 * S)
    for k in range(5):
        _misil(d, S, 400 + 80 * k, 665, 0.95)
    if t > 1.3:
        _t(d, S, 845, 670, "?", 170 * _pop(t, 1.3), ROJO)
        _t(d, S, 700, 1010, "ONLY 5?", 96 * _pop(t, 1.3), AMARILLO)
    _nico(d, S, 270, 1390, 84, "piensa", "picaro" if t > 1.3 else "preocupado", T, mira=1)


def decision(d, t, dur, T, S, idioma):
    _sala(d, S, T)
    _pantalla(d, S, 90, 480, 990, 870, (120, 22, 26))
    for k in range(5):
        _misil(d, S, 200 + 170 * k, 665, 1.25)
    if t > 0.9:
        _t(d, S, 540, 675, "FALSE ALARM", 100 * _pop(t, 0.9), AMARILLO, 14)
    _nico(d, S, 340, 1390, 82, "senala", "serio", T, mira=1)
    if t > 1.8:
        _t(d, S, 740, 1010, "NOT 100% SURE", 58 * _pop(t, 1.8), BLANCO)


def espera(d, t, dur, T, S, idioma):
    _sala(d, S, T)
    d.ellipse([370 * S, 500 * S, 710 * S, 840 * S], fill=BLANCO, outline=NEGRO, width=12 * S)
    for k in range(12):
        a = math.radians(k * 30)
        d.line([((540 + 138 * math.sin(a)) * S, (670 - 138 * math.cos(a)) * S),
                ((540 + 156 * math.sin(a)) * S, (670 - 156 * math.cos(a)) * S)], fill=NEGRO, width=7 * S)
    for vel, lar, gr in ((0.5, 80, 14), (6.0, 125, 9)):
        a = 0.6 + t * vel
        d.line([(540 * S, 670 * S), ((540 + lar * math.sin(a)) * S, (670 - lar * math.cos(a)) * S)], fill=NEGRO,
               width=gr * S)
    fin = t > dur * 0.5
    _nico(d, S, 270, 1390, 84, "encoge" if fin else "de_pie", "risa" if fin else "preocupado", T)
    if fin:
        _t(d, S, 710, 1010, "0 MISSILES", 82 * _pop(t, dur * 0.5), AMARILLO)


def sol(d, t, dur, T, S, idioma):
    for y in range(0, 1300, 10):
        k = y / 1300
        d.rectangle([0, y * S, 1080 * S, (y + 10) * S],
                    fill=tuple(int(a + (b - a) * k) for a, b in zip((14, 18, 44), (90, 140, 206))))
    d.rectangle([0, 1300 * S, 1080 * S, 1920 * S], fill=(74, 128, 84))
    # sol a la izquierda y su reflejo hacia el satélite
    for k in range(12):
        a = math.radians(k * 30 + T * 14)
        d.line([((180 + 100 * math.cos(a)) * S, (640 + 100 * math.sin(a)) * S),
                ((180 + 138 * math.cos(a)) * S, (640 + 138 * math.sin(a)) * S)], fill=AMARILLO, width=12 * S)
    d.ellipse([100 * S, 560 * S, 260 * S, 720 * S], fill=AMARILLO, outline=NEGRO, width=6 * S)
    e = _suave(t / 0.8)
    d.line([(265 * S, 700 * S), ((265 + 275 * e) * S, (700 + 330 * e) * S)], fill=(255, 226, 120), width=16 * S)
    if t > 0.8:
        e2 = _suave((t - 0.8) / 0.6)
        d.line([(540 * S, 1030 * S), ((540 + 270 * e2) * S, (1030 - 350 * e2) * S)], fill=(255, 226, 120),
               width=16 * S)
    for x, y, r in ((400, 1090, 70), (490, 1055, 90), (590, 1060, 84), (680, 1095, 66)):
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=(248, 250, 253))
    # satélite
    d.rectangle([700 * S, 610 * S, 790 * S, 670 * S], fill=(70, 110, 190), outline=NEGRO, width=5 * S)
    d.rectangle([890 * S, 610 * S, 980 * S, 670 * S], fill=(70, 110, 190), outline=NEGRO, width=5 * S)
    d.rounded_rectangle([785 * S, 590 * S, 895 * S, 690 * S], radius=12 * S, fill=(206, 210, 218), outline=NEGRO,
                        width=6 * S)
    if t > 1.4:
        _t(d, S, 840, 530, "MISSILE!", 60 * _pop(t, 1.4), ROJO)
        _t(d, S, 540, 1230, "JUST SUNLIGHT", 92 * _pop(t, 1.4), AMARILLO)


def final(d, t, dur, T, S, idioma):
    _sala(d, S, T)
    y = 1000 - 480 * _suave(t / 0.5)
    d.rounded_rectangle([130 * S, y * S, 650 * S, (y + 470) * S], radius=16 * S, fill=(252, 248, 234),
                        outline=NEGRO, width=6 * S)
    _t(d, S, 390, y + 70, "LOGBOOK", 58, NEGRO, 0)
    for k in range(6):
        d.line([(180 * S, (y + 140 + k * 48) * S), (600 * S, (y + 140 + k * 48) * S)], fill=(196, 196, 190),
               width=8 * S)
    if t > 1.2:
        _t(d, S, 390, y + 260, "REPRIMAND", 70 * _pop(t, 1.2), ROJO, 8)
    _nico(d, S, 830, 1390, 90, "encoge", "sorpresa" if t > 1.2 else "normal", T, mira=-1)

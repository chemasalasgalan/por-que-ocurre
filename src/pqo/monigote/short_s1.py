"""Short S1: el tren que salió 20 segundos antes (Tsukuba Express, noviembre de 2017).

Fuentes en guiones-monigote/BANCO.md. Cada escena recibe (d, t, dur, T, S, idioma):
t = segundos desde que empieza la escena, T = segundos desde el inicio del Short,
S = factor de sobremuestreo. Coordenadas en un lienzo de 1080x1920.
"""
from __future__ import annotations

import math
from dataclasses import replace

from PIL import ImageFont

from pathlib import Path

from .textos_es import TEXTOS
from .personaje import NEGRO, POSES, Pose, dibujar

# publicado el 22 dic 2026 sin el cierre de pregunta; se conserva así para poder rehacerlo igual
CON_CIERRE = False

GANCHO = {"en": ("A TRAIN LEFT EARLY.", "THEY APOLOGIZED."),
          "es": ("UN TREN SALIÓ ANTES.", "Y PIDIERON PERDÓN.")}

# (línea que se dice, escena que empieza con ella; None = sigue la anterior)
GUION = {
    "en": [
        ("In Japan, a train left twenty seconds early, and the company said sorry.", "salida"),
        ("November 2017, the Tsukuba Express, near Tokyo.", "anden"),
        ("The train was due to leave at 9:44 and 40 seconds.", "reloj_previsto"),
        ("It left at 9:44 and 20.", "reloj_real"),
        ("Nobody complained.", "nadie"),
        ("But the company still apologized for the inconvenience.", "disculpa"),
        ("The real problem? The crew hadn't properly checked the departure time.", "puertas"),
        ("For this company, twenty seconds early was still a mistake.", "final"),
    ],
}

# efectos de sonido de cada escena: (segundos desde que empieza, nombre en audio.mezclar)
EFECTOS = {
    "salida": [(0.4, "silbido"), (1.6, "silbido")],
    "anden": [(0.15, "toque")],
    "reloj_previsto": [(0.3, "toque"), (0.8, "toque2"), (1.3, "toque")],
    "reloj_real": [(0.5, "impacto")],
    "nadie": [(0.3, "toque2")],
    "disculpa": [(0.1, "barrido"), (0.75, "impacto")],
    "puertas": [(0.2, "barrido"), (1.0, "impacto")],
    "final": [(1.2, "impacto")],
}

FUENTE = Path(__file__).resolve().parents[3] / "recursos" / "fuentes" / "Inter-Black.otf"
CIELO_A, CIELO_B = (120, 178, 232), (196, 226, 246)
ANDEN = (196, 196, 192)
AMARILLO = (242, 200, 60)
ROJO = (214, 52, 52)
VERDE = (60, 170, 90)


def _f(tam, S):
    return ImageFont.truetype(str(FUENTE), int(tam * S))


IDIOMA = "en"               # lo pone short_bufanda.py; en español, los rótulos salen de textos_es.py


def _t(d, S, x, y, s, tam, color=(255, 255, 255), grosor=8):
    if IDIOMA == "es" and not s.isdigit():
        s = TEXTOS[s]
        ancho = d.textlength(s, font=_f(tam, S)) / S
        tam *= min(1.0, 940 / max(ancho, 1))           # el español ocupa más: se encoge hasta caber
    d.text((x * S, y * S), s, font=_f(tam, S), fill=color, stroke_width=int(grosor * S),
           stroke_fill=NEGRO, anchor="mm")


def _suave(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def _fondo(d, S, suelo=1150):
    for y in range(450, suelo, 10):
        k = (y - 450) / (suelo - 450)
        c = tuple(int(a + (b - a) * k) for a, b in zip(CIELO_A, CIELO_B))
        d.rectangle([0, y * S, 1080 * S, (y + 10) * S], fill=c)
    d.rectangle([0, 0, 1080 * S, 450 * S], fill=CIELO_A)
    # monte nevado al fondo
    d.polygon([(-100 * S, suelo * S), (380 * S, 700 * S), (900 * S, suelo * S)], fill=(150, 166, 200))
    d.polygon([(290 * S, 783 * S), (380 * S, 700 * S), (470 * S, 783 * S)], fill=(246, 248, 252))
    d.rectangle([0, suelo * S, 1080 * S, 1920 * S], fill=ANDEN)
    d.rectangle([0, (suelo - 6) * S, 1080 * S, (suelo + 14) * S], fill=AMARILLO)
    d.rectangle([0, (suelo + 60) * S, 1080 * S, (suelo + 110) * S], fill=(232, 196, 70))
    for x in range(10, 1080, 36):
        d.ellipse([x * S, (suelo + 75) * S, (x + 18) * S, (suelo + 93) * S], fill=(212, 172, 50))
    for y in range(suelo + 200, 1920, 160):
        d.line([(0, y * S), (1080 * S, y * S)], fill=(184, 184, 180), width=4 * S)


def _tren(d, S, x, y=820, largo=980, puertas=0.0):
    d.rounded_rectangle([x * S, y * S, (x + largo) * S, (y + 300) * S], radius=40 * S,
                        fill=(244, 246, 250), outline=NEGRO, width=6 * S)
    d.rectangle([x * S, (y + 200) * S, (x + largo) * S, (y + 232) * S], fill=ROJO)
    n = int(largo // 170)
    for k in range(n):
        wx = x + 40 + k * 170
        d.rounded_rectangle([wx * S, (y + 40) * S, (wx + 110) * S, (y + 140) * S], radius=12 * S,
                            fill=(120, 160, 200), outline=NEGRO, width=4 * S)
    if puertas:  # dos hojas de puerta que se cierran (0 abierta, 1 cerrada)
        cx = x + largo / 2
        hueco = 90 * (1 - puertas)
        for lado in (-1, 1):
            x0 = cx + lado * hueco
            x1 = x0 + lado * 110
            d.rectangle([min(x0, x1) * S, (y + 30) * S, max(x0, x1) * S, (y + 290) * S],
                        fill=(220, 224, 232), outline=NEGRO, width=5 * S)


def _reloj(d, S, cx, cy, rr, segundos, color_seg=ROJO):
    d.ellipse([(cx - rr) * S, (cy - rr) * S, (cx + rr) * S, (cy + rr) * S], fill=(255, 255, 255),
              outline=NEGRO, width=12 * S)
    for k in range(60):
        a = math.radians(k * 6)
        r0 = 0.84 if k % 5 == 0 else 0.9
        d.line([((cx + math.sin(a) * rr * r0) * S, (cy - math.cos(a) * rr * r0) * S),
                ((cx + math.sin(a) * rr * 0.95) * S, (cy - math.cos(a) * rr * 0.95) * S)],
               fill=NEGRO, width=(6 if k % 5 == 0 else 2) * S)
    for ang, lar, gr in (((9 + 44 / 60) * 30, 0.5, 16), (44 * 6 + segundos / 10, 0.75, 11)):
        a = math.radians(ang)
        d.line([(cx * S, cy * S), ((cx + math.sin(a) * rr * lar) * S, (cy - math.cos(a) * rr * lar) * S)],
               fill=NEGRO, width=gr * S)
    a = math.radians(segundos * 6)
    d.line([(cx * S, cy * S), ((cx + math.sin(a) * rr * 0.86) * S, (cy - math.cos(a) * rr * 0.86) * S)],
           fill=color_seg, width=6 * S)
    d.ellipse([(cx - 14) * S, (cy - 14) * S, (cx + 14) * S, (cy + 14) * S], fill=NEGRO)


def _pasajero(d, S, x, suelo, r=34, encoge=0.0):
    g = (110, 110, 118)
    d.ellipse([(x - r) * S, (suelo - 5.2 * r) * S, (x + r) * S, (suelo - 3.2 * r) * S],
              fill=(236, 236, 232), outline=g, width=5 * S)
    d.line([(x * S, (suelo - 3.2 * r) * S), (x * S, (suelo - 1.7 * r) * S)], fill=g, width=7 * S)
    for lx in (-0.5, 0.5):
        d.line([(x * S, (suelo - 1.7 * r) * S), ((x + lx * r) * S, suelo * S)], fill=g, width=7 * S)
        codo = (x + lx * 1.0 * r, suelo - 2.4 * r - encoge * 0.3 * r)
        mano = (x + lx * 1.5 * r, suelo - 2.3 * r - encoge * 1.2 * r)
        d.line([(x * S, (suelo - 2.9 * r) * S), (codo[0] * S, codo[1] * S), (mano[0] * S, mano[1] * S)],
               fill=g, width=7 * S)


def _nico(d, S, x, suelo, r, pose="de_pie", cara="normal", T=0.0, mira=1, viento=0.0, bote=True):
    p = POSES[pose] if isinstance(pose, str) else pose
    p = replace(p, bufanda=max(p.bufanda, viento))
    y = suelo - (abs(math.sin(T * 3.2)) * 6 if bote else 0)
    dibujar(d, x * S, y * S, r * S, p, cara, sombrero="revisor", mira=mira, fase=T * 5.5)


def _pop(t, ini=0.0, dur=0.35):
    x = max(0.0, min(1.0, (t - ini) / dur))
    return 1 + 0.25 * math.sin(x * math.pi) if x < 1 else 1.0


# --- escenas -------------------------------------------------------------

def salida(d, t, dur, T, S, idioma):
    _fondo(d, S)
    x = 120 + 700 * _suave(t / max(dur, 0.1)) ** 1.6
    _tren(d, S, x)
    carrera = Pose(brazo_i=(52, -70), brazo_d=(-58, -64), pierna_i=(-42, 50), pierna_d=(40, 8),
                   inclinacion=12, bufanda=1.0)
    paso = carrera if int(T * 6) % 2 == 0 else replace(carrera, pierna_i=carrera.pierna_d,
                                                        pierna_d=carrera.pierna_i,
                                                        brazo_i=carrera.brazo_d, brazo_d=carrera.brazo_i)
    _nico(d, S, 240 + 40 * math.sin(t * 2), 1400, 92, paso, "sorpresa", T, mira=1, bote=False)


def anden(d, t, dur, T, S, idioma):
    _fondo(d, S)
    _tren(d, S, 50)
    _t(d, S, 540, 560, "NOV 2017", 70 * _pop(t), AMARILLO)
    _t(d, S, 540, 650, "TSUKUBA EXPRESS", 64)
    _nico(d, S, 830, 1400, 92, "senala", "normal", T, mira=-1)


def _escena_reloj(d, t, T, S, seg, etiqueta, color, cara):
    _fondo(d, S)
    _reloj(d, S, 540, 800, 260, seg, color)
    _t(d, S, 540, 1110, etiqueta, 88 * _pop(t), color)
    _nico(d, S, 870, 1400, 80, "senala", cara, T, mira=-1)


def reloj_previsto(d, t, dur, T, S, idioma):
    seg = 40 * _suave(t / 1.2)
    _escena_reloj(d, t, T, S, seg, "9:44:40", VERDE, "normal")


def reloj_real(d, t, dur, T, S, idioma):
    seg = 40 - 20 * _suave(t / 0.5)
    _escena_reloj(d, t, T, S, seg, "9:44:20", ROJO, "sorpresa")
    if t > 0.5:
        _t(d, S, 800, 560, "-20 s", 96 * _pop(t, 0.5), ROJO)


def nadie(d, t, dur, T, S, idioma):
    _fondo(d, S)
    e = _suave(t / 0.6)
    for x in (130, 300, 470):
        _pasajero(d, S, x, 1400, r=50, encoge=e)
    _nico(d, S, 800, 1400, 92, "encoge", "picaro", T, mira=-1)
    _t(d, S, 540, 600, "0 COMPLAINTS" if idioma == "en" else "0 QUEJAS", 80 * _pop(t), AMARILLO)


def siguiente(d, t, dur, T, S, idioma):
    _fondo(d, S)
    x = -1000 + 1050 * _suave(t / 1.6)
    _tren(d, S, x)
    _t(d, S, 540, 600, "+4 MIN", 110 * _pop(t), AMARILLO)
    _nico(d, S, 860, 1400, 88, "de_pie", "normal", T, mira=-1)


def disculpa(d, t, dur, T, S, idioma):
    _fondo(d, S)
    y = 1200 - 650 * _suave(t / 0.7)
    d.rounded_rectangle([120 * S, y * S, 700 * S, (y + 520) * S], radius=20 * S, fill=(255, 252, 240),
                        outline=NEGRO, width=6 * S)
    _t(d, S, 410, y + 90, "WE APOLOGIZE" if idioma == "en" else "PEDIMOS PERDÓN", 52, NEGRO, 0)
    for k in range(6):
        d.line([(180 * S, (y + 180 + k * 48) * S), (640 * S, (y + 180 + k * 48) * S)], fill=(190, 190, 190),
               width=8 * S)
    d.ellipse([550 * S, (y + 400) * S, 660 * S, (y + 510) * S], fill=ROJO)
    inc = 38 * _suave((t - 0.8) / 0.6)
    _nico(d, S, 850, 1400, 84, Pose(brazo_i=(-8, 0), brazo_d=(8, 0), inclinacion=inc), "serio", T,
          mira=-1, bote=False)


def puertas(d, t, dur, T, S, idioma):
    _fondo(d, S)
    _tren(d, S, 50, puertas=_suave(t / 1.2))
    _reloj(d, S, 880, 620, 110, 20)
    if t > 1.0:
        k = _pop(t, 1.0)
        d.line([(800 * S, 540 * S), (960 * S, 700 * S)], fill=ROJO, width=int(20 * k) * S)
        d.line([(960 * S, 540 * S), (800 * S, 700 * S)], fill=ROJO, width=int(20 * k) * S)
    _nico(d, S, 210, 1400, 88, "piensa", "preocupado", T, mira=1)


def final(d, t, dur, T, S, idioma):
    _fondo(d, S)
    _reloj(d, S, 300, 760, 170, 20)
    _t(d, S, 300, 1000, "20 s", 80, ROJO)
    _nico(d, S, 740, 1400, 96, "brazos_arriba" if t > 1.2 else "de_pie", "picaro", T, mira=-1, viento=0.9)

"""Short «emus»: la guerra del emú (Australia Occidental, noviembre-diciembre de 1932).

Fuentes en guiones-monigote/emus/publicacion-en.txt. Sin animales heridos en pantalla. No se dan cifras de
emús muertos: están discutidas. Nico hace del mayor Meredith.
"""
from __future__ import annotations

import math

from .comun import BLANCO, cielo, nico, paso
from .personaje import NEGRO
from .short_s1 import AMARILLO, ROJO, _pop, _suave, _t

GANCHO = {"en": ("SOLDIERS VS. BIRDS.", "THE BIRDS WON."), "es": ("SOLDADOS CONTRA PÁJAROS.", "GANARON LOS PÁJAROS.")}

GUION = {
    "en": [
        ("Australia once sent machine guns to fight birds. And the birds won.", "gancho"),
        ("It was 1932. Around twenty thousand emus were invading the wheat fields.", "trigo"),
        ("So the army sent three men, two machine guns, and ten thousand bullets.", "ejercito"),
        ("In one ambush, the gun jammed, and the emus just ran.", "atasco"),
        ("Then they put a gun on a truck. The emus were faster.", "camion"),
        ("Within a week, the soldiers were pulled out.", "retirada"),
        ("They came back and tried for weeks. It didn't solve the problem.", "segunda"),
        ("Even their own commander compared the emus to tanks.", "final"),
    ],
}

CIERRE = {
    "en": {"voz": "Who would you have bet on? Tell me in the comments.",
           "pantalla": ("WHO WOULD YOU", "HAVE BET ON?"), "abajo": "SUBSCRIBE FOR MORE STORIES"},
    "es": {"voz": "¿Tú por quién habrías apostado? Dímelo en los comentarios.",
           "pantalla": ("¿POR QUIÉN", "HABRÍAS APOSTADO?"), "abajo": "SUSCRÍBETE PARA MÁS HISTORIAS"},
}

EFECTOS = {
    "gancho": [(0.5, "toque2"), (0.7, "toque2"), (2.6, "impacto")],
    "trigo": [(0.2, "toque"), (1.6, "impacto")],
    "ejercito": [(0.6, "toque"), (1.3, "toque"), (2.2, "impacto")],
    "atasco": [(1.0, "impacto"), (1.6, "barrido")],
    "camion": [(0.2, "barrido"), (1.8, "silbido")],
    "retirada": [(0.8, "impacto")],
    "segunda": [(0.3, "toque"), (0.8, "toque"), (1.3, "toque"), (2.0, "impacto")],
    "final": [(1.2, "impacto")],
}

TIERRA, TRIGO = (206, 128, 74), (232, 190, 84)


def _campo(d, S, suelo=1150, trigo=False):
    cielo(d, S, (96, 166, 226), (236, 226, 190), suelo)
    d.ellipse([930 * S, 790 * S, 1040 * S, 900 * S], fill=(250, 214, 90))
    d.rectangle([0, suelo * S, 1080 * S, 1920 * S], fill=TIERRA)
    if trigo:
        d.rectangle([0, (suelo - 20) * S, 1080 * S, (suelo + 90) * S], fill=TRIGO)
        for x in range(0, 1080, 22):
            h = 46 + (x * 7) % 26
            d.line([(x * S, (suelo + 40) * S), ((x + 5) * S, (suelo - h) * S)], fill=(206, 158, 54), width=6 * S)
            d.ellipse([(x - 2) * S, (suelo - h - 22) * S, (x + 12) * S, (suelo - h + 8) * S], fill=TRIGO,
                      outline=(170, 124, 40), width=2 * S)


def _emu(d, S, x, suelo, e=1.0, mira=1, T=0.0, corre=False, casco=False):
    """Emú de dibujos: cuerpo redondo y marrón, cuello largo y ojos grandes."""
    def q(px, py):
        return ((x + px * mira * e) * S, (suelo + py * e) * S)

    def ov(px, py, rx, ry, **k):
        c = q(px, py)
        d.ellipse([c[0] - rx * e * S, c[1] - ry * e * S, c[0] + rx * e * S, c[1] + ry * e * S], **k)
    g = max(2, int(9 * e * S))
    fase = T * 16 if corre else 0
    for k in (0, 1):
        b = 34 * math.sin(fase + k * math.pi) if corre else (-12 if k else 12)
        alto = max(0, 22 * math.cos(fase + k * math.pi)) if corre else 0
        d.line([q(0, -105), q(b * 0.3 - 10, -58), q(b, -alto)], fill=(70, 62, 60), width=g, joint="curve")
        d.line([q(b, -alto), q(b + 24, -alto)], fill=(70, 62, 60), width=g)
    d.line([q(48, -165), q(72, -230), q(78, -290)], fill=NEGRO, width=int(34 * e * S), joint="curve")
    d.line([q(48, -165), q(72, -230), q(78, -290)], fill=(120, 140, 160), width=int(24 * e * S), joint="curve")
    ov(0, -145, 84, 58, fill=(112, 82, 60), outline=NEGRO, width=max(2, int(6 * e * S)))
    for k in range(5):
        d.line([q(-66 + k * 22, -150), q(-86 + k * 22, -112)], fill=(82, 58, 42), width=max(2, int(6 * e * S)))
    d.polygon([q(100, -304), q(146, -290), q(100, -278)], fill=(60, 56, 60), outline=NEGRO)
    ov(80, -296, 32, 28, fill=(70, 62, 62), outline=NEGRO, width=max(2, int(5 * e * S)))
    ov(90, -302, 11, 12, fill=BLANCO)
    ov(94, -301, 5, 6, fill=NEGRO)
    if casco:
        c = q(78, -312)
        d.chord([c[0] - 42 * e * S, c[1] - 34 * e * S, c[0] + 42 * e * S, c[1] + 34 * e * S], 180, 360,
                fill=(96, 110, 70), outline=NEGRO, width=max(2, int(5 * e * S)))


def _arma(d, S, x, y, e=1.0, atascada=False, T=0.0):
    """Ametralladora de juguete sobre trípode, apuntando a la derecha."""
    def q(px, py):
        return ((x + px * e) * S, (y + py * e) * S)
    g = int(9 * e * S)
    for px in (-46, 0, 46):
        d.line([q(0, 0), q(px, 84)], fill=NEGRO, width=g)
    d.rounded_rectangle([*q(-70, -26), *q(34, 14)], radius=8 * S, fill=(92, 98, 104), outline=NEGRO, width=int(5 * S))
    d.rounded_rectangle([*q(34, -20), *q(150, 6)], radius=8 * S, fill=(120, 126, 132), outline=NEGRO, width=int(5 * S))
    d.ellipse([*q(-42, -48), *q(14, -20)], fill=(70, 76, 82), outline=NEGRO, width=int(4 * S))
    if atascada:
        for k in range(4):
            r = 18 + 10 * k
            cx, cy = q(10 + 9 * math.sin(T * 3 + k), -70 - 44 * k)
            d.ellipse([cx - r * S, cy - r * S, cx + r * S, cy + r * S], fill=(210, 210, 210))


def _camion(d, S, x, y, T):
    tr = 6 * math.sin(T * 30)
    d.rounded_rectangle([(x - 200) * S, (y - 130 + tr) * S, (x + 60) * S, (y - 40 + tr) * S], radius=10 * S,
                        fill=(110, 124, 84), outline=NEGRO, width=6 * S)
    d.rounded_rectangle([(x + 60) * S, (y - 200 + tr) * S, (x + 200) * S, (y - 40 + tr) * S], radius=22 * S,
                        fill=(126, 140, 96), outline=NEGRO, width=6 * S)
    d.rectangle([(x + 95) * S, (y - 178 + tr) * S, (x + 178) * S, (y - 118 + tr) * S], fill=(190, 220, 236),
                outline=NEGRO, width=5 * S)
    for wx in (-130, 130):
        d.ellipse([(x + wx - 48) * S, (y - 76) * S, (x + wx + 48) * S, (y + 20) * S], fill=(50, 50, 54), outline=NEGRO,
                  width=6 * S)
        a = T * 14
        d.line([((x + wx - 36 * math.cos(a)) * S, (y - 28 - 36 * math.sin(a)) * S),
                ((x + wx + 36 * math.cos(a)) * S, (y - 28 + 36 * math.sin(a)) * S)], fill=(190, 190, 190), width=8 * S)
    for k in range(4):
        r = 22 + 12 * k
        px = x - 230 - 56 * k - (T * 60) % 30
        d.ellipse([(px - r) * S, (y - 10 - r) * S, (px + r) * S, (y - 10 + r) * S], fill=(228, 176, 128))


# --- escenas -------------------------------------------------------------

def gancho(d, t, dur, T, S, idioma):
    _campo(d, S)
    _arma(d, S, 330, 1290, 1.1)
    nico(d, S, 180, 1390, 80, "senala" if t < 2.4 else "encoge", "serio" if t < 2.4 else "sorpresa", T, sombrero="soldado")
    for k, (x, y) in enumerate(((700, 1260), (900, 1300), (760, 1400))):
        _emu(d, S, x, y, 1.0, -1, T + k, corre=False, casco=False)
    if t > 2.6:
        _t(d, S, 700, 760, "0 - 1", 130 * _pop(t, 2.6), AMARILLO)


def trigo(d, t, dur, T, S, idioma):
    _campo(d, S, trigo=True)
    for k in range(7):
        x = 1180 - ((t * 260 + k * 190) % 1330)
        _emu(d, S, x, 1290 + (k % 3) * 50, 0.8, -1, T + k * 0.3, corre=True)
    _t(d, S, 540, 560, "AUSTRALIA, 1932", 76 * _pop(t), BLANCO)
    if t > 1.6:
        _t(d, S, 540, 690, "~20,000 EMUS", 104 * _pop(t, 1.6), AMARILLO)


def ejercito(d, t, dur, T, S, idioma):
    _campo(d, S)
    nico(d, S, 230, 1390, 84, "de_pie", "serio", T, sombrero="soldado")
    nico_x = ((470, 60), (640, 60))
    for x, r in nico_x:
        _soldado(d, S, x, 1390, r)
    _arma(d, S, 780, 1310, 0.95)
    if t > 1.3:
        _arma(d, S, 880, 1190, 0.8)
    _t(d, S, 540, 540, "3 MEN", 84 * _pop(t, 0.5), BLANCO)
    if t > 1.3:
        _t(d, S, 540, 640, "2 MACHINE GUNS", 84 * _pop(t, 1.3), BLANCO)
    if t > 2.2:
        _t(d, S, 540, 750, "10,000 BULLETS", 92 * _pop(t, 2.2), AMARILLO)


def _soldado(d, S, x, suelo, r):
    from .comun import figurante
    figurante(d, S, x, suelo, r, ropa=(120, 128, 84), sombrero=(110, 118, 78))


def atasco(d, t, dur, T, S, idioma):
    _campo(d, S)
    roto = t > 1.0
    _arma(d, S, 330, 1290, 1.2, atascada=roto, T=T)
    nico(d, S, 170, 1390, 80, "encoge" if roto else "senala", "sorpresa" if roto else "serio", T, sombrero="soldado")
    for k in range(3):
        x = 640 + 150 * k + (max(0, t - 1.4) * 420)
        _emu(d, S, x, 1300 + 40 * (k % 2), 0.95, 1 if t > 1.4 else -1, T + k, corre=t > 1.4)
    if roto:
        _t(d, S, 540, 620, "JAMMED!", 120 * _pop(t, 1.0), ROJO)


def camion(d, t, dur, T, S, idioma):
    _campo(d, S)
    for k in range(6):
        x = 1080 - ((T * 900 + k * 220) % 1300)
        d.line([(x * S, (1450 + 60 * (k % 3)) * S), ((x + 90) * S, (1450 + 60 * (k % 3)) * S)], fill=(180, 106, 60),
               width=8 * S)
    _arma(d, S, 220, 1160, 0.8)
    nico(d, S, 130, 1250, 56, "senala", "preocupado", T, sombrero="soldado", viento=1.0)
    _camion(d, S, 300, 1370, T)
    x = 640 + 260 * _suave(t / max(dur, 0.1))
    _emu(d, S, x, 1370, 1.05, 1, T, corre=True)
    _emu(d, S, x - 60, 1300, 0.85, 1, T + 0.4, corre=True)
    if t > 1.8:
        _t(d, S, 540, 620, "TOO SLOW!", 112 * _pop(t, 1.8), AMARILLO)


def retirada(d, t, dur, T, S, idioma):
    _campo(d, S)
    x = 480 - 240 * _suave(t / max(dur, 0.1))
    nico(d, S, x, 1390, 84, paso(T), "preocupado", T, mira=-1, viento=1.0, bote=False, sombrero="soldado")
    _emu(d, S, 820, 1390, 1.25, -1, T)
    _t(d, S, 540, 560, "WITHIN A WEEK", 80 * _pop(t), BLANCO)
    if t > 0.8:
        _t(d, S, 540, 670, "RETREAT!", 116 * _pop(t, 0.8), ROJO)


def segunda(d, t, dur, T, S, idioma):
    _campo(d, S)
    for k in range(9):
        _emu(d, S, 130 + 105 * k, 1170 + (k % 2) * 40, 0.62, 1 if k % 2 else -1, T + k)
    _arma(d, S, 430, 1325, 0.8)
    nico(d, S, 270, 1395, 66, "manos_cadera", "preocupado", T, sombrero="soldado")
    _t(d, S, 540, 560, "ROUND 2", 96 * _pop(t), BLANCO)
    if t > 2.0:
        _t(d, S, 540, 680, "STILL HERE", 104 * _pop(t, 2.0), AMARILLO)


def final(d, t, dur, T, S, idioma):
    _campo(d, S)
    # emú con casco asomando de un tanque de dibujos
    _emu(d, S, 640, 1300, 1.25, 1, T, casco=True)
    d.rounded_rectangle([520 * S, 1120 * S, 800 * S, 1240 * S], radius=40 * S, fill=(120, 134, 90), outline=NEGRO,
                        width=7 * S)
    d.rounded_rectangle([780 * S, 1155 * S, 990 * S, 1190 * S], radius=10 * S, fill=(120, 134, 90), outline=NEGRO,
                        width=6 * S)
    d.rounded_rectangle([430 * S, 1230 * S, 900 * S, 1330 * S], radius=24 * S, fill=(104, 118, 76), outline=NEGRO,
                        width=7 * S)
    d.rounded_rectangle([410 * S, 1310 * S, 920 * S, 1400 * S], radius=45 * S, fill=(60, 60, 64), outline=NEGRO,
                        width=7 * S)
    for k in range(5):
        x = 470 + 98 * k
        d.ellipse([(x - 32) * S, 1323 * S, (x + 32) * S, 1387 * S], fill=(150, 150, 150), outline=NEGRO, width=5 * S)
    nico(d, S, 210, 1390, 84, "encoge", "sorpresa", T, sombrero="soldado")
    if t > 1.2:
        _t(d, S, 540, 620, "LIKE TANKS", 116 * _pop(t, 1.2), AMARILLO)

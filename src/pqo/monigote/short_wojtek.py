"""Short «wojtek»: el oso que fue soldado del ejército polaco (1942-1944).

Guion S4 de guiones-monigote/BANCO.md. Fuentes en guiones-monigote/wojtek/publicacion-en.txt. Lo de las cajas de
munición se cuenta como testimonio («witnesses say»). Sin combates ni heridos en pantalla.
"""
from __future__ import annotations

import math

from .comun import BLANCO, cielo, figurante, nico, nube
from .personaje import NEGRO
from .short_s1 import AMARILLO, ROJO, VERDE, _pop, _suave, _t

GANCHO = {"en": ("THIS SOLDIER", "WAS A BEAR."), "es": ("ESTE SOLDADO", "ERA UN OSO.")}

GUION = {
    "en": [
        ("This soldier was a bear. Officially.", "gancho"),
        ("In 1942, Polish soldiers in Iran adopted an orphaned bear cub, and named him Voytek.", "cachorro"),
        ("Then the company went to Italy. To go with them, he had to be enlisted.", "barco"),
        ("So they did it. They enlisted the bear.", "alistado"),
        ("He became a private, with his own number.", "numero"),
        ("In 1944, at Monte Cassino, witnesses say he carried crates of artillery shells.", "cajas"),
        ("He was promoted to corporal.", "cabo"),
        ("And his company's new badge? A bear carrying a shell.", "insignia"),
    ],
}

# así suena en la voz; en los subtítulos, bien escrito
SE_ESCRIBE = {"Voytek.": "Wojtek."}

CIERRE = {
    "en": {"voz": "Would you serve with a bear? Tell me in the comments.",
           "pantalla": ("WOULD YOU SERVE", "WITH A BEAR?"), "abajo": "SUBSCRIBE FOR MORE STORIES"},
    "es": {"voz": "¿Tú servirías con un oso? Dímelo en los comentarios.",
           "pantalla": ("¿TÚ SERVIRÍAS", "CON UN OSO?"), "abajo": "SUSCRÍBETE PARA MÁS HISTORIAS"},
}

EFECTOS = {
    "gancho": [(0.4, "toque"), (1.5, "impacto")],
    "cachorro": [(0.2, "toque"), (2.4, "toque2")],
    "barco": [(0.3, "silbido"), (2.2, "impacto")],
    "alistado": [(1.0, "impacto")],
    "numero": [(0.3, "toque"), (1.2, "toque2")],
    "cajas": [(0.3, "toque"), (1.4, "toque"), (2.4, "toque")],
    "cabo": [(0.7, "impacto")],
    "insignia": [(0.2, "barrido"), (1.5, "impacto")],
}

PELO, PELO_OSC, HOCICO = (134, 88, 52), (104, 66, 38), (206, 164, 118)
CAQUI, MADERA = (120, 128, 84), (186, 138, 84)


def _oso(d, S, x, suelo, e=1.0, brazos="abajo", gorra=False, galones=0, T=0.0, paso=False, cara="sonrie"):
    """Oso de pie, de frente, con los pies en `suelo`; mide unos 400 px con e=1. Devuelve el punto entre las manos."""
    def q(px, py):
        return ((x + px * e) * S, (suelo + py * e) * S)

    def ov(px, py, rx, ry, color, borde=6):
        d.ellipse([*q(px - rx, py - ry), *q(px + rx, py + ry)], fill=color, outline=NEGRO if borde else None,
                  width=max(1, int(borde * e * S)))

    def brazo(px0, py0, px1, py1):
        for ancho, color in ((62, NEGRO), (50, PELO)):
            d.line([q(px0, py0), q(px1, py1)], fill=color, width=int(ancho * e * S))
            for px, py in ((px0, py0), (px1, py1)):
                r = ancho / 2
                d.ellipse([*q(px - r, py - r), *q(px + r, py + r)], fill=color)

    for lado in (-1, 1):
        alza = max(0, 20 * math.sin(T * 9 + (0 if lado > 0 else math.pi))) if paso else 0
        ov(52 * lado, -34 - alza, 46, 38, PELO_OSC)
    if brazos == "abajo":
        for lado in (-1, 1):
            brazo(82 * lado, -200, 112 * lado, -112)
    ov(0, -140, 104, 116, PELO)
    ov(0, -122, 66, 78, HOCICO, 0)
    for lado in (-1, 1):
        ov(62 * lado, -372, 28, 28, PELO)
        ov(62 * lado, -372, 13, 13, HOCICO, 0)
    ov(0, -304, 88, 80, PELO)
    ov(0, -280, 42, 32, HOCICO, 4)
    ov(0, -297, 15, 10, NEGRO, 0)
    for lado in (-1, 1):
        ov(34 * lado, -326, 9, 12, NEGRO, 0)
        ov(34 * lado + 3, -330, 3, 4, BLANCO, 0)
    g = max(2, int(5 * e * S))
    if cara == "sonrie":
        d.arc([*q(-20, -294), *q(20, -262)], 20, 160, fill=NEGRO, width=g)
    else:
        d.ellipse([*q(-9, -278), *q(9, -260)], fill=NEGRO)
    if gorra:
        d.polygon([q(-74, -372), q(-54, -424), q(66, -424), q(76, -372)], fill=CAQUI, outline=NEGRO, width=g)
        d.line([q(-74, -374), q(76, -374)], fill=NEGRO, width=int(9 * e * S))
    manos = q(0, -170)
    if brazos == "carga":
        for lado in (-1, 1):
            brazo(82 * lado, -205, 60 * lado, -128)
    elif brazos == "saluda":
        brazo(-82, -200, -112, -112)
        brazo(84, -205, 146, -262)
        brazo(146, -262, 92, -348)
    for k in range(galones):
        y = -186 + 24 * k
        d.line([q(-124, y), q(-100, y + 20), q(-76, y)], fill=AMARILLO, width=int(12 * e * S), joint="curve")
    return manos


def _caja(d, S, x, y, w=190, h=110):
    d.rectangle([(x - w / 2) * S, (y - h / 2) * S, (x + w / 2) * S, (y + h / 2) * S], fill=MADERA, outline=NEGRO,
                width=6 * S)
    for k in (-1, 1):
        d.line([((x - w / 2) * S, (y + k * h / 6) * S), ((x + w / 2) * S, (y + k * h / 6) * S)], fill=(150, 106, 60),
               width=5 * S)


def _soldado(d, S, x, suelo, r=60, cara="sonrie", brazo=20):
    figurante(d, S, x, suelo, r, ropa=CAQUI, sombrero=(110, 118, 78), brazo=brazo, cara=cara)


def _campo(d, S, suelo=1150, tierra=(214, 180, 122), arriba=(110, 176, 230), abajo=(240, 226, 190), montes=True):
    cielo(d, S, arriba, abajo, suelo)
    if montes:
        d.polygon([(-80 * S, suelo * S), (240 * S, 880 * S), (560 * S, suelo * S)], fill=(188, 162, 128))
        d.polygon([(380 * S, suelo * S), (780 * S, 820 * S), (1180 * S, suelo * S)], fill=(172, 146, 114))
    d.rectangle([0, suelo * S, 1080 * S, 1920 * S], fill=tierra)


def _papel(d, S, x0, y0, x1, y1):
    d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=18 * S, fill=(248, 240, 220), outline=NEGRO,
                        width=7 * S)


# --- escenas -------------------------------------------------------------

def gancho(d, t, dur, T, S, idioma):
    _campo(d, S)
    _soldado(d, S, 170, 1390, 62, "recta")
    _soldado(d, S, 900, 1390, 62, "recta")
    _oso(d, S, 560, 1400, 1.3, "saluda", gorra=True, T=T)
    nico(d, S, 340, 1400, 58, "encoge", "sorpresa", T, sombrero="soldado")
    if t > 1.5:
        _t(d, S, 540, 620, "OFFICIALLY.", 108 * _pop(t, 1.5), AMARILLO)


def cachorro(d, t, dur, T, S, idioma):
    _campo(d, S)
    d.ellipse([890 * S, 560 * S, 1010 * S, 680 * S], fill=(250, 214, 90))
    _soldado(d, S, 860, 1390, 66)
    nico(d, S, 230, 1390, 84, "senala", "risa", T, sombrero="soldado")
    _oso(d, S, 560, 1390 - 10 * abs(math.sin(T * 5)), 0.62, T=T)
    _t(d, S, 540, 540, "IRAN, 1942", 88 * _pop(t), BLANCO)
    if t > 2.4:
        _t(d, S, 540, 680, "WOJTEK", 124 * _pop(t, 2.4), AMARILLO)


def barco(d, t, dur, T, S, idioma):
    cielo(d, S, (120, 184, 232), (214, 236, 246), 1200)
    nube(d, S, 220, 720, 0.9)
    d.rectangle([0, 1200 * S, 1080 * S, 1920 * S], fill=(52, 116, 168))
    y = 8 * math.sin(T * 1.6)
    d.polygon([(430 * S, (1010 + y) * S), (1180 * S, (1010 + y) * S), (1180 * S, (1240 + y) * S),
               (520 * S, (1240 + y) * S)], fill=(126, 136, 146), outline=NEGRO, width=8 * S)
    d.rectangle([700 * S, (850 + y) * S, 1000 * S, (1010 + y) * S], fill=(236, 238, 240), outline=NEGRO, width=7 * S)
    d.rectangle([800 * S, (730 + y) * S, 880 * S, (850 + y) * S], fill=ROJO, outline=NEGRO, width=7 * S)
    for k in range(3):
        cx = 750 + 100 * k
        d.ellipse([(cx - 24) * S, (906 + y) * S, (cx + 24) * S, (954 + y) * S], fill=(150, 200, 230), outline=NEGRO,
                  width=5 * S)
    d.rectangle([0, 1330 * S, 1080 * S, 1920 * S], fill=(176, 160, 138))
    d.rectangle([0, 1322 * S, 1080 * S, 1342 * S], fill=NEGRO)
    nico(d, S, 160, 1420, 72, "encoge", "preocupado", T, sombrero="soldado")
    _oso(d, S, 400, 1420, 0.85, T=T, cara="o" if t > 2.2 else "sonrie")
    _t(d, S, 540, 540, "TO ITALY", 92 * _pop(t), BLANCO)
    if t > 2.2:
        _t(d, S, 540, 660, "ENLIST FIRST!", 104 * _pop(t, 2.2), ROJO)


def alistado(d, t, dur, T, S, idioma):
    _campo(d, S, montes=False, tierra=(150, 128, 98), arriba=(226, 214, 186), abajo=(238, 228, 204))
    _oso(d, S, 720, 1330, 1.1, gorra=t > 1.0, T=T)
    nico(d, S, 250, 1330, 80, "senala", "picaro", T, sombrero="oficial")
    d.rectangle([90 * S, 1240 * S, 990 * S, 1300 * S], fill=MADERA, outline=NEGRO, width=7 * S)
    for px in (130, 910):
        d.rectangle([px * S, 1300 * S, (px + 40) * S, 1430 * S], fill=(150, 106, 60), outline=NEGRO, width=6 * S)
    if t > 1.0:
        _t(d, S, 540, 620, "ENLISTED!", 122 * _pop(t, 1.0), VERDE)


def numero(d, t, dur, T, S, idioma):
    _campo(d, S, montes=False, tierra=(150, 128, 98), arriba=(226, 214, 186), abajo=(238, 228, 204))
    _papel(d, S, 180, 500, 900, 1130)
    d.rectangle([250 * S, 640 * S, 490 * S, 900 * S], fill=(196, 220, 234), outline=NEGRO, width=6 * S)
    _oso(d, S, 370, 896, 0.55, gorra=True, T=0)
    for k in range(3):
        ancho = (330, 270, 300)[k]
        d.line([(540 * S, (680 + 70 * k) * S), ((540 + ancho) * S, (680 + 70 * k) * S)], fill=(160, 150, 130),
               width=10 * S)
    _t(d, S, 540, 570, "NAME: WOJTEK", 58, AMARILLO, 7)
    if t > 0.3:
        _t(d, S, 540, 975, "RANK: PRIVATE", 66 * _pop(t, 0.3), BLANCO, 7)
    if t > 1.2:
        _t(d, S, 540, 1065, "OWN NUMBER", 66 * _pop(t, 1.2), BLANCO, 7)
    nico(d, S, 120, 1410, 58, "brazos_arriba", "risa", T, sombrero="soldado")
    _oso(d, S, 780, 1410, 0.62, "saluda", gorra=True, T=T)


def cajas(d, t, dur, T, S, idioma):
    _campo(d, S, tierra=(134, 146, 96), arriba=(150, 170, 190), abajo=(222, 220, 206))
    for k in range(3):
        _caja(d, S, 930, 1360 - 104 * k, 200, 100)
    x = 210 + 440 * _suave(t / max(dur, 0.1))
    nico(d, S, 110, 1400, 58, "senala", "sorpresa", T, sombrero="soldado")
    mx, my = _oso(d, S, x + 40, 1410, 1.0, "carga", gorra=True, T=T, paso=True)
    _caja(d, S, mx / S, my / S + 40, 210, 116)
    _t(d, S, 540, 540, "MONTE CASSINO, 1944", 70 * _pop(t), BLANCO)
    if t > 1.4:
        _t(d, S, 540, 650, "WITNESSES SAY...", 80 * _pop(t, 1.4), AMARILLO)


def cabo(d, t, dur, T, S, idioma):
    _campo(d, S)
    _soldado(d, S, 890, 1390, 62, brazo=140)
    nico(d, S, 200, 1390, 78, "brazos_arriba", "risa", T, sombrero="soldado")
    _oso(d, S, 560, 1400, 1.25, "saluda", gorra=True, galones=2 if t > 0.7 else 0, T=T)
    if t > 0.7:
        _t(d, S, 540, 620, "CORPORAL!", 124 * _pop(t, 0.7), AMARILLO)


def insignia(d, t, dur, T, S, idioma):
    _campo(d, S, montes=False, tierra=(96, 104, 72), arriba=(120, 132, 92), abajo=(166, 174, 130))
    r = 330 * min(1.0, _suave(t / 0.5) + 0.02)
    cx, cy = 600, 990
    d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=(240, 232, 208), outline=NEGRO,
              width=12 * S)
    if t > 0.5:
        d.ellipse([(cx - 296) * S, (cy - 296) * S, (cx + 296) * S, (cy + 296) * S], outline=ROJO, width=12 * S)
        mx, my = _oso(d, S, cx, cy + 215, 1.0, "carga", T=0)
        # proyectil de dibujos en brazos
        px, py = mx / S, my / S + 34
        d.rounded_rectangle([(px - 120) * S, (py - 32) * S, (px + 70) * S, (py + 32) * S], radius=8 * S,
                            fill=(196, 160, 70), outline=NEGRO, width=6 * S)
        d.polygon([((px + 66) * S, (py - 32) * S), ((px + 150) * S, py * S), ((px + 66) * S, (py + 32) * S)],
                  fill=(120, 126, 132), outline=NEGRO, width=6 * S)
    nico(d, S, 150, 1400, 66, "senala", "risa", T, sombrero="soldado")
    if t > 1.5:
        _t(d, S, 540, 560, "THE NEW BADGE", 88 * _pop(t, 1.5), AMARILLO)

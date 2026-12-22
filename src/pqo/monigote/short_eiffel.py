"""Short «eiffel»: Victor Lustig «vende» la Torre Eiffel (París, 1925).

Fuentes en guiones-monigote/eiffel/publicacion-en.txt. Las fuentes discrepan en si la segunda venta llegó a
cobrarse: el guion dice que lo intentó otra vez. Tampoco se dice cuánto pagó ni si fue soborno. Nico hace de Lustig.
"""
from __future__ import annotations

import math

from .comun import BLANCO, cielo, figurante, nico, nube, paso
from .personaje import NEGRO
from .short_s1 import AMARILLO, ROJO, _pop, _suave, _t

GANCHO = {"en": ("HE SOLD THE EIFFEL TOWER.", "THEN TRIED AGAIN."),
          "es": ("VENDIÓ LA TORRE EIFFEL.", "Y LO INTENTÓ OTRA VEZ.")}

GUION = {
    "en": [
        ("This man sold the Eiffel Tower. And then he tried to do it again.", "gancho"),
        ("Paris, 1925. Victor Lustig read that the tower cost too much to maintain.", "periodico"),
        ("So he pretended to be a government official.", "disfraz"),
        ("He told a group of scrap dealers that the tower was for sale. And that it was top secret.", "reunion"),
        ("One of them believed it, and paid him to win the deal.", "soborno"),
        ("Lustig took the money and ran.", "huida"),
        ("And the buyer was too embarrassed to call the police.", "verguenza"),
        ("So Lustig came back, and tried it again.", "vuelta"),
        ("This time, somebody did call the police. And he had to escape.", "final"),
    ],
}

CIERRE = {
    "en": {"voz": "Would you have fallen for it? Tell me in the comments.",
           "pantalla": ("WOULD YOU HAVE", "FALLEN FOR IT?"), "abajo": "SUBSCRIBE FOR MORE STORIES"},
    "es": {"voz": "¿Tú habrías picado? Dímelo en los comentarios.",
           "pantalla": ("¿TÚ HABRÍAS", "PICADO?"), "abajo": "SUSCRÍBETE PARA MÁS HISTORIAS"},
}

EFECTOS = {
    "gancho": [(1.1, "impacto")],
    "periodico": [(0.2, "barrido"), (2.6, "toque2")],
    "disfraz": [(0.8, "toque2")],
    "reunion": [(0.5, "toque"), (2.0, "impacto"), (3.4, "toque2")],
    "soborno": [(0.6, "barrido"), (1.2, "impacto")],
    "huida": [(0.1, "barrido"), (0.6, "silbido")],
    "verguenza": [(1.0, "toque2")],
    "vuelta": [(0.7, "impacto")],
    "final": [(0.8, "silbido"), (1.4, "silbido")],
}

HIERRO = (134, 100, 74)
CESPED = (112, 164, 96)
PAPEL = (252, 248, 234)


def _torre(d, S, cx, base, alto):
    """Torre de celosía dibujada con líneas."""
    e = alto / 800
    g = max(3, int(13 * e * S))

    def media(k):                      # media anchura a la altura k (0 base, 1 punta)
        return (210 * (1 - k) ** 2.4 + 12) * e

    def p(lado, k):
        return ((cx + lado * media(k)) * S, (base - alto * k) * S)
    n = 16
    for lado in (-1, 1):
        d.line([p(lado, k / n) for k in range(n + 1)], fill=HIERRO, width=int(g * 1.6), joint="curve")
    for k in range(3, n):
        a, b = k / n, (k + 1) / n
        d.line([p(-1, a), p(1, b)], fill=HIERRO, width=max(2, g // 2))
        d.line([p(1, a), p(-1, b)], fill=HIERRO, width=max(2, g // 2))
    for lado in (-1, 1):               # patas interiores
        d.line([((cx + lado * 120 * e) * S, base * S), ((cx + lado * 40 * e) * S, (base - alto * 0.2) * S)], fill=HIERRO,
               width=int(g * 1.2))
    for k, extra in ((0.2, 26), (0.42, 14), (0.93, 8)):
        w = media(k) + extra * e
        y = base - alto * k
        d.rectangle([(cx - w) * S, (y - 13 * e) * S, (cx + w) * S, (y + 13 * e) * S], fill=HIERRO, outline=NEGRO,
                    width=max(1, int(3 * S * e)))
    d.arc([(cx - 118 * e) * S, (base - 130 * e) * S, (cx + 118 * e) * S, (base + 110 * e) * S], 180, 360, fill=HIERRO,
          width=g)
    d.line([(cx * S, (base - alto) * S), (cx * S, (base - alto - 45 * e) * S)], fill=HIERRO, width=g)


def _paris(d, S, T=0.0, suelo=1250):
    cielo(d, S, (120, 176, 230), (250, 226, 200), suelo)
    nube(d, S, 180 + (T * 14) % 80, 620, 0.8)
    nube(d, S, 880 - (T * 10) % 80, 720, 0.7)
    d.rectangle([0, suelo * S, 1080 * S, 1920 * S], fill=CESPED)


def _salon(d, S):
    d.rectangle([0, 0, 1080 * S, 1250 * S], fill=(196, 150, 128))
    for x in range(0, 1080, 90):
        d.rectangle([x * S, 0, (x + 45) * S, 1250 * S], fill=(188, 140, 118))
    d.rectangle([0, 1240 * S, 1080 * S, 1264 * S], fill=(110, 72, 56))
    d.rectangle([0, 1264 * S, 1080 * S, 1920 * S], fill=(140, 96, 72))


def _cartel(d, S, x, y, s, tam=60, color=ROJO):
    w = 30 + len(s) * tam * 0.36
    d.rounded_rectangle([(x - w) * S, (y - tam * 0.8) * S, (x + w) * S, (y + tam * 0.8) * S], radius=12 * S, fill=PAPEL,
                        outline=NEGRO, width=6 * S)
    _t(d, S, x, y, s, tam, color, 0)


def _billetes(d, S, x, y, e=1.0):
    for k in range(3):
        d.rounded_rectangle([(x - 62 * e + 10 * k) * S, (y - 34 * e - 12 * k) * S, (x + 62 * e + 10 * k) * S,
                             (y + 34 * e - 12 * k) * S], radius=6 * S, fill=(136, 190, 130), outline=NEGRO, width=4 * S)
    d.ellipse([(x + 20 - 20 * e) * S, (y - 24 - 20 * e) * S, (x + 20 + 20 * e) * S, (y - 24 + 20 * e) * S],
              fill=(224, 240, 214), outline=NEGRO, width=3 * S)


def gancho(d, t, dur, T, S, idioma):
    _paris(d, S, T)
    _torre(d, S, 660, 1260, 760)
    nico(d, S, 250, 1400, 88, "senala", "picaro", T, sombrero="chistera")
    if t > 1.1 or t < 0.2:
        _cartel(d, S, 670, 1130, "SOLD", 100 * (_pop(t, 1.1) if t > 1.1 else 1))


def periodico(d, t, dur, T, S, idioma):
    _paris(d, S, T)
    _torre(d, S, 170, 1255, 420)
    y = 1050 - 520 * _suave(t / 0.5)
    d.rectangle([400 * S, y * S, 980 * S, (y + 520) * S], fill=PAPEL, outline=NEGRO, width=6 * S)
    _t(d, S, 690, y + 70, "PARIS NEWS", 62, NEGRO, 0)
    d.line([(430 * S, (y + 120) * S), (950 * S, (y + 120) * S)], fill=NEGRO, width=6 * S)
    _t(d, S, 690, y + 180, "TOWER TOO", 58, ROJO, 0)
    _t(d, S, 690, y + 245, "EXPENSIVE?", 58, ROJO, 0)
    for k in range(5):
        d.line([(440 * S, (y + 310 + k * 40) * S), (940 * S, (y + 310 + k * 40) * S)], fill=(190, 188, 178), width=8 * S)
    nico(d, S, 300, 1420, 84, "piensa", "picaro" if t > 2.4 else "normal", T, sombrero="chistera")
    if t > 2.6:
        _t(d, S, 740, 1210, "IDEA!", 100 * _pop(t, 2.6), AMARILLO)
    _t(d, S, 540, 495, "1925", 60, AMARILLO)


def disfraz(d, t, dur, T, S, idioma):
    _salon(d, S)
    nico(d, S, 330, 1410, 104, "manos_cadera", "picaro", T, sombrero="chistera")
    _t(d, S, 540, 560, "GOVERNMENT", 90 * _pop(t), BLANCO)
    _t(d, S, 540, 660, "OFFICIAL", 90 * _pop(t), BLANCO)
    # tarjeta de visita falsa
    d.rounded_rectangle([590 * S, 900 * S, 1010 * S, 1160 * S], radius=16 * S, fill=PAPEL, outline=NEGRO, width=6 * S)
    _t(d, S, 800, 960, "MINISTRY", 52, NEGRO, 0)
    for k in range(2):
        d.line([(640 * S, (1020 + 40 * k) * S), (960 * S, (1020 + 40 * k) * S)], fill=(190, 188, 178), width=8 * S)
    if t > 0.8:
        _t(d, S, 800, 1080, "FAKE", 110 * _pop(t, 0.8), ROJO)


def reunion(d, t, dur, T, S, idioma):
    _salon(d, S)
    d.rectangle([90 * S, 500 * S, 560 * S, 940 * S], fill=PAPEL, outline=NEGRO, width=8 * S)
    _torre(d, S, 325, 920, 370)
    if t > 1.6:
        _cartel(d, S, 325, 730, "FOR SALE", 70 * _pop(t, 2.0) if t > 2.0 else 70)
    nico(d, S, 190, 1410, 70, "senala", "serio", T, sombrero="chistera")
    for k, x in enumerate((520, 690, 860, 1000)):
        figurante(d, S, x, 1410, 52, ropa=((92, 108, 140), (140, 96, 84), (96, 124, 96), (120, 104, 130))[k],
                  cara="o" if t > 2.0 else "recta")
    if t > 3.4:
        _t(d, S, 800, 700, "TOP SECRET", 64 * _pop(t, 3.4), ROJO)


def soborno(d, t, dur, T, S, idioma):
    _salon(d, S)
    figurante(d, S, 800, 1410, 82, ropa=(92, 108, 140), cara="sonrie", brazo=50)
    nico(d, S, 280, 1410, 92, "senala", "picaro", T, sombrero="chistera")
    k = _suave((t - 0.4) / 0.8)
    _billetes(d, S, 690 - 170 * k, 1130 - 60 * math.sin(k * math.pi), 1.2)
    if t > 1.2:
        _t(d, S, 540, 640, "DEAL!", 130 * _pop(t, 1.2), AMARILLO)


def huida(d, t, dur, T, S, idioma):
    _paris(d, S, T)
    _torre(d, S, 210, 1255, 520)
    x = 420 + 420 * _suave(t / max(dur, 0.1))
    nico(d, S, x, 1410, 88, paso(T), "risa", T, viento=1.0, bote=False, sombrero="chistera")
    for k in range(4):
        by = 1120 + 60 * k + 20 * math.sin(T * 5 + k)
        _billetes(d, S, x - 170 - 70 * k, by, 0.55)
    _t(d, S, 640, 640, "BYE, PARIS!", 92 * _pop(t), AMARILLO)


def verguenza(d, t, dur, T, S, idioma):
    _salon(d, S)
    figurante(d, S, 400, 1410, 92, ropa=(92, 108, 140), brazo=14)
    for lado in (-1, 1):               # mejillas coloradas
        cx, cy = 400 + lado * 54, 1410 - 4.45 * 92 + 26
        d.ellipse([(cx - 20) * S, (cy - 12) * S, (cx + 20) * S, (cy + 12) * S], fill=(240, 140, 140))
    # teléfono de pared sin usar
    d.rounded_rectangle([740 * S, 880 * S, 900 * S, 1130 * S], radius=18 * S, fill=(120, 80, 56), outline=NEGRO, width=6 * S)
    d.ellipse([775 * S, 915 * S, 865 * S, 1005 * S], fill=PAPEL, outline=NEGRO, width=5 * S)
    d.rounded_rectangle([700 * S, 930 * S, 736 * S, 1070 * S], radius=14 * S, fill=(50, 50, 54), outline=NEGRO, width=5 * S)
    _t(d, S, 540, 580, "CALL THE POLICE?", 76 * _pop(t), BLANCO)
    if t > 1.0:
        _t(d, S, 540, 700, "NO WAY.", 110 * _pop(t, 1.0), ROJO)


def vuelta(d, t, dur, T, S, idioma):
    _paris(d, S, T)
    _torre(d, S, 660, 1260, 760)
    x = -80 + 330 * _suave(t / 0.9)
    nico(d, S, x, 1400, 88, paso(T) if t < 0.9 else "brazos_arriba", "picaro", T, bote=t > 0.9, sombrero="chistera")
    if t > 0.7:
        _cartel(d, S, 670, 1130, "FOR SALE (AGAIN)", 58 * _pop(t, 0.7))


def final(d, t, dur, T, S, idioma):
    cielo(d, S, (30, 40, 84), (96, 110, 170), 1250)
    d.rectangle([0, 1250 * S, 1080 * S, 1920 * S], fill=(70, 96, 78))
    _torre(d, S, 540, 1255, 620)
    if t > 0.7:
        for k, x in enumerate((130, 270)):
            figurante(d, S, x + 30 * math.sin(T * 6 + k), 1410, 60, ropa=(50, 70, 130), sombrero=(40, 56, 110), brazo=70,
                      cara="o")
        _t(d, S, 540, 560, "POLICE!", 104 * _pop(t, 0.7), BLANCO)
    x = 560 + 300 * _suave(t / max(dur, 0.1))
    nico(d, S, x, 1410, 86, paso(T), "sorpresa", T, viento=1.0, bote=False, sombrero="chistera")

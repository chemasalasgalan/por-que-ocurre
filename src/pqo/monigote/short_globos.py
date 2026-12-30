"""Short «globos»: Larry Walters vuela en una silla de jardín (California, 2 de julio de 1982).

Fuentes en guiones-monigote/globos/publicacion-en.txt. Es algo peligroso: el guion no invita a probarlo y
acaba con que él mismo dijo que no lo repetiría. Las fuentes discrepan en cómo se soltó la cuerda, así que
solo se dice que se soltó. Nico hace de Larry.
"""
from __future__ import annotations

import math

from .comun import BLANCO, cielo, figurante, nico, nube
from .personaje import NEGRO, Pose
from .short_s1 import AMARILLO, ROJO, _pop, _suave, _t

GANCHO = {"en": ("42 BALLOONS.", "ONE LAWN CHAIR."), "es": ("42 GLOBOS.", "UNA SILLA DE JARDÍN.")}

GUION = {
    "en": [
        ("This man tied forty-two balloons to a lawn chair. And it worked too well.", "gancho"),
        ("California, 1982. Larry Walters was a truck driver who dreamed of flying.", "sueno"),
        ("His plan? Float away, then pop the balloons with a pellet gun to come down.", "plan"),
        ("But when the rope let go, he shot up into the sky.", "sube"),
        ("He reached about sixteen thousand feet. Airline pilots actually saw him.", "avion"),
        ("He popped a few balloons. And then he dropped the gun.", "pistola"),
        ("On the way down, he got caught in a power line, and the lights went out.", "cable"),
        ("He survived, and got a fine. And he said he would never do it again.", "final"),
    ],
    "es": [
        ("Este hombre ató cuarenta y dos globos a una silla de jardín. Y funcionó demasiado bien.", "gancho"),
        ("California, mil novecientos ochenta y dos. Larry Walters es camionero y sueña con volar.", "sueno"),
        ("¿Su plan? Subir flotando y pinchar los globos con una pistola de perdigones para bajar.", "plan"),
        ("Pero cuando se suelta la cuerda, sale disparado hacia el cielo.", "sube"),
        ("Llega a casi cinco mil metros. Lo vieron hasta pilotos de avión.", "avion"),
        ("Pincha unos cuantos globos. Y entonces, se le cae la pistola.", "pistola"),
        ("Al bajar, se engancha en un cable eléctrico, y se va la luz.", "cable"),
        ("Sobrevivió, le pusieron una multa y dijo que no lo volvería a hacer jamás.", "final"),
    ],
}

CIERRE = {
    "en": {"voz": "What would you have done up there? Tell me in the comments.",
           "pantalla": ("WHAT WOULD YOU DO", "UP THERE?"), "abajo": "SUBSCRIBE FOR MORE STORIES"},
    "es": {"voz": "¿Tú qué habrías hecho ahí arriba? Dímelo en los comentarios.",
           "pantalla": ("¿QUÉ HARÍAS TÚ", "AHÍ ARRIBA?"), "abajo": "SUSCRÍBETE PARA MÁS HISTORIAS"},
}

EFECTOS = {
    "gancho": [(0.4, "barrido"), (2.6, "impacto")],
    "sueno": [(0.2, "toque")],
    "plan": [(0.4, "toque"), (1.4, "toque2"), (2.4, "toque2")],
    "sube": [(1.0, "impacto"), (1.2, "barrido")],
    "avion": [(0.8, "impacto"), (2.2, "silbido")],
    "pistola": [(0.4, "toque2"), (0.8, "toque2"), (1.9, "impacto")],
    "cable": [(1.6, "impacto"), (2.4, "toque2")],
    "final": [(1.0, "impacto")],
}

COLORES = ((248, 248, 246), (238, 206, 120), (240, 150, 130), (150, 200, 236), (176, 220, 170))
CESPED = (110, 176, 96)


def _globos(d, S, cx, cy, n, e=1.0, T=0.0, ancla=None):
    """Racimo de n globos; si hay ancla, dibuja las cuerdas hasta ese punto."""
    pts = []
    for k in range(n):
        a, rr = k * 2.4, 34 * math.sqrt(k + 0.5)
        pts.append((cx + rr * math.cos(a) * e + 4 * math.sin(T * 2 + k), cy + rr * math.sin(a) * 0.95 * e))
    if ancla:
        for x, y in pts[::3]:
            d.line([(x * S, y * S), (ancla[0] * S, ancla[1] * S)], fill=(110, 110, 116), width=max(1, int(3 * S * e)))
    r = 36 * e
    for k, (x, y) in sorted(enumerate(pts), key=lambda q: q[1][1]):
        d.ellipse([(x - r) * S, (y - r * 1.1) * S, (x + r) * S, (y + r * 1.1) * S], fill=COLORES[k % 5], outline=NEGRO,
                  width=max(2, int(4 * S * e)))
        d.ellipse([(x - r * 0.5) * S, (y - r * 0.7) * S, (x - r * 0.15) * S, (y - r * 0.3) * S], fill=BLANCO)


def _silla(d, S, x, y, e=1.0):
    """Silla de jardín de perfil; (x, y) = centro del asiento."""
    g = max(3, int(9 * e * S))

    def q(px, py):
        return ((x + px * e) * S, (y + py * e) * S)
    d.line([q(-56, 74), q(44, 0)], fill=(170, 176, 184), width=g)
    d.line([q(56, 74), q(-44, 0)], fill=(170, 176, 184), width=g)
    d.line([q(-60, 0), q(60, 0)], fill=(70, 150, 90), width=int(g * 2))
    d.line([q(-58, 0), q(-84, -120)], fill=(70, 150, 90), width=int(g * 2))


SENTADO = Pose(brazo_i=(40, -50), brazo_d=(60, -40), pierna_i=(78, -70), pierna_d=(92, -84))


def _larry(d, S, x, y, e, T, cara="normal", pose=SENTADO, n=42, arriba=430):
    """Silla con Larry sentado y sus globos; (x, y) = asiento."""
    _globos(d, S, x + 6 * math.sin(T), y - arriba * e, n, e, T, ancla=(x - 10 * e, y - 20 * e))
    _silla(d, S, x, y, e)
    nico(d, S, x - 14 * e, y + 52 * e, 46 * e, pose, cara, T, viento=0.9, bote=False)


def _cielo_alto(d, S, T, vel=0):
    cielo(d, S, (60, 120, 206), (186, 222, 246))
    for k, (x, y, e) in enumerate(((160, 700, 0.9), (900, 980, 1.1), (240, 1300, 1.2), (820, 1640, 1.3), (420, 1840, 1.0))):
        nube(d, S, x, 420 + (y + T * vel) % 1600, e)


def _barrio(d, S, suelo=1250):
    cielo(d, S, (110, 180, 236), (222, 238, 250), suelo)
    for x, c in ((40, (236, 200, 170)), (760, (200, 214, 232))):
        d.rectangle([x * S, (suelo - 190) * S, (x + 280) * S, suelo * S], fill=c, outline=NEGRO, width=6 * S)
        d.polygon([((x - 30) * S, (suelo - 190) * S), ((x + 140) * S, (suelo - 310) * S), ((x + 310) * S, (suelo - 190) * S)],
                  fill=(170, 84, 66), outline=NEGRO)
        d.rectangle([(x + 50) * S, (suelo - 140) * S, (x + 120) * S, (suelo - 70) * S], fill=(170, 210, 236), outline=NEGRO,
                    width=5 * S)
    d.rectangle([0, suelo * S, 1080 * S, 1920 * S], fill=CESPED)


def gancho(d, t, dur, T, S, idioma):
    _cielo_alto(d, S, T, 260)
    y = 1260 - 50 * _suave(t / max(dur, 0.1))
    _larry(d, S, 540, y, 1.35, T, "sorpresa" if t > 2.4 else "risa", arriba=350)


def sueno(d, t, dur, T, S, idioma):
    _barrio(d, S)
    d.ellipse([420 * S, 590 * S, 1000 * S, 900 * S], fill=BLANCO, outline=NEGRO, width=7 * S)
    for x, y, r in ((470, 915, 24), (425, 970, 15)):
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=BLANCO, outline=NEGRO, width=5 * S)
    _larry(d, S, 700, 850, 0.5, T, "risa", n=14, arriba=330)
    nico(d, S, 330, 1410, 86, "piensa", "risa", T)
    _t(d, S, 540, 520, "CALIFORNIA, 1982", 70 * _pop(t), AMARILLO)


def plan(d, t, dur, T, S, idioma):
    _barrio(d, S)
    d.rounded_rectangle([100 * S, 490 * S, 980 * S, 960 * S], radius=20 * S, fill=(252, 250, 240), outline=NEGRO, width=8 * S)
    _t(d, S, 540, 550, "THE PLAN", 66, NEGRO, 0)
    for k, (s, ini) in enumerate((("1. FLOAT", 0.4), ("2. POP BALLOONS", 1.4), ("3. COME DOWN", 2.4))):
        if t > ini:
            _t(d, S, 540, 660 + 105 * k, s, 74 * _pop(t, ini), (40, 90, 170), 0)
    nico(d, S, 300, 1410, 70, "senala", "picaro", T)
    _silla(d, S, 760, 1330, 1.3)


def sube(d, t, dur, T, S, idioma):
    if t < 1.0:
        _barrio(d, S)
        d.line([(540 * S, 1200 * S), (640 * S, 1400 * S)], fill=(150, 110, 60), width=9 * S)
        _larry(d, S, 540, 1150, 1.0, T, "normal", arriba=300)
        figurante(d, S, 860, 1410, 60, ropa=(200, 90, 90), sombrero=None, cara="o")
    else:
        _cielo_alto(d, S, T, 1500)
        for k in range(8):
            x = 80 + 135 * k
            y = 460 + ((T * 1900 + k * 377) % 1000)
            d.line([(x * S, y * S), (x * S, (y + 130) * S)], fill=BLANCO, width=7 * S)
        _larry(d, S, 540, 1200 + 10 * math.sin(T * 30), 1.25, T, "sorpresa", arriba=350)


def avion(d, t, dur, T, S, idioma):
    _cielo_alto(d, S, T, 30)
    _larry(d, S, 330, 1290, 0.95, T, "preocupado", arriba=390)
    x = 1300 - 480 * _suave(t / 1.6)
    y = 1180
    d.polygon([((x + 150) * S, (y - 30) * S), ((x + 250) * S, (y - 150) * S), ((x + 270) * S, (y - 20) * S)], fill=(60, 110, 190),
              outline=NEGRO)
    d.rounded_rectangle([(x - 210) * S, (y - 62) * S, (x + 290) * S, (y + 62) * S], radius=60 * S, fill=(246, 248, 252),
                        outline=NEGRO, width=7 * S)
    d.polygon([((x - 180) * S, (y - 34) * S), ((x - 110) * S, (y - 34) * S), ((x - 110) * S, (y + 2) * S), ((x - 200) * S, (y + 2) * S)],
              fill=(120, 170, 214), outline=NEGRO)
    for k in range(5):
        d.ellipse([(x - 70 + 60 * k) * S, (y - 30) * S, (x - 40 + 60 * k) * S, y * S], fill=(120, 170, 214), outline=NEGRO, width=4 * S)
    d.polygon([((x - 10) * S, (y + 20) * S), ((x + 110) * S, (y + 20) * S), ((x + 170) * S, (y + 130) * S)], fill=(210, 216, 226),
              outline=NEGRO)
    if t > 0.8:
        _t(d, S, 650, 560, "16,000 FT", 110 * _pop(t, 0.8), AMARILLO)
    if t > 2.2:
        _t(d, S, 820, 1010, "UH... WHAT?", 60 * _pop(t, 2.2), BLANCO)


def pistola(d, t, dur, T, S, idioma):
    _cielo_alto(d, S, T, 60)
    n = 42 - 3 * int(t > 0.4) - 3 * int(t > 0.8)
    _larry(d, S, 440, 1220, 1.2, T, "sorpresa" if t > 1.7 else "serio", arriba=360, n=n)
    for ini, x in ((0.4, 640), (0.8, 250)):
        if ini < t < ini + 0.7:
            _t(d, S, x, 760, "POP!", 90 * _pop(t, ini), ROJO)
    if t > 1.7:
        y = 1130 + 700 * (t - 1.7) ** 2
        if y < 1400:
            d.rounded_rectangle([700 * S, y * S, 800 * S, (y + 24) * S], radius=6 * S, fill=(70, 72, 78), outline=NEGRO, width=4 * S)
            d.rectangle([704 * S, (y + 20) * S, 728 * S, (y + 62) * S], fill=(120, 80, 50), outline=NEGRO, width=4 * S)
        _t(d, S, 810, 1010, "OOPS.", 100 * _pop(t, 1.9), AMARILLO)


def cable(d, t, dur, T, S, idioma):
    apagon = t > 2.2
    _barrio(d, S, 1330)
    for x in (120, 960):
        d.rectangle([(x - 14) * S, 900 * S, (x + 14) * S, 1400 * S], fill=(120, 84, 56), outline=NEGRO, width=5 * S)
        d.rectangle([(x - 80) * S, 930 * S, (x + 80) * S, 952 * S], fill=(120, 84, 56), outline=NEGRO, width=5 * S)
    y = 905 + 185 * _suave(t / 1.6)
    for dy in (0, 26):
        d.line([(120 * S, (930 + dy) * S), (540 * S, (1000 + dy) * S), (960 * S, (930 + dy) * S)], fill=(40, 40, 44), width=6 * S)
    _larry(d, S, 540, y, 0.85, T, "preocupado", arriba=330, n=30)
    if t > 1.6:
        k = _pop(t, 1.6)
        for a in range(0, 360, 45):
            b = math.radians(a + T * 40)
            d.line([((690 + 24 * math.cos(b)) * S, (985 + 24 * math.sin(b)) * S),
                    ((690 + 58 * k * math.cos(b)) * S, (985 + 58 * k * math.sin(b)) * S)], fill=AMARILLO, width=9 * S)
    if apagon:
        _t(d, S, 540, 1270, "BLACKOUT!", 100 * _pop(t, 2.2), AMARILLO)


def final(d, t, dur, T, S, idioma):
    _barrio(d, S)
    figurante(d, S, 800, 1410, 72, ropa=(50, 70, 130), sombrero=(40, 56, 110), brazo=40)
    d.rounded_rectangle([600 * S, 930 * S, 760 * S, 1140 * S], radius=10 * S, fill=(252, 248, 234), outline=NEGRO, width=5 * S)
    _t(d, S, 680, 985, "FINE", 46, ROJO, 0)
    for k in range(3):
        d.line([(625 * S, (1030 + 30 * k) * S), (735 * S, (1030 + 30 * k) * S)], fill=(190, 188, 178), width=7 * S)
    nico(d, S, 320, 1410, 88, "encoge", "risa" if t < 1.8 else "serio", T)
    if t > 1.8:
        _t(d, S, 540, 600, "NEVER AGAIN.", 104 * _pop(t, 1.8), AMARILLO)
        _t(d, S, 540, 710, "DON'T TRY THIS!", 74 * _pop(t, 1.8), ROJO)

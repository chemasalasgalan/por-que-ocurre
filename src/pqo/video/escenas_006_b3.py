"""Bloque 3 del vídeo 006: un día que dura un año y por qué la Tierra ya está frenando."""
from __future__ import annotations

import math

from .escenas_001 import globo as globo_simple
from .escenas_006_apertura import PANEL, PIEL, esfera, figura, rotulo
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave

LUNA = (206, 210, 218)


def reloj(L, x, y, r, horas, color=BLANCO, relleno=PANEL):
    """Reloj de agujas; `horas` puede llevar decimales."""
    if r < 8:
        return
    L.circulo(x, y, r, relleno=relleno, borde=color, grosor=r * 0.07)
    for i in range(12):
        a = i * math.pi / 6
        L.linea(x + r * 0.78 * math.sin(a), y - r * 0.78 * math.cos(a), x + r * 0.86 * math.sin(a), y - r * 0.86 * math.cos(a), GRIS, r * 0.03)
    for largo, a, g in ((0.48, horas * math.tau / 12, 0.07), (0.70, horas * math.tau, 0.045)):
        L.linea(x, y, x + r * largo * math.sin(a), y - r * largo * math.cos(a), color, r * g)
    L.circulo(x, y, r * 0.07, relleno=AMARILLO)


def sol(L, x, y, r, T):
    for i in range(12):
        a = T * 0.3 + i * math.tau / 12
        L.linea(x + r * 1.25 * math.cos(a), y + r * 1.25 * math.sin(a), x + r * 1.5 * math.cos(a), y + r * 1.5 * math.sin(a), AMARILLO, r * 0.10)
    L.circulo(x, y, r * 1.1, relleno=(255, 170, 60))
    L.circulo(x, y, r, relleno=AMARILLO)


def luna(L, x, y, r):
    L.circulo(x, y, r, relleno=LUNA)
    for dx, dy, q in ((-0.35, -0.2, 0.22), (0.3, 0.25, 0.28), (0.1, -0.5, 0.14), (-0.2, 0.45, 0.16)):
        L.circulo(x + dx * r, y + dy * r, q * r, relleno=(176, 182, 194))


# --- escenas ---------------------------------------------------------------------
def el_reloj(L, t, dur, ctx):
    """1-2: ya no hay un día cada 24 horas."""
    r2 = ctx.rel(2)
    v = t if t < r2 else r2 + (1 - math.exp(-2 * (t - r2))) / 2
    reloj(L, 960, 410, 280 * rebote(prog(t, 0.05, 0.4)), v * 1.3)
    if t > r2:
        p = rebote(prog(t, r2 + 0.6, 0.35))
        rotulo(L, 960, 410, "24 h", 130, BLANCO, p)
        q = sale(prog(t, r2 + (dur - r2) * 0.6, 0.35))
        if q > 0:
            L.linea(740, 510, 740 + 440 * q, 510 - 200 * q, ROJO, 24)


def orbita(L, t, dur, ctx):
    """3: solo mueve el Sol la vuelta que damos a su alrededor, y dura un año."""
    L.elipse(960, 430, 620, 260, borde=(94, 214, 255, 120), grosor=4)
    sol(L, 960, 430, 100, ctx.T)
    a = -math.pi / 2 + math.tau * suave(prog(t, 0.2, dur * 0.95)) * 0.98
    x, y = 960 + 620 * math.cos(a), 430 + 260 * math.sin(a)
    esfera(L, x, y, 70 + 16 * math.sin(a), 20, halo=False)
    for i in range(14):
        b = a - 0.06 * (i + 1)
        L.circulo(960 + 620 * math.cos(b), 430 + 260 * math.sin(b), 7, relleno=(94, 214, 255, max(0, 170 - 12 * i)))
    rotulo(L, 960, 800, "una vuelta = un año", 66, AMARILLO, rebote(prog(t, dur * 0.55, 0.35)))


def seis_meses(L, t, dur, ctx):
    """4-5: unos seis meses de luz y unos seis de noche: calor y frío."""
    r5 = ctx.rel(5)
    q = sale(prog(t, 0.05, 0.4))
    L.caja(420, 540, 1080, 1300, relleno=mezcla(FONDO, (250, 180, 80), 0.75 * q), radio=0)
    L.caja(1500, 540, 1080, 1300, relleno=mezcla(FONDO, (20, 34, 78), q), radio=0)
    sol(L, 200, 260, 95, ctx.T)
    luna(L, 1730, 260, 85)
    for i in range(24):
        L.circulo(1000 + (i * 191) % 880, 60 + (i * 137) % 420, 3 + i % 3, relleno=BLANCO)
    temblor = 5 * math.sin(ctx.T * 40) if t > r5 else 0
    figura(L, 480, 610, 0.95, 0.0, ctx.T, NARANJA, triste=t > r5)
    figura(L, 1440 + temblor, 610, 0.95, 0.0, ctx.T, CIAN, triste=t > r5)
    if t > r5:
        for i in range(5):                                         # gotas de sudor
            f = (ctx.T * 1.2 + i * 0.2) % 1
            L.circulo(480 + (-1) ** i * (54 + 34 * f), 430 + 80 * f, 9 * (1 - f) + 2, relleno=(90, 190, 240))
        for i in range(26):
            L.circulo(1000 + (i * 173 + 40 * math.sin(ctx.T + i)) % 880, (i * 97 + ctx.T * 130) % 800, 6, relleno=(255, 255, 255, 210))
    rotulo(L, 480, 90, "≈ 6 meses de luz", 54, FONDO, rebote(prog(t, 0.4, 0.35)), fondo=AMARILLO)
    rotulo(L, 1440, 90, "≈ 6 meses de noche", 54, BLANCO, rebote(prog(t, r5 * 0.55, 0.35)))


def puede_pasar(L, t, dur, ctx):
    """6-7: ¿puede pasar? De golpe, no."""
    r7 = ctx.rel(7)
    esfera(L, 960, 430, 330, 10 - ctx.T * 22)
    if t < r7:
        rotulo(L, 960, 430, "¿Y esto puede pasar?", 84, AMARILLO, rebote(prog(t, 0.3, 0.35)))
        return
    rotulo(L, 960, 430, "de golpe, NO", 110, VERDE, rebote(prog(t, r7 + 0.1, 0.35)))


def frenando(L, t, dur, ctx):
    """8: a la larga, frena; algún año corre un pelín más (gráfico ilustrativo)."""
    L.linea(300, 740, 1660, 740, GRIS, 5)
    L.linea(300, 740, 300, 160, GRIS, 5)
    L.texto(330, 120, "cuánto dura el día", 46, BLANCO, "black", "lm")
    L.texto(1660, 785, "tiempo", 40, GRIS, "extrabold", "rm")
    p = suave(prog(t, 0.2, dur * 0.8))
    pts = []
    for i in range(121):
        q = i / 120
        if q > p:
            break
        pts.append((310 + 1330 * q, 690 - 430 * q - 46 * math.sin(q * 31) * (0.5 + 0.5 * math.sin(q * 9 + 1))))
    for a, b in zip(pts, pts[1:]):
        L.linea(*a, *b, CIAN, 9)
    if pts:
        L.circulo(*pts[-1], 18, relleno=AMARILLO)
    if t > dur * 0.72:
        q = sale(prog(t, dur * 0.72, 0.5))
        L.flecha(310, 690, 310 + 1290 * q, 690 - 418 * q, (255, 197, 61, 190), 12, 44)
        rotulo(L, 640, 330, "la tendencia: frena", 58, AMARILLO, rebote(prog(t, dur * 0.76, 0.35)))
    L.texto(1640, 700, "dibujo ilustrativo", 32, GRIS, "semibold", "rm")


def la_luna(L, t, dur, ctx):
    """9: la Luna tira del mar y ese roce nos quita giro."""
    a = -0.35 + 0.10 * math.sin(ctx.T * 0.6)
    lx, ly = 760 + 760 * math.cos(a), 450 + 760 * math.sin(a) * 0.75
    q = sale(prog(t, dur * 0.25, 0.8))
    c, s = math.cos(a), math.sin(a)
    pts = []
    for i in range(60):                                          # abombamiento del mar (exagerado)
        b = i * math.tau / 60
        ex, ey = (250 + 95 * q) * math.cos(b), (250 + 12 * q) * math.sin(b)
        pts.append((760 + ex * c - ey * s, 450 + ex * s + ey * c))
    L.poligono(pts, (54, 150, 214))
    esfera(L, 760, 450, 236, -ctx.T * 40, halo=False)
    luna(L, lx, ly, 88)
    for i in range(3):
        f = (ctx.T * 0.7 + i / 3) % 1
        x1, y1 = 760 + (lx - 760) * (0.50 + 0.30 * f), 450 + (ly - 450) * (0.50 + 0.30 * f)
        L.circulo(x1, y1, 12, relleno=(255, 255, 255, int(230 * math.sin(math.pi * f))))
    rotulo(L, 420, 120, "la Luna tira del mar", 54, CIAN, rebote(prog(t, dur * 0.22, 0.35)))
    if t > dur * 0.66:
        rotulo(L, 1400, 720, "y el roce nos frena", 54, AMARILLO, rebote(prog(t, dur * 0.68, 0.35)))
    L.texto(300, 785, "marea exagerada", 32, GRIS, "semibold")


def milesimas(L, t, dur, ctx):
    """10-11: unas dos milésimas de segundo más de día cada siglo."""
    r11 = ctx.rel(11)
    if t < r11:
        p = rebote(prog(t, 0.5, 0.4))
        L.texto(960, 330, "+0,002 s", 230 * p, AMARILLO, "black")
        rotulo(L, 960, 560, "de día, cada 100 años", 64, BLANCO, rebote(prog(t, r11 * 0.6, 0.35)))
        return
    L.caja(960, 540, 2300, 1300, relleno=(22, 30, 58), radio=0)      # dormitorio
    luna(L, 1560, 200, 70)
    L.caja(900, 660, 900, 150, relleno=(110, 76, 54), radio=20)
    L.caja(480, 560, 50, 360, relleno=(110, 76, 54), radio=16)
    L.caja(920, 570, 820, 90, relleno=(236, 240, 246), radio=30)
    L.caja(600, 520, 180, 70, relleno=BLANCO, radio=30)
    resp = 8 * math.sin(ctx.T * 2.4)
    L.elipse(1000, 548, 330, 62 + resp, relleno=(76, 130, 210))
    L.circulo(630, 480, 56, relleno=PIEL)
    for q in (-16, 18):
        L.linea(622 + q, 474, 638 + q, 474, FONDO, 5)
    for i in range(3):
        f = (ctx.T * 0.5 + i / 3) % 1
        L.texto(700 + 120 * f, 420 - 190 * f, "Z", 40 + 50 * f, mezcla((22, 30, 58), BLANCO, math.sin(math.pi * f)), "black", literal=True)
    rotulo(L, 960, 120, "no te da tiempo a dormir más", 60, AMARILLO, rebote(prog(t, r11 + 0.4, 0.35)))


def hace_600(L, t, dur, ctx):
    """12-13: hace unos 600 millones de años, el día duraba unas 21 horas."""
    r13 = ctx.rel(13)
    atras = suave(prog(t, 0.6, r13 * 0.55))
    vuelve = suave(prog(t, r13, 1.2))
    h = 24 - 3 * atras + 3 * vuelve
    reloj(L, 560, 430, 250, -h * 1.5 + t * 0.3, AMARILLO)
    L.texto(1330, 360, ("≈ " if atras > 0.98 and vuelve < 0.02 else "") + f"{round(h)} horas", 170, AMARILLO, "black")
    if t < r13:
        rotulo(L, 1330, 560, "hace unos 600 millones de años", 48, CIAN, rebote(prog(t, r13 * 0.3, 0.35)))
        return
    rotulo(L, 1330, 560, "solo el que toca ahora", 56, BLANCO, rebote(prog(t, r13 + (dur - r13) * 0.55, 0.35)))


def cierre(L, t, dur, ctx):
    """14: enlaza con el 001."""
    a = sale(prog(t, 0.05, 0.4))
    L.caja(660, 420, 860 * a, 500 * a, relleno=PANEL, borde=CIAN, grosor=5, radio=30)
    esfera(L, 660, 355, 135 * a, -ctx.T * 40)
    L.texto(660, 570, "La Tierra gira a 1.600 km/h:", 44 * a, BLANCO, "black")
    L.texto(660, 625, "¿por qué no lo notas?", 44 * a, AMARILLO, "black")
    b = rebote(prog(t, 1.4, 0.4))
    L.caja(1450, 420, 440 * b, 130 * b, relleno=ROJO, radio=34)
    L.texto(1450, 420, "Suscríbete", 58 * b, BLANCO, "black")


ESCENAS = [(1, el_reloj, "impacto"), (3, orbita, "barrido"), (4, seis_meses, "barrido"), (6, puede_pasar, "silbido"),
           (8, frenando, "barrido"), (9, la_luna, "barrido"), (10, milesimas, "impacto"), (12, hace_600, "barrido"),
           (14, cierre, "barrido")]

EFECTOS = [(2, 2.0, "toque"), (5, 0.1, "toque2"), (7, 0.1, "impacto"), (9, 1.2, "toque"), (11, 0.4, "toque2"), (13, 0.2, "toque")]

SILENCIOS = [(6, 0.4)]

MOSTRAR = {}

CLAVES = {"reloj": "amarillo", "sol": "amarillo", "ano": "amarillo", "luz": "amarillo", "noche": "cian", "luna": "cian",
          "mareas": "cian", "frenando": "naranja", "milesimas": "amarillo", "veintiuna": "amarillo", "veinticuatro": "amarillo"}

PLANOS = {}

PLANOS_REALES = [{"linea": 13, "dura": 3.4, "archivo": "Aurora_Borealis_Pass_over_the_United_States_at_Night.ogv", "desde": 12.0,
                  "credito": "Imagen: NASA / ISS, Expedición 29 (dominio público)",
                  "credito_en": "Image: NASA / ISS, Expedition 29 (public domain)"}]

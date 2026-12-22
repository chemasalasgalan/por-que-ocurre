"""Bloque 2 del vídeo 007: dos versiones, la deuda y el golpe que Netflix no podía copiar."""
from __future__ import annotations

import math

from .escenas_005_apertura import billete, bocadillo, contar, cruz, lupa, moneda
from .escenas_006_apertura import PANEL, figura, rotulo
from .escenas_007_apertura import CINTAS, MORADO, MOSTRAR, ROJO_SOBRE, directivo, noche, peli, sobre, videoclub
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave

ANTIOCO = dict(traje=(70, 80, 110), corbata=ROJO, pelo=(110, 104, 100))
RANDOLPH = dict(traje=(62, 100, 92), corbata=AMARILLO, pelo=(84, 60, 44))


def versiones(L, t, dur, ctx):
    """1-3: dos versiones de la reunión (paráfrasis, sin comillas)."""
    r2, r3 = ctx.rel(2), ctx.rel(3)
    L.linea(960, 110, 960, 110 + 660 * sale(prog(t, 0.1, 0.5)), GRIS, 6)
    p = rebote(prog(t, 0.15, 0.4))
    q = rebote(prog(t, 0.35, 0.4))
    a, b = (1.0 if t < r3 else 0.82), (0.82 if t < r3 else 1.0)
    directivo(L, 480, 470, 1.0 * p * a, T=ctx.T, gesto="serio", **RANDOLPH)
    directivo(L, 1440, 470, 1.0 * q * b, T=ctx.T, gesto="rie" if r2 + 2.2 < t < r3 else "serio", brazo=prog(t, r3 + 1.6, 0.4), **ANTIOCO)
    if t < r2:
        rotulo(L, 960, 100, "dos versiones", 76, AMARILLO, rebote(prog(t, 0.6, 0.35)))
        return
    L.texto(480, 790, "Marc Randolph (Netflix)", 40, BLANCO, "extrabold", literal=True)
    L.texto(1440, 790, "John Antioco (Blockbuster)", 40, BLANCO, "extrabold", literal=True)
    if t < r3:
        bocadillo(L, 500, 200, "aguantaba la risa", 60, rebote(prog(t, r2 + 1.8, 0.35)), literal=False)
    else:
        bocadillo(L, 1420, 200, "solo pasé a saludar", 60, rebote(prog(t, r3 + 1.8, 0.35)), literal=False, borde=CIAN)


def en_las_cuentas(L, t, dur, ctx):
    """4: lo que viene ahora sí está en las cuentas."""
    p = rebote(prog(t, dur * 0.35, 0.4))
    L.caja(960, 430, 900 * p, 560 * p, relleno=(236, 232, 220), radio=14)
    L.linea(960, 160, 960, 700, (200, 194, 180), 6) if p > 0.9 else None
    for i in range(9):
        q = sale(prog(t, dur * 0.42 + 0.08 * i, 0.4))
        for s in (-1, 1):
            if q > 0.02:
                L.linea(960 + s * 215 - 150, 220 + i * 52, 960 + s * 215 - 150 + 190 * q, 220 + i * 52, (150, 150, 160), 9)
                L.linea(960 + s * 215 + 80, 220 + i * 52, 960 + s * 215 + 80 + 80 * q, 220 + i * 52, (70, 120, 190) if i % 3 else ROJO, 11)
    if t < dur * 0.35:
        L.texto(960, 400, "¿quién lo recuerda mejor?", 76, mezcla(FONDO, GRIS, sale(prog(t, 0.05, 0.3))), "black")
    rotulo(L, 960, 790, "esto sí está en las cuentas", 60, AMARILLO, rebote(prog(t, dur * 0.55, 0.35)))


def techo(L, t, dur, ctx):
    """5: 2004, más de 9.000 tiendas."""
    for i in range(40):
        p = rebote(prog(t, 0.05 + 0.03 * i, 0.3))
        videoclub(L, 130 + (i % 10) * 184, 520 + (i // 10) * 104, 0.22 * p, 1.0, rotulo_="")
    v = sale(prog(t, 0.2, 1.4))
    L.texto(960, 110, "2004", 80, CIAN, "black", literal=True)
    contar(L, 960, 290, 9000 * v, 210, AMARILLO, prefijo="+" if v >= 1 else "")
    L.texto(960, 420, "tiendas", 60, BLANCO, "black")


def deuda(L, t, dur, ctx):
    """6-7: se separa de Viacom y se endeuda: de 75 a más de 1.100 millones en doce meses."""
    r7 = ctx.rel(7)
    if t < r7:
        q = suave(prog(t, r7 * 0.30, 0.8))
        L.caja(960 - 330 - 120 * q, 330, 440, 200, relleno=(70, 80, 96), radio=30)
        L.texto(960 - 330 - 120 * q, 330, "Viacom", 76, BLANCO, "black", literal=True)
        L.caja(960 + 330 + 120 * q, 330, 560, 200, relleno=MORADO, radio=30)
        L.texto(960 + 330 + 120 * q, 330, "Blockbuster", 76, BLANCO, "black", literal=True)
        if q < 0.5:
            L.linea(840, 330, 1030, 330, GRIS, 24)
        if t > r7 * 0.6:
            for i in range(6):
                f = (ctx.T * 0.7 + i / 6) % 1
                billete(L, 1290 - 780 * f, 640 - 60 * math.sin(math.pi * f), 0.6)
            rotulo(L, 1500, 640, "préstamo", 56, ROJO, rebote(prog(t, r7 * 0.62, 0.35)))
            rotulo(L, 420, 640, "accionistas", 56, VERDE, rebote(prog(t, r7 * 0.70, 0.35)))
        return
    u = t - r7
    base, h = 740, 0.46
    p = sale(prog(u, 0.1, 0.5))
    L.caja(560, base - 75 * h * p / 2, 300, max(4, 75 * h * p), relleno=CIAN, radio=8)
    contar(L, 560, base - 75 * h * p - 60, 75 * p, 80, CIAN, " M$")
    q = sale(prog(u, (dur - r7) * 0.42, 1.2))
    v = 1100 * q
    if q > 0:
        L.caja(1260, base - v * h / 2, 340, max(4, v * h), relleno=ROJO, radio=12)
        contar(L, 1260, base - v * h - 62, v, 104, ROJO, " M$", prefijo="+" if q >= 1 else "")
    L.linea(340, base, 1500, base, GRIS, 6)
    L.texto(560, base + 44, "antes", 46, BLANCO, "black")
    L.texto(1260, base + 44, "12 meses después", 46, mezcla(FONDO, BLANCO, q), "black")
    L.texto(560, 130, "la deuda", 76, BLANCO, "black")


def lo_ve_venir(L, t, dur, ctx):
    """8: Antioco ya había visto venir a Netflix."""
    noche(L, ctx.T, 830)
    directivo(L, 520, 560, 1.1, T=ctx.T, **ANTIOCO)
    lupa(L, 600, 470, 0.9)
    z = suave(prog(t, 0.1, dur))
    sobre(L, 1420 - 120 * z, 330 + 60 * z, 0.35 + 1.0 * z)


def sin_recargos(L, t, dur, ctx):
    """9: en 2005 quita los recargos y apuesta por internet."""
    m = dur * 0.55
    L.texto(960, 110, "2005", 84, CIAN, "black", literal=True)
    p = rebote(prog(t, 0.2, 0.35))
    L.caja(520, 420, 640 * p, 380 * p, relleno=PANEL, borde=ROJO, grosor=6, radio=36)
    L.texto(520, 340, "recargos", 84 * p, BLANCO, "black")
    L.texto(520, 440, "por retraso", 62 * p, GRIS, "black")
    for i in range(4):
        moneda(L, 380 + i * 94, 540, 34 * p, "")
    cruz(L, 520, 420, 170, prog(t, dur * 0.22, 0.5), ROJO, 34)
    if t > m:
        q = rebote(prog(t, m, 0.4))
        L.caja(1400, 420, 720 * q, 420 * q, relleno=(40, 48, 60), borde=CIAN, grosor=8, radio=26)
        L.caja(1400, 250, 660 * q, 40 * q, relleno=(70, 80, 96), radio=14)
        for i in range(4):
            peli(L, 1170 + i * 153, 440, 1.0 * rebote(prog(t, m + 0.2 + 0.1 * i, 0.3)), CINTAS[i])
        cx, cy = 1630 - 180 * suave(prog(t, m + 0.8, 0.8)), 700 - 200 * suave(prog(t, m + 0.8, 0.8))
        L.poligono([(cx, cy), (cx + 60, cy + 44), (cx + 32, cy + 50), (cx + 18, cy + 78)], BLANCO)
        rotulo(L, 1400, 740, "su apuesta: internet", 56, CIAN, rebote(prog(t, m + 0.4, 0.35)))


def ciclo(L, t, dur, ctx):
    """10-11: pedir por internet, recibir en casa y cambiarla en la tienda, al momento."""
    r11 = ctx.rel(11)
    if t < r11:
        L.texto(960, 180, "2006", 130, CIAN, "black", literal=True)
        rotulo(L, 960, 430, "lo que Netflix no podía copiar", 78, AMARILLO, rebote(prog(t, r11 * 0.35, 0.4)))
        for i in range(20):
            p = rebote(prog(t, r11 * 0.45 + 0.03 * i, 0.3))
            videoclub(L, 180 + (i % 10) * 174, 610 + (i // 10) * 104, 0.2 * p, 1.0, rotulo_="")
        return
    u, d = t - r11, dur - r11
    pasos = ((330, "la pides", 0.0), (960, "te llega", 0.33), (1590, "la cambias", 0.60))
    for i, (x, s, ini) in enumerate(pasos):
        p = rebote(prog(u, d * ini, 0.4))
        L.circulo(x, 370, 220 * p, relleno=PANEL, borde=(CIAN, NARANJA, VERDE)[i], grosor=8)
        if i == 0:
            L.caja(x, 370, 270 * p, 180 * p, relleno=(60, 72, 90), borde=GRIS, grosor=6, radio=14)
            peli(L, x, 370, 0.95 * p, CINTAS[1])
        elif i == 1:
            sobre(L, x, 380, 0.75 * p, nombre=False, color=MORADO)
        else:
            videoclub(L, x, 370, 0.5 * p, 1.0)
            g = (ctx.T * 0.8) % 1
            peli(L, x - 90 + 180 * g, 530 - 40 * math.sin(math.pi * g), 0.5 * p, CINTAS[int(ctx.T * 0.8) % 6])
        L.texto(x, 660, s, 62 * p, BLANCO, "black")
        if i and p > 0.1:
            L.flecha(x - 400, 370, x - 400 + 160 * p, 370, AMARILLO, 14, 40)
    rotulo(L, 1590, 790, "al momento", 58, VERDE, rebote(prog(u, d * 0.82, 0.35)))


def funciona(L, t, dur, ctx):
    """12: de 1,2 a más de 2 millones de clientes en línea en un año."""
    base, h = 740, 220
    for x, v, ini, c, s in ((640, 1.2, 0.3, CIAN, "antes"), (1280, 2.0, dur * 0.5, VERDE, "un año después")):
        p = sale(prog(t, ini, 0.9))
        L.caja(x, base - v * h * p / 2, 320, max(4, v * h * p), relleno=c, radio=14)
        if p > 0:
            contar(L, x, base - v * h * p - 64, v * p, 100, c, " M", dec=1 if v < 2 else 0, prefijo="+" if v == 2.0 and p >= 1 else "")
        L.texto(x, base + 46, s, 46, mezcla(FONDO, BLANCO, p), "black")
    L.linea(400, base, 1520, base, GRIS, 6)
    L.texto(960, 110, "sus clientes en línea", 60, BLANCO, "black")
    if t > dur * 0.6:
        L.flecha(830, 440, 1090, 330, AMARILLO, 16, 50)


def carisimo(L, t, dur, ctx):
    """13: cada película gratis le costaba dinero."""
    for i in range(6):
        u = t - 0.25 * i
        p = rebote(prog(u, 0.1, 0.3))
        x = 260 + i * 280
        peli(L, x, 350, 1.25 * p, CINTAS[i])
        L.texto(x, 210, "GRATIS", 40 * p, VERDE, "black")
        f = sale(prog(u, 0.6, 0.9))
        if f > 0:
            billete(L, x, 520 + 220 * f, 0.7 * (1 - 0.4 * f), mezcla((92, 150, 104), ROJO, f))
    rotulo(L, 960, 120, "carísimo", 80, ROJO, rebote(prog(t, dur * 0.3, 0.35)))


def rival(L, t, dur, ctx):
    """14: Netflix, 6 millones; pero por primera vez tenía un rival de verdad."""
    base, h = 730, 82
    m = dur * 0.52
    for x, v, ini, c, n in ((620, 6, 0.1, ROJO_SOBRE, "Netflix"), (1300, 2, 0.4, MORADO, "Blockbuster")):
        p = sale(prog(t, ini, 0.9))
        L.caja(x, base - v * h * p / 2, 340, max(4, v * h * p), relleno=c, radio=14)
        L.texto(x, base - v * h * p - 50, ("+" if v == 2 else "") + f"{v} M", 84, BLANCO, "black")
        L.texto(x, base + 46, n, 50, BLANCO, "black", literal=True)
    L.linea(400, base, 1520, base, GRIS, 6)
    if t > m:
        rotulo(L, 1300, 330, "un rival de verdad", 68, AMARILLO, rebote(prog(t, m, 0.35)))


ESCENAS = [(1, versiones, "impacto"), (4, en_las_cuentas, "barrido"), (5, techo, "impacto"), (6, deuda, "barrido"), (8, lo_ve_venir, "silbido"),
           (9, sin_recargos, "barrido"), (10, ciclo, "impacto"), (12, funciona, "barrido"), (13, carisimo, "barrido"), (14, rival, "barrido")]
EFECTOS = [(2, 1.8, "toque"), (3, 1.8, "toque2"), (6, 2.4, "toque"), (7, 1.8, "impacto"), (9, 1.4, "impacto"), (11, 0.1, "toque"),
           (12, 2.4, "toque2"), (14, 2.6, "impacto")]
SILENCIOS = [(10, 0.4)]
MOSTRAR = {**MOSTRAR}
CLAVES = {"versiones": "amarillo", "reirse": "naranja", "saludar": "cian", "cuentas": "amarillo", "nueve": "amarillo", "mil": "amarillo",
          "deudas": "naranja", "deuda": "naranja", "viacom": "cian", "recargos": "naranja", "internet": "cian", "copiar": "amarillo",
          "momento": "amarillo", "funciono": "amarillo", "carisimo": "naranja", "rival": "amarillo"}
PLANOS = {}
PLANOS_REALES = []

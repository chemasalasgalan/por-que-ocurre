"""Bloque 1 del vídeo 006: el frenazo, el viento, el mar y los polos."""
from __future__ import annotations

import math

from .escenas_001 import estelas, miles, visto
from .escenas_006_apertura import (CIELO, HOJA, PANEL, PIEL, arbol, calle, coche, esfera, figura, rotulo)
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave

ROCA = (118, 108, 104)
AGUA = (36, 128, 196)


def casa(L, x, y, e=1.0, tejado=0.0, color=(214, 150, 110)):
    """Casa con la base en y; `tejado` 0-1 es cuánto se ha ido volando."""
    if e <= 0.04:
        return
    L.caja(x, y - 80 * e, 220 * e, 160 * e, relleno=color, radio=6)
    L.caja(x - 50 * e, y - 50 * e, 50 * e, 100 * e, relleno=(110, 70, 50), radio=6)
    L.caja(x + 50 * e, y - 90 * e, 60 * e, 54 * e, relleno=(190, 226, 244), borde=BLANCO, grosor=5 * e, radio=4)
    a, dx, dy = 1.2 * tejado, 900 * tejado * e, -260 * tejado * e
    c, s = math.cos(a), math.sin(a)
    L.poligono([(x + dx + (px * c - py * s) * e, y - 160 * e + dy + (px * s + py * c) * e)
                for px, py in ((-140, 0), (0, -100), (140, 0))], (168, 62, 56))


def autobus(L, x, y, e=1.0, T=0.0, echados=0.0):
    """Autobús que va hacia la derecha; `echados` 0-1 es cuánto se van los pasajeros hacia delante."""
    L.caja(x, y - 150 * e, 900 * e, 270 * e, relleno=(232, 176, 48), radio=40 * e)
    L.caja(x, y - 40 * e, 900 * e, 40 * e, relleno=(180, 60, 50), radio=6)
    L.caja(x - 20 * e, y - 190 * e, 800 * e, 130 * e, relleno=(206, 236, 248), radio=16 * e)
    for i in range(5):
        px = x + (-330 + i * 150) * e
        a = echados * (0.9 + 0.12 * math.sin(T * 9 + i))
        hx, hy = px + 95 * e * math.sin(a), y - 118 * e - 95 * e * math.cos(a) + 12 * e
        L.linea(px, y - 128 * e, hx - 10 * e, hy + 20 * e, (CIAN, NARANJA, VERDE, ROJO, (150, 110, 200))[i], 44 * e)
        L.circulo(hx, hy, 30 * e, relleno=PIEL)
        for q in (2, 18):
            L.circulo(hx + q * e, hy - 4 * e, 4.5 * e, relleno=FONDO)
    for q in (-290, 270):
        L.circulo(x + q * e, y, 58 * e, relleno=(28, 32, 40))
        L.circulo(x + q * e, y, 24 * e, relleno=GRIS)
    L.caja(x + 440 * e, y - 70 * e, 26 * e, 30 * e, relleno=AMARILLO, radio=6)


# --- escenas ---------------------------------------------------------------------
def frenazo(L, t, dur, ctx):
    """1-2: el autobús frena y tú sigues."""
    r2 = ctx.rel(2)
    freno = r2 + (dur - r2) * 0.45
    u = max(0.0, t - freno)
    x0 = -900 * (min(t, freno) + (1 - math.exp(-5 * u)) / 5)
    calle(L, x0)
    vib = 4 * math.sin(ctx.T * 30) if t < freno else 0
    autobus(L, 900, 790 + vib, 1.15, ctx.T, sale(prog(u, 0.05, 0.4)) if u > 0 else -0.08)
    if u > 0:
        for i in range(5):
            L.circulo(480 - i * 60, 830 - 20 * i, 26 + 7 * i + 20 * u, relleno=(220, 226, 234, int(max(0, 130 - 60 * u - 14 * i))))
        rotulo(L, 960, 120, "el autobús se para; tú sigues", 66, AMARILLO, rebote(prog(u, 0.2, 0.35)))
    elif t > 0.2:
        rotulo(L, 960, 120, "1 · de golpe", 72, ROJO, rebote(prog(t, 0.2, 0.35)))


def ecuador(L, t, dur, ctx):
    """3-4: el suelo del ecuador se mueve a unos 1.670 km/h."""
    r4 = ctx.rel(4)
    esfera(L, 620, 450, 340, 60 - ctx.T * 34, inclina=0.12)
    y = 450 + 340 * math.sin(0.12)
    f = (ctx.T * 0.55) % 1
    x = 620 - 330 + 660 * f
    L.circulo(x, y - 26 + 40 * math.sin(math.pi * f), 20, relleno=ROJO)
    L.flecha(x + 30, y - 26 + 40 * math.sin(math.pi * f), x + 150, y - 26 + 40 * math.sin(math.pi * f), AMARILLO, 12, 34)
    if t < r4:
        rotulo(L, 1420, 400, "el mismo frenazo,", 54, BLANCO, rebote(prog(t, 0.3, 0.35)))
        rotulo(L, 1420, 510, "mucho más rápido", 54, AMARILLO, rebote(prog(t, 1.4, 0.35)))
        return
    p = sale(prog(t, r4, 1.8))
    L.texto(1430, 270, "en el ecuador", 60, mezcla(FONDO, CIAN, p), "black")
    L.texto(1430, 420, "≈ " + miles(1670 * p), 180, AMARILLO, "black")
    L.texto(1430, 550, "km/h", 76, BLANCO, "black")


def juntos(L, t, dur, ctx):
    """5: el aire, el mar y tú vais a la misma velocidad."""
    calle(L, 0, 0.8)
    for i in range(6):
        x = (ctx.T * 60 + i * 380) % 2300 - 200
        for dx, r in ((-46, 26), (0, 40), (46, 28)):
            L.circulo(x + dx, 150 + 60 * (i % 2), r, relleno=(236, 244, 252, 150))
    figura(L, 960, 590, 1.15, 0.0, ctx.T)
    for i, (s, y, c) in enumerate((("el aire", 200, BLANCO), ("tú", 480, NARANJA), ("el suelo", 770, VERDE))):
        p = sale(prog(t, 0.4 + 0.5 * i, 0.5))
        if p > 0.05:
            rotulo(L, 330, y, s, 52, c, p)
            L.flecha(1180, y, 1180 + 420 * p, y, c, 16, 46)
    rotulo(L, 960, 70, "todo a la vez: no notas nada", 50, AMARILLO, rebote(prog(t, dur * 0.6, 0.35)))


def continua(L, t, dur, ctx):
    """6: si el suelo se para, todo lo demás continúa."""
    r = dur * 0.4
    v = max(0.0, t - r) * 0.55
    calle(L, 0, 0.8)
    figura(L, 760 + 900 * v, 606 - 330 * v, 1.15, 0.0 if v == 0 else 1.1 + 0.5 * v, ctx.T, vuela=v > 0)
    coche(L, 300 + 900 * v, 750 - 120 * v, 1.1, -0.35 * v, CIAN)
    p = rebote(prog(t, 0.1, 0.3))
    rotulo(L, 960, 790, "suelo: 0 km/h", 56, ROJO, p)
    if v > 0:
        estelas(L, ctx.T, 0.9, 26)
        rotulo(L, 960, 150, "todo lo demás continúa", 68, AMARILLO, rebote(prog(v, 0, 0.2)))


def viento(L, t, dur, ctx):
    """7-8: lo peor es el viento; la racha récord, 408 km/h (isla de Barrow, 1996)."""
    r8 = ctx.rel(8)
    estelas(L, -ctx.T, 0.9, 60)
    if t < r8:
        g = rebote(prog(t, dur * 0.0 + 1.2, 0.35))
        L.texto(960, 330, "¿Salir volando?", 90, mezcla(FONDO, GRIS, sale(prog(t, 0.05, 0.3))), "black")
        L.texto(960, 520, "EL VIENTO", 200 * g, CIAN, "black")
        return
    p = sale(prog(t, r8, 1.6))
    L.texto(960, 150, "la racha más fuerte medida", 60, BLANCO, "black")
    L.texto(960, 225, "fuera de un tornado", 44, mezcla(FONDO, GRIS, p), "extrabold")
    dibuja = 408 * p
    L.texto(960, 420, miles(dibuja), 270, AMARILLO, "black")
    L.texto(960, 580, "km/h", 76, BLANCO, "black")
    rotulo(L, 960, 720, "isla de Barrow (Australia), 1996", 48, CIAN, rebote(prog(t, r8 + (dur - r8) * 0.6, 0.35)))


def cuatro_veces(L, t, dur, ctx):
    """9: el aire del ecuador iría cuatro veces más rápido, más que el sonido."""
    datos = [("Viento récord", 408, CIAN, 0.1), ("Sonido", 1235, GRIS, 1.0), ("Aire del ecuador", 1670, AMARILLO, 0.4)]
    for i, (n, v, c, ini) in enumerate(datos):
        y = 250 + i * 190
        p = sale(prog(t, ini, 0.9))
        L.texto(240, y - 58, n, 46, mezcla(FONDO, BLANCO, clamp(p * 3)), "extrabold", "lm")
        L.caja(240 + 600, y + 14, 1200, 64, relleno=PANEL, radio=30)
        w = 1200 * v / 1670 * p
        if w > 40:
            L.caja(240 + w / 2, y + 14, w, 64, relleno=c, radio=30)
        L.texto(240 + w + 26, y + 14, ("≈ " if v != 408 else "") + miles(v * p), 54, c, "black", "lm")
    rotulo(L, 1560, 120, "4 veces más", 72, AMARILLO, rebote(prog(t, 1.5, 0.35)))
    if t > dur * 0.6:
        rotulo(L, 960, 790, "más rápido que el sonido", 54, ROJO, rebote(prog(t, dur * 0.62, 0.35)))


def arranca(L, t, dur, ctx):
    """10: un viento así arrancaría todo lo que no estuviera agarrado a la roca."""
    L.caja(960, 540, 2300, 1300, relleno=mezcla(FONDO, (120, 130, 120), 0.45), radio=0)
    L.poligono([(-200, 1200), (-200, 760), (300, 730), (800, 770), (1300, 735), (2120, 765), (2120, 1200)], ROCA)
    q = suave(prog(t, dur * 0.28, dur * 0.6))
    for i, x in enumerate((260, 520, 1580)):
        a = clamp((q - 0.10 * i) * 2.2)
        arbol(L, x + 1500 * a * a, 750 - 420 * a, 1.0, 0.25 + 2.6 * a, a > 0.05)
    b = clamp((q - 0.15) * 1.6)
    casa(L, 1080, 762, 1.3 * (1 if b < 1 else 0), b)
    c = clamp((q - 0.3) * 1.8)
    coche(L, 800 + 1500 * c * c, 744 - 300 * c, 1.0, 2.2 * c, NARANJA)
    for i in range(30):                                          # polvo
        x = -100 + ((ctx.T * (1700 + 90 * (i % 7)) + i * 211) % 2200)
        L.linea(x, 120 + (i * 89) % 640, x + 150, 120 + (i * 89) % 640, (226, 214, 186, 120), 5)
    rotulo(L, 960, 130, "solo quedaría la roca", 66, AMARILLO, rebote(prog(t, dur * 0.7, 0.35)))


def llega_mar(L, t, dur, ctx):
    """11: detrás del viento, el mar, que tampoco ha frenado."""
    L.caja(960, 540, 2300, 1300, relleno=mezcla(FONDO, (110, 130, 146), 0.5), radio=0)
    L.poligono([(-200, 1200), (-200, 760), (300, 730), (800, 770), (1300, 735), (2120, 765), (2120, 1200)], ROCA)
    x = -700 + 2500 * suave(prog(t, 0.2, dur * 0.95))
    pts = [(-300, 1200), (-300, 260)]
    for j in range(41):
        q = j / 40
        pts.append((-300 + (x + 300) * q, 260 - 60 * q + 18 * math.sin(q * 26 - ctx.T * 6)))
    pts += [(x + 190, 215), (x + 260, 330), (x + 130, 300), (x + 40, 440), (x + 10, 640), (x + 90, 1200)]
    L.poligono(pts, AGUA)
    for k in range(3):
        for j in range(24):
            q = j / 24
            xx = -300 + (x + 260) * q
            L.circulo(xx, 340 + 130 * k + 16 * math.sin(q * 18 + k - ctx.T * 5), 7, relleno=(150, 210, 240, 150))
    for j in range(16):
        L.circulo(x + 150 + 90 * math.sin(j * 1.9 + ctx.T * 5), 200 + 12 * j + 20 * math.sin(j * 3 + ctx.T * 4), 40 + 14 * math.sin(j * 2.1),
                  relleno=(238, 248, 255))
    rotulo(L, 960, 130, "y detrás, el mar", 72, CIAN, rebote(prog(t, 0.3, 0.35)))


def polos(L, t, dur, ctx):
    """12-13: el único sitio sin tirón: los polos."""
    r13 = ctx.rel(13)
    if t < r13:
        q = suave(prog(t, dur * 0.12, r13 * 0.7))
        esfera(L, 960, 470, 330, -ctx.T * 25, inclina=0.12 + 1.25 * q)
        if q > 0.95:
            L.circulo(960, 470 - 330 * math.sin(math.pi / 2 - 1.37), 26 + 8 * math.sin(ctx.T * 7), borde=ROJO, grosor=8)
        rotulo(L, 960, 110, "los polos", 84, AMARILLO, rebote(prog(t, r13 * 0.72, 0.35)))
        return
    esfera(L, 640, 450, 340, -ctx.T * 12, inclina=1.45)
    x, y = 640, 450 - 340 * math.sin(math.pi / 2 - 1.45)
    figura(L, x, y - 46, 0.5, 0.0, ctx.T)
    a = ctx.T * 0.9
    for i in range(14):                                          # flecha circular lenta
        b = a + i * 0.16
        L.circulo(x + 120 * math.cos(b), y + 116 * math.sin(b), 4 + 0.7 * i, relleno=(255, 197, 61, 90 + 11 * i))
    p = rebote(prog(t, r13 + 0.4, 0.4))
    L.texto(1430, 320, "≈ 0", 230 * p, VERDE, "black")
    L.texto(1430, 480, "km/h", 76 * p, BLANCO, "black")
    rotulo(L, 1430, 640, "una vuelta al día, sin tirón", 46, CIAN, rebote(prog(t, r13 + 1.6, 0.35)))


def casa_polo(L, t, dur, ctx):
    """14: del viento y del mar no se libra nadie; no te compres la casa todavía."""
    L.caja(960, 540, 2300, 1300, relleno=mezcla(FONDO, (120, 170, 210), 0.5), radio=0)
    L.poligono([(-200, 1200), (-200, 690), (400, 660), (960, 690), (1500, 655), (2120, 690), (2120, 1200)], (232, 240, 248))
    for i in range(50):
        x = (i * 397 + ctx.T * (300 + 40 * (i % 5))) % 2100 - 90
        L.circulo(x, (i * 211 + ctx.T * 120) % 760, 4 + i % 3, relleno=(255, 255, 255, 190))
    casa(L, 960, 700, 1.7, 0.0, (222, 120, 92))
    p = rebote(prog(t, dur * 0.35, 0.4))
    L.linea(1330, 710, 1330, 560, (120, 82, 54), 16)
    L.caja(1330, 500, 300 * p, 130 * p, relleno=ROJO, borde=BLANCO, grosor=5, radio=14)
    L.texto(1330, 500, "SE VENDE", 52 * p, BLANCO, "black")
    if t > dur * 0.62:
        rotulo(L, 960, 130, "todavía no la compres", 70, AMARILLO, rebote(prog(t, dur * 0.62, 0.35)))


ESCENAS = [(1, frenazo, "impacto"), (3, ecuador, "barrido"), (5, juntos, "barrido"), (6, continua, "impacto"), (7, viento, "silbido"),
           (9, cuatro_veces, "barrido"), (10, arranca, "silbido"), (11, llega_mar, "impacto"), (12, polos, "barrido"),
           (14, casa_polo, "barrido")]

EFECTOS = [(2, 2.4, "impacto"), (4, 0.2, "toque"), (7, 1.2, "impacto"), (8, 0.2, "toque"), (9, 1.5, "toque2"), (13, 0.4, "toque2"),
           (14, 2.0, "toque")]

SILENCIOS = [(7, 0.4)]

MOSTRAR = {}

CLAVES = {"frenazo": "naranja", "autobus": "amarillo", "ecuador": "cian", "setenta": "amarillo", "viento": "cian",
          "cuatrocientos": "amarillo", "ocho": "amarillo", "sonido": "naranja", "roca": "naranja", "mar": "cian",
          "polos": "amarillo", "casa": "amarillo", "1996": "amarillo"}

PLANOS = {}

PLANOS_REALES = [{"linea": 3, "dura": 3.2, "archivo": "Crew_Earth_Observations_(4K).webm", "desde": 32.0, "recorte": "crop=iw*0.84:ih*0.84",
                  "credito": "Imagen: NASA Johnson (dominio público)", "credito_en": "Image: NASA Johnson (public domain)"},
                 {"linea": 7, "retraso": 1.8, "dura": 2.0, "archivo": "International_Space_Station_Captures_Views_of_Hurricane_Lane.webm",
                  "desde": 30.0, "credito": "Huracán Lane (2018): NASA Goddard, CC BY 2.0",
                  "credito_en": "Hurricane Lane (2018): NASA Goddard, CC BY 2.0"}]

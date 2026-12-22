"""Apertura del vídeo 007: la oferta de 50 millones. Piezas comunes: directivo, sobre, videoclub, película."""
from __future__ import annotations

import math

from .escenas_005_apertura import billete, bocadillo, contar, cruz, tienda
from .escenas_006_apertura import PANEL, PIEL, estelas, figura, rotulo
from .lienzo import (AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave)

MORADO = (104, 84, 190)          # color propio para la cadena: ni su logotipo ni sus colores
ROJO_SOBRE = (196, 48, 52)
CINTAS = [(214, 84, 70), (70, 140, 200), (226, 178, 70), (90, 170, 120), (160, 110, 190), (220, 130, 70)]


def directivo(L, x, y, e=1.0, traje=(60, 70, 92), corbata=ROJO, T=0.0, gesto="serio", brazo=0.0, pelo=(70, 56, 48)):
    """Persona con traje de cintura para arriba; (x, y) es el cuello. `brazo` 0-1 levanta la mano derecha en señal de alto."""
    k = e
    if k <= 0.04:
        return
    L.linea(x - 96 * k, y + 60 * k, x - 124 * k, y + 220 * k, mezcla(traje, FONDO, 0.2), 52 * k)
    b = suave(brazo)
    mx, my = x + (124 + 60 * b) * k, y + (220 - 260 * b) * k
    L.linea(x + 96 * k, y + 60 * k, mx, my, mezcla(traje, FONDO, 0.2), 52 * k)
    if b > 0.3:
        L.circulo(mx + 6 * k, my - 34 * k, 36 * k, relleno=PIEL)
        for i in range(4):
            L.linea(mx + (-18 + i * 15) * k, my - 50 * k, mx + (-22 + i * 18) * k, my - 92 * k, PIEL, 13 * k)
    L.caja(x, y + 160 * k, 240 * k, 300 * k, relleno=traje, radio=60 * k)
    L.poligono([(x - 42 * k, y + 8 * k), (x + 42 * k, y + 8 * k), (x, y + 140 * k)], BLANCO)
    L.poligono([(x - 12 * k, y + 20 * k), (x + 12 * k, y + 20 * k), (x + 17 * k, y + 110 * k), (x, y + 134 * k), (x - 17 * k, y + 110 * k)], corbata)
    L.circulo(x, y - 74 * k, 84 * k, relleno=PIEL)
    for i in range(9):
        a = math.pi + 0.18 + i * (math.pi - 0.36) / 8
        L.circulo(x + 78 * k * math.cos(a), y - 88 * k + 66 * k * math.sin(a), 24 * k, relleno=pelo)
    ojo = 1.0 if (T * 0.4) % 1 < 0.95 else 0.2
    for s in (-1, 1):
        if gesto == "rie":
            L.linea(x + s * 32 * k - 14 * k, y - 76 * k, x + s * 32 * k, y - 88 * k, FONDO, 6 * k)
            L.linea(x + s * 32 * k, y - 88 * k, x + s * 32 * k + 14 * k, y - 76 * k, FONDO, 6 * k)
        else:
            L.elipse(x + s * 32 * k, y - 78 * k, 9 * k, 11 * k * ojo, relleno=FONDO)
            incl = 8 if gesto == "enfado" else 0
            L.linea(x + s * 48 * k, y - (106 + incl) * k, x + s * 16 * k, y - (104 - incl) * k, pelo, 7 * k)
    if gesto == "rie":
        L.elipse(x, y - 34 * k, 32 * k, 20 * k, relleno=(110, 30, 34))
    elif gesto == "triste" or gesto == "enfado":
        L.linea(x - 24 * k, y - 28 * k, x, y - 38 * k, FONDO, 7 * k)
        L.linea(x, y - 38 * k, x + 24 * k, y - 28 * k, FONDO, 7 * k)
    else:
        L.linea(x - 22 * k, y - 36 * k, x + 22 * k, y - 36 * k, FONDO, 7 * k)


def sobre(L, x, y, e=1.0, ang=0.0, nombre=True, color=ROJO_SOBRE):
    """Sobre de correo con el nombre escrito (letra propia, sin logotipo)."""
    k = e
    if k <= 0.04:
        return
    c, s = math.cos(ang), math.sin(ang)

    def p(a, b):
        return x + (a * c - b * s) * k, y + (a * s + b * c) * k
    L.poligono([p(-170, -110), p(170, -110), p(170, 110), p(-170, 110)], color)
    L.poligono([p(-170, -110), p(170, -110), p(0, 26)], mezcla(color, BLANCO, 0.18))
    L.linea(*p(-170, -110), *p(0, 26), mezcla(color, FONDO, 0.3), 5 * k)
    L.linea(*p(170, -110), *p(0, 26), mezcla(color, FONDO, 0.3), 5 * k)
    if nombre and abs(ang) < 0.02:
        L.texto(x, y + 70 * k, "Netflix", 54 * k, BLANCO, "black", literal=True)


def peli(L, x, y, e=1.0, color=CINTAS[0], disco=False):
    """Carátula de película (o disco)."""
    k = e
    if k <= 0.04:
        return
    if disco:
        L.circulo(x, y, 74 * k, relleno=(206, 214, 226))
        L.circulo(x, y, 54 * k, relleno=(180, 196, 220))
        L.circulo(x, y, 18 * k, relleno=FONDO)
        return
    L.caja(x, y, 104 * k, 150 * k, relleno=color, radio=8 * k)
    L.caja(x, y - 14 * k, 80 * k, 84 * k, relleno=mezcla(color, FONDO, 0.45), radio=6 * k)
    L.poligono([(x - 14 * k, y - 38 * k), (x - 14 * k, y + 10 * k), (x + 24 * k, y - 14 * k)], BLANCO)
    L.caja(x, y + 52 * k, 76 * k, 14 * k, relleno=mezcla(color, BLANCO, 0.6), radio=5 * k)


def baldas(L, x, y, cols=9, filas=3, e=1.0, hueco=None, desplaza=0.0):
    """Estantería de videoclub llena de carátulas."""
    k = e
    w = cols * 124 * k
    L.caja(x, y, w + 50 * k, filas * 190 * k + 30 * k, relleno=(58, 50, 66), radio=14 * k)
    for f in range(filas):
        yy = y + (f - (filas - 1) / 2) * 190 * k
        for c in range(cols):
            if hueco == (c, f):
                continue
            peli(L, x + (c - (cols - 1) / 2) * 124 * k, yy, k, CINTAS[(c * 5 + f * 3 + int(desplaza)) % 6])
        L.caja(x, yy + 84 * k, w + 30 * k, 14 * k, relleno=(96, 84, 108), radio=5 * k)


def videoclub(L, x, y, e=1.0, luz=1.0, cerrado=False, rotulo_="Blockbuster"):
    """Fachada de videoclub inventada, con el nombre en letra corriente."""
    k = e
    if k <= 0.04:
        return
    c = mezcla((70, 74, 84), MORADO, luz)
    L.caja(x, y + 40 * k, 620 * k, 400 * k, relleno=mezcla((34, 38, 48), (72, 70, 96), luz), radio=10 * k)
    L.caja(x, y - 165 * k, 670 * k, 110 * k, relleno=c, radio=16 * k)
    L.texto(x, y - 165 * k, rotulo_, 72 * k, mezcla(GRIS, BLANCO, luz), "black", literal=True)
    vidrio = mezcla((26, 30, 38), (255, 224, 150), luz * 0.75)
    L.caja(x - 120 * k, y + 60 * k, 320 * k, 250 * k, relleno=vidrio, radio=8 * k)
    L.caja(x + 190 * k, y + 90 * k, 150 * k, 290 * k, relleno=vidrio, radio=8 * k)
    if luz > 0.3:
        for i in range(4):
            peli(L, x - 228 * k + i * 72 * k, y + 110 * k, 0.6 * k, CINTAS[i])
    L.linea(x + 190 * k, y - 55 * k, x + 190 * k, y + 235 * k, (40, 44, 54), 7 * k)
    if cerrado:
        for a, b in ((-1, 1), (1, -1)):
            L.linea(x - 280 * k, y + 60 * k - 100 * k * a, x + 40 * k, y + 60 * k - 100 * k * b, (150, 112, 74), 26 * k)
        L.caja(x + 190 * k, y + 70 * k, 140 * k, 60 * k, relleno=ROJO, radio=8 * k)
        L.texto(x + 190 * k, y + 70 * k, "CERRADO", 28 * k, BLANCO, "black")


def noche(L, T, suelo=790):
    L.caja(960, 540, 2300, 1300, relleno=(24, 26, 58), radio=0)
    for i in range(60):
        L.circulo((i * 7919 + i * i * 131) % 1920, (i * i * 37 + i * 211) % 520, 2 + i % 3, relleno=(255, 255, 255, 120 + 60 * (i % 3)))
    L.circulo(1650, 150, 66, relleno=(240, 236, 214))
    L.circulo(1622, 136, 58, relleno=(24, 26, 58))
    L.caja(960, suelo + 200, 2300, 400, relleno=(48, 50, 72), radio=0)


# --- escenas ---------------------------------------------------------------------
def tres_hombres(L, t, dur, ctx):
    """1-2: tres hombres entran a vender su empresa por 50 millones; les dicen que no."""
    r2 = ctx.rel(2)
    if t < r2:
        L.caja(960, 540, 2300, 1300, relleno=mezcla(FONDO, (92, 176, 226), 0.45), radio=0)
        L.caja(1350, 420, 560, 800, relleno=(66, 84, 112), radio=10)
        for f in range(8):
            for c in range(6):
                L.caja(1130 + c * 88, 110 + f * 82, 60, 52, relleno=(150, 190, 220) if (f * 3 + c) % 4 else AMARILLO, radio=4)
        L.caja(1350, 760, 150, 130, relleno=(34, 40, 52), radio=8)
        L.caja(960, 1000, 2300, 360, relleno=(84, 96, 112), radio=0)
        for i in range(3):
            x = 260 + i * 150 + 420 * sale(prog(t, 0.1, r2))
            figura(L, x, 720 + 5 * abs(math.sin(ctx.T * 8 + i)), 0.95, 0.05 * math.sin(ctx.T * 8 + i), ctx.T, (NARANJA, CIAN, VERDE)[i])
        rotulo(L, 480, 150, "Dallas, año 2000", 70, AMARILLO, rebote(prog(t, 0.05, 0.35)))
        return
    u, mitad = t - r2, (dur - r2) * 0.58
    p = sale(prog(u, 0.1, 1.2))
    for i in range(14):
        q = rebote(prog(u, 0.1 + 0.05 * i, 0.4))
        billete(L, 300 + (i % 7) * 220, 640 + 90 * (i // 7) + 20 * (1 - q), 0.85 * q)
    contar(L, 960, 300, 50 * p, 300, AMARILLO, " M$")
    L.texto(960, 500, "eso piden por su empresa", 56, BLANCO, "extrabold")
    if u > mitad:
        rotulo(L, 960, 380, "NO", 300, ROJO, rebote(prog(u, mitad, 0.3)))


def era_netflix(L, t, dur, ctx):
    """3: su empresa se llamaba Netflix."""
    p = rebote(prog(t, dur * 0.35, 0.45))
    for i in range(12):
        a = ctx.T * 0.3 + i * math.tau / 12
        L.linea(960 + 330 * math.cos(a), 430 + 330 * math.sin(a), 960 + 480 * p * math.cos(a) + 1, 430 + 480 * p * math.sin(a), (255, 197, 61, 110), 16)
    sobre(L, 960, 430, 1.9 * (0.75 + 0.25 * p), nombre=t > dur * 0.4)


def bancarrota(L, t, dur, ctx):
    """4: diez años después, Blockbuster estaba en bancarrota."""
    noche(L, ctx.T)
    apaga = 1 - suave(prog(t, dur * 0.4, 0.5))
    parpadeo = 1 if t < dur * 0.4 or (ctx.T * 14) % 2 > 1 else 0.7
    videoclub(L, 960, 520, 1.25, apaga * parpadeo, apaga < 0.1)
    rotulo(L, 960, 130, "10 años después", 66, BLANCO, rebote(prog(t, 0.05, 0.35)))
    rotulo(L, 960, 560, "BANCARROTA", 150, ROJO, rebote(prog(t, dur * 0.68, 0.3)))


def se_rieron(L, t, dur, ctx):
    """5: el cuento de siempre: unos jefes torpes se rieron del futuro."""
    for i in range(3):
        p = rebote(prog(t, 0.1 + 0.15 * i, 0.4))
        directivo(L, 460 + i * 500, 420 + 10 * math.sin(ctx.T * 13 + i), 1.1 * p, ((70, 80, 110), (92, 70, 90), (62, 92, 96))[i],
                  (ROJO, CIAN, AMARILLO)[i], ctx.T, "rie")
    for i in range(6):
        f = (ctx.T * 0.7 + i / 6) % 1
        L.texto(330 + i * 250, 330 - 200 * f, "JA", 50 + 50 * f, mezcla(FONDO, AMARILLO, math.sin(math.pi * f)), "black", literal=True)
    rotulo(L, 960, 800, "la versión de siempre", 58, GRIS, rebote(prog(t, dur * 0.4, 0.35)))


def tenia_sentido(L, t, dur, ctx):
    """6: el problema: decir que no tenía bastante sentido."""
    q = sale(prog(t, dur * 0.35, 0.4))
    directivo(L, 480, 400, 1.25, (70, 80, 110), ROJO, ctx.T, "serio", prog(t, dur * 0.35, 0.4))
    L.texto(1280, 270, "decir que NO", 100, mezcla(FONDO, ROJO, sale(prog(t, dur * 0.2, 0.3))), "black")
    L.texto(1280, 400, "tenía bastante sentido", 76, mezcla(FONDO, AMARILLO, q), "black")
    for i in range(3):
        p = sale(prog(t, dur * 0.55 + 0.15 * i, 0.4))
        L.caja(1280, 530 + i * 76, 760 * p, 52, relleno=PANEL, radio=16)
        L.circulo(940, 530 + i * 76, 14 * p, relleno=VERDE)


def otra_decision(L, t, dur, ctx):
    """7-8: siete años más tarde tomó otra decisión, de la que se habla mucho menos."""
    r8 = ctx.rel(8)
    p = suave(prog(t, 0.1, r8 * 0.75))
    L.linea(360, 450, 1560, 450, PANEL, 16)
    L.linea(360, 450, 360 + 1200 * p, 450, AMARILLO, 16)
    for x, s, c, ini in ((360, "2000", ROJO, 0.0), (1560, "2007", CIAN, r8 * 0.7)):
        g = rebote(prog(t, ini, 0.35))
        L.circulo(x, 450, 40 * g, relleno=c)
        L.texto(x, 320, s, 100 * g, c, "black", literal=True)
    rotulo(L, 360, 580, "el famoso no", 48, ROJO, rebote(prog(t, 0.3, 0.35)))
    if t > r8:
        g = rebote(prog(t, r8 + 0.2, 0.35))
        L.circulo(1560, 450, 76 + 10 * math.sin(ctx.T * 6), borde=CIAN, grosor=6)
        L.texto(1560, 450, "?", 80 * g, BLANCO, "black")
        rotulo(L, 1400, 620, "de esta casi no se habla", 54, CIAN, g)


ESCENAS = [(1, tres_hombres, "impacto"), (3, era_netflix, "silbido"), (4, bancarrota, "impacto"), (5, se_rieron, "barrido"),
           (6, tenia_sentido, "silbido"), (7, otra_decision, "barrido")]
EFECTOS = [(2, 0.1, "toque"), (2, 2.0, "impacto"), (3, 0.8, "toque2"), (4, 1.8, "impacto"), (6, 1.2, "toque"), (8, 0.2, "toque2")]
SILENCIOS = [(3, 0.4), (6, 0.4)]
MOSTRAR = {"blocbaster": "Blockbuster", "netflix": "Netflix"}
CLAVES = {"cincuenta": "amarillo", "millones": "amarillo", "netflix": "naranja", "bancarrota": "naranja", "sentido": "amarillo",
          "decision": "cian", "menos": "cian"}
PLANOS = {}
PLANOS_REALES = []

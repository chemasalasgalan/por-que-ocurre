"""Bloque 5 del vídeo 001: para qué sirve saberlo, a qué velocidad vamos, qué no se sabe y cierre."""
from __future__ import annotations

import math

from .escenas_001 import PANEL, estelas, globo, visto
from .escenas_001_b1 import persona
from .escenas_001_b2 import ficha
from .escenas_001_b3 import cruz
from .escenas_001_b4 import bascula, disco, pendulo
from .lienzo import (AMARILLO, AZUL_OSCURO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog,
                     rebote, sale, suave)


def aparece(t, ini, d=0.4):
    return sale(prog(t, ini, d))


def golpe(L, x, y, texto, tam, t, ini, color=AMARILLO, peso="black"):
    g = rebote(prog(t, ini, 0.35))
    if g > 0:
        L.texto(x, y, texto, tam * g, color, peso)
    return g


def sello(L, x, y, texto, t, ini, relleno=AMARILLO, ancho=700, alto=140, tam=72, tinta=FONDO):
    g = rebote(prog(t, ini, 0.35))
    if g > 0:
        L.caja(x, y, ancho * g, alto * g, relleno=relleno, radio=40)
        L.texto(x, y, texto, tam * g, tinta, "black")
    return g


def espiral(L, cx, cy, R, T, sentido=1, color=BLANCO, brazos=2, vel=1.5, aplasta=1.0, n=34):
    for b in range(brazos):
        for i in range(n):
            a = sentido * (-T * vel + i * 0.13) + b * math.tau / brazos
            r = R * (0.12 + 0.88 * i / n)
            L.circulo(cx + r * math.cos(a), cy + r * math.sin(a) * aplasta, 5 + 13 * (1 - i / n) * R / 200,
                      relleno=mezcla(FONDO, color, 0.95 - 0.6 * i / n))
    L.circulo(cx, cy, R * 0.07, relleno=FONDO)


def avioncito(L, x, y, direccion=1, color=BLANCO, e=1.0):
    d = direccion
    L.poligono([(x + 60 * d * e, y), (x - 50 * d * e, y - 14 * e), (x - 50 * d * e, y + 14 * e)], color)
    L.poligono([(x + 5 * d * e, y), (x - 30 * d * e, y - 52 * e), (x - 44 * d * e, y - 52 * e), (x - 22 * d * e, y)], color)
    L.poligono([(x + 5 * d * e, y), (x - 30 * d * e, y + 52 * e), (x - 44 * d * e, y + 52 * e), (x - 22 * d * e, y)], color)


def cohete(L, x, y, e=1.0, fuego=0.0, T=0.0):
    if fuego > 0:
        largo = (70 + 26 * math.sin(T * 30)) * fuego * e
        L.poligono([(x - 18 * e, y + 60 * e), (x + 18 * e, y + 60 * e), (x, y + 60 * e + largo)], NARANJA)
        L.poligono([(x - 9 * e, y + 60 * e), (x + 9 * e, y + 60 * e), (x, y + 60 * e + largo * 0.6)], AMARILLO)
    L.caja(x, y, 44 * e, 120 * e, relleno=BLANCO, radio=10 * e)
    L.poligono([(x - 22 * e, y - 56 * e), (x + 22 * e, y - 56 * e), (x, y - 110 * e)], ROJO)
    L.poligono([(x - 22 * e, y + 30 * e), (x - 46 * e, y + 62 * e), (x - 22 * e, y + 60 * e)], ROJO)
    L.poligono([(x + 22 * e, y + 30 * e), (x + 46 * e, y + 62 * e), (x + 22 * e, y + 60 * e)], ROJO)
    L.circulo(x, y - 20 * e, 11 * e, relleno=CIAN)


def barra(L, x, y, ancho, valor, color, p=1.0, alto=54):
    L.caja(x + ancho / 2, y, ancho, alto, relleno=PANEL, radio=alto / 2)
    largo = max(alto * 0.3, ancho * clamp(valor) * p)
    L.caja(x + largo / 2, y, largo, alto, relleno=color, radio=min(alto / 2, largo / 2))


# --- escenas ---------------------------------------------------------------
def importa(L, t, dur, ctx):
    r2, r3 = ctx.rel(2), ctx.rel(3)
    estelas(L, ctx.T, 0.3, 18)
    if t < r3:
        if t < r2:
            L.texto(960, 420, "?", 560 + 24 * math.sin(ctx.T * 4), mezcla(FONDO, AMARILLO, 0.25 + 0.75 * aparece(t, 0.1)), "black")
        golpe(L, 960, 330, "¿Por qué importa?", 150, t, r2, BLANCO)
        L.texto(960, 520, "¿no es solo una curiosidad?", 64, mezcla(FONDO, GRIS, aparece(t, r2 + (r3 - r2) * 0.55)), "black")
    else:
        golpe(L, 520, 420, "No", 380, t, r3)
        sello(L, 1300, 420, "dos ejemplos", t, r3 + (dur - r3) * 0.4, ancho=660)


def huracanes(L, t, dur, ctx):
    r5, r6, r7 = ctx.rel(5), ctx.rel(6), ctx.rel(7)
    if t < r5:
        espiral(L, 560, 460, 300, ctx.T)
        golpe(L, 1340, 380, "1. Los huracanes", 100, t, 0.05, CIAN)
        return
    if t < r7:
        cx, cy, R = 600, 470, 310
        giro = (t - r5) * 0.45
        disco(L, cx, cy, R, -giro)
        L.texto(cx, 110, "El hemisferio norte, visto desde arriba", 42, BLANCO, "black")
        viaje = (r7 - r5) * 0.45
        q = prog(t, r5 + 1.0, viaje)
        extra = max(0.0, t - (r5 + 1.0 + viaje))
        n = int(40 * clamp(q))
        # el aire sale del polo en línea recta; cada punto del rastro queda pegado al suelo y gira con él
        ant = None
        for i in range(n + 1):
            f = i / 40
            desfase = -((q - f) * viaje + extra) * 0.45
            x = cx + R * 0.9 * f * math.sin(desfase)
            y = cy - R * 0.9 * f * math.cos(desfase)
            if ant:
                L.linea(ant[0], ant[1], x, y, AMARILLO, 9)
            ant = (x, y)
        if ant:
            L.circulo(ant[0], ant[1], 20, relleno=BLANCO)
        ficha(L, 1400, 300, "el aire intenta seguir recto", aparece(t, r5 + (r6 - r5) * 0.3), BLANCO, ancho=800, tam=44)
        ficha(L, 1400, 440, "el suelo gira debajo", aparece(t, r6 + (r7 - r6) * 0.45), CIAN, ancho=800, tam=44)
        ficha(L, 1400, 580, "su rastro sobre el suelo se curva", aparece(t, r6 + (r7 - r6) * 0.75), AMARILLO, ancho=800, tam=42)
    else:
        L.texto(960, 100, "Por eso giran así", 60, BLANCO, "black")
        p = aparece(t, r7, 0.5)
        espiral(L, 520, 460, 250 * p, ctx.T, 1, BLANCO)
        L.texto(520, 760, "hemisferio norte", 46, mezcla(FONDO, CIAN, p), "black")
        p2 = aparece(t, r7 + (dur - r7) * 0.6, 0.5)
        if p2 > 0:
            espiral(L, 1400, 460, 250 * p2, ctx.T, -1, BLANCO)
            L.texto(1400, 760, "hemisferio sur", 46, mezcla(FONDO, NARANJA, p2), "black")


def lavabo(L, t, dur, ctx):
    r9, r10 = ctx.rel(9), ctx.rel(10)
    if t < r9:
        estelas(L, ctx.T, 0.3, 18)
        L.texto(960, 300, "Un efecto de", 60, GRIS, "black")
        golpe(L, 960, 430, "distancias grandes", 110, t, r9 * 0.25, CIAN)
        golpe(L, 960, 580, "y tiempos largos", 110, t, r9 * 0.6, AMARILLO)
        return
    cx, cy = 560, 480
    L.caja(cx, cy, 640, 460, relleno=mezcla(FONDO, BLANCO, 0.85), radio=120)
    L.caja(cx, cy, 560, 380, relleno=mezcla(FONDO, CIAN, 0.55), radio=90)
    espiral(L, cx, cy, 150, ctx.T, 1 if int(ctx.T / 2.2) % 2 == 0 else -1, BLANCO, vel=3.0)
    L.circulo(cx, cy, 20, relleno=FONDO)
    L.texto(1400, 130, "¿El lavabo gira según el hemisferio?", 46, BLANCO, "black")
    g = rebote(prog(t, r9 + (r10 - r9) * 0.75, 0.35))
    if g > 0:
        L.caja(1400, 300, 520 * g, 170 * g, relleno=ROJO, radio=40)
        L.texto(1400, 300, "FALSO", 120 * g, BLANCO, "black")
    if t >= r10:
        L.texto(1400, 470, "Pesa muchísimo más:", 44, GRIS, "black")
        ficha(L, 1400, 580, "la forma del recipiente", aparece(t, r10 + (dur - r10) * 0.2), AMARILLO, ancho=760, tam=44)
        ficha(L, 1400, 710, "el movimiento que ya tenía el agua", aparece(t, r10 + (dur - r10) * 0.5), CIAN, ancho=760, tam=40)


def cohetes(L, t, dur, ctx):
    r12, r13, r14 = ctx.rel(12), ctx.rel(13), ctx.rel(14)
    if t < r12:
        cohete(L, 560, 520 - 260 * suave(prog(t, 0.2, r12)), 2.2, 1.0, ctx.T)
        golpe(L, 1340, 380, "2. Los cohetes", 100, t, 0.05, NARANJA)
        return
    cx, cy, R = 520, 470, 200
    globo(L, cx, cy, R, ctx.T * 0.9)
    if t < r13:
        a = -ctx.T * 1.1
        L.circulo(cx, cy, R + 90, borde=mezcla(FONDO, BLANCO, 0.3), grosor=4)
        L.caja(cx + (R + 90) * math.cos(a), cy + (R + 90) * math.sin(a), 44, 30, relleno=BLANCO, radio=6)
        L.texto(1380, 130, "Para quedarse en órbita", 54, BLANCO, "black")
        q = suave(prog(t, r12 + 0.6, 1.8))
        L.texto(1380, 290, f"{int(28000 * q):,}".replace(",", ".") + " km/h", 110, AMARILLO, "black")
        mitad = r12 + (r13 - r12) * 0.55
        if t >= mitad:
            p = aparece(t, mitad, 0.6)
            barra(L, 980, 480, 800, 1.0, mezcla(FONDO, AMARILLO, 0.55), 1.0)
            barra(L, 980, 480, 800, 0.06, VERDE, p)
            L.texto(980, 570, "el suelo ya te regala una parte", 44, mezcla(FONDO, VERDE, p), "black", "lm")
    elif t < r14:
        L.linea(cx - R, cy, cx + R, cy, AMARILLO, 5)
        q = prog(t, r13 + (r14 - r13) * 0.35, (r14 - r13) * 0.6)
        sube = suave(q)
        cohete(L, cx + R + 40 + 170 * sube * sube, cy - 30 - 150 * sube, 0.9, 1.0 if q > 0 else 0.0, ctx.T)
        L.flecha(cx + R + 40, cy + 110, cx + R + 330, cy + 110, AMARILLO, 10, 30)
        L.texto(cx + R + 185, cy + 160, "hacia el este", 38, AMARILLO, "black")
        L.texto(1380, 130, "Lanzando desde el ecuador", 54, BLANCO, "black")
        sello(L, 1400, 330, "+1.670 km/h", t, r13 + (r14 - r13) * 0.45, VERDE, ancho=720, alto=170, tam=96)
        L.texto(1400, 480, "antes de encender el motor", 44, mezcla(FONDO, BLANCO, aparece(t, r13 + (r14 - r13) * 0.75)), "black")
    else:
        L.linea(cx - R, cy, cx + R, cy, AMARILLO, 5)
        for k, (lat, nombre) in enumerate(((5, "Kourou"), (28, "Cabo Cañaveral"))):
            p = aparece(t, r14 + (dur - r14) * (0.12 + 0.18 * k))
            if p > 0:
                a = math.radians(lat)
                x, y = cx + R * math.cos(a) * 0.72, cy - R * math.sin(a)
                L.circulo(x, y, 14, relleno=NARANJA)
                L.linea(x, y, cx + R + 60, y, NARANJA, 4)
                L.texto(cx + R + 80, y, f"{nombre}, {lat}° N", 34, mezcla(FONDO, NARANJA, p), "black", "lm")
        ficha(L, 1420, 500, "bases en latitudes bajas", aparece(t, r14 + (dur - r14) * 0.1), AMARILLO, ancho=760, tam=44)
        ficha(L, 1420, 640, "despegues hacia el este", aparece(t, r14 + (dur - r14) * 0.6), VERDE, ancho=760, tam=44)


def vuelos(L, t, dur, ctx):
    r16, r17, r18, r19, r20 = (ctx.rel(n) for n in (16, 17, 18, 19, 20))
    if t < r16:
        estelas(L, ctx.T, 0.3, 18)
        L.texto(960, 330, "Una idea extendida", 100, mezcla(FONDO, BLANCO, aparece(t, 0.1)), "black")
        golpe(L, 960, 500, "que conviene descartar", 100, t, r16 * 0.5, NARANJA)
    elif t < r18:
        cx, cy, R = 600, 480, 290
        disco(L, cx, cy, R, -(t - r16) * 0.4)
        a = (t - r16) * 0.25
        avioncito(L, cx + (R + 70) * math.sin(a), cy - (R + 70) * math.cos(a), 1 if math.cos(a) > 0 else -1, BLANCO, 0.8)
        L.texto(1400, 250, "«Hacia el oeste", 60, GRIS, "black")
        L.texto(1400, 330, "el destino viene", 60, GRIS, "black")
        L.texto(1400, 410, "a tu encuentro»", 60, GRIS, "black")
        if t >= r17:
            cruz(L, 1400, 330, 170, rebote(prog(t, r17, 0.3)), ROJO, 26)
            sello(L, 1400, 640, "No funciona así", t, r17 + 0.2, ROJO, ancho=760, tinta=BLANCO)
    elif t < r19:
        L.texto(960, 100, "El avión ya lleva el giro puesto", 58, BLANCO, "black")
        L.caja(700, 460, 1000, 420, relleno=mezcla(FONDO, CIAN, 0.18), borde=CIAN, grosor=5, radio=50)
        L.texto(700, 290, "el aire también gira con la Tierra", 36, CIAN, "black")
        avioncito(L, 700 + 200 * math.sin(ctx.T * 0.8), 470, 1 if math.cos(ctx.T * 0.8) > 0 else -1, BLANCO, 1.3)
        L.flecha(250, 720, 1150, 720, AMARILLO, 10, 30)
        L.texto(700, 770, "todo junto, hacia el este", 36, AMARILLO, "black")
        ficha(L, 1540, 380, "comparte el giro", aparece(t, r18 + (r19 - r18) * 0.2), AMARILLO, ancho=600, tam=44)
        ficha(L, 1540, 520, "como el helicóptero", aparece(t, r18 + (r19 - r18) * 0.7), BLANCO, ancho=600, tam=44)
    elif t < r20:
        L.texto(960, 100, "La causa real: vientos de gran altura", 56, BLANCO, "black")
        for k in range(7):
            y = 250 + k * 70
            x = (ctx.T * (260 + 30 * (k % 3)) + k * 300) % 2300 - 200
            L.flecha(x, y, x + 260, y, mezcla(FONDO, CIAN, 0.5), 8, 26)
        L.texto(960, 800, "oeste  →  este", 44, CIAN, "black")
        p = aparece(t, r19 + (r20 - r19) * 0.6)
        avioncito(L, 520 + 60 * math.sin(ctx.T * 2), 360, 1, AMARILLO, 1.3)
        avioncito(L, 1400 + 20 * math.sin(ctx.T * 2), 600, -1, NARANJA, 1.3)
        ficha(L, 520, 470, "a favor: llega antes", p, AMARILLO, ancho=560, tam=42)
        ficha(L, 1400, 710, "en contra: tarda más", aparece(t, r19 + (r20 - r19) * 0.8), NARANJA, ancho=560, tam=42)
    else:
        L.texto(960, 110, "Influye, pero dando un rodeo", 60, BLANCO, "black")
        pasos = [("giro del planeta", CIAN), ("dirección de los vientos", AMARILLO), ("duración del vuelo", NARANJA)]
        for k, (texto, color) in enumerate(pasos):
            p = aparece(t, r20 + (dur - r20) * (0.1 + 0.28 * k))
            ficha(L, 960, 300 + k * 180, texto, p, color, ancho=860, tam=52)
            if k < 2 and p > 0.9:
                L.flecha(960, 360 + k * 180, 960, 420 + k * 180, mezcla(FONDO, BLANCO, 0.6), 8, 26)


def ingenieria(L, t, dur, ctx):
    estelas(L, ctx.T, 0.3, 18)
    L.texto(960, 300, "Lo que tu cuerpo no percibe", 80, mezcla(FONDO, BLANCO, aparece(t, 0.1)), "black")
    sello(L, 960, 520, "la ingeniería lo aprovecha a diario", t, dur * 0.42, ancho=1400, alto=170, tam=70)


def respecto(L, t, dur, ctx):
    r23, r24 = ctx.rel(23), ctx.rel(24)
    estelas(L, ctx.T, 0.3, 18)
    if t < r24:
        golpe(L, 960, 300, "1.600 km/h", 220, t, r23 * 0.3)
        L.texto(960, 540, "¿esa es nuestra velocidad?", 80, mezcla(FONDO, BLANCO, aparece(t, r23 + (r24 - r23) * 0.5)), "black")
    else:
        L.texto(960, 300, "Depende de", 90, BLANCO, "black")
        sello(L, 960, 500, "respecto a qué", t, r24 + (dur - r24) * 0.35, CIAN, ancho=1000, alto=210, tam=120)


def ciudades(L, t, dur, ctx):
    r26, r27 = ctx.rel(26), ctx.rel(27)
    L.texto(960, 100, "Respecto al centro de la Tierra", 58, BLANCO, "black")
    cx, cy, R = 380, 480, 250
    globo(L, cx, cy, R, ctx.T * 0.9)
    mitad26, mitad27 = r26 + (r27 - r26) * 0.4, r27 + (dur - r27) * 0.5
    filas = [("Bogotá", 1664, "≈ 1.670", AMARILLO, 4.7, r26), ("Ciudad de México", 1575, "≈ 1.580", NARANJA, 19.4, mitad26),
             ("Buenos Aires", 1374, "≈ 1.400", CIAN, -34.6, r27), ("Madrid", 1272, "≈ 1.300", VERDE, 40.4, mitad27)]
    if t < r26:
        p = aparece(t, dur * 0.1, 0.6)
        L.texto(1300, 330, "entre 0 y 1.670 km/h", 84, mezcla(FONDO, AMARILLO, p), "black")
        L.texto(1300, 450, "según lo cerca que estés del ecuador", 44, mezcla(FONDO, BLANCO, aparece(t, r26 * 0.55)), "black")
        L.linea(cx - R, cy, cx + R, cy, AMARILLO, 5)
    for k, (nombre, v, texto, color, lat, ini) in enumerate(filas):
        p = aparece(t, ini, 0.7)
        if p <= 0:
            continue
        y = 270 + k * 140
        a = math.radians(lat)
        L.linea(cx - R * math.cos(a), cy - R * math.sin(a), cx + R * math.cos(a), cy - R * math.sin(a), color, 5)
        L.texto(760, y - 48, nombre, 40, BLANCO, "black", "lm")
        barra(L, 760, y, 760, v / 1700, color, p, 46)
        L.texto(1560, y, texto, 54, color, "black", "lm")


def sol(L, t, dur, ctx):
    r29 = ctx.rel(29)
    cx, cy = 640, 470
    L.circulo(cx, cy, 110 + 6 * math.sin(ctx.T * 3), relleno=mezcla(FONDO, AMARILLO, 0.5))
    L.circulo(cx, cy, 90, relleno=AMARILLO)
    L.elipse(cx, cy, 460, 300, borde=mezcla(FONDO, BLANCO, 0.3), grosor=4)
    a = ctx.T * 0.7
    L.circulo(cx + 460 * math.cos(a), cy + 300 * math.sin(a), 26, relleno=CIAN)
    L.texto(1480, 200, "Alrededor del Sol", 60, BLANCO, "black")
    if t >= r29:
        q = suave(prog(t, r29, 1.6))
        L.texto(1480, 370, f"{int(107000 * q):,}".replace(",", "."), 130, AMARILLO, "black")
        L.texto(1480, 470, "km/h", 60, AMARILLO, "black")
        sello(L, 1480, 660, "30 km cada segundo", t, r29 + (dur - r29) * 0.6, CIAN, ancho=720, alto=120, tam=56)


def galaxia(L, t, dur, ctx):
    r31 = ctx.rel(31)
    deriva = 0 if t < r31 else 110 * prog(t, r31, dur - r31)
    cx, cy = 600 + deriva, 470
    espiral(L, cx, cy, 380, ctx.T, 1, mezcla(CIAN, BLANCO, 0.5), brazos=4, vel=0.25, aplasta=0.55, n=40)
    L.circulo(cx, cy, 34, relleno=mezcla(FONDO, AMARILLO, 0.9))
    a = -ctx.T * 0.25
    sx, sy = cx + 230 * math.cos(a), cy + 230 * math.sin(a) * 0.55
    L.circulo(sx, sy, 16, relleno=AMARILLO)
    L.texto(sx, sy - 40, "el Sol", 30, AMARILLO, "black")
    if t < r31:
        L.texto(1440, 200, "Alrededor de la galaxia", 54, BLANCO, "black")
        q = suave(prog(t, dur * 0.3, 1.6))
        ficha(L, 1440, 330, "el Sol nos arrastra con él", aparece(t, dur * 0.08) * (1 if q <= 0 else 0), CIAN, ancho=760, tam=44)
        if q > 0:
            L.texto(1440, 380, "≈ " + f"{int(800000 * q):,}".replace(",", "."), 120, AMARILLO, "black")
            L.texto(1440, 480, "km/h", 60, AMARILLO, "black")
    else:
        L.flecha(cx - 100, 800, cx + 220, 800, NARANJA, 12, 36)
        L.texto(1530, 170, "Y la galaxia entera", 54, BLANCO, "black")
        q = suave(prog(t, r31 + (dur - r31) * 0.45, 1.6))
        if q > 0:
            L.texto(1530, 350, "> " + f"{int(1000000 * q):,}".replace(",", "."), 88, NARANJA, "black")
            L.texto(1530, 440, "km/h", 56, NARANJA, "black")
        L.texto(1530, 590, "respecto al resplandor", 40, mezcla(FONDO, BLANCO, aparece(t, r31 + (dur - r31) * 0.2)), "extrabold")
        L.texto(1530, 640, "del origen del universo", 40, mezcla(FONDO, BLANCO, aparece(t, r31 + (dur - r31) * 0.2)), "extrabold")


def absoluta(L, t, dur, ctx):
    r33, r34, r35 = ctx.rel(33), ctx.rel(34), ctx.rel(35)
    if t < r33:
        cifras = [("1.670", CIAN), ("107.000", AMARILLO), ("800.000", NARANJA), ("1.000.000", ROJO)]
        for k, (c, color) in enumerate(cifras):
            L.texto(330 + k * 420, 330, c, 76, color, "black")
            L.texto(330 + k * 420, 410, "km/h", 36, color, "black")
        L.texto(960, 620, "ninguna es más verdadera que las otras", 60, mezcla(FONDO, BLANCO, aparece(t, r33 * 0.3)), "black")
    elif t < r35:
        estelas(L, ctx.T, 0.3, 18)
        mitad = r33 + (r34 - r33) * 0.6
        L.texto(960, 180, "La lección de fondo", 50, GRIS, "black")
        if t < mitad:
            ficha(L, 960, 420, "la que empezó con el barco de Galileo", aparece(t, r33 + (mitad - r33) * 0.35), CIAN, ancho=1100, tam=50)
        if t >= mitad:
            L.texto(960, 330, "No existe una", 90, BLANCO, "black")
            golpe(L, 960, 470, "velocidad absoluta", 130, t, mitad + 0.3, ROJO)
        if t >= r34:
            sello(L, 960, 690, "solo respecto a algo", t, r34 + (r35 - r34) * 0.3, VERDE, ancho=1000, alto=150, tam=80)
    else:
        mitad = r35 + (dur - r35) * 0.5
        L.caja(960, 300, 1300, 170, relleno=PANEL, borde=AMARILLO, grosor=5, radio=44)
        L.texto(960, 300, "¿A qué velocidad te mueves?", 70, AMARILLO, "black")
        L.texto(960, 440, "es como preguntar", 44, mezcla(FONDO, GRIS, aparece(t, mitad - 0.6)), "black")
        p = aparece(t, mitad)
        L.caja(960, 590, 1300 * p, 170, relleno=PANEL, borde=CIAN, grosor=5, radio=44)
        if p > 0.9:
            L.texto(960, 590, "¿A qué distancia estás?", 70, CIAN, "black")
            L.texto(960, 760, "…¿de dónde?", 60, mezcla(FONDO, BLANCO, aparece(t, mitad + (dur - mitad) * 0.5)), "black")


def suaves(L, t, dur, ctx):
    r37 = ctx.rel(37)
    L.texto(960, 100, "Curvas cada vez más suaves", 60, BLANCO, "black")
    filas = [("giro diario", "0,034 m/s²", 1.0, CIAN), ("órbita alrededor del Sol", "0,006 m/s²", 0.17, AMARILLO),
             ("órbita en la galaxia", "casi cero", 0.004, NARANJA)]
    for k, (nombre, valor, v, color) in enumerate(filas):
        p = aparece(t, dur * (0.1 + 0.2 * k), 0.7)
        y = 320 + k * 150
        L.texto(300, y - 52, nombre, 42, mezcla(FONDO, BLANCO, clamp(p * 3)), "black", "lm")
        if p > 0:
            barra(L, 300, y, 900, v, color, p, 50)
            L.texto(1250, y, valor, 54, color, "black", "lm")
    L.texto(960, 175, "aceleración que produce cada una", 34, GRIS, "extrabold")
    if t >= r37:
        sello(L, 960, 770, "por eso tampoco las notas", t, r37 + 0.2, VERDE, ancho=1000, alto=110, tam=58)


def no_se_sabe(L, t, dur, ctx):
    r39 = ctx.rel(39)
    estelas(L, ctx.T, 0.3, 18)
    if t < r39:
        globo(L, 480, 470, 250, ctx.T * 0.9)
        L.texto(1360, 380, "Una vuelta al día", 80, BLANCO, "black")
        L.texto(1360, 500, "y ya está…", 70, mezcla(FONDO, GRIS, aparece(t, r39 * 0.6)), "black")
    else:
        golpe(L, 960, 300, "Qué no se sabe", 170, t, r39 + 0.1)
        ficha(L, 960, 540, "la Tierra no gira siempre igual", aparece(t, r39 + (dur - r39) * 0.3), CIAN, ancho=1100, tam=56)


def frena(L, t, dur, ctx):
    r41, r42, r43, r44, r45 = (ctx.rel(n) for n in (41, 42, 43, 44, 45))
    if t < r44:
        L.texto(960, 100, "A largo plazo: la Tierra se frena", 58, BLANCO, "black")
        cx, cy, R = 480, 470, 200
        if t >= r41:  # abultamiento de marea, apuntando a la Luna
            L.elipse(cx, cy, R + 50, R + 8, relleno=mezcla(FONDO, CIAN, 0.6))
        globo(L, cx, cy, R, ctx.T * 0.9)
        a = -ctx.T * 0.15
        L.circulo(cx + 420, cy, 46, relleno=mezcla(FONDO, BLANCO, 0.85))
        L.texto(cx + 420, cy + 84, "Luna", 34, GRIS, "black")
        if r41 <= t < r42:
            ficha(L, 1400, 330, "la Luna levanta mareas", aparece(t, r41 + 0.2), CIAN, ancho=760, tam=44)
            ficha(L, 1400, 470, "su roce quita energía al giro", aparece(t, r41 + (r42 - r41) * 0.5), NARANJA, ancho=760, tam=42)
        elif r42 <= t < r43:
            L.texto(1400, 300, "el día se alarga", 54, BLANCO, "black")
            golpe(L, 1400, 440, "≈ 2 ms", 170, t, r42 + (r43 - r42) * 0.35)
            L.texto(1400, 570, "cada siglo", 54, mezcla(FONDO, AMARILLO, aparece(t, r42 + (r43 - r42) * 0.7)), "black")
        elif t >= r43:
            q = suave(prog(t, r43 + 0.3, (r44 - r43) * 0.7))
            L.texto(1400, 300, f"{int(400 * q)} millones de años", 64, BLANCO, "black")
            barra(L, 1040, 430, 720, q, AMARILLO, 1.0)
            L.texto(1400, 540, f"+{q * 2:.1f} horas".replace(".", ","), 90, AMARILLO, "black")
            L.texto(1400, 640, "(orden de magnitud)", 30, GRIS, "extrabold")
    else:
        L.texto(960, 100, "La prueba: corales fósiles", 58, BLANCO, "black")
        cx, cy = 520, 480
        q = prog(t, r44 + 0.5, (r45 - r44) * 0.8)
        n = int(26 * clamp(q))
        for i in range(n, 0, -1):
            L.circulo(cx, cy, 20 + i * 10, relleno=mezcla((120, 70, 60), (235, 200, 170), (i % 2) * 0.7 + 0.15))
        L.texto(cx, 800, "una capa por día", 36, GRIS, "black")
        if t < r45:
            L.texto(1400, 300, "hace 400 millones de años", 46, BLANCO, "black")
            L.texto(1400, 440, f"≈ {int(400 * suave(clamp(q)))}", 170, AMARILLO, "black")
            L.texto(1400, 560, "días por año", 54, AMARILLO, "black")
        else:
            L.texto(1400, 280, "≈ 400 días por año", 54, mezcla(FONDO, AMARILLO, 0.7), "black")
            sello(L, 1400, 480, "días de ≈ 22 horas", t, r45 + (dur - r45) * 0.4, ancho=820, alto=170, tam=76)


def variaciones(L, t, dur, ctx):
    r47, r48 = ctx.rel(47), ctx.rel(48)
    L.texto(960, 100, "A corto plazo: pequeñas variaciones", 56, BLANCO, "black")
    x0, x1, y0 = 200, 1100, 430
    L.linea(x0, y0, x1, y0, mezcla(FONDO, BLANCO, 0.3), 3)
    L.texto(x0, 230, "duración del día", 34, GRIS, "extrabold", "lm")
    ant = None
    n = int(140 * clamp(prog(t, 0.3, 2.5)))
    for k in range(n):
        x = x0 + (x1 - x0) * k / 139
        v = 70 * math.sin(k * 0.21 + 1) * math.sin(k * 0.047) + 30 * math.sin(k * 0.6 + ctx.T * 0.0) + 14 * math.sin(k * 1.9)
        if ant:
            L.linea(ant[0], ant[1], x, y0 + v, CIAN, 6)
        ant = (x, y0 + v)
    if n > 2:
        k = int((ctx.T * 30) % n)
        v = 70 * math.sin(k * 0.21 + 1) * math.sin(k * 0.047) + 30 * math.sin(k * 0.6) + 14 * math.sin(k * 1.9)
        L.circulo(x0 + (x1 - x0) * k / 139, y0 + v, 14, relleno=AMARILLO)
    if r47 <= t < r48:
        for k, nombre in enumerate(("los vientos", "las corrientes oceánicas", "el interior del planeta")):
            ficha(L, 1500, 280 + k * 130, nombre, aparece(t, r47 + (r48 - r47) * (0.05 + 0.2 * k)), (CIAN, AMARILLO, NARANJA)[k], ancho=640, tam=42)
        L.texto(650, 690, "fracciones de milésima de segundo", 44, mezcla(FONDO, BLANCO, aparece(t, r47 + (r48 - r47) * 0.7)), "black")
    elif t >= r48:
        tiembla = 10 * math.sin(ctx.T * 40) * math.exp(-max(0, t - r48 - (dur - r48) * 0.3) * 1.5) if t > r48 + (dur - r48) * 0.3 else 0
        L.texto(1500 + tiembla, 250, "Japón, 2011", 70, BLANCO, "black")
        L.texto(1500, 330, "cálculo de la NASA", 36, GRIS, "extrabold")
        ficha(L, 1500, 430, "redistribuyó masa del planeta", aparece(t, r48 + (dur - r48) * 0.45) * (1 if t < r48 + (dur - r48) * 0.68 else 0), BLANCO, ancho=700, tam=40)
        sello(L, 1500, 500, "−1,8 millonésimas", t, r48 + (dur - r48) * 0.7, NARANJA, ancho=720, alto=150, tam=64)
        L.texto(1500, 630, "de segundo más corto el día", 40, mezcla(FONDO, BLANCO, aparece(t, r48 + (dur - r48) * 0.8)), "black")


def abierta(L, t, dur, ctx):
    r50, r51 = ctx.rel(50), ctx.rel(51)
    mitad = r50 * 0.5
    if t < r50:
        ficha(L, 660, 330, "medirlas", aparece(t, 0.3), VERDE, ancho=700, tam=70)
        visto(L, 1160, 330, 100, prog(t, 0.9, 0.3))
        ficha(L, 660, 560, "predecirlas", aparece(t, mitad), NARANJA, ancho=700, tam=70)
        cruz(L, 1160, 560, 50, rebote(prog(t, mitad + 0.6, 0.3)), ROJO, 18)
    elif t < r51:
        L.texto(960, 250, "¿Cuánto durará el día", 90, BLANCO, "black")
        golpe(L, 960, 400, "dentro de 10 años?", 110, t, r50 + (r51 - r50) * 0.35)
        L.texto(960, 600, "nadie lo sabe con exactitud", 56, mezcla(FONDO, GRIS, aparece(t, r50 + (r51 - r50) * 0.65)), "black")
    else:
        L.texto(960, 130, "Una pregunta abierta", 76, AMARILLO, "black")
        for k in range(4):
            cx, cy, R = 360 + k * 400, 450, 130
            L.circulo(cx, cy, R, relleno=mezcla(FONDO, BLANCO, 0.92), borde=mezcla(FONDO, BLANCO, 0.5), grosor=10)
            a = ctx.T * 1.2 + k * 0.02 * math.sin(ctx.T * 3 + k)
            L.linea(cx, cy, cx + 95 * math.sin(a), cy - 95 * math.cos(a), FONDO, 8)
            L.linea(cx, cy, cx + 60 * math.sin(a / 12 + k), cy - 60 * math.cos(a / 12 + k), FONDO, 12)
            L.circulo(cx, cy, 10, relleno=ROJO)
        L.texto(960, 720, "de ella depende cómo se ajustan los relojes del mundo", 44, mezcla(FONDO, BLANCO, aparece(t, r51 + (dur - r51) * 0.4)), "black")


def principio(L, t, dur, ctx):
    r53, r54, r55, r56 = (ctx.rel(n) for n in (53, 54, 55, 56))
    if t < r53:
        estelas(L, ctx.T, clamp(prog(t, r53 * 0.35, 1.5)) * 1.2 + 0.2, 40)
        L.texto(960, 130, "Volvamos al principio", 60, GRIS, "black")
        L.caja(960, 600, 150, 26, relleno=GRIS, radio=8)
        L.caja(1030, 540, 26, 150, relleno=GRIS, radio=8)
        persona(L, 960, 590, 2.4)
        golpe(L, 960, 760, "más de 1.000 km/h", 90, t, r53 * 0.65)
        return
    L.texto(960, 110, "No lo notas por tres razones", 66, BLANCO, "black")
    razones = [(r54, "Todo lo que te rodea viaja contigo", CIAN), (r55, "Tu cuerpo mide cambios, no velocidad", AMARILLO),
               (r56, "La curva es amplia y lenta: casi nada", NARANJA)]
    for k, (ini, texto, color) in enumerate(razones):
        p = aparece(t, ini)
        if p <= 0:
            continue
        y = 300 + k * 180
        dx = 100 * (1 - p)
        L.caja(960 + dx, y, 1400, 140, relleno=PANEL, borde=color, grosor=5, radio=36)
        L.circulo(350 + dx, y, 50, relleno=color)
        L.texto(350 + dx, y, str(k + 1), 64, FONDO, "black")
        L.texto(450 + dx, y, texto, 50, BLANCO, "black", "lm")


def ahi(L, t, dur, ctx):
    r58 = ctx.rel(58)
    if t < r58:
        estelas(L, ctx.T, 0.3, 18)
        globo(L, 960, 520, 230, ctx.T * 0.9)
        golpe(L, 960, 170, "Pero el giro está ahí", 120, t, 0.1)
        return
    L.texto(960, 100, "El giro está ahí", 60, AMARILLO, "black")
    paso = (dur - r58) / 5.6
    nombres = ["la forma", "la báscula", "el péndulo", "los huracanes", "los cohetes"]
    for k, nombre in enumerate(nombres):
        p = aparece(t, r58 + 0.3 + k * paso)
        if p <= 0:
            continue
        x, y = 240 + k * 360, 430
        L.caja(x, y, 320 * p, 360 * p, relleno=PANEL, borde=(CIAN, AMARILLO, NARANJA, CIAN, AMARILLO)[k], grosor=5, radio=36)
        if p > 0.9:
            if k == 0:
                L.elipse(x, y - 10, 120, 92, relleno=AZUL_OSCURO, borde=CIAN, grosor=5)
            elif k == 1:
                L.caja(x, y + 60, 200, 50, relleno=FONDO, borde=BLANCO, grosor=4, radio=14)
                L.caja(x, y - 30, 170, 80, relleno=FONDO, borde=NARANJA, grosor=4, radio=14)
                L.texto(x, y - 30, "−0,5 %", 40, NARANJA, "black")
            elif k == 2:
                pendulo(L, x, y - 150, 250, ctx.T, 0.3, 2.4, AMARILLO, 22, 4)
            elif k == 3:
                espiral(L, x, y - 10, 120, ctx.T, 1, BLANCO)
            else:
                cohete(L, x, y - 10, 1.2, 1.0, ctx.T)
            L.texto(x, y + 240, nombre, 40, BLANCO, "black")


def quietud(L, t, dur, ctx):
    r60 = ctx.rel(60)
    estelas(L, ctx.T, 0.5, 26)
    if t < r60:
        L.texto(960, 300, "La quietud que sientes", 90, BLANCO, "black")
        L.texto(960, 470, "no prueba que estás parado", 80, mezcla(FONDO, GRIS, aparece(t, r60 * 0.45)), "black")
        cruz(L, 960, 470, 60, rebote(prog(t, r60 * 0.75, 0.3)), ROJO, 18)
    else:
        L.texto(960, 200, "El movimiento", 80, BLANCO, "black")
        ficha(L, 660, 380, "cuando es suave", aparece(t, r60 + (dur - r60) * 0.3), CIAN, ancho=560, tam=52)
        ficha(L, 1260, 380, "y lo compartes con todo", aparece(t, r60 + (dur - r60) * 0.5), AMARILLO, ancho=600, tam=46)
        sello(L, 960, 620, "no se siente", t, r60 + (dur - r60) * 0.8, ancho=900, alto=200, tam=130)


def proximo(L, t, dur, ctx):
    r62, r63 = ctx.rel(62), ctx.rel(63)
    estelas(L, ctx.T, 0.3, 18)
    if t < r63:
        L.texto(960, 110, "En el próximo vídeo", 56, GRIS, "black")
        globo(L, 420, 1150, 560, ctx.T * 0.4)
        ax, ay = 520 + 40 * math.sin(ctx.T * 0.7), 400 + 26 * math.sin(ctx.T * 1.1)
        ang = 0.5 * math.sin(ctx.T * 0.5)
        L.caja(ax, ay, 90, 120, relleno=BLANCO, radio=30)
        L.circulo(ax + 70 * math.sin(ang), ay - 90 * math.cos(ang), 52, relleno=BLANCO)
        L.circulo(ax + 70 * math.sin(ang), ay - 90 * math.cos(ang), 34, relleno=AZUL_OSCURO)
        for s in (-1, 1):
            L.linea(ax + s * 45, ay - 20, ax + s * 110, ay + 10 * math.sin(ctx.T + s), BLANCO, 22)
            L.linea(ax + s * 22, ay + 55, ax + s * 40, ay + 130, BLANCO, 24)
        if t >= r62:
            ficha(L, 1340, 300, "en órbita la gravedad sigue ahí", aparece(t, r62 + 0.3), CIAN, ancho=900, tam=46)
            L.texto(1340, 480, "¿Por qué flotan", 90, mezcla(FONDO, AMARILLO, aparece(t, r62 + (r63 - r62) * 0.6)), "black")
            L.texto(1340, 590, "los astronautas?", 90, mezcla(FONDO, AMARILLO, aparece(t, r62 + (r63 - r62) * 0.6)), "black")
    else:
        golpe(L, 960, 330, "Por Qué Ocurre", 170, t, r63 + 0.1)
        ficha(L, 960, 560, "fuentes en la descripción", aparece(t, r63 + 0.6), BLANCO, ancho=900, tam=52)
        L.texto(960, 720, "Nos vemos en el siguiente", 50, mezcla(FONDO, CIAN, aparece(t, r63 + (dur - r63) * 0.5)), "black")


ESCENAS = [(1, importa, "barrido"), (4, huracanes, "impacto"), (8, lavabo, "barrido"), (11, cohetes, "impacto"),
           (15, vuelos, "barrido"), (21, ingenieria, "impacto"), (22, respecto, "barrido"), (25, ciudades, "barrido"),
           (28, sol, "barrido"), (30, galaxia, "barrido"), (32, absoluta, "barrido"), (36, suaves, "barrido"),
           (38, no_se_sabe, "barrido"), (40, frena, "barrido"), (46, variaciones, "barrido"), (49, abierta, "barrido"),
           (52, principio, "impacto"), (57, ahi, "impacto"), (59, quietud, "barrido"), (61, proximo, "barrido")]

EFECTOS = [(3, 0.0, "impacto"), (5, 0.0, "barrido"), (7, 0.0, "toque"), (9, 0.0, "barrido"), (10, 0.0, "toque"),
           (12, 0.0, "barrido"), (13, 0.0, "silbido"), (14, 0.0, "toque"), (16, 0.0, "barrido"), (17, 0.0, "impacto"),
           (18, 0.0, "barrido"), (19, 0.0, "barrido"), (20, 0.0, "toque"), (24, 0.0, "impacto"), (26, 0.0, "toque"),
           (27, 0.0, "toque2"), (29, 0.0, "impacto"), (31, 0.0, "silbido"), (33, 0.0, "toque"), (34, 0.0, "impacto"),
           (35, 0.0, "toque"), (37, 0.0, "toque2"), (39, 0.0, "impacto"), (41, 0.0, "toque"), (42, 0.0, "toque2"),
           (44, 0.0, "barrido"), (45, 0.0, "impacto"), (47, 0.0, "toque"), (48, 0.0, "impacto"), (50, 0.0, "barrido"),
           (51, 0.0, "toque"), (54, 0.0, "toque"), (55, 0.0, "toque2"), (56, 0.0, "toque"), (58, 0.0, "barrido"),
           (60, 0.0, "toque"), (62, 0.0, "toque"), (63, 0.0, "impacto")]

SILENCIOS = [(17, 0.5), (24, 0.5), (57, 0.6)]
GOLPE_INICIAL = 0.1

# Cambios de plano dentro de las escenas largas: línea -> (zoom, centro x, centro y)
PLANOS = {5: (1.0, 960, 540), 6: (1.1, 1000, 500), 7: (1.0, 960, 540),
          12: (1.0, 960, 540), 13: (1.0, 960, 540), 14: (1.0, 960, 540),
          16: (1.0, 960, 540), 17: (1.15, 1100, 480), 18: (1.0, 960, 540), 19: (1.0, 960, 540), 20: (1.0, 960, 540),
          41: (1.1, 1040, 490), 42: (1.0, 960, 540), 43: (1.12, 1060, 490), 44: (1.0, 960, 540), 45: (1.12, 1060, 490),
          53: (1.0, 960, 540), 54: (1.15, 960, 470), 55: (1.0, 960, 540), 56: (1.15, 960, 500)}

MOSTRAR = {"fuco": "Foucault"}

CLAVES = {"huracanes": "cian", "cohetes": "naranja", "giro": "cian", "falsa": "naranja", "lavabo": "cian",
          "este": "amarillo", "oeste": "naranja", "ecuador": "amarillo", "ventaja": "amarillo", "vientos": "cian",
          "ingenieria": "amarillo", "velocidad": "amarillo", "respecto": "cian", "sol": "amarillo", "galaxia": "cian",
          "universo": "naranja", "absoluta": "naranja", "aceleracion": "amarillo", "frenando": "naranja",
          "luna": "cian", "mareas": "cian", "corales": "naranja", "veintidos": "amarillo", "terremoto": "naranja",
          "nasa": "cian", "predecirlas": "naranja", "abierta": "amarillo", "relojes": "cian", "razones": "amarillo",
          "aire": "cian", "cambios": "naranja", "peso": "amarillo", "foucault": "amarillo", "pendulo": "cian",
          "bascula": "cian", "quietud": "amarillo", "movimiento": "amarillo", "siente": "naranja",
          "astronautas": "amarillo", "gravedad": "cian", "fuentes": "cian", "tierra": "cian", "millon": "naranja"}

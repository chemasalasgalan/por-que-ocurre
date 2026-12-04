"""Bloque 3 del vídeo 001: lo que sí sientes y la curva demasiado suave."""
from __future__ import annotations

import math

from .escenas_001 import PANEL, estelas, globo, miles, visto
from .escenas_001_b1 import SUELO, persona
from .escenas_001_b2 import avion, ficha
from .lienzo import (AMARILLO, AZUL_OSCURO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog,
                     rebote, sale, suave)


def cruz(L, x, y, tam, g, color=ROJO, grosor=14):
    if g <= 0:
        return
    L.linea(x - tam * g, y - tam * g, x + tam * g, y + tam * g, color, grosor)
    L.linea(x + tam * g, y - tam * g, x - tam * g, y + tam * g, color, grosor)


def medidor(L, x, y, valor, etiqueta="lo que notas"):
    """Barra vertical que sube cuando el cuerpo nota algo."""
    L.caja(x, y, 70, 330, relleno=PANEL, borde=mezcla(FONDO, BLANCO, 0.4), grosor=4, radio=20)
    alto = 310 * clamp(valor)
    if alto > 6:
        L.caja(x, y + 155 - alto / 2, 54, alto, relleno=mezcla(VERDE, ROJO, clamp(valor)), radio=14)
    L.texto(x, y + 205, etiqueta, 30, GRIS, "extrabold")


def coche(L, x, y, ang, color=CIAN):
    c, s = math.cos(ang), math.sin(ang)
    pts = [(-70, -34), (70, -34), (70, 34), (-70, 34)]
    L.poligono([(x + px * c - py * s, y + px * s + py * c) for px, py in pts], color)
    L.circulo(x + 40 * c, y + 40 * s, 16, relleno=mezcla(color, FONDO, 0.6))


# --- escenas ---------------------------------------------------------------
def pregunta(L, t, dur, ctx):
    estelas(L, ctx.T, 0.3, 20)
    g = rebote(prog(t, 0, 0.4))
    L.texto(420, 430, "?", 620 * g + 20 * math.sin(ctx.T * 4), AMARILLO, "black")
    L.texto(1240, 300, "Si no es la velocidad…", 70, mezcla(FONDO, BLANCO, sale(prog(t, 0.3, 0.4))), "black")
    r = ctx.rel(2)
    p = sale(prog(t, r + (dur - r) * 0.45, 0.4))
    L.caja(1240, 520, 820 * p, 170, relleno=PANEL, borde=AMARILLO, grosor=6, radio=44)
    L.texto(1240, 520, "¿qué sentimos?", 92 * p, AMARILLO, "black")


def vuelo(L, t, dur, ctx):
    r5, r6, r7 = ctx.rel(5), ctx.rel(6), ctx.rel(7)
    L.texto(960, 100, "Un vuelo, de principio a fin", 56, BLANCO, "black")
    x0, x1, yb, ya = 260, 1500, 640, 300
    # perfil del vuelo
    pts = [(x0, yb), (x0 + 260, ya), (x1 - 260, ya), (x1, yb)]
    for a, b in zip(pts, pts[1:]):
        L.linea(a[0], a[1], b[0], b[1], mezcla(FONDO, CIAN, 0.55), 8)
    L.linea(x0 - 60, yb + 6, x1 + 60, yb + 6, mezcla(FONDO, VERDE, 0.6), 8)
    # posición del avión según la narración
    if t < r5:
        u = 0.0
    elif t < r6:
        u = 0.21 * suave(prog(t, r5, r6 - r5))
    elif t < r7:
        u = 0.21 + 0.79 * suave(prog(t, r6, r7 - r6))
    else:
        u = 0.5 + 0.02 * math.sin(ctx.T)
    if t >= r7:
        u = 0.5
    tramo = [0.0, 0.21, 0.79, 1.0]
    k = max(i for i in range(3) if u >= tramo[i])
    f = (u - tramo[k]) / (tramo[k + 1] - tramo[k])
    ax = pts[k][0] + (pts[k + 1][0] - pts[k][0]) * f
    ay = pts[k][1] + (pts[k + 1][1] - pts[k][1]) * f
    avion(L, ax, ay - 40, 0.55)
    nota = 0.0
    if r5 <= t < r6:
        nota = math.sin(math.pi * prog(t, r5, r6 - r5)) ** 0.5
        ficha(L, x0 + 130, 180, "despegue", 1.0, AMARILLO, tam=44)
    elif r6 <= t < r7:
        q = prog(t, r6, r7 - r6)
        nota = clamp((q - 0.75) * 5) * math.sin(math.pi * clamp((q - 0.75) * 4)) ** 0.5 if q > 0.75 else 0.0
        ficha(L, x1 - 130, 180, "aterrizaje", 1.0, AMARILLO, tam=44)
    elif t >= r7:
        ficha(L, (x0 + x1) / 2, 400, "crucero: 900 km/h", sale(prog(t, r7, 0.4)), CIAN, tam=44)
        g = rebote(prog(t, r7 + (dur - r7) * 0.45, 0.35))
        if g > 0:
            L.texto((x0 + x1) / 2, 530, "no notas nada", 80 * g, VERDE, "black")
    if t < r5:  # los dos momentos, señalados antes de contarlos
        r4 = ctx.rel(4)
        for k, mx in enumerate((x0 + 130, x1 - 130)):
            g = rebote(prog(t, r4 + (r5 - r4) * (0.25 + 0.3 * k), 0.35))
            if g > 0:
                L.circulo(mx, 470, 58 * g + 6 * math.sin(ctx.T * 6), relleno=AMARILLO)
                L.texto(mx, 470, str(k + 1), 70 * g, FONDO, "black")
        L.texto((x0 + x1) / 2, 470, "dos momentos", 60, mezcla(FONDO, BLANCO, sale(prog(t, r4, 0.4))), "black")
    medidor(L, 1720, 440, nota)


def ascensor(L, t, dur, ctx):
    r9 = ctx.rel(9)
    L.texto(560, 110, "En un ascensor, igual", 60, BLANCO, "black")
    L.caja(1250, 450, 240, 720, relleno=PANEL, borde=mezcla(FONDO, BLANCO, 0.4), grosor=5, radio=16)
    q = prog(t, 0.4, dur - 0.9)
    y = 720 - 540 * suave(q)
    L.linea(1250, 100, 1250, y - 100, mezcla(FONDO, BLANCO, 0.5), 5)
    L.caja(1250, y, 200, 200, relleno=mezcla(FONDO, CIAN, 0.35), borde=CIAN, grosor=5, radio=14)
    persona(L, 1250, y + 90, 1.3)
    nota = 0.0
    if True:
        nota = max(math.exp(-((q - 0.12) / 0.09) ** 2), math.exp(-((q - 0.88) / 0.09) ** 2))
    medidor(L, 1620, 450, nota)
    filas = [("arranque", 0.12), ("entre medias: nada", 0.5), ("parada", 0.88)]
    for k, (texto, cuando) in enumerate(filas):
        p = sale(prog(q, cuando - 0.1, 0.08))
        ficha(L, 560, 300 + k * 150, texto, p, (AMARILLO, VERDE, AMARILLO)[k], ancho=620, tam=46)


def velocimetro(L, t, dur, ctx):
    cx, cy, R = 960, 560, 330
    for k in range(13):
        a = math.pi + k * math.pi / 12
        L.linea(cx + (R - 50) * math.cos(a), cy + (R - 50) * math.sin(a), cx + R * math.cos(a), cy + R * math.sin(a), BLANCO, 8)
    L.circulo(cx, cy, R + 20, borde=mezcla(FONDO, BLANCO, 0.5), grosor=10)
    a = math.pi + math.pi * (0.5 + 0.35 * math.sin(ctx.T * 2.2))
    L.linea(cx, cy, cx + (R - 90) * math.cos(a), cy + (R - 90) * math.sin(a), AMARILLO, 16)
    L.circulo(cx, cy, 30, relleno=AMARILLO)
    L.texto(cx, cy + 110, "km/h", 60, GRIS, "black")
    g = rebote(prog(t, dur * 0.4, 0.35))
    cruz(L, cx, cy - 60, 320, g, ROJO, 30)
    L.texto(960, 110, "Tu cuerpo no tiene velocímetro", 70, BLANCO, "black")


def sensores(L, t, dur, ctx):
    r12 = ctx.rel(12)
    x = 520
    L.circulo(x, 250, 90, relleno=mezcla(FONDO, BLANCO, 0.85))
    L.caja(x, 540, 250, 400, relleno=mezcla(FONDO, BLANCO, 0.75), radio=90)
    puntos = [(x + 84, 255, "oído interno"), (x - 130, 430, "piel"), (x + 120, 560, "músculos"), (x - 100, 690, "articulaciones")]
    paso = (r12 - 0.6) / 4.2
    for k, (px, py, nombre) in enumerate(puntos):
        p = sale(prog(t, 0.5 + k * paso, 0.35))
        if p > 0:
            pulso = 0.5 + 0.5 * math.sin(ctx.T * 6 + k)
            L.circulo(px, py, 26 + 18 * pulso, borde=mezcla(FONDO, AMARILLO, 0.6), grosor=5)
            L.circulo(px, py, 20, relleno=AMARILLO)
            lado = 1 if px > x else -1
            L.texto(px + lado * 60, py, nombre, 42, mezcla(FONDO, AMARILLO, p), "black", "lm" if lado > 0 else "rm")
    L.texto(1360, 130, "Sensores de empujones", 64, BLANCO, "black")
    if t >= r12:
        nombres = ["acelerar", "frenar", "girar"]
        for k, n in enumerate(nombres):
            ficha(L, 1360, 320 + k * 150, n, sale(prog(t, r12 + (dur - r12) * (0.3 + 0.2 * k), 0.35)), (VERDE, ROJO, CIAN)[k], ancho=560, tam=58)


def aceleracion(L, t, dur, ctx):
    r14, r15 = ctx.rel(14), ctx.rel(15)
    if t < r14:
        g = rebote(prog(t, dur * 0.12, 0.4))
        L.texto(960, 300, "A ese cambio lo llaman", 56, GRIS, "extrabold")
        L.texto(960, 480, "ACELERACIÓN", 210 * max(g, 0.01), AMARILLO, "black")
        for k in range(8):  # un objeto que acelera
            x = 300 + 190 * k + ((t * 600) ** 1.0 % 190)
            L.circulo(300 + (k * k) * 26 + (t * 80) % 60, 690, 14 + k * 2, relleno=mezcla(FONDO, CIAN, 0.3 + 0.08 * k))
    elif t < r15:
        g = rebote(prog(t, r14, 0.35))
        L.texto(960, 260, "Segunda pieza", 150 * g, AMARILLO, "black")
        L.texto(960, 440, "la más importante del vídeo", 60, mezcla(FONDO, BLANCO, sale(prog(t, r14 + 0.8, 0.4))), "extrabold")
        for k in range(2):
            L.caja(760 + k * 400, 640, 340, 150, relleno=PANEL if k else mezcla(FONDO, VERDE, 0.5), borde=AMARILLO if k else VERDE, grosor=6, radio=30)
            L.texto(760 + k * 400, 640, str(k + 1), 90, BLANCO, "black")
    else:
        mitad = r15 + (dur - r15) * 0.45
        p1 = sale(prog(t, r15, 0.35))
        L.caja(960, 280, 1300 * p1, 190, relleno=PANEL, borde=ROJO, grosor=6, radio=44)
        L.texto(900, 280, "Velocidad", 110 * p1, mezcla(BLANCO, GRIS, clamp((t - r15) * 0.8)), "black")
        cruz(L, 1480, 280, 50, rebote(prog(t, r15 + 0.4, 0.3)), ROJO, 18)
        if t >= mitad:
            p2 = rebote(prog(t, mitad, 0.35))
            L.caja(960, 560, 1300 * p2, 210 * p2, relleno=PANEL, borde=VERDE, grosor=8, radio=44)
            L.texto(900, 560, "Aceleración", 120 * p2, AMARILLO, "black")
            visto(L, 1480, 560, 90, prog(t, mitad + 0.3, 0.3))


def trampa(L, t, dur, ctx):
    r17, r18, r19 = ctx.rel(17), ctx.rel(18), ctx.rel(19)
    if t < r17:
        g = rebote(prog(t, 0.2, 0.4))
        L.texto(960, 380, "¿Una trampa?", 200 * g, NARANJA, "black")
        for k in range(3):
            L.texto(420 + k * 540, 640, "…", 120, mezcla(FONDO, GRIS, 0.4 + 0.4 * math.sin(ctx.T * 4 + k)), "black")
    elif t < r19:
        L.texto(480, 130, "Constante y en línea recta", 52, BLANCO, "black")
        x = 160 + ((t - r17) * 260) % 640
        L.flecha(160, 400, 800, 400, mezcla(FONDO, BLANCO, 0.5), 8, 30)
        L.circulo(x, 400, 34, relleno=CIAN)
        visto(L, 480, 560, 90, prog(t, r17 + 0.5, 0.3))
        if t >= r18:
            cx, cy, R = 1440, 450, 220
            globo(L, cx, cy, R, ctx.T * 0.9)
            a = ctx.T * 1.4
            L.circulo(cx + (R + 46) * math.cos(a), cy + (R + 46) * math.sin(a), 22, relleno=AMARILLO)
            L.flecha(cx + (R + 46) * math.cos(a), cy + (R + 46) * math.sin(a),
                     cx + (R + 46) * math.cos(a) - 130 * math.sin(a), cy + (R + 46) * math.sin(a) + 130 * math.cos(a), AMARILLO, 10, 34)
            L.texto(1440, 130, "La Tierra gira", 60, AMARILLO, "black")
            L.texto(1440, 770, "cambia de dirección todo el tiempo", 40, mezcla(FONDO, BLANCO, sale(prog(t, r18 + (r19 - r18) * 0.45, 0.4))), "extrabold")
    else:
        g = rebote(prog(t, r19, 0.35))
        L.texto(960, 190, "Objeción correcta", 100 * g, VERDE, "black")
        visto(L, 440, 190, 90, prog(t, r19 + 0.3, 0.3))
        p = sale(prog(t, r19 + (dur - r19) * 0.45, 0.4))
        L.texto(960, 400, "La respuesta está en los números", 64, mezcla(FONDO, BLANCO, p), "black")
        for k in range(14):
            x = (k * 151 + ctx.T * (60 + k * 9)) % 1920
            L.texto(x, 560 + (k * 53) % 220, "0123456789"[(k * 7 + int(ctx.T * 3)) % 10], 70, mezcla(FONDO, CIAN, 0.25 + 0.4 * p * ((k % 3) / 2)), "black")


def curva(L, t, dur, ctx):
    r21, r22 = ctx.rel(21), ctx.rel(22)
    if t < r22:
        cx, cy, R = 700, 900, 560
        for k in range(40):  # carretera en arco
            a = -math.pi * 0.92 + k * (math.pi * 0.84 / 39)
            L.circulo(cx + R * math.cos(a), cy + R * math.sin(a), 62, relleno=(40, 46, 58))
        a = -math.pi * 0.85 + ((t * 0.28) % 1) * math.pi * 0.7
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        coche(L, x, y, a + math.pi / 2)
        if t < r21:
            L.flecha(x, y, x + 170 * math.cos(a), y + 170 * math.sin(a), GRIS, 12, 40)
            L.texto(1380, 250, "«Algo me empuja", 62, GRIS, "black")
            L.texto(1380, 330, "hacia fuera»", 62, GRIS, "black")
        else:
            L.flecha(x, y, x - 190 * math.sin(a), y + 190 * math.cos(a), mezcla(FONDO, BLANCO, 0.7), 8, 30)
            L.flecha(x, y, x - 170 * math.cos(a), y - 170 * math.sin(a), AMARILLO, 14, 44)
            L.texto(1380, 200, "Es al revés", 84, BLANCO, "black")
            ficha(L, 1380, 380, "tu cuerpo quiere seguir recto", sale(prog(t, r21 + (r22 - r21) * 0.25, 0.4)), BLANCO, ancho=760, tam=40)
            ficha(L, 1380, 510, "el asiento te empuja hacia dentro", sale(prog(t, r21 + (r22 - r21) * 0.55, 0.4)), AMARILLO, ancho=760, tam=40)
    else:
        L.texto(960, 110, "Cuanto más cerrada y más rápido, más empujón", 54, BLANCO, "black")
        for k, (R, etiqueta, fuerza) in enumerate(((150, "curva cerrada", 190), (330, "curva abierta", 70))):
            cx, cy = 520 + k * 880, 500
            L.circulo(cx, cy, R, borde=(60, 68, 84), grosor=40)
            a = (t - r22) * (2.6 if k == 0 else 1.2)
            x, y = cx + R * math.cos(a), cy + R * math.sin(a)
            coche(L, x, y, a + math.pi / 2, CIAN)
            L.flecha(x, y, x - fuerza * math.cos(a), y - fuerza * math.sin(a), AMARILLO, 12, 38)
            L.texto(cx, cy if k else cy + R + 90, etiqueta, 40, mezcla(FONDO, BLANCO, 0.8), "black")


def curva_tierra(L, t, dur, ctx):
    r24, r25, r26, r27 = (ctx.rel(n) for n in (24, 25, 26, 27))
    cx, cy, R = 600, 470, 250
    globo(L, cx, cy, R, ctx.T * 0.9)
    a = ctx.T * 0.8
    x, y = cx + (R + 30) * math.cos(a), cy + (R + 30) * math.sin(a)
    L.circulo(x, y, 20, relleno=AMARILLO)
    L.flecha(x, y, x - 110 * math.cos(a), y - 110 * math.sin(a), AMARILLO, 8, 26)
    if t < r24:
        L.texto(1360, 250, "Una curva enorme", 80, BLANCO, "black")
        L.texto(1360, 360, "todo el tiempo", 60, mezcla(FONDO, CIAN, sale(prog(t, dur * 0.12, 0.4))), "black")
    elif t < r25:
        g = rebote(prog(t, r24 + (r25 - r24) * 0.5, 0.35))
        L.texto(1360, 230, "Hay aceleración", 72, BLANCO, "black")
        if g > 0:
            L.texto(1360, 470, "¿Cuánta?", 190 * g, AMARILLO, "black")
    else:
        L.texto(1360, 130, "Dos cosas cuentan", 64, BLANCO, "black")
        ficha(L, 1360, 300, "la velocidad: muy alta", sale(prog(t, r25 + 0.8, 0.35)), CIAN, ancho=800, tam=46)
        ficha(L, 1360, 440, "la curva: muy abierta", sale(prog(t, r26, 0.35)), AMARILLO, ancho=800, tam=46)
        if t >= r27:
            p = sale(prog(t, r27, 0.6))
            L.linea(cx, cy, cx + R * p, cy, BLANCO, 8)
            L.circulo(cx, cy, 12, relleno=BLANCO)
            L.texto(cx + R / 2, cy - 44, "6.378 km", 44, mezcla(AZUL_OSCURO, BLANCO, p), "black")
            ficha(L, 1360, 600, "una vuelta = un día entero", sale(prog(t, r27 + (dur - r27) * 0.5, 0.35)), NARANJA, ancho=800, tam=46)


def reloj(L, t, dur, ctx):
    r29, r30, r31 = ctx.rel(29), ctx.rel(30), ctx.rel(31)
    horas = max(0.0, t - r29) * 5.0 if t >= r29 else 0.0   # horas simuladas
    # reloj
    cx, cy, R = 520, 470, 250
    L.circulo(cx, cy, R, relleno=mezcla(FONDO, BLANCO, 0.92), borde=mezcla(FONDO, BLANCO, 0.5), grosor=14)
    for k in range(12):
        a = k * math.tau / 12
        L.linea(cx + (R - 40) * math.sin(a), cy - (R - 40) * math.cos(a), cx + (R - 16) * math.sin(a), cy - (R - 16) * math.cos(a), FONDO, 8)
    ah = horas / 12 * math.tau
    L.linea(cx, cy, cx + 150 * math.sin(ah), cy - 150 * math.cos(ah), FONDO, 22)
    L.circulo(cx, cy, 18, relleno=ROJO)
    # Tierra vista desde el polo: un punto marca el giro
    tx, ty, TR = 1400, 470, 250
    L.circulo(tx, ty, TR, relleno=AZUL_OSCURO, borde=CIAN, grosor=6)
    at = horas / 24 * math.tau
    for k in range(4):
        b = at + k * math.pi / 2
        L.linea(tx, ty, tx + TR * math.sin(b), ty - TR * math.cos(b), mezcla(AZUL_OSCURO, CIAN, 0.35), 4)
    L.circulo(tx + (TR - 40) * math.sin(at), ty - (TR - 40) * math.cos(at), 26, relleno=AMARILLO)
    if t < r29:
        L.texto(960, 110, "Una vuelta al día", 96 * rebote(prog(t, 0, 0.4)), AMARILLO, "black")
    else:
        L.texto(cx, 110, f"reloj: {horas / 12:.1f} vueltas".replace(".", ","), 52, BLANCO, "black")
        L.texto(tx, 110, f"Tierra: {horas / 24:.1f} vueltas".replace(".", ","), 52, CIAN, "black")
    if r30 <= t < r31:
        g = rebote(prog(t, r30, 0.35))
        L.caja(960, 800, 1100 * g, 110 * g, relleno=AMARILLO, radio=34)
        L.texto(960, 800, "La aguja gira el doble de rápido", 56 * g, FONDO, "black")
    if t >= r31:  # el podio
        g = rebote(prog(t, r31, 0.35))
        L.caja(cx, 800, 520 * g, 110 * g, relleno=AMARILLO, radio=34)
        L.texto(cx, 800, "1.º  reloj de pared", 50 * g, FONDO, "black")
        L.caja(tx, 800, 520 * g, 110 * g, relleno=PANEL, borde=GRIS, grosor=4, radio=34)
        L.texto(tx, 800, "2.º  un planeta entero", 46 * g, GRIS, "black")


def cuenta(L, t, dur, ctx):
    r33, r34 = ctx.rel(33), ctx.rel(34)
    L.texto(960, 100, "La cuenta", 70, BLANCO, "black")
    p1 = sale(prog(t, dur * 0.1, 0.8))
    L.texto(300, 290, "Giro de la Tierra", 46, CIAN, "black", "lm")
    L.caja(300 + 660, 370, 1320, 60, relleno=PANEL, radio=30)
    L.caja(300 + 6, 370, 12 * p1 + 4, 60, relleno=CIAN, radio=4)
    L.texto(350, 370, f"{0.034 * p1:.3f} m/s²".replace(".", ","), 46, CIAN, "black", "lm")
    if t >= r33:
        p2 = sale(prog(t, r33, 1.0))
        L.texto(300, 500, "Gravedad", 46, AMARILLO, "black", "lm")
        L.caja(300 + 660, 580, 1320, 60, relleno=PANEL, radio=30)
        if p2 > 0.03:
            L.caja(300 + 660 * p2, 580, 1320 * p2, 60, relleno=AMARILLO, radio=30)
        L.texto(960, 580, f"{9.8 * p2:.1f} m/s²".replace(".", ","), 46, FONDO if p2 > 0.6 else AMARILLO, "black")
        q = sale(prog(t, r33 + (r34 - r33) * 0.45, (r34 - r33) * 0.45))
        if q > 0 and t < r34 + (dur - r34) * 0.4:
            L.texto(960, 720, f"×{int(288 * q)}", 120, BLANCO, "black", "rm")
            L.texto(990, 720, "veces mayor", 56, GRIS, "black", "lm")
    if t >= r34:
        g = rebote(prog(t, r34 + (dur - r34) * 0.4, 0.35))
        if g > 0:
            L.caja(960, 720, 1000 * g, 170 * g, relleno=VERDE, radio=40)
            L.texto(960, 720, "0,35 % de la gravedad", 76 * g, FONDO, "black")


def comparacion(L, t, dur, ctx):
    r36 = ctx.rel(36)
    L.texto(960, 100, "Comparado con lo cotidiano", 62, BLANCO, "black")
    filas = [("Giro de la Tierra", 1, CIAN, 0.3), ("Arranque de un ascensor", 30, NARANJA, r36), ("Frenada suave", 100, AMARILLO, dur * 0.28)]
    for k, (nombre, veces, color, ini) in enumerate(filas):
        y = 290 + k * 180
        p = sale(prog(t, ini, 0.9))
        L.texto(260, y - 56, nombre, 44, mezcla(FONDO, BLANCO, clamp(p * 3)), "black", "lm")
        L.caja(260 + 600, y + 10, 1200, 58, relleno=PANEL, radio=29)
        largo = max(14, 1200 * veces / 100 * p)
        if p > 0:
            L.caja(260 + largo / 2, y + 10, largo, 58, relleno=color, radio=min(29, largo / 2))
            L.texto(260 + largo + 30, y + 10, f"×{int(max(1, veces * p))}", 60, color, "black", "lm")


def constante(L, t, dur, ctx):
    r38, r39, r40 = ctx.rel(38), ctx.rel(39), ctx.rel(40)
    L.texto(960, 100, "Tus sensores responden a los cambios", 58, BLANCO, "black")
    x0, x1 = 240, 1500
    # señal con cambios: el sensor se enciende
    y1 = 330
    ant = None
    for k in range(120):
        x = x0 + (x1 - x0) * k / 119
        v = 60 * math.sin(k * 0.5 + ctx.T * 5) * (0.5 + 0.5 * math.sin(k * 0.13 + ctx.T))
        if ant:
            L.linea(ant[0], ant[1], x, y1 + v, NARANJA, 6)
        ant = (x, y1 + v)
    L.circulo(1700, y1, 44 + 12 * math.sin(ctx.T * 9), relleno=AMARILLO)
    L.texto(1700, y1 + 90, "lo notas", 34, AMARILLO, "black")
    if t >= r38:  # señal del giro: plana
        y2 = 600
        p = sale(prog(t, r38, 0.8))
        L.linea(x0, y2, x0 + (x1 - x0) * p, y2, CIAN, 8)
        L.texto(x0, y2 - 54, "el giro de la Tierra: minúsculo y siempre igual", 40, CIAN, "black", "lm")
        L.circulo(1700, y2, 44, relleno=PANEL, borde=GRIS, grosor=5)
        L.texto(1700, y2 + 90, "nada", 34, GRIS, "black")
        if t >= r39:
            marcas = [(x0 + 60, "el día en que naciste"), ((x0 + x1) / 2, "hace una hora"), (x1 - 40, "ahora")]
            for k, (x, texto) in enumerate(marcas):
                q = sale(prog(t, r39 + k * (r40 - r39) / 3.3, 0.35))
                if q > 0:
                    L.linea(x, y2 - 22, x, y2 + 22, BLANCO, 6)
                    L.texto(x, y2 + 60, texto, 32, mezcla(FONDO, BLANCO, q), "extrabold")
        if t >= r40:
            g = rebote(prog(t, r40 + 0.4, 0.35))
            L.caja(960, 790, 1100 * g, 100 * g, relleno=PANEL, borde=CIAN, grosor=4, radio=30)
            L.texto(960, 790, "nada con lo que compararlo", 52 * g, BLANCO, "black")


def recap(L, t, dur, ctx):
    r42, r43, r44 = ctx.rel(42), ctx.rel(43), ctx.rel(44)
    L.texto(960, 110, "Recapitulemos", 84 * rebote(prog(t, 0, 0.35)), BLANCO, "black")
    piezas = [(r42, "Todo se mueve contigo", "nada delata la velocidad", CIAN),
              (r43, "Solo sientes aceleraciones", "no velocidades", AMARILLO),
              (r44, "La del giro existe", "pero es diminuta y constante", NARANJA)]
    for k, (ini, titulo, sub, color) in enumerate(piezas):
        p = sale(prog(t, ini, 0.4))
        if p <= 0:
            continue
        y = 300 + k * 185
        dx = 100 * (1 - p)
        L.caja(960 + dx, y, 1400, 150, relleno=PANEL, borde=color, grosor=5, radio=36)
        L.circulo(350 + dx, y, 52, relleno=color)
        L.texto(350 + dx, y, str(k + 1), 66, FONDO, "black")
        L.texto(450 + dx, y - 26, titulo, 54, BLANCO, "black", "lm")
        L.texto(450 + dx, y + 36, sub, 36, mezcla(PANEL, color, p), "extrabold", "lm")


def parada(L, t, dur, ctx):
    r46, r47, r48, r49, r50, r51 = (ctx.rel(n) for n in (46, 47, 48, 49, 50, 51))
    if t < r49:
        cx, cy, R = 960, 1180, 700
        fase = ctx.T * 0.9 if t < r46 else (ctx.T - (t - r46)) * 0.9 + 0.9 * (1 - math.exp(-(t - r46) * 6)) / 6
        globo(L, cx, cy, R, fase)
        vuela = max(0.0, t - r47) if t >= r47 else 0.0
        cosas = [(-360, "edificio"), (-120, "persona"), (140, "ola"), (400, "edificio")]
        for k, (dx, tipo) in enumerate(cosas):
            x = cx + dx + 78 * vuela * (1 + 0.12 * k)
            base = cy - math.sqrt(max(0, R * R - min(dx, R) ** 2)) - 14 * vuela * (1 + 0.2 * k)
            if tipo == "edificio":
                L.caja(x, base - 80, 90, 160, relleno=GRIS, radio=8)
            elif tipo == "persona":
                persona(L, x, base, 1.3)
            else:
                L.elipse(x, base - 20, 110, 40, relleno=CIAN)
            if vuela > 0:
                for j in range(3):
                    L.linea(x - 70 - j * 40, base - 40 - j * 22, x - 160 - j * 40, base - 40 - j * 22, mezcla(FONDO, BLANCO, 0.4), 5)
        if t < r46:
            L.texto(960, 130, "¿Y si la velocidad cambiara de golpe?", 62, BLANCO, "black")
        elif t < r47:
            g = rebote(prog(t, r46 + (r47 - r46) * 0.5, 0.3))
            L.texto(960, 150, "La Tierra se detiene", 96 * max(g, 0.4), ROJO, "black")
        else:
            L.texto(960, 130, "Todo lo demás sigue hacia el este", 66, AMARILLO, "black")
            L.flecha(500, 240, 1420, 240, AMARILLO, 14, 44)
    elif t < r50:
        q = prog(t, r49, (r50 - r49) * 0.9)
        frena = 0.45
        xc = 300 + 700 * min(q, frena) / frena
        L.linea(0, 640, 1920, 640, mezcla(FONDO, BLANCO, 0.4), 8)
        L.caja(xc, 560, 380, 130, relleno=CIAN, radio=34)
        L.caja(xc - 20, 470, 220, 100, relleno=mezcla(CIAN, FONDO, 0.3), radio=30)
        for dx in (-110, 110):
            L.circulo(xc + dx, 625, 44, relleno=FONDO, borde=BLANCO, grosor=8)
        if q > frena:
            L.caja(xc + 230, 520, 30, 240, relleno=ROJO, radio=8)
            v = (q - frena) / (1 - frena)
            persona(L, xc + 40 + 760 * v, 480 - 90 * math.sin(math.pi * clamp(v)), 1.2)
        L.texto(960, 150, "Como un pasajero sin cinturón", 66, BLANCO, "black")
        L.texto(960, 250, "pero a escala de planeta", 48, mezcla(FONDO, AMARILLO, sale(prog(t, r49 + (r50 - r49) * 0.6, 0.4))), "black")
    elif t < r51:
        g = rebote(prog(t, r50, 0.35))
        L.caja(960, 420, 1300 * g, 260 * g, relleno=VERDE, radio=50)
        L.texto(960, 380, "No va a ocurrir", 130 * g, FONDO, "black")
        L.texto(960, 480, "nada puede frenar así la Tierra", 46 * g, FONDO, "extrabold")
    else:
        mitad = r51 + (dur - r51) * 0.5
        L.texto(960, 130, "¿Dónde está el peligro?", 66, BLANCO, "black")
        p1 = sale(prog(t, r51 + (mitad - r51) * 0.6, 0.35))
        L.caja(960, 350, 1200 * p1, 150, relleno=PANEL, borde=GRIS, grosor=4, radio=40)
        L.texto(900, 350, "en ir rápido", 76 * p1, GRIS, "black")
        cruz(L, 1440, 350, 44, rebote(prog(t, mitad - 0.3, 0.3)), ROJO, 16)
        p2 = rebote(prog(t, mitad + (dur - mitad) * 0.2, 0.35))
        if p2 > 0:
            L.caja(960, 600, 1500 * p2, 180 * p2, relleno=AMARILLO, radio=44)
            L.texto(960, 600, "en dejar de ir rápido de repente", 74 * p2, FONDO, "black")


def cierre(L, t, dur, ctx):
    estelas(L, ctx.T, 0.3, 20)
    globo(L, 480, 470, 250, ctx.T * 0.9)
    pasos = [("No notas el giro", BLANCO), ("Pero existe", AMARILLO), ("Tiene que poder medirse", CIAN)]
    for k, (texto, color) in enumerate(pasos):
        p = sale(prog(t, dur * (0.05 + 0.3 * k), 0.4))
        ficha(L, 1330, 260 + k * 190, texto, p, color, ancho=900, tam=58)
        if k < 2 and p > 0.9:
            L.flecha(1330, 330 + k * 190, 1330, 380 + k * 190, mezcla(FONDO, BLANCO, 0.6), 8, 26)


ESCENAS = [(1, pregunta, "impacto"), (3, vuelo, "barrido"), (8, ascensor, "barrido"), (10, velocimetro, "barrido"),
           (11, sensores, "barrido"), (13, aceleracion, "impacto"), (16, trampa, "barrido"), (20, curva, "barrido"),
           (23, curva_tierra, "barrido"), (28, reloj, "barrido"), (32, cuenta, "barrido"),
           (35, comparacion, "barrido"), (37, constante, "barrido"), (41, recap, "barrido"),
           (45, parada, "barrido"), (52, cierre, "impacto")]

EFECTOS = [(2, 0.0, "toque"), (5, 0.0, "barrido"), (6, 0.0, "barrido"), (7, 0.0, "toque2"), (9, 0.0, "toque"),
           (12, 0.0, "toque"), (14, 0.0, "impacto"), (15, 0.0, "toque2"), (19, 0.0, "toque"), (21, 0.0, "toque2"),
           (24, 0.0, "toque"), (27, 0.0, "toque2"), (30, 0.0, "toque"), (31, 0.0, "silbido"), (33, 0.0, "toque"),
           (34, 0.0, "impacto"), (36, 0.0, "toque"), (38, 0.0, "toque"), (42, 0.0, "toque"), (43, 0.0, "toque2"),
           (44, 0.0, "toque"), (46, 0.0, "impacto"), (49, 0.0, "barrido"), (50, 0.0, "toque2"), (51, 0.0, "toque")]

SILENCIOS = [(15, 0.6), (46, 0.6)]
GOLPE_INICIAL = 0.1

# Cambios de plano dentro de las escenas largas: línea -> (zoom, centro x, centro y)
PLANOS = {46: (1.22, 960, 470), 47: (1.0, 960, 540), 48: (1.15, 1090, 480), 49: (1.0, 960, 540), 50: (1.0, 960, 540), 51: (1.0, 960, 540)}

CLAVES = {"velocidad": "amarillo", "aceleracion": "amarillo", "aceleraciones": "amarillo", "sentimos": "naranja",
          "avion": "cian", "ascensor": "cian", "tierra": "cian", "curva": "cian", "gravedad": "cian",
          "despegue": "amarillo", "aterrizaje": "amarillo", "sensores": "naranja", "empujon": "naranja",
          "trampa": "naranja", "numeros": "amarillo", "cuanta": "amarillo", "reloj": "cian", "doble": "amarillo",
          "cien": "amarillo", "treinta": "amarillo", "pieza": "amarillo", "cambios": "naranja",
          "golpe": "naranja", "repente": "naranja", "existe": "amarillo", "medirse": "amarillo", "giro": "cian"}

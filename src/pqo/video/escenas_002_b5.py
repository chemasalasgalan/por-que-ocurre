"""Bloque 5 del vídeo 002: de la piedra imán a Ørsted y Ampère."""
from __future__ import annotations

import math

from .escenas_001 import globo
from .escenas_002_apertura import NORTE, PANEL, SUR, electron, iman_barra
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave

PIEDRA = (52, 52, 58)


def piedra(L, x, y, e=1.0):
    pts = [(-120, -40), (-60, -100), (40, -110), (120, -50), (130, 40), (60, 100), (-70, 95), (-130, 30)]
    L.poligono([(x + px * e, y + py * e) for px, py in pts], PIEDRA)
    L.poligono([(x + px * e * 0.4 - 30 * e, y + py * e * 0.3 - 40 * e) for px, py in pts], mezcla(PIEDRA, BLANCO, 0.15))


def brujula(L, x, y, r, ang, e=1.0, color_caja=PANEL):
    """Brújula: aguja roja (norte) y azul (sur) girada `ang` radianes respecto a la vertical."""
    r *= e
    if r < 4:
        return
    L.circulo(x, y, r, relleno=color_caja, borde=GRIS, grosor=max(2, r * 0.06))
    dx, dy = math.sin(ang) * r * 0.8, -math.cos(ang) * r * 0.8
    px, py = -dy * 0.14, dx * 0.14
    L.poligono([(x + dx, y + dy), (x + px, y + py), (x - px, y - py)], NORTE)
    L.poligono([(x - dx, y - dy), (x + px, y + py), (x - px, y - py)], SUR)
    L.circulo(x, y, r * 0.08, relleno=BLANCO)


def intro_historia(L, t, dur, ctx):
    """1-3: los usamos casi mil años sin saber por qué; la historia empieza con una piedra."""
    r2, r3 = ctx.rel(2), ctx.rel(3)
    if t < r3:
        g = rebote(prog(t, r2, 0.4))
        L.texto(960, 440, "casi 1.000 años", 120 * g, AMARILLO, "black")
        L.texto(960, 580, "usándolos sin saber por qué", 52, mezcla(FONDO, BLANCO, sale(prog(t, r2 + 0.6, 0.35))),
                "extrabold")
        return
    piedra(L, 960, 540, 1.6 * rebote(prog(t, r3, 0.4)))


def magnesia(L, t, dur, ctx):
    """4-6: rocas negras en Grecia; Magnesia, magnetismo, magnetita, magnet."""
    r5, r6 = ctx.rel(5), ctx.rel(6)
    piedra(L, 520, 560, 1.4)
    tira = sale(prog(t, 0.8, 0.8))
    for k in range(3):  # clavos que vuelan hacia la piedra
        x = 980 - 260 * tira + k * 40
        y = 420 + k * 120
        L.linea(x, y, x + 120, y, (190, 196, 205), 12)
        L.caja(x + 120, y, 14, 40, relleno=(190, 196, 205), radio=3)
    a = sale(prog(t, 0.1, 0.35))
    L.texto(1460, 200, "Grecia, hace más de 2.000 años", 44, mezcla(FONDO, GRIS, a), "extrabold")
    if t > r5:
        p = sale(prog(t, r5, 0.35))
        L.texto(1460, 360, "MAGNESIA", 90, mezcla(FONDO, AMARILLO, p), "black")
        for i, s in enumerate(("magnetismo", "magnetita")):
            q = sale(prog(t, r5 + 1.5 + 0.8 * i, 0.35))
            L.texto(1460, 500 + 80 * i, s, 52, mezcla(FONDO, BLANCO, q), "extrabold")
    if t > r6:
        L.texto(1460, 700, "inglés: magnet", 50, mezcla(FONDO, CIAN, sale(prog(t, r6, 0.35))), "extrabold")


def alma(L, t, dur, ctx):
    """7-9: una curiosidad casi mágica; hasta que en China le encontraron utilidad."""
    r8, r9 = ctx.rel(8), ctx.rel(9)
    brillo = 0.5 + 0.5 * math.sin(ctx.T * 3)
    L.circulo(960, 520, 260, relleno=mezcla(FONDO, (150, 110, 255), 0.18 * brillo))
    piedra(L, 960, 520, 1.3)
    if t > r8:
        L.texto(960, 230, "«tiene alma»", 70, mezcla(FONDO, (190, 160, 255), sale(prog(t, r8, 0.35))), "black")
    if t > r9:
        g = rebote(prog(t, r9 + 0.4, 0.35))
        L.caja(960, 820 - 20, 820 * g, 120 * g, relleno=PANEL, borde=ROJO, grosor=4, radio=30)
        L.texto(960, 800, "China: una utilidad", 60 * g, BLANCO, "black")


def shen_kuo(L, t, dur, ctx):
    """10-12: 1088, Shen Kuo: aguja imantada colgada de un hilo; y la desviación."""
    r11, r12 = ctx.rel(11), ctx.rel(12)
    a = sale(prog(t, 0, 0.35))
    L.texto(380, 170, "1088", 100, mezcla(FONDO, AMARILLO, a), "black")
    L.texto(380, 260, "Shen Kuo", 52, mezcla(FONDO, BLANCO, a), "extrabold")
    # aguja colgada de un hilo, que gira hasta quedarse norte-sur
    cx, cy = 1040, 560
    L.linea(cx, 200, cx, cy, mezcla(FONDO, BLANCO, 0.6), 3)
    gira = sale(prog(t, dur * 0.35, dur * 0.3))
    desvio = 0.18 * sale(prog(t, r11, 1.0))
    ang = (1 - gira) * 2.6 * math.cos(ctx.T * 1.5) * (1 - gira) + desvio
    largo = 340
    dx, dy = math.cos(ang) * largo, math.sin(ang) * largo * 0.25
    L.linea(cx - dx, cy - dy, cx, cy, SUR, 12)
    L.linea(cx, cy, cx + dx, cy + dy, NORTE, 12)
    L.texto(1500, 560, "norte", 46, mezcla(FONDO, NORTE, gira), "black")
    L.texto(580, 560, "sur", 46, mezcla(FONDO, SUR, gira), "black")
    if t > r11:
        p = sale(prog(t, r11, 0.4))
        L.linea(cx, cy, cx + largo + 60, cy, mezcla(FONDO, GRIS, p), 4)
        L.texto(1500, 470, "norte verdadero", 34, mezcla(FONDO, GRIS, p), "extrabold")
        L.texto(1500, 680, "un poco desviada", 40, mezcla(FONDO, AMARILLO, p), "extrabold")
    if t > r12:
        g = rebote(prog(t, r12, 0.35))
        L.caja(960, 860 - 40, 760 * g, 100 * g, relleno=PANEL, radio=30)
        L.texto(960, 820, "la primera brújula de aguja", 46 * g, BLANCO, "black")


def barcos(L, t, dur, ctx):
    """13-14: barcos chinos; Europa, finales del siglo XII."""
    r14 = ctx.rel(14)
    y = 640 + 12 * math.sin(ctx.T * 1.6)
    x = 400 + 900 * suave(prog(t, 0, dur))
    L.poligono([(x - 220, y - 40), (x + 220, y - 40), (x + 160, y + 50), (x - 160, y + 50)], (130, 80, 50))
    L.linea(x, y - 40, x, y - 340, (120, 76, 48), 12)
    L.poligono([(x + 6, y - 330), (x + 200, y - 120), (x + 6, y - 90)], (230, 220, 200))
    for k in range(9):
        xx = (k * 260 + ctx.T * 60) % 2100 - 90
        L.linea(xx, 720, xx + 120, 720, mezcla(FONDO, CIAN, 0.6), 6)
    brujula(L, x - 120, y - 100, 50, 0.1 * math.sin(ctx.T))
    L.texto(960, 160, "Navegar con brújula", 64, mezcla(FONDO, BLANCO, sale(prog(t, 0.1, 0.35))), "black")
    if t > r14:
        L.texto(960, 860 - 20, "Europa: finales del siglo XII", 48, mezcla(FONDO, AMARILLO, sale(prog(t, r14, 0.35))),
                "extrabold")


def por_que(L, t, dur, ctx):
    """15-17: ¿qué atraía a la aguja? Estrella polar, montañas magnéticas..."""
    r16, r17 = ctx.rel(16), ctx.rel(17)
    brujula(L, 960, 520, 170, 0.05 * math.sin(ctx.T * 2))
    if t > r16:
        L.texto(960, 180, "¿Qué la atrae?", 84, mezcla(FONDO, AMARILLO, sale(prog(t, r16, 0.35))), "black")
    if t > r17:
        ideas = [("¿la estrella polar?", 440, 0.0), ("¿montañas magnéticas?", 1480, 1.2)]
        for s, x, d in ideas:
            p = sale(prog(t, r17 + d, 0.35))
            L.caja(x, 820 - 20, 640, 110, relleno=PANEL, radio=30)
            L.texto(x, 800, s, 46, mezcla(PANEL, BLANCO, p), "extrabold")
        L.circulo(260, 330, 14 + 4 * math.sin(ctx.T * 4), relleno=BLANCO)


def gilbert(L, t, dur, ctx):
    """18-22: Gilbert, 1600: la terrella y la conclusión: la Tierra es un gran imán."""
    r19, r20, r21, r22 = (ctx.rel(n) for n in (19, 20, 21, 22))
    a = sale(prog(t, 0, 0.35))
    L.texto(380, 170, "1600", 100, mezcla(FONDO, AMARILLO, a), "black")
    L.texto(380, 260, "William Gilbert", 48, mezcla(FONDO, BLANCO, a), "extrabold")
    cx, cy, R = 960, 560, 230
    if t > 0.3:
        e = rebote(prog(t, 0.3, 0.4))
        L.circulo(cx, cy, R * e, relleno=PIEDRA)
        L.circulo(cx - 60 * e, cy - 70 * e, R * 0.35 * e, relleno=mezcla(PIEDRA, BLANCO, 0.1))
        L.texto(cx, cy + R + 50, "terrella", 44, mezcla(FONDO, GRIS, e), "extrabold")
        # brújula que recorre la bola
        u = max(0.0, t - r19) * 0.5
        th = -math.pi / 2 + math.pi * (0.5 - 0.5 * math.cos(u))  # de un polo a otro
        bx, by = cx + (R + 70) * math.cos(th), cy + (R + 70) * math.sin(th)
        inclina = math.sin(th) * 0.9 if t > r20 else 0.0
        brujula(L, bx, by, 50, math.pi + inclina * 1.2)
    if t > r21:
        g = rebote(prog(t, r21, 0.35))
        L.caja(1500, 320, 620 * g, 200 * g, relleno=PANEL, borde=AMARILLO, grosor=4, radio=30)
        L.texto(1500, 290, "La Tierra entera", 48 * g, BLANCO, "black")
        L.texto(1500, 360, "es un gran imán", 52 * g, AMARILLO, "black")
    if t > r22:
        L.texto(1500, 700, "(acertaba en lo que veía)", 38, mezcla(FONDO, GRIS, sale(prog(t, r22, 0.35))), "extrabold")
        L.texto(1500, 760, "pero no en el porqué", 44, mezcla(FONDO, NARANJA, sale(prog(t, r22 + 1.5, 0.35))), "black")


def dos_mundos(L, t, dur, ctx):
    """23-26: electricidad y magnetismo, dos cosas distintas."""
    r24, r25, r26 = ctx.rel(24), ctx.rel(25), ctx.rel(26)
    a = sale(prog(t, 0, 0.35))
    L.caja(500, 540, 700, 560, relleno=PANEL, radio=40)
    L.texto(500, 330, "ELECTRICIDAD", 54, mezcla(PANEL, AMARILLO, a), "black")
    L.caja(1420, 540, 700, 560, relleno=PANEL, radio=40)
    L.texto(1420, 330, "MAGNETISMO", 54, mezcla(PANEL, CIAN, a), "black")
    if t > r24:
        for k in range(6):  # chispas
            q = (ctx.T * 2 + k / 6) % 1
            ang = k * 1.05
            L.linea(500, 580, 500 + 140 * q * math.cos(ang), 580 + 140 * q * math.sin(ang), mezcla(AMARILLO, FONDO, q), 6)
    if t > r25:
        brujula(L, 1420, 580, 110, 0.6 * math.sin(ctx.T * 2))
    if t > r26:
        g = rebote(prog(t, r26, 0.35))
        L.caja(960, 540, 150 * g, 150 * g, relleno=ROJO, radio=75)
        L.texto(960, 540, "≠", 100 * g, BLANCO, "black", literal=True)


def oersted(L, t, dur, ctx):
    """27-32: Copenhague, 1820: la corriente mueve la aguja, muy poco."""
    r28, r29, r30, r31, r32 = (ctx.rel(n) for n in (28, 29, 30, 31, 32))
    a = sale(prog(t, 0, 0.35))
    L.texto(380, 170, "1820", 100, mezcla(FONDO, AMARILLO, a), "black")
    L.texto(380, 260, "Copenhague", 48, mezcla(FONDO, BLANCO, a), "extrabold")
    if t > r28:
        L.texto(380, 320, "Hans Christian Ørsted", 38, mezcla(FONDO, GRIS, sale(prog(t, r28, 0.35))), "extrabold")
    gira = 0.25 * sale(prog(t, r29, 0.5)) if t > r29 else 0.0
    brujula(L, 1000, 600, 200, gira)
    encendido = t > r28 + 1.5
    L.linea(600, 360, 1400, 360, mezcla(FONDO, (200, 140, 80), 0.9), 10)  # alambre por encima
    L.caja(1560, 360, 160, 110, relleno=PANEL, borde=GRIS, grosor=4, radio=14)  # batería
    L.texto(1560, 360, "+ −", 40, AMARILLO if encendido else GRIS, "black", literal=True)
    if encendido:
        for k in range(10):
            q = (ctx.T * 0.7 + k / 10) % 1
            L.circulo(600 + 800 * q, 360, 8, relleno=AMARILLO)
    if t > r30:
        L.texto(1000, 880 - 30, "el público ni se enteró", 42, mezcla(FONDO, GRIS, sale(prog(t, r30, 0.35))), "extrabold")
    if t > r31:
        L.texto(1600, 560, "buscaba esto", 40, mezcla(FONDO, CIAN, sale(prog(t, r31 + 1.0, 0.35))), "extrabold")
        L.texto(1600, 610, "desde 1818", 40, mezcla(FONDO, CIAN, sale(prog(t, r31 + 1.0, 0.35))), "extrabold")


def campo_corriente(L, t, dur, ctx):
    """33-35: con una batería más potente: una corriente crea un campo magnético."""
    r34, r35 = ctx.rel(34), ctx.rel(35)
    cx, cy = 960, 560
    L.circulo(cx, cy, 26, relleno=(200, 140, 80))
    L.circulo(cx, cy, 10, relleno=AMARILLO)  # corriente saliendo de la pantalla
    p = sale(prog(t, 0.2, 0.8))
    for k in range(4):  # anillos de campo alrededor del cable
        r = 110 + 90 * k
        L.circulo(cx, cy, r, borde=mezcla(FONDO, CIAN, 0.6 * p), grosor=4)
        for j in range(6):  # brújulas que siguen el anillo
            if k == 1:
                ang = j * math.pi / 3 + ctx.T * 0.1
                brujula(L, cx + r * math.cos(ang), cy + r * math.sin(ang), 34, ang + math.pi, p)
    if t > r35:
        g = rebote(prog(t, r35, 0.35))
        L.caja(960, 150, 820 * g, 120 * g, relleno=PANEL, borde=CIAN, grosor=4, radio=30)
        L.texto(960, 150, "Un campo magnético", 64 * g, CIAN, "black")


def ampere(L, t, dur, ctx):
    """36-43: Ampère: corrientes diminutas dentro del imán; pero las corrientes normales se calientan."""
    r37, r38, r39, r40, r41, r42, r43 = (ctx.rel(n) for n in range(37, 44))
    a = sale(prog(t, 0, 0.35))
    L.texto(380, 170, "Ampère", 80, mezcla(FONDO, AMARILLO, a), "black")
    L.texto(380, 250, "Francia, 1820", 40, mezcla(FONDO, GRIS, a), "extrabold")
    iman_barra(L, 1100, 540, 900, 300, 0, sale(prog(t, 0.2, 0.4)), letras=False)
    if t > r38:
        p = sale(prog(t, r38, 0.5))
        for i in range(8):
            for j in range(3):
                x, y = 720 + i * 108, 450 + j * 90
                L.circulo(x, y, 30, borde=mezcla(FONDO, AMARILLO, p), grosor=5)
                ang = ctx.T * 4 + i + j
                L.circulo(x + 30 * math.cos(ang), y + 30 * math.sin(ang), 7, relleno=mezcla(FONDO, AMARILLO, p))
    if t > r39:
        g = rebote(prog(t, r39, 0.35))
        L.texto(1100, 210, "Un problema enorme", 64 * g, ROJO, "black")
    if t > r41:  # se calentaría
        q = sale(prog(t, r41, 1.0)) * (1 - sale(prog(t, r43, 0.4)))
        for i in range(12):
            u = (ctx.T * 0.6 + i / 12) % 1
            L.circulo(700 + i * 72, 380 - 200 * u, (10 * (1 - u) + 3), relleno=mezcla(FONDO, NARANJA, q * (1 - u)))
        L.texto(1100, 820, "se calentaría y se agotaría", 46, mezcla(FONDO, NARANJA, q), "extrabold")
    if t > r43:
        L.texto(1100, 820, "pero está frío y dura décadas", 46, mezcla(FONDO, CIAN, sale(prog(t, r43, 0.35))), "extrabold")


def pieza(L, t, dur, ctx):
    """44-46: la pieza que faltaba: los electrones; y Ørsted explica la Tierra."""
    r45, r46 = ctx.rel(45), ctx.rel(46)
    if t < r46:
        a = sale(prog(t, 0, 0.35))
        L.texto(960, 150, "La pieza que faltaba", 72, mezcla(FONDO, AMARILLO, a), "black")
        e = rebote(prog(t, r45, 0.4))
        electron(L, 960, 540, 140, -math.pi / 2, e)
        if t > r45 + 1.5:
            L.texto(960, 820, "imanes que no se calientan ni se agotan", 46,
                    mezcla(FONDO, CIAN, sale(prog(t, r45 + 1.5, 0.35))), "extrabold")
        return
    globo(L, 960, 540, 260, ctx.T * 0.6)
    p = sale(prog(t, r46 + 1.5, 0.5))
    L.texto(960, 150, "el último misterio", 72, mezcla(FONDO, CIAN, p), "black")


ESCENAS = [(1, intro_historia, "barrido"), (4, magnesia, "barrido"), (7, alma, "barrido"), (10, shen_kuo, "impacto"),
           (13, barcos, "barrido"), (15, por_que, "barrido"), (18, gilbert, "impacto"), (23, dos_mundos, "barrido"),
           (27, oersted, "impacto"), (33, campo_corriente, "barrido"), (36, ampere, "barrido"), (44, pieza, "barrido")]

EFECTOS = [(5, 0.0, "toque"), (12, 0.0, "toque2"), (21, 0.0, "impacto"), (26, 0.0, "toque"), (29, 0.0, "toque2"),
           (35, 0.0, "toque"), (39, 0.0, "impacto"), (45, 0.0, "toque2")]

SILENCIOS = [(29, 0.6)]

MOSTRAR = {"ersted": "Ørsted", "amper": "Ampère", "guilbert": "Gilbert", "terrela": "terrella"}

CLAVES = {"piedra": "naranja", "magnesia": "amarillo", "brujula": "cian", "aguja": "cian", "norte": "cian",
          "gilbert": "amarillo", "guilbert": "amarillo", "tierra": "cian", "iman": "amarillo", "corriente": "amarillo",
          "ersted": "amarillo", "amper": "amarillo", "electrones": "cian", "campo": "cian"}

# cambios de plano dentro de las escenas largas (línea: zoom, centro x, centro y)
PLANOS = {11: (1.15, 1040, 560), 20: (1.2, 960, 560), 30: (1.2, 1000, 560), 40: (1.1, 1100, 540)}

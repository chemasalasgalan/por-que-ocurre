"""Bloque 6 del vídeo 002: la Tierra, el imán que necesita un motor; y el cierre."""
from __future__ import annotations

import math

from .escenas_001 import globo
from .escenas_002_apertura import NORTE, PANEL, SUR, electron, foto, iman_nevera, nevera
from .escenas_002_b2 import rejilla, azar
from .escenas_002_b5 import brujula
from .lienzo import AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, clamp, mezcla, prog, rebote, sale, suave


def campo_tierra(L, cx, cy, R, T, a=1.0, invertido=False):
    """Líneas de campo de dipolo alrededor de la Tierra."""
    for k in range(1, 5):
        escala = R * (1.3 + 0.55 * k)
        for lado in (-1, 1):
            prev = None
            for i in range(41):
                th = 0.25 + (math.pi - 0.5) * i / 40
                r = escala * math.sin(th) ** 2
                if r < R * 1.02:
                    prev = None
                    continue
                px, py = cx + lado * r * math.sin(th), cy - r * math.cos(th)
                if prev:
                    L.linea(prev[0], prev[1], px, py, mezcla(FONDO, CIAN, 0.45 * a), 3)
                prev = (px, py)
            u = (T * 0.12 * (-1 if invertido else 1) + k * 0.21) % 1
            th = 0.25 + (math.pi - 0.5) * u
            r = escala * math.sin(th) ** 2
            if r >= R * 1.02:
                L.circulo(cx + lado * r * math.sin(th), cy - r * math.cos(th), 6, relleno=mezcla(FONDO, CIAN, 0.9 * a))


def nucleo(L, cx, cy, R, e=1.0, T=0.0, flujo=False):
    L.circulo(cx, cy, R * 0.55 * e, relleno=(150, 50, 30))
    L.circulo(cx, cy, R * 0.5 * e, relleno=NARANJA)
    if flujo:  # remolinos en el núcleo externo
        for k in range(10):
            ang = T * 0.9 + k * 0.63
            r = R * (0.3 + 0.12 * math.sin(T * 1.3 + k)) * e
            L.circulo(cx + r * math.cos(ang), cy + r * math.sin(ang), 9 * e, relleno=mezcla(NARANJA, AMARILLO, 0.8))
    L.circulo(cx, cy, R * 0.2 * e, relleno=AMARILLO)


def tierra_iman(L, t, dur, ctx):
    """1-4: la Tierra es un imán; su campo es débil; un imán de nevera es más fuerte."""
    r3, r4 = ctx.rel(3), ctx.rel(4)
    cx, cy, R = 760, 560, 230
    campo_tierra(L, cx, cy, R, ctx.T, sale(prog(t, 0.4, 0.6)))
    globo(L, cx, cy, R, ctx.T * 0.4)
    brujula(L, cx, cy - R - 90, 50, 0.0, sale(prog(t, 0.8, 0.4)))
    if t > r3:
        p = sale(prog(t, r3, 0.4))
        L.texto(1500, 380, "25 a 65", 100, mezcla(FONDO, CIAN, p), "black")
        L.texto(1500, 470, "microteslas", 48, mezcla(FONDO, BLANCO, p), "extrabold")
    if t > r4:
        q = sale(prog(t, r4, 0.4))
        iman_nevera(L, 1500, 680, 1.0 * q)
        L.texto(1500, 800, "más fuerte que eso", 44, mezcla(FONDO, NARANJA, q), "black")


def imposible(L, t, dur, ctx):
    """5-11: Gilbert pensaba en un imán permanente: imposible a esa temperatura."""
    r6, r7, r8, r9, r10, r11 = (ctx.rel(n) for n in range(6, 12))
    cx, cy, R = 700, 560, 300
    globo(L, cx, cy, R, ctx.T * 0.3)
    if t < r7:  # una gran piedra imán dentro
        L.caja(cx, cy, 120, 380, relleno=mezcla(FONDO, NORTE, 0.85), radio=10)
        L.caja(cx, cy + 95, 120, 190, relleno=mezcla(FONDO, SUR, 0.85), radio=10)
        if t > r6:
            g = rebote(prog(t, r6, 0.3))
            L.texto(1450, 540, "IMPOSIBLE", 110 * g, ROJO, "black")
        return
    nucleo(L, cx, cy, R, sale(prog(t, r7, 0.6)))
    L.texto(1450, 260, "hierro", 70, mezcla(FONDO, BLANCO, sale(prog(t, r7, 0.35))), "black")
    if t > r8:
        p = sale(prog(t, r8, 1.0))
        L.texto(1450, 420, f"{int(round(4500 * p, -2)):,}".replace(",", ".") + "–" +
                f"{int(round(5500 * p, -2)):,}".replace(",", ".") + " °C", 72, NARANJA, "black")
        L.texto(1450, 500, "hierro líquido", 42, mezcla(FONDO, GRIS, sale(prog(t, r8, 0.4))), "extrabold")
    if t > r9:
        q = sale(prog(t, r9, 0.4))
        L.caja(1450, 640, 640, 110, relleno=PANEL, borde=CIAN, grosor=4, radio=30)
        L.texto(1450, 640, "límite del imán: 770 °C", 46, mezcla(PANEL, CIAN, q), "black")
    if t > r10:
        rejilla(L, cx, cy, 300, 160, 6, 3, lambda i, j: azar(i, j) + ctx.T * 3 * (1 + i % 3), lambda i, j: AMARILLO, 40)
    if t > r11:
        L.texto(1450, 800, "se desimantaría al instante", 44, mezcla(FONDO, ROJO, sale(prog(t, r11, 0.35))), "black")


def dinamo(L, t, dur, ctx):
    """12-18: el movimiento: hierro líquido conductor que se mueve; dinamo."""
    r13, r14, r15, r16, r17, r18 = (ctx.rel(n) for n in range(13, 19))
    cx, cy, R = 760, 560, 320
    L.circulo(cx, cy, R, relleno=(30, 40, 56), borde=CIAN, grosor=4)
    nucleo(L, cx, cy, R * 1.6, 1.0, ctx.T, flujo=t > r13)
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 120, "¿De dónde sale el campo?", 66, mezcla(FONDO, BLANCO, a), "black")
    if t > r13:
        g = rebote(prog(t, r13, 0.35))
        L.texto(1500, 280, "Del movimiento", 70 * g, AMARILLO, "black")
    pasos = [(r14, "hierro líquido que se mueve", NARANJA), (r15, "→ corrientes eléctricas", AMARILLO),
             (r16, "→ campo magnético", CIAN), (r17, "→ que mantiene las corrientes", VERDE)]
    for i, (ini, s, c) in enumerate(pasos):
        p = sale(prog(t, ini, 0.35))
        if p > 0:
            L.texto(1200 + 40 * (1 - p), 420 + i * 95, s, 42, mezcla(FONDO, c, p), "black", "lm")
    if t > r16:  # anillos de corriente
        for k in range(3):
            q = (ctx.T * 0.5 + k / 3) % 1
            L.elipse(cx, cy, 120 + 120 * q, 40 + 40 * q, borde=mezcla(AMARILLO, FONDO, q), grosor=4)
    if t > r18:
        g = rebote(prog(t, r18, 0.35))
        L.caja(1460, 860 - 30, 760 * g, 110 * g, relleno=PANEL, borde=AMARILLO, grosor=4, radio=30)
        L.texto(1460, 830, "una dinamo del tamaño de un planeta", 40 * g, AMARILLO, "black")


def electroiman(L, t, dur, ctx):
    """19-23: no es un imán de nevera: es un electroimán; gasta energía; si se parara, se apagaría."""
    r20, r21, r22, r23 = (ctx.rel(n) for n in range(20, 24))
    para = suave(prog(t, r22, 1.5)) * (1 - suave(prog(t, r23, 0.8)))
    cx, cy, R = 700, 560, 280
    campo_tierra(L, cx, cy, R * 0.9, ctx.T, 1 - para)
    globo(L, cx, cy, R * 0.9, ctx.T * 0.4)
    nucleo(L, cx, cy, R * 0.9, 1.0, ctx.T, flujo=para < 0.5)
    if t > r20:
        g = rebote(prog(t, r20, 0.35))
        L.texto(1460, 300, "Un electroimán", 80 * g, AMARILLO, "black")
    if t > r21:
        L.texto(1460, 420, "sí gasta energía", 56, mezcla(FONDO, NARANJA, sale(prog(t, r21, 0.35))), "black")
    if r22 < t < r23:
        L.texto(1460, 580, "si el núcleo se parara...", 46, mezcla(FONDO, GRIS, sale(prog(t, r22, 0.35))), "extrabold")
    if t > r23:
        p = sale(prog(t, r23, 0.4))
        L.caja(1460, 620, 660, 140, relleno=PANEL, borde=NARANJA, grosor=4, radio=30)
        L.texto(1460, 595, "lo mantiene encendido", 40, mezcla(PANEL, BLANCO, p), "extrabold")
        L.texto(1460, 650, "el calor del interior", 46, mezcla(PANEL, NARANJA, p), "black")


def polo(L, t, dur, ctx):
    """24-26: el polo norte magnético se mueve unas decenas de km al año."""
    r25, r26 = ctx.rel(25), ctx.rel(26)
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 120, "El campo está vivo", 72, mezcla(FONDO, AMARILLO, a), "black")
    # mapa polar esquemático: círculo del Ártico, Canadá abajo, Siberia arriba
    cx, cy, R = 760, 560, 330
    L.circulo(cx, cy, R, relleno=(24, 44, 66), borde=CIAN, grosor=3)
    L.elipse(cx - 60, cy + 230, 260, 110, relleno=(60, 110, 80))
    L.elipse(cx + 40, cy - 250, 300, 100, relleno=(60, 110, 80))
    L.texto(cx - 60, cy + 230, "Canadá", 36, BLANCO, "extrabold")
    L.texto(cx + 40, cy - 250, "Siberia", 36, BLANCO, "extrabold")
    L.circulo(cx, cy, 8, relleno=BLANCO)
    p = suave(prog(t, r25, max(2.0, r26 - r25)))
    n = 30
    for i in range(int(n * p)):
        u0, u1 = i / n, (i + 1) / n
        y0, y1 = cy + 180 - 300 * u0, cy + 180 - 300 * u1
        x0, x1 = cx - 80 + 90 * math.sin(u0 * 2), cx - 80 + 90 * math.sin(u1 * 2)
        L.linea(x0, y0, x1, y1, NORTE, 6)
    u = p
    L.circulo(cx - 80 + 90 * math.sin(u * 2), cy + 180 - 300 * u, 18, relleno=NORTE)
    if t > r25:
        L.texto(1480, 420, "decenas de km", 66, mezcla(FONDO, NORTE, sale(prog(t, r25, 0.35))), "black")
        L.texto(1480, 500, "cada año", 52, mezcla(FONDO, BLANCO, sale(prog(t, r25, 0.35))), "extrabold")
    if t > r26:
        L.texto(1480, 680, "los mapas magnéticos", 42, mezcla(FONDO, GRIS, sale(prog(t, r26, 0.35))), "extrabold")
        L.texto(1480, 735, "se actualizan", 42, mezcla(FONDO, GRIS, sale(prog(t, r26, 0.35))), "extrabold")


def inversion(L, t, dur, ctx):
    """27-30: el campo se da la vuelta; las rocas volcánicas lo registran; la última, hace 780.000 años."""
    r28, r29, r30 = ctx.rel(28), ctx.rel(29), ctx.rel(30)
    cx, cy, R = 620, 540, 220
    vuelta = suave(prog(t, r28, 1.2))
    campo_tierra(L, cx, cy, R, ctx.T, 1.0, invertido=vuelta > 0.5)
    globo(L, cx, cy, R, ctx.T * 0.4)
    brujula(L, cx, cy - R - 80, 46, math.pi * vuelta)
    a = sale(prog(t, 0, 0.35))
    L.texto(960, 110, "Se da la vuelta", 76, mezcla(FONDO, AMARILLO, a), "black")
    if t > r29:  # capas de roca con flechas alternas: la fotografía del campo
        p = sale(prog(t, r29, 0.6))
        for k in range(6):
            y = 330 + k * 85
            L.caja(1420, y, 620 * p, 76, relleno=mezcla(FONDO, (110, 90, 80), 0.6 + 0.08 * (k % 2)), radio=6)
            if p > 0.9:
                ang = -math.pi / 2 if k % 2 == 0 else math.pi / 2
                for j in range(4):
                    L.flecha(1220 + j * 130, y - 26 * math.sin(ang), 1220 + j * 130, y + 26 * math.sin(ang), AMARILLO, 5, 14)
        L.texto(1420, 860 - 30, "rocas volcánicas: fotos del campo", 38, mezcla(FONDO, GRIS, p), "extrabold")
    if t > r30:
        g = rebote(prog(t, r30, 0.35))
        L.caja(620, 860 - 30, 640 * g, 110 * g, relleno=PANEL, borde=AMARILLO, grosor=4, radio=30)
        L.texto(620, 830, "última: hace 780.000 años", 40 * g, AMARILLO, "black")


def resumen(L, t, dur, ctx):
    """31-35: volvamos a la nevera: el resumen."""
    r32, r33, r34, r35 = (ctx.rel(n) for n in range(32, 36))
    nevera(L, 520, 560, 0.95)
    foto(L, 540, 460, -0.05, 0.9)
    iman_nevera(L, 540, 375, 1.0)
    puntos = [(r32, "no trabaja: está quieto", CIAN), (r33, "electrones: imanes por naturaleza", AMARILLO),
              (r33 + 3.5, "alineados y atrapados", NARANJA), (r34, "sin calor, golpes ni otro imán", VERDE)]
    for i, (ini, s, c) in enumerate(puntos):
        p = sale(prog(t, ini, 0.35))
        y = 280 + i * 140
        if p <= 0:
            L.caja(1340, y, 900, 108, borde=mezcla(FONDO, c, 0.35), grosor=3, radio=30)
            continue
        L.caja(1340 + 50 * (1 - p), y, 900, 108, relleno=PANEL, borde=c, grosor=4, radio=30)
        L.texto(1340 + 50 * (1 - p), y, s, 44, mezcla(PANEL, BLANCO, p), "extrabold")
    if t > r35:
        g = rebote(prog(t, r35, 0.35))
        L.texto(1340, 860 - 30, "más que la nevera", 54 * g, AMARILLO, "black")


def contrario(L, t, dur, ctx):
    """36-37: la Tierra es lo contrario: no puede quedarse quieta."""
    cx, cy, R = 960, 520, 260
    campo_tierra(L, cx, cy, R, ctx.T, 1.0)
    globo(L, cx, cy, R, ctx.T * 0.5)
    nucleo(L, cx, cy, R, 0.6, ctx.T, flujo=True)
    a = sale(prog(t, 0.2, 0.4))
    L.texto(960, 120, "Un imán que no puede quedarse quieto", 58, mezcla(FONDO, AMARILLO, a), "black")


def siguiente(L, t, dur, ctx):
    """38-40: el siguiente vídeo: ¿por qué no notamos que la Tierra gira?"""
    a = sale(prog(t, 0.2, 0.4))
    L.texto(960, 150, "Otra pregunta parecida", 60, mezcla(FONDO, GRIS, a), "extrabold")
    globo(L, 960, 520, 230, ctx.T * 0.9)
    g = rebote(prog(t, 0.8, 0.4))
    L.caja(960, 820 - 20, 1300 * g, 130 * g, relleno=PANEL, borde=AMARILLO, grosor=5, radio=34)
    L.texto(960, 800, "¿Por qué no notamos que la Tierra gira?", 52 * g, BLANCO, "black")


ESCENAS = [(1, tierra_iman, "barrido"), (5, imposible, "barrido"), (12, dinamo, "impacto"), (19, electroiman, "barrido"),
           (24, polo, "barrido"), (27, inversion, "barrido"), (31, resumen, "barrido"), (36, contrario, "barrido"),
           (38, siguiente, "impacto")]

EFECTOS = [(6, 0.0, "impacto"), (13, 0.0, "toque"), (18, 0.0, "toque2"), (20, 0.0, "toque"), (28, 0.3, "silbido"),
           (30, 0.0, "toque2"), (35, 0.0, "toque")]

SILENCIOS = [(13, 0.5), (31, 0.7)]

MOSTRAR = {"guilbert": "Gilbert", "ersted": "Ørsted", "kuri": "Curie"}

CLAVES = {"tierra": "cian", "planeta": "cian", "iman": "amarillo", "electroiman": "amarillo", "movimiento": "amarillo",
          "dinamo": "amarillo", "nucleo": "naranja", "grados": "naranja", "liquido": "naranja", "polo": "cian",
          "vuelta": "amarillo", "nevera": "naranja", "energia": "amarillo", "quieto": "cian"}

# planos reales de bancos libres (ver recursos/planos/fuentes.json)
PLANOS_REALES = [
    {"linea": 8, "dura": 4.0, "archivo": "Thermite.webm", "desde": 11.5,
     "credito": "Vídeo: Bilovitskiy, Wikimedia Commons (CC BY 4.0)",
     "credito_en": "Footage: Bilovitskiy, Wikimedia Commons (CC BY 4.0)"},
    {"linea": 24, "dura": 4.0, "archivo": "Aurora_Borealis_Pass_over_the_United_States_at_Night.ogv", "desde": 12.0,
     "credito": "Imagen: NASA / ISS, Expedición 29 (dominio público)",
     "credito_en": "Image: NASA / ISS, Expedition 29 (public domain)"},
]

# cambios de plano dentro de las escenas largas (línea: zoom, centro x, centro y)
PLANOS = {9: (1.1, 960, 540), 16: (1.12, 900, 540)}

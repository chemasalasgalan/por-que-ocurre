"""Guion gráfico del Short S1 (el tren que salió 20 segundos antes) para revisar la idea.

Uso: python3 herramientas/guion_grafico_s1.py --salida /tmp/bufanda
"""
from __future__ import annotations

import argparse
import math
import sys
from dataclasses import replace
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))
from pqo.monigote.personaje import NEGRO, POSES, Pose, dibujar  # noqa: E402

S = 2
PW, PH = 360, 640            # viñeta vertical (9:16 reducido)
F_NEGRA = RAIZ / "recursos" / "fuentes" / "Inter-Black.otf"
F_BOLD = RAIZ / "recursos" / "fuentes" / "Inter-Bold.otf"


def f(tam, negra=True):
    return ImageFont.truetype(str(F_NEGRA if negra else F_BOLD), int(tam * S))


def andén(d):
    d.rectangle([0, 0, PW * S, 380 * S], fill=(176, 214, 240))
    d.rectangle([0, 380 * S, PW * S, PH * S], fill=(200, 200, 196))
    d.rectangle([0, 376 * S, PW * S, 388 * S], fill=(242, 200, 60))   # línea amarilla


def tren(d, x, y=250, largo=330):
    d.rounded_rectangle([x * S, y * S, (x + largo) * S, (y + 120) * S], radius=18 * S,
                        fill=(244, 246, 250), outline=NEGRO, width=3 * S)
    d.rectangle([x * S, (y + 78) * S, (x + largo) * S, (y + 92) * S], fill=(196, 40, 60))
    for k in range(int(largo // 60)):
        wx = x + 16 + k * 60
        d.rounded_rectangle([wx * S, (y + 18) * S, (wx + 42) * S, (y + 58) * S], radius=6 * S,
                            fill=(120, 160, 200), outline=NEGRO, width=2 * S)


def reloj(d, cx, cy, rr, seg):
    d.ellipse([(cx - rr) * S, (cy - rr) * S, (cx + rr) * S, (cy + rr) * S], fill=(255, 255, 255),
              outline=NEGRO, width=5 * S)
    for k in range(12):
        a = math.radians(k * 30)
        d.line([((cx + math.sin(a) * rr * 0.82) * S, (cy - math.cos(a) * rr * 0.82) * S),
                ((cx + math.sin(a) * rr * 0.92) * S, (cy - math.cos(a) * rr * 0.92) * S)],
               fill=NEGRO, width=3 * S)
    for ang, lar, gr, col in ((44 / 60 * 360 + 270, 0.0, 0, NEGRO), (9.7 * 30, 0.5, 7, NEGRO),
                              (44 * 6, 0.75, 5, NEGRO), (seg * 6, 0.85, 3, (220, 40, 40))):
        if lar:
            a = math.radians(ang)
            d.line([(cx * S, cy * S), ((cx + math.sin(a) * rr * lar) * S,
                                       (cy - math.cos(a) * rr * lar) * S)], fill=col, width=gr * S)
    d.ellipse([(cx - 6) * S, (cy - 6) * S, (cx + 6) * S, (cy + 6) * S], fill=NEGRO)


def pasajero(d, x, suelo, r=22):
    """Monigote secundario: gris y sin bufanda, para que el protagonista destaque."""
    g = (110, 110, 118)
    d.ellipse([(x - r) * S, (suelo - 5.2 * r) * S, (x + r) * S, (suelo - 3.2 * r) * S],
              fill=(236, 236, 232), outline=g, width=3 * S)
    d.line([(x * S, (suelo - 3.2 * r) * S), (x * S, (suelo - 1.7 * r) * S)], fill=g, width=4 * S)
    for lx in (-0.5, 0.5):
        d.line([(x * S, (suelo - 1.7 * r) * S), ((x + lx * r) * S, suelo * S)], fill=g, width=4 * S)
        d.line([(x * S, (suelo - 2.9 * r) * S), ((x + lx * 1.1 * r) * S, (suelo - 2.0 * r) * S)],
               fill=g, width=4 * S)


def texto(d, xy, t, tam=30, color=(255, 255, 255), borde=NEGRO):
    d.text((xy[0] * S, xy[1] * S), t, font=f(tam), fill=color, stroke_width=int(4 * S),
           stroke_fill=borde, anchor="mm")


def vineta(n):
    img = Image.new("RGB", (PW * S, PH * S), (255, 255, 255))
    d = ImageDraw.Draw(img)
    andén(d)
    viento = replace(POSES["camina"], bufanda=1.0)
    if n == 1:   # gancho: el tren arranca y la bufanda sale volando
        tren(d, 150)
        dibujar(d, 110 * S, 520 * S, 34 * S, replace(POSES["corre"], bufanda=1.0), "sorpresa",
                sombrero="revisor", mira=1)
        d.rounded_rectangle([16 * S, 40 * S, (PW - 16) * S, 150 * S], radius=16 * S, fill=NEGRO)
        texto(d, (PW / 2, 78), "UN TREN SALIÓ ANTES.", 26, borde=NEGRO)
        texto(d, (PW / 2, 118), "Y JAPÓN PIDIÓ PERDÓN.", 26, (242, 176, 44), NEGRO)
    elif n == 2:  # los 20 segundos
        reloj(d, PW / 2, 200, 110, 20)
        texto(d, (PW / 2, 352), "9:44:20", 40, (220, 40, 40))
        texto(d, (PW / 2, 400), "(tocaba 9:44:40)", 22)
        dibujar(d, 270 * S, 610 * S, 30 * S, "senala", "sorpresa", sombrero="revisor", mira=-1)
    elif n == 3:  # nadie se quejó
        for i, x in enumerate((60, 120, 180)):
            pasajero(d, x, 600)
        dibujar(d, 280 * S, 610 * S, 32 * S, "encoge", "picaro", sombrero="revisor", mira=-1)
        texto(d, (PW / 2, 120), "NADIE SE QUEJÓ", 34)
    elif n == 4:  # el siguiente, 4 minutos después
        tren(d, -40, largo=300)
        texto(d, (PW / 2, 110), "EL SIGUIENTE:", 30)
        texto(d, (PW / 2, 160), "4 MINUTOS DESPUÉS", 30, (242, 176, 44))
        dibujar(d, 290 * S, 610 * S, 30 * S, "de_pie", "normal", sombrero="revisor", mira=-1)
    elif n == 5:  # la disculpa oficial
        d.rounded_rectangle([60 * S, 70 * S, 300 * S, 330 * S], radius=10 * S, fill=(255, 252, 240),
                            outline=NEGRO, width=3 * S)
        d.text((180 * S, 110 * S), "Pedimos", font=f(26), fill=NEGRO, anchor="mm")
        d.text((180 * S, 145 * S), "disculpas", font=f(26), fill=NEGRO, anchor="mm")
        for k in range(5):
            d.line([(90 * S, (190 + k * 24) * S), (270 * S, (190 + k * 24) * S)], fill=(180, 180, 180),
                   width=4 * S)
        d.ellipse([230 * S, 280 * S, 280 * S, 330 * S], fill=(200, 40, 40))
        reverencia = Pose(brazo_i=(-8, 0), brazo_d=(8, 0), inclinacion=38, bufanda=0.3)
        dibujar(d, 180 * S, 610 * S, 32 * S, reverencia, "serio", sombrero="revisor", mira=1)
    else:         # giro final
        dibujar(d, 180 * S, 600 * S, 40 * S, viento, "picaro", sombrero="revisor", mira=1)
        texto(d, (PW / 2, 110), "EN JAPÓN, 20 SEGUNDOS", 24)
        texto(d, (PW / 2, 150), "ANTES TAMBIÉN", 24)
        texto(d, (PW / 2, 190), "ES UN ERROR.", 24, (242, 176, 44))
    return img.resize((PW, PH), Image.LANCZOS)


TIEMPOS = ["0-3 s · gancho", "3-9 s · los 20 segundos", "9-14 s · nadie se quejó",
           "14-19 s · 4 minutos después", "19-26 s · la disculpa", "26-32 s · el giro final"]


def hoja(salida: Path):
    M, CAB, PIE = 24, 90, 44
    W = 3 * PW + 4 * M
    H = CAB + 2 * (PH + PIE) + 3 * M
    img = Image.new("RGB", (W, H), (34, 40, 52))
    d = ImageDraw.Draw(img)
    d.text((M, CAB / 2), "LA BUFANDA CUENTA · Short S1 «20 segundos antes» · guion gráfico",
           font=ImageFont.truetype(str(F_NEGRA), 30), fill=(255, 255, 255), anchor="lm")
    for i in range(6):
        x = M + (i % 3) * (PW + M)
        y = CAB + (i // 3) * (PH + PIE + M)
        img.paste(vineta(i + 1), (x, y))
        d.text((x, y + PH + 10), TIEMPOS[i], font=ImageFont.truetype(str(F_BOLD), 24),
               fill=(242, 176, 44))
    img.save(salida / "bufanda-guion-grafico-s1.jpg", quality=90)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--salida", default="/tmp/bufanda")
    out = Path(ap.parse_args().salida)
    out.mkdir(parents=True, exist_ok=True)
    hoja(out)
    print("ok")

"""Hoja de personaje de La Bufanda Cuenta y una maqueta de Short, para revisarlas antes de producir.

Uso: python3 herramientas/hoja_personaje.py --salida /tmp/bufanda
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))
from dataclasses import replace
from pqo.monigote.personaje import CARAS, POSES, dibujar  # noqa: E402

S = 3
FUENTE = RAIZ / "recursos" / "fuentes" / "Inter-Black.otf"
FUENTE_B = RAIZ / "recursos" / "fuentes" / "Inter-Bold.otf"


def f(tam, negra=True):
    return ImageFont.truetype(str(FUENTE if negra else FUENTE_B), tam)


def lienzo(w, h, color):
    img = Image.new("RGB", (w * S, h * S), color)
    return img, ImageDraw.Draw(img)


def reducir(img):
    return img.resize((img.width // S, img.height // S), Image.LANCZOS)


def texto_borde(d, xy, txt, fuente, relleno=(255, 255, 255), borde=(20, 20, 24), bw=6, anchor="mm"):
    d.text(xy, txt, font=fuente, fill=relleno, stroke_width=bw, stroke_fill=borde, anchor=anchor)


def hoja(salida: Path):
    W, H = 1920, 1080
    img, d = lienzo(W, H, (246, 241, 230))
    d.rectangle([0, 0, W * S, 120 * S], fill=(34, 40, 52))
    d.text((60 * S, 60 * S), "LA BUFANDA CUENTA · personaje (v2)", font=f(52 * S), fill=(255, 255, 255), anchor="lm")
    d.text((W * S - 60 * S, 60 * S), "la bufanda roja es el sello: siempre igual",
           font=f(30 * S, False), fill=(242, 176, 44), anchor="rm")
    # fila 1: poses
    poses = ["de_pie", "senala", "camina", "corre", "encoge", "piensa", "brazos_arriba"]
    caras = ["normal", "normal", "normal", "sorpresa", "preocupado", "picaro", "risa"]
    for i, (p, c) in enumerate(zip(poses, caras)):
        x = (150 + i * 270) * S
        dibujar(d, x, 560 * S, 52 * S, p, c)
        d.text((x, 600 * S), p.replace("_", " "), font=f(26 * S, False), fill=(60, 60, 70), anchor="mm")
    # fila 2: caras en primer plano (se tapa el cuerpo con una banda)
    for i, c in enumerate(CARAS):
        x = (130 + i * 215) * S
        dibujar(d, x, 1105 * S, 80 * S, "de_pie", c)
    d.rectangle([0, 852 * S, W * S, H * S], fill=(246, 241, 230))
    for i, c in enumerate(CARAS):
        d.text(((130 + i * 215) * S, 900 * S), c, font=f(26 * S, False), fill=(60, 60, 70), anchor="mm")
    d.line([(1330 * S, 660 * S), (1330 * S, 1040 * S)], fill=(210, 200, 185), width=3 * S)
    d.text((1610 * S, 690 * S), "sombreros de época", font=f(26 * S, False), fill=(60, 60, 70), anchor="mm")
    for i, (s_, cara) in enumerate([("samurai", "serio"), ("romano", "picaro"), ("revisor", "normal"),
                                    ("soldado", "preocupado"), ("pirata", "risa")]):
        dibujar(d, (1400 + i * 112) * S, 1020 * S, 30 * S, "de_pie", cara, sombrero=s_)
    out = reducir(img)
    out.save(salida / "bufanda-hoja.png")


def fondo_via(d, W, H):
    """Fondo plano propio: cielo de amanecer, un monte nevado y la vía."""
    hz = H * 0.62
    for y in range(0, int(hz * S), S * 4):
        k = y / (hz * S)
        c = (int(120 + 135 * k), int(170 + 20 * k), int(230 - 60 * k))
        d.rectangle([0, y, W * S, y + S * 4], fill=c)
    d.ellipse([(W * 0.66) * S, (H * 0.36) * S, (W * 0.90) * S, (H * 0.36 + W * 0.24) * S], fill=(255, 236, 190))
    cima, base = (W * 0.42, H * 0.38), hz
    d.polygon([(-W * 0.1 * S, base * S), (cima[0] * S, cima[1] * S), (W * 1.0 * S, base * S)], fill=(96, 112, 150))
    t = 0.28
    nieve = [(cima[0] - (cima[0] + W * 0.1) * t, cima[1] + (base - cima[1]) * t), cima,
             (cima[0] + (W - cima[0]) * t, cima[1] + (base - cima[1]) * t)]
    d.polygon([(x * S, y * S) for x, y in nieve], fill=(246, 248, 252))
    d.rectangle([0, hz * S, W * S, H * S], fill=(150, 168, 120))
    hy, by = hz, H
    for k in range(14):
        t = (k / 13) ** 1.8
        y = hy + (by - hy) * t
        half = 30 + 520 * t
        d.rectangle([(W / 2 - half * 1.25) * S, y * S, (W / 2 + half * 1.25) * S, (y + 6 + 26 * t) * S], fill=(120, 80, 54))
    for lado in (-1, 1):
        d.line([(W / 2 + lado * 30) * S, hy * S, (W / 2 + lado * 560) * S, by * S], fill=(90, 90, 100), width=int(14 * S))


def short(salida: Path):
    W, H = 1080, 1920
    img, d = lienzo(W, H, (0, 0, 0))
    fondo_via(d, W, H)
    dibujar(d, 600 * S, 1330 * S, 115 * S, replace(POSES["senala"], bufanda=0.7), "picaro", sombrero="revisor", mira=-1)
    texto_borde(d, (540 * S, 1520 * S), "20 SEGUNDOS ANTES", f(92 * S), bw=10 * S)
    # gancho arriba, como en nuestros Shorts
    d.rounded_rectangle([60 * S, 180 * S, 1020 * S, 420 * S], radius=36 * S, fill=(20, 20, 24))
    texto_borde(d, (540 * S, 255 * S), "UN TREN SALIÓ ANTES.", f(64 * S), relleno=(255, 255, 255), bw=0)
    texto_borde(d, (540 * S, 345 * S), "Y JAPÓN PIDIÓ PERDÓN.", f(64 * S), relleno=(242, 176, 44), bw=0)
    reducir(img).save(salida / "bufanda-short-maqueta.jpg", quality=90)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--salida", default="/tmp/bufanda")
    a = ap.parse_args()
    out = Path(a.salida)
    out.mkdir(parents=True, exist_ok=True)
    hoja(out)
    short(out)
    print("ok", out)

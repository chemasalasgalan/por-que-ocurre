"""Foto de perfil y banner de La Bufanda Cuenta / Scarf Tales.

Uso: python3 herramientas/marca_canal.py --idioma en --salida /tmp/marca
Salida: perfil-<idioma>.png (800x800) y banner-<idioma>.png (2560x1440, con el
texto dentro de la zona segura de 1546x423 que se ve en todos los dispositivos).
"""
from __future__ import annotations

import argparse
import sys
from dataclasses import replace
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))
from pqo.monigote.personaje import BUFANDA, POSES, dibujar  # noqa: E402

S = 2
FONDO = (34, 40, 52)
CREMA = (252, 238, 212)
MOSTAZA = (242, 176, 44)
NOMBRE = {"en": "SCARF TALES", "es": "LA BUFANDA CUENTA"}
LEMA = {"en": "Real stories. One scarf. Every era.",
        "es": "Historias reales. Una bufanda. Todas las épocas."}
F_NEGRA = RAIZ / "recursos" / "fuentes" / "Inter-Black.otf"
F_BOLD = RAIZ / "recursos" / "fuentes" / "Inter-Bold.otf"


def f(ruta, tam):
    return ImageFont.truetype(str(ruta), int(tam * S))


def perfil(idioma: str, salida: Path):
    W = 800
    img = Image.new("RGB", (W * S, W * S), FONDO)
    d = ImageDraw.Draw(img)
    d.ellipse([40 * S, 40 * S, 760 * S, 760 * S], fill=(46, 54, 70))
    # primer plano: cabeza y bufanda ondeando, centrado para el recorte circular
    dibujar(d, 430 * S, 1030 * S, 150 * S, replace(POSES["de_pie"], bufanda=0.8), "picaro")
    img.resize((W, W), Image.LANCZOS).save(salida / f"perfil-{idioma}.png")


def banner(idioma: str, salida: Path):
    W, H = 2560, 1440
    img = Image.new("RGB", (W * S, H * S), FONDO)
    d = ImageDraw.Draw(img)
    # franja de la zona segura (1546x423 centrada) con un suelo suave
    sy0, sy1 = (H - 423) / 2, (H + 423) / 2
    d.rectangle([0, sy1 * S, W * S, H * S], fill=(28, 33, 44))
    # personaje a la izquierda de la zona segura, con la cola de la bufanda hacia el texto
    dibujar(d, 800 * S, (sy1 - 6) * S, 70 * S, replace(POSES["senala"], bufanda=1.0), "risa", mira=1)
    x0 = 960
    d.text((x0 * S, (H / 2 - 55) * S), NOMBRE[idioma], font=f(F_NEGRA, 140 if idioma == "en" else 88),
           fill=CREMA, anchor="lm")
    d.rectangle([x0 * S, (H / 2 + 22) * S, (x0 + 140) * S, (H / 2 + 34) * S], fill=BUFANDA)
    d.text((x0 * S, (H / 2 + 85) * S), LEMA[idioma], font=f(F_BOLD, 50 if idioma == "en" else 41), fill=MOSTAZA, anchor="lm")
    img.resize((W, H), Image.LANCZOS).save(salida / f"banner-{idioma}.png")


def comprobar_zona_segura(salida: Path, idioma: str):
    """Recorta lo que se ve en móvil (la zona segura) para revisarlo."""
    W, H = 2560, 1440
    im = Image.open(salida / f"banner-{idioma}.png")
    im.crop(((W - 1546) // 2, (H - 423) // 2, (W + 1546) // 2, (H + 423) // 2)).save(
        salida / f"banner-{idioma}-zona-segura.png")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--idioma", default="en", choices=["en", "es"])
    ap.add_argument("--salida", default="/tmp/marca")
    a = ap.parse_args()
    out = Path(a.salida)
    out.mkdir(parents=True, exist_ok=True)
    perfil(a.idioma, out)
    banner(a.idioma, out)
    comprobar_zona_segura(out, a.idioma)
    print("ok", out)

"""Banner del canal (2048 x 1152).

YouTube enseña el banner entero solo en televisores; en móvil y ordenador recorta una
franja central. Todo el texto va dentro de la zona segura central de 1235 x 338.
Uso: python herramientas/banner.py [carpeta de salida]
"""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pqo.video.lienzo import AMARILLO, AZUL_OSCURO, BLANCO, CIAN, FONDO, NARANJA, mezcla  # noqa: E402
from foto_perfil import dibujar as logo  # noqa: E402

RAIZ = Path(__file__).resolve().parents[1]
W, H, E = 2048, 1152, 2          # E: se dibuja al doble y se reduce
SEGURA = (1235, 338)


def fuente(peso, tam):
    return ImageFont.truetype(str(RAIZ / f"recursos/fuentes/Inter-{peso}.otf"), int(tam * E))


# nombre del canal, parte resaltada en amarillo, lema y sello, por idioma
TEXTOS = {"es": ("Por Qué Ocurre", "Ocurre", "La ciencia de lo cotidiano, explicada paso a paso", "Con fuentes y sin prisa"),
          "en": ("Why It Happens", "Happens", "Everyday science, explained step by step", "Calm, clear and sourced")}


def dibujar(idioma: str = "es") -> Image.Image:
    im = Image.new("RGB", (W * E, H * E), FONDO)
    d = ImageDraw.Draw(im)
    cx, cy = W * E / 2, H * E / 2
    # resplandor central
    for k in range(80, 0, -1):
        rx, ry = W * E * 0.62 * k / 80, H * E * 0.75 * k / 80
        d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=mezcla(FONDO, AZUL_OSCURO, 0.85 * (1 - k / 80)))
    # estrellas
    azar = random.Random(7)
    for k in range(420):
        x, y = azar.uniform(0, W * E), azar.uniform(0, H * E)
        s = (2 + k % 4) * E / 2
        d.ellipse((x - s, y - s, x + s, y + s), fill=mezcla(FONDO, BLANCO, 0.18 + 0.1 * (k % 5)))
    # un gran planeta que asoma por abajo a la derecha y su órbita (solo decoración: se ve en televisores)
    px, py, R = W * E * 0.86, H * E * 1.12, 560 * E
    d.ellipse((px - R - 14 * E, py - R - 14 * E, px + R + 14 * E, py + R + 14 * E), fill=mezcla(FONDO, CIAN, 0.5))
    d.ellipse((px - R, py - R, px + R, py + R), fill=AZUL_OSCURO)
    for f in (0.25, 0.55, 0.85):
        d.ellipse((px - R * f, py - R, px + R * f, py + R), outline=mezcla(AZUL_OSCURO, CIAN, 0.45), width=4 * E)
    for f in (0.3, 0.6, 0.85):
        yy = py - R * f
        m = math.sqrt(R * R - (R * f) ** 2)
        d.line((px - m, yy, px + m, yy), fill=mezcla(AZUL_OSCURO, CIAN, 0.45), width=4 * E)
    # órbitas amplias que cruzan el banner
    for k, (ry, color, a) in enumerate(((330, CIAN, 0.5), (470, AMARILLO, 0.32), (610, NARANJA, 0.22))):
        d.ellipse((cx - (1500 + k * 260) * E, cy - ry * E, cx + (1500 + k * 260) * E, cy + ry * E),
                  outline=mezcla(FONDO, color, a), width=3 * E)
    for x, y, r, color in ((0.115, 0.30, 16, AMARILLO), (0.90, 0.24, 12, CIAN), (0.07, 0.74, 10, NARANJA)):
        d.ellipse((W * E * x - r * E, H * E * y - r * E, W * E * x + r * E, H * E * y + r * E), fill=color)
    # estelas de velocidad a la izquierda
    for k in range(9):
        y = H * E * (0.14 + 0.085 * k)
        largo = (160 + (k * 97) % 260) * E
        x0 = ((k * 211) % 300) * E
        d.line((x0, y, x0 + largo, y), fill=mezcla(FONDO, CIAN, 0.16 + 0.05 * (k % 3)), width=5 * E)
    # --- zona segura: logotipo y texto ---
    sx0 = cx - SEGURA[0] * E / 2
    tam_logo = 280 * E
    marca = logo().resize((tam_logo, tam_logo), Image.LANCZOS)
    mascara = Image.new("L", (tam_logo, tam_logo), 0)
    ImageDraw.Draw(mascara).ellipse((0, 0, tam_logo - 1, tam_logo - 1), fill=255)
    lx, ly = int(sx0 + 4 * E), int(cy - tam_logo / 2)
    d.ellipse((lx - 7 * E, ly - 7 * E, lx + tam_logo + 7 * E, ly + tam_logo + 7 * E), fill=mezcla(FONDO, CIAN, 0.6))
    im.paste(marca, (lx, ly), mascara)
    tx = lx + tam_logo + 40 * E
    nombre, resalte, lema, sello = TEXTOS[idioma]
    d.text((tx + 5 * E, cy - 62 * E + 6 * E), nombre, font=fuente("Black", 106), fill=mezcla(FONDO, (0, 0, 0), 0.6), anchor="lm")
    d.text((tx, cy - 62 * E), nombre, font=fuente("Black", 106), fill=BLANCO, anchor="lm")
    ancho = d.textlength(nombre[: -len(resalte)], font=fuente("Black", 106))
    d.text((tx + ancho, cy - 62 * E), resalte, font=fuente("Black", 106), fill=AMARILLO, anchor="lm")
    d.text((tx + 4 * E, cy + 44 * E), lema, font=fuente("Bold", 37), fill=mezcla(FONDO, BLANCO, 0.9), anchor="lm")
    ancho_sello = d.textlength(sello, font=fuente("ExtraBold", 28)) / E + 60
    d.rounded_rectangle((tx + 2 * E, cy + 90 * E, tx + (2 + ancho_sello) * E, cy + 148 * E), radius=29 * E, fill=CIAN)
    d.text((tx + (2 + ancho_sello / 2) * E, cy + 119 * E), sello, font=fuente("ExtraBold", 28), fill=FONDO, anchor="mm")
    return im.resize((W, H), Image.LANCZOS)


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "recursos/marca")
    idioma = sys.argv[2] if len(sys.argv) > 2 else "es"
    suf = "" if idioma == "es" else f"-{idioma}"
    out.mkdir(parents=True, exist_ok=True)
    im = dibujar(idioma)
    im.save(out / f"banner{suf}-2048x1152.png")
    im.convert("RGB").save(out / f"banner{suf}-2048x1152.jpg", quality=93)
    # vista previa con los recortes de cada dispositivo
    v = im.copy()
    dv = ImageDraw.Draw(v)
    for (w, h), color, nombre in (((2048, 338), (255, 80, 80), "ordenador"), ((1484, 338), (80, 255, 120), "tableta"), ((1235, 338), (255, 255, 255), "móvil (zona segura)")):
        x0, y0 = (W - w) / 2, (H - h) / 2
        dv.rectangle((x0, y0, x0 + w - 1, y0 + h - 1), outline=color, width=3)
        dv.text((x0 + 8, y0 - 26), nombre, fill=color, font=ImageFont.truetype(str(RAIZ / "recursos/fuentes/Inter-Bold.otf"), 20))
    v.resize((1366, 768), Image.LANCZOS).save(out / f"banner{suf}-vista-previa.jpg", quality=85)

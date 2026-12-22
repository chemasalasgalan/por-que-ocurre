"""Lienzo de dibujo con cámara (zoom y desplazamiento) y suavizado de bordes.

Las formas se dibujan al doble de resolución y se reducen, para que los bordes
salgan limpios; el texto se dibuja después, a resolución final.
"""
from __future__ import annotations

import math
import re
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ANCHO, ALTO = 1920, 1080
S = 2  # sobremuestreo de las formas
FUENTES = Path(__file__).resolve().parents[3] / "recursos" / "fuentes"
PESOS = {"black": "Inter-Black.otf", "extrabold": "Inter-ExtraBold.otf",
         "bold": "Inter-Bold.otf", "semibold": "Inter-SemiBold.otf"}

FONDO = (11, 15, 20)
BLANCO = (242, 244, 247)
AMARILLO = (255, 197, 61)
CIAN = (94, 214, 255)
NARANJA = (255, 138, 61)
VERDE = (61, 214, 140)
ROJO = (255, 92, 92)
GRIS = (120, 132, 148)
AZUL_OSCURO = (18, 50, 74)

# --- idioma de los textos en pantalla ------------------------------------
# Las escenas se escriben en español. Para otro idioma se carga aquí un
# diccionario {texto en español: texto traducido}. Una clave puede llevar «#»
# en lugar de cada número, para los contadores que se animan.
TRADUCCION: dict[str, str] = {}
SIN_TRADUCIR: set[str] = set()
REGISTRO: set[str] | None = None   # si es un conjunto, anota cada texto dibujado
_NUM = re.compile(r"\d+(?:[.,]\d+)*")
_LETRA = re.compile(r"[A-Za-zÁÉÍÓÚÜáéíóúüñÑ]")


def _numero_en(m: re.Match) -> str:
    """Formato español a inglés: 1.600 -> 1,600 y 0,5 -> 0.5."""
    return m.group(0).replace(".", "\0").replace(",", ".").replace("\0", ",")


def traducir(s: str) -> str:
    if REGISTRO is not None and _LETRA.search(s):
        REGISTRO.add(_NUM.sub("#", s))
    if not TRADUCCION:
        return s
    if s in TRADUCCION:
        return TRADUCCION[s]
    plantilla = _NUM.sub("#", s)
    if plantilla != s and plantilla in TRADUCCION:
        numeros = iter([_numero_en(m) for m in _NUM.finditer(s)])
        return re.sub("#", lambda _: next(numeros), TRADUCCION[plantilla])
    if _LETRA.search(s):
        SIN_TRADUCIR.add(plantilla)
        return s
    return _NUM.sub(_numero_en, s)


def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def prog(t, inicio, dur):
    """Progreso 0-1 de un tramo que empieza en `inicio` y dura `dur`."""
    return clamp((t - inicio) / dur) if dur > 0 else float(t >= inicio)


def suave(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def sale(x):
    """Desaceleración: rápido al principio, frena al final."""
    x = clamp(x)
    return 1 - (1 - x) ** 3


def rebote(x):
    """Entrada con un pequeño exceso, para dar énfasis."""
    x = clamp(x)
    if x <= 0:
        return 0.0
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def mezcla(c1, c2, a):
    a = clamp(a)
    return tuple(int(round(c1[i] + (c2[i] - c1[i]) * a)) for i in range(3))


@lru_cache(maxsize=256)
def fuente(peso: str, tam: int):
    return ImageFont.truetype(str(FUENTES / PESOS[peso]), max(6, tam))


@lru_cache(maxsize=1)
def _degradado():
    img = Image.new("RGB", (ANCHO, ALTO))
    px = img.load()
    for y in range(ALTO):
        k = y / ALTO
        c = (int(9 + 8 * k), int(13 + 12 * k), int(19 + 22 * k))
        for x in range(ANCHO):
            px[x, y] = c
    return img


class Lienzo:
    def __init__(self, zoom: float = 1.0, cx: float = ANCHO / 2, cy: float = ALTO / 2):
        self.zoom, self.cx, self.cy = zoom, cx, cy
        self.capa = Image.new("RGBA", (ANCHO * S, ALTO * S), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.capa)
        self.textos = []

    # --- cámara -------------------------------------------------------
    def _p(self, x, y):
        return ((x - self.cx) * self.zoom + ANCHO / 2, (y - self.cy) * self.zoom + ALTO / 2)

    def _s(self, v):
        return v * self.zoom

    def sin_camara(self):
        """Devuelve un lienzo que comparte capa pero ignora la cámara (subtítulos, rótulos fijos)."""
        otro = Lienzo.__new__(Lienzo)
        otro.zoom, otro.cx, otro.cy = 1.0, ANCHO / 2, ALTO / 2
        otro.capa, otro.d, otro.textos = self.capa, self.d, self.textos
        return otro

    # --- formas ---------------------------------------------------------
    def _d(self, color, caja):
        """Dónde dibujar: directamente o, si el color es translúcido, en un recorte que después se mezcla."""
        if not (isinstance(color, tuple) and len(color) == 4 and color[3] < 255):
            return self.d, 0, 0, lambda: None
        x0, y0 = max(0, int(caja[0]) - 2), max(0, int(caja[1]) - 2)
        x1, y1 = min(self.capa.width, int(caja[2]) + 3), min(self.capa.height, int(caja[3]) + 3)
        if x1 <= x0 or y1 <= y0 or color[3] <= 0:
            return None, 0, 0, lambda: None
        tmp = Image.new("RGBA", (x1 - x0, y1 - y0), color[:3] + (0,))
        return ImageDraw.Draw(tmp), x0, y0, lambda: self.capa.alpha_composite(tmp, (x0, y0))

    def circulo(self, x, y, r, relleno=None, borde=None, grosor=0):
        px, py = self._p(x, y)
        r = self._s(r)
        if r < 0.5:  # un radio que rebota puede quedar un instante por debajo de cero
            return
        caja = [(px - r) * S, (py - r) * S, (px + r) * S, (py + r) * S]
        d, ox, oy, fin = self._d(relleno or borde, caja)
        if d:
            d.ellipse([caja[0] - ox, caja[1] - oy, caja[2] - ox, caja[3] - oy],
                      fill=relleno, outline=borde, width=max(1, int(self._s(grosor) * S)) if borde else 0)
            fin()

    def elipse(self, x, y, rx, ry, relleno=None, borde=None, grosor=0):
        px, py = self._p(x, y)
        rx, ry = self._s(rx), self._s(ry)
        if rx < 0.5 or ry < 0.5:
            return
        self.d.ellipse([(px - rx) * S, (py - ry) * S, (px + rx) * S, (py + ry) * S],
                       fill=relleno, outline=borde, width=max(1, int(self._s(grosor) * S)) if borde else 0)

    def linea(self, x1, y1, x2, y2, color, grosor=4):
        a, b = self._p(x1, y1), self._p(x2, y2)
        w = max(1, int(self._s(grosor) * S))
        r = w / 2
        d, ox, oy, fin = self._d(color, [min(a[0], b[0]) * S - r, min(a[1], b[1]) * S - r, max(a[0], b[0]) * S + r, max(a[1], b[1]) * S + r])
        if not d:
            return
        d.line([a[0] * S - ox, a[1] * S - oy, b[0] * S - ox, b[1] * S - oy], fill=color, width=w)
        for q in (a, b):  # extremos redondeados
            d.ellipse([q[0] * S - r - ox, q[1] * S - r - oy, q[0] * S + r - ox, q[1] * S + r - oy], fill=color)
        fin()

    def poligono(self, puntos, relleno):
        pts = [(p[0] * S, p[1] * S) for p in (self._p(*q) for q in puntos)]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        d, ox, oy, fin = self._d(relleno, [min(xs), min(ys), max(xs), max(ys)])
        if d:
            d.polygon([(x - ox, y - oy) for x, y in pts], fill=relleno)
            fin()

    def caja(self, x, y, w, h, relleno=None, borde=None, grosor=0, radio=18):
        """Rectángulo redondeado centrado en (x, y)."""
        px, py = self._p(x, y)
        w, h = self._s(w), self._s(h)
        if w < 2 or h < 2:
            return
        self.d.rounded_rectangle([(px - w / 2) * S, (py - h / 2) * S, (px + w / 2) * S, (py + h / 2) * S],
                                 radius=int(min(self._s(radio), w / 2, h / 2) * S), fill=relleno, outline=borde,
                                 width=max(1, int(self._s(grosor) * S)) if borde else 0)

    def flecha(self, x1, y1, x2, y2, color, grosor=6, punta=22):
        ang = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - punta * math.cos(ang), y2 - punta * math.sin(ang)
        self.linea(x1, y1, bx, by, color, grosor)
        self.poligono([(x2, y2),
                       (bx - punta * 0.55 * math.sin(ang), by + punta * 0.55 * math.cos(ang)),
                       (bx + punta * 0.55 * math.sin(ang), by - punta * 0.55 * math.cos(ang))], color)

    def pegar(self, img: Image.Image, x, y):
        """Pega una imagen RGBA centrada en (x, y), con la cámara; queda entre las formas ya dibujadas y las siguientes."""
        px, py = self._p(x, y)
        w, h = max(1, int(round(self._s(img.width) * S))), max(1, int(round(self._s(img.height) * S)))
        g = img.resize((w, h), Image.BILINEAR)
        ox, oy = int(px * S - w / 2), int(py * S - h / 2)
        caja = (max(0, -ox), max(0, -oy), min(w, self.capa.width - ox), min(h, self.capa.height - oy))
        if caja[2] > caja[0] and caja[3] > caja[1]:
            self.capa.alpha_composite(g.crop(caja).convert("RGBA"), (max(0, ox), max(0, oy)))

    # --- texto ----------------------------------------------------------
    def texto(self, x, y, s, tam, color=BLANCO, peso="extrabold", ancla="mm", literal=False):
        if not literal:
            s = traducir(s)
        if tam * self.zoom < 8:  # un texto que aún está creciendo desde 0 dejaría una mota de 6 px
            return
        px, py = self._p(x, y)
        self.textos.append((px, py, s, int(round(self._s(tam))), color, peso, ancla))

    @staticmethod
    def ancho_texto(s, tam, peso="extrabold", literal=False):
        return fuente(peso, int(tam)).getlength(s if literal else traducir(s))

    # --- salida ---------------------------------------------------------
    def imagen(self, fondo: Image.Image | None = None) -> Image.Image:
        """Compone formas y textos sobre el degradado del canal o sobre `fondo` (un plano real)."""
        base = fondo.copy() if fondo is not None else _degradado().copy()
        capa = self.capa.reduce(S)
        base.paste(capa, (0, 0), capa)
        d = ImageDraw.Draw(base)
        for px, py, s, tam, color, peso, ancla in self.textos:
            d.text((px, py), s, font=fuente(peso, tam), fill=color, anchor=ancla)
        return base

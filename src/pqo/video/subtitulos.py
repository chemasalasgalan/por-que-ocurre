"""Subtítulos cinéticos palabra a palabra y archivo SRT."""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

from .lienzo import AMARILLO, BLANCO, CIAN, NARANJA, Lienzo, prog, rebote, sale

TAM = 70
PENDIENTE = (104, 114, 130)
Y = 962
MAX_PALABRAS, MAX_LETRAS = 4, 24


@dataclass
class Palabra:
    texto: str
    inicio: float
    fin: float
    linea: int


def normal(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9ñ]", "", s)


def agrupar(palabras: list[Palabra]) -> list[list[Palabra]]:
    grupos, actual = [], []
    for p in palabras:
        letras = sum(len(q.texto) for q in actual) + len(actual)
        if actual and (p.linea != actual[-1].linea or len(actual) >= MAX_PALABRAS
                       or letras + len(p.texto) > MAX_LETRAS):
            grupos.append(actual)
            actual = []
        actual.append(p)
        if p.texto[-1] in ".?!":  # una frase nunca se queda a medias en pantalla
            grupos.append(actual)
            actual = []
    if actual:
        grupos.append(actual)
    return grupos


def color_de(palabra: str, claves: dict) -> tuple:
    if palabra[:1].isupper() and normal(palabra) == "este":  # «Este era…» no es el punto cardinal
        return BLANCO
    return {"amarillo": AMARILLO, "cian": CIAN, "naranja": NARANJA}.get(claves.get(normal(palabra), ""), BLANCO)


def dibujar(L: Lienzo, grupos, t: float, claves: dict):
    L = L.sin_camara()
    for i, g in enumerate(grupos):
        ini = g[0].inicio
        siguiente = grupos[i + 1][0].inicio if i + 1 < len(grupos) else g[-1].fin + 0.6
        fin = min(g[-1].fin + 0.45, siguiente)
        if not (ini - 0.04 <= t < fin):
            continue
        espacio = TAM * 0.34
        anchos = [L.ancho_texto(p.texto, TAM, "black", literal=True) for p in g]
        total = sum(anchos) + espacio * (len(g) - 1)
        entrada = rebote(prog(t, ini - 0.04, 0.16))
        L.caja(960, Y, (total + 90) * (0.92 + 0.08 * entrada), 112 * (0.9 + 0.1 * entrada),
               relleno=(14, 18, 26, 235), borde=(60, 72, 90, 255), grosor=2, radio=30)
        x = 960 - total / 2
        for p, w in zip(g, anchos):
            if t >= p.inicio - 0.02:  # ya dicha: color pleno y un pequeño golpe de escala
                golpe = 1 + min(0.13, 18 / max(w, 1)) * (1 - sale(prog(t, p.inicio - 0.02, 0.2)))
                L.texto(x + w / 2, Y, p.texto, TAM * golpe, color_de(p.texto, claves), "black", literal=True)
            else:                     # aún no dicha: atenuada, para poder leer por delante
                L.texto(x + w / 2, Y, p.texto, TAM, PENDIENTE, "black", literal=True)
            x += w + espacio
        return


def _marca(seg: float) -> str:
    ms = int(round(seg * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def srt(grupos) -> str:
    out = []
    for i, g in enumerate(grupos, 1):
        fin = g[-1].fin + 0.3
        if i < len(grupos):
            fin = min(fin, grupos[i][0].inicio)
        out.append(f"{i}\n{_marca(g[0].inicio)} --> {_marca(fin)}\n{' '.join(p.texto for p in g)}\n")
    return "\n".join(out)

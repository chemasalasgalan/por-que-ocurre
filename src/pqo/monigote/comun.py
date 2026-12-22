"""Piezas que comparten los Shorts de la bufanda: Nico con sombrero, cielos, nubes y figurantes."""
from __future__ import annotations

import math
from dataclasses import replace

from .personaje import NEGRO, POSES, Pose, dibujar

BLANCO = (255, 255, 255)
CORRE = Pose(brazo_i=(52, -70), brazo_d=(-58, -64), pierna_i=(-42, 50), pierna_d=(40, 8), inclinacion=12,
             bufanda=1.0)


def nico(d, S, x, suelo, r, pose="de_pie", cara="normal", T=0.0, mira=1, viento=0.4, bote=True, sombrero=None):
    p = POSES[pose] if isinstance(pose, str) else pose
    p = replace(p, bufanda=max(p.bufanda, viento))
    y = suelo - (abs(math.sin(T * 3.2)) * 6 if bote else 0)
    return dibujar(d, x * S, y * S, r * S, p, cara, sombrero=sombrero, mira=mira, fase=T * 5.5)


def paso(T, base=CORRE):
    """Alterna las piernas y los brazos para que corra."""
    if int(T * 6) % 2 == 0:
        return base
    return replace(base, pierna_i=base.pierna_d, pierna_d=base.pierna_i, brazo_i=base.brazo_d, brazo_d=base.brazo_i)


def cielo(d, S, arriba, abajo, hasta=1920):
    for y in range(0, hasta, 12):
        k = y / hasta
        d.rectangle([0, y * S, 1080 * S, (y + 12) * S], fill=tuple(int(a + (b - a) * k) for a, b in zip(arriba, abajo)))


def nube(d, S, x, y, e=1.0, color=(250, 252, 255)):
    for dx, dy, r in ((-80, 10, 46), (-25, -14, 62), (45, -8, 56), (98, 14, 40)):
        d.ellipse([(x + (dx - r) * e) * S, (y + (dy - r) * e) * S, (x + (dx + r) * e) * S, (y + (dy + r) * e) * S],
                  fill=color)


def figurante(d, S, x, suelo, r=50, ropa=(110, 110, 118), sombrero=(70, 60, 56), brazo=20, cara="recta"):
    """Monigote secundario sencillo, con sombrero hongo."""
    w = int(r * 0.17 * S)
    cad, cue = suelo - 2.0 * r, suelo - 3.5 * r
    cy = cue - r * 0.95
    for lx in (-0.42, 0.42):
        d.line([(x * S, cad * S), ((x + lx * r) * S, suelo * S)], fill=NEGRO, width=w)
    for lado in (-1, 1):
        a = math.radians(brazo * lado)
        d.line([(x * S, (cue + 0.3 * r) * S), ((x + math.sin(a) * 1.5 * r) * S, (cue + 0.3 * r + math.cos(a) * 1.5 * r) * S)],
               fill=NEGRO, width=w)
    d.line([(x * S, cad * S), (x * S, cue * S)], fill=ropa, width=int(w * 2.6))
    d.ellipse([(x - r) * S, (cy - r) * S, (x + r) * S, (cy + r) * S], fill=BLANCO, outline=NEGRO, width=w)
    if sombrero:
        d.chord([(x - r * 0.85) * S, (cy - r * 1.45) * S, (x + r * 0.85) * S, (cy + r * 0.15) * S], 180, 360,
                fill=sombrero, outline=NEGRO, width=int(w * 0.6))
        d.line([((x - r * 1.25) * S, (cy - r * 0.62) * S), ((x + r * 1.25) * S, (cy - r * 0.62) * S)], fill=NEGRO,
               width=w)
    for lx in (-0.34, 0.34):
        d.ellipse([(x + lx * r - 7) * S, (cy - 6) * S, (x + lx * r + 7) * S, (cy + 10) * S], fill=NEGRO)
    y = cy + r * 0.45
    if cara == "sonrie":
        d.arc([(x - r * 0.35) * S, (y - r * 0.3) * S, (x + r * 0.35) * S, (y + r * 0.2) * S], 20, 160, fill=NEGRO,
              width=int(w * 0.6))
    elif cara == "o":
        d.ellipse([(x - r * 0.16) * S, (y - r * 0.12) * S, (x + r * 0.16) * S, (y + r * 0.22) * S], fill=NEGRO)
    else:
        d.line([((x - r * 0.22) * S, y * S), ((x + r * 0.22) * S, y * S)], fill=NEGRO, width=int(w * 0.6))

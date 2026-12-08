"""Escenas de la apertura del vídeo 005: ¿cómo ganan dinero las tiendas de todo a un euro?

Mismo contrato que en los vídeos anteriores: cada escena es `f(L, t, dur, ctx)` y
`ctx.rel(n)` da el inicio de la línea `n` de la narración respecto al inicio de la
escena. Las piezas de este archivo (moneda, etiqueta, productos, estantería,
tienda, camión, cerebro, cesta...) las reutilizan los demás bloques del 005.

Nota de estilo: no se dibuja ningún logotipo real. Mercadona, Dollarama, Daiso,
Dollar Tree, Poundland y Action salen solo como texto sobre tiendas genéricas.
"""
from __future__ import annotations

import math

from . import lienzo as LZ
from .escenas_001 import visto
from .escenas_004_apertura import PIEL, caja_registradora, titulo
from .lienzo import (AMARILLO, BLANCO, CIAN, FONDO, GRIS, NARANJA, ROJO, VERDE, Lienzo, clamp, mezcla, prog,
                     rebote, sale, suave)

PANEL = (22, 28, 38)
MADERA = (196, 150, 96)
MADERA_O = (140, 98, 60)
ORO = (232, 186, 74)
PLATA = (196, 204, 214)
PAPEL = (246, 244, 236)
ROSA = (240, 120, 170)
MORADO = (160, 110, 230)
BILLETE = (92, 170, 120)
CEREBRO = (236, 140, 170)
SURTIDO = [CIAN, NARANJA, VERDE, ROSA, AMARILLO, MORADO, ROJO]
TIPOS = ["bote", "caja", "tarro", "rollo", "bote", "caja", "vela", "taza"]


# --- idioma y formatos -----------------------------------------------------
def ingles() -> bool:
    """True cuando se dibuja la versión inglesa: producir.py y shorts.py cargan antes la traducción."""
    return bool(LZ.TRADUCCION)


def dinero(v, sim="€") -> str:
    """Precio con el formato de cada idioma, para dibujar con literal=True: «1,25 $» o «$1.25»."""
    n = f"{v:.2f}" if isinstance(v, float) and not float(v).is_integer() else str(int(v))
    if ingles():
        return f"{sim}{n}" if sim in "$€£" else f"{n}{sim}"
    return f"{n.replace('.', ',')} {sim}"


def local(v=1) -> str:
    """Precio de la tienda «de todo a un euro»: en euros en español y en dólares en inglés (dollar store)."""
    return dinero(v, "$" if ingles() else "€")


def contar(L: Lienzo, x, y, valor, tam, color, sufijo="", dec=0, peso="black", prefijo=""):
    """Contador con formato español; traducir() lo pasa al inglés («#» en las plantillas)."""
    s = f"{valor:.{dec}f}".replace(".", ",") if dec else f"{int(round(valor)):,}".replace(",", ".")
    L.texto(x, y, prefijo + s + sufijo, tam, color, peso)


# --- piezas reutilizables -------------------------------------------------
def porcion(L: Lienzo, x, y, r, frac, color, ini=-math.pi / 2):
    """Sector circular (porción de tarta) en sentido horario desde arriba."""
    if frac <= 0.002 or r < 1:
        return
    n = max(4, int(72 * frac))
    pts = [(x, y)] + [(x + r * math.cos(ini + 2 * math.pi * frac * i / n),
                       y + r * math.sin(ini + 2 * math.pi * frac * i / n)) for i in range(n + 1)]
    L.poligono(pts, color)


def moneda(L: Lienzo, x, y, r, etiqueta="", color=ORO, giro=0.0, tam=None, sakura=False):
    """Moneda de frente; `giro` (radianes) la hace girar sobre su eje vertical."""
    if r < 2:
        return
    k = abs(math.cos(giro))
    rx = max(r * k, r * 0.07)
    oscuro = mezcla(color, FONDO, 0.38)
    L.elipse(x, y, rx, r, relleno=oscuro)
    L.elipse(x, y, rx * 0.88, r * 0.88, relleno=color)
    L.elipse(x, y, rx * 0.76, r * 0.76, borde=mezcla(color, BLANCO, 0.4), grosor=max(2.0, r * 0.03))
    if k < 0.5:
        return
    if sakura:  # flor de cinco pétalos genérica, como la de la moneda de 100 yenes
        for i in range(5):
            a = -math.pi / 2 + 2 * math.pi * i / 5
            L.elipse(x + math.cos(a) * r * 0.17 * k, y - r * 0.34 + math.sin(a) * r * 0.17, r * 0.1 * k, r * 0.1,
                     relleno=mezcla(color, FONDO, 0.25))
    if etiqueta:
        L.texto(x, y + (r * 0.16 if sakura else 0), etiqueta, (tam or r * 0.56) * k, mezcla(color, FONDO, 0.78),
                "black", literal=True)


def etiqueta(L: Lienzo, x, y, s, tam=44, color=AMARILLO, e=1.0, tinta=FONDO, literal=True):
    """Etiqueta de precio con agujero; el ancho sale del texto. (x, y) es el centro del texto."""
    if e <= 0.03:
        return
    te = tam * e
    w = L.ancho_texto(s, te, "black", literal) + 56 * e
    h = te * 1.6
    L.caja(x, y, w, h, relleno=color, radio=10 * e)
    L.poligono([(x - w / 2 + 2, y - h / 2), (x - w / 2 - 30 * e, y), (x - w / 2 + 2, y + h / 2)], color)
    L.circulo(x - w / 2 - 8 * e, y, 7 * e, relleno=FONDO)
    L.texto(x, y, s, te, tinta, "black", literal=literal)


def producto(L: Lienzo, x, y, tipo, e=1.0, color=CIAN):
    """Producto genérico de bazar; (x, y) es el centro de la base."""
    k = e
    if k <= 0.04:
        return
    claro = mezcla(color, BLANCO, 0.55)
    if tipo == "bote":
        L.caja(x, y - 65 * k, 66 * k, 130 * k, relleno=color, radio=18 * k)
        L.caja(x, y - 142 * k, 28 * k, 26 * k, relleno=claro, radio=6 * k)
        L.caja(x, y - 62 * k, 46 * k, 38 * k, relleno=claro, radio=6 * k)
    elif tipo == "caja":
        L.caja(x, y - 50 * k, 108 * k, 100 * k, relleno=color, radio=8 * k)
        L.caja(x, y - 82 * k, 108 * k, 20 * k, relleno=claro, radio=4 * k)
    elif tipo == "tarro":
        L.caja(x, y - 48 * k, 88 * k, 96 * k, relleno=mezcla(color, FONDO, 0.2), radio=22 * k)
        L.caja(x, y - 104 * k, 70 * k, 20 * k, relleno=claro, radio=6 * k)
    elif tipo == "rollo":
        L.caja(x, y - 58 * k, 78 * k, 116 * k, relleno=(232, 232, 238), radio=12 * k)
        L.elipse(x, y - 114 * k, 38 * k, 11 * k, relleno=(206, 206, 214))
        L.elipse(x, y - 114 * k, 12 * k, 5 * k, relleno=(140, 140, 152))
    elif tipo == "globo":
        L.linea(x, y, x + 6 * k, y - 80 * k, GRIS, 3 * k)
        L.elipse(x, y - 132 * k, 40 * k, 50 * k, relleno=color)
        L.circulo(x - 13 * k, y - 148 * k, 9 * k, relleno=claro)
    elif tipo == "regalo":
        L.caja(x, y - 48 * k, 96 * k, 96 * k, relleno=color, radio=6 * k)
        L.caja(x, y - 48 * k, 18 * k, 96 * k, relleno=claro, radio=2 * k)
        L.caja(x, y - 48 * k, 96 * k, 18 * k, relleno=claro, radio=2 * k)
        L.circulo(x - 15 * k, y - 104 * k, 14 * k, relleno=claro)
        L.circulo(x + 15 * k, y - 104 * k, 14 * k, relleno=claro)
    elif tipo == "vela":
        L.caja(x, y - 52 * k, 38 * k, 104 * k, relleno=color, radio=8 * k)
        L.elipse(x, y - 122 * k, 9 * k, 16 * k, relleno=AMARILLO)
    elif tipo == "taza":
        L.caja(x, y - 42 * k, 80 * k, 84 * k, relleno=color, radio=12 * k)
        L.circulo(x + 46 * k, y - 44 * k, 20 * k, borde=color, grosor=9 * k)
    elif tipo == "estrella":  # adorno de temporada
        pts = []
        for i in range(10):
            a = -math.pi / 2 + math.pi * i / 5
            r = (52 if i % 2 == 0 else 22) * k
            pts.append((x + math.cos(a) * r, y - 55 * k + math.sin(a) * r))
        L.poligono(pts, color)


def estanteria(L: Lienzo, x, y, w=900, h=520, e=1.0, baldas=3, semilla=0, aparecer=1.0, tipos=None, colores=None):
    """Estantería de madera centrada en (x, y), con productos genéricos en cada balda."""
    if e <= 0.04:
        return
    w, h = w * e, h * e
    L.caja(x, y, w + 30 * e, h + 30 * e, relleno=MADERA_O, radio=10 * e)
    L.caja(x, y, w, h, relleno=mezcla(FONDO, MADERA_O, 0.35), radio=6 * e)
    tipos = tipos or TIPOS
    colores = colores or SURTIDO
    alto = h / baldas
    n = max(3, int(w / (125 * e)))
    for b in range(baldas):
        base = y - h / 2 + alto * (b + 1) - 10 * e
        L.caja(x, base + 6 * e, w, 16 * e, relleno=MADERA, radio=4 * e)
        for i in range(n):
            j = i + b * n + semilla
            p = rebote(clamp(aparecer * (n * baldas) - (b * n + i)))
            px = x - w / 2 + w * (i + 0.5) / n
            producto(L, px, base - 2 * e, tipos[j % len(tipos)], 0.72 * e * min(1.0, alto / (190 * e)) * p,
                     colores[(j * 3) % len(colores)])


def tienda(L: Lienzo, x, y, e=1.0, rotulo="", color=VERDE, literal=True, tinta=BLANCO, semilla=0):
    """Fachada genérica: rótulo con texto (nunca un logotipo), toldo, escaparate y puerta. (x, y) es el centro."""
    k = e
    if k <= 0.04:
        return
    w = 600 * k
    L.caja(x, y + 50 * k, w, 420 * k, relleno=(52, 60, 74), radio=12 * k)
    L.caja(x, y - 160 * k, w + 40 * k, 104 * k, relleno=color, radio=16 * k)
    for i in range(8):  # toldo a rayas
        L.caja(x - w / 2 + w * (i + 0.5) / 8, y - 92 * k, w / 8, 30 * k,
               relleno=color if i % 2 else mezcla(color, BLANCO, 0.7), radio=4 * k)
    L.caja(x - 110 * k, y + 90 * k, 300 * k, 220 * k, relleno=mezcla(FONDO, CIAN, 0.22), radio=8 * k)
    for i in range(3):
        producto(L, x - 200 * k + i * 90 * k, y + 160 * k, TIPOS[(i + semilla) % 8], 0.55 * k,
                 SURTIDO[(i + semilla) % len(SURTIDO)])
    L.caja(x + 190 * k, y + 120 * k, 130 * k, 250 * k, relleno=(30, 36, 46), radio=8 * k)
    L.circulo(x + 150 * k, y + 130 * k, 7 * k, relleno=AMARILLO)
    if rotulo:
        tam = 62 * k
        while L.ancho_texto(rotulo, tam, "black", literal) > w - 40 * k and tam > 20:
            tam *= 0.92
        L.texto(x, y - 160 * k, rotulo, tam, tinta, "black", literal=literal)


def camion(L: Lienzo, x, y, e=1.0, T=0.0, abierto=0.0, color=CIAN):
    """Camión pequeño de venta ambulante, mirando a la derecha. (x, y) es el centro de la caja."""
    k = e
    if k <= 0.04:
        return
    L.caja(x - 40 * k, y, 420 * k, 220 * k, relleno=mezcla(color, FONDO, 0.25), radio=14 * k)
    L.caja(x + 245 * k, y + 30 * k, 170 * k, 160 * k, relleno=color, radio=26 * k)
    L.caja(x + 270 * k, y - 5 * k, 90 * k, 60 * k, relleno=mezcla(FONDO, CIAN, 0.5), radio=10 * k)
    L.caja(x + 100 * k, y + 120 * k, 620 * k, 26 * k, relleno=(60, 66, 78), radio=10 * k)
    for wx in (x - 150 * k, x + 250 * k):
        L.circulo(wx, y + 140 * k, 48 * k, relleno=(30, 32, 38))
        L.circulo(wx, y + 140 * k, 22 * k, relleno=GRIS)
        a = -T * 6
        L.linea(wx - math.cos(a) * 20 * k, y + 140 * k - math.sin(a) * 20 * k, wx + math.cos(a) * 20 * k,
                y + 140 * k + math.sin(a) * 20 * k, (60, 66, 78), 5 * k)
    if abierto > 0.02:  # portón trasero abierto con género en cajas
        p = clamp(abierto)
        L.caja(x - 250 * k - 60 * k * p, y + 100 * k, 120 * k * p, 20 * k, relleno=MADERA, radio=4 * k)
        for i in range(3):
            producto(L, x - 190 * k + i * 90 * k, y + 80 * k, TIPOS[i], 0.6 * k * p, SURTIDO[i + 1])


def cerebro(L: Lienzo, x, y, e=1.0, luz=1.0, color=CEREBRO):
    """Cerebro sencillo con circunvoluciones; `luz` 0-1 lo apaga hacia el gris."""
    k = e
    if k <= 0.04:
        return
    c = mezcla(mezcla(GRIS, FONDO, 0.35), color, luz)
    L.caja(x + 30 * k, y + 105 * k, 46 * k, 80 * k, relleno=mezcla(c, FONDO, 0.3), radio=18 * k)
    for dx, dy, r in ((-95, 10, 80), (-50, -55, 88), (40, -62, 90), (105, -5, 80), (60, 55, 72), (-25, 55, 78),
                      (-110, 55, 55)):
        L.circulo(x + dx * k, y + dy * k, r * k, relleno=c)
    surco = mezcla(c, FONDO, 0.35)
    for x1, y1, x2, y2 in ((-120, -10, -60, -30), (-60, -30, -40, 30), (0, -110, 10, -20), (10, -20, 70, -40),
                           (70, -40, 130, -10), (-80, 60, -20, 50), (30, 40, 90, 60), (-10, 0, 40, 10)):
        L.linea(x + x1 * k, y + y1 * k, x + x2 * k, y + y2 * k, surco, 8 * k)


def cabeza(L: Lienzo, x, y, e=1.0, color=GRIS):
    """Cabeza y hombros de frente, sin cara. (x, y) es el centro de la cabeza."""
    k = e
    if k <= 0.04:
        return
    L.caja(x, y + 300 * k, 420 * k, 220 * k, relleno=color, radio=100 * k)
    L.caja(x, y + 190 * k, 100 * k, 90 * k, relleno=mezcla(PIEL, FONDO, 0.1), radio=20 * k)
    L.circulo(x, y, 170 * k, relleno=PIEL)


def bocadillo(L: Lienzo, x, y, s, tam=50, e=1.0, desde=None, color=BLANCO, literal=False, borde=AMARILLO):
    """Bocadillo de pensamiento con el texto dentro; el ancho sale del texto."""
    if e <= 0.04:
        return
    te = tam * e
    w = L.ancho_texto(s, te, "black", literal) + 100 * e
    h = te * 2.3
    if desde:
        for i in range(3):
            q = (i + 1) / 4
            L.circulo(desde[0] + (x - w * 0.3 - desde[0]) * q, desde[1] + (y + h * 0.4 - desde[1]) * q,
                      (8 + 7 * i) * e, relleno=PANEL, borde=borde, grosor=3)
    L.caja(x, y, w, h, relleno=PANEL, borde=borde, grosor=4, radio=h / 2)
    L.texto(x, y, s, te, color, "black", literal=literal)


def cesta(L: Lienzo, x, y, e=1.0, cosas=(), color=ROJO):
    """Cesta de la compra; `cosas` es una lista de (tipo, color) que asoman por arriba."""
    k = e
    if k <= 0.04:
        return
    pts = []
    for i in range(21):  # asa
        a = math.pi + math.pi * i / 20
        pts.append((x + math.cos(a) * 150 * k, y - 40 * k + math.sin(a) * 140 * k))
    for a_, b_ in zip(pts, pts[1:]):
        L.linea(a_[0], a_[1], b_[0], b_[1], mezcla(color, FONDO, 0.2), 14 * k)
    n = len(cosas)
    for i, (tipo, c) in enumerate(cosas):
        producto(L, x - 110 * k + 220 * k * (i + 0.5) / max(n, 1), y + 10 * k, tipo, 0.75 * k, c)
    L.poligono([(x - 170 * k, y - 40 * k), (x + 170 * k, y - 40 * k), (x + 130 * k, y + 120 * k),
                (x - 130 * k, y + 120 * k)], color)
    for j in range(1, 4):
        yy = y - 40 * k + 40 * k * j
        m = 170 * k - 40 * k * j / 4
        L.linea(x - m + 6 * k, yy, x + m - 6 * k, yy, mezcla(color, FONDO, 0.35), 5 * k)
    for j in range(-3, 4):
        L.linea(x + j * 42 * k, y - 34 * k, x + j * 33 * k, y + 114 * k, mezcla(color, FONDO, 0.35), 5 * k)


def billete(L: Lienzo, x, y, e=1.0, color=BILLETE):
    """Billete genérico, sin cifras ni escudos."""
    k = e
    if k <= 0.04:
        return
    L.caja(x, y, 230 * k, 110 * k, relleno=color, radio=8 * k)
    L.caja(x, y, 200 * k, 82 * k, borde=mezcla(color, BLANCO, 0.45), grosor=3 * k, radio=6 * k)
    L.circulo(x, y, 28 * k, relleno=mezcla(color, BLANCO, 0.35))


def lupa(L: Lienzo, x, y, e=1.0, color=BLANCO):
    L.circulo(x, y, 70 * e, relleno=mezcla(FONDO, CIAN, 0.15), borde=color, grosor=12 * e)
    L.linea(x + 52 * e, y + 52 * e, x + 125 * e, y + 125 * e, color, 22 * e)


def cruz(L: Lienzo, x, y, r, p=1.0, color=ROJO, grosor=16):
    """Aspa que se dibuja con el progreso `p`."""
    p1, p2 = clamp(p * 2), clamp(p * 2 - 1)
    if p1 > 0:
        L.linea(x - r, y - r, x - r + 2 * r * p1, y - r + 2 * r * p1, color, grosor)
    if p2 > 0:
        L.linea(x + r, y - r, x + r - 2 * r * p2, y - r + 2 * r * p2, color, grosor)


def reloj(L: Lienzo, x, y, r, T, color=BLANCO, vel=4.0):
    if r < 3:
        return
    L.circulo(x, y, r, relleno=PANEL, borde=color, grosor=max(3, r * 0.08))
    for i in range(12):
        a = i * math.pi / 6
        L.circulo(x + math.cos(a) * r * 0.78, y + math.sin(a) * r * 0.78, r * 0.05, relleno=color)
    a1, a2 = T * vel, T * vel / 12
    L.linea(x, y, x + math.sin(a1) * r * 0.7, y - math.cos(a1) * r * 0.7, color, r * 0.07)
    L.linea(x, y, x + math.sin(a2) * r * 0.45, y - math.cos(a2) * r * 0.45, AMARILLO, r * 0.1)


def pila(L: Lienzo, x, base, n, e=1.0, color=ORO, paso=22, rx=110, ry=28):
    """Pila de `n` monedas vistas de lado (puede ser fraccionaria: la última sale a medias)."""
    for i in range(int(math.ceil(n))):
        f = min(1.0, n - i)
        yy = base - i * paso * e
        L.elipse(x, yy, rx * e, ry * e * f, relleno=mezcla(color, FONDO, 0.4))
        L.elipse(x, yy - 7 * e, rx * e * 0.98, ry * e * f * 0.9, relleno=color)


def factura(L: Lienzo, x, y, e=1.0, ladeo=0.0):
    """Papel de una factura pendiente, con el signo menos en rojo."""
    if e <= 0.04:
        return
    w, h = 90 * e, 116 * e
    dx = ladeo * h / 2
    L.poligono([(x - w / 2 + dx, y - h / 2), (x + w / 2 + dx, y - h / 2), (x + w / 2 - dx, y + h / 2),
                (x - w / 2 - dx, y + h / 2)], PAPEL)
    for j in range(3):
        L.linea(x - 28 * e, y - 30 * e + j * 20 * e, x + 28 * e, y - 30 * e + j * 20 * e, (190, 190, 196), 5 * e)
    L.linea(x - 22 * e, y + 36 * e, x + 22 * e, y + 36 * e, ROJO, 10 * e)


def trazo(L: Lienzo, pts, p, color, grosor=14, punta=40):
    """Polilínea que se dibuja hasta la fracción `p` de su longitud, con punta de flecha al final."""
    if p <= 0 or len(pts) < 2:
        return
    largos = [math.dist(a, b) for a, b in zip(pts, pts[1:])]
    resto = sum(largos) * clamp(p)
    for (a, b), d in zip(zip(pts, pts[1:]), largos):
        if resto <= 0:
            break
        f = min(1.0, resto / d)
        fin = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        if resto <= d or b == pts[-1]:
            L.flecha(a[0], a[1], fin[0], fin[1], color, grosor, punta)
        else:
            L.linea(a[0], a[1], fin[0], fin[1], color, grosor)
        resto -= d


# --- escenas ---------------------------------------------------------------
def mercadona(L, t, dur, ctx):
    """1-2: Mercadona, 2025: unos 4,5 céntimos de cada euro; su mejor dato de la historia."""
    r2 = ctx.rel(2)
    a = sale(prog(t, 0.05, 0.45))
    tienda(L, 560, 420, 0.95 * a, "Mercadona", (40, 140, 90))
    L.texto(560, 750, "supermercado · España · 2025", 40, mezcla(FONDO, GRIS, a), "extrabold")
    g = rebote(prog(t, 0.7, 0.45))
    moneda(L, 1370, 380, 185 * g, dinero(1, "€"), mezcla(ORO, GRIS, 0.55))
    porcion(L, 1370, 380, 185 * g * 0.88, 0.045 * sale(prog(t, 1.4, 0.8)), AMARILLO)
    q = sale(prog(t, 1.6, 0.4))
    contar(L, 1370, 650, 4.5 * q, 76, mezcla(FONDO, AMARILLO, q), " céntimos", dec=1)
    L.texto(1370, 725, "de cada euro", 42, mezcla(FONDO, BLANCO, q), "extrabold")
    if t > r2:
        p = rebote(prog(t, r2, 0.4))
        L.caja(960, 105, 820 * p, 90 * p, relleno=PANEL, borde=VERDE, grosor=4, radio=30)
        L.texto(960, 105, "su mejor año de la historia", 46 * p, VERDE, "black")


def dolar(L, t, dur, ctx):
    """3: una cadena canadiense de todo a un dólar se quedó con 18 céntimos de cada dólar."""
    a = sale(prog(t, 0.05, 0.45))
    tienda(L, 560, 420, 0.95 * a, "todo a 1 dólar", (200, 60, 70), literal=False, semilla=3)
    L.texto(560, 750, "cadena canadiense", 40, mezcla(FONDO, GRIS, a), "extrabold")
    g = rebote(prog(t, 1.0, 0.45))
    moneda(L, 1370, 360, 200 * g, dinero(1, "$"), mezcla(ORO, GRIS, 0.55))
    porcion(L, 1370, 360, 200 * g * 0.88, 0.18 * sale(prog(t, 1.8, 1.2)), CIAN)
    q = sale(prog(t, 2.2, 0.4))
    contar(L, 1370, 650, 18 * sale(prog(t, 1.8, 1.2)), 76, mezcla(FONDO, CIAN, q), " céntimos")
    L.texto(1370, 725, "de cada dólar", 42, mezcla(FONDO, BLANCO, q), "extrabold")


def por_cuatro(L, t, dur, ctx):
    """4: cuatro veces más, vendiendo cosas que casi nunca pasan de unos pocos dólares."""
    a = sale(prog(t, 0.05, 1.0))
    pila(L, 620, 690, 4.5 * a, 1.0, mezcla(ORO, GRIS, 0.2))
    pila(L, 1300, 690, 18 * a, 1.0, ORO)
    L.texto(620, 760, "4,5 cént.", 46, mezcla(FONDO, GRIS, a), "black")
    L.texto(1300, 760, "18 cént.", 46, mezcla(FONDO, CIAN, a), "black")
    g = rebote(prog(t, 0.9, 0.45))
    L.circulo(960, 400, 120 * g, relleno=AMARILLO)
    L.texto(960, 400, "×4", 120 * g, FONDO, "black", literal=True)
    for i, v in enumerate((1, 2, 3, 5)):
        p = rebote(prog(t, 1.8 + 0.25 * i, 0.4))
        etiqueta(L, 470 + i * 330, 150, dinero(v, "$"), 46, [AMARILLO, CIAN, NARANJA, VERDE][i], p)


def imposible(L, t, dur, ctx):
    """5: parece imposible: si todo es tan barato, ¿de dónde sale tanto dinero?"""
    titulo(L, t, "Parece imposible", 140, 72, GRIS)
    g = rebote(prog(t, 0.4, 0.45))
    cesta(L, 600, 470, 1.15 * g, [("bote", CIAN), ("rollo", BLANCO), ("caja", NARANJA), ("globo", ROSA)])
    for i in range(3):
        etiqueta(L, 420 + i * 180, 650, local(1), 34, AMARILLO, rebote(prog(t, 0.8 + 0.15 * i, 0.4)))
    q = sale(prog(t, 1.3, 0.5))
    L.flecha(860, 470, 860 + 200 * q, 470, mezcla(FONDO, BLANCO, q), 10, 30)
    for i in range(6):
        p = rebote(prog(t, 1.6 + 0.12 * i, 0.4))
        billete(L, 1330 + (i % 2) * 40 - 20, 560 - i * 40, 1.2 * p)
    if t > 2.6:
        c = rebote(prog(t, 2.6, 0.4))
        L.texto(1560, 330, "?", 160 * c, AMARILLO, "black", literal=True)
    L.texto(960, 760, "¿de dónde sale tanto dinero?", 52, mezcla(FONDO, AMARILLO, sale(prog(t, 2.2, 0.4))), "black")


def japon(L, t, dur, ctx):
    """6: empieza en Japón, con un vendedor ambulante lleno de deudas y una moneda de 100 yenes."""
    a = sale(prog(t, 0.05, 0.4))
    L.circulo(300, 200, 70 * a, relleno=ROJO)  # sol naciente genérico
    L.texto(470, 200, "Japón", 80, mezcla(FONDO, BLANCO, a), "black", "lm")
    x = -300 + 900 * sale(prog(t, 0.2, 1.4))
    camion(L, x, 520, 0.9, ctx.T, 0.0, CIAN)
    if t > 1.4:
        for i in range(4):  # facturas pendientes que se le amontonan
            p = rebote(prog(t, 1.4 + 0.22 * i, 0.45))
            factura(L, 330 + i * 150, 360 - 18 * math.sin(ctx.T * 2 + i), 0.9 * p, -0.15 + 0.1 * i)
        L.texto(620, 760, "lleno de deudas", 44, mezcla(FONDO, ROJO, sale(prog(t, 1.6, 0.4))), "black")
    if t > 2.8:
        g = rebote(prog(t, 2.8, 0.5))
        moneda(L, 1450, 420, 190 * g, "100", PLATA, giro=ctx.T * 1.2 if t < 4.0 else 0.0, sakura=True)
        L.texto(1450, 700, "100 yenes", 56, mezcla(FONDO, AMARILLO, g), "black")


def truco(L, t, dur, ctx):
    """7: un truco que funciona justo al revés de como crees."""
    a = sale(prog(t, 0.05, 0.4))
    L.texto(960, 170, "Un truco", 90, mezcla(FONDO, BLANCO, a), "black")
    ida = 1 - sale(prog(t, 1.0, 0.4))
    L.flecha(560, 450, 560 + 800 * a, 450, mezcla(FONDO, GRIS, a * ida), 14, 44)
    if t > 1.0:  # la flecha da media vuelta
        r, cx, cy = 120, 1240, 450
        pts = [(560 + 680 * i / 10, cy + r) for i in range(11)]
        pts += [(cx + r * math.cos(math.pi / 2 - math.pi * i / 24), cy + r * math.sin(math.pi / 2 - math.pi * i / 24))
                for i in range(1, 25)]
        pts += [(cx - 600 * i / 10, cy - r) for i in range(1, 11)]
        trazo(L, pts, sale(prog(t, 1.0, 1.1)), AMARILLO, 16, 46)
    L.texto(960, 740, "al revés de como crees", 60, mezcla(FONDO, AMARILLO, sale(prog(t, 1.6, 0.4))), "black")


def precio_primero(L, t, dur, ctx):
    """8-9: no se le pone precio a un producto; se busca un producto que quepa en el precio."""
    r9 = ctx.rel(9)
    a = sale(prog(t, 0.05, 0.4))
    producto(L, 520, 560, "bote", 2.2 * a, CIAN)
    etiqueta(L, 560, 220, "?", 56, GRIS, a, literal=True)
    L.flecha(560, 270, 540, 360, mezcla(FONDO, GRIS, a), 6, 20)
    L.texto(520, 680, "producto → precio", 46, mezcla(FONDO, GRIS, a), "black")
    if t > 1.4:
        cruz(L, 520, 440, 150, sale(prog(t, 1.4, 0.4)), ROJO, 18)
    if t > r9:
        g = rebote(prog(t, r9, 0.45))
        etiqueta(L, 1380, 220, local(1), 80, AMARILLO, g)
        L.caja(1380, 500, 300 * g, 330 * g, borde=AMARILLO, grosor=6, radio=24)
        q = sale(prog(t, r9 + 0.6, 0.8))
        producto(L, 1380, 650, "bote", (2.6 - 0.7 * q) * g, VERDE)
        L.texto(1380, 740, "precio → producto", 46 * g, AMARILLO, "black")


def solo_un_euro(L, t, dur, ctx):
    """10: termina en tu cabeza: «total, es solo un euro»."""
    a = sale(prog(t, 0.05, 0.45))
    cabeza(L, 560, 380, 1.0 * a, mezcla(PANEL, CIAN, 0.5))
    cerebro(L, 560, 360, 0.95 * a, 0.6 + 0.4 * math.sin(ctx.T * 3) ** 2)
    g = rebote(prog(t, 1.0, 0.5))
    bocadillo(L, 1260, 330, "«total, es solo un euro»", 54, g, desde=(760, 330))
    for i in range(4):
        p = sale(prog(t, 1.8 + 0.3 * i, 0.6))
        moneda(L, 1000 + i * 170, 620 + 40 * (1 - p), 52 * p, local(1), ORO, tam=30)


def bazar(L, t, dur, ctx):
    """11-12: mirarás las estanterías de otra manera; abrimos la caja registradora."""
    r12 = ctx.rel(12)
    if t < r12:
        a = sale(prog(t, 0.05, 0.5))
        estanteria(L, 960, 430, 1300, 560, 1.0, 3, 0, sale(prog(t, 0.05, 1.6)))
        x = 500 + 900 * suave(prog(t, 1.2, 2.6))
        lupa(L, x, 380, 1.4 * a)
    else:
        p = sale(prog(t, r12, 0.5))
        caja_registradora(L, 960, 420, 1.3 * p, 0.6 + 0.4 * math.sin(ctx.T * 4))
        cajon = sale(prog(t, r12 + 0.6, 0.6))
        L.caja(960, 420 + 175 * 1.3 + 60 * cajon, 520 * p, 70 * cajon, relleno=(40, 46, 58), radio=10)
        for i in range(6):
            q = sale(prog(t, r12 + 0.9 + 0.1 * i, 0.6))
            if q > 0:
                moneda(L, 760 + i * 80, 690 - 380 * q + 40 * math.sin(i), 34, "", ORO, giro=ctx.T * 3 + i)
        L.texto(960, 120, "¿Cómo ganan dinero?", 70, mezcla(FONDO, AMARILLO, sale(prog(t, r12 + 0.3, 0.4))), "black")


ESCENAS = [(1, mercadona, "impacto"), (3, dolar, "barrido"), (4, por_cuatro, "impacto"), (5, imposible, "silbido"),
           (6, japon, "barrido"), (7, truco, "silbido"), (8, precio_primero, "barrido"), (10, solo_un_euro, "barrido"),
           (11, bazar, "barrido")]

EFECTOS = [(1, 1.6, "toque"), (2, 0.1, "toque2"), (3, 2.2, "toque"), (4, 0.9, "impacto"), (6, 2.8, "toque2"),
           (9, 0.1, "toque"), (10, 1.0, "toque2"), (12, 0.6, "impacto")]

SILENCIOS = [(5, 0.4)]

MOSTRAR = {}

CLAVES = {"mercadona": "naranja", "centimos": "amarillo", "dieciocho": "amarillo", "cuatro": "amarillo",
          "imposible": "naranja", "japon": "cian", "yenes": "amarillo", "reves": "cian", "precio": "amarillo",
          "cabeza": "cian", "euro": "amarillo", "registradora": "amarillo"}

PLANOS = {}

PLANOS_REALES = []

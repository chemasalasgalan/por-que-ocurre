"""Shorts verticales (1080 x 1920) a partir de los tramos del vídeo largo.

Cada Short reutiliza las escenas del bloque del que sale, dibujadas enteras (no
recortadas) en la franja central, con el gancho fijo arriba y los subtítulos
grandes debajo. Termina con una frase que manda al vídeo largo.

Uso:
  python herramientas/shorts.py --short cafe --simulado --solo-fotogramas 1,5,20
  python herramientas/shorts.py --short cafe              # con voz (necesita kokoro)
"""
from __future__ import annotations

import argparse
import importlib
import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))
sys.path.insert(0, str(RAIZ / "herramientas"))

import numpy as np  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402
from scipy.io import wavfile  # noqa: E402

from pqo.config import cargar_perfil  # noqa: E402
from pqo.video import subtitulos as S  # noqa: E402
from pqo.video import voz as V  # noqa: E402
from pqo.video.audio import FS, mezclar  # noqa: E402
from pqo.video import lienzo as LZ  # noqa: E402
from pqo.video.lienzo import (AMARILLO, BLANCO, CIAN, FONDO, Lienzo, fuente, mezcla, prog,  # noqa: E402
                              rebote, sale)
from producir import FPS, estrellas  # noqa: E402
from pqo.video.videos import VIDEOS  # noqa: E402

W, H = 1080, 1920
ESCENA_Y = 600            # franja de la escena 16:9, 1080 x 608
ADELANTO = 1.5            # segundos que la primera escena lleva "en marcha" al empezar el Short
SUB_Y = 1330              # subtítulos: por encima de la zona que tapa la interfaz de Shorts
IDIOMA = "es"
MARCA = {"es": "POR QUÉ OCURRE", "en": "WHY IT HAPPENS"}
FIN_CARTEL = {"es": "Vídeo completo en el enlace de abajo", "en": "Full video at the link below"}

# vídeo -> nombre -> bloque, primera y última línea del bloque, gancho en pantalla, frase de entrada, frase de salida
SHORTS_001 = {
    "cafe": dict(bloque="apertura", desde=1, hasta=13,
                 gancho=["Vas a 1.600 km/h", "y ni lo notas"], entrada=None,
                 salida="Por qué no lo notamos, te lo explico en el vídeo completo."),
    "reloj": dict(bloque="b3", desde=28, hasta=31,
                  gancho=["Un reloj de pared", "le gana a la Tierra"],
                  entrada="La Tierra gira tan despacio que pierde una carrera contra un reloj.",
                  salida="Y por eso no notas el giro. El vídeo completo, en el enlace."),
    "everest": dict(bloque="b4", desde=15, hasta=18,
                    gancho=["La cima más alejada", "no es el Everest"],
                    entrada="El Everest no es el punto de la Tierra más alejado de su centro.",
                    salida="Por qué la Tierra está achatada, en el vídeo completo."),
    "lavabo": dict(bloque="b5", desde=5, hasta=10,
                   gancho=["¿El lavabo gira", "al revés en Australia?"],
                   entrada="¿El agua del lavabo gira al revés en el otro hemisferio?",
                   salida="Dónde sí se nota el giro de la Tierra, en el vídeo completo."),
}


# Textos propios de cada Short en inglés; los tramos de líneas son los mismos que en español
# porque el guion inglés tiene línea a línea la misma estructura.
SHORTS_EN_001 = {
    "cafe": dict(gancho=["You're doing 1,600 km/h", "and you can't feel it"], entrada=None,
                 salida="Why we can't feel it? I explain it in the full video."),
    "reloj": dict(gancho=["A wall clock", "beats the Earth"],
                  entrada="The Earth turns so slowly it loses a race to a clock.",
                  salida="And that's why you can't feel the spin. Full video at the link."),
    "everest": dict(gancho=["The farthest peak", "isn't Everest"],
                    entrada="Everest is not the point on Earth farthest from its center.",
                    salida="Why the Earth is flattened, in the full video."),
    "lavabo": dict(gancho=["Does the sink drain", "spin the other way?"],
                   entrada="Does sink water swirl the other way in the other hemisphere?",
                   salida="Where you can actually see the Earth's spin, in the full video."),
}


# Regla del 9 dic (curva del Short «cafe» del 001: aguanta hasta el segundo 4 y pierde 65 puntos entre el 4 y
# el 17, mientras repite la idea del gancho): el dato sorprendente va en la primera frase, cada frase añade algo
# nuevo, nada de rodeos ni de repetir el gancho, y el Short se queda por debajo de unos 35 s.
SHORTS_002 = {
    "rana": dict(bloque="b3", desde=11, hasta=14, saltar=[12],
                 gancho=["Esta rana flota", "dentro de un imán"],
                 entrada="Esta rana está viva, y está flotando dentro de un imán.",
                 salida="Por qué el agua huye de los imanes, en el vídeo completo."),
    "gadolinio": dict(bloque="b4", desde=14, hasta=16,
                      gancho=["Un metal que es imán", "solo en invierno"],
                      entrada="Este metal es un imán en invierno, y en verano no.",
                      salida="Qué acaba de verdad con un imán, en el vídeo completo."),
    "nevera": dict(bloque="b4", desde=30, hasta=33,
                   gancho=["Tu imán de nevera", "solo pega por un lado"],
                   entrada="Dale la vuelta a un imán de nevera: no se pega. ¿Por qué?",
                   salida="De dónde saca un imán su fuerza, en el vídeo completo."),
    "tierra": dict(bloque="b6", desde=8, hasta=12, saltar=[9],
                   gancho=["El centro de la Tierra", "no puede ser un imán"],
                   entrada="La Tierra es un imán, pero en su centro ningún imán sobreviviría.",
                   salida="La respuesta, en el vídeo completo."),
}

SHORTS_EN_002 = {
    "rana": dict(gancho=["This frog floats", "inside a magnet"],
                 entrada="This frog is alive, and it's floating inside a magnet.",
                 salida="Why water runs away from magnets, in the full video."),
    "gadolinio": dict(gancho=["A metal that's a magnet", "only in winter"],
                      entrada="This metal is a magnet in winter, and in summer it isn't.",
                      salida="What really finishes off a magnet, in the full video."),
    "nevera": dict(gancho=["Your fridge magnet", "only sticks on one side"],
                   entrada="Flip a fridge magnet over: it won't stick. Why?",
                   salida="Where a magnet gets its strength, in the full video."),
    "tierra": dict(gancho=["The Earth's center", "can't be a magnet"],
                   entrada="The Earth is a magnet, but no magnet could survive at its center.",
                   salida="The answer, in the full video."),
}

SHORTS_004 = {   # regla del 9 dic: dato en la primera frase, sin rodeos, menos de 35 s
    "dali": dict(bloque="b3", desde=2, hasta=7, saltar=[4, 5],
                 gancho=["El logo de Chupa Chups", "lo dibujó Dalí"],
                 entrada="El logo de Chupa Chups lo dibujó Salvador Dalí.",
                 salida="Por qué un caramelo necesitaba a Dalí, en el vídeo completo."),
    "arriba": dict(bloque="b3", desde=10, hasta=13,
                   gancho=["Por qué el logo", "va arriba y no al lado"],
                   entrada="El mejor consejo de Dalí no fue el dibujo: fue dónde ponerlo.",
                   salida="La historia completa del caramelo con palo, en el vídeo."),
    "caja": dict(bloque="b2", desde=8, hasta=11,
                 gancho=["Por qué los caramelos", "están junto a la caja"],
                 entrada="Los caramelos junto a la caja no están ahí por casualidad: alguien lo decidió.",
                 salida="Cómo un caramelo conquistó la caja, en el vídeo completo."),
    "tabaco": dict(bloque="b4", desde=9, hasta=11,
                   gancho=["El entrenador que cambió", "el tabaco por un caramelo"],
                   entrada="Un entrenador cambió el cigarrillo por un caramelo con palo, y lo vio medio mundo.",
                   salida="Del espacio al banquillo, la historia completa en el vídeo."),
}

SHORTS_EN_004 = {
    "dali": dict(gancho=["The Chupa Chups logo", "was drawn by Dalí"],
                 entrada="The Choopa Choops logo was drawn by Salvador Dali.",
                 salida="Why a lollipop needed Dali, in the full video."),
    "arriba": dict(gancho=["Why the logo", "sits on top"],
                   entrada="Dali's best advice wasn't the drawing: it was where to put it.",
                   salida="The full story of the lollipop, in the video."),
    "caja": dict(gancho=["Why candy sits", "next to the checkout"],
                 entrada="The candy by the checkout isn't there by accident: someone decided it.",
                 salida="How a lollipop took over the checkout, in the full video."),
    "tabaco": dict(gancho=["The coach who swapped", "cigarettes for a lollipop"],
                   entrada="A football coach swapped his cigarette for a lollipop, and half the world saw it.",
                   salida="From space to the bench, the full story in the video."),
}

SHORTS_005 = {   # regla del 9 dic: dato en la primera frase, sin rodeos, menos de 35 s
    "etiquetas": dict(bloque="b1", desde=6, hasta=10,
                      gancho=["Todo a 100 yenes", "por no poner etiquetas"],
                      entrada="Un japonés lo puso todo a cien yenes para no escribir etiquetas.",
                      salida="Por qué ese precio deja tanto dinero, en el vídeo completo."),
    "alreves": dict(bloque="b2", desde=4, hasta=7,
                    gancho=["Por qué los botes", "son más pequeños"],
                    entrada="En el todo a un euro, los botes son más pequeños a propósito.",
                    salida="Y la letra pequeña de esos precios, en el vídeo completo."),
    "margen": dict(bloque="b3", desde=2, hasta=5,
                   gancho=["Qué productos", "pagan las facturas"],
                   entrada="Las tiendas de todo a un euro no ganan con lo que crees.",
                   salida="Cuánto margen les deja eso, en el vídeo completo."),
    "cerebro": dict(bloque="b4", desde=1, hasta=5,
                    gancho=["El truco del euro", "que apaga tu cerebro"], entrada=None,
                    salida="Y la otra arma de estas tiendas, en el vídeo completo."),
}

SHORTS_EN_005 = {
    "etiquetas": dict(gancho=["Everything 100 yen", "to skip the price tags"],
                      entrada="A Japanese man priced everything at a hundred yen so he wouldn't have to write price tags.",
                      salida="Why that single price makes so much money, in the full video."),
    "alreves": dict(gancho=["Why dollar store", "bottles are smaller"],
                    entrada="At the dollar store, the bottles are smaller on purpose.",
                    salida="And the fine print on those prices, in the full video."),
    "margen": dict(gancho=["Which products", "pay the bills"],
                   entrada="Dollar stores don't make their money where you think.",
                   salida="How much margin that leaves them, in the full video."),
    "cerebro": dict(gancho=["The dollar trick that", "switches off your brain"], entrada=None,
                    salida="And these stores' other weapon, in the full video."),
}

SHORTS_006 = {
    "disparado": dict(bloque="apertura", desde=1, hasta=4, gancho=["La Tierra se para", "y tú sales volando"], entrada=None,
                      salida="Qué pasa después, en el vídeo completo."),
    "viento": dict(bloque="b1", desde=8, hasta=11, gancho=["Si la Tierra se para", "en seco, esto es lo peor"],
                   entrada="Si la Tierra frenara de golpe, lo peor no sería salir volando: sería el viento.",
                   salida="El único sitio sin tirón, en el vídeo completo."),
    "mapa": dict(bloque="b2", desde=10, hasta=13, gancho=["Sin giro, sale un", "continente gigante"],
                 entrada="Si la Tierra dejara de girar y solo se moviera el agua, el mapa sería más o menos así.",
                 salida="Por qué pasa esto, en el vídeo completo."),
    "dia": dict(bloque="b3", desde=8, hasta=10, gancho=["El día no siempre", "duró 24 horas"],
                entrada="Hace seiscientos millones de años, el día duraba unas veintiuna horas.",
                salida="Y si se parara del todo, míralo en el vídeo completo."),
}

SHORTS_007 = {
    "oferta": dict(bloque="b1", desde=9, hasta=12, gancho=["Netflix por 50 millones:", "dijeron que no"],
                   entrada="En el año 2000, Blócbaster pudo comprar Nétflix por cincuenta millones, y dijo que no.",
                   salida="Lo que pasó siete años después, en el vídeo completo."),
    "recargos": dict(bloque="b1", desde=5, hasta=7, gancho=["Ganaban dinero", "si llegabas tarde"],
                     entrada="Blócbaster ganaba una fortuna cuando devolvías tarde una película.",
                     salida="Y quitar esos recargos le salió carísimo: míralo en el vídeo completo."),
    "plan": dict(bloque="b2", desde=11, hasta=14, gancho=["El plan que Netflix", "no podía copiar"],
                 entrada="En 2006, Blócbaster tuvo un plan que Nétflix no podía copiar.",
                 salida="Por qué lo abandonó, en el vídeo completo."),
    "ultimo": dict(bloque="b3", desde=9, hasta=13, saltar=[10, 11], gancho=["De 9.000 Blockbuster", "solo queda uno"],
                   entrada="De más de nueve mil tiendas Blócbaster, hoy queda una.",
                   salida="Cómo se hundieron los demás, en el vídeo completo."),
}

SHORTS_008 = {
    "mueve": dict(bloque="apertura", desde=1, hasta=5, gancho=["El edificio más alto", "puede moverse 1,5 m"], entrada=None,
                  salida="Cómo engañaron al viento, en el vídeo completo."),
    "remolinos": dict(bloque="b1", desde=5, hasta=8, gancho=["El viento puede", "columpiar una torre"],
                      entrada="El viento puede columpiar un rascacielos, y no solo por lo fuerte que sopla.",
                      salida="El truco para evitarlo, en el vídeo completo."),
    "escalones": dict(bloque="b2", desde=7, hasta=11, gancho=["Estos escalones", "no son un adorno"],
                      entrada="Estos escalones están ahí para engañar al viento.",
                      salida="Afinando la forma creció trescientos metros más: míralo en el vídeo completo."),
    "arena": dict(bloque="b3", desde=7, hasta=8, gancho=["El más alto del mundo", "no llega a roca dura"],
                  entrada="Lo lógico es que el edificio más alto del mundo se apoye en roca dura.",
                  salida="Por qué no lo tumba el viento, en el vídeo completo."),
}

SHORTS = {"001": SHORTS_001, "002": SHORTS_002, "004": SHORTS_004, "005": SHORTS_005, "006": SHORTS_006,
          "007": SHORTS_007, "008": SHORTS_008}
SHORTS_EN = {"001": SHORTS_EN_001, "002": SHORTS_EN_002, "004": SHORTS_EN_004, "005": SHORTS_EN_005}


def fondo_vertical() -> Image.Image:
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        k = y / H
        d.line((0, y, W, y), fill=(int(9 + 10 * k), int(13 + 14 * k), int(19 + 26 * k)))
    return img


def texto_centrado(d, y, s, tam, color, peso="black", sombra=True, ancho_max=W - 90):
    f = fuente(peso, int(tam))
    while tam > 20 and d.textlength(s, font=f) > ancho_max:  # nunca se sale por los lados
        tam *= 0.94
        f = fuente(peso, int(tam))
    if sombra:
        d.text((W / 2 + 5, y + 6), s, font=f, fill=(0, 0, 0), anchor="mm")
    d.text((W / 2, y), s, font=f, fill=color, anchor="mm")


def subtitulos_verticales(d, grupos, t, claves):
    tam, espacio = 88, 88 * 0.32
    for i, g in enumerate(grupos):
        ini = g[0].inicio
        siguiente = grupos[i + 1][0].inicio if i + 1 < len(grupos) else g[-1].fin + 0.6
        if not (ini - 0.04 <= t < min(g[-1].fin + 0.45, siguiente)):
            continue
        f = fuente("black", tam)
        anchos = [d.textlength(p.texto, font=f) for p in g]
        total = sum(anchos) + espacio * (len(g) - 1)
        e = rebote(prog(t, ini - 0.04, 0.16))
        bw, bh = (total + 80) * (0.92 + 0.08 * e), 140 * (0.9 + 0.1 * e)
        d.rounded_rectangle((W / 2 - bw / 2, SUB_Y - bh / 2, W / 2 + bw / 2, SUB_Y + bh / 2), radius=36,
                            fill=(14, 18, 26), outline=(60, 72, 90), width=3)
        x = W / 2 - total / 2
        for p, w in zip(g, anchos):
            if t >= p.inicio - 0.02:
                golpe = 1 + 0.12 * (1 - sale(prog(t, p.inicio - 0.02, 0.2)))
                d.text((x + w / 2, SUB_Y), p.texto, font=fuente("black", int(tam * golpe)),
                       fill=S.color_de(p.texto, claves), anchor="mm")
            else:
                d.text((x + w / 2, SUB_Y), p.texto, font=f, fill=S.PENDIENTE, anchor="mm")
            x += w + espacio
        return


def preparar(nombre: str, simulado: bool, idioma: str = "es", video: str = "001"):
    cfg = dict(SHORTS[video][nombre])
    archivo, modulo = VIDEOS[video]["bloques"][cfg["bloque"]]
    E = importlib.import_module(modulo)
    guiones = RAIZ / "guiones" / VIDEOS[video]["carpeta"]
    claves, mostrar = E.CLAVES, getattr(E, "MOSTRAR", {})
    if idioma != "es":
        cfg.update(SHORTS_EN[video][nombre] if idioma == "en" else {})
        guiones = guiones / idioma
        T = importlib.import_module(VIDEOS[video]["textos"][idioma])
        LZ.TRADUCCION.update(T.TEXTOS)
        claves, mostrar = T.CLAVES[cfg["bloque"]], T.MOSTRAR
    todas = [l.strip() for l in (guiones / archivo).read_text(encoding="utf-8").splitlines() if l.strip()]
    saltar = set(cfg.get("saltar", []))      # líneas del tramo que no se dicen (rodeos)
    tramo = [n for n in range(cfg["desde"], cfg["hasta"] + 1) if n not in saltar]
    # lo que se dice, en orden; los números de línea del bloque se conservan para que las escenas encajen
    frases = ([cfg["entrada"]] if cfg["entrada"] else []) + [todas[n - 1] for n in tramo] + [cfg["salida"]]
    numeros = ([0] if cfg["entrada"] else []) + tramo + [10_000]
    if simulado:
        voz, palabras, metodo = V.simular(frases)
    else:
        perfil = cargar_perfil()
        velocidad = perfil["voz"].get(f"velocidad_{idioma}", perfil["voz"]["velocidad"])
        voz, palabras, metodo = V.sintetizar(frases, perfil["voz"][idioma], velocidad, idioma)
    for p in palabras:                       # la línea pasa a ser la del bloque
        p.linea = numeros[p.linea - 1]
        escrito = mostrar.get(p.texto.rstrip(".,;:?!")) or mostrar.get(S.normal(p.texto))
        if escrito:
            p.texto = escrito + "".join(c for c in p.texto[-2:] if c in ".,;:?!")
    ini = {n: min(q.inicio for q in palabras if q.linea == n) for n in set(numeros)}
    dur = palabras[-1].fin + 1.2
    inicio_salida = ini[10_000]

    def momento(n):                          # inicio de cualquier línea del bloque en el tiempo del Short
        if n in ini:
            return ini[n]
        return -100.0 if n < cfg["desde"] else 1e6

    previas = [e for e in E.ESCENAS if e[0] <= cfg["desde"]]
    escenas = [{"linea": previas[-1][0], "f": previas[-1][1], "fx": previas[-1][2], "ini": 0.0}]
    for linea, f, fx in E.ESCENAS:
        if cfg["desde"] < linea <= cfg["hasta"] and linea not in saltar:
            escenas.append({"linea": linea, "f": f, "fx": fx, "ini": momento(linea) - 0.12})
    for j, e in enumerate(escenas):
        e["fin"] = escenas[j + 1]["ini"] if j + 1 < len(escenas) else dur
    S.MAX_PALABRAS, S.MAX_LETRAS = 3, 17
    grupos = S.agrupar(palabras)
    return SimpleNamespace(cfg=cfg, E=E, voz=voz, palabras=palabras, metodo=metodo, dur=dur, momento=momento,
                           escenas=escenas, grupos=grupos, inicio_salida=inicio_salida, frases=frases,
                           claves=claves, idioma=idioma)


FONDO_V = None


def fotograma(T, P):
    global FONDO_V
    if FONDO_V is None:
        FONDO_V = fondo_vertical()
    k = max(i for i, e in enumerate(P.escenas) if e["ini"] <= T + 1e-9)
    e = P.escenas[k]
    t, dur = T - e["ini"], e["fin"] - e["ini"]
    if k == 0:                               # la primera escena nace ya dibujada: el fotograma 0 no puede ir vacío
        t, dur = t + ADELANTO, dur + ADELANTO
    zoom = 1 + 0.035 * (t / max(dur, 0.1)) + 0.09 * (1 - sale(prog(t, 0, 0.32)))
    L = Lienzo(zoom=zoom)
    estrellas(L, T)
    ctx = SimpleNamespace(T=T, rel=lambda n: P.momento(n) - e["ini"])
    e["f"](L, t, dur, ctx)
    escena = L.imagen().resize((W, 608), Image.LANCZOS)

    img = FONDO_V.copy()
    d = ImageDraw.Draw(img)
    salida = prog(T, P.inicio_salida - 0.2, 0.5)
    if salida > 0:                           # la escena se apaga mientras suena la frase final
        escena = Image.blend(escena, Image.new("RGB", escena.size, FONDO), 0.55 * salida)
    img.paste(escena, (0, ESCENA_Y))
    d.line((0, ESCENA_Y - 2, W, ESCENA_Y - 2), fill=mezcla(FONDO, CIAN, 0.6), width=4)
    d.line((0, ESCENA_Y + 610, W, ESCENA_Y + 610), fill=mezcla(FONDO, CIAN, 0.6), width=4)

    # gancho fijo arriba
    texto_centrado(d, 150, MARCA[P.idioma], 40, mezcla(FONDO, CIAN, 0.9), "extrabold", sombra=False)
    # entero desde el fotograma 0: es lo que se ve en el feed al decidir si quedarse (el 64 % pasaba de largo)
    g = 1 + 0.08 * (1 - sale(prog(T, 0.0, 0.35)))
    l1, l2 = P.cfg["gancho"]
    texto_centrado(d, 300, l1, 96 * g, BLANCO)
    texto_centrado(d, 420, l2, 96 * g, AMARILLO)

    subtitulos_verticales(d, P.grupos, T, P.claves)

    if salida > 0:                           # cartel final hacia el vídeo largo
        c = rebote(prog(T, P.inicio_salida + 0.1, 0.4))
        if c > 0:
            bw, bh = 940 * c, 170 * c
            d.rounded_rectangle((W / 2 - bw / 2, ESCENA_Y + 304 - bh / 2, W / 2 + bw / 2, ESCENA_Y + 304 + bh / 2),
                                radius=40, fill=AMARILLO)
            texto_centrado(d, ESCENA_Y + 304, FIN_CARTEL[P.idioma], 52 * c, FONDO, sombra=False, ancho_max=bw - 70)
    # barra de progreso fina bajo el gancho
    d.rounded_rectangle((90, 500, 90 + (W - 180) * min(1, T / P.dur), 508), radius=4, fill=mezcla(FONDO, AMARILLO, 0.8))
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", default="001", choices=sorted(SHORTS))
    ap.add_argument("--short", required=True)
    ap.add_argument("--simulado", action="store_true")
    ap.add_argument("--salida", default="out")
    ap.add_argument("--solo-fotogramas", default=None)
    ap.add_argument("--idioma", default="es", choices=["es", "en"])
    a = ap.parse_args()
    out = RAIZ / a.salida
    out.mkdir(parents=True, exist_ok=True)
    P = preparar(a.short, a.simulado, a.idioma, a.video)
    suf = "" if a.idioma == "es" else f"-{a.idioma}"

    if a.solo_fotogramas:
        for s in a.solo_fotogramas.split(","):
            fotograma(float(s), P).save(out / f"short-{a.video}{suf}-{a.short}-{float(s):06.2f}.png")
        print(json.dumps({"duracion_s": round(P.dur, 1), "escenas": [e["f"].__name__ for e in P.escenas],
                          "salida_en": round(P.inicio_salida, 1)}))
        return 0

    eventos = [(0.05, "impacto")] + [(e["ini"], e["fx"]) for e in P.escenas[1:]] + [(P.inicio_salida, "impacto")]
    mezcla_final = mezclar(P.voz, P.dur, eventos, [], con_musica=True)
    wav = out / f"short-{a.short}.wav"
    wavfile.write(wav, FS, (mezcla_final * 32767).astype(np.int16))
    video = out / f"short-{a.video}{suf}-{a.short}.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-i", str(wav), "-af", "loudnorm=I=-14:TP=-2:LRA=11",
         "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest", "-movflags", "+faststart", str(video)],
        stdin=subprocess.PIPE)
    for i in range(int(P.dur * FPS)):
        ff.stdin.write(fotograma(i / FPS, P).tobytes())
    ff.stdin.close()
    if ff.wait() != 0:
        return 1
    wav.unlink()
    qc = {"short": a.short, "duracion_s": round(float(P.dur), 2), "menos_de_60_s": bool(P.dur <= 60), "alineacion_de_palabras": P.metodo,
          "escenas": [e["f"].__name__ for e in P.escenas], "texto": P.frases}
    (out / f"control-short-{a.video}{suf}-{a.short}.json").write_text(json.dumps(qc, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(qc, ensure_ascii=False))
    if P.dur > 60:
        print(f"AVISO: el Short dura {P.dur:.1f} s; para que YouTube lo trate como Short corto conviene bajar de 60 s")
    return 0


if __name__ == "__main__":
    sys.exit(main())

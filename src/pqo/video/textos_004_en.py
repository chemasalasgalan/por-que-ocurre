"""Versión en inglés del vídeo 004: textos en pantalla, palabras resaltadas y capítulos.

La lista completa de textos sale de `producir.py --recoger-textos` y está en
`guiones/004-chupa-chups/textos-en-pantalla.json`.
"""
from __future__ import annotations

TEXTOS = {
    # --- con números -------------------------------------------------------
    "# · San Petersburgo": "# · Saint Petersburg", "#.ª generación": "generation #", "< # hora": "< # hour",
    "febrero de #": "February #", "en # años": "in # years", "más de # países": "over # countries",
    # --- sin números -------------------------------------------------------
    "Bernat hizo lo contrario": "Bernat did the opposite", "Compra por impulso": "Impulse buying",
    "El truco: dónde estaba el caramelo": "The trick: where the candy was", "España": "Spain",
    "Fue dónde colocarlo": "It was where to put it", "Italia · Países Bajos": "Italy · Netherlands",
    "Lo que resuelve un palo": "What a stick solves", "Los colores": "The colors",
    "No es quién lo dibujó": "It's not who drew it", "No fue el dibujo": "It wasn't the drawing",
    "Suscríbete": "Subscribe", "Un expositor, visto desde arriba": "A display stand, seen from above",
    "Ya existían en otros países": "They already existed elsewhere", "a la altura de sus ojos": "at their eye level",
    "a lo grande · en serie · en todas partes": "big · mass-produced · everywhere", "al alcance": "within reach",
    "al día": "a day", "al pagar": "at the till", "apodo de André Breton": "nickname by André Breton",
    "arriba": "on top", "arriba: la marca entera en cada bola": "on top: the full brand on every ball",
    "aunque no puedas leerlo": "even if you can't read it", "años cincuenta": "the 1950s", "barato": "cheap",
    "cada día": "every day", "cola": "cola", "comido en órbita": "eaten in orbit",
    "compra patentes parecidas": "buys similar patents", "con palo": "with a stick", "cómo se llama": "what it's called",
    "cómo se ve": "how it looks", "de los primeros en hacerlo con un dulce para niños":
    "one of the first to do it with a sweet for kids", "de «chupar»": "from «chupar», to suck",
    "diseño pensado para vender": "design made to sell", "donde todo el mundo lo vea": "where everyone can see it",
    "dónde está": "where it sits", "el envoltorio": "the wrapper", "el nombre": "the name", "el palo": "the stick",
    "el pintor surrealista más famoso": "the most famous surrealist painter", "en un lado": "on the side",
    "en un lado: trozos de letras": "on the side: bits of letters", "fresa": "strawberry",
    "hace de mango": "it works as a handle", "hacía falta algo mejor": "he needed something better",
    "hoy: la zona de caja": "today: the checkout area", "justo al pagar": "right at the till", "la caja": "the till",
    "la cara": "the face", "la obra de Dalí con más público": "the Dalí with the biggest audience",
    "lejos de los niños": "far from the kids", "limón": "lemon", "lo dibujó": "drawn by", "manos": "sticky",
    "menos de una hora": "less than an hour", "menta": "mint", "mermelada de manzana": "apple jam",
    "millones de euros (aprox.)": "million euros (approx.)", "naranja": "orange", "no se gasta nunca?": "never runs out?",
    "pagando…": "paying…", "palo de madera": "wooden stick", "países": "countries", "pegajosas": "hands",
    "pensado para…": "designed for…", "principios de los años sesenta": "the early sixties",
    "puntos de venta en España": "shops in Spain", "puntos de venta": "shops",
    "una peseta cada uno": "one peseta each", "la norma de los tenderos": "the shopkeepers' rule", "rojo y negro: no llamaba la atención": "red and black: it didn't stand out",
    "se pierde": "it gets lost", "se puede compartir": "you can share it",
    "se puede guardar un momento": "you can put it down for a bit", "se ve desde lejos": "visible from far away",
    "sin tiempo para pensarlo": "no time to think", "un caramelo con palo": "a lollipop",
    "una alternativa al tabaco": "an alternative to tobacco", "una bola · un palo · una flor": "a ball · a stick · a flower",
    "una estación espacial · un banquillo de fútbol": "a space station · a football bench",
    "una margarita": "a daisy", "visible": "visible", "vuelve a la boca sin tocarlo": "back in your mouth without touching it",
    "«Es redondo y dura mucho»": "«It's round and it lasts a long time»", "«ansioso de dólares»": "«greedy for dollars»",
    "¿Cuánto cobró? Nadie lo sabe": "How much was he paid? Nobody knows",
    "¿Por qué necesitaba a Dalí?": "Why did it need Dalí?", "¿Por qué necesitaba a un genio?": "Why did it need a genius?",
    "¿Por qué un imán": "Why does a magnet", "¿con tenedor?": "with a fork?", "…lo comían ellos": "…but kids ate it",
    "→ de plástico": "→ plastic", "→ una obra de Dalí": "→ a work by Dalí",
}

# Palabras resaltadas en los subtítulos, por bloque (en inglés).
CLAVES = {
    "apertura": {"logo": "amarillo", "flower": "amarillo", "yellow": "amarillo", "dali": "amarillo",
                 "choopa": "naranja", "choops": "naranja", "million": "amarillo", "sticky": "naranja",
                 "genius": "cian", "lollipop": "naranja"},
    "b1": {"sticky": "naranja", "stick": "amarillo", "fork": "cian", "kids": "cian", "1958": "amarillo",
           "gol": "cian", "peseta": "naranja", "handle": "amarillo", "scale": "amarillo"},
    "b2": {"radio": "cian", "choopa": "naranja", "choops": "naranja", "chupar": "naranja", "round": "amarillo",
           "register": "amarillo", "checkout": "amarillo", "kids": "cian", "child's": "cian", "impulse": "amarillo",
           "wrapper": "amarillo", "five": "amarillo", "1967": "amarillo"},
    "b3": {"dali": "amarillo", "1969": "amarillo", "daisy": "amarillo", "top": "amarillo", "yellow": "amarillo",
           "red": "naranja", "dollars": "cian", "flower": "amarillo", "fortune": "cian", "sell": "naranja"},
    "b4": {"countries": "amarillo", "space": "cian", "mir": "cian", "orbit": "cian", "football": "naranja",
           "heart": "naranja", "tobacco": "naranja", "cigarette": "naranja", "1995": "amarillo", "1990": "amarillo",
           "xavier": "amarillo", "smint": "cian"},
    "b5": {"2006": "amarillo", "million": "amarillo", "dali": "amarillo", "stick": "amarillo", "radio": "cian",
           "register": "amarillo", "flower": "amarillo", "yellow": "amarillo", "magnet": "cian",
           "subscribe": "naranja", "mentos": "cian"},
}

# Palabras que se le dictan a la voz con otra grafía.
MOSTRAR = {"choopa": "Chupa", "choops": "Chups", "granha": "Granja", "sesroveeres": "Sesrovires",
           "kroyf": "Cruyff", "dali": "Dalí"}

CAPITULOS = {"apertura": "A Dalí logo by the supermarket checkout", "b1": "Sticky hands and a stick",
             "b2": "A radio name and the checkout trick", "b3": "Dalí and where to put the logo",
             "b4": "From space to Barcelona's bench", "b5": "Why a lollipop needed Dalí"}

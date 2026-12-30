"""Registro de vídeos: carpeta del guion, bloques en orden, módulos de escenas y capítulos.

Cada vídeo nuevo se añade aquí; las herramientas (producir, unir, shorts) y los
flujos de trabajo leen de este registro, así que no hay que tocarlas.
"""
from __future__ import annotations

VIDEOS = {
    "001": {
        "carpeta": "001-tierra-gira",
        "bloques": {"apertura": ("apertura.txt", "pqo.video.escenas_001"),
                    "b1": ("b1.txt", "pqo.video.escenas_001_b1"),
                    "b2": ("b2.txt", "pqo.video.escenas_001_b2"),
                    "b3": ("b3.txt", "pqo.video.escenas_001_b3"),
                    "b4": ("b4.txt", "pqo.video.escenas_001_b4"),
                    "b5": ("b5.txt", "pqo.video.escenas_001_b5")},
        "capitulos": {"apertura": "1.600 km/h y no notas nada", "b1": "El argumento de la torre y el barco de Galileo",
                      "b2": "La inercia", "b3": "Lo que sí sientes: la aceleración",
                      "b4": "Pesas menos en el ecuador y el péndulo de Foucault",
                      "b5": "Huracanes, cohetes y a qué velocidad vamos de verdad"},
        "textos": {"en": "pqo.video.textos_en"},
        "miniatura": "recursos/miniaturas/001-principal.jpg",
    },
    "002": {
        "carpeta": "002-imanes",
        "bloques": {b: (f"{b}.txt", f"pqo.video.escenas_002_{b}")
                    for b in ("apertura", "b1", "b2", "b3", "b4", "b5", "b6")},
        "capitulos": {"apertura": "Un imán que no se cansa", "b1": "Fuerza no es lo mismo que energía",
                      "b2": "El electrón, el imán más pequeño", "b3": "La rana que flota",
                      "b4": "Lo que sí acaba con un imán", "b5": "De la brújula china a Ørsted",
                      "b6": "La Tierra, el imán que necesita un motor"},
        "textos": {"en": "pqo.video.textos_002_en"},
        "miniatura": "recursos/miniaturas/002-principal.jpg",
    },
    "004": {
        "carpeta": "004-chupa-chups",
        "bloques": {b: (f"{b}.txt", f"pqo.video.escenas_004_{b}")
                    for b in ("apertura", "b1", "b2", "b3", "b4", "b5")},
        "capitulos": {"apertura": "Un logotipo de Dalí en la caja del súper", "b1": "Manos pegajosas y un palo",
                      "b2": "Un nombre de radio y el truco de la caja", "b3": "Dalí y dónde poner el logotipo",
                      "b4": "Del espacio al banquillo del Barça", "b5": "Por qué un caramelo necesitaba a Dalí"},
        "textos": {"en": "pqo.video.textos_004_en"},
        "miniatura": "recursos/miniaturas/004-principal.jpg",
    },
    "005": {
        "carpeta": "005-todo-a-un-euro",
        "bloques": {b: (f"{b}.txt", f"pqo.video.escenas_005_{b}")
                    for b in ("apertura", "b1", "b2", "b3", "b4", "b5")},
        "capitulos": {"apertura": "18 céntimos de cada dólar", "b1": "Todo a 100 yenes por culpa de las etiquetas",
                      "b2": "La cuenta al revés", "b3": "Lo que te trae y lo que paga las facturas",
                      "b4": "«Total, es solo un euro»", "b5": "La inflación contra el precio único"},
        "textos": {"en": "pqo.video.textos_005_en"},
        "miniatura": "recursos/miniaturas/005-principal.jpg",
    },
    "006": {
        "carpeta": "006-tierra-se-para",
        "bloques": {b: (f"{b}.txt", f"pqo.video.escenas_006_{b}") for b in ("apertura", "b1", "b2", "b3")},
        "capitulos": {"apertura": "La Tierra se para. Tú no", "b1": "El frenazo: el viento y el mar",
                      "b2": "Si frena despacio: el continente que sale del mar", "b3": "Un día que dura un año"},
        "miniatura": "recursos/miniaturas/006-principal.jpg",
    },
    "007": {
        "carpeta": "007-blockbuster",
        "bloques": {b: (f"{b}.txt", f"pqo.video.escenas_007_{b}") for b in ("apertura", "b1", "b2", "b3")},
        "capitulos": {"apertura": "50 millones y un no", "b1": "Por qué decir que no tenía sentido",
                      "b2": "Blockbuster encuentra la forma de competir", "b3": "El frenazo de 2007"},
        "miniatura": "recursos/miniaturas/007-principal.jpg",
    },
    "008": {
        "carpeta": "008-burj-khalifa",
        "bloques": {b: (f"{b}.txt", f"pqo.video.escenas_008_{b}") for b in ("apertura", "b1", "b2", "b3")},
        "capitulos": {"apertura": "Una torre que se mueve", "b1": "El truco del columpio",
                      "b2": "Tres maneras de confundir al viento", "b3": "Por qué creció 300 metros más"},
        "miniatura": "recursos/miniaturas/008-principal.jpg",
    },
    "009": {
        "carpeta": "009-orcas-higado",
        "bloques": {b: (f"{b}.txt", f"pqo.video.escenas_009_{b}") for b in ("apertura", "b1", "b2", "b3", "b4")},
        "capitulos": {"apertura": "Un tiburón blanco al que le falta una cosa", "b1": "El crimen: dos orcas con la aleta caída",
                      "b2": "El botín: por qué el hígado", "b3": "El golpe: así se lo quitan",
                      "b4": "La huida: 17 tiburones en menos de ocho horas"},
        "blender": "orcas3d",
        "miniatura": "recursos/miniaturas/009-principal.jpg",
    },
}


def video(clave: str) -> dict:
    return VIDEOS[clave]


def orden(clave: str) -> list[str]:
    return list(VIDEOS[clave]["bloques"])

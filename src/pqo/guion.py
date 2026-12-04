"""Lectura de un guion: cabecera, título y texto que se narra."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml


@dataclass
class Guion:
    titulo: str
    serie: str
    estado: str
    narracion: str  # solo lo que se locuta: sin cabecera ni títulos de sección


def leer_guion(ruta: Path | str) -> Guion:
    texto = Path(ruta).read_text(encoding="utf-8")
    if not texto.startswith("---"):
        raise ValueError(f"{ruta}: falta la cabecera")
    _, cabecera, cuerpo = texto.split("---", 2)
    datos = yaml.safe_load(cabecera)
    lineas = [l for l in cuerpo.splitlines() if not l.startswith("#")]
    return Guion(
        titulo=datos["titulo"],
        serie=datos.get("serie", ""),
        estado=datos.get("estado", "borrador"),
        narracion="\n".join(lineas).strip(),
    )

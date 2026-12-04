"""Controles automáticos previos a la aprobación humana.

Un vídeo que falla un control no llega al paquete semanal.
Aquí viven los controles que no necesitan ningún modelo ni API:
longitud del guion y honestidad formal del título.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field


@dataclass
class Resultado:
    ok: bool
    problemas: list[str] = field(default_factory=list)


def contar_palabras(guion: str) -> int:
    return len(re.findall(r"\w+", guion, flags=re.UNICODE))


def duracion_estimada_min(guion: str, palabras_por_minuto: int) -> float:
    return contar_palabras(guion) / palabras_por_minuto


def comprobar_guion(guion: str, perfil: dict) -> Resultado:
    v = perfil["video"]
    minutos = duracion_estimada_min(guion, v["palabras_por_minuto"])
    problemas = []
    if minutos < v["duracion_min"]:
        problemas.append(
            f"Guion corto: {minutos:.1f} min estimados, mínimo {v['duracion_min']}."
        )
    if minutos > v["duracion_max"]:
        problemas.append(
            f"Guion largo: {minutos:.1f} min estimados, máximo {v['duracion_max']}."
        )
    return Resultado(ok=not problemas, problemas=problemas)


def comprobar_titulo(titulo: str, perfil: dict) -> Resultado:
    t = perfil["titulo"]
    problemas = []
    if len(titulo) > t["max_caracteres"]:
        problemas.append(f"Título de {len(titulo)} caracteres, máximo {t['max_caracteres']}.")
    minusculas = titulo.lower()
    for expresion in t["expresiones_vetadas"]:
        if expresion.lower() in minusculas:
            problemas.append(f"Expresión vetada en el título: «{expresion}».")
    gritos = [p for p in re.findall(r"\w+", titulo, flags=re.UNICODE) if len(p) > 3 and p.isupper()]
    if len(gritos) > t["max_palabras_en_mayusculas"]:
        problemas.append(f"Palabras en mayúsculas: {', '.join(gritos)}.")
    return Resultado(ok=not problemas, problemas=problemas)

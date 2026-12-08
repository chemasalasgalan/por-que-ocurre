"""Pasa los controles automáticos a todos los guiones del repositorio.

Uso: python herramientas/comprobar_guiones.py
Sale con código 1 si algún guion falla.
"""
from __future__ import annotations

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from pqo.checks import comprobar_guion, comprobar_titulo, duracion_estimada_min  # noqa: E402
from pqo.config import cargar_perfil  # noqa: E402
from pqo.guion import leer_guion  # noqa: E402


def main() -> int:
    perfil = cargar_perfil()
    fallos = 0
    for ruta in sorted((RAIZ / "guiones").glob("*/guion.md")):
        guion = leer_guion(ruta)
        minutos = duracion_estimada_min(guion.narracion, perfil["video"]["palabras_por_minuto"])
        problemas = (
            comprobar_guion(guion.narracion, perfil).problemas
            + comprobar_titulo(guion.titulo, perfil).problemas
        )
        # Un guion aparcado (el 003 pasó al final de la cola) avisa pero no tumba el CI.
        aparcado = guion.estado == "aparcado"
        estado = ("AVISO (aparcado)" if aparcado else "FALLA") if problemas else "pasa"
        print(f"{ruta.parent.name}: {estado} ({minutos:.1f} min) «{guion.titulo}»")
        for problema in problemas:
            print(f"  - {problema}")
        fallos += bool(problemas) and not aparcado
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())

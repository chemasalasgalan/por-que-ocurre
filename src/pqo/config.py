"""Carga del perfil del canal."""
from __future__ import annotations

from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parents[2]
PERFIL_POR_DEFECTO = RAIZ / "config" / "channel.yaml"


def cargar_perfil(ruta: Path | str = PERFIL_POR_DEFECTO) -> dict:
    with open(ruta, encoding="utf-8") as f:
        return yaml.safe_load(f)

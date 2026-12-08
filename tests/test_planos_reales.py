"""Ningún plano real empieza dentro de la cartela inicial de su fuente (p. ej. el logotipo de USDA)."""
import importlib
import json
import pkgutil
from pathlib import Path

import pqo.video as paquete

RAIZ = Path(__file__).resolve().parents[1]


def _limites():
    datos = json.loads((RAIZ / "recursos/planos/fuentes.json").read_text(encoding="utf-8"))
    planos = datos if isinstance(datos, list) else datos.get("planos", list(datos.values()))
    return {p["archivo"]: p["no_usar_antes_de"] for p in planos if isinstance(p, dict) and "no_usar_antes_de" in p}


def test_los_planos_reales_no_empiezan_en_la_cartela():
    limites = _limites()
    assert limites, "fuentes.json debería marcar al menos una fuente con cartela inicial"
    for m in pkgutil.iter_modules(paquete.__path__):
        if not m.name.startswith("escenas_"):
            continue
        for p in getattr(importlib.import_module(f"pqo.video.{m.name}"), "PLANOS_REALES", []):
            minimo = limites.get(p["archivo"])
            if minimo is not None:
                assert p.get("desde", 0) >= minimo, f"{m.name}: {p['archivo']} empieza en {p.get('desde', 0)} s (mínimo {minimo})"

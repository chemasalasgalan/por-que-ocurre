"""Los vídeos largos en 3D: escenas y planos de Blender que cuadran con el guion, y rótulos que se dibujan."""
import ast
import importlib
import json
import subprocess
import sys
from pathlib import Path

from pqo.video.videos import VIDEOS

RAIZ = Path(__file__).resolve().parents[1]


def _modulo_blender(nombre):
    """Funciones y claves de PLANOS del módulo, sin importarlo (bpy solo está en los servidores de render)."""
    a = ast.parse((RAIZ / "herramientas" / "blender" / f"{nombre}.py").read_text(encoding="utf-8"))
    funciones, planos = set(), {}
    for n in a.body:
        if isinstance(n, ast.FunctionDef):
            funciones.add(n.name)
        elif isinstance(n, ast.Assign):
            d = n.targets[0]
            if isinstance(d, ast.Name):
                funciones.add(d.id)
            elif isinstance(d, ast.Subscript):
                planos[ast.literal_eval(d.slice)] = [ast.literal_eval(e.elts[0]) for e in n.value.elts]
    return funciones, planos


def test_cada_escena_3d_existe_y_sus_planos_caen_en_sus_lineas():
    for v in VIDEOS.values():
        if "blender" not in v:
            continue
        funciones, planos = _modulo_blender(v["blender"])
        for bloque, (archivo, modulo) in v["bloques"].items():
            n = len([l for l in (RAIZ / "guiones" / v["carpeta"] / archivo).read_text(encoding="utf-8").splitlines() if l.strip()])
            E = importlib.import_module(modulo).ESCENAS
            for (l, f, _), sig in zip(E, [e[0] for e in E[1:]] + [n + 1]):
                nombre = getattr(f, "nombre3d", None)
                if nombre:
                    assert nombre in funciones and nombre in planos, (bloque, nombre)
                    assert all(l <= p < sig for p in planos[nombre]), (bloque, nombre, l, sig, planos[nombre])
                    faltan = set(range(l, sig)) - set(planos[nombre])
                    assert not faltan, (bloque, nombre, "líneas sin plano propio", faltan)


def test_tiempos_para_blender(tmp_path):
    subprocess.run([sys.executable, str(RAIZ / "herramientas" / "producir.py"), "--video", "009", "--bloque", "apertura", "--simulado",
                    "--guardar", str(tmp_path), "--salida", str(tmp_path / "out")], check=True)
    d = json.loads((tmp_path / "tiempos-apertura.json").read_text(encoding="utf-8"))
    assert d["escenas"][0]["nombre3d"] == "ap_playa" and d["escenas"][0]["rel"]["1"] >= 0
    assert abs(d["escenas"][-1]["fin"] - d["dur"]) < 0.01


def test_fotogramas_hechos_no_cuenta_los_cortados(tmp_path):
    import importlib.util
    import pathlib

    from PIL import Image
    ruta = pathlib.Path(__file__).parent.parent / "herramientas" / "fotogramas_hechos.py"
    spec = importlib.util.spec_from_file_location("fotogramas_hechos", ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    Image.effect_noise((320, 180), 90).convert("RGB").save(tmp_path / "b1-00001.jpg")
    bueno = (tmp_path / "b1-00001.jpg").read_bytes()
    (tmp_path / "b1-00002.jpg").write_bytes(bueno[:len(bueno) // 2])
    assert m.enteros(tmp_path) == ["b1-00001.jpg"]

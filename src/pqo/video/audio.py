"""Música y efectos generados por código: no hay nada que licenciar.

Todo el sonido que no es la voz se sintetiza aquí con numpy, así que el canal
es titular de la música y de los efectos de sus vídeos.
"""
from __future__ import annotations

import numpy as np
from scipy.signal import butter, sosfilt

FS = 48000


def _env(n, ataque, caida):
    e = np.ones(n)
    a, c = min(n, int(ataque * FS)), min(n, int(caida * FS))
    if a:
        e[:a] = np.linspace(0, 1, a)
    if c:
        e[-c:] *= np.linspace(1, 0, c)
    return e


def _pasa(x, lo=None, hi=None):
    if lo and hi:
        sos = butter(2, [lo, hi], btype="band", fs=FS, output="sos")
    elif hi:
        sos = butter(2, hi, btype="low", fs=FS, output="sos")
    else:
        sos = butter(2, lo, btype="high", fs=FS, output="sos")
    return sosfilt(sos, x)


def musica(dur: float, semilla: int = 1, pulso_desde: float = 8.0) -> np.ndarray:
    """Colchón ambiental lento en La menor con un pulso suave."""
    rng = np.random.default_rng(semilla)
    n = int(dur * FS)
    t = np.arange(n) / FS
    acordes = [(110.0, 164.81, 220.0, 261.63, 329.63),   # La menor
               (87.31, 174.61, 220.0, 261.63, 349.23),   # Fa mayor
               (130.81, 196.0, 261.63, 329.63, 392.0),   # Do mayor
               (98.0, 196.0, 246.94, 293.66, 392.0)]     # Sol mayor
    compas = 8.0
    out = np.zeros(n)
    for k in range(int(dur / compas) + 1):
        a, b = int(k * compas * FS), min(n, int((k + 1) * compas * FS) + int(1.5 * FS))
        if a >= n:
            break
        tt = t[a:b] - t[a]
        nota = np.zeros(b - a)
        for f in acordes[k % 4]:
            for des in (-0.3, 0.3):
                fase = rng.uniform(0, 2 * np.pi)
                nota += np.sin(2 * np.pi * (f + des) * tt + fase) + 0.25 * np.sin(2 * np.pi * 2 * (f + des) * tt + fase)
        nota *= _env(b - a, 2.0, 1.5) / 10
        out[a:b] += nota
    out = _pasa(out, hi=1800)
    # pulso grave muy discreto, a 60 por minuto
    pulso = np.zeros(n)
    golpe_t = np.arange(int(0.35 * FS)) / FS
    golpe = np.sin(2 * np.pi * (55 + 30 * np.exp(-golpe_t * 30)) * golpe_t) * np.exp(-golpe_t * 9)
    for s in np.arange(pulso_desde, dur - 1, 1.0):
        i = int(s * FS)
        pulso[i:i + len(golpe)] += golpe[: n - i] * (0.5 if int(s) % 2 else 0.3)
    return out + 0.22 * pulso


def barrido(dur=0.38):
    """Ráfaga de aire para las transiciones."""
    n = int(dur * FS)
    ruido = np.random.default_rng(7).normal(0, 1, n)
    a = _pasa(ruido, 500, 2500) * np.linspace(0.2, 1, n) ** 2
    b = _pasa(ruido, 1500, 6000) * np.linspace(0, 1, n) ** 3
    return (a + b) * _env(n, 0.02, 0.12) * 0.5


def impacto(dur=0.9):
    """Golpe grave para los momentos de énfasis."""
    t = np.arange(int(dur * FS)) / FS
    cuerpo = np.sin(2 * np.pi * (48 + 60 * np.exp(-t * 18)) * t) * np.exp(-t * 4.5)
    chasquido = _pasa(np.random.default_rng(3).normal(0, 1, len(t)), 1500, 7000) * np.exp(-t * 60) * 0.35
    return cuerpo + chasquido


def toque(frec=1320.0, dur=0.16):
    """Clic agudo y corto para elementos que aparecen en lista."""
    t = np.arange(int(dur * FS)) / FS
    return (np.sin(2 * np.pi * frec * t) + 0.4 * np.sin(2 * np.pi * frec * 2 * t)) * np.exp(-t * 28) * 0.5


def silbido(dur=0.45):
    """Silbido descendente, para el momento cómico."""
    t = np.arange(int(dur * FS)) / FS
    f = 950 * (0.42 / 0.95) ** (t / dur) * 1.0 + 0
    fase = 2 * np.pi * np.cumsum(f) / FS
    return np.sin(fase) * _env(len(t), 0.02, 0.1) * 0.35


TRAMO = 96.0  # tres vueltas completas a los cuatro acordes


def musica_larga(dur: float) -> np.ndarray:
    """La misma música, sin cortes, para un vídeo entero. Se genera por tramos para no agotar la memoria."""
    n = int(dur * FS)
    out = np.zeros(n, dtype=np.float32)
    k = 0
    while k * TRAMO < dur:
        a = int(k * TRAMO * FS)
        largo = min(TRAMO + 1.5, dur - k * TRAMO)
        trozo = musica(largo, semilla=k + 1, pulso_desde=8.0 if k == 0 else 0.0).astype(np.float32)
        out[a:a + len(trozo)] += trozo[: n - a]
        k += 1
    return out


def poner_musica(pista: np.ndarray, silencios: list[tuple[float, float]]) -> np.ndarray:
    """Añade una sola música continua a la pista de voz y efectos de todo el vídeo."""
    v = pista.astype(np.float32)
    n = len(v)
    m = musica_larga(n / FS)
    if len(m) != n:  # el redondeo de la duración puede dejar una muestra de más o de menos
        m = np.pad(m, (0, max(0, n - len(m))))[:n]
    borde_a, borde_c = int(1.5 * FS), int(3.0 * FS)
    m[:borde_a] *= np.linspace(0, 1, borde_a, dtype=np.float32)
    m[-borde_c:] *= np.linspace(1, 0, borde_c, dtype=np.float32)
    ventana = int(0.25 * FS)
    suma = np.cumsum(np.abs(v), dtype=np.float64)
    nivel = np.empty(n, dtype=np.float32)
    nivel[ventana:] = (suma[ventana:] - suma[:-ventana]) / ventana
    nivel[:ventana] = nivel[ventana]
    hay_voz = np.clip(nivel / (np.percentile(nivel[:: FS // 10], 99) * 0.08 + 1e-9), 0, 1)
    ganancia = 0.42 - 0.26 * hay_voz
    rampa = int(0.12 * FS)
    for a, b in silencios:
        i, j = int(a * FS), min(n, int(b * FS))
        ganancia[i:j] = 0.0
        ganancia[max(0, i - rampa):i] *= np.linspace(1, 0, min(rampa, i), dtype=np.float32)
        ganancia[j:j + rampa] *= np.linspace(0, 1, len(ganancia[j:j + rampa]), dtype=np.float32)
    mezcla = v / (np.abs(v).max() + 1e-9) * 0.85 + m * ganancia * 0.5
    return np.tanh(mezcla * 1.1) / 1.1


def mezclar(voz: np.ndarray, dur: float, eventos: list[tuple[float, str]], silencios: list[tuple[float, float]],
            con_musica: bool = True):
    """Devuelve la mezcla final en estéreo. `voz` ya viene a 48 kHz."""
    n = int(dur * FS)
    v = np.zeros(n)
    v[: min(n, len(voz))] = voz[:n]
    m = musica(dur) * _env(n, 1.5, 2.5) if con_musica else np.zeros(n)
    # la música baja cuando hay voz: se mide la voz y se suaviza
    nivel = np.abs(v)
    ventana = int(0.25 * FS)
    nivel = np.convolve(nivel, np.ones(ventana) / ventana, mode="same")
    hay_voz = np.clip(nivel / (nivel.max() * 0.08 + 1e-9), 0, 1)
    ganancia = 0.42 - 0.26 * hay_voz
    for a, b in silencios:  # silencios estratégicos: la música se retira
        i, j = int(a * FS), min(n, int(b * FS))
        rampa = int(0.12 * FS)
        ganancia[i:j] = 0.0
        r = max(0, min(rampa, i))              # un silencio en la primera línea no tiene sitio para la rampa
        ganancia[max(0, i) - r:max(0, i)] *= np.linspace(1, 0, r)
        ganancia[j:j + rampa] *= np.linspace(0, 1, len(ganancia[j:j + rampa]))
    fx = np.zeros(n)
    banco = {"barrido": (barrido(), 0.5), "impacto": (impacto(), 0.8), "toque": (toque(), 0.35),
             "toque2": (toque(1760.0), 0.35), "silbido": (silbido(), 0.6)}
    for cuando, nombre in eventos:
        s, g = banco[nombre]
        i = int(max(0, cuando) * FS)
        if i < n:
            fx[i:i + len(s)] += s[: n - i] * g
    pico_voz = np.abs(v).max() + 1e-9
    mezcla = v / pico_voz * 0.85 + m * ganancia * 0.5 + fx * 0.3
    mezcla = np.tanh(mezcla * 1.1) / 1.1  # limitador suave
    return np.stack([mezcla, mezcla], axis=1)

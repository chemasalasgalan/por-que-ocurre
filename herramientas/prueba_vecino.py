"""Lee un bloque de guion con la voz del canal y deja el WAV y los tiempos, para oírla en un texto largo."""
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))
from pqo.video import voz as V  # noqa: E402
from pqo.video.audio import FS  # noqa: E402

lineas = [x.strip() for x in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if x.strip()]
voz, palabras, metodo = V.sintetizar(lineas, "vecino", 1.0, "es")
wavfile.write(sys.argv[2], FS, (np.clip(voz, -1, 1) * 32767).astype(np.int16))
print(f"TOTAL {len(voz) / FS:.1f} s, {len(palabras) / (len(voz) / FS) * 60:.0f} ppm, {metodo}")

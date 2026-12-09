---
paths:
  - "src/pqo/video/**"
  - "herramientas/producir.py"
  - "herramientas/shorts.py"
  - "herramientas/planos.py"
  - "recursos/planos/**"
---

# Escenas, textos en pantalla y planos reales

- **Ritmo:** ninguna escena de más de 25 segundos sin un cambio de plano; cambios visuales cada 2–5 s cuando encaje.
- **Radios:** `circulo` ignora los menores de 0,5 para que nada dibuje con radio negativo (una prueba lo vigila).
- **Cajas de texto:** mantén los anchos calculados con `ancho_texto`. Los textos traducidos suelen ser más largos: antes de renderizar otro idioma, revisa una hoja de fotogramas simulados.
- **Textos en inglés** (`textos_NNN_en.py`): cifras con formato inglés y nombres bien escritos con `MOSTRAR`.
- **Subtítulos cinéticos** multicolor (amarillo, blanco, cian y naranja), más el archivo SRT/VTT.
- **Planos reales:** de 3 a 4 por vídeo, uno de ellos en el gancho, de fuentes libres con uso comercial (Wikimedia Commons, NASA en dominio público o CC BY) y sin personas reconocibles. Cada plano lleva `credito` y `credito_en` (`producir.py` usa el del idioma) y su crédito va también en la descripción. Al elegirlo, mira sus primeros fotogramas y anota `no_usar_antes_de` en `recursos/planos/fuentes.json` si empieza con cartelas o logotipos (un test lo vigila).

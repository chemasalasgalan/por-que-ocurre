---
name: video-nuevo
description: Produce un vídeo nuevo de Por Qué Ocurre y su versión de Why It Happens, del guion a los Shorts. Úsala cuando toque el siguiente tema del Banco de temas o Chema pida un vídeo nuevo.
---

# Vídeo nuevo

1. **Tema:** el siguiente del «Banco de temas» del Manual YouTube (plan maestro), respetando la rotación (ciencia, megaconstrucción, marca, animal). Debe haber siempre 3 guiones por delante, que Chema aprueba en un lote semanal.
2. **Guion:** crea `guiones/NNN-tema/` con el guion por bloques (`apertura.txt`, `b1.txt`…), `afirmaciones.md`, `decisiones.md`, `publicacion.txt` y `textos-en-pantalla.json`. Lo más interesante, al principio.
3. **Escenas:** añade el vídeo a `VIDEOS` en `src/pqo/video/videos.py` y escribe sus escenas en `escenas_NNN_*.py`.
4. **Planos reales:** lanza el flujo **Planos reales**, revisa la hoja de contactos y anota cada plano en `recursos/planos/fuentes.json` con su crédito en los dos idiomas.
5. **Inglés:** crea `guiones/NNN-tema/en/` y `textos_NNN_en.py`, adaptados.
6. **Pruebas:** `pytest -q` (recuento de líneas, textos traducidos, formato de las cifras y planos reales). Quédate con los fallos y el resumen final.
7. **Montaje:** lanza **Montaje completo** con `video=NNN` y el idioma; después **Shorts**, 4 por idioma, cada uno con su propio gancho. Los resultados salen en la rama `entregas`.
8. **Miniaturas:** prepara los prompts para que Chema genere en ChatGPT tres variantes en el estilo de la miniatura del 001. Las versiones en inglés las hace Claude, retocando las suyas.
9. **Verificador:** pasa el agente verificador de jas-tech (fuentes de `afirmaciones.md`, créditos de los planos reales y políticas de YouTube). Con «no listo», no se sube. Nada se publica sin el sí de Chema.
10. **Programar:** al programar el vídeo, carga las tres miniaturas en «Solo miniatura» para la prueba A/B. Después del estreno, sigue la skill `estreno-youtube` de jas-tech.

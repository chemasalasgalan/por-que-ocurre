# CLAUDE.md: Por Qué Ocurre / Why It Happens

Este repositorio produce los vídeos de **Por Qué Ocurre** (español) y **Why It Happens** (inglés). Pertenece al **Proyecto 1** (canales de YouTube y redes sociales) de la cartera JAS Tech. Lee esto y `docs/ESTADO.md` antes de tocar nada.

## Objetivo y reglas de negocio

- **Monetizar es lo principal.** Cada vídeo tiene que ser mejor que el anterior en gancho, retención y empaquetado.
- **Idioma:** se escribe al dueño (Chema) siempre en español.
- **Aprobación del dueño:** nada se publica en YouTube sin su aprobación expresa. Tampoco gastos, suscripciones ni cuentas nuevas.
- **Sin contenido en masa ni copiado:** guion propio en cada vídeo y fuentes para cada dato. La IA realista se declara; nuestra animación no es realista.

## Cerebro compartido: leer antes de trabajar

En el plan maestro, https://claude.ai/artifact/8B8dh2M8d2WeGaFGgciyHj, se leen con las herramientas de documentos:

- **Pestaña «Manual YouTube»:** contiene las reglas de producción, los umbrales de métricas y el **Banco de temas**. Es la cola de vídeos 003–020 con el formato «¿Por qué…?», en rotación de ciencia, megaconstrucción, marca y animal.
- **Apartados «Aprendizajes» y «Radar de monetización»** de la pestaña principal.

Al terminar una sesión, apunta lo aprendido en «Aprendido con datos propios», dentro del Manual YouTube.

## Cómo está hecho

- **`src/pqo/video/videos.py`:** es el registro de vídeos (carpeta, bloques, módulos de escenas, capítulos, textos en inglés y miniatura). Las herramientas y los flujos leen de aquí.
- **`src/pqo/video/escenas_NNN_*.py`:** escenas dibujadas con `lienzo.py` (PIL). Las demás piezas son:
  - `voz.py`: Kokoro, más Whisper para alinear las palabras.
  - `subtitulos.py`: subtítulos cinéticos.
  - `audio.py`: música y efectos.
- **`guiones/NNN-tema/`:**
  - Guion por bloques (`apertura.txt`, `b1.txt`…).
  - `afirmaciones.md`: cada dato con su fuente.
  - `decisiones.md`.
  - `publicacion.txt`: título, descripción y etiquetas.
  - `textos-en-pantalla.json`.
  - La carpeta `en/` con la versión inglesa.
- **`src/pqo/video/textos_NNN_en.py`:** traducción de los textos en pantalla. Las cifras llevan formato inglés y `MOSTRAR` guarda los nombres bien escritos.
- **Flujos de GitHub Actions** (todos con `workflow_dispatch`):
  - **Producir vídeo:** un bloque.
  - **Montaje completo:** todos los bloques en paralelo y la unión, en unos 55 minutos.
  - **Shorts.**
  - **Planos reales:** descarga de Wikimedia Commons con una hoja de contactos.
  - **Prueba de voz.**
  - **Prueba de entorno.**
- **Entregas:** la descarga de artefactos está bloqueada por el proxy, así que los resultados se publican en la rama `entregas`.

## Vídeo nuevo: lista de pasos

1. Coge el siguiente tema del Banco de temas y crea `guiones/NNN-tema/` con guion, `afirmaciones.md` y `publicacion.txt`.
2. Añade el vídeo a `VIDEOS`, en `videos.py`, y escribe sus escenas en `escenas_NNN_*.py`.
3. Para la versión inglesa, crea `en/` y `textos_NNN_en.py`. Debe estar adaptada, no traducida palabra por palabra.
4. Ejecuta `pytest -q`. Los tests comprueban el recuento de líneas, que todos los textos estén traducidos y el formato de las cifras.
5. Lanza **Montaje completo** con `video=NNN` y el idioma. Después lanza **Shorts**, que son 4 por idioma.
6. Antes de subir nada a YouTube, pasa el agente **verificador** de jas-tech (fuentes de `afirmaciones.md`, créditos de los planos reales, políticas de YouTube) y no subas si su veredicto es «no listo».

## Reglas de producción aprendidas

- **Gancho:** en los primeros 3–5 segundos, y que cumpla la promesa de la miniatura.
- **Escenas:** ninguna de más de 25 segundos sin un cambio de plano.
- **Planos reales:** de 3 a 4 por vídeo, de Wikimedia Commons (NASA en dominio público o CC BY), con crédito en pantalla y en la descripción.
- **Nombres extranjeros:** en el texto de la voz se escriben como suenan; en pantalla, bien escritos (con `MOSTRAR`).
- **Radios:** `circulo` ignora los menores de 0,5 para que nada dibuje con radio negativo. Mantén los anchos de caja calculados con `ancho_texto`.
- **Afirmaciones:** «Verificado» solo si la fuente se ha abierto y dice eso mismo. Si las fuentes discrepan, se usa una fórmula que valga para todas. Nada de «el primero» o «ninguno» sin una fuente sólida.
- **Créditos de planos reales:** cada plano lleva `credito` y `credito_en`; `producir.py` usa el del idioma.
- **Shorts:** se enlazan al vídeo largo con «Vídeo relacionado» solo cuando el largo ya es público.

## Coordinación con el chat 0

- **Discrepar con criterio (orden de Chema, 8 dic 2026):** cuando Chema proponga una idea y no sea la más adecuada o haya una mejor, dilo antes de ejecutarla: el motivo, con datos si los hay, y de una a tres alternativas con una recomendación clara. Si después de oírlo mantiene su idea, se hace la suya y se apunta en `docs/DECISIONES.md`.
- **Buzón de órdenes:** `docs/ORDENES.md`. Léelo al empezar, antes de cada paso largo y cada vez que Chema escribe; las órdenes «Pendiente» van por prioridad. Marca el estado y responde en la tabla.
- **Ahora mismo:** al empezar un bloque de trabajo, escribe en la sección «Ahora mismo» de `docs/ESTADO.md` qué haces y desde cuándo, e intégralo en `main`; vacíala al terminar. Es lo que mira el chat 0 para no pisarte.
- **Al cerrar:** `docs/ESTADO.md`, `docs/DECISIONES.md` y `docs/ERRORES.md` al día, y lo aprendido en el manual de la línea del plan maestro.

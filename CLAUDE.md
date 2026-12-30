# CLAUDE.md: Por Qué Ocurre / Why It Happens

Este repositorio produce los vídeos de **Por Qué Ocurre** (español) y **Why It Happens** (inglés). Pertenece al **Proyecto 1** (canales de YouTube y redes sociales) de la cartera JAS Tech. Lee esto y `docs/ESTADO.md` antes de tocar nada.

## La Bufanda Cuenta (canal nuevo, 19 dic 2026)

Tercer canal del Proyecto 1: historias reales contadas con un monigote propio cuyo sello es una bufanda roja enorme (cuello de dos vueltas, rayas crema, flecos y cola larga que ondea); la bufanda, las gafas y la cartera no cambian nunca. El personaje está en `src/pqo/monigote/personaje.py` y el banco y los guiones en `guiones-monigote/BANCO.md`. Inglés como idioma principal en **Scarf Tales** (@ScarfTales, el antiguo Why It Happens, reconvertido el 22 dic 2026) y versión española (La Bufanda Cuenta, @LaBufandaCuenta, creado el 30 dic 2026; voz «veterano»). Público de 13 años en adelante: nunca se marca como contenido para niños. Mismas reglas de fuentes, verificador y aprobación que los otros canales.

## Objetivo y reglas de negocio

- **Monetizar es lo principal.** Cada vídeo tiene que ser mejor que el anterior en gancho, retención y empaquetado.
- **Idioma:** se escribe al dueño (Chema) siempre en español.
- **Aprobación del dueño:** nada se publica en YouTube sin su aprobación expresa. Tampoco gastos, suscripciones ni cuentas nuevas.
- **Sin contenido en masa ni copiado:** guion propio en cada vídeo y fuentes para cada dato. La IA realista se declara; nuestra animación no es realista.

## Al empezar y al cerrar

- Sigue la skill `protocolo-sesion` de jas-tech: al empezar, `docs/ESTADO.md` y `docs/ORDENES.md`; en el plan maestro (https://claude.ai/artifact/8B8dh2M8d2WeGaFGgciyHj), solo las «Reglas vigentes» del Manual YouTube y las 10 últimas filas de «Aprendizajes». El Banco de temas y el resto del manual se leen cuando la tarea lo pide, por ejemplo al elegir el siguiente vídeo.
- Al cerrar, lo aprendido con datos propios va a «Aprendido con datos propios» del Manual YouTube y, si cambia una regla, también a sus «Reglas vigentes».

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
  - **Montaje completo:** todos los bloques en paralelo y la unión.
  - **Shorts.**
  - **Planos reales:** descarga de Wikimedia Commons con una hoja de contactos.
  - **Prueba de voz.**
  - **Prueba de entorno.**
- **Entregas:** la descarga de artefactos está bloqueada por el proxy, así que los resultados se publican en la rama `entregas`.

## Procedimientos y reglas

- **Vídeo nuevo:** skill `video-nuevo` de este repositorio.
- **Tras el estreno** (prueba A/B, comentario fijado y «Vídeo relacionado» en los Shorts): skill `estreno-youtube` de jas-tech.
- Las reglas de producción de escenas, planos reales y guiones están en `.claude/rules/` y se cargan solas al tocar esos archivos.
- Antes de subir nada a YouTube, pasa el agente **verificador** de jas-tech y no subas si su veredicto es «no listo».

## Cero errores (orden de Chema, 10 dic 2026)

Nada llega a un usuario real (Google Play, YouTube, la web en producción, un correo) sin haberlo probado tal como lo va a usar él. Tardar más es aceptable; entregar sin probar, no.

**Pruebas en proporción al riesgo (aclaración de Chema, 10 dic 2026):** los pasos de abajo son para lo que llega a usuarios y puede romperse (versiones de la app, vídeos, cambios de código o de datos de la web, correos). Lo trivial que no puede fallar (documentación, textos internos, ajustes menores) se hace sin pruebas extra y sin preguntar. Los lanzamientos (versión nueva en Google Play, ampliar testers, pasar a producción) llevan siempre el sí de Chema.

1. Pruebas automáticas en verde.
2. Prueba real del mismo archivo que se entrega: el vídeo y los Shorts exportados se revisan enteros (o un fotograma cada pocos segundos) con audio, subtítulos, textos y créditos antes de subirlos.
3. Agente **verificador** de jas-tech con veredicto «listo».
4. Evidencia de cada paso en `docs/ESTADO.md` (enlace a la ejecución, captura o salida). Sin evidencia no se dice «hecho» ni «listo».

Si algo no se puede probar, no se entrega: se avisa a Chema de qué falta y qué haría falta para probarlo. Cada fallo que llegue a un usuario se apunta en `docs/ERRORES.md` junto con la prueba automática nueva que lo habría detectado.

## Coordinación con el chat 0

- Buzón `docs/ORDENES.md`, sección «Ahora mismo» de `docs/ESTADO.md` y cierre: como manda la skill `protocolo-sesion`.
- **Reanudación tras el límite de uso (orden de Chema, 17 dic 2026):** en toda tarea de varios pasos, «Ahora mismo» de `docs/ESTADO.md` dice qué se hace, qué está hecho y el siguiente paso exacto, y los avances se suben según se completan (a `main` si es documentación, a la rama si es código). Si el uso se agota a mitad, la siguiente sesión, o la tarea programada de reanudación, sigue desde ese punto sin repetir lo hecho. Al empezar cualquier sesión, un trabajo sin cerrar en «Ahora mismo» se retoma antes que nada nuevo, salvo orden distinta de Chema. Lo que necesita su aprobación sigue esperándola. **Despertador propio:** al empezar una tarea que pueda durar más de unos minutos, el chat se programa con `send_later` (en su propia sesión) un aviso para dentro de 5 horas y 10 minutos, el plazo en que se renueva el uso, con el texto «Si te cortó el límite de uso, sigue desde “Ahora mismo” de docs/ESTADO.md; si ya terminaste, no hagas nada». Si termina antes, lo cancela. Si al despertar vuelve a quedarse sin uso, se programa otro igual antes de seguir.
- **Discrepar con criterio (orden de Chema, 8 dic 2026):** si su idea no es la mejor, dilo antes de ejecutarla, con el motivo y de una a tres alternativas con una recomendación. Si la mantiene, se hace la suya y se apunta en `docs/DECISIONES.md`.

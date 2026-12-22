# Errores y lecciones

| Fecha | Incidente | Causa | Regla nueva |
| --- | --- | --- | --- |
| 22 dic 2026 | Un borrador de Studio (Torre Eiffel) perdió título, descripción, etiquetas e idioma; se vio antes de programarlo | Se salió de la ventana antes de que terminara de guardar | Tras rellenar, esperar a «Guardado como privado» y releer los campos al programar |
| 2026-12-09 | La pantalla final importada de un vídeo apuntaba al vídeo que se iba a borrar | «Importar de un vídeo» copia el vídeo concreto | Al sustituir un vídeo, revisar pantalla final y descripción de los que lo enlazan antes de borrar el viejo |
| 2026-12-09 | Un rótulo con el logo de la USDA salía en el primer segundo del 004 y hacia el 5:46 del 005 | El plano del supermercado empieza con 4,5 s de cartela y `desde` caía dentro | `fuentes.json` lleva `no_usar_antes_de` y `tests/test_planos_reales.py` falla si un `desde` queda por debajo; al usar un plano real, mirar sus primeros fotogramas |
| 2026-12-08 | La unión del 005 falló en el último paso | `miniaturas_005.py` no aceptaba el idioma que le pasa el montaje (`out <idioma>`) | Cada `miniaturas_NNN.py` acepta `(salida, idioma)`; probarlo con `python herramientas/miniaturas_NNN.py /tmp/x es` antes de montar |
| 2026-12-08 | La «Prueba de entorno» fallaba en cada push desde las 03:06 | El borrador del 003 (10,2 min, mínimo 18) entró en main; nadie miró el CI rojo | Un guion parado lleva `estado: aparcado` (avisa sin fallar). Mirar el CI tras cada merge |
| 2026-12-08 | El Short «margen» del 005 empezaba con ~9 s de escena vacía | La escena dibujaba las estanterías desde la línea 2, y el Short añade una frase de entrada | Revisar la hoja de cada Short: el primer fotograma ya tiene que enseñar algo. Las escenas donde empieza un Short dibujan desde el segundo 0 |
| 2026-12-08 | El verificador dio «no listo» al 005: cita atribuida a Yano que era narración del periodista, y «cien tiendas» de Action desfasado (142) | Paráfrasis tratada como cita; cifra que cambia cada semana | En pantalla solo van comillas si es cita literal comprobada. Cifras que crecen: «más de N» |
| 2026-12-08 | El agente `jas-tech:verificador` no carga («could not be loaded from its plugin») | Fallo del plugin en esta sesión | Lanzar un agente general con las instrucciones del verificador y decírselo a Chema |
| 2026-12-08 | Actions dejó de arrancar los trabajos | Pagos fallidos o límite de gasto de GitHub en un repositorio privado | Vigilar los minutos; con el repositorio público, Actions es gratis. Cambiar la visibilidad solo lo puede hacer Chema |
| 2026-12-08 | El verificador encontró afirmaciones marcadas «Verificado» sin haber abierto la fuente | Se fiaba de que la fuente citada lo decía | «Verificado» solo con la fuente abierta (regla en CLAUDE.md) |
| 2026-12-08 | El 004 se subió sin pasar el verificador | La regla se añadió a CLAUDE.md desde otra sesión mientras se subía | Leer CLAUDE.md justo antes de subir; si ya está subido, verificar mientras siga privado y corregir antes del estreno |
| 2026-12-08 | `file_upload` falla dentro de `browser_batch` | Limitación de la herramienta | Llamarlo suelto, un trozo por llamada |
| 2026-12-08 | Al navegar a la URL de subida se perdían las funciones JS de ayuda | La página se recarga | Abrir subidas con «Crear» → «Subir vídeos»; los ayudantes y `window.__trozos` sobreviven |
| 2026-12-08 | El botón de configuración avanzada no se encontraba por texto | Su texto visible es «Mostrar más» | Usar `#toggle-button` |
| 2026-12-08 | La categoría no cambiaba con clic por JS | El desplegable necesita un clic real | `find` + clic en «Educación»; idioma sí funciona por JS |
| 2026-12-08 | Al programar salía «Aún estamos comprobando tu contenido» | Comprobación de derechos en curso | Pulsar «Entendido»: el vídeo queda programado igual |
| 2026-12-08 | Wikimedia devolvió 429 al bajar planos | Muchas descargas seguidas | `planos.py` reintenta y, con `--video`, solo baja los planos de ese vídeo |
| 2026-12-08 | Falló la publicación de Shorts en `entregas` | Dos flujos empujaron a la vez | El push reintenta hasta 5 veces con rebase |
| 2026-12-08 | El plano de la Mir venía en pantalla partida | Vídeo original con dos vistas | `PLANOS_REALES` admite «recorte» (filtro de ffmpeg) |
| 2026-12-08 | Los largos (96 MB) no se podían subir desde Chrome | `file_upload` admite 3,8 MB por llamada | Trocear con `split -b 3700000`, juntar en la página, comprobar SHA-256 y entregar al diálogo de subida |
| 2026-12-08 | Se cortó la conexión con Chrome a mitad de un Short | Extensión desconectada | La subida queda como borrador privado; se termina desde Contenido → «Editar borrador» |
| 2026-12-07 | La unión en inglés falló por una muestra de diferencia en la música | Redondeo de la duración | `poner_musica` ajusta la música a la longitud exacta de la pista |
| 2026-12-07 | `channel_switcher` no cambiaba el canal en Studio | Comportamiento de Studio | Menú de la cuenta → «Cambiar de cuenta» → canal |
| 2026-12-07 | Rótulos tapados por los subtítulos | Escenas por debajo de y≈860 | Escenas siempre por encima de y≈860 |

| 2026-12-22 | La voz inglesa (Kokoro) falló en Actions: spacy-curated-transformers usa torch.jit.script, que ya no existe | misaki instala esa dependencia y torch se actualizó | Los flujos la desinstalan tras instalar kokoro (PR #60); el flujo «Short Bufanda» pasa las pruebas antes de producir |
| 22 dic 2026 | Short «cuerda»: cifras de una sola fuente que otra contradecía (caída de 200+ ft frente a 50 ft; 3 frente a 4 días) y una cita en estilo directo que la fuente da en indirecto | No se cruzaron las fuentes entre sí | Cada cifra se cruza entre todas las fuentes abiertas; si discrepan, se quita o se usa una fórmula común. Paráfrasis sin comillas. Además, «20,814 FT» se salía por la derecha en el pico de la animación: prueba nueva `test_textos_de_los_shorts_caben_en_pantalla` (PR #69) |
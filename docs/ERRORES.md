# Errores y lecciones

| Fecha | Incidente | Causa | Regla nueva |
| --- | --- | --- | --- |
| 2026-12-08 | Los largos (96 MB) no se podían subir desde Chrome | `file_upload` admite 3,8 MB por llamada | Trocear con `split -b 3700000`, juntar en la página, comprobar SHA-256 y entregar al diálogo de subida |
| 2026-12-08 | Se cortó la conexión con Chrome a mitad de un Short | Extensión desconectada | La subida queda como borrador privado; se termina desde Contenido → «Editar borrador» |
| 2026-12-07 | La unión en inglés falló por una muestra de diferencia en la música | Redondeo de la duración | `poner_musica` ajusta la música a la longitud exacta de la pista |
| 2026-12-07 | `channel_switcher` no cambiaba el canal en Studio | Comportamiento de Studio | Menú de la cuenta → «Cambiar de cuenta» → canal |
| 2026-12-07 | Rótulos tapados por los subtítulos | Escenas por debajo de y≈860 | Escenas siempre por encima de y≈860 |

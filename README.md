# Por Qué Ocurre

Sistema de producción del canal de YouTube **Por Qué Ocurre**: ciencia explicada paso a paso.

## Estado

Fase 2 (infraestructura). Lo que hay y está probado:

- Perfil del canal en `config/channel.yaml`.
- Controles automáticos sin IA en `src/pqo/checks.py`: duración del guion y honestidad formal del título.
- Flujo `Prueba de entorno`, que ejecuta los controles y renderiza una animación de prueba en GitHub Actions.

Lo que todavía no hay: investigación, guion, voz, montaje, subida y analítica. Se añaden por fases, y ninguna se da por buena hasta que su prueba pasa.

## Estructura

| Ruta | Contenido |
| --- | --- |
| `config/channel.yaml` | Perfil del canal: formato, estilo, vetos y modo de publicación |
| `src/pqo/` | Código del sistema |
| `src/pqo/scenes/` | Animaciones hechas con Manim |
| `tests/` | Pruebas |
| `.github/workflows/` | Flujos programados y de prueba |

## Ejecutar en local

```
pip install -r requirements.txt
pytest -q
```

## Secretos

Las claves de API se guardan en *Settings > Secrets and variables > Actions* del repositorio. Nunca en el código, en un archivo del repositorio ni en un chat. Todavía no hace falta ninguna.

## Reglas

- La publicación es manual hasta que el dueño del canal valide el proceso (`publicacion.modo` en el perfil).
- Ningún gasto ni alta de servicio sin su autorización.

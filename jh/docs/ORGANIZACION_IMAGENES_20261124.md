# Organización de game/images (24-nov-2026)

Reorganización sin cambios de contenido. Los inventarios históricos en `docs/` y los archivos `antes/` conservan las rutas antiguas como registro; esta tabla es la migración vigente.

## Cambios de ruta

| Antes | Ahora |
| --- | --- |
| `images/sprites/<id>_capas/` | `images/sprites/personajes/<id>/` |
| `images/sprites/expresiones_corregidas/<id>/` | `images/sprites/personajes/<id>/expresiones/` |
| `images/sprites/<id>_expresiones/` | eliminado (duplicado byte-idéntico) |
| `images/sprites/expresiones_kael/` | `images/sprites/personajes/prota/expresiones/` |
| `images/sprites/mira_piloto/` | `images/sprites/personajes/mira/extras/` |
| `images/sprites/revision-coliseo-20261027/` | `images/enemigos/revision_coliseo_20261027/` |
| `images/sprites/guardias_ciudadela_20261031/` | `images/enemigos/guardias_ciudadela_20261031/` |
| `images/gui/retratos_grupo/` | `images/sprites/retratos_grupo/` |
| `images/cg/` | `images/escenas/` |
| `images/sprites/home/` | `images/sprites/atuendo/home/` |
| `images/recursos/mochila.webp` | `images/ui/mochila.webp` |
| `images/sprites/soldado1_original.webp` | `images/sprites/soldado1.webp` |
| `images/sprites/forastero1.webp` | `images/enemigos/destigio1.webp` |

Código actualizado: `01_composicion_expresiones.rpy`, `98_dev_pruebas.rpy`, `59_expresiones_kael.rpy`, `99_mira_piloto_dialogo.rpy`, `99_arte_coliseo_20261027.rpy`, `99_guardias_ciudadela_20261031.rpy`, `99_retratos_grupo.rpy`, `47_asalto_escenas.rpy`, `94_cabana_minijuegos_20261124.rpy`, `11_mochila.rpy`, `84_encargos_enanos_cueva.rpy`, `02_personajes.rpy`, `58_revision_aldea.rpy`, `UI_ASSETS_LEEME.txt` y los dos scripts de placeholders de UI.

## Duplicados eliminados

- 35 archivos de `sprites/<id>_expresiones/` (byte-idénticos a los nuevos `personajes/<id>/expresiones/`).
- 7 archivos `expresiones/neutral.webp` (idénticos a `base.webp`; `expresion_compuesta()` cae al base).
- `sprites/theron.webp` (huérfano, sin referencias vivas).
- `recursos/mochila.webp`, `sprites/soldado1_original.webp`, `sprites/forastero1.webp` y `enemigos/revision_coliseo_20261027/irene1.webp`.

Resultado tras esta reorganización: **1.625 archivos** en `game/images` y **0 grupos duplicados por SHA256**. Tras sacar `design_refs/approved` y reapuntar los marcadores de desarrollo quedan **1.223 archivos** (1.210 WebP, 7 SVG, 6 JSON) y siguen siendo 0 duplicados. Lint de Ren'Py: exit 0; solo advertencias preexistentes (init priority, image manipulators obsoletos, statements inalcanzables). Sigue pendiente, como antes, `mira_piloto/eyes_closed.webp`: no existe y está protegida por `renpy.loadable`.

La reorganización posterior de `rituales_20261011/` está documentada en [ORGANIZACION_RITUALES_20261124.md](ORGANIZACION_RITUALES_20261124.md).

## Salida de `design_refs/approved`

Las 6 vistas WebP de `game/images/design_refs/approved/` pasaron a `03-recursos/WebP-JH/game/images/design_refs/approved/`. No tenían referencias en código vivo y `options.rpy` ya las excluía del build. Los originales PNG a tamaño completo siguen en `03-recursos/PNG-originales-JH/game/images/design_refs/approved/`. Se actualizó `game/LEEME_SPRITES_APROBADOS.txt`; no se borró ninguna imagen.

La limpieza posterior de `dev_placeholders/` está documentada en [ORGANIZACION_DEV_PLACEHOLDERS_20261124.md](ORGANIZACION_DEV_PLACEHOLDERS_20261124.md).

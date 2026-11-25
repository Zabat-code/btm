# Organización de `images/rituales_20261011/` (24-nov-2026)

La carpeta era un paquete único de 33 WebP más 2 JSON. El código construía cada ruta como `RITUAL_DIR + nombre`, así que cualquier movimiento exigía cambiar el resolvedor, no solo los archivos. **No se borró ni se redimensionó ninguna imagen**; los dos JSON (`recortes.json` y `mascaras_actores.json`) siguen en su ruta original y con su contenido intacto.

## Destino de los 33 WebP

| Destino | Archivos | Criterio |
| --- | --- | --- |
| `images/enemigos/` | `espiritu-{agua,aire-v2,aire-v3,fuego,luz,tierra}-v2/v3.webp`, `sombra-kael-v1.webp` (7) | Sprites de los espíritus invocables y del enemigo Sombra. |
| `images/bg/` | `primordial-{agua,aire,fuego,luz,tierra}-v1.webp`, `sombra-{bosque,cuevas,continente}-v1.webp` (8) | Fondos de ritual: se registran con `Transform(..., xysize=(1280,720))`. |
| `images/efectos/` | `holy-esfera-fx-20261105.webp`, `ysolda-conjuro-recorte{,-v2}-20261105.webp` (3) | Efectos de la demo Holy; la versión sin `v2` queda como histórica (no referenciada en código vivo). |
| `images/ui/rituales/` | `estados-v2.webp`, `materiales-v2.webp` (2) | Atlas de iconos de estados y materiales. |
| `images/sprites/combate/rituales/` | 13 atlas de poses (Kael, Mira, Dorian, Theron, Wren, Elyra, Ysolda, Sable y sus variantes de concentración, liberación y recuperación) | Sprites de batalla; convive con `sprites/combate/armas/poses-v2/`. |

`images/rituales_20261011/` queda solo como índice de metadatos.

## Cambios en código

- `game/73_rituales_elementales.rpy`: nuevo `RITUAL_SUBDIRS` / `RITUAL_RUTAS` y función `ritual_ruta(archivo)`. Las claves de `recortes.json` siguen siendo el nombre de archivo, sin rutas; por eso el mapeo se hace en un solo sitio. `RITUAL_DIR` sigue apuntando a los dos JSON.
- `game/84_poses_armas_escala.rpy`: `recorte_ritual_actor()` usa `ritual_ruta(archivo)`.
- `game/47_demo_holy_visual_20261105.rpy`: las dos imágenes de la demo apuntan a `images/efectos/`.
- `tools/demo_20261012/preparar.py`: añade los atlas repartidos a la lista de recursos de la demo (antes los descubríalistando la carpeta plana).
- `tools/demo_20261012/refinar.py`: reconoce los fondos de ritual en su nueva carpeta `images/bg/`.
- `tools/auditoria_producto_20261013/recursos.py`: resuelve el atlas de cada recorte en las cinco carpetas nuevas.

Los inventarios históricos en `docs/` conservan las rutas antiguas a propósito; este documento es la migración vigente para los rituales. Sin commit ni subida a remoto.

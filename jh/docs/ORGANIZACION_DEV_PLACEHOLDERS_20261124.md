# Marcadores de desarrollo `dev_placeholders` (24-nov-2026)

Los rectángulos con nombre de `game/images/dev_placeholders/` sirven para probar guion y recorridos con F10 antes de tener arte. No son copias del arte final: donde ya existe arte real, el marcador solo ocupaba espacio y ocultaba el dibujo definitivo.

## Criterio aplicado

- Se mantienen los marcadores **solo** cuando no hay arte real para esa ficha.
- Cuando hay arte, `game/tools/placeholders/manifiesto.json` apunta directamente a `images/bg/`, `images/sprites/` o `images/enemigos/` (rutas relativas a `game/`, tal como las espera Ren'Py) y se borra el marcador.
- No se tocó el reparto, las escenas ni las partidas; F10 cambia únicamente la presentación.

## Resultado

| Sección | Entradas | Reapuntadas a arte real | Con marcador pendiente |
| --- | --- | --- | --- |
| Fondos de escena (`fondos_alias`) | 78 | 76 | 2 |
| Nodos (`nodos`, comparten fondo) | 194 | 194 | 0 |
| Personajes | 283 | 134 | 149 |
| **Total** | **555** | **404** | **151** |

- 401 marcadores borrados en la primera pasada; 5 marcadores nuevos creados después al regenerar con los 8 personajes que ya declaran los guiones actuales (`brummel`, `greg`, `grogf`, `guardia_mina_entrada`, `guardia_mina_galeria`, `maura`, `maura_mina`, `torkeyn`). Quedan **151 archivos WebP** en `dev_placeholders/`.
- Sin arte todavía: `bg_ciudadela_plaza_destruida` y `bg_combate_coliseo` (sus nodos apuntan a fondos compartidos ya existentes), más 149 personajes.
- `images/dev_placeholders/personajes/dev_ph_vec_rov_len.webp` se conserva porque `game/data/historias_postdemo.json` lo cita directamente fuera del manifiesto.
- Detalle de cada reapuntado: `tmp/repoint_placeholders_20261124.log`.

## Generador y visor

`tools/generar_placeholders.py`:

- `arte_fondo()` y `arte_personaje()` resuelven el arte real antes de decidir si se genera un rectángulo; respetan imágenes declaradas en `.rpy`.
- Los marcadores se escriben en WebP (`Solo WebP, sin recortar`), con el mismo prefijo `dev_ph_` de siempre.
- `resumen` informa `repointed_a_arte`, su desglose y `marcadores_con_arte_pendiente`.
- Al regenerar, los marcadores que pasan a tener arte se borran; los restantes heredados se archivan fuera de `images/`.
- `export_viewer()` enlaza ahora todo `game/images` (antes solo `dev_placeholders/`) y `viewer_asset()` traduce cada ruta para que el visor muestre marcadores y arte real sin enlaces rotos.

## Verificación

- 0 rutas del manifiesto apuntan a archivos inexistentes.
- 0 referencias vivas a los marcadores borrados fuera del manifiesto.
- `game/images`: 1223 archivos (1210 WebP, 7 SVG, 6 JSON) y 0 grupos duplicados por SHA256.
- `python3 -m py_compile tools/generar_placeholders.py`: correcto.
- Ejecución real del generador con visor temporal: no reescribió ningún marcador previo; las 555 referencias del `datos.js` resuelven.
- `renpy.sh jh lint`: exit 0; solo advertencias preexistentes.

Sin commit ni push: estos cambios quedan en el árbol de trabajo, igual que el resto de cambios sin commitear.

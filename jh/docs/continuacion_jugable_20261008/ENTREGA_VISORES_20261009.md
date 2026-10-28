# Cuatro visores locales · 9 octubre 2026

Actualizados y abiertos en Brave para revisión de Gerardo. El servidor existente permanece en `127.0.0.1:8765`; no se publicó la web ni se reconstruyeron las demos.

| Vista | Dirección | Contenido |
| --- | --- | --- |
| Mapas y fondos | http://127.0.0.1:8765/mapa-borrador/ | 18 vistas, 190 nodos únicos; incluye los 123 de la nueva continuación. |
| Enemigos | http://127.0.0.1:8765/mapa-borrador/enemigos/ | Catálogo de 120; 102 sprites existentes, incluidos seis ya generados pendientes de integrar. Bocetos disponibles y alternativas conservadas. |
| Personajes y NPC | http://127.0.0.1:8765/mapa-borrador/npc/ | 66 dibujos; agrupación del arte compartido y expresiones disponibles de los personajes principales. |
| Kael y Sable | http://127.0.0.1:8765/mapa-borrador/combate/ | 18 sprites: poses originales y cinco familias de armas por personaje. |

Los mapas muestran conexiones fijas, fondos del nodo, acceso entre mapas, requisitos principales y comparación día/noche. La continuación identifica fondos compartidos provisionales. La galería ofrece búsqueda, filtros, paginación, ampliación, cambio de fondo para revisar transparencia y enlace al original.

No se generó arte nuevo ni se alteraron PNG del juego. Se enlazaron los originales y se crearon miniaturas WebP para navegación; el conjunto de miniaturas ocupa aproximadamente 19 MB, sin cargar todas simultáneamente.

Exportador reproducible: `exportar_visores.py`. Datos y métricas: `VISOR_DATOS_VERIFICACION.json`. Copia de los HTML anteriores en `visor_anterior/`.

## Comprobación realizada

- Sintaxis de `revision.js` válida.
- Cuatro páginas servidas correctamente; comprobación HTTP de los enlaces exportados sin errores en la primera pasada y ningún enlace físico roto tras la actualización final.
- En el navegador: navegación entre regiones, comparación nocturna, ampliación de Ballenar, filtro de seis sprites pendientes de integrar y cuatro bocetos pendientes ya generados, expresión feliz de Mira y guantes de cuero de Kael.
- Las cuatro pestañas se conservaron como entrega y las imágenes cargadas no presentan errores.

Este trabajo solo amplía los visores. La validación de la campaña continúa pausada. Los cuatro comentarios de testers quedaron registrados **sin aplicar** en `../FEEDBACK_DEMO_PENDIENTE_20261008.md`.

# Ciudadela del autor y revisión de la interfaz · 10 octubre 2026

> Actualización 11 octubre: la fusión Plaza–Avenida fue un error del borrador del autor y quedó revertida. Fuente vigente: [restauración](../plaza_restaurada_20261011/ENTREGA.md). La interfaz por Don sigue siendo un prototipo.

La Puerta Principal comunica con el Camino Exterior de ida y vuelta. Desde allí siguen funcionando los ramales del bosque y de la costa. La Avenida ocupa el centro del plano de Ciudadela que Gerardo envió, con acceso a muralla, gremio, entrada del Coliseo y Puerta Principal. La antigua plaza conserva sus conversaciones, habitantes y eventos en la Avenida, incluido el disparador de defensa del día 30.

## Mapa aplicado a JH

Fuente vigente: [game/59_ciudadela_autor.rpy](../../game/59_ciudadela_autor.rpy). Tiene 17 nodos urbanos. Las coordenadas siguen la vista `ciudad` del borrador del autor; se corrigió la orientación Templo–Orfanato para que sus salidas coincidan con esas coordenadas. Las dos entradas del orfanato conservan `orfanato_abierto`.

Los identificadores anteriores de plaza y los dos alias antiguos apuntan a la Avenida. La carga de partidas normaliza ubicación, lugares visitados, historial y objetivo principal; también vuelve a aplicar las rutas vigentes si una guardada conserva el mapa anterior. La disponibilidad y los horarios de los NPC se mantienen, con botones para conversar con quienes exceden los cuatro sprites visibles.

Se ajustaron referencias de ubicación y orientación en diálogos, bardo, asalto, llegada y regreso desde la continuación. Los identificadores de fondos y flags de historia permanecen compatibles. Las condiciones del bosque, rescate de Dorian y bloqueo del dragón en el subsuelo se conservan.

El exportador de visores leerá las nuevas posiciones y rutas de JH cuando vuelva a ejecutarse. Su adaptación se comprobó en memoria. No se ejecutó una nueva exportación completa sobre el editor del autor.

Los cambios de otros continentes, Extenia, palacio, hospital, nuevos templos y Continente Perdido quedan para la siguiente revisión. Las demos y los JSON originales del autor se conservaron. La pestaña de su editor no se operó ni recargó.

## Siete vistas de la interfaz

[Abrir visor local](http://127.0.0.1:8765/mapa-borrador/interfaz-combate/).

| Estado | Marco | Captura |
| --- | --- | --- |
| Antes del don | Sencillo, sin adornos en los extremos | [Sin don](interfaz/sin-don.png) |
| Sombra | Ónix con aristas claras | [Sombra](interfaz/sombra.png) |
| Fuego | Rubí | [Fuego](interfaz/fuego.png) |
| Luz | Diamante | [Luz](interfaz/luz.png) |
| Agua | Zafiro, propuesta para revisar | [Agua](interfaz/agua.png) |
| Tierra | Ámbar, propuesta para revisar | [Tierra](interfaz/tierra.png) |
| Aire | Aguamarina, propuesta para revisar | [Aire](interfaz/aire.png) |

Composición basada en [bocetob.jpeg](interfaz/referencia.jpeg): franja de turnos, tres tarjetas de enemigos, registro de combate, seis acciones y tres paneles de aliados. Los enemigos muestran solo nombre y barras, sin cifras ni HP/MP. Las barras conservan verde para vida y cian para magia. La escena, personajes y valores de ejemplo son iguales para comparar los siete marcos.

Es un prototipo visual renderizado en Ren’Py con el arte existente y marcos dibujados por código. Está bajo [tools/revision_interfaz_20261010](../../tools/revision_interfaz_20261010/), fuera de las pantallas de combate activas. La interfaz por don todavía queda pendiente de revisión y aplicación al combate real. La galería permite seleccionar, ampliar y descargar cada variante, verlas juntas y abrir la referencia.

## Verificación

- Lint de JH sin errores ni advertencias: [lint.txt](lint.txt).
- Prueba de rutas, geometría, permisos, conexión exterior, NPC y disparador del día 30: [mapa-pass.json](qa/mapa-pass.json).
- Guardar y cargar realmente con ID y rutas antiguos, comprobando migración: [guardada-cargada.txt](qa/guardada-cargada.txt).
- Captura de la Avenida con la acción de defensa disponible: [avenida-evento.png](qa/avenida-evento.png).
- Exportador comprobado sin escribir sobre las páginas existentes: [exportador.txt](qa/exportador.txt).
- Siete estados renderizados en copia aislada con Ren’Py 8.5.3: [PASS.txt](interfaz/PASS.txt). Capturas de 1178 × 662, con composición virtual de 1280 × 720.
- Visor comprobado en una pestaña nueva: siete selecciones y descargas correspondientes, ampliación, galería y consola sin errores. Se dejó seleccionada la vista antes del don.

Estas comprobaciones cubren los cambios del mapa y el prototipo. No equivalen a un playtest completo de la campaña o a una prueba funcional del combate con la nueva interfaz.

Respaldo de los archivos anteriores en [antes](antes/). Para reproducir la revisión aislada, ejecutar `python3 tools/revision_interfaz_20261010/preparar_qa.py` y abrir el proyecto resultante con Ren’Py. `--mapa` selecciona la prueba del mapa; retirar su marcador `guardada-cargada.txt` antes de repetir esa prueba desde el principio.

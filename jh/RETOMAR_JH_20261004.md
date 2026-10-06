# JH — continuidad, 4 de octubre de 2026

## Alcance vigente

Última instrucción: omitir estandartes y banderas por ahora. No esperar logos para fondos sin heráldica. Plaza de Ciudadela y botica de Old Nessa tienen nuevas variantes de día/noche sin banderas, y la botica queda sin personaje pintado. Registro: `docs/arte/produccion_sin_banderas_20261004/`.

Gerardo retomó la generación de imágenes el 4 de octubre: la pausa de arte anterior queda superada. Producción y comprobaciones actuales: [estado de arte](docs/arte/produccion_20261004/ESTADO.md). Proyecto principal: `/home/gerardo/Desktop/btm/jh`. La lista detallada y sus estados están en [LISTA_AJUSTES_JH.txt](LISTA_AJUSTES_JH.txt); las entradas antiguas de pausa y bitácora son historial.

## Código integrado

- Alcohol en taberna: cura, coste creciente de MP por tanda, contador persistente y descanso hasta el día siguiente al agotarlos. Familia de Mira presente de noche y cena desde el segundo día; filtro nocturno persistente durante diálogos.
- Batalla e interfaz: reanimación sin turnos acumulados, un objeto por acción, runas elementales, mochila compacta con armas desplegables, expresiones visibles y entrenamientos con Mira/Dorian jugables. Recortes de sprites almacenados en caché; no se certifican FPS de una partida completa.
- Ciudadela: habitantes y guardias reutilizados, horarios de Sable, Elyra exige tres compañeros permanentes además del jugador, compras por cantidades, diálogo simplificado de Thrain, etiquetas de requisitos escapadas para evitar el error `INT 6`.
- Gorrak: recompensa de 100 monedas, mayor EXP, revancha con más estadísticas, diálogo y hacha única. Wren: tres contrataciones de 50 monedas y cuatro encuentros por servicio, progresión de actitud, incorporación permanente y misión posterior de Alraunes.
- Perrin/Lía: trueques de materiales por consumibles, runas, monedas y armas. Aprendiz Nerea, cartas y orfanato con recursos provisionales. Silvan: anillo perdido, entrevistas y premio único; Rebeca: montaña desbloqueable, flores, despedida y presencia posterior en muelle.
- Entrada del Coliseo: Bastián organiza encuentros, dos soldadas y encargo de Ren. Denunciar da 200 monedas y provoca hostilidad; escoltar al norte incluye campamento, relato, caravana, 50 monedas y reencuentro en Extenia. Pagos excluyentes.
- Leandro: cuatro pistas de memoria, comentarios al recorrer Ciudadela, combate no mortal con Berto, residencia en monasterio y recital con OST. Registro de música escuchada para preferir una pieza todavía no oída.
- Irene ofrece encargos compartidos de Ysolda, Adela y Rebeca; permisos vinculados a aceptar misiones, senderos de rocas/montaña, rescate de Dorian dentro de la cueva y migración de progreso antiguo.

Archivos principales: `game/35_ajustes_sin_arte.rpy` a `game/39_gremio_rutas_personales.rpy`. La implementación también modifica los sistemas originales; no sustituirla con parches de archivos ZIP antiguos.

## Correcciones del cierre

`game/04_nodos_base.rpy`: una partida antigua dentro de Ciudadela podía seguir en el controlador general. Se redirige al controlador de Ciudadela para ejecutar permisos y visitas del bardo. Aldenbrock y Extenia quedan fuera de esa redirección. El controlador admite también una salida explícita de navegación, utilizada para cerrar la prueba automatizada sin quedar esperando una interacción vacía. Al hablar desde la mochila, la orientación se calcula con el compañero seleccionado, evitando tomar otro NPC.

Respaldo previo de los archivos de este cierre: `../backups/cierre-codigo-20261004/`. Hay respaldos anteriores por tanda en `../backups/`.

## Comprobación y límites

Lint de Ren’Py 8.5.3 sin errores de sintaxis; mantiene avisos antiguos de `im.Crop`. Pruebas nativas con pantalla virtual y guardados exclusivos en `/tmp/jh-qa-pendientes`:

- [Compatibilidad de Ciudadela](qa-compatibilidad-ciudadela.txt).
- [Coliseo y fugitivo](qa-coliseo-fugitivo.txt).
- [Bardo](qa-bardo-memoria.txt).
- [Gremio y rutas personales](qa-gremio-rutas-personales.txt).
- [Tanda sin arte](qa-pendientes-sin-arte.txt).

Última ejecución del cierre: 2026-10-04, salida 0 y todos los informes anteriores PASS; `qa-pendientes-fallo.txt` vacío.

Los informes describen lo realmente comprobado. Los combates abreviados no certifican balance; los contratos de Wren se verifican por funciones y no mediante doce combates completos. No se certifica toda la campaña. Los guardados del usuario no se sobrescribieron.

Para comprobar en una partida habitual, reiniciar JH y cargar. No es obligatorio comenzar una partida nueva; la migración preserva el progreso reconocido. Priorizar recorridos desde una partida antigua dentro de Ciudadela y el diálogo de compañeros desde la mochila.

## Arte aplazado y referencias para retomarlo

Antes de producir cada recurso, cumplir [regla dorada](docs/arte/REGLA_DORADA_IMAGENES.md): logos aplicables, maestro aprobado y descripción concreta, revisados y adjuntados. Esto no autoriza generar ahora.

- Fondos: acuarela/anime según [biblia BG](docs/arte/BRAVIESTALE_BIBLIA_BG_v1.md) y `docs/arte/BG_CANONICO_CIUDADELA_PLAZA_DIA.png`. El emblema azul de esa referencia es antiguo: usarla para estilo, no para copiar heráldica.
- Personajes y monstruos: diseño inspirado en Overlord con el acabado/textura de `game/images/sprites/mira_capas/base.png` y `game/images/sprites/prota1.png`. La confirmación del 4 de octubre resuelve el maestro de acabado de monstruos.
- Los seis logos seleccionados citados por el [canon regional](docs/arte/BRAVIESTALE_IDENTIDAD_VISUAL_REGIONAL_v1.md) siguen sin localizarse. No inventarlos; buscarlos cuando se retome el arte.
- [Preproducción](docs/arte/PREPRODUCCION_20261003.md), [fichas de primera tanda](docs/arte/fichas/TANDA_01.md), 57 fichas narrativas e inventario de recursos están dentro de JH.

Pendientes visuales: fondos acuarela y emblemas correctos, casa de Karmilla, botica sin chica dibujada, fondos nocturnos propios y filtro de tarde; sprites propios del sacerdote y Nerea; variantes de dirección y poses de batalla; ilustraciones de caída del puente y entrega del Don; bestiario con bocetos infantiles. Permanecen los recursos existentes y provisionales. No se generaron imágenes en este cierre.

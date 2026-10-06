> Actualización final: producción en pausa por Gerardo. Pendientes y entregas consolidados en [punto de continuidad](../PENDIENTES_Y_PAUSA_20261004.md).

# Continuación acuarela de Ciudadela

Continuación: taberna de Marta, herrería de Thrain, templo de refugio, biblioteca, monasterio y coliseo añadidos en día/noche: 12 PNG más. Once de ellos miden 1672×941; herrería de noche mide 1672×940, diferencia de un píxel absorbida por el escalado nativo a 1280×720. Todos RGB y legibles. Acumulado seleccionado hasta este punto: 52 PNG. Prompts adicionales: `INTERIORES_PROMPTS.json`.

Regresión nativa de octubre completada con salida 0 después de integrar los seis escenarios; lint sin errores. Todos los alias capturados en mañana/tarde/noche. Las capturas de QA se guardan en `../produccion_sin_banderas_20261004/`.

Seis fondos integrados: puerta norte, muralla y barrio de refugiados, cada uno con día y noche. Archivos `game/images/bg/<id>-acuarela-dia-v1.png` y `<id>-acuarela-noche-v1.png`; originales conservados. Alias definidos en `game/44_ciudadela_acuarela.rpy`. Tarde conserva filtro existente.

La puerta norte anterior era rural: ahora usa arquitectura fortificada urbana de Ciudadela, basada en la muralla existente. Puerta y muralla comparten arquitectura y encuadre general. Barrio de refugiados conserva tiendas, pertenencias y espacio central; simplificado el detalle, sustituido el atardecer fijo por día y noche. Ningún recurso nuevo lleva banderas, estandartes ni personajes pintados.

Maestro aprobado acuarela/anime adjunto en cada día: `docs/arte/BG_CANONICO_CIUDADELA_PLAZA_DIA.png`, sólo para acabado. Revisadas visualmente las tres fuentes y todos los resultados antes de selección; noches derivadas de sus días seleccionados. Producción con image_gen integrado. [Fichas y prompts finales](FICHAS_Y_PROMPTS.json).

Comprobación: seis PNG RGB legibles 1672×941; lint Ren'Py sin errores, sólo avisos previos de im.Crop. QA ampliada para capturar los tres alias en mañana/tarde/noche. Acumulado de producción seleccionada: 40 PNG. Otros fondos y categorías continúan pendientes.

## Cierre del gremio, camino y muelle

Integrados los tres escenarios finales de esta tanda, cada uno con día y noche: seis PNG en `game/images/bg/`, con sufijos `-acuarela-dia-v1.png` y `-acuarela-noche-v1.png`. Se conservan los originales. El muelle mantiene su alias compartido con Ballenar. Los tres alias seleccionan noche según `bloque` y día para las otras horas; la presentación normal conserva su tratamiento horario existente.

Las versiones diurnas se recuperaron de la sesión anterior. Las tres noches se generaron con image_gen integrado, usando cada día como referencia visual; revisadas composición, acuarela, luz y ausencia de banderas. Prompts exactos y referencias: [GREMIO_CAMINO_MUELLE_PROMPTS.json](GREMIO_CAMINO_MUELLE_PROMPTS.json). Todos los PNG son RGB legibles y aproximadamente 16:9; gremio diurno 1671×941, los otros cinco 1672×941, escalados por Ren’Py a 1280×720.

Verificación: lint de Ren’Py 8.5.3 sin errores, con avisos previos de im.Crop; regresión nativa de octubre finalizada con salida 0. Nueve capturas nuevas para mañana/tarde/noche; revisadas visualmente las seis vistas de día/noche dentro del motor. Registro técnico: [QA_GREMIO_CAMINO_MUELLE.txt](QA_GREMIO_CAMINO_MUELLE.txt). Respaldo de código previo: `../backups/cierre-fondos-ciudadela-20261004/` desde la raíz de JH. Guardados de QA aislados en `/tmp/jh-qa-revision`.

Esta tanda de escenarios de Ciudadela queda terminada. Las demás regiones y categorías del inventario general continúan pendientes.

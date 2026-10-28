> Actualización final: producción en pausa por Gerardo. Pendientes y entregas consolidados en [punto de continuidad](../PENDIENTES_Y_PAUSA_20261004.md).

# Fondos sin banderas — 4 de octubre de 2026

Prueba nativa final: regresión de octubre completada con salida 0 e informe `qa-revision-octubre.txt` OK. Las seis capturas de los nuevos alias se generaron sin errores.

Instrucción vigente de Gerardo: omitir estandartes y dejar imágenes sin banderas por ahora. No inventar emblemas. Los logos ausentes dejan de bloquear estos recursos.

Cuatro PNG seleccionados e integrados en `game/images/bg/`:

- `bg_ciudadela_plaza-sin-banderas-dia-v1.png`
- `bg_ciudadela_plaza-sin-banderas-noche-v1.png`
- `bg_botica-sin-banderas-dia-v1.png`
- `bg_botica-sin-banderas-noche-v1.png`

Plaza: retirados banderas, soportes y emblema del pavimento. Botica de Old Nessa: retiradas banderas, motivos heráldicos y mujer pintada; mantiene mobiliario y espacio para sprite independiente. Noche con iluminación pintada propia y faroles cálidos. Acabado acuarela/anime del maestro aprobado conservado. Originales intactos.

`game/43_arte_retornado.rpy` selecciona noche cuando `bloque == 'noche'`, día en los demás bloques. Tarde mantiene el filtro global existente. PNG RGB de 1672×941 verificados; lint de Ren'Py sin errores, sólo avisos antiguos de `im.Crop`. Se capturaron ambas escenas mediante Ren'Py para mañana/tarde/noche; revisadas visualmente plaza de noche y botica de mañana. Las capturas de esta pantalla de QA comprueban el alias de hora, no el filtro global de tarde.

Modo: image_gen integrado. Fichas y prompts finales: [FICHAS_Y_PROMPTS.json](FICHAS_Y_PROMPTS.json), [PLAZA_NOCHE.md](PLAZA_NOCHE.md), [BOTICA_NOCHE.md](BOTICA_NOCHE.md). Referencias: plaza canónica y botica original revisadas antes de editar, días seleccionados revisados antes de derivar noches.

Acumulado de ambas tandas: 34 PNG seleccionados. La producción completa sigue pendiente: otros fondos, personajes secundarios, variantes de exploración, bestiario infantil e ilustraciones. Esta entrega no certifica que todos los fondos existentes carezcan de banderas; la instrucción se aplica a la continuación de producción y a los recursos revisados aquí.

# Entrega de demo 0.1.2 — comentarios de testers

Paquete de Windows: `/home/gerardo/Desktop/Braviestale-Windows/Braviestale-demo-20261007-v012-win.zip`.

SHA256: `9a3e1cbf25bce3f89c223f0b6b867bdca371619ce8fb16cff5ca8d54b32cc5ce`.

Extraer todo el ZIP en una carpeta y ejecutar `Braviestale.exe`. Esta entrega reemplaza para distribución las demos anteriores; se conservan esos ZIP como referencia.

## Cambios

- Opciones incluye «Ir a la pantalla de inicio», con la confirmación estándar de Ren’Py.
- Guardar y Cargar comparten seis tarjetas por página, fecha y hora, estado vacío/disponible y marca del último guardado. Se conservan `FileSave`, `FileLoad`, `FileTime`, `FileNewest` y las páginas nativas de Ren’Py. `FileSave(action=Notify(...))` emite el aviso únicamente después de guardar con éxito, incluida una sobrescritura confirmada.
- La pestaña Guardar de la mochila abre los mismos menús; elimina sus tres ranuras con un flujo diferente y sobrescritura sin confirmación.
- Diálogo automático indica sí/no en la barra y ACTIVADO/DESACTIVADO en Opciones. El avance empieza desactivado para nuevos perfiles; la elección existente del jugador se conserva. El control del combate automático tiene otra etiqueta.
- Los nombres y bordes de diálogo tienen 88 colores asignados a personajes y NPC. Se parte de la paleta ya establecida y se usan variantes para colores repetidos; la narración mantiene el gris. Texto claro sobre fondo oscuro, nombre visible y sin depender exclusivamente del color.
- Manual del jugador disponible desde el inicio, Opciones y mochila: 38 entradas con primeros pasos, controles, guardado, exploración, recursos, nivel, equipo, combate, diez atributos y reglas específicas. Incluye costes reales del descanso y distinción entre curar y reanimar.
- Revisión del tratamiento y las conjugaciones para español neutro con tú/ustedes, incluyendo imperativos con pronombres. Se mantienen los pasados de primera persona en recuerdos y diario. Tomás lleva tilde y Nessa deja de aparecer como «Old Nessa». Atributos sustituye los botones «Stats» restantes.
- Bram explica el ataque concentrado del hacha y sus beneficios de fuerza/vitalidad, sin asegurar que toda hacha pesa más que una maza.
- La forja conserva su música y deja de reproducir el ambiente de brasas.

## Comprobaciones

Ren’Py lint y git diff --check sin errores. Prueba gráfica con guardado real, notificación después de éxito, lectura de fecha, interruptor automático en ambos estados, manual y bordes de Bram, Mira y Nico. Paleta de colores únicos y cobertura de todos los transeúntes verificadas. Capturas en `/tmp/jh-v012-*.png`.

ZIP con CRC correcto, ejecutable Windows presente y 642 recursos en el archivo RPA. No incluye partidas, Battle Lab ni scripts QA. Se extrajo la carpeta game a `/tmp/jh-v012-paquete`, conservando script_version.txt y metadatos del build. Se añadió únicamente allí un hook de prueba y se ejecutó con el motor Linux del mismo SDK 8.5.3. La comprobación confirmó modo distribución, ausencia de GameShark y de QA de fuente, pantallas y guardado, disparador del asalto en día 30 y presencia de Destigio. Evidencia: `/tmp/jh-v012-paquete-pass.txt` y `/tmp/jh-v012-testers.txt`.

La prueba inicial en el proyecto escribió también en su carpeta local de partidas pese a usar --savedir. La ranura original se restauró desde game/saves/sync/1-1-LT1.save y se comprobó igualdad binaria. La prueba definitiva de distribución escribió solo en carpetas temporales del paquete de comprobación.

Límite: no se ejecutó el EXE nativamente en Windows. La revisión lingüística no equivale a un playtest exhaustivo de todas las ramas.

## Página proporcionada

Gerardo proporcionó el formulario de feedback de Google Forms `https://docs.google.com/forms/d/1zlJ3Kmif0oL7CGwoQfYrqyVuAhP5IyDl5G7-eD8bMSU/preview`. Se inspeccionó: no contiene enlace de descarga. No se modificó el formulario. Está pendiente aclarar si desea actualizar su descripción con esta versión o proporcionar la página donde se descarga la demo.

Texto breve disponible para la publicación: «Demo 0.1.2 para Windows: guardado con confirmación y fechas, regreso al inicio desde Opciones, control visible de diálogo automático, colores por personaje, manual para principiantes y revisión de textos. Se conserva la música de la forja y se elimina el sonido de brasas. Extrae el ZIP completo y abre Braviestale.exe».

## Paleta de diálogo

| Personaje / identificador | Color |
| --- | --- |
| aficionada_coliseo | #cfacc1 |
| aldous | #b0bec5 |
| aldric | #90caf9 |
| alindras | #b39ddb |
| aprendiz_distrito | #c69d76 |
| aprendiz_sacerdote | #bcd6ac |
| archivero_biblioteca | #91b2c5 |
| artesano_enano | #d9bd9d |
| ayudante_thrain | #c5a376 |
| bardo_desmemoriado | #d9bf8d |
| barquero_muelle | #ccb386 |
| bram | #c47b53 |
| cargador_orco | #bfd0ac |
| cartografo_gremio | #91adc5 |
| cedric | #ab47bc |
| cliente_nessa_frascos | #bfa665 |
| cliente_nessa_vendas | #cfacbe |
| copista_monasterio | #a0b5cc |
| coral | #4dd0e1 |
| cuidador_coliseo | #c5b576 |
| destigio | #9278aa |
| devoto_templo | #8199bd |
| dorian | #b58c70 |
| elric | #e6ee9c |
| elyra | #79bfa8 |
| forastero | #8b809d |
| fugitivo_ren | #c8b5d7 |
| geras | #9fa8da |
| gorrak | #c99e61 |
| granjero | #aed581 |
| greta | #c5e1a5 |
| guardia_puerta | #aabdca |
| hector | #8d6e63 |
| irene | #a7d7ca |
| ivo | #ffcc80 |
| karmilla | #ce93d8 |
| lectora_biblioteca | #9fb886 |
| lia | #f48fb1 |
| lia_quazelia | #f48ea9 |
| loba | #a1887f |
| lothar | #ef5350 |
| lyanwe | #b79dda |
| maese_ferro | #b8c6d3 |
| marek | #607d8b |
| marido_bardo | #b8c5ce |
| marta | #bcaaa4 |
| mercader_escolta | #d6bd8c |
| milo_orfanato | #a7c9df |
| mira | #4fc3f7 |
| miranda | #f498a9 |
| miro | #ffb74d |
| morwena | #ba68c8 |
| moza_muelle | #9bb885 |
| musico_avenida | #91a1c5 |
| nadia | #aa8775 |
| nico_orfanato | #c3d19c |
| novicia_monasterio | #d5b7c5 |
| occam | #9bacc2 |
| old_nessa | #a5d6a7 |
| orin | #4db6ac |
| p | #dfbd78 |
| perrin | #80cbc4 |
| predicadora | #ef9a9a |
| pregonero_puerta | #a0abcc |
| ralf | #a7d581 |
| ree | #4dc4e0 |
| refugiada_costurera | #d8b8cb |
| sable | #a5adcc |
| sacerdote_ciudadela | #d6c9a5 |
| sargento_kael | #aab5ca |
| showman_coliseo | #e9c681 |
| soldada_coliseo | #bdcbd7 |
| soldado | #b8bfd3 |
| theron | #e88648 |
| thomas | #8fc1f9 |
| thrain | #795548 |
| tobbin | #ffd580 |
| tomas | #adda92 |
| varin | #d393d7 |
| vecina_cueva | #d4c4a9 |
| vecina_elfa | #c4ddb0 |
| veltes | #80cac9 |
| vendedora_plaza | #c69dac |
| viajera_coliseo | #cab5d6 |
| vigia_muralla | #9ba3c2 |
| viuda_marina | #a6c4df |
| wren | #e4d769 |
| ysolda | #f3e8af |

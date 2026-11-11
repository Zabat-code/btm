# Encargos culinarios · Greta y Coral

## Autoridad y estado

El autor aprobó desarrollar recetas/encargos y obtener carne de criaturas determinadas sólo después de aceptar la misión. Las recetas concretas siguientes, sus títulos, cantidades y coste son decisiones de implementación revisables; NO se presentan como lore nuevo ratificado. Greta conserva su función de aldeana chismosa, no pasa a ser cocinera profesional. Coral conserva su trabajo en la taberna; Miro no se convierte en chef y Orin sigue siendo pescadora/madre de Sable en Wyndmere.

Corte 2026-10-31T20:00:15.706734-04:00: TRES FUENTES FUNCIONALES INTEGRADAS. No supone cierre de P04 entero, arte aprobado, campaña completa o autorización para publicar.

## Dos encargos jugables, no lista de ideas

| Encargo | Solicitante / lugar | Criatura exacta / región existente | Ingrediente reservado | Cantidad |
|---|---|---|---|---|
| `greta_puchero` · Puchero de plaza | Greta / `plaza`, Aldenbrock, desde nivel 4 y sus tandas originales | `jabalí_acorazado` / Aldenbrock–Bosque Gris | `cul_corte_jabali` | 2 |
| `coral_cazuela` · Cazuela de la costa | Coral / `taberna_ballenar` | `cangrejo_colosal` / Caleta Rovena | `cul_carne_cangrejo` | 2 |

La propuesta inicial de Marta/jabalí se descartó al comprobar la distribución real del bestiario. No se trasladan jabalíes a Ciudadela para acomodar una fixture. Aldenbrock no genera esa criatura durante los niveles 1–3: por eso el primer encargo aparece desde nivel 4. Coral pide un ingrediente de otra región y puede esperar mientras el jugador viaja; no regala un viaje ni desbloquea un puerto.

Aceptar es explícito y no cobra ingredientes ni tiempo. Leer o rechazar tampoco activa botín. Las criaturas elegidas mantienen sus niveles, estadísticas, encuentros e imágenes anteriores.

## Botín condicionado y economía

Sólo una criatura elegida, derrotada y vinculada a un encargo aceptado añade un corte reservado. No hay algoritmo «todos los monstruos dan carne». Goblins, orcos, sirenas y otros humanoides no se vuelven alimento; zombis y encuentros sin recompensa quedan excluidos. `carne_mutada` no se reutiliza como comida.

Se añade una unidad por criatura elegible hasta tener las dos requeridas. Los drops originales, oro y su RNG pasan por el backend anterior sin sustitución. Cuero, placas, caparazón y `pinza_gigante` mantienen su uso propio; no se convierten en el ingrediente reservado. Wren no los desvía a su bolsa de ingredientes raros.

Los nuevos cortes no se incorporan a `MATERIALES_VENTA`: no hay venta ni consumo como poción. Tras completar ese encargo el corte adicional queda desactivado permanentemente, aunque el inventario vuelva a cero. Sólo se restan las dos unidades confirmadas; no se borran otros materiales ni sobrantes legítimos anteriores. No hay recompensa extra de oro, EXP, niveles, curación o reclutamiento por repetir el menú.

## Cocinar, compartir y recordar

El menú del nodo permite escuchar/aceptar, consultar cantidades y preparar al tener ingredientes. Una confirmación anuncia consumo y UNA tanda para preparar/compartir. Conservar por ahora vuelve al menú, sin cobrar. Se revalidan lugar, horario, presencia del solicitante y estado antes de consumir, sin cantidades negativas ni entregas duplicadas.

La escena presenta a Greta o Coral con Kael y, cuando realmente está disponible/seleccionado o ya presente allí, un compañero. Theron tiene prioridad culinaria sin obligarlo a trasladarse desde otro lugar. El encargo recuerda la comida después sin repetir recompensa o tiempo.

La fórmula con ingrediente/cantidad se registra en el diario real y queda aprendida en estado persistente. No es sólo un título ni una promesa de imagen. Esto es un sistema de encargos de comida una vez por partida; no se declara un backend general de recocinado ilimitado ni un minijuego animado de cocina.

Combate/asalto y la acción obligatoria de historia tienen prioridad. Un solicitante muerto/cautivo no reaparece para cocinar. Una rama que pierde al solicitante puede dejar el encargo inaccesible, sin bloquear la campaña ni resucitarlo.

## Guardadas y traducción

`cocina_encargos_estado` conserva órdenes, recetas aprendidas, día de preparación y la tanda pagada. Se normaliza al iniciar/cargar, con estructuras revertibles anidadas y campos futuros preservados. Se incorpora al progreso portable real. Pagar la misma tanda tras cargar devuelve falso y no avanza de nuevo el reloj.

Diálogos, títulos, nombres/descripciones de los dos ingredientes y fórmula nueva tienen ES/EN. No se afirma traducir aquí todo el HUD heredado: Herramientas/F10 y otros rótulos generales siguen en A21.

## Verificación del tramo

- 15 pruebas puras finales; lint exit0. Queda aviso focal de prioridad init1920 y advertencias globales existentes, no «lint limpio».
- Full ES/EN: seis acciones reales de pantalla de mundo y catorce selecciones de menú por idioma; cinco formaciones completas por idioma, dos cargas observadas (aceptado/finalizado). En cada idioma hay un combate antes de aceptar sin corte y los cuatro de recogida con su unidad real.
- Salvedad ES: la primera selección de arena fue demasiado laxa y tres combates reales se iniciaron directamente en `plaza`. Sirven para botín/flujo, NO para demostrar caza natural en bosque. EN corrigió ese criterio y ejecutó esas tres formaciones en `bosque_gris`; ambos idiomas usaron `rov_exterior` para los cangrejos. No se alteró fauna de producción.
- Suplementos finales ES/EN: cinco acciones de mundo y trece de menú por idioma, ingrediente preexistente sembrado explícitamente, rechazo/cancelación sin coste, lugar incorrecto y solicitante muerto bloqueados, fórmula real del diario y una carga observada por idioma. Un objeto enemigo preparado muerto prueba el callback post-entrega contra el botín legado; NO se cuenta como batalla o victoria.
- Las selecciones ejecutan acciones `Return` de pantallas realmente renderizadas, no son clics físicos de ratón.
- La versión full previa al pulido textual está archivada con SHA idéntico al registrado. Después sólo se añadió la fórmula legible al diario y se corrigió el rótulo de cancelar; esos caminos finales se probaron en los suplementos, sin repetir combates intactos.

Fixtures de día/nodo/party inicial nivel18 preparadas: no recorrido natural desde partida nueva ni balance de nivel4. Tampoco certificación de todos los saves publicados. Smoke posterior importó los dos módulos realmente instalados.

## Visual y pendiente

Las caras están separadas y el texto de diálogo es legible. Los toasts rápidos de botín pueden cubrir parte de la cara izquierda, visible en las capturas full; queda registrado para A22, no escondido para dar apariencia de pulido. Sin ese toast, el suplemento muestra composición utilizable. Cesta/jarra/libro y escalas diferentes son de sprites existentes y NO obtienen aprobación P01 por usarlos aquí. Cero arte nuevo, animación de cocina o CG del álbum prometidos.

No se reinició la partida visible ni se verificó activación de código en ella. No se tocaron combate09/final69 ni paquete B. Música sigue condicionada al cierre anterior completo.

## Código y evidencia

`game/99_encargos_cocina_20261031.rpy`, `game/python-packages/encargos_cocina.py`, `cocina_guion.py`.

Evidencia: `/home/gerardo/.hermes/work/braviestale-cierre-20261031/A11-cocina/CIERRE-TRAMO.json`, `APLICACION.json`, `SMOKE-INSTALADO.json`, `RUNS.json`, `PURE-CIERRE.json`, `LINT-CIERRE.txt`. La wiki se actualiza en Markdown; no se afirma reconstruir o reparar SQLite/índice web.

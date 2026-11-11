# Propuestas de investigación de mecánicas — registro incremental

Estado: PROPUESTAS DE TRABAJO, NO CANON, NO IMPLEMENTADAS, NO AUTORIZADAS PARA DESARROLLO. Cada decisión sobre personajes, sucesos y consecuencias requiere revisión del autor. Este archivo es nuevo y no sustituye ni modifica el registro `15_ideas_galgames_ff9.md` de G01–G32. La investigación de referencia y sus fuentes están en `/home/gerardo/.hermes/documentacion/braviestale-investigacion-mecanicas/`. Lectura del código estática; no se han probado estas rutas en partida. Recuento inicial: 10, todavía por debajo de las 50 solicitadas.

## M01 · La procedencia de una observación del bestiario
- Escena o sistema: ficha de criatura y notas de viaje.
- Decisión/interacción: tras recibir un testimonio, el jugador puede guardarlo como «alguien comentó», no como diagnóstico infalible; puede omitirlo.
- Consecuencia propuesta: una observación directa posterior puede coexistir con el testimonio sin borrar su origen. No cambia daño ni añade hechos de especies por sí sola.
- Existente aprovechable: `game/13_bestiario.rpy:154,191,325–357` escribe ficha, construcción y capas de descubrimiento; `game/12_diario.rpy:64` agrega entradas. La conexión exacta está por auditar.
- Riesgos: spoilers, adjudicar falsedad involuntaria a un personaje o duplicar capas ya existentes. Contraste: G10 trata una deducción colectiva; M01 trata trazabilidad de una ficha.

## M02 · Aviso de cansancio del reloj antes de dormir
- Revisión posterior: el menú ya dice «Quedarnos hasta la mañana» y ofrece «Seguir el camino» en `game/69_convivencia_companeros.rpy:103–114`. La idea original no debe contarse como nueva sin demostrar una diferencia de interfaz no cubierta.
- Escena o sistema: descanso voluntario en casa o refugio.
- Decisión/interacción: antes de confirmar, leer que se avanza hasta la mañana y decidir si permanecer o seguir el camino.
- Consecuencia propuesta: al aceptar, el avance usa el reloj existente; al cancelar, no cambia el tiempo. Solo advertir de plazos concretos si existe información fiable para hacerlo.
- Existente aprovechable: `game/69_convivencia_companeros.rpy:99–115` ya presenta la elección, restaura y avanza hasta la mañana; el trabajo propuesto sería hacer más explícito su coste.
- Riesgos: duplicar un aviso existente, anunciar vencimientos sin evidencia o interrumpir escenas. Contraste: G29 propone escenas durante pausas; M02 trata claridad previa del paso temporal.

## M03 · Tres formas de cerrar un aviso público
- Escena o sistema: tablón o aviso de camino, solamente en un nodo que se compruebe disponible.
- Decisión/interacción: al leer una advertencia ya redactada, elegir dejarla visible, pedir una aclaración a su autor si está presente o volver después; no se modifica el texto sin autorización diegética.
- Consecuencia propuesta: la aclaración añade un subtítulo atribuido al autor; dejarlo o regresar no cambia la seguridad real ni otorga recompensa.
- Existente aprovechable: avisos de exploración en `game/65_campana_nodos.rpy:93–107` y registro de texto en `game/12_diario.rpy:64`. Falta seleccionar un aviso con autor y presencia compatibles.
- Riesgos: crear un NPC autor inexistente o duplicar G09 sobre transmisión de advertencias. Se distingue por la edición atribuida de un aviso existente; debe descartarse si el contraste exhaustivo demuestra duplicación.

## M04 · Una nota que no haga público el contenido de la carta
- Escena o sistema: encargo de la carta de Elric a Ysolda.
- Decisión/interacción: al consultar el objetivo, elegir entre leer el siguiente paso práctico o cerrar el diario; no aparece automáticamente el contenido íntimo.
- Consecuencia propuesta: el diario registra solamente el estado de entrega conocido. La respuesta de Ysolda sigue siendo la escrita, sin promesa inventada.
- Existente aprovechable: `game/88_encargos_aldea.rpy:123–179` contiene petición, revisión y entrega; `game/12_diario.rpy:116–157` registra fases de misión.
- Riesgos: duplicar el comportamiento actual o alterar accidentalmente el diálogo. Relación: variante de G11 sobre confidencias; se conserva como aplicación concreta, excluida del cómputo de ideas independientes hasta decidir si se fusiona con G11.

## M05 · Elegir cuándo escuchar una pieza del teatro
- Escena o sistema: sala de música del teatro.
- Decisión/interacción: al iniciar la reproducción, elegir escucharla ahora o volver sin iniciarla; si se escucha, poder detenerla explícitamente.
- Consecuencia propuesta: la elección no modifica la trama ni la afinidad y respeta el audio del mundo al salir.
- Existente aprovechable: `game/77_ocio_teatro_casino.rpy:99–114,376–384` declara lista, reproducción y pantalla de música; hay que comprobar su interfaz y restauración actual.
- Riesgos: duplicar botones ya disponibles o interrumpir música de escenas. G21/G32 abarcan ocio, pero esta propuesta es control de reproducción y salida accesible, no otra escena de convivencia.

## M06 · Un dato que Bram decide no completar
- Escena o sistema: consulta opcional a Bram sobre una prueba de armas.
- Decisión/interacción: tras leer qué derrotas cuentan, preguntar «¿debo usar magia?» o cerrar; Bram repite el límite ya escrito sin introducir una nueva regla.
- Consecuencia propuesta: el jugador recibe un ejemplo de lo que no cuenta, sin iniciar una prueba ni gastar una tanda solo por consultar.
- Existente aprovechable: `game/88_encargos_aldea.rpy:112–120` ya dice que deben ser derrotas propias sin magia; `game/99_forja_vinculos_20261031.rpy:76` define interacción de ayuda de Bram.
- Riesgos: hacer hablar a Bram desde un nodo donde no está o duplicar literalmente su explicación. Comparar con G05 y RPG-05/RPG-11: registrar como una sola mejora de onboarding, no tres ideas independientes.

## M07 · Una ficha de apoyo antes de la técnica combinada
- Escena o sistema: selección de técnica combinada.
- Decisión/interacción: antes de confirmar, consultar qué participantes y costes reales exige; el jugador puede regresar sin ejecutar.
- Consecuencia propuesta: elección informada sin predicción falsa de daño; si un participante deja de estar disponible, se vuelve a validar.
- Existente aprovechable: `game/15_tecnicas_combinadas.rpy` y `game/99_ayuda_acciones_combate.rpy:77` contienen sistema y ayuda a auditar.
- Riesgos: mantener dos cálculos incompatibles, revelar aliados ocultos o presentar una interfaz redundante. Contraste: no corresponde a las escenas sociales de G01–G32.

## M08 · Un resultado de análisis que admita incertidumbre
- Escena o sistema: bestiario después de un encuentro.
- Decisión/interacción: elegir anotar «no hubo daño con este ataque» sin concluir que la criatura es inmune al elemento.
- Consecuencia propuesta: la nota queda como observación limitada, y un análisis posterior puede aclararla; no modifica estadísticas.
- Existente aprovechable: `game/13_bestiario.rpy:325–357` declara descubrimiento, análisis, derrota y cálculo de capas.
- Riesgos: duplicar M01; mezclar un efecto temporal con una propiedad permanente. Se presenta como variante técnica de M01 y queda excluida del conteo independiente.

## M09 · Lectura segura de una escena entre compañeros
- Escena o sistema: escenas opcionales de convivencia entre compañeros.
- Decisión/interacción: tras acceder a una escena disponible, permitir continuar o volver antes de iniciarla; no convocar personajes ausentes.
- Consecuencia propuesta: al volver, no se marca la escena como vista ni avanza el tiempo; al continuar, usa el disparador existente.
- Existente aprovechable: `game/69_convivencia_companeros.rpy:86–97,117–129` selecciona y llama escenas; hay que verificar si ya existe salida previa.
- Riesgos: duplicar interfaz; marcar como leída antes de elegir o permitir repetición que ya estaba limitada. G23 trata compañeros que se ayudan sin Kael; M09 es accesibilidad y reversibilidad del acceso, no otra escena de ayuda.

## M10 · Mostrar qué parte de una receta ya está cubierta
- Escena o sistema: resumen de un encargo de cocina antes de aceptar o preparar.
- Decisión/interacción: consultar la cantidad disponible del ingrediente del encargo y escoger preparar o volver.
- Consecuencia propuesta: al cancelar no se consume ingrediente ni tanda; al confirmar se usan las reglas vigentes del encargo. No se promete reserva exclusiva de ingredientes para varias misiones.
- Existente aprovechable: `game/99_encargos_cocina_20261031.rpy:27–49,63–66,108–144` contiene validación, fórmula y flujo; ya muestra cantidades, por lo que primero debe comprobarse si esta mejora aporta algo.
- Riesgos: duplicación, impresión engañosa de reserva, consumo antes de confirmación. G06/G17 abordan escenas de cena, no el resumen de ingredientes. La propuesta se elimina si la revisión de interfaz confirma que ya está cubierta.

## Cómputo provisional

Hay 10 entradas registradas, de las cuales M04 y M08 se identificaron como variantes; M06 y M10 siguen sujetas a deduplicación con lo existente. Por tanto no hay 10 ideas independientes verificadas y faltan al menos 42 para el objetivo de 50. El contraste integral de G01–G32 y la revisión transversal de propuestas 01–14 permanecen pendientes.

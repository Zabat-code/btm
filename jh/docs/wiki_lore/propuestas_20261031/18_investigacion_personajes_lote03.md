# Propuestas BTM · escenas de personaje y sistemas narrativos

Estado: PROPUESTA; NO CANON, NO IMPLEMENTACIÓN NI AUTORIZACIÓN DE DESARROLLO. Fuente BTM: lectura estática de los `.rpy` citados; no se han probado disparadores, otras capas de guion ni compatibilidad con todas las rutas. Todo diálogo nuevo y sus consecuencias requieren revisión del autor. Este archivo no modifica ni reemplaza G01–G32.

## P01 · El borrador que conserva el error de Theron
- Escena o sistema: notas de investigación de Theron tras su aprendizaje en Quazelia.
- Decisión/interacción: Kael pregunta si debe apartar una hoja con un modelo equivocado o dejarla junto a las nuevas notas; Theron decide cómo conservarla.
- Consecuencia propuesta: si el personaje acepta, el diario puede registrar que el modelo se revisó; la hoja anterior se conserva como historial y no se presenta como teoría vigente.
- Existente aprovechable: `game/53_arcos_theron.rpy:38–48,52–64` escribe el reconocimiento de error y la revisión de notas.
- Riesgos: repetir G15 (revisar una decisión con nueva información); considerar caso específico de esa idea, no incremento independiente. No inventar una fórmula.

## P02 · Citar una idea sin adjudicarla a quien la copia
- Escena o sistema: discusión sobre autoría en el arco de Theron.
- Decisión/interacción: cuando se revise un documento ya conocido, escoger si preguntar quién hizo una anotación o dejar el asunto para después.
- Consecuencia propuesta: la ficha del documento distingue autoría confirmada, añadidos y autor desconocido; no adelanta el resultado con Occam.
- Existente aprovechable: `game/53_arcos_theron.rpy:4–20,70–96` escribe su disputa y desenlaces de autoría.
- Riesgos: revelar una acusación que Kael aún desconoce o fijar autor de notas no documentado; solapa N18/ROL-09 si se implementa como el mismo metadato, aunque su contexto narrativo sea distinto.

## P03 · Describir una maniobra sin quitar el mérito a Ree
- Escena o sistema: aprendizaje de vuelo de Theron en Quazelia.
- Decisión/interacción: después de una lección ya vista, Kael puede preguntar a Ree qué instrucción dio o a Theron qué entendió; ninguna respuesta altera la lección.
- Consecuencia propuesta: dos perspectivas sobre un momento compartido, sin contradecir qué hizo cada uno ni generar una habilidad nueva.
- Existente aprovechable: `game/53_arcos_theron.rpy:52–67` escribe intercambios concretos entre Ree y Theron.
- Riesgos: diálogo repetitivo y conocimiento indebido de una clase que Kael no presenció. Comparar G10 (colaboración) y G15 (rectificación), pero aquí la función es atribuir contribuciones; revisar su independencia.

## P04 · Un resultado de formación que no sea un examen perfecto
- Escena o sistema: prácticas de vuelo de Theron.
- Decisión/interacción: el jugador puede pedirle que describa una maniobra que corrigió o preguntarle qué falta por practicar.
- Consecuencia propuesta: ambas opciones reconocen aprendizaje incompleto; no cambian la capacidad de pilotaje ni desencadenan un vuelo adicional.
- Existente aprovechable: `game/53_arcos_theron.rpy:61–67` muestra corrección de una maniobra y reconocimiento de límites.
- Riesgos: solapar P03 o G24; contar solo una si el contenido final resuelve la misma conversación. No introducir accidente no documentado.

## P05 · Una cuenta de casa que no revele gastos íntimos
- Escena o sistema: cuentas en casa de Wren.
- Decisión/interacción: Kael pregunta qué tarea externa puede asumir o deja que Wren revise sus propias cuentas; no examina importes privados sin permiso.
- Consecuencia propuesta: si hay una tarea ya existente, Wren puede asignarla o declinar; el importe concreto no se convierte en objetivo genérico de recaudación.
- Existente aprovechable: `game/52_arcos_wren.rpy:15–30` enumera medicinas, comida, libros, ingredientes y cuentas, y muestra su sobrecarga.
- Riesgos: convertir la pobreza o enfermedad de Ralf en minijuego o asegurar recursos sin código. Comparar G22 (ayuda con condiciones): esta es una aplicación específica, excluir si se considera duplicada.

## P06 · Que Ralf elija una pregunta sobre su proyecto
- Escena o sistema: cuaderno de pesca de Ralf antes del cierre de su arco.
- Decisión/interacción: Kael pregunta por el dibujo o deja que Ralf decida si quiere enseñarlo. Ralf puede cambiar de tema.
- Consecuencia propuesta: la conversación registra solo que se compartió o se reservó el dibujo; no fuerza una salida ni define si atrapa algo.
- Existente aprovechable: `game/52_arcos_wren.rpy:25–31` presenta el pez dibujado y el flag del proyecto.
- Riesgos: requerir que Ralf esté vivo y en etapa válida; convertir su deseo en una cura o una meta obligatoria. G02 y G26 cubren promesas y preferencias, pero no deben inferirse aquí.

## P07 · Una salida que termina cuando Ralf lo pide
- Escena o sistema: visita al muelle que ya aparece en el arco de Wren.
- Decisión/interacción: si el jugador participa en una expansión futura de la visita, puede preguntar una vez si quieren volver o aceptar que Ralf avise por sí mismo.
- Consecuencia propuesta: ambos caminos respetan su decisión sobre cuándo terminar; no hay penalización por necesitar descanso.
- Existente aprovechable: `game/52_arcos_wren.rpy:36–57` escribe que él elige el muelle y acuerda avisar si se cansa.
- Riesgos: añadir control de Kael sobre una escena que actualmente protagonizan Wren y Ralf; duplicar G25 sobre cómo acompañar. Registrar como variante, no idea independiente.

## P08 · Revisar qué significa «sin hacer nada»
- Escena o sistema: momento de reposo de Wren y Ralf.
- Decisión/interacción: si Kael no está presente, el jugador puede observar una escena breve sin seleccionar por ellos; si el jugador interviene, solo puede marcharse silenciosamente.
- Consecuencia propuesta: no se añade curación ni se modifica el desenlace; la decisión preserva el tiempo de intimidad de ambos.
- Existente aprovechable: `game/52_arcos_wren.rpy:62–104` escribe la petición de Ralf y dos destinos condicionados.
- Riesgos: invadir o debilitar una escena de despedida, romper guardas de vida y bendición. Se recomienda no implementarla sin decisión específica del autor; puede duplicar G29 sobre escenas laterales.

## P09 · Preparar una caja sin afirmar qué medicina necesita alguien
- Escena o sistema: atención de Mira en el barrio de refugiados.
- Decisión/interacción: Kael ofrece ordenar frascos por etiquetas ya existentes o apartarse para no estorbar; Mira dirige la tarea.
- Consecuencia propuesta: se despeja espacio o se conserva la distribución previa; no se cura a nadie automáticamente ni se alteran inventarios de objetos.
- Existente aprovechable: `game/50_arcos_mira.rpy:14–21` la muestra limpiando barro y buscando frascos bajo presión.
- Riesgos: trivializar una urgencia, inventar diagnóstico y etiquetado, o solapar G22 sobre ayuda condicionada. La posibilidad de participar debe depender del ritmo de la escena.

## P10 · Preguntar qué dato médico puede anotarse
- Escena o sistema: notas de atención de Mira.
- Decisión/interacción: antes de dejar una ficha legible en un lugar compartido, preguntar qué información es necesaria para el cuidado y cuál debe quedar privada.
- Consecuencia propuesta: se guarda una nota pública mínima acordada o ninguna; no se divulga el diagnóstico completo.
- Existente aprovechable: `game/50_arcos_mira.rpy:14–21` y `game/69_convivencia_companeros.rpy:169–177` muestran cuidado y corrección de una nota según lo que Sable quiere que figure.
- Riesgos: convertir a Mira o Sable en portavoces genéricos de privacidad; respetar si Kael presenció la conversación de Sable. Se relaciona con G11: propuesta de aplicación concreta, no idea independiente sin contrastar.

## P11 · Una pausa que no borre el daño anterior
- Escena o sistema: casa de Mira después de la recuperación de Miranda, si se cumplen sus flags.
- Decisión/interacción: proponer una visita corta o dejar a madre e hija sin interrupción.
- Consecuencia propuesta: una respuesta breve reconoce que hay cosas que no vuelven; ninguna opción resucita a Aldric ni elimina secuelas.
- Existente aprovechable: `game/50_arcos_mira.rpy:35–56` escribe condiciones de recuperación y sus límites.
- Riesgos: contradecir el ritmo emocional, sobreexplicar el duelo y solapar G07 sobre vida después de una reconciliación; requiere aprobación expresa de escena.

## P12 · El objeto de trabajo y la flor no son la misma herencia
- Escena o sistema: forja de Bram y recuerdo de Diara.
- Decisión/interacción: Kael puede preguntar por la herramienta que Bram usa o por la flor ya vista; Bram decide cuánto contar.
- Consecuencia propuesta: la herramienta remite al oficio y la flor a un recuerdo distinto; no se atribuye automáticamente el arma o la flor a otra persona.
- Existente aprovechable: `game/56_arcos_bram.rpy:4–13` describe flor junto al banco; `:39–50` separa arma y visita a la tumba.
- Riesgos: atribuir al objeto un origen no documentado, repetir G05 o convertir la pérdida en objeto coleccionable. Solo se puede escribir tras cotejar el canon de Diara.

## P13 · Distinguir una audición de una plaza conseguida
- Escena o sistema: decisión de Bram y Thrain sobre la herrería real.
- Decisión/interacción: después de elegir quién se presenta, el jugador puede preguntar cuál es el siguiente paso o dejar que cada herrero prepare el viaje.
- Consecuencia propuesta: se registra una candidatura o intención, no una victoria ni un nombramiento. No se cambia quién quedó en Ciudadela según la rama.
- Existente aprovechable: `game/56_arcos_bram.rpy:54–76` contiene dos opciones y flags diferentes.
- Riesgos: afirmar un resultado no escrito, invalidar la otra rama o prometer un viaje que no existe. Comparar G19 (preparación antes de separación); marcar como variante si la escena se centra en despedida.

## P14 · Una copia legible sin mover el original
- Escena o sistema: documentos del sótano de Bram.
- Decisión/interacción: con permiso de Bram, Kael puede copiar un título verificable o dejar los papeles intactos.
- Consecuencia propuesta: el diario incluye un índice mínimo, no reproduce acusaciones nuevas ni mueve los objetos originales.
- Existente aprovechable: `game/56_arcos_bram.rpy:15–25` menciona herramientas, insignias, documentos y recuerdos; `game/12_diario.rpy:64` agrega notas.
- Riesgos: titular un documento que el guion no identifica, anticipar información secreta y duplicar N18 sobre procedencia. Requiere selección manual del documento.

## P15 · Aviso de límites de testimonio del bestiario
- Escena o sistema: ficha que mezcla observación de Kael con texto técnico.
- Decisión/interacción: escoger leer la nota en voz de Kael o los datos mecánicos revelados.
- Consecuencia propuesta: ambos apartados muestran su fuente y no transforman una interpretación personal en verdad universal.
- Existente aprovechable: `game/59_fauna_norte.rpy:19–26` usa `NOTAS_KAEL`; `game/13_bestiario.rpy:125–138` genera texto de afinidad.
- Riesgos: duplicado de M01/FANTASÍA-13; registrar para diseño pero contar solo una de las tres variantes.

## P16 · Evitar que la preparación cobre dos veces
- Escena o sistema: escena opcional de forja con coste temporal.
- Decisión/interacción: antes de aceptar, mostrar si ocupa una tanda; después de aceptarla, permitir continuar o cancelar solo si el contrato lo admite.
- Consecuencia propuesta: la escena no cobra dos veces cuando el reloj ya se movió; si no puede cancelarse sin perjuicio, explicarlo antes.
- Existente aprovechable: `game/78_tandas_actividad.rpy:64–86` concilia costes y evita cargos duplicados; `game/99_forja_vinculos_20261031.rpy:39–49` inicia y paga escenas.
- Riesgos: duplicar ROL-08/M02, ignorar modo de prueba o guardar a mitad; no contar independientemente. No proponer insertar un avance directo adicional.

## P17 · Evitar que una pausa aparezca durante un rescate
- Escena o sistema: oferta de pausas de viaje.
- Decisión/interacción: explorar el nodo durante una misión urgente sin mostrar actividades incompatibles; fuera de la urgencia el jugador puede consultarlas.
- Consecuencia propuesta: la actividad solo se ofrece cuando las guardas de la historia la permiten y no cancela el rescate.
- Existente aprovechable: `game/99_pausas_viaje_20261031.rpy:21–28` construye contexto y evalúa eventos; `game/78_tandas_actividad.rpy:64–67` aplaza tratamiento temporal durante asalto.
- Riesgos: ya existir las guardas necesarias; una inspección de código no prueba que todos los rescates estén cubiertos. Esto es una condición de QA, no una nueva escena para sumar a 50.

## P18 · Un resultado de duelo sin dar por muerto al objetivo
- Escena o sistema: combate contra fauna del norte.
- Decisión/interacción: después de una acción cuyo resultado no implica una muerte confirmada, el jugador puede consultar el registro de lo ocurrido o continuar.
- Consecuencia propuesta: el registro usa el verbo exacto de la resolución del combate, sin convertir «se retiró» en «murió».
- Existente aprovechable: `game/59_fauna_norte.rpy:41–50` trata objetivos y daño; `game/12_diario.rpy:64,89` registra texto. El resultado final de cada encuentro está sin auditar.
- Riesgos: inventar retirada que el motor no permite o atribuir muerte/vida sin evidencia; no escribir un texto concreto antes de trazar el resultado real.

## P19 · Franja conocida sin prometer un horario exacto
- Escena o sistema: agenda de un servicio regional.
- Decisión/interacción: consultar si el servicio del nodo está abierto ahora o regresar.
- Consecuencia propuesta: la respuesta usa el predicado vigente; si la próxima apertura no es calculable, no se indica una hora.
- Existente aprovechable: `game/80_comercio_regional.rpy:13–17` comprueba horario y servicio, con funciones de presencia en `game/03_tiempo.rpy:84–98`.
- Riesgos: duplicado de FANTASÍA-08 o visualización obsoleta; contar solo una mejora.

## P20 · Ver progreso sin hacer del vínculo una puntuación perfecta
- Escena o sistema: vista de un arco de compañero.
- Decisión/interacción: elegir leer acontecimientos que Kael ha presenciado o cerrar la ficha; no consultar escenas futuras.
- Consecuencia propuesta: el resumen no expone respuesta óptima, no inicia romance y no modifica afinidad.
- Existente aprovechable: `game/06_afinidad.rpy:8–21` contiene valores y umbrales; `game/12_diario.rpy:64,89` almacena texto. No se ha probado la cobertura de escenas ni su conocimiento por Kael.
- Riesgos: revelar escenas que solo conoce el jugador o duplicar G12/G28 y X03. Registrar como implementación potencial, no escena independiente.

## Control de independencia
P01, P04, P05, P07, P08, P10, P11 y P13 tienen posibles solapamientos señalados; P15–P20 son variantes, controles de QA o propuestas supeditadas al estado existente. No sumar estas veinte entradas al mínimo como si fueran veinte ideas nuevas. El cotejo completo con G01–G32 y propuestas 01–14 sigue pendiente.

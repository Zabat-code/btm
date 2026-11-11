# Propuestas BTM · gremio, escolta y orfanato

Estado: PROPUESTAS, no canon ni implementación autorizada. Evidencia basada en lectura estática del guion citado; no se ha verificado el runtime ni la cadena completa de funciones. Las alternativas no sustituyen la escena escrita ni añaden hechos al mundo. Las semejanzas con G01–G32 y otros candidatos se marcan para no inflar el recuento.

## R01 · Precisar qué se prometió en la escolta
Escena/sistema: entrega de informe de Silvan a Irene. Interacción: Kael puede leer los términos originales del contrato antes de informar o pasar directamente al resumen. Consecuencia propuesta: la pantalla distingue rocas anunciadas y captura de crías revelada; consultar no cambia la postura elegida ni la paga. Existente: `game/32_irene_gremio.rpy:24–29` describe encargo y cierre, `game/59_escolta_silvan.rpy:59–74` escribe la revelación y dos posturas. Riesgos: atribuir condiciones legales no escritas, duplicar texto ya presente o revelar la sorpresa antes de la cueva. Comparar G15 y ROL-11; propuesta de interfaz de este encargo, no nueva bifurcación.

## R02 · No registrar como muerto al lobo que se retira
Escena/sistema: informe final de la escolta. Interacción: consultar qué pasó con el lobo alfa o cerrar el diario. Consecuencia propuesta: el registro dice «se retiró herido», no «derrotado y muerto», y no concede materiales por esa criatura. Existente: `game/59_escolta_silvan.rpy:12–25,83–90` escribe retirada y exclusión de recompensa. Riesgos: ya existir texto correcto y duplicar P18; clasificar como verificación de continuidad, no idea independiente.

## R03 · Repetir una indicación de escolta sin reiniciar encuentros
Escena/sistema: regreso tras huida durante la escolta. Interacción: pedir al comerciante recordar cuál es el siguiente tramo o reanudar. Consecuencia propuesta: se muestra únicamente la fase persistida; ninguna opción reinicia encuentros superados ni cobra recompensa. Existente: `game/59_escolta_silvan.rpy:27–55,98–101` guarda etapas y retirada. Riesgos: usar mensajes posteriores a la revelación antes de ella o alterar `silvan_etapa`; es una aplicación concreta de G12/ROL-14.

## R04 · Pagar por el trayecto sin validar el negocio
Escena/sistema: Irene cierra la escolta. Interacción: escoger escuchar la explicación de Irene o finalizar la conversación. Consecuencia propuesta: el texto separa remuneración del trayecto terminado y registro del riesgo omitido; no obliga a Kael a cambiar `silvan_postura`. Existente: `game/32_irene_gremio.rpy:24–29` ya escribe ambos aspectos. Riesgos: duplicar literalmente el cierre y dar apariencia de nueva consecuencia; descartar si no agrega información significativa. Relación con R01, no contar doble.

## R05 · Una advertencia no declara seguro todo el camino
Escena/sistema: cierre del contrato del cíclope. Interacción: consultar la nota de la patrulla o continuar. Consecuencia propuesta: se identifica solo la amenaza concreta resuelta, sin suprimir todos los encuentros de la ruta. Existente: `game/32_irene_gremio.rpy:45–50` escribe esa salvedad. Riesgos: repetir exactamente la respuesta de Irene o modificar generación de enemigos por accidente; posible control de precisión más que propuesta nueva.

## R06 · Recibo que no exponga datos de terceros
Escena/sistema: recuperación del registro robado. Interacción: Kael puede entregar el cuaderno sellado directamente o pedir a Irene confirmar recepción sin abrirlo. Consecuencia propuesta: la constancia acredita entrega, no revela pagos ajenos ni inventa titulares. Existente: `game/32_irene_gremio.rpy:31–36` explica sensibilidad de solicitudes y pagos. Riesgos: inventar un sello de privacidad o duplicar G11/M04; no contar como propuesta independiente de confidencia sin una escena nueva realmente diferenciada.

## R07 · Una descripción de acompañamiento sin asumir diagnóstico
Escena/sistema: visita a Milo en el orfanato. Interacción: antes de preguntarle sobre síntomas, Kael puede escuchar su historia o permanecer en silencio. Consecuencia propuesta: Milo elige cuánto cuenta; ninguna opción sustituye consulta médica. Existente: `game/59_orfanato_historias.rpy:49–79` ya tiene escuchar, consultar a Nerea y quedarse. Riesgos: esto ya está escrito y puede ser duplicado íntegro; no contabilizar como propuesta y usarlo como ejemplo de mecanismo presente en código.

## R08 · Distinguir entrega del tratamiento y seguimiento
Escena/sistema: progreso de `milo_ventana`. Interacción: consultar si el frasco fue entregado o si ya ocurrió la visita posterior, y cerrar la ficha. Consecuencia propuesta: el diario no dice «curado» al entregar; la descripción se basa en el día y estado real. Existente: `game/59_orfanato_historias.rpy:31–40,49–55,94–110` separa entrega, seguimiento y alivio sin promesa de cura. Riesgos: duplicar las líneas actuales, manejar guardados antiguos sin día; control de exactitud de G12, no escena nueva independiente.

## R09 · Pedir permiso para mostrar un dibujo
Escena/sistema: dibujo de Milo ya obtenido. Interacción: si Kael considera mostrárselo a otra persona, primero pregunta a Milo o decide guardarlo. Consecuencia propuesta: solo se comparte si él está disponible y acepta; no se identifica ni promete reencontrar a sus padres. Existente: `game/59_orfanato_historias.rpy:15–18` identifica el dibujo; `:56–72` presenta recuerdos de la caravana. Riesgos: el origen o la entrega del dibujo requiere trazar el resto del archivo; aplicar guardas de conocimiento y edad sin infantilizarlo. G11 trata confidencia; este caso es variante y no debe contarse si repite su interacción.

## R10 · Una actividad de ventana que no sea prueba médica
Escena/sistema: juego de sombreros de Milo. Interacción: optar por continuar el juego ya habilitado o despedirse; no contar sombreros para medir si mejoró. Consecuencia propuesta: el juego conserva sus turnos y no concede curación, oro ni recompensa oculta. Existente: `game/59_orfanato_historias.rpy:78–89` ya escribe estas variantes. Riesgos: funcionalidad esencialmente existente y duplicación de G21/G27; no sumar como idea nueva.

## R11 · Separar un consejo de una orden profesional
Escena/sistema: consulta de Nerea sobre el preparado para Milo. Interacción: Kael puede pedir que Nerea explique qué debe transportar o simplemente aceptar sus instrucciones. Consecuencia propuesta: la administración queda en manos de Nerea; Kael no modifica dosis ni receta. Existente: `game/59_orfanato_historias.rpy:94–110` identifica a Nessa, a Nerea y el preparado. Riesgos: repetición de una escena ya escrita o introducir recomendaciones médicas; ninguna dosis nueva. Comparar G22 (ayuda con condiciones), probablemente variante.

## R12 · Un dibujo con fecha aproximada solo si se conoce
Escena/sistema: inventario narrativo del dibujo de Milo. Interacción: examinar la descripción actual o cerrar. Consecuencia propuesta: solo se añade una indicación de cuándo se recibió si el juego ya guarda esa fecha; de lo contrario se muestra «fecha no registrada». Existente: `game/59_orfanato_historias.rpy:15–18` define objeto y descripción; no se ha comprobado un campo de fecha. Riesgos: metadato falso, trabajo de migración innecesario o duplicar N12/N18; baja prioridad.

## R13 · Diferenciar volver al gremio y cobrar
Escena/sistema: contratos de Irene resueltos. Interacción: leer el objetivo «volver para cobrar» o cerrar el diario antes de visitar el gremio. Consecuencia propuesta: el estado no cambia a cobrado hasta ejecutar el flujo real de pago. Existente: `game/32_irene_gremio.rpy:91–96` distingue resuelto y recompensa pendiente; `:63–68` protege migración de encargos antiguos. Riesgos: la interfaz ya puede hacerlo; duplicar G12. Control de claridad, no nueva escena.

## R14 · Un aviso que enseñe recursos sin determinar equipo
Escena/sistema: aceptación del contrato de mantícora. Interacción: consultar el consejo de Irene sobre curas y retirada o aceptar sin verlo de nuevo. Consecuencia propuesta: la nota no compra objetos, equipa ni garantiza victoria. Existente: `game/32_irene_gremio.rpy:38–43` ya incluye orientación y recompensa. Riesgos: repetición, prometer una retirada que el combate concreto no soporte; verificar el miniboss antes de ofrecerla. Comparar R05/RPG-15.

## R15 · Una señal observada que no borre relatos contradictorios
Escena/sistema: informe de la sirena matriarca. Interacción: revisar cada testimonio ya descubierto o leer un resumen de lo compartido; no elegir cuál es verdad por mayoría. Consecuencia propuesta: se conserva la coincidencia y la discrepancia entre relatos sin generar víctimas nuevas. Existente: `game/32_irene_gremio.rpy:52–57` escribe que testimonios no coinciden en lo oído pero sí en seguir la voz. Riesgos: inventar testigos individuales que el texto no identifica; solapamiento con M01/G10/G12. Prioridad baja hasta localizar testimonios completos.

## Control
Estos quince registros amplían evidencia específica, pero R02–R08 y R10–R14 están marcados como controles, posibles duplicados o contenido existente; no son quince ideas nuevas para el mínimo. La investigación mantiene separados el inventario de candidatos y el número de propuestas originales verificadas. G01–G32 permanecen intactos.

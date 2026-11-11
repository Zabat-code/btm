# Maque y el orfanato de Ciudadela

## Autoridad

Idea autorizada por el autor el 30 de octubre de 2026. «Maque» conserva la grafía de la transcripción como nombre de trabajo. La referencia fonética wight/witch no se transforma en una taxonomía universal ni en una regla para todos los zombis.

Maque es un zombi longevo que recupera recuerdos y conciencia de lo que ha hecho. El recuerdo de haber comido personas le produce culpa, pero no lo lleva a dejar de perjudicar: rapta niños y consume su vitalidad, convencido de que mantenerlos alimentados es menos cruel. La historia confronta esa justificación; no la adopta como verdad ni ofrece niños como pago para aplacarlo.

No se establece que devore almas, impida el ciclo, sea parte de Destigio o cure a los cautivos por arrepentirse. Su magia de ocultación y la marca de rastro se limitan a las escenas de esta misión.

## Integración

### Un lugar al que volver — maque_lio

Lio, refugiado de Aldenbrock, espera a sus padres en el barrio de refugiados. El grupo puede volver después o acompañarlo al orfanato. Nerea le da alojamiento y el jugador investiga a su familia. Una testigo confirma la pérdida de sus padres durante el ataque y conserva un recuerdo de su equipaje. La noticia se comunica con Nerea presente; cerrar la misión no supone que termine su duelo.

No se mata a Rebeca ni a ningún NPC conocido para crear esta historia. Lio mantiene un diálogo contextual después de ser acogido y después del rescate. Su sprite propio queda pendiente; el acceso es una acción de texto en el mundo, no un retrato nuevo supuestamente aprobado.

### Las camas vacías — maque_camas

Precondiciones: orfanato abierto, llegada a Ciudadela, preparado de Milo entregado a Nerea (`milo_tratamiento == 'completada'`; no certifica curación total), problema del pan de Nico resuelto y Lio acogido con su historia inicial cerrada. La cadena se activa antes del asalto. Su rareza nace de estos requisitos, no de obligar al jugador a repetir tiradas aleatorias.

1. La primera noche posterior desaparece Milo.
2. Nerea informa de su ausencia; se investigan el pestillo y el testimonio contradictorio de los vecinos en la avenida.
3. La siguiente noche elegible desaparece Nico.
4. Se organiza una guardia y una marca rastreable. Lio queda protegido dentro: no se entrega voluntariamente como cebo.
5. Durante la guardia nocturna, una ilusión permite al agresor llevarse a Lio. Un guardia marca el saco y el grupo persigue el rastro.
6. El recorrido llega al cruce del Bosque del sur. La entrada escondida de Maque es distinta de la cueva de los libros de Ysolda; se reutiliza un fondo genérico existente, no su misión.
7. La cueva contiene un grupo de tres zombis y otro de dos arañas ponzoñosas. Se puede salir y volver sin regenerar salas ya despejadas.
8. Antes de enfrentar al jefe se interrumpe el foco que drena a los cautivos. No equivale a devolverles inmediatamente toda la fuerza perdida.
9. Los héroes priorizan sacar a los niños. Maque bloquea el paso, pero ya no cuenta su biografía frente al grupo. El lugar deja indicios indirectos sin descripción gráfica de víctimas anteriores.
10. El rescate devuelve a los tres al orfanato, cierra la misión y registra una recompensa una sola vez.

La marca sitúa el rastro: no transporta al grupo desde cualquier lugar. La persecución representa el desplazamiento hasta el bosque. La exploración de la cueva ocurre mediante su propio recorrido y menús, sin cambiar las rutas físicas de campaña.

### Un techo después del asalto — maque_refugiados

Después del asalto llegan al cuidado del jugador dos hermanos de una familia refugiada nueva: sus padres murieron durante la violencia del ataque. Se acompaña a los hermanos al orfanato y se registra dónde pueden encontrarlos sus conocidos. No se reutiliza arbitrariamente una familia establecida ni se fuerza otra tanda de secuestros después de cerrar Maque.

### Recuerdos posteriores al rescate — maque_testimonios

Después de una noche de descanso, en una visita diurna al orfanato y cuando los tres estén presentes, se ofrece una conversación opcional con Nerea. Milo recuerda a su padre y su sombrero; Nico habla del amigo del sueño; Lio distingue al amigo percibido del agresor que los llevó sin permiso. Una frase recordada sobre hambre y soledad permite al jugador inferir lo que los niños no exponen como conocimiento propio. Nerea no los interroga ni exige una versión común. No hay absolución, resurrección ni otro plano establecido.

La fecha de rescate y la visita se conservan al guardar/cargar. La conversación no repite recompensa ni vuelve a secuestrar. Una guardada cerrada antigua recibe campos aditivos sin inventar fecha histórica. Se pausa durante combate/asalto y no se ofrece tras el final. El requisito exacto de un día posterior y la cadencia del combate son convenciones técnicas, no nuevas reglas universales del canon.

## Combate

El jefe anuncia el robo de vida y después alterna un golpe que recupera PV según daño real, drenaje de PM, Sombra, parálisis física, veneno y confusión. Se copian entradas del catálogo real sin modificarlo globalmente. La magia consume PM y respeta Silencio; los golpes físicos siguen disponibles, y sin recursos usa drenaje físico como alternativa. Sueño NO se añade como estado de combate. Romper el foco libera del drenaje remoto a los cautivos, pero no elimina el robo por contacto a los combatientes. Se reutiliza el repertorio zombi existente y un sprite provisional del catálogo; no se integra automáticamente el concepto gráfico de El Arrullador.

El jefe tiene perfil propio y no aparece en encuentros aleatorios. No usa `sin_recompensa` para anular botín: ese atributo también afecta al tratamiento narrativo/no letal del combate. Su tabla declara explícitamente drops y oro; el cierre de misión tiene una recompensa idempotente separada.

## Compatibilidad y garantías delimitadas

- Estado nuevo serializable; cargar una guardada anterior inicializa campos sin ejecutar secuestros retroactivos.
- Los eventos respetan el avance por tanda y el salto de dormir hasta la mañana. Nunca se llevan dos niños en la misma noche.
- La segunda desaparición requiere la investigación inicial; la tercera requiere presenciar la guardia. No hay muertes automáticas por ausentarse varios días.
- Los desaparecidos dejan de mostrarse como NPC del orfanato. Al rescatarlos se recupera su horario normal, no una presencia permanente de noche.
- Si comienza el asalto mientras están cautivos fuera de Ciudadela, no se los contabiliza como civiles presentes dentro del orfanato. Los demás civiles conservan sus reglas.
- El progreso se incluye en guardadas nativas y en el estado portátil JSON. Se añade su campo a la lista permitida de forma idempotente después de init.

## Verificación realizada

Corte 31-10-2026: revisión narrativa y de repertorio integrada en las dos fuentes existentes con baseline y copias focales. 11 pruebas nuevas y 29 regresiones pasan también contra el módulo realmente instalado. Lint Ren'Py 8.5.3 de staging sale 0 sin avisos de este archivo; siguen avisos globales, incluidas prioridades de init fuera del rango recomendado. No equivale a lint global limpio.

Recorridos dirigidos ES/EN: acción real del nodo, tres noches, retirada, salas, rescate, visita de doce líneas, premio idempotente, save/load nativo observable y estado portátil. Esos combates de recorrido se abrevian en la fixture: NO prueban balance. El repertorio completo se ejerce por separado en el motor real; se comprueba aplicación efectiva de parálisis/confusión, caída a golpes físicos con PM insuficientes/Silencio y catálogo global intacto. En esa prueba mecánica los PV/PM de los héroes son elevados deliberadamente: tampoco es una batalla balanceada.

Además, un encuentro REAL sin abreviar por idioma desde una cueva preparada: grupo nivel 18 con protagonista/Mira/Theron descansados, jefe con 462 PV iniciales y máximos originales, cero llamadas al atajo de PV de QA. La IA automática consigue victoria y la escena real entrega rescate/premio. Es una comprobación focal de viabilidad, no campaña recorrida desde el inicio ni certificación global de dificultad.

Limitaciones visuales explícitas: sigue el caballero zombi provisional, no la figura encapuchada/enmascarada aprobada que aún debe localizarse y vincularse. El BG de combate sigue siendo una cueva genérica con cristales, no el cubacho de tierra definitivo. Lio no tiene sprite propio final. Las capturas rápidas muestran aviso de nivel sobre caras y solapamiento del grupo infantil; no se declara pulido artístico. El registro compartido de magia aún mezcla mensajes ES en EN: deuda A21 identificada, no traducción total aprobada.

No se reinicia la partida visible, no se instala ningún PNG ni fixture y no se certifican saves auténticos publicados. El gate Kael/Mira sigue cerrado; este trabajo no toca P02 ni duplica imágenes de combate de B.

Código: `game/99_maque_orfanato.rpy` y `game/python-packages/maque_estado.py`.
Regresión original: `tools/tests/test_maque_estado.py`.
Evidencia de aplicación, fuentes y seis informes nativos: `/home/gerardo/.hermes/work/braviestale-cierre-20261031/A16-maque/APLICACION.json` y `VALIDACION-FINAL.json`.

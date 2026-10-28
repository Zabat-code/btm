# Fuente F-e40cda454ee6

[Registro de fuentes](../README.md)

**Clasificación:** JH: documentado, no ratificado automáticamente.

**Ruta principal:** `/home/gerardo/Desktop/btm/jh/IDEAS_MISIONES_ROMANCE_DIALOGOS.md`

**SHA-256 del contenido original:** `e40cda454ee684502d98a0664e471a5bb5c3caa7a4eb0630e1cdda170851c5ae`

**Copias idénticas localizadas:**

- `/home/gerardo/Desktop/btm/jh/IDEAS_MISIONES_ROMANCE_DIALOGOS.md`
- `/home/gerardo/Desktop/btm/backups/JH_PARA_CHATGPT_20261004/01_CANON_ACTUAL/IDEAS_MISIONES_ROMANCE_DIALOGOS.md`
- `/media/gerardo/LINUX MINT2/btm/jh/IDEAS_MISIONES_ROMANCE_DIALOGOS.md`
- `/media/gerardo/LINUX MINT2/BRAVIESTALE_IDEAS_MISIONES_ROMANCE_DIALOGOS.md`

## Texto conservado

```text
# Braviestale: misiones, romance y conversaciones del grupo

Revisión: 1 de octubre de 2026. Estas propuestas son una lista de trabajo pendiente, salvo los sistemas indicados expresamente como existentes. Las recompensas son valores iniciales para balancear, no precios definitivos.

## Qué conviene aprender de Randel Tales

Revisé nuevamente los archivos locales de `/home/gerardo/Desktop/MIs proyectos./Randeltales-1.10.0-10-pc/game/Scripts/`:

| Archivo revisado | Dinámica observada | Adaptación a Braviestale |
|---|---|---|
| `Zones/Guild/Questboard/QuestMenu.rpy`, etiqueta `QuestBoard` | El tablón filtra contratos según progreso, nivel, compañía y fecha. | Irene explica qué hay disponible y por qué falta una condición. Evitar condiciones invisibles que parezcan un error. |
| `Zones/Guild/Questboard/Quests.rpy`, `questboardWallcrawler` y `questboardWallcrawler2` | La investigación puede preparar al jugador; un encargo repetido provoca preguntas y cambia su sentido. | Una plaga recurrente conduce a buscar su causa. La biblioteca ofrece preparación útil, sin exigir una estadística que bloquee toda alternativa. |
| `Characters/Thea/TheaTalking.rpy`, `theaTalkHome` | La conversación recuerda una lesión y el horario; aparecen expresiones y una pequeña escena de cuidados. | Tras un combate difícil, Mira o Wren comentan una herida y ofrecen ayuda. Una interacción corta puede demostrar cariño mejor que otra confesión. |
| `Characters/2+Characters/TheaDinners.rpy`, `petedinner` | Una cena cambia con los invitados y permite aclarar relaciones y malentendidos. | Cena con Bram, conversaciones de posada y compañeros que reaccionan a una relación ya establecida. Bram ocupa un papel familiar. |
| `Characters/Eve/EvelynVillage.rpy` | Los temas de charla remiten al torneo, a relaciones previas y al paso del tiempo. | Sable recuerda una derrota del Coliseo; Elyra diferencia una promesa reciente de un recuerdo de décadas. |
| `Storylines/EvelynStory.rpy` y `Mechanics/Time.rpy` | Progreso por etapas, banderas y franjas del día. | Separar capítulo, confianza, interés romántico y disponibilidad del personaje. Cada variable representa algo distinto. |

La recomendación es adaptar estos mecanismos con escenas y textos originales. Los ejemplos siguientes pertenecen al mundo de Braviestale. Las relaciones ya escritas tienen prioridad: Mira puede rechazar a Dorian; Lyanwe puede rechazar a Theron; un romance no borra esa decisión ni convierte a otro personaje en un premio.

## 10 misiones nuevas para el gremio

Cada encargo tiene una acción principal distinta y una prueba de cumplimiento para Irene. Las rutas de la Ciudadela conservan sus bloqueos: ninguna de estas misiones habilita cruzar el puente ni entrar en la casa de Karmilla.

### G01. El farol del regreso

**Inicio:** Irene recibe quejas de viajeros que se pierden cerca del acceso al puente, durante la tarde. **Juego:** revisar tres señales del camino, comparar el croquis con las marcas y recolocar un farol antes de volver. **Decisión:** usar el combustible escaso para un farol fuerte o dos luces pequeñas. **Consecuencia:** cambian los comentarios de los viajeros, sin abrir el puente. **Prueba y recompensa:** croquis corregido, 20 monedas y aceite. **Si sale mal:** volver de día permite corregir las señales; no se elimina la misión.

### G02. El puente no está listo

**Inicio:** un carpintero pide inspeccionar el acceso seguro al puente bloqueado. **Juego:** detectar tres problemas: unión podrida, cuerda desgastada y poste desplazado; consultar a Bram sobre la reparación. **Decisión:** informar la verdad o aceptar presión para declarar el paso seguro. **Consecuencia:** Irene rechaza el informe falso y exige corregirlo. **Prueba y recompensa:** informe con dibujos de Kael y 25 monedas. Se inspecciona desde este lado; el puente permanece cerrado hasta el evento de historia correspondiente.

### G03. Una entrega con dos nombres

**Inicio:** un paquete está dirigido a dos personas con apellidos casi iguales. **Juego:** entrevistar a ambas y contrastar el sello y la lista de productos. **Decisión:** entregar por intuición o buscar una tercera prueba en el registro. **Consecuencia:** una entrega equivocada exige recuperar el paquete y pedir disculpas. **Prueba y recompensa:** recibo correcto, 18 monedas y una respuesta de Mira sobre tomarse las entregas en serio.

### G04. La mina vuelve a enfermar

**Inicio:** después de limpiar una amenaza, trabajadores vuelven a presentar síntomas. **Juego:** recoger muestras de agua, revisar ventilación y comparar los síntomas con un libro. **Decisión:** cerrar provisionalmente el trabajo o mantenerlo mientras se investiga. **Consecuencia:** cambian la paga inmediata y la confianza del encargado; investigar sigue siendo posible. **Prueba y recompensa:** causa identificada, 40 monedas y materiales. Combate opcional al llegar a la fuente del problema; no contar muertes.

### G05. El testigo que no quiere hablar

**Inicio:** Irene necesita aclarar una pelea entre un comerciante y un guardia. **Juego:** reconstruir el orden de hechos a partir de tres testimonios y un objeto roto. **Decisión:** hacer pública la identidad del testigo o entregar su declaración de forma reservada. **Consecuencia:** el testigo puede volver a colaborar si se respetó su petición. **Prueba y recompensa:** informe consistente, 30 monedas. Si hay contradicciones, Irene señala qué falta investigar.

### G06. La bestia que protege algo

**Inicio:** un animal bloquea un sendero secundario. **Juego:** observar huellas y descubrir una cría atrapada; distraer al adulto y liberar la cría, o combatir si la situación empeora. **Decisión:** negociar el tiempo necesario con los viajeros o forzar el paso. **Consecuencia:** Kael añade una observación al bestiario según lo que vio. **Prueba y recompensa:** paso despejado, 28 monedas y una entrada del diario. Ningún desenlace requiere matar varias copias del animal.

### G07. La cuenta de los sacos

**Inicio:** faltan provisiones del almacén del gremio. **Juego:** comparar pesos, marcas de carros y registros; el problema combina un error de inventario y una venta no autorizada. **Decisión:** separar ambos hechos o acusar al primer sospechoso. **Consecuencia:** cambia quién se disculpa y quién recibe una sanción. **Prueba y recompensa:** lista corregida y explicación respaldada, 25 monedas. Usar una pantalla de selección de pruebas, no aritmética larga.

### G08. El concierto del mercado

**Inicio:** un músico no puede actuar porque perdió una pieza de su instrumento. **Juego:** localizar la pieza, encargar una reparación y escoger el momento adecuado para tocar sin interrumpir una ceremonia. **Decisión:** acompañar una canción alegre o una dedicada a quienes no volvieron. **Consecuencia:** dos versiones de la escena y del comentario de los compañeros. **Prueba y recompensa:** actuación realizada, 20 monedas y acceso a una charla musical en la posada.

### G09. Medicinas antes de la lluvia

**Inicio:** un envío debe llegar a un refugio dentro de la zona accesible. **Juego:** planear el recorrido y elegir cómo proteger tres frascos durante un incidente. **Decisión:** perder una parte de la paga para conseguir un recipiente seguro o ahorrar y aceptar el riesgo. **Consecuencia:** cambia la cantidad entregada, no una muerte automática fuera de pantalla. **Prueba y recompensa:** recibo con cantidad, hasta 35 monedas. Si se pierde un frasco, una segunda ruta permite completar el envío. Separar este encargo del ingrediente único para Ralf.

### G10. La exhibición sin humillación

**Inicio:** el Coliseo pide entrenar a una pareja de aspirantes. **Juego:** observar sus errores, seleccionar dos consejos y probarlos en un duelo no mortal. **Decisión:** ganar deprisa o permitir que ejecuten la maniobra practicada. **Consecuencia:** distintos comentarios y un encuentro posterior con los aspirantes. **Prueba y recompensa:** evaluación del instructor, 35 monedas la primera vez. Las repeticiones sirven para practicar y no duplican el premio.

## 10 misiones de historia para desarrollar los arcos

### A01. Wren: conservar el remedio

Después de la Alraune, preparar el siguiente lote exige distinguir una muestra sana de otra deteriorada. Ralf explica cómo le afecta el tratamiento. Wren decide el procedimiento médico; Kael ayuda con transporte y muestras. La elección relevante es dedicar tiempo a conservar el ingrediente o buscar un sustituto menos eficaz. Recompensa: progreso del tratamiento y una conversación de confianza, sin curación milagrosa ni reclutamiento automático.

### A02. Theron: quién escribió la corrección

Tras obtener el códice, comparar dos páginas y localizar a quien copió los registros. Theron descubre también un error propio y decide reconocerlo en su denuncia. La misión termina con un documento que demuestra autoría sin fingir que todas sus teorías eran correctas. Recompensa: acceso a una investigación posterior y disponibilidad para invitarlo al equipo. La biblioteca y el monasterio cumplen funciones diferentes.

### A03. Sable: una victoria que no sirve

Un organizador pide derrotar de forma humillante a un aspirante. Sable reconoce el mecanismo de explotación. Elegir cómo negarse, reunir un testimonio y organizar un duelo justo; combatir es una de las acciones, no el objetivo completo. Recompensa: nuevo evento del Coliseo y confianza de Sable. No resuelve su trauma con una sola victoria.

### A04. Dorian: esperar la apertura

Sable le encarga atravesar un circuito de entrenamiento sin atacar. Tres decisiones muestran cuándo esquivar, cubrir y esperar. Después hay un duelo corto con una condición clara: mantener al compañero a salvo. Recompensa: una maniobra defensiva o una escena de entrenamiento posterior, pendiente de balance. El éxito expresa aprendizaje, no superioridad romántica sobre Kael.

### A05. Mira: el pedido que no se puede cumplir

Una persona pide una cura que Mira todavía no conoce. Buscar información, consultar a Wren y decidir cómo explicar el límite sin abandonar al enfermo. El desenlace ofrece alivio parcial y seguimiento. Recompensa: experiencia y una charla sobre responsabilidad; no una relación amorosa a cambio de salvar a alguien.

### A06. Bram: el arma y la mano

Antes de una nueva partida, Bram ayuda a mantener el arma que entregó a Kael. Elegir materiales, comprender el desgaste y decidir entre reparar el arma original o guardar su empuñadura en otra. Recompensa: mantenimiento y recuerdo familiar. Sigue siendo el jugador quien equipa el arma. Bram no se convierte en ruta romántica ni en compañero permanente por esta misión.

### A07. Elyra: una habitación que quedó esperando

En su casa de Lumenia, revisar objetos dejados por su padre humano. Elyra elige qué conservar y qué devolver a otras familias. La misión incluye una visita y una carta, con una escena especial del cuarto al terminar. Recompensa: la casa cambia visualmente y se desbloquea una conversación sobre quedarse, sin borrar el recuerdo de Hernes.

### A08. Wren y Theron: una dosis no es una fórmula

Una investigación de Theron podría mejorar la conservación del remedio, pero Wren no acepta usarla directamente en Ralf. Hacer pruebas con muestras y comparar resultados. Kael media en el método, no impone a uno sobre el otro. Recompensa: receta documentada y cooperación entre ambos; probar en una persona sin comprobar nada no es la opción premiada.

### A09. Sable y Dorian: el nombre en la lista

Un cartel menciona a Roselia mientras Dorian busca otro torneo. Sable decide si quiere participar, corregir el anuncio o retirarse. El jugador averigua quién proporcionó el nombre y habla con ella antes de actuar. Recompensa: reconocimiento de su decisión y una escena de mentoría. Su pasado no se revela por conveniencia del protagonista.

### A10. El grupo: guardar un lugar en la mesa

Preparar una cena después de una misión difícil. Conseguir provisiones, distribuir tareas y elegir a quién preguntar antes de invitar a alguien del pasado. La composición del equipo cambia los diálogos. Recompensa: escena colectiva y recuerdos individuales; ninguna confesión obligatoria. Esta misión sirve también como cierre de capítulo y lugar seguro para el jugador.

## 10 variantes para arcos románticos

Aplicar únicamente a personajes adultos y a rutas compatibles con la historia. La amistad debe tener escenas y cierre propios. La afinidad no sustituye una invitación explícita; rechazar una relación no impide completar misiones ni acceder a habilidades fundamentales.

1. **Mira: empezar por conocerla.** Tres charlas sobre sus propias metas antes de una invitación. Un rato junto al agua es una primera cita, no la recompensa de sus entregas. Puede preferir amistad; Dorian conserva su arco independiente.
2. **Mira: hablar después del miedo.** Una misión difícil deja una conversación pendiente. Kael pregunta si quiere compañía, ayuda práctica o estar sola. La escena de intimidad emocional solo ocurre si ella la acepta; también hay seguimiento al día siguiente.
3. **Elyra: una promesa pequeña.** En lugar de prometer eternidad, acordar encontrarse en un lugar al terminar una tarea. La importancia está en cumplir una promesa corta dentro de una vida muy larga. Si Kael llega tarde, puede explicar lo ocurrido y reparar la confianza.
4. **Elyra: el pasado tiene sitio.** Si se decide habilitar esta ruta, una relación nueva reconoce a Hernes y no compite con un fallecido. El jugador puede acompañarla a un recuerdo o esperar fuera. La elección respetuosa no tiene que convertirse en romance.
5. **Sable: compañía sin interrogatorio.** Una noche tranquila después del Coliseo. Ofrecer comida o sentarse cerca; dejar que ella inicie el tema de su pasado. Una ruta amorosa, si se aprueba, avanza desde esa confianza y no desde forzar una revelación.
6. **Sable: desacuerdo sin ruptura inmediata.** Un conflicto sobre una pelea provoca distancia temporal. La reparación exige reconocer la decisión concreta que la afectó. No basta regalar objetos ni seleccionar siempre la respuesta amable.
7. **Dorian: amistad después del rechazo.** Variante de su arco con Mira: acepta que ella no quiere esa relación y aprende a tratarla sin insistencia. Puede conocer más adelante a otra persona adulta. No hacer que su entrenamiento sirva para obligar a Mira a cambiar de opinión.
8. **Theron: escuchar una respuesta.** La negativa de Lyanwe permanece. Una escena posterior muestra que Theron puede hablar con ella sin negociar su rechazo. Cualquier nueva ruta romántica necesita un interés recíproco nuevo, no una estadística de inteligencia que desbloquee su consentimiento.
9. **Wren: cuidar sin deber una relación.** Si se aprueba una ruta con ella, conseguir medicina para Ralf crea gratitud, no deuda afectiva. Una invitación personal sucede en otra escena, con espacio para negarse y mantener la misma cooperación médica.
10. **Relación estable: decidir cómo convivir con el viaje.** Tras una confesión aceptada, incluir acuerdos de tiempo, riesgo y planes propios. Una carta, una tarea compartida y una discusión reparada ofrecen progresión posterior. Si se permiten relaciones múltiples, definirlo explícitamente con todas las personas implicadas; no asumirlo por banderas independientes.

## 10 conversaciones cortas entre compañeros

Estos son textos originales de muestra. Activar cada uno una vez, después de su condición, con ambos participantes presentes. Mantenerlos breves para que caminar y combatir no pierdan ritmo.

### B01. Dorian y Sable — después de una prueba del Coliseo
**Dorian:** «Esta vez no me pegó ni una.»  
**Sable:** «Te pegó dos.»  
**Dorian:** «Dos importantes no.»  
**Sable:** «La próxima vamos a entrenar el conteo.»

### B02. Theron y Wren — después de obtener la esencia
**Theron:** «La concentración debería ser suficiente.»  
**Wren:** «¿Debería?»  
**Theron:** «Quería decir que falta medirla.»  
**Wren:** «Ahora sí estamos hablando del mismo frasco.»

### B03. Mira y Dorian — tras una entrega equivocada y corregida
**Mira:** «El nombre estaba escrito arriba.»  
**Dorian:** «Pensé que ya sabía a dónde iba.»  
**Mira:** «Esa parte la notamos todos.»  
**Dorian:** «La próxima leo. Arriba también.»

### B04. Elyra y Theron — primera visita a una biblioteca nueva
**Theron:** «Este autor murió hace ciento veinte años.»  
**Elyra:** «Y todavía me debe una cena.»  
**Theron:** «¿Lo conociste?»  
**Elyra:** «Escribía mejor de lo que cocinaba.»

### B05. Bram y Kael — al revisar el arma entregada
**Bram:** «¿La limpiaste?»  
**Kael:** «Sí.»  
**Bram:** «¿Antes o después de esconderla para que no la mirara?»  
**Kael:** «Después.»  
**Bram:** «Bueno. Vamos mejorando.»

### B06. Sable y Mira — tras un combate con poca vida restante
**Mira:** «Sentate. Primero te reviso el brazo.»  
**Sable:** «Todavía funciona.»  
**Mira:** «Me gustaría conservar esa ventaja.»  
**Sable:** «...Está bien.»

### B07. Wren y Elyra — al dormir en un refugio seguro
**Wren:** «Guardé una ración para mañana.»  
**Elyra:** «Qué confianza tan hermosa en el futuro.»  
**Wren:** «También guardé una para vos.»  
**Elyra:** «El futuro acaba de mejorar muchísimo.»

### B08. Dorian y Theron — después de usar Analizar
**Dorian:** «¿Y si le pegamos donde le duele?»  
**Theron:** «Estoy intentando averiguar dónde.»  
**Dorian:** «Bien. Yo estaba intentando averiguar cuánto.»

### B09. Irene y el grupo — al cobrar un informe bien documentado
**Irene:** «Esta vez puedo leer todas las páginas.»  
**Kael:** «Theron ordenó las notas.»  
**Irene:** «Y alguien dibujó al testigo con una espada más grande que él.»  
**Dorian:** «Era relevante para el caso.»

### B10. Elyra y Sable — cuando Elyra decide quedarse en su casa
**Elyra:** «Hoy no quiero salir.»  
**Sable:** «Entonces no salimos.»  
**Elyra:** «¿Sin una explicación enorme?»  
**Sable:** «Podés darme una mañana. Hoy hacemos comida.»

## Sistemas aplicables y orden de trabajo

**Ficha de misión:** `id`, título, solicitante, nodo inicial, requisitos visibles, estado, etapa, objetivo actual, prueba, recompensa, bandera de cobro y alternativa de recuperación. Flujo: disponible → aceptada → en curso → resuelta → cobrada. La recompensa se registra una sola vez. El diario siempre muestra la siguiente acción concreta y su lugar.

**Ficha de conversación corta:** `id`, participantes, evento disparador, nodo permitido, requisito de capítulo, requisito de misión, texto, prioridad y repetición. Una conversación sobre heridas tiene prioridad sobre una broma de victoria. Máximo una al entrar en un nodo; marcarla como vista después de reproducirla. Los actores temporales también pueden conversar durante su misión, pero eso no los recluta.

**Romance:** guardar por separado `confianza`, `interes_explicitado`, `invitacion`, `respuesta` y `estado_relacion`. El progreso argumental y el permiso para unirse al equipo son independientes. Presentar opciones claras: cita, amistad, hablar más tarde. Una decisión importante merece su escena; una tarjeta o una notificación no sustituyen el diálogo.

**Escenas especiales:** reservar ilustraciones para la mesa compartida, la preparación de la medicina, la habitación de Elyra, la confesión aceptada y una despedida. Los gestos cotidianos usan el mismo sprite con cambios de expresión. Añadir boca y parpadeo por capas solo cuando exista arte preparado y alineado para ello.

**Prioridad sugerida:** G01, G03 y G10 reutilizan lugares existentes; A01 y A02 amplían misiones ya funcionales; B01–B03 permiten probar memoria y presencia del grupo; después una sola ruta romántica completa sirve de modelo para las demás. Mantener un desenlace de amistad equivalente y probar la ruta de rechazo desde el principio.

## Situación al escribir este documento

Ya existe la estructura de Irene para aceptar y cobrar contratos. Se han añadido una búsqueda de Alraune con combate y preparación de medicina, búsqueda de pruebas con Theron y tres pruebas escalonadas del Coliseo. Las 20 misiones propuestas arriba son nuevas ideas o ampliaciones; no deben aparecer como implementadas por estar descritas aquí. Las diez variantes románticas y las diez conversaciones también quedan pendientes de integración narrativa.

```

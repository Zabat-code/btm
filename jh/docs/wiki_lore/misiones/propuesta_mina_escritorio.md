# Propuesta extensa de mina: copia de consulta

[Índice de la wiki](../README.md) · Revisión: 8 octubre 2026

**Estado:** Síntesis de trabajo; cada afirmación indica su autoridad.

Documento del escritorio preservado. Mezcla decisiones expresas y desarrollo propuesto. **Actualizar lectura con las rutas de `60_bosque_costa_mina.rpy` y con los estados de esta wiki.** Los nombres y orígenes de orcos sugeridos no están aprobados. La advertencia posterior de Gerardo sobre alucinaciones prevalece sobre etiquetas antiguas de canon.

# Braviestale — La mina, los enanos y las rutas de Ciudadela

Propuesta narrativa para JH · 8 de octubre de 2026.

Documento de diseño solicitado por Gerardo. No implementa cambios en el juego ni modifica imágenes. Las decisiones expresas se distinguen de las propuestas de desarrollo. Proyecto: `/home/gerardo/Desktop/btm/jh`.

## 1. Dirección confirmada y supuestos de trabajo

Decisiones de Gerardo:

- La mina está prohibida sin permiso. Un soldado vigila la entrada.
- Thrain encarga llevar herramientas nuevas a los trabajadores del interior.
- Dentro hay enanos que cuentan su historia y su antigua vida en cuevas y túneles.
- Actualización de Gerardo: los fundadores eran humanos de baja estatura. El aislamiento conservó y destacó su herencia genética; la radiación fue una amenaza de la guerra, no la causa de su estatura. Elfos los ayudaron a regresar a la superficie. Los enanos robaron su tecnología rúnica, aprendieron el arte y lo combinaron con tecnología humana. La profanación percibida causó la retirada de esos elfos y una rivalidad histórica.
- Completar el encargo permite obtener un sello de Thrain para entrar libremente después.
- La comunidad es pequeña: seis personas. Gerardo especificó un veterano, un aprendiz, la esposa anciana del veterano y un orco. Los otros dos papeles se proponen aquí.
- Los orcos de este mundo son gente de rasgos humanos arcaicos, descritos por el autor como facciones de cavernícola. El orco del muelle debe verse más humano y llevar ropa civil.
- El marinero verde actual se reutilizará como enemigo acuático, con identidad distinta.
- La costa al este y el camino norte hacia Extenia deben dar identidad a las actividades de cada zona.

Interpretación de trabajo: el sello se entrega al regresar a Thrain y demostrar que el encargo se completó. Antes se usa una autorización temporal de entrega. Son documentos distintos, para que Kael pueda realizar la primera visita sin poseer todavía el permiso permanente.

La mina se propone como interior de la cantera del norte. La cantera exterior, la mina habitada y el fondo peligroso son lugares distintos. El guardia está fuera; los seis habitantes están dentro. Los nombres siguientes son provisionales.

## 2. Idea central: una comunidad, no una mazmorra vacía

La primera visita tiene un propósito sencillo: entregar herramientas. Durante esa entrega conocemos personas que trabajan, comen, recuerdan y discuten. Su historia aparece a través de objetos, tareas y conversaciones breves; no se exige escuchar una conferencia para completar la misión.

El parecido con los enanos de la fantasía de Tolkien procede de la vida bajo la montaña, el oficio, la piedra, la memoria familiar y la importancia del hogar. En Braviestale, esos rasgos nacen de una historia humana de supervivencia. No copiar nombres, lenguas, genealogías ni acontecimientos de Tolkien.

La secuencia toma inspiración estructural de Persona: encuentro cotidiano, problema personal, acción del jugador y seguimiento posterior. La amistad tiene valor propio; el grupo minero no se recluta automáticamente.

## 3. Espacios y acceso

Recorrido propuesto: Ciudadela → muralla → puerta de las montañas → ladera → rutas de la cantera → entrada vigilada → galería común.

Se conserva el trazado exterior vigente al implementar. No convertir esta descripción en una nueva conexión cardinal sin comprobar el mapa, que está siendo revisado.

| Espacio | Función | Regla |
|---|---|---|
| Cantera exterior | Piedra, carros y contratos existentes | Conserva sus permisos actuales |
| Entrada de la mina | Soldado y registro de visitas | Accesible para hablar aunque el interior esté cerrado |
| Galería común | Mesa, taller, seis habitantes y conversaciones | Autorización temporal o sello permanente |
| Frente de extracción | Trabajo e investigación de encargos | Acceso según etapa y seguridad |
| Fondo peligroso | Amenaza del Cíclope u otro sector ya existente | Su permiso especial no desaparece por tener el sello |

No hace falta crear seis habitaciones ni mostrar a seis NPC a la vez. Una galería común y un frente de trabajo bastan para el primer desarrollo; rotar personajes según horario, respetando el límite actual de cuatro personajes visibles por nodo.

El soldado restringe las visitas por desprendimientos, herramientas y responsabilidad sobre quienes entran. No es un enemigo ni representa una prohibición de convivir con los enanos.

Diálogo inicial sugerido:

> Soldado: «Sin autorización, no pasas. Aquí una piedra suelta no distingue entre un trabajador y un curioso.»
>
> Kael: «¿Quién puede darme permiso?»
>
> Soldado: «Thrain firma las entregas del taller. Si vienes por trabajo, habla con él.»

El sello permite revisitar la zona habitada sin repetir el encargo ni pagar entrada. Si un evento de historia obliga a cerrar una galería, explicar ese cierre. No revocar arbitrariamente la confianza ganada.

## 4. Seis habitantes

| Nombre provisional | Papel | Vida y conflicto |
|---|---|---|
| Borin | Veterano enano; confirmado el papel | Supervisa soportes y herramientas. Quiere transmitir el oficio, pero desconfía de los atajos del aprendiz. |
| Tavi | Aprendiz enano; confirmado el papel | Curioso por la superficie y Extenia. Desea aprender sin pasar toda la vida haciendo exactamente lo mismo. |
| Edda | Enana anciana, esposa del veterano; confirmado el papel | Lleva provisiones y conserva relatos familiares. Conoce registros que su marido simplifica; tiene criterio y objetivos propios. |
| Daruk | Trabajador orco; confirmado el papel | Transporta cargas y comprueba amarres. Es cuidadoso y práctico; su fuerza no sustituye su oficio. |
| Sena | Enana encargada del agua y ventilación; propuesta | Detecta cambios de corriente, humedad y calidad del agua. Quiere que se atiendan las señales antes de un accidente. |
| Orel | Enano que registra cargas y atiende compradores; propuesta | Conecta la mina con el muelle y las caravanas. Intenta cumplir pedidos sin exigir ritmos peligrosos. |

Daruk y Ruk, el trabajador del muelle, son personas distintas. No duplicar al mismo NPC en dos lugares a la vez. La existencia de un orco entre los mineros muestra convivencia, sin atribuirle ascendencia enana.

Estos seis son una cuadrilla o un pequeño asentamiento actual, no los únicos descendientes que sobrevivieron a la guerra. La población ancestral debe haber sido mucho mayor y/o haber mantenido intercambios entre refugios.

## 5. Primera misión: Herramientas para quienes sostienen la montaña

**Solicitante:** Thrain, en su herrería. **Objetivo:** entregar picos, cuñas y piezas nuevas a Borin. **Desbloqueo:** disponibilidad de la ruta exterior de la cantera; condición final por concretar al revisar progresión. No exigir haber contratado a un compañero específico.

1. **Aviso inicial.** El soldado informa del cierre y de quién autoriza las entregas. Hablar con él es opcional: Thrain también puede ofrecer el encargo directamente.
2. **Preparación.** Thrain entrega un paquete y una nota para una visita de trabajo. Explica que las herramientas antiguas no son las adecuadas para el nuevo frente. Se llevan herramientas nuevas, no se repite la recuperación de las robadas por goblins.
3. **Entrada temporal.** El soldado revisa la nota y permite acceder a la galería común. No abre sectores peligrosos.
4. **Entrega.** Borin comprueba las piezas; Tavi prueba una cuña y Edda invita a Kael a sentarse mientras revisan el pedido.
5. **Primer relato.** Una lámpara heredada o una marca de nivel antiguo lleva a una conversación sobre las familias que vivían bajo tierra. El jugador puede preguntar o dejar el tema para otra visita.
6. **Recibo.** Borin confirma la entrega. El diario indica volver a la herrería.
7. **Sello permanente.** Thrain recibe el comprobante y entrega el sello. El soldado reconoce ese permiso en visitas posteriores.

Diálogos sugeridos:

> Thrain: «Estas cuñas son para la mina. No les lleves una bolsa: entrégaselas al veterano y espera que las revise.»
>
> Borin: «Un pico malo no avisa antes de partirse. Este tiene buena mano.»
>
> Edda: «Nuestros abuelos no bajaron por el oro. Bajaron porque arriba ya no podían quedarse.»
>
> Thrain, al cerrar: «Llegaron completas. Borin dice que escuchaste las indicaciones. Lleva mi sello; ya saben quién eres.»

**Recompensa principal:** acceso permanente y nuevas conversaciones. Pago, experiencia y objetos adicionales quedan por balancear; no fijar cifras como aprobadas.

**Recuperación:** si Kael sale durante la entrega, puede volver mientras el encargo esté activo. Paquete y recibo son objetos de misión no vendibles ni consumibles en combate. Entrega, recompensa y sello se registran una sola vez.

## 6. Secuencias posteriores

### M02. El aire ya no vuelve igual

Sena detecta un cambio en la ventilación; Tavi cree que basta con abrir otra salida. Borin prohíbe tocar soportes sin revisar. Kael inspecciona marcas, corrientes y un antiguo conducto acompañado por alguien de la cuadrilla.

La solución consiste en identificar una obstrucción y organizar su retirada segura. Un combate solo aparece si una criatura ocupa el conducto; no es obligatorio convertir todos los encargos en batallas. La extracción se detiene temporalmente, pero la galería común sigue accesible.

Consecuencia: cambia el sonido del aire y los trabajadores regresan al frente. Sena explica que sus antepasados sobrevivieron manteniendo agua, ventilación y reservas, no simplemente escondiéndose.

### M03. Lo que cabe en una caja

Edda conserva una caja con fichas de familias, una lámpara y un mapa antiguo. Necesita reparar el cierre y contrastar una inscripción con la biblioteca. La tarea puede llevar a Lyanwe, sin exigir a Theron reclutado.

Descubrimiento propuesto: los antiguos registros hablan de personas de diversas estaturas y procedencias. La identidad enana se formó con el tiempo. Es una pista de diseño pendiente, no un hecho nuevo ya añadido al canon.

Borin conoce el relato del fundador; Edda conserva también los nombres de quienes mantuvieron cocinas, agua y cuidados. No ridiculizar la tradición: mostrar que la memoria familiar tiene varias perspectivas.

Consecuencia: una copia queda disponible para leer y Edda comparte nuevos relatos en otras visitas.

### M04. Piedra para el muelle

Orel prepara una entrega a la costa. Ruk espera el cargamento en el muelle, pero una pieza tiene una grieta. Daruk la identifica antes de cargarla. Kael compara el pedido, consulta a Thrain y decide cómo reorganizar la entrega con los responsables.

El problema contrapone urgencia y calidad, sin premiar enviar material inseguro. Si hace falta otra pieza, el pedido se retrasa y cambia el diálogo de los compradores.

Consecuencia: una reparación concreta del muelle progresa. Una charla entre Daruk y Ruk muestra sus oficios y personalidades; su aspecto no determina su inteligencia ni trato social.

### M05. El aprendiz mira al norte

Tavi quiere conocer las técnicas de Extenia y pregunta por una caravana. Borin interpreta su interés como abandono. Kael consigue información en la ruta norte y puede organizar una conversación o una visita de un artesano viajero.

Durante la demo no es necesario viajar a Extenia: el desarrollo puede cerrar con correspondencia, un encuentro en el campamento autorizado o una solicitud de aprendizaje. No abrir el ramal de Ren saltándose sus permisos.

Consecuencia: Tavi gana una responsabilidad nueva o prepara un viaje futuro. El veterano aprende a enseñar sin decidir toda su vida. La decisión final pertenece al aprendiz.

### Escena de cierre: Una mesa bajo la piedra

Tras algunos encargos, la cuadrilla invita a Kael y a los compañeros presentes a comer. Conversación corta, bromas del oficio y una lámpara antigua todavía encendida. Evitar exigir completar todo el contenido para conocer la comunidad.

El ataque del día 30 puede tener comentarios relacionados con lo que Kael hizo aquí, pero no se asignan muertes ni nuevas obligaciones de rescate sin definirlas con Gerardo.

## 7. Ritmo, costa y ruta a Extenia

Introducir las secuencias en ventanas amplias y por progreso, evitando que un día perdido elimine una historia entera. Propuesta: entrega y presentación al principio; ventilación y recuerdos en la parte media; pedido del muelle y aprendiz después. El calendario exacto depende del coste real de desplazamientos y actividades.

La costa oriental puede albergar paseos, pesca, comidas y visitantes. La mina sigue siendo un lugar de trabajo, no una atracción turística abierta: el sello identifica a Kael como visitante conocido. Una excursión guiada futura sería un encargo separado.

El norte aporta caravanas, noticias y contacto con Extenia. La mina produce, el muelle recibe y la ruta transporta; los NPC tienen razones concretas para hablar de las otras zonas. La ubicación oriental de la costa es dirección narrativa del autor; cualquier ampliación del mapa debe conservar conexiones coherentes.

Hablar brevemente, consultar el permiso o entregar el paquete no debe gastar automáticamente un bloque completo. Una inspección prolongada, un trabajo o una comida sí pueden hacerlo, con aviso antes de aceptar. No cambiar el sistema temporal existente sin revisar sus reglas.

## 8. Canon actualizado: origen enano y ruptura con los elfos

Actualización expresa de Gerardo, 8 de octubre de 2026. Sustituye la explicación anterior de enanismo causado por radiación.

### Secuencia histórica confirmada

1. Durante las guerras, un grupo de humanos de baja estatura se refugió en cuevas y túneles.
2. Su herencia genética se mantuvo y destacó en la comunidad aislada. Se consolidó el pueblo enano.
3. La vida subterránea favoreció una cultura centrada en el trabajo. Según la dirección del autor, se concentraron tanto en producir y sobrevivir que descuidaron lo que ocurría alrededor.
4. Un grupo de elfos los encontró, los ayudó a salir y a acostumbrarse nuevamente al sol.
5. Los enanos robaron tecnología rúnica a quienes los habían ayudado y aprendieron su arte.
6. Combinaron las runas con conocimientos y tecnología de origen humano, desarrollando una tradición técnica propia.
7. Los elfos que los habían ayudado interpretaron esa apropiación y transformación como una profanación de su arte y un insulto. Se marcharon.
8. Desde entonces existe rivalidad entre enanos y elfos.

El robo es un hecho del canon del autor. Los relatos enanos pueden justificarlo o minimizarlo, pero no sustituirlo por una transmisión consentida. La rivalidad es histórica y cultural: no obliga a que todos los individuos se odien ni establece una incompatibilidad biológica.

La humanidad que vivía lejos de las guerras no sufrió la irradiación de esas zonas ni fue comida por los destigios. Sobrevivió al mundo apocalíptico, animales mágicos, revoluciones y cambios climáticos bruscos. La civilización actual regresó a una organización semejante a la Edad Media, con magia. Quedan por definir la duración de ese proceso y la naturaleza exacta de los destigios; no equiparar automáticamente ese término con un personaje particular.

### Plausibilidad genética

El efecto fundador puede hacer que variantes presentes en un grupo pequeño sean más frecuentes en sus descendientes. Esto da una base real al origen elegido. No garantiza que todo fundador bajo transmita la misma estatura ni que la población sea uniforme. [NHGRI: efecto fundador](https://www.genome.gov/es/genetics-glossary/Efecto-fundador).

La estatura humana suele ser un rasgo poligénico: intervienen múltiples genes. Para la biblia del autor resulta más preciso hablar de una herencia de baja estatura que de un único gen que domina toda la población. Un mecanismo monogénico específico exigiría definir una condición concreta, con sus consecuencias. [NHGRI: rasgo poligénico](https://www.genome.gov/genetics-glossary/Polygenic-Trait).

Propuesta de redacción compatible con el canon: «Las familias que fundaron los refugios ya eran de baja estatura. Su aislamiento conservó esa herencia durante generaciones; el oficio y la vida bajo tierra les dieron una identidad propia».

No fijar seis fundadores: los seis NPC de la mina son una cuadrilla actual. La población ancestral y los intercambios entre refugios siguen por definir. Evitar atribuir el carácter trabajador a un gen: se trata de una cultura aprendida.

La readaptación al sol puede mostrarse mediante salidas graduales, sombra, ropa y hábitos distintos. No afirmar que generaciones bajo tierra vuelven biológicamente imposible vivir en superficie. La duración del aislamiento, dieta, agua, ventilación y mantenimiento de la población necesitan coherencia propia.

### Tecnología y conflicto: desarrollo propuesto

Los elfos pueden considerar que cada inscripción debe respetar una tradición y un significado; los enanos evalúan si una runa hace funcionar una bomba, una lámpara o una herramienta. Este contraste es una propuesta para dramatizar la ruptura, no una definición completa ya confirmada del sistema rúnico.

La mezcla puede verse en una bomba con piezas mecánicas y activación rúnica, o una lámpara con soporte humano y núcleo inscrito. No dar por hecho que los enanos conservan fábricas modernas: definir qué saberes sobrevivieron.

Dos perspectivas sugeridas:

> Borin: «Nos enseñaron a salir. Después decidieron qué podíamos hacer con lo que habíamos aprendido.»
>
> Edda: «También les quitamos lo que no nos dieron. Tu abuelo siempre se saltaba esa parte.»
>
> Un elfo implicado: «Los sacamos de la oscuridad. Nos respondieron desarmando lo que habíamos confiado a sus manos.»

Escribir versiones distintas sin convertir automáticamente a un pueblo entero en víctima o culpable. Queda abierta la identidad de quienes cometieron el robo y quienes decidieron marcharse.

### Una misión para mostrar la rivalidad

**Propuesta: La marca bajo el martillo.** Una pieza de las herramientas nuevas contiene un signo cuya procedencia reconoce un visitante elfo. Los mineros lo consideran una técnica heredada; el visitante identifica un diseño apropiado a su comunidad.

Kael consulta el registro de Edda, la pieza y el conocimiento de Thrain. Descubre el robo histórico y una modificación enana posterior. La resolución puede acordar reconocimiento del origen, reparación o cooperación limitada. No borrar siglos de rivalidad con una entrega ni obligar a renunciar a toda tecnología híbrida.

Integración en la mina: la primera entrega permite ver la lámpara híbrida; la misión de ventilación permite usar una bomba; el registro de Edda muestra la ayuda y el robo; una escena posterior introduce la perspectiva élfica. La revelación se reparte entre visitas.

### Nietzsche y el regreso de las civilizaciones

El filósofo al que se refiere Gerardo es Friedrich Nietzsche, autor de *Así habló Zaratustra*. El eterno retorno se relaciona con la repetición de la existencia y el desafío de afirmarla; no es una predicción histórica demostrada de que la humanidad acabará otra vez en la Edad Media. [Stanford Encyclopedia of Philosophy: Nietzsche](https://plato.stanford.edu/entries/nietzsche/).

En Braviestale puede inspirar el tema de civilizaciones que construyen, destruyen y reconstruyen. Describirlo como inspiración del autor y un ciclo propio del mundo, sin atribuir a Nietzsche la explicación literal del apocalipsis. No confirmar repetición idéntica de todo el universo: por ahora hay caída y reconstrucción, y la idea de un ciclo sin fin expresada por Gerardo.

## 9. Orcos humanos y reutilización del marinero verde

Estado local comprobado: Ruk (`cargador_orco`), trabajador del muelle, usa `images/enemigos/orco_pescador1.png`. El catálogo también define `orco_pescador` como enemigo. Hay, por tanto, una imagen compartida que conviene separar cuando se produzca el arte.

**Dirección del nuevo Ruk:** rostro humano con cejas y mandíbula marcadas según el canon; camisa de trabajo, pantalones, botas, cinturón y detalles propios del puerto. Manos y postura de trabajador. No asumir piel verde, colmillos enormes ni apariencia monstruosa. La fuerza y el oficio se muestran en acciones. No presentar rasgos humanos arcaicos como evidencia de inferioridad intelectual.

**Dirección de Daruk:** misma humanidad y criterio anatómico, con ropa minera y equipo adecuado. Identidad propia; no recolorear a Ruk para representar otra persona.

**Reutilización del verde:** propuesta de nombre «Acechador de bajamar», criatura acuática salvaje y distinta de los orcos humanos. Mantener el recurso existente para evaluación; decidir después si su ropa permite leerlo como criatura o necesita una edición. Hábitat propuesto: costa y zonas de marea, no interior de la mina.

Antes de cambiar el enemigo, revisar identificador, nombre visible, bestiario, diálogos, objetos como `guante_orco`, encuentros y guardados. Puede conservarse un ID técnico antiguo con un nombre nuevo, o migrarlo expresamente; no reemplazar texto a ciegas. No convertir a Ruk en enemigo.

No se generan imágenes con este documento. Al producirlas se revisarán referencias y la regla dorada de JH.

## 10. Integración futura y continuidad

La primera misión complementa los contratos actuales: recuperar herramientas robadas de Irene ocurre en la cantera exterior; entregar herramientas nuevas de Thrain abre la mina habitada. Sus paquetes y recompensas son distintos.

El sello no sustituye los permisos de Dorian, Rebeca, Ren ni el Cíclope. Mantener la cueva de Dorian independiente de esta mina y no reescribir la huida de Karmilla.

Separar estados: disponible → aceptada → entrega realizada → recibo obtenido → cobrada y sello concedido. El diario siempre muestra la siguiente acción y lugar. El permiso temporal vale para todas las entradas autorizadas; el permanente también. Permitir salir y regresar sin atraparse.

En partidas antiguas, conservar contratos resueltos y pagos. Si alguien carga dentro de una zona ahora restringida, facilitar salida y regularización sin inventar que hizo el encargo. La regla de migración exacta se definirá al implementar.

Archivos relevantes para revisar después: `game/59_ciudadela_norte.rpy`, `game/31_ciudadela_dialogos.rpy`, `game/36_ciudadela_vidas_y_misiones.rpy`, `game/data/enemigos.json` y `docs/arte/canon_personajes/THRAIN__Thrain.md`.

Orden sugerido: misión de entrega y permiso; presentación de los seis habitantes; una secuencia de ventilación; relatos de Edda; pedido del muelle; contacto con Extenia. Balancear después su encaje en los treinta días. Trabajo futuro solo en JH, sin reconstruir demos por esta propuesta.

## 11. Referencias de inspiración consultadas

- [Persona 3 Reload — sitio oficial](https://asia.sega.com/p3r/en/): convivencia, actividades y relaciones.
- [Persona 4 Golden — guía de actividades](https://gamefaqs.gamespot.com/vita/641695-persona-4-golden/faqs/76145/activities): encargos encadenados con habitantes recurrentes.
- [Persona 5 Royal — guía de funcionamiento](https://gamefaqs.gamespot.com/ps4/260936-persona-5-royal/faqs/78212/how-to-use): investigación previa y peticiones vinculadas con relaciones.

Las misiones, nombres provisionales y diálogos de este documento son propuestas originales para Braviestale. No se consideran implementados.

## 12. Orcos: opciones pendientes del autor

Canon confirmado: gente de aspecto humano con facciones arcaicas. Su origen sigue abierto. Las opciones siguientes no se incorporan como hechos del mundo.

### A. Comunidades humanas de otra región — opción recomendada

Descendientes de una población humana que sobrevivió en regiones separadas. Sus rasgos faciales ya existían y se conservaron por herencia e historia demográfica. «Orco» pudo empezar como nombre externo y convertirse en identidad propia. No requiere inventar una nueva mutación producida por radiación ni declarar que son neandertales.

Desarrollo cultural posible: comunidades de caminos, puertos y fronteras que aprendieron a trasladarse cuando el clima y los recursos cambiaban. Valoran rutas, hospitalidad y acuerdos de ayuda. Daruk conoce cargas y seguridad; Ruk conoce barcos y mareas. Son oficios individuales, no destinos genéticos. También puede haber orcos sedentarios, estudiosos y artistas.

Contraste propuesto: los enanos conservaron un hogar bajo tierra; algunas comunidades orcas conservaron redes entre lugares. Los elfos guardaron un arte y sus tradiciones. Ninguna de estas tendencias define a cada individuo.

### B. Descendientes de humanos arcaicos supervivientes

Un linaje humano antiguo persistió en el mundo ficticio y tuvo descendientes con otras poblaciones. Permite dar una historia profunda a sus facciones, pero exige definir por qué sobrevivió ese linaje y qué significa «orco» hoy. No equiparar anatomía robusta con menor inteligencia ni presentar esta supervivencia como hecho del mundo real.

### C. Humanos alterados por tecnología antigua

Una población conserva cambios hereditarios derivados de intervenciones de una civilización anterior. Ofrece conexión con ruinas o laboratorios, pero añade un origen más complejo y un mecanismo ficticio por explicar. La complexión no les obliga a ser soldados ni trabajadores de carga.

### Primera historia de Ruk, compatible con cualquiera de las opciones

**Propuesta: Un nombre en el registro.** Ruk necesita corregir un manifiesto que identifica a varios cargadores solo como «orcos». El error impide reconocer quién entregó una carga y cobrar el trabajo. Kael reconstruye el recorrido con Ruk, Daruk y Orel.

La tarea presenta familia, experiencia y relaciones de Ruk sin exigir todavía revelar un origen remoto. El desenlace corrige el registro y permite conocer a la persona detrás de la etiqueta. El prejuicio puede existir en el mundo, pero no tiene que ser el único asunto de todas sus historias: también tendrá humor, amistades, gustos y problemas cotidianos.

Ninguna opción requiere conservar piel verde ni convertir la criatura acuática reciclada en miembro de este pueblo.

## Corrección de continuidad: nombre del veterano

Borin ya es un artesano enano del distrito de Ciudadela (`artesano_enano`). El nombre usado para el veterano en esta propuesta queda retirado como asignación: **veterano de la mina, nombre pendiente**. No trasladar al Borin existente ni crear un segundo Borin sin decisión del autor. Los demás nombres de la cuadrilla también son propuestas.

## Actualización de la cuadrilla: decisión posterior del autor

Los seis habitantes son veterano enano, aprendiz enano, esposa anciana del veterano, orco, mujer que presta curación por parte de la iglesia y refugiado contratado que no sabía en qué trabajar. Los papeles anteriormente propuestos de especialista de ventilación y responsable de cargas no se incorporan como habitantes adicionales. Sus tareas pueden repartirse, pero todavía no están asignadas. El veterano es distinto de Borin; nombres pendientes.

Las secuencias de ventilación y cargas siguen siendo propuestas, no profesiones confirmadas. La curación no presupone Don de Luz ni afiliación al antiguo dios: definir qué entiende esta iglesia por religión en la época actual.

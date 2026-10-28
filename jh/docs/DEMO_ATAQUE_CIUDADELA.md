# Cierre de demo: ataque a Ciudadela

Especificación narrativa de Gerardo, 5 de octubre de 2026. Implementada tras su autorización «ok, procede»; evidencia y límites en [la entrega](ENTREGA_ASALTO_20261005.md). Alcance: hasta el ataque de Destigio al cumplir 30 días en Ciudadela y el despertar posterior. Aldenbrock está lista según el usuario, que realiza el playtest.

## Inicio y separación

El día 30 comienza como un día cotidiano. Suenan campanadas; los soldados avisan de monstruos que se acercan. El equipo entra en pánico y cada miembro responde según sus prioridades. Adaptar la escena a los personajes conocidos/reclutados y a su estado, sin incorporar automáticamente compañeros ausentes.

- Sable y Theron permanecen con Kael si forman parte del equipo.
- Wren busca a Ralf. **Wren y Ralf viven en la posada de la taberna**, por lo que ella va allí, no al gremio ni a Caleta Rovena. Wren está combatiendo para proteger a su hermano cuando llega el jugador.
- Mira y Dorian van al barrio de refugiados y luchan para proteger a sus habitantes.
- Los soldados se llevan a Elyra a la muralla: le corresponde defender el frente.
- Kael comienza el recorrido de rescate en la plaza.

## Diez minutos de rescate

Un cronómetro visible de diez minutos sigue contando durante batallas y diálogos. La implementación lo detiene en pausa y menús de guardar, cargar y ajustes. Guarda el tiempo restante y reinicia la referencia del reloj al cargar, excluyendo el tiempo fuera del juego. Al agotarse cierra la fase de rescate y limpia la interacción o batalla interrumpida antes de la llegada de Destigio.

Monstruos voladores transportan y sueltan criaturas terrestres. Ciudadela pasa a funcionar como zona salvaje durante el ataque: al usar las flechas de desplazamiento pueden aparecer combates aleatorios. No generar encuentros simplemente por esperar o hablar. Theron señala el templo y el monasterio como los lugares más seguros. Las conversaciones de evacuación usan un aviso breve común, por ejemplo: «¡Estamos bajo ataque! ¡Rápido, corran al templo o al monasterio!».

Objetivos: recuperar compañeros y poner a salvo al mayor número posible de civiles. Cada compañero separado está luchando contra un enemigo; ayudarlo y vencer permite su regreso al grupo. Distinguir compañero recuperado de puesto activo de combate, pues el motor admite a Kael y dos aliados.

## Combates de rescate

Cuatro encuentros fuertes, con criaturas diferentes y elementos distintos: taberna/posada, muelle, barrio de refugiados y coliseo. Interpretación de conjunto: cuatro encuentros, uno por lugar; no cuatro enemigos fuertes en cada lugar. Completar fichas, criaturas y valores antes de producir arte.

No puede evacuarse a la gente de esos lugares hasta vencer a la criatura que los amenaza. En refugiados se encuentran Mira y Dorian luchando; en taberna/posada, Wren protege a Ralf. Elyra también requiere una ayuda de combate en la muralla para poder regresar: resolver su duración dentro del presupuesto total.

### Coliseo: Gorrak y el público

Gorrak defiende al público del monstruo que bloquea la evacuación. No puede vencerlo solo, pero sigue sosteniendo la defensa. Cuando llega Kael, le concede el honor de combatir a su lado **como colegas**: una invitación orgullosa, no una súplica. Participa como aliado temporal en este encuentro, sin convertirse automáticamente en compañero permanente. Resolver su participación respetando los puestos del combate y sin retirar silenciosamente a los aliados del jugador. La victoria permite evacuar al público hacia el templo o el monasterio. Adaptar el reconocimiento a la relación previa con Kael; no asumir que ya hubo victorias en sus duelos.

Propuesta de diálogo, pendiente de revisión: «¡Las gradas no son un campo de batalla! [...] Kael. Hoy no peleamos por un premio. Te concedo el honor de combatir a mi lado... como colega».

En el Coliseo, el jugador elige un compañero disponible para combatir junto a Kael y Gorrak, respetando los tres puestos actuales. Los demás compañeros presentes ayudan a evacuar al público. No asignar esa tarea a compañeros aún separados, muertos, incapacitados o comprometidos en otro rescate. Registrar los papeles elegidos y restaurar después la selección normal de aliados que continúen disponibles; Gorrak no queda reclutado por este combate.

## Adaptación a disponibilidad y muertes

Las escenas del ataque comprueban el estado de cada personaje antes de mostrarlo, darle diálogo, permitir seleccionarlo o asignarle una tarea. Un personaje muerto se omite de su participación presente; no borrar su historia ni sus consecuencias registradas. Un compañero no reclutado no se convierte automáticamente en integrante del grupo.

Usar condiciones explícitas de vivo, presente, reclutado cuando corresponda, recuperado y capaz de actuar. Para cada papel: usar primero al personaje previsto si cumple las condiciones; si no, delegar en un personaje presente y narrativamente apto; si tampoco existe, omitir el diálogo o la acción dependiente sin dejar referencias a una intervención que no ocurrió. No trasladar diálogos personales a un sustituto como si compartiera su biografía.

Las obligaciones narrativas prevalecen: no sacar a Elyra de la muralla antes de ayudarla, a Wren de la protección de Ralf ni a Mira/Dorian de refugiados antes de resolver su rescate. No asignar a un NPC un papel incompatible con su situación. Preparar las ramas `if/elif/else` por escena y función, evitando que un personaje realice simultáneamente combate y evacuación. Si no hay compañero elegible, permitir a Kael luchar junto a Gorrak sin inventar un tercer aliado.

**Gorrak está vivo durante la demo y participa en la defensa del Coliseo.** Derrotarlo en los duelos no lo mata. Gerardo reservó su muerte para un acontecimiento de guion mucho más adelante, fuera del alcance actual. No crear una rama de ausencia por muerte previa para este encuentro ni asignarle muerte como consecuencia de este ataque. La adaptación por personajes fallecidos se aplica a quienes puedan haber muerto legítimamente en este tramo, no a Gorrak.

Duración objetivo aproximada de los encuentros fuertes: dos minutos. No es una duración obligatoria ni una invulnerabilidad por tiempo. El balance debe permitir salvar a todos apenas, con buen dominio, fuerza y uso eficiente del tiempo; cuatro combates de dos minutos consumen ocho de los diez disponibles, por lo que encuentros aleatorios, muralla y desplazamientos deben balancearse conjuntamente.

Registrar evacuación por persona/grupo y recuperación de compañeros. Los no rescatados pueden morir o quedar gravemente heridos: Gerardo decidirá los destinos concretos. No asignar muertes definitivas sin esa revisión. Las consecuencias se conservan para una continuación; no tratar a todos como rescatados al cerrar la demo.

## Destigio

Al terminar el tiempo llega un dragón con Destigio encima. El grupo cree que derrotar al responsable puede detener el ataque. El dragón se aleja y Destigio llama a los secuaces que atacaban la ciudad.

La plaza se convierte en escenario de batalla destruido, con edificios incendiados por la criatura. Destigio permanece detrás de sus secuaces: solo las magias de área pueden dañarlo mientras esté protegido. Al despejar la primera línea puede atacarse directamente. Hay una cantidad limitada de enemigos; no una generación infinita.

Victoria: derrotar a Destigio o eliminar a todos sus secuaces. Usar derrota, no muerte definitiva de Destigio, para mantener su intervención posterior. Cualquiera de las condiciones dispara la llegada de Ysolda y Holy. Pantalla blanca, seguida únicamente por el diálogo de Destigio, con esta intención: «Así que eras tú la luz de aquel día. Es una pena que hayas fallado. Ahora eres mía».

### Identidad, Don y reconocimiento de Sable

Gerardo confirmó que **el forastero de Aldenbrock que enseña Sombra es Destigio**. Si otorga a Kael el Don de Sombra, ambos quedan interconectados. Mantener la revelación visual sutil mediante la variante de apariencia, sin explicar de golpe todo el vínculo.

- Si Kael eligió Luz, Destigio dice: «¿Serás tú la luz que estoy buscando?». Es una sospecha, coherente con que luego identifique a Ysolda tras Holy.
- Si Sable participa en la batalla, Destigio la reconoce y dice: «Qué interesante. Un intento fallido, aún con fuerzas para pelear. Veamos cuánto resistes esta vez». No disparar esta línea solo por estar reclutada o evacuando fuera del combate. No ampliar todavía la explicación de su pasado.
- Sable responde con enojo: «¡Monstruo bastardo! Esta vez acabaré contigo». Destigio se ríe y replica: «Inténtalo. Demuéstrame de qué eres capaz». Este intercambio depende de la presencia de Sable en combate y sigue a su reconocimiento.
- Si Kael eligió Sombra, Destigio lo reconoce como el hijo del herrero y como receptor de su Don: «Mira nada más… el hijo del herrero. ¿Cómo te ha ido con el Don que te dejé? Vamos a ver cuánto dominas la Sombra». Esta línea sustituye la pregunta sobre la Luz, sin impedir el intercambio independiente con Sable.
- Si Kael eligió Sombra, sus ataques de elemento Sombra contra Destigio tienen poca eficacia; no convertirlo en inmunidad absoluta ni penalizar automáticamente sus ataques físicos de otros tipos. A la vez, los ataques de Destigio infligen más daño a Kael por el vínculo. Esta vulnerabilidad es específica de Kael con ese Don y de Destigio como atacante, no de todos los aliados o todos los enemigos Sombra. Definir multiplicadores mediante balance; no hay valores numéricos aprobados aún. Mostrar la vulnerabilidad de manera comprensible para que no parezca un error de afinidad.

Las condiciones de Don y presencia de Sable son independientes: el reconocimiento de Sable puede ocurrir tanto con Luz como con Sombra. Conservar como vía alternativa de victoria eliminar todos los secuaces, también para una partida con Don de Sombra.

## Despertar y fin

Kael despierta herido en una cama de refugiados. Mira lo atiende si fue rescatada y está disponible. **Si Mira no fue rescatada, lo atiende Nerea**, asistente del sacerdote, que estuvo en el templo y estaba segura. Esta variante no afirma por sí sola que Mira murió.

La persona que lo atiende explica que la magia de Ysolda fue tan fuerte que los monstruos se alejaron de la ciudad, y que el dragón se llevó a Ysolda y a Destigio. Kael propone rescatarla. Le responden que primero debe sanar: la ciudad está en caos y necesita ayudar, pero está demasiado herido. Ahí termina la demo. No restaurar narrativamente al grupo entero ni borrar las consecuencias del rescate.

## Pendientes de integración y arte

### Recursos y continuidad pedidos después

- **Dragón:** crear su diseño propio con ficha y referencias aprobadas. Aparece antes como enemigo de una misión; al ser derrotado escapa, no muere. Registrar esa retirada y no describirlo como muerto ni como una criatura distinta al reaparecer llevando a Destigio. Falta fijar la misión y su ubicación dentro del recorrido de la demo antes de integrarla.
- **NPC de la aldea:** el forastero que enseña Sombra es Destigio, identidad confirmada por Gerardo. Preparar una variante un poco mayor, con capucha y ropa diferente, conservando suficientes rasgos de identidad para que el jugador pueda reconocerlo y relacionarlo por sí mismo sin una revelación explícita. No sustituir el sprite de la aldea indiscriminadamente ni asumir un envejecimiento dentro de los treinta días.
- **Plaza destruida:** derivar el fondo de batalla del diseño aprobado y usado de la plaza, conservando perspectiva, distribución, edificios y puntos reconocibles. Añadir llamas y destrucción razonable causadas por la criatura, con intensidad de cierre de demo. El contraste debe hacer reconocible el lugar por el que el jugador ha pasado habitualmente. Evitar convertirlo en una plaza genérica o borrar todos sus hitos; mantener espacio legible para combatientes y UI. Revisar y adjuntar el fondo concreto como referencia antes de editar.

Integración realizada: el acceso anticipado desde el día 3 queda sustituido por el asalto del día 30 y la salida a Ballenar se reserva para fuera del modo demo. La versión histórica de `game/63_destigio_ciudadela.rpy` permanece con etiquetas `_legacy`; el flujo vigente está en `game/46_asalto_ciudadela.rpy` y `game/47_asalto_escenas.rpy`. La misión previa del dragón se ofrece en el gremio desde el día 12 y se libra en el camino exterior. Arte integrado: plaza destruida, Destigio, dragón solo y con jinete, cuatro criaturas elementales. Los destinos definitivos de quienes no fueron rescatados y el balance en tiempo real siguen sujetos al playtest de Gerardo.

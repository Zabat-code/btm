# Ajustes del playtest del 7 de octubre

- Orfanato: salida textual permanente «Salir del orfanato · Volver al templo», además de la flecha norte. Las visitas y las cartas siguen siendo opcionales. Se comprobó el acceso al templo; no se reprodujo el bloqueo exacto de la sesión abierta del jugador.
- Silvan espera en las puertas antes de completar su contrato. Irene y Silvan permiten iniciar la misma escolta.
- Dos encuentros de tres lobos con defensa doble, cueva con extracción de rocas y revelación de la venta de crías, elección a favor/en contra registrada y regreso sin encuentros intermedios.
- Último tramo junto a las puertas: Lobo alfa, vida y defensa triples respecto del lobo normal; evasión doble. Los lobos normales tenían evasión cero: ahora la base es 5 % y el alfa tiene 10 %.
- El alfa se retira al vencerlo; no produce botín ni cuenta como baja. Irene conserva el pago único del contrato. Los contratos ya resueltos/cobrados no se reinician. Una huida permite continuar desde la fase pendiente; una derrota conserva el comportamiento habitual de fin de partida.
- Las frases del hito de veinte bajas quedan en el diario. Se eliminó su aparición automática al acabar un combate y se limpian las frases pendientes de partidas antiguas; así no interrumpen el desenlace de Karmilla.
- Ren: el amanecer del campamento llamaba `integrar_arcos_ciudadela`, que disparaba `coliseo_pelea` cuando el encargo de Sable estaba activo. Se quitaron de esa integración diaria los diálogos/combates automáticos de Sable, Theron y Wren. Sus acciones y conversaciones explícitas siguen disponibles. `qa-ren07.txt`: campamento y entrega reales, con los tres encargos activos y trampas que fallan si se llama cualquiera de esos arcos; comprobación aprobada, recompensa 50 y ubicación conservada.
- Flecha sur: centro elevado de y=668 a y=535, separado de las acciones inferiores y del menú rápido.
- Despertar día 5 en taberna: comparte el disparador de amanecer ya retirado. Se añadió una guarda a `coliseo_pelea`: requiere ubicación en el Coliseo y Sable sin reclutar. La prueba `ren07` también realiza el descanso real del día 4 al 5 con los tres encargos activos y comprueba ubicación y coste de cama.
- Duelo real de Sable: espada prestada y poción mística como anticipación narrativa de un objeto raro del final de campaña; no se añade a tiendas ni botines de la demo. Defensa mágica 7, frecuencia CTB doble, daño físico calculado doble, evasión 20% (base del duelo 10%). Los efectos pertenecen a este enemigo, no a Sable reclutada.
- Runas de Sable cada dos acciones propias, en lugar del ataque de ese turno y sin daño directo. Se anuncia la runa durante la acción anterior. La selección prioriza susceptibilidades reales del grupo y estados aún ausentes; empates rotan. Cada héroe tira su propia probabilidad; se respeta inmunidad. No se introdujeron debilidades nuevas a los compañeros: sus afinidades actuales siguen vigentes. Estados: quemadura, mojado, pesado, desorientado, ceguera y maldición.
- Entrada/interior del Coliseo: acción «Probar duelos · Gorrak V1/V2 y Sable». Acceso repetible con equipo/nivel actual y vida recuperada para la prueba; recursos, consumibles, bestiario y flags restaurados al salir. Sin pago, experiencia, reclutamientos ni gasto de contrato Wren. V1/V2 pueden elegirse sin alterar victorias reales.
- `qa-duelos07.txt`: multiplicadores CTB/daño/evasión, defensas mágicas V1/V2, cadencia y susceptibilidad de runas, inmunidad y ausencia de daño directo; tres prácticas en el motor y restauración verificada. Combates abreviados con GameShark: dificultad real pendiente de playtest.

## Escalones del bosque y alternativas

La demo aplica Fácil fijo (ataque x0.75, vida x0.85, AGI x0.90). El generador actual ya usa nivel y formaciones, pero no el hito de Gorrak/Sable.

1. Escalones por progreso, aceptados e implementados: inicial con enemigos solos; nivel 4 y dos compañeros disponibles permiten parejas; nivel 6, dos victorias contra Gorrak y Sable reclutada desbloquean formaciones de dos/tres enemigos. Probabilidad 20% de una única élite por encuentro en el último escalón (+25% HP/EXP, +10% ataque, +15% defensa física, +20% defensa mágica). Los escalones desbloqueados se conservan al cambiar compañeros.
2. Selector Fácil/Normal/Difícil: ajustar multiplicadores explícitos y formaciones. Normal eliminaría las reducciones actuales; Difícil añadiría presión moderada y mejores decisiones de IA. Cambiable fuera de batalla.
3. Desafíos opcionales por ruta: sendero normal conserva enemigos conocidos; desvíos/cacerías señalados ofrecen manadas reforzadas, roles combinados y recompensas mejores. Permite volver a zonas antiguas para recoger recursos sin convertir cada desplazamiento en un jefe.

Combinar 1 y 3 y reducir encuentros triviales repetidos. Más dificultad por encuentro no resuelve sola el aburrimiento si se mantienen demasiadas peleas al recorrer el mismo camino.

El nivel del jugador también ajusta las estadísticas de los enemigos del bosque: objetivo nivel del jugador menos dos, respetando el mínimo regional y un máximo regional +3 en el segundo escalón o +6 en el tercero. No persiguen indefinidamente el nivel del jugador. Solo afecta encuentros normales de Ciudadela; contratos, jefes y Aldenbrock mantienen sus reglas. Se conserva por ahora la reducción fija de Fácil y la frecuencia de encuentros. Las alternativas 2/3 no están implementadas.

## Troll V2 del rescate de Dorian

La misión antes tenía solo diálogo. Ahora el troll bloquea la salida después del reencuentro y antes de completar el rescate. Tiene base 720 HP, 32 ataque, 24 defensa física y 24 AGI (con reducciones actuales de Fácil), defensa mágica 18 y magia 18. Guardia permanente que reduce a mitad cada golpe; no se consume como la defensa normal. Alterna ataques físicos y Temblor de Tierra grupal (6 PM, 40 PM iniciales), anunciado antes de lanzarse y con posibilidad de estado pesado. Al agotar PM continúa atacando físicamente. No modifica al troll temprano del puente. Huir deja la misión pendiente; vencerlo permite rescatar/reclutar Dorian y volver a los refugiados. Las partidas que ya completaron el rescate conservan esa resolución.

`qa-troll07.txt`: guardia repetida frente a defensa normal, magia grupal/nulidad/coste/agotamiento, huida y victoria reales con resolución correcta. Combate abreviado: balance pendiente del jugador.

## Tónico y encargo de Nessa

Gerardo fijó el nombre «Tónico» y venta a 45 monedas tras un encargo de veinte ents. Se conserva la clave interna `eter` para partidas previas; etiquetas del objeto, tutorial, manual y botones ahora dicen Tónico. Efecto y límite10 intactos. Otros usos narrativos de la palabra éter (habilidad de Theron) no son este consumible.

La misión se acepta hablando con Nessa. El contador comienza en cero al aceptar: no cuenta bajas anteriores. Solo cuentan ents realmente abatidos en batallas ganadas después de aceptar, sin contar huidas, exhibiciones, simulacros ni enemigos sin recompensa. Cada enemigo cuenta una sola vez; contador máximo20. Esencias de misión separadas del inventario de consumibles. Se eliminó «Buscar ents para Nessa»: hay que buscar encuentros ordinarios. Durante el encargo, 30% de encuentros aleatorios de Ciudadela ofrecen tres ents. Todos los ents alternan ataques físicos y magia de Tierra con gasto de PM, incluso fuera del encargo.

Al llegar a20 hay que regresar y entregar las muestras a Nessa; el refinado completa la misión y desbloquea la venta por precio fijo45, usando la misma compra por cantidades y límite10. No se desbloquea al aceptar ni se regala un consumible sin solicitarlo.

`qa-tonicos07.txt`: aceptación única, conteo desde aceptación, filtros/duplicados, cacería real que pasa de19 a20, entrega/refinado único, compra real2x45, límite10 y recuperaciónPM conservada. Combate abreviado con GameShark.

Observación de Gerardo sobre Wren: esperaba una maza. La configuración y la ficha anteriores indican punzante; el sprite de combate base muestra daga. Esto requiere conciliar el arma mecánica y las cuatro poses de combate con la dirección actual del usuario.

## Irene y motivos de los encargos

«¿Quién es Wren?» queda disponible hasta elegirse y desaparece al escuchar la explicación. También se oculta si la partida ya tiene a Wren reclutada o un contrato activo/completado, evitando una presentación redundante en guardados previos. No se usa `wren_presentada`, porque la bienvenida de Irene fija ese flag sin haber elegido esta pregunta.

Los seis contratos del gremio ahora tienen motivo, condiciones/riesgo, objetivo específico y cierre propio. La aceptación incorpora el motivo al diario y el cobro recoge qué resolvió el grupo. Goblins/registro tienen desenlaces en el lugar del combate; el informe de Silvan recoge lo del nido únicamente si se jugó la nueva escolta. Los guardados con la escolta antigua mantienen un cierre válido sin atribuirles decisiones que no tomaron. Los avisos personales de Ysolda, Adela y Rebeca explican por qué necesitan la ayuda y qué significa completarla. Objetivos, requisitos, ubicaciones y recompensas se conservan.

Tras despejar el sendero de goblins, el cargador del muelle y los guardias de las puertas reconocen que las mercancías y pertenencias vuelven a llegar: una consecuencia recordada por NPC permanentes, vinculada al estado real del encargo.

Criterio de Gerardo para misiones futuras: tomar el rescate de Dorian como referencia por su relación con una vecina reconocible, un compañero recuperado, un combate que exige preparación y una consecuencia persistente en el diálogo de Adela. El peso narrativo debe estar en quién necesita ayuda, qué se hace y cómo cambia su situación.

Aclaración posterior: conservar el misterio del aviso de Adela. No anunciar que Dorian está en la cueva ni confirmar de antemano un herido. Se retiró la frase nueva que sugería un rescate; se mantienen las pistas originales de gruñidos/troll y tela de Aldenbrock.

`qa-irene07.txt`: tablón real, explicación de Wren única, ocultamiento con contrato previo, aceptación con motivo/objetivo registrado, cierre/cobro real y pago único, siguiente encargo disponible.

Validación: lint de Ren’Py 8.5.3 sin errores. `qa-silvan07.txt` registra la prueba en el motor de la ruta completa, las dos respuestas, los multiplicadores, seis bajas de lobos comunes, ninguna baja del alfa, pago único, ubicación del mercader y limpieza de frases antiguas. Combates abreviados con GameShark: no certifica balance ni dificultad de una partida normal. Prueba aislada con guardados en `/tmp/jh-qa-silvan07`.

## Expresiones y puesta en escena
- Kael tiene neutral, feliz, triste, enojado y sorprendido; variantes generadas con image_gen a partir de prota1 y maestra Mira. Ficha: arte/KAEL_EXPRESIONES_20261007.md. Atributos en Dorian, Silvan, caída del puente, flor de Diara y conversaciones de Karmilla.
- Corrección global de callbacks después de declaraciones image (init600); antes algunos NPC quedaban fuera por orden de carga. Kael oyente visible, compañeros del grupo a su lado al hablar con terceros, charlas personales frente a frente, orientación según posición. Hasta tres interlocutores además de Kael. Excepción escénica sacerdote230/Ysolda640/Kael1090. Mira850 en el puente; Kael1060. Reparto de diálogo eliminado al entrar en batalla.
- Revisión estructural de líneas de personaje en scripts narrativos mediante inventario qa-puesta-inventario.txt y examen de las escenas con posiciones manuales. No equivale a una partida completa de cada rama. qa-puesta07 prueba atributos reales, sacerdote/Ysolda, Karmilla, puente, limpieza en combate y conversación personal; capturas qa-puesta-*.png inspeccionadas.
- Mochila: quitado botón Hablar y ruta party_hablar; ya no llama actividades de Aldenbrock desde Ciudadela. Estadísticas/equipo/formación conservados.
- Wren: constatada daga visual y daño punzante actual. No se cambió a maza en esta revisión.
- Dorian sin rescatar: sigue ausente y misión pendiente, sin plazo ni muerte automática implementada.

Verificación final: Ren’Py lint sin errores; qa-puesta07 PASS, inventario1446 líneas narrativas y235 instrucciones show/hide para revisión de disposición. git diff --check limpio; ninguna ruta party_hablar restante.

## Theron, Sable y formación

- Theron usa martillo de trabajo, categoría Mazas. Revisadas sus líneas sin encontrar menciones a espada; añade presentación de la herramienta. Cuatro poses nuevas revisadas en juego. Ficha, referencias, prompts y archivos: arte/THERON_MARTILLO_20261007.md.
- Rival Sable orientado a derecha mediante transformación del HUD; Sable aliada mantiene su orientación. Duelo fijo nivel8, base1000HP/42ATK/24DEF/7MDEF antes de reducciones Fácil: 850HP y31ATK actuales. Conserva frecuencia doble, evasión20%, daño calculado doble y runas cada dos acciones. No escala indefinidamente con el jugador. Muestras del cálculo contra grupo nivel8: daño físico medio Kael85.8 (162HP), Mira83 (188HP), Theron80 (170HP), aproximadamente2.7 veces el anterior. Su dificultad global requiere playtest normal, no se certifica superior al troll.
- Mochila Grupo: retirar y activar usan Function y dejan abierto el menú. Reserva en filas de tres botones. qa-ajustes08 PASS y captura inspeccionada; comprueba realmente la pantalla abierta tras ambas acciones.
- Sable tiene conversación «Sable Stillness»; el duelo conserva la música del Coliseo.

## Hacha y nuevas historias del orfanato

- Botín único del troll del rescate: Hacha de leñador (clave hacha_lenador_hector). Dorian reconoce una marca y evita explicarla. Primera charla posterior: encontró un hacha «nueva para mí» y todavía no quiere contar su historia. Sin revelar a Héctor en el texto visible. Guardados con troll vencido y Dorian rescatado reciben el objeto faltante una vez al cargar/interactuar. qa-troll07 verifica victoria, huida y ausencia de duplicados.
- Orfanato tiene fondo propio y niños Milo y Nico con sprites nuevos. Nerea abre visitas desde el templo; el rastro de Nico también habilita la entrada. Conserva cartas y salida al templo. Arte y prompts en arte/ORFANATO_20261007.md.
- «Los carros rojos»: escuchar a Milo, consultar a Nerea, pedir preparado a Nessa, reunir tres savias vivas, entregar remedio a Nerea. Si la entrega ocurre en el templo, Nerea acompaña al jugador al orfanato. No hay curación instantánea, muerte cronometrada ni premio monetario: dibujo y conversaciones persistentes con mejora al día siguiente.
- «El pan que falta»: encargo de Marta, indicios de la puerta de servicio desde avenida principal, conversación con Nico en el orfanato. Llevaba raciones a sus amigos. Solución mediante pago12 o entregas diurnas después de clases con Nerea enterada; Marta coordina raciones para nuevos niños. Se puede aplazar sin perder el estado; no combate contra el niño. Nico aparece junto a Kael ante Marta.
- qa-orfanato08 PASS: NPC visibles, salida, historia única, preparado y dibujo sin duplicados, insuficiencia de materiales, visitas posteriores, investigar solo después de aceptar, aplazamiento y ambas reparaciones. Capturas inspeccionadas. qa-tonicos07 actualizado y aprobado con encuentro aleatorio real de tres ents y compra real.

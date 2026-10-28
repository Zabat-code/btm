# Instrucciones de JH

JH es el proyecto principal de Braviestale. Mantener sus decisiones y documentación accesibles dentro de este proyecto.

## Alcance vigente

Revisión de Gerardo, 8 octubre 2026: gremio al oeste de la plaza; botica al este del distrito artesanal; templo en la antigua ubicación de la botica; orfanato debajo del templo y al oeste del barrio de refugiados. Implementado en las conexiones y en el mapa borrador. Mantener el permiso de acceso al orfanato desde ambas entradas. Solo JH.

Actualización de Gerardo, 7 de octubre de 2026: rutas montañosas fijas al norte de Ciudadela, encargos y mapa borrador para revisión. Entrega: [docs/norte_ciudadela_20261007/ENTREGA.md](docs/norte_ciudadela_20261007/ENTREGA.md). Plaza central, tres vistas de mapa, norte con ladera/rocas/mirador/paso/cantera/caravana y bosque conservado al sur. Dos contratos nuevos de Irene, misiones de Rebeca/Dorian/Cíclope/Ren orientadas a sus rutas. Mantener identificadores y flags antiguos. Solo JH; no reconstruir ni actualizar demos Windows/Linux por este trabajo. Borrador local: `/home/gerardo/Desktop/Mapa-Ciudadela-borrador/index.html`. Falta playtest completo para confirmar balance de dificultad y tiempos de rescate con la nueva disposición.

Actualización de Gerardo, 7 de octubre de 2026: variantes de armas de Kael/Sable basadas en los sprites de batalla existentes, conservando estilo y forma. Kael a mano limpia con guantes de cuero; Sable con guanteletes metálicos. Entrega: [docs/arte/variantes_armas_20261007/ENTREGA.md](docs/arte/variantes_armas_20261007/ENTREGA.md). Solo JH. La huida de Karmilla está bien y no debe complicarse: la propuesta de rutas fijas, montañas al norte y bosque al sur se refiere a después de llegar a Ciudadela; esa reorganización ya tiene un primer borrador implementado únicamente en JH.

Actualización de Gerardo, 7 de octubre de 2026: citas de compañeros tras 20 bajas por especie implementadas únicamente en JH. Kael redacta la descripción y cita a sus compañeros; no participa en esos contadores. Las demos v0.1.3 actuales se conservan sin esta mecánica. Entrega: [docs/ENTREGA_CITAS_BESTIARIO_20261007.md](docs/ENTREGA_CITAS_BESTIARIO_20261007.md).

Actualización de Gerardo, 7 de octubre de 2026: herramientas del proyecto centralizadas en F10 (Battle Lab, GameShark, pruebas de expresiones y simulador de arte). Excluir sus scripts de las demos Windows/Linux. Las conversaciones no ofrecen pruebas de expresiones; Gorrak y Sable conservan duelos normales de historia, recompensas y reclutamiento. Limpieza reversible documentada en [docs/ENTREGA_F10_LIMPIEZA_013_20261007.md](docs/ENTREGA_F10_LIMPIEZA_013_20261007.md); los archivos antiguos están en el respaldo hermano `../backups/limpieza-jh-20261007-v013`, con manifiesto. No introducir referencias a esos recursos archivados sin revisarlas.

Cierre de sesión 2026-10-05: Gerardo pidió terminar por hoy, actualizar pendientes y cerrar ChatGPT. Trabajo detenido hasta su próxima petición. Punto de continuidad: [docs/arte/PENDIENTES_Y_PAUSA_20261004.md](docs/arte/PENDIENTES_Y_PAUSA_20261004.md), con entregas completadas y pendientes concretos de playtest, balance y destinos del asalto.

Secuencia definitiva solicitada para el cierre: [docs/DEMO_ATAQUE_CIUDADELA.md](docs/DEMO_ATAQUE_CIUDADELA.md). Implementación y comprobaciones: [docs/ENTREGA_ASALTO_20261005.md](docs/ENTREGA_ASALTO_20261005.md). Incluye rescate cronometrado, compañeros separados, consecuencias y desenlace variable. Wren y Ralf viven en la posada de la taberna; su rescate corresponde a ese lugar.

Actualización de Gerardo, 5 de octubre de 2026: **preparar únicamente la demo hasta la pelea con Destigio al cumplirse los 30 días en Ciudadela, inclusive**. Este es el cierre confirmado de la demo. Todo el contenido posterior queda aplazado. La lista general de arte es un inventario futuro, no el alcance de la demo. Antes de producir, comprobar que cada recurso o cambio es necesario para ese recorrido. Verificar el disparador de los 30 días y el combate al preparar la demo; no recortar la campaña existente por esta anotación. Esta actualización prevalece sobre el alcance general de las notas anteriores.

Actualización de Gerardo, 5 de octubre de 2026: **«ok, procede»**, autorizando la implementación del ataque y los rescates de la demo. La pausa anterior queda superada para este alcance. Los pendientes generales de otras regiones siguen aplazados: [docs/arte/PENDIENTES_Y_PAUSA_20261004.md](docs/arte/PENDIENTES_Y_PAUSA_20261004.md).

Gerardo indicó después: «omite los estandartes por ahora, déjalos sin banderas». La producción vigente omite banderas, estandartes y emblemas; la ausencia de los logos no bloquea esos recursos. Conservar referencias maestras y fichas; no inventar heráldica.

Actualización 2026-10-04: Gerardo retomó la producción y pidió crear todas las imágenes necesarias en `Desktop/btm`. La pausa de arte anterior queda superada. Cumplir la regla dorada por recurso; no inventar los emblemas aprobados que siguen sin localizarse. Estado y entregas: [docs/arte/produccion_20261004/ESTADO.md](docs/arte/produccion_20261004/ESTADO.md).

## Regla dorada de generación de imágenes

Dirección de sprites confirmada por Gerardo el 4 de octubre de 2026: personajes y monstruos con diseño inspirado en Overlord, conservando exactamente el acabado pictórico y la textura de Mira y Kael. Referencias maestras locales: `game/images/sprites/mira_capas/base.png` y `game/images/sprites/prota1.png`. Revisarlas y adjuntarlas antes de generar. Esta confirmación permite usarlas como maestro de acabado para monstruos; no copiar personajes de Overlord ni cambiar los fondos del canon acuarela a otro estilo.

Antes de generar o editar imágenes de fondos, monstruos, personajes o variantes, leer y cumplir [docs/arte/REGLA_DORADA_IMAGENES.md](docs/arte/REGLA_DORADA_IMAGENES.md).

Es obligatorio tener disponibles y revisar los logos/emblemas aplicables, el arte maestro aprobado de la categoría y la descripción del recurso. Registrar las rutas concretas y usar las referencias visuales en la generación. Si falta alguno, localizarlo y completar la ficha antes de generar; no inventar logos ni convertir imágenes provisionales en referencias maestras.

Las instrucciones explícitas actuales de Gerardo prevalecen sobre documentos antiguos. Esta regla no autoriza generar imágenes por sí sola.


## Rutas y visor local · 8 octubre 2026
La revisión vigente de Ciudadela, bosque y montañas está documentada en docs/norte_ciudadela_20261007/ENTREGA.md. Gerardo prefiere revisar mapas y arte mediante el borrador local en Desktop/Mapa-Ciudadela-borrador, con galería y ampliación. Conservar la geometría solicitada y las condiciones de historia; estos cambios se aplican solo a JH, sin reconstruir las demos.


## Bosque, costa y mina · 8 octubre 2026
Gerardo autorizó crear fondos y agregar nodos en JH. Camino Exterior al norte de la cueva del refugio; ramal oeste con sendero, Adela y cueva de Dorian/troll; ramal este con claro costero, barranco y cabaña al sur. La cueva de Dorian conserva su ID y misión; siete galerías conectan con la Cueva de las Rocas del norte. Mina desde el fondo de cantera hacia el oeste, dos túneles y refugio de mineros. Historia de ladrones, pasadizo de la cabaña, dos misiones, base de operaciones y combates/niveles de mazmorra quedan pendientes. No actualizar demos por este trabajo. Implementación: game/60_bosque_costa_mina.rpy. Fichas y prompts: docs/norte_ciudadela_20261007/FICHAS_COSTA_MINA_20261008.json.


## Subsuelo natural y minero · 8 octubre 2026
Revisión vigente: conservar el fondo original de la cueva del bosque y del refugio; nombre visible del nodo de Dorian: Cueva del Eco. Rocas pasan de gris a ocre en 1–5, siempre naturales. Galerías 6 y 7 son mineras; Cueva de las Rocas norteña es ocre e intervenida por mineros. Derrota futura del dragón abrirá el bloqueo 5↔6. Minero en 6 comenta rugidos y supuesto embrujo, con reacción única de alivio al abrir el paso. Dragón/arma/consecuencia adicional, batallas y botín de niveles 1–4 siguen pendientes; no inventar relación cronológica con Destigio. Fichas: docs/norte_ciudadela_20261007/FICHAS_MINA_NATURAL_20261008.json. Solo JH.

## Barco y salida posterior al ataque · 8 octubre 2026
Gerardo autorizó crear el arte del barco: velero grande y ancho de dos mástiles, diez plazas de descanso, tres fondos base de proa, camarotes y combate. Entrega: docs/arte/barco_20261008/ENTREGA.md; fichas, referencias y prompts en FICHAS_Y_PROMPTS.json. Recursos registrados en game/48_arte_barco.rpy y disponibles en F10. Visor local: http://127.0.0.1:8765/mapa-borrador/?galeria=barco. Este permiso amplía la producción de arte para la continuación de JH, sin modificar las demos.

Propuesta de Gerardo registrada en docs/arte/barco_20261008/PROPUESTA_CAPITULO.md: después de Destigio, el sacerdote y Nerea necesitan medicinas, recursos y sanadores; Tobbin menciona secuestros de curadores ligados posiblemente a la secta. Gorrak, amigo de Sable, quiere ayudar a sus aficionados y se ofrece como capitán junto a Maese Ferro. Travesías de un día con convivencia y encuentros marinos ocasionales. La relación entre la secta y Ysolda sigue siendo sospecha. Nuevo capítulo, viajes, escenas, combates, primer puerto y propiedad/aportación del barco quedan pendientes; esta entrega crea solo arte y referencias. Bastián es presentador/representante en el código vigente; la compra o cesión del barco aún no está implementada.

## Noches de todos los nodos · 8 octubre 2026
Gerardo pidió completar las variantes nocturnas y aclaró «todos los nodos, ya para salir de eso», incluidos países posteriores. Usar el fondo diurno específico como target y cambiar solo iluminación y detalles de noche, sin rediseñar composición. Tarde puede usar filtro. Auditoría: 92 nodos, 62 fondos únicos, 17 con noche existente. Corrección posterior: las siete vistas subterráneas cerradas conservan su luz propia, también sin filtro de tarde; la entrada exterior de la mina sí necesita noche. Alcance final: 41 variantes nuevas necesarias, incluidos los tres fondos del barco; conservar días originales y noches existentes. Fichas y progreso: docs/arte/noches_20261008/FICHAS_Y_PROMPTS.json. Solo JH; no reconstruir demos.

Entrega de noches completada y verificada: [docs/arte/noches_20261008/ENTREGA.md](docs/arte/noches_20261008/ENTREGA.md). 41 variantes nuevas activas, 17 noches existentes y siete interiores constantes. Lint y prueba aislada de los 65 escenarios pasan; originales conservados.

## Producción nocturna y 120 enemigos · 8 octubre 2026
Gerardo deja trabajo autorizado durante su descanso: terminar primero todos los fondos pendientes; después completar un total de 120 enemigos variados, contando los actuales, con sprites de combate y bocetos dibujados para el bestiario. Diseños originales con rasgos animales y de fantasía, respetando los maestros de Mira/Kael y la regla dorada. Solo después de completar ese arte, revisar el contenido adicional del escritorio para preparar la continuación posterior a la demo. Conservar las demos actuales y no implementar de memoria tramas nuevas antes de revisar el material. Registrar fichas, referencias, prompts, archivos, progreso y pendientes concretos en JH.

Actualización posterior, 8 octubre 2026: Gerardo pidió «haz una pausa». Producción detenida hasta nueva indicación. Punto exacto en [docs/arte/enemigos120_20261008/PAUSA_20261008.md](docs/arte/enemigos120_20261008/PAUSA_20261008.md). Fondos terminados; visor con 96 sprites y 60 bocetos; última tanda de 12 imágenes generada y registrada, aún sin integrar. No repetir esas generaciones. Catálogo final, comprobación de carga de guardadas y revisión del material adicional del escritorio siguen pendientes.

## Bocetos iniciales del bestiario · 8 octubre 2026
Gerardo aprobó la muestra sencilla del Goblin Ratero y autorizó únicamente aplicar ese trazo de lápiz a los enemigos existentes de aldea y Ciudadela, incluidos bosque, gremio, Coliseo y asalto. Son 32 dibujos; conservar todos los PNG anteriores y los sprites de combate. Los nuevos diseños futuros del norte/mina y las demás regiones mantienen el acabado detallado. Integración selectiva: `game/89_bocetos_iniciales.rpy`, `game/data/bocetos_iniciales.json` y selección en `game/13_diario_campo.rpy`. Entrega y fichas: [docs/arte/enemigos120_20261008/bocetos_simples_20261008/ENTREGA.md](docs/arte/enemigos120_20261008/bocetos_simples_20261008/ENTREGA.md). Visor: http://127.0.0.1:8765/mapa-borrador/enemigos/simples/.

El autor propone regalar una cámara a Kael en Ciudadela para justificar el acabado posterior; esa escena queda pendiente y no se añade de memoria. La producción general de los 120 enemigos y la revisión del contenido adicional del escritorio permanecen pausadas. Las demos Windows/Linux se conservan sin reconstruir.

## Continuación jugable autorizada · 8 octubre 2026

La petición más reciente de Gerardo supera la pausa de revisión del escritorio: terminar la última imagen en curso, pausar la producción general de arte, revisar el material organizado por el otro Codex y construir la continuación en JH. Los 32 bocetos iniciales ya están terminados; no hay generación pendiente. Fuentes: `docs/continuacion_historia_20261008`, `docs/wiki_lore` y `/home/gerardo/Desktop/BRAVIESTALE_PROPUESTAS_CONTINUACION` (usar revisión V2 en lugar de los borradores V1).

Orden explícito: historia principal y flujo jugable → arcos de los personajes principales → arte necesario para esos tramos → misiones secundarias → sus arcos. Revisar antes de crear. Rutas fijas en cruceta, ciudades organizadas con servicios comunes y personalidad regional. Coliseo, barrio de refugiados y monasterio son exclusivos de Ciudadela. Conservar las rutas y decisiones previas de bosque, costa, montaña y mina. Solo JH; no tocar ni reconstruir demos. Las propuestas documentales no son hechos vividos: las escenas deben respetar disponibilidad, muertes, capturas, decisiones y guardados.

Gerardo confirma después «sigue el análisis y sigue»: continuar autónomamente con este alcance, dejando los detalles creativos para su revisión al regresar.

Confirmación posterior: «tienes todo lo necesario… procede… no puedo responderte… haz lo que puedas y como puedas, luego se arregla… si creas contenido nuevo… lo ajustamos o reciclamos». Autoriza resolver los detalles abiertos y escribir contenido nuevo coherente con su dirección mientras está ausente, sin pedir respuestas que no puede dar. Conservar un respaldo y distinguir las nuevas decisiones para su revisión. Respaldo de scripts previo a esta continuación: `docs/continuacion_jugable_20261008/antes`.

Gerardo aclara finalmente: desarrollar todo lo posible después de terminar lo pedido, para que él lo revise y ajuste al regresar. Mantener primero el orden de historia, arcos, arte necesario y secundarios; después ampliar contenido coherente y comprobado. No esperar su respuesta para decisiones creativas rutinarias. La producción general pausada de 120 enemigos sigue aparte del arte necesario para la continuación.

Actualización posterior, 8 octubre 2026: Gerardo indicó «stop». Desarrollo y producción detenidos hasta que pida reanudarlos. Su pregunta «¿qué has logrado en todo este tiempo?» solicita un informe de estado, no reanudar. Punto de continuidad y limitaciones: [docs/continuacion_jugable_20261008/PAUSA_20261008.md](docs/continuacion_jugable_20261008/PAUSA_20261008.md). La nueva campaña está escrita e integrada en JH, pero su validación completa, guardar/cargar, balance y arte necesario siguen pendientes; no afirmar que está lista para distribuir. Conservar las demos.

Petición posterior, 8 octubre 2026: las demos no se actualizarán hasta que haya suficientes cambios para que valga la pena. Gerardo autoriza ahora actualizar y abrir cuatro visores locales: mapas de nodos de todo el juego con sus fondos, enemigos, sprites de NPC y sprites de combate de Kael/Sable. Este alcance supera la pausa únicamente para los visores; no reanuda la campaña ni la generación de arte. Exportador reproducible: `docs/continuacion_jugable_20261008/exportar_visores.py`. Páginas bajo `/home/gerardo/Desktop/Mapa-Ciudadela-borrador`, servidas mediante `http://127.0.0.1:8765/mapa-borrador/`. Mostrar los recursos provisionales y los ya generados pendientes de integrar sin presentarlos como terminados.

Feedback posterior de testers: mochila de la huida incongruente con el icono habitual; imágenes para escenas dramáticas; brújula visible; nodo de misión principal siempre resaltado. Gerardo reiteró «no lo apliques aún» y «déjalo en la lista para aplicar». Los cuatro puntos están documentados en [docs/FEEDBACK_DEMO_PENDIENTE_20261008.md](docs/FEEDBACK_DEMO_PENDIENTE_20261008.md); no implementarlos sin nueva indicación.

## Desarrollo con marcadores · 9 octubre 2026

Gerardo pide trabajar por capas y dejar el arte para el final. Autoriza un script Python que cree rectángulos de colores con nombres para personajes y fondos de los mapas, para probar guion y recorridos antes de desarrollar sus diseños. Script: `tools/generar_placeholders.py`. Fichas editables y manifiesto: `game/tools/placeholders/`; PNG de trabajo: `game/images/dev_placeholders/`. Activación opcional en F10, solo JH. Conservar arte original y demos; este alcance no reanuda producción de arte ni aplica el feedback pausado. El catálogo conserva la distribución actual pendiente de revisión, no confirma que el mapa de regreso a Aldenbrock esté corregido.

Aclaración posterior de Gerardo: el «humo» de Morwena es un defecto del fondo transparente de su sprite, no un rasgo del personaje. Corregir la anotación y el marcador; limpiar la transparencia conservando el diseño. Esta corrección puntual no reanuda la producción general de arte.

## Historias y habitantes posteriores a la demo · 9 octubre 2026

Gerardo se va a dormir y autoriza continuar: crear las historias propuestas, aplicar los cambios necesarios para la historia y crear enemigos y personajes en datos/guion; **no hacer más arte**. Desarrollar con marcadores provisionales y revisar las fuentes canónicas y las propuestas V2 antes de escribir. Al menos dos NPC en los lugares urbanos de cada ciudad posterior a la demo. No agregar habitantes a la demo. Aldenbrock conserva su elenco reducido tras la masacre; no poblarla para cumplir esa cuota. Elric, Greta, Miranda, Nadia y Tomás son el elenco señalado por el autor; respetar su situación y transformaciones según la historia. Conservar guardadas y demos, registrar personajes/propuestas nuevos para su revisión al regresar. La corrección raster de Morwena queda pendiente por la instrucción posterior de no producir arte.

Aclaración posterior: los enemigos sí pueden usar arte real; los personajes nuevos usan marcadores. Esta excepción permite el arte de enemigos necesario para las historias, sin reanudar fondos ni retratos de personajes. Reutilizar los enemigos ya creados cuando encajen; registrar cualquier diseño nuevo para revisión.

Entrega integrada del 9 octubre: [docs/historias_postdemo_20261009/ENTREGA.md](docs/historias_postdemo_20261009/ENTREGA.md). 42 arcos V2 con 168 escenas y decisiones, 166 personajes con marcadores y dos residentes propios por los 81 lugares urbanos posteriores, 41 definiciones adicionales de criaturas con arte real, arcos/duelo/expedición del trío y aldea con elenco reducido. Regreso a Aldenbrock corregido conservando posiciones originales, habitación al este de forja y sótano al sur. Recorridos y guardar/cargar comprobados en copia aislada; falta revisión autoral y playtest completo de ritmo/balance. Nuevas propuestas explícitas: Fael/Halen en Wyndmere, trío Arven/Ilis/Fael, encargo al Dragón de la Falla distinto del de Ceniza; su primera derrota permite que se retire vivo y abra el paso minero. Lector: http://127.0.0.1:8765/mapa-borrador/historias/. Mantener demos, pendientes de testers y pausa general de fondos/retratos/120 enemigos; no confundir esta entrega con una versión para distribuir. Respaldo previo de esta ampliación en `docs/historias_postdemo_20261009/antes`.

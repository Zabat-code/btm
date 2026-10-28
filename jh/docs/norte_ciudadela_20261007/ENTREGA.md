# Norte de Ciudadela · primer borrador integrado

Solicitud de Gerardo, 7 octubre 2026. Solo JH. Las demos Windows/Linux existentes no se modificaron ni reconstruyeron.

## Distribución
La plaza conserva cuatro salidas claras: norte a muralla/montañas, sur a avenida/puerta principal/bosque, oeste al gremio, templo y servicios, este al Coliseo y distrito artesanal. El gremio queda al oeste de la plaza y la botica al este del distrito artesanal; el templo ocupa la antigua botica y el orfanato queda debajo, al oeste del barrio de refugiados; la taberna al este de la avenida y al sur de la entrada del Coliseo. El mapa usa tres vistas legibles en la mochila, con las mismas conexiones cardinales que la navegación.

Desde la muralla se cruza la puerta de las montañas hasta la ladera. Oeste: sendero de las rocas y cueva de Dorian. Este: mirador de Rebeca. Norte: paso montañoso, cantera al oeste y caravana al este/norte. Cantera y rocas forman un circuito fijo, sin destinos aleatorios. El acceso inicial a la ladera está abierto; los sectores concretos tienen condiciones de historia o encargo. Siempre es posible regresar de sectores de una partida antigua.

## Misiones y accesos
- Rebeca: las flores siguen siendo una petición personal; abre el mirador al este de la ladera. La entrega sigue en el muelle.
- Dorian: misma búsqueda, misma cueva y misma Adela; ahora el sendero de las rocas queda al oeste de la ladera norte.
- Patrulla de Irene, nueva: tras cobrar el contrato inicial de goblins, autoriza el paso. Se combate contra dos lobos de ceniza. 25 monedas y una poción al informar y cobrar. Resolver el combate abre la cantera.
- Herramientas de Irene, nueva: tras cobrar la patrulla, recupera las herramientas en la cantera contra un goblin ratero y un merodeador. 35 monedas al informar. Un solo pago.
- Cíclope Acorazado: contrato especial existente trasladado al fondo de la cantera. Conserva requisitos y premios. Aceptarlo autoriza paso/cantera/fondo. No se añade a encuentros aleatorios.
- Bastián/Ren: conserva la historia y desenlaces. Desde el paso se gira al este y luego al norte al campamento; su ramal sigue condicionado por la escolta.

Se actualizaron objetivos e indicaciones. La migración de partidas modifica únicamente objetivos todavía activos; no vuelve a abrir misiones completadas ni altera premios. Cuando las flores ya están recogidas conserva el objetivo de entrega. Los avisos de las rutas montañosas desaparecen cuando el acceso correspondiente está autorizado.

## Ecosistema
Se reutilizan criaturas con datos y sprites existentes. Ladera: cuervo del bosque (nivel 2) o lobo de ceniza (nivel 4). Rocas: merodeador (nivel 4) o lobo. Paso: parejas de lobos o cuervo/lobo. Cantera: parejas de goblins o cuervo/merodeador. No hay ents, jabalíes, alraunes ni criaturas marinas en encuentros normales de montaña. Niveles fijos: entrenar conserva su ventaja. El sur mantiene su generador forestal y escalones existentes.

Dos fondos nuevos: sendero y cantera, basados en el maestro aprobado de acuarela/anime. Ficha y prompts previos en FICHAS_ARTE.md. Imágenes inspeccionadas e integradas en game/images/bg; originales 1672×941, presentación en Ren’Py 1280×720. Sin banderas ni emblemas, según instrucción vigente.

## Verificación
Ren’Py real en copia aislada `/tmp/jh-qa-norte`: enlaces recíprocos/cardinales sin posiciones superpuestas; permisos progresivos; dos pagos únicos; rutas de Rebeca, Dorian, Cíclope y Ren; objetivo de entrega de flores conservado; 100 encuentros norteños con arte válido; fondos renderizados; todos los nodos de rescate siguen conectados. Capturas del mapa de Ciudadela y del norte adjuntas. Código de comprobación en prueba_aislada.rpy.txt y resultados en RESULTADO.txt. Lint final sin incidencias.

Borrador HTML verificado en el navegador: botones de región y selección de lugar muestran su explicación. Versiones SVG/PNG exportadas del grafo usado por el motor, no de rutas inventadas para la ilustración.

Pendiente: una partida completa para confirmar dificultad de los encuentros, ritmo de las misiones y tiempo de los rescates después de mover los servicios de Ciudadela. Las comprobaciones de conexión no sustituyen ese playtest.

## Ver el borrador
`/home/gerardo/Desktop/Mapa-Ciudadela-borrador/index.html` funciona también al abrirse como archivo local. Vista local ya abierta: `http://127.0.0.1:8765/mapa-borrador/`. Imagen general: mapa-completo.png; vistas individuales ciudad/norte/sur. No se publicó la página de descargas ni se modificó new-web.

## Revisión de distribución · 8 octubre 2026
Cambio solicitado por Gerardo: gremio al oeste de la plaza; botica al este del distrito; templo en el lugar de la botica antigua; orfanato al sur del templo y al oeste del barrio. Esta distribución fue reemplazada por la revisión siguiente. Nuevos caminos de ida y vuelta, con el permiso del orfanato aplicado a ambas entradas. Manual e indicaciones del guardia actualizados. Comprobación en Ren’Py y borrador regenerado.


## Revisión final de rutas y visor · 8 octubre 2026
Esta revisión sustituye la distribución anterior. Muralla conecta con distrito artesanal; gremio con barrio de refugiados. Biblioteca está al norte del gremio y al oeste de la muralla; monasterio conecta únicamente con biblioteca. Muelle queda al este de la posada de Marta.

Después del puente, el bosque continúa hacia el este: sendero, exterior de Karmilla, desvío de la cueva y camino exterior. El interior de Karmilla queda un paso al norte de su exterior; la cueva queda al norte del desvío. Se conservan los combates narrativos y las condiciones de acceso.

Se añaden collado entre cantera y caravana, desfiladero al norte de caravana y cresta al norte del desfiladero. El collado respeta la autorización de la escolta. Se integran seis fondos nuevos de acuarela: bosque y piedra, senderos abiertos, pendiente rocosa, campamento, desfiladero y cresta. La cantera existente completa la progresión del terreno. Fichas: FICHAS_ARTE_20261008.json.

El borrador local contiene galería de fondos, ampliación, navegación con flechas y vista del fondo al seleccionar un nodo. Los recursos se sirven mediante enlaces locales para evitar duplicar imágenes. La galería distingue fondos del norte y todos los fondos del mapa.

Verificación final: lint de Ren’Py sin incidencias; prueba aislada con seis comprobaciones aprobadas, incluidos 175 encuentros de montaña, conexiones cardinales, permisos, premios únicos y destinos de rescate. Se incluyen capturas del bosque y de la huida en el motor. El balance todavía requiere una partida completa. Solo JH; las demos y la web de descargas no se modificaron.


## Bosque, costa y mina · revisión vigente del 8 octubre 2026
Se implementan únicamente rutas y fondos en JH. Esta distribución sustituye el bosque y la ubicación de Dorian descritos anteriormente.

Camino Exterior está al norte de la cueva del refugio y al sur de la puerta principal. Oeste: sendero → rocas de Adela → cueva de Dorian y el troll. Este: claro costero → mirador del barranco; desde el barranco se baja al sur a la cabaña. La huida conserva sus escenas y combates; el tramo después del puente sigue al este hasta el desvío, y sube por la cueva del refugio para llegar al Camino Exterior.

La cueva de Dorian mantiene su identificador, flags, rescate y troll existentes, trasladados al ramal del bosque. Adela mantiene conversación y permiso en su nuevo nodo. Las indicaciones del Diario, de Irene y del manual coinciden con el recorrido. La investigación de los libros conserva su autorización desde Camino Exterior; desde el desvío de la huida siempre se puede salir por la cueva, evitando encerrar partidas antiguas.

Siete galerías subterráneas conectan la cueva de Dorian con la Cueva de las Rocas norteña. El paso se abre tras rescatar a Dorian; permite volver de partidas antiguas y respeta el acceso de las misiones de montaña. El fondo de la cantera conecta al oeste con entrada de mina → túnel I → túnel II → refugio de mineros. La entrada también comunica al sur con la Cueva de las Rocas.

Fondos: siete recursos creados mediante la herramienta integrada de generación de imágenes y revisados visualmente; tres costeros, entrada de mina, dos túneles y refugio de mineros adaptado del sótano de Bram. Se conserva el sótano original. Los siete tramos del subsuelo reutilizan los dos túneles para limitar el peso. Todos están en game/images/bg, registrados en game/60_bosque_costa_mina.rpy y disponibles en el visor F10 y la galería local. Prompts, maestros y descripciones previas: FICHAS_COSTA_MINA_20261008.json.

Pendientes: gremio secreto de ladrones, pasadizo dentro de la cabaña, dos misiones y conversión en base; diseño de niveles, enemigos de tierra y combates de la mazmorra; bestias voladoras de la costa. No se añaden personajes ni combates nuevos en esos nodos. Demos Windows/Linux y web de descargas conservadas.

Verificación de esta revisión: lint sin incidencias y siete comprobaciones de Ren’Py aprobadas (RESULTADO.txt), incluidos enlaces de cuatro regiones, permisos, 175 encuentros antiguos de montaña, siete fondos nuevos renderizados y rutas del rescate. Capturas nuevas de bosque, huida y subsuelo adjuntas. No se evaluó balance ni una partida completa.


## Revisión natural y minera · 8 octubre 2026
Se descarta la propuesta de rehacer la cueva del bosque: conserva bg_combate_cueva, compartido con la cueva del refugio. Su nombre visible pasa a Cueva del Eco; su ID y rescate de Dorian no cambian.

Tres fondos nuevos: roca mixta gris/ocre en tramos 1–2; roca ocre natural en 3–5; Cueva de las Rocas ocre habilitada por mineros en la salida norte. Solo las galerías 6–7 y la Cueva de las Rocas tienen intervención humana. Las galerías 6–7 se llaman Galería minera interior y Galería minera exterior. El tramo 5 queda como Cámara profunda. Las galerías naturales no tienen vigas ni lámparas.

Un derrumbe bloquea 5↔6 en ambos sentidos. Su condición única es flags["dragon_subsuelo_derrotado"], preparada para el combate futuro. No se implementa aún el dragón, su arma especial ni la escena de destrucción del derrumbe; tampoco se altera su vínculo narrativo con Destigio.

Minero en galería 6, con retrato civil existente reutilizado: escucha rugidos detrás de la pared y cree que la mina está embrujada. Al abrir el paso expresa alivio por no haber encontrado él al monstruo; esa reacción completa se dice una sola vez, y visitas posteriores usan una frase breve. Integrado en la conversación normal y horarios. No se añade un segundo minero en 7: no fue solicitado.

Batallas repetibles, criaturas reptilianas, arañas grandes, enemigos acorazados y botín mejorado para los tramos 1–4 se registran como siguiente fase pendiente de alcance. Ladrones y base siguen pendientes. Solo JH, sin reconstruir demos. Fichas y prompts de los tres fondos: FICHAS_MINA_NATURAL_20261008.json. El boceto incorpora un filtro de galería «Transición de cueva a mina» para comparar las etapas en orden.

Verificación de la revisión minera: lint sin incidencias; Ren’Py confirma fondos y secuencia, cueva/refugio originales, NPC visible, bloqueo bilateral y conversación real antes/después con alivio único. Capturas minero-rugidos.png y minero-alivio.png adjuntas. RESULTADO.txt conserva los checks anteriores de rutas y las comprobaciones nuevas. Galería local verificada con el filtro de transición en seis etapas.

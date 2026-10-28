# Historias posteriores a la demo · 9 octubre 2026

Integradas en **JH para jugar, leer y revisar**. Las demos de Windows/Linux y la web pública no se reconstruyeron ni actualizaron.

## Lo que puedes revisar

- [Lector local de las 42 historias](http://127.0.0.1:8765/mapa-borrador/historias/): cuatro encuentros, dos respuestas posibles, cierre, conversación posterior y reparto por ciudad. Quedó abierto en el navegador.
- [Mapas con los fondos disponibles](http://127.0.0.1:8765/mapa-borrador/).
- [Personajes y marcadores nuevos](http://127.0.0.1:8765/mapa-borrador/npc/).
- [Enemigos y dibujos del bestiario](http://127.0.0.1:8765/mapa-borrador/enemigos/).
- [Fondos y personajes provisionales](http://127.0.0.1:8765/mapa-borrador/placeholders/). En JH se activan desde F10.

Las historias se encuentran mediante **Historias del lugar**, las conversaciones de sus participantes y los avisos del registro de cada ciudad. El registro anota dónde empezar; no completa encuentros ni entrega recompensas por leer un aviso. El diario señala la siguiente visita después de cada escena.

## Contenido integrado

| Ciudad | Personajes provisionales nuevos | Arcos V2 |
| --- | ---: | ---: |
| Ballenar | 24 | 6 |
| Rovena | 28 | 6 |
| Wyndmere | 24 | 6 |
| Lumensia | 24 | 6 |
| Slevferia | 22 | 6 |
| Extenia | 20 | 6 |
| Quazelia | 24 | 6 |
| **Total** | **166** | **42** |

Hay al menos dos vecinos propios en los **81 lugares urbanos** de estas ciudades. Se adaptaron los 28 perfiles del paquete V2 y se escribieron vecinos con oficio, nombre y dos frases para los demás lugares. Los organizadores del salón sectario de Rovena se marchan después de la infiltración: allí cambia la situación de historia y deja de funcionar como lugar habitado normal. Las áreas salvajes, la base sectaria y el palacio hostil tienen otro tratamiento.

Los 42 arcos contienen **168 escenas**, decisiones conservadas en la partida, encuentros de criaturas donde corresponden, dependencias entre historias y un cierre con recompensa única. Se puede posponer una elección o un combate y volver a prepararse. Wren/Ralf y Sable requieren su disponibilidad y avance personal; las historias de Quazelia respetan la recepción inicial y el regreso a Extenia respeta el avance de la campaña. Son opcionales y no bloquean la búsqueda de Ysolda.

### Arven, Ilis y Fael

- Arven tiene tres prácticas sin muertes. Ganar o perder permite el aprendizaje; al acabar se restablecen la salud, PM, estados, caídos e inventario anteriores. Practicar ocupa una tanda.
- Ilis tiene cuatro encuentros: reconocer su hielo como expresión de Agua, practicar con seguridad, hablar con sus padres y acordar su aprendizaje. No obtiene una cura por insistencia.
- Fael tiene cuatro encuentros para volver a sus tareas con Halen. Su cautiverio no se resuelve de golpe ni necesita contarlo para recibir ayuda.
- Tras sus arcos se conocen ayudando a los heridos de Ciudadela, forman equipo y ofrecen un duelo amistoso. La IA combina apertura del ladrón, preparación de hielo y asistencia/protección con suministros limitados. Repetir el duelo no repite el premio.
- El encargo del dragón conserva la victoria previa del jugador **al aceptar**. Con ella consultan el registro de Irene, regresan y celebran. Sin ella desaparecen; en la cámara se encuentra al dragón muerto y sus cuerpos poseídos, después hay una despedida. No se añade un plazo oculto ni se cambia retrospectivamente el resultado por pasar días.

### Aldenbrock y subsuelo

El regreso a Aldenbrock conserva la disposición inicial: forja al este de la plaza, habitación de Kael al este de la forja y sótano al sur, bloqueado hasta descubrirlo. Se repusieron iglesia, bosque, claro y huerto en el recorrido. Las casas mantienen sus vínculos familiares; el paso al otro lado del puente sigue siendo el regreso posterior, sin alterar la huida de la demo.

El elenco reducido usa Elric, Greta, Miranda, Nadia y Tomás, sin llenar la aldea de nuevos residentes. Las visitas describen las consecuencias del ataque; Nadia y Tomás conservan gestos y no reciben las charlas normales del comienzo. Miranda no abre si Mira murió y sigue su estado de alteración, contención o curación. Sus marcadores permiten revisar el regreso sin fijar nuevos diseños de transformación.

Las galerías naturales 1–4 tienen fauna de tierra y roca. La cámara 5 contiene al Dragón de la Falla; vencerlo abre el bloqueo 5–6 y entrega escamas. Los tramos mineros 6–7 y la reacción del minero se conservan. La primera victoria del jugador deja al dragón herido retirándose hacia otra grieta; queda distinguida de la muerte producida por la expedición trágica. El arma especial definitiva del dragón sigue para revisión de diseño y balance: no se inventó un arma final con propiedades nuevas.

## Arte

Los personajes nuevos tienen rectángulos de colores con nombre. No se generaron fondos ni retratos nuevos. Se conectaron **41 definiciones de enemigos con sprites reales**, reutilizando los diseños existentes y la tanda que ya estaba generada. Se asignaron niveles regionales y botín disponible de pieles, placas, escamas, plumas, minerales y componentes; los encuentros nuevos se activan después de la demo.

El Caballero Zombi de la patrulla de Bram es el único diseño nuevo producido en esta entrega. Se generó con la herramienta integrada de **imagegen**, los maestros de Mira/Kael y el boceto aprobado; conserva el trazo y usa transparencia. Sprite: [caballero_zombi-v1.png](../../game/images/enemigos/historias/caballero_zombi-v1.png). Referencias, prompt y huella: [FICHA_CABALLERO_ZOMBI.json](FICHA_CABALLERO_ZOMBI.json). Se comprobó visualmente [sobre el bosque del juego](qa/jh-historias-caballero-zombi.png), sin halo alrededor del cuerpo. La criatura marina procede de la tanda anterior, conservada.

Lothar humano usa su sprite existente y su transformación usa el monstruo, en fases distintas. Los rivales del trío usan sus marcadores de personaje, incluido el encuentro de sus cuerpos: no se fijaron caras ni diseños nuevos para ellos.

El visor general sigue mostrando el catálogo de 120 con sus pendientes. Esta entrega no afirma haber terminado las 120 ilustraciones. Los 32 bocetos sencillos de aldea/Ciudadela se conservan. También siguen pendientes los fondos propios de varios lugares de la continuación y las vistas en ruinas de la aldea; el recorrido y el guion funcionan con el arte compartido y los marcadores actuales. La limpieza de transparencia de Morwena no se ejecutó durante esta producción.

## Comprobaciones

- Lint de Ren’Py sin errores de sintaxis/inicialización: [lint.txt](qa/lint.txt).
- Siete comprobaciones de datos: las 42 rutas por ambas elecciones, recompensas únicas, migración sin borrar datos, disponibilidad, dependencia, rama del dragón, geometría de regreso y recursos de criaturas.
- Prueba aislada en Ren’Py de las 168 escenas y sus combates, arcos del trío, derrota real de práctica, repetición del duelo, ambas expediciones, muertes y guardar/cargar: [historias-progreso.json](qa/historias-progreso.json).
- Recorrido completo de la campaña principal, capturas de cero/uno/dos compañeros y rescate, guardias/calabozo, naufragio, siete tardes de curso, viajes, arcos principales, tres fases finales y guardar/cargar: [campana-progreso.json](qa/campana-progreso.json).
- Prueba adicional del registro, charla con marcador, PM del trío y separación del arte de Lothar: [historias-extra-pass.txt](qa/historias-extra-pass.txt).

Las pruebas de recorridos usan asistencia de combate para comprobar el flujo; la derrota de práctica y la de los guardias se forzaron con daño real. Además se ejecutaron 36 simulaciones del final sin esa asistencia, con arma de nivel 4: a nivel 33 y 38 se completaron las 12 combinaciones de cada nivel; a nivel 26 se completaron 6 de 12. Estas simulaciones no sustituyen el playtest de ritmo, dificultad y todas las composiciones reales de equipo.

Hay respaldo de los scripts previos en `antes/` y sus hashes en [RESPALDO.json](RESPALDO.json). Los cambios y comprobaciones actuales están en [VERIFICACION.json](VERIFICACION.json). La prueba usó `/tmp/jh-qa-historias-20261009` y partidas temporales, sin usar las partidas del autor.

## Decisiones para revisar contigo

1. Arven e Ilis se sitúan en Rovena; Fael y Halen, en Wyndmere. Los nombres y el país del sacerdote son propuestas nuevas, no una confirmación de canon anterior. Su asistencia del duelo usa primeros auxilios y suministros; no se le asigna un don de Luz.
2. El encargo del trío usa al Dragón de la Falla del subsuelo, separado del Dragón de Ceniza del asalto. Su primera derrota abre el paso pero no lo mata, para que la expedición posterior tenga sentido.
3. Las escenas V2 se adaptaron a cuatro encuentros accesibles por rutas existentes. Sus decisiones se conservan y tienen respuestas distintas; no se añadieron horarios ocultos que pudieran hacer perder la historia principal.
4. Los 138 perfiles nuevos de servicio y apoyo, las voces adaptadas de los 28 perfiles V2 y el guion completo quedan para tu lectura y ajuste. No se tratan como biografías aprobadas ni diseños finales.
5. Se conserva la intención del autor sobre la aldea. Las transformaciones de Elric/Greta no se completan de memoria; sus escenas usan gestos y silencio, con marcador. Greta no recibe una especie fantástica nueva.

El feedback de testers sobre mochila de la huida, ilustraciones dramáticas, brújula y resaltado del nodo principal sigue en su lista, sin aplicarse durante esta entrega.

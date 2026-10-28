# Fuente F-b0aeabd13766

[Registro de fuentes](../README.md)

**Clasificación:** JH: documentado, no ratificado automáticamente.

**Ruta principal:** `/home/gerardo/Desktop/btm/jh/BITACORA.md`

**SHA-256 del contenido original:** `b0aeabd13766d232295d27121ca37341b814c10504b9221f1c01207fa38b2318`

**Copias idénticas localizadas:**

- `/home/gerardo/Desktop/btm/jh/BITACORA.md`

## Texto conservado

```text
# Cierre de código y documentación — 2026-10-04

Actualización 2026-10-04: Gerardo pidió terminar únicamente código y documentación. Generar o editar imágenes queda aplazado hasta que solicite retomarlo. Estado vigente y guía de continuidad: [RETOMAR_JH_20261004.md](RETOMAR_JH_20261004.md).

Corregida la entrada a Ciudadela desde el controlador de navegación de partidas antiguas; ahora ejecuta migración de permisos y visitas del bardo. Corregida la orientación del compañero elegido para hablar desde la mochila. La navegación de Ciudadela admite una salida explícita para cerrar la prueba de compatibilidad. Respaldos en `../backups/cierre-codigo-20261004/`. Ver guía de continuidad para pruebas y límites. Lint sin errores y suite nativa `pendientes` terminada con salida 0 el 4 de octubre: compatibilidad, Coliseo/Ren, bardo, gremio/rutas y ajustes generales PASS; informe de fallos vacío.

# Actualización — 2026-10-03, ajustes sin generación de imágenes

4 de octubre: Gerardo confirmó diseño inspirado en Overlord y textura/acabado idéntico a Mira y Kael para personajes y monstruos. Ambas bases se registran como maestro de acabado; queda resuelta esa carencia de referencia para monstruos. Fondos conservan acuarela/anime y logos regionales deben seguir sus diseños aprobados.

Preproducción de arte autorizada después: referencias BG/personajes revisadas, canon regional y 57 fichas narrativas recuperadas dentro de JH, inventario de 140 PNG actuales y fichas de primera tanda. Ver `docs/arte/PREPRODUCCION_20261003.md`. Faltan los archivos `assets_selected/` de logos; el maestro de acabado de monstruos quedó resuelto con Mira y Kael el 4 de octubre. La generación está ahora aplazada por instrucción expresa. No se generó arte con referencias incompletas.

Regla dorada de arte fijada por Gerardo: logos aplicables, arte maestro de la categoría y descripción escrita son obligatorios antes de generar o editar imágenes. Registrada en `AGENTS.md`, `docs/arte/REGLA_DORADA_IMAGENES.md`, biblia BG, manifiesto y TXT. Las referencias deben revisarse y adjuntarse; material ausente se localiza antes de generar. No se generaron imágenes en esta actualización.

Ampliación posterior: «Una canción sin nombre», bardo Leandro con recorrido de cuatro pistas, comentarios del grupo, enfrentamiento no mortal en el muelle, residencia en monasterio y recital con OST real; registro persistente de pistas musicales escuchadas. Peticiones compartidas de Ysolda/Adela/Rebeca en tablón de Irene, nuevo sendero de rocas y rescate de Dorian dentro de cueva; accesos ligados a aceptar encargos. Se conserva la progresión de partidas anteriores. Detalles en puntos 68–71 del TXT; pruebas nativas `qa-bardo-memoria.txt` y `qa-gremio-rutas-personales.txt`.

Nueva ampliación: entrada del Coliseo con Bastián y dos soldadas; combates organizados por su diálogo. Escolta de Ren desde el tablón de Irene: disfraz, denuncia por 200 o noche de campamento y caravana por 50, pagos excluyentes, hostilidad posterior de Bastián y reencuentro en Extenia. Recursos visuales existentes. Detalles en los puntos 65–67 de `LISTA_AJUSTES_JH.txt`; prueba nativa en `qa-coliseo-fugitivo.txt`.

La lista completa y los estados actuales están en `LISTA_AJUSTES_JH.txt`. Esta entrada sustituye los estados pendientes antiguos que figuran más abajo; el historial se conserva.

- Reglas: alcohol, horarios únicos de Sable, requisitos de Elyra, revancha/hacha Gorrak, contratos de Wren y misión posterior, bolsa de ingredientes, reanimación sin turnos atrasados, apuestas y encuentros de Bosque Gris.
- Vida y misiones: cena de Aldric/Miranda; Perrin/Lía refugiados y trueques; sacerdote con retrato provisional y Nerea aprendiz; Silvan/anillo, Rebeca/flores y muelle, cartas/refugiados/orfanato y cueva/libros de Ysolda; residentes y guardias reutilizados.
- Dieciocho transeúntes con recursos existentes y diálogos cotidianos; escena de autoridad del sacerdote con Ysolda junto al protagonista y restauración al terminar.
- UI: mochila compacta y armas desplegables, mapa centrado en plaza, filtros persistentes, avisos separados, bases de combate existentes integradas y pulso de impacto por código.
- Caché de sprites y texto; medición acotada en `qa-rendimiento-superficies.txt`. Los cambios no certifican todo el rendimiento de una campaña.
- Verificación: `qa-pendientes-sin-arte.txt` y `qa-wren-gorrak.txt`; capturas nativas. Las batallas de prueba se abrevian para comprobar flujo y entrega de premios.
- Arte pendiente: dos sprites religiosos propios, fondos acuarela/heráldica/nocturnos, variantes de poses/orientación asimétrica, cinemáticas y bocetos. No se generó arte en esta tanda.
- Respaldo anterior: `../backups/ajustes-sin-imagenes-20261003`. Guardados de pruebas separados de los del usuario.

---

# Bitácora de Braviestale

## 2026-10-03 — Wren, Thrain, recompensa de Gorrak y compras de Old Nessa

- Corregido el error de interpolación de requisitos: once rótulos literales de Intelecto, Percepción, Carisma y Voluntad usan corchetes escapados en los diálogos de Ciudadela y la exhibición de Gorrak. Las condiciones de atributos se mantienen.
- Gorrak entrega una recompensa base de 100 monedas y 300 EXP, definida en game/data/enemigos.json y sincronizada con tools/enemigos.csv. Los bonos pasivos existentes se suman; el cambio aplica a futuras victorias.
- Thrain ya no cuenta que trabajó en Extenia ni revela quién dirige el reino. Nueva conversación cotidiana sobre su herrería, sin esa entrada de diario.
- Old Nessa permite escoger cantidad, ver coste y saldo, comprar hasta diez unidades de cada objeto y seguir comprando sin repetir el saludo. Cancelar no cobra; tampoco se puede superar el oro disponible. Implementación en game/29_compras_cantidad.rpy y game/31_ciudadela_dialogos.rpy.
- Validación nativa aislada: qa-wren-gorrak.txt, con menú de Wren, charla de Thrain, compra múltiple/cancelación/límites y premio de Gorrak. Batalla abreviada para validar entrega, no balance. Lint aprobado. Guardados reales no modificados.
- Seguimiento de Theron: tras un segundo reporte de INT 6, la prueba nativa se amplió a ambos menús reales de Theron, antes y después de reclutarlo (INT 6 e INT 7). Renderizado, selección y diálogos completados sin excepción con las fuentes actuales. Reiniciar el proceso del juego para cargar los rótulos corregidos; una sesión abierta conserva el guion anterior.
- Respaldos: ../backups/wren-gorrak-20261003. Elyra (tres compañeros previos y carta posterior en Lumensia) y los otros fallos recién reportados siguen pendientes en PAUSA-20261003.md.

## 2026-10-01 — Magia inicial y despertar del Don

- Se conserva el nivel compartido del grupo, que empieza en 1 en partidas nuevas. No se reinician los niveles de partidas guardadas.
- Cada compañero con Don tiene una magia básica desde nivel 1: Dorian/Guijarro (Tierra), Mira/Chorro (Agua), Theron/Chispa (Fuego), Elyra/Ráfaga (Aire), Wren/Luz Restauradora (Luz). Las demás magias mantienen sus requisitos de nivel.
- Sable no tiene Don en el diseño actual: recibe Polvo a los Ojos como técnica física inicial, sin convertirla en maga.
- Kael obtiene inmediatamente la magia básica de su Don: Llama, Chorro, Roca, Ráfaga, Destello o Sombra. Antes de recibirlo solo conserva Primeros Auxilios como utilidad.
- Nuevo label común `presentar_don_recibido`: tarjeta animada con el nombre del Don, su color, una breve descripción del despertar y el nombre/coste de la primera magia. Usa el sonido elemental existente y queda registrada en el diario. La tarjeta se cierra con Continuar y no depende del avance automático del diálogo.
- Se conectó a las seis pruebas de aldeanos y a la elección de emergencia de nivel 5. Solo se presenta una vez por Don.
- Se retiró del diálogo la explicación técnica sobre el bloqueo de la historia: la elección de nivel 5 ahora se expresa como un despertar dentro del mundo.
- Verificación: magias iniciales de todos los compañeros a nivel 1, curación de Wren fuera de combate y ejecución de los seis labels de obtención con sus requisitos reales; captura de cada tarjeta y comprobación de que la magia queda disponible sin subir de nivel.

## 2026-10-01 — Irene y expresiones pendientes

- Se integró el sprite medieval aprobado de la recepcionista, con el nombre Irene. Está visible en el gremio y da la bienvenida la primera vez; presenta a Wren sin reclutarla.
- Irene administra el tablón según el progreso: encargos disponibles, aceptados y resueltos pendientes de cobro. Cada contrato registra su ubicación y objetivo en el diario.
- Los tres contratos iniciales se realizan jugando: despejar goblins en el sendero de Karmilla, escoltar al comerciante desde el camino exterior y recuperar el registro robado cerca del puente. Pagas: 20, 25 y 30 monedas, con los suministros indicados en el registro del contrato.
- Cada contrato siguiente se habilita al cobrar el anterior. Tras los tres aparecen Mantícora Alfa, Cíclope Acorazado y Sirena Matriarca, conservando sus recompensas de 80/100/90 monedas y objetos existentes.
- La recompensa contractual solo se cobra hablando con Irene después de resolverlo, una sola vez. El botín normal de combate sigue siendo independiente. Los encargos especiales pagados en partidas anteriores no vuelven a pagar.
- Wren puede colaborar temporalmente tras acordarlo con ella; se restaura el equipo y la reserva al terminar cada contrato. Ya no se resuelven sus tres contratos mediante un resumen que la reclutaba al instante: tras verificarlos con Irene, el jugador debe invitarla explícitamente.
- Se completó el trabajo pendiente de Mira: neutral, feliz, triste, enojada y sorprendida. Se usa su sprite original como referencia directa. La prueba está en su conversación; algunas respuestas de la aldea ya usan las expresiones correspondientes.
- Se corrigió un error real de los archivos de Dorian: cuatro variantes eran RGB sin transparencia. Ahora las diez imágenes de Dorian y Mira son PNG RGBA y sus esquinas exteriores tienen alfa cero. Se conservaron respaldos antes de reemplazar las variantes.
- Copias para revisión: `Desktop/Mira_expresiones/` y `Desktop/Dorian_expresiones/`. El arte final del juego está en `game/images/sprites/`.
- Arte creado/editado con imagegen integrado. Prompts de Mira y de extracción del fondo en `game/images/sprites/mira_expresiones/generacion.txt`; Dorian conserva su registro y los respaldos originales. La propuesta de Irene y su prompt medieval están en el escritorio.

## 2026-10-01 — Cambios implementados

- Dorian tiene cinco expresiones de prueba: neutral, feliz, triste, enojado y sorprendido. Se conservó el sprite original. La prueba está en su diálogo; se retiró la opción que había quedado por error en el diálogo de Mira.
- Mira ofrece una misión explícita de entregas. Destinatarios adoptados para esta prueba: Bram (ungüento), soldado (vendas) y Nadia (remedio). El diario registra 0/3 a 3/3 y pide regresar con Mira; la recompensa se entrega una sola vez.
- La ayuda temporal de Dorian en la misión de Nadia no lo recluta ni lo deja en reserva. Su prueba contra goblins habilita una opción de reclutamiento que el jugador debe aceptar.
- Kael empieza con puño limpio, sin bonificación de arma. Bram entrega el arma al inventario; el jugador la equipa desde la mochila.
- Se reconstruyen las misiones de Aldenbrock a partir de sus banderas al cargar la partida y abrir la mochila. Las misiones activas aparecen antes del objetivo principal.
- Mochila: el botón de repartir puntos ya no devuelve un booleano al despachador de acciones; se validan los resultados antes de acceder a sus elementos. La apertura desde pausa usa el mismo flujo de acciones que la apertura normal.
- Se corrigieron las barras de desplazamiento que reducían a cero el ancho visible del contenido del diario, inventario y bestiario.
- Combate: orden de turnos en una fila superior con flechas y primer turno resaltado. Acciones en una cuadrícula inferior; a su derecha aparecen las tres fichas de vida y MP del equipo.
- Primer encuentro con cada especie: HP y MP enemigos aparecen como interrogantes. Desde el segundo encuentro se muestran. Dos enemigos de la misma especie en la primera batalla permanecen desconocidos. También se aplica a jefes. Analizar con Theron revela los recursos durante esa batalla.
- Bestiario como diario de campo de Kael: índice de enemigos, ficha con silueta, observaciones, ubicación y recuentos. Tiene tres botones: Anterior, Índice y Siguiente.
- Theron revela las susceptibilidades a estados disponibles en la base de enemigos. Derrotar al enemigo por sí solo no sustituye el análisis.
- Cada personaje tiene un contador de bajas y una frase que se activa una sola vez al alcanzar veinte. El daño periódico conserva la autoría de quien aplicó el estado.
- Se añadió el menú rápido al diálogo: Atrás, Historial, Saltar, Auto, Guardar y Opciones. Auto utiliza la función nativa de Ren'Py.
- Opciones: velocidad de texto, avance automático y su tiempo; volumen general, música y efectos/ambiente con deslizadores y botones para silenciar.

## 2026-10-01 — Regreso del diálogo y escuela

- Restaurado el fondo interior del aula en el nodo `escuela`, como en la versión anterior. El archivo del exterior de la academia se conserva.
- El regreso de los NPC usa una sola transformación con escala 0.40. Antes se encadenaban la transformación del nodo y otra de posición, permitiendo heredar y acumular la escala al pasar desde el diálogo.
- La conversación calcula la posición original con el mismo reparto de NPC que la exploración, evitando saltos al volver al nodo.
- La prueba aislada compara las dimensiones renderizadas de Aldric, Mira y Dorian durante el diálogo y al regresar.

## Arte e ideas pendientes

- Las siluetas actuales se obtienen de los sprites existentes, en tinta marrón sobre papel. Falta producir dibujos propios que parezcan bocetos hechos por Kael, especialmente para enemigos sin imagen disponible.
- Ampliar las observaciones individuales de Kael para todas las especies. Las que todavía no tienen texto específico usan una descripción en primera persona basada en los datos existentes.
- El ejemplo de bestiario aportado sirve de referencia visual; no se incorporaron sistemas de absorción, botín desconocido u otras mecánicas que el juego no usa.
- La referencia de Randel Tales propone cuerpos reutilizables con caras/gestos independientes y escenas ilustradas especiales. Dorian usa por ahora cinco imágenes completas con expresión distinta; separar rostro y cuerpo queda como evolución del sistema de arte.
- Crear ilustraciones especiales para escenas importantes, según se definan esas escenas y sus referencias visuales.

## Verificación

Prueba aislada `game/97_regresion_aldea.rpy`, ejecutada con Ren'Py 8.5.3 y directorio temporal de guardados. Comprueba aceptación de la misión de Mira mediante su menú, entregas idempotentes, equipo manual, ausencia de reclutamiento por ayuda temporal, diario, reparto de puntos sin cerrar la mochila, frase a veinte bajas, análisis de Theron y recursos ocultos en el primer encuentro/visibles en el segundo. Se generaron capturas reales de inventario, diario, bestiario, combate y opciones para comprobar su presentación.

La prueba solo se activa con la variable de entorno `BTM_QA=1`; no se ejecuta durante una partida normal. Resultado: `qa-resultado.txt`.

Respaldo anterior a estas correcciones: `/home/gerardo/Desktop/btm/backups/correcciones-20261001-021754`.

## 2026-10-01 — Ruta de regreso desde Ciudadela

- Las puertas conectan con Camino Exterior, Sendero de Karmilla y Llegada al Puente. El sendero tiene un desvío al exterior de la casa. Todas las rutas abiertas permiten regresar a Ciudadela.
- La flecha sur de Llegada al Puente permanece bloqueada: el puente se derrumbó y no permite volver a Aldenbrock por exploración. El regreso narrativo posterior se conserva.
- La casa muestra un fondo exterior nuevo, puerta y ventanas cerradas. Su flecha norte está bloqueada. El interior es un destino reservado; no se diseñó ni se abre en esta etapa.
- Los avisos explican ambos cierres. El loop de Ciudadela valida los bloqueos al mover y activa los encuentros en los nodos marcados como salvajes.
- Prueba: recorrido de conexiones abiertas desde las puertas, comprobando que se alcanza el puente y el exterior, pero nunca el puente cruzable, el bosque de Aldenbrock o el interior. Capturas reales de ambos límites.
- Fondo generado con la herramienta integrada imagegen, guardado en game/images/bg/bg_casa_karmilla_exterior.png. Prompt completo en PROMPT_CASA_KARMILLA.txt.

## 2026-10-01 — Misiones de Wren, Theron y Coliseo

- Wren pide buscar una Alraune en el sendero de Karmilla. Participa temporalmente en el combate; se restaura después el equipo anterior. La esencia cae de forma garantizada mientras la misión está activa, y se consume una sola vez al preparar el remedio. Preparar medicina no cura instantáneamente a Ralf. Los contratos y la medicina permiten una invitación posterior: ayudar no recluta.
- Theron tiene acciones diferenciadas: buscar el diario en el monasterio, recuperar el códice en el sendero con él y presentar pruebas. Se lo encuentra en biblioteca y monasterio. La expulsión lo desbloquea, pero ya no activa el reclutamiento; se puede posponer o invitarlo explícitamente.
- El diario indica el siguiente lugar y acción. Pedir orientación otra vez no vuelve a iniciar la ficha ni borra el progreso.
- Coliseo: aspirantes, pareja y veterano, desbloqueados en ese orden, además de la exhibición de Gorrak y el duelo de Sable. Los tres premios nuevos se pagan una sola vez; las repeticiones permiten entrenar.
- Pruebas aisladas: combates reales automatizados con trucos de prueba para verificar flujo, premios, ingredientes, conservación del equipo y reclutamiento opcional. Esto verifica funcionamiento, no demuestra balance definitivo de dificultad.

## 2026-10-01 — Catálogo y herramienta de balance

- Fuente ejecutable: `game/data/enemigos.json`, con 42 fichas y 72 nombres de objetos. Incluye 32 enemigos regionales, cinco encuentros nuevos de arco/arena y los rivales Mantícora Alfa, Cíclope Acorazado, Sirena Matriarca, Sable y Gorrak. Estos últimos conservan estadísticas fijas de sus escenas anteriores.
- Campos: rol, elemento, tipo de arma, nivel, sprite, estadísticas opcionales, afinidades, oro y drops con probabilidad/cantidad. Los encuentros exclusivos de misión se excluyen del sorteo de exploración.
- Probabilidades de botín: 0% nunca; 100% garantizado; suerte solo modifica probabilidades parciales. Banderas limitan los ingredientes de misión. Cantidades y objetos se validan al cargar.
- Editor local sin conexión: `tools/editor_enemigos.html`. Permite cargar/editar/descargar JSON y exportar CSV. Copia en el escritorio: `BRAVIESTALE_EDITOR_ENEMIGOS.html`. No sobrescribe el proyecto automáticamente: hay que reemplazar el JSON descargado y reiniciar.
- Exportador/validador: `tools/catalogo_enemigos.py`; tabla en `tools/enemigos.csv` y copia del escritorio. Instrucciones y límites en `tools/LEEME_ENEMIGOS.md`.
- Pendiente: migrar los demás enemigos de escenas históricas que todavía usan `crear_enemigo` directamente. El campo de arma define daño enemigo; no crea equipo nuevo del jugador. El valor nominal de drops no cambia precios de tiendas.

## 2026-10-01 — Expresiones de los demás personajes

- Sable, Theron, Wren, Elyra y Bram tienen cinco imágenes: neutral, feliz, triste, enojado y sorprendido. Archivos RGBA de 1024×1536 en `game/images/sprites/<personaje>_expresiones/`; copia de revisión en `Desktop/Braviestale_expresiones/`.
- Definiciones y escenas de prueba en `game/02_companeros_expresiones.rpy`. Los personajes tienen atributo `image`, usan sus sprites en conversaciones y varias escenas ya cambian de expresión según el diálogo.
- Wren neutral se regeneró desde su base feliz para alinear cabeza, cuerpo y pies y evitar el salto de tamaño al cambiar de expresión. Visor local del escritorio: `Braviestale_expresiones/REVISAR_EXPRESIONES.html`.
- Validación: imágenes renderizadas dentro de Ren’Py, transparencia exterior inspeccionada y dimensiones constantes del lienzo. Capturas `qa-gestos-<personaje>.png`. El sistema sigue usando imágenes completas; boca animada y parpadeo por capas quedan pendientes.
- Herramienta de arte: imagegen integrada. Referencias y prompts en `PROMPTS_EXPRESIONES_COMPANEROS.md`.

## 2026-10-01 — Ideas narrativas y guía musical del escritorio

- `BRAVIESTALE_IDEAS_MISIONES_ROMANCE_DIALOGOS.md`: nueva revisión local de Randel Tales con archivos y mecanismos concretos, 10 encargos del gremio, 10 misiones de arcos, 10 variantes románticas y 10 conversaciones originales entre compañeros. Copia en esta raíz como `IDEAS_MISIONES_ROMANCE_DIALOGOS.md`.
- `BRAVIESTALE_GUIA_COMPOSICION_MIDI.md`: motivos musicales originales, referencias de notas, BPM, compás, instrumentación, armonía, secciones y bucles; combate folk rock, hogar seguro, pérdidas, romance y temas de personajes. Copia en esta raíz como `GUIA_COMPOSICION_MIDI.md`.
- Estas propuestas quedan pendientes. Escribir la guía no genera los MIDI ni reemplaza los OGG actuales; los temas nuevos necesitan selección musical al integrarse. Las ideas no alteran rutas románticas existentes ni convierten misiones en reclutamientos obligatorios.
- Respaldo de código previo a los arcos/datos: `Desktop/btm/backups/arcos-datos-20261001/`.


## 2026-10-01 — Corrección de consistencia de los siete sets

- La revisión anterior verificaba transparencia y dimensiones, pero no identidad de cuerpo, cabello y luz. Se confirmaron variaciones reales entre los sprites completos.
- Nueva composición nativa de Ren’Py: una base fija por personaje y gestos localizados, alineados y con ajuste de color. Máscaras limitadas al rostro, recortadas para conservar flequillo y contorno. Los alias de exploración/batalla también usan esa base.
- Corregidos Dorian, Mira, Sable, Theron, Wren, Elyra y Bram. Se exportaron 35 PNG y se actualizaron las carpetas del escritorio y el visor, que ahora incluye los siete personajes.
- Validación por píxeles: fuera del área de rostro todos los valores RGBA son idénticos al neutral; comparación visual de cinco caras ampliadas por personaje. Esto reemplaza la afirmación anterior de consistencia basada solo en tamaño.
- Configuración: game/images/sprites/composicion_expresiones.json. Composición/exportación: game/01_composicion_expresiones.rpy. Revisión: game/96_qa_expresiones.rpy. Originales preservados en Desktop/btm/backups/expresiones-base-fija-20261001.


## 2026-10-01 — Maquetas MIDI basadas en el PDF de DeepSeek

- 32 MIDI editables en el escritorio, carpeta `Braviestale_MIDI`: 23 temas, tres señales y seis Dones. Tempo, compás, pistas GM y marcadores; motivos de la guía y formas del PDF con correcciones de tiempos y transposición.
- Tres muestras MP3 de 45 segundos para comparar tema principal, combate y despedida. Son maquetas pendientes de valoración; no se sustituyó la música del juego.
- Validación de los 32 MIDI con mido y pretty_midi: sin notas colgadas, tiempos negativos ni solapamientos por canal/tono.
- La corrección de expresiones pasó la QA general de Ren’Py y la comparación de 35 PNG: cuerpo y exterior del rostro idénticos por personaje, fondo transparente.


## 2026-10-01 — Integración de las 32 canciones del PDF

- Petición: poner toda la música en la ruta de audio y conectarla a Ren’Py. Las 32 piezas completas están en `game/audio/music/*.ogg`; originales MIDI y generador conservados en `game/docs_audio/sources/midi/pdf_20261001`.
- 32 nombres explícitos `audio.*`, rutas centralizadas y comprobación de archivos al arrancar. Corregida la falta de sincronización musical del bucle de Ciudadela.
- Temas para lugares y conversaciones, escenas de romance/recuerdo/duelo y los seis Dones. Cuatro selecciones de batalla (normal, criatura desconocida, jefe y Coliseo), más victoria, derrota y descanso. Restauración al contexto anterior después de eventos.
- Corregida la mezcla que podía multiplicar dos veces el volumen al cambiar de música. Render completo Vorbis estéreo con nivel equilibrado y cola de reverberación; no requiere sintetizador instalado para jugar.
- Mapa de usos en `game/docs_audio/AUDIO_MIDI_PDF.csv`; instrucciones y créditos en `README_MIDI_PDF.md`. Respaldo del código y música anteriores en `btm/backups/audio-midi-pdf-20261001`.
- La QA musical pasó: Ren’Py encontró y reprodujo los 32 OGG; selección por nodo, enemigo desconocido, jefe y Coliseo; contextos anidados y retorno al diálogo/mundo. Decodificación completa de los 32 archivos con FFmpeg sin errores. También se corrigió una transición pendiente que podía recuperar un tema anterior al avanzar rápido entre escenas.


## 2026-10-03 — JH: progresión FFIV PSP y revisión de octubre

- Proyecto activo: `/home/gerardo/Desktop/btm/jh`. Los respaldos están en `../backups`; `../vieja.___` conserva material histórico.
- Crecimiento automático por clase para Kael y seis compañeros, niveles 1–100. El punto manual de Kael queda como bonificación adicional; conserva puntos ya invertidos.
- Base de datos y fuentes: `game/data/progresion_ff4_jh.json`. Tabla editable de consulta: `tools/progresion_jh.csv`. Generador: `tools/crear_progresion_ff4.py`. Explicación de adaptación: `progresion-ff4.txt`.
- Enemigos regionales con nivel fijo; atributos, daño y curación adaptados a las curvas. Las fórmulas antiguas de 14 puntos y un punto automático por nivel quedan sustituidas.
- Bestiario oculto hasta combatir; notas de Theron disponibles tras reclutarlo. Revisión narrativa de Karmilla y recursos persistentes conservada.
- Recursos del juego en `game/images`, `game/audio` y `game/data`; fuentes musicales en `game/docs_audio/sources`. Corregidas rutas antiguas de los generadores de audio para apuntar a JH.
- Validación registrada: `qa-revision-octubre.txt` y `qa-balance-ff4.txt` (140 combates simulados). Lint sin errores; conserva avisos previos de manipuladores de imagen obsoletos.
- Respaldo previo a progresión: `../backups/progresion-ff4-20261003`.


## 2026-10-03 — Progreso real de Luz y Sombra

- Diagnóstico: `decision_tutorial` no tenía llamadas desde los diálogos activos. Las cuatro pruebas concretas sí incrementaban tintes, pero los demás favores/investigaciones no contaban. La QA antigua fijaba tintes a cuatro y comprobaba solamente la entrega.
- Sincronización en `game/29_progreso_rutas_don.rpy`, al cargar y después de conversar. Recupera acciones registradas, mantiene avances anteriores, cuenta cada fuente una sola vez y actualiza el diario.
- Luz: objetos devueltos a Miranda, Ysolda y el granjero; protección del huerto con recompensa entregada. Sombra: conversación sobre almas con Ysolda, secreto de Dorian con Tomás, situación del huerto con Greta y robos investigados con el soldado. Las cuatro pruebas específicas siguen siendo una alternativa.
- Los diálogos muestran progreso 0/4–4/4 y explican las acciones. Elegir otro Don cierra estas rutas; no concede varios Dones.
- QA nueva: `game/98_qa_rutas_don.rpy`, decisiones desde cero y entrega real de ambos Dones; recuperación de flags previas, idempotencia y bloqueo por otro Don. Resultados en `qa-rutas-don.txt`. Lint sin errores.
- Respaldo: `../backups/rutas-dones-20261003`.


## 2026-10-03 — Examen de cumpleaños y conversaciones de preparación

- Aldric felicita a Kael por su cumpleaños e invita a un examen al día siguiente de aceptar. Diez preguntas de lore, sentido común y reglas reales; siete aciertos para aprobar. El examen anterior de cinco preguntas queda sustituido.
- La misión permite reintentos tras reprobar, incluso en partidas que ya intentaron el examen antiguo. La fecha se guarda al aceptar; se puede acudir cualquier día posterior durante el horario de Aldric. Para avanzar de día se usa Esperar / pasar el tiempo.
- Premio único: cuatro pociones si se tienen hasta seis; cuatro antídotos si se tienen más de seis, y +1 Intelecto. Aldric guarda objetos que excedan el límite y permite recogerlos después, sin duplicarlos. El premio no entrega un Don; la prueba de Agua conserva su requisito propio.
- Preparación opcional desbloqueada al aceptar: catorce conversaciones temáticas (Bram, Ysolda, Miranda, soldado, Nadia, Mira, Dorian, Héctor, granjero, Greta, Elric, forastero, Perrin y Lia). No se limita a respuestas del examen: incluye materiales, recetas, botín, estados, recursos, armas, turnos, cuidado del grupo, fe y observación. Las notas se guardan en el Diario. Tomás también comenta su preparación.
- Tomás aparece en la escuela el día de la prueba, participa en la escena y después admite que se quemó y deberá estudiar en verano.
- Mecánicas descritas: poción 30% HP máximo (mínimo 30), éter 25% PM máximo (mínimo 20); antídoto trata veneno, quemadura, sangrado, ceguera y barro durante combate. Dormir recupera HP/PM de los vivos; la fatiga no penaliza atributos en el recorrido actual.
- Implementación: `game/29_examen_aldric.rpy`, opciones en `game/21_aldenbrock_dialogos.rpy`, ubicación en `game/03_tiempo.rpy`. QA real con respuestas 6/10, 7/10 y 10/10; pruebas de fecha, reintento, inventario, recompensa única y premio reservado en `qa-examen-aldric.txt`.
- Respaldo: `../backups/examen-aldric-20261003`.

## 2026-10-03 — Panel único de mensajes de combate

- Acción y aviso en un panel opaco bajo la fila de turnos, con altura delimitada y desplazamiento si el texto es largo. Los avisos generales se redirigen a ese panel solo mientras el HUD de combate está visible.
- Inicio y final del encuentro limpian notificaciones anteriores. Cada BattleState tiene aviso propio; solo queda el más reciente y caduca a los cuatro segundos. Temporizadores antiguos no pueden borrar el aviso nuevo ni afectar otro encuentro.
- Archivos: `game/09_combate.rpy`, `game/29_avisos_combate.rpy`. Validación y capturas en `qa-panel-combate.txt`, `qa-combate-panel.png` y `qa-combate-panel-nuevo.png`.
- Respaldo: `../backups/panel-combate-20261003`.


## 2026-10-04 — Arte retomado por Gerardo

30 PNG seleccionados e integrados mediante image_gen: 26 sprites de batalla para Kael, Mira, Dorian, Sable, Wren, Elyra y Theron (21 poses y cinco bases nuevas), y cuatro fondos de Karmilla en acuarela (exterior/interior día/noche). Los originales se conservan. Selector de poses integrado y fondos domésticos según tanda. Lint sin errores y QA nativa ampliada PASS; regresión de octubre salida 0. Prompts, referencias, selección, capturas y pendientes de material: [estado de arte](docs/arte/produccion_20261004/ESTADO.md). Toda la producción del juego aún no está terminada: siguen faltando emblemas y referencias específicas de otras categorías.

```

# A26 · censo técnico y diálogo diario, en desarrollo

## Autoridad y entregables
Encargo A26-MATRIZ-NPCS-Y-DIALOGOS.md: cada personaje aplicable con ID/sprite/posiciones por tanda; al menos tres temas diarios distintos y limitados con memoria/no repetición. Servicios y misiones no se agotan con la conversación cotidiana. No es encargo completado por exportar un censo.

## Descubrimiento ejecutado, no muestra manual
Se exportaron 273 IDs candidatos al conciliar registros reales de rutinas, arte y perfiles; 237 fueron observados en 1062 filas de tres contextos preparados. Cero errores de consulta. Hay símbolos, roles, antagonistas y posibles aliases: NO se afirman 273 personas distintas con horario aprobado. Falta conciliar todas las condiciones/quest/muerte/reclutamiento y las filas no observadas. CSV/Markdown calculados en `A26-npcs/MATRIZ-BASE-REGISTRADA.*`.

## Identidades cotejadas por sprite y runtime
- Guardia corpulento: ID real `guardia_muralla`, recurso `soldado_ciudadela_corpulento.png`, variante `corpulento`. Este rol tiene relevo por tandas; sus temas personales deben condicionarse a esa presentación para no dárselos al relevo con otra cara.
- Alto rubio del Coliseo: `guardia_coliseo_izq`, recurso `soldado_ciudadela_rubio_alto.png`. El ID separado `soldado` usa la imagen original de pelo oscuro: NO adjudicarle por error el miedo a Sable o el rechazo de Elyra.
- Cotejados tres PNG existentes con visión, hashes y102 proyecciones de guardia a dos días. No se generaron personajes/nombres nuevos ni se desbloqueó el gate artístico.

## Canon autoral y primer corte integrado
Confirmado por el autor: corpulento con función, comida al acabar turno y opinión sobre otro personaje; rubio con miedo a Sable sólo cuando no está entre los dos slots activos, cortesía hacia Mira/Wren presentes y una invitación rechazada por Elyra, sin pareja pasada ni crueldad universal.

Implementado y probado como corte vertical, no roster entero: `guardia_muralla/corpulento` y `guardia_coliseo_izq/rubio_alto`, tres temas diarios por rol/presentación, dos variantes largas por tema y cierre breve al agotar el banco. Memoria de día/temas/contadores con save/load y progreso portable. No gasto de tandas, afinidad ni recompensa; el avatar y las misiones habituales siguen accesibles tras agotar charla. Condiciones de relevo/presencia y prioridades de campaña originales se conservan.

Los diálogos concretos nuevos y las opiniones sobre el oficio de Thrain son redacción de implementación revisable, NO canon ratificado por el simple hecho de instalarlos. No se crean nombres, actores, horarios o imágenes. QA focal ES/EN, texto realmente mostrado, Sable presente/ausente y dos guardias sin clones; diez pruebas puras y lint exit0 con advertencias heredadas. Se corrigió el descubrimiento automático del renderer para no confundir varios roles que usan el mismo tag de imagen con varias personas presentes; Mira/Wren explícitas siguen reconocidas en regresión nativa. Evidencia: `A26-npcs/APLICACION-DIALOGOS.json`, `RUNS.json` e `INSTALADO-SMOKE.json`.

Pendiente: conciliar el censo completo, todas las condiciones/ausencias/rutas y el banco de los demás personajes aplicables. No se certifica campaña completa ni activación de estos cambios en el juego visible, que no se reinició.

No se implementa otro scheduler: se reutilizan rutinas/guardias/convivencia actuales. No afirmar cobertura de todas las rutas ni diálogos nuevos por snapshots de descubrimiento.


Corrección de evidencia: el primer exportador usaba `aldenbrock` donde el enum real es `previa`; esos horarios quedan sustituidos por el export v2 con asserts de CAMPANA_ORDEN y ruta real del renderer. La tabla conserva273 IDs candidatos (no personas únicas),237 observados y1062 filas, cero errores. No confundir corrección de medición con implementación de los temas diarios.


## A26b · Lumensia: tres vecinos e interiores corregidos

Implementado y probado: Federica (`vec_lum_ceria`), Cosme (`celin_lumensia`) y Prudencia (`vela_lumensia`) tienen tres temas diarios con memoria, rotación finita y cierre breve. Las variantes posteriores de Cosme/Prudencia requieren progreso real de LUM-02/LUM-04; no se resuelven sus arcos, se curan recursos o se reservan habitaciones hablando. Contadores por contexto no permiten repetir el mismo tema dos veces en un día. Se conserva el avatar habitual para servicios/misiones.

Autoridad: contenido derivado del metadato/arcos V2 activo, con redacción nueva revisable. NO canon ratificado automáticamente. Las fichas Markdown que el metadato enlaza para Cosme/Prudencia no se encontraron; no se inventó una biografía que las sustituyera. La prueba de finales de esos arcos usa estados preparados, no recorridos completos de las misiones.

Visión detectó que taberna/posada mostraban la plaza genérica. Se enlazaron sus interiores específicos YA existentes, sin generar imágenes ni tocar botica, otros nodos o una asignación posterior deliberada. No se certificó arte nocturno nuevo ni se aprobó el acabado de los sprites provisionales.

Verificado: 15 pruebas de lógica/selector, QA nativa civiles ES/EN (16 accesos del mundo,42 acciones y2 cargas por idioma), regresión nativa guardias ES/EN (6 accesos,13 acciones y1 carga por idioma), líneas realmente mostradas, actor correcto, bounds/BG y recursos/estado invariantes. Selector de múltiples elegibles: pruebas locales del código, no escenario nativo multielegible acreditado. Lint0 conserva advertencias heredadas/alto init. Cinco fuentes instaladas, hashes de los paquetes nativos; ningún fixture copiado. Smoke ejecutó los cinco IDs desde módulos instalados. Evidencia `A26b-vecinos-lumensia/APLICACION.json`.

Matriz CSV/Markdown actualizada con cinco IDs certificados POR ALCANCE y268 pendientes de conciliación entre273 candidatos; no son necesariamente273 personas distintas. Pendiente no significa que el diálogo legado no exista. A26 exhaustivo, campaña completa, aceptación artística y activación en la partida visible siguen sin certificar. No se reinició esa partida.


## A26c · Luciana, Enzo y Marcelo; selector multivecino nativo

Integrados otros tres IDs existentes: Luciana vec_lum_naire, Enzo vec_lum_uren y Marcelo vec_lum_yuren. Tres temas diarios por persona, variantes/cierres finitos y contexto posterior de Enzo condicionado a LUM-02. No se completa la misión, produce una canción, cura, reserva o entrega recompensa por esta charla. Las frases/hábitos son redacción revisable sobre metadatos activos propuestos, no canon nuevo ratificado.

El selector AHORA se probó nativamente con actores realmente co-localizados: Federica/Luciana en botica y Cosme/Enzo en taberna. Se elige al segundo sin confundirlo con el primero; cuotas independientes, cancelación del selector/tema sin mutación y avatar habitual conservado. Ya no es sólo la prueba con callbacks que se describió históricamente para A26b. Archivo de Marcelo corregido usando el interior específico que ya existía, sin PNG nuevo. No se certifican nuevos fondos nocturnos o aceptación artística.

Dieciocho pruebas iniciales, cuatro recorridos nativos finales y regresiones pertinentes tras corregir el aviso diferido de LSP (una sola función pública lineas y base privada). Civiles por idioma18 accesos,57 acciones y2 cargas; guardias6 accesos,13 acciones y1 carga. Historias completadas fueron estados preparados, no misiones jugadas completas. Lint0 con advertencias conservadas. Tras la nueva orden de idioma sólo se ejecutaron cinco pruebas lógicas pertinentes y144 consultas españolas; se conservaron los recorridos previos ya terminados, no se lanzaron nuevas baterías inglesas por simetría. Evidencia A26c-oficios-lumensia/APLICACION.json y POST-LSP-ES.json.

Cifra actual que sustituye la del corte anterior: ocho IDs certificados por alcance y265 pendientes de conciliar en273 candidatos; no se asumen273 personas únicas. Campaña completa, A26 exhaustivo, arte y activación en partida visible no certificados.

### Cadencia de idioma vigente
Orden autoral IDIOMA-DESARROLLO-ES.md: español para el desarrollo y QA pertinente del contenido cambiante. Inglés existente, claves, labels, contratos y guardadas se conservan. Se anotan pendientes ligeros en PENDIENTES-TRADUCCION-BETA.json; antes de beta habrá reconciliación/traducción íntegra y QA inglesa localizada. No es cambio de canon ni supresión del inglés.


## A26d · Brígida, Dolores y Esteban; desarrollo español

Tres IDs existentes de Ballenar integrados: vec_bal_bela (Brígida), vec_bal_eume (Dolores) y vec_bal_falen (Esteban). Cada uno con función, momento personal y vínculo/opinión, tres temas diarios, variantes/cierres finitos, memoria y cuota independiente. Brígida/Dolores comparten selector real del registro. Contextos de BAL-04/BAL-02 condicionan variantes posteriores sin resolver misiones ni prometer regresos/cartas entregadas. No apertura de termas, suministros concedidos, curas, nueva canción, horario o NPC. Redacción revisable basada en metadatos V2 activos, no canon nuevo ratificado.

Doce pruebas de lógica, recorrido nativo español de veinte accesos del mundo/sesenta y tres acciones/dos cargas, regresión española de guardias seis accesos/trece acciones/una carga; Luciana/Enzo se recorren dentro del primero. Texto realmente mostrado, actor/fondo/bounds, cuotas/cancelación, prioridad de la escena del consejo y no mutación de historia/HP-MP/oro/ítems/party/reloj comprobados. Historias completas se PREPARARON para las ramas; no se afirma jugarlas de principio a fin. Lint0 sin excepción de inicialización, advertencias heredadas conservadas.

Registro y casa del consejo pasaron del fallback exterior genérico a sus interiores específicos ya instalados y vistos, sin PNG nuevo ni cambios en CG/global/otras ciudades o asignaciones deliberadas. Arte previo provisional, no aceptación artística o nueva variante nocturna.

Aplicada la cadencia española: ninguna traducción/batería inglesa nueva. El argumento/campo inglés requerido conserva el contrato con fallback ES para estos nueve temas, explícitamente PENDIENTE de traducción/reconciliación beta. Literales ingleses anteriores intactos. Registro ligero por archivo/claves en PENDIENTES-TRADUCCION-BETA.json. Evidencia A26d-ballenar/APLICACION.json, RUNS.json e INSTALADO-SMOKE.json.

Cifra vigente: once IDs certificados POR ALCANCE y262 pendientes entre273 candidatos, no necesariamente personas distintas. Posiciones y condiciones exhaustivas, resto de bancos, arte, campaña y activación visible siguen sin certificar. No se reinició la partida visible ni se tocaron C/D o el cron.


## A26e · oficios de Ballenar ·1-11-2026

Integrados tres IDs existentes, no NPC nuevos: `vec_bal_odel` Leopoldo (herrero naval), `vec_bal_lisel` Salomé (aprendiz), `vec_bal_otil` Fermín (pescadero). Fuente: metadata/arco vigente; voces nuevas revisables, no ratificación automática de fichas o propuestas. Nueve temas, dos variantes por tema y cierre finito, tres temas/día. Se usa el scheduler/renderer/memoria común, sin premios, servicios gratuitos, curas, movimiento de compañeros, reloj o progreso de misiones por hablar.

Fermín distingue el estado de BAL03: el acuerdo de pesas se menciona sólo después de completar los pasos reales del arco. Cambiar el estado de la historia no permite repetir tema ya visto ese mismo día. La prueba preparó los estados antes/después: NO se jugó BAL03 ni se cobró su recompensa. Las cuotas de Leopoldo y Salomé, presentes juntos en herrería, son independientes; cancelar selector/tema no consume charla.

La herrería reutiliza `bal_herreria-dia-v1.png` ya existente mediante vínculo focal; no es nuevo arte o aprobación y no pisa fondos asignados deliberadamente. Mercado usa `bg_mercado_ballenar` real. Recursos de día reutilizados, no se certifica una variante nocturna nueva.

7 puras, lint0, nativo ES15acciones de mundo/46menús/2guardar-cargar, todas las líneas de variantes solicitadas, geometría/fondos por línea y regresión guardias pasan. Tres capturas revisadas técnicamente. Baselines y5fuentes aplicadas con hashes/smoke instalado en `.hermes/work/braviestale-cierre-20261031/A26e-oficios-ballenar/APLICACION.json`. Español fuente única, fallback ES en contrato inglés, traducción/QA localizada antes de beta.

La matriz registra14IDs con charla diaria parcial verificada, de273IDs candidatos de rol/símbolo/alias; quedan259IDs por conciliar, NO259personas sin diálogo demostrado. El snapshot original y sus posiciones se conservan. Esto NO completa A26, todos los horarios/rutas, campaña o aceptación artística.


## Actualización A26f · puerto de Ballenar · español

Integrados Néstor (`vec_bal_senae`, auxiliar en muelle), Esperanza (`vec_bal_iria`, repartidora en puerto) y Gonzalo (`vec_bal_naldo`, pescador en puerto). Se conserva su identidad/posición y arte existente; Enriqueta/Otis/Mateo son de Extenia y NO se trasladaron. Tres temas por NPC, dos variantes base por tema y cierre finito; memoria/rotación/cupo3 diario. Reacciones opcionales requieren acompañante en los dos activos y responsivo, no reserva/KO.

Catálogo17 IDs con slice diario parcial, NO toda la matriz. Pruebas:3puras, UI nativa12accionesmundo/40menús/9selectores y2cargas, cancelación sin gasto,18variantes base, cierres, geometría y regresión Luciana/guardias. No quest/recompensa/curación/cambio de reloj o party. Evidencia: `A26f-puerto-ballenar/APLICACION.json` en coordinación; este es contenido implementado, no ratificación automática de nuevo trasfondo. Inglés nuevo pendiente beta.

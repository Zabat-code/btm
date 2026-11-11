# Propuestas BTM · investigación de mecánicas, segundo lote

Estado: PROPUESTA, NO CANON, NO IMPLEMENTADO NI AUTORIZADO PARA DESARROLLO. Son ideas para revisión del autor; el contenido de las escenas y las consecuencias no existen por el hecho de aparecer aquí. Evidencia local: lectura estática, no prueba de partida. Este documento es nuevo y no modifica `15_ideas_galgames_ff9.md` ni el código. Identificadores N01–N20 son independientes de los G01–G32; cuando hay afinidad temática se indica y se pide deduplicar antes de contar.

## N01 · Reconocer que el silencio puede ser suficiente
Escena/sistema: visita de regreso con Greta. Interacción: Kael puede esperar unos instantes en silencio o despedirse sin pedirle explicaciones. Consecuencia: en ambas opciones se respeta su espacio; el texto final reconoce la decisión, sin asignar recuperación emocional automática. Existente: `game/68_aldea_habitantes.rpy:59–62` ya escribe espera y silencio. Riesgos: insistir en una conversación que contradiga su estado o duplicar la escena actual; verificar después de todos los cambios de campaña.

## N02 · Elegir dónde dejar el cuaderno
Escena/sistema: visita de regreso con Tomás. Interacción: al dejar un cuaderno, escoger una ubicación accesible o guardarlo hasta otra visita. Consecuencia: si se deja, una descripción posterior indica dónde quedó; no supone que Tomás lo lea ni que mejore. Existente: `game/68_aldea_habitantes.rpy:52–54` menciona el cuaderno y no exigir que lo termine. Riesgos: inventar mobiliario, autonomía o una recuperación; respetar la puesta y las decisiones autorales.

## N03 · Pedir permiso antes de cambiar un objeto de lugar
Escena/sistema: regreso a casa de Dorian con Nadia. Interacción: Kael pregunta antes de mover el cesto o decide no tocarlo. Consecuencia: un gesto o texto reconoce el respeto a su espacio, sin convertirlo en prueba de comunicación ni alterar su condición. Existente: `game/68_aldea_habitantes.rpy:48–51` describe su gesto junto al lugar de los cestos. Riesgos: imponer una capacidad, forma de comunicación o estado médico no verificados; no utilizar arte provisional como referencia aprobada.

## N04 · Señalar el límite entre estable y curado
Escena/sistema: consulta del estado de Miranda. Interacción: Kael puede pedir a Mira una explicación de lo que sí sabe o cerrar la consulta. Consecuencia: se presenta un texto distinto para estado estable y recuperación confirmada, sin dar pronóstico. Existente: `game/68_aldea_habitantes.rpy:39–47` distingue ramas y advierte que estabilidad no equivale a curación. Riesgos: inventar plazos, conocimientos de Mira o un método médico; mantener la condición exacta de cada rama.

## N05 · Ordenar una mesa sin borrar las huellas de otros
Escena/sistema: visita a un refugio ya habilitado. Interacción: elegir despejar solo un lugar de paso o dejar la mesa tal como está. Consecuencia: la descripción posterior registra si quedó un espacio libre; ningún objeto personal desaparece ni se entrega automáticamente. Existente: `game/69_convivencia_companeros.rpy:99–110` incluye refugio y descanso. Riesgos: inventar objetos de víctimas, hacer que limpiar equivalga a resolver duelo, duplicar una escena existente. Comparar G07, que trata comportamiento tras reconciliación; aquí no se presupone reconciliación.

## N06 · Dejar elegir a quién pertenece la tarea
Escena/sistema: revisión de equipo en la forja de Thrain. Interacción: preguntar al miembro presente si desea entregar su arma para una revisión visual o mantenerla. Consecuencia: solo se muestra información ya conocida si acepta; negarse no impide comerciar ni cambia afinidad. Existente: `game/99_forja_vinculos_20261031.rpy:50–59,98` define inspección y participantes; no se sabe aún si ya incluye esa elección. Riesgos: añadir consentimiento repetitivo o volver inaccesible una función existente; comparar G05 sin presentar esto como avance en el oficio.

## N07 · Un inventario de instrumentos sin propiedad asumida
Escena/sistema: teatro y sala de música. Interacción: examinar un instrumento o consultar a su responsable, si ya existe y está presente; no se puede tomar automáticamente. Consecuencia: el examen muestra únicamente descripción verificada, y consultar puede aportar una frase atribuida; no se incorpora el objeto al inventario. Existente: `game/77_ocio_teatro_casino.rpy:346–384` contiene teatro y sala de música. Riesgos: inventar instrumentos o responsables; bloquear escena si el NPC no existe. Confirmar primero recursos y guion.

## N08 · Diferenciar ensayo de función pública
Escena/sistema: programación teatral. Interacción: elegir ver la información de una actividad ya programada o marcharse, sin asumir que una audición es una actuación ante público. Consecuencia: el encabezado indica el tipo real de actividad y su coste temporal si existe; abrir información no inicia batalla. Existente: `game/77_ocio_teatro_casino.rpy:354,403–431` contiene programación, función, poesía y audición diferenciadas. Riesgos: duplicar rótulos existentes o dar por disponible una función bloqueada; respetar las guardas reales.

## N09 · Proteger una conversación del volumen de la música
Escena/sistema: reproducción musical en teatro. Interacción: el jugador puede reducir temporalmente la música antes de iniciar una conversación disponible. Consecuencia: la mezcla anterior se restaura al salir, incluso si cancela; no se detiene la escena ni se marca completada. Existente: `game/77_ocio_teatro_casino.rpy:99–114,376–384` controla reproducción y audio; los ajustes de accesibilidad deben auditarse. Riesgos: duplicar controles globales, no restaurar preferencias o afectar accesibilidad auditiva. No es una nueva escena social G21.

## N10 · Una prueba de armas que distinga instrucciones de resultado
Escena/sistema: prueba de Bram. Interacción: consultar «qué cuenta» o «qué he hecho» sin volver a aceptar la prueba. Consecuencia: una vista enseña solo progreso real y distingue derrotas propias de remates ajenos; leerla no crea avances. Existente: `game/88_encargos_aldea.rpy:112–120` describe esas condiciones. Riesgos: el contador real podría usar criterios distintos; localizar su contrato antes de mostrar valores. Fusionar con M06/RPG-05/RPG-11, no contarlo como idea adicional independiente.

## N11 · Prueba de ingredientes con resultado reversible
Escena/sistema: encargos culinarios. Interacción: comprobar si se tienen ingredientes sin seleccionar preparar. Consecuencia: se muestra disponibilidad del encargo actual y nada se consume ni avanza la tanda. Existente: `game/99_encargos_cocina_20261031.rpy:32,63–66,108–144` contiene fase, fórmula y menú. Riesgos: posible duplicado funcional completo de M10; excluir hasta revisar la interfaz y fusionar si corresponde.

## N12 · Conocer la procedencia de una receta, no su valor sentimental
Escena/sistema: receta ya obtenida por encargo culinario. Interacción: abrir una nota de receta y escoger consultar quién la compartió o cerrar. Consecuencia: se muestra solo el nombre verificable del solicitante y el momento registrado, no se inventa una historia familiar. Existente: `game/99_encargos_cocina_20261031.rpy:25–36,42–48` usa solicitante, fórmula y nota de diario. Riesgos: atribuir una autoría culinaria que el código no afirma o mostrar nombres de personajes ausentes; procedencia es distinta de autoría. Comparar G06, que pide recordar una cena.

## N13 · Clasificar la nota como observación de combate
Escena/sistema: bestiario de la cabra de pizarra. Interacción: después de ver una embestida, decidir si consultar una nota sobre la señal previa. Consecuencia: la ficha puede señalar el hecho observado, no todas las debilidades. Existente: `game/59_fauna_norte.rpy:20–21,63–78` escribe aviso y contraataque. Riesgos: redundancia directa con FANTASÍA-09 y M01; excluir del recuento independiente hasta fusionar.

## N14 · No convertir una variante en otra especie
Escena/sistema: bestiario de cuervo montañés. Interacción: comparar su ficha descubierta con la del cuervo del bosque, o cerrar sin comparar. Consecuencia: la vista distingue nombre, zona y notas disponibles sin inferir parentesco biológico. Existente: `game/59_fauna_norte.rpy:4–9,19–20` deriva datos iniciales y nombre de la variante. Riesgos: herencia de código no prueba identidad biológica, solapar información oculta o afirmar diferencias no verificadas.

## N15 · Precio antes de cantidad, sin operación involuntaria
Escena/sistema: botica regional. Interacción: consultar precio unitario y elegir cantidad o cancelar. Consecuencia: el total se calcula desde el precio válido y se vuelve a validar al confirmar; consultar no compra. Existente: `game/80_comercio_regional.rpy:22–37` calcula precio, límite y compra; `:72–99` dibuja pantalla. Riesgos: funcionalidad ya presente, precio desactualizado si cambia carisma o dinero; excluir si la interfaz ya lo hace.

## N16 · Una venta que preserve copias equipadas
Escena/sistema: venta de materiales/equipo. Interacción: inspeccionar cuántas copias están equipadas y cuántas son vendibles, luego vender una o cancelar. Consecuencia: la operación respeta el filtro existente y no desequipa a nadie. Existente: `game/80_comercio_regional.rpy:39–55` excluye copias usadas por el equipo. Riesgos: mostrar números inconsistentes con roster; se fusiona con FANTASÍA-11 y no se cuenta dos veces.

## N17 · Información sin desvelar una entrada secreta
Escena/sistema: ruta bloqueada del mapa. Interacción: inspeccionar una salida conocida o continuar explorando. Consecuencia: un motivo público muestra «cerrada ahora»; si la razón es secreta, no se revela. Existente: `game/65_campana_nodos.rpy:70–91,93–107` evalúa accesos y avisos. Riesgos: revelar una región no descubierta o duplicar ROL-15/FANTASÍA-12; tratar como la misma propuesta de interfaz.

## N18 · Autor, destinatario y conocimiento por separado
Escena/sistema: lectura de un documento ya encontrado. Interacción: consultar procedencia o regresar al texto. Consecuencia: campos desconocidos se muestran como desconocidos; leer el documento no informa automáticamente a otros personajes. Existente: `game/89_campana_documentos.rpy:17` contiene lectura de diarios, pero requiere auditar contenido concreto. Riesgos: un autor con nombre en una fuente histórica no es necesariamente canon; coincide parcialmente con ROL-09 y debe fusionarse.

## N19 · Corregir un mensaje sin reescribirlo por otro
Escena/sistema: revisión de la carta de Elric. Interacción: después de la revisión ya escrita, el jugador puede consultar qué propósito práctico tiene la corrección o continuar. Consecuencia: Mira explica, si se autoriza un texto nuevo, que el mensaje sigue siendo de Elric; no decide por Ysolda. Existente: `game/88_encargos_aldea.rpy:145–165` ya muestra que Mira respeta frases y firma. Riesgos: convertir a Mira en correctora genérica o repetir su línea; descartar si no añade contenido significativo. G11/M04 tratan privacidad, no autoría, pero hay posible solapamiento de escena.

## N20 · Guardar una instrucción práctica sin guardar un secreto
Escena/sistema: misión de carta de Elric. Interacción: al consultar el diario, elegir ver el siguiente paso o cerrar. Consecuencia: se muestra destinatario y fase ya conocidos, no el contenido sentimental; el jugador no recibe información nueva sobre Ysolda. Existente: `game/88_encargos_aldea.rpy:123–179` y `game/12_diario.rpy:116–157`. Riesgos: duplicado directo de M04/ROL-03; excluir del conteo independiente.

## Estado del recuento
20 candidatos N registrados, no 20 propuestas independientes verificadas: N10, N11, N13, N16, N17, N18 y N20 identifican solapamientos y no se cuentan por separado. N03, N07, N15 y N19 requieren revisión adicional de escena o interfaz. Se preservaron G01–G32; falta contraste completo con todas las propuestas 01–15 y completar el mínimo de 50 ideas realmente distintas.

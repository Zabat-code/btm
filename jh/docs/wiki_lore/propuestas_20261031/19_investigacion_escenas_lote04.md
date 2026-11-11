# Propuestas BTM · escenas de personaje, cuarto lote

PROPUESTA / NO CANON / NO IMPLEMENTADA. Basado en lectura de guion, no en ejecución. Son decisiones hipotéticas para revisión del autor; no se asigna al canon nada que aparezca únicamente como consecuencia propuesta. Requisitos de presencia, flags, idioma y orden de campaña deben verificarse antes de cualquier desarrollo. No se modifica G01–G32 ni sus archivos.

## Q01 · La hombrera no cuenta por él
Escena: al comienzo del arco de Dorian, antes de los sucesos de su familia. Interacción: Kael pregunta por el ajuste de la hombrera o evita comentar su apariencia. Consecuencia propuesta: Dorian puede explicar por qué la lleva o esquivar la pregunta con humor; ninguna respuesta convierte la armadura heredada en el origen único de su ambición. Existente: `game/51_arcos_dorian.rpy:4–13` identifica la hombrera y su deseo de estatus. Riesgos: reducirlo a inseguridad, inventar detalles del abuelo, repetir una conversación ya existente. Comparar G18 (hábito útil) y G27 (broma): no se presupone ninguna de ambas.

## Q02 · Un ejercicio que no premie pegar más fuerte
Escena: entrenamiento de Dorian con Sable. Interacción: Kael observa un ejercicio de esquiva o se aparta para no estorbar; Dorian y Sable dirigen la práctica. Consecuencia propuesta: si observa, Kael recibe una explicación sobre esperar una apertura; no suben estadísticas ni se asume victoria. Existente: `game/51_arcos_dorian.rpy:26–38` escribe esquiva, obstáculos y espera. Riesgos: duplicar el entrenamiento o robar agencia a Sable; posible aplicación de G23, por lo que no se cuenta por separado si la escena repite ayuda entre compañeros.

## Q03 · Reparar el daño causado por una competición, no ganar a Mira
Escena: después de la confrontación de Dorian y Mira, solo en la rama correspondiente. Interacción: Kael puede reconocer que participó en tratar el duelo como rivalidad o dejar que Dorian decida si quiere hablar. Consecuencia propuesta: Mira no se convierte en premio ni tiene que mediar; no se impone perdón inmediato. Existente: `game/51_arcos_dorian.rpy:62–77` contiene dos ramas y una objeción explícita de Mira. Riesgos: crear una culpa que Kael no tenga en la rama alternativa, y solapar G03/G07; requiere decisión del autor.

## Q04 · La diferencia entre preguntar por Héctor y afirmar su destino
Escena: antes del reencuentro de Dorian con Héctor. Interacción: al revisar información sobre el hacha, elegir anotar «destino desconocido» o cerrar la consulta. Consecuencia propuesta: el diario no convierte la creencia de Dorian en hecho ni insinúa anticipadamente que Héctor vive. Existente: `game/51_arcos_dorian.rpy:16–23,41–53` muestra creencia inicial y reencuentro; `docs/wiki_lore/AUTORIDAD_Y_ESTADOS.md:24` exige distinguir creencia y verdad. Riesgos: filtrar el reencuentro, llamar equivocada una creencia sin conocimiento del protagonista; coincide con G12 como mejora de diario y debe contarse como variante técnica.

## Q05 · Una casa que necesita provisiones
Escena: llegada a la casa de Elyra. Interacción: consultar qué provisiones están disponibles o aceptar salir después; no sacar objetos de la casa sin permiso. Consecuencia propuesta: al elegir consultar se presenta una lista mínima de suministros ya presentes, sin crear inventario nuevo. Existente: `game/54_arcos_elyra.rpy:14–23` afirma que pueden dormir allí y que la comida no aparece por magia. Riesgos: inventar existencia o precio de comida, confundir hospitalidad con obligación económica; revisar G06/G21 y el sistema de descanso ya escrito.

## Q06 · Una puerta que su dueña puede mantener cerrada
Escena: primera visita de la casa de Elyra. Interacción: Kael pregunta si puede entrar en una habitación o permanece en el espacio ofrecido. Consecuencia propuesta: Elyra puede aceptar, proponer otro lugar o reservar su privacidad; no se trata una negativa como pérdida de afinidad. Existente: `game/54_arcos_elyra.rpy:14–23` describe la casa heredada y habitaciones antiguas. Riesgos: atribuir habitaciones específicas, dar a Kael acceso a recuerdos no autorizados o duplicar G25 sobre acompañamiento. La escena concreta debe ser seleccionada por el autor.

## Q07 · Un recuerdo escuchado no es una llave para interrogar
Escena: después de que Elyra nombre a Belios ante Alindras. Interacción: si Kael está autorizado a saberlo por otra vía, puede preguntar si Elyra quiere hablar o cambiar de tema; si no, no aparece la opción. Consecuencia propuesta: el personaje conserva el control del tema y no se activa automáticamente la visita a la tumba. Existente: `game/54_arcos_elyra.rpy:28–42,48–60` escribe la conversación y visita posterior. Riesgos: en el guion Kael no necesariamente presencia el intercambio; bloquear con guardas de conocimiento verificadas, no solo de haberla visto como jugador. Se relaciona con G11/G25 y no se cuenta independientemente sin revisión.

## Q08 · Un mapa que conserve la corrección de la marea
Escena: viaje en el que Elyra y Theron conversan sobre la costa. Interacción: si Kael obtiene esa información de manera diegética, puede consultar el mapa corregido o mantener el recorrido actual. Consecuencia propuesta: el texto del mapa distingue paso con marea y dato aún no comprobado; no abre rutas nuevas por sí solo. Existente: `game/69_convivencia_companeros.rpy:159–168` escribe que Theron anota la marea y explica que se trata de una escena sin Kael. Riesgos: dar al protagonista información que no recibió; no inventar un nodo geográfico. Diferenciar de G10, pista entre varios.

## Q09 · Pedir por el nombre que Sable elige
Escena: encuentro con alguien que conoció a Sable por otro nombre. Interacción: Kael puede presentarla usando el nombre que ella indicó o permitir que ella misma se presente. Consecuencia propuesta: se conserva la autonomía de Sable; no se revela su nombre anterior si la escena no lo ha hecho. Existente: `game/55_arcos_sable.rpy:24–33,37–47` muestra reconocimiento previo y su petición de ser llamada Sable. Riesgos: revelar su pasado o hacer de su nombre un acertijo para el jugador; condición de presencia y conocimiento indispensable. Comparar G11 sobre confidencia.

## Q10 · Pedir instrucción antes de recoger las armas
Escena: antes de la salida de Sable con Marek. Interacción: Kael confirma si debe guardar sus armas o mantenerlas accesibles; ella decide. Consecuencia propuesta: las armas permanecen protegidas sin cambiar estadísticas ni inventario hasta resolver el flujo real del combate. Existente: `game/55_arcos_sable.rpy:37–50` escribe que las deja con Kael y pelea a mano limpia. Riesgos: duplicar preparación existente o alterar equipo permanentemente; reconciliar con el sistema de guardado y ambas ramas de Marek.

## Q11 · Un remo no implica una reconciliación total
Escena: encuentro de Sable y Marek en el bote. Interacción: si hay una pausa autorizada, Kael puede entregar el remo solicitado o esperar fuera de la conversación; no empuja a ninguno a perdonar. Consecuencia propuesta: se resuelve una tarea concreta mientras la conversación pendiente sobre Geras sigue pendiente. Existente: `game/55_arcos_sable.rpy:37–47` contiene petición del remo y reconocimiento de asuntos pendientes. Riesgos: invadir una escena entre padre e hija y solapar G07/G23; variante, no suma sin revisión.

## Q12 · No usar una rama como si fuera la otra
Escena: registro posterior a la confrontación marítima. Interacción: consultar el diario correspondiente a la propia partida. Consecuencia propuesta: si Marek vive, el resumen no habla de su muerte; si se escribió y activó la rama mortal, no lo presenta como vivo. Existente: `game/55_arcos_sable.rpy:51–77` contiene ambas ramas y flags distintos. Riesgos: no existe evidencia de todos los puntos de actualización del diario; revisar orden de batalla y guardadas, y no imponer ninguna rama como canon. Es corrección potencial de continuidad, no escena narrativa separada.

## Q13 · Consentimiento para pasar una nota de salud
Escena: revisión de la información de Sable por Mira. Interacción: si otra persona necesita saber cómo puede apoyar, pedir a Sable qué aspecto quiere compartir; puede limitar la información. Consecuencia propuesta: la ficha pública recoge solo lo acordado, sin reproducir un Don antiguo como capacidad actual. Existente: `game/69_convivencia_companeros.rpy:169–177` muestra la corrección de Mira según lo que Sable declara. Riesgos: Kael no presencia necesariamente esa escena; no extender su conocimiento. Solapa P10/G11 y debe fusionarse.

## Q14 · Una disculpa sin exigir un perdón
Escena: conversación posterior entre personajes tras una decisión ya documentada. Interacción: Kael puede ofrecer escuchar o marcharse; no selecciona por quien recibe la disculpa. Consecuencia propuesta: la conversación puede quedar abierta sin penalización automática. Existente: `game/55_arcos_sable.rpy:40–47` escribe que Marek reconoce que debió hablar antes. Riesgos: duplicar G07 y atribuir una reconciliación no validada; no se cuenta como nueva propuesta independiente hasta concretar su diferencia.

## Q15 · Un regreso no supone que el hogar esté reparado
Escena: visitas a habitantes de Aldenbrock tras el regreso. Interacción: preguntar si una persona desea ayuda con una tarea ya existente o limitarse a estar presente. Consecuencia propuesta: si se ofrece ayuda, no se altera el estado del hogar sin un trabajo explícito; estar presente no restaura objetos ni salud. Existente: `game/68_aldea_habitantes.rpy:36–62` distingue estados y silencios de varios habitantes. Riesgos: repetición de G22 y N01/N05, convertir pérdida en tarea genérica, ignorar disponibilidad. Variante de G22, no suma al recuento independiente.

## Nota de control
Quince registros de escena no equivalen a quince ideas independientes. Q02, Q03, Q04, Q07, Q11–Q15 reconocen solapamiento o carácter de control; Q05–Q10 requieren contraste de conocimiento y otras escenas antes de considerarse distintas. El objetivo de 50 propuestas originales y distintas no se declara cumplido por sumar títulos.

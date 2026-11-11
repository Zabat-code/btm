# Registro autoral de cierre: canon vigente, implementación pendiente y propuestas

[Índice de la wiki](../README.md) · Registro: 31 de octubre de 2026.

**Estado: MIXTO, declarado en cada apartado.** Esta página registra las decisiones y propuestas recientes del autor. No certifica que estén programadas, que una ilustración esté aprobada o que el juego haya sido recorrido de principio a fin. Se complementa con [autoridad y estados](../AUTORIDAD_Y_ESTADOS.md), [pendientes de canon](../PENDIENTES_CANON.md) y [ramas y finales](../misiones/ramas_y_finales.md).

## 1. Cómo leer este registro

Separar dos ejes:

1. **Autoridad:** confirmado por el autor; propuesta del autor en definición; propuesta del asistente; dato del código/histórico; contradicción por resolver.
2. **Ejecución:** pendiente; prototipo o staging; aplicado con alcance parcial; comprobado en runtime; aprobado artísticamente. Ninguno de estos estados concede por sí solo autoridad narrativa.

Un pedido de crear contenido autoriza su desarrollo dentro de su alcance, pero no convierte todos los nombres, porcentajes, fechas, romances y desenlaces que añada el asistente en decisiones del autor. El contenido de los borradores de otros agentes debe cotejarse con esta distinción.

## 2. Final de Destigio — secuencia vigente confirmada

**Autoridad: CONFIRMADO POR EL AUTOR, aclaración del 31 de octubre. Implementación: pendiente de reconciliar completamente con el código anterior.**

La secuencia actual tiene TRES batallas:

1. **Destigio humano.** Se pelea en el escenario ordinario usado contra enemigos de esa zona, no desde el comienzo sobre un puente o una ruina ya derrumbada.
2. **Lucyfer.** Destigio se lanza al lago de Miasma con Ysolda; Lucyfer vuela sobre el lago y el grupo permanece en tierra. Mantener continuidad geográfica y el contenedor/cápsula según la escena establecida; no inventar otro cautiverio para hacer funcionar una imagen.
3. **Forma colosal.** Nueva inmersión en el Miasma, derrumbe del suelo y aparición de la forma de las imágenes de referencia del autor.

Fuente literal de la aclaración: «en el segundo destio se lanza al lago de miasma con ysoda [...] los chos estas en tierra y lucifer vuela [...] la terncer al el lanzarce de nuevo al misma la tierra se derruba».

Esto **supera la distribución histórica de dos fases humanas y Lucyfer en tercera**. No añadir una cuarta para conservar numeración vieja. La existencia de código que sigue distribuyendo así las imágenes es evidencia de deuda de implementación, no canon que invalide la aclaración.

### 2.1 Dirección visual confirmada y límites

- El puente del mockup es un añadido erróneo del generador, no un elemento autorizado del final.
- El jefe y el BG de la tercera batalla se producen separados; no hornear monstruo, héroes, barras o rótulos dentro del escenario.
- Lucyfer del Escritorio ya está terminado. El recurso instalado conserva el nombre técnico `images/enemigos/lucyfer-fase3.png`; ese nombre no lo obliga a seguir en tercera ni autoriza regenerarlo. Se conserva la identidad de seis alas de su diseño aprobado.
- La referencia colosal aporta forma/composición, no aprobación del hiperrealismo, un HUD nuevo o toda su arquitectura. El acabado debe responder al referente real del juego, especialmente Kael/Mira.
- No se ha fijado un nombre propio nuevo para la forma colosal ni el apoyo exacto del grupo tras el derrumbe. Un borde rocoso conectado puede ser propuesta escénica revisable, no canon ya acordado; no resolver con puente o islas flotantes.

### 2.2 Aclaración posterior: forma colosal ligada al lago

En la aclaración verbal posterior del 31 de octubre, el autor reitera que la tercera forma está «atada al lago», tras la nueva inmersión y el derrumbe. Registrar esa unión visual con el lago de Miasma; no interpretar la frase como permiso para inventar cadenas, un puente, patas caminando por la orilla o una mecánica de inmovilización. Las referencias del Escritorio muestran la parte inferior perdiéndose en el lago oscuro. El apoyo preciso del grupo y la representación final de la base siguen por concretar. Mantener jefe y BG separados para animación y el acabado Kael/Mira.

La investigación de modelos externos es una alternativa técnica, no cambio de canon ni aprobación artística. Ver [inventario de pendientes y piloto en Spaces](pendientes_contenido_y_spaces_20261031.md).

### 2.3 Lo que no cambia automáticamente

La aclaración de fases no autoriza borrar las rutas de Ysolda, su despedida, los finales por personaje o la regla de quince días. Se conserva la ruta directa/sin desvíos y el acceso tardío a fase3 con sus modificadores confirmados en [ramas y finales](../misiones/ramas_y_finales.md).

**PENDIENTE DE RECONCILIAR:** el encaje preciso de Holy y del derrumbe descritos en la versión anterior con la nueva inmersión que inicia la forma colosal. No inventar dos derrumbes, una resurrección o una batalla adicional para tapar la contradicción. Tampoco declarar retirado todo el desenlace anterior por inferencia.

## 3. Repertorio de ataques — propuesta del autor en definición

**Autoridad: PROPUESTA DEL AUTOR.** Los mensajes se formularon como «se me ocurre»/«qué tal si»/«qué opinas». Son dirección de diseño a desarrollar, no balance completo ni efectos implementados. No confundir la inspiración cultural o una referencia visual con una ley del mundo real.

### 3.1 Destigio humano

Fase corta y ataques únicamente de magia Sombra: ráfagas oscuras, rayos oscuros y ondas de oscuridad. Se conserva el deterioro pedido: venas/grietas negras al no soportar más energía. No introducir un ataque físico de reserva por una regla genérica de IA ni alargar la fase para exhibir efectos. Costes, HP, frecuencia y umbrales visuales concretos quedan por definir/probar; no implica MP infinitos.

### 3.2 Lucyfer

Ataques más vistosos de Luz/Oscuridad con **luz amarillenta y negro**. En el encargo de animación el autor pidió ataques físicos con **lanza**, recibir daño, cubrirse con alas, conjurar, aletear en idle y sumergirse. La documentación del 29 llamaba espada al arma: registrar este cambio de petición, conservar el diseño fuente y no afirmar que siempre se llamó lanza. No renombrar identificadores técnicos viejos como `campana_lucifer` por corregir el nombre visible Lucyfer.

**`unholy`:** poco frecuente y muy potente. Forma una esfera negra con blanco en una mano y descarga un haz hacia los jugadores. No llena toda la pantalla. Negro/blanco lo distingue del amarillo/negro habitual. La referencia del autor a un ataque de energía de otra obra describe cargar/disparar, no copiar personajes o símbolos.

### 3.3 Mal de ojo

Propuesto como ataque de Lucyfer inspirado en la creencia de una mirada envidiosa que desea mal ante algo bueno. Intenta debuffs con un «35 de posibilidad» para que puedan entrar algunos. La interpretación de trabajo es **35% base por efecto**, con sorteos independientes, no una sola tirada que coloque todo el paquete.

**PENDIENTES MECÁNICOS:** lista de aflicciones elegibles, resistencias/inmunidades, objetivo individual o múltiple, duración, coste y frecuencia. El catálogo actual distingue estados positivos/negativos y limita a tres por clase; varios intentos exitosos no garantizan que todos queden simultáneamente. No quitar ese límite global ni ocultar el orden de reemplazo para aparentar cumplimiento. Estados como `condena` necesitan revisión explícita por sus consecuencias. El texto debe informar los efectos reales, no aciertos luego expulsados por el cupo.

### 3.4 Forma colosal

Propuestas: `unholy` con las dos manos, Mal de ojo y ataques físicos de manos. También se contemplan esferas de Miasma/obsidiana o brazos que se alargan hacia un personaje. Son alternativas a evaluar, no una orden de añadirlas todas. Dos manos no fija automáticamente daño doble, dos impactos o dos haces.

**RECOMENDACIONES DEL ASISTENTE, no ratificación del autor:** hacer legible la carga del especial para permitir reacción, conservar un haz localizado y evaluar la elongación como Miasma con placas de obsidiana. No fijar cifras o reglas de blanco como si vinieran del autor.

## 4. Epílogos, reunión y cumpleaños

**Autoridad: estructura de finales confirmada en los mensajes del 29; extensión de cumpleaños pedida el 31. Implementación: lógica/guion probados en staging, conexión completa y CG todavía pendientes en el corte de este registro.**

- Cada personaje tiene variantes según desarrollo de arco, presencia/reclutamiento, muerte y pareja; no un final idéntico para todos.
- El buen epílogo de la cabaña se abre por los arcos completos de los seis compañeros jugables, no por exigir que Ysolda esté viva. Bram no muere en el canon actual: las ramas antiguas de martillo por muerte no autorizan matarlo.
- Aclaración posterior del autor: el juego comienza en su cumpleaños y el aniversario diseñado es cuando cumple **19 años**, tras **365 días transcurridos del mundo del juego**. Contemplar felicitaciones durante la aventura y, para el buen final, epílogos individuales → recogidas por Theron en avión → fiesta en la cabaña. Narración principalmente por CG y variantes de presencia/pareja. Ver [cumpleaños 19 y reunión](../misiones/cumpleanos_19_y_reunion.md). No es un año extra desde vencer al jefe.
- Adaptar invitados, ausencias, recuerdos y pareja a lo vivido. Ninguna ilustración fija debe traer de vuelta a un muerto o a alguien que no se unió.
- Aclaración aún posterior: la fiesta es una recompensa/epílogo de completitud. Los aniversarios adicionales se reconocen con el tiempo/edad correspondientes, no se fuerzan siempre los 19. El paso de 365 días no completa arcos ni abre por sí solo ese cierre. Checklist de «todo lo correspondiente» y sincronización de fiesta/calendario aún por concretar. La traducción de etapas de arco a niveles de epílogo sigue siendo una convención técnica, no una nueva regla autoral. No usar la matriz P03 anterior como prueba de implementación de esta aclaración.
- El autor añade recuperación vegetal del Continente Olvidado tras liberar las almas y propone memoriales condicionados a muertes reales, incluido Gorrak en el Coliseo. El posible árbol de Ysolda, la identidad transcrita «papá de Maddy» y la mención de Bram muerto requieren el alcance/ratificación señalados en [completitud y memoria](../misiones/cierre_completitud_y_memoria.md); no crear muertes por inferencia.
- Una viñeta de descendencia que el legado sitúa años después no se traslada a la reunión de un año para simplificar las imágenes.

**Pendiente autoral:** ratificar detalles de oficios, ciudades, emparejamientos y viñetas particulares del borrador, así como distribución temporal de escenas posteriores. **Pendiente técnico:** conectar el flujo activo y verificar avance ordinario, saves y ramas; una prueba de fixtures no es un recorrido completo.

## 5. Convivencia y rutinas de las ciudades

**Autoridad: dirección del autor confirmada; detalles concretos añadidos siguen como propuestas. Implementación: núcleo de rutinas instalado/probado; contenido complementario y certificación global pendientes.**

- Presencia por ciudad y tanda, diálogos diferentes por lugar y situación, progresión de amistad entre el grupo.
- Sable de noche en bar salvo obligación de historia; bebiendo más parlanchina/amigable, sobria/competitiva en Coliseo y profesional en gremio. Consejos sobre trabajos y rondas deben referirse a contenido real del juego.
- Theron aprendiendo; Elyra con Sable o disfrutando otros espacios; Mira y Wren con medicina; Wren y Theron leyendo; Dorian con Mira.
- La historia, ausencia, muerte o reclutamiento prevalecen sobre el horario. No duplicar al mismo compañero ni retirarlo del equipo sólo para decorar un bar.
- Esa convivencia no autoriza romances nuevos forzados ni personajes reducidos a un adjetivo.

Las rutinas y sus textos no certifican implementación de todos los festivales, recetas, actividades y misiones sugeridos a continuación.

## 6. Actividades y ampliaciones: intención del autor, desarrollo pendiente

**Autoridad: PROPUESTAS/ENCARGOS DEL AUTOR.** Hay autorización de desarrollar contenido, pero los detalles nuevos del asistente no se atribuyen automáticamente al autor.

1. Estudiantes de la aldea que reaparecen viajando y cuentan una historia progresiva. No sustituirlos por viajeros nuevos genéricos.
2. Recetas y carne de determinados monstruos al aceptar misiones culinarias. Especies, cantidades, valores y política tras la entrega no están fijados; no convertir todo enemigo en comida.
3. Eventos/pausas culturales en ciudades y festival de la aldea de Wren; inspiración de pausas de playa para convivir, sin romance obligatorio o una playa inventada por localidad.
4. Termas de Ballenar cerradas porque la secta secuestró al dueño; el rescate permite abrirlas.
5. Restaurante internacional en el país de Sable: verificar la ubicación antes de asignarle una ciudad, dueño o nombre.
6. Casino, casa de apuestas y actividades del Coliseo encima de los sistemas existentes; no prometer que todo está instalado por existir un módulo de ocio.
7. Subasta teatral de objetos modestos, no armas legendarias añadidas por el asistente.
8. Invertir oro en ampliar la cabaña del sur; espacios personales, decoración por gustos y diálogos/escenas/historias desbloqueables. El plano exacto de alas/cuarto individual y los costes siguen por concretar.

Las cien fichas desarrolladas se conservan íntegramente en [propuestas por localidades](../propuestas/ideas_ciudades_20261031.md): diez para cada una de diez poblaciones/hubs identificados, incluida la comunidad minera como población adicional, no diez países o ciudades nuevas. **No son cien eventos implementados ni cien hechos de canon.**

## 7. Atuendos de descanso y criterio artístico

**Autoridad: encargo del autor. Implementación: set pendiente en el corte; no sustituye vestuario de combate.**

- Mira: pijama sencillo; Elyra adulta: ropa interior cotidiana; Sable: camisón y daga accesible; Wren: prendas base quitando capas exteriores; Kael, Dorian y Theron: camisa/franela sencilla y pantalón ligero sin armadura.
- Mantener época, identidad, proporciones, rostro y compatibilidad con expresiones. No volverlos otros personajes por cambiar ropa.
- Uso en escenas de descanso seguro, no cambio indiscriminado por el horario mientras viajan/luchan. Este criterio contextual es desarrollo de integración y no una nueva ley narrativa.

**Corrección del autor:** el acabado específico objetivo es Kael/Mira, no la terminación de Irene ni un «anime/painterly» genérico. La antigua autorización de uso provisional del clero no aprueba todas las tandas posteriores. La clasificación técnica del asistente no equivale a aprobación del autor. Conservar originales, no borrar/reemplazar en bloque; validar un piloto antes de extender la nueva dirección.

Urza y Lucyfer ya tienen diseños terminados del autor. Nadia loba conserva su requisito particular de revisión/aprobación antes de integrar una nueva variante. Guardias: uniforme y zonas aprobados, sin cambiar identidades o funciones; esa instalación no demuestra acabado artístico final.

## 8. Maque y orfanato

**Autoridad: desarrollo autoral y aprobación posterior de revelación indirecta. Implementación al 31-10: prerrequisito, revisión narrativa indirecta, visita posterior y repertorio aplicados con QA focal ES/EN, guardadas y un combate real sin abreviar por idioma. Arte/cubacho definitivos y recorrido completo siguen pendientes. Véase [Maque y orfanato](../misiones/maque_y_orfanato.md); prueba técnica no es aprobación artística ni nuevo canon.**

- Prioridad de los héroes: rescatar a los niños. Maque no debe contar su biografía completa en una confesión frente al grupo.
- Testimonios posteriores: sueños familiares y el monstruo como amigo imaginario; el jugador interpreta pistas que los niños no comprenden. No es resurrección ni prueba de otro mundo real.
- Refugio de tierra subterráneo, oscuro/desagradable; ropa oculta putrefacción, hedor coherente y víctimas anteriores sugeridas sin detalles gráficos.
- Culpa no lo absuelve, no justifica entregar niños como pago ni lo vincula a Destigio/consumo de almas sin fuente.
- Zombi/Sombra, parálisis, confusión y veneno; no añadir Sueño al combate de Maque por usar sueños en la narración.
- Refugiados posteriores al asalto: respetar identidades y no matar NPC conocidos para llenar una escena.

## 9. Riesgos que NO deben entrar como canon

El borrador técnico B entregado el 31 contiene un storyboard que convierte al Destigio humano en una formación de magos/energía del lugar, deja Ysolda en tierra, vuelve a Lucyfer una observación sin combate, cambia la inmersión por aterrizaje y añade huir/sobrevivir/transformarse. **Esos añadidos contradicen o exceden la dirección registrada aquí.** Sus pruebas puras no los ratifican. El borrador de doce turnos tampoco sustituye la condición confirmada de quince días desde el avión.

No trasladar nombres o frases inventados por otro agente a fichas, diálogos o finales sólo porque estén en un manifiesto con estado «completado».

## 10. Fuentes y mantenimiento

Fuentes primarias: mensajes del autor de esta conversación de trabajo del 31 de octubre; el registro de la wiki mantiene su alcance. Fuentes internas de trazabilidad: `DIRECCION-AUTOR-TRES-FASES.md`, `IDEAS-DEL-AUTOR.md`, `DISENO-SET-DESCANSO.md`, `CORRECCION-ACABADO-AUTOR.md`, `P03/MATRIZ-Y-EVIDENCIA.json`, `P04/APLICACION-CODIGO.json`, `REVISION-ENTREGA-B-20261031.md`, a.md y b.md en la documentación/área de trabajo de Hermes. Son evidencias de origen, no acceso obligatorio para comprender esta página.

Cuando una propuesta sea ratificada, actualizar su sección y el resumen de canon; cuando se integre, cambiar además el estado técnico con evidencia. No cerrar una duda por haber producido arte o pasado lint. Las versiones de fases del 29 se conservan como histórico y deben enlazar a la aclaración del 31, no seguir marcadas como reparto vigente.

Este cambio documenta la wiki Markdown del proyecto. No afirma que se haya reconstruido su índice SQLite/web o reparado un journal; esa operación requiere su propio alcance y verificación.


## Evidencia técnica A20 posterior — no nueva autoridad canónica

Corte 2026-10-31T17:44:36.076876-04:00: [revisión técnica del final](revision_tecnica_final_20261031.md). 41 hashes B y 127 pruebas puras cotejados por A; ocho ejecuciones SDK ES/EN delimitadas, con ajustes únicamente en staging. Save/load nativo y arranque nuevo conservan carga/MP/objetivos/PV/contador medidos y no cobran de nuevo al impactar. No es rollback completo, balance, ruta final íntegra ni integración original. El piloto gráfico sigue sin imagen: auth401 y CLI nativa sin login comprobado. No cuota alternativa, API paga ni apertura de gate artístico. Los pesos/ataques opcionales técnicos no se convierten en canon.


### Implementación A10 de los estudiantes — alcance delimitado

Corte 2026-10-31T18:36:02.294493-04:00: [itinerario de Perrin/Lía](../misiones/estudiantes_viajeros.md) integrado con cinco escenas, ubicaciones/tandas, guardada y trueques existentes. Los detalles redactados y el día mínimo de viaje son implementación revisable, no nueva ratificación de lore. Se conserva reunión heredada si ya constaba en save, sin imponer nuevo lugar de reunión ni confundir a Lía de Quazelia. Pruebas dirigidas ES/EN y 16 puras no certifican campaña/saves publicados/arte final. Véase A10-estudiantes/CIERRE-TRAMO.json; el resto de las ideas urbanas sigue separado de lo implementado.


### Implementación A11 culinaria — alcance delimitado

[Dos encargos culinarios jugables](../misiones/encargos_culinarios.md) integrados: Greta/Aldenbrock y Coral/Ballenar con ingredientes de criaturas reales concretas. Recetas/títulos/cantidades son implementación revisable, NO nueva ratificación autoral. Drops condicionados a aceptar, entrega/tiempo una vez, ingredientes no vendibles, diario y save/portable. Evidencia focal ES/EN y 15 pruebas, con salvedad espacial de la fixture ES y deuda visual/arte explícitas. No campaña o publicación certificada.


### Implementación parcial A12 — pausa y borrador, no festival completo

[Pausa de Ballenar y preparativos de Wren](../misiones/pausas_y_preparativos_wren.md) integrados con voces/presencia, tiempo una vez y borrador revisable. No se ha fijado o celebrado el festival autoral: recinto/aldea exactos siguen por corroborar. Ventanas son implementación técnica, no calendario ratificado. QA focal ES/EN, no campaña/CG aprobadas.


## Rectificación visual posterior · Destigio sin capucha ·1-11-2026

El autor aclara que el Destigio de referencia NO tiene capucha. La descripción de capucha del prompt heredado era un error del asistente: no es un cambio de diseño solicitado por el autor y no debe perpetuarse en futuros prompts/variantes. Preservar la referencia real.

El padre probó ChatGPT WEB con una sola solicitud y obtuvo un PNG real RGBA1024x1536 (`artes/piloto-destigio-chatgpt-20261101/RESULTADO.json` bajo .hermes), comprobado por A. Es un piloto de capacidad/estilo, NO aprobación artística o integración. No repetirlo ni el cron alegando que falta imagen; el401 de la vía nativa B no invalida este archivo web. Lucyfer/Urza aprobados conservados, serie aún cerrada. Se continúa código español; sin configurar Codex ni cambiar cuentas/credenciales.


## Decisión posterior · proveedor de dibujos detenido ·1-11-2026

El autor descarta ChatGPT para dibujos por falta de uniformidad. NO continuar imágenes por ChatGPT web ni renderer de Codex, reintentos de cuota o cron histórico. Conservar todos los originales, pilotos y borradores; los dos pilotos reales no están aprobados ni integrados. El éxito técnico anterior no demuestra coherencia artística y no habilita una serie. Se evaluará otra ruta controlable antes de producir más, sin pagos/instalaciones pesadas/ayudantes nuevos. La decisión no desinstala Codex ni prohíbe texto/código; continúa el trabajo español independiente. No es una modificación del canon, caras, vestuario o historia, sino de la ruta de producción. Autoridad: encabezado actualizado ENCARGO-AUTOR.md:3-5; checkpoint de parada en coordinación.

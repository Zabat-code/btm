# Braviestale: guía de composición MIDI

Fecha: 1 de octubre de 2026. Documento de composición; no contiene música generada. Objetivo: un mundo medieval vivido, con refugios que se sienten como casa, relaciones con identidad y tristeza que deja espacio para escuchar a los personajes. El combate debe ser folk rock.

## Identidad sonora y entrega

La melodía debe poder tararearse con cuatro u ocho notas. Usar cuerdas pulsadas, violín, flauta, bajo y percusión como familia común. En exploración predominan instrumentos acústicos; en batalla, la misma familia se combina con batería de rock, bajo eléctrico y guitarra eléctrica moderada. Esa instrumentación expresa energía musical y no implica que esos instrumentos existan físicamente en cada escena.

Entregar cada pieza como MIDI estándar tipo 1, con pistas separadas y 480 pulsos por negra. Incluir tempo, compás, marcadores de secciones y nombres de instrumentos. Usar canales 1–9 y 11–16 para instrumentos melódicos; reservar el canal 10 para percusión si se trabaja con un banco General MIDI. No fijar números de programa sin comprobar si el software los muestra desde 0 o desde 1: anotar el nombre del instrumento y el banco utilizado. Los nombres de instrumentos medievales pueden ser sustituidos en la maqueta por guitarra de nylon, cuerdas pulsadas o flauta, y recibir un banco específico al renderizar.

Referencia de alturas de este documento: Do central = C4 = nota MIDI 60; A4 = 69. Algunos programas muestran otra numeración de octavas: mantener los números MIDI como referencia. Las cifras de BPM se refieren siempre a negras por minuto. En 6/8, indicar también el pulso de negra con puntillo: por ejemplo, 108 BPM de negra equivale a 72 pulsos con puntillo por minuto.

**Pistas comunes:** melodía principal; respuesta melódica; acompañamiento pulsado; bajo; cuerda sostenida; percusión, si corresponde. Nombrar cada una y evitar un acorde sostenido idéntico durante toda la pieza. Registrar las articulaciones que un MIDI general no reproduce fielmente: rasgueo, deslizamiento, vibrato de violín, respiración y tipo de golpe.

**Dinámica:** en refugios, velocidades orientativas 42–72; en conversación triste, 30–62; en batalla, 65–108. Son valores de partida para el banco elegido, no un volumen universal. Usar CC11 para frases y crescendos; conservar una mezcla cómoda para leer diálogo. En instrumentos sostenidos, terminar las notas limpiamente antes de un bucle. No dejar pedal de sustain activo al reiniciar.

**Entrega para el juego:** guardar `.mid`, una mezcla de referencia `.wav` y el render final `.ogg`. El proyecto actual reproduce OGG; el MIDI necesita un sintetizador/banco de sonidos para convertirse en audio. Registrar nombre del banco, versión, mezcla y permiso de uso. Un MIDI por sí solo no garantiza el mismo timbre en todos los equipos.

Para bucles, entregar una introducción separada cuando exista y un archivo de bucle sin cola final. Conservar una cola de reverberación por solapamiento o preparar puntos de bucle sin corte audible en el render. Para cambios de escena usar fundidos; para capas de combate, las pistas deben compartir tempo, compás, duración y punto de inicio. El código actual no activa todas las capas ni todos los temas propuestos: eso queda para integración posterior.

## Tres motivos originales que unen la banda sonora

### Hogar

En Sol mayor: D4–G4–B4–A4 | G4–E4–D4. En 4/4: negra, negra, negra, negra | blanca, negra, negra. Números MIDI: 62–67–71–69 | 67–64–62. La primera frase puede usar G; la segunda, C–D. Dejar el G final de la respuesta completa para que la sensación de volver aparezca al terminar los ocho compases. En una escena de pérdida, tocarlo lento y fragmentado; no cambiar simplemente a una versión más fuerte.

### Viaje y combate

En Re dórico: D4–F4–A4–G4 | E4–F4–D4. Usar la misma figura de ritmo que Hogar como referencia, con variación de corcheas en batalla. MIDI: 62–65–69–67 | 64–65–62. La nota B natural distingue el color dórico de Re menor natural; introducirla en una respuesta, no en todos los acordes. Este motivo puede escucharse primero en el bosque y cobrar fuerza durante el combate.

### Recuerdo

En La menor: E4–A4–C5–B4 | A4–G4–E4. MIDI: 64–69–72–71 | 69–67–64. Tocar algunas notas separadas por silencios. El dolor surge de una frase que tarda en terminar; evitar hacer de toda tristeza una sucesión de notas graves y cuerdas enormes.

## Piezas y descripciones listas para componer

### 01. Tema principal — `main_theme.mid`

**Función:** aventura humana, familia y curiosidad. **Tempo/compás/centro:** 96 BPM, 4/4, Sol mayor con una sección en Mi menor. **Forma:** introducción 4 compases; A 16, B 16, A’ 16; puente 8; cierre 4. **Arreglo:** guitarra de nylon con corcheas, flauta para Hogar, violín en respuesta, bajo acústico y percusión de marco muy ligera. **Armonía inicial:** G–D–Em–C, después C–G–Am–D; B entra en Em sin perder la identidad del motivo. **Dinámica:** crecer hasta A’, sin metales heroicos permanentes. **Entrega:** versión completa y bucle A–B–A’ de 48 compases. **Descripción:** «Tema original de aventura medieval íntima. Debe sonar a salir de casa con alguien que importa, no a conquistar un imperio. Melodía clara, cuerdas acústicas y alegría con un pequeño recuerdo triste». Ya existe `audio/music/main_theme.ogg` como destino del tema actual.

### 02. Aldenbrock de día — `aldenbrock_day.mid`

**Función:** el jugador puede bajar la guardia. **Tempo:** 84 BPM, 4/4, Sol mayor. **Forma:** A 16 + B 16, bucle de 32. **Arreglo:** cuerdas pulsadas, flauta en registro G4–D5, violín discreto, bajo G2–D3. **Armonía:** G–C–G–D; B usa Em–C–Am–D. **Dinámica:** 45–68; evitar golpes grandes y notas muy agudas repetidas. **Descripción:** «Una aldea con labores diarias y gente conocida. Hogar en flauta, acompañamiento ligero y respiración entre frases. La música invita a quedarse y hablar». Destino actual: `audio/music/aldenbrock_day.ogg`.

### 03. Aldenbrock de noche — `aldenbrock_night.mid`

**Función:** calma nocturna, sin insinuar una amenaza inexistente. **Tempo:** 66 BPM, 4/4, Sol mayor con Mi menor. **Forma:** 32 compases, alternando 8 de melodía y 8 de respuesta con menos notas. **Arreglo:** guitarra de nylon, violín suave, flauta solo en la segunda mitad; sin batería. **Armonía:** G–Em–C–D con acordes abiertos. **Descripción:** «La misma aldea cuando se apagan las ventanas. Una versión lenta y pequeña de Hogar, cálida y algo nostálgica. Debe permitir leer conversaciones sin cansar». Destino actual: `audio/music/aldenbrock_night.ogg`.

### 04. Bram, memoria de la casa — `bram_memory.mid`

**Función:** afecto familiar y despedida contenida. **Tempo:** 60 BPM, 4/4, Mi menor; al final aparece Sol mayor. **Forma:** 8 + 8 + 8 + 8 compases. **Arreglo:** guitarra sola al inicio, violín en la segunda mitad y bajo únicamente en las cadencias. **Armonía:** Em–C–G–D; cerrar la versión esperanzada en G y la versión de pérdida en Em. **Descripción:** «Recordar a Bram trabajando y hablando poco. No funeral grandioso: una mano conocida, una herramienta guardada y lo que faltó decir. Fragmentar Hogar antes de devolverlo completo». Destino actual: `audio/music/bram_memory.ogg`.

### 05. Bosque Gris — `gray_forest.mid`

**Función:** explorar con cautela sin anunciar siempre un jefe. **Tempo:** 78 BPM, 4/4, Re dórico. **Forma:** 16 + 16 compases, bucle. **Arreglo:** cuerda pulsada con ostinato D3–A3–D4–E4, flauta corta, violín en armónicos simulados, percusión baja espaciada. **Armonía:** Dm–G–Dm–C. **Descripción:** «Camino de bosque húmedo y huellas que aún no entendemos. Motivo de Viaje incompleto; la curiosidad pesa más que el terror. Alternar zonas con acompañamiento solo para no saturar». Destino actual: `audio/music/gray_forest.ogg`.

### 06. Gremio e Irene — `guild_irene.mid`

**Función:** lugar seguro donde se organiza una aventura. **Tempo:** 104 BPM, 4/4, Do mayor. **Forma:** 16 + 16 compases. **Arreglo:** cuerda pulsada con ritmo de corcheas, violín ligero y flauta, bajo acústico; percusión de mano discreta. **Armonía:** C–G–Am–F; respuesta F–C–Dm–G. **Descripción:** «Escritorio de madera, mapas, viajeros y trabajo bien hecho. Alegre sin ser cómico. La melodía deja espacio para que Irene explique un contrato; al entregar una misión, una respuesta breve del violín sugiere satisfacción». Tema propuesto, todavía sin asignación propia en el código.

### 07. Ciudadela — `citadel_day.mid`

**Función:** ciudad viva, mayor escala que la aldea. **Tempo:** 108 BPM, 4/4, Re mayor. **Forma:** A 16, B 16, C 8, A 16; bucle de 56. **Arreglo:** violín y flauta alternan; cuerdas pulsadas y bajo firme; percusión regular sin batería de batalla. **Armonía:** D–G–A–D; B usa Bm–G–Em–A. **Descripción:** «Actividad medieval urbana, gente que no conoce a Kael y posibilidades nuevas. Ritmo caminable, melodía amable, sensación de orden con un poco de prisa». No usar la melodía festiva durante escenas de expulsión o enfermedad.

### 08. Posada y mesa compartida — `inn_home.mid`

**Función:** descanso y pertenencia. **Tempo:** 108 BPM de negra / 72 de negra con puntillo, 6/8, Sol mayor. **Forma:** 16 + 16 compases. **Arreglo:** guitarra o laúd arpegiado, flauta cálida, bajo acústico; pandero muy suave cada dos compases. **Armonía:** G–C–G–D; B Em–C–D–G. **Descripción:** «Una mesa con comida, bromas pequeñas y sitio para alguien más. Hogar adaptado a 6/8 con frases redondeadas. El jugador debe sentir que aquí puede recuperarse». Preparar una mezcla sin pandero para diálogos largos.

### 09. Biblioteca de Theron — `library_theron.mid`

**Función:** concentración, curiosidad y descubrimiento. **Tempo:** 72 BPM, 4/4, Mi dórico. **Forma:** cuatro bloques de 8 compases. **Arreglo:** cuerdas pulsadas con figuras distintas que se responden, flauta muy breve y violín sostenido; sin percusión. **Armonía:** Em–A–Em–D. **Descripción:** «Orden aparente y una pregunta que no encaja. Un motivo de tres notas se repite con una nota cambiada cada ocho compases; en el último bloque encuentra respuesta. Inteligencia y humor leve, sin sonar a máquina ni a misterio siniestro». Mantener huecos de al menos un compás entre frases principales.

### 10. Monasterio y archivos — `monastery_records.mid`

**Función:** respeto, silencio y autoridad ambigua. **Tempo:** 64 BPM, 4/4, Re menor. **Forma:** 32 compases. **Arreglo:** cuerdas sostenidas pequeñas, flauta grave y cuerda pulsada aislada. **Armonía:** Dm–Bb–F–C; usar una suspensión sobre A al acercarse a la presentación de pruebas. **Descripción:** «Un lugar de estudio y reglas antiguas. No villano musical permanente: empezar sereno y dejar una frase sin resolver. La tensión viene de lo que los documentos revelan». Entregar también una versión neutral sin la suspensión final.

### 11. Refugio y templo — `temple_shelter.mid`

**Función:** sentirse protegido sin prometer que todo se arregla. **Tempo:** 58 BPM, 4/4, Do mayor con La menor. **Forma:** 16 + 16 compases. **Arreglo:** arpa o cuerdas pulsadas, violín suave y flauta; sin coro ni percusión obligatorios. **Armonía:** C–F–Am–G; final F–G–C. **Descripción:** «Un techo y alguien dispuesto a escuchar. Notas largas con respiración y cadencias claras. La tristeza puede entrar en la sección de La menor, pero el regreso debe sentirse como compañía». No convertir cada curación en una fanfarria.

### 12. Puente cerrado y casa de Karmilla — `bridge_boundary.mid`

**Función:** límite de la ruta y curiosidad inquieta. **Tempo:** 70 BPM, 4/4, Re menor. **Forma:** 24 compases, 8 de observación + 8 de tensión + 8 de retirada. **Arreglo:** pulsaciones graves D2–A2, flauta interrumpida, violín corto y percusión espaciada. **Armonía:** Dm–Bb–Dm–A, sin explosión final. **Descripción:** «Vemos un lugar al que todavía no podemos entrar. La puerta cerrada y el puente bloqueado deben despertar preguntas, no anunciar que el jugador está obligado a cruzar. Una frase ascendente queda pendiente y luego vuelve al camino seguro».

### 13. Combate normal folk rock — `battle_folk.mid`

**Función:** energía, lectura rápida y esfuerzo de equipo. **Tempo:** 132 BPM, 4/4, Re dórico. **Forma:** intro de 2 compases separada; bucle A 16 + B 16 + A’ 16 + puente 8 + retorno 8, total 64. **Arreglo:** guitarra acústica rasgueada en corcheas, violín con el motivo de Viaje, flauta en respuestas, bajo eléctrico D2–A2–C3–D3, batería de rock y guitarra eléctrica con poca distorsión. **Batería:** bombo en 1 y 3 con anticipación ocasional; caja en 2 y 4; charles en corcheas. Cambiar un relleno cada 8 compases, no cada turno. **Armonía:** Dm–C–G–Dm; B F–C–G–Dm; puente Bb–C–Dm–G. **Descripción:** «Combate folk rock original de fantasía medieval. El violín lleva una melodía memorable sobre guitarra acústica, bajo firme y batería de rock. Enérgico y aventurero, con tensión sin agresividad metálica continua. Evitar doble bombo, guitarras que tapen la melodía y una introducción larga». Destino actual: `audio/music/battle_folk.ogg`.

### 14. Primer encuentro desconocido — `battle_unknown.mid`

**Función:** reforzar la incertidumbre cuando aún no se conoce HP/MP del enemigo. **Tempo:** 132 BPM, 4/4, Re dórico; mismo bucle de 64 que combate normal. **Arreglo:** conservar batería y bajo, reducir la flauta y fragmentar el motivo de violín; añadir una quinta pedal baja. **Descripción:** «La misma batalla folk rock, pero todavía no sabemos qué tenemos delante. Menos resolución melódica y silencios de respuesta. No más volumen: más preguntas». Puede ser una mezcla alternativa; usarla por primera especie requiere conectar la selección musical al bestiario.

### 15. Jefe — `battle_boss.mid`

**Función:** peligro y responsabilidad, sin perder identidad folk rock. **Tempo:** 140 BPM, 4/4, Re menor con B natural reservado para momentos de iniciativa del grupo. **Forma:** intro 4 separada; bucle 16 + 16 + 8 + 16 + 8, total 64. **Arreglo:** violín con frases más largas, dos guitarras acústicas complementarias, guitarra eléctrica en acentos, bajo eléctrico, batería firme y cuerdas graves moderadas. **Armonía:** Dm–Bb–C–A; sección de respuesta F–C–G–Dm. **Descripción:** «Folk rock de jefe, sensación de una decisión difícil. Riff reconocible desde el primer compás y contraste entre amenaza y respuesta humana. La primera batalla puede ocultar estadísticas sin que la música necesite subir de volumen continuamente». Evitar un estribillo triunfal antes de ganar.

### 16. Coliseo — `coliseum_duel.mid`

**Función:** duelo público y técnica, distinto de supervivencia. **Tempo:** 148 BPM, 4/4, La dórico. **Forma:** intro 2; bucle 32 + 16 + 16. **Arreglo:** violín rápido, guitarra acústica, bajo eléctrico y batería; flauta corta en los descansos. **Armonía:** Am–G–D–Am; respuesta C–G–D–Am. **Descripción:** «Folk rock ágil para una exhibición no mortal. Ritmo que permite imaginar esquivas, lectura del rival y aplausos. Más brillante que un jefe, sin volverlo chiste». La multitud va en ambiente separado para poder ajustar su volumen.

### 17. Wren y Ralf — `wren_treatment.mid`

**Función:** cuidado, preocupación y una mejora pequeña. **Tempo:** 68 BPM, 4/4, La menor con cierre parcial en Do mayor. **Forma:** 32 compases; versiones preocupación y medicina preparada con igual duración. **Arreglo:** guitarra de nylon, flauta suave y violín; sin batería. **Armonía:** Am–F–C–G. **Descripción:** «Preparar un remedio con paciencia. El motivo de Recuerdo empieza con silencios; en la versión de progreso la flauta completa la respuesta. La medicina abre una posibilidad, no celebra una curación total que la historia aún no ha confirmado».

### 18. Mira — `mira_water.mid`

**Función:** cercanía, criterio propio y calma. **Tempo:** 96 BPM de negra / 64 de negra con puntillo, 6/8, Re mayor. **Forma:** A 16 + B 16. **Arreglo:** arpa o guitarra arpegiada, flauta D5–A5 moderada y violín cálido. **Armonía:** D–G–Bm–A. **Descripción:** «Agua tranquila y una conversación sincera. Fluidez sin sonidos electrónicos de burbujas. Una frase clara deja espacio a su respuesta; puede servir para amistad y, con una segunda voz de violín, para una cita aceptada».

### 19. Dorian — `dorian_learning.mid`

**Función:** impulso que aprende a esperar. **Tempo:** 112 BPM, 4/4, Re mayor con Si menor. **Forma:** 16 de impulso + 8 de pausa + 16 de respuesta + 8 de cierre. **Arreglo:** guitarra rítmica, violín decidido, bajo acústico y percusión de marco. **Armonía:** D–A–Bm–G. **Descripción:** «Un joven que quiere demostrar fuerza y aprende a escuchar. La primera frase entra antes de tiempo; la segunda deja un compás de espera y luego responde con claridad. La versión triste conserva su motivo sin percusión y baja a 70 BPM». No usar una fanfarria de conquista para un rechazo romántico.

### 20. Sable — `sable_stillness.mid`

**Función:** identidad propia, vigilancia y descanso difícil. **Tempo:** 76 BPM, 4/4, Re menor. **Forma:** 32 compases. **Arreglo:** cuerdas pulsadas secas, violín de registro medio y bajo muy escaso; una variante de entrenamiento añade percusión de mano. **Armonía:** Dm–C–Bb–A; dejar reposos en Dm en la segunda mitad. **Descripción:** «Alguien que sabe luchar y no siempre sabe quedarse quieta. Motivo corto, silencios firmes y pequeñas respuestas cálidas cuando confía. La versión de calma no debe sonar a derrota». El gesto musical no necesita una caricatura oriental para representar su pasado de samurái.

### 21. Elyra y la casa que permanece — `elyra_old_home.mid`

**Función:** años, afecto y duelo. **Tempo:** 62 BPM, 4/4, Mi menor con Sol mayor. **Forma:** 8 de objetos y silencio + 16 de recuerdos + 8 de respuesta. **Arreglo:** guitarra de nylon, flauta y violín; sin percusión. **Armonía:** Em–C–G–D. **Descripción:** «Volver a una habitación que envejeció mucho menos que sus habitantes. Una melodía juguetona aparece solo una vez; el resto deja que el recuerdo termine. Para una visita a la tumba, quitar la respuesta alegre y conservar un cierre sereno». Evitar hacerla alegre todo el tiempo por su personalidad exterior.

### 22. Confesión y acuerdo — `romance_quiet.mid`

**Función:** una conversación que cambia una relación por decisión mutua. **Tempo:** 64 BPM, 4/4, Do mayor con La menor. **Forma:** 32 compases, más cierre de 4 fuera del bucle. **Arreglo:** guitarra sola al principio, segundo instrumento entra después de ocho compases y responde; bajo solo en cambios de sección. **Armonía:** C–Am–F–G. **Descripción:** «Dos voces musicales que primero se turnan y después comparten una frase. Afecto adulto, nervios y atención. No una fanfarria al seleccionar una opción». Preparar cierre aceptado cálido y cierre de amistad igualmente sereno; una negativa no lleva música de fracaso.

### 23. Pérdida y despedida — `loss_farewell.mid`

**Función:** dolor que el jugador pueda sentir sin manipulación excesiva. **Tempo:** 54 BPM, 4/4, La menor. **Forma:** 8 + 16 + 8; versión de escena con cierre, y bucle de 32 si se requiere. **Arreglo:** guitarra con notas separadas y violín que entra tarde; bajo en A2 o E3 únicamente en puntos de apoyo. **Armonía:** Am–F–C–Em; una cadencia E–Am solo al cerrar. **Descripción:** «Una ausencia concreta. Motivo de Recuerdo con notas que faltan, silencios largos y ninguna subida orquestal obligatoria. La melodía debe permitir que el diálogo diga el nombre de la persona». Hacer una versión de recuperación posterior, no reutilizar indefinidamente el instante más doloroso.

### 24. Recuperación, victoria y descanso — señales breves

**Victoria `victory_sting.mid`:** 132 BPM, 4/4, Re mayor, 4 compases; guitarra, violín y batería cierran D–G–A–D. Descripción: «Alivio y equipo que sigue vivo, no marcha imperial». Destino actual `audio/music/victory_sting.ogg`.

**Derrota `defeat_sting.mid`:** 66 BPM, 4/4, Re menor, 3 compases; bajo y dos respuestas de cuerda, sin crescendo. Descripción: «Un intento que termina; breve y sobrio». Destino actual `audio/music/defeat_sting.ogg`.

**Descanso `rest_sting.mid`:** 72 BPM, 4/4, Sol mayor, 3 compases; cuerdas pulsadas presentan Hogar y terminan en G. Descripción: «Soltar el peso, dormir y volver a empezar». Destino actual `audio/music/rest_sting.ogg`.

**Don obtenido `gift_reveal.mid`:** 84 BPM, 4/4, centro tonal del Don elegido, 4 compases; nota inicial aislada, respuesta de tres notas y acorde cálido. Una misma melodía con timbres distintos para fuego, agua, tierra, aire, luz y sombra. Descripción: «Algo propio despierta. Un momento memorable y breve, con espacio para leer el nombre del Don». La tarjeta de Don existe; esta pieza específica está propuesta.

## Cómo hacer sentir seguridad, tristeza y peligro

| Situación | Decisión musical | Evitar |
|---|---|---|
| Regreso seguro | Motivo conocido completo, dinámica moderada, cadencia clara, instrumentos cálidos. | Reutilizar un pedal amenazante solo porque es de noche. |
| Duelo o pérdida | Motivo reconocible fragmentado, silencio, registro cercano a la voz humana, entrada tardía de la segunda voz. | Coros y golpes enormes en cada línea triste. |
| Tristeza acompañada | Mantener la melodía triste y añadir una respuesta que escucha, sin acelerar de inmediato. | Convertir el dolor en alegría al recibir una poción. |
| Primer enemigo | Menos resolución y respuestas incompletas dentro del mismo folk rock. | Hacer del volumen el único cambio. |
| Jefe | Contraste de secciones, bajo firme, armonía tensa y recuperación parcial del motivo de Viaje. | Una introducción de un minuto mientras ya hay decisiones de combate. |
| Relación cercana | Dos instrumentos se alternan y luego comparten la frase. | Música de premio o derrota según la respuesta romántica. |

## Revisión antes de integrar

Escuchar cada refugio durante diez minutos y comprobar que permite leer sin fatiga. Probar el combate durante una pelea larga: el bucle debe variar sin pedir atención constante a un solo instrumento agudo. Revisar una vuelta completa de cada bucle y el cambio desde música de escena a batalla. Comparar volúmenes percibidos entre piezas, no solo picos. Guardar el MIDI editable, el banco y la mezcla junto a cada OGG.

El archivo `game/00_audio.rpy` contiene actualmente diez claves musicales y nueve destinos OGG distintos; `battle` y `battle_hunt` comparten el tema. Los temas de gremio, Ciudadela, biblioteca, monasterio, personajes, romance y jefe aquí descritos requieren añadir una selección musical propia. Esta guía no implica que esos cambios estén integrados ni que los OGG existentes hayan sido reemplazados.

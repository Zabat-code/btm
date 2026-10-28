# Combos estratégicos de Kael · 12 octubre 2026

Autorización: Gerardo delega diseño y aplicación de combos para las composiciones de equipo descritas. Se implementan seis dobles de Kael y cinco triples estratégicos. Se mantienen Unión de Aldenbrock, su excepción del troll y los siete dobles antiguos entre compañeros; no se elimina contenido aprendido. Total del catálogo conservado: 19 técnicas, no 56 combinaciones nuevas. Ysolda está excluida de combos; su intervención Holy de Ciudadela queda intacta.

## Dobles de Kael

| Compañero | Técnica | PM Kael / compañero | Función |
|---|---|---:|---|
| Mira | Primeros Auxilios Conjuntos | 4 / 4 | Curación al equipo vivo; se conserva el efecto previo |
| Sable | Lección de Acero | 8 / 4 | Dos críticos de Sable y dos golpes normales de Kael, sin Don para Sable |
| Theron | Acero y Magia | 6 / 8 | Crítico imbuido de Kael y dos hechizos básicos de Theron |
| Elyra | Doble Encantamiento | 0 / 6 remedio, 8 runa | Un objeto, hasta dos usos con objetivos propios; restricciones previas conservadas |
| Wren | Preparados para Todo | 4 / 10 | Prisa al equipo vivo; conserva tres acciones aprovechables |
| Dorian | **Acero Fraternal, nuevo** | 2 / 2 | Un golpe crítico de cada uno, daño físico, sin Don necesario |

Acero Fraternal se ofrece tras recuperar a Dorian con afinidad 15 o si ya está aprendido. Se aprende permanentemente al ejecutarlo; no se inventa una conversación nueva de historia. Los demás dobles conservan sus condiciones anteriores.

## Triples estratégicos

| Equipo | Técnica | PM Kael / compañeros | Efecto aplicado |
|---|---|---:|---|
| Kael, Mira, Wren | **Juicio de Vida** | 6 / 8 / 8 | Cura al equipo vivo y Kael ataca físicamente a un rival: 1.25× su golpe. Curación: 75% de la Curación de Mira con bonus de arco + 50% de una curación base 10 de Wren. No reanima ni limpia estados |
| Kael, Dorian, Sable | **Tríada de Acero** | 6 / 4 / 6 | Tres impactos físicos sobre un rival: Dorian 1×, Sable 1.25× y Kael 1.5×. Sin componente elemental ni requisito de Don |
| Kael, Mira, Theron | **Tríada Arcana** | 8 / 8 / 8 | Tres componentes mágicos de poder 16 y multiplicador 1.25; cada uno usa el elemento de su personaje. El de Kael usa su Don. Anulación y absorción se resuelven por componente; absorber sana al rival, no al lanzador |
| Kael, Elyra, Sable | **Cacería Perfecta** | 4 / 8 / 6 | Tres golpes físicos al 70% y aplica Debilidad y Vulnerable al objetivo superviviente durante tres acciones si admite esos estados. Sin inventar un nuevo estado de marca |
| Kael, Elyra, Wren | **Pacto de Amparo, nuevo** | 6 / 8 / 10 | Proteger, Fuerza y Precisión al equipo vivo durante tres acciones; sin objetos, curación ni reanimación. Se diferencia del doble de Prisa |

Los cuatro IDs antiguos de triple se conservan pero reciben los efectos estratégicos nuevos. Pacto de Amparo añade un ID. Afinidad 75 de cada compañero para primera ejecución; una vez aprendido se conserva aunque baje la afinidad. Validación: integrantes en combate, vivos, PV positivos, sin turno pendiente ni incapacitación. Los triples de casteo también rechazan Silencio; los físicos funcionan con Silencio. No hay costes parciales al cancelar o fallar. Se cobra una vez a cada participante; iniciador consume su turno por el flujo existente, los demás ceden su siguiente turno mediante `turnos_combo_pendientes=1`. Se retiró de estos triples el antiguo retraso genérico de CTB para no cobrar ambos mecanismos.

**Valores provisionales:** bonus ofensivo de aproximadamente 25% para premiar la coordinación y afinidad elevada, curación reducida por componente para conservar elecciones individuales y PM mayores en magia/apoyo. Acero Fraternal usa la propuesta anterior de 2 PM por personaje y dos críticos. Estas razones explican los números, pero no demuestran balance. No se copiaron valores de Final Fantasy para declararlos definitivos. El límite existente de tres estados positivos/negativos por signo continúa: Pacto de Amparo puede desplazar beneficios anteriores al llenar las tres plazas.

## Animaciones aplicadas

Casteo simultáneo de participantes con sus poses y armas aprobadas; materiales elementales convergen antes del impacto. Arte nuevo transparente: lodo, magma, vapor térmico, tormenta con hojas, vórtice oscuro, flor de curación, anillo protector y convergencia múltiple. Las fusiones son visuales; no se añade un séptimo elemento ni se cambia la tabla de afinidades.

Preparación → encuentro de elementos → efecto final. Tierra y Fuego muestran magma durante la unión; Tierra y Agua, lodo. Con tres elementos distintos aparece la convergencia múltiple en el impacto. Los combos de curación mezclan las tonalidades de sus participantes y rodean al equipo con anillos y brillitos. Los físicos usan entradas sucesivas y estelas de las armas; Cacería añade humo de debilitamiento. Juicio de Vida combina el ataque de Kael con el casteo curativo de Mira y Wren.

Ritmos existentes: completa 2.8 segundos, rápida 1 segundo e instantánea sin espera visual. Los iconos de estados se ocultan durante el combo y vuelven al terminar. Sprite base de los participantes oculto durante su representación para evitar duplicados. Limpieza con `finally` y después de cargar. Unión de Aldenbrock recibe la animación tanto en combate normal como en su cierre de historia del troll; conserva sus reglas mecánicas y excepciones.

El arte usa un atlas de ocho motivos y movimiento programado, no ocho secuencias dibujadas cuadro a cuadro. Las poses usan el material aprobado disponible; no se redibujaron manos, armas ni personajes. Los dobles heredados entre compañeros conservan sus efectos y reciben la capa visual, sin reasignar costes ni turnos por esta petición.

## Rutas y respaldo

Proyecto: `/home/gerardo/Desktop/btm/jh`.
Nuevo código: `game/77_combos_estrategicos.rpy`.
Ganchos visuales: `game/15_tecnicas_combinadas.rpy`, `game/59_combos_freemium.rpy`, `game/59_combo_puente.rpy`.
Arte integrado: `game/images/combos_20261012/fusiones-v1.png`.
Respaldo previo: `docs/combos_estrategicos_20261012/antes/`.
Huellas previas: `codigo_antes.json`; comparación final de alcance: `CAMBIOS_CODIGO.json`.
Capturas nativas de fases visuales: `MAGMA.png`, `FUSION.png`, `CURACION.png`; pruebas y reproducción: `qa.rpy.txt`, `preparar_qa.py`, `RESULTADO.json`, `motor.log`, `lint.log`.

## Verificación y pendientes

**Resultado final: PASS en 19 grupos de comprobaciones; lint sin incidencias.** Guardado/carga nativo PASS. Los cuatro scripts de combos coinciden con la copia probada (`SNAPSHOT_QA.json`). El resultado y las comprobaciones realizadas se registran en `RESULTADO.json`; no confundir pruebas funcionales con balance ratificado. Se prueban todos los triples nuevos y el doble de Dorian desde cada participante, costes/turnos, rechazos sin cobro, Silencio, inmunidades, seis Dones, anulación elemental, dobles anteriores, Unión, afinidad, cancelación, render y guardado/carga nativos. Copia aislada `/tmp/jh-combos-qa-20261012`, motor único de prioridad baja nice15/ionice3; partidas del autor intactas.

Pendientes: playtest humano, balance de daño/curación/PM y encuadre/artes en diferentes armas. No es un recorrido completo de campaña ni todas las combinaciones de resistencias, estados y guardados históricos. Se conserva la duda anterior de tres acciones frente a tres rondas, sin cambiar el contador global. No se modifica dificultad de dioses, progresión de Holy, compañero/recompensa pendiente de Kael, inventario general, historia de Ciudadela ni demos. Terminales del usuario conservadas.

Se detectaron cambios simultáneos en archivos ajenos a este trabajo. `CAMBIOS_CODIGO.json` los separa de los tres ganchos modificados y el nuevo script de combos. No se revirtieron ni se atribuyen a esta entrega. El manifiesto final corresponde solo a los archivos de esta entrega.


Fuente vigente: [S129](fuentes/S129.md). [Volver al índice](README.md).

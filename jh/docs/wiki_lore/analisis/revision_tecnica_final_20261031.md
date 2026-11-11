# Revisión técnica A20 del final · 31-10-2026

Estado: CANDIDATO EN STAGING. Ni final integrado en el original ni arte aprobado. Corte: 2026-10-31T17:41:57.532055-04:00.

## Autoridad gráfica vigente

B tiene lógica/FX/storyboard y también su arte de combate por generación nativa. A conserva NPC/ropa/CG de epílogos, revisión/integración, control exclusivo de Brave y QA pesada. No duplicar recursos B ni regenerar el Lucyfer base aprobado. Kael/Mira siguen siendo acabado de referencia, no identidades a copiar. Un PNG válido o un test verde no abre el gate artístico.

El primer piloto B, humano.venas, no llegó al renderer: el log nativo cotejado por SHA contiene auth401, Missing bearer or basic authentication. La CLI default no tiene auth.json y A comprobó `codex login status` en un sandbox de lectura: not_logged_in (exit1), sin invocar renderer ni imprimir/copiar tokens. Evidencia: A20-revision-B/CODEX-DEFAULT-AUTH-STATUS.json. No se copiaron secretos, no se configuró una API paga ni se intentó otra cuenta. Cero ilustraciones nuevas comprobadas; renderer y cuota alternativa no verificados. Una feature image_generation habilitada no prueba acceso ni cuota.

## Paquete recibido y ejecución de A

41 archivos declarados por B cotejados por SHA y todavía intactos. A repitió 127 pruebas puras: cero fallos/errores/skips. Esos tests usan interfaces extraídas y dobles declarados, no sustituyen SDK. Sólo 12 candidatos runtime se copiaron al staging aislado de A. El original no recibió archivos B ni el fragmento de 69.

En Ren'Py 8.5.3 se verificaron ocho combinaciones de caso/idioma real:

- COLD_en: `run-en-1793482354128625218` — idioma real english
- COLD_es: `run-es-1793482339850506889` — idioma real spanish
- N02_en: `run-en-1793482379581294086` — idioma real english
- N02_es: `run-es-1793482365896015974` — idioma real spanish
- N03_en: `run-en-1793481960034454889` — idioma real english
- N03_es: `run-es-1793481841566660021` — idioma real spanish
- N08_en: `run-en-1793481972536095813` — idioma real english
- N08_es: `run-es-1793481855462838356` — idioma real spanish

- N02: CTB real da victoria True y derrota/retorno no letal False. Se fuerzan estadísticas; NO balance ni game-over completo.
- N03: despacho global real a puertos efectivos y Render.canvas. Se fuerza sólo selección de acción y se elevan recursos. Tres ataques Sombra humanos no llaman al puerto físico; se ejercen lanza, Luz, Sombra, Mal de ojo, carga/impacto/recuperación de unholy, consumo único y anulación por muerte. Fase3 usa proxy Lucyfer explícito para mecánica, NO arte colosal ni pase de guard de producción.
- N08: save/load nativo dentro del CTB con carga ya pagada; se restauran los campos medidos (fase, MP, objetivos/carga, PV y contador) y luego ocurre el impacto real sin pagar MP otra vez. Contenedores principal/carga RevertableDict. Recursos y CTB inicial son sintéticos, no pelea balanceada.
- COLD: proceso SDK nuevo, copia SHA-verificada de ese save de QA y continuación efectiva del impacto en ES/EN. No certifica guardadas publicadas o cualquier posición de campaña. No se transfieren credenciales ni se desactiva la seguridad de saves; sólo se acepta el propio artefacto verificado si el SDK lo pide.

Una primera prueba cold solicitada como ES usó el idioma default inglés porque el bootstrap no lo seleccionaba. Se conservó como cobertura cruzada, NO se contó como ES; el launcher ahora comprueba idioma efectivo y ambas pruebas específicas posteriores pasan. Dos timeouts N02 fueron del harness (end_interaction no despachaba say); se resolvieron con dismiss real. Otra aserción exigía stage cancel para muerte, aunque la política devuelve idle+interrupted: corregida la expectativa, no B.

## Dos ajustes de integración exclusivos de staging A

1. La conversión .rpy de dict/list no reconocía DTO builtin de módulos externos. En SDK quedaban dict antes/después del callback. Se usan tipos builtin explícitos y se convierten factory/attach/carry/resultados/after_load. No se reescribe la política de B.
2. La fixture real de carga en autoplay retrocedía fuera del combate al cargar sin un punto posterior a la acción. Se añade un checkpoint como sentencia separada después de IA y coste CTB, sólo si actor.btm_final_phase pertenece a 1/2/3. Con los ajustes, carga pagada y siguiente impacto se conservan en caliente y en otro proceso sin repetir pago. El 09 del original NO cambió.

Fuentes derivadas y diffs: `/home/gerardo/.hermes/work/braviestale-cierre-20261031/A20-revision-B/integration-candidate`. Baseline: BASELINE-AJUSTES-INTEGRACION.json. Lint derivado exit0; siguen avisos globales y de prioridades. Maque real sin abreviar ES/EN volvió a ganar con 462PV originales y cero atajos tras los wrappers/patch de staging: no se declara regresión de campaña completa.

## Inspección visual: técnica, NO aceptación

Se ven esfera negra/blanca y trazo de impacto procedurales, usando Lucyfer original. El pivote cae cerca del torso, no en una mano validada por pose de conjuro; el haz cruza la formación hasta el objetivo. No hay keyframes corporales nuevos. La cueva/continente usado en QA es un fondo existente genérico, no el lago aéreo aprobado ni el escenario colosal. Es deuda visual real, no piloto artístico generado ni animación final aceptada.

## Lo que sigue pendiente

- Autenticación nativa válida, piloto real y aceptación artística del autor; todos los recursos/poses/CG que faltan.
- Ruta completa de tres fases, transiciones/cinemáticas y ramas de quince días con arte aprobado, más integración de 69 y compatibilidad con epílogos.
- Acción real de rollback y casos adicionales de guardada/migración; las clases revertibles y hot/cold load no prueban por sí solos todo rollback.
- Balance jugado con grupo/recursos normales, guardadas publicadas y campaña completa de principio a fin.
- Integración final al original y activación comprobada. Partida visible no reiniciada.

Los pesos, costes, escalados y ataques opcionales del candidato siguen siendo implementación/propuesta técnica donde no exista confirmación autoral. No se elevan a canon por pasar pruebas. Referencia narrativa: [registro autoral](registro_autoral_20261031.md) y dirección de tres fases; la primera aparición de Lucyfer no se desplaza de nuevo a la tercera batalla.

Evidencia principal: `/home/gerardo/.hermes/work/braviestale-cierre-20261031/A20-revision-B/RESULTADO-REVISION.json`, RUNS.json, RECEPCION.json, hashes/diffs, capturas y logs de los runs. Esta página es Markdown: no se afirma reparar/reconstruir el índice web o SQLite.

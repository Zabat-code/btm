> Documento histórico. Implementación posterior y límites vigentes: [entrega de acuerdos](../magia_acuerdos_20261012/ENTREGA.md).

# Invocación de apoyo de Wren

Nota de canon posterior: [la aclaración de templos, Holy y Disipar](../canon_templos_20261012/COMPARACION.md) sustituye la decisión de Holy por visita y resuelve Disipar para ambos signos. Este informe conserva la implementación y las pruebas anteriores; no significa que el nuevo canon ya esté aplicado.

La invocación de Luz de Wren combina daño leve contra hasta dos enemigos con curación de todo su equipo vivo. No se añade un requisito de haber aprendido Holy. El alcance sin límite de Disipar está decidido, pero queda pendiente aclarar si incluye estados negativos; su comportamiento se conserva. El punto del compañero de Kael queda aplazado, sin eliminar ni desactivar contenido.

## Implementado

Solo se cambia game/73_rituales_elementales.rpy. El ID don_elemental_luz de Wren, su victoria requerida y su nombre se conservan. La misma invocación de Kael/Luz y las restantes magias conservan sus reglas.

- Hasta dos primeros enemigos vivos en orden de formación; con uno, golpea una sola vez. La selección automática permite usar el menú de área existente y evita agregar otro selector. La descripción informa el criterio. No se elige manualmente una pareja de rivales.
- Cura a todos los aliados vivos, incluida Wren, después de resolver el daño. No reanima, limpia estados ni concede beneficios nuevos. La curación se limita a los PV máximos.
- Se respetan silencio, PM, objetivos válidos y afinidades. Los anuladores/absorbedores pueden bloquear/absorber la porción ofensiva; la curación del equipo sigue siendo válida. Foco y Bendición conservan sus interacciones estándar con la porción ofensiva y curativa.
- PM cobrados una sola vez. Si no hay enemigo válido, no se permite lanzar el comando solo para obtener una cura.
- Visual de Luz con partículas de curación sobre aliados vivos y sin blanqueamiento completo de la pantalla en esta invocación de apoyo. El escenario original se recupera al acabar.
- Battle Lab usa esta variante al escoger Wren, Luz e Invocación. Las demás muestras conservan su comportamiento.
- Los comandos antiguos recordados en guardados se normalizan al consultar su coste, sus objetivos o ejecutarlos: no conservan 35 PM, poder 65 ni área ilimitada.

## Balance provisional y justificación

| Parámetro | Valor provisional | Motivo |
|---|---:|---|
| Coste | 24 PM | Inferior a los 35 PM anteriores y a Holy (30 PM), pero superior a Luz compartida (10): paga dos efectos combinados. No se considera equilibrado definitivamente. |
| Daño | Poder 12, multiplicador 0.25 | Se apoya en la fórmula mágica existente y reduce mucho el daño. Holy conserva poder 58 sin esa reducción. No se modifica Holy para reforzarlo artificialmente. |
| Curación | Poder curativo 10, fórmula grupal existente | Aproximadamente 10% de PV máximos + 0.85 × Sabiduría por aliado, con mínimo de 10 y bonificaciones de arco/Bendición. Es menor que Luz compartida, cuyo poder es 25. |
| Objetivos ofensivos | Máximo 2 | Traduce «dos enemigos» como hasta dos si la formación es menor. |
| Desbloqueo | Victoria del Espíritu de Luz, sin nivel adicional | Aceptación explícita de que aparezca antes de Holy. Holy conserva la regla posterior de visita al Espíritu, nivel mínimo 1 y 30 PM. |

La curación no recibe el multiplicador de daño 0.25. Foco mejora el daño y se consume como en otras ofensivas; no aumenta la curación. Bendición mantiene sus bonificaciones estándar. El coste de acción CTB conserva skill, sin introducir recarga nueva.

## Verificación

Pruebas aisladas en /tmp/jh-wren-qa-20261012, sin GameShark y sin usar partidas del autor. Resultados en qa/resultado.json, qa/guardado-carga.txt y qa.log. El script reproducible se conserva como qa_prueba.rpy.txt.

La comparación de daño usa las mismas estadísticas y semillas para ambas magias, en cuatro niveles y tres defensas mágicas. Holy está disponible tras la visita al Espíritu por la regla posterior de game/69_arcos_voces_autor.rpy (init 965), que supera el nivel 56 de init 920. La referencia a nivel 56 en el análisis anterior era incorrecta. No se cambia esa regla. Ambas habilidades pueden aparecer juntas al compartir bandera de recompensa; no se fuerza una separación cronológica ni se retrasa Holy.

Lint sin incidencias. Pruebas nativas PASS: selección de máximo dos rivales, cura exacta con/sin Bendición, coste único, inválidos sin gasto, anulación/absorción, compatibilidad de comandos antiguos y preservación de Kael/Luz. Holy supera al menos por tres el daño individual en 144 pares, y supera el daño combinado contra dos rivales con Foco en la prueba adicional. La prueba de guardado/carga confirma PV, PM, victoria y compatibilidad de un comando recordado con los valores anteriores, sin repetir efectos al cargar. Captura de la animación real en qa/wren-apoyo-real.png y vista congelada del efecto en qa/wren-apoyo.png.

## Pendiente

- Ratificar coste, potencia y utilidad mediante playtest de campaña. Decidir si se mantiene la elección automática de los dos primeros rivales o se desea elegir una pareja.
- Aclarar qué estados elimina Disipar. Se preguntó al autor y no se modifica su semántica sin respuesta explícita.
- Explicar el punto del compañero de Kael antes de retomarlo. Todo su contenido permanece activo.
- Los demás hallazgos del análisis de magia quedan fuera de este cambio.

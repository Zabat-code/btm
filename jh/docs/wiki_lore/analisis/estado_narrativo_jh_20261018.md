# Estado narrativo de JH para auditoría de decisiones

**18 de octubre de 2026 · DOCUMENTADO EN JH (lectura estática), no canon nuevo.** [Índice](../README.md) · [Autoridad](../AUTORIDAD_Y_ESTADOS.md) · [Comparativa BioWare](mass_effect_dragon_age_20261018.md).

## Alcance y fuente de verdad

Esta página actualiza **solo la capa de análisis narrativo** de la wiki con archivos del árbol activo `/home/gerardo/Desktop/btm/jh`. No sustituye las fichas de personajes, no valida todos los scripts ni certifica que cada ruta sea alcanzable en la demo publicada. La referencia a `/home/gerardo/Desktop/Braviestale-Wiki/README.md` del índice anterior no resuelve en este equipo; la wiki disponible para este trabajo está en `jh/docs/wiki_lore/`. No se han reescrito ni ratificado las fuentes históricas.

| Dimensión | Evidencia comprobada en JH | Límite de esta lectura |
| --- | --- | --- |
| Composición | `game/01_config.rpy:12` fija `MAX_PARTY_SIZE = 2`; `game/10_party.rpy:8-46` separa equipo activo y reserva. | Son **dos acompañantes activos**, no seis simultáneos; la presencia en una escena debe comprobarse, no suponerse. |
| Afinidad y romance | `game/06_afinidad.rpy:7-49` establece umbrales, romance y ruptura; `game/50_arcos_mira.rpy:59-89` ofrece aceptar/rechazar y un acuerdo con Elyra. | Ya existe sistema relacional: no proponer «añadir afinidad» como novedad. |
| Arcos con estado | `game/50_arcos_mira.rpy:24-56` condiciona el desenlace a tratamiento y disponibilidad; `game/51_arcos_dorian.rpy:41-59` distingue el hecho sobre Héctor de la creencia de Dorian. | La progresión escrita no demuestra por sí sola que una elección temprana altere esos desenlaces. |
| Ramificación | `game/51_arcos_dorian.rpy:62-78` varía la confesión a Mira según `romance_state`; `game/69_arcos_voces_autor.rpy:127-142` incluye opciones de acompañarla, hablar o marcharse. | Hay bifurcaciones reales; **no** se ha medido cuántas cambian después una escena. |
| Conversación persistente | `game/59_conversaciones_estandar.rpy:16-83` mantiene temas disponibles hasta despedirse y evita repetir saludos al volver al menú. | Interfaz de temas persistentes ≠ profundidad de cada tema. No atribuir simplicidad universal a todas las conversaciones. |
| Diario y conocimiento | `game/12_diario.rpy:64-156` registra eventos/misiones; `game/13_diario_campo.rpy:1-131` conserva observaciones/bestiario. | Ya hay dos capas: comprobar en una escena real si una pista recogida modifica una opción, resolución o consecuencia. |
| Integración | `game/91_integracion_arcos.rpy:15-76` condiciona escenas a lugar, flags y disponibilidad; `game/69_convivencia_companeros.rpy:1-128` contiene momentos contextuales. | No equiparar condiciones en código con reacción perceptible al jugador ni accesibilidad en runtime. |

## Diagnóstico provisional — no sentencia sobre el juego entero

**Hallazgo verificable en la muestra:** hay **voz y subtexto** (Mira y Dorian, entre otros), escenas de arco, flags y menú de temas. Por ello «los diálogos son simples» puede referirse a la **agencia y la devolución perceptible**, no necesariamente a que todos los personajes carezcan de personalidad. En los ejemplos consultados, la confesión de Dorian reacciona al romance de Kael con Mira y cambia lo dicho, mientras que el arco de Dorian cierra por condiciones del guion; no he demostrado un segundo resultado controlable por el jugador para ese cierre.

**Hipótesis a probar:** el juego ofrece elecciones locales, pero algunas escenas importantes podrían presentar poca capacidad de negociar, cuestionar, preparar o reparar una decisión, y podrían no mostrar una revisita que recuerde lo elegido. Esto requiere un **muestreo de rutas jugables con guardados alternos en español e inglés**. Una ruta escrita, un flag y un menú no garantizan experiencia jugable; tampoco justifican afirmar que «nada tiene consecuencias».

## Contrato de auditoría (propuesto, no implementado)

Para cada escena priorizada, extraer: (1) qué quiere cada participante y qué teme perder, (2) hecho/creencia/rumor, (3) opciones visibles y sus requisitos comprensibles, (4) estado previo, (5) efecto inmediato, (6) reacción en siguiente visita, (7) efecto posterior o exclusión, (8) cómo se registra en diario, (9) estado del texto español/inglés, (10) ruta y línea de evidencia. Una opción distinta sin retorno **no equivale** a consecuencia; una reacción distinta sin escoger otro resultado también puede aportar carácter, pero debe etiquetarse como tal.

### Primeras escenas candidatas (PROPUESTA)

1. **Dorian / Héctor:** contrastar creencia, verdad y postura de Kael sin convertir una decisión de diálogo en una vía para cambiar por decreto el destino ya documentado de Héctor. Fuente: `game/51_arcos_dorian.rpy:41-78`; autoridad: [relaciones](../personajes/relaciones.md) y [arcos existentes](../misiones/arcos_existentes.md).
2. **Mira / Miranda:** distinguir apoyo, límites del tratamiento y continuidad de la pérdida de Aldric. La recuperación documentada **no** debe invalidarse por una prueba de afinidad o una respuesta ingeniosa. Fuente: `game/50_arcos_mira.rpy:24-56`.
3. **Convivencia y diario:** comprobar si el compañero presente comenta una pista relevante y si la visita posterior cambia una línea significativa; empezar por los hooks ya escritos, no duplicar sistemas. Fuentes: `game/69_convivencia_companeros.rpy`, `game/12_diario.rpy`, `game/13_diario_campo.rpy`.

**Prueba mínima antes de reescribir diálogo:** identificar una escena accesible; ejecutar dos guardados que diverjan en una elección; verificar registro, reacción inmediata y una revisita; repetir en ES/EN. Esta página documenta **lectura estática solamente**. No se han editado scripts ni aprobado nuevos destinos canónicos.

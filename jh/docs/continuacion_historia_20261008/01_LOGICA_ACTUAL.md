# Lógica y estado actual del juego

[Inicio](README.md) · Inspección estática del 8 octubre 2026

**Alcance:** JH. No se ejecutó RenPy ni se certificó un playtest. No se cambiaron scripts, imágenes ni demos. Este documento distingue lo programado de lo autorizado para la historia.

## Entrada, exploración y tiempo

| Sistema | Estado real localizado | Implicación para continuar |
|---|---|---|
| Inicio | Un start en 00_core.rpy; script.rpy remite a él | Mantener entrada única |
| Exploración | NODOS contiene bg, npcs, conexiones y bloqueos; nodo_screen devuelve npc/move/historia/esperar/dormir | Ampliar acciones existentes, no crear otro juego paralelo |
| Ubicación | current_node, nodos_visitados, historial_nodos_recorridos y ultimo_nodo_registrado | Toda llegada debe quedar registrada; no teleportar a nodo inexistente |
| Tiempo | dia global y bloque mañana/tarde/noche. avanzar_bloque rota y aumenta día al salir de noche | Viaje en avión = una llamada efectiva al avance de tanda |
| Horarios | HORARIOS, NODOS_POR_NPC, npc_visible y nodo_de_npc | Mantener horario y disponibilidad narrativa, incluyendo muertos/cautivos |
| Cierres | 59_mapa_cierres envuelve avance temporal y normaliza ubicación | Un curso o vuelo puede activar cierres; no saltarse la envoltura |
| Contadores regionales | dia_ciudadela, dia_ballenar, dia_aldenbrock independientes del día global | No usarlos indistintamente para curso, viaje o final |

Los movimientos del nodo_loop base no avanzan automáticamente una tanda; algunas conversaciones y actividades sí. ballenar_loop y aldenbrock_regreso_loop antiguos ofrecen manejo más limitado y no equivalen al controlador actual de Ciudadela. Evitar reintroducir esos bucles sin revisar acciones de historia, esperar, objetivos y normalización.

## Equipo, supervivencia y recursos

MAX_PARTY_SIZE = 2 compañeros, además del protagonista. party_activa y party_reserva son listas; reserva se usa también como catálogo de reclutados y puede contener activos. No concatenarlas sin eliminar duplicados. agregar_companero genera pid_reclutado y también trata mira_reclutada; otras fuentes usan sufijos reclutada. asegurar_estado_progreso acepta ambas grafías para restaurar miembros ausentes.

**Reclutado no significa vivo ni disponible.** caidos registra bajas reanimables, recursos_party conserva hp/mp, y el asalto diferencia estados separado, recuperado, incapacitado, herido_grave. asalto_muerto consulta flags pid_muerto/pid_muerta y un posible personajes_muertos; no convierte automáticamente caidos en muerte permanente.

El cierre del asalto actual deja heridos graves con destino_por_revisar: no se pueden transformar automáticamente en las muertes que las nuevas escenas deben respetar. Definir la resolución de esos heridos antes de migrar una partida demo-end a campaña.

Inventario, oro, recursos_party, estados_party y equipo/maestrías son sistemas distintos. La pérdida del equipo por naufragio debe especificar qué modifica y qué protege; no basta inventario.clear. No perder tomos o evidencias irrecuperables por accidente.

## Combate y derrotas

iniciar_batalla acepta nonlethal. battle_end guarda recursos y devuelve False en derrota no letal; una derrota normal salta directamente a game_over. Un if not _return posterior NO basta para enviar a calabozo si el combate normal ya reinició el juego. Para los soldados del palacio hace falta planificar una política de derrota narrativa que conserve consecuencias apropiadas, sin confundirla con una exhibición que cura/reanima.

Varias funciones de combate están reemplazadas o envueltas por 46_asalto_ciudadela y otros módulos. Revisar definición efectiva y prioridades de init antes de implementar Lucifer, fases o efectos. No modificar reglas del asalto para resolver una escena nueva.

## Misiones, relaciones y habilidades

diario_objetivo_principal es un diccionario actualizado por fijar_objetivo_principal; admite destinos. diario_misiones_secundarias registra tareas con estado y progreso. DIARIO_EVENTOS deduplica textos. misiones_activas/completadas son registros adicionales, no equivalentes a todos los estados del diario.

arc_stage 0–4, flags arco_*_completado, afinidad y romance_state son registros diferentes. Algunas escenas antiguas completan etapas consecutivas mediante llamadas directas: conservar fichas diseñadas no demuestra que el recorrido jugable y sus condiciones estén resueltos.

definitivas_desbloqueadas se calcula desde flags de arcos y prueba_don_completada. Los templos tienen espiritus_derrotados y deidades_postgame_derrotadas; recompensa_espiritu registra una flag/entrada de diario. Verificar futura incorporación real a listas de magia; un texto «aprendió» no garantiza desbloqueo utilizable.

## Punto real de continuación

47_asalto_escenas.rpy: demo_despertar_refugiados restaura al protagonista, lo sitúa en barrio_refugiados, pone asalto.fase terminado, conserva flags.asalto_resultados, guarda demo-end y hace full_restart. No hay recuperación jugable ni aviso del puente después de ese cierre.

demo_limite_ciudadela es True por default. Ponerlo False por sí solo no construye la campaña correcta: la ruta antigua de fin_capitulo_ciudadela lleva directamente a Ballenar, mientras el autor exige puente reparado → aldea → Ballenar.

48_arte_barco.rpy registra tres fondos, explícitamente sin activar viajes. No hay por ello barco funcional de continuación. Los módulos 40–42 y 60–74 son guiones/estructuras heredadas; no certifican continuidad jugable completa.

## Incompatibilidades concretas a retirar cuando se implemente

| Archivo | Comportamiento heredado | Canon vigente |
|---|---|---|
| 31_ciudadela_dialogos / 40 / 41 | Ballenar antes del regreso a la aldea; esperas regionales de 15/10 días | Recuperación, puente y aldea antes de Ballenar; avance por objetivos |
| 40_puerto_ballenar | Marek puede morir con dado de 40 % | Un sacrificio posible al proteger a Sable; evitar doble encuentro mortal |
| 42_transiciones_capitulos | Rovena→Wyndmere→Lumensia→Slevferia como cadena automática; Quazelia de Theron antes de cerrar Extenia | Investigación de secta y base, Extenia, naufragio y Quazelia; templos/arcos conectados como corresponda |
| 60_secta_morwena | Captura de dos compañeros siempre | Infiltración permite escapar sin captura; rescate solo si hubo cautivos |
| 42_transiciones_capitulos | Mensajero y salto a segundo ataque de Ciudadela | Descartado como alucinación; rey/quimera, Cedric, cloacas y persecución |
| 62_finales | Plazos 8/25 días y Ysolda viva en ruta rápida; Destigio vuelve a Ciudadela | Tres fases, fusión forzada, Holy y muerte fija de Ysolda |
| 70_postgame_veltes | Quazelia isla y exigencia de Theron/Mira/Wren | Continente pequeño; acceso con alternativas si faltan compañeros |
| 72_reunion_final | Reunión exige Ysolda viva | Ese requisito es imposible con el desenlace vigente |
| 73_cierre | full_restart tras flujo heredado | Ofrecer partida nueva o continuación con cronología por decidir |

## Guardados y compatibilidad

after_load añade algunas flags, normaliza progreso/equipo/notas/ubicación y asegura recursos. No interpreta todavía una fase nueva de campaña. Las partidas viejas que estén en un label eliminado necesitarían un puente; conservar IDs y labels de compatibilidad hasta decidir migración. No deducir automáticamente etapa nueva solo por dia global.

Una actualización futura necesita versión de estado, normalización de reclutamiento, captura y muerte, y tratamiento específico de demo-end y campañas antiguas. Nada de eso se implementa en esta entrega.

**Referencias:** [00_core](../../game/00_core.rpy), [03_tiempo](../../game/03_tiempo.rpy), [04_nodos_base](../../game/04_nodos_base.rpy), [09_combate](../../game/09_combate.rpy), [10_party](../../game/10_party.rpy), [12_diario](../../game/12_diario.rpy), [19_progresion](../../game/19_progresion.rpy), [46_asalto](../../game/46_asalto_ciudadela.rpy), [47_escenas](../../game/47_asalto_escenas.rpy), [59_cierres](../../game/59_mapa_cierres.rpy).

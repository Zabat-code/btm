# Estados, consecuencias y criterios de cierre

[Inicio](README.md)

**Estado:** contrato documental para implementar después. Nombres nuevos son propuestas. Los nombres existentes se verificaron por lectura estática; no se ejecutó el juego.

## Registros por personaje

| Personaje | Estado existente a reutilizar | Hecho que autoriza cierre | Contradicción a evitar |
|---|---|---|---|
| Kael | kael_liderazgo, player_don, prueba_don_completada, sombra_interior_derrotada | Liderazgo mostrado y final vivido; definitiva independiente | Un contador o Don impone personalidad completa |
| Mira | mira_madre_congelada/curada, arco_mira_completado, arc_stage.mira | Reencuentro y tratamiento Miranda | arco_elyra_completado como requisito externo; madre abre pese muerte Mira |
| Dorian | hacha_hector_*, dorian_cree_mato_hector, hector_vivo, arco_dorian_completado | Conversación con Héctor vivo | Repetir hallazgo hacha; convertir creencia en verdad |
| Wren | wren_medicina_preparada, wren_habla_ralf, ralf_vivo, arco_wren_completado | Tratamiento y desenlace aprobado, no solo medicina mezclada | Fénix debe estar desbloqueado por arco que exige lanzar Fénix: dependencia circular |
| Theron | theron_desbloqueado/quazelia, theron_final_occam, arco_theron_completado | Descubrimiento y elección autoría, si se adopta separación propuesta | Marcar todo completo antes de confrontación; escenas Quazelia antes naufragio |
| Elyra | elyra_casa_visitada, alindras_hablada, elyra_carta_hernes, arco_elyra_completado | Casa/madre/tumba de Belios | Carta Hernes lo convierte en primer amor; romance obligatorio |
| Sable | marek_mortal, marek_vivo, arco_sable_completado | Reencuentro y resolución bote/duelo | Doble muerte, Sombra recuperada automáticamente, Wren ausente lanza Fénix |
| Bram | bram_sotano_completado, bram_herrero_real, thrain_compite_herrero_real, arc_stage.bram | Historia/misión y elección oficio | Nombramiento conseguido se deduce de intención; Bram presente si murió |
| Gorrak | asalto_gorrak_temporal no representa viaje; falta estado tripulación/baja narrativa | Naufragio y sacrificio autoral | Reanimación hp o exhibición lo devuelve tras muerte argumental |
| Ysolda | ysolda_secuestrada/poseida/sacrificada, ysolda_viva/muerta | Holy, liberación, despedida y muerte | Flags viva y muerta simultáneas; reunión exige viva; cura/reanimador deshace final |

No crear duplicados de flags de arcos si bastan los existentes. Para Gorrak y contexto final, normalizar muerte narrativa con el sistema global elegido. No inventar estado personajes_muertos como ya declarado: algunas funciones lo consultan con getattr, pero su existencia efectiva debe verificarla la implementación.

## Disponibilidad de escenas

Antes de cada escena: protagonista disponible, interlocutores vivos y localizables, etapa adecuada, escena no cerrada, evidencia/requisito obtenido. Invitación temporal puede usar reserva solo si disponible; equipo_temporal_arco actual no aplica por sí mismo filtros de muerte/cautiverio. Restaurar equipo después sin reincorporar personajes que murieron o fueron capturados dentro de esa escena.

Captura: guardar IDs reales, sacar acceso de combate y horarios, mantener condición de reclutamiento; rescate devuelve solo los liberados vivos. Infiltración exitosa no genera una lista ficticia de cautivos.

Dispersión: separar ubicación de supervivencia. Reunión en Quazelia no cura, revive ni duplica miembros por defecto. Gorrak muerto no forma parte del conjunto a reunir.

## Recompensas y habilidades

La conclusión de arco puede dar mejora/habilidad ya diseñada, pero comprobar incorporación real en catálogo de magia y filtros. No cobrar recompensas de nuevo al conversar, cargar o revisitar. Recompensa de espíritu, colección de tomo y definitiva personal son eventos distintos.

Técnicas deben ser utilizables cuando se entregan: revisar filtro por nivel y requisito. No anunciar Fénix narrativa y luego ocultarla por nivel 56 sin explicación o decisión. Las funciones de definitiva y magia deben corresponder a la misma condición autorizada.

## Epílogos y libertad posterior

| Situación | Tratamiento propuesto |
|---|---|
| Vivo y arco completo | Mostrar consecuencia del cierre y elección, con voz propia |
| Vivo y arco pendiente | Mostrar situación actual abierta; no inventar fracaso moral ni resolución |
| Murió antes de completar | Reconocer muerte y lo que dejó; no ejecutar escena póstuma como si estuviera presente |
| Romance confirmado | Añadir variante compatible; no cambiar cierre central a recompensa de pareja |
| Sin romance | Cierre completo de amistad/familia/oficio igualmente posible |
| Ysolda y Gorrak | Memoria y consecuencias; no requisito de reunión de supervivientes |

La reunión escrita de todos puede adaptarse a quienes estén vivos y tengan razón para asistir. No garantizarla como final perfecto ni exigir a Ysolda viva. Si se usa salto de años, debe ocurrir después de decidir relación con continuación jugable.

### Dos alternativas de continuación, aún sin escoger

**Mundo posterior:** muertes quedan, arco pendiente compatible puede continuar, personajes reaccionan a final; las escenas narrativas antiguas que dependan de antes de final necesitan adaptación. No pueden reabrirse misión rescate ni barco destruido.

**Retorno previo al final:** guardar explícitamente antes de expedición y explicar que continuar vuelve a ese momento. Conserva posibilidad de secundarias sin fingir resurrección; se necesita política clara de recompensas/desbloqueos del final. No avanzar años y luego retornar silenciosamente.

Gerardo debe escoger; el croquis conserva ambas sin implementar ninguna.

## Condiciones de campaña culminada

1. La ruta llega desde recuperación al laboratorio sin personajes obligatorios que el juego permita perder.
2. Tres fases legibles; segunda deteriora huésped y fuerza fusión; tercera tiene vía de daño con cada Don y grupos viables.
3. Ysolda decide Holy tras recuperar conciencia. Derrumbe, escape, Destigio humo/discurso destruido y despedida ocurren en orden.
4. Ysolda muerta y Destigio destruido sin plazos viejos ni núcleo superviviente añadido. Gorrak no reaparece.
5. Créditos reconocen desenlaces efectivamente vividos; nueva partida y continuación funcionan según cronología escogida.
6. Arcos opcionales no son requisitos ocultos para ganar. Las pistas principales orientan hacia Continente Olvidado; los cinco tomos amplían relato sin crear salto imposible.

## Casos a verificar al implementar

- Mira muerta: puerta Miranda cerrada, investigación secta sigue; grupo sin sanadoras no produce conversación imposible.
- Dorian muerto o no reclutado: historia sigue; no concluye su arco por visita genérica al bar.
- Wren sin medicina, con medicina y ausente: no crisis/curación automática; escena Fénix no circular.
- Theron ausente: Kael aprende y vuela; presente: ambos aprenden y él pilota; conflicto Occam solo tras descubrimiento.
- Elyra ausente: acceso a cura con mecanismo aprobado; no arco de tumba ejecutado en su nombre.
- Sable presente/ausente; Marek vivo/mortal: un solo encuentro, intentos resurrección adaptados a disponibilidad.
- Bram/Thrain/uniformes: tres accesos; derrota soldados llega a calabozo sin reinicio ni duplicación de armas del príncipe.
- Infiltración buena/mala, menos de dos activos y carga mientras hay cautivos: lista y rescate coherentes.
- Naufragio: registro de Gorrak y objetos protegidos; recuperación no duplica inventario.
- Viajes: una tanda, cancelar ninguna, noche→mañana y normalización de plazas, diálogo solo con disponibles.
- Final con cada Don: inmunidad Lucifer no impide toda victoria; carga durante transición no repite sacrificios/recompensas.
- Partida demo-end y antiguos labels: continuidad versionada y resolución de heridos sin inventar muertes.

Son criterios futuros, no pruebas ejecutadas ni scripts añadidos.

## Dudas de autor que siguen abiertas

Fénix/colgantes y cura definitiva de Ralf; motivo y acceso a Alindras sin Elyra; sede de confrontación Occam; qué pierde naufragio; cómo permanece Gorrak en tripulación; captura con menos de dos; continuación antes/después del final. Poner nombres de dioses, detalle del ruido/anillo y vida cotidiana puede hacerse después sin reabrir columna.

# Pausas de viaje y preparativos de Wren

## Autoridad, implementación y pendiente

El autor aprobó pausas culturales/de viaje y un festival en la aldea de Wren. Se conserva la diferencia: el origen de Wren en Rovena y la feria que ya menciona el arco NO fijan por sí solos cuál es el recinto/aldea concreto de ese festival autoral.

Corte 2026-10-31T20:36:34.631234-04:00: aplicadas tres fuentes funcionales con una pausa en la playa existente de Ballenar y una conversación para elegir/revisar un borrador. El FESTIVAL COMPLETO SIGUE PENDIENTE DE PRECISAR RECINTO. No se ha producido CG festiva ni se afirma celebración realizada.

La ventana de tarde y las etapas seguras son decisiones técnicas revisables, no calendario histórico ni cumpleaños local nuevos. Esta variante de preparación no equivale a implementar toda ROV-01: no se invoca a Dulce/Beltrán/Ralf ni se asigna una tradición por deducción.

## Playa de Ballenar · escena real accesible

En `playa_ballenar`, tarde, tras `sanadores_liberados` y `morwena_derrotada`, puede ofrecerse compartir una tanda con al menos dos compañeros ya seleccionados y disponibles. Etapas permitidas de implementación: `extenia`, `mundo_abierto`, `despedida`, `terminada`. Combate, asalto o acción obligatoria del nodo bloquean la oferta. No se crea otra playa, viaje o acceso a un puerto.

La confirmación anuncia una tanda y que los plazos de historia siguen corriendo. Rechazar no cobra ni marca la escena. Aceptar conserva inventario, oro, EXP, reclutamiento, arcos y parejas: el efecto es el rato compartido, la memoria y el tiempo normal transcurrido. No curación, recompensa o transporte implícitos.

Las voces dependen de los presentes. Wren no expone a Ralf si el jugador aún no conoce ese contexto; la referencia al pan exige la salida ya vista. Si Ralf murió hay otra voz de duelo, sin traerlo como sprite o personaje que habla. Mira/Wren pueden compartir espacio sin tratarse mutuamente como pacientes. No se impone romance entre Mira/Dorian ni pareja para Kael.

La pausa ocurre una vez por partida. `seen.playa` guarda día, participantes históricos y tanda pagada. Al cargar no se vuelve a cobrar; no se usan esos participantes históricos para invitar muertos a una futura escena.

## Borrador, no festival consumado

En `rov_reunion`, tarde y con el peligro inmediato resuelto, Wren debe estar realmente seleccionada/disponible. La conversación admite tres ideas: mesa compartida, juegos por turnos o paseo corto. Elegir guarda el borrador y lo anota en el diario; cancelar conserva todo. Se puede revisar gratuitamente. Repetir la misma idea no crea otro estado ni cobra tiempo.

El borrador tiene `status=provisional_venue_and_date_unconfirmed`; `festival_completed` permanece falso. `planning_party` es registro de quién estaba en esa preparación, NO lista garantizada de futuros asistentes. No hay fecha absoluta, recinto definitivo, cita programada, tradiciones inventadas o curación de Ralf.

## Personajes y continuidad

Wren es hermana mayor de Ralf, de ascendencia enana, no cuidadora genérica ni alguien cuyo trauma sea un grupo anterior muerto. Su arco52 permanece intacto; el flujo moderno68 sí llama sus etapas2–4. Esta escena no reemplaza la Alraune, el deseo de Ralf, el collar/Fénix o sus desenlaces.

No se cambia `MAX_PARTY_SIZE=2` del juego. La fixture inicial errónea había puesto tres acompañantes; el normalizador anterior quitó al tercero y se detectó por comparación de estado. Se corrigió la fixture, no el límite. El candidato rechaza party sobredimensionada antes de ofrecer la pausa y no mueve reservas ni retira seleccionados.

## Pruebas y límites

- 12 pruebas puras finales; lint exit0 con aviso de init1930 y advertencias globales, no informe sin warnings.
- ES/EN: siete acciones de mundo y siete selecciones de menú por idioma. Contextos separados preparados de día/nodo/party para Ralf vivo y muerto; rechazo gratuito, una tanda exacta sin cambios de recursos/relaciones/roster, guardas de rescate/etapa/tanda, mismo borrador idempotente y revisión gratuita.
- Una carga nativa observada por idioma; DTO anidado revertible, tanda no pagada dos veces y progreso portable real verificados.
- Las acciones son `Return` de pantallas renderizadas ejecutadas por el harness, no clics físicos. No se recorre naturalmente la campaña ni se certifican todos los saves publicados.
- Capturas de playa y borrador abiertas: caras separadas, texto legible y sin Ralf mostrado. Son conversaciones VN, NO CG conmemorativas. Las escalas de retrato heredadas no certifican estatura enana comparativa; queda P01/A22, igual que rótulos generales EN de A21.

Tres fuentes instaladas: `game/99_pausas_viaje_20261031.rpy`, `game/python-packages/pausas_viaje.py`, `pausas_guion.py`. QA excluida, cero arte nuevo, sin cambios a batalla09/69/B, sin publicar ni reiniciar la partida visible. Activación en esa partida no verificada.

Evidencia: `/home/gerardo/.hermes/work/braviestale-cierre-20261031/A12-pausas/CIERRE-TRAMO.json`, `APLICACION.json`, `SMOKE-INSTALADO.json`, `RUNS.json`, `PURE-DIAGNOSTICO.json`, `LINT-CIERRE.json`. Markdown actualizado; no reconstrucción de índice web/SQLite.


## Revisión focal de tipo posterior

Pyright señaló que Mapping no promete escritura. Se preservó la versión previa y se copia la fila de pago a dict antes de marcarla, sin mutar la entrada. Se añadió regresión de Mapping de sólo lectura (12 puras finales) y diagnóstico SDK focal run-es-1793493610443896448: fila revertible antes/después de carga real, una tanda exacta y ningún segundo cobro. Las escenas ES/EN anteriores no se repitieron por este cambio de tipo; adaptador/guion de diálogo no cambiaron. La revisión y hashes están en CIERRE/APLICACION.

# Combos iniciales de Kael · 10 octubre 2026

Aplicados únicamente en JH. Se aprenden una vez al hablar con el compañero con **15 de afinidad**, o tras una victoria con ese compañero vivo. Aprendizaje permanente: bajar posteriormente la afinidad no borra la técnica. Se respetan disponibilidad y caídos; Theron necesita que Kael ya tenga su Don. Los participantes deben estar vivos, disponibles y con PM suficientes para ejecutarlos.

| Compañero / técnica | PM de Kael / compañero | Efecto |
| --- | --- | --- |
| Sable / Lección de Acero | 8 / 4 | Dos golpes físicos críticos de Sable, seguidos por dos normales de Kael, contra el objetivo elegido. Crítico ×1,5; defensas y evasión vigentes. Se detiene si muere el enemigo. |
| Theron / Acero y Magia | 6 / 8 | Un crítico físico de Kael con 65% de aplicar el estado básico de su Don; después, dos magias básicas de Theron. Respeta inmunidades, anulación y absorción. El coste fijo incluye los hechizos. |
| Elyra / Doble Encantamiento | 0 / 6 o 8 | Una poción o un antídoto (6 PM), o una runa (8 PM), consumida una vez y aplicada hasta dos veces. Objetivo independiente para cada uso; puede repetirse. |
| Wren / Preparados para Todo | 4 / 10 | Prisa para los aliados vivos durante tres acciones propias. No consume inventario. |

Cada técnica consume el turno del iniciador y el próximo turno del compañero. Se puede iniciar desde cualquiera de los dos y repetir con recursos suficientes cuando ambos vuelvan a estar disponibles. No cobra costes parciales si no puede ejecutarse.

Elyra **excluye tónicos y todos los reanimadores** mediante una lista positiva de objetos admitidos. Las runas usan su poder mágico para ambos impactos; aplican su estado con certeza si el objetivo lo admite, aunque sea jefe. Inmunidad a estados, anulación y absorción siguen teniendo prioridad. La runa de Luz conserva su efecto sin añadirle un estado inventado. Las pociones no reaniman.

Se vuelven a calcular los objetivos tras el primer uso: no se selecciona un cadáver, una persona ya curada por completo o alguien que ya no necesite el antídoto. Cancelar antes de aplicar el primer uso no consume objeto, PM ni turno. Después del primer uso, cancelar el segundo termina el combo con el coste completo; el aviso de selección lo explica.

Prisa se descuenta al consumir una acción, después de calcular su demora. No pierde duración durante el lanzamiento propio ni al ceder un turno a un combo. Reaplicarla refresca a tres; no acumula duraciones. Los demás estados mantienen las duraciones y el ciclo existentes (no todos duran tres turnos).

Theron conserva la broma de cien muestras, pero acepta veinte comparaciones completas. Solo se registran cuando los tres ataques llegan a ejecutarse sin truncar la muestra por muerte del enemigo; se comparan PV netos reales, incluida absorción. Una conversación única comenta cuál sumó más y concluye que se complementan. Los datos y el aprendizaje se guardan con la partida.

## Validación

Lint de Ren’Py sin errores. Prueba ejecutada en `/tmp/jh-combos-freemium-20261010`: costes desde ambos iniciadores, turnos cedidos, bloqueos, orden crítico/normal, dos objetivos y objetivo repetido, antídoto doble, exclusiones, cancelación, inmunidad/absorción, tres acciones de Prisa, aprendizaje, veinte muestras, pantallas y guardar/cargar. Resultado: [qa/resultado.json](qa/resultado.json). Selector revisado visualmente: [qa/objetos_elyra.png](qa/objetos_elyra.png). Prueba reproducible: `tools/combos_freemium_20261010/preparar_qa.py` y `qa_combo.rpy`.

También pasa nuevamente la regresión del combo Kael/Mira, triple normal tras el rescate, excepción del troll, secuencia del puente, batería de Karmilla y guardar/cargar: `docs/combo_mira_20261010/qa/resultado.json`.

Estas comprobaciones verifican mecánicas; queda pendiente jugar para valorar su balance. No se han aplicado las propuestas de afinidad por batalla, pérdida por reserva ni combo físico Kael/Dorian. Demos, Destigio y dragón conservan su estado. Respaldo previo: `antes/`.

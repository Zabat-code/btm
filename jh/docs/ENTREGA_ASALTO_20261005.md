# Asalto de Ciudadela — entrega 2026-10-05

Implementado en JH tras la autorización de Gerardo. Aldenbrock y el contenido posterior a la demo no se amplían.

## Recorrido integrado

- Al volver al recorrido de Ciudadela en el día 30 comienza la mañana, suenan campanas y se separa el grupo según sus obligaciones. Wren/Ralf están en la posada de la taberna; Mira/Dorian en refugiados; Elyra en muralla. Sable y Theron permanecen disponibles si están reclutados, vivos y capaces.
- Diez minutos reales de rescate, incluidos diálogos y combates. Pausa y menús detienen el reloj; guardar conserva el restante y cargar reinicia la referencia temporal. Los encuentros aleatorios se producen al desplazarse por flechas. Templo y monasterio son refugios seguros.
- Cuatro guardianes elementales bloquean taberna, muelle, refugiados y Coliseo; la muralla tiene un encuentro más corto. Derrotarlos permite evacuar a sus civiles y recuperar compañeros. Gorrak combate temporalmente junto a Kael y un aliado elegido; otros aliados presentes evacuan. No se recluta ni se mata a Gorrak.
- Al vencer el reloj se interrumpe con limpieza el combate o diálogo en curso. Llega el dragón con Destigio, que después combate en la plaza destruida. Seis secuaces en tres parejas: mientras queda escolta sólo llega la magia ofensiva de área; despejar la pareja permite dos acciones de ataque directo. Derrotar a Destigio o agotar los seis secuaces activa Holy.
- Diálogos distintos para Luz/Sombra y reconocimiento de Sable sólo si lucha. Sombra hace 35% de su daño habitual a Destigio; los ataques de Destigio hacen 150% a Kael con Don Sombra. Son valores iniciales de balance.
- Ysolda aparece, Holy deja la pantalla blanca y Destigio habla. Despertar con Mira rescatada/capaz o Nerea. Kael queda herido; se conservan las consecuencias, se guarda `demo-end` y termina la demo.
- Encargo previo opcional del dragón en el gremio desde el día 12 hasta antes del asalto, combate en el camino exterior y retirada con vida. Su aparición posterior reconoce esa misión si se hizo.

## Archivos y arte

Flujo: `game/46_asalto_ciudadela.rpy`, `game/47_asalto_escenas.rpy`. Registro artístico: [fichas y destinos](arte/ASALTO_20261005.md), [prompts exactos](arte/ASALTO_PROMPTS_FINAL_20261005.json). Ocho PNG versionados: plaza destruida, Destigio con capucha, dragón solo/con jinete y cuatro bestias elementales. Campanadas: `game/audio/sfx/world/campanas_asalto.wav`. La avenida principal ya tiene sus propios fondos de día/noche.

Originales del código conservados en `/home/gerardo/Desktop/btm/backups/ataque-demo-20261005/`. Las pruebas usan guardados aislados en `/tmp/jh-qa-asalto-luz` y `/tmp/jh-qa-asalto-sombra`; no modifican las partidas del usuario.

## Verificación y límites

Ren’Py lint: sin errores; persisten los avisos anteriores de `im.Crop`. QA lógica comprueba roster, muerte frente a caída reanimable, Wren/Ralf, bloqueo y resolución de rescates, consecuencias, Gorrak temporal, protección del jefe, área, vínculo Sombra, seis secuaces y ambas condiciones de victoria. QA visual ejecuta las escenas reales Luz/Mira y Sombra/Nerea, incluida expiración en una batalla. También verifica que la pausa modal no consume tiempo y que el reloj vuelve a contar al continuar; el encargo previo y el combate real del dragón terminan en su retirada con vida. Capturas y resultados: [Luz](qa/asalto-luz/flujo.txt), [Sombra](qa/asalto-sombra/flujo.txt), [pausa](qa/asalto-luz/pausa.txt), [dragón](qa/asalto-luz/dragon.txt).

Los combates del recorrido automático se abrevian con GameShark y no certifican la dificultad. La simulación adicional sin trucos usa niveles 10, 14 y 18, ataques físicos, defensa ante carga y pociones si hacen falta. Los guardianes principales requirieron entre 21 y 45 decisiones de combate; muralla entre 4 y 8. Resultados: [medición CTB](qa/asalto-luz/balance_ctb.json). Cada simulación empieza con recursos completos; no equivale a encadenar todos los rescates ni demuestra dos minutos por combate.

Pendiente de revisión jugando: ajustar dificultad, encuentros y tiempos para que salvar a todos exija buen dominio sin resultar imposible. Gerardo decidirá quién muere y quién queda herido: por ahora cada persona no rescatada se registra como gravemente herida con destino pendiente, sin inventar muertes definitivas.

Para probar en una partida normal: alcanzar el día 30 y volver a la exploración de Ciudadela. El encargo del dragón es opcional y no bloquea el asalto.

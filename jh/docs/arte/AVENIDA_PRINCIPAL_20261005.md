# Avenida principal — ficha de producción

Solicitud: fondo propio para distinguir avenida y plaza. Ciudadela, nodo `avenida_principal`, entre puertas y plaza; conexiones laterales con gremio y taberna. Fuentes: `game/30_ciudadela_nodos.rpy`, `game/36_ciudadela_vidas_y_misiones.rpy` y biblia BG. El músico menciona una fuente: conservar un pequeño punto de agua lateral.

Composición: avenida empedrada longitudinal, edificios de piedra crema, tejados azules, fachadas comerciales y soportales; vegetación y faroles. Perspectiva hacia una apertura lejana a la plaza, sin repetir la composición de la plaza ni su fuente monumental. Primer plano despejado para sprites/UI. Sin personajes pintados ni texto.

Maestro aprobado revisado: `docs/arte/BG_CANONICO_CIUDADELA_PLAZA_DIA.png`. Referencia regional revisada: `game/images/bg/bg_puerta_norte-acuarela-dia-v1.png`. Acabado acuarela/anime, pinceladas amplias, color vivo y formas legibles. Sin banderas, estandartes, emblemas ni heráldica por instrucción de Gerardo; logos no aplicables.

Entrega: dos PNG opacos RGB de 1672×941, día y noche; tarde con el filtro compartido existente. Noche derivada del día conservando la arquitectura, con iluminación pintada de ventanas y faroles. Archivos en `game/images/bg/bg_avenida_principal-acuarela-dia-v1.png` y `game/images/bg/bg_avenida_principal-acuarela-noche-v1.png`. Generación integrada image_gen. Revisados visualmente: estilo, composición longitudinal, arquitectura conservada entre horas, sin personajes ni símbolos. Integración: `game/45_avenida_principal.rpy` asigna un alias propio al nodo sin cambiar la plaza. Lint sin errores; capturas nativas añadidas a la QA de arte existente.

Capturas nativas de mañana/tarde/noche generadas en `docs/arte/produccion_sin_banderas_20261004/bg_avenida_principal-*.png`; día y noche inspeccionados visualmente dentro de Ren'Py. La captura de tarde en esta pantalla de QA comprueba el alias, no el filtro global de navegación. Prompts exactos y referencias: `AVENIDA_PRINCIPAL_PROMPTS_20261005.json`.

La ejecución de regresión general con guardados `/tmp/jh-qa-revision` se detuvo manualmente después de verificar el arte solicitado; no se declara PASS de toda esa ejecución. Las verificaciones concluidas de esta entrega son lint, integridad de PNG y renderizado nativo de las variantes horarias.

# Puente: audio y muestras emocionales

**Entrega vigente:** nueve ilustraciones individuales con 24 diálogos normales ya integradas en JH. Visor: http://127.0.0.1:8765/mapa-borrador/escenas-puente/secuencia.html. Detalles y comprobaciones al final; los apartados anteriores conservan la entrega de prototipos.

**Revisión posterior del autor:** el encuadre grande ya está aplicado a JH y hay una muestra con tres compañeros a la izquierda. Karmilla ahora conserva solo lluvia más suave y una gotera cada 90 segundos en la casa. El detalle y la validación vigentes están en [la entrega de diálogos grandes](../dialogos_grandes_20261010/ENTREGA.md). El resto de este documento conserva la primera entrega y sus evidencias originales.

## Resultado

Visor de revisión: http://127.0.0.1:8765/mapa-borrador/escenas-puente/.

Incluye una página de cómic con cuatro viñetas, una ilustración emocional con dos estados de gesto y transición, comparación del diálogo actual frente al encuadre desde el ombligo con Kael/Mira visibles, ampliación y descarga de imágenes. Se pueden escuchar por separado batalla, corte a silencio, pérdida, huida silenciosa, lluvia y encuentro de Karmilla. El sonido empieza solo al pulsar.

Las tres imágenes nuevas son **prototipos para revisión**. No se registraron como imágenes del juego ni se sustituyeron fondos o sprites. El encuadre grande también se mantiene solo en la copia de prueba. La escala propuesta es 0,82 frente a 0,40 actual; los retratos conservan proporciones y la cabeza completa. Los ejemplos de Mira y Kael hablando se renderizaron con la pantalla `say` y los callbacks reales de JH.

Para las escenas de emoción se propone aprovechar el fondo y dos o tres gestos; las viñetas permiten condensar acción como la distracción y caída del puente. La rentabilidad depende del número de ilustraciones y revisiones necesarias; estas muestras no fijan un presupuesto ni son animación continua.

## Audio aplicado únicamente a JH

El audio normal del lugar ya no regresa al terminar la pelea del troll. `battle_boss.ogg` permanece durante la distracción de Dorian, con volumen menor en el diálogo. El puente al romperse tiene un corte breve; `loss_farewell.ogg` acompaña la desaparición de su mano y la reacción de Mira. Al marcharse empieza el silencio musical, que se conserva durante los cuervos del camino. La lluvia leve entra donde el guion anuncia que empieza a llover. Cuando Karmilla abre la puerta vuelve `inn_home.ogg`; se libera la prioridad de escena al entrar en su casa.

La prioridad resiste sincronización del lugar, temas de interlocutor, fin de batalla y carga de partida. Se limpia en derrota y salidas tempranas. Los efectos de combate permanecen. No se cambian rutas, flags de historia, recompensas ni dificultad. Dorian sigue perdido, sin confirmar su muerte.

Fuente: `game/59_audio_puente_emocional.rpy`, con llamadas puntuales en `00_audio.rpy`, `90_errores.rpy` y `57_eventos_secundarios_v2.rpy`. Nuevo ambiente `game/audio/ambience/amb_lluvia_suave-v1.ogg`: bucle estéreo original de 16 segundos, sin truenos, ruido filtrado y gotas discretas. Generador y semilla en `tools/puente_emocional_20261010/generar_lluvia.py`; metadatos y WAV fuente conservados.

## Comprobaciones

- Lint de JH sin errores: `lint.txt`.
- Recorrido real de `ataque_aldea` en copia aislada: entrenamiento, troll, distracción, caída, duelo, huida, cuervos, puerta de Karmilla e interior. Batallas reales abreviadas mediante HP de prueba; no es una prueba de balance.
- Siete fases comprobadas frente a las líneas del guion; la victoria sobre cuervos mantiene silencio. `qa/resultado.json` y `qa/secuencia-pass.json`.
- Guardado/carga real durante lluvia y silencio; `qa/carga-pass.txt`.
- Victoria y derrota normales recuperan sus temas al terminar la prioridad.
- Tres capturas de diálogo revisadas: `qa/dialogo-actual.png`, `qa/dialogo-grande-mira.png`, `qa/dialogo-grande-kael.png`.
- Visor abierto en una pestaña nueva; cambio de gestos, transición, comparación de tamaños y ampliación comprobados. Reproducción de batalla y lluvia comprobada en el navegador, con música detenida durante lluvia. `node --check` del visor pasa.

Originales de los cuatro archivos tocados conservados en `antes/`. Fichas, referencias y prompts exactos en `FICHAS_Y_PROMPTS.md` y `GENERACIONES.json`; los originales generados permanecen también en `.codex/generated_images`. Las demos y la pestaña/JSON del editor del autor se conservaron. No se reanuda la producción general ni se aplican aún las demás escenas dramáticas.

## Reproducir las muestras

Desde JH: `python3 tools/puente_emocional_20261010/preparar_qa.py`. Ejecutar la copia aislada de `/tmp/jh-ciudadela-interfaz-20261010` con guardadas propias. El archivo `qa/carga-pass.txt` debe apartarse si se desea repetir la prueba de carga desde cero. La herramienta de QA se copia solo al proyecto temporal; nunca está en `game/` de JH.

Exportar exclusivamente este visor: `python3 tools/puente_emocional_20261010/exportar_visor.py`. Reutiliza el servidor local existente; no regenera ni abre el editor de mapas.

## Secuencia individual aprobada e integrada

Orden final: previa con el plan de Dorian → 0 lanzamiento del hacha → 1 embestida contra el árbol → 1.5 recuperación del hacha → 2 persecución → 3 golpe cargado → 4 quiebre y caída de Dorian junto al troll → 4.5 Mira intenta alcanzarlo mientras Kael evita que caiga → 5 duelo, con siluetas y ojos en el Bosque Gris. Cruce de izquierda a derecha y puente largo de piedra. Dorian queda desaparecido. Los momentos avanzan con los diálogos normales; no hay página de cómic ni globos de texto. El cómic anterior se conserva como muestra.

Arte producido con la herramienta integrada de imagegen y referencias canónicas de Kael, Mira, Dorian, su hacha, el troll y los fondos. Nueve PNG de 1672×941 en `game/images/escenas/puente/`. Prompts completos, referencias, salidas seleccionadas y destinos: `SECUENCIA_GENERACIONES.json` y `SECUENCIA_SELECCION.json`. Corrección puntual del sentido del hacha del árbol: `ARBOL_CORRECCION.json`. Originales generados conservados en `.codex/generated_images`; respaldo de scripts y visor en `antes_secuencia/`.

Guion activo: `game/59_secuencia_puente.rpy`, llamado desde `game/90_errores.rpy`. La bandera guardable `dialogo_ilustrado` evita superponer retratos sobre estos personajes pintados y vuelve a desactivarse al terminar. Audio: distracción con batalla, silencio en el quiebre, música de pérdida desde las manos, silencio al huir. Karmilla conserva solo lluvia suave y una gotera cada 90 segundos.

El troll pelea en el Bosque Gris y usa una silueta mayor. Formación de enemigos: centro 320, retaguardia 120, frente 520; héroes en espejo 960/1160/760. La cantidad de participantes determina qué puestos se usan; una baja no recoloca al resto. Los jefes se agrandan dentro de su mitad. La ficha se oculta por completo en el primer encuentro y se muestra desde el segundo, también para jefes. Avistar/analizar no adelanta esa información. Repetidos/refuerzos de una especie cuentan una sola batalla y cargar no suma otra.

Validación final en copia aislada, sin modificar guardadas del autor: lint sin errores; 12 capturas de combate, 21 clics reales sobre objetivos, 24 capturas de los diálogos del guion, secuencia de nueve imágenes, carga real durante la ilustración y durante el primer encuentro, ficha en segundo encuentro, migración de contadores y estado de Dorian/huida correctos. Resultado: `../combate_formacion_20261010/qa/resultado.json`; comprobación de carga de panel en `carga-panel-pass.txt` de esa misma carpeta. Las batallas se abreviaron solo para recorrer el guion; no se validó balance por esta prueba.

Visor con capturas reales de Ren’Py, una línea por avance, miniaturas de los nueve momentos, ampliación del arte y comparación de combates. Exportar con `python3 tools/puente_emocional_20261010/exportar_secuencia.py`. Se comprobaron navegación, salto por miniatura, ampliación, música de batalla, silencio en la caída y música de pérdida en el navegador.

Solo JH; se conservan las demos y la pestaña/JSON del editor. Las otras tres escenas, APK, empaquetado y optimización siguen aplazados hasta revisar el puente. La revisión de Destigio/dragón se detuvo por indicación del autor. La validación pendiente del mecanismo de entrada/agrupación de conversaciones no se da por terminada mediante esta prueba de ilustraciones.

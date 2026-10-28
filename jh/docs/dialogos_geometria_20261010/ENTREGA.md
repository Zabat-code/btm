# Diálogos con centros equidistantes · 10 octubre 2026

El grupo usa una regla reutilizable en `game/59_dialogos_visibles.rpy`. La pantalla virtual de 1280 se divide en dos mitades de 640. Para N personajes de una mitad, el paso es `640 / (N + 1)`: los centros y los márgenes tienen la misma separación. Un personaje queda en 320; dos en 213,33 y 426,67; tres en 160, 320 y 480. Kael solo ocupa el centro derecho, 960.

Los participantes conservan su orden de entrada. Al cambiar el hablante cambia la capa de dibujo, sin intercambiar centros; los oyentes pueden quedar parcialmente tapados. Entrar o salir del grupo redistribuye sus centros. Se conserva el encuadre grande aprobado, las proporciones de niños/enanos y las posiciones explícitas de escenas narrativas. Ante un NPC externo los compañeros siguen del lado de Kael, usando la misma regla para esa mitad.

Las coordenadas fraccionarias se convierten a `absolute` antes de entregarlas a ATL, para que Ren’Py las trate como píxeles. Se reutilizan los diccionarios existentes de la conversación, compatibles con guardar/cargar y rollback. No hay un nuevo estado persistente del reparto.

Visor: http://127.0.0.1:8765/mapa-borrador/escenas-puente/?revision=geometria-1#trio. Los cuatro botones muestran capturas reales del motor. «Ver puntos y mitad» es una guía opcional del visor; no dibuja líneas en el juego. Las capturas anteriores se conservan aparte.

Comprobado en copia temporal: 13 capturas, centros medidos en los rectángulos realmente renderizados, capa del hablante por encima de los demás, grupos de uno/dos/tres, los cuatro hablantes, entrada/salida, guardado y carga reales, Karmilla con Mira/Kael, puesta del puente y niños/enanos. Resultado: `qa/resultado.json` y `qa/carga-pass.txt`. Lint de JH sin errores en `lint.txt`. Revisión visual del visor, cambio de hablante, guías y ampliación.

Prueba reproducible fuera del juego: `tools/puente_emocional_20261010/preparar_qa_geometria.py` y `qa_geometria.rpy`, instalados únicamente en `/tmp/jh-ciudadela-interfaz-20261010`. El preparador archiva las salidas anteriores antes de repetir el guardado/carga. Respaldo previo en `antes`; cambios en `cambios.diff`.

Aplicado solo a JH. Esta revisión no cambia audio, escenas emocionales, arte, mapas ni demos. El editor y la pestaña del autor se conservan.

## Revisión del autor: contención de las siluetas

Gerardo observa que Theron cruza la mitad y pide verificar los límites antes de seguir cambiando la disposición. Confirmado en la captura `qa/trio-theron.png`: los centros cumplen la distribución, pero las siluetas no quedan enteras dentro de su mitad. El PASS anterior comprueba centros, capas y funcionamiento; no comprueba contención horizontal.

Medición de la parte del sprite situada por encima de la caja de diálogo (y < 580), usando los PNG exactos, el espejo aplicado a Dorian y los rectángulos renderizados. Se excluye el margen transparente del archivo; umbral de opacidad 128/255. Evidencia numérica: `verificacion_limites.json`.

| Personaje | Límites horizontales, pantalla de 1280 | Equivalente en una pantalla de 80 | Resultado |
| --- | --- | --- | --- |
| Mira | −40,08 a 372,38 | −2,51 a 23,27 | Se recorta por el borde izquierdo |
| Dorian | 127,30 a 555,34 | 7,96 a 34,71 | Dentro de la mitad izquierda |
| Theron | 269,26 a 681,72 | 16,83 a 42,61 | Cruza la mitad de 640/40 en 41,72 px / 2,61 unidades |
| Kael | 722,20 a 1200,26 | 45,14 a 75,02 | Dentro de la mitad derecha |

Queda pendiente ajustar la regla para que considere el ancho visible de cada personaje y los dos bordes de su área. También queda pendiente comparar dos opciones del hablante: permanecer en su punto y pasar al frente por capa, o trasladarse al punto más a la derecha del grupo. Opinión provisional: conservar el punto facilita seguir a los personajes, pero la elección requiere una prueba posterior del autor. Esta revisión solo verifica y registra: no cambia posiciones, escala, arte ni capas del juego o del visor.

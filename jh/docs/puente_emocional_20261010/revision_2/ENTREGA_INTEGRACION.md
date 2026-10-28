# Puente aprobado e integrado · 10 octubre 2026

Gerardo aprobó las ocho imágenes de acuarela y pidió «agrega los dialogos, aplica y damo por hecho ese tramo». El tramo está activo en JH mediante `game/59_secuencia_puente.rpy`, llamado por `ataque_aldea`.

Orden: previa → 0 hacha y provocación → 1 embestida contra árbol → 2 persecución → 3 golpe cargado → 4 caída → 4.5 intento de rescate → 5 duelo. El hacha rebota, Dorian sigue sin arma y no recoge el hacha; se omite 1.5. Dorian y el troll caen juntos. Dorian queda desaparecido, sin confirmar su muerte.

Los 29 bloques de diálogo usan las voces y caja habituales, sin retratos sobre los personajes pintados. Música de batalla durante la distracción, silencio al quebrarse el puente, música de pérdida durante el rescate y llanto, y silencio musical al huir. Se conserva la lluvia suave y gotera cada 90 segundos en Karmilla.

[Visor actualizado con los textos](http://127.0.0.1:8765/mapa-borrador/escenas-puente/secuencia.html?revision=acuarela-2). Las imágenes originales aprobadas siguen en `arte` y sus copias del escritorio se conservan. `INTEGRACION.json` identifica los ocho archivos activos; `antes_integracion` conserva el guion y visor anteriores.

## Verificación

- Lint de Ren’Py 8.5.3 terminado sin errores: `lint-integracion.txt`.
- Recorrido real de `ataque_aldea` hasta la huida: ocho escenas en orden y 29 capturas con diálogos legibles.
- Guardar/cargar real en la escena del árbol conserva la ilustración, el diálogo y el audio.
- Troll en Bosque Gris, sin ficha en su primera batalla; al terminar, Dorian sale del grupo y queda marcado como perdido, y se libera el modo de diálogo ilustrado.
- Evidencias y script de prueba: `qa_integracion/resultado.json` y `qa_integracion/qa_puente_r2.rpy`. Las batallas se abreviaron únicamente en la copia de prueba; esta comprobación no mide balance.

## Combos existentes

Consulta adicional del autor, sin cambiar su mecánica. `game/15_tecnicas_combinadas.rpy` define siete técnicas duales y cuatro triples. Las duales requieren al menos 40 de afinidad con Kael para cada compañero; suben a nivel 2 con 70 y a nivel 3 con 90 y los arcos de ambos completos. Las triples requieren 75 con cada compañero. Todos los participantes deben estar vivos en la formación activa y el actor de turno debe ser uno de ellos. No requieren un nivel o día concreto.

El botón «Combo» de `game/09_combate.rpy` ejecuta el primero disponible, sin menú de elección. Dorian + Mira tiene «Guardia de Marea»; no existe una triple Kael + Mira + Dorian. No se agregó ni se modificó ningún combo en esta entrega.

Destigio será la siguiente revisión con el autor; no se trabajó en ese combate ni en el dragón, las otras escenas, las demos o el APK.

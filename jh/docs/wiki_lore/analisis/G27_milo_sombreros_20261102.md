# G27 · Milo y la cuenta de sombreros

Fecha: 2 de noviembre de 2026.

## Alcance aplicado

Se amplía el recorrido existente de Milo en `game/59_orfanato_historias.rpy` después de completar `milo_ventana` y volver otro día al orfanato. El jugador puede iniciar una broma pequeña sobre contar sombreros y recordarla en una visita posterior.

La escena no cambia afinidad, reloj, inventario, oro, experiencia, party, misión ni recompensa. Usa `flags` existentes y es idempotente; las guardadas antiguas no necesitan migración porque la ausencia de la marca equivale a no haber visto esta escena.

## Fuentes y límites

- G27 en `propuestas_20261031/15_ideas_galgames_ff9.md`.
- `game/59_orfanato_historias.rpy`: Milo ya cuenta sombreros de paja, tiene el encargo `milo_ventana` y permite quedarse a mirar la calle.
- `docs/wiki_lore/personajes/MILO__Milo.md`: identidad y rutina documentadas en JH.

La redacción añadida es implementación revisable, no una nueva afirmación de canon. No se creó arte, música, ruta, NPC ni sistema general de bromas.

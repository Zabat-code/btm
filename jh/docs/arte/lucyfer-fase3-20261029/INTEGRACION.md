# Lucyfer · tercera fase del combate final

Aprobación del autor (29 octubre 2026): el personaje de la imagen adjunta es **Lucyfer**, tercera fase de Destigio en la batalla final del Continente Olvidado. Esta identidad y grafía sustituyen el nombre visible Lucifer usado antes en esa fase; no se renombra al Destigio de las fases anteriores.

## Integración

- Imagen suministrada por el usuario, instalada sin regenerar, recolorear, recortar ni deformar: `game/images/enemigos/lucyfer-fase3.png`.
- Resolución 1024×1536. La fuente ya contiene alfa real 0–254; se conserva tal cual. Revisados compuesto claro y capturas en motor, sin rectángulo de fondo.
- SHA-256 de fuente y destino: `db179a4665bf89824971d459c87e1ef14fe942f8b4043a5f79ad6cf05fd41ccf`.
- La asignación activa `campana_lucifer` apunta a ese PNG. El alias y el perfil `lucifer_campana` se conservan por compatibilidad; no son el nombre visible.
- Nombre Lucyfer en actor, avisos de IA y traducciones inglesas. Se conserva todo el arte previo y los otros dos nombres de fase.
- Sin cambios a HP/PM/AGI/defensas, inmunidades, música, victorias, desenlace ni reglas de llegada tardía.

## Verificación y límites

Prueba roja comprobó la identificación antigua. Ejecuciones nativas ES/EN posteriores terminaron 0: la etiqueta real recorre sus tres fases; la rama tardía solo construye la tercera y mantiene sus modificadores. Se usó HUD real y se revisaron capturas de las dos rutas. Las victorias 1/2 se sustituyen solo en QA para alcanzar la fase tercera; no se afirma combate integral/balance ni prueba del epílogo. Lint del original terminó 0.

El archivo `69_campana_final.rpy` ya tenía cambios de otra sesión: se preservaron en el original y se separaron del commit de esta integración. No se publica ni se modifica una partida abierta.

Evidencia externa al juego: `/home/gerardo/.hermes/artes/integraciones/lucyfer-fase3-20261029-123019`.

# Grupo sin cerrar la mochila · 11 octubre 2026

Gerardo recuerda la petición de poder retirar y agregar compañeros consecutivamente dentro de la misma mochila.

La pantalla ya usaba `Function`, pero `activar_companero` y `quitar_companero` devuelven booleanos. Ren’Py 8.5.3 (`renpy/common/00action_other.rpy`, clase `Function`) termina la interacción ante cualquier resultado distinto de `None`, incluso `False`. La prueba antigua de ajustes llamaba `renpy.run` e ignoraba su retorno; por eso no detectaba el cierre provocado al pulsar el botón.

Corrección en `game/11_mochila.rpy`: los dos botones usan `cambiar_grupo_mochila`, que ejecuta la operación respetando restricciones y consume el resultado lógico. La misma pantalla y la pestaña Grupo permanecen abiertas. Los llamadores de juego mantienen los booleanos originales; no cambia el límite de dos compañeros más Kael ni las restricciones narrativas.

Verificado en copia aislada con Ren’Py: retirar Mira, reintegrarla, intentar añadir Wren con el grupo lleno, retirar Mira y añadir Wren, todo durante una sola apertura de Grupo. Cinco acciones devuelven `None`, pestaña persistente y resultado final Theron/Wren. Captura y PASS en `qa/resultado.json`; lint sin errores. La primera prueba asumió tres compañeros y falló; corregida la expectativa a `MAX_PARTY_SIZE=2` y repetida satisfactoriamente. Prueba reproducible fuera del juego: `tools/puente_emocional_20261010/qa_mochila_grupo.rpy`.

Solo JH. Demos y partida abierta conservadas; recargar o reiniciar JH para ver la corrección. Respaldo `antes/11_mochila.rpy`.

Pendiente solicitado de Elric: [ELRIC_CARTA_PENDIENTE_20261011.md](../ELRIC_CARTA_PENDIENTE_20261011.md). No se implementa aún.

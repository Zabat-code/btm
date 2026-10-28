# Diálogos grandes y lluvia en casa de Karmilla

Gerardo aprobó aplicar el tamaño del ejemplo y pidió ver tres personas escalonadas a la izquierda. El encuadre está activo en JH: escala 0,82 para adultos, cabeza completa y cuerpo visible hasta el ombligo. Kael queda a la derecha; los tres compañeros se escalonan a la izquierda y el interlocutor actual pasa al frente. Conservamos la proporción menor de niños y enanos y las posiciones específicas indicadas por el guion.

Visor: http://127.0.0.1:8765/mapa-borrador/escenas-puente/#trio. Hay cuatro capturas del grupo, con Mira, Dorian, Theron y Kael hablando, más comparación del tamaño anterior y el aplicado. Son capturas de Ren’Py con las pantallas, sprites, expresiones y callbacks reales; los diálogos de ejemplo no se añaden a la historia.

La petición posterior cambia el encuentro y la estancia en casa de Karmilla: solo lluvia, sin tema de refugio ni truenos. El volumen baja de 0,30 a 0,14 en el camino y de 0,16 a 0,10 en la casa. La prioridad de lluvia continúa durante la cena y el descanso; termina antes de la irrupción de los cuervos. Una gota amortiguada suena cada 90 segundos dentro de la casa, en un canal propio para acompañar la lluvia sin cortar sonidos de interfaz. Al terminar la estancia se cancela. La gota es síntesis original reproducible, registrada en `gotera.json` y `tools/puente_emocional_20261010/generar_gotera.py`.

El visor también reproduce la lluvia a los niveles menores y programa la gota cada 90 segundos en la muestra de Karmilla. «Escuchar una gota» permite revisar ese sonido inmediatamente.

## Comprobaciones

- Lint de JH sin errores: `lint.txt`.
- Recorrido real de `ataque_aldea` hasta la casa: batalla/distracción, caída, duelo, huida, lluvia y Karmilla; prioridad musical comprobada frente a diálogos y sincronización del lugar. Batallas abreviadas con HP de prueba, sin evaluar balance.
- Guardado y carga reales en la casa conservan solo lluvia y habilitan la gotera: `qa/carga-pass.txt`.
- Primer intervalo real de la gotera: **90,006 segundos**. `qa/gotera-eventos.json`.
- Nueve capturas revisadas: dúo, cuatro interlocutores del trío, Karmilla con Mira/Kael, niño y enano. Cambio de escena limpia el reparto.
- Visor revisado en el navegador: las cuatro selecciones del grupo, lluvia del camino y de la casa, reproducción de la gota y música detenida. JavaScript válido mediante `node --check`.

Validación consolidada: `VALIDACION.json`. El recorrido y el audio están en `qa/audio-y-recorrido-pass.json`; las capturas finales se volvieron a renderizar después de orientar los compañeros hacia Kael. Respaldos exactos de los archivos tocados en `antes/`; cambios propios en `cambios.diff`.

Solo JH y su visor. Se conservan las demos, los sprites originales, el editor del autor y la pausa de producción general. El cómic y la ilustración emocional continúan como prototipos.

## Reproducción

`python3 tools/puente_emocional_20261010/preparar_qa_dialogos.py` instala las pruebas únicamente en `/tmp/jh-ciudadela-interfaz-20261010`. Ejecutar esa copia con `/tmp/jh-dialogos-grandes-20261010-saves`. Para repetir desde cero la medida de 90 segundos y la carga, apartar sus dos archivos de evidencia; la prueba reutiliza esas medidas cuando solo se modifica la colocación. Exportación: `python3 tools/puente_emocional_20261010/exportar_visor.py`.

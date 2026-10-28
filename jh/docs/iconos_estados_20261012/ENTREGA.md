# Iconos de buffs y debuffs · 12 octubre 2026

Implementado en JH por petición de Gerardo: un icono por cada estado, a los pies de cada aliado y enemigo; sin nombres, números, duración, contadores ni tooltips en batalla. 38 iconos originales transparentes, con contorno dorado para beneficios y rosa para perjuicios; el motivo central distingue cada estado.

Se distribuyen en filas centradas de tres, 26 px por icono. En enemigos de fila posterior acompañan su posición elevada. Se ocultan conjuntamente durante rituales, efectos mágicos, ataques, reacciones y destello del triple del puente, y vuelven al terminar. Caídos no muestran iconos. Se consulta el estado real del combatiente, sin guardar una copia: al expirar, limpiarse o disiparse desaparece el icono.

La capa sustituye las animaciones ambientales genéricas que antes representaban solo un estado predominante. Las animaciones de impacto/casteo se conservan. No cambia hechizos, costes, duración, probabilidades, daño, combos ni guardados.

## Archivos

- Código: `/home/gerardo/Desktop/btm/jh/game/76_iconos_estados.rpy`.
- 38 PNG y manifiesto: `/home/gerardo/Desktop/btm/jh/game/images/estados_iconos_20261012/`.
- Catálogo: [CATALOGO.png](CATALOGO.png). Sus nombres son solo una leyenda de revisión, no aparecen en batalla.
- Captura nativa: [BATALLA.png](BATALLA.png); ocultación: [ANIMACION_OCULTOS.png](ANIMACION_OCULTOS.png).
- Registro: AGENTS.md. Respaldo previo en `antes/`; la capa original de rituales se conserva intacta.

## Verificación

PASS en motor Ren’Py aislado: cobertura exacta de los 38 estados registrados; seis iconos simultáneos por combatiente; aliados/enemigos; retirada de un estado; lista vacía; caídos; ocultación y retorno durante ritual, ataque y reacción. Capturas nativas revisadas visualmente: iconos visibles a los pies y ausentes al activar la animación. Lint sin incidencias. Resultados en `RESULTADO.json`, `motor.log`, `lint.log`; harness `qa.rpy.txt`. Un solo proceso de motor, prioridad baja nice15/ionice3, sin tocar partidas del autor. Instancia: `/tmp/jh-iconos-qa-20261012`.

Reproducir: ejecutar `python3 preparar_qa.py` desde cualquier carpeta; luego `RENPY_PATH_TO_SAVES=/tmp/jh-iconos-qa-20261012/saves SDL_AUDIODRIVER=dummy nice -n 15 ionice -c 3 xvfb-run -a /home/gerardo/renpy-8.5.3-sdk/renpy.sh /tmp/jh-iconos-qa-20261012`.

Pendiente de revisión artística del autor: tamaño y reconocimiento de motivos en su pantalla. Las fusiones visuales de combos siguen siendo el siguiente trabajo; no se implementaron por esta petición de iconos. Los futuros estados nuevos necesitarán su propio recurso. No se cerraron terminales del usuario.

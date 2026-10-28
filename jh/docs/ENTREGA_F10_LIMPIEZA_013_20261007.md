# Entrega v0.1.3 · F10, limpieza y demos Windows/Linux

## Resultado

JH conserva los arreglos de v0.1.2 y reúne las herramientas del proyecto en F10: Battle Lab, GameShark, pruebas de expresiones y simulador de arte. Los menús de conversación ya no ofrecen pruebas de expresiones. El Coliseo ofrece los combates normales de Gorrak, su revancha y Sable, con progreso, recompensas y reclutamiento.

El simulador permite buscar todos los archivos de imagen y audio, elegir fondo, colocar dos personajes, cambiar expresiones, posición, escala y orientación y escuchar/detener audio. Battle Lab permite ensayar enemigos y duelos de Gorrak/Sable. Al regresar de Battle Lab o pruebas de expresiones se restauran los datos del juego y el estado del azar; GameShark conserva sus cambios deliberados en la partida.

## Demos

Las demos excluyen físicamente los scripts de Battle Lab, GameShark, el centro F10, el simulador, las pruebas de expresiones/duelos y los scripts QA. La configuración distribuida desactiva desarrollo. Los valores de trucos necesarios para compatibilidad permanecen apagados y se restablecen al cargar partidas de desarrollo.

Windows: `/home/gerardo/Desktop/Braviestale-Windows/Braviestale-demo-20261007-v013-win.zip`.
Linux x86_64: `/home/gerardo/Desktop/Braviestale-Linux/Braviestale-demo-20261007-v013-linux64.tar.bz2`. Extraer la carpeta y ejecutar `Braviestale.sh`.

## Limpieza conservadora

154 archivos, 198,8 MiB, trasladados a `/home/gerardo/Desktop/btm/backups/limpieza-jh-20261007-v013/`. Incluye 41 recursos/notas antiguos (85,7 MiB) y 113 capturas/informes QA. Se consolidaron declaraciones duplicadas de fondos y se actualizaron referencias de galerías para conservar los fondos vigentes.

No se encontraron Excel, Word o PDF que retirar. La documentación útil, el contenido de la campaña futura y los maestros aprobados de Mira/Kael permanecen en JH. Las referencias de diseño y documentos se excluyen del empaquetado.

El manifiesto del respaldo registra las rutas originales, destino, tamaño y SHA-256. Se verificó cada copia. No se borraron definitivamente los archivos.

## Verificación

Lint de Ren’Py y comprobación de espacios de Git sin errores de código. En copia aislada de JH se verificaron el centro F10, la previsualización de dos personajes, listas de recursos y audio, ejecución real de expresiones de Theron y entrada/salida de Battle Lab, ausencia de pruebas en el menú normal del Coliseo y restauración de oro/inventario/flags al salir de una prueba.

La comprobación automatizada del juego empaquetado recorre los dos combates de Gorrak y el reclutamiento de Sable mediante el flujo real de la historia. Solo el arnés temporal de pruebas simplifica HP/ataque y automatiza los clics; las demos entregadas no incluyen ese arnés. También comprueba F10 ausente, trucos apagados al cargar y el disparador del asalto/Destigio en el día 30. Esto comprueba funcionamiento, no equilibrio de dificultad.

Las pruebas se ejecutan en copias extraídas en `/tmp`, con partidas temporales. Los guardados de JH no se utilizan.

Capturas y resultados reproducibles de esta entrega: `docs/verificacion_v013/`. Los resultados Windows corresponden al contenido del paquete ejecutado con el SDK Ren’Py 8.5.3 en Linux; no equivalen a ejecutar el `.exe` en Windows.

## Paquetes finales verificados

Windows: 731.913.656 bytes (698,0 MiB). SHA-256: `33ec24f0bf4aa9172aa71744183b2848ef7e105d53c1c190f924721179890e56`.

Linux x86_64: 724.079.988 bytes (690,5 MiB). SHA-256: `4dc32ea39ef3a5174c6c762c4eaf162454d443652ea8eb2f0cc6fd64e683d8fc`.

ZIP comprobado por CRC y TAR completamente extraído, con permisos del lanzador conservados. Ambas distribuciones contienen 597 entradas de juego y excluyen las herramientas y scripts QA.

La demo Linux pasó el arranque con su propio motor incluido (`Braviestale.sh --savedir <temporal>`) en pantalla virtual, seguido de Gorrak, revancha y reclutamiento de Sable; todas las expresiones verificadas, sin F10, con trucos apagados y disparador de Destigio en el día 30. Resultado: `docs/verificacion_v013/linux-nativo-pass.json`.

El ejecutable Windows está incluido; el contenido de ese paquete pasó las mismas pruebas con el SDK en Linux. Sigue pendiente una prueba del `.exe` directamente en Windows.

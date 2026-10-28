# Demo Windows para segundo tester

Entrega vigente: [demo 0.1.2 y comprobaciones](ENTREGA_TESTERS_012_20261007.md). El paquete descrito a continuación se conserva como entrega histórica.

Entrega: `/home/gerardo/Desktop/Braviestale-Windows/Braviestale-demo-20261007-win.zip`.

Uso: extraer todo el ZIP en una carpeta y abrir `Braviestale.exe`. Incluye motor Ren’Py 8.5.3 y Python para Windows x86_64; no requiere instalar Ren’Py ni abrir el proyecto. Mantener las carpetas game, lib y renpy junto al ejecutable. Tamaño: 836537918 bytes (aproximadamente798 MiB).

La clasificación de distribución en game/options.rpy archiva los recursos en game/jh.rpa: scripts compilados, módulo de datos de enemigos, catálogos, imágenes, audio y fuentes. Excluye carpetas de documentación/herramientas, Markdown, Excel, respaldos, partidas y pruebas automáticas. GameShark conserva los defaults que usa el juego, pero su panel y F10 están deshabilitados en distribución mediante config.developer.

SHA256: `cbf6a1fdff88d7c61a668ff98e3f302cb41b9cac0c7a7894080cafebdb6cd958`.

Comprobaciones: integridad CRC del ZIP; ejecutable y motor Windows presentes; 640 recursos archivados, 110 scripts de juego; ausencia de material excluido. Extracción limpia en /tmp y arranque con motor Linux del mismo SDK: recursos accesibles desde RPA, JSON cargados, menú y orfanato renderizados, Theron con martillo, Sable actual, día30 activa asalto y Destigio presente. Hook de comprobación añadido solo a la extracción temporal, nunca al ZIP. Ren’Py lint y git diff --check aprobados. Capturas /tmp/jh-paquete-menu.png y /tmp/jh-paquete-orfanato.png inspeccionadas.

Límite: el EXE no se ejecutó nativamente en Windows; este equipo es Linux y no dispone de Wine. El tester debe comprobar esa ejecución y su hardware.

Recompilar:

```sh
/home/gerardo/renpy-8.5.3-sdk/renpy.sh /home/gerardo/renpy-8.5.3-sdk/launcher distribute /home/gerardo/Desktop/btm/jh --package win --no-update --destination /home/gerardo/Desktop/Braviestale-Windows
```

# Ajustes de botica, Dones y combate — 13 octubre 2026

Aplicados en JH para el playtest manual del autor. La dificultad global y las reglas de encuentros se mantienen como estaban. No se reconstruyeron ni publicaron demos.

## Objetos de botica

- **Dupoción**: solo está a la venta en las boticarias. Cuesta el doble que la poción de la tienda (40 monedas en Nessa; 36 en Miranda, cuyos precios base son distintos) y restaura el doble de HP que una poción, hasta el máximo. Su precio se calcula como exactamente el doble del precio vigente de la poción, también después del descuento por carisma. Puede usarse desde Mochila o durante la batalla en un aliado vivo; no reanima. La mochila muestra el botón Usar.
- **Runa de Ataque Doble**: cuesta 70 monedas y duplica ataque físico y mágico durante tres turnos del objetivo.
- **Runa de Defensa Doble**: cuesta 70 monedas y duplica defensa física y mágica durante tres turnos del objetivo.
- **Runa de Velocidad Doble**: cuesta 70 monedas y duplica la agilidad efectiva durante tres turnos del objetivo.
- Las runas nuevas se compran en las boticarias y se usan en batalla. Cada objeto respeta el máximo existente de diez unidades.

## Bonos de Don de Kael

- Fuego: +5 puntos porcentuales de probabilidad de crítico.
- Luz: +5% ataque mágico.
- Sombra: +5% ataque físico.
- Agua: +5% defensa mágica.
- Tierra: +5% defensa física.
- Aire: +5% suerte, carisma y percepción.

El diario anota el bono al recibir el Don. Los porcentajes se redondean al entero más cercano en estadísticas de combate.

## Otros ajustes

- Sable **aliada** obtiene +15 puntos porcentuales de probabilidad de crítico. Su versión rival conserva los ajustes anteriores del duelo (+40% de crítico y +4 de agilidad).
- Destigio del asalto pierde 2 puntos de ataque físico, 2 puntos de agilidad y su ataque mágico queda en 25 (antes 32; la petición de bajarlo a 25 sustituye el ajuste intermedio de −2).
- Destigio pierde 20% de su vida máxima y 20 puntos porcentuales de su probabilidad de crítico, sin bajar de cero. Su configuración previa no le asignaba probabilidad de crítico, así que esa reducción queda como salvaguarda y el valor actual se mantiene en 0%.
- No se modificaron enemigos aleatorios, encuentros, escoltas ni el modo de dificultad.

## Validación y pendiente

El lint de Ren'Py 8.5.3 completó sin errores. Reporta avisos ya existentes de prioridades de init fuera del rango recomendado en `86_companeros_caidos_visibilidad.rpy` y `87_pruebas_dones_independientes.rpy`, además de usos obsoletos de `im.Crop` en `84_poses_armas_escala.rpy`.

El lint valida carga y sintaxis, no equilibrio. El autor jugará manualmente el 14 de octubre de 2026; falta observar si la elección de Don, los nuevos objetos, Sable y el asalto a Ciudadela producen una dificultad justa en juego real. Las simulaciones previas no incluían estos últimos cambios.

## Lectura de la telemetría previa de Destigio

En la ronda anterior, antes de los ajustes recientes de objetos/Dones y del recorte final de vida/ataque, el bot perdió 1,122 combates contra Destigio. En esas derrotas, Destigio realizó una mediana de 29 acciones propias (promedio 29.7; rango 14–55), y el combate duró una mediana de 117 acciones totales (promedio 120.2). El grupo completo llegó a caer en las derrotas; Destigio causó 886 de daño directo al grupo en promedio y 2.66 KOs por derrota. El conteo es de acciones CTB del jefe, no rondas simultáneas.

Su ataque anunciado golpea a todo el grupo cada cuarta acción propia. Los registros confirman que la presión acumulada pudo barrer al equipo aunque Destigio tuviera 0% de crítico; no demuestran que un único impacto eliminara al grupo. Esta estimación viene de la telemetría anterior y debe contrastarse con la partida manual.

## Manual, guía y diálogos

El manual de juego, el repaso de suministros de Miranda, las conversaciones de las boticarias y la guía de objetos explican que la Dupoción cura el doble, cuesta exactamente el doble de la poción de esa tienda, se vende en boticarias y no reanima. El juego registra esta explicación en el Diario; también se habilitó su botón Usar desde Mochila.

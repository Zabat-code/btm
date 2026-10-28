# Variantes de equipo de combate · JH

Diez sprites nuevos: Kael y Sable con lanza, maza, hacha, arco y mano limpia. La espada conserva los sprites originales. Los archivos están en `game/images/sprites/combate/armas/`, PNG RGBA 1024 × 1536, generados mediante la herramienta integrada de imagen y revisados con los diseños de combate existentes y los maestros de Kael/Mira. Los prompts exactos y referencias están junto a esta entrega y en FICHAS.md.

A mano limpia, Kael usa guantes de cuero cerrados y Sable guanteletes de acero articulados. Se conservan identidad, vestuario, silueta y acabado de los recursos originales. El arco de Sable se corrigió para evitar el corte superior; se conserva la variante descartada en esta documentación, fuera de los recursos del juego.

`game/59_sprites_armas.rpy` selecciona por arma del combatiente; Kael y Sable pueden llevar armas diferentes a la vez. Esta tanda es de poses base: las cinco categorías nuevas mantienen su pose base durante ataque, defensa y daño para no mostrar una espada incorrecta. La espada mantiene las poses de ataque, defensa y daño anteriores. Los movimientos de reacción al impacto siguen activos. No se han creado poses de acción adicionales para las armas nuevas.

El duelo narrativo de Sable mantiene su espada prestada. No cambian estadísticas, equipo, misiones, mapas ni la huida de Karmilla. Las demos Windows/Linux no fueron modificadas ni reconstruidas. Los archivos nuevos son visibles en F10 > Simulador de arte > Personajes; filtrar por `combate/armas`.

Verificación aislada en RenPy: ambos personajes, seis categorías, cuatro estados, alias hacha, guardia, carga real de imágenes y render dentro de los límites de combate; duelo de Sable, otros compañeros y equipo sin cambios. Resultado y capturas adjuntos. La prueba no modifica partidas del proyecto. La prueba de arte antigua ahora especifica espada para verificar sus poses originales.

# Elyra con la guardia en la llegada · 11 octubre 2026

Gerardo señala que Elyra está trabajando con los guardias y debe aparecer de su lado: cerca de la línea central, dentro de la mitad izquierda; guardia en el extremo izquierdo y Kael a la derecha.

Aplicado únicamente a `capitulo_ciudadela` en `game/90_errores.rpy`, mediante la puesta explícita ya soportada por el sistema reutilizable. Posiciones calculadas por el ancho del perfil: guardia comienza a x=12; Elyra termina a x=628, doce píxeles antes de la mitad de 640; Kael conserva centro x=960. Hablar cambia la capa sin intercambiar posiciones. Al terminar se limpia el reparto y la puesta para no trasladarlos a otras conversaciones. No cambia la afiliación ni el reclutamiento de Elyra.

Comprobación en copia aislada `/tmp/jh-entrada-lados-20261011`: siete diálogos reales capturados, límites y centros medidos durante todas las intervenciones, puesta liberada al salir, ubicación/flag de llegada conservados; PASS en `qa/resultado.json`. Lint sin errores. Prueba reproducible `tools/puente_emocional_20261010/qa_entrada_ciudadela_lados.rpy`, fuera de game activo. Respaldo en `antes/90_errores.rpy`.

Solo JH, sin reconstruir demos. La partida abierta debe recargarse o reiniciarse para usar el script actualizado.

# Cuerpo continuo detrás del diálogo · 11 octubre 2026

Gerardo señala el corte visible en Bram/Kael al elegir un arma y durante la entrada. El tamaño aprobado debe mantenerse, con el cuerpo continuando detrás de la caja de texto y fuera de pantalla.

Corrección en `game/59_dialogos_visibles.rpy`: la silueta superior sigue determinando escala, ancho y contención de cada mitad. El perfil conserva ahora la altura completa del recurso; no termina a la altura de la caja. Los PNG, rostros, centros, capas y animación horizontal se conservan. Al ocultarse `say` para mostrar opciones, el cuerpo llega al borde inferior en vez de dejar suelo visible bajo un corte recto.

Verificación aislada en `/tmp/jh-dialogos-borde-20261011`: lint sin errores, captura durante entrada (sin caja), diálogo Bram/Kael, menú real de armas (sin caja), guardar/cargar y grupo Mira/Dorian/Theron con Kael. Cinco capturas y límites renderizados en `qa/resultado.json`, PASS. Sus bordes inferiores quedan a y=1269,52 en lienzo de 720 px; el texto se superpone correctamente. Prueba reproducible en `tools/puente_emocional_20261010/qa_borde_inferior.rpy`, fuera del juego activo.

La primera versión del controlador de QA repitió la carga; corregido exclusivamente en esa prueba y repetida con éxito. No fue un fallo del flujo de juego.

Solo JH, sin reconstruir demos ni intervenir en la partida abierta. Para verlo en una sesión ya abierta, reiniciar o recargar el juego. Respaldo anterior en `antes/59_dialogos_visibles.rpy`.

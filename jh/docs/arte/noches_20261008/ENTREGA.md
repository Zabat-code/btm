# Noches de todos los escenarios de JH · 8 octubre 2026

Completadas 41 variantes nocturnas activas, con el fondo de día de cada lugar como referencia y el acabado acuarela aprobado. Se conservan 17 noches anteriores. Los 92 nodos usan 62 fondos únicos cubiertos; los tres fondos del barco también tienen día/noche. Las siete vistas subterráneas cerradas mantienen su iluminación propia por la mañana, tarde y noche. La entrada exterior de la mina sí cambia a noche.

El reloj selecciona el fondo en `game/89_fondos_horarios.rpy`. `game/35_ajustes_sin_arte.rpy` evita añadir un segundo tinte a las noches pintadas y omite también el filtro de tarde en los interiores constantes. La condición de cena de la casa de Karmilla se conserva. Los recursos están disponibles en F10.

## Revisión local

[Abrir galería de todos los escenarios](http://127.0.0.1:8765/mapa-borrador/?galeria=noches). El selector Luz permite comparar día/noche sin cambiar de lugar. Los interiores cerrados indican «Interior · luz constante».

## Archivos y trazabilidad

- PNG seleccionados: `game/images/bg/*-noche-v1.png`; rutas exactas, hashes y resoluciones en [MANIFIESTO_FINAL.json](MANIFIESTO_FINAL.json).
- [FICHAS_Y_PROMPTS.json](FICHAS_Y_PROMPTS.json): descripciones, referencias adjuntas, prompts completos y revisión visual individual. Modo usado: herramienta integrada `image_gen`.
- [VARIANTES_HORARIAS.json](VARIANTES_HORARIAS.json): selección de los 65 escenarios, incluidos originales y constantes.
- [CONSERVACION_ORIGINALES.json](CONSERVACION_ORIGINALES.json): hashes de 93 imágenes originales, comprobadas sin cambios.

Antes de la aclaración sobre las minas se creó una variante de la cueva natural. Se conserva como arte opcional accesible en F10; el reloj usa siempre el original. Los otros seis interiores constantes no necesitan PNG nocturnos adicionales.

## Comprobaciones

- Lint de Ren’Py 8.5.3 sin errores: [lint-renpy.txt](lint-renpy.txt).
- Prueba aislada en el motor: los 65 fondos seleccionan el archivo correcto por la mañana, tarde, noche y vuelta a mañana; se verifica la condición de Karmilla, carga de archivos y disponibilidad en F10. Resultado: [NOCHES_RESULTADO.txt](NOCHES_RESULTADO.txt); prueba reproducible: [prueba_noches.rpy.txt](prueba_noches.rpy.txt).
- Las capturas de la mina en mañana/tarde/noche son idénticas píxel a píxel. Escuela, montaña y barco se revisaron también al tamaño del juego.
- PNG opacos, proporciones conservadas y hashes originales verificados mediante [verificar_entrega.py](verificar_entrega.py).

Solo JH. Las demos Windows/Linux no se reconstruyen. El barco sigue siendo arte para la continuación; esta entrega no añade viajes ni escenas del capítulo siguiente.

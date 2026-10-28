# Demo corregida 0.1.1

Entrega: `/home/gerardo/Desktop/Braviestale-Windows/Braviestale-demo-20261007-corregida-win.zip`. Extraer todo el ZIP y abrir `Braviestale.exe`. Se conserva el paquete anterior para referencia; enviar a los testers el que dice `corregida`.

Cambios solicitados por Gerardo:

- Menús de guardar, cargar, opciones, historial, ayuda y volver en español. Traducción oficial de los mensajes comunes del motor incluida; español predeterminado.
- Ayuda con instrucciones de diálogo, decisiones, mapa, combate, guardado y controles.
- Retirado Battle Lab del menú: su script de desarrollo estaba excluido de la distribución y el acceso provocaba un error.
- Pantalla inicial de nombre con botón Continuar, confirmación con Enter, límite de 24 caracteres y nombre Kael si queda vacío.
- 79 líneas de diálogo, narración y texto visible ahora usan el nombre elegido. Actualizados también las presentaciones del protagonista, la pregunta del examen, el título de atributos y la referencia del diario de Silvan. Sargento Kael conserva su nombre: es otro personaje.

Verificación: Ren’Py lint y git diff --check; prueba gráfica automatizada de la acción del botón Continuar con Lucía, interpolación del nombre y confirmación de salida en español. Capturas de entrada, ayuda y diálogo revisadas. Integridad CRC del ZIP y presencia del ejecutable y archivo de recursos comprobadas. La prueba gráfica se realizó con el motor Linux del SDK 8.5.3; el EXE no se ejecutó nativamente en Windows.

La prueba `game/99_qa_interfaz_demo.rpy` solo se activa con `BTM_UI_QA=1` y se excluye del paquete por la clasificación existente de scripts QA.

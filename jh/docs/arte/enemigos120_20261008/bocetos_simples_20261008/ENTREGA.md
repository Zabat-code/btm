# Bocetos sencillos iniciales

8 octubre 2026 · Solo JH

32 dibujos de aldea y Ciudadela integrados selectivamente en el bestiario. Incluyen bosque, gremio, Coliseo y asalto. Los originales y los sprites se conservaron: comprobación SHA-256 de los 156 archivos anteriores en `CONSERVACION_ANTES.json`.

Integración: `game/89_bocetos_iniciales.rpy`, `game/data/bocetos_iniciales.json` y tres líneas de selección en `game/13_diario_campo.rpy`. Los enemigos de regiones posteriores conservan su presentación previa. Se mantiene el requisito de descubrir al enemigo antes de mostrar su dibujo. El catálogo de combate sigue con sus 49 entradas actuales; no se activaron enemigos futuros por esta entrega.

RenPy lint terminó sin errores. La prueba aislada confirmó carga de los 32 PNG, los nueve alias, ocultación de desconocidos y conservación de la presentación posterior; resultados en `QA_PNG_RENPY.json`. La comprobación de cargar la partida sintética anterior al catálogo quedó pendiente: el proceso se detuvo sin confirmar la reanudación. No se presenta como una prueba aprobada; detalle en `QA_GUARDADA_PENDIENTE.md`.

Visor: http://127.0.0.1:8765/mapa-borrador/enemigos/simples/

Fichas y prompts: `FICHAS_Y_PROMPTS.json`. La escena de la cámara no se ha añadido. Las demos no se reconstruyeron. La producción general de los 120 enemigos queda pausada por petición del autor, que ahora prioriza la continuación jugable.

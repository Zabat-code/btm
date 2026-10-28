# Rituales elementales · JH · 11 octubre 2026

Gerardo autorizó aplicar a JH los diseños aceptados de wiki visual test: «okay creo que aplica eso al jugeo, y todo lo que hemos trabajdo», seguido de «jh». Supera la prohibición anterior de integrar las muestras. No se reconstruyeron las demos.

## Implementación

- Ocho personajes: concentración y liberación con armas; Kael conserva las correcciones finales v7; Wren, Sable y Ysolda conservan las revisiones aceptadas. Sable usa preparación física, sin Don. Ysolda se arrodilla sin cetro en la muestra del laboratorio; no se cambia su condición narrativa ni se la incorpora al grupo jugable.
- Poses para armas canónicas. Con otras armas se conserva el sprite equipado; esas variantes necesitan sus propios dibujos de manos para tener el mismo gesto completo.
- Materiales originales: piedras, agua, hojas y ramas; fuego, partículas de luz y estados animados de quemadura, congelación, humo y escarcha. Estados positivos/negativos conservan su mecánica existente.
- Seis espíritus: salamandra, pez dragón, tortuga, búho, cervatillo y Sombra negra con contornos blancos y ojos amarillos.
- Cinco diarios locales: Aldenbrock/Fuego, Ballenar/Agua, Rovena/Tierra, Lumensia/Aire, Extenia/Luz. Tocar el diario abre la prueba en el mundo primordial. La prueba del Don propio conserva nivel 50; no se modifica la progresión existente.
- Sombra interior conserva duelo solo del protagonista. Fondos por tercios de vida: Bosque Gris → cuevas → Continente Olvidado. Un golpe que salte un tercio puede saltar ese fondo; no se impusieron barreras de daño nuevas.
- Don elemental se desbloquea con la victoria correspondiente; invoca al espíritu, cambia temporalmente el fondo y vuelve al escenario anterior. Sombra avanza, emerge detrás del rival y ataca con espada.
- Bendición única de +2: fuerza/Dorian, agilidad/Elyra, sabiduría/Wren, inteligencia/Mira/Theron/protagonista. Se mantienen las técnicas anteriores. Guardados con victorias previas reciben el bono una vez al cargar o preparar un combate.
- Balance provisional: invocación 35 PM, poder 65, multiplicador 2.4, área; muerte inmediata Sombra 70% solamente en enemigos comunes sin resistencia/inmunidad/absorción. Jefes conservan daño normal.
- Ritmos seleccionables en combate: completa 2.8 s, rápida 1 s, instantánea. F10 → Battle Lab incluye muestras de personajes/invocaciones y combates con espíritus.

## Archivos y revisión

Código principal: game/73_rituales_elementales.rpy; conexiones mínimas en 09_combate, 24_prueba_don_prota, 26_templos_elementales y 98_battle_lab. Originales previos a esta integración en antes/. Los cambios preexistentes del autor se conservaron.

Arte original sin modificación de píxeles: game/images/rituales_20261011/. Recortes de transparencias y atlas se aplican solo al dibujar. Referencias/fichas/prompts originales en Desktop/wiki visual test/espiritus y magias-v2. Ocho fondos copiados también a Desktop/Espíritus Braviestale/Fondos.

QA aislado en /tmp/jh-rituales-qa, sin alterar partidas del autor. Capturas nativas de ocho personajes y seis invocaciones en qa/. Lint sin incidencias. Probada también la etiqueta real de la batalla de Fuego hasta victoria y recompensa; guardado y carga nativos con bendición persistente. Revisar qa/resultado.json y qa/runtime.txt para comprobaciones reales. El balance de campaña y una revisión artística de todas las velocidades siguen requiriendo playtest del autor.

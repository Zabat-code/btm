# Combate magia y armas

La dirección aprobada amplía las decisiones de cada turno mediante daño, área, apoyo, control, análisis y sinergias. Un Don por personaje y especialidades propias evitan copiar las mismas magias en todo el grupo.

| Don | Dirección |
| --- | --- |
| Luz | Curación, protección, electricidad y tiempo; Kael usa relámpagos y recibe Holy como magia especial tras su prueba de Luz; Fénix conserva su exclusividad anterior. |
| Sombra | Ilusiones, confusión, drenaje, gravedad, toxinas y debilitamiento. |
| Fuego | Ataque, explosiones, láseres y combinación física y mágica. |
| Tierra | Defensa, roca, arena, terremoto y ralentización. |
| Agua | Agua e hielo, estados y curación menor que Luz; Kael mantiene perfil híbrido. |
| Aire | Agilidad, rapidez y control; curación inferior a Agua. |

La progresión puede alternar magia individual, área, mayor potencia y mayor coste. Es una adaptación propia de la idea del autor, no una importación literal de FF IV PSP. Kael no recibe las definitivas de sus compañeros. El canon aclarado establece Holy como recompensa especial de Kael/Luz y aprendizaje por nivel mucho más adelante para Wren; el nivel exacto canónico no está fijado; el código usa 56 provisional. Fénix es de historia. Mira amplía sus ramas tras curar a su madre. Sable conserva requisitos de familia de armas.

## Implementación al 12 de octubre

El catálogo editable está en JH `game/data/repertorio_20261011.json`, con CSV de revisión. Los estados habituales duran tres acciones afectadas; sueño y congelación dos, aturdimiento una. Prisa se cuenta en acciones propias. Reaplicar no acumula duraciones. Los jefes no aceptan Condena y recuperan resistencia frente a control consecutivo.

Ceguera afecta acierto; frío, pesado y desorientación ralentizan. Coraza protege de ambos daños, Bendición potencia magia y curación, Santuario reduce magia, Claridad bloquea confusión y Foco potencia el siguiente hechizo y se consume. Cubrir intercepta la mitad del daño directo, no el veneno. Disipar elimina todos los estados positivos y negativos sin límite e interrumpe la preparación marcada como rep_carga. Proteger reduce a la mitad el daño recibido y no duplica la reducción al coexistir con Defender; el caso especial conserva la regla acordada 50→30. [Implementación y límites](magia-acuerdos.md).

No hay una rueda general de multiplicadores por elemento: importan los estados, la anulación y la absorción. La vulnerabilidad de criaturas rocosas a magia y mazas es una peculiaridad concreta. Costes y objetivos se validan antes de gastar recursos; los drenajes respetan pérdidas reales y topes.

La mochila equipa activos, reservas y Wren temporal con copias reales. Hay dieciséis piezas distribuidas en botín, tiendas y forja; las piezas aparecen antes de las familias genéricas y muestran el ATQ previsto. El poder físico propio se suma a sus atributos y aumenta el daño de los compañeros, también con arco. La forja permite elegir receta. Las ventas protegen armas equipadas y el naufragio mantiene la pérdida narrativa. No se añadieron armaduras. [Entrega](fuentes/S134.txt).

La investigación usa FF IV PSP, jobs de FF V, Persona 5 y Chrono Trigger como referencias tácticas. Se conservan CTB y formación de tres; no se incorporan turnos infinitos ni el movimiento de otro juego. Las pruebas registradas incluyen 192 simulaciones con recursos completos al empezar: verifican comportamiento, pero el desgaste de una campaña y el balance humano siguen pendientes.

## Aclaración canónica posterior

En el templo del Don de Kael se presenta el dios antiguo contenido, no el espíritu. Tras Destigio se presenta el dios verdadero con poder completo. El ejemplo de niveles 40/45 no fija balance. Kael Sombra solo ocurre con Don de Sombra en el Continente Perdido.

El código vigente entrega Holy a Kael/Luz al vencer su prueba. Wren la aprende por nivel 56 provisional; se conserva el acceso legado de guardadas que ya la aprendieron por visita. La invocación de apoyo de Wren conserva provisionalmente 24 PM, dos rivales como máximo y cura grupal. No se asignan nuevos beneficiarios de invocación.

## Fuentes

[Aclaración vigente del autor](fuentes/S127.md) · [FUENTES_Y_DECISIONES.txt](fuentes/S034.txt) · [AGENTS.md](fuentes/S003.md)

[Volver al índice](README.md)

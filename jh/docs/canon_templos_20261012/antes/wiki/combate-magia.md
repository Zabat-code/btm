# Combate magia y armas

La dirección aprobada amplía las decisiones de cada turno mediante daño, área, apoyo, control, análisis y sinergias. Un Don por personaje y especialidades propias evitan copiar las mismas magias en todo el grupo.

| Don | Dirección |
| --- | --- |
| Luz | Curación, protección, electricidad y tiempo; Kael usa relámpagos y no recibe Holy ni Fénix. |
| Sombra | Ilusiones, confusión, drenaje, gravedad, toxinas y debilitamiento. |
| Fuego | Ataque, explosiones, láseres y combinación física y mágica. |
| Tierra | Defensa, roca, arena, terremoto y ralentización. |
| Agua | Agua e hielo, estados y curación menor que Luz; Kael mantiene perfil híbrido. |
| Aire | Agilidad, rapidez y control; curación inferior a Agua. |

La progresión puede alternar magia individual, área, mayor potencia y mayor coste. Es una adaptación propia de la idea del autor, no una importación literal de FF IV PSP. Kael no recibe las definitivas de sus compañeros. Wren conserva Holy detrás de su espíritu y nivel 56; Fénix es de historia. Mira amplía sus ramas tras curar a su madre. Sable conserva requisitos de familia de armas.

## Implementación documentada al 11 de octubre

El catálogo editable está en JH `game/data/repertorio_20261011.json`, con CSV de revisión. Los estados habituales duran tres acciones afectadas; sueño y congelación dos, aturdimiento una. Prisa se cuenta en acciones propias. Reaplicar no acumula duraciones. Los jefes no aceptan Condena y recuperan resistencia frente a control consecutivo.

Ceguera afecta acierto; frío, pesado y desorientación ralentizan. Coraza protege de ambos daños, Bendición potencia magia y curación, Santuario reduce magia, Claridad bloquea confusión y Foco potencia el siguiente hechizo y se consume. Cubrir intercepta la mitad del daño directo, no el veneno. Disipar elimina beneficios e interrumpe preparación.

No hay una rueda general de multiplicadores por elemento: importan los estados, la anulación y la absorción. La vulnerabilidad de criaturas rocosas a magia y mazas es una peculiaridad concreta. Costes y objetivos se validan antes de gastar recursos; los drenajes respetan pérdidas reales y topes.

La mochila tiene pestaña Armas para activos, reservas y Wren temporal, con copias reales y bonos de botín o forja. No se añadieron armaduras. El equipo nuevo participa en la regla de pérdida durante el naufragio.

La investigación usa FF IV PSP, jobs de FF V, Persona 5 y Chrono Trigger como referencias tácticas. Se conservan CTB y formación de tres; no se incorporan turnos infinitos ni el movimiento de otro juego. Las pruebas registradas incluyen 192 simulaciones con recursos completos al empezar: verifican comportamiento, pero el desgaste de una campaña y el balance humano siguen pendientes.

## Fuentes

[FUENTES_Y_DECISIONES.txt](fuentes/S034.txt) · [AGENTS.md](fuentes/S003.md)

[Volver al índice](README.md)

# Combos iniciales y continuidad del puente · 10 octubre 2026

Aplicado únicamente a JH. Respaldos en `antes/` y `antes_triple_karmilla/`.

## Kael + Mira

Primeros Auxilios Conjuntos cuesta **4 PM de Kael y 4 PM de Mira**. Cura a todos los aliados vivos con la cantidad de la Curación normal de Mira; no reanima ni consume pociones. Gasta el turno del iniciador y el siguiente turno del otro participante. El selector permite escoger entre los combos disponibles y cancelar sin gastar recursos.

Se aprende una vez conversando con Mira o tras una victoria junto a ella, con 15 de afinidad y Curación disponible (nivel 5). La conversación se aplaza durante la huida hasta Ciudadela. Una vez aprendido, queda registrado aunque baje la afinidad. Los requisitos normales de vida, habilidades y PM siguen vigentes para ejecutarlo.

## Triple del troll: excepción de guion

Cuando se agotan los PV del troll y termina la batalla, se llama a `combo_triple_troll_guion` antes de las ocho ilustraciones aprobadas del puente. Kael propone atacar juntos; Mira acepta y Dorian quiere lucirse. La escena usa Bosque Gris, los tres sprites de batalla y el troll grande, sin ficha de recursos.

El ataque se realiza aun con dos caídos y los tres sin PM. Los integrantes caídos vuelven con **1 PV** y se limpia su marca de caída; los supervivientes conservan sus PV. Se gastan hasta los PM disponibles de la primera magia de cada uno, sin negativos ni recarga. El resultado suma el daño de las tres magias y prueba sus estados al 65% por hechizo. El troll queda vivo, retrocede y se reincorpora: se continúa con el hacha, la persecución, el puente roto y la desaparición de Dorian.

Esta ejecución excepcional pertenece a la escena. Si todo el grupo pierde antes de agotar los PV del troll, se conserva la derrota habitual. Flag de ejecución única: `combo_triple_puente`; resultado en `combo_triple_puente_resultado`.

### Triple reutilizable después del rescate

Gerardo aclara después que el combo debe poder llamarse normalmente al recuperar a Dorian, cobrando PM y turnos sin disparar la escena otra vez. **Unión de Aldenbrock** (`kael_mira_dorian`) queda aprendida en el puente y disponible en el selector cuando Dorian está recuperado y los tres están en combate. No pide afinidad adicional: es el combo inicial descubierto por el trío.

Cuesta 4 PM de cada uno (sus primeras magias actuales), suma su daño mágico y prueba los estados al 65% por hechizo. Cualquiera de los tres puede iniciarlo; ese personaje gasta su turno y los otros dos ceden su siguiente turno. No se permite con un participante caído, sin PM suficientes, incapacitado o con un turno de combo pendiente. No reanima ni modifica el resultado guardado del puente. La curación Kael/Mira conserva su coste 4 + 4 y funciona igualmente después del rescate. La escena excepcional también rechaza llamadas si Dorian ya está recuperado, aunque falte su flag de ejecución.

## Batería de Karmilla

Si Mira o Kael vuelve a caer antes de llegar a la casa, Karmilla se asusta, entrega una batería encontrada en el camino y ayuda a usar el desfibrilador en esa misma escena. Se recupera el **25% de los PV máximos**, conservando los PM. Entrega y uso inmediatos dejan intacta la cantidad previa de baterías; la mochila respeta el máximo incluso si ya llevaba diez. No se repite el regalo (`karmilla_bateria_regalada`). Dorian desaparecido no dispara esta ayuda.

Las baterías también pueden usarse desde la mochila para reanimar a un caído; no se gastan al seleccionar a alguien vivo. El manual refleja esta posibilidad. La estancia mantiene la lluvia suave y la gotera existente.

## Comprobación

- Lint de Ren’Py sin avisos; revisión de espacios pasa.
- Prueba real en copia aislada: coste 4 + 4, curación comparada con la magia normal, ambos iniciadores, selección/cancelación y pérdida efectiva de un turno por participante.
- Tres batallas del troll: Kael, Mira y Dorian como únicos supervivientes, dos caídos y cero PM. La escena ocurre en los tres casos y persiste la recuperación a 1 PV.
- Guardar/cargar real conserva el combo normal y su turno pendiente; otro guardado conserva la recuperación y el flag del triple. Las ocho escenas del puente se recorren hasta el silencio de la huida.
- Regalo único y reanimación de Mira/Kael, mochila llena, batería sobre un personaje vivo y exclusión de Dorian comprobados.
- Triple después del rescate: tres iniciadores, coste 4 + 4 + 4, dos turnos reales cedidos además del iniciador, falta de PM y caída de cada participante, ausencia de escena y bloqueo adicional de la escena con Dorian recuperado.
- Capturas revisadas: `qa/selector.png`, `qa/triple.png`. Resultados: `qa/resultado.json`; texto recorrido: `qa/dialogos.json`.

Las batallas se abrevian únicamente en la copia de prueba; esto comprueba integración, no dificultad ni balance. La conversación anterior de Mira se abrevia en QA para alcanzar el umbral y comprobar su llamada al aprendizaje. Herramientas reproducibles en `tools/combo_mira_20261010/`.

## Pendientes

El nuevo combo físico Kael/Dorian, el punto de afinidad por batalla normal y la bajada por tiempo en reserva siguen como propuestas. No se inventa el intervalo de esa bajada. Destigio, dragón, nuevas ilustraciones, APK y demos conservan su estado anterior.

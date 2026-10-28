> Actualización vigente S128: acuerdos aplicados a JH; funcionalidad y balance se distinguen en [entrega de magia](magia-acuerdos.md). Las anotaciones anteriores que los señalan sin implementar son históricas. Post-game y reglas generales de probabilidad/turnos siguen pendientes.

# Espíritus de los templos y Sombra de Kael

Los espíritus son enemigos de las pruebas elementales y representan su magia mediante la forma, el material y el movimiento del cuerpo. El mismo diseño identifica después al espíritu invocado por el Don elemental. La Sombra es el reflejo del protagonista dentro de su propia prueba, que solo ocurre si Kael eligió el Don de Sombra. La aclaración más reciente distingue al espíritu del templo, al dios antiguo contenido de la prueba de Kael y al dios verdadero de post-game.

## Apariencia vigente

| Rival | Forma y representación elemental | Templo o prueba |
| --- | --- | --- |
| Espíritu de Fuego | Salamandra bípeda de escamas rojo carbón, grietas de brasa y cresta de llamas. La postura y las manos reúnen calor antes del ataque. | Aldenbrock |
| Espíritu de Agua | Pez dragón semejante a un koi, cuerpo blanco perlado, grandes aletas azules translúcidas y cola de cintas. Agua y gotas siguen sus curvas. | Ballenar |
| Espíritu de Tierra | Tortuga de roca viva, caparazón de losas ocres erosionadas, musgo y patas pesadas. Polvo y pequeños fragmentos muestran su peso. | Rovena |
| Espíritu de Aire | Búho de grandes alas, plumas grises y azuladas, mirada atenta y garras de ave. Ráfagas, hojas y ramitas acompañan las alas. Sustituye a la liebre. | Lumensia |
| Espíritu de Luz | Cervatillo marfil con astas de ámbar translúcido y detalles perlados. La luz blanca y dorada recorre su cuerpo sin borrar la anatomía. | Extenia |
| Sombra de Kael | Reflejo de su silueta, cabello, ropa, capa y espada. Cuerpo y arma negros absolutos, contornos blancos y dos ojos amarillos. | Prueba interior de Kael en el Continente Perdido, solo con Don de Sombra; sin sexto templo |

La Sombra conserva dos brazos, dos manos y una espada: las líneas blancas permiten distinguir hombros, dedos, tela y filo dentro del cuerpo negro. El búho conserva anatomía de ave, con dos alas y dos patas. Las criaturas no llevan banderas ni emblemas nuevos.

## Pruebas e invocaciones

Un templo normal presenta al espíritu elemental. Si el Don de Kael coincide con el elemento del templo, aparece el dios antiguo en lugar del espíritu. El dios se contiene: solo pone a Kael a prueba y no emplea su poder ni repertorio reales. El ejemplo de espíritu nivel 40 y dios de prueba nivel 45 es ilustrativo, no una regla fija.

La victoria concede la invocación y Kael recibe la magia especial del elemento: en Luz, Holy. La misma lógica se aplica a Tierra y los demás elementos; no se fijan aquí nombres adicionales ni beneficiarios nuevos de invocación. Wren aprende Holy por nivel mucho más adelante; el nivel exacto queda por definir.

Tras vencer a Destigio, los templos presentan a los dioses antiguos verdaderos con su poder y repertorio completos. No se confunde esta versión con la prueba contenida anterior.

Kael Sombra solo aparece en el Continente Perdido si Kael eligió Don de Sombra. Con cualquier otro Don ese combate no ocurre. La condición no se invierte. El código conserva nombres/IDs históricos de Continente Olvidado, sin renombrarlos en esta entrega.

El Don elemental concentra la magia con el gesto propio del personaje, manifiesta al espíritu y cambia brevemente el entorno a una representación del elemento. El espíritu ataca al grupo enemigo y después vuelve el escenario anterior. Las versiones completa, rápida e instantánea cambian la presentación, no los objetivos del comando.

Para Sombra, la oscuridad nace de Kael, avanza y se ensancha. El doble emerge detrás del grupo y corta con su espada. La posible muerte inmediata se resuelve al contacto del filo; la oscuridad engulle a quienes reciben ese resultado y los resistentes permanecen visibles.

La bendición de +2 al atributo principal fue planteada como recompensa junto a una magia poderosa. La integración en JH usa +2 una sola vez: fuerza para Dorian, agilidad para Elyra, sabiduría para Wren e inteligencia para Mira, Theron y el protagonista. Coste y daño quedan en balance provisional.

## Arte y estado

Los sprites se producen con transparencia y cuerpo completo, siguiendo el acabado pictórico de Mira y Kael. Su revisión se realiza en [la galería de espíritus](espiritus-arte/index.html). Las fichas y prompts se conservan junto a los archivos de la muestra.

La autorización posterior de Gerardo permitió integrar estos recursos en JH. Las demos publicadas permanecen independientes. Hay ocho fondos nuevos: cinco mundos primordiales y tres recuerdos del corazón de Kael.

## Diarios y escenarios

Tocar el diario de cada templo transporta al grupo al mundo primordial del elemento. La invocación usa ese mismo fondo temporalmente y después recupera el escenario anterior. La prueba interior de Kael, exclusiva del Don de Sombra, recorre Bosque Gris, cuevas y Continente Perdido; en JH las fases se asocian a tercios de vida de su Sombra.

Don elemental cuesta provisionalmente 35 PM y ataca en área, salvo la invocación de apoyo de Wren: 24 PM, daño leve a hasta dos primeros rivales vivos y curación menor de todo su equipo vivo. En el código vigente Holy de Wren cuesta 30 PM y se concede por visita al Espíritu, con nivel mínimo 1. Esto contradice el canon aclarado ahora: Wren debe aprenderla por nivel tardío, y Kael/Luz debe recibirla como magia especial de su prueba. No se cambió esa lógica en esta entrega documental. No se modifican las otras invocaciones. Sombra tiene 70% de muerte inmediata contra enemigos comunes que no resistan ni anulen ni absorban Sombra; los jefes reciben daño y conservan inmunidad a esa muerte. Las animaciones permiten ritmo completo, un segundo o instantáneo.

## Decisiones de Wren

La invocación de Wren usa provisionalmente poder ofensivo 12 con multiplicador 0.25 y poder curativo grupal 10. La cura sigue la fórmula existente, aproximadamente 10% de PV máximos más 0.85 por punto de Sabiduría, con bonificaciones. No reanima ni limpia estados. Valores pendientes de ratificación en campaña.

## Canon y código actual

El diario ya elige prueba de Kael si coincide el Don, o espíritu si difiere. La prueba exige nivel 50 y usa el dibujo del espíritu, sin IA divina diferenciada. Ganar desbloquea la definitiva genérica y la invocación, pero no entrega Holy ni otra magia especial separada a Kael. El menú antiguo de Luz conserva una entrada al espíritu sin excluir a Kael/Luz.

El menú post-game se habilita tras Destigio y usa rivales con más atributos, pero no implementa repertorios divinos completos ni sustituye automáticamente las entradas de cada templo. Sombra conserva la condición correcta de Don y duelo solo, pero falta el disparador de campaña en el continente. La asignación actual de recompensas a compañeros se registra como código existente, sin ratificar ni inventar una nueva distribución.

Disipar, según canon aclarado, elimina todos los estados positivos y negativos, sin límite. El ejecutor actual solo elimina los positivos: la discrepancia queda pendiente de implementación, no de aclaración.

## Fuentes

[Canon aclarado de templos, Holy, Sombra y Disipar](fuentes/S127.md) · [Wren y decisiones anteriores](fuentes/S126.md) · [Diarios y autorización JH](fuentes/S125.md) · [Decisión visual de Gerardo](fuentes/S124.md) · [Cosmología y templos](fuentes/S007.md) · [Ruta de las pruebas](fuentes/S015.md)

[Volver al índice](README.md)

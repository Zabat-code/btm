# Enemigos, niveles y botín

El juego lee `game/data/enemigos.json`. El editor `editor_enemigos.html` funciona sin conexión; ábrelo en un navegador, carga ese JSON, cambia los datos y descarga el resultado. Reemplaza el JSON del juego y reinicia Ren’Py. El navegador no sobrescribe archivos del proyecto automáticamente.

## Uso

1. Conserva una copia del JSON antes de editarlo.
2. Elige un enemigo por nombre o zona. Ajusta su rol, Don, arma, nivel, afinidades o estadísticas.
3. Añade objetos de botín y su probabilidad. Los objetos nuevos necesitan también una definición de uso/venta si quieres que tengan esos comportamientos: añadir su nombre no crea una poción ni un arma funcional.
4. Descarga el JSON. Valida con `python3 tools/catalogo_enemigos.py` desde la raíz del proyecto.
5. Exporta una tabla con `python3 tools/catalogo_enemigos.py --csv tools/enemigos.csv`.

## Reglas del juego

- Hay 42 fichas: 32 enemigos regionales, 5 encuentros nuevos de las misiones de Wren, Theron y las pruebas del Coliseo, y 5 rivales del gremio/Coliseo (Mantícora Alfa, Cíclope Acorazado, Sirena Matriarca, Sable y Gorrak). Los demás jefes históricos que todavía se crean directamente en sus escenas mantienen sus estadísticas allí; migrarlos es un trabajo pendiente, no están controlados por esta tabla.
- El nivel de la ficha es el nivel regional fijo, limitado a 1–100. El rol y la curva de progresión determinan las estadísticas calculadas. Un campo fijo escrito en la ficha reemplaza su cálculo.
- `arma` es el tipo de daño del enemigo: corte, impacto, punzante, proyectil o mano limpia. No es una pieza equipable del jugador. El equipo y sus requisitos siguen en el sistema de armas existente.
- Las afinidades controlan estados: normal 20%, resistencia 10% y débil 60% de probabilidad base de sufrir un estado de ese elemento. No existe rueda de daño: resistencia y debilidad no multiplican daño. Anulación cancela magia elemental y absorción la convierte en curación.
- Cada objeto se sortea de forma independiente. `0` significa nunca y `1` significa siempre; en el editor se muestran como 0% y 100%. La suerte mejora las probabilidades parciales, con un límite de 90%; no degrada el botín garantizado.
- El rango de cantidad se aplica si cae el objeto. El inventario conserva su límite existente de 10 por objeto.
- `requiere_flag` exige una bandera activa; `excluye_flag` impide el botín cuando esa bandera está activa. La esencia medicinal solo cae durante la misión de Wren, antes de preparar la medicina.
- `valor` se conserva como referencia para balance; no reemplaza los precios de las tiendas. La estimación del editor es un valor esperado nominal, sin suerte, banderas ni límite del inventario.
- `oro_min` y `oro_max` permiten fijar la paga del encuentro, incluido cero. Los premios del Coliseo son independientes y se pagan una sola vez.
- Los encuentros de misión y del Coliseo llevan `encuentro_aleatorio: false` para no aparecer al explorar.
- Para que un enemigo nuevo aparezca hay que incluir su ID en una formación o en una escena de misión. Crear una ficha no crea un encuentro ni dibuja su sprite.

El CSV es una vista para consultar y ordenar. La fuente que ejecuta el juego es el JSON. La validación rechaza probabilidades fuera de rango, objetos desconocidos, cantidades invertidas y estadísticas negativas.


## Progresión vigente en JH

La curva compartida procede de `game/data/progresion_ff4_jh.json`: siete perfiles propios, niveles 1–100, con referencias públicas de FFIV PSP y sus fuentes. `tools/progresion_jh.csv` permite consultar sus cifras; `tools/crear_progresion_ff4.py` regenera ambos archivos. Para cambiar curvas, modifica los perfiles o referencias del generador y ejecútalo desde JH con `python3 tools/crear_progresion_ff4.py`; reinicia el juego. El CSV es de consulta y no se carga durante el juego.

Los enemigos regionales conservan el nivel del catálogo, sin perseguir automáticamente el nivel del grupo. Los atributos no definidos explícitamente se calculan a partir de la curva de Kael y su rol enemigo; valores explícitos y jefes conservan sus excepciones. Fórmulas en `game/18_enemigos_economia.rpy`; curva cargada en `game/06_progresion_ff4.rpy`.

Consulta `progresion-ff4.txt`, `qa-balance-ff4.txt` y la entrada del 3 de octubre de `BITACORA.md` en la raíz de JH.

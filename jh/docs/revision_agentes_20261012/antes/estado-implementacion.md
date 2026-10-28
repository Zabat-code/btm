> Actualización vigente S128: acuerdos aplicados a JH; funcionalidad y balance se distinguen en [entrega de magia](magia-acuerdos.md). Las anotaciones anteriores que los señalan sin implementar son históricas. Post-game y reglas generales de probabilidad/turnos siguen pendientes.

# Estado del juego y del archivo

JH es el proyecto de desarrollo. Las demos son paquetes separados; su contenido no se actualiza al editar JH. La consolidación mantiene ambos fuera de cualquier traslado o borrado.

| Área | Estado documentado |
| --- | --- |
| Plaza, Avenida y Ruk | Restauración aplicada, horarios separados y sprite civil propio |
| Diálogos y mochila | Cuerpos completos detrás del texto; temas vuelven al menú; Grupo permanece abierto |
| Encuentros locales | Elyra, Theron, Wren, Sable, Mira y Dorian aplicados con condiciones |
| Combos | Mira, Sable, Theron, Elyra, Wren y triple; físico Kael y Dorian pendiente |
| Norte, galerías y dragón | Fauna y formaciones aplicadas; progresión después de recuperar a Dorian |
| Ren, goblins y trío | Ramas, contador y drenajes aplicados con pruebas registradas |
| Repertorio y armas | Ampliación aplicada con catálogo, equipo y pruebas de comportamiento |
| UI de batalla por Don | Prototipo fuera del combate activo |
| Nuevos fondos de ciudades | 79 archivos guardados, integración y noche pendientes |

Los informes de entrega describen pruebas acotadas; no garantizan toda la campaña ni el balance. Las guardadas, las demos y JH permanecen protegidos durante esta limpieza. Las demos viejas ya publicadas que se borraron en otra tarea tienen su registro propio: no se vuelve a borrar ninguna aquí.

## Organización de información

La wiki es la entrada del canon. El archivo del disco conserva una copia independiente de cada contenido histórico único, incluso si existe también en JH. Las copias idénticas comparten el mismo archivo mediante un índice de procedencia. Las versiones diferentes se conservan.

El editor y los visores se agrupan como herramientas activas manteniendo sus rutas compatibles. Los borradores de nodos, propuestas, código viejo, MIDI, imágenes y respaldos se clasifican como históricos. Los índices de traslado y los SHA permiten localizar el origen y comprobar la integridad. Los informes finales se consultan desde [Limpieza y ubicación](archivo.md).

## Espíritus e invocaciones

La dirección visual de los cinco guardianes y la Sombra de Kael está actualizada en la wiki. Sus sprites y revisión están en wiki visual test. La autorización posterior S125 permitió integrar el arte, las bendiciones y las invocaciones en JH. Las demos publicadas se conservan.
## Fuentes

[AGENTS.md](fuentes/S003.md) · [ENTREGA.md](fuentes/S016.md) · [FUENTES_Y_DECISIONES.txt](fuentes/S034.txt) · [GENERADAS.json](fuentes/S044.json)

[Volver al índice](README.md)


## Rituales, espíritus y diarios · 11 octubre 2026

Integrados en JH por autorización S125: gestos, efectos, seis espíritus, ocho fondos, diarios locales, bendiciones únicas e invocaciones. Balance provisional y variantes de armas descritos en docs/rituales_20261011/ENTREGA.md de JH. Demos anteriores conservadas.


## Diferencias respecto al canon aclarado de templos

Documentación actualizada por S127, sin cambiar código. La selección del diario ya distingue Don coincidente, pero la prueba no concede la magia especial separada de Kael ni tiene repertorio divino propio. El post-game tiene menú y atributos superiores, sin repertorios completos ni cambio automático de los templos. Kael Sombra está condicionado correctamente al Don de Sombra, pero no tiene disparador normal en el continente. Holy de Wren se concede por visita, en contradicción con su aprendizaje tardío por nivel; Kael/Luz aún no recibe Holy. Disipar elimina solo beneficios, mientras el canon exige ambos signos. Estas discrepancias están pendientes de implementación. [Fuente](fuentes/S127.md).

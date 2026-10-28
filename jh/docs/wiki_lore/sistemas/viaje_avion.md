# Viajes en avión y exploración libre

[Índice de la wiki](../README.md)

**Estado:** funcionamiento narrativo confirmado por Gerardo; elección de interfaz propuesta, pendiente de implementación. No se modificó código.

## Reglas confirmadas

- Se desbloquea tras la semana de aprendizaje en Quazelia. Kael sabe pilotar con o sin Theron.
- Ir de un destino habilitado a otro consume **una tanda** del sistema de tiempo, no un día ni una semana. No depende de la distancia salvo nueva decisión del autor.
- El viaje puede contener diálogos del grupo.
- El avión deja al grupo en la plaza de cada ciudad. La plaza ofrece la opción de subir al avión.
- Theron, si vive y está presente, prefiere pilotar; Kael lo permite. Si falta, Kael pilota.
- Gerardo plantea partir hablando con Theron o mediante un botón con la misma función. No exigir a Theron para poder viajar.

## Interfaz recomendada por el asistente

Mantener **«Subir al avión»** como acción visible en todas las plazas habilitadas. Abrir desde ella un único menú de destinos. Hablar con Theron cuando esté disponible abre ese mismo menú, acompañado por su diálogo; no crea una segunda lógica de viaje.

Flujo: plaza → subir/hablar con Theron → elegir destino → diálogo de viaje si corresponde → consumir una tanda → aparecer en plaza de destino.

No consumir tiempo por abrir o cancelar el menú. Seleccionar la ciudad actual no ejecuta un viaje. El destino y el avance temporal se realizan una sola vez aunque el menú tenga dos vías de entrada. Estos detalles son recomendaciones de implementación, no nuevas decisiones económicas.

## Diálogos propuestos

Usar conversaciones breves según quién esté vivo y disponible, visitas anteriores y acontecimientos recientes. Una conversación puede abrirse al viajar por primera vez a una región, tras completar una misión o cuando dos compañeros tengan algo pendiente. No obligar a repetir el mismo diálogo en cada trayecto.

Si Theron pilota, puede comentar el manejo; Kael también demuestra que aprendió. No poner una voz de un compañero muerto, cautivo o ausente. Las escenas no deben añadir tandas extra al coste confirmado del desplazamiento, salvo futura decisión.

## Actividades que el avión conecta

- Regresos a ciudades y conversaciones nuevas.
- Arcos personales y recuperación de supervivientes de la aldea.
- Colección de los cinco tomos y desafíos de templos.
- Ruta interior de Sombra, mazmorras y otros objetivos pendientes.
- Expedición final al Continente Olvidado.

El acceso al Continente Olvidado necesita un punto de llegada propio; no inventar una plaza urbana allí. No incluir automáticamente todos los pueblos, cuevas y mazmorras como destinos directos.

## Pendiente de concretar

Catálogo de plazas y nodos exactos, primera disponibilidad de cada destino, ubicación visible de Theron y punto de llegada final. Confirmar si se adopta el botón permanente recomendado. No se han establecido combustible, precio, mejoras obligatorias ni encuentros aleatorios.

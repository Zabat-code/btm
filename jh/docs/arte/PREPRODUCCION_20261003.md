> Actualización vigente: Gerardo retomó el arte el 4 de octubre. Se seleccionaron e integraron 30 PNG, con QA nativa. Ver [estado actual](produccion_20261004/ESTADO.md). Las notas de pausa de este documento describen el cierre anterior y quedan superadas. Los emblemas ausentes siguen siendo un bloqueo real por recurso.

# Preproducción de arte — JH, 3 de octubre de 2026

Actualización del 4 de octubre: Gerardo confirmó diseño inspirado en Overlord y el acabado/textura de Mira y Kael para personajes y monstruos. Queda resuelta la falta de una referencia maestra de acabado de monstruos: usar `game/images/sprites/mira_capas/base.png` y `game/images/sprites/prota1.png`, revisadas y adjuntadas por recurso. Las observaciones del 3 de octubre que pedían otro maestro visual quedan superadas por esta instrucción; las referencias de logos siguen pendientes.

Alcance vigente del 4 de octubre: Gerardo pidió únicamente código y documentación; generar o editar imágenes queda aplazado hasta que solicite retomarlo. La autorización anterior «okay procede» no es autorización vigente para producir arte. Ver [guía de continuidad](../../RETOMAR_JH_20261004.md).

## Material recuperado y revisado

- Arte maestro BG: `BG_CANONICO_CIUDADELA_PLAZA_DIA.png`, revisado visualmente. Acuarela/anime, pinceladas amplias, simplificación y legibilidad; su heráldica azul vegetal no es el logo actual de Ciudadela.
- Identidad regional: [BRAVIESTALE_IDENTIDAD_VISUAL_REGIONAL_v1.md](BRAVIESTALE_IDENTIDAD_VISUAL_REGIONAL_v1.md), recuperado de `Desktop/btm/vieja.___`. Ciudadela requiere torre, murallas, valle/camino y estrella, en granate/marfil/carbón con dorado envejecido.
- Láminas de personajes aprobadas en `game/images/design_refs/approved/`. Revisadas visualmente las láminas 03 y 04; sirven de referencia de estilo y de los personajes que representan. No contienen el diseño propio del sacerdote de Ciudadela ni de Nerea. Aldous y la Predicadora son otros personajes, no diseños definitivos de los dos religiosos nuevos.
- 57 fichas de personajes recuperadas del ZIP canónico a [canon_personajes/](canon_personajes/). No se aplicaron los parches de código antiguos del ZIP. Las decisiones actuales del juego prevalecen sobre esas fichas cuando difieran.
- Prompts de monstruos recuperados del USB en [BESTIARIO_PROMPTS_LEGADO.md](BESTIARIO_PROMPTS_LEGADO.md). Son texto histórico; no certifican una referencia visual maestra ni sustituyen el catálogo de enemigos vigente.
- Inventario de 140 PNG actuales de fondos, enemigos y personajes en [INVENTARIO_RECURSOS_ACTUALES.json](INVENTARIO_RECURSOS_ACTUALES.json), con resolución y modo de imagen. El inventario no otorga aprobación artística.

## Referencias que faltan

El canon regional cita estos archivos, pero no aparecieron en las búsquedas del equipo ni del respaldo pertinente del USB:

| Región | Logo seleccionado | Hoja original |
|---|---|---|
| Ciudadela | `assets_selected/ciudadela_B.png` | `reference/ciudadela_options.png` |
| Aldenbrock | `assets_selected/aldenbrock_C.png` | `reference/aldenbrock_options.png` |
| Puerto Ballenar | `assets_selected/puerto_ballenar_B.png` | `reference/puerto_ballenar_options.png` |
| Lumensia | `assets_selected/lumensia_C.png` | `reference/lumensia_options.png` |
| Caleta Rovena | `assets_selected/caleta_rovena_C.png` | `reference/caleta_rovena_options.png` |
| Bahía Wyndmere | `assets_selected/bahia_wyndmere_B.png` | `reference/bahia_wyndmere_options.png` |

El maestro de acabado de monstruos quedó resuelto el 4 de octubre con las bases de Mira y Kael indicadas arriba. Los prompts históricos no sustituyen las descripciones vigentes de cada enemigo.

Se consultaron los paquetes ZIP de biblia BG y canon de personajes: ninguno contiene las carpetas de logos. Se pidió a Gerardo la ruta o el archivo que contiene el material faltante.

## Primera tanda preparada

Fichas en [fichas/TANDA_01.md](fichas/TANDA_01.md): plaza de Ciudadela, botica vacía de Old Nessa, casa de Karmilla, sacerdote y aprendiz Nerea. Las fichas describen los recursos, distinguen lo canónico de las propuestas nuevas y registran las carencias. No son prompts de generación autorizados con referencias incompletas.

Estado: **preproducción preparada; generación aplazada por instrucción expresa del usuario**. No se generaron ni reemplazaron imágenes en esta tanda. Se mantienen los recursos actuales y los sprites provisionales en el juego.

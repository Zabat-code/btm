> Actualización vigente: producción retomada por Gerardo. Casa de Karmilla completada con cuatro fondos y probada; ver [ficha final](../produccion_20261004/KARMILLA_BG.md) y [estado](../produccion_20261004/ESTADO.md). Las otras fichas siguen pendientes de los materiales concretos que indican.

# Fichas previas — primera tanda de arte pendiente

Actualización 2026-10-04: generación y edición de imágenes aplazadas por instrucción de Gerardo; estas fichas son preparación para retomar luego. Ver [continuidad](../../../RETOMAR_JH_20261004.md).

Todas las rutas de recursos son relativas a la raíz de JH. Aplicar `docs/arte/REGLA_DORADA_IMAGENES.md` antes de convertir estas fichas en prompts de producción.

## BG — Plaza Central de Ciudadela, día

- Función: nodo central de la ciudad y cruce de cuatro rutas. Destino: recurso específico de Plaza Central, conservando los respaldos del fondo anterior.
- Referencia maestra: `docs/arte/BG_CANONICO_CIUDADELA_PLAZA_DIA.png`, revisada; fija sólo técnica pictórica. Fuente regional: `docs/arte/BRAVIESTALE_IDENTIDAD_VISUAL_REGIONAL_v1.md`.
- Descripción: plaza de piedra clara, arquitectura medieval cívica, arcadas y fuente; composición amplia y legible, suelo libre para sprites y navegación. Conservar la organización reconocible de la plaza maestra.
- Identidad: granate, marfil, carbón y pequeños acentos dorados envejecidos. Sustituir símbolos azules vegetales por el logo auténtico de Ciudadela; no inventar la torre/estrella a partir de texto.
- Logos: `assets_selected/ciudadela_B.png`, aún no localizado. Mostrar como máximo 2–4 estandartes públicos; sin saturar la escena.
- Ausencias: personas, monstruos, sprites pintados, interfaz, texto y marca de agua. Sin microtextura fotográfica.
- Técnica: fondo horizontal 16:9; composición de día como base, noche derivada del mismo encuadre. Para tarde respetar la última instrucción de Gerardo: filtro sobre el BG, sin asumir que exige un BG nuevo de tarde.
- Estado: falta el archivo visual del logo. No generar todavía.

## BG — Botica de Old Nessa, día

- Función: tienda de Ciudadela. Recurso actual: `game/images/bg/bg_botica.png`; alias y composición actuales deben revisarse antes de editar.
- Fuentes: biblia BG, arte maestro BG, identidad de Ciudadela, ficha `docs/arte/canon_personajes/OLD_NESSA__Old_Nessa.md`.
- Descripción: interior comercial medieval con mostrador, estantes de frascos, plantas y herramientas de boticaria. Dejar mostrador y suelo sin personajes; el PNG actual tiene una joven pintada que debe desaparecer. Old Nessa se presenta exclusivamente con su sprite independiente.
- Mantener entradas, mostrador y espacios funcionales reconocibles. Formas simples, pinceladas amplias, luz cálida de día y buen contraste con el sprite.
- Logos: disponer y revisar `assets_selected/ciudadela_B.png`; la tienda privada puede carecer de bandera. No insertar símbolos decorativos inventados ni el logo de otra región.
- Técnica: horizontal 16:9; sin transparencia; base diurna y futura variante nocturna con iluminación local real, mismo mobiliario y perspectiva.
- Estado: falta logo regional y revisión visual del target para redactar el prompt definitivo. No generar todavía.

## BG — Casa de Karmilla, exterior e interior

- Función: refugio en el bosque y escena de cena/mañana/tarde. Fuentes: `PROMPT_CASA_KARMILLA.txt`, escenas activas y `docs/arte/canon_personajes/KARMILLA__Karmilla.md`.
- Maestro: `docs/arte/BG_CANONICO_CIUDADELA_PLAZA_DIA.png` para acabado acuarela/anime, nunca para copiar arquitectura ni heráldica urbana.
- Exterior: casa privada modesta de piedra y madera entre árboles, puerta cerrada y reconocible arriba al centro, sendero desde el primer plano y espacio para personajes. Interior: hogar vivido con mesa y asientos suficientes para la cena, utensilios y zonas transitables; sin Karmilla, Kael ni Mira pintados en el BG.
- Luz: conservar la hora y el clima narrativos. No revelar por el decorado la identidad de Karmilla ni añadir laboratorios, símbolos de Morwena o alas.
- Logos: no mostrar banderas ni escudos en esta vivienda privada; falta completar la revisión del paquete regional aplicable. No asignar a Karmilla una nacionalidad por inferencia.
- Técnica: fondos 16:9; encuadre consistente por variante. Simplificación sin micrograno ni detalle fino competitivo; no repetir el antiguo requisito de «fine ink-like details» si contradice la biblia actual.
- Estado: descripción disponible; revisar targets y completar el paquete de identidad antes de generar.

## Sprite — Sacerdote del Templo de Ciudadela

- ID: `sacerdote_ciudadela`. Alias actual usa `aldous1.png`, provisional. El sacerdote es un personaje distinto de Sabio Aldous.
- Descripción canónica: hombre rígido, clasista y burocrático, defensor del orden institucional; expresión formal y contenida, sin caricatura de villano. Ordena registros y cuida demasiado su túnica. Ysolda tiene mayor rango y experiencia.
- Fuente: `docs/arte/canon_personajes/SACERDOTE_CIUDADELA__Sacerdote_del_Templo.md`, complementada por `game/31_ciudadela_dialogos.rpy` actual.
- Maestro de estilo: láminas aprobadas 03 y 04 de personajes, revisadas. La ficha antigua no contiene un diseño físico definitivo; el rostro y vestuario propios deben fijarse por escrito antes del prompt final.
- Propuesta visual de trabajo, aún no canon heredado: adulto maduro, porte recto, túnica ordenada y registro bajo el brazo; silueta distinta de Aldous, Occam y Ysolda. Ropa sobria sin ornamentos o iconos religiosos inventados.
- Logos: revisar el paquete regional y la identidad del templo antes de fijar bordados o medallones; no confundir escudo cívico con símbolo religioso.
- Técnica: cuerpo entero, proporción compatible con personajes existentes, PNG con transparencia real, pies completos, pose neutral de diálogo y orientación registrada.
- Estado: falta completar referencia de símbolos y descripción física final. No generar todavía.

## Sprite — Nerea, asistente y aprendiz del sacerdote

- ID: `aprendiz_sacerdote`. Alias actual usa `predicadora1.png`, provisional. No es La Predicadora del puerto ni comparte su identidad.
- Descripción: aprendiz que ayuda con registros, direcciones de refugiados, enfermos y visitas al orfanato. Trato atento, práctico y discreto; expresión amable que contraste con la rigidez del sacerdote.
- Fuente actual: `game/36_ciudadela_vidas_y_misiones.rpy`. Maestro de estilo: láminas aprobadas 03 y 04 de personajes, revisadas; no hay retrato propio aprobado de Nerea en esas láminas.
- Propuesta visual de trabajo: mujer adulta joven, ropa de aprendiz sencilla coherente con el templo, cabello recogido y cartera o pequeño libro de registros. Evitar copiar rostro, tocado o atuendo de La Predicadora. Definir esos detalles en la ficha final antes del prompt.
- Logos: misma verificación institucional/regional que el sacerdote; evitar emblemas inventados.
- Técnica: cuerpo entero, escala compatible, PNG con transparencia real, pies completos y pose neutral; orientación registrada para futuras variantes.
- Estado: falta paquete de símbolos y descripción física final. No generar todavía.

## Monstruos y bocetos del bestiario

Dirección confirmada por Gerardo el 4 de octubre: diseño inspirado en Overlord, con textura y acabado de Mira y Kael. Revisar y adjuntar `game/images/sprites/mira_capas/base.png` y `game/images/sprites/prota1.png` como referencias de acabado, y vincular cada descripción a la ficha vigente en `game/data/enemigos.json`. Los bocetos de bestiario siguen siendo una variante específica de dibujo infantil, no un cambio del acabado de los sprites de batalla.

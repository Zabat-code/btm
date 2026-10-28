# Regla dorada — producción de imágenes de JH

Instrucción de Gerardo, 3 de octubre de 2026: **«Debes tener los logos, el arte maestro y las descripciones antes de hacer las imágenes».**

Se aplica a fondos, sprites de monstruos, sprites de personajes, poses, expresiones, variantes horarias, ilustraciones y ediciones de imágenes existentes.

## Dirección visual confirmada — 4 de octubre de 2026

Gerardo especificó: diseño inspirado en **Overlord**, con la misma textura y acabado que los sprites de **Mira y Kael**. Se aplica a personajes y monstruos: diseños originales del mundo de JH, proporciones anime, vestuario y criaturas de fantasía, tratados con el mismo pincel, detalle, sombreado y textura de esas dos referencias.

Referencias maestras de acabado para ambas categorías: `game/images/sprites/mira_capas/base.png` y `game/images/sprites/prota1.png`, relativas a JH. La autorización explícita actual permite que sirvan también como maestro de acabado para monstruos. Antes de generar deben revisarse visualmente y adjuntarse, junto con la descripción específica de la criatura o personaje. No basta escribir «estilo Overlord» en el prompt.

Los fondos conservan el canon acuarela/anime aprobado y deben integrarse con esos sprites. Los logos y símbolos regionales continúan requiriendo sus diseños auténticos cuando sean aplicables.

## Material obligatorio antes de generar

Actualización de Gerardo (11 de octubre): la omisión temporal del 4 de octubre queda superada. Usar las seis selecciones regionales confirmadas y sus hojas auténticas, localizadas en `docs/arte/identidad_regional_20261011/referencias/`. Una vivienda puede llevar una bandera o ninguna; una plaza puede tener dos a cuatro, sin cuota obligatoria ni saturación. La noche conserva distribución. Fuente: [identidad visual regional](BRAVIESTALE_IDENTIDAD_VISUAL_REGIONAL_v1.md).

1. **Logos y emblemas:** disponer del diseño aprobado de la región, país, institución o facción correspondiente. Revisar su forma, colores y uso. No trasladar la heráldica de Ciudadela a otras regiones ni recrearla de memoria. Si el recurso no debe llevar símbolos, documentar esa ausencia; tener la identidad regional revisada no obliga a pintar banderas.
2. **Arte maestro:** localizar y revisar la imagen aprobada de la categoría correspondiente: fondos, monstruos o personajes. Una referencia de fondos no sustituye a la de sprites. Para variantes de un personaje o criatura existente, incluir además su diseño aprobado específico.
3. **Descripción:** tener una ficha escrita del recurso antes de redactar el prompt. Debe fijar identidad, región/facción, función, rasgos, composición, elementos presentes y ausentes, dimensiones y necesidades técnicas.

## Ficha previa por recurso

- ID, nombre y destino en el juego.
- Categoría: fondo / monstruo / personaje / variante / ilustración.
- Región, país o facción; descripción canónica y fuente.
- Logos aplicables: rutas concretas y versión aprobada; indicar si aparecerán en la imagen y dónde, o por qué no corresponde mostrarlos.
- Arte maestro: ruta concreta y motivo por el que es la referencia aprobada de esa categoría.
- Diseño específico del personaje, criatura o lugar: ruta y descripción.
- Fondo: hora, luz, arquitectura, composición y espacios libres para sprites/UI; personajes integrados sólo si la escena los requiere explícitamente.
- Sprite: silueta, especie, edad aparente cuando corresponda, rostro, ropa, armas, proporciones, expresión, pose y orientación. Conservar los detalles asimétricos al cambiar el lado.
- Entrega técnica: resolución, transparencia para sprites/cutouts, encuadre y nombre del archivo.
- Prompt final y referencias visuales que se adjuntarán a la generación.
- Estado previo: material completo y revisado / falta material, con la carencia identificada.

## Aplicación

Revisar los archivos visuales, no sólo sus nombres o una mención en un documento. Adjuntar las referencias aplicables al generar o editar. El resultado debe compararse con la ficha, el arte maestro y los logos antes de integrarse. Conservar el prompt y las rutas de referencia junto al registro del recurso.

Si falta material, buscarlo en la documentación y los recursos del proyecto y completar la ficha. Hasta tenerlo, ese recurso no se genera. No sustituir referencias ausentes por recuerdos, por un prompt genérico de estilo ni por un sprite provisional reutilizado.

No se exige volver a pedir permiso para cada imagen cuando su generación ya está autorizada y el material está completo. La regla establece requisitos de producción; por sí sola no autoriza comenzar una tanda de imágenes.

## Referencias locales identificadas

- Fondos: [BRAVIESTALE_BIBLIA_BG_v1.md](BRAVIESTALE_BIBLIA_BG_v1.md) y [BG_CANONICO_CIUDADELA_PLAZA_DIA.png](BG_CANONICO_CIUDADELA_PLAZA_DIA.png). La plaza fija el acabado acuarela/anime, no la heráldica de todas las regiones.
- Personajes: láminas aprobadas en `game/images/design_refs/approved/`, relativas a la raíz de JH. Elegir la lámina y el diseño específicos que correspondan; no tratar todas las figuras de una lámina de variantes como aprobadas si su nombre limita esa aprobación.
- Identidad regional: la biblia de fondos registra elecciones regionales B/C. Esas letras no sustituyen los archivos visuales de los logos: deben localizarse y revisarse antes de producir cada recurso.
- Monstruos: desde la confirmación del 4 de octubre, Mira y Kael son las referencias maestras de acabado. `game/data/enemigos.json` aporta los datos vigentes de cada criatura; los sprites actuales ayudan a conservar diseños específicos, pero no se convierten automáticamente en diseños aprobados.

Este índice identifica lo localizado; no certifica que el paquete de referencias de todas las regiones y categorías esté completo. Los recursos provisionales usados en las últimas misiones siguen siendo provisionales.

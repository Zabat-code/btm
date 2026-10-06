> Actualización final: producción en pausa por Gerardo. Pendientes y entregas consolidados en [punto de continuidad](../PENDIENTES_Y_PAUSA_20261004.md).

# Arte retomado — 4 de octubre de 2026

Gerardo pidió crear todas las imágenes necesarias en `Desktop/btm`; se trabaja sobre el proyecto principal `jh`, sin aplicar parches de los ZIP históricos. La pausa anterior queda superada. Producción con **image_gen integrado**, sin CLI/API externa.

## Recursos de esta tanda

- Combate de Kael y Mira: ataque, defensa y daño; conservar sus bases anteriores.
- Combate de Dorian: base mirando a la izquierda, ataque, defensa y daño, con comprobación de orientación y accesorios asimétricos. No se utilizan sus primeras variantes que todavía miraban hacia la derecha ni el daño v2 con accesorios invertidos.
- Combate de Sable, Wren, Elyra y Theron: base, ataque, defensa y daño.
- Casa de Karmilla: exterior e interior acuarela, cada uno con día y noche, composición preservada. Tarde mediante el filtro existente.

Total seleccionado e integrado de esta tanda: **30 PNG** (26 sprites y 4 fondos). Inventario y verificación técnica: [QA_ARCHIVOS.txt](QA_ARCHIVOS.txt). Estado final de generación y selección por archivo: [GENERACIONES.json](GENERACIONES.json), [COMPANEROS.json](COMPANEROS.json).

Destinos: `game/images/sprites/combate/` y `game/images/bg/`. Los originales se conservan. Registro de referencias y prompts: [KAEL_ATAQUE.md](KAEL_ATAQUE.md), [POSES.json](POSES.json), [KARMILLA_BG.md](KARMILLA_BG.md), [COMPANEROS.json](COMPANEROS.json) y los JSON individuales de las variantes.

## Integración

`game/43_arte_retornado.rpy` registra las imágenes y el selector de poses. `game/09_combate.rpy` muestra ataque durante la acción, defensa mientras está activa y daño al recibir un golpe, y limpia las poses transitorias. Los personajes sin nuevas poses mantienen su imagen. No cambia daño, CTB, equipo o recompensas.

La casa elige día/noche con `ConditionSwitch`; la llegada fija el bloque nocturno antes de presentar el exterior. La tarde conserva el filtro compartido. No se sustituyen los PNG originales.

Respaldo del código previo: `../backups/arte-retomado-20261004/` respecto de la raíz de JH. No se modifican guardados del usuario; QA usa `/tmp/jh-qa-revision`.

## Comprobación

Comprobación final: 30 PNG legibles, 26 sprites con transparencia real y 4 fondos 16:9; lint de Ren’Py 8.5.3 sin errores (mantiene avisos antiguos de `im.Crop`). [QA nativa](QA_RENPY.txt): carga de las 21 poses, selector de ataque/defensa/daño para los siete personajes, daño con defensa y limpieza de poses transitorias; fallback para personajes sin variantes. Once capturas nativas: revisadas visualmente las tres poses iniciales, las cuatro vistas del nuevo grupo y fondos de día/noche. Regresión de octubre completada con salida 0; informes de examen, panel de combate y rutas del Don PASS. No se certifica toda la campaña ni su balance mediante estas pruebas.

## Material pendiente para otras tandas

Actualización posterior: Gerardo pidió omitir estandartes y dejar las imágenes sin banderas por ahora. La falta de logos ya no bloquea fondos sin heráldica. Producción y prompts de esa continuación: [../produccion_sin_banderas_20261004/FICHAS_Y_PROMPTS.json](../produccion_sin_banderas_20261004/FICHAS_Y_PROMPTS.json). Los pendientes descritos debajo reflejan el cierre anterior; esta instrucción los supera en cuanto a símbolos.

**No se declara terminada toda la producción del juego.**

- Fondos e identidad regional: siguen sin localizarse `ciudadela_B.png`, `aldenbrock_C.png`, `puerto_ballenar_B.png`, `lumensia_C.png`, `caleta_rovena_C.png` y `bahia_wyndmere_B.png`. Las letras de selección y descripciones textuales no sustituyen esos diseños auténticos. Plaza, botica de Old Nessa, fondos regionales y uniformes institucionales siguen pendientes.
- Sacerdote y Nerea: las fichas requieren completar referencias regionales/institucionales antes de fijar símbolos de su ropa. No convertir a Aldous ni La Predicadora en sus diseños definitivos.
- Bocetos infantiles del bestiario: existe la propuesta escrita y el maestro pictórico de monstruos (Mira/Kael), pero no se ha localizado un maestro visual aprobado del acabado de dibujo infantil.
- Ilustraciones de caída del puente, rescate y entrega del Don: faltan referencias maestras específicas de ilustración para cumplir el paquete de producción de su categoría. No usar un fondo urbano como sustituto de esa aprobación.
- Variantes asimétricas de exploración y personajes secundarios fuera de esta tanda: todavía pendientes; sus fichas deben precisar el diseño específico, orientación y símbolos aplicables antes de generar cada recurso.

Se solicitaron las rutas de los emblemas y de los maestros de bocetos/ilustraciones mientras continúa el trabajo independiente. La [regla dorada](../REGLA_DORADA_IMAGENES.md) exige: «Hasta tenerlo, ese recurso no se genera». No se inventan emblemas ni se elevan borradores a referencias maestras.

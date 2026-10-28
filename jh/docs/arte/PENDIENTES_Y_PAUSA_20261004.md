# Pendientes y punto de reanudación — 4 de octubre de 2026

## Alcance actualizado — 5 de octubre de 2026

Gerardo limitó el trabajo a dejar lista **la demo hasta la pelea con Destigio al cumplirse los 30 días en Ciudadela, inclusive**. El encuentro de cierre queda confirmado. El contenido posterior queda aplazado. Los pendientes generales de este documento deben filtrarse por su necesidad real para ese recorrido; no completar todas las regiones ni todas las categorías del juego por defecto. Conservar las entregas ya integradas. Al preparar la demo, verificar el disparador de los 30 días, el flujo del combate y el cierre jugable. Esta actualización sustituye el alcance general anterior; no autoriza una tanda concreta de imágenes por sí sola.

Estado vigente al cerrar el 2026-10-05: **trabajo detenido por hoy a petición de Gerardo**. El ataque y los rescates autorizados quedaron implementados; ocho imágenes y campanadas integradas. Entrega y límites de validación: [asalto](../ENTREGA_ASALTO_20261005.md). Esperar a que Gerardo retome; la lista general de otras regiones permanece aplazada.

## Pendientes de la demo para la próxima sesión

- [x] Avenida principal con fondo propio de día/noche, distinto de la plaza.
- [x] Ataque del día 30, campanadas, separación del equipo y exploración bajo ataque.
- [x] Rescates con reloj de diez minutos, encuentros al moverse y evacuación al templo/monasterio.
- [x] Guardianes elementales, recuperación de compañeros y combate junto a Gorrak en el Coliseo.
- [x] Dragón con misión previa y retirada con vida; llegada posterior llevando a Destigio.
- [x] Destigio con capucha, plaza destruida y cuatro criaturas: ocho artes nuevos integrados.
- [x] Combate final con secuaces limitados, condiciones de Luz/Sombra y diálogo de Sable.
- [x] Holy, secuestro de Ysolda, despertar con Mira/Nerea, consecuencias y guardado de fin de demo.
- [x] Lint sin errores y QA nativa Luz/Sombra; pausa del reloj y expiración en batalla verificadas.
- [ ] Recoger el playtest de Gerardo y ajustar dificultad/duración: aún no se certifican dos minutos por guardián ni que salvar a todos sea apenas posible.
- [ ] Gerardo define quién muere y quién queda herido; actualmente los no rescatados quedan gravemente heridos con destino pendiente.
- [ ] Revisar y resolver los fallos concretos que Gerardo reporte durante la prueba de Ciudadela.
- [ ] Revisar los diseños propios todavía pendientes de sacerdote/Nerea para la demo; sus recursos actuales no se declaran diseños definitivos.

No avanzar regiones posteriores, bestiario infantil ni ilustraciones generales sin una nueva petición. No repetir los artes ya terminados.

## Trabajo terminado que no debe repetirse

- Actualización 2026-10-05: avenida principal con fondo propio de día/noche, integrado en `game/45_avenida_principal.rpy`; tarde conserva el filtro compartido. Dos PNG adicionales. Ficha y prompts: [avenida principal](AVENIDA_PRINCIPAL_20261005.md). Esta entrega solicitada no significa reanudar toda la lista de producción anterior.

- Poses de combate de Kael, Mira, Dorian, Sable, Wren, Elyra y Theron: 26 PNG seleccionados, integrados y probados. Ver [primera tanda](produccion_20261004/ESTADO.md).
- Casa de Karmilla, exterior e interior, día/noche: cuatro PNG.
- Plaza de Ciudadela y botica de Old Nessa, día/noche sin banderas: cuatro PNG. La botica ya no contiene una persona pintada. Ver [registro](produccion_sin_banderas_20261004/ESTADO.md).
- Puerta norte, muralla, barrio de refugiados, taberna, herrería, templo, biblioteca, monasterio, coliseo, gremio, camino de entrada y muelle: 24 PNG, día/noche. El muelle conserva su uso compartido con Ballenar. Ver [cierre de Ciudadela](ciudadela_acuarela_20261004/ESTADO.md).

Total de estas tandas históricas: **58 PNG seleccionados e integrados**; añadir los dos de avenida y los ocho del asalto: **68 PNG** en estas entregas acumuladas. Los originales se conservan. No equivale a haber terminado todo el arte del juego.

Última comprobación: lint Ren’Py 8.5.3 sin errores, con avisos anteriores de im.Crop; regresión de octubre con salida 0. Gremio, camino y muelle revisados en capturas nativas de día/noche. Guardados de QA aislados en `/tmp/jh-qa-revision`. Código de integración: `game/43_arte_retornado.rpy` y `game/44_ciudadela_acuarela.rpy`.

## Trabajo que falta

| Área | Acción pendiente | Material o comprobación necesaria |
|---|---|---|
| Fondos restantes | Revisar escenarios de Aldenbrock, Ballenar y demás regiones; unificar los que lo necesiten al acuarela aprobado, retirar banderas en los recursos que se produzcan y preparar las variantes horarias pertinentes. | Comprobar uso real del alias, descripción canónica, composición original y maestro de fondos por recurso. Lista de candidatos debajo. |
| Personajes secundarios | Completar y producir diseños propios del sacerdote de Ciudadela y Nerea; revisar los demás secundarios fuera de la tanda terminada. | Fijar descripción física y vestuario propios; completar referencias institucionales aplicables. No tratar Aldous ni la Predicadora como diseños definitivos de esos dos personajes. |
| Exploración | Inventariar y completar orientaciones, poses y expresiones que falten; conservar accesorios asimétricos. | Vincular cada variante a su diseño específico y comprobar qué usa el código. Las poses de combate terminadas no cubren automáticamente estas variantes. |
| Monstruos | Confrontar el catálogo vigente con sprites actuales y determinar cuáles necesitan diseño o variantes definitivas; producir y verificar los que correspondan. | `game/data/enemigos.json`, descripción por criatura y referencias revisadas de Mira/Kael. Los prompts históricos no certifican diseños aprobados. |
| Bestiario infantil | Preparar y producir los bocetos infantiles requeridos. | Falta localizar un maestro visual aprobado de ese acabado específico; no sustituirlo por sprites de combate. |
| Ilustraciones narrativas | Caída del puente, rescate y entrega del Don. | Faltan referencias maestras específicas de ilustración y fichas finales de cada escena. |
| Identidad visual | Recuperar logos auténticos si un recurso futuro necesita símbolos. | Archivos regionales enumerados debajo; no inventar heráldica. Su ausencia no bloquea fondos sin símbolos. |
| Verificación final | Revisar presentación de tarde en la navegación normal, convivencia con sprites/UI y consistencia del resto de fondos; repetir lint y QA tras futuras integraciones. | Las capturas de la pantalla QA verifican el alias de hora; no comprueban por sí solas el filtro global de tarde. La regresión pasada no certifica toda la campaña ni su balance. |
| Registros históricos | Reconciliar estados antiguos de selección/QA e inventario al cerrar próximas tandas. | Algunos JSON aún dicen «pendiente de QA ampliada» pese a la QA posterior; consultar los ESTADO y resultados finales antes de repetir trabajo. |

## Fondos del inventario anterior aún por revisar

Esta lista es la diferencia entre el inventario histórico y los 16 escenarios completados. **Son candidatos de revisión, no una orden de regenerar todos**: primero comprobar uso vigente, duplicados, variantes de revisión y necesidad artística. El inventario no se ha actualizado exhaustivamente en esta pausa.

- `game/images/bg/bg_academia.png`
- `game/images/bg/bg_bahia_wyndmere.png`
- `game/images/bg/bg_bosque_gris.png`
- `game/images/bg/bg_boticaria_interior.png`
- `game/images/bg/bg_boticaria_revision.png`
- `game/images/bg/bg_caleta_rovena.png`
- `game/images/bg/bg_casa_dorian.png`
- `game/images/bg/bg_casa_mira.png`
- `game/images/bg/bg_claro_entrenamiento.png`
- `game/images/bg/bg_coliseo_revision.png`
- `game/images/bg/bg_combate_bosque.png`
- `game/images/bg/bg_combate_ciudadela.png`
- `game/images/bg/bg_combate_cueva.png`
- `game/images/bg/bg_combate_final.png`
- `game/images/bg/bg_combate_puertas.png`
- `game/images/bg/bg_continente_olvidado.png`
- `game/images/bg/bg_cuartel_ballenar.png`
- `game/images/bg/bg_escuela_interior.png`
- `game/images/bg/bg_extenia.png`
- `game/images/bg/bg_forja_interior.png`
- `game/images/bg/bg_habitacion_kael.png`
- `game/images/bg/bg_huerto_plantacion.png`
- `game/images/bg/bg_lumenia.png`
- `game/images/bg/bg_mercado_ballenar.png`
- `game/images/bg/bg_playa_ballenar.png`
- `game/images/bg/bg_plaza_aldenbrock.png`
- `game/images/bg/bg_puente_troll.png`
- `game/images/bg/bg_puerto_ballenar.png`
- `game/images/bg/bg_quazelia.png`
- `game/images/bg/bg_quazelia_bunker_entrada.png`
- `game/images/bg/bg_slevferia.png`
- `game/images/bg/bg_sotano_bram.png`
- `game/images/bg/bg_taberna_ballenar.png`
- `game/images/bg/bg_templo.png`
- `game/images/bg/bg_templo_ballenar.png`

## Referencias pendientes y reglas al retomar

Logos no localizados según la preproducción anterior: `ciudadela_B.png`, `aldenbrock_C.png`, `puerto_ballenar_B.png`, `lumensia_C.png`, `caleta_rovena_C.png` y `bahia_wyndmere_B.png`. No se repitió una búsqueda exhaustiva durante esta pausa. Gerardo indicó omitir banderas y estandartes; conservar esa instrucción para la continuación.

Fondos: maestro `docs/arte/BG_CANONICO_CIUDADELA_PLAZA_DIA.png`, acabado acuarela/anime. Personajes y monstruos: diseño original inspirado en Overlord, acabado y textura de `game/images/sprites/mira_capas/base.png` y `game/images/sprites/prota1.png`. Revisar visualmente y adjuntar referencias concretas; completar ficha y prompt antes de generar. Aplicar [regla dorada](REGLA_DORADA_IMAGENES.md).

Las fichas antiguas de plaza, botica y casa de Karmilla quedaron superadas por las entregas finales. Los bloqueos antiguos de logos no deben trasladarse a fondos expresamente sin símbolos. Las carencias de maestros del bestiario infantil y de ilustración siguen pendientes según los registros consultados.

## Primer paso al reanudar

Leer este documento y [la entrega del asalto](../ENTREGA_ASALTO_20261005.md). Empezar por los resultados del playtest de Gerardo, el balance de los rescates y sus decisiones sobre consecuencias. Si se solicita nuevo arte, completar fichas y referencias antes de producir. No reanudar automáticamente el inventario general ni rehacer los recursos terminados.

Fuentes: [inventario histórico](INVENTARIO_RECURSOS_ACTUALES.json), [preproducción](PREPRODUCCION_20261003.md), [fichas iniciales](fichas/TANDA_01.md) y los tres registros de entrega enlazados arriba. Este documento establece el punto actual de continuidad cuando las notas históricas difieran.

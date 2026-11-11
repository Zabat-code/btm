# Perrin y Lía · estudiantes viajeros

## Autoridad y estado

El autor pidió desarrollar a los estudiantes reales de la aldea como viajeros con historia progresiva. Se conserva el hilo preexistente de Ciudadela/Ballenar y separación Lumensia/Extenia; no se crea otra pareja genérica ni se usa Lía de Quazelia (`lia_quazelia`). Perrin y Lía de Aldenbrock conservan `perrin`/`lia` y sus imágenes originales. La escena redactada es implementación narrativa revisable: detalles de cuadernos, cuentas y horarios no se declaran nuevos hechos ratificados por el autor.

Corte 2026-10-31T18:34:16.888343-04:00: ITINERARIO FUNCIONAL INTEGRADO tras cierre de tramo A10. No equivale al cierre de todas las ciudades, aprobación de arte o campaña completa.

## Flujo implementado y acceso real

1. Ciudadela, `ciudadela_plaza`, de día: preparar el viaje. El entusiasmo metódico de Perrin y la atención práctica de Lía contribuyen al plan; nadie pide que Kael les pague los pasajes.
2. `playa_ballenar`, un día posterior: revisan observaciones, no se conceden automáticamente tres especies nuevas. Hay una pausa de viaje sin pareja/romance impuesto.
3. `muelle_ballenar`, otro día posterior: aparecen las reservas equivocadas. Perrin sale hacia Lumensia y Lía hacia Extenia. El grupo puede transmitir noticias, no resolver mágicamente la separación.
4. `lum_archivo`: visita a Perrin. Sólo se afirma haber visto a Lía si la visita de Extenia realmente está registrada.
5. `ext_taberna`: visita a Lía, con la misma condición para noticias de Perrin. No se le asigna consumo de alcohol.

La espera de al menos un día entre desplazamientos es una convención de implementación revisable, no una regla universal nueva de transporte. Sus ubicaciones se calculan globalmente, no se eligen según la ciudad del jugador. Volver a pulsar el mismo evento no adelanta etapas. Se respetan noche, muerte/cautividad y prioridad de combate/asalto/historia principal.

El botón de historia usa las acciones reales del nodo. En lugares con espacio se muestran los estudiantes. Si no caben ambos sin desplazar personal/quests existentes, no se muestra medio dúo: el botón sigue disponible y la conversación representa juntos a ambos con el compositor de tres actores. El muelle de Ballenar conserva así a sus tres habitantes anteriores.

## Conversaciones y economía conservadas

Los controladores reales de conversación de campaña/Ciudadela despachan a su visita contextual. Se preservan los trueques de Perrin y Lía, con cantidades/valores y backend anteriores. La salida del menú tiene un valor explícito y cierra correctamente la conversación persistente; salir de un trueque no fuerza otra etapa de historia.

No hay una segunda cámara, nuevas entradas gratuitas de bestiario, oro, EXP o niveles regalados. El guion deja anotaciones de diario, no transforma descripciones dudosas en especies descubiertas. La cámara inicial sigue en su encuentro de escuela existente.

## Estado y guardadas

`estudiantes_viajeros_estado` guarda etapa, último día de traslado, escenas vistas y una marca de reunión heredada. Se incluye en el registro de progreso portable real y usa contenedores revertibles en el adaptador. Importar/cargar no ejecuta las escenas por sí mismo ni fija fechas inventadas.

Contadores viejos 0–3 pueden conservar su avance conocido sin fabricar día histórico. Si una guardada vieja ya acredita la reunión de cuatro o más encuentros, conserva la rutina heredada: no se los separa de nuevo ni se vuelve a representar el viejo milagro escolar. Para partidas nuevas NO se fija aquí una ubicación de reunión definitiva como canon. Los dos contactos quedan disponibles sin que desaparezcan del mundo.

## Pruebas y límites precisos

- 16 pruebas puras finales y lint de cierre exit0; siguen avisos generales del proyecto y prioridades init altas.
- ES: cinco botones reales de historia, cinco escenas, repetición estable, un save/load nativo observable y captura portable con el campo. Un suplemento separado prueba la entrada/retorno de trueques desde ambos controladores; no repite las escenas intactas por un arreglo posterior limitado al menú NPC.
- EN: ruta completa dirigida con cinco botones, cinco escenas, save/load1, portable y los cinco clics de menús NPC (entrada/salida del trueque y despedida de la conversación persistente).
- Inventario, cámara, oro, EXP y nivel permanecen iguales en los recorridos. Se comprueban ausencia nocturna, muerte y conservación de reunión vieja.
- Son fixtures con nodos/días/etapa preparados: NO recorrido natural desde partida nueva, balance ni certificación de saves publicados.

Las capturas muestran texto y caras legibles, BG apropiado y separación de actores. Los perfiles existentes dejan estudiantes en encuadre de busto y Kael más entero; no se declara encuadre corporal uniforme ni aceptación artística del autor. En EN siguen deudas generales como Día/Herramientas/Muelle, del bloque A21.

## Fuentes y evidencia

Código: `game/99_estudiantes_viajeros_20261031.rpy`, `game/python-packages/estudiantes_viajeros.py`, `estudiantes_guion.py`, y dos inserciones focales en `36_ciudadela_vidas_y_misiones.rpy`/`68_campana_arcos.rpy`. El label viejo se redirige con validación de contexto, sin borrarlo.

Cierre, baseline y pruebas: `/home/gerardo/.hermes/work/braviestale-cierre-20261031/A10-estudiantes/CIERRE-TRAMO.json`. Aplicación: `/home/gerardo/.hermes/work/braviestale-cierre-20261031/A10-estudiantes/APLICACION.json`. Smoke importa el módulo efectivamente instalado: SMOKE-INSTALADO.json. No PNG nuevos, cambios B, publicación o reinicio de partida visible.

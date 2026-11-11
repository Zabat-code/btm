# Termas de Ballenar · encargo confirmado y candidato técnico

## Confirmado por el autor
Termas cerradas hasta rescatar al propietario retenido por la secta. El nombre propio del dueño no está confirmado. Brígida (`vec_bal_bela`) es la registradora existente: no se crea otra Brígida.

## Implementación candidata, NO aplicada al original
Se prepararon aviso en `bal_camino`, consulta en `bal_registro`, conversación específica tras abrir `wyn_base_celdas`, regreso y reapertura. El flag general de sanadores NO acredita automáticamente rescate del dueño. Una guardada heredada admite confirmación presencial con dueño/registradora y liberación general comprobada; deja desconocida la fecha histórica de rescate, sin inventarla.

El servicio candidato explica antes de aceptar: 2 monedas, una tanda y recuperación incremental/topada de 25% de PV/PM máximos para protagonista/compañeros seleccionados vivos y conscientes. No reanima KO, no borra veneno ni otros estados, no cura diagnósticos narrativos ni resucita. Precio, intervalo y porcentaje son balance de implementación revisable, no lore ratificado. Cancelar es gratis. La API antigua de fatiga mantiene el valor en cero: no se vende una reducción ficticia de fatiga.

## Pruebas y límites
17 pruebas puras; lint Ren’Py 8.5.3 exit0 con advertencias globales. Recorridos dirigidos ES/EN: 20 acciones reales de pantallas/Return, 16 elecciones y 2 cargas durante el descanso, sin segundo cobro, recuperación ni tanda. Se jugó el diálogo común de celdas y después el del dueño; se prepararon cambios de nodo/día, NO se recorrió el viaje natural ni combate/campaña completa. Captura portable real verificada.

## Arte pendiente y decisión de integración
NO hay interior termal aprobado. Se utilizó un proxy exterior declarado sólo en QA. El propietario está presentado sólo por texto, no por sprite aceptado. La captura de rescate reveló que el nodo existente de celdas usa un templo luminoso: ambientación incorrecta, no aprobada por pasar el diálogo. Se mantiene `TERMAS_ARTE_APROBADO=False` y no se copió ninguna fuente A13 al original. No declarar termas terminadas/jugables en producción.

Evidencia local: `A13-termas/CIERRE-TRAMO.json` en la raíz de coordinación. Las propuestas aprobadas 01–12 y siete informes nuevos son entregables independientes pendientes.

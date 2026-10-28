# Croquis de la columna principal

[Inicio](README.md)

**Estado:** plan de implementación documental, sin código. La secuencia procede del autor; nombres de estados y variables aquí son propuestas técnicas.

## Contrato de cada etapa

Cada etapa debe definir: entrada, objetivo de diario, nodos y escenas, ramas por disponibilidad, evidencia adquirida, condición de salida y destino. Cambiar de etapa por un hecho concreto, no por consumir diez/quince días arbitrarios. Escenas y recompensas irrepetibles necesitan cierre persistente; volver a una ciudad no debe reiniciar su capítulo.

## Secuencia y piezas necesarias

| Etapa propuesta | Entrada y objetivo | Piezas que faltan | Salida comprobable |
|---|---|---|---|
| recuperacion_ciudadela | Tras despertar; sanar y escuchar noticias | Continuación después del cierre demo; estado de heridos, escena sacerdote/Nerea y aviso puente/soldados | Recuperación y ruta de aldea disponibles |
| regreso_aldea | Investigar soldados y posible Ysolda | Acceso por puente; aldea destruida; Miranda no abre si Mira murió; Nadia; Karmilla disculpa/advertencia | Pista de Morwena y objetivo Ballenar |
| caballeros_bram, rama paralela | Investigar desapariciones con Bram | Reutilizar arco sin forzarlo; decisión Bram/Thrain y consecuencia de trabajo | Contacto para palacio, o rama sin contacto |
| ballenar_investigacion | Obtener barco y hablar con jefe sabio | Nodo principal, entrega barco, conversación y secuestros | Pista reunión en ciudad natal de Wren |
| secta_preparacion | Investigar reunión | Emboscada con sanadoras disponibles; ropa, mapa, información para respuestas | Acceso a infiltración |
| secta_infiltracion | Mezclarse con fieles | Pistas observables, respuestas, llegada Morwena, sospecha por Karmilla | Escapa todo grupo o lista explícita de cautivos |
| secta_base | Encontrar mapa y llegar isla de Sable | Localización mapa, retirada sectaria, base con sectarios/monstruos; rama Sable/Marek | Rescate si corresponde, Morwena derrotada, diario conduce a científico Extenia |
| extenia_palacio | Entrar e investigar | Bram/Thrain o uniformes; derrota soldados→calabozo; príncipe y armas; diario laboratorio; Dorian/Héctor opcional | Encuentro Destigio y pistas de objetivo |
| rey_escape | Seguir a Destigio | Espiar, anillo, ruido, dirigible; combate rey/quimera; Cedric; cloacas | Regreso al barco y rumbo confirmado |
| naufragio | Perseguir por Pacífico | Tormenta, acción heroica Gorrak, política inventario y supervivientes | Kael llega a Quazelia; dispersión registrada |
| quazelia_reunion | Reunir supervivientes y explicar peligro | Traducción, interrogatorio/prueba, diarios y reconocimiento destino, brújula | Ayuda obtenida y curso disponible |
| quazelia_curso | Aprender vuelo durante una semana | Curso tardes Kael; Theron opcional; reposición necesaria; actividad mañanas | Kael piloto y avión habilitado |
| mundo_abierto | Resolver pendientes y decidir expedición | Menú plazas/botón/Theron, destinos habilitados, diálogos; una tanda por vuelo | Jugador elige Continente Olvidado |
| continente_final | Alcanzar laboratorio y enfrentar Destigio | Punto de llegada, recorrido, contenedor Ysolda; tres fases y acceso a daño viable | Destigio debilitado; Ysolda recupera conciencia |
| despedida | Holy y destrucción | Holy sobre cuerpo compartido, derrumbe, escape, humo/discurso, despedida Kael | Destigio destruido y Ysolda muerta, una sola vez |
| cierre | Créditos y elección | Epílogos coherentes, nuevo juego o continuar; adaptar reunión | Menú funcional sin reinicio prematuro |

Los cinco templos/tomos, magia definitiva, cura de Alindras y arcos personales son líneas paralelas que se abren según acceso. No imponer cinco nuevos capítulos entre la secta y Extenia. Método de cura y acceso a Alindras sin Elyra aún por concretar.

## Estado mínimo propuesto, todavía inexistente

Reutilizar flags existentes cuando representen el mismo hecho; no duplicar bram_herrero_real, morwena_derrotada, ysolda_muerta, destigio_muerto ni arcos resueltos con otro nombre.

| Registro propuesto | Contenido | Para qué hace falta |
|---|---|---|
| campana_etapa | Una etapa de la tabla | Fuente única para saber dónde va la historia |
| campana_version | Versión del esquema | Migrar guardados sin inferir etapa por días |
| continuidad_personajes | Disponible/herido/cautivo/disperso/muerto, con causa y etapa cuando aplique | Evitar que un reclutado muerto participe; integrar caidos sin igualarlo a muerte |
| secta_infiltracion | Pistas, disfraz, sospecha y resultado | Captura condicional según actuación |
| companeros_capturados existente | IDs reales, no «los dos» sin identificar | Rescate, exclusión temporal y recuperación sin revivir muertos |
| barco_estado | Obtenido/operativo/destruido; capitán | Evitar acceso al barco tras naufragio |
| naufragio_estado | Supervivientes/ubicaciones, bajas, objetos conservados/perdidos | Reunión y pérdida controlada |
| quazelia_curso | Día de inicio, tardes cursadas, lecciones vistas | Semana global coherente y curso sin repetir tardes |
| avion_estado | Acceso, Kael capacitado, plaza actual y destinos | Viaje persistente independiente de Theron |
| tomos_obtenidos | Cinco elementos distintos | Reconocer colección sin confundirla con victoria de espíritus |
| conocimientos_campana | Pistas leídas/hechos conocidos | Distinguir lo que sabe el jugador, personaje y mundo |
| final_estado | Fase combate y escenas ya cerradas | Guardar/cargar, evitar repetir muerte/recompensa |

No crear todos los registros por anticipado si puede bastar una flag existente. Determinar ubicación y autoridad exactas antes de implementación. Capturado y disperso son estados temporales; muerto es permanente; caido sigue siendo mecánica de salud.

## Datos y recursos que habrá que preparar

- Catálogo de destinos: ciudad, plaza real, nombre visible, disponibilidad y punto final no urbano. Varias regiones antiguas tienen un único nodo o conexiones vacías; no afirmar que sus plazas existen.
- Tabla de escenas por etapa/compañeros, con sustituciones o narración cuando falten interlocutores. Máximo dos compañeros activos, pero no perder el resto de supervivientes por omisión.
- Contenido de diario: objetivo principal y evidencia; misiones paralelas separadas, con destinos accesibles y recompensas únicas.
- Inventario narrativo: ropa sectaria, mapas, diario Morwena, registros Destigio, brújula y tomos. Revisión de capacidad/uso y política naufragio.
- Lista de fondos, sprites y combates faltantes por escena. Primero auditar assets; barco ya tiene tres fondos registrados. No producir arte ni inventar símbolos en esta fase.
- Tres fases finales: forma, ataques, efectos, inmunidad, vías de daño y transición que preserve recursos según decisión de diseño.

## Orden de implementación futura

1. Resolver estado heredado al salir del asalto y separar cierre demo de continuación JH.
2. Implementar solo recuperación→puente→aldea→Ballenar como primer incremento jugable.
3. Investigación/infiltración/base Morwena, con y sin captura.
4. Extenia, acceso/calabozo, diarios, rey y cloacas.
5. Barco/naufragio, Quazelia y curso.
6. Avión y destinos; conectar secundarias y templos ya diseñados.
7. Final, despedida, créditos y continuación.
8. Comprobar migraciones y ramas entre incrementos; no reconstruir demos sin nueva instrucción.

## Verificación futura necesaria

Recorrido principal con grupo completo y con compañeros ausentes; heridos del asalto; partida demo-end antigua; infiltración exitosa/fallida; captura con menos de dos; ingreso con Bram, Thrain o uniformes; derrota soldados sin Game Over; avión con/sin Theron; naufragio sin perder pistas necesarias; cada Don puede superar Lucifer; Ysolda y Gorrak no reaparecen vivos; viaje gasta una tanda y cancelar ninguna; continuar no repite créditos ni contradice muertes.

Son casos de aceptación futuros. No se ejecutaron ni se añadieron pruebas en esta entrega.

## Preguntas pendientes, sin bloquear este croquis

Cómo se resuelven heridos graves de la demo; identidad del sabio; escena concreta de prueba quazeliana; qué inventario se pierde; presencia garantizada de Gorrak; captura con menos de dos; acceso/cura de Alindras sin Elyra; cronología de continuar tras créditos. La columna ya puede planificarse sin inventar sus respuestas.

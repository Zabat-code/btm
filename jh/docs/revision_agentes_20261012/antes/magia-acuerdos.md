# Entrega de magia y progresión · 12 octubre 2026 UTC

Autorización vigente: aplicar los acuerdos de magia y progresión a JH. Esta entrega supera las restricciones históricas de solo analizar o solo ajustar Wren. No se reconstruyeron demos. El compañero/recompensa de Kael queda **excluido y pendiente**, sin borrar ni desactivar contenido existente.

## Implementado

- **Disipar:** vacía todos los estados positivos y negativos del objetivo válido, sus fuentes y contadores iniciales; cancela la preparación mágica `rep_carga`. Sin límite de tres. Conserva el coste y selección de objetivos del repertorio existente; no borra decisiones narrativas ni recompensas.
- **Proteger (`escudo`):** mitad del daño recibido, mediante el mismo mecanismo de recepción que Defender; no duplica la reducción al coexistir ambos. Se retiró el antiguo aumento de defensa física. Incluye daño mágico y periódico; conserva redondeo entero y mínimo de un punto para daño positivo. Coraza y Santuario conservan sus mecanismos y pueden combinarse con Proteger.
- **Estados y protección:** el caso confirmado de probabilidad 50% pasa a 30% con Proteger. Las demás probabilidades se conservan. Se aplica sobre la probabilidad calculada por el motor, después de ajustes existentes de jefe/afinidad; NO es una regla universal de multiplicar por 0.6. Defender por sí solo no modifica probabilidades. Sigue pendiente definir el orden canónico y la función general para otras tasas.
- **Debilitamientos:** Debilidad reduce ATK a dos tercios; Vulnerable reduce DF a dos tercios y pierde el antiguo incremento adicional de daño físico; Maldición reduce MAG a dos tercios; Calor reduce MDEF a dos tercios. Duración forzada a tres acciones del afectado conforme al contador existente. Se conserva redondeo entero. Pendiente confirmar si «tres turnos» significa tres acciones o tres rondas completas; no se creó un contador universal nuevo.
- **Wren:** invocación de Luz de apoyo, 24 PM, poder 12 y multiplicador 0.25, hasta los dos primeros enemigos vivos de la formación. Daño mínimo de 1 en objetivos no inmunes ni absorbentes para evitar cero por redondeo. Cura a todo aliado vivo: base 10% de PV máximos + 0.85 Sabiduría, con bonificaciones de arco y Bendición existentes. No reanima ni limpia estados; respeta topes de PV. No consume PM si no hay objetivo válido. Puede obtenerse al vencer al espíritu antes de Holy; la visita narrativa conserva el collar y su contenido de Ralf.
- **Holy de Wren:** aprendizaje por nivel 56, 30 PM, un enemigo, Luz, poder 58 y multiplicador 2.8. La visita ya no concede Holy. Nivel 56 recupera una referencia tardía existente, y potencia 2.8 usa la escala de ofensivas supremas para separar su función del apoyo; ambos son provisionales. No se exige vencer al espíritu para el aprendizaje por nivel. Guardados antiguos que ya concedieron Holy por visita conservan ese acceso.
- **Templos normales:** espíritu elemental si el Don de Kael no coincide; dios antiguo contenido si coincide. Diarios y menú elemental comparten la selección. No se convirtió el ejemplo 40/45 en una regla de niveles. La prueba del Don mantiene el umbral previo de nivel 50, provisional.
- **Recompensa de Kael:** al ganar su prueba recibe invocación/definitiva existente, bendición +2 del atributo elemental una sola vez y magia especial del Don propio; en Luz es Holy. Especiales: 30 PM, poder 58, multiplicador 2.8, un objetivo. Fuera de Luz los nombres neutrales y parámetros son provisionales; no constituyen un diseño canónico definitivo. Las recompensas preexistentes de otros personajes se conservaron, sin crear nuevos beneficiarios.
- **Post-game:** tras la bandera de derrota de Destigio, el diario presenta al dios verdadero con prioridad sobre la prueba contenida. Espíritus, prueba y verdaderos tienen estadísticas y repertorios distintos. Verdaderos acceden al catálogo elemental completo actualmente disponible, descarga grupal, apoyo y selección de otras magias; Disipar/Silencio cancelan la preparación anunciada. Esto no equivale a un repertorio divino original aprobado por el autor: ese diseño sigue pendiente.
- **Kael Sombra:** acceso en nodos del Continente Perdido exclusivamente con Don de Sombra, nivel 50 y prueba aún no ganada. Otros Dones no habilitan esa batalla. Se mantiene su reflejo negro, ojos amarillos y contornos blancos, y fondos de bosque/cueva/continente existentes. Cambian según PV, por lo que un golpe grande puede omitir una fase visual; pendiente pulir esa presentación sin introducir barreras de PV arbitrarias.
- **Guardados:** versión de reglas nueva y migración después de cargar; conserva Holy legado y reconoce pruebas del Don ya ganadas para dar acceso a la especial sin repetir el combate. No elimina inventario, collar, compañeros ni recompensas anteriores.

## Valores de encuentros: provisionales

| Modo | PV | PM | ATK | DF | AGI | MAG | MDEF |
|---|---:|---:|---:|---:|---:|---:|---:|
| Espíritu | 850 + nivel×10 | 80 | 35 + nivel//2 | 30 + nivel//3 | 28 + nivel//4 | 34 + nivel//2 | 28 + nivel//3 |
| Dios contenido | 2600 | 180 | 66 | 54 | 58 | 76 | 62 |
| Dios verdadero | 5200 | 260 | 92 | 78 | 72 | 105 | 88 |

Son bases anteriores a los modificadores existentes de dificultad; no niveles canónicos fijos. La prueba usa pulso de poder 10, multiplicador 0.7, 4 PM, apoyo de 8 PM y golpe físico contenido. El verdadero conserva el catálogo elemental y mayor potencia. Los dioses reutilizan por ahora la imagen del espíritu: **representación visual provisional**, no diseños divinos definitivos.

## Pruebas y límites

Un solo worker, ejecución aislada con prioridad baja (`nice -n 15`, `ionice -c 3`), sin GameShark y sin sobrescribir partidas del usuario. Evidencia y ejecución reproducible: `qa/ejecutar.sh`, harness `qa/qa_magia.rpy.txt`, `qa/resultado.json`, `qa/guardado-carga.txt`, `qa/lint.log`, manifiesto `qa/snapshot-script-sha256.json`. Resultado final: **PASS en 24 grupos de comprobaciones**; lint final sin incidencias (`qa/lint-final.log`). Guardado/carga nativo PASS. `qa/verificacion-snapshot-final.json` compara 202 scripts con el proyecto: cero diferencias. La partida nueva verifica el marcador de versión antes de preparar datos de prueba. Alcance previo comparado: ocho archivos de código/datos modificados, uno nuevo; los otros archivos del inventario previo permanecen iguales. El [informe del worker](qa/INFORME.md) contiene resultados finales, evidencia y advertencias. La cobertura no incluye un recorrido completo de campaña ni todos los guardados históricos del autor. No confundir pruebas funcionales con balance aprobado.

Medición inicial: 180 encuentros (5 elementos × 3 modos × niveles 45/65 × 6 semillas), Kael/Wren/Mira, sin equipo especial ni objetos: 120 victorias frente espíritus/pruebas y 60 derrotas frente verdaderos; sin timeout. Diagnóstico protector adicional: 60 encuentros de verdaderos, niveles 65/80, estrategia con Disipar a la carga, Santuario y Proteger: **15 victorias y 45 derrotas**. Luz 65: 5/6; Luz 80: 6/6; Fuego: 1/6 en cada nivel; Agua: 0/6 y 2/6; Tierra/Aire: 0/6 en ambos. La dificultad efectiva del proyecto es Fácil fija: factores HP 0.85, ATK 0.75, AGI 0.90 y estados 0.85. Las simulaciones corresponden al código anterior al último mínimo de 1 de Wren; los funcionales finales PASS incluyen dicho ajuste. Las simulaciones no usaron invocaciones, por lo que ese ajuste no afecta sus resultados. La prueba al nivel 45 se midió mediante constructor para comparar curvas: la entrada jugable sigue exigiendo nivel 50. No prueban que todos los grupos/equipos sean imposibles, pero sí una dificultad muy desigual que requiere revisión. **Balance post-game no cerrado**.

Holy supera ampliamente a la invocación ante defensas representativas; con MDEF extremadamente alta la fórmula mínima puede dejar Holy en 2 y la invocación en 1. No se alteró artificialmente el mínimo de Holy para garantizar una proporción universal. Sigue pendiente balance de defensas extremas, composición de equipo, recursos, resistencias y victoria por estrategias diversas.

## Referencia de Final Fantasy IV

Referencia mecánica: **Final Fantasy IV: The Complete Collection (PSP)**, su manual oficial de Square Enix: [manual](https://manuals.plus/square-enix/b004v98m1k-final-fantasy-iv-the-complete-collection-manual.pdf). Sirve para distinguir magia blanca, negra e invocaciones, funciones por personaje, selección individual/grupal y combate con estados. En JH esas funciones conviven con el Don elemental y apoyo mixto de Wren. Las reglas mitad de daño, 50→30 y reducción de un tercio son decisiones del usuario; no se atribuyen como valores exactos de FFIV. Copiar estadísticas no demostraría balance.

## Archivos y conservación

Proyecto: `/home/gerardo/Desktop/btm/jh`.
Respaldo previo: `/home/gerardo/Desktop/btm/jh/docs/magia_acuerdos_20261012/antes/`.
Inventario SHA-256 previo: `codigo_antes.json`; comparación de alcance: `CAMBIOS_CODIGO.json`.

Cambios de ejecución: `game/08_armas.rpy`, `game/09_combate.rpy`, `game/24_prueba_don_prota.rpy`, `game/26_templos_elementales.rpy`, `game/69_arcos_voces_autor.rpy`, `game/70_repertorio_combate.rpy`, `game/73_rituales_elementales.rpy` (contenido anterior de Wren preservado), nuevo `game/75_magia_acuerdos.rpy`; descripciones en `game/data/repertorio_20261011.json`. Registro vigente en `AGENTS.md`; wiki en `/home/gerardo/Desktop/Braviestale-Wiki`, fuente S128 y página `magia-acuerdos.md`.

Pendientes: regla general de probabilidades y significado de turnos; balance campaña/post-game y defensas extremas; nombres/diseño de especiales distintas de Holy; repertorio y arte exclusivos de dioses; continuidad visual de fases de Sombra; revisar diálogos antiguos para evitar sugerencias de Holy por visita. Excluido: compañero/recompensa de Kael, sin eliminar contenido. No se cerró la terminal del usuario: Hernesto debe revisar esta entrega antes del cierre.

[Volver al índice](README.md)

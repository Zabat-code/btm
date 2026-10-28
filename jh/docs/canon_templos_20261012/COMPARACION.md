> Documento histórico. Implementación posterior y límites vigentes: [entrega de acuerdos](../magia_acuerdos_20261012/ENTREGA.md).

# Canon de templos comparado con JH

La aclaración del autor distingue espíritu elemental, dios antiguo contenido durante la prueba y dios antiguo verdadero en post-game. Kael recibe una magia especial por su Don, Holy en Luz; Wren aprende Holy mucho más adelante por nivel. Disipar elimina beneficios y perjuicios. Se documentan las discrepancias sin cambiar la implementación.

## Canon confirmado

| Situación | Regla del autor |
|---|---|
| Templo normal, Don de Kael diferente | Aparece el espíritu del elemento. |
| Templo normal, Don de Kael igual | Aparece el dios antiguo contenido, con prueba y repertorio limitados. |
| Victoria | Se desbloquea la invocación y Kael recibe la magia especial del elemento; en Luz, Holy. No se añaden beneficiarios de invocación. |
| Wren y Holy | Aprendizaje tardío por nivel; nivel exacto por definir. |
| Post-game tras Destigio | Los templos presentan a los dioses antiguos verdaderos, con poder y repertorio completos. |
| Kael Sombra | Solo con Don de Sombra, en Continente Perdido. Ningún otro Don activa esa batalla. |
| Disipar | Quita todos los estados positivos y negativos, sin límite de tres. |

El ejemplo de niveles 40/45 no fija una fórmula, ni requisitos mínimos ni un salto de cinco niveles.

## Comparación de la implementación

| Punto | Estado actual y discrepancia | Referencia |
|---|---|---|
| Selección espíritu/dios | El diario compara su elemento con player_don y llama al espíritu o a la prueba de Kael. La bifurcación principal coincide. Sin embargo, el menú antiguo de Luz todavía permite llamar al espíritu aunque Kael tenga Luz. | 73_rituales_elementales: ritual_diario_elemental; 26_templos_elementales: menu_espiritus_elementales |
| Dios de prueba contenido | La prueba habla de una deidad y usa 2600 PV, 180 PM y atributos propios, frente a los 850+nivel*10 PV del espíritu. Pero no tiene una IA/repertorio de prueba dedicado, utiliza el sprite del espíritu y exige nivel 50. No basta el nombre ni el aumento de atributos para representar al dios contenido. | 24_prueba_don_prota |
| Niveles | Combatiente toma store.nivel. Espíritu y dios no tienen niveles independientes 40/45 ni una diferencia propia. El nivel 50 es requisito actual de acceso, no una decisión nueva del autor. Todos esos números son implementación/balance, no ratificación del ejemplo. | 09_combate: Combatiente; 24_prueba_don_prota |
| Magia especial de Kael | Ganar activa prueba_don_completada, su definitiva genérica, la bendición y Don elemental. No entrega una magia especial separada por elemento ni añade Holy a Kael/Luz. No confundir Trascendencia del Don con la recompensa especial confirmada. Los nombres de las especiales restantes no se inventan aquí. | 24_prueba_don_prota; 19_progresion; 73_rituales_elementales; data/repertorio_20261011.json |
| Holy de Wren | init 920 propone nivel 56 y 30 PM, pero init 965 lo sustituye por nivel 1. Visitar al Espíritu de Extenia activa espiritu_luz_recompensa y anuncia Holy. El comportamiento vigente es aprendizaje por visita, no por nivel tardío; contradice el canon nuevo. | 70_repertorio_combate; 69_arcos_voces_autor: arcos_templo_luz |
| Invocaciones y beneficiarios | El código asigna recompensas a compañeros según ESPIRITU_RECOMPENSA y a Kael mediante prueba_don_completada; Wren conserva su variante de apoyo de 24 PM. La aclaración no confirma una nueva lista de usuarios de cada invocación. Se registra la asignación actual, sin modificarla ni convertirla en canon. | 26_templos_elementales; 73_rituales_elementales |
| Dioses verdaderos | Hay menú bloqueado hasta destigio_muerto y enemigos de 5200 PV/260 PM, con atributos superiores y absorción de su elemento. Se accede desde el hub post-game; el diario de cada templo no cambia automáticamente al modo verdadero. No hay repertorio/IA divina completos diferenciados: los enemigos se construyen sin perfil específico y siguen el comportamiento genérico. La pelea usa bg_templo y no define imagen propia. | 26_templos_elementales; 74_postgame_final; 18_enemigos_economia; 71_enemigos_tacticos |
| Kael Sombra | if player_don == 'sombra' es correcto, y el duelo aparta al grupo. No se invierte. Falta un disparador normal de campaña: la única llamada está en el diario del Don propio, y no existe diario de Sombra entre los cinco templos. La etiqueta tampoco comprueba que current_node esté en el continente; nombrarlo en el diálogo no valida la ubicación. | 24_prueba_don_prota; 73_rituales_elementales |
| Disipar | El ejecutor conserva los negativos y borra todos los positivos. No tiene límite numérico de tres, aunque una descripción antigua lo menciona. Debe cambiar en una implementación futura a eliminar ambos signos. La ambigüedad ya no está pendiente. | 70_repertorio_combate: ejecutar_magia, tipo disipa; data/repertorio_20261011.json |

## Pendientes para una implementación posterior

1. Unificar las entradas de cada templo para elegir espíritu, dios contenido o dios verdadero según Don y etapa; preservar las condiciones correctas de Sombra.
2. Crear repertorios/IA diferenciados para la prueba contenida y el poder completo de cada dios. Los niveles, atributos y costes concretos necesitan diseño y balance; no derivarlos del ejemplo 40/45.
3. Entregar las magias especiales a Kael según su Don, incluida Holy para Luz, sin inventar nombres ni repartir recompensas de compañeros por inferencia.
4. Reconciliar el aprendizaje tardío por nivel de Holy de Wren con la visita actual. Separar esa concesión de las otras consecuencias del arco y revisar compatibilidad de partidas; no borrar habilidades aprendidas ni tocar el collar/Ralf en esta entrega.
5. Conectar la prueba interior en el Continente Perdido con Don de Sombra como condición necesaria; impedir ese combate con los demás Dones.
6. Actualizar Disipar a todos los estados y su texto. Mantener separada la decisión de qué prepara/interrumpe un jefe: eliminar estados no define por sí solo nuevos efectos sobre cargas o guardias.
7. Ratificar la distribución de invocaciones solo cuando el autor la detalle; el punto del compañero de Kael sigue fuera del trabajo.

## Verificación y alcance

Comparación estática de etiquetas, funciones y prioridades init. No se ejecutaron nuevos combates, lint ni pruebas que escriban caché o partidas, porque el encargo es documental. Las pruebas anteriores de Wren siguen describiendo la implementación anterior y no validan el nuevo canon de Holy por nivel.

El manifiesto codigo_sha256_antes.json registra todos los archivos .rpy, .py y .json de game antes de la documentación. La comprobación posterior debe confirmar que no cambió ningún archivo de lógica ni datos. Cambios limitados a documentación de canon, wiki y anotación de autoridad en AGENTS.md.

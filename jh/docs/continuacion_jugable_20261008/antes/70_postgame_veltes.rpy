# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 70_postgame_veltes.rpy
#  Postgame: Quazelia, Búnker Veltes, criogenizados, Ree
# ════════════════════════════════════════════════════════════════

default postgame_activado = False
default bunker_veltes_abierto = False
default robots_derrotados = 0
default criogenizados_encontrados = 0
default materiales_veltes = 0

label postgame_veltes:
    scene bg_quazelia
    "Quazelia. La isla tecnológica."
    "Capitana Ree te busca."
    ree "El búnker Veltes sigue cerrado."
    ree "Hay algo adentro. Algo que necesita salir."
    ree "¿Vienes conmigo?"
    menu:
        "Sí, vamos.":
            $ postgame_activado = True
            jump veltes_entrada
        "Ahora no.":
            ree "Cuando quieras."
            return

label veltes_entrada:
    scene bg_quazelia_bunker_entrada
    "El búnker Veltes. Acero y silencio."
    ree "Theron, necesito que abras el panel."
    theron "Entendido."
    theron "El orden es: Theron, Mira, Wren, protagonista."
    "Theron ingresa el código. Mira presiona el segundo botón."
    "Wren conecta el cable. El protagonista gira la llave."
    "La puerta se abre. El grupo entra."
    "La puerta se cierra detrás de ellos."
    ree "No hay vuelta atrás. Vamos."
    $ flags["bunker_veltes_abierto"] = True
    $ agregar_diario("Entramos al búnker Veltes.")
    jump veltes_fase_1

label veltes_fase_1:
    scene bg_combate_cueva
    "Fase 1: Entrada. Robots guardianes patrullan."
    veltes "Intrusos detectados. No hay lugar más seguro que el búnker."
    $ enemigos = [
        crear_enemigo("Robot Guardia", 80, 20, 14, 10, 8, "tierra", "impacto", False, "goblin1"),
        crear_enemigo("Robot Centinela", 80, 20, 14, 10, 8, "tierra", "impacto", False, "goblin1"),
    ]
    call iniciar_batalla(enemigos)
    if not _return:
        jump game_over
    "El pasillo queda despejado."
    $ agregar_diario("Derrotamos a los robots guardianes.")
    jump veltes_fase_2

label veltes_fase_2:
    $ qsave_prejefe("Veltes")
    scene bg_combate_cueva
    "Fase 2: Laboratorio. Veltes habla por los altavoces."
    veltes "No entienden. El búnker los protege."
    "Un robot gigante se ensambla frente a ustedes."
    $ enemigos = [crear_enemigo("Robot Jefe", 180, 40, 20, 14, 10, "tierra", "impacto", True, "troll1")]
    call iniciar_batalla(enemigos)
    if not _return:
        jump game_over
    "El robot cae."
    $ agregar_diario("Derrotamos al robot jefe.")
    jump veltes_fase_3

label veltes_fase_3:
    scene bg_combate_cueva
    "Fase 3: Cámara Central. Veltes está en una pantalla gigante."
    veltes "Sistema de Veltes apagándose."
    veltes "Espero haya tenido un servicio memorable."
    veltes "Suerte y valor ahí afuera."
    "La pantalla se apaga. Las puertas se abren."
    "Aldeanos de Quazelia entran y se llevan al grupo."
    $ flags["veltes_apagado"] = True
    $ agregar_diario("Veltes se apagó.")
    jump veltes_criogenizados

label veltes_criogenizados:
    scene bg_quazelia
    "En la enfermería de Quazelia."
    "Cuatro criogenizados despiertan lentamente."
    "Uno habla en un idioma antiguo."
    theron "No lo entiendo. Es anterior a la Gran Guerra."
    "Los criogenizados necesitan terapia lenta."
    $ criogenizados_encontrados = 4
    $ agregar_diario("Cuatro criogenizados despertaron.")
    ree "Con los materiales que trajiste, puedo fabricarte armas nivel 10."
    menu:
        "Sí, fabrica lo que puedas.":
            "Ree fabrica un arma nivel 10."
            $ inventario["arma_nivel_10"] = 1
            $ agregar_diario("Ree fabricó un arma nivel 10.")
        "Todavía no.":
            ree "Cuando quieras."
    "El búnker queda abierto. El grupo sale automáticamente."
    $ flags["bunker_veltes_abierto"] = True
    $ flags["postgame_completado"] = True
    $ agregar_diario("El búnker Veltes quedó abierto.")
    return

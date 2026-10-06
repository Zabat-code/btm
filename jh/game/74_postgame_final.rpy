# renpy
# ════════════════════════════════════════════════════════════════
# BRAVIESTALE — 74_postgame_final.rpy
# Quimera del laboratorio, deidades y Dolor/Tristeza.
# ════════════════════════════════════════════════════════════════

label postgame_hub:
    if not flags.get("destigio_muerto", False):
        return
    scene bg_continente_olvidado
    "El mundo siguió adelante, pero todavía quedan cosas por resolver."
    menu:
        "Desafiar a las deidades":
            call menu_deidades_postgame
        "Volver al laboratorio de Destigio" if not flags.get("quimera_laboratorio_derrotada", False):
            call postgame_quimera_laboratorio
        "Explorar el lugar donde murió Destigio" if not (flags.get("dolor_derrotado", False) and flags.get("tristeza_derrotada", False)):
            call postgame_dolor_tristeza
        "Investigar Veltes" if not flags.get("postgame_completado", False):
            call postgame_veltes
        "Terminar el postgame":
            return
    jump postgame_hub

label postgame_quimera_laboratorio:
    $ qsave_prejefe("Quimera del laboratorio")
    scene bg_combate_cueva
    "El grupo vuelve al laboratorio de Destigio."
    "Una sección sellada sigue teniendo energía."
    theron "No toquen—"
    "Un mecanismo se activa."
    "La jaula se abre."
    "Una quimera incompleta despierta."
    $ _q = crear_enemigo("Quimera del Laboratorio", 4800, 180, 88, 70, 66, "sombra", "impacto", True, None)
    $ _q.mag = 82
    $ _q.mdef = 70
    $ _q.afinidades_elementales["sombra"] = "resiste"
    call iniciar_batalla([_q], "bg_combate_cueva")
    if not _return:
        return
    $ flags["quimera_laboratorio_derrotada"] = True
    $ agregar_item_limitado("nucleo_quimera", 1)
    $ agregar_diario("Derrotamos la Quimera encerrada en el laboratorio de Destigio.")
    return

label postgame_dolor_tristeza:
    $ qsave_prejefe("Dolor y Tristeza")
    scene bg_continente_olvidado
    "En el lugar exacto donde murió Destigio, el aire se vuelve pesado."
    "Lo que quedó no es Destigio."
    "Son dos presencias nacidas de todo lo que ese lugar acumuló."
    "Dolor."
    "Tristeza."
    $ _dolor = crear_enemigo("Dolor", 5600, 260, 96, 74, 70, "sombra", "impacto", True, None)
    $ _tristeza = crear_enemigo("Tristeza", 5100, 300, 78, 68, 76, "agua", "impacto", True, None)
    $ _dolor.mag = 92
    $ _dolor.mdef = 76
    $ _tristeza.mag = 104
    $ _tristeza.mdef = 84
    $ _dolor.afinidades_elementales["sombra"] = "resiste"
    $ _tristeza.afinidades_elementales["agua"] = "resiste"
    call iniciar_batalla([_dolor, _tristeza], "bg_continente_olvidado")
    if not _return:
        return
    $ flags["dolor_derrotado"] = True
    $ flags["tristeza_derrotada"] = True
    $ agregar_diario("Derrotamos a Dolor y Tristeza en el lugar donde cayó Destigio.")
    "Por primera vez, el cráter queda realmente en silencio."
    return

# renpy
# ════════════════════════════════════════════════════════════════
# BRAVIESTALE — 26_templos_elementales.rpy
# Espíritus elementales pre-final y deidades postgame.
# Sombra NO tiene templo.
# ════════════════════════════════════════════════════════════════

default espiritus_derrotados = {
    "fuego": False, "agua": False, "tierra": False, "aire": False, "luz": False
}
default deidades_postgame_derrotadas = {
    "fuego": False, "agua": False, "tierra": False, "aire": False, "luz": False
}

init python:
    ESPIRITU_RECOMPENSA = {
        "fuego": ("theron", "Pira Carmesí"),
        "agua": ("mira", "Glaciar"),
        "tierra": ("dorian", "Terremoto"),
        "aire": ("elyra", "Tempestad"),
        "luz": ("wren", "Holy"),
    }

    def templo_disponible(elemento):
        return elemento in ESPIRITU_RECOMPENSA

    def recompensa_espiritu(elemento):
        pid, nombre = ESPIRITU_RECOMPENSA[elemento]
        store.flags["espiritu_%s_recompensa" % elemento] = True
        agregar_diario("%s aprendió %s tras vencer al Espíritu de %s." % (pid.capitalize(), nombre, elemento.capitalize()))

label menu_espiritus_elementales:
    "Los templos guardan cámaras antiguas bajo sus altares."
    menu:
        "Templo del Fuego" if player_don != "fuego" and not espiritus_derrotados["fuego"]:
            call pelea_espiritu_elemental("fuego")
        "Templo del Agua" if player_don != "agua" and not espiritus_derrotados["agua"]:
            call pelea_espiritu_elemental("agua")
        "Templo de la Tierra" if player_don != "tierra" and not espiritus_derrotados["tierra"]:
            call pelea_espiritu_elemental("tierra")
        "Templo del Aire" if player_don != "aire" and not espiritus_derrotados["aire"]:
            call pelea_espiritu_elemental("aire")
        "Templo de la Luz" if current_node == "ext_templo" and not espiritus_derrotados["luz"]:
            call pelea_espiritu_elemental("luz")
        "Volver":
            return
    jump menu_espiritus_elementales

label pelea_espiritu_elemental(elemento):
    $ qsave_prejefe("Espíritu de " + elemento.capitalize())
    scene bg_templo
    "En el sótano del templo, algo antiguo despierta."
    $ _nombre = "Espíritu de " + elemento.capitalize()
    $ _e = crear_enemigo(_nombre, 850 + nivel*10, 80, 35 + nivel//2, 30 + nivel//3, 28 + nivel//4, elemento, "impacto", True, None)
    $ _e.mag = 34 + nivel//2
    $ _e.mdef = 28 + nivel//3
    $ _e.afinidades_elementales[elemento] = "resiste"
    call iniciar_batalla([_e], "bg_templo")
    if not _return:
        return
    $ espiritus_derrotados[elemento] = True
    $ recompensa_espiritu(elemento)
    "El espíritu se desvanece. Deja atrás una técnica elemental avanzada."
    return

label menu_deidades_postgame:
    if not flags.get("destigio_muerto", False):
        "Las deidades todavía no se manifiestan."
        return
    "Tras la muerte de Destigio, las deidades observan el mundo espiritual."
    "Quieren comprobar por sí mismas hasta dónde llegaron los mortales."
    menu:
        "Deidad del Fuego" if not deidades_postgame_derrotadas["fuego"]:
            call pelea_deidad_postgame("fuego")
        "Deidad del Agua" if not deidades_postgame_derrotadas["agua"]:
            call pelea_deidad_postgame("agua")
        "Deidad de la Tierra" if not deidades_postgame_derrotadas["tierra"]:
            call pelea_deidad_postgame("tierra")
        "Deidad del Aire" if not deidades_postgame_derrotadas["aire"]:
            call pelea_deidad_postgame("aire")
        "Deidad de la Luz" if not deidades_postgame_derrotadas["luz"]:
            call pelea_deidad_postgame("luz")
        "Volver":
            return
    jump menu_deidades_postgame

label pelea_deidad_postgame(elemento):
    $ qsave_prejefe("Deidad Suprema de " + elemento.capitalize())
    scene bg_templo
    "La presencia del templo cambia por completo."
    "La verdadera deidad de [elemento] toma forma."
    $ _nombre = "Deidad Suprema de " + elemento.capitalize()
    $ _e = crear_enemigo(_nombre, 5200, 260, 92, 78, 72, elemento, "impacto", True, None)
    $ _e.mag = 105
    $ _e.mdef = 88
    $ _e.afinidades_elementales[elemento] = "absorbe"
    call iniciar_batalla([_e], "bg_templo")
    if not _return:
        return
    $ deidades_postgame_derrotadas[elemento] = True
    $ agregar_diario("Superé la prueba postgame de la Deidad de %s." % elemento.capitalize())
    "La deidad acepta el resultado y desaparece."
    return

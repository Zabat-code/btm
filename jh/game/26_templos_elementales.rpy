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
        if pid == "wren":
            agregar_diario("Wren obtuvo su invocación de apoyo tras vencer al Espíritu de Luz. Holy se aprende por nivel tardío.")
        else:
            agregar_diario("%s aprendió %s tras vencer al Espíritu de %s." % (pid.capitalize(), nombre, elemento.capitalize()))

label menu_espiritus_elementales:
    if not flags.get("regreso_aldenbrock", False):
        return
    if current_node not in RITUAL_TEMPLOS:
        "Cada diario elemental te espera en su propio templo. Debes viajar allí y tocarlo."
        return
    call ritual_diario_elemental
    return

label pelea_espiritu_elemental(elemento):
    if flags.get("destigio_muerto"):
        call pelea_deidad_postgame(elemento)
        return
    if elemento == player_don:
        call prueba_don_protagonista
        return
    $ qsave_prejefe("Espíritu de " + elemento.capitalize())
    scene bg_templo
    "Tocas el diario del templo. Sus páginas te transportan al mundo primordial de [elemento]."
    $ _e = magia_crear_guardian(elemento,"espiritu")
    call iniciar_batalla([_e], "ritual_bg_"+elemento)
    if not _return:
        return
    $ espiritus_derrotados[elemento] = True
    $ recompensa_espiritu(elemento)
    "El espíritu te concede su bendición. Podrás invocarlo con Don elemental. El mundo del templo vuelve a rodearte."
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
    if not flags.get("destigio_muerto"):
        "La versión verdadera del dios solo aparece después de vencer a Destigio."
        return
    if deidades_postgame_derrotadas.get(elemento):
        "Ya superaste esta prueba del dios verdadero."
        return
    $ qsave_prejefe("Deidad Suprema de " + elemento.capitalize())
    scene bg_templo
    "La presencia del templo cambia por completo."
    "La verdadera deidad de [elemento] toma forma."
    $ _e = magia_crear_guardian(elemento,"verdadero")
    call iniciar_batalla([_e], "ritual_bg_"+elemento)
    if not _return:
        return
    $ deidades_postgame_derrotadas[elemento] = True
    if elemento == player_don:
        $ magia_recompensa_kael(elemento)
    $ agregar_diario("Superé la prueba postgame de la Deidad de %s." % elemento.capitalize())
    "La deidad acepta el resultado y desaparece."
    return

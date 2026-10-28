# renpy
# BRAVIESTALE — prueba definitiva del protagonista

label prueba_don_protagonista:
    if nivel < 50 or flags.get("prueba_don_completada", False):
        return

    if player_don == "sombra":
        if not magia_sombra_disponible():
            return
        "En el Continente Olvidado, el Miasma reacciona con tu Don."
        "Te sientes mal. El mundo se apaga."
        "Cuando abres los ojos, estás solo frente a una copia de ti mismo."
        $ _hp,_mp = maximos_personaje("prota")
        $ _sombra = Combatiente(
            "Sombra de " + player_name,
            _hp, _mp,
            5 + stat_prota("fue"), 3 + stat_prota("def"), stat_prota("agi"),
            "sombra", arma_elegida or "manolimpia",
            True, True, "ritual_espiritu_sombra", "sombra_prota",
            5 + stat_prota("int"), 3 + stat_prota("vol"), stat_prota("sab"),
            stat_prota("per"), stat_prota("sue")
        )
        $ _sombra.afinidades_elementales = {"fuego":"normal","agua":"normal","tierra":"normal","aire":"normal","luz":"normal","sombra":"resiste"}
        $ _party_guardada = list(party_activa)
        $ party_activa = []
        $ qsave_prejefe("Sombra interior")
        call iniciar_batalla([_sombra], "ritual_bg_sombra_bosque")
        $ party_activa = _party_guardada
        if _return:
            "La sombra desaparece. No dice nada."
            $ magia_recompensa_kael("sombra")
        return

    scene bg_templo
    "La cámara del templo queda en silencio."
    "La deidad vinculada a tu Don se manifiesta."
    "No te ofrece otro Don. Quiere comprobar cuánto has hecho con el que ya tienes."
    $ _e = magia_crear_guardian(player_don,"prueba")
    $ _nombre = _e.nombre
    $ qsave_prejefe(_nombre)
    call iniciar_batalla([_e], "ritual_bg_"+player_don)
    if not _return:
        return
    $ magia_recompensa_kael(player_don)
    $ _especial_ganada = magia_especial_kael(player_don)["nombre"]
    "El dios contenido reconoce tu Don. Obtienes la invocación y [_especial_ganada]."
    return

# renpy
# BRAVIESTALE — prueba definitiva del protagonista

label prueba_don_protagonista:
    if nivel < 50 or flags.get("prueba_don_completada", False):
        return

    if player_don == "sombra":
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
            $ flags["sombra_interior_derrotada"] = True
            $ flags["prueba_don_completada"] = True
            $ actualizar_definitivas()
            $ ritual_bendicion("prota", "sombra")
        return

    scene bg_templo
    "La cámara del templo queda en silencio."
    "La deidad vinculada a tu Don se manifiesta."
    "No te ofrece otro Don. Quiere comprobar cuánto has hecho con el que ya tienes."
    $ _nombre = "Deidad de " + player_don.capitalize()
    $ _e = crear_enemigo(_nombre, 2600, 180, 66, 54, 58, player_don, "impacto", True, "ritual_espiritu_"+player_don)
    $ _e.mag = 76
    $ _e.mdef = 62
    $ _e.afinidades_elementales[player_don] = "resiste"
    $ qsave_prejefe(_nombre)
    call iniciar_batalla([_e], "ritual_bg_"+player_don)
    if not _return:
        return
    $ flags["prueba_don_completada"] = True
    $ actualizar_definitivas()
    $ ritual_bendicion("prota", player_don)
    "Tu Don alcanza su forma ofensiva máxima. Puedes invocar al espíritu elemental."
    return

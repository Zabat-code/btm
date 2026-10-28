# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 73_cierre.rpy
#  Cierre del juego, créditos finales, postgame opcional
# ════════════════════════════════════════════════════════════════

label cierre_final:
    scene black
    "BRAVIESTALE"
    ""
    "Un juego sobre perder, encontrar y seguir adelante."
    ""
    "Gracias por jugar."
    ""
    call epilogo_dorian
    call epilogo_mira
    call epilogo_theron
    call epilogo_wren
    call epilogo_elyra
    call epilogo_sable
    call epilogo_bram
    call reunion_final
    if flags.get("destigio_muerto", False):
        menu:
            "Continuar al postgame":
                call postgame_hub
            "Terminar aquí":
                pass

    "Fin."
    $ renpy.full_restart()
    return

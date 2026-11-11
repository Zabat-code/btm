# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 71_epilogos.rpy
#  Epílogos por personaje según arco, romance y flags
# ════════════════════════════════════════════════════════════════

init python:
    def dorian_sable_epilogo_conjunto():
        # Epílogo conjunto de Dorian y Sable: el protagonista termina con Mira,
        # ambos compañeros siguen vivos y los dos completaron su arco.
        return (store.romance_state.get("mira") == "pareja"
            and campana_vivo("dorian") and campana_vivo("sable")
            and store.flags.get("arco_dorian_completado", False)
            and store.flags.get("arco_sable_completado", False))

label epilogo_dorian:
    call cierre_epilogo_personaje("dorian")
    return

label epilogo_mira:
    call cierre_epilogo_personaje("mira")
    return

label epilogo_theron:
    call cierre_epilogo_personaje("theron")
    return

label epilogo_wren:
    call cierre_epilogo_personaje("wren")
    return

label epilogo_elyra:
    call cierre_epilogo_personaje("elyra")
    return

label epilogo_sable:
    call cierre_epilogo_personaje("sable")
    return

label epilogo_bram:
    call cierre_apoyos_epilogo
    return

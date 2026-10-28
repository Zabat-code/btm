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
    if "dorian" not in party_reserva and "dorian" not in party_activa:
        return
    if arc_stage.get("dorian", 0) >= 4:
        if flags.get("dorian_formacion_regreso"):
            scene bg_plaza_aldenbrock
            "Dorian conserva los ejercicios del oficial. Entrena con los suyos y aprende a preparar relevos antes de pedir a otros que resistan."
            $ agregar_diario("Epílogo: Dorian conserva la disciplina aprendida en Ciudadela y sigue preparándose para ser caballero junto a los suyos.")
        if flags.get("dorian_con_sable_epilogo", False) or dorian_sable_epilogo_conjunto():
            scene bg_taberna
            "Dorian y Sable comparten una bebida y discuten sobre entrenamiento. No necesitan convertirse en pareja para entenderse."
            $ agregar_diario("Epílogo: Dorian mantiene su amistad y entrenamiento con Sable.")
        else:
            scene bg_plaza_aldenbrock
            "Dorian reconstruye Aldenbrock."
            $ agregar_diario("Epílogo: Dorian se quedó en Aldenbrock.")
    else:
        scene bg_bosque_gris
        "Dorian desaparece. Nadie sabe de él."
        $ agregar_diario("Epílogo: Dorian desapareció.")
    return

label epilogo_mira:
    if "mira" not in party_reserva and "mira" not in party_activa:
        return
    if arc_stage.get("mira", 0) >= 4:
        if flags.get("mira_madre_curada", False):
            scene bg_casa_mira
            "Mira y su madre viven juntas. Mira es sanadora."
            $ agregar_diario("Epílogo: Mira y su madre se reconciliaron.")
        else:
            scene bg_templo
            "Mira sigue buscando la forma de curar a su madre."
            $ agregar_diario("Epílogo: Mira sigue buscando curar a su madre.")
        if romance_state.get("mira") == "pareja":
            scene bg_casa_mira
            mira "Solo quiero que tengas ojos para mí. Y ahora los tienes."
            $ agregar_diario("Epílogo: Mira y el protagonista están juntos.")
    else:
        scene bg_templo
        "Mira se cierra. Sigue ayudando en el templo, pero con el corazón roto."
        $ agregar_diario("Epílogo: Mira no completó su arco.")
    return

label epilogo_theron:
    if "theron" not in party_reserva and "theron" not in party_activa:
        return
    if arc_stage.get("theron", 0) >= 4:
        scene bg_quazelia
        "Theron alterna investigación de campo, Quazelia y academia. Ya no necesita una institución para validar su curiosidad."
        $ agregar_diario("Epílogo: Theron se convirtió en investigador de campo.")
    else:
        scene bg_biblioteca
        "Theron sigue buscando la verdad sobre Occam."
        $ agregar_diario("Epílogo: Theron no completó su arco.")
    return

label epilogo_wren:
    if "wren" not in party_reserva and "wren" not in party_activa:
        return
    if arc_stage.get("wren", 0) >= 4 and flags.get("ralf_vivo", False):
        scene bg_caleta_rovena
        "Wren vuelve a Caleta Rovena. Ralf está curado. La casa se llena de flores."
        $ agregar_diario("Epílogo: Wren curó a Ralf. Escribe un libro de medicina.")
        if romance_state.get("wren") == "pareja":
            wren "Gracias por quedarte."
            $ agregar_diario("Epílogo: Wren y el protagonista están juntos.")
    elif arc_stage.get("wren", 0) >= 4:
        scene bg_caleta_rovena
        "Wren conserva el cuaderno de Ralf. Sigue trabajando y escribiendo, pero deja algunas tardes libres. No todos los días consigue disfrutarlas."
        wren "A veces quiero contárselo antes de recordar."
        $ agregar_diario("Epílogo: Wren vive con el recuerdo de Ralf. Su duelo no borra sus proyectos ni la posibilidad de recibir ayuda.")
    else:
        scene bg_caleta_rovena
        "Wren sigue trabajando demasiado y aún no aprende a vivir para sí misma."
        $ agregar_diario("Epílogo: Wren no completó su arco.")
    return

label epilogo_elyra:
    if "elyra" not in party_reserva and "elyra" not in party_activa:
        return
    if arc_stage.get("elyra", 0) >= 4:
        if romance_state.get("elyra") == "pareja":
            call elyra_epilogo_hija
        else:
            scene bg_slevferia
            "Elyra se queda en Slevferia con su madre."
            $ agregar_diario("Epílogo: Elyra se quedó en Slevferia con su madre.")
    else:
        scene bg_lumenia
        "Elyra se va sin mirar atrás."
        $ agregar_diario("Epílogo: Elyra no completó su arco.")
    return

label epilogo_sable:
    if "sable" not in party_reserva and "sable" not in party_activa:
        return
    if arc_stage.get("sable", 0) >= 4:
        if flags.get("marek_vivo", True):
            scene bg_bahia_wyndmere
            "Sable sigue viajando, pero ahora vuelve a Bahía Wyndmere porque quiere, no porque la persiga el pasado."
            $ agregar_diario("Epílogo: Sable se reconcilió con su padre.")
        else:
            scene bg_bahia_wyndmere
            "Sable sigue peleando y regresa a ver a Orin. Ya no finge que perder a Marek no le dolió."
            $ agregar_diario("Epílogo: Sable sigue peleando. Marek murió.")
    else:
        scene bg_taberna
        "Sable sigue en la taberna. Peleando. Bebiendo. Sin rumbo."
        $ agregar_diario("Epílogo: Sable no completó su arco.")
    return

label epilogo_bram:
    if flags.get("bram_muerto", False):
        if flags.get("bram_herrero_real", False):
            scene bg_extenia
            "Bram es enterrado con honores en Extenia."
            $ agregar_diario("Epílogo: Bram murió y fue enterrado con honores.")
        else:
            scene bg_plaza_aldenbrock
            "Bram es enterrado junto a Diara en Aldenbrock."
            $ agregar_diario("Epílogo: Bram murió y fue enterrado junto a Diara.")
    else:
        if flags.get("bram_herrero_real", False):
            scene bg_extenia
            "Bram vuelve a Extenia. Retoma su puesto de herrero real."
            $ agregar_diario("Epílogo: Bram volvió a Extenia como herrero real.")
        else:
            scene bg_forja_interior
            "Bram se queda en la Ciudadela. Trabaja con Thrain."
            $ agregar_diario("Epílogo: Bram se quedó en la Ciudadela.")
    return

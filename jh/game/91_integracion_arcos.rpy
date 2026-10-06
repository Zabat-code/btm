# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 91_integracion_arcos.rpy
#  Engancha los arcos personales al flujo principal.
#  No redefine labels existentes: se llama desde puntos concretos.
# ════════════════════════════════════════════════════════════════

label integrar_arcos_ciudadela:
    if flags.get("mision_occam", False) and not flags.get("theron_reclutado", False):
        call mision_occam

    if flags.get("mision_alraune", False) and not flags.get("wren_reclutada", False):
        call contratos_wren

    if flags.get("mision_coliseo", False) and not flags.get("sable_reclutada", False):
        call coliseo_pelea

    return


label integrar_aldenbrock_regreso:
    if current_node == "casa_mira_regreso" and not flags.get("mira_madre_congelada", False):
        call evento_echidna

    if current_node == "casa_dorian_regreso" and not flags.get("dorian_troll_resuelto", False):
        call evento_dorian_casa
        call evento_hector_troll
        $ flags["dorian_troll_resuelto"] = True

    if current_node == "sotano_bram" and not flags.get("bram_sotano_completado", False):
        call evento_bram_sotano

    if flags.get("mira_madre_congelada", False) and flags.get("arco_elyra_completado", False) and not flags.get("mira_madre_curada", False):
        call mira_etapa4

    return


label integrar_caleta_rovena:
    if "wren" not in party_activa:
        return

    if not flags.get("wren_medicina_preparada", False):
        call wren_etapa2
        wren "Todavía necesitamos la esencia para su tratamiento. No voy a fingir que está listo."
        return

    call wren_etapa3
    call wren_etapa4
    return


label integrar_bahia_wyndmere:
    if "sable" not in party_activa:
        return

    if not flags.get("arco_sable_completado", False):
        call sable_etapa4

    return


label integrar_lumenia_slevferia:
    if "elyra" not in party_activa:
        return

    if not flags.get("arco_elyra_completado", False):
        call elyra_etapa2
        call elyra_etapa3

    call elyra_etapa4
    return


label integrar_extenia:
    if "theron" in party_activa and not flags.get("arco_theron_completado", False):
        call theron_etapa3
        call theron_etapa4

    if not flags.get("bram_muerto", False):
        call bram_final_extenia

    return

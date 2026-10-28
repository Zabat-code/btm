# Desactivar cadenas antiguas que teletransportaban y cerraban arcos al viajar.
init 950 python:
    for _vieja in (
        "capitulo_puerto_ballenar", "ballenar_loop", "fin_capitulo_ballenar",
        "capitulo_regreso_aldenbrock", "aldenbrock_regreso_loop", "fin_capitulo_aldenbrock",
        "capitulo_caleta_rovena", "caleta_rovena_loop", "capitulo_bahia_wyndmere", "bahia_wyndmere_loop",
        "capitulo_lumenia", "lumenia_loop", "capitulo_slevferia", "slevferia_loop",
        "capitulo_morwena", "capitulo_extenia", "extenia_loop"):
        config.label_overrides[_vieja] = "campana_legado_loop"
    for _vieja in ("integrar_aldenbrock_regreso", "integrar_caleta_rovena", "integrar_bahia_wyndmere", "integrar_lumenia_slevferia", "integrar_extenia"):
        config.label_overrides[_vieja] = "campana_legado_revisar"
    config.label_overrides["evento_monstruo_marino"] = "campana_legado_bote"
    config.label_overrides["sable_etapa4"] = "campana_sable_bote"
    config.label_overrides["sable_marek_muerte"] = "campana_marek_despedida"

label campana_legado_loop:
    $ campana_migrar()
    if not campana_activa():
        $ campana_preparar_recuperacion()
        $ campana_ir("templo_refugio")
    jump campana_loop

label campana_legado_revisar:
    return

label campana_legado_bote:
    if campana_region() == "WYN" and campana_disponible("sable"):
        call campana_sable_bote
    return

label campana_final_compat:
    $ campana_migrar()
    if final_estado.get("terminado"):
        jump campana_loop
    if avion_estado.get("habilitado"):
        $ campana_ir("fin_llegada")
        $ campana_fijar_etapa("continente_final")
    elif not campana_activa():
        $ campana_preparar_recuperacion()
        $ campana_ir("templo_refugio")
    jump campana_loop

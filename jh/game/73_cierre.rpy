# Legacy ending entry delegates to current campaign flow without deleting saves.
label cierre_final:
    if flags.get("destigio_muerto") is not True:
        "Todavía quedan asuntos del desenlace por resolver."
        return
    call campana_creditos
    if campana_activa():
        jump campana_loop
    return

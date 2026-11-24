# Elenco del regreso: Nadia y Tomás usan sus transformaciones aprobadas.
init 880 python:
    ALDEA_REPARTO_RETORNO = {
        "elric":"ald_iglesia", "greta":"plaza_aldenbrock",
        "miranda":"casa_mira_regreso", "nadia":"casa_dorian_regreso",
        "tomas":"casa_dorian_regreso",
    }
    for _pid,_nodo in ALDEA_REPARTO_RETORNO.items():
        NODOS[_nodo]["npcs"] = list(dict.fromkeys(NODOS[_nodo]["npcs"]+[_pid]))
        _original = renpy.get_registered_image(_pid+"1")
        _imagen_retorno = "images/dev_placeholders/personajes/dev_ph_"+_pid+".webp"
        _condicion_retorno = "campana_activa() and campana_region() == 'ALD_REGRESO'"
        if _pid in ("nadia", "tomas"):
            _imagen_retorno = ("images/sprites/nadia_loba_regreso.webp" if _pid == "nadia"
                else Transform("images/sprites/tomas_goblin_regreso.webp", zoom=0.72))
            # Conservar las formas humanas antes del ataque y cubrir el flujo heredado.
            _condicion_retorno += " or (not campana_activa() and flags.get('regreso_aldenbrock', False))"
        renpy.image(_pid+"1",ConditionSwitch(
            _condicion_retorno, _imagen_retorno,
            "True",_original,predict_all=False))

    _aldea_npc_lugar_anterior = nodo_de_npc
    def nodo_de_npc(npc):
        if campana_activa() and npc in ALDEA_REPARTO_RETORNO:
            return ALDEA_REPARTO_RETORNO[npc]
        return _aldea_npc_lugar_anterior(npc)

    _aldea_npc_visible_anterior = npc_visible
    def npc_visible(npc):
        if campana_activa() and npc in ALDEA_REPARTO_RETORNO:
            if npc=="miranda" and not campana_vivo("mira") and not store.flags.get("mira_madre_curada"):
                return False
            return campana_vivo(npc)
        return _aldea_npc_visible_anterior(npc)

label campana_aldea_habitante(npc):
    if not npc_visible(npc):
        return
    if npc=="miranda":
        if flags.get("mira_madre_curada"):
            miranda "Los frascos estropeados se quedan aparte. Eso todavía sé hacerlo. Lo demás habrá que aprenderlo despacio."
        elif flags.get("mira_madre_congelada"):
            "Miranda respira bajo el hielo que contiene la alteración. No puede atender el mostrador ni conversar."
            if campana_disponible("mira"):
                mira "Sigue estable. No quiero confundir que esté quieta con que ya esté bien."
        else:
            "Desde la casa llega un movimiento brusco. La puerta pertenece al regreso de Mira; no la abrimos como si fuera una visita de antes."
    elif npc=="nadia":
        "Nadia vuelve la cabeza al oír pasos conocidos. Acerca la mano al lugar donde dejaba los cestos; el gesto llega antes que una respuesta."
        if campana_disponible("dorian"):
            dorian "Mamá. No tienes que levantarte. Nos quedamos un rato."
    elif npc=="tomas":
        "Tomás se aparta de la ventana. Sigue con la mirada una hoja del cuaderno, pero ya no discute qué pregunta le salió peor."
        p "Lo dejo aquí. No hace falta que lo termines hoy."
    elif npc=="elric":
        "Elric sostiene unas flores secas junto al banco de la iglesia. No retomamos el servicio ni las tareas del archivo como si nada hubiera ocurrido."
        p "Recuerdo las azules. Dijiste que estabas aprendiendo."
        "Dejamos las flores sobre el banco, al alcance de su mano."
    elif npc=="greta":
        "Greta escucha los pasos desde la plaza. El silencio entre las casas ocupa el lugar donde antes cabían todos sus rumores."
        p "Volvimos por el puente. Las casas siguen donde estaban."
        "Esperamos sin exigirle que llene el silencio."
    return

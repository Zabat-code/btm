# Candidate only — integrate by applying the companion diff after baseline check.
# Uses existing Ciudadela node/background and existing flags dictionary.
init python:
    from ysolda_canto_gate import eligible as _ysolda_canto_eligible

    def ysolda_canto_elegible():
        presente = "ysolda" in npcs_visibles_nodo(current_node)
        libre = (campana_disponible("ysolda", reclutado=False)
                 and not flags.get("ysolda_secuestrada", False)
                 and not flags.get("ysolda_poseida", False)
                 and not flags.get("ysolda_muerta", False)
                 and not flags.get("ysolda_muerto", False))
        urgente = bool(flags.get("asalto_ciudadela_pendiente", False)
                       or asalto_en_curso() or combate_actual is not None
                       or CAMPANA_ACCIONES_HISTORIA.get(campana_etapa, {}).get(current_node))
        return _ysolda_canto_eligible(
            node=current_node, block=bloque, alive=campana_vivo("ysolda"),
            free=libre, present=presente, urgent=urgente,
            seen=flags.get("ysolda_canto_refugio_visto", False))

    def ysolda_canto_puede_responder(pid):
        # Same two selected slots and response availability as other dialogue.
        return (pid in tuple(party_activa[:MAX_PARTY_SIZE])
                and campana_disponible(pid, reclutado=False)
                and not caidos.get(pid, 0))

label ysolda_canto_nocturno_si_procede:
    if not ysolda_canto_elegible():
        return
    # Persist before the dialogue: no repeat on leaving/re-entering or loading.
    $ flags["ysolda_canto_refugio_visto"] = True
    $ iniciar_conversacion_nodo("ysolda")
    "A esa hora, el refugio no estaba en silencio. Una melodía baja se deslizaba entre las mantas y las voces dormidas."
    "Ysolda deja la sábana doblada sobre una manta. La melodía se corta cuando nota que llegaron."
    p "No sabía que ensayabas."
    ysolda "¿Se notaba?"
    p "Solo un poco."
    ysolda "Entonces todavía me falta práctica."
    p "Si quieres, seguimos de largo."
    ysolda "Ya empecé. Puedo terminar la estrofa."
    if "mira" in party_activa:
        if ysolda_canto_puede_responder("mira"):
            mira "A mí me pareció bonita."
            ysolda "Gracias. Eso ayuda más de lo que crees."
    if "bram" in party_activa:
        if ysolda_canto_puede_responder("bram"):
            bram "No voy a pedir otra. Esta bastó para que el refugio descansara un momento."
            ysolda "Entonces me alegra haberla cantado."
    if "dorian" in party_activa:
        if ysolda_canto_puede_responder("dorian"):
            dorian "Por un instante, hasta las mantas parecían escuchar."
            ysolda "Mientras no empiecen a pedirme un bis."
    "Ysolda vuelve a doblar la sábana; esta vez, sin bajar la voz."
    $ limpiar_reparto()
    return

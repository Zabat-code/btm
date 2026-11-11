label qa_bardo_memoria:
    python:
        flags["llegada_ciudadela"] = True
        current_node = "avenida_principal"
        bloque = "mañana"
        dia = 10
        bardo_estado = "sin_ayuda"
        bardo_pistas[:] = []
        bardo_lugares_comentados[:] = []
        bardo_pieza = None
        bardo_concierto_realizado = False
        flags.pop("bardo_marido_derrotado", None)
        flags["acceso_monasterio"] = False
        party_activa[:] = ["mira", "dorian"]
        restaurar_grupo()
        _qa_party_bardo = list(party_activa)
        assert "bardo_desmemoriado" in npcs_visibles_nodo(current_node)
        assert "marido_bardo" not in npcs_visibles_nodo("muelle_ciudadela")
        assert nombre_bardo_memoria() == "Bardo sin nombre"
        assert not registrar_pista_bardo("templo")
        assert not terminar_mision_bardo()
    $ qa_pendientes_fase = "bardo_aceptar"
    call conversacion_npc_ciudadela("bardo_desmemoriado")
    python:
        assert bardo_estado == "investigando" and bardo_fecha_concierto == 12
        _qa_estado_ren_bardo = fugitivo_estado
        fugitivo_estado = "encargado"
        current_node = "entrada_coliseo"
        assert {"showman_coliseo", "viajera_coliseo", "guardia_coliseo_izq"} <= set(npcs_visibles_nodo(current_node))
        assert "guardia_coliseo_der" not in npcs_visibles_nodo(current_node)
        fugitivo_estado = _qa_estado_ren_bardo
        assert not aceptar_ayuda_bardo()
        assert not nodo_destino_disponible("biblioteca", "monasterio_eruditos")
    $ current_node = "templo_refugio"
    call comentario_bardo_lugar
    $ current_node = "taberna_marta"
    call comentario_bardo_lugar
    $ qa_pendientes_fase = "bardo_pista"
    call conversacion_npc_ciudadela("marta")
    $ current_node = "biblioteca"
    call comentario_bardo_lugar
    call conversacion_npc_ciudadela("lyanwe")
    python:
        assert set(bardo_pistas) == {"templo", "taberna", "biblioteca"}
        assert nombre_bardo_memoria() == "Leandro"
        assert nodo_destino_disponible("biblioteca", "monasterio_eruditos")
        assert not flags.get("acceso_monasterio")
        assert not bardo_listo_muelle()
    $ current_node = "monasterio_eruditos"
    call comentario_bardo_lugar
    call conversacion_npc_ciudadela("occam")
    python:
        assert bardo_listo_muelle()
        assert not registrar_pista_bardo("monasterio")
        assert party_activa == _qa_party_bardo
    $ current_node = "muelle_ciudadela"
    call comentario_bardo_lugar
    $ assert "marido_bardo" in npcs_visibles_nodo(current_node)
    $ qa_pendientes_fase = "bardo_pelea"
    $ qa_pendientes_huir = True
    call conversacion_npc_ciudadela("marido_bardo")
    python:
        assert bardo_estado == "investigando" and not flags.get("bardo_marido_derrotado")
        assert bardo_listo_muelle()
    $ qa_pendientes_huir = False
    call conversacion_npc_ciudadela("marido_bardo")
    python:
        assert bardo_estado == "establecido" and flags.get("bardo_marido_derrotado")
        assert "marido_bardo" not in npcs_visibles_nodo("muelle_ciudadela")
        assert nodo_de_npc("bardo_desmemoriado") == "monasterio_eruditos"
        _qa_premio_bardo = (oro, nivel, exp_actual)
        assert not terminar_mision_bardo()
        assert (oro, nivel, exp_actual) == _qa_premio_bardo
        assert party_activa == _qa_party_bardo
        # Lo ya oído no se escoge como estreno, aunque use otra clave/alias.
        if AUDIO_MUSIC["elyra_old_home"] not in audio_pistas_escuchadas:
            audio_pistas_escuchadas.append(AUDIO_MUSIC["elyra_old_home"])
        _qa_pistas_antes_recital = list(audio_pistas_escuchadas)
        _qa_tema_bardo = elegir_pieza_bardo()
        assert AUDIO_MUSIC[_qa_tema_bardo] not in _qa_pistas_antes_recital
    $ current_node = "monasterio_eruditos"
    $ qa_pendientes_fase = "bardo_recital"
    call conversacion_npc_ciudadela("bardo_desmemoriado")
    python:
        assert AUDIO_MUSIC[bardo_pieza] in audio_pistas_escuchadas
        assert audio_scene_music is None and not audio_scene_stack
        assert audio_requested.get("music") == _world_audio_for_node(current_node)[0]
        assert elegir_pieza_bardo() == _qa_tema_bardo
    call concierto_leandro
    $ assert not bardo_concierto_realizado
    $ dia = bardo_fecha_concierto
    call concierto_leandro
    $ assert bardo_concierto_realizado
    $ _qa_premio_bardo = (oro, nivel, exp_actual)
    call concierto_leandro
    python:
        assert (oro, nivel, exp_actual) == _qa_premio_bardo
        from pathlib import Path
        Path(config.basedir,"qa-bardo-memoria.txt").write_text("PASS: aceptación por diálogo, cuatro pistas reales, identidad Lumensia/Leandro/barco, pase musical sin completar Theron, comentarios del grupo, personaje acompañante sin ocupar party; huida real no completa; victoria abreviada contra Berto, causa del golpe, premio único; ubicación posterior monasterio; pieza OST aún no registrada como oída y reproducción real; restauración de audio; concierto bloqueado hasta día +2 y único. No mide balance del combate completo.\n")
        bardo_estado = "sin_ayuda"
        bardo_pistas[:] = []
        bardo_lugares_comentados[:] = []
        bardo_pieza = None
        bardo_fecha_concierto = None
        bardo_concierto_realizado = False
        flags.pop("bardo_marido_derrotado", None)
    $ qa_pendientes_fase = ""
    return

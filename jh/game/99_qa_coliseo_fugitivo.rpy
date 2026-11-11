label qa_coliseo_fugitivo:
    $ current_node = "entrada_coliseo"
    $ bloque = "mañana"
    $ fugitivo_estado = "sin_aceptar"
    $ fugitivo_identidad = False
    $ _qa_oro_ren = oro
    python:
        assert NODOS["ciudadela_plaza"]["conexiones"]["este"] == "entrada_coliseo"
        assert NODOS["coliseo"]["conexiones"]["oeste"] == "entrada_coliseo"
        assert "showman_coliseo" in npcs_visibles_nodo("entrada_coliseo")
        assert {"guardia_coliseo_izq"} == set(npcs_visibles_nodo("entrada_coliseo")) & {"guardia_coliseo_izq", "guardia_coliseo_der"}
        assert not nodo_destino_disponible("paso_montanoso", "camino_norte_escolta")
        assert not resolver_fugitivo("rescatado")
        assert not resolver_fugitivo("delatado")
        assert not any(e in ("eventos_coliseo", "coliseo_pelea") for t,e in acciones_arcos_nodo("coliseo"))
        assert any(a[1][0] == "fugitivo" for a in opciones_irene())
    $ qa_pendientes_fase = "fugitivo_aceptar"
    call encargo_escolta_bastian
    $ qa_pendientes_fase = "fugitivo_menu_arena"
    call conversacion_npc_ciudadela("showman_coliseo")
    $ _qa_oro_menu = oro
    call conversacion_npc_ciudadela("gorrak")
    $ assert oro == _qa_oro_menu
    $ qa_pendientes_fase = "fugitivo_salir"
    call conversacion_npc_ciudadela("viajera_coliseo")
    python:
        assert fugitivo_estado == "en_ruta" and fugitivo_identidad
        assert "viajera_coliseo" not in npcs_visibles_nodo("entrada_coliseo")
        assert nodo_destino_disponible("paso_montanoso", "camino_norte_escolta")
        _qa_dia_ren = dia
    $ current_node = "campamento_escolta"
    $ qa_pendientes_fase = ""
    call campamento_fugitivo
    python:
        assert fugitivo_estado == "acampado"
        assert dia == _qa_dia_ren + 1 and bloque == "mañana"
    call entrega_caravana_fugitivo
    python:
        assert fugitivo_estado == "rescatado" and oro == _qa_oro_ren + 50
        assert not resolver_fugitivo("delatado") and not resolver_fugitivo("rescatado")
    call reencuentro_fugitivo_extenia
    $ _qa_oro_reencuentro = oro
    call reencuentro_fugitivo_extenia
    python:
        assert fugitivo_reencuentro and oro == _qa_oro_reencuentro
        # Escenario alternativo aislado: comprobar denuncia real y premio único.
        fugitivo_estado = "encargado"
        fugitivo_identidad = True
        _qa_oro_ren = oro
        iniciar_mision("escolta_bastian", "Escolta QA", "Alternativa de denuncia", "Hablar con soldada")
    $ current_node = "entrada_coliseo"
    $ qa_pendientes_fase = "fugitivo_delatar"
    # Ambas opciones se eligen por texto en un mismo diálogo, incluido confirmar.
    call qa_guardia_delacion
    python:
        assert fugitivo_estado == "delatado" and oro == _qa_oro_ren + 200
        assert not resolver_fugitivo("rescatado") and not resolver_fugitivo("delatado")
    $ qa_pendientes_fase = ""
    call conversacion_npc_ciudadela("showman_coliseo")
    call conversacion_npc_ciudadela("showman_coliseo")
    python:
        assert flags.get("bastian_inocencia_contada")
        from pathlib import Path
        Path(config.basedir,"qa-coliseo-fugitivo.txt").write_text("PASS: entrada con showman y un guardia por turno; combates por diálogo; aceptación en gremio; identidad/disfraz; ruta bloqueada antes de aceptar; campamento con avance de día; entrega 50 única; reencuentro Extenia único; delación mediante diálogo 200 única; desenlaces excluyentes; inocencia y hostilidad posterior.\n")
        fugitivo_estado = "sin_aceptar"
        fugitivo_identidad = False
        fugitivo_reencuentro = False
        flags.pop("fugitivo_ruta_abierta", None)
        flags.pop("bastian_inocencia_contada", None)
    return

label qa_guardia_delacion:
    # El selector automático acepta las dos decisiones explícitas sin pulsar
    # confirmaciones de ninguna partida normal.
    $ qa_pendientes_fase = "fugitivo_denuncia_doble"
    call conversacion_npc_ciudadela("guardia_coliseo_izq")
    return

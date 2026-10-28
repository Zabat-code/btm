# Comprobaciones en el motor de cierres, cenas únicas y descubrimiento del mapa.
label qa_mapa_cierres_start:
    show screen qa_revision06_auto
    call qa_mapa_cierres
    hide screen qa_revision06_auto
    call qa_bosque06
    $ renpy.quit()

label qa_mapa_cierres:
    $ _qa_mapa_etapa = "inicio"
    scene bg_casa_dorian
    hide vecina_elfa1
    python:
        from pathlib import Path
        flags["llegada_ciudadela"] = False
        flags["ataque_aldea"] = False
        gameshark_bypass_locks = False
        dia = 2
        bloque = "noche"
        current_node = "casa_dorian"
        flags["cena_familia_dorian"] = False
        flags["cena_familia_mira"] = False
        flags["cena_bram"] = False
        historial_nodos_recorridos[:] = []
        ultimo_nodo_registrado = None
        registrar_nodo_actual()
        assert not npc_visible("hector")
        assert nodo_destino_disponible("claro_entrenamiento", "casa_dorian")
        assert ("Cenar con la familia de Dorian", "cena_familia_dorian") in acciones_arcos_nodo("casa_dorian")
    show screen nodo_screen("casa_dorian")
    $ renpy.pause(.15, hard=True)
    $ renpy.screenshot(str(Path(config.basedir, "qa-cena-dorian-boton.png")))
    $ renpy.pause(.1, hard=True)
    hide screen nodo_screen
    $ _qa_mapa_etapa = "cena dorian"
    call cena_familia_dorian
    python:
        assert flags["cena_familia_dorian"] and dia == 3 and bloque == "mañana"
        assert any("sin Héctor" in texto_diario(e) for e in DIARIO_EVENTOS)
        _qa_cena_dia = dia
        _qa_cena_afinidad = dict(afinidad)
    $ _qa_mapa_etapa = "cena dorian"
    call cena_familia_dorian
    $ assert dia == _qa_cena_dia and afinidad == _qa_cena_afinidad
    python:
        current_node = "claro_entrenamiento"
        registrar_nodo_actual()
        current_node = "casa_dorian"
        registrar_nodo_actual()
        bloque = "tarde"
        avanzar_bloque()
        assert bloque == "noche" and current_node == "claro_entrenamiento"
        assert not nodo_destino_disponible("claro_entrenamiento", "casa_dorian")
        assert not any(et == "cena_familia_dorian" for _, et in acciones_arcos_nodo("casa_dorian"))
        avanzar_hasta_manana()
        assert nodo_destino_disponible("claro_entrenamiento", "casa_dorian")
        current_node = "casa_mira"
        bloque = "noche"
    $ _qa_mapa_etapa = "cena mira"
    call dialogo_familia_mira
    python:
        assert flags["cena_familia_mira"]
        current_node = "escuela"
        registrar_nodo_actual()
        current_node = "casa_mira"
        registrar_nodo_actual()
        bloque = "tarde"
        avanzar_bloque()
        assert current_node == "escuela" and bloque == "noche"
        assert not nodo_destino_disponible("escuela", "casa_mira")
        current_node = "forja"
        registrar_nodo_actual()
        assert npc_visible("bram")
        assert any(et == "cena_unica_bram" for _, et in acciones_arcos_nodo("forja"))
    $ _qa_mapa_etapa = "cena bram"
    call cena_unica_bram
    python:
        assert flags["cena_bram"] and bloque == "mañana"
        _qa_bram_dia = dia
        _qa_bram_af = dict(afinidad)
    $ _qa_mapa_etapa = "cena bram"
    call cena_unica_bram
    $ assert dia == _qa_bram_dia and afinidad == _qa_bram_af
    python:
        bloque = "noche"
        assert not npc_visible("bram")
        assert nodo_destino_disponible("plaza", "forja")
        assert nodo_destino_disponible("forja", "habitacion_kael")
        assert not any(et == "cena_unica_bram" for _, et in acciones_arcos_nodo("forja"))
    call aviso_forja_nocturna
    $ _qa_forja_aviso = flags["forja_silencio_visita"]
    call aviso_forja_nocturna
    $ assert flags["forja_silencio_visita"] == _qa_forja_aviso
    python:
        # Recorremos nodos, revisitando uno: interesa el último recorrido, no la primera visita.
        bloque = "tarde"
        historial_nodos_recorridos[:] = []
        ultimo_nodo_registrado = None
        for _n in ("plaza", "forja", "plaza", "templo", "boticaria"):
            current_node = _n
            registrar_nodo_actual()
        avanzar_bloque()
        assert current_node == "templo" and bloque == "noche"
        # Una partida antigua sin historial debe poder salir a un exterior abierto.
        historial_nodos_recorridos[:] = []
        ultimo_nodo_registrado = None
        current_node = "boticaria"
        normalizar_ubicacion_actual()
        assert current_node == "plaza"
        flags["llegada_ciudadela"] = True
        bloque = "tarde"
        historial_nodos_recorridos[:] = []
        ultimo_nodo_registrado = None
        for _n in ("ciudadela_plaza", "templo_refugio", "botica_old_nessa"):
            current_node = _n
            registrar_nodo_actual()
        avanzar_bloque()
        assert current_node == "templo_refugio" and bloque == "noche"
        flags["llegada_ciudadela"] = False
        bloque = "mañana"
        current_node = "forja"
        nodos_visitados[:] = ["forja"]
        historial_nodos_recorridos[:] = []
        ultimo_nodo_registrado = None
        registrar_nodo_actual()
        fijar_objetivo_principal("QA", "QA", "QA", destinos=["templo"])
        assert nombre_nodo_mapa("templo") == "?"
        assert not destinos_objetivo_principal()
        current_node = "plaza"
        registrar_nodo_actual()
        assert nombre_nodo_mapa("plaza") == "Plaza de Aldenbrock"
        assert nombre_nodo_mapa("templo") == "?"
    $ mochila_tab = "mapa"
    scene expression NODOS[current_node]["bg"]
    show screen pantalla_mochila(tab_inicial="mapa")
    $ renpy.pause(.2, hard=True)
    $ renpy.screenshot(str(Path(config.basedir, "qa-mapa-sin-descubrir.png")))
    $ renpy.pause(.1, hard=True)
    hide screen pantalla_mochila
    python:
        current_node = "templo"
        registrar_nodo_actual()
        assert destinos_objetivo_principal() == {"templo"}
    scene expression NODOS[current_node]["bg"]
    show screen pantalla_mochila(tab_inicial="mapa")
    $ renpy.pause(.2, hard=True)
    $ renpy.screenshot(str(Path(config.basedir, "qa-mapa-objetivo-descubierto.png")))
    $ renpy.pause(.1, hard=True)
    hide screen pantalla_mochila
    python:
        fijar_objetivo_principal("QA", "QA", "QA", destinos=["casa_mira"])
        nodos_visitados.append("casa_mira")
        bloque = "noche"
        assert not destinos_objetivo_principal()  # Visita previa, pero cerrado por horario.
        bloque = "mañana"
        assert destinos_objetivo_principal() == {"casa_mira"}
        completar_objetivo_principal()
        assert not destinos_objetivo_principal()
        flags["llegada_ciudadela"] = True
        current_node = "bosque_adela"
        nodos_visitados.append("cueva_dorian_ciudadela")
        flags["cueva_dorian_abierta"] = False
        flags["buscar_dorian"] = False
        fijar_objetivo_principal("QA", "QA", "QA", destinos=["cueva_dorian_ciudadela"])
        assert not destinos_objetivo_principal()  # Descubierto en partida anterior, acceso aún bloqueado.
        flags["cueva_dorian_abierta"] = True
        assert destinos_objetivo_principal() == {"cueva_dorian_ciudadela"}
        Path(config.basedir, "qa-mapa-cierres.txt").write_text("PASS: cena Dorian sin Héctor desde día 2, tres cenas independientes y únicas; cierre nocturno de casas y reapertura mañana; Bram dormido con casa propia abierta y aviso único por entrada; boticas expulsan al último nodo recorrido abierto, respaldo a plaza sin historial; descubrimiento incremental y nombres ocultos, objetivo principal solo visitado y accesible, sin marcador en nodos cerrados por horario/progreso ni objetivos completados. Capturas reales del botón de cena y del mapa antes/después.\n")
    return

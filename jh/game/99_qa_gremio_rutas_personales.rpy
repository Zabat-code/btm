label qa_gremio_rutas_personales:
    python:
        _qa_flags_personales = dict(flags)
        _qa_inventario_personales = dict(inventario)
        flags["llegada_ciudadela"] = True
        flags["dorian_perdido"] = True
        flags["dorian_recuperado"] = False
        flags["dorian_reclutado"] = False
        party_activa[:] = ["mira"]
        party_reserva[:] = ["mira"]
        for llave_personal in ("buscar_dorian", "cueva_dorian_abierta", "ysolda_libros_aceptados", "ysolda_libros_recuperados", "ysolda_libros_en_mochila", "viuda_flores_aceptadas", "viuda_flores_recogidas", "viuda_despedida", "ysolda_suministros_aceptados", "ysolda_pociones_refugiados"):
            flags[llave_personal] = False
        current_node = "gremio"
        assert not nodo_destino_disponible("sendero_rocas_ciudadela", "cueva_dorian_ciudadela")
        assert not nodo_destino_disponible("sendero_karmilla", "cueva_refugio")
        assert not nodo_destino_disponible("camino_exterior_ciudadela", "sendero_montana")
        assert all(NODOS[n]["salvaje"] for n in ("sendero_rocas_ciudadela", "sendero_montana", "sendero_karmilla"))
        assert {a[1][1] for a in opciones_irene() if a[1][0] == "personal"} == {"libros", "pociones", "cueva", "flores"}
    $ qa_pendientes_fase = "personales_aceptar"
    call encargo_personal_gremio("libros")
    call encargo_personal_gremio("pociones")
    call encargo_personal_gremio("cueva")
    call encargo_personal_gremio("flores")
    python:
        assert nodo_destino_disponible("sendero_rocas_ciudadela", "cueva_dorian_ciudadela")
        assert nodo_destino_disponible("sendero_karmilla", "cueva_refugio")
        assert nodo_destino_disponible("camino_exterior_ciudadela", "sendero_montana")
        assert nodo_de_npc("viuda_marina") == "muelle_ciudadela"
        assert not aceptar_libros_ysolda() and not aceptar_pociones_ysolda()
        assert not aceptar_flores_rebeca() and not aceptar_busqueda_dorian_cueva()
    $ current_node = "camino_exterior_ciudadela"
    call recuperar_dorian
    $ assert not flags.get("dorian_recuperado")
    $ current_node = "sendero_rocas_ciudadela"
    call conversacion_npc_ciudadela("vecina_cueva")
    $ current_node = "cueva_dorian_ciudadela"
    $ assert any(etiqueta == "recuperar_dorian" for texto,etiqueta in acciones_arcos_nodo(current_node))
    call recuperar_dorian
    python:
        assert flags.get("dorian_recuperado") and not flags.get("dorian_perdido")
        assert not flags.get("buscar_dorian") and flags.get("cueva_dorian_abierta")
        assert current_node == "barrio_refugiados" and "dorian" in party_reserva
        assert nodo_destino_disponible("sendero_rocas_ciudadela", "cueva_dorian_ciudadela")
        assert not any(a[1] == ("personal", "cueva") for a in opciones_irene())
        _qa_afinidad_rescate = dict(afinidad)
    call recuperar_dorian
    $ assert afinidad == _qa_afinidad_rescate
    $ inventario["pocion"] = 5
    call ysolde_mision_pociones
    $ assert flags.get("ysolda_pociones_refugiados") and inventario["pocion"] == 0
    call ysolde_mision_pociones
    $ assert inventario["pocion"] == 0
    $ current_node = "cueva_refugio"
    call buscar_libros_ysolda
    call ysolda_mision_libros_cueva
    $ _qa_recursos_libros = (oro, nivel, exp_actual, inventario.get("pocion",0))
    call ysolda_mision_libros_cueva
    $ assert _qa_recursos_libros == (oro, nivel, exp_actual, inventario.get("pocion",0))
    python:
        assert flags.get("ysolda_libros_recuperados")
        assert not any(a[1][1] in ("libros", "pociones", "cueva") for a in opciones_irene() if a[1][0] == "personal")
        # Una búsqueda aceptada en una partida antigua conserva su permiso.
        flags["buscar_dorian"] = True
        flags["dorian_recuperado"] = False
        flags["cueva_dorian_abierta"] = False
    call migrar_busqueda_dorian_cueva
    $ assert flags.get("cueva_dorian_abierta")
    $ flags["dorian_recuperado"] = True
    $ flags["buscar_dorian"] = False
    $ flags["cueva_dorian_abierta"] = False
    call migrar_busqueda_dorian_cueva
    $ assert flags.get("cueva_dorian_abierta") and flags.get("dorian_recuperado")
    python:
        from pathlib import Path
        Path(config.basedir,"qa-gremio-rutas-personales.txt").write_text("PASS: cuatro peticiones compartidas del gremio, aceptación por diálogo, cuevas y montaña cerradas antes del encargo y abiertas después; tres ramales salvajes; aviso Adela; rescate sólo dentro de cueva, compañero y regreso al refugio; rescate no repetible; pociones/libros entregados a Ysolda sin duplicar consumo ni premios; Rebeca espera en muelle; migración de búsqueda antigua y permiso conservado si Dorian ya estaba recuperado.\n")
        flags.clear()
        flags.update(_qa_flags_personales)
        inventario.clear()
        inventario.update(_qa_inventario_personales)
    $ qa_pendientes_fase = ""
    return

label qa_legacy_ciudadela:
    python:
        _qa_flags_legacy = dict(flags)
        flags["llegada_ciudadela"] = True
        flags["buscar_dorian"] = True
        flags["dorian_recuperado"] = False
        flags["cueva_dorian_abierta"] = False
        current_node = "templo_refugio"
        bardo_estado = "investigando"
        bardo_pistas[:] = []
        bardo_lugares_comentados[:] = []
        assert es_nodo_ciudadela(current_node)
        assert not es_nodo_ciudadela("plaza")
        assert not es_nodo_ciudadela("extenia")
    $ qa_pendientes_fase = "legacy_ciudadela"
    call nodo_loop
    python:
        assert flags.get("cueva_dorian_abierta") and "templo" in bardo_pistas
        from pathlib import Path
        Path(config.basedir,"qa-compatibilidad-ciudadela.txt").write_text("PASS: entrada desde nodo_loop antiguo redirige a Ciudadela, ejecuta migración de permiso y visita del bardo; Aldenbrock y Extenia no se redirigen.\n")
        flags.clear()
        flags.update(_qa_flags_legacy)
        bardo_estado = "sin_ayuda"
        bardo_pistas[:] = []
        bardo_lugares_comentados[:] = []
    $ qa_pendientes_fase = ""
    return

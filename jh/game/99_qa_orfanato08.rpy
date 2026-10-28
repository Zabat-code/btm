init 290 python:
    if renpy.os.environ.get("BTM_QA") == "orfanato08":
        config.label_overrides["start"] = "qa_orfanato08"

    def qa_orfanato08_tick():
        if renpy.get_screen("choice"):
            items = renpy.get_screen("choice").scope["items"]
            wanted = store.flags.get("qa_orfanato_opcion", "Volver después")
            item = next((i for i in items if i.caption.startswith(wanted)), None)
            assert item is not None, (wanted, [i.caption for i in items])
            return renpy.run(item.action)
        if renpy.get_screen("say"):
            if store.pan_orfanato == "acuerdo" and store.puesta_dialogo:
                assert store.puesta_dialogo["nico_orfanato"] == 780
                if not store.flags.get("qa_nico_foto"):
                    renpy.screenshot(config.basedir + "/qa-nico-marta08.png")
                    store.flags["qa_nico_foto"] = True
            return renpy.end_interaction(True)

screen qa_orfanato08_auto():
    timer .05 repeat True action Function(qa_orfanato08_tick)

label qa_orfanato08:
    python:
        from pathlib import Path
        bloque = "mañana"
        dia = 10
        flags["llegada_ciudadela"] = True
        flags["orfanato_abierto"] = True
        current_node = "orfanato_ciudadela"
        assert NODOS[current_node]["bg"] == "bg_orfanato"
        assert {"aprendiz_sacerdote", "milo_orfanato", "nico_orfanato"}.issubset(npcs_visibles_nodo(current_node))
        assert nodo_destino_disponible(current_node,"templo_refugio")
        assert all(renpy.has_image(i) for i in ("bg_orfanato", "milo_orfanato1", "nico_orfanato1"))
        milo_tratamiento = "sin_aceptar"
        pan_orfanato = "sin_aceptar"
        flags["qa_orfanato_opcion"] = "Escuchar su historia"
    scene bg_orfanato
    show milo_orfanato1 at sprite_conversacion(640,640,.28)
    show nico_orfanato1 at sprite_conversacion(1000,1000,.28)
    pause .3
    $ renpy.screenshot(config.basedir + "/qa-orfanato08.png")
    show screen qa_orfanato08_auto
    call conversacion_npc_ciudadela("milo_orfanato")
    $ assert flags.get("milo_historia_escuchada") and milo_tratamiento == "sin_aceptar"
    $ flags["qa_orfanato_opcion"] = "Preguntar cómo ayudarlo"
    call conversacion_npc_ciudadela("milo_orfanato")
    $ assert milo_tratamiento == "consulta"
    call nerea_cuidado_milo
    $ assert milo_tratamiento == "nessa"
    call nessa_preparado_milo
    $ assert milo_tratamiento == "savia"
    $ inventario["savia_viva"] = 2
    call nessa_preparado_milo
    $ assert milo_tratamiento == "savia" and inventario["savia_viva"] == 2
    $ inventario["savia_viva"] = 5
    call nessa_preparado_milo
    $ assert milo_tratamiento == "llevando" and inventario["savia_viva"] == 2 and inventario["jarabe_milo"] == 1
    $ current_node = "templo_refugio"
    call nerea_cuidado_milo
    $ assert current_node == "orfanato_ciudadela" and not puesta_dialogo
    $ assert milo_tratamiento == "completada" and inventario["jarabe_milo"] == 0 and inventario["dibujo_milo"] == 1
    call nerea_cuidado_milo
    $ assert inventario["dibujo_milo"] == 1
    $ flags["qa_orfanato_opcion"] = "Volver después"
    call dialogo_milo_orfanato
    $ dia += 1
    call dialogo_milo_orfanato
    $ assert diario_misiones_secundarias["milo_ventana"]["estado"] == "completada"
    $ flags["qa_orfanato_opcion"] = "Ahora no"
    scene expression NODOS["taberna_marta"]["bg"]
    call encargo_pan_marta
    $ assert pan_orfanato == "sin_aceptar"
    $ flags["qa_orfanato_opcion"] = "Investigar quién"
    call encargo_pan_marta
    $ assert pan_orfanato == "investigar"
    $ assert any(et == "rastro_pan_orfanato" for txt,et in acciones_arcos_nodo("avenida_principal"))
    call rastro_pan_orfanato
    $ assert pan_orfanato == "rastro"
    $ flags["qa_orfanato_opcion"] = "Escucharlo primero"
    scene bg_orfanato
    call dialogo_nico_orfanato
    $ assert pan_orfanato == "rastro"
    $ flags["qa_orfanato_opcion"] = "Acompañarlo"
    call dialogo_nico_orfanato
    $ assert pan_orfanato == "acuerdo"
    $ flags["qa_orfanato_opcion"] = "Volver cuando"
    scene expression NODOS["taberna_marta"]["bg"]
    show marta1 at sprite_nodo(230)
    show prota neutral at sprite_nodo(1060)
    call encargo_pan_marta
    $ assert pan_orfanato == "acuerdo" and not puesta_dialogo
    $ oro = 0
    $ flags["qa_orfanato_opcion"] = "Proponer"
    call encargo_pan_marta
    $ assert pan_orfanato == "completada" and oro == 0 and flags["nico_reparacion"] == "entregas" and not puesta_dialogo
    $ assert diario_misiones_secundarias["pan_orfanato"]["estado"] == "completada"
    $ assert not any(et == "rastro_pan_orfanato" for txt,et in acciones_arcos_nodo("avenida_principal"))
    call dialogo_nico_orfanato
    $ pan_orfanato = "acuerdo"
    $ oro = 50
    $ flags["qa_orfanato_opcion"] = "Pagar las raciones"
    call encargo_pan_marta
    $ assert pan_orfanato == "completada" and oro == 38 and flags["nico_reparacion"] == "pago" and not puesta_dialogo
    call encargo_pan_marta
    $ assert oro == 38
    $ Path(config.basedir,"qa-orfanato08.txt").write_text("PASS: orfanato con fondo y tres NPC visibles, salida; historia de Milo una vez, consulta Nerea/Nessa, savia insuficiente sin consumo, preparado y dibujo únicos, visitas mismo día y posterior; pan solo tras aceptar, rastro, niño, aplazar sin perder estado, reparación mediante entregas sin oro o pago12, cierre persistente y sin doble cobro; Nico junto a Kael ante Marta.\n")
    $ renpy.quit()

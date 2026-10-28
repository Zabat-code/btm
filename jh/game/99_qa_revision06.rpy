init python:
    if renpy.os.environ.get("BTM_QA") == "revision06":
        config.label_overrides["game_over"] = "qa_revision06_muerte"
    def qa_revision06_auto():
        from pathlib import Path
        if renpy.get_screen("nodo_screen") or renpy.get_screen("pantalla_mochila"):
            return renpy.end_interaction(True)
        if renpy.get_screen("don_recibido"):
            return renpy.end_interaction(True)
        if renpy.get_screen("choice"):
            return renpy.run(renpy.get_screen("choice").scope["items"][0].action)
        if renpy.get_screen("battle_item_menu") and store.flags.get("forastero_prueba_iniciada"):
            return renpy.end_interaction("pocion")
        if renpy.get_screen("battle_menu") and store.flags.get("forastero_prueba_iniciada"):
            turno = getattr(store, "_turno_forastero", 1)
            modo = store.flags.get("qa_revision06_batalla", "atacar")
            accion = modo if turno >= 5 or modo == "huir" else "atacar"
            return renpy.end_interaction("objeto" if accion == "pocion" else accion)
        if renpy.get_screen("battle_hud") and store.flags.get("forastero_prueba_iniciada"):
            return renpy.end_interaction(True)
        if renpy.get_screen("say"):
            return renpy.end_interaction(True)

screen qa_revision06_auto():
    zorder 300
    timer .03 repeat True action Function(qa_revision06_auto)

label qa_revision06:
    show screen qa_revision06_auto
    scene bg_plaza_aldenbrock
    $ renpy.pause(.1, hard=True)
    python:
        from pathlib import Path
        for pid in COMPOSICION_GESTOS:
            for expr in ("neutral", "feliz", "triste", "enojado", "sorprendido", "enojada", "sorprendida"):
                assert renpy.has_image(pid + " " + expr)
                img = renpy.get_registered_image((pid, expr))
                superficie = renpy.load_surface(img)
                assert superficie.get_width() == 1024 and superficie.get_height() == 1536
        dia = 1
        bloque = "mañana"
        flags["ataque_aldea"] = False
        assert npc_visible("hector")
        dia = 2
        assert npc_visible("hector")
        bloque = "tarde"
        assert not npc_visible("hector")
        dia = 5
        bloque = "mañana"
        assert not npc_visible("hector")
        assert opciones_trueque(TRUEQUES_PERRIN)[-1] == ("Volver", "volver")
        inventario.clear()
        assert opciones_trueque(TRUEQUES_PERRIN) == [("Volver", "volver")]
        inventario["hierba"] = 3
        assert (TRUEQUES_PERRIN["pociones"]["texto"], "pociones") in opciones_trueque(TRUEQUES_PERRIN)
        assert realizar_trueque(TRUEQUES_PERRIN, "pociones")[0]
        assert inventario["hierba"] == 0 and inventario["pocion"] == 2
        _qa06_int = intelecto
        _qa06_bloque = bloque
    call trueques_perrin
    call trueques_lia
    $ config.skipping = "slow"
    $ detener_salto()
    $ assert config.skipping is None
    call estudiar_con_aldric
    $ assert intelecto == _qa06_int + 1 and bloque == "tarde"
    $ dia = 1
    $ bloque = "noche"
    call cena_familia_dorian
    $ assert flags["cena_familia_dorian"] and dia == 2 and bloque == "mañana"
    $ bloque = "noche"
    call dialogo_familia_mira
    $ assert flags["cena_familia_mira"] and dia == 3
    $ dia = 5
    call pedir_busqueda_hector
    $ assert flags["hector_busqueda_aceptada"]
    call buscar_hector_bosque
    $ assert flags["hector_busqueda_rastro"]
    $ flags["sombra_respuestas"] = []
    $ iniciar_mision("don_sombra", "QA", "QA", "QA")
    call preguntas_forastero
    call preguntas_forastero
    call preguntas_forastero
    $ assert flags["sombra_respuestas"] == ["a_favor"] * 3
    $ flags["sombra_robo_aceptado"] = True
    call robar_libro_forastero
    $ assert flags["sombra_libro_robado"]
    $ flags["sombra_libro_entregado"] = True
    $ player_don = None
    $ flags["qa_revision06_batalla"] = "huir"
    call batalla_prueba_forastero
    $ assert flags["forastero_partio"] and player_don is None
    $ flags["forastero_partio"] = False
    $ iniciar_mision("don_sombra", "QA", "QA", "QA")
    $ flags["qa_revision06_batalla"] = "atacar"
    call batalla_prueba_forastero
    python:
        assert player_don == "sombra" and flags["forastero_partio"]
        assert asegurar_recursos("prota")[0]["hp"] == 1
        _e = crear_enemigo("QA", 100, 0, 10, 3, 8, "tierra", "corte", False, "soldado1")
        _qa06_hp = _e.hp
        _e.defendiendo = True
        _e.recibir_dano(0)
        assert _e.hp == _qa06_hp and _e.reaccion_tipo == "fallo"
        _e.recibir_dano(10)
        assert _e.reaccion_tipo == "normal"
        _e.impacto_critico = True
        _e.recibir_dano(10)
        assert _e.reaccion_tipo == "critico" and not _e.impacto_critico
        _trans = transform_reaccion(_e)
        renpy.render(_trans(renpy.get_registered_image(("soldado1",))), 1280, 720, 0, 0)
        Path(config.basedir, "qa-revision06-parcial.txt").write_text("PASS: 49 cargas reales de expresiones y alias; horarios de Héctor; trueques filtrados y retorno; estudio consume tanda; cenas Mira y Dorian; búsqueda desde día 5; tres preguntas; robo; huida irreversible; victoria de Sombra a 1 HP; reacciones fallo, normal y crítico, render del transform.\n")
    $ player_don = None
    $ flags["qa_revision06_batalla"] = "defender"
    call batalla_prueba_forastero
    $ assert flags.get("qa_revision06_muerto") and asegurar_recursos("prota")[0]["hp"] == 0
    $ flags["qa_revision06_muerto"] = False
    $ flags["qa_revision06_batalla"] = "pocion"
    $ inventario["pocion"] = 1
    $ restaurar_grupo()
    call batalla_prueba_forastero
    $ assert flags.get("qa_revision06_muerto") and asegurar_recursos("prota")[0]["hp"] == 0 and inventario["pocion"] == 0
    python:
        Path(config.basedir, "qa-revision06.txt").write_text(Path(config.basedir, "qa-revision06-parcial.txt").read_text() + "PASS: game over real por defender o beber poción tras el cuarto turno.\n")
    python:
        caidos.clear()
        restaurar_grupo()
        party_activa[:] = ["mira", "dorian"]
        _qa06_b = preparar_batalla([crear_enemigo("Revisión", 100, 0, 10, 3, 8, "tierra", "corte", False, "soldado1")], "bg_claro_entrenamiento")
        _qa06_b.turno = _qa06_b.heroes[0]
        _qa06_b.mensaje = "Revisión visual de impactos y controles persistentes"
    show screen battle_hud
    $ registrar_reaccion(_qa06_b.enemies[0], "fallo")
    $ registrar_reaccion(_qa06_b.heroes[0], "critico")
    $ renpy.pause(.06, hard=True)
    $ renpy.screenshot(str(Path(config.basedir, "qa-revision06-combate.png")))
    $ renpy.pause(.3, hard=True)
    hide screen battle_hud
    $ combate_actual = None
    $ current_node = "puertas_ciudadela"
    scene bg_ciudadela_plaza
    show vecina_elfa1 at sprite_dialogo
    $ renpy.pause(.1, hard=True)
    $ renpy.screenshot(str(Path(config.basedir, "qa-revision06-civil.png")))
    $ renpy.pause(.1, hard=True)
    call qa_mapa_cierres
    $ renpy.quit()

label qa_revision06_muerte:
    $ flags["qa_revision06_muerto"] = True
    return

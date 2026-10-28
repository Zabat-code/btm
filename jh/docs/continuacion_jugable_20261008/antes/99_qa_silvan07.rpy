init 190 python:
    if renpy.os.environ.get("BTM_QA") == "silvan07":
        config.label_overrides["start"] = "qa_silvan07"

    def qa_silvan07_tick():
        if renpy.get_screen("choice"):
            items = renpy.get_screen("choice").scope["items"]
            return renpy.run(items[store.flags.get("qa_silvan_eleccion", 0)].action)
        if renpy.get_screen("battle_target"):
            return renpy.end_interaction(enemigos_vivos()[0])
        if renpy.get_screen("battle_menu"):
            return renpy.end_interaction("atacar")
        if renpy.get_screen("say") or renpy.get_screen("battle_hud") or renpy.get_screen("don_recibido"):
            return renpy.end_interaction(True)

screen qa_silvan07_auto():
    timer .03 repeat True action Function(qa_silvan07_tick)

label qa_silvan07:
    show screen qa_silvan07_auto
    python:
        from pathlib import Path
        bloque = "mañana"
        nivel = 8
        flags["llegada_ciudadela"] = True
        flags["orfanato_abierto"] = True
        current_node = "orfanato_ciudadela"
        assert nodo_destino_disponible(current_node, "templo_refugio")
        normal = crear_enemigo_db("lobo_ceniza")
        manada = lobos_escolta_silvan()
        alfa = lobos_escolta_silvan(True)[0]
        assert len(manada) == 3 and all(e.df == normal.df * 2 for e in manada)
        assert alfa.df == normal.df * 3 and alfa.hp_max == normal.hp_max * 3
        assert alfa.evasion_bonus == normal.evasion_bonus * 2 > 0
        assert alfa.sin_recompensa and alfa.victoria_hp_ratio is not None
        frases_bajas_pendientes[:] = [("Kael", "Veinte. Frase antigua")]
        gremio_encargos["goblins"] = "cobrado"
        assert aceptar_encargo_gremio("escolta")
        current_node = "puertas_ciudadela"
        assert nodo_de_npc("mercader_escolta") == current_node
        assert "mercader_escolta" in npcs_visibles_nodo(current_node)
        gameshark_one_hit = True
        gameshark_god_mode = True
        silvan_etapa = 0
        _qa_bajas_antes = sum(bestiario_derrotados.values())
    call escolta_silvan_cueva
    python:
        assert silvan_etapa == 5 and silvan_postura == "a_favor"
        assert estado_encargo_gremio("escolta") == "resuelto"
        assert sum(bestiario_derrotados.values()) == _qa_bajas_antes + 6
        assert not frases_bajas_pendientes
        assert current_node == "puertas_ciudadela"
        assert nodo_de_npc("mercader_escolta") == "distrito_artesanal"
        assert cobrar_encargo_gremio("escolta")
        assert not cobrar_encargo_gremio("escolta")
        gremio_encargos["escolta"] = "aceptado"
        silvan_etapa = 3
        flags["qa_silvan_eleccion"] = 1
    call escolta_silvan_cueva
    $ assert silvan_postura == "en_contra" and silvan_etapa == 5
    $ Path(config.basedir, "qa-silvan07.txt").write_text("PASS: salida orfanato habilitada; Silvan visible puertas; manadas 3 lobos defensa x2; alfa HP x3 defensa x3 evasión x2, sin botín ni baja; ruta completa; ambas posturas; pago único; frases antiguas limpiadas. Combates abreviados con GameShark, no prueba de balance.\n")
    $ renpy.quit()

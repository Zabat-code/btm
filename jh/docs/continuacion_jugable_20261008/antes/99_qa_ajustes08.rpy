init 290 python:
    if renpy.os.environ.get("BTM_QA") == "ajustes08":
        config.label_overrides["start"] = "qa_ajustes08"

    def qa_ajustes08_tick():
        screen = renpy.get_screen("pantalla_mochila")
        if screen:
            if store.flags.get("qa_grupo_paso", 0) == 0:
                renpy.run(Function(quitar_companero, "mira"))
                store.flags["qa_grupo_paso"] = 1
                return
            if store.flags["qa_grupo_paso"] == 1:
                assert "mira" not in store.party_activa and "mira" in store.party_reserva
                assert screen.scope["tab"] == "party"
                renpy.screenshot(config.basedir + "/qa-grupo-abierto08.png")
                store.flags["qa_grupo_paso"] = 2
                renpy.run(Function(activar_companero, "mira"))
                return
            assert "mira" in store.party_activa and screen.scope["tab"] == "party"
            return renpy.end_interaction("cerrar")

screen qa_ajustes08_auto():
    timer .2 repeat True action Function(qa_ajustes08_tick)

label qa_ajustes08:
    python:
        from pathlib import Path
        import statistics
        nivel = 8
        player_don = "fuego"
        arma_elegida = "corte"
        ajuste_dificultad = 0
        party_activa[:] = ["mira", "theron"]
        party_reserva[:] = ["wren", "sable", "dorian", "elyra"]
        flags["wren_combates_restantes"] = 0
        caidos.clear()
        restaurar_grupo()
        assert ARMAS_PERSONAJE["theron"][1] == "mazas" and arma_personaje("theron") == "mazas"
        rival = enemigo_sable_coliseo()
        normal = crear_enemigo_db("sable")
        normal.mult_dano_duelo = 2
        b = preparar_batalla([rival], "bg_coliseo")
        theron_hero = next(h for h in b.heroes if h.pid == "theron")
        assert theron_hero.arma == "mazas"
        assert rival.nivel == 8 and rival.atk == 31 and rival.hp_max == 850 and rival.mdef == 7
        medidas=[]
        for h in b.heroes:
            antes = statistics.mean(calcular_dano(normal,h)*2 for _ in range(100))
            ahora = statistics.mean(calcular_dano(rival,h)*2 for _ in range(100))
            assert ahora > antes*1.7
            medidas.append("%s: HP%d daño antes%.1f/ahora%.1f" % (h.pid,h.hp_max,antes,ahora))
        assert orientar_rival_combate(rival).xzoom == -1
        assert orientar_rival_combate(theron_hero).xzoom == 1
        for pose in (None,"ataque","defensa","dano"):
            theron_hero.pose_arte = pose
            assert renpy.has_image(sprite_pose_combate(theron_hero))
        combate_actual = None
    show screen qa_ajustes08_auto
    call screen pantalla_mochila("party")
    hide screen qa_ajustes08_auto
    python:
        assert _return == "cerrar" and flags["qa_grupo_paso"] == 2
        tonico_nessa_estado = "sin_aceptar"
        assert not any(et == "buscar_ent_tonicos" for txt,et in acciones_arcos_nodo("sendero_karmilla"))
        ent = crear_enemigo_db("ent_joven")
        assert ent.ai_profile == "ent_tierra"
        party_activa[:] = []
        restaurar_grupo()
        b = preparar_batalla([ent])
        objetivo = b.heroes[0]
        objetivo.hp = objetivo.hp_max = 9999
        ejecutar_ia_enemigo(ent)
        mp0=ent.mp
        hp0=objetivo.hp
        mensaje=ejecutar_ia_enemigo(ent)
        assert "Raíces de Tierra" in mensaje and ent.mp == mp0-4 and objetivo.hp < hp0
        objetivo.afinidades_elementales["tierra"] = "nulo"
        ent.ai_turn = 3
        hp0=objetivo.hp
        ejecutar_ia_enemigo(ent)
        assert objetivo.hp == hp0
        ent.mp = 0
        ent.ai_turn = 5
        assert "magia se ha agotado" in ejecutar_ia_enemigo(ent)
        combate_actual = None
        tonico_nessa_estado = "en_curso"
        random.seed(7)
        renpy.random.seed(7)
        grupos = [generar_encuentro_zona("ciudadela") for _ in range(100)]
        triadas = [g for g in grupos if len(g)==3 and all(getattr(e,"db_id",None)=="ent_joven" for e in g)]
        assert 10 <= len(triadas) <= 50
        assert any(not all(getattr(e,"db_id",None)=="ent_joven" for e in g) for g in grupos)
        assert all(e.ai_profile == "ent_tierra" for g in triadas for e in g)
        Path(config.basedir,"qa-ajustes08.txt").write_text("PASS: Theron mazas real; cuatro poses; rival Sable mira derecha y aliados conservan orientación; retirar/reintegrar compañero mantiene menú Grupo; ents magia Tierra fuera y dentro de misión, PM/nulidad/agotamiento; grupos aleatorios3 sin botón. Sable daño nivel8: " + "; ".join(medidas) + "\n")
        party_activa[:] = ["theron", "mira"]
        restaurar_grupo()
        b = preparar_batalla([enemigo_sable_coliseo()], "bg_coliseo")
    show screen battle_hud
    pause .3
    $ renpy.screenshot(config.basedir + "/qa-theron-sable08.png")
    $ next(h for h in b.heroes if h.pid == "theron").pose_arte = "ataque"
    pause .3
    $ renpy.screenshot(config.basedir + "/qa-theron-ataque08.png")
    $ next(h for h in b.heroes if h.pid == "theron").pose_arte = "defensa"
    pause .3
    $ renpy.screenshot(config.basedir + "/qa-theron-defensa08.png")
    $ next(h for h in b.heroes if h.pid == "theron").pose_arte = "dano"
    pause .3
    $ renpy.screenshot(config.basedir + "/qa-theron-dano08.png")
    pause .1
    $ renpy.quit()

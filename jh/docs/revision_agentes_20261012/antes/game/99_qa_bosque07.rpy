init 240 python:
    if renpy.os.environ.get("BTM_QA") == "bosque07":
        config.label_overrides["start"] = "qa_bosque07"

label qa_bosque07:
    show screen qa_silvan07_auto
    python:
        from pathlib import Path
        bosque_escalon_desbloqueado = 0
        nivel = 3
        party_activa[:] = ["mira"]
        party_reserva[:] = []
        flags["gorrak_victorias"] = 0
        flags["gorrak_derrotado"] = False
        flags["sable_reclutada"] = False
        assert escalon_bosque_ciudadela() == 0
        assert all(len(generar_encuentro_zona("ciudadela")) == 1 for _ in range(20))
        nivel = 4
        party_activa[:] = ["mira", "dorian"]
        assert escalon_bosque_ciudadela() == 1
        assert all(len(generar_encuentro_zona("ciudadela")) == 2 for _ in range(20))
        party_activa[:] = []
        assert escalon_bosque_ciudadela() == 1
        flags["gorrak_victorias"] = 2
        flags["sable_reclutada"] = True
        nivel = 5
        assert escalon_bosque_ciudadela() == 1
        nivel = 6
        assert escalon_bosque_ciudadela() == 2
        renpy.random.seed(37)
        muestras = [generar_encuentro_zona("ciudadela") for _ in range(100)]
        assert all(len(es) in (2, 3) for es in muestras)
        assert any(len(es) == 3 for es in muestras)
        assert any(getattr(e, "elite_bosque", False) for es in muestras for e in es)
        assert all(sum(bool(getattr(e,"elite_bosque",False)) for e in es) <= 1 for es in muestras)
        assert all(bestiario_id(e.nombre) == e.db_id for es in muestras for e in es)
        nivel = 8
        bajo = crear_enemigo_db("goblin_ratero", nivel_enemigo_bosque("goblin_ratero", 2))
        nivel = 12
        alto = crear_enemigo_db("goblin_ratero", nivel_enemigo_bosque("goblin_ratero", 2))
        assert bajo.nivel < alto.nivel and bajo.hp_max < alto.hp_max
        nivel = 90
        assert nivel_enemigo_bosque("goblin_ratero", 2) == 7
        assert crear_enemigo_db("goblin_ratero").nivel == 1
        bosque_escalon_desbloqueado = 0
        nivel = 3
        party_activa[:] = []
        party_reserva[:] = []
        flags["gorrak_victorias"] = 0
        flags["sable_reclutada"] = False
        generar_encuentro_zona("aldenbrock")
        assert bosque_escalon_desbloqueado == 0
        nivel = 10
        flags["gorrak_victorias"] = 2
        flags["sable_reclutada"] = True
        party_activa[:] = ["mira", "dorian"]
        current_node = "sendero_karmilla"
        caidos.clear()
        restaurar_grupo()
        gameshark_one_hit = True
        gameshark_god_mode = True
        enemigos = generar_encuentro_zona("ciudadela")
    call iniciar_batalla(enemigos, "bg_bosque_gris")
    $ assert _return
    $ Path(config.basedir, "qa-bosque07.txt").write_text("PASS: nivel3/1 compañero encuentros solos; nivel4/2 compañeros parejas persistentes; Gorrak V2+Sable requieren nivel6 para escalón mixto; 100 formaciones de 2/3, élites ocasionales máximo una y bestiario correcto; estadísticas crecen con nivel acotado, máximo regional+6; creación normal/otras zonas intactas; batalla mixta real ganada con GameShark. Balance pendiente de playtest.\n")
    $ renpy.quit()

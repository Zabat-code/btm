init 220 python:
    if renpy.os.environ.get("BTM_QA") == "troll07":
        config.label_overrides["start"] = "qa_troll07"

    def qa_troll07_tick():
        if renpy.get_screen("battle_menu"):
            return renpy.end_interaction("huir" if store.flags.get("qa_troll_huir") else "atacar")
        return qa_silvan07_tick()

screen qa_troll07_auto():
    timer .03 repeat True action Function(qa_troll07_tick)

label qa_troll07:
    show screen qa_troll07_auto
    python:
        from pathlib import Path
        nivel = 8
        party_activa[:] = ["mira", "wren"]
        gameshark_one_hit = False
        gameshark_god_mode = False
        troll = crear_troll_rescate_dorian()
        assert troll.mdef == 18 and troll.agi > crear_troll_puente().agi
        hp0 = troll.hp
        troll.recibir_dano(100)
        assert troll.hp == hp0 - 50 and troll.defendiendo
        troll.recibir_dano(100)
        assert troll.hp == hp0 - 100 and troll.defendiendo
        normal = crear_enemigo("Prueba defensa normal", 500, 0, 10, 5, 5, "tierra", "impacto")
        normal.defendiendo = True
        hp0 = normal.hp
        normal.recibir_dano(100)
        assert normal.hp == hp0 - 50 and not normal.defendiendo
        normal.recibir_dano(100)
        assert normal.hp == hp0 - 150
        caidos.clear()
        restaurar_grupo()
        troll = crear_troll_rescate_dorian()
        b = preparar_batalla([troll])
        for h in b.heroes:
            h.hp = h.hp_max = 9999
        b.heroes[0].afinidades_elementales["tierra"] = "nulo"
        ejecutar_ia_enemigo(troll)
        hp_antes = [h.hp for h in b.heroes]
        mp_antes = troll.mp
        mensaje = ejecutar_ia_enemigo(troll)
        assert "Temblor de Tierra" in mensaje and troll.mp == mp_antes - 6
        assert b.heroes[0].hp == hp_antes[0]
        assert all(h.hp < hp for h, hp in zip(b.heroes[1:], hp_antes[1:]))
        assert troll.defendiendo
        troll.mp = 0
        troll.ai_turn = 3
        assert "magia se ha agotado" in ejecutar_ia_enemigo(troll)
        combate_actual = None
        gameshark_god_mode = True
        gameshark_one_hit = True
        flags["llegada_ciudadela"] = True
        flags["dorian_recuperado"] = False
        flags["dorian_perdido"] = True
        flags["buscar_dorian"] = True
        flags["troll_dorian_derrotado"] = False
        flags["hacha_hector_recuperada"] = False
        inventario.pop(HACHA_HECTOR, None)
        flags["qa_troll_huir"] = True
        current_node = "cueva_dorian_ciudadela"
        iniciar_mision("buscar_dorian", "Rescate QA", "Investigar cueva", "Encontrar a Dorian")
    call recuperar_dorian
    $ assert not flags["dorian_recuperado"] and not flags["troll_dorian_derrotado"]
    $ assert inventario.get(HACHA_HECTOR,0) == 0
    $ assert flags["buscar_dorian"] and current_node == "cueva_dorian_ciudadela"
    $ flags["qa_troll_huir"] = False
    call recuperar_dorian
    $ assert flags["dorian_recuperado"] and flags["troll_dorian_derrotado"]
    $ assert not flags["buscar_dorian"] and current_node == "barrio_refugiados"
    $ assert "dorian" in party_activa + party_reserva
    $ assert inventario[HACHA_HECTOR] == 1 and flags["hacha_hector_reconocida"]
    $ assert entregar_hacha_hector() == 0
    $ assert not any(i[0] == HACHA_HECTOR for i in recompensa_enemigo(crear_troll_rescate_dorian())[0])
    $ Path(config.basedir, "qa-troll07.txt").write_text("PASS: guardia permanente reduce dos golpes consecutivos a mitad; defensa normal se consume; troll MDEF18/AGI mayor al puente; magia Tierra grupal consume PM y respeta nulidad; agotamiento pasa a físico; huida real deja rescate pendiente; victoria real entrega hacha de Héctor única visible en botín, Dorian la reconoce y rescata/recluta Dorian y vuelve al barrio. Combate abreviado; balance pendiente de playtest.\n")
    $ renpy.quit()

init 210 python:
    if renpy.os.environ.get("BTM_QA") == "duelos07":
        config.label_overrides["start"] = "qa_duelos07"

label qa_duelos07:
    show screen qa_silvan07_auto
    python:
        from pathlib import Path
        nivel = 8
        player_name = "Kael"
        player_don = "fuego"
        party_activa[:] = ["mira", "wren"]
        flags["llegada_ciudadela"] = True
        flags["wren_combates_restantes"] = 3
        current_node = "entrada_coliseo"
        bloque = "mañana"
        inventario["pocion"] = 5
        assert any(label == "pruebas_duelos_coliseo" for txt, label in acciones_arcos_nodo(current_node))
        flags["gorrak_victorias"] = 0
        assert enemigo_gorrak_revancha().mdef == 1
        flags["gorrak_victorias"] = 1
        assert enemigo_gorrak_revancha().mdef == 7
        assert enemigo_gorrak_revancha(1).mdef == 1
        assert enemigo_gorrak_revancha(2).mdef == 7
        normal = crear_enemigo_db("sable")
        sable_duelo = enemigo_sable_coliseo()
        assert sable_duelo.mdef == 7 and sable_duelo.evasion_bonus == .20
        assert sable_duelo.mult_dano_duelo == 2
        assert abs(ctb_delay(sable_duelo) * 2 - ctb_delay(normal)) <= 1
        restaurar_grupo()
        b = preparar_batalla([sable_duelo])
        for h in b.heroes:
            h.hp = h.hp_max = 9999
            h.afinidades_elementales = {el:"resiste" for el in RUNAS_SABLE}
            h.afinidades_elementales["sombra"] = "debil"
        assert elegir_runa_sable(b.heroes, 1) == "sombra"
        renpy.random.seed(17)
        mensaje1 = ejecutar_ia_enemigo(sable_duelo)
        assert sable_duelo.ai_turn == 1 and sable_duelo.runa_preparada == "sombra"
        vida_antes_runa = [h.hp for h in b.heroes]
        mensaje2 = ejecutar_ia_enemigo(sable_duelo)
        assert sable_duelo.ai_turn == 2 and "runa de sombra" in mensaje2
        assert [h.hp for h in b.heroes] == vida_antes_runa
        for h in b.heroes:
            h.estados = {"inmunidad":2}
        ejecutar_ia_enemigo(sable_duelo)
        vida_antes_runa = [h.hp for h in b.heroes]
        mensaje4 = ejecutar_ia_enemigo(sable_duelo)
        assert "runa" in mensaje4 and "resiste" in mensaje4
        assert [h.hp for h in b.heroes] == vida_antes_runa
        assert all(h.estados == {"inmunidad":2} for h in b.heroes)
        combate_actual = None
        gameshark_god_mode = True
        gameshark_one_hit = True
        _qa_duelos_antes = guardar_practica_coliseo()
        _qa_duelos_oro = oro
        _qa_duelos_exp = exp_actual
    call duelo_practica_coliseo("gorrak1")
    $ assert guardar_practica_coliseo() == _qa_duelos_antes
    call duelo_practica_coliseo("gorrak2")
    $ assert guardar_practica_coliseo() == _qa_duelos_antes
    call duelo_practica_coliseo("sable")
    $ assert guardar_practica_coliseo() == _qa_duelos_antes
    $ assert oro == _qa_duelos_oro and exp_actual == _qa_duelos_exp
    $ Path(config.basedir, "qa-duelos07.txt").write_text("PASS: Gorrak V1 MDEF1/V2 MDEF7, versiones forzadas sin alterar victorias; Sable MDEF7, CTB x2 velocidad, daño x2, evasión 20%; runas turnos 2/4 sin daño directo, selección por susceptibilidad e inmunidad respetada; tres prácticas reales, recursos/inventario/flags/bestiario restaurados, sin EXP/oro ni consumir contrato Wren. Combates abreviados; no certifica balance.\n")
    $ renpy.quit()

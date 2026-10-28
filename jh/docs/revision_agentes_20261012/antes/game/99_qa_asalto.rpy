# QA aislada: BTM_QA=asalto ASALTO_QA_VARIANTE=luz|sombra
init 130 python:
    if renpy.os.environ.get("BTM_QA")=="asalto":
        def qa_asalto_fallo(*args):
            from pathlib import Path
            import os
            detalle = "".join(args[0].format()) if args and hasattr(args[0],"format") else str(args)
            Path(config.basedir,"qa-asalto-fallo.txt").write_text(detalle)
            os._exit(1)
        config.exception_handler = qa_asalto_fallo

    def qa_asalto_medicion(nodo,lv):
        store.nivel=lv
        store.caidos.clear(); store.recursos_party.clear()
        store.party_activa[:]=["sable"] if nodo=="coliseo" else ["sable","theron"]
        store.asalto_gorrak_temporal = nodo=="coliseo"
        b = preparar_batalla([asalto_guardian(nodo)])
        e = b.enemies[0]
        acciones=0; turnos=0; curaciones=0
        while turnos<300 and not fin_batalla_check():
            actor=elegir_actor(); b.turno=actor
            if actor in b.heroes:
                acciones+=1
                if getattr(e,"cargando_ataque",False) and not actor.defendiendo:
                    actor.defendiendo=True
                    consumir_turno(actor,"defender")
                elif actor.hp<actor.hp_max*.35 and curaciones<6:
                    actor.curar(recuperacion_objeto("pocion",actor.hp_max))
                    curaciones+=1
                    consumir_turno(actor,"objeto")
                else:
                    e.recibir_dano(calcular_dano(actor,e),actor)
                    consumir_turno(actor,"atacar")
            else:
                ejecutar_ia_enemigo(actor)
                consumir_turno(actor,"atacar")
            turnos+=1
        store.asalto_gorrak_temporal=False
        return {"lugar":nodo,"nivel_grupo":lv,"victoria":b.ganada,"acciones_jugador":acciones,"acciones_enemigo":turnos-acciones,"pociones":curaciones,"vivos":sum(h.vivo for h in b.heroes)}

    def qa_asalto_auto():
        for nombre in ("asalto_equipo","asalto_nodo","battle_target","battle_menu","choice","say"):
            pantalla = renpy.get_screen(nombre)
            if not pantalla:
                continue
            if nombre == "asalto_equipo":
                aliados = asalto_aliados()
                elegidos = (["sable"] if "sable" in aliados else aliados[:1]) if pantalla.scope.get("limite",2)==1 else (["sable","theron"] if "sable" in aliados and "theron" in aliados else aliados[:2])
                return renpy.run(Return(elegidos))
            if nombre == "asalto_nodo":
                ruta = ["taberna_marta","muelle_ciudadela","barrio_refugiados","coliseo","muralla"] if store.qa_asalto_variante == "luz" else ["taberna_marta","coliseo","muralla"]
                pendientes = [n for n in ruta if n not in store.asalto["despejados"]]
                if pendientes:
                    store.current_node = pendientes[0]
                    return renpy.run(Return(("rescatar",pendientes[0])))
                if not store.flags.get("qa_asalto_captura_nodo"):
                    store.flags["qa_asalto_captura_nodo"] = True
                    renpy.screenshot(str(store.qa_asalto_dir/"rescate.png"))
                store.asalto["restante"] = .01
                return
            if nombre == "battle_target":
                return renpy.run(Return(pantalla.scope["enemigos"][0]))
            if nombre == "battle_menu":
                b = store.combate_actual
                if store.qa_asalto_variante=="sombra" and store.current_node=="muralla" and asalto_en_curso():
                    store.flags["qa_vencio_en_batalla"] = True
                    store.asalto["restante"] = .01
                    return renpy.run(Return("defender"))
                if asalto_jefe(b) and not store.flags.get("qa_asalto_captura_jefe"):
                    store.flags["qa_asalto_captura_jefe"] = True
                    renpy.screenshot(str(store.qa_asalto_dir/"destigio.png"))
                if any(h.pid=="gorrak_temporal" for h in b.heroes) and not store.flags.get("qa_asalto_captura_gorrak"):
                    store.flags["qa_asalto_captura_gorrak"] = True
                    renpy.screenshot(str(store.qa_asalto_dir/"gorrak.png"))
                return renpy.run(Return("atacar"))
            if nombre == "choice":
                return renpy.run(pantalla.scope["items"][0].action)
            if nombre == "say":
                return True

screen qa_asalto_auto_screen():
    zorder 250
    timer .05 repeat True modal True action Function(qa_asalto_auto)

screen qa_asalto_espera():
    zorder 300
    timer .5 modal True action Return()

label qa_asalto_ciudadela:
    python:
        from pathlib import Path
        Path(config.basedir,"qa-asalto-fallo.txt").write_text("")
        config.history_length = 1000
        qa_asalto_variante = renpy.os.environ.get("ASALTO_QA_VARIANTE","luz")
        qa_asalto_dir = Path(config.basedir,"docs/qa/asalto-"+qa_asalto_variante)
        qa_asalto_dir.mkdir(parents=True,exist_ok=True)
        gameshark_one_hit=False; gameshark_god_mode=False
        nivel = 14
        player_name = "Kael"
        player_don = qa_asalto_variante
        arma_elegida = "corte"
        current_node = "ciudadela_plaza"
        party_activa[:] = ["mira","dorian"]
        party_reserva[:] = list(ARQUETIPOS)
        caidos.clear(); recursos_party.clear()
        for pid in ARQUETIPOS:
            flags[pid+"_reclutado"] = True
        flags["dorian_recuperado"] = True
        dia_ciudadela = 29
        flags["demo_destigio_resuelto"] = False
        flags["asalto_ciudadela_iniciado"] = False
        assert not asalto_muerto("mira")
        caidos["mira"] = 1
        assert not asalto_muerto("mira") and not asalto_capaz("mira")
        caidos.clear()
        flags["mira_muerta"] = True
        assert "mira" not in asalto_roster_inicial()
        flags["mira_muerta"] = False
        asalto_preparar()
        assert set(party_activa)=={"sable","theron"}
        assert "mira" not in asalto_aliados() and "wren" not in asalto_aliados()
        assert asalto["ubicaciones"]["ralf"] == "taberna_marta"
        assert asalto["civiles"]["aprendiz_sacerdote"] == "a_salvo"
        asalto["fase"] = "rescate"
        asalto_reloj_actualizar(100.0); asalto_reloj_actualizar(103.0)
        assert asalto["restante"]==597.0
        assert not asalto_evacuacion("ralf","templo_refugio")
        assert asalto_resolver_rescate("taberna_marta")
        assert asalto["civiles"]["ralf"] == "a_salvo"
        assert "wren" in asalto_aliados()
        asalto["restante"] = 0
        assert not asalto_resolver_rescate("barrio_refugiados")
        asalto_cerrar_rescates()
        assert asalto["companeros"]["mira"] == "herido_grave"
        assert not flags.get("mira_muerta")
        caidos.clear(); recursos_party.clear()
        asalto["fase"] = "prueba"
        asalto_gorrak_temporal = True
        party_activa[:] = ["sable"]
        b = preparar_batalla([asalto_guardian("coliseo")])
        assert [h.pid for h in b.heroes]==["prota","sable","gorrak_temporal"]
        guardar_recursos_combate(b.heroes[-1])
        assert "gorrak_temporal" not in recursos_party
        asalto_gorrak_temporal = False
        b = preparar_batalla(asalto_formacion_destigio())
        d = asalto_jefe(b); h = b.heroes[0]
        assert d not in asalto_objetivos_directos()
        antes = d.hp
        assert d.recibir_dano(100,h)==0 and d.hp==antes
        magia_area = {"tipo":"ofensiva","elemento":"agua","poder":12,"mp":0,"area":True}
        ejecutar_magia(h,magia_area)
        assert d.hp<antes
        old_don = player_don
        player_don="sombra"
        hp_antes=h.hp
        h.recibir_dano(10,d)
        assert hp_antes-h.hp==15
        player_don="luz"
        hp_antes=h.hp
        h.recibir_dano(10,d)
        assert hp_antes-h.hp==10
        player_don=old_don
        # Dos acciones de exposición; seis secuaces en total, sin bucle infinito.
        rondas = 0
        while not b.ganada and rondas<10:
            for e in list(b.enemies):
                if getattr(e,"asalto_secuaz",False):
                    e.vivo=False; e.hp=0
            terminado = fin_batalla_check()
            if terminado:
                break
            assert d in asalto_objetivos_directos()
            consumir_turno(h,"atacar"); consumir_turno(h,"defender")
            fin_batalla_check()
            rondas+=1
        assert b.ganada and d.vivo and d.hp>0 and rondas==2
        b = preparar_batalla(asalto_formacion_destigio())
        d = asalto_jefe(b)
        asalto_contexto_dano="area"
        d.recibir_dano(99999,b.heroes[0])
        asalto_contexto_dano="directo"
        assert fin_batalla_check() and b.ganada and d.vivo and d.hp==1
        # Medición CTB sin trucos; no mide el tiempo real de decisión del jugador.
        import json
        mediciones=[qa_asalto_medicion(n,lv) for lv in (10,14,18) for n in ASALTO_GUARDIANES]
        qa_asalto_dir.joinpath("balance_ctb.json").write_text(json.dumps(mediciones,ensure_ascii=False,indent=2))
        dragon=asalto_dragón()
        gameshark_one_hit=True
        dragon.recibir_dano(dragon.hp+100)
        assert dragon.hp==1 and dragon.vivo
        gameshark_one_hit=False
        asalto_preparar()
        asalto["fase"]="rescate"
        asalto["restante"]=100.0
    show screen asalto_pausa
    call screen qa_asalto_espera
    $ assert asalto["restante"]==100.0
    hide screen asalto_pausa
    call screen qa_asalto_espera
    $ assert 98.0 < asalto["restante"] < 100.0
    $ qa_asalto_dir.joinpath("pausa.txt").write_text("PASS: pausa modal no consume tiempo; al continuar el cronómetro vuelve a descontar.\n")
    python:
        nivel=14
        # Reiniciar las condiciones y ejecutar escenas reales hasta fin de demo.
        combate_actual=None; asalto={}
        caidos.clear(); recursos_party.clear()
        flags["asalto_ciudadela_iniciado"]=False
        party_activa[:]=["mira","dorian"]
        party_reserva[:]=list(ARQUETIPOS)
        gameshark_one_hit=True
        gameshark_god_mode=True
        dia_ciudadela=30
        flags["dragon_ceniza_escapo"]=False
        qa_asalto_dir.joinpath("logica.txt").write_text("PASS: muertes vs caídos; roster; Ralf/posada; bloqueo de rescates; tiempo; heridos; Gorrak temporal; protección de Destigio; área; daño del vínculo; ambas victorias; límite de seis secuaces.\n")
    show screen qa_asalto_auto_screen
    call mision_dragon_ceniza
    call encuentro_dragon_ceniza
    $ assert flags["dragon_ceniza_escapo"] and not flags["dragon_ceniza_encargo"]
    $ qa_asalto_dir.joinpath("dragon.txt").write_text("PASS: encargo, combate real y retirada con vida; el asalto reconoce su regreso.\n")
    $ current_node="ciudadela_plaza"
    jump ciudadela_loop

label qa_asalto_final:
    python:
        assert flags["demo_destigio_resuelto"] and flags["ysolda_secuestrada"]
        assert asalto["fase"]=="terminado"
        assert "gorrak_temporal" not in party_activa and "gorrak_temporal" not in party_reserva
        assert not flags.get("gorrak_muerto")
        assert asalto["civiles"]["ralf"]=="a_salvo"
        if qa_asalto_variante=="luz":
            assert asalto["companeros"]["mira"]=="recuperado"
            assert all(n in asalto["despejados"] for n in ASALTO_GUARDIANES)
        else:
            assert asalto["companeros"]["mira"]=="herido_grave"
            assert asalto["civiles"]["familias_refugiadas"]=="herido_grave"
            assert flags.get("qa_vencio_en_batalla") and "muralla" not in asalto["despejados"]
        assert asegurar_recursos("prota")[0]["hp"] < maximos_personaje("prota")[0]
        textos="\n".join(getattr(h,"what","") for h in _history_list)
        qa_asalto_dir.joinpath("dialogos.txt").write_text(textos)
        assert "¡Monstruo bastardo!" in textos
        assert ("¿Serás tú la luz" in textos) if qa_asalto_variante=="luz" else ("hijo del herrero" in textos)
        assert ("Quieto. Vas a abrirte" in textos) if qa_asalto_variante=="luz" else ("Soy Nerea" in textos)
        qa_asalto_dir.joinpath("flujo.txt").write_text("PASS: inicio automático día 30, rescates reales, Gorrak/elección, expiración desde nodo, Destigio/secuaces, diálogos condicionados, Holy, secuestro, despertar, heridas y guardado final. Combates abreviados con GameShark: no certifica balance ni duración.\n")
    $ renpy.quit()

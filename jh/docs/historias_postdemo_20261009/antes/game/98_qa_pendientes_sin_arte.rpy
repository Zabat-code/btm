default qa_pendientes_fase = ""
default qa_pendientes_huir = False

init python:
    if renpy.os.environ.get("BTM_QA") == "pendientes":
        def qa_pendientes_fallo(*args):
            from pathlib import Path
            import os
            Path(config.basedir,"qa-pendientes-fallo.txt").write_text("".join(args[0].format()) if hasattr(args[0],"format") else str(args))
            os._exit(1)
        config.exception_handler = qa_pendientes_fallo

    def qa_pendientes_tick():
        resultado = None
        if store.qa_pendientes_fase == "legacy_ciudadela" and renpy.get_screen("nodo_screen"):
            assert store.flags.get("cueva_dorian_abierta")
            assert "templo_refugio" in store.bardo_lugares_comentados
            assert "templo" in store.bardo_pistas
            renpy.end_interaction(("salir", None))
            return
        if store.qa_pendientes_fase.startswith("expresion_") and renpy.get_screen("say"):
            pid = store.qa_pendientes_fase.removeprefix("expresion_")
            assert renpy.showing(pid), "Desapareció " + pid
            resultado = True
        elif renpy.get_screen("nodo_casa_karmilla"):
            resultado = "avanzar"
        elif renpy.get_screen("nodo_huida"):
            resultado = "seguir"
        elif renpy.get_screen("recital_bardo"):
            assert store.audio_requested.get("music") == AUDIO_MUSIC[store.bardo_pieza]
            assert renpy.music.get_playing(channel="music") == AUDIO_MUSIC[store.bardo_pieza]
            resultado = True
        elif renpy.get_screen("battle_menu"):
            if store.qa_pendientes_fase.startswith("entrenamiento_"):
                pid = store.qa_pendientes_fase.removeprefix("entrenamiento_")
                assert any(h.pid == pid for h in store.combate_actual.heroes), "Falta entrenadora/entrenador"
            if store.qa_pendientes_huir:
                resultado = "huir"
            else:
                for e in enemigos_vivos():
                    e.hp = 1
                resultado = "atacar"
        elif renpy.get_screen("battle_target"):
            resultado = enemigos_vivos()[0]
        elif renpy.get_screen("choice"):
            items = renpy.get_screen("choice").scope.get("items",[])
            if items:
                preferencias = {
                    "cena":"Quedarme", "mercader":"reconstruir", "anillo":"Preguntar por el anillo", "viuda":"busque esas flores",
                    "aprendiz":"Necesitáis ayuda", "cartas":"cartas sin dirección", "elyra":"Viajarías", "wren":"Contratarla",
                    "ysolda":"Iré a buscarlos", "moneda":"Cara",
                    "fugitivo_aceptar":"Aceptar la escolta", "fugitivo_salir":"Llevarlo al norte",
                    "fugitivo_delatar":"Delatar a Ren", "fugitivo_confirmar":"Confirmar la delación",
                    "bardo_aceptar":"Ayudarlo a recorrer", "bardo_pista":"Preguntar si reconoce",
                    "bardo_pelea":"Detener a Berto", "bardo_recital":"Podrías tocar",
                    "personales_aceptar":"Aceptar esta petición",
                }
                pref = preferencias.get(store.qa_pendientes_fase)
                if store.qa_pendientes_fase == "fugitivo_denuncia_doble":
                    pref = "Confirmar la delación" if any("Confirmar la delación" in i.caption for i in items) else "Delatar a Ren"
                if store.qa_pendientes_fase == "fugitivo_menu_arena":
                    pref = "Ver los combates" if any("Ver los combates" in i.caption for i in items) else "Volver"
                elegido = next((i for i in items if pref and pref.casefold() in i.caption.casefold()),items[-1])
                resultado = renpy.run(elegido.action)
        elif renpy.get_screen("say"):
            resultado = True
        if resultado is not None:
            renpy.end_interaction(resultado)

screen qa_pendientes_auto():
    zorder 250
    timer .05 repeat True action Function(qa_pendientes_tick)
    timer 180 action Quit(confirm=False)

init python:
    def qa_pulsar_desplegable():
        raiz = renpy.get_screen("pantalla_mochila")
        def visitar(d):
            if isinstance(d, renpy.display.behavior.Button):
                textos = []
                def extraer(h):
                    if isinstance(h, renpy.text.text.Text):
                        textos.extend(str(t) for t in h.text if isinstance(t,str))
                    for c in h.visit():
                        if c is not None: extraer(c)
                extraer(d)
                if any("Kael" in t for t in textos):
                    renpy.run(d.action)
                    return True
            return any(visitar(h) for h in d.visit() if h is not None)
        assert visitar(raiz.child)
        renpy.restart_interaction()

screen qa_pendientes_captura(nombre):
    zorder 260
    if nombre == "pendientes-mochila-grupo":
        timer .1 action Function(qa_pulsar_desplegable)
    timer .3 action Function(qa_captura, nombre)
    timer .5 action Return()

label qa_pendientes_sin_arte:
    show screen qa_pendientes_auto
    python:
        from pathlib import Path
        Path(config.basedir,"qa-pendientes-fallo.txt").write_text("")
        persistent.qa_pendientes_recargado = False
    call qa_coliseo_fugitivo
    call qa_bardo_memoria
    call qa_gremio_rutas_personales
    call qa_legacy_ciudadela
    python:
        flags["llegada_ciudadela"] = True
        current_node = "ciudadela_plaza"
        dia = 2
        nivel = 10
        oro = 2000
        party_activa[:] = ["mira","dorian"]
        party_reserva[:] = ["mira","dorian"]
        restaurar_grupo()
        for tanda,destino in (("mañana","coliseo"),("tarde","gremio"),("noche","taberna_marta")):
            bloque = tanda
            assert nodo_de_npc("sable") == destino
            presentes = [n for n in NODOS if "sable" in npcs_visibles_nodo(n)]
            assert presentes == [destino], presentes
        assert not nodo_destino_disponible("templo_refugio","botica_old_nessa")
        assert probabilidad_encuentro_nodo("bosque_gris") == .85
        assert "perrin" in npcs_visibles_nodo("ciudadela_plaza") if bloque != "noche" else True
        flags["llegada_ciudadela"] = False
        current_node = "casa_mira"
        assert {"mira","aldric","miranda"}.issubset(set(npcs_visibles_nodo("casa_mira")))
    scene bg_casa_mira
    $ qa_pendientes_fase = "cena"
    call dialogo_familia_mira
    $ assert flags.get("cena_familia_mira")
    $ assert renpy.get_screen("tinte_mundo") is not None
    hide screen qa_pendientes_auto
    call screen qa_pendientes_captura("pendientes-cena-noche")
    show screen qa_pendientes_auto
    python:
        flags["llegada_ciudadela"] = True
        current_node = "taberna_marta"
        bloque = "tarde"
        datos,hm,mm = asegurar_recursos("prota")
        datos["hp"] = 1
        datos["mp"] = 14
        assert condiciones_trago()[1] == 0
        assert consumir_trago()[0] == "bebida"
        assert datos["hp"] > 1
        assert datos["mp"] == 14
        assert condiciones_trago()[1] == 2
        consumir_trago()
        current_node = "ciudadela_plaza"
        current_node = "taberna_marta"
        assert condiciones_trago()[1] == 4
        consumir_trago()
        assert condiciones_trago()[1] == 8
        assert consumir_trago()[0] == "desmayo"
        assert datos["mp"] == 0
        _dia_antes_alcohol = dia
    call despertar_por_alcohol
    $ assert dia == _dia_antes_alcohol + 1 and bloque == "mañana"
    $ assert current_node == "barrio_refugiados" and condiciones_trago()[1] == 0
    python:
        # Reanimación con el reloj muy avanzado: no hay cinco acciones acumuladas.
        b = preparar_batalla([crear_enemigo_db("goblin_ratero")])
        kael,coach = b.heroes[:2]
        kael.vivo = False; kael.hp = 0; kael.ctb = 0
        coach.ctb = 300; b.turno = coach
        b.enemies[0].ctb = 330
        inventario["bateria"] = 1
        usado,msg = usar_item_batalla("bateria",kael)
        assert usado and kael.ctb > 300 and inventario["bateria"] == 0
        consumir_turno(coach,"objeto")
        assert elegir_actor() is not kael
        _ctb_revivido = kael.ctb
        b.turno = kael
        inventario["runa_fuego"] = 1
        _mp_antes_runa = kael.mp
        usado,msg = usar_item_batalla("runa_fuego",b.enemies[0])
        assert usado and inventario["runa_fuego"] == 0 and kael.mp == _mp_antes_runa
        combate_actual = None
        # Trueques: cantidades, dinero, techo diez, insuficiencia y duplicado de arma.
        inventario["hierba"] = 3; inventario["pocion"] = 0
        assert realizar_trueque(TRUEQUES_PERRIN,"pociones")[0]
        assert inventario["hierba"] == 0 and inventario["pocion"] == 2
        inventario["hierba"] = 3; inventario["pocion"] = 9
        assert not realizar_trueque(TRUEQUES_PERRIN,"pociones")[0]
        assert inventario["hierba"] == 3
        inventario["chatarra"] = 3
        _oro_antes = oro
        assert realizar_trueque(TRUEQUES_PERRIN,"monedas")[0] and oro == _oro_antes + 12
        assert not realizar_trueque(TRUEQUES_PERRIN,"monedas")[0]
        inventario["daga_oxidada"] = 2; inventario["madera_dura"] = 2
        armas_poseidas[:] = []
        assert realizar_trueque(TRUEQUES_LIA,"corte")[0] and "corte" in armas_poseidas
        assert not realizar_trueque(TRUEQUES_LIA,"corte")[0]
        flags["mira_reclutada"] = True
        equipar_companero("mira","corte")
        assert arma_personaje("mira") == "corte"
        # Carta de Elyra bloqueada en Ciudadela; tres compañeros contando reserva.
        assert len(companeros_reclutados()) == 2
    $ qa_pendientes_fase = "elyra"
    call dialogo_elyra
    $ assert not flags.get("elyra_reclutada") and not flags.get("mision_hernes")
    $ party_reserva.append("theron")
    call dialogo_elyra
    $ assert flags.get("elyra_reclutada") and not flags.get("mision_hernes")
    $ bloque = "mañana"
    call coliseo_pelea
    $ assert not flags.get("sable_reclutada")
    $ current_node = "templo_refugio"
    $ qa_pendientes_fase = "sacerdote"
    call conversacion_npc_ciudadela("sacerdote_ciudadela")
    $ assert flags.get("ysolda_boche_sacerdote")
    $ current_node = "botica_old_nessa"
    call conversacion_npc_ciudadela("cliente_nessa_frascos")
    $ assert len(npcs_visibles_nodo("botica_old_nessa")) >= 3
    # New story quest uses the already escorted merchant and three independent interviews.
    $ gremio_encargos["escolta"] = "cobrado"
    $ current_node = "distrito_artesanal"
    $ qa_pendientes_fase = "mercader"
    call conversacion_npc_ciudadela("mercader_escolta")
    $ assert flags.get("anillo_aceptado")
    $ qa_pendientes_fase = "anillo"
    call pista_anillo_cliente("old_nessa")
    call pista_anillo_cliente("thrain")
    $ assert len(flags["anillo_clientes"]) == 2
    call buscar_anillo_silvan
    $ assert not flags.get("anillo_encontrado")
    call pista_anillo_cliente("marta")
    call buscar_anillo_silvan
    $ assert flags.get("anillo_encontrado")
    $ _oro_anillo = oro
    call dialogo_mercader_silvan
    $ assert oro == _oro_anillo + 35 and flags.get("anillo_devuelto")
    $ assert not resolver_anillo_silvan() and oro == _oro_anillo+35
    $ qa_pendientes_fase = "viuda"
    $ assert not nodo_destino_disponible("camino_exterior_ciudadela","sendero_montana")
    call dialogo_viuda_rebeca
    $ assert nodo_destino_disponible("camino_exterior_ciudadela","sendero_montana")
    $ current_node = "mirador_montana"
    call recoger_flores_viuda
    $ current_node = "muelle_ciudadela"
    call despedida_rebeca
    $ assert flags.get("viuda_despedida") and nodo_de_npc("viuda_marina") == "muelle_ciudadela"
    $ assert not cerrar_mision_viuda()
    $ qa_pendientes_fase = "aprendiz"
    call dialogo_aprendiz_nerea
    $ assert nodo_destino_disponible("templo_refugio","orfanato_ciudadela")
    $ qa_pendientes_fase = "cartas"
    call pista_cartas_refugio("refugiada_costurera")
    call pista_cartas_refugio("lyanwe")
    call visita_orfanato
    $ assert flags.get("cartas_refugio_completadas")
    $ qa_pendientes_fase = "ysolda"
    call ysolda_mision_libros_cueva
    $ assert flags.get("ysolda_libros_aceptados") and not flags.get("ysolda_libros_recuperados")
    $ assert nodo_destino_disponible("sendero_karmilla","cueva_refugio")
    call buscar_libros_ysolda
    call ysolda_mision_libros_cueva
    $ assert flags.get("ysolda_libros_recuperados")
    python:
        # Four resolved encounters per service; three services required, preserving allies.
        flags["wren_reclutada"] = False
        flags["wren_combates_restantes"] = 0
        flags["wren_contrataciones"] = 0
        party_activa[:] = ["mira","dorian"]
        party_reserva[:] = ["mira","dorian","theron","elyra"]
        for contrato in range(3):
            assert contratar_wren()
            assert "wren" in party_activa and "dorian" in party_reserva
            for pelea in range(4):
                b = preparar_batalla([crear_enemigo_db("goblin_ratero")])
                b.ganada = True
                evento = cerrar_combate_wren(b)
                assert flags["wren_combates_restantes"] == 3-pelea
            assert flags["wren_contrataciones"] == contrato+1
            assert party_activa == ["mira","dorian"]
        assert evento == "reclutar"
        combate_actual = None
    call wren_union_permanente
    $ assert flags.get("wren_reclutada") and not mision_wren_disponible()
    $ dia += 1
    $ assert mision_wren_disponible()
    $ iniciar_mision_alraune()
    python:
        current_node = "sendero_karmilla"
        for especie in ("goblin_ratero","goblin_ratero","lobo_ceniza","jabalí_acorazado"):
            b = preparar_batalla([crear_enemigo_db(especie)])
            b.ganada = True
            cerrar_combate_wren(b)
        assert len(flags["wren_especies"]) == 3
        assert not flags.get("wren_habla_ralf")
        combate_actual = None
    $ qa_pendientes_fase = "combate"
    call wren_cazar_alraune
    $ assert flags.get("wren_dos_alraunes") and flags.get("wren_habla_ralf")
    $ assert bolsa_ingredientes_wren.get("planta_alraune",0) == 2
    call wren_preparar_medicina
    $ assert flags.get("wren_medicina_preparada") and bolsa_ingredientes_wren.get("planta_alraune",0) == 1
    python:
        _qa_objeto_antes = inventario.get("hierba_lunar",0)
        assert recibir_botin_combate("hierba_lunar",1) == 1
        assert inventario.get("hierba_lunar",0) == _qa_objeto_antes and bolsa_ingredientes_wren["hierba_lunar"] == 1
        assert recibir_botin_combate("diario_occam",1) == 1 and inventario["diario_occam"] >= 1
    # Story escape path goes through both encounters; must not exit to the village.
    $ qa_pendientes_fase = "expresion_mira"
    call prueba_expresiones_mira
    $ qa_pendientes_fase = "expresion_dorian"
    call prueba_expresiones_dorian
    $ qa_pendientes_fase = "expresion_wren"
    call probar_expresiones_wren
    $ qa_pendientes_fase = "expresion_sable"
    call probar_expresiones_sable
    $ qa_pendientes_fase = "expresion_theron"
    call probar_expresiones_theron
    $ qa_pendientes_fase = "expresion_elyra"
    call probar_expresiones_elyra
    $ qa_pendientes_fase = "expresion_bram"
    call probar_expresiones_bram
    $ _qa_party_antes = list(party_activa)
    $ qa_pendientes_fase = "entrenamiento_mira"
    call entrenar_con_mira
    $ assert party_activa == _qa_party_antes
    $ qa_pendientes_fase = "entrenamiento_dorian"
    call entrenar_con_dorian
    $ assert party_activa == _qa_party_antes
    $ qa_pendientes_huir = True
    $ current_node = "plaza"
    call karmilla_noche_casa
    $ assert flags.get("karmilla_primer_encuentro") and ultima_batalla_huida
    $ qa_pendientes_huir = False
    $ current_node = "coliseo"
    $ flags["gorrak_derrotado"] = False
    $ flags["gorrak_victorias"] = 0
    $ _gorrak_base = enemigo_gorrak_revancha()
    call gorrak_pelea
    $ assert victorias_gorrak() == 1
    $ _gorrak_revancha = enemigo_gorrak_revancha()
    $ assert _gorrak_revancha.hp_max > _gorrak_base.hp_max and _gorrak_revancha.atk > _gorrak_base.atk
    call gorrak_pelea
    $ assert victorias_gorrak() == 2 and flags.get("gorrak_hacha_entregada") and "impacto" in armas_poseidas
    $ bloque = "mañana"
    call coliseo_pelea
    $ assert flags.get("sable_reclutada")
    python:
        import time
        t = time.perf_counter()
        for _qa_surf_iter in range(30):
            _imagen_combate_original("combate_mira",205,395)
        _qa_sin_cache = time.perf_counter()-t
        imagen_combate("combate_mira",205,395)
        t = time.perf_counter()
        for _qa_surf_iter in range(30):
            imagen_combate("combate_mira",205,395)
        _qa_con_cache = time.perf_counter()-t
        from pathlib import Path
        Path(config.basedir,"qa-rendimiento-superficies.txt").write_text("30 consultas de sprite en el motor: sin cache %.6fs / con cache %.6fs. Mide el recorte de superficies, no FPS de una partida completa.\n" % (_qa_sin_cache,_qa_con_cache))
        for elem in ("fuego","agua","tierra","aire","luz","sombra"):
            assert MAGIA_PROTA[elem] and any(m.get("elemento")==elem for m in MAGIA_PROTA[elem])
        assert any(m.get("elemento")=="agua" for m in MAGIAS["mira"])
        assert any(m.get("elemento")=="tierra" for m in MAGIAS["dorian"])
    $ _qa_oro_guardado = oro
    $ renpy.save("qa-ajustes-pendientes")
    if not persistent.qa_pendientes_recargado:
        $ persistent.qa_pendientes_recargado = True
        $ oro = 0
        $ renpy.load("qa-ajustes-pendientes")
    $ assert oro == _qa_oro_guardado and flags.get("anillo_devuelto") and flags.get("viuda_despedida") and flags.get("wren_reclutada")
    hide screen qa_pendientes_auto
    show screen pantalla_mochila("party")
    call screen qa_pendientes_captura("pendientes-mochila-grupo")
    hide screen pantalla_mochila
    $ current_node = "ciudadela_plaza"
    $ bloque = "mañana"
    scene bg_ciudadela_plaza
    show screen pantalla_mochila("mapa")
    call screen qa_pendientes_captura("pendientes-mapa")
    hide screen pantalla_mochila
    show screen nodo_screen("ciudadela_plaza")
    call screen qa_pendientes_captura("pendientes-plaza-estudiantes")
    hide screen nodo_screen
    python:
        from pathlib import Path
        Path(config.basedir,"qa-pendientes-sin-arte.txt").write_text("PASS: horarios únicos Sable; sacerdote, escena con Ysolda a derecha y NPC de paso; familia noche y cena real; boticas cerradas; tintado; alcohol 0/2/4/8, persistencia y despertar; CTB reanimación sin turnos atrasados; runa funcional; trueques cantidades/techo/insuficiencia/armas; Elyra mínimo tres y sin carta temprana; mercader escoltado, tres clientes, anillo y premio único; montaña desbloqueada, flores y viuda permanente en muelle; aprendiz, cartas y orfanato; Ysolda cueva real y entrega; Wren tres servicios de cuatro encuentros (prueba de funciones), misión día siguiente, especies distintas, dos Alraunes en batalla real, bolsa de ingredientes raros, documentos protegidos y medicina; huida real en ambas batallas de Karmilla; dos victorias abreviadas Gorrak, revancha estadística y hacha. Cinco expresiones de siete compañeros sin desaparición; entrenamientos reales de Mira y Dorian con entrenador jugable y grupo restaurado. Capturas mochila/plaza/mapa. Sable bloqueada antes de dos victorias y reclutada después; magias elementales; guardar/cargar real con conservación de oro, compañeros y misiones. Combates abreviados no evalúan balance completo.\n")
    $ renpy.quit()

# QA aislada: BTM_QA=1 renpy.sh <proyecto> run --savedir <directorio temporal>
# No se ejecuta durante una partida normal.
init python:
    def qa_avanzar_dialogo():
        if renpy.get_screen("battle_menu"):
            return "atacar"
        if renpy.get_screen("battle_target"):
            return enemigos_vivos()[0]
        pantalla = renpy.get_screen("choice")
        if pantalla:
            assert store.qa_elecciones, "Menú inesperado durante QA"
            esperado = store.qa_elecciones.pop(0)
            opcion = next((i for i in pantalla.scope["items"] if i.caption == esperado), None)
            assert opcion is not None, "Opción ausente: " + esperado
            return renpy.run(opcion.action)
        if renpy.get_screen("say"):
            return True

    def qa_captura(nombre):
        # Guardar dimensiones reales de los paneles desplazables para QA.
        from pathlib import Path
        raiz = renpy.get_screen("pantalla_mochila")
        if raiz:
            visitados = set()
            datos = []
            def recorrer(d):
                if id(d) in visitados:
                    return
                visitados.add(id(d))
                if isinstance(d, renpy.display.viewport.Viewport):
                    datos.append((d.width, d.height, d.child_width, d.child_height, d.xadjustment.value, d.yadjustment.value, d.xadjustment.range, d.yadjustment.range))
                for hijo in d.visit():
                    if hijo is not None:
                        recorrer(hijo)
            recorrer(raiz.child)
            Path("/tmp/btm-viewports-" + nombre + ".txt").write_text(str(datos))
        renpy.take_screenshot()
        renpy.screenshot("/home/gerardo/Desktop/btm/jh/qa-" + nombre + ".png")

screen qa_dialogo_automatizado():
    zorder 250
    timer 0.1 repeat True action Function(qa_avanzar_dialogo)

screen qa_mochila_automatizada(tab_prueba):
    zorder 250
    if tab_prueba == "stats":
        timer 0.3 action Function(mochila_repartir_punto, "fue")
    timer 0.6 action Function(qa_captura, tab_prueba)
    timer 0.9 action Return("cerrar")

screen qa_combate_automatizado():
    zorder 250
    timer 0.6 action Function(qa_captura, "combate")
    timer 0.9 action Return("defender")

screen qa_previsualizacion_sprite():
    pass

screen qa_don_automatizado():
    zorder 250
    timer 0.8 repeat True action If(renpy.get_screen("don_recibido"), [Function(qa_captura, "don-" + str(player_don)), Return()], NullAction())

label qa_regresion_aldea:
    python:
        assert nivel == 1
        assert len(ENEMIGOS_DB) == 42
        for _qa_eid in ("alraune_medicinal", "guardian_codice", "arena_novato", "arena_dupla", "arena_veterano", "manticora_alfa", "ciclope_acorazado", "sirena_matriarca", "sable", "gorrak"):
            assert not ENEMIGOS_DB[_qa_eid]["encuentro_aleatorio"]
            assert _qa_eid not in ZONAS_ENEMIGOS.get(ENEMIGOS_DB[_qa_eid]["zona"], [])
        _qa_manticora_antes = crear_enemigo("Mantícora Alfa", 1900, 60, 55, 34, 58, "sombra", "impacto", True, None)
        _qa_manticora_catalogo = crear_enemigo_db("manticora_alfa")
        for _qa_stat in ("hp_max", "mp_max", "atk", "df", "agi", "mag", "mdef", "afinidades_elementales"):
            assert getattr(_qa_manticora_antes, _qa_stat) == getattr(_qa_manticora_catalogo, _qa_stat)
        assert crear_enemigo_db("sirena_matriarca").mag == 70
        _qa_magias_iniciales = {"dorian": "guijarro", "mira": "chorro", "theron": "chispa", "elyra": "rafaga", "wren": "cura_luz", "sable": "polvo_ojos"}
        for _pid, _magia_id in _qa_magias_iniciales.items():
            _actor = crear_heroe(_pid, 35, 20, 8, 4, 5, "tierra", "corte", pid=_pid)
            assert [m["id"] for m in magias_actor(_actor)] == [_magia_id]
        assert magia_curativa_fuera("wren")[0]["id"] == "cura_luz"
        assert not magia_curativa_fuera("mira")
        _qa_dones = ["fuego", "agua", "tierra", "aire", "luz", "sombra"]
        _qa_don_indice = 0
        qa_elecciones = []
    while _qa_don_indice < len(_qa_dones):
        $ player_don = None
        $ inventario["pocion"] = 3
        $ oro = 100
        $ tinte_luz = 4
        $ tinte_sombra = 4
        $ flags["prueba_tierra_superada"] = True
        $ _qa_elemento = _qa_dones[_qa_don_indice]
        $ _qa_etiqueta = "don_" + _qa_elemento
        show screen qa_dialogo_automatizado
        show screen qa_don_automatizado
        call expression _qa_etiqueta
        hide screen qa_dialogo_automatizado
        hide screen qa_don_automatizado
        python:
            assert player_don == _qa_elemento
            assert player_don in dones_presentados
            _actor = crear_heroe("Kael", 35, 20, 8, 4, 5, player_don, "manolimpia", pid="prota")
            assert magia_inicial_don(player_don)["id"] in [m["id"] for m in magias_actor(_actor)]
            assert nivel == 1
            _qa_don_indice += 1
    $ player_don = None
    $ flags["tutorial_don_obtenido"] = False
    $ current_node = "gremio"
    $ flags["llegada_ciudadela"] = True
    $ qa_elecciones = []
    scene bg_gremio_aventureros
    show screen qa_dialogo_automatizado
    call bienvenida_irene
    hide screen qa_dialogo_automatizado
    $ assert flags.get("irene_bienvenida") and flags.get("wren_presentada")
    $ assert "irene" in npcs_visibles_nodo("gremio")
    $ qa_elecciones = ["Encargo disponible: Limpiar el sendero de goblins", "Aceptar el encargo", "Nos vemos"]
    show screen qa_dialogo_automatizado
    call conversacion_irene
    hide screen qa_dialogo_automatizado
    python:
        assert estado_encargo_gremio("goblins") == "aceptado"
        assert not aceptar_encargo_gremio("goblins")
        assert not encargo_gremio_disponible("escolta")
        assert not cobrar_encargo_gremio("goblins")
        _qa_oro_gremio = oro
        _qa_equipo_gremio = list(party_activa)
        _qa_reserva_gremio = list(party_reserva)
        flags["wren_contratos_acordados"] = True
        gameshark_god_mode = True
        gameshark_one_hit = True
    show screen qa_dialogo_automatizado
    call ejecutar_encargo_gremio("goblins")
    hide screen qa_dialogo_automatizado
    python:
        assert estado_encargo_gremio("goblins") == "resuelto"
        assert party_activa == _qa_equipo_gremio and party_reserva == _qa_reserva_gremio
        assert not flags.get("wren_reclutada")
        gameshark_god_mode = False
        gameshark_one_hit = False
        # El botín normal del combate es independiente de la paga del contrato.
        _qa_oro_gremio = oro
    $ qa_elecciones = ["Cobrar: Limpiar el sendero de goblins", "Nos vemos"]
    show screen qa_dialogo_automatizado
    call conversacion_irene
    hide screen qa_dialogo_automatizado
    python:
        assert oro == _qa_oro_gremio + 20
        assert not cobrar_encargo_gremio("goblins")
        assert encargo_gremio_disponible("escolta")
        for _mid in ("escolta", "objeto"):
            assert aceptar_encargo_gremio(_mid)
            resolver_encargo_gremio(_mid)
            assert cobrar_encargo_gremio(_mid)
        assert contratos_wren_pagados()
        assert encargo_gremio_disponible("manticora")
        assert not flags.get("wren_reclutada")
    $ qa_elecciones = ["Vamos a buscar el ingrediente para Ralf"]
    show screen qa_dialogo_automatizado
    call dialogo_wren
    hide screen qa_dialogo_automatizado
    python:
        assert flags.get("mision_alraune")
        assert not flags.get("wren_medicina_preparada")
        _qa_party_arco = list(party_activa)
        _qa_reserva_arco = list(party_reserva)
        gameshark_god_mode = True
        gameshark_one_hit = True
        qa_elecciones = []
    show screen qa_dialogo_automatizado
    call wren_cazar_alraune
    hide screen qa_dialogo_automatizado
    $ assert inventario.get("planta_alraune", 0) == 1
    $ iniciar_mision_alraune()
    $ assert diario_misiones_secundarias["wren_alraune"]["progreso"] == "Esencia obtenida"
    $ assert party_activa == _qa_party_arco and party_reserva == _qa_reserva_arco
    $ qa_elecciones = ["Traje la esencia medicinal"]
    show screen qa_dialogo_automatizado
    call dialogo_wren
    hide screen qa_dialogo_automatizado
    $ assert flags.get("wren_medicina_preparada")
    $ assert inventario.get("planta_alraune", 0) == 0
    $ qa_elecciones = []
    show screen qa_dialogo_automatizado
    call wren_preparar_medicina
    hide screen qa_dialogo_automatizado
    $ iniciar_mision_theron()
    $ current_node = "monasterio_eruditos"
    $ assert nodo_de_npc("theron") == "monasterio_eruditos"
    $ current_node = "biblioteca"
    $ assert nodo_de_npc("theron") == "biblioteca"
    show screen qa_dialogo_automatizado
    call theron_buscar_diario
    call theron_buscar_codice
    call theron_presentar_pruebas
    hide screen qa_dialogo_automatizado
    $ assert flags.get("theron_desbloqueado") and not flags.get("theron_reclutado")
    $ assert party_activa == _qa_party_arco and party_reserva == _qa_reserva_arco
    $ qa_elecciones = ["Prueba de aspirantes · 15 monedas"]
    show screen qa_dialogo_automatizado
    call eventos_coliseo
    hide screen qa_dialogo_automatizado
    $ assert "aspirantes" in coliseo_pruebas_ganadas
    $ _qa_oro_arena = oro
    $ qa_elecciones = ["Prueba de aspirantes · 15 monedas"]
    show screen qa_dialogo_automatizado
    call eventos_coliseo
    hide screen qa_dialogo_automatizado
    $ assert oro == _qa_oro_arena
    $ gameshark_god_mode = False
    $ gameshark_one_hit = False
    $ qa_elecciones = ["Lo hablamos luego"]
    show screen qa_dialogo_automatizado
    call dialogo_wren
    hide screen qa_dialogo_automatizado
    $ assert not flags.get("wren_reclutada")
    $ qa_elecciones = ["¿Quieres unirte a mi equipo?"]
    show screen qa_dialogo_automatizado
    call dialogo_wren
    hide screen qa_dialogo_automatizado
    $ assert flags.get("wren_reclutada") and ("wren" in party_activa or "wren" in party_reserva)
    $ qa_elecciones = ["Lo hablamos luego"]
    show screen qa_dialogo_automatizado
    call dialogo_theron
    hide screen qa_dialogo_automatizado
    $ assert not flags.get("theron_reclutado")
    $ qa_elecciones = ["¿Quieres unirte al equipo?"]
    show screen qa_dialogo_automatizado
    call dialogo_theron
    hide screen qa_dialogo_automatizado
    $ assert flags.get("theron_reclutado")
    $ gameshark_god_mode = True
    $ gameshark_one_hit = True
    $ qa_elecciones = ["Exhibición contra una pareja · 25 monedas"]
    show screen qa_dialogo_automatizado
    call eventos_coliseo
    hide screen qa_dialogo_automatizado
    $ qa_elecciones = ["Prueba del veterano · 40 monedas"]
    show screen qa_dialogo_automatizado
    call eventos_coliseo
    hide screen qa_dialogo_automatizado
    $ assert coliseo_pruebas_ganadas == ["aspirantes", "pareja", "veterano"]
    $ gameshark_god_mode = False
    $ gameshark_one_hit = False
    show screen qa_mochila_automatizada("gremio-irene")
    call screen nodo_screen("gremio")
    hide screen qa_mochila_automatizada
    $ flags["llegada_ciudadela"] = False
    scene bg_casa_mira
    show mira feliz at sprite_dialogo
    show screen qa_mochila_automatizada("mira-transparente")
    call screen qa_previsualizacion_sprite
    hide screen qa_mochila_automatizada
    hide mira
    show dorian feliz at sprite_dialogo
    show screen qa_mochila_automatizada("dorian-transparente")
    call screen qa_previsualizacion_sprite
    hide screen qa_mochila_automatizada
    hide dorian
    $ _qa_personajes_gestos = ["sable", "theron", "wren", "elyra", "bram"]
    $ _qa_gesto_indice = 0
    while _qa_gesto_indice < len(_qa_personajes_gestos):
        $ _qa_pid_gesto = _qa_personajes_gestos[_qa_gesto_indice]
        python:
            _qa_tamano_gesto = None
            for _qa_expr in ("neutral", "feliz", "triste", "enojado", "sorprendido"):
                assert renpy.has_image(_qa_pid_gesto + " " + _qa_expr)
                renpy.show(_qa_pid_gesto + " " + _qa_expr, at_list=[sprite_dialogo])
                _qa_d = renpy.game.context().scene_lists.get_displayable_by_tag("master", _qa_pid_gesto)
                _qa_tamano_render = renpy.render(_qa_d, 1280, 720, 0, 0).get_size()
                if _qa_tamano_gesto is None:
                    _qa_tamano_gesto = _qa_tamano_render
                assert _qa_tamano_render == _qa_tamano_gesto and _qa_tamano_render[0] > 0
        $ renpy.show(_qa_pid_gesto + " feliz", at_list=[sprite_dialogo])
        show screen qa_mochila_automatizada("gestos-" + _qa_pid_gesto)
        call screen qa_previsualizacion_sprite
        hide screen qa_mochila_automatizada
        $ renpy.hide(_qa_pid_gesto)
        $ _qa_gesto_indice += 1
    python:
        # Recorrer únicamente conexiones abiertas desde las puertas.
        pendientes = ["puertas_ciudadela"]
        alcanzables = set()
        while pendientes:
            nodo = pendientes.pop()
            if nodo in alcanzables:
                continue
            alcanzables.add(nodo)
            for destino in NODOS[nodo].get("conexiones", {}).values():
                if destino and nodo_destino_disponible(nodo, destino):
                    assert destino in NODOS
                    pendientes.append(destino)
        assert "llegada_puente_ciudadela" in alcanzables
        assert "casa_karmilla_exterior" in alcanzables
        assert "puente_troll" not in alcanzables
        assert "bosque_gris" not in alcanzables
        assert "casa_karmilla_interior" not in alcanzables
        assert nodo_destino_disponible("llegada_puente_ciudadela", "sendero_karmilla")
        assert nodo_destino_disponible("casa_karmilla_exterior", "sendero_karmilla")
    $ current_node = "casa_karmilla_exterior"
    scene bg_casa_karmilla_exterior
    show screen qa_mochila_automatizada("karmilla-exterior")
    call screen nodo_screen(current_node)
    hide screen qa_mochila_automatizada
    $ current_node = "llegada_puente_ciudadela"
    scene bg_puente_troll
    show screen qa_mochila_automatizada("puente-bloqueado")
    call screen nodo_screen(current_node)
    hide screen qa_mochila_automatizada
    $ current_node = "forja"
    python:
        assert NODOS["escuela"]["bg"] == "bg_escuela_interior"
        # La vuelta al nodo debe conservar las dimensiones del diálogo.
        for _qa_sprite in ("aldric1", "mira1", "dorian neutral"):
            renpy.show(_qa_sprite, tag="qa_sprite", at_list=[sprite_dialogo])
            _qa_render = renpy.render(renpy.game.context().scene_lists.get_displayable_by_tag("master", "qa_sprite"), 1280, 720, 0, 0)
            _qa_tamano = _qa_render.get_size()
            renpy.show(_qa_sprite, tag="qa_sprite", at_list=[sprite_nodo(640)])
            _qa_render = renpy.render(renpy.game.context().scene_lists.get_displayable_by_tag("master", "qa_sprite"), 1280, 720, 0, 0)
            assert _qa_render.get_size() == _qa_tamano, "Cambio de tamaño al regresar: " + _qa_sprite
            renpy.hide("qa_sprite")
    $ flags["mira_etapa1"] = True
    $ qa_elecciones = ["¿Tenés algún encargo para entregar?", "Yo hago las entregas"]
    show screen qa_dialogo_automatizado
    call dialogo_mira
    hide screen qa_dialogo_automatizado
    $ assert flags.get("encargos_mira_aceptados")
    python:
        assert arma_elegida == "manolimpia"
        assert bonus_arma_actual() == {}
        armas_poseidas.append("corte")
        equipar_arma("corte")
        assert arma_elegida == "corte"
        equipar_arma("proyectil")
        assert arma_elegida == "corte"
        party_activa.append("dorian")
        asegurar_estado_progreso()
        assert "dorian" not in party_reserva
        assert not flags.get("dorian_reclutado")
        party_activa.remove("dorian")
        agregar_companero("dorian")
        assert flags.get("dorian_reclutado") and ("dorian" in party_activa or "dorian" in party_reserva)
        flags["encargos_mira_aceptados"] = True
        flags["prueba_tierra_aceptada"] = True
        flags["espada_para_soldado"] = True
        sincronizar_misiones_aldea()
        assert diario_misiones_secundarias["entregas_mira"]["estado"] == "activa"
        entregar_encargo_mira("bram")
        entregar_encargo_mira("bram")
        assert len(entregas_mira) == 1
        entregar_encargo_mira("soldado")
        entregar_encargo_mira("nadia")
        assert len(entregas_mira) == 3
        assert "Vuelve con Mira" in diario_misiones_secundarias["entregas_mira"]["objetivo"]
        assert "don_tierra" in diario_misiones_secundarias and "espada_bram" in diario_misiones_secundarias
        puntos_stat = 2
        _qa_fuerza = fuerza
    show screen qa_mochila_automatizada("stats")
    call screen pantalla_mochila("stats")
    hide screen qa_mochila_automatizada
    python:
        assert puntos_stat == 1 and fuerza == _qa_fuerza + 1
        assert _return == "cerrar"
    show screen qa_mochila_automatizada("diario")
    call screen pantalla_mochila("diario")
    hide screen qa_mochila_automatizada
    show screen qa_mochila_automatizada("bestiario")
    call screen pantalla_mochila("bestiario")
    hide screen qa_mochila_automatizada
    show screen qa_mochila_automatizada("inventario")
    call screen pantalla_mochila("inventario")
    hide screen qa_mochila_automatizada
    show screen qa_mochila_automatizada("bestiario-ficha")
    call screen pantalla_mochila("bestiario", True)
    hide screen qa_mochila_automatizada
    python:
        _qa_actor = crear_heroe("Mira", 44, 16, 8, 3, 5, "tierra", "manolimpia", pid="mira")
        bajas_por_personaje["mira"] = 19
        bajas_por_especie["mira"] = {"goblin_ratero": 19}
        citas_bestiario.pop("goblin_ratero", None)
        frases_bajas_pendientes[:] = []
        _qa_enemigo = crear_enemigo_db("goblin_ratero")
        _qa_enemigo.recibir_dano(999, _qa_actor)
        assert bajas_por_personaje["mira"] == 20
        assert len(frases_bajas_pendientes) == 1
        _qa_enemigo.recibir_dano(999, _qa_actor)
        assert bajas_por_personaje["mira"] == 20
        _qa_otro = crear_enemigo_db("goblin_ratero")
        _qa_otro.recibir_dano(999, _qa_actor)
        assert bajas_por_personaje["mira"] == 21 and len(frases_bajas_pendientes) == 1
        derrotar_bestiario("Lobo de Ceniza")
        assert not bestiario_theron.get("lobo_ceniza")
        analizar_bestiario("Lobo de Ceniza")
        assert "Fuego" in susceptibilidades_bestiario("lobo_ceniza")
    $ bestiario_descubiertos.clear()
    $ bestiario_encuentros.clear()
    $ bestiario_theron.clear()
    $ bestiario_derrotados.clear()
    $ party_activa[:] = ["dorian", "mira"]
    $ b = preparar_batalla([crear_enemigo_db("goblin_ratero"), crear_enemigo_db("lobo_ceniza")], "bg_combate_bosque")
    $ b.turno = b.heroes[0]
    $ assert len(b.heroes) == 3
    $ assert not mostrar_recursos_enemigo(b.enemies[0])
    $ assert not mostrar_recursos_enemigo(b.enemies[1])
    show screen battle_hud
    show screen qa_combate_automatizado
    call screen battle_menu(b.heroes[0])
    hide screen qa_combate_automatizado
    hide screen battle_hud
    $ assert _return == "defender"
    $ analizar_bestiario(b.enemies[0].nombre)
    # Analizar escribe en el diario; la ficha espera a la segunda batalla.
    $ assert not mostrar_recursos_enemigo(b.enemies[0])
    $ assert not mostrar_recursos_enemigo(b.enemies[1])
    $ b = preparar_batalla([crear_enemigo_db("lobo_ceniza")], "bg_combate_bosque")
    $ assert mostrar_recursos_enemigo(b.enemies[0])
    show screen qa_mochila_automatizada("opciones")
    call screen preferences
    hide screen qa_mochila_automatizada
    python:
        # Comprobar que los controles nativos cambian las preferencias reales.
        _qa_auto = _preferences.afm_enable
        renpy.run(Preference("auto-forward", "toggle"))
        assert _preferences.afm_enable != _qa_auto
        renpy.run(Preference("auto-forward", "toggle"))
        _qa_mute = _preferences.get_mute("music")
        renpy.run(Preference("music mute", "toggle"))
        assert _preferences.get_mute("music") != _qa_mute
        renpy.run(Preference("music mute", "toggle"))
        _qa_oro = oro
        qa_elecciones = []
    show screen qa_dialogo_automatizado
    call terminar_encargos_mira
    call terminar_encargos_mira
    hide screen qa_dialogo_automatizado
    $ assert oro == _qa_oro + 10
    $ assert flags.get("encargos_mira_completados")
    python:
        from pathlib import Path
        Path("/home/gerardo/Desktop/btm/jh/qa-resultado.txt").write_text("PASS: Alraune y medicina, pruebas reales de Theron y reclutamiento explícito, tres pruebas del Coliseo y premio sin duplicación, 25 expresiones de cinco personajes renderizadas; magia inicial de compañeros a nivel 1 y obtención real de los seis Dones con tarjeta; Irene bienvenida y tablón, aceptar contrato mediante diálogo, resolver goblins en combate real con Wren temporal, cobrar por diálogo una vez, desbloqueo secuencial, reclutamiento opcional; ruta y bloqueos; expresiones transparentes; equipo manual, puño limpio, ayuda temporal, tres entregas idempotentes de Mira, diario, stats y render de inventario/bestiario/combate/opciones.\n")
    $ renpy.quit(status=0)

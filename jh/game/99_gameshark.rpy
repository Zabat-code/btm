# renpy
# ════════════════════════════════════════════════════════════════
# BRAVIESTALE — 99_gameshark.rpy
# Herramientas de playtest. Esta build NO representa balance final.
# F10 abre/cierra el panel.
# ════════════════════════════════════════════════════════════════

default gameshark_god_mode = False
default gameshark_one_hit = False
default gameshark_no_encounters = False
default gameshark_bypass_locks = False
default gameshark_no_fatigue = False
default gameshark_qa_results = []

init -5 python:
    # Hotkey disponible durante la partida sin depender de la consola developer.
    if "gameshark_hotkey" not in config.overlay_screens:
        config.overlay_screens.append("gameshark_hotkey")

init python:
    GS_COMPANIONS = ["dorian", "mira", "theron", "wren", "elyra", "sable"]
    GS_DONS = ["fuego", "agua", "tierra", "aire", "luz", "sombra"]
    GS_WEAPONS = ["corte", "punzante", "mazas", "impacto"]

    def gs_notify(msg):
        renpy.notify("GameShark · " + msg)

    def gs_toggle(name):
        setattr(store, name, not bool(getattr(store, name, False)))
        gs_notify("%s: %s" % (name.replace("gameshark_", "").replace("_", " "), "ON" if getattr(store, name) else "OFF"))
        renpy.restart_interaction()

    def gs_full_heal():
        pids = ["prota"] + list(store.afinidad.keys())
        for pid in pids:
            try:
                datos, hpmax, mpmax = asegurar_recursos(pid)
                datos["hp"] = hpmax
                datos["mp"] = mpmax
            except Exception:
                pass
        store.caidos.clear()
        gs_notify("HP/MP restaurados; caídos limpiados")
        renpy.restart_interaction()

    def gs_add_gold(amount=1000):
        store.oro = max(0, int(store.oro) + int(amount))
        gs_notify("oro: %d" % store.oro)
        renpy.restart_interaction()

    def gs_set_gold(amount):
        store.oro = max(0, int(amount))
        gs_notify("oro: %d" % store.oro)
        renpy.restart_interaction()

    def gs_max_items():
        # Mantiene el límite normal de 10 para probar UI/uso sin crear stacks imposibles.
        known = set(store.inventario.keys())
        known.update(["pocion", "antidoto", "hierba", "bateria", "fenix"])
        for item in known:
            store.inventario[item] = 10
        gs_notify("inventario de prueba x10")
        renpy.restart_interaction()

    def gs_set_level(value):
        store.nivel = max(1, min(LEVEL_MAX, int(value)))
        store.exp_actual = 0
        gs_full_heal()
        gs_notify("nivel %d" % store.nivel)
        renpy.restart_interaction()

    def gs_level_delta(delta):
        gs_set_level(store.nivel + int(delta))

    def gs_stat_points(amount=10):
        store.puntos_stat = max(0, int(store.puntos_stat) + int(amount))
        gs_notify("puntos de stat: %d" % store.puntos_stat)
        renpy.restart_interaction()

    def gs_set_all_stats(value):
        v = max(1, min(STAT_MAX, int(value)))
        for attr in ["fuerza","defensa","agilidad","vitalidad","intelecto","sabiduria","percepcion","suerte","carisma","voluntad"]:
            setattr(store, attr, v)
        gs_full_heal()
        gs_notify("stats base = %d" % v)
        renpy.restart_interaction()

    def gs_set_time(new_block):
        if new_block in ("mañana", "tarde", "noche"):
            store.bloque = new_block
            if store.gameshark_no_fatigue:
                store.ultima_noche_dormida = store.dia
                store.dias_sin_dormir = 0
                store.fatiga_nivel = 0
            gs_notify("%s · día %d" % (new_block, store.dia))
            renpy.restart_interaction()

    def gs_day_delta(delta):
        store.dia = max(1, int(store.dia) + int(delta))
        if store.gameshark_no_fatigue:
            store.ultima_noche_dormida = store.dia
            store.dias_sin_dormir = 0
            store.fatiga_nivel = 0
        gs_notify("día %d" % store.dia)
        renpy.restart_interaction()

    def gs_teleport(node):
        if node in NODOS:
            store.current_node = node
            if node not in store.nodos_visitados:
                store.nodos_visitados.append(node)
            gs_notify("teleport → %s" % MAPA_NOMBRE.get(node, node.replace("_", " ").title()))
            renpy.restart_interaction()

    def gs_visit_all_nodes():
        store.nodos_visitados = list(NODOS.keys())
        gs_notify("todos los nodos marcados como visitados")
        renpy.restart_interaction()

    def gs_toggle_companion(pid):
        if pid in store.party_activa:
            store.party_activa.remove(pid)
            gs_notify("%s fuera de party" % pid.capitalize())
        else:
            if len(store.party_activa) >= MAX_PARTY_SIZE:
                store.party_activa.pop(-1)
            store.party_activa.append(pid)
            gs_notify("%s añadido a party" % pid.capitalize())
        renpy.restart_interaction()

    def gs_unlock_recruits():
        for pid in GS_COMPANIONS:
            store.flags[pid + "_reclutado"] = True
            if pid in store.afinidad:
                store.afinidad[pid] = max(store.afinidad.get(pid, 0), 50)
        gs_notify("reclutas marcados disponibles")
        renpy.restart_interaction()

    def gs_preparar_revision_integral():
        """Prepara un save de QA sin alterar la historia salvo flags de reclutamiento."""
        asegurar_estado_progreso()
        store.oro = max(store.oro, 999)
        for item in ("pocion", "eter", "antidoto", "hierba", "bateria"):
            store.inventario[item] = 10
        store.puntos_stat = max(store.puntos_stat, 10)
        for pid in GS_COMPANIONS:
            store.flags[pid + "_reclutado"] = True
            if pid not in store.party_reserva:
                store.party_reserva.append(pid)
        store.party_activa[:] = [pid for pid in GS_COMPANIONS if pid in store.party_reserva][:MAX_PARTY_SIZE]
        store.current_node = "ciudadela_plaza" if "ciudadela_plaza" in NODOS else store.current_node
        gs_notify("save listo: mochila, stats, party y Ciudadela")
        renpy.restart_interaction()

    def gs_set_don(don):
        store.player_don = don
        store.flags["tutorial_don_obtenido"] = True
        gs_notify("Don: %s" % don.capitalize())
        renpy.restart_interaction()

    def gs_set_weapon(weapon):
        store.arma_elegida = weapon
        store.flags["arma_inicial"] = True
        gs_notify("arma: %s" % weapon.capitalize())
        renpy.restart_interaction()

    def gs_toggle_flag(flag):
        store.flags[flag] = not bool(store.flags.get(flag, False))
        gs_notify("%s = %s" % (flag, store.flags[flag]))
        renpy.restart_interaction()

    def gs_reset_test_cheats():
        store.gameshark_god_mode = False
        store.gameshark_one_hit = False
        store.gameshark_no_encounters = False
        store.gameshark_bypass_locks = False
        store.gameshark_no_fatigue = False
        gs_notify("cheats desactivados")
        renpy.restart_interaction()

    def gs_auditoria_sistemas():
        """Chequeo no destructivo de los sistemas que se pulieron en la demo."""
        if "asegurar_estado_progreso" in globals():
            asegurar_estado_progreso()
        checks = []
        def check(nombre, ok, detalle):
            checks.append(("OK" if ok else "FALLO", nombre, detalle))
        check("Diario", isinstance(store.DIARIO_EVENTOS, list) and isinstance(store.diario_misiones_secundarias, dict),
              "%d eventos · %d misiones" % (len(store.DIARIO_EVENTOS), len(store.diario_misiones_secundarias)))
        check("Inventario y oro", isinstance(store.inventario, dict) and store.oro >= 0 and all(0 <= int(v) <= 10 for v in store.inventario.values()),
              "%d tipos · %d oro" % (len(store.inventario), store.oro))
        check("Puntos de stats", store.puntos_stat >= 0 and all(0 <= valor_stat(s) <= STAT_MAX for s in STAT_ATTRS),
              "%d puntos disponibles" % store.puntos_stat)
        check("Party activa", len(store.party_activa) <= MAX_PARTY_SIZE and len(set(store.party_activa)) == len(store.party_activa),
              "%d/%d activos" % (len(store.party_activa), MAX_PARTY_SIZE))
        check("Reserva de compañeros", all(pid in store.party_reserva for pid in store.party_activa),
              "%d disponibles" % len(store.party_reserva))
        check("Recompensas", "eter" in store.inventario and "pocion" in store.inventario and "hierba" in store.inventario,
              "IDs de recompensa presentes")
        check("Mochila Ciudadela", "ciudadela_plaza" in NODOS and "pantalla_mochila_abrir" in renpy.get_all_labels(),
              "ruta compartida disponible")
        store.gameshark_qa_results = checks
        fallos = len([c for c in checks if c[0] == "FALLO"])
        gs_notify("auditoria: %d fallos" % fallos)
        renpy.restart_interaction()

screen gameshark_hotkey():
    zorder 190
    key "K_F10" action Show("gameshark_panel")
    # Indicador pequeño para no confundir esta build con una release.
    frame:
        xalign 0.995
        yalign 0.995
        background Solid("#280d0dcc")
        padding (7, 3)
        text "TEST · F10" size 12 color "#ffb3a7"

screen gameshark_panel():
    modal True
    zorder 200
    default tab = "general"
    key "K_F10" action Hide("gameshark_panel")
    key "game_menu" action Hide("gameshark_panel")
    add Solid("#000000bb")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1080
        ysize 640
        background Solid("#17130df8")
        padding (18, 14)

        vbox:
            spacing 10
            hbox:
                xfill True
                text "GAMESHARK · PLAYTEST" size 28 color "#ffd37a" bold True
                null width 30
                text "F10 cierra · los cambios afectan el save actual" size 14 color "#a9a190" yalign 0.7

            hbox:
                spacing 8
                for _id, _txt in [("general","General"),("mundo","Mundo"),("party","Party"),("flags","Flags"),("auditoria","Auditoría")]:
                    textbutton _txt:
                        text_size 17
                        text_color ("#fff1c7" if tab == _id else "#9b927f")
                        action SetScreenVariable("tab", _id)

            null height 2

            if tab == "general":
                hbox:
                    spacing 18
                    vbox:
                        xsize 500
                        spacing 8
                        text "Supervivencia / combate" size 20 color "#d8c39a"
                        textbutton "Invencible: [gameshark_god_mode]" action Function(gs_toggle, "gameshark_god_mode")
                        textbutton "One-hit enemigos: [gameshark_one_hit]" action Function(gs_toggle, "gameshark_one_hit")
                        textbutton "Curar completamente" action Function(gs_full_heal)
                        textbutton "Sin encuentros aleatorios: [gameshark_no_encounters]" action Function(gs_toggle, "gameshark_no_encounters")
                        textbutton "Sin fatiga: [gameshark_no_fatigue]" action Function(gs_toggle, "gameshark_no_fatigue")
                        null height 6
                        text "Economía" size 20 color "#d8c39a"
                        hbox:
                            spacing 8
                            textbutton "+1,000 oro" action Function(gs_add_gold, 1000)
                            textbutton "9,999 oro" action Function(gs_set_gold, 9999)
                        textbutton "Inventario de prueba x10" action Function(gs_max_items)
                        textbutton "Preparar revisión integral" action Function(gs_preparar_revision_integral)
                    vbox:
                        xsize 500
                        spacing 8
                        text "Progresión" size 20 color "#d8c39a"
                        text "Nivel actual: [nivel] · EXP [exp_actual] · puntos [puntos_stat]" size 15 color "#c9c1ae"
                        hbox:
                            spacing 7
                            textbutton "-5" action Function(gs_level_delta, -5)
                            textbutton "-1" action Function(gs_level_delta, -1)
                            textbutton "+1" action Function(gs_level_delta, 1)
                            textbutton "+5" action Function(gs_level_delta, 5)
                            textbutton "Lv100" action Function(gs_set_level, 100)
                        hbox:
                            spacing 8
                            textbutton "+10 puntos" action Function(gs_stat_points, 10)
                            textbutton "Stats 20" action Function(gs_set_all_stats, 20)
                            textbutton "Stats 50" action Function(gs_set_all_stats, 50)
                        null height 6
                        text "Don" size 20 color "#d8c39a"
                        grid 3 2:
                            spacing 6
                            for _don in GS_DONS:
                                textbutton _don.capitalize() action Function(gs_set_don, _don)
                        null height 6
                        text "Arma" size 20 color "#d8c39a"
                        grid 2 2:
                            spacing 6
                            for _arma in GS_WEAPONS:
                                textbutton _arma.capitalize() action Function(gs_set_weapon, _arma)

            elif tab == "mundo":
                hbox:
                    spacing 18
                    vbox:
                        xsize 330
                        spacing 8
                        text "Tiempo" size 20 color "#d8c39a"
                        text "Día [dia] · [bloque.capitalize()]" size 17 color "#fff1c7"
                        hbox:
                            spacing 6
                            textbutton "Día -1" action Function(gs_day_delta, -1)
                            textbutton "Día +1" action Function(gs_day_delta, 1)
                        for _bloque in ["mañana", "tarde", "noche"]:
                            textbutton _bloque.capitalize() action Function(gs_set_time, _bloque)
                        null height 6
                        textbutton "Ignorar bloqueos: [gameshark_bypass_locks]" action Function(gs_toggle, "gameshark_bypass_locks")
                        textbutton "Marcar todos los nodos visitados" action Function(gs_visit_all_nodes)
                    vbox:
                        xsize 680
                        text "Teleport" size 20 color "#d8c39a"
                        text "Úsalo preferiblemente durante exploración, no en mitad de una escena." size 13 color "#9b927f"
                        viewport:
                            ysize 470
                            scrollbars "vertical"
                            mousewheel True
                            vbox:
                                spacing 4
                                for _node in sorted(NODOS.keys()):
                                    textbutton MAPA_NOMBRE.get(_node, _node.replace("_", " ").title()):
                                        xfill True
                                        text_size 15
                                        action [Function(gs_teleport, _node), Hide("gameshark_panel")]

            elif tab == "party":
                hbox:
                    spacing 24
                    vbox:
                        xsize 480
                        spacing 9
                        text "Party activa ([len(party_activa)]/[MAX_PARTY_SIZE])" size 20 color "#d8c39a"
                        text "Al añadir un tercero, sale el último miembro." size 13 color "#9b927f"
                        for _pid in GS_COMPANIONS:
                            textbutton "[('✓ ' if _pid in party_activa else '  ')][_pid.capitalize()]":
                                xfill True
                                action Function(gs_toggle_companion, _pid)
                        textbutton "Marcar todos como reclutables" action Function(gs_unlock_recruits)
                    vbox:
                        xsize 500
                        spacing 9
                        text "Afinidad" size 20 color "#d8c39a"
                        for _pid in GS_COMPANIONS:
                            hbox:
                                spacing 8
                                text "[_pid.capitalize()]: [afinidad.get(_pid,0)]" size 16 xsize 170 color "#d8d2c6"
                                textbutton "+10" action SetDict(afinidad, _pid, min(100, afinidad.get(_pid, 0) + 10))
                                textbutton "100" action SetDict(afinidad, _pid, 100)

            elif tab == "flags":
                text "Inspector de flags · úsalo para probar ramas; no asume que la combinación sea narrativamente válida." size 15 color "#d8c39a"
                viewport:
                    ysize 485
                    scrollbars "vertical"
                    mousewheel True
                    vbox:
                        spacing 3
                        for _flag in sorted(flags.keys()):
                            textbutton "[('ON ' if flags.get(_flag, False) else 'OFF')]  [_flag]":
                                xfill True
                                text_size 14
                                text_color ("#9fe09f" if flags.get(_flag, False) else "#aaaaaa")
                                action Function(gs_toggle_flag, _flag)

            elif tab == "auditoria":
                vbox:
                    spacing 10
                    text "AUDITORÍA DE SISTEMAS" size 23 color "#ffd37a"
                    text "Chequeo no destructivo del save actual." size 15 color "#aaa08e"
                    textbutton "Ejecutar auditoría" action Function(gs_auditoria_sistemas)
                    null height 6
                    if not gameshark_qa_results:
                        text "Todavía no se ejecutó ninguna revisión." size 17 color "#888888"
                    else:
                        for _estado, _nombre, _detalle in gameshark_qa_results:
                            text "[_estado]  [_nombre]: [_detalle]" size 17 color ("#9fe09f" if _estado == "OK" else "#ff8f82")

            hbox:
                xalign 1.0
                spacing 8
                textbutton "Desactivar cheats" action Function(gs_reset_test_cheats)
                textbutton "Cerrar" action Hide("gameshark_panel")

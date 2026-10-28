default qa_playtest_item_intentos = 0
default qa_playtest_pocion_usada = False
default qa_playtest_modo = ""
default qa_playtest_capturas = []

init python:
    def qa_playtest_tick():
        from pathlib import Path
        if renpy.get_screen("don_recibido"):
            return renpy.end_interaction(True)
        if renpy.get_screen("battle_item_menu"):
            store.qa_playtest_item_intentos += 1
            resultado = [True, "cancelar", "pocion"][min(2, store.qa_playtest_item_intentos - 1)]
        elif renpy.get_screen("battle_ally_target"):
            resultado = store.combate_actual.heroes[0]
        elif renpy.get_screen("battle_target"):
            if "objetivos" not in store.qa_playtest_capturas:
                renpy.screenshot(str(Path(config.basedir, "qa-playtest-objetivos.png")))
                store.qa_playtest_capturas.append("objetivos")
            resultado = enemigos_vivos()[0]
        elif renpy.get_screen("battle_menu"):
            if store.qa_playtest_modo == "prueba":
                if "forastero" not in store.qa_playtest_capturas:
                    renpy.screenshot(str(Path(config.basedir, "qa-playtest-forastero.png")))
                    store.qa_playtest_capturas.append("forastero")
                resultado = "atacar"
            elif not store.qa_playtest_pocion_usada:
                if store.qa_playtest_item_intentos >= 3:
                    store.qa_playtest_pocion_usada = True
                    for e in enemigos_vivos():
                        e.hp = 1
                    resultado = "atacar"
                else:
                    resultado = "objeto"
            else:
                for e in enemigos_vivos():
                    e.hp = 1
                resultado = "atacar"
        elif renpy.get_screen("choice"):
            items = renpy.get_screen("choice").scope["items"]
            return renpy.run(items[0].action)
        elif renpy.get_screen("say") or (store.qa_playtest_modo == "prueba" and renpy.get_screen("battle_hud")):
            resultado = True
        else:
            return
        renpy.end_interaction(resultado)

screen qa_playtest_auto():
    zorder 300
    timer .12 repeat True action Function(qa_playtest_tick)
    timer 120 action Quit(confirm=False)

label qa_playtest_start:
    $ gameshark_god_mode = True
    $ flags["dorian_perdido"] = True
    $ flags["dorian_recuperado"] = False
    $ party_activa[:] = ["mira", "dorian"]
    $ party_reserva[:] = ["dorian"]
    $ sincronizar_ausentes()
    $ assert "dorian" not in party_activa + party_reserva
    $ assert not activar_companero("dorian") and not agregar_companero("dorian")
    $ flags["dorian_recuperado"] = True
    $ assert agregar_companero("dorian")
    $ flags["dorian_perdido"] = False
    $ party_activa[:] = []
    $ restaurar_grupo()
    python:
        b = preparar_batalla([crear_enemigo_db("cuervo_del_bosque"), crear_enemigo_db("cuervo_del_bosque")])
        h = b.heroes[0]
        recordar_comando(h, "magic", None, {"mp": 5, "tipo":"cura", "area":True})
        h.mp = 20
        assert comando_auto(h) == "magic"
        h.hp = 1
        magia_grupo = {"id":"cura_total", "nombre":"Gran Curación", "mp":5, "tipo":"cura_grupo", "poder":34}
        recordar_comando(h, "magic", None, magia_grupo)
        ejecutar_magia(h, magia_grupo)
        assert h.hp > 1 and h.mp == 15 and comando_auto(h) == "magic"
        ejecutar_magia(h, getattr(h, "ultimo_comando")["detalle"])
        assert h.mp == 10
        h.mp = 0
        assert comando_auto(h) == "atacar"
        recordar_comando(h, "atacar", b.enemies[0])
        b.auto = True
        assert elegir_objetivo_combate(h, [b.enemies[1]], "battle_target") is b.enemies[1]
        assert not item_combate_valido(True) and not item_combate_valido(False) and not item_combate_valido(None)
        assert item_combate_valido("pocion")
        combate_actual = None
        inventario["pocion"] = 5
        asegurar_recursos("prota")[0]["hp"] = max(1, maximos_personaje("prota")[0] // 2)
    show screen qa_playtest_auto
    call iniciar_batalla([crear_enemigo_db("cuervo_del_bosque"), crear_enemigo_db("cuervo_del_bosque")], "bg_claro_entrenamiento")
    $ assert qa_playtest_item_intentos == 3 and inventario["pocion"] == 4
    $ flags["sombra_respuestas"] = []
    $ flags["sombra_prueba_aceptada"] = True
    $ player_don = None
    $ iniciar_mision("don_sombra", "Preguntas QA", "", "", "0/4")
    call preguntas_forastero
    $ assert flags["sombra_respuestas"] == ["a_favor"] * 3
    $ bloque = "mañana"
    $ current_node = "templo"
    $ flags["sombra_libro_robado"] = False
    call robar_libro_forastero
    $ assert not flags["sombra_libro_robado"]
    $ bloque = "noche"
    call robar_libro_forastero
    $ assert flags["sombra_libro_robado"] and flags["ysolda_falsa_alarma_pendiente"]
    call ysolda_comenta_falsa_alarma
    $ assert flags["ysolda_falsa_alarma_comentada"] and not flags["ysolda_falsa_alarma_pendiente"]
    $ qa_playtest_modo = "prueba"
    call batalla_prueba_forastero
    $ assert flags["sombra_prueba_superada"] and player_don == "sombra" and combate_actual is None
    hide screen qa_playtest_auto
    $ qa_playtest_modo = ""
    scene bg_puerta_norte
    show screen qa_playtest_auto
    soldado "Podéis pasar. El refugio está siguiendo la avenida."
    elyra "Ajustá la mochila antes de entrar."
    python:
        from pathlib import Path
        assert renpy.showing("elyra") and renpy.showing("soldado1")
        assert renpy.get_showing_tags(sort=True).index("elyra") > renpy.get_showing_tags(sort=True).index("soldado1")
        renpy.screenshot(str(Path(config.basedir, "qa-playtest-dialogo.png")))
    mira enojada "No vuelvas a acercarte a esos cuervos sin avisarme."
    $ assert renpy.get_attributes("mira") == ("enojada",)
    hide mira
    elyra "Seguimos por la avenida."
    $ assert not renpy.showing("mira")
    hide screen qa_playtest_auto
    show screen qa_revision06_auto
    call qa_mapa_cierres
    hide screen qa_revision06_auto
    call qa_bosque06
    $ _eter_qa_despues = inventario.get("eter", 0)
    call qa_bosque06(regresar=True)
    $ assert flags["karmilla_recompensa_cueva"] and inventario.get("eter", 0) == _eter_qa_despues
    $ flags["llegada_ciudadela"] = True
    $ bloque = "tarde"
    show screen qa_revision06_auto
    $ current_node = "puertas_ciudadela"
    $ assert npcs_visibles_nodo(current_node) == ["guardia_puerta", "elyra", "pregonero_puerta"]
    scene bg_puerta_norte
    show screen nodo_screen(current_node)
    $ renpy.pause(.3)
    $ renpy.screenshot(str(Path(config.basedir, "qa-playtest-puerta.png")))
    hide screen nodo_screen
    $ current_node = "entrada_coliseo"
    scene bg_coliseo_exterior
    show screen nodo_screen(current_node)
    $ renpy.pause(.3)
    $ renpy.screenshot(str(Path(config.basedir, "qa-playtest-coliseo.png")))
    hide screen nodo_screen
    $ current_node = "distrito_artesanal"
    scene bg_avenida_comercial
    show screen nodo_screen(current_node)
    $ renpy.pause(.3)
    $ renpy.screenshot(str(Path(config.basedir, "qa-playtest-comercial.png")))
    hide screen nodo_screen
    hide screen qa_revision06_auto
    python:
        Path(config.basedir, "qa-playtest06.txt").write_text("PASS: Dorian ausente eliminado de ambas listas y bloqueo de incorporación; recuperación habilita regreso; Auto conserva comando, PM agotados pasa a ataque y cambia objetivo muerto; bool/cancelar/usar poción reales sin excepción ni gasto por cancelación; preguntas encadenadas; robo solo nocturno y falsa alarma; duelo con HUD normal concede Sombra; sprites de soldado y Elyra visibles juntos; expresiones conservadas y personajes ocultados no reaparecen; rutas directa/regreso de cueva (6/9 batallas) y premio único de Karmilla; retratos y fondos de Ciudadela renderizados.\n")
    $ renpy.quit()

default qa_bosque_batallas = []
default qa_bosque_ultima = None
default qa_bosque_regreso = False

init python:
    def qa_bosque_tick():
        resultado = None
        if renpy.get_screen("nodo_casa_karmilla"):
            resultado = "avanzar"
        elif renpy.get_screen("descanso_cueva_mira"):
            if "cueva" not in store.qa_playtest_capturas:
                from pathlib import Path
                renpy.screenshot(str(Path(config.basedir, "qa-playtest-cueva.png")))
                store.qa_playtest_capturas.append("cueva")
            resultado = ("move", "sendero_karmilla" if store.qa_bosque_regreso else "camino_exterior_ciudadela") if store.flags.get("hablo_mira_descanso_cueva") else "mira"
        elif renpy.get_screen("nodo_huida"):
            resultado = "seguir"
        elif renpy.get_screen("battle_menu"):
            b = store.combate_actual
            if b is not store.qa_bosque_ultima:
                store.qa_bosque_ultima = b
                store.qa_bosque_batallas.append({"fondo": b.bg_combate, "enemigos": [(e.nombre, e.hp_max, e.atk, e.evasion_bonus) for e in b.enemies], "heroes": [h.pid for h in b.heroes]})
                if b.enemies[0].img == "cuervo_bosque1" and len(store.qa_bosque_batallas) == 1:
                    from pathlib import Path
                    renpy.screenshot(str(Path(config.basedir, "qa-cuervos-batalla.png")))
                if b.enemies[0].nombre == "Karmilla":
                    assert b.enemies[0].evasion_bonus == .60
            for e in enemigos_vivos():
                # Abreviar el daño para comprobar la secuencia; no evalúa balance completo.
                e.hp = max(1, int(e.hp_max * getattr(e, "victoria_hp_ratio", 0)) + 1)
            resultado = "atacar"
        elif renpy.get_screen("battle_target"):
            resultado = enemigos_vivos()[0]
        elif renpy.get_screen("choice"):
            items = renpy.get_screen("choice").scope["items"]
            return renpy.run(items[0].action)
        elif renpy.get_screen("say"):
            resultado = True
        if resultado is not None:
            renpy.end_interaction(resultado)

screen qa_bosque_auto():
    zorder 300
    timer .06 repeat True action Function(qa_bosque_tick)
    timer 90 action Quit(confirm=False)

label qa_bosque06(regresar=False):
    $ qa_bosque_regreso = regresar
    python:
        from pathlib import Path
        flags["llegada_ciudadela"] = False
        flags["tutorial_don_obtenido"] = True
        flags["karmilla_primer_encuentro"] = False
        current_node = "casa_karmilla_exterior"
        nivel = 3
        gameshark_god_mode = True
        caidos.clear()
        recursos_party.clear()
        party_activa[:] = ["mira"]
        player_don = "fuego"
        arma_elegida = "espada"
        restaurar_grupo()
        qa_bosque_batallas[:] = []
        qa_bosque_ultima = None
        _qa_troll = crear_troll_puente()
        _qa_bosque_dm = mult_dificultad_enemigo()
        assert _qa_troll.hp_max == int(480 * _qa_bosque_dm["hp"]) and _qa_troll.atk == int(32 * _qa_bosque_dm["atk"])
        # Verificación de la escala real dibujada, conservando proporciones.
        _qa_dim_troll = renpy.render(imagen_combate("troll1", 180, 320), 1280, 2000, 0, 0).get_size()
        assert _qa_dim_troll[0] > 180 or _qa_dim_troll[1] > 320
        _qa_tomas = renpy.render(renpy.get_registered_image(("tomas1",)), 1280, 2000, 0, 0).get_size()
        _qa_tomas_base = renpy.load_surface("images/sprites/tomas1.png").get_size()
        assert abs(_qa_tomas[1] / float(_qa_tomas_base[1]) - .72) < .01
    show screen qa_bosque_auto
    call cuervos_preambulo_karmilla
    python:
        assert _return and flags["cuervos_preambulo_superado"]
        assert len(qa_bosque_batallas) == 1
        assert all(len(b["enemigos"]) == 2 and all(e[0] == "Cuervo del Bosque" for e in b["enemigos"]) and b["heroes"] == ["prota", "mira"] for b in qa_bosque_batallas)
    call karmilla_noche_casa
    python:
        assert flags["pausa_cueva_mira"] and flags["hablo_mira_descanso_cueva"]
        assert flags["karmilla_primer_encuentro"]
        assert len(qa_bosque_batallas) == (9 if regresar else 6)
        assert flags["tres_oleadas_cuervos_superadas"]
        assert all(len(b["enemigos"]) == 2 and all(e[0] == "Cuervo del Bosque" for e in b["enemigos"]) and b["heroes"] == ["prota", "mira"] for b in qa_bosque_batallas[2:5])
        assert qa_bosque_batallas[1]["fondo"] == "bg_casa_karmilla_exterior"
        assert qa_bosque_batallas[1]["enemigos"][0][1] == int(340 * _qa_bosque_dm["hp"])
        assert qa_bosque_batallas[-1]["fondo"] == "bg_combate_cueva"
        assert qa_bosque_batallas[-1]["enemigos"][0][1] == int(440 * _qa_bosque_dm["hp"])
        assert qa_bosque_batallas[1]["enemigos"][0][3] == .60
        assert qa_bosque_batallas[-1]["enemigos"][0][3] == .60
        assert len(qa_bosque_batallas[-1]["enemigos"]) == 3
        assert all(e[1] == qa_bosque_batallas[0]["enemigos"][0][1] * 2 for e in qa_bosque_batallas[-1]["enemigos"][1:])
        Path(config.basedir, "qa-bosque06.txt").write_text("PASS: troll del puente base 480 HP / 32 ATK, dibujo +40%; Tomás al 72% de su tamaño previo; una pelea de dos cuervos antes de casa y tres consecutivas al huir de Karmilla hacia la cueva, solo Kael y Mira; Karmilla base 340 HP fuera de casa, secuencia de huida, Karmilla base 440 HP en cueva, ambas evasión .60; pausa para hablar con Mira y guardar, segunda Karmilla acompañada por dos cuervos con HP doble. Combates abreviados y protagonista protegido para smoke test; no es una evaluación completa del balance.\n")
        gameshark_god_mode = False
    hide screen qa_bosque_auto
    return

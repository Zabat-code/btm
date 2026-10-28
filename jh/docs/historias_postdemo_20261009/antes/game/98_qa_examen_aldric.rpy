init python:
    def qa_aldric_pulsar():
        if renpy.get_screen("choice"):
            items = renpy.get_screen("choice").scope["items"]
            if store.flags.get("qa_examen_activo", False):
                _, opciones, correcta, _ = EXAMEN_ALDRIC[store._examen_numero]
                elegido = correcta if store._examen_numero < store.flags["qa_examen_objetivo"] else (correcta + 1) % 3
                texto = opciones[elegido]
                return renpy.run(next(item.action for item in items if item.caption == texto))
            return renpy.run(items[0].action)
        if renpy.get_screen("say"):
            if renpy.showing("tomas1") and not store.flags.get("qa_tomas_capturado", False):
                store.flags["qa_tomas_capturado"] = True
                qa_captura("examen-tomas")
            return True

screen qa_aldric_auto():
    zorder 250
    timer .05 repeat True action Function(qa_aldric_pulsar)

label qa_examen_cumpleanos:
    python:
        import copy
        _qa_ex_attrs = ("flags", "dia", "bloque", "intelecto", "inventario", "DIARIO_EVENTOS", "diario_misiones_secundarias", "misiones_completadas")
        _qa_ex_original = {k: copy.deepcopy(getattr(store, k)) for k in _qa_ex_attrs}
        flags = {"talk_aldric_examen": True, "tutorial_don_obtenido": False}
        assert aceptar_examen_aldric()  # Partida antigua que ya intentó el examen.
        assert not aceptar_examen_aldric()
        assert preparando_examen_aldric()
        assert not examen_aldric_disponible()
        assert resolver_examen_aldric(10) is None
        assert not flags.get("aldric_examen_premiado", False)
        dia += 1
        bloque = "mañana"
        assert examen_aldric_disponible()
        assert nodo_de_npc("tomas") == "escuela"
        assert "tomas" in npcs_visibles_nodo("escuela")
        inventario["pocion"] = 6
        inventario["antidoto"] = 0
        _qa_int_inicial = intelecto
        flags["qa_examen_objetivo"] = 6
        flags["qa_examen_activo"] = True
    scene bg_escuela_interior
    show aldric1 at sprite_dialogo
    show prota1 at sprite_prota_dialogo
    show screen qa_aldric_auto
    call examen_pista_bram
    call examen_pista_ysolda
    call examen_pista_miranda
    call examen_pista_soldado
    call examen_pista_nadia
    call examen_pista_mira
    call examen_pista_dorian
    call examen_pista_hector
    call examen_pista_granjero
    call examen_pista_greta
    call examen_pista_elric
    call examen_pista_forastero
    call examen_pista_perrin
    call examen_pista_lia
    call examen_aldric
    python:
        assert aciertos == 6
        assert not flags.get("aldric_examen_aprobado", False)
        assert inventario["pocion"] == 6 and intelecto == _qa_int_inicial
        assert examen_aldric_disponible()
        assert flags["tomas_examen_hecho"]
        assert nodo_de_npc("tomas") == "casa_dorian"
        flags["qa_examen_activo"] = False
    call dialogo_tomas
    $ assert flags["tomas_resultado_hablado"]
    $ flags["qa_examen_objetivo"] = 7
    $ flags["qa_examen_activo"] = True
    call examen_aldric
    python:
        assert aciertos == 7 and flags["aldric_examen_aprobado"]
        assert inventario["pocion"] == 10 and inventario["antidoto"] == 0
        assert intelecto == _qa_int_inicial + 1
        assert flags["aldric_examen_intentos"] == 2
        assert diario_misiones_secundarias["examen_aldric"]["estado"] == "completada"
        assert resolver_examen_aldric(10) is None
        assert inventario["pocion"] == 10 and intelecto == _qa_int_inicial + 1
        assert not preparando_examen_aldric()
        flags = {"tutorial_don_obtenido": False}
        assert aceptar_examen_aldric()
        dia += 1
        inventario["pocion"] = 7
        inventario["antidoto"] = 9
        flags["qa_examen_objetivo"] = 10
        flags["qa_examen_activo"] = True
    call examen_aldric
    hide screen qa_aldric_auto
    hide aldric1
    hide prota1
    python:
        assert aciertos == 10
        assert inventario["pocion"] == 7
        assert inventario["antidoto"] == 10
        assert flags["aldric_premio_pendiente"] == 3
        inventario["antidoto"] = 6
        assert entregar_premio_examen_aldric() == 3
        assert inventario["antidoto"] == 9
        assert entregar_premio_examen_aldric() == 0
        from pathlib import Path
        Path(renpy.config.basedir, "qa-examen-aldric.txt").write_text("PASS: diez preguntas reales; espera hasta el día siguiente; pistas con catorce NPC; Tomás en escuela y diálogo tras reprobar; 6/10 reprueba y permite reintento; 7/10 aprueba; seis pociones reciben cuatro más; siete pociones reciben cuatro antídotos; +1 Intelecto; recompensa única; exceso reservado y entregado sin duplicación; compatibilidad con intento antiguo.\n")
        for k, v in _qa_ex_original.items():
            setattr(store, k, v)
    return

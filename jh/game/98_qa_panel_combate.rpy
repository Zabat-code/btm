label qa_panel_combate:
    python:
        import copy
        _qa_panel_attrs = ("nivel", "party_activa", "recursos_party", "caidos", "combate_actual", "bestiario_encuentros", "bestiario_descubiertos")
        _qa_panel_original = {k: copy.deepcopy(getattr(store, k)) for k in _qa_panel_attrs}
        nivel = 3
        party_activa = ["mira", "dorian"]
        recursos_party.clear()
        caidos.clear()
        renpy.notify("Mensaje de una batalla anterior")
        assert renpy.get_screen("notify")
        _qa_panel_b = preparar_batalla([crear_enemigo_db("lobo_ceniza")])
        assert not renpy.get_screen("notify")
        assert _qa_panel_b.aviso == ""
        _qa_panel_b.turno = _qa_panel_b.heroes[0]
        _qa_panel_b.mensaje = "Mira recupera 35 HP. Salud: 85/100. Dorian recupera 42 HP. Salud: 140/140. Kael se prepara para actuar: revisa el siguiente turno antes de elegir una técnica o un objeto."
    show screen battle_hud
    $ renpy.notify("La maestría del grupo aumentó. Este aviso comparte el panel de combate y no tapa el orden de turnos.")
    python:
        assert _qa_panel_b.aviso
        assert not renpy.get_screen("notify")
        _qa_aviso_version = _qa_panel_b.aviso_version
        renpy.notify("Aviso actualizado: solo permanece el más reciente.")
        limpiar_aviso_combate(_qa_panel_b, _qa_aviso_version)
        assert _qa_panel_b.aviso == "Aviso actualizado: solo permanece el más reciente."
    call screen qa_revision_captura("combate-panel")
    python:
        _qa_panel_nuevo = preparar_batalla([crear_enemigo_db("goblin_ratero")])
        assert _qa_panel_nuevo.aviso == ""
        assert "Mira recupera" not in _qa_panel_nuevo.mensaje
        limpiar_aviso_combate(_qa_panel_b, _qa_panel_b.aviso_version)
        assert _qa_panel_nuevo.aviso == ""
    call screen qa_revision_captura("combate-panel-nuevo")
    hide screen battle_hud
    python:
        from pathlib import Path
        Path(renpy.config.basedir, "qa-panel-combate.txt").write_text("PASS: aviso anterior oculto al iniciar; panel con fondo opaco y espacio delimitado; aviso actualizado sin superposición; temporizador viejo no borra aviso nuevo; mensaje y avisos limpios al cambiar de encuentro. Capturas: qa-combate-panel.png y qa-combate-panel-nuevo.png.\n")
        for k, v in _qa_panel_original.items():
            setattr(store, k, v)
    return

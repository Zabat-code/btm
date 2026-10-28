# Prueba de integración musical; se ejecuta con --warp, fuera de partidas normales.
label qa_audio_pdf:
    python:
        from pathlib import Path
        from types import SimpleNamespace
        # Esta regresión cubre los 32 temas anteriores; V3 tiene su fixture propia.
        _temas_pdf = sorted(k for k in AUDIO_MUSIC if k not in ("main", "forest", "battle", "battle_hunt", "victory", "defeat", "rest") and k not in globals().get("AUDIO_V3_TEMAS", ()))
        assert len(_temas_pdf) == 32
        for key in _temas_pdf:
            assert renpy.loadable(AUDIO_MUSIC[key]), key
            assert getattr(audio, key) == AUDIO_MUSIC[key], key
        for node, key in {
            "gremio":"guild_irene", "biblioteca":"library_theron", "monasterio_eruditos":"monastery_records",
            "templo_refugio":"temple_shelter", "taberna_marta":"inn_home", "ciudadela_plaza":"citadel_day",
            "llegada_puente_ciudadela":"bridge_boundary", "sendero_karmilla":"gray_forest",
            "casa_mira":"mira_water", "casa_dorian":"dorian_learning", "coliseo":"coliseum_duel",
        }.items():
            assert _world_audio_for_node(node)[0] == AUDIO_MUSIC[key], node
        current_node = "bosque_gris"
        _prueba = SimpleNamespace(enemies=[SimpleNamespace(es_jefe=False,datos_visibles=False,encuentros_previos=0,db_id="lobo_ceniza",nombre="Lobo de Ceniza")],nonlethal=False)
        bestiario_theron.clear()
        assert audio_battle_theme(_prueba) == "battle_unknown"
        _prueba.enemies[0].datos_visibles = True
        _prueba.enemies[0].encuentros_previos = 1
        assert audio_battle_theme(_prueba) == "battle_folk"
        _prueba.enemies[0].es_jefe = True
        assert audio_battle_theme(_prueba) == "battle_boss"
        _prueba.nonlethal = True
        assert audio_battle_theme(_prueba) == "coliseum_duel"
        _prueba.nonlethal = False
        current_node = "coliseo"
        assert audio_battle_theme(_prueba) == "coliseum_duel"
    while _temas_pdf:
        $ _key_pdf = _temas_pdf.pop(0)
        $ _audio_play("music", AUDIO_MUSIC[_key_pdf], not _key_pdf.startswith("gift_"), 0., 0., .5)
        $ renpy.pause(.1, hard=True)
        $ assert renpy.music.get_playing(channel="music") == AUDIO_MUSIC[_key_pdf], _key_pdf
    python:
        current_node = "gremio"
        audio_dialogue_mode(True, "wren")
        audio_scene_start("romance_quiet")
        audio_scene_start("loss_farewell")
        audio_scene_end()
        assert audio_scene_music == "romance_quiet"
        audio_scene_end()
        assert audio_scene_music is None and not audio_scene_stack
    $ renpy.pause(1.2, hard=True)
    $ assert renpy.music.get_playing(channel="music") == AUDIO_MUSIC["wren_treatment"], (renpy.music.get_playing(channel="music"), audio_dialogue_active, audio_dialogue_npc, audio_scene_music)
    $ audio_dialogue_mode(False)
    $ renpy.pause(1.2, hard=True)
    $ assert renpy.music.get_playing(channel="music") == AUDIO_MUSIC["guild_irene"]
    $ Path(config.basedir, "qa-audio-pdf.txt").write_text("PASS: 32 OGG encontrados por Ren'Py y reproducidos; selección por nodo, primera visita, jefe y Coliseo; contextos narrativos anidados y retorno al diálogo/mundo.\n")
    $ renpy.quit()

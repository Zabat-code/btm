# Solo se instala en la copia temporal de QA.
default qa_dialogos_modo = "story"
default qa_dialogos_lineas = []
default qa_dialogos_gotas = []
default qa_dialogos_capturas = []

init 999 python:
    from pathlib import Path as _qd_Path
    import json as _qd_json
    import time as _qd_time
    _qd_doc = _qd_Path("/home/gerardo/Desktop/btm/jh/docs/dialogos_grandes_20261010/qa")
    _qd_doc.mkdir(parents=True, exist_ok=True)
    config.label_overrides["start"] = "qa_dialogos_inicio"
    config.label_overrides["_main_menu"] = "qa_dialogos_menu"
    _qd_preparar = preparar_batalla
    def qa_dialogos_batalla(lista, bg="bg_combate_bosque"):
        batalla = _qd_preparar(lista, bg)
        batalla.auto = True
        for e in batalla.enemies:
            e.hp = e.hp_max = 1
            e.ctb = 100000
        for h in batalla.heroes:
            h.hp = h.hp_max
            h.ctb = 0
        return batalla
    preparar_batalla = qa_dialogos_batalla

    def qa_dialogos_say(event, interact=True, **kwargs):
        if event != "show_done" or not interact:
            return
        if store.qa_dialogos_modo == "story":
            fase = store.audio_puente_fase
            if fase:
                tema, _, ambiente, _, _ = AUDIO_PUENTE_FASES[fase]
                assert store.audio_requested.get("music") == AUDIO_MUSIC.get(tema)
                assert store.audio_requested.get("ambience") == AUDIO_AMBIENCE.get(ambiente)
                if fase in ("lluvia", "refugio"):
                    audio_dialogue_mode(True, "mira")
                    audio_sync_world()
                    assert store.audio_requested["music"] is None
            vista = renpy.get_screen("say")
            store.qa_dialogos_lineas.append({"texto":str(vista.scope.get("what", "")),
                "fase":fase, "musica":store.audio_requested.get("music")})
            renpy.show_screen("qa_dialogos_avanzar")
        elif store.qa_dialogos_modo == "capture":
            renpy.show_screen("qa_dialogos_foto")
    config.all_character_callbacks.append(qa_dialogos_say)

    def qa_dialogos_interact():
        if store.qa_dialogos_modo == "story":
            if renpy.get_screen("nodo_huida"):
                renpy.show_screen("qa_dialogos_seguir")
            if renpy.get_screen("nodo_casa_karmilla"):
                assert store.audio_puente_fase == "refugio"
                assert store.audio_requested["music"] is None
                renpy.show_screen("qa_dialogos_a_casa")
    config.interact_callbacks.append(qa_dialogos_interact)

    _qd_gotera = gotera_karmilla_sonar
    def qa_dialogos_gotera():
        assert gotera_karmilla_activa()
        store.qa_dialogos_gotas.append(_qd_time.monotonic() - store.qa_dialogos_inicio_gotera)
        _qd_gotera()
        (_qd_doc / "gotera-eventos.json").write_text(_qd_json.dumps(store.qa_dialogos_gotas))
    gotera_karmilla_sonar = qa_dialogos_gotera

    def qa_dialogos_carga():
        if store.qa_dialogos_modo == "save":
            assert store.audio_puente_fase == "refugio"
            assert store.audio_requested["music"] is None
            assert store.audio_requested["ambience"] == AUDIO_AMBIENCE["rain_soft"]
            assert gotera_karmilla_activa()
            (_qd_doc / "carga-pass.txt").write_text("PASS: carga en casa conserva solo lluvia y gotera.\n")
    config.after_load_callbacks.append(qa_dialogos_carga)

screen qa_dialogos_avanzar():
    timer .10 action [Hide("qa_dialogos_avanzar"), Function(renpy.end_interaction, True)]
screen qa_dialogos_foto():
    timer .6 action [Function(renpy.screenshot, str(_qd_doc / (qa_dialogos_archivo + ".png"))), Hide("qa_dialogos_foto"), Function(renpy.end_interaction, True)]
screen qa_dialogos_seguir():
    timer .05 action [Hide("qa_dialogos_seguir"), Return("seguir")]
screen qa_dialogos_a_casa():
    timer .05 action Jump("qa_dialogos_casa")
screen qa_dialogos_checkpoint():
    timer .05 action Return(True)
screen qa_dialogos_esperar_gota():
    timer 94.0 action Return(True)

label qa_dialogos_menu:
    return
label qa_dialogos_inicio:
    $ preferences.text_cps = 0
    $ player_name = "Kael"
    $ current_node = "puente_troll"
    call ataque_aldea
    $ renpy.quit()

label qa_dialogos_casa:
    hide screen nodo_casa_karmilla
    hide screen qa_dialogos_a_casa
    hide screen qa_dialogos_seguir
    hide screen qa_dialogos_avanzar
    $ qa_dialogos_modo = "save"
    call screen qa_dialogos_checkpoint
    if not renpy.os.path.exists(str(_qd_doc / "carga-pass.txt")):
        $ renpy.save("qa-lluvia-casa")
        $ audio_puente_finalizar()
        $ renpy.load("qa-lluvia-casa")
    $ qa_dialogos_modo = "audio"
    if renpy.os.path.exists(str(_qd_doc / "gotera-eventos.json")):
        # El audio no cambió al corregir la colocación: conservar el intervalo real medido.
        $ qa_dialogos_gotas = _qd_json.loads((_qd_doc / "gotera-eventos.json").read_text())
    else:
        $ qa_dialogos_gotas = []
        $ qa_dialogos_inicio_gotera = _qd_time.monotonic()
        call screen qa_dialogos_esperar_gota
    $ assert len(qa_dialogos_gotas) == 1 and 88 < qa_dialogos_gotas[0] < 92, qa_dialogos_gotas
    $ audio_puente_finalizar()
    $ assert not gotera_karmilla_activa()
    jump qa_dialogos_capturas

label qa_dialogos_capturas:
    $ preferences.text_cps = 0
    $ player_name = "Kael"
    $ qa_dialogos_modo = "capture"
    $ combate_actual = None
    scene bg_puente_troll
    $ qa_dialogos_archivo = "duo-mira"
    show mira triste at sprite_dialogo
    mira "Podemos bajar. Tiene que haber un camino."
    $ qa_dialogos_archivo = "duo-kael"
    p triste "Mira..."
    scene bg_gremio_aventureros
    show mira neutral at sprite_dialogo
    show dorian neutral at sprite_dialogo
    show theron neutral at sprite_dialogo
    $ qa_dialogos_archivo = "trio-mira"
    mira "Tenemos que organizarnos antes de salir."
    $ assert len(reparto_conversacion) == 4 and posiciones_conversacion["mira"] == 570
    $ qa_dialogos_archivo = "trio-dorian"
    dorian "Iré delante. Ustedes sigan el camino."
    $ assert posiciones_conversacion["dorian"] == 570
    $ qa_dialogos_archivo = "trio-theron"
    theron "Esperen. Déjenme revisar el mapa."
    $ assert posiciones_conversacion["theron"] == 570
    $ qa_dialogos_archivo = "trio-kael"
    p neutral "Vamos juntos."
    $ assert posiciones_conversacion["p"] == 1060
    scene bg_casa_karmilla_exterior
    $ qa_dialogos_archivo = "karmilla-mira-kael"
    show karmilla_civil at sprite_dialogo
    show mira triste at sprite_nodo(850)
    karmilla "Entren. El agua se queda fuera."
    $ assert posiciones_conversacion["karmilla"] == 320 and posiciones_conversacion["mira"] == 780
    scene bg_orfanato
    $ qa_dialogos_archivo = "nino"
    milo_orfanato "¿Te quedas un rato?"
    scene bg_herreria_thrain
    $ qa_dialogos_archivo = "enano"
    thrain "Todavía queda trabajo en la forja."
    $ limpiar_reparto()
    $ assert not reparto_conversacion
    $ qa_dialogos_modo = "end"
    python:
        (_qd_doc / "resultado.json").write_text(_qd_json.dumps({"resultado":"PASS",
            "gotera_segundos":qa_dialogos_gotas,"intervalo":GOTERA_KARMILLA_INTERVALO,
            "dialogos":"Dúo y trío con los callbacks y las expresiones reales; tamaño activo en JH.",
            "carga":"guardado/carga real dentro de casa, solo lluvia y gotera",
            "recorrido":"ataque_aldea hasta Karmilla; batallas abreviadas, no balance",
            "lineas":qa_dialogos_lineas},ensure_ascii=False,indent=2)+"\n")
    $ renpy.quit()

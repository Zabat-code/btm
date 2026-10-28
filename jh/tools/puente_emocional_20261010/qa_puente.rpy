# Se copia solo al proyecto aislado: nunca se carga en JH.
default qa_puente_modo = "story"
default qa_puente_grande = False
default qa_puente_guardado = False
default qa_puente_cues = []
default qa_puente_lineas = []

init 999 python:
    from pathlib import Path as _qa_Path
    import json as _qa_json
    _qa_doc = _qa_Path("/home/gerardo/Desktop/btm/jh/docs/puente_emocional_20261010/qa")
    _qa_doc.mkdir(parents=True, exist_ok=True)
    _qa_transformar = transformar_interlocutor
    def qa_puente_transformar(pid, x):
        if not store.qa_puente_grande:
            return _qa_transformar(pid, x)
        giro = giro_sprite("prota" if pid == "p" else pid, "izquierda" if x >= 550 else "derecha")
        return Transform(zoom=.82, xzoom=giro, xanchor=.5, yanchor=0., ypos=10, xpos=x)
    transformar_interlocutor = qa_puente_transformar

    _qa_preparar = preparar_batalla
    def qa_puente_preparar(lista, bg="bg_combate_bosque"):
        batalla = _qa_preparar(lista, bg)
        batalla.auto = True
        # La prueba verifica escena/audio, no balance: victorias breves usando la batalla real.
        for e in batalla.enemies:
            e.hp = e.hp_max = 1
            e.ctb = 100000
        for h in batalla.heroes:
            h.hp = h.hp_max
            h.ctb = 0
        return batalla
    preparar_batalla = qa_puente_preparar

    def qa_puente_comprobar(fase):
        tema, _, ambiente, _, _ = AUDIO_PUENTE_FASES[fase]
        assert store.audio_requested.get("music") == AUDIO_MUSIC.get(tema), (fase,store.audio_requested)
        assert store.audio_requested.get("ambience") == AUDIO_AMBIENCE.get(ambiente), (fase,store.audio_requested)
        if fase not in store.qa_puente_cues:
            store.qa_puente_cues.append(fase)

    def qa_puente_say(event, interact=True, **kwargs):
        with (_qa_doc / "avance.log").open("a") as f:
            f.write("say %s / %s / %s\n" % (event, store.qa_puente_modo, store.audio_puente_fase))
        if event != "show_done" or not interact:
            return
        if store.qa_puente_modo == "story":
            vista = renpy.get_screen("say")
            texto = str(vista.scope.get("what", "")) if vista else ""
            fase = store.audio_puente_fase
            if fase:
                qa_puente_comprobar(fase)
                # Tampoco cambian al abrir/cerrar conversación o sincronizar el mapa.
                audio_dialogue_mode(True, "mira")
                qa_puente_comprobar(fase)
                audio_dialogue_mode(False)
                audio_sync_world()
                qa_puente_comprobar(fase)
            store.qa_puente_lineas.append({"texto":texto,"fase":fase,"musica":store.audio_requested.get("music"),"ambiente":store.audio_requested.get("ambience")})
            renpy.show_screen("qa_puente_avanzar")
        elif store.qa_puente_modo == "capture":
            renpy.show_screen("qa_puente_capturar_dialogo")
    config.all_character_callbacks.append(qa_puente_say)

    def qa_puente_interact():
        if store.qa_puente_modo == "story":
            if renpy.get_screen("nodo_huida"):
                renpy.show_screen("qa_puente_seguir_nodo")
            if renpy.get_screen("nodo_casa_karmilla"):
                assert store.audio_puente_fase is None
                assert set(AUDIO_PUENTE_FASES) <= set(store.qa_puente_cues), store.qa_puente_cues
                renpy.show_screen("qa_puente_fin_historia")
    config.interact_callbacks.append(qa_puente_interact)

    def qa_puente_carga():
        if store.qa_puente_modo == "save":
            assert store.audio_puente_fase == "lluvia"
            qa_puente_comprobar("lluvia")
            (_qa_doc / "carga-pass.txt").write_text("PASS: carga real conserva silencio y lluvia.\n")
    config.after_load_callbacks.append(qa_puente_carga)

screen qa_puente_avanzar():
    zorder 1000
    timer .10 action [Hide("qa_puente_avanzar"), Function(renpy.end_interaction, True)]

screen qa_puente_capturar_dialogo():
    zorder 1000
    timer .45 action [Function(renpy.screenshot, str(_qa_doc / (qa_puente_archivo + ".png"))), Hide("qa_puente_capturar_dialogo"), Function(renpy.end_interaction, True)]

screen qa_puente_seguir_nodo():
    zorder 1000
    timer .05 action [Hide("qa_puente_seguir_nodo"), Return("seguir")]

screen qa_puente_fin_historia():
    zorder 1000
    timer .05 action Jump("qa_puente_pruebas_carga")

screen qa_puente_punto_guardada():
    zorder 1000
    timer .05 action Return(True)

label qa_puente_saltar_menu:
    return

label qa_puente_emocional:
    $ (_qa_doc / "avance.log").write_text("Inicio de recorrido real.\n")
    $ qa_puente_modo = "story"
    $ preferences.text_cps = 0
    $ player_name = "Kael"
    $ current_node = "puente_troll"
    call ataque_aldea
    $ renpy.quit()

label qa_puente_pruebas_carga:
    hide screen nodo_casa_karmilla
    hide screen qa_puente_fin_historia
    hide screen qa_puente_seguir_nodo
    hide screen qa_puente_avanzar
    $ qa_puente_modo = "save"
    python:
        assert flags.get("dorian_perdido") and not flags.get("dorian_recuperado")
        assert flags.get("cuervos_preambulo_superado")
        assert audio_puente_fase is None
        audio_battle_start(b)
        assert audio_requested["music"] == AUDIO_MUSIC[audio_battle_theme(b)]
        audio_battle_end(won=True)
        assert audio_requested["music"] == AUDIO_MUSIC["victory"]
        audio_puente_cambiar("combate")
        audio_battle_end(lost=True)
        assert audio_puente_fase is None
        assert audio_requested["music"] == AUDIO_MUSIC["defeat"]
        audio_puente_cambiar("lluvia")
    call screen qa_puente_punto_guardada
    if not renpy.os.path.exists(str(_qa_doc / "carga-pass.txt")):
        $ renpy.save("qa-puente-lluvia")
        $ audio_puente_finalizar()
        $ renpy.load("qa-puente-lluvia")
    $ audio_puente_finalizar()
    jump qa_puente_dialogos

label qa_puente_dialogos:
    $ qa_puente_modo = "capture"
    $ combate_actual = None
    $ bloque = "tarde"
    scene bg_puente_troll
    $ puesta_dialogo = {"mira":280,"p":1060}
    $ qa_puente_archivo = "dialogo-actual"
    show mira triste at sprite_dialogo
    mira "Podemos bajar. Tiene que haber un camino."
    $ qa_puente_grande = True
    scene bg_puente_troll
    $ puesta_dialogo = {"mira":320,"p":960}
    $ qa_puente_archivo = "dialogo-grande-mira"
    show mira triste at sprite_dialogo
    mira "Podemos bajar. Tiene que haber un camino."
    $ qa_puente_archivo = "dialogo-grande-kael"
    p triste "Mira..."
    $ qa_puente_modo = "end"
    python:
        (_qa_doc / "resultado.json").write_text(_qa_json.dumps({"resultado":"PASS","fases":qa_puente_cues,"recorrido":"ataque_aldea real, batallas reales abreviadas, huida, cuervos, encuentro de Karmilla e interior","carga":"guardada real en silencio con lluvia","regresion":"victoria y derrota normales después de terminar la prioridad","dialogos":"say y callbacks reales; escala actual 0.40 frente a prueba 0.82","lineas":qa_puente_lineas},ensure_ascii=False,indent=2)+"\n")
    $ renpy.quit()

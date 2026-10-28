# Solo se instala en la copia temporal; usa las conversaciones reales de JH.
default qa_geometria_fotos = []
default qa_geometria_modo = "capturas"

init 999 python:
    from pathlib import Path as _qg_Path
    import json as _qg_json
    _qg_doc = _qg_Path("/home/gerardo/Desktop/btm/jh/docs/dialogos_geometria_20261010/qa")
    config.label_overrides["start"] = "qa_geometria_inicio"
    config.label_overrides["_main_menu"] = "qa_geometria_menu"

    def qa_geometria_comprobar():
        actuales = dict(store.posiciones_conversacion)
        for pid, x in store.qa_geometria_esperados.items():
            assert abs(actuales[pid] - x) < .001, (pid, actuales, store.qa_geometria_esperados)
        capas = dict(renpy.get_zorder_list("master"))
        tag = etiqueta_interlocutor(store.qa_geometria_habla)
        assert capas[tag] > max(capas[etiqueta_interlocutor(p)] for p in store.reparto_conversacion if p != store.qa_geometria_habla)
        return actuales, capas

    def qa_geometria_foto():
        posiciones, capas = qa_geometria_comprobar()
        limites = {}
        for pid, x in store.qa_geometria_esperados.items():
            rect = renpy.get_image_bounds(etiqueta_interlocutor(pid))
            assert rect is not None
            izquierda, arriba, ancho, alto = rect
            assert abs(izquierda + ancho/2.0 - x) < 1, (pid, rect, x)
            assert izquierda < config.screen_width and izquierda+ancho > 0 and arriba < config.screen_height and arriba+alto > 0, (pid, rect)
            limites[pid] = rect
        archivo = store.qa_geometria_archivo
        assert renpy.screenshot(str(_qg_doc / (archivo + ".png")))
        store.qa_geometria_fotos.append({"archivo": archivo + ".png", "habla": store.qa_geometria_habla,
            "centros": posiciones, "capas": capas, "rectangulos_renderizados": limites})

    def qa_geometria_say(event, interact=True, **kwargs):
        if event == "show_done" and interact and store.qa_geometria_modo == "capturas":
            renpy.show_screen("qa_geometria_foto")
    config.all_character_callbacks.append(qa_geometria_say)

    def qa_geometria_carga():
        if store.qa_geometria_modo == "carga":
            qa_geometria_comprobar()
            assert [p for p in store.imagenes_conversacion if p != "p"] == ["mira", "dorian", "theron"]
            (_qg_doc / "carga-pass.txt").write_text("PASS: guardar/cargar conserva centros y orden de entrada.\n")
    config.after_load_callbacks.append(qa_geometria_carga)

screen qa_geometria_foto():
    timer .6 action [Function(qa_geometria_foto), Hide("qa_geometria_foto"), Function(renpy.end_interaction, True)]
screen qa_geometria_checkpoint():
    timer .05 action Return(True)

label qa_geometria_menu:
    return

label qa_geometria_inicio:
    $ preferences.text_cps = 0
    $ player_name = "Kael"
    $ combate_actual = None
    scene bg_gremio_aventureros
    show mira neutral at sprite_dialogo
    $ qa_geometria_archivo = "uno-mira"
    $ qa_geometria_habla = "mira"
    $ qa_geometria_esperados = {"mira": 320, "p": 960}
    mira "Podemos organizarnos aquí antes de salir."
    show dorian neutral at sprite_dialogo
    $ qa_geometria_archivo = "dos-dorian"
    $ qa_geometria_habla = "dorian"
    $ qa_geometria_esperados = {"mira": 640.0/3, "dorian": 1280.0/3, "p": 960}
    dorian "Iré delante. Tú dime por dónde seguimos."
    show theron neutral at sprite_dialogo
    $ qa_geometria_archivo = "trio-theron"
    $ qa_geometria_habla = "theron"
    $ qa_geometria_esperados = {"mira": 160, "dorian": 320, "theron": 480, "p": 960}
    theron "Esperen. Déjenme revisar el mapa."
    $ qa_geometria_archivo = "trio-mira"
    $ qa_geometria_habla = "mira"
    mira "Tenemos que organizarnos antes de salir."
    $ qa_geometria_archivo = "trio-dorian"
    $ qa_geometria_habla = "dorian"
    dorian "Iré delante. Ustedes sigan el camino."
    $ qa_geometria_archivo = "trio-kael"
    $ qa_geometria_habla = "p"
    p neutral "Vamos juntos."
    $ qa_geometria_modo = "carga"
    call screen qa_geometria_checkpoint
    if not renpy.os.path.exists(str(_qg_doc / "carga-pass.txt")):
        $ renpy.save("qa-centros-dialogo")
        $ limpiar_reparto()
        $ renpy.load("qa-centros-dialogo")
    $ qa_geometria_modo = "capturas"
    $ qa_geometria_archivo = "trio-tras-carga"
    $ qa_geometria_habla = "theron"
    theron "El mapa sigue aquí. Podemos continuar."
    hide dorian
    $ qa_geometria_archivo = "salida-dorian"
    $ qa_geometria_habla = "mira"
    $ qa_geometria_esperados = {"mira": 640.0/3, "theron": 1280.0/3, "p": 960}
    mira "Dorian nos espera afuera."
    $ assert "dorian" not in imagenes_conversacion and "dorian" not in posiciones_conversacion
    scene bg_casa_karmilla_exterior
    show mira triste at sprite_nodo(850)
    $ qa_geometria_archivo = "karmilla"
    $ qa_geometria_habla = "karmilla"
    $ qa_geometria_esperados = {"karmilla": 320, "mira": 640+640.0/3, "p": 640+1280.0/3}
    karmilla "Entren. El agua se queda fuera."
    $ qa_geometria_archivo = "karmilla-habla-mira"
    $ qa_geometria_habla = "mira"
    mira "Gracias. Solo necesitamos descansar."
    scene bg_puente_troll
    show mira neutral at sprite_dialogo
    show dorian neutral at sprite_dialogo
    $ puesta_dialogo = {"mira": 850, "dorian": 650, "p": 1060}
    $ qa_geometria_archivo = "puesta-puente"
    $ qa_geometria_habla = "mira"
    $ qa_geometria_esperados = dict(puesta_dialogo)
    mira "Dorian, ten cuidado."
    scene bg_orfanato
    $ assert not reparto_conversacion and not imagenes_conversacion and not posiciones_conversacion and not puesta_dialogo
    $ qa_geometria_archivo = "nino"
    $ qa_geometria_habla = "milo_orfanato"
    $ qa_geometria_esperados = {"milo_orfanato": 320, "p": 960}
    milo_orfanato "¿Te quedas un rato?"
    scene bg_herreria_thrain
    $ qa_geometria_archivo = "enano"
    $ qa_geometria_habla = "thrain"
    $ qa_geometria_esperados = {"thrain": 320, "p": 960}
    thrain "Todavía queda trabajo en la forja."
    $ limpiar_reparto()
    $ assert not reparto_conversacion and not imagenes_conversacion and not posiciones_conversacion
    $ qa_geometria_modo = "fin"
    python:
        (_qg_doc / "resultado.json").write_text(_qg_json.dumps({"resultado": "PASS", "ancho_virtual": config.screen_width,
            "regla": "Centros equidistantes dentro de cada mitad, con márgenes iguales. El hablante cambia de capa, no de punto.",
            "carga": "guardar/cargar real conserva centros y orden", "salida": "ocultar un participante lo retira y redistribuye el grupo",
            "puesta": "el puente conserva sus posiciones explícitas", "capturas": qa_geometria_fotos}, ensure_ascii=False, indent=2)+"\n")
    $ renpy.quit()

# Rectángulos con nombre para desarrollar el guion antes del arte. Solo F10/JH.
default dev_placeholders_activos = False

init 950 python:
    import json as _dev_ph_json
    import functools as _dev_ph_functools

    DEV_PLACEHOLDERS = {}
    if config.developer and renpy.loadable("tools/placeholders/manifiesto.json"):
        with renpy.file("tools/placeholders/manifiesto.json") as _dev_ph_file:
            DEV_PLACEHOLDERS = _dev_ph_json.load(_dev_ph_file)

    def dev_placeholders_activados():
        return bool(config.developer and DEV_PLACEHOLDERS and getattr(store, "dev_placeholders_activos", False))

    def dev_sprite_npc(npc):
        if dev_placeholders_activados() and npc in DEV_PLACEHOLDERS.get("personajes", {}):
            return "dev_placeholder_" + npc
        return npc + "1"

    def dev_placeholders_alternar():
        if not config.developer or not DEV_PLACEHOLDERS:
            return
        # Cambiar únicamente presentación; conservar el reparto, guion y partida.
        _reparto = list(store.reparto_conversacion)
        for _pid in _reparto:
            renpy.hide(etiqueta_interlocutor(_pid))
        store.dev_placeholders_activos = not dev_placeholders_activados()
        for _pid in _reparto:
            _imagen = imagen_interlocutor(_pid)
            if _imagen:
                store.imagenes_conversacion[_pid] = _imagen
                renpy.show(_imagen, at_list=[transformar_interlocutor(_pid, store.posiciones_conversacion.get(_pid, 640))])
        renpy.notify("Marcadores provisionales activados." if store.dev_placeholders_activos else "Arte habitual restaurado.")
        renpy.restart_interaction()

    def dev_placeholder_despues_cargar():
        # Una guardada de pruebas no cambia la presentación por sí sola.
        store.dev_placeholders_activos = False
        for _pid in DEV_PLACEHOLDERS.get("personajes", {}):
            renpy.hide("dev_placeholder_" + _pid)

    def dev_placeholder_callback(pid, event, interact=True, **kwargs):
        if dev_placeholders_activados():
            mostrar_interlocutor(pid, event, interact=interact, **kwargs)

    _dev_ph_imagen_anterior = imagen_interlocutor
    def imagen_interlocutor(pid):
        if dev_placeholders_activados() and pid in DEV_PLACEHOLDERS.get("personajes", {}):
            return "dev_placeholder_" + pid
        return _dev_ph_imagen_anterior(pid)

    if DEV_PLACEHOLDERS:
        # Definir solo en init. ConditionSwitch conserva el displayable original.
        _dev_ph_originales = {n: renpy.get_registered_image(n) for n in renpy.list_images()}
        for _pid, _ficha in DEV_PLACEHOLDERS["personajes"].items():
            renpy.image("dev_placeholder_" + _pid, _ficha["archivo"])
            _personaje = getattr(store, _pid, None)
            if isinstance(_personaje, renpy.character.ADVCharacter) and not _personaje.display_args.get("callback"):
                _personaje.display_args = dict(_personaje.display_args)
                _personaje.display_args["callback"] = _dev_ph_functools.partial(dev_placeholder_callback, _pid)
        for _nombre, _original in _dev_ph_originales.items():
            if _nombre in DEV_PLACEHOLDERS["fondos_alias"]:
                _dev_ph_bg_args = []
                for _nid, _nodo in DEV_PLACEHOLDERS["nodos"].items():
                    if _nodo.get("bg") == _nombre:
                        _dev_ph_bg_args += ["dev_placeholders_activados() and current_node == %r" % _nid, _nodo["archivo"]]
                _dev_ph_bg_args += ["dev_placeholders_activados()", DEV_PLACEHOLDERS["fondos_alias"][_nombre]["archivo"], "True", _original]
                renpy.image(_nombre, ConditionSwitch(*_dev_ph_bg_args, predict_all=False))
            else:
                # También cubrir sprites mostrados explícitamente por una escena.
                for _pid in sorted(DEV_PLACEHOLDERS["personajes"], key=len, reverse=True):
                    _pref = "prota" if _pid == "p" else _pid
                    if _nombre == _pref + "1" or _nombre.startswith((_pref + " ", _pref + "_", "combate_" + _pref)):
                        renpy.image(_nombre, ConditionSwitch("dev_placeholders_activados()", DEV_PLACEHOLDERS["personajes"][_pid]["archivo"], "True", _original, predict_all=False))
                        break
        config.after_load_callbacks.append(dev_placeholder_despues_cargar)

screen dev_placeholders():
    modal True
    zorder 240
    default seleccionado = current_node if current_node in DEV_PLACEHOLDERS.get("nodos", {}) else "forja"
    default filtro = ""
    if config.developer and DEV_PLACEHOLDERS:
        key "K_F10" action [Hide("dev_placeholders"), Show("dev_herramientas")]
        key "game_menu" action [Hide("dev_placeholders"), Show("dev_herramientas")]
        add Solid("#17151d")
        frame:
            xpos 0 ypos 0 xsize 340 ysize 720 padding (16, 16)
            background Solid("#25212d")
            vbox:
                spacing 12
                text "LUGARES Y REPARTO" size 23 color "#f4dfad"
                text "Buscar lugar" size 16
                input value ScreenVariableInputValue("filtro") length 70 size 18
                viewport:
                    xsize 308 ysize 565 scrollbars "vertical" mousewheel True
                    vbox:
                        spacing 4
                        for _nid, _info in sorted(DEV_PLACEHOLDERS["nodos"].items(), key=lambda x:x[1]["nombre"]):
                            if filtro.casefold() in (_info["nombre"] + " " + _nid).casefold():
                                textbutton _info["nombre"]:
                                    text_size 16 xsize 285
                                    action SetScreenVariable("seleccionado", _nid)
        fixed:
            xpos 340 ypos 0 xsize 940 ysize 529 clipping True
            $ _lugar = DEV_PLACEHOLDERS["nodos"][seleccionado]
            add _lugar["archivo"] xysize (940,529)
            $ _reparto = list(_lugar.get("npcs", []))
            if seleccionado == "wyn_base_laboratorio":
                $ _reparto = list(dict.fromkeys(_reparto + ["morwena"]))
            for _indice, _npc in enumerate(_reparto[:4]):
                if _npc in DEV_PLACEHOLDERS["personajes"]:
                    add DEV_PLACEHOLDERS["personajes"][_npc]["archivo"]:
                        zoom .26 xanchor .5 yanchor 1.0
                        xpos int(140 + _indice * 215) ypos 529
        frame:
            xpos 340 ypos 530 xsize 940 ysize 190 padding (18, 12)
            background Solid("#25212d")
            vbox:
                spacing 8
                text _lugar["nombre"] size 25 color "#f4dfad"
                text "Reparto declarado; la partida conserva sus horarios y decisiones." size 16
                text (" · ".join(DEV_PLACEHOLDERS["personajes"].get(p, {}).get("nombre", p) for p in _reparto) or "Sin habitantes declarados") size 15 xmaximum 900
                hbox:
                    spacing 16
                    textbutton ("Desactivar en la partida" if dev_placeholders_activados() else "Activar en la partida"):
                        text_size 19 action Function(dev_placeholders_alternar)
                    textbutton "Volver a F10" text_size 19 action [Hide("dev_placeholders"), Show("dev_herramientas")]
                text "Las fichas editables están en game/tools/placeholders/fichas.json." size 14 color "#c8bdac"

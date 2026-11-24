# Arte de campaña: conservar asignaciones existentes y hacer visibles los huecos.
# No asignar retratos de otra identidad ni usar una lámina de referencia como sprite.
init 990 python:
    import json as _camp_arte_json
    import functools as _camp_arte_functools

    CAMPANA_ARTE_NPC = {}
    with renpy.file("data/campana_arte_npc.json") as _camp_arte_file:
        _camp_arte_fuente = _camp_arte_json.load(_camp_arte_file)
    _camp_arte_ids = set(_camp_arte_fuente["personajes"])
    _camp_arte_ids.update(NODOS_POR_NPC)
    for _camp_nodo in NODOS.values():
        _camp_arte_ids.update(_camp_nodo.get("npcs", []))

    def campana_placeholder_npc(nombre):
        return Composite((360, 650),
            (0, 0), Solid("#514553", xsize=360, ysize=650),
            (8, 8), Solid("#292630", xsize=344, ysize=634),
            (24, 60), Text("ARTE PENDIENTE", size=22, color="#d9bc82", xmaximum=312),
            (24, 130), Text(nombre, size=30, color="#f3eadb", xmaximum=312),
            (24, 220), Text("Marcador provisional\nNo es el diseño del personaje", size=20,
                color="#c5bbca", xmaximum=312))

    for _camp_pid in sorted(_camp_arte_ids):
        _camp_personaje = getattr(store, _camp_pid, None)
        _camp_nombre = str(getattr(_camp_personaje, "name", None) or _camp_pid.replace("_", " ").title())
        _camp_imagen = imagen_interlocutor(_camp_pid)
        if _camp_imagen:
            CAMPANA_ARTE_NPC[_camp_pid] = {"nombre": _camp_nombre,
                "imagen": _camp_imagen, "estado": "arte_existente", "archivo": None}
            continue
        _camp_estado = "placeholder_generado"
        _camp_archivo = None
        for _camp_ruta, _camp_tipo in (
                ("images/sprites/%s1.webp" % _camp_pid, "arte_enlazado"),
                ("images/sprites/%s.webp" % _camp_pid, "arte_enlazado"),
                ("images/dev_placeholders/personajes/dev_ph_%s.webp" % _camp_pid, "placeholder_existente")):
            if renpy.loadable(_camp_ruta):
                _camp_archivo, _camp_estado = _camp_ruta, _camp_tipo
                break
        _camp_imagen = _camp_pid + "1"
        renpy.image(_camp_imagen, _camp_archivo or campana_placeholder_npc(_camp_nombre))
        CAMPANA_ARTE_NPC[_camp_pid] = {"nombre": _camp_nombre, "imagen": _camp_imagen,
            "estado": _camp_estado, "archivo": _camp_archivo}
        if isinstance(_camp_personaje, renpy.character.ADVCharacter):
            # El instalador anterior omitía voces sin imagen; el callback de F10
            # tampoco muestra nada en una distribución sin developer.
            _camp_callback = _camp_personaje.display_args.get("callback")
            _camp_es_callback_dev = (isinstance(_camp_callback, _camp_arte_functools.partial)
                and _camp_callback.func == dev_placeholder_callback)
            if _camp_callback is None or _camp_es_callback_dev:
                _camp_personaje.display_args = dict(_camp_personaje.display_args)
                _camp_personaje.display_args["callback"] = _camp_arte_functools.partial(mostrar_interlocutor, _camp_pid)

    def campana_npc_sin_arte():
        return [{"npc": pid, **ficha} for pid, ficha in sorted(CAMPANA_ARTE_NPC.items())
            if ficha["estado"].startswith("placeholder")]

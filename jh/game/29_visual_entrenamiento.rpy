init python:
    _alturas_dialogo_cache = {}
    def alto_caja_dialogo(what):
        try:
            clave = what if isinstance(what, (str, bytes)) else str(what)
            if clave in _alturas_dialogo_cache:
                return _alturas_dialogo_cache[clave]
            texto = Text(what, style="say_dialogue", xmaximum=1212)
            # Evita fallos durante predicción/pantallas sin contexto de dibujo activo.
            draw = getattr(getattr(renpy.display, "draw", None), "draw", None)
            if draw is None or not getattr(draw, "draw_per_virt", None):
                return 220
            altura = renpy.render(texto, 1212, 2000, 0, 0).get_size()[1]
            if len(_alturas_dialogo_cache) >= 128:
                _alturas_dialogo_cache.clear()
            _alturas_dialogo_cache[clave] = int(max(160, min(330, altura + 90)))
            return _alturas_dialogo_cache[clave]
        except Exception:
            return 220

    def grupo_entrenamiento(pid):
        anterior = list(store.party_activa)
        store.party_activa[:] = ([pid] + [p for p in anterior if p != pid])[:MAX_PARTY_SIZE]
        return anterior

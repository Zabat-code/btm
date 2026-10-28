init python:
    _alturas_dialogo_cache = {}
    def alto_caja_dialogo(what):
        clave = str(what)
        if clave in _alturas_dialogo_cache:
            return _alturas_dialogo_cache[clave]
        texto = Text(what, style="say_dialogue", xmaximum=1228)
        altura = renpy.render(texto, 1228, 2000, 0, 0).get_size()[1]
        if len(_alturas_dialogo_cache) >= 128:
            _alturas_dialogo_cache.clear()
        _alturas_dialogo_cache[clave] = int(max(140, min(310, altura + 68)))
        return _alturas_dialogo_cache[clave]

    def grupo_entrenamiento(pid):
        anterior = list(store.party_activa)
        store.party_activa[:] = ([pid] + [p for p in anterior if p != pid])[:MAX_PARTY_SIZE]
        return anterior

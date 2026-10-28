# Dibujos sencillos de los encuentros iniciales; los demás conservan su arte.
init 780 python:
    import json as _json_bocetos_iniciales

    BOCETOS_INICIALES = {}
    ALIAS_BOCETOS_INICIALES = {}

    def restaurar_bocetos_iniciales():
        # La selección de arte depende de la versión instalada, no de la guardada.
        with renpy.file("data/bocetos_iniciales.json") as registro:
            datos = _json_bocetos_iniciales.load(registro)
        BOCETOS_INICIALES.clear()
        BOCETOS_INICIALES.update(datos["bocetos"])
        ALIAS_BOCETOS_INICIALES.clear()
        ALIAS_BOCETOS_INICIALES.update(datos["alias"])

    def archivo_boceto_inicial(eid):
        return BOCETOS_INICIALES.get(ALIAS_BOCETOS_INICIALES.get(eid, eid))

    restaurar_bocetos_iniciales()
    config.after_load_callbacks.append(restaurar_bocetos_iniciales)

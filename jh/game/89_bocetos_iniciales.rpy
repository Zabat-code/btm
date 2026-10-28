# Dibujos sencillos de los encuentros iniciales; los demás conservan su arte.
init 780 python:
    import json as _json_bocetos_iniciales

    NOMBRES_ITEMS["camara_perrin"] = "Cámara de Perrin"
    DESCRIPCIONES_ITEMS_NARRATIVOS["camara_perrin"] = "Una cámara para documentar criaturas y ayudar a Perrin con el bestiario. No se consume."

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


label entrega_camara_perrin:
    if flags.get("camara_perrin", False):
        return
    perrin "Tus dibujos están bonitos. Pero si vas a ayudarme con el bestiario, necesitamos ver también los detalles que se nos escapan."
    "Perrin abre su bolsa y te entrega una pequeña cámara."
    perrin "Esta retrata lo que tienes delante. Toma fotos de los monstruos; así podré distinguirlos sin pedirte que recuerdes cada colmillo."
    p "Intentaré que ninguno se coma la cámara antes."
    perrin "Y que tampoco se coma al fotógrafo. Eso es más importante."
    $ inventario["camara_perrin"] = 1
    $ flags["camara_perrin"] = True
    $ agregar_diario("Perrin me regaló una cámara en la escuela para ayudarlo a documentar criaturas. El bestiario utiliza ahora sus ilustraciones detalladas como referencia.")
    return

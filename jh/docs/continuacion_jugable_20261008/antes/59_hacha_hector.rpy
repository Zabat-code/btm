# Botín narrativo único del troll que bloquea el rescate de Dorian.
init 275 python:
    HACHA_HECTOR = "hacha_lenador_hector"
    NOMBRES_ITEMS[HACHA_HECTOR] = "Hacha de leñador"
    DESCRIPCIONES_ITEMS_NARRATIVOS[HACHA_HECTOR] = "Un hacha gastada, recuperada del troll de la cueva. Tiene una marca en el mango que Dorian no quiere explicar."

    def entregar_hacha_hector():
        if store.flags.get("hacha_hector_recuperada"):
            return 0
        store.inventario[HACHA_HECTOR] = 1
        store.flags["hacha_hector_recuperada"] = True
        agregar_diario("Recuperamos del troll de la cueva un hacha de leñador. Dorian guardó silencio al mirar la marca del mango.")
        return 1

    _botin_antes_hacha_hector = recompensa_enemigo
    def recompensa_enemigo(e):
        items, oro_e = _botin_antes_hacha_hector(e)
        if getattr(e,"ai_profile",None) == "troll_dorian" and not store.flags.get("hacha_hector_recuperada"):
            items = list(items) + [(HACHA_HECTOR,1,0)]
        return items, oro_e

    _recibir_antes_hacha_hector = recibir_botin_combate
    def recibir_botin_combate(item, cantidad):
        if item == HACHA_HECTOR:
            return entregar_hacha_hector()
        return _recibir_antes_hacha_hector(item,cantidad)

    def reparar_hacha_rescate_anterior():
        # Guardados que ya vencieron este troll y rescataron a Dorian.
        if hasattr(store,"flags") and store.flags.get("troll_dorian_derrotado") and store.flags.get("dorian_recuperado") and not store.flags.get("hacha_hector_recuperada"):
            entregar_hacha_hector()
    config.after_load_callbacks.append(reparar_hacha_rescate_anterior)
    config.interact_callbacks.append(reparar_hacha_rescate_anterior)

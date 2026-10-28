# Defaults necesarios para partidas y combate; no contiene herramientas.
default gameshark_god_mode = False
default gameshark_one_hit = False
default gameshark_no_encounters = False
default gameshark_bypass_locks = False
default gameshark_no_fatigue = False
default gameshark_qa_results = []

init python:
    def limpiar_trucos_en_distribucion():
        if not config.developer:
            for clave in ("gameshark_god_mode", "gameshark_one_hit", "gameshark_no_encounters", "gameshark_bypass_locks", "gameshark_no_fatigue"):
                setattr(store, clave, False)
    config.after_load_callbacks.append(limpiar_trucos_en_distribucion)

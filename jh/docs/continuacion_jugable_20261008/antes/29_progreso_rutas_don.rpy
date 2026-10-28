# Progreso idempotente: pruebas explícitas y acciones ya registradas en la aldea.
init python:
    ACCIONES_RUTAS_DON = {
        "luz": ("objeto_miranda_devuelto", "objeto_ysolda_devuelto", "objeto_granjero_devuelto", "lobos_recompensa_pagada"),

    }

    def sincronizar_rutas_don():
        for elemento, acciones in ACCIONES_RUTAS_DON.items():
            atributo = "tinte_" + elemento
            prev = max(0, int(getattr(store, atributo, 0)))
            paso = max(0, min(4, int(store.flags.get("prueba_" + elemento + "_paso", 0))))
            total = paso + sum(bool(store.flags.get(k, False)) for k in acciones)
            progreso = min(4, max(prev, total))
            setattr(store, atributo, progreso)
            m = store.diario_misiones_secundarias.get("don_" + elemento)
            if m and m.get("estado") == "activa":
                m["progreso"] = "%d/4" % progreso
                nombre = "Ysolda" if elemento == "luz" else "Destigio"
                m["objetivo"] = ("Habla con %s para recibir el Don." % nombre if progreso >= 4 else "Habla con %s para continuar las cuatro pruebas; también cuentan tus acciones en la aldea." % nombre)
                if store.player_don is not None and store.player_don != elemento:
                    m["estado"] = "cerrada"
                    m["objetivo"] = "Ruta cerrada: ya elegiste otro Don."
        store.tinte_sombra = len(store.flags.get("sombra_respuestas", [])) + int(store.flags.get("sombra_libro_entregado", False))
        return store.tinte_luz, store.tinte_sombra

# Descubrimiento persistente, cierres de horario y destinos de la misión principal.
default historial_nodos_recorridos = []
default ultimo_nodo_registrado = None

init 170 python:
    def nodo_abierto_por_horario(nodo):
        if store.bloque != "noche":
            return True
        if nodo in ("boticaria", "botica_old_nessa"):
            return False
        cena = {"casa_mira": "cena_familia_mira", "casa_dorian": "cena_familia_dorian"}.get(nodo)
        return not cena or not store.flags.get(cena, False)

    _acceso_antes_cierres = nodo_destino_disponible
    def nodo_destino_disponible(origen, destino):
        if getattr(store, "gameshark_bypass_locks", False):
            return True
        return destino in NODOS and nodo_abierto_por_horario(destino) and _acceso_antes_cierres(origen, destino)

    def registrar_nodo_actual():
        nodo = getattr(store, "current_node", None)
        if nodo not in NODOS:
            return
        if nodo not in store.nodos_visitados:
            store.nodos_visitados.append(nodo)
        if store.ultimo_nodo_registrado != nodo:
            # El historial conserva el orden de los movimientos, incluso al revisitar.
            store.historial_nodos_recorridos.append(nodo)
            store.historial_nodos_recorridos[:] = store.historial_nodos_recorridos[-100:]
            store.ultimo_nodo_registrado = nodo

    def nodos_alcanzables_desde(origen):
        pendientes = [origen]
        vistos = {origen}
        while pendientes:
            nodo = pendientes.pop()
            for destino in NODOS.get(nodo, {}).get("conexiones", {}).values():
                if destino not in vistos and nodo_destino_disponible(nodo, destino):
                    vistos.add(destino)
                    pendientes.append(destino)
        return vistos

    def normalizar_ubicacion_actual():
        registrar_nodo_actual()
        origen = store.current_node
        if nodo_abierto_por_horario(origen):
            return False
        alcanzables = nodos_alcanzables_desde(origen)
        anteriores = reversed(store.historial_nodos_recorridos[:-1])
        destino = next((n for n in anteriores if n in alcanzables and nodo_abierto_por_horario(n)), None)
        if destino is None:
            # Los exteriores públicos son el respaldo para partidas sin historial.
            preferidos = ("ciudadela_plaza", "avenida_principal", "puertas_ciudadela") if store.flags.get("llegada_ciudadela") else ("plaza", "claro_entrenamiento", "escuela")
            destino = next((n for n in preferidos if n in alcanzables and nodo_abierto_por_horario(n)), None)
        if destino is None:
            destino = next((n for n in alcanzables if n != origen and nodo_abierto_por_horario(n)), None)
        if destino is None:
            return False
        store.current_node = destino
        registrar_nodo_actual()
        renpy.notify("El lugar cerró. Sales a " + nombre_nodo_mapa(destino) + ".")
        return True

    _avanzar_antes_cierres = avanzar_bloque
    def avanzar_bloque():
        registrar_nodo_actual()
        resultado = _avanzar_antes_cierres()
        normalizar_ubicacion_actual()
        return resultado

    _manana_antes_cierres = avanzar_hasta_manana
    def avanzar_hasta_manana():
        registrar_nodo_actual()
        resultado = _manana_antes_cierres()
        normalizar_ubicacion_actual()
        return resultado

    def nodo_descubierto(nodo):
        return nodo in store.nodos_visitados or nodo == store.current_node

    def nombre_nodo_mapa(nodo):
        if not nodo_descubierto(nodo):
            return "?"
        return MAPA_NOMBRE.get(nodo, nodo.replace("_", " ").title())

    def destinos_objetivo_principal():
        objetivo = store.diario_objetivo_principal or {}
        if objetivo.get("completado"):
            return set()
        destinos = set(objetivo.get("destinos") or [])
        if not destinos and objetivo.get("titulo") == "Elegir mi Don" and store.player_don is None:
            portadores = {"fuego": "bram", "agua": "aldric", "tierra": "nadia", "luz": "ysolda", "aire": "soldado", "sombra": "forastero"}
            activas = [e for e in portadores if store.diario_misiones_secundarias.get("don_" + e, {}).get("estado") == "activa"]
            for elemento in activas or portadores:
                npc = portadores[elemento]
                if npc_visible(npc):
                    destinos.add(nodo_de_npc(npc))
        elif not destinos and objetivo.get("titulo") == "Defender Aldenbrock":
            destinos.add("claro_entrenamiento")
        accesibles = nodos_alcanzables_desde(store.current_node)
        return {n for n in destinos if n in NODOS and nodo_descubierto(n) and n in accesibles and nodo_abierto_por_horario(n)}

    # También registra llegadas por escenas y transiciones, además de los loops.
    config.interact_callbacks.append(registrar_nodo_actual)

init 175 python:
    _npc_antes_cena_bram = npc_visible
    def npc_visible(npc):
        if npc == "bram" and not store.flags.get("llegada_ciudadela") and store.bloque == "noche" and store.flags.get("cena_bram"):
            return False
        return _npc_antes_cena_bram(npc)

    _acciones_antes_cena_bram = acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones = list(_acciones_antes_cena_bram(nodo))
        if nodo == "forja" and store.bloque == "noche" and not store.flags.get("cena_bram") and not store.flags.get("ataque_aldea"):
            acciones.append(("Cenar con Bram", "cena_unica_bram"))
        return acciones

label cena_unica_bram:
    if flags.get("cena_bram") or bloque != "noche":
        return
    scene bg_forja_interior
    show bram neutral at sprite_dialogo
    "Bram deja el martillo y se lava las manos antes de llevar dos platos a la mesa. El calor de la fragua todavía llega hasta las sillas."
    bram "Siéntate. La comida se enfría bastante más rápido que el hierro."
    p "¿También tengo que golpearla antes de que se enfríe?"
    bram feliz "Prueba y mañana comes de pie."
    "Bram acomoda bajo tu plato una cuchara vieja. El mango tiene la misma reparación de siempre."
    p "Sigues arreglando esa cuchara."
    bram "Todavía sirve. No todo lo que se rompe hay que tirarlo."
    "Comen sin apuro. De vez en cuando se oye el crujido de las brasas y algún vecino que vuelve a casa."
    bram neutral "Puedes pasar todo el día allá afuera. Pero acuérdate de volver a comer y descansar."
    p "Voy a volver."
    bram "Bien. Eso quería oír."
    $ flags["cena_bram"] = True
    $ modificar_afinidad("bram", 3)
    $ restaurar_grupo()
    $ agregar_diario("Cené con Bram entre el calor de la fragua y las bromas de casa. Me pidió que no olvidara volver a descansar.")
    $ avanzar_bloque()
    hide bram
    $ despedir_conversacion()
    return

label aviso_forja_nocturna:
    if current_node == "forja" and 'kael_emergencia_activa' in globals() and kael_emergencia_activa():
        "Bram niega con la cabeza. No es momento de entrar a la forja; primero hay que atender al compañero caído."
        return
    if current_node == "forja" and bloque == "noche" and flags.get("cena_bram"):
        $ _visita_forja = (dia, len(historial_nodos_recorridos))
        if flags.get("forja_silencio_visita") != _visita_forja:
            $ flags["forja_silencio_visita"] = _visita_forja
            "Bram de seguro se habrá dormido. Mejor no hacer ruido."
    return

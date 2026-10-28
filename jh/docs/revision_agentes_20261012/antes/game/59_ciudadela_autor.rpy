# Ciudadela restaurada por Gerardo, 11 octubre 2026.
# Plaza y Avenida recuperan los nodos y habitantes anteriores a la fusión.
init 970 python:
    from copy import deepcopy as _ciudadela_copiar
    CIUDADELA_AUTOR_POSICIONES = {'monasterio_eruditos': (1, 0),
     'herreria_thrain': (3, 0),
     'puerta_montanas': (2, 0),
     'biblioteca': (1, 1),
     'muralla': (2, 1),
     'distrito_artesanal': (3, 1),
     'botica_old_nessa': (4, 1),
     'templo_refugio': (0, 2),
     'gremio': (1, 2),
     'ciudadela_plaza': (2, 2),
     'entrada_coliseo': (3, 2),
     'coliseo': (4, 2),
     'orfanato_ciudadela': (0, 4),
     'barrio_refugiados': (1, 4),
     'avenida_principal': (2, 4),
     'taberna_marta': (3, 4),
     'puertas_ciudadela': (2, 5),
     'muelle_ciudadela': (4, 4)}
    CIUDADELA_AUTOR_RUTAS = {'monasterio_eruditos': {'sur': 'biblioteca'},
     'herreria_thrain': {'sur': 'distrito_artesanal'},
     'puerta_montanas': {'sur': 'muralla', 'norte': 'sendero_montana'},
     'biblioteca': {'sur': 'gremio', 'este': 'muralla', 'norte': 'monasterio_eruditos'},
     'muralla': {'sur': 'ciudadela_plaza',
                 'norte': 'puerta_montanas',
                 'oeste': 'biblioteca',
                 'este': 'distrito_artesanal'},
     'distrito_artesanal': {'sur': 'entrada_coliseo',
                            'norte': 'herreria_thrain',
                            'este': 'botica_old_nessa',
                            'oeste': 'muralla'},
     'botica_old_nessa': {'oeste': 'distrito_artesanal'},
     'templo_refugio': {'este': 'gremio', 'sur': 'orfanato_ciudadela'},
     'gremio': {'este': 'ciudadela_plaza',
                'oeste': 'templo_refugio',
                'norte': 'biblioteca',
                'sur': 'barrio_refugiados'},
     'ciudadela_plaza': {'norte': 'muralla',
                         'sur': 'avenida_principal',
                         'oeste': 'gremio',
                         'este': 'entrada_coliseo'},
     'entrada_coliseo': {'oeste': 'ciudadela_plaza',
                         'este': 'coliseo',
                         'norte': 'distrito_artesanal',
                         'sur': 'taberna_marta'},
     'orfanato_ciudadela': {'norte': 'templo_refugio', 'este': 'barrio_refugiados'},
     'barrio_refugiados': {'este': 'avenida_principal',
                           'oeste': 'orfanato_ciudadela',
                           'norte': 'gremio'},
     'avenida_principal': {'norte': 'ciudadela_plaza',
                           'sur': 'puertas_ciudadela',
                           'oeste': 'barrio_refugiados',
                           'este': 'taberna_marta'},
     'taberna_marta': {'oeste': 'avenida_principal',
                       'este': 'muelle_ciudadela',
                       'norte': 'entrada_coliseo'},
     'muelle_ciudadela': {'oeste': 'taberna_marta'},
     'coliseo': {'oeste': 'entrada_coliseo'},
     'puertas_ciudadela': {'norte': 'avenida_principal', 'sur': 'camino_exterior_ciudadela'}}
    CIUDADELA_AUTOR_ALIAS = {'ciudadela_este': 'ciudadela_plaza', 'ciudadela_oeste': 'ciudadela_plaza'}
    # Datos originales antes de cualquier alias/fusión.
    CIUDADELA_NODOS_SEPARADOS = {n: _ciudadela_copiar(NODOS[n]) for n in CIUDADELA_AUTOR_POSICIONES}
    CIUDADELA_NPC_SEPARADOS = dict(NODOS_POR_NPC)
    CIUDADELA_POBLACION_SEPARADA = dict(POBLACION_CIUDADELA)

    def ciudadela_nodo_actual(nodo):
        return CIUDADELA_AUTOR_ALIAS.get(nodo, nodo)

    def aplicar_mapa_ciudadela_autor():
        # Separar también plaza/avenida si una guardada conserva la fusión.
        for nodo, datos in CIUDADELA_NODOS_SEPARADOS.items():
            NODOS[nodo] = _ciudadela_copiar(datos)
        for nodo, rutas in CIUDADELA_AUTOR_RUTAS.items():
            NODOS[nodo]["conexiones"] = dict(rutas)
            CIUDADELA_RUTAS[nodo] = dict(rutas)
        NODOS["camino_exterior_ciudadela"]["conexiones"]["norte"] = "puertas_ciudadela"
        NODOS["camino_exterior_ciudadela"]["salvaje"] = False
        NODOS["gremio"].get("bloqueados", {}).pop("orfanato_ciudadela", None)
        for entrada in ("templo_refugio", "barrio_refugiados"):
            NODOS[entrada].setdefault("bloqueados", {})["orfanato_ciudadela"] = "orfanato_abierto"
        MAPAS_CIUDADELA["ciudad"] = dict(CIUDADELA_AUTOR_POSICIONES)
        MAPA_CIUDAD_GRID.clear()
        MAPA_CIUDAD_GRID.update(CIUDADELA_AUTOR_POSICIONES)
        MAPA_NOMBRE.update({"avenida_principal": "Avenida Principal", "ciudadela_plaza": "Plaza Central"})
        for alias in CIUDADELA_AUTOR_ALIAS:
            NODOS[alias] = NODOS["ciudadela_plaza"]
            MAPA_NOMBRE[alias] = "Plaza Central"
            CIUDADELA_RUTAS.pop(alias, None)
        NODOS_POR_NPC.update(CIUDADELA_NPC_SEPARADOS)
        POBLACION_CIUDADELA.update(CIUDADELA_POBLACION_SEPARADA)
        PERSONAJES_TRANSEUNTES["vendedora_plaza"].name = "Vendedora de la plaza"

    def ciudadela_normalizar_alias():
        anterior = getattr(store, "current_node", None)
        store.current_node = ciudadela_nodo_actual(anterior)
        return store.current_node != anterior

    def migrar_mapa_ciudadela_autor():
        aplicar_mapa_ciudadela_autor()
        ciudadela_normalizar_alias()
        for atributo in ("nodos_visitados", "bardo_lugares_comentados"):
            valores = getattr(store, atributo, None)
            if valores is not None:
                valores[:] = list(dict.fromkeys(ciudadela_nodo_actual(n) for n in valores))
        historial = getattr(store, "historial_nodos_recorridos", None)
        if historial is not None:
            historial[:] = [ciudadela_nodo_actual(n) for n in historial]
        store.ultimo_nodo_registrado = ciudadela_nodo_actual(getattr(store, "ultimo_nodo_registrado", None))
        objetivo = getattr(store, "diario_objetivo_principal", None)
        if objetivo and objetivo.get("destinos"):
            objetivo["destinos"] = list(dict.fromkeys(ciudadela_nodo_actual(n) for n in objetivo["destinos"]))

    _ciudadela_autor_normalizar_anterior = normalizar_ubicacion_actual
    def normalizar_ubicacion_actual():
        cambio = ciudadela_normalizar_alias()
        return _ciudadela_autor_normalizar_anterior() or cambio

    _ciudadela_autor_npc_anterior = nodo_de_npc
    def nodo_de_npc(npc):
        return ciudadela_nodo_actual(_ciudadela_autor_npc_anterior(npc))

    _ciudadela_autor_ir_anterior = campana_ir
    def campana_ir(nodo):
        return _ciudadela_autor_ir_anterior(ciudadela_nodo_actual(nodo))

    def ciudadela_defensa_disponible(nodo):
        return (ciudadela_nodo_actual(nodo) == "ciudadela_plaza" and store.dia_ciudadela >= 30
            and not store.flags.get("demo_destigio_resuelto", False)
            and not store.flags.get("asalto_ciudadela_iniciado", False))

    def ciudadela_personas_adicionales(nodo):
        nodo = ciudadela_nodo_actual(nodo)
        if nodo not in CIUDADELA_AUTOR_POSICIONES:
            return []
        visibles = npcs_visibles_nodo(nodo)
        candidatos = list(NODOS[nodo].get("npcs", [])) + list(NODOS_POR_NPC)
        return list(dict.fromkeys(n for n in candidatos if n not in visibles and npc_visible(n)
            and nodo_de_npc(n) == nodo))

    def ciudadela_nombre_npc(npc):
        personaje = PERSONAJES_TRANSEUNTES.get(npc) or getattr(store, npc, None)
        nombre = getattr(personaje, "name", None)
        return nombre if isinstance(nombre, str) else npc.replace("_", " ").title()

    aplicar_mapa_ciudadela_autor()
    config.after_load_callbacks.append(migrar_mapa_ciudadela_autor)
    config.interact_callbacks.insert(0, ciudadela_normalizar_alias)

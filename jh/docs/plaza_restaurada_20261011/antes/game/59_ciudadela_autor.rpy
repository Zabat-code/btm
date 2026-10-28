# Ciudadela revisada por Gerardo, 10 octubre 2026.
# Avenida ocupa la antigua casilla de la plaza. Los IDs viejos son alias de guardadas.
init 970 python:
    CIUDADELA_AUTOR_POSICIONES = {
        "monasterio_eruditos": (1, 0), "puerta_montanas": (2, 0), "herreria_thrain": (3, 0),
        "biblioteca": (1, 1), "muralla": (2, 1), "distrito_artesanal": (3, 1), "botica_old_nessa": (4, 1),
        "orfanato_ciudadela": (0, 2), "gremio": (1, 2), "avenida_principal": (2, 2), "entrada_coliseo": (3, 2), "coliseo": (4, 2),
        "templo_refugio": (0, 3), "barrio_refugiados": (1, 3), "puertas_ciudadela": (2, 3), "taberna_marta": (3, 3), "muelle_ciudadela": (4, 3),
    }
    CIUDADELA_AUTOR_RUTAS = {
        "monasterio_eruditos": {"sur": "biblioteca"},
        "herreria_thrain": {"sur": "distrito_artesanal"},
        "puerta_montanas": {"sur": "muralla", "norte": "sendero_montana"},
        "biblioteca": {"sur": "gremio", "este": "muralla", "norte": "monasterio_eruditos"},
        "muralla": {"norte": "puerta_montanas", "oeste": "biblioteca", "este": "distrito_artesanal", "sur": "avenida_principal"},
        "distrito_artesanal": {"sur": "entrada_coliseo", "norte": "herreria_thrain", "este": "botica_old_nessa", "oeste": "muralla"},
        "botica_old_nessa": {"oeste": "distrito_artesanal"},
        "templo_refugio": {"norte": "orfanato_ciudadela", "este": "barrio_refugiados"},
        "gremio": {"norte": "biblioteca", "sur": "barrio_refugiados", "oeste": "orfanato_ciudadela", "este": "avenida_principal"},
        "entrada_coliseo": {"este": "coliseo", "norte": "distrito_artesanal", "sur": "taberna_marta", "oeste": "avenida_principal"},
        "coliseo": {"oeste": "entrada_coliseo"},
        "orfanato_ciudadela": {"sur": "templo_refugio", "este": "gremio"},
        "barrio_refugiados": {"norte": "gremio", "oeste": "templo_refugio", "este": "puertas_ciudadela"},
        "avenida_principal": {"norte": "muralla", "este": "entrada_coliseo", "oeste": "gremio", "sur": "puertas_ciudadela"},
        "taberna_marta": {"este": "muelle_ciudadela", "norte": "entrada_coliseo", "oeste": "puertas_ciudadela"},
        "puertas_ciudadela": {"norte": "avenida_principal", "este": "taberna_marta", "oeste": "barrio_refugiados", "sur": "camino_exterior_ciudadela"},
        "muelle_ciudadela": {"oeste": "taberna_marta"},
    }
    CIUDADELA_AUTOR_ALIAS = {"ciudadela_plaza": "avenida_principal", "ciudadela_este": "avenida_principal", "ciudadela_oeste": "avenida_principal"}

    def ciudadela_nodo_actual(nodo):
        return CIUDADELA_AUTOR_ALIAS.get(nodo, nodo)

    def aplicar_mapa_ciudadela_autor():
        # No sustituir el resto de datos del lugar: arte, NPC, misiones y condiciones.
        avenida = NODOS["avenida_principal"]
        for alias in CIUDADELA_AUTOR_ALIAS:
            for npc in NODOS.get(alias, {}).get("npcs", []):
                if npc not in avenida.setdefault("npcs", []):
                    avenida["npcs"].append(npc)
        for nodo, rutas in CIUDADELA_AUTOR_RUTAS.items():
            NODOS[nodo]["conexiones"] = dict(rutas)
            CIUDADELA_RUTAS[nodo] = dict(rutas)
        NODOS["camino_exterior_ciudadela"]["conexiones"]["norte"] = "puertas_ciudadela"
        NODOS["camino_exterior_ciudadela"]["salvaje"] = False
        # El orfanato cambió de vecino; sus dos entradas conservan el mismo permiso.
        NODOS["barrio_refugiados"].get("bloqueados", {}).pop("orfanato_ciudadela", None)
        for entrada in ("templo_refugio", "gremio"):
            NODOS[entrada].setdefault("bloqueados", {})["orfanato_ciudadela"] = "orfanato_abierto"
        MAPAS_CIUDADELA["ciudad"] = dict(CIUDADELA_AUTOR_POSICIONES)
        MAPA_CIUDAD_GRID.clear()
        MAPA_CIUDAD_GRID.update(CIUDADELA_AUTOR_POSICIONES)
        MAPA_NOMBRE["avenida_principal"] = "Avenida Principal"
        for alias in CIUDADELA_AUTOR_ALIAS:
            NODOS[alias] = avenida
            MAPA_NOMBRE[alias] = "Avenida Principal"
            CIUDADELA_RUTAS.pop(alias, None)
        for npc, nodo in list(NODOS_POR_NPC.items()):
            NODOS_POR_NPC[npc] = ciudadela_nodo_actual(nodo)
        for npc, datos in list(POBLACION_CIUDADELA.items()):
            nombre = "Vendedora de la avenida" if npc == "vendedora_plaza" else datos[0]
            POBLACION_CIUDADELA[npc] = (nombre, ciudadela_nodo_actual(datos[1]), datos[2], datos[3])
        PERSONAJES_TRANSEUNTES["vendedora_plaza"].name = "Vendedora de la avenida"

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
        return (ciudadela_nodo_actual(nodo) == "avenida_principal" and store.dia_ciudadela >= 30
            and not store.flags.get("demo_destigio_resuelto", False)
            and not store.flags.get("asalto_ciudadela_iniciado", False))

    def ciudadela_personas_adicionales(nodo):
        if ciudadela_nodo_actual(nodo) != "avenida_principal":
            return []
        visibles = npcs_visibles_nodo("avenida_principal")
        candidatos = list(NODOS["avenida_principal"].get("npcs", [])) + list(NODOS_POR_NPC)
        return list(dict.fromkeys(n for n in candidatos if n not in visibles and npc_visible(n)
            and nodo_de_npc(n) == "avenida_principal"))

    def ciudadela_nombre_npc(npc):
        personaje = PERSONAJES_TRANSEUNTES.get(npc) or getattr(store, npc, None)
        nombre = getattr(personaje, "name", None)
        return nombre if isinstance(nombre, str) else npc.replace("_", " ").title()

    aplicar_mapa_ciudadela_autor()
    config.after_load_callbacks.append(migrar_mapa_ciudadela_autor)
    config.interact_callbacks.insert(0, ciudadela_normalizar_alias)

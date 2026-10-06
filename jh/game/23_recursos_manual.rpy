# renpy
# BRAVIESTALE — recursos persistentes, objetos, curación fuera de combate y manual

init python:
    def maximos_personaje(pid):
        if pid not in PROGRESION_JH["curvas"]:
            return 1, 0
        fila = fila_progresion(pid)
        stats = {k: stat_prota(k) for k in STAT_ATTRS} if pid == "prota" else stats_companero(pid)
        hp = min(9999, int(fila["hp"] * (1 + max(0, stats["vit"] - fila["vit"]) * .015)))
        mp = min(999, fila["mp"] + max(0, stats["sab"] - fila["sab"]) * 4)
        return hp, mp

    def asegurar_recursos(pid):
        hpmax, mpmax = maximos_personaje(pid)
        datos = store.recursos_party.setdefault(pid, {"hp":hpmax, "mp":mpmax})
        # El máximo crece con nivel, pero no cura automáticamente.
        datos["hp"] = 0 if store.caidos.get(pid, 0) > 0 else max(0, min(datos.get("hp", hpmax), hpmax))
        datos["mp"] = min(datos.get("mp", mpmax), mpmax)
        return datos, hpmax, mpmax

    def guardar_recursos_combate(actor):
        if actor.es_enemigo:
            return
        datos, hpmax, mpmax = asegurar_recursos(actor.pid)
        datos["hp"] = max(0, min(hpmax, actor.hp))
        datos["mp"] = max(0, min(mpmax, actor.mp))

    def restaurar_grupo():
        pids = ["prota"] + list(store.afinidad.keys())
        for pid in pids:
            datos, hpmax, mpmax = asegurar_recursos(pid)
            if pid not in store.caidos:
                datos["hp"] = hpmax
                datos["mp"] = mpmax

    def usar_item_fuera(item, pid):
        if store.inventario.get(item, 0) <= 0:
            return "No queda ese objeto."
        datos, hpmax, mpmax = asegurar_recursos(pid)

        if datos["hp"] <= 0 or store.caidos.get(pid, 0) > 0:
            return "Está caído. Necesita un reanimador en combate o resurrección en el templo."

        if item == "pocion":
            if datos["hp"] >= hpmax:
                return "Ya tiene la salud completa."
            store.inventario[item] -= 1
            antes = datos["hp"]
            datos["hp"] = min(hpmax, antes + recuperacion_objeto(item, hpmax))
            return "%s recuperó %d HP. Salud: %d/%d; faltan %d HP." % (nombre_personaje(pid), datos["hp"]-antes, datos["hp"], hpmax, hpmax-datos["hp"])

        if item == "eter":
            if datos["mp"] >= mpmax:
                return "Ya tiene los PM completos."
            store.inventario[item] -= 1
            antes = datos["mp"]
            datos["mp"] = min(mpmax, antes + recuperacion_objeto(item, mpmax))
            return "%s recuperó %d PM. PM: %d/%d; faltan %d PM." % (nombre_personaje(pid), datos["mp"]-antes, datos["mp"], mpmax, mpmax-datos["mp"])

        if item == "antidoto":
            # Los estados terminan al finalizar el combate; se conserva por utilidad en combate.
            return "El antídoto se usa durante combate."

        if item == "bateria":
            return "La batería alimenta el desfibrilador durante combate."

        return "No se puede usar ahora."

    def magia_curativa_fuera(pid):
        if pid == "prota":
            lista = [PRIMEROS_AUXILIOS] + (MAGIA_PROTA.get(store.player_don, []) if store.player_don else [])
            sab = stat_prota("sab")
        else:
            lista = MAGIAS.get(pid, [])
            sab = stats_companero(pid).get("sab", 1) if pid in ARQUETIPOS else 1

        permitidas = [m for m in lista if m.get("tipo") in ("cura","cura_fija","cura_grupo","limpia") and store.nivel >= m.get("nivel",1)]
        return permitidas

    def usar_magia_fuera(pid, magia, objetivo):
        tipo = magia.get("tipo")
        if tipo not in ("cura", "cura_fija", "cura_grupo", "limpia"):
            return "Esa magia solo puede usarse en combate."
        datos, hpmax, mpmax = asegurar_recursos(pid)
        if datos["hp"] <= 0:
            return "Un personaje caído no puede lanzar magia."
        if tipo == "limpia":
            return "No hay estados de combate activos fuera de batalla."
        objetivos = ["prota"] + list(store.party_activa) if tipo == "cura_grupo" else [objetivo]
        sanables = []
        for aliado in objetivos:
            rd, rhp, _ = asegurar_recursos(aliado)
            if rd["hp"] > 0 and not store.caidos.get(aliado, 0) and rd["hp"] < rhp:
                sanables.append((aliado, rd, rhp))
        if not sanables:
            return "No hay un objetivo vivo que necesite curación. Los caídos deben ser reanimados."
        costo = magia.get("mp", 0)
        if datos["mp"] < costo:
            return "No hay suficientes PM."
        datos["mp"] -= costo
        sab = stat_prota("sab") if pid == "prota" else stats_companero(pid).get("sab", 1)
        mensajes = []
        for aliado, rd, rhp in sanables:
            antes = rd["hp"]
            cant = cantidad_curacion(magia, sab, rhp)
            rd["hp"] = min(rhp, antes + cant)
            mensajes.append("%s: +%d HP, %d/%d (faltan %d)" % (nombre_personaje(aliado), rd["hp"]-antes, rd["hp"], rhp, rhp-rd["hp"]))
        return " · ".join(mensajes)

    # El manual describe las reglas REALES del juego. Los costes y condiciones
    # de aquí están contrastados con 20_dificultad_fatiga.rpy, 03_tiempo.rpy,
    # 21_aldenbrock_dialogos.rpy, 31_ciudadela_dialogos.rpy y 01_config.rpy.
    MANUAL_SECCIONES = [
        ("Exploración", "Movete entre nodos con las flechas de la pantalla. Mañana, tarde y noche cambian quién está en cada lugar y qué eventos hay disponibles. Los nodos bloqueados muestran la flecha apagada y no se pueden usar."),

        ("Tandas y descanso", "El día tiene tres tandas: mañana, tarde y noche. El botón «Esperar / pasar el tiempo» avanza una tanda. Dormir en tu habitación es gratis; en cualquier otro lugar cuesta 1 moneda. Dormir recupera el HP y los PM de todo el grupo y reinicia la fatiga."),

        ("Fatiga", "Durante este recorrido, el cansancio no reduce tus atributos. Dormir sigue siendo útil: recupera HP y PM de los compañeros vivos. Los caídos necesitan reanimación."),

        ("Niveles y puntos", "Cada nivel aumenta automáticamente HP, PM y atributos según la clase; además da un punto extra personalizable. Abrí la pestaña Stats de la mochila y pulsá «+» junto a la característica que quieras subir. Cada punto sólo se puede gastar una vez y el máximo por característica es 100."),

        ("Combate CTB", "El orden de turnos es visible en el panel ORDEN. La AGI y el coste de cada acción determinan cuándo volvés a actuar. Atacar es lo más barato; usar una técnica o un objeto consume más turno. Defender es lo más rápido, pero sólo aguanta el siguiente golpe a mitad de daño."),

        ("Armas", "El arma que elegís modifica estadísticas y estilo de combate. El protagonista puede especializarse; los compañeros siguen sus propios perfiles. Cada arma sube de nivel por separado y su bonus se ve en la pestaña Stats."),

        ("Magia y Dones", "Cada persona conserva un solo Don y no se puede cambiar. Recibir un Don desbloquea tu magia elemental: Fuego, Agua, Tierra, Aire, Luz o Sombra. Los elementos no forman una rueda de daño; provocan estados y anulaciones."),

        ("Estados", "Fuego provoca quemaduras, Agua y Hielo congelan, Aire desorienta, Tierra pesa y Sombra maldice. Los estados duran unos turnos y todos terminan al acabar la batalla. Antídoto y Penetrar limpian estados durante el combate."),

        ("Objetos", "Cada tipo de objeto admite hasta 10 unidades. Se pueden usar dentro y fuera de batalla; usarlos en combate consume el turno. Fuera de batalla, Poción cura 30% del HP máximo (mínimo 30), Eter recupera 25% del PM máximo (mínimo 20) y ambos eligen a quién curan."),

        ("Crafting", "La boticaria de Miranda fabrica runas y compra ingredientes de alquimia. La forja de Bram fabrica y mejora armas, y compra metal y piezas. Las recetas necesitan materiales en el inventario y monedas."),

        ("Party", "Llevás hasta [MAX_PARTY_SIZE] compañeros en la party activa. En la pestaña Party podés quitar a alguien (pasa a «Disponibles») y volver a agregarlo cuando quieras. Los que no estén en la party activa no combaten ni ocupan turno."),

        ("Afinidad", "Hablar, combatir, entrenar y completar arcos aumenta la afinidad con cada compañero. Las técnicas combinadas entre dos o tres personas exigen una afinidad mínima."),

        ("Dual y Triple Tech", "Las técnicas dobles suelen curar, apoyar o debilitar. Las triples son ataques fuertes que estallan sobre el grupo entero. Se desbloquean al avanzar en los arcos de cada personaje."),

        ("Bestiario", "Cada criatura que aparece en un combate queda registrada al instante. Al derrotarla aprendés su comportamiento, sus afinidades elementales y su botín. Sólo el hechizo Analizar de Theron da esa información sin pelear."),

        ("Diario", "El diario lleva tu objetivo principal, las misiones secundarias activas y un registro de todo lo que va dejando huella en el camino. Las misiones completadas pasan al historial para que puedas consultarlas."),

        ("Muerte y resurrección", "Si caés, un compañero puede usar el desfibrilador en combate (gasta 1 Batería) y levantarte con un 25% de vida. Fuera de combate, el templo de Aldenbrock y el templo-refugio de la Ciudadela te devuelven la vida gratis: la Aldea no cobra y en la Ciudadela Ysolda sólo pide lo necesario para comida y vendas."),
    ]

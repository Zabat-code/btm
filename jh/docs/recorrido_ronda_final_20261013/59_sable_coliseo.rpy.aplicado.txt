# Duelo normal de Sable: reclutamiento y combate de la historia.
init 200 python:

    RUNAS_SABLE = {
        "fuego": "quemadura", "agua": "mojado", "tierra": "pesado",
        "aire": "desorientado", "luz": "ceguera", "sombra": "maldicion",
    }

    def enemigo_sable_coliseo():
        e = crear_enemigo_db("sable")
        e.ai_profile = "sable_coliseo"
        e.es_jefe = True
        e.img = "combate_sable"
        # Desafío fijo equivalente a nivel8; no escala con el nivel del jugador.
        dm = {"hp":.85,"atk":.75,"agi":.90,"estado":.85}
        e.nivel = 8
        e.hp_max = e.hp = int(1000 * dm["hp"])
        e.atk = max(1, int(42 * dm["atk"]))
        e.agi = max(1, int(getattr(e,"agi_antes_refuerzo_feroz",e.agi) * dm["agi"] * .80))
        e.prob_critico_jefes = 0.0
        e.df = 24
        e.mdef = 7
        # Duplicar la frecuencia real: AGI no escala linealmente en CTB.
        e.ctb_mod *= .5
        # Base del duelo 10%; la poción la duplica hasta 20%.
        e.evasion_bonus = .10 * 2
        e.mult_dano_duelo = 2
        return e

    def elegir_runa_sable(vivos, turno):
        elementos = list(RUNAS_SABLE)
        # Empates rotativos; priorizar susceptibilidad y estados aún ausentes.
        inicio = ((turno - 1) // 2) % len(elementos)
        orden = elementos[inicio:] + elementos[:inicio]
        def utilidad(elemento):
            return sum(chance_estado_elemental(h, elemento)
                       for h in vivos if "inmunidad" not in h.estados
                       and RUNAS_SABLE[elemento] not in h.estados)
        return max(orden, key=utilidad)

    _ia_antes_sable_coliseo = ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        if getattr(actor, "ai_profile", None) != "sable_coliseo":
            return _ia_antes_sable_coliseo(actor)
        vivos = heroes_vivos()
        if not vivos:
            return "Sable no encuentra objetivo."
        actor.ai_turn = getattr(actor, "ai_turn", 0) + 1
        if actor.ai_turn % 2 == 0:
            elemento = getattr(actor, "runa_preparada", None) or elegir_runa_sable(vivos, actor.ai_turn)
            estado = RUNAS_SABLE[elemento]
            afectados = [h.nombre for h in vivos
                         if aplicar_estado_elemental(h, elemento, estado)]
            actor.runa_preparada = None
            return "Sable usa una runa de %s sobre el grupo. %s" % (
                elemento, (estado.capitalize() + ": " + ", ".join(afectados))
                if afectados else "El grupo resiste el efecto.")
        objetivo = renpy.random.choice(vivos)
        dano = calcular_dano(actor, objetivo) * actor.mult_dano_duelo
        objetivo.recibir_dano(dano, actor)
        actor.runa_preparada = elegir_runa_sable(heroes_vivos(), actor.ai_turn)
        return "Sable golpea a %s por %d. Prepara una runa de %s para su próxima acción." % (
            objetivo.nombre, dano, actor.runa_preparada)

label sable_preparar_duelo:
    sable "Hoy voy a usar unas armas prestadas. Así será más divertido para ustedes."
    "Sable prueba el equilibrio de una espada prestada y destapa un pequeño frasco."
    sable "Una poción mística. Es rara; no esperes encontrarla en las tiendas de esta ciudad."
    "Bebe la poción. Sus movimientos se vuelven más rápidos y precisos."
    sable "También traje runas. Cada dos acciones mías, una va para el grupo. Presta atención cuando la prepare."
    sable "Gáname y hablamos."
    return

